from app import app
from auth import ensure_user
from db import init_db

database_path = app.config["DATABASE"]
init_db(database_path)

print("Creating or updating sample accounts...")
ensure_user(database_path, "admin", "admin12345", "admin")
ensure_user(database_path, "teacher", "teacher12345", "teacher")
print("Admin and teacher accounts are ready.")

print("You can now run: python app.py")
