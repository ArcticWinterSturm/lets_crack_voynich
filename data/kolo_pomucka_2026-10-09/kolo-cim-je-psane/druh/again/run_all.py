"""
Run every script of the folder above again and say whether its print is the same as the stored one.

Run from data/: PYTHONPATH=../scripts:<folder> uv run --project .. --with quickjs --with cairosvg python <folder>/again/run_all.py > <folder>/again/run_all_run.txt
"""

from __future__ import annotations

import io
import sys
import importlib
import contextlib
from pathlib import Path

HERE = Path(__file__).parent
SCRIPTS = ("a_forms", "b_not_words", "c_kind", "d_contrasts", "e_rates", "f_position", "h_check", "i_transliteration", "j_rings")


def main() -> None:
    for name in SCRIPTS:
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            importlib.import_module(name).main()
        (HERE / f"{name}_run.txt").write_text(printed.getvalue())
        stored = (HERE.parent / f"{name}_run.txt").read_text()
        print(f"{name}: {'the same as stored' if printed.getvalue() == stored else 'DIFFERS from stored'} ({len(printed.getvalue())} characters)", flush=True)
        print(f"{name} done", file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
