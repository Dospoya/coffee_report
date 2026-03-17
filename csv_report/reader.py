import csv
import sys
from collections.abc import Generator, Iterable
from pathlib import Path


def read_csv_files(files: Iterable[str]) -> Generator[dict[str, str], None, None]:
    for file in files:
        path = Path(file)
        if not path.exists() or not path.is_file():
            _ = sys.stderr.write(f"File {file} does not exist or is not a file.\n")
            continue
        try:
            with open(path, encoding="utf-8", newline="") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    yield row
        except Exception as e:
            _ = sys.stderr.write(f"Error reading file {file}: {e}\n")
