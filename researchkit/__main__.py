"""Run CSV examples: python -m researchkit angles|responses input.csv."""

import argparse
import csv
import json
from pathlib import Path

from .analysis import paired_response, summarize_angles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("angles", "responses"))
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_file.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        if args.command == "angles":
            result = summarize_angles([r["time_s"] for r in rows],
                                      [r["angle_deg"] for r in rows])
        else:
            result = paired_response(rows)
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
