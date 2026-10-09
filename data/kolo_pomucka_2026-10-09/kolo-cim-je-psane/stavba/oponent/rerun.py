"""
Do the scripts of the finder give the same prints when they are run again?

Question  Are the numbers of the report the numbers the scripts print today (the corpus table and the reading
          of the wheel may have changed under the hands of another session)?
Measure   Every script of the finder's folder is run again in one process after another, its print kept
          here as rerun_<name>.txt and compared with the finder's <name>_run.txt line by line.
Null      None: the scripts have fixed seeds, so every line must be the same.
Control   None; a line that differs is printed with both versions.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/rerun.py > <this folder>/rerun_run.txt
"""

from __future__ import annotations

import sys
import time
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINDER = HERE.parent
SCRIPTS = ("material_check", "structure", "places", "pairs", "line_edges", "endings_at_edges")
SHOWN = 6


def main() -> None:
    for name in SCRIPTS:
        started = time.time()
        printed = subprocess.run([sys.executable, str(FINDER / f"{name}.py")], capture_output=True, text=True, check=False)
        (HERE / f"rerun_{name}.txt").write_text(printed.stdout)
        mine = printed.stdout.splitlines()
        hers = (FINDER / f"{name}_run.txt").read_text().splitlines()
        differing = [(at, old, new) for at, (old, new) in enumerate(zip(hers, mine), start=1) if old != new]
        print(f"{name}: {time.time() - started:.0f} s, return code {printed.returncode}, lines {len(mine)} (finder {len(hers)}), differing {len(differing)}")
        for at, old, new in differing[:SHOWN]:
            print(f"  line {at}\n    finder: {old[:200]}\n    rerun:  {new[:200]}")
        if printed.stderr.strip():
            print(f"  stderr: {printed.stderr.strip()[-400:]}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
