from app import app
from auth import create_user
from db import init_db

database_path = app.config["DATABASE"]
init_db(database_path)

print("Creating sample accounts...")
if create_user(database_path, "admin", "admin12345", "admin"):
    print("Admin account created.")
else:
    print("Admin account already exists.")
if create_user(database_path, "teacher", "teacher12345", "teacher"):
    print("Teacher account created.")
else:
    print("Teacher account already exists.")

print("You can now run: python app.py")
