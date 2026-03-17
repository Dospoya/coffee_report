from csv_report.cli import configure_argument_parser
from csv_report.median_coffee import median_coffee
from csv_report.output import output_report
from csv_report.reader import read_csv_files

REPORTS_MODE = {"median-coffee": median_coffee}


def main():
    arg_parser = configure_argument_parser(REPORTS_MODE.keys())
    args = arg_parser.parse_args()
    rows = read_csv_files(args.files)
    data, headers = REPORTS_MODE[args.report](rows)
    output_report(data, headers)


if __name__ == "__main__":
    main()
