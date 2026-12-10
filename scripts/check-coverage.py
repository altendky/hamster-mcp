#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///

"""Validate the coverage.py report used by CI."""

import argparse
from pathlib import Path
from xml.etree import ElementTree


def main() -> None:
    """Fail unless the coverage report contains measured lines."""
    parser = argparse.ArgumentParser(description="Validate a coverage.py XML report.")
    parser.add_argument("report", type=Path)
    path = parser.parse_args().report

    try:
        report = ElementTree.parse(path).getroot()
        lines_covered = int(report.get("lines-covered", "0"))
        lines_valid = int(report.get("lines-valid", "0"))
    except (OSError, ElementTree.ParseError, ValueError) as error:
        raise SystemExit(f"Invalid coverage report {path}: {error}") from error

    if report.tag != "coverage" or not 0 < lines_covered <= lines_valid:
        raise SystemExit(f"Coverage report {path} contains no valid line measurements")


if __name__ == "__main__":
    main()
