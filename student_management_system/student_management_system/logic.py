def calculate_grade(score):
    score = float(score)
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")

    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 45:
        return "D"
    if score >= 40:
        return "E"
    return "F"


def calculate_average(scores):
    if not scores:
        return 0
    return round(sum(float(score) for score in scores) / len(scores), 2)
