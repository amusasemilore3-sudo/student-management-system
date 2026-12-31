import os
from functools import wraps

import os

from flask import Flask, flash, redirect, render_template, request, session, url_for

from auth import authenticate_user, create_user, login_required, role_required
from db import get_db, init_db
from logic import calculate_grade, calculate_average
from validation import validate_student, validate_score

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-key-before-deployment")
default_database = os.path.join(os.path.dirname(os.path.abspath(__file__)), "school.db")
app.config["DATABASE"] = os.environ.get("DATABASE", default_database)


@app.before_request
def prepare_database():
    init_db(app.config["DATABASE"])


@app.context_processor
def add_user_to_templates():
    return {"current_user": session.get("username"), "current_role": session.get("role")}


@app.route("/")
def home():
    if session.get("user_id"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = authenticate_user(app.config["DATABASE"], username, password)

        if user:
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash("You have logged in.", "success")
            return redirect(url_for("dashboard"))

        flash("Username or password is incorrect.", "error")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    flash("You have logged out.", "success")
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db(app.config["DATABASE"])
    student_count = db.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    score_count = db.execute("SELECT COUNT(*) FROM scores").fetchone()[0]
    average_row = db.execute("SELECT AVG(score) FROM scores").fetchone()[0]
    class_average = round(average_row, 2) if average_row is not None else 0
    top_students = db.execute(
        """SELECT students.id, students.student_id, students.full_name,
                  ROUND(AVG(scores.score), 2) AS average
           FROM students JOIN scores ON students.id = scores.student_id
           GROUP BY students.id
           ORDER BY average DESC LIMIT 5"""
    ).fetchall()
    db.close()
    return render_template(
        "dashboard.html",
        student_count=student_count,
        score_count=score_count,
        class_average=class_average,
        top_students=top_students,
    )


@app.route("/students")
@login_required
def students():
    db = get_db(app.config["DATABASE"])
    records = db.execute(
        "SELECT * FROM students ORDER BY full_name"
    ).fetchall()
    db.close()
    return render_template("students.html", students=records)


@app.route("/students/add", methods=["GET", "POST"])
@role_required("admin")
def add_student():
    if request.method == "POST":
        data = {
            "student_id": request.form.get("student_id", "").strip(),
            "full_name": request.form.get("full_name", "").strip(),
            "class_name": request.form.get("class_name", "").strip(),
            "email": request.form.get("email", "").strip(),
        }
        error = validate_student(data)
        if error:
            flash(error, "error")
        else:
            db = get_db(app.config["DATABASE"])
            try:
                db.execute(
                    """INSERT INTO students (student_id, full_name, class_name, email)
                       VALUES (?, ?, ?, ?)""",
                    (data["student_id"], data["full_name"], data["class_name"], data["email"]),
                )
                db.commit()
                flash("Student added successfully.", "success")
                return redirect(url_for("students"))
            except Exception:
                db.rollback()
                flash("That student ID is already in use.", "error")
            finally:
                db.close()

    return render_template("student_form.html", student=None)


@app.route("/students/<int:student_pk>/edit", methods=["GET", "POST"])
@role_required("admin")
def edit_student(student_pk):
    db = get_db(app.config["DATABASE"])
    student = db.execute("SELECT * FROM students WHERE id = ?", (student_pk,)).fetchone()
    if student is None:
        db.close()
        flash("Student record was not found.", "error")
        return redirect(url_for("students"))

    if request.method == "POST":
        data = {
            "student_id": request.form.get("student_id", "").strip(),
            "full_name": request.form.get("full_name", "").strip(),
            "class_name": request.form.get("class_name", "").strip(),
            "email": request.form.get("email", "").strip(),
        }
        error = validate_student(data)
        if error:
            flash(error, "error")
        else:
            try:
                db.execute(
                    """UPDATE students
                       SET student_id = ?, full_name = ?, class_name = ?, email = ?
                       WHERE id = ?""",
                    (data["student_id"], data["full_name"], data["class_name"], data["email"], student_pk),
                )
                db.commit()
                flash("Student record updated.", "success")
                db.close()
                return redirect(url_for("students"))
            except Exception:
                db.rollback()
                flash("That student ID is already in use.", "error")

    db.close()
    return render_template("student_form.html", student=student)


@app.route("/students/<int:student_pk>/delete", methods=["POST"])
@role_required("admin")
def delete_student(student_pk):
    db = get_db(app.config["DATABASE"])
    db.execute("DELETE FROM students WHERE id = ?", (student_pk,))
    db.commit()
    db.close()
    flash("Student record deleted.", "success")
    return redirect(url_for("students"))


@app.route("/results")
@login_required
def results():
    db = get_db(app.config["DATABASE"])
    records = db.execute(
        """SELECT scores.id, students.student_id, students.full_name,
                  scores.subject, scores.term, scores.academic_year, scores.score
           FROM scores JOIN students ON scores.student_id = students.id
           ORDER BY students.full_name, scores.subject"""
    ).fetchall()
    db.close()
    return render_template("results.html", results=records, calculate_grade=calculate_grade)


@app.route("/results/add", methods=["GET", "POST"])
@role_required("admin", "teacher")
def add_result():
    db = get_db(app.config["DATABASE"])
    student_list = db.execute(
        "SELECT id, student_id, full_name FROM students ORDER BY full_name"
    ).fetchall()

    if request.method == "POST":
        data = {
            "student_id": request.form.get("student_id", ""),
            "subject": request.form.get("subject", "").strip(),
            "term": request.form.get("term", "").strip(),
            "academic_year": request.form.get("academic_year", "").strip(),
            "score": request.form.get("score", "").strip(),
        }
        error = validate_score(data)
        if error:
            flash(error, "error")
        else:
            try:
                db.execute(
                    """INSERT INTO scores
                       (student_id, subject, term, academic_year, score)
                       VALUES (?, ?, ?, ?, ?)""",
                    (
                        int(data["student_id"]), data["subject"], data["term"],
                        data["academic_year"], float(data["score"]),
                    ),
                )
                db.commit()
                flash("Result saved.", "success")
                db.close()
                return redirect(url_for("results"))
            except Exception:
                db.rollback()
                flash("A result for this student, subject, term and year may already exist.", "error")

    db.close()
    return render_template("result_form.html", students=student_list)


@app.route("/analytics")
@role_required("admin")
def analytics():
    import pandas as pd

    db = get_db(app.config["DATABASE"])
    rows = db.execute(
        """SELECT students.student_id, students.full_name, students.class_name,
                  scores.subject, scores.score
           FROM students JOIN scores ON students.id = scores.student_id"""
    ).fetchall()
    db.close()

    if rows:
        frame = pd.DataFrame([dict(row) for row in rows])
        averages = (
            frame.groupby(["student_id", "full_name", "class_name"], as_index=False)["score"]
            .mean()
            .sort_values("score", ascending=False)
        )
        averages["score"] = averages["score"].round(2)
        class_averages = (
            frame.groupby("class_name", as_index=False)["score"].mean()
            .sort_values("class_name")
        )
        class_averages["score"] = class_averages["score"].round(2)
        student_averages = averages.to_dict("records")
        class_data = class_averages.to_dict("records")
    else:
        student_averages = []
        class_data = []

    return render_template(
        "analytics.html",
        student_averages=student_averages,
        class_averages=class_data,
    )


if __name__ == "__main__":
    app.run(debug=True)
