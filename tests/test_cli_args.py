import pytest

from csv_report.cli import configure_argument_parser


def test_cli_missing_required_files_triggers_systemexit():
    parser = configure_argument_parser(available_reports=["median-coffee"])
    with pytest.raises(SystemExit) as exc:
        _ = parser.parse_args(["--report", "median-coffee"])
    assert exc.value.code == 2


def test_cli_unknown_report_rejected_by_choices():
    parser = configure_argument_parser(available_reports=["median-coffee"])
    with pytest.raises(SystemExit) as exc:
        _ = parser.parse_args(["--files", "a.csv", "--report", "unknown-report"])
    assert exc.value.code == 2
