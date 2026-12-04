"""
The variants beside the gate of stem_walk.py, with no verdict: the loose match of a stem with an item (one starts the
other, at least 2 units) and the places counted over the word items only (marks of one sign skipped), on the three
units of the gate. The same measure, nulls and tables as stem_walk.py; null a and b on fewer wheels.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_beside.py > results/2026-12-04_carrier_stem_walk/beside_run.txt
"""

from __future__ import annotations

import argparse

import stem_walk as walk
import stem_common as stems
from box import sources

BESIDE = (("loose", "all"), ("exact", "words"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--line-draws", type=int, default=200, help="draws of null c")
    args = parser.parse_args()

    whole_b = sources.pages(language="B")
    print(sources.banner(whole_b, list(sources.wheel.glyphs(walk.PLANT_RING))))
    print(
        f"a description beside the gate, no verdict; null a and b {walk.BESIDE_DRAWS} wheels each, null c {args.line_draws} draws, seed {walk.SEED}"
    )
    walk.build_wheels(walk.BESIDE_DRAWS)

    b_text = stems.pages_text("B", whole_b).without(walk.EYE_PICKED)
    units = (
        stems.paper_f66r().without(walk.EYE_PICKED),
        b_text.only("B other lines", first=False),
        b_text.only("B first lines", first=True),
    )
    for match, view in BESIDE:
        for text in units:
            walk.print_table(text, match, view, args.line_draws)


if __name__ == "__main__":
    main()
