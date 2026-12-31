from functools import wraps

from flask import flash, redirect, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from db import get_db


def create_user(database_path, username, password, role):
    if role not in ("admin", "teacher"):
        raise ValueError("Role must be admin or teacher.")
    if not username.strip() or len(password) < 8:
        raise ValueError("Enter a username and a password of at least 8 characters.")

    db = get_db(database_path)
    try:
        db.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username.strip(), generate_password_hash(password), role),
        )
        db.commit()
    finally:
        db.close()


def ensure_user(database_path, username, password, role):
    if role not in ("admin", "teacher"):
        raise ValueError("Role must be admin or teacher.")
    if not username.strip() or len(password) < 8:
        raise ValueError("Enter a username and a password of at least 8 characters.")

    db = get_db(database_path)
    try:
        db.execute(
            """
            INSERT INTO users (username, password_hash, role)
            VALUES (?, ?, ?)
            ON CONFLICT(username) DO UPDATE SET
                password_hash = excluded.password_hash,
                role = excluded.role
            """,
            (username.strip(), generate_password_hash(password), role),
        )
        db.commit()
    finally:
        db.close()


def authenticate_user(database_path, username, password):
    db = get_db(database_path)
    user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    db.close()

    if user and check_password_hash(user["password_hash"], password):
        return user
    return None


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to continue.", "error")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please log in to continue.", "error")
                return redirect(url_for("login"))
            if session.get("role") not in roles:
                flash("You do not have permission to access that page.", "error")
                return redirect(url_for("dashboard"))
            return view(*args, **kwargs)
        return wrapped
    return decorator
