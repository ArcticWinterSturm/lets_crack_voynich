"""
The parts of the wheel of f57v among nine classes: is ring 1 still nearest to the rays and ring 3 to the circles
when the paragraphs of hand 4 are offered?

Question   The finder: ring 1 is nearest to the rays of hand 4, rings 3 and 4 to her circles, the centre to the
           labels. Her seven classes hold no paragraphs of hand 4; with them the three rings together are told
           P4 (o7_other_paragraphs.py). What are ring 1, ring 3 and the centre told one by one?
Measure    o7_other_paragraphs.py for the parts ring 1 (30 written words), ring 3 (18) and the centre (9):
           her four readers among nine classes, consecutive and matched pieces, five forms.
Known      The kind told right for the pieces of every class at these sizes, printed by o1_rarity.told.
answer
Null       The matched pieces (opp.py).
Merged     Nothing in the units (wheel_kind.py).
Prediction None written before; added after o7_other_paragraphs.py came out.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o9_parts_nine.py > <this folder>/o9_parts_nine_run.txt
"""

from __future__ import annotations

import o7_other_paragraphs

PARTS = ("ring 1", "ring 3", "centre")


def main() -> None:
    o7_other_paragraphs.PARTS = PARTS
    o7_other_paragraphs.main()


if __name__ == "__main__":
    main()
