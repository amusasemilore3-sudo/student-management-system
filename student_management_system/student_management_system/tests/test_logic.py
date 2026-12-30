import pytest

from logic import calculate_average, calculate_grade


def test_grade_a():
    assert calculate_grade(75) == "A"


def test_grade_f():
    assert calculate_grade(30) == "F"


def test_grade_boundary():
    assert calculate_grade(70) == "A"
    assert calculate_grade(69) == "B"


def test_grade_rejects_invalid_score():
    with pytest.raises(ValueError):
        calculate_grade(101)


def test_average_of_scores():
    assert calculate_average([50, 60, 70]) == 60


def test_average_of_empty_list_is_zero():
    assert calculate_average([]) == 0
