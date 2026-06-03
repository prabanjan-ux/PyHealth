import argparse

from pyhealth.scanner import scan
from pyhealth.html_reporter import generate_html
from pyhealth.json_reporter import generate_json


def main():

    parser = argparse.ArgumentParser(
        prog="pyhealth",
        description="Python Dependency Health Analyzer"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="PyHealth 0.1.0"
    )

    parser.add_argument(
        "--html",
        nargs="?",
        const="report.html",
        help="Generate HTML report"
    )

    parser.add_argument(
        "--json",
        nargs="?",
        const="report.json",
        help="Generate JSON report"
    )

    parser.add_argument(
        "command",
        choices=["scan"],
        help="Command to execute"
    )

    parser.add_argument(
        "file",
        help="Path to requirements.txt"
    )

    args = parser.parse_args()

    if args.command == "scan":

        results = scan(
            args.file,
            display=True
        )

        if args.html:
            generate_html(
                results,
                args.html
            )

        if args.json:
            generate_json(
                results,
                args.json
            )


if __name__ == "__main__":
    main()