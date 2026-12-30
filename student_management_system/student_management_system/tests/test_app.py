def login(client, username="admin", password="admin12345"):
    return client.post(
        "/login",
        data={"username": username, "password": password},
        follow_redirects=True,
    )


def test_login_page_loads(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_wrong_password_is_rejected(client):
    response = client.post(
        "/login",
        data={"username": "admin", "password": "wrongpass"},
        follow_redirects=True,
    )
    assert b"Username or password is incorrect" in response.data


def test_admin_can_open_dashboard(client):
    login(client)
    response = client.get("/dashboard")
    assert response.status_code == 200


def test_admin_can_add_student(client):
    login(client)
    response = client.post(
        "/students/add",
        data={
            "student_id": "STU001",
            "full_name": "Ada Johnson",
            "class_name": "SS2",
            "email": "ada@example.com",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Ada Johnson" in response.data


def test_teacher_cannot_add_student(client):
    login(client, "teacher", "teacher12345")
    response = client.get("/students/add", follow_redirects=True)
    assert b"You do not have permission" in response.data
