"""Command-line interface for LogTidy."""

import sys
import argparse
from pathlib import Path

from .analyzer import analyze


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="logtidy",
        description="Fast log file analyzer with pattern recognition"
    )
    parser.add_argument("logfile", help="Path to log file to analyze")
    parser.add_argument(
        "--pattern",
        help="Filter results by pattern name (error, warning, etc)",
        default=None
    )
    args = parser.parse_args(argv)

    logfile = Path(args.logfile)
    if not logfile.exists():
        print(f"Error: {logfile} not found", file=sys.stderr)
        return 1

    lines = logfile.read_text().splitlines()
    results = analyze(lines)

    if args.pattern:
        matched = results.get(args.pattern, [])
        for line in matched:
            print(line)
    else:
        for pattern_name, matches in results.items():
            if matches:
                print(f"\n[{pattern_name.upper()}] {len(matches)} matches")
                for line in matches[:5]:
                    print(f"  {line}")
                if len(matches) > 5:
                    print(f"  ... and {len(matches) - 5} more")

    return 0


if __name__ == "__main__":
    sys.exit(main())
