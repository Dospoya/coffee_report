import sys
from collections import defaultdict
from collections.abc import Iterable
from statistics import median


def median_coffee(
    row: Iterable[dict[str, str]],
) -> tuple[list[tuple[str, int]], list[str]]:
    students: defaultdict[str, list[int]] = defaultdict(list)
    skipped: int = 0
    for data in row:
        student = data.get("student", "")
        coffee_spent = data.get("coffee_spent", "")
        if not student or not coffee_spent:
            skipped += 1
            continue
        try:
            students[student].append(int(coffee_spent))
        except ValueError:
            skipped += 1
            continue
    if skipped:
        _ = sys.stderr.write(f"Skipped {skipped} rows\n")
    result: list[tuple[str, int]] = []
    for student, expenses in students.items():
        result.append(
            (
                student,
                int(median(expenses)),
            )
        )
    result.sort(key=lambda x: (-x[1], x[0]))
    headers = ["student", "median_coffee"]
    return result, headers
