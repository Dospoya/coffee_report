import pytest

from csv_report.median_coffee import median_coffee


def test_medium_coffee_valid_data(
    capsys: pytest.CaptureFixture[str],
):
    rows = [
        {"student": "Петров Иван", "coffee_spent": "300"},
        {"student": "Петров Иван", "coffee_spent": "500"},
        {"student": "Иванов Петр", "coffee_spent": "100"},
        {"student": "Иванов Петр", "coffee_spent": "200"},
        {"student": "Сидоров Алексей", "coffee_spent": "200"},
        {"student": "Сидоров Алексей", "coffee_spent": "600"},
        {"student": "Сидоров Алексей", "coffee_spent": "500"},
    ]
    data, _ = median_coffee(rows)
    assert data == [
        ("Сидоров Алексей", 500),
        ("Петров Иван", 400),
        ("Иванов Петр", 150),
    ]


def test_non_numeric_coffee_spent_are_skipped_instead_of_crashing(
    capsys: pytest.CaptureFixture[str],
):
    rows = [
        {"student": "Петров Иван", "coffee_spent": "N/A"},
        {"student": "Петров Иван", "coffee_spent": "300"},
        {"student": "Петров Иван", "coffee_spent": "500"},
    ]
    data, _ = median_coffee(rows)
    captured = capsys.readouterr()
    assert data == [("Петров Иван", 400)]
    print(captured.err)
    assert "Skipped" in captured.err
    assert captured.err.endswith("\n")


def test_sort_by_value_desc_then_student_asc_for_ties():
    rows = [
        {"student": "Петров Иван", "coffee_spent": "300"},
        {"student": "Петров Иван", "coffee_spent": "500"},
        {"student": "Иванов Петр", "coffee_spent": "300"},
        {"student": "Иванов Петр", "coffee_spent": "500"},
        {"student": "Сидоров Алексей", "coffee_spent": "300"},
        {"student": "Сидоров Алексей", "coffee_spent": "500"},
    ]
    data, _ = median_coffee(rows)
    assert data == [
        ("Иванов Петр", 400),
        ("Петров Иван", 400),
        ("Сидоров Алексей", 400),
    ]
