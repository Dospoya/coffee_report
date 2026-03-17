import pytest

from csv_report.reader import read_csv_files


def test_reader_warns_and_yields_nothing_for_missing_files(
    capsys: pytest.CaptureFixture[str],
):
    rows = list(read_csv_files(["definitely_missing.csv"]))
    captured = capsys.readouterr()
    assert rows == []
    assert "does not exist or is not a file" in captured.err
    assert captured.err.endswith("\n")
