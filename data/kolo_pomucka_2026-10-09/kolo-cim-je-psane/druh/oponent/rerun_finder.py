"""
Run the nine measuring scripts of the finder (folder above) once more and say whether each print is the same
as the one she stored.

Question  Do the numbers of her report come out of her code again, on this machine, by another process?
Measure   The print of every script, character by character, against <folder above>/<script>_run.txt.
Null      None; a script with a fixed seed must print the same.
Control   The prints are kept here (rerun/<script>_run.txt), so that a difference can be read.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/rerun_finder.py > <this folder>/rerun_finder_run.txt
"""

from __future__ import annotations

import io
import sys
import time
import importlib
import contextlib
from pathlib import Path

HERE = Path(__file__).parent
FINDER = HERE.parent
KEPT = HERE / "rerun"
SCRIPTS = ("a_forms", "h_check", "i_transliteration", "j_rings", "b_not_words", "c_kind", "d_contrasts", "e_rates", "f_position")


def main() -> None:
    KEPT.mkdir(exist_ok=True)
    for name in SCRIPTS:
        started = time.time()
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            importlib.import_module(name).main()

        (KEPT / f"{name}_run.txt").write_text(printed.getvalue())
        stored = (FINDER / f"{name}_run.txt").read_text()
        same = "the same as stored" if printed.getvalue() == stored else "DIFFERS from stored"
        print(f"{name}: {same} ({len(printed.getvalue())} characters, {time.time() - started:.0f} s)", flush=True)
        print(f"{name} done", file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
