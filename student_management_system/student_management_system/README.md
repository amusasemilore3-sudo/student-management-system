# Homat Group of Schools — Student Management and Academic Performance System

A Flask application for Homat Group of Schools to keep student details and examination results. It also calculates grades and uses Pandas to prepare simple performance summaries.

## Features

- Admin and teacher sign-in
- Student registration, editing and deletion (admin only)
- Enter examination results (admin and teacher)
- Automatic grade calculation
- Student and class performance averages
- SQLite storage
- Automated tests with Pytest

## Requirements

- Python 3.10 or newer
- pip

## Setup

Open a terminal in this folder and create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\\Scripts\\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

Create the sample accounts:

```bash
python seed.py
```

Start the website:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Sample accounts

For local practice only:

| Role | Username | Password |
|---|---|---|
| Admin | admin | admin12345 |
| Teacher | teacher | teacher12345 |

Change these passwords before using the application beyond local practice. Set a strong `SECRET_KEY` environment variable before deployment. Do not deploy with Flask debug mode enabled.

## Running tests

```bash
python -m pytest
```

The tests use a temporary database, so they do not change the main `school.db` file.

## Grade scale used

| Score | Grade |
|---|---|
| 70–100 | A |
| 60–69 | B |
| 50–59 | C |
| 45–49 | D |
| 40–44 | E |
| 0–39 | F |

Confirm this grading scale with your lecturer or school before using real academic records.

## Main files

- `app.py`: routes and page handling
- `db.py`: database connection and table creation
- `auth.py`: login, password checking and access control
- `logic.py`: grade and average calculations
- `validation.py`: checks form input
- `analytics.py` functionality is currently handled in the `/analytics` route in `app.py` using Pandas
- `tests/`: automated tests

## Notes

This is a learning project. It is not ready for real school records without further work, including CSRF protection, stronger account administration, backups, privacy controls and deployment security.
