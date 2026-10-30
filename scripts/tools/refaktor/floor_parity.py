"""
Parity of a floor's printout across a refactor of its code (phase 2: box.score.floor).

The floors refuse a checkpoint read under other sources than the current ones (box.sources.fingerprint hashes the
reading layer byte by byte, so phase 1b of 30 Oct changed it and every older checkpoint is refused). To compare the
floor before and after a refactor on the checkpoints that exist, `run` pins the fingerprint to the sources recorded
in one of the checkpoints, in this process only, and runs the floor script as __main__. `compare` then reads two
printouts line by line and ignores only what differs by construction: the time and sha lines of the floor's own
registration (rule sha256, registered at, script and measure sha256, the module of the measure when it moved)
and the run time of the last line.

Run from data/:
  PYTHONPATH=../scripts python3 -m tools.refaktor.floor_parity run --pin-from <checkpoint> <floor script> [args ...] > after.txt
  PYTHONPATH=../scripts python3 -m tools.refaktor.floor_parity compare before.txt after.txt
"""

from __future__ import annotations

import re
import sys
import json
import runpy
import argparse
from pathlib import Path

from box import sources

IGNORED = (
    re.compile(r"^registered \S+ before any measurement; rule sha256 [0-9a-f]{64}$"),
    re.compile(r'^ "(script|measure) sha256": "[0-9a-f]{64}",$'),
    re.compile(r'^ "measure": "[\w.]+",$'),
    re.compile(r"^  rule sha256 [0-9a-f]{64}, registered \S+; \d+ rows, \d+ s$"),
)


def main() -> None:
    args = parse_args()
    if args.command == "run":
        run_pinned(Path(args.pin_from), args.script, args.args)
        return

    same, differ = compare(Path(args.before).read_text().splitlines(), Path(args.after).read_text().splitlines())
    print(f"lines equal {same}, ignored by construction {len(IGNORED)} kinds, differing {len(differ)}")
    for before, after in differ[: args.show]:
        print(f"- {before}\n+ {after}")
    if differ:
        sys.exit(1)


def run_pinned(checkpoint: Path, script: str, script_args: list[str]) -> None:
    """
    Run a floor script with box.sources.fingerprint pinned to the sources recorded in `checkpoint`.

    Raises:
        ValueError: The checkpoint records no sources.
    """
    recorded = json.loads(checkpoint.read_text()).get("sources")
    if recorded is None:
        raise ValueError(f"{checkpoint}: no sources recorded, nothing to pin")

    sources.fingerprint = lambda alphabet=sources.CANON: dict(recorded)
    sys.argv = [script, *script_args]
    runpy.run_path(script, run_name="__main__")


def compare(before: list[str], after: list[str]) -> tuple[int, list[tuple[str, str]]]:
    """Equal lines and the differing pairs, the ignored lines left out; a missing line pairs with ''."""
    kept_before = [line for line in before if not ignored(line)]
    kept_after = [line for line in after if not ignored(line)]
    same = 0
    differ = []
    for i in range(max(len(kept_before), len(kept_after))):
        a = kept_before[i] if i < len(kept_before) else ""
        b = kept_after[i] if i < len(kept_after) else ""
        if a == b:
            same += 1
            continue
        differ.append((a, b))
    return same, differ


def ignored(line: str) -> bool:
    return any(pattern.match(line) for pattern in IGNORED)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="run a floor script with the fingerprint pinned to a checkpoint's sources")
    run.add_argument("--pin-from", required=True, help="a checkpoint whose recorded sources are pinned")
    run.add_argument("script")
    run.add_argument("args", nargs=argparse.REMAINDER)
    check = commands.add_parser("compare", help="compare two printouts but for the registration's time and sha lines")
    check.add_argument("before")
    check.add_argument("after")
    check.add_argument("--show", type=int, default=20, help="differing pairs to print")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
