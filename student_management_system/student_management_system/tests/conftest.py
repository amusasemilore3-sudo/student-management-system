import pytest
from app import app as flask_app
from auth import create_user
from db import init_db


@pytest.fixture
def app(tmp_path):
    database_path = str(tmp_path / "test_school.db")
    flask_app.config.update(
        TESTING=True,
        DATABASE=database_path,
        SECRET_KEY="test-key",
    )
    init_db(database_path)
    create_user(database_path, "admin", "admin12345", "admin")
    create_user(database_path, "teacher", "teacher12345", "teacher")
    yield flask_app


@pytest.fixture
def client(app):
    return app.test_client()
