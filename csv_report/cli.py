import argparse
from collections.abc import Iterable


def configure_argument_parser(
    available_reports: Iterable[str] | None = None,
) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a CSV report")
    _ = parser.add_argument(
        "-f",
        "--files",
        help="List of files to include in the report",
        nargs="+",
        required=True,
    )
    _ = parser.add_argument(
        "-r",
        "--report",
        default="median-coffee",
        choices=available_reports,
        help="Generate an average rating report",
    )
    return parser
