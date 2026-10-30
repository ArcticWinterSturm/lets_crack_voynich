"""
Compare two runs of the battery: every difference of their analysis_results.toml besides the time of the run, one per
line; exit 1 when there is any (two runs of one setting must give none).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.result compare results/A/analysis_results.toml results/B/analysis_results.toml
"""

import sys
import argparse
from pathlib import Path

from box.result.collector import differences


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    compare = commands.add_parser("compare", help="two analysis_results.toml, everything but the time")
    compare.add_argument("first", type=Path)
    compare.add_argument("second", type=Path)
    args = parser.parse_args()

    found = differences(args.first, args.second)
    for line in found:
        print(line)
    print(f"{len(found)} differences besides the time")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
