def validate_student(data):
    if not data["student_id"]:
        return "Student ID is required."
    if not data["full_name"]:
        return "Student name is required."
    if not data["class_name"]:
        return "Class is required."
    return None


def validate_score(data):
    if not data["student_id"].isdigit():
        return "Choose a valid student."

    if not data["subject"]:
        return "Subject is required."

    if data["term"] not in ("First", "Second", "Third"):
        return "Choose a valid term."

    if not data["academic_year"]:
        return "Academic year is required."

    try:
        score = float(data["score"])
    except (TypeError, ValueError):
        return "Score must be a number."

    if score < 0 or score > 100:
        return "Score must be between 0 and 100."

    return None
