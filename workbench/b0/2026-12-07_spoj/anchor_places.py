"""
How many places of the row of seventeen do the anchors of the words really stand on, and how full are they?

Question  the readers of this folder and of the anchor and shift reader of 7 Dec 2026 take the place of one sign of
          the stem on the row of ring 2 as the place of the word. How many of the seventeen places are in use under
          every rule, what share of the words stands on each, and how many words does each variant of the anchor
          (spoj_more, Variant) move?
Measure   per stretch and rule: the places in use with the share of the words on each, the share of bare stems and
          the entropy of the anchors (bits; 17 even places would be 4.09). Per variant the share of words whose
          anchor is another than under the plain rule. Beside: the share of words ending `e o d y`, the share whose
          anchor moves when that `o` is taken out before the stem is cut (the axis `merge` of the readers of 5 and
          7 Dec), and the first words of paragraphs that open with a tall sign.
Null      none: a description.
Control   none.
Merged    what the stem N4 merges.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/anchor_places.py > results/2026-12-07_anchor_over_words/anchor_places_run.txt
"""

from __future__ import annotations

import numpy as np

import spoj_text
import spoj_more as more
import spoj_common as spoj
from box import sources
from box.battery import stem_runs
from box.battery import edit_digits

STRETCHES = (("hand 2", 12), ("hand 3", 12), ("f57r+f66r", 2))
NAMES = {spoj.BARE_PARAM: "bare", **{param: sign for sign, param in more.OWN_PARAMS.items()}}


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    row = [item.text for item in sources.wheel.row()[: spoj.PLACES]]
    print("the row of ring 2, places 1 to 17: " + " ".join(row) + "\n")
    for unit, pages in STRETCHES:
        text = spoj_text.manuscript(unit, pages)
        print(f"== {text.name}: {len(text)} words")
        for rule in stem_runs.RULES:
            plain = more.anchor_ids(text, more.Axis("A", rule))
            print(f"{rule:<5} {described(plain, row)}")
            for variant in more.VARIANTS:
                axis = more.Axis("A", rule, variant=variant)
                moved = more.anchor_ids(more.varied(text, variant), axis)
                print(
                    f"      variant {variant:<12} moves {float((moved != plain).mean()):.3f} of the words; {described(moved, row)}"
                )
            print(f"      taking the inserted `o` out moves {merge_moves(text, rule):.3f} of the words")
        units = [more.units_by_written()[written] for written in text.written]
        ending = sum(one[-4:] == ("e", "o", "d", "y") for one in units) / len(text)
        opens = np.flatnonzero(np.diff(text.paragraph, prepend=-1))
        tall = [text.written[at] for at in opens if len(units[at]) > 1 and units[at][0] in edit_digits.TALL]
        print(
            f"words ending `e o d y`: {ending:.3f}; first words of paragraphs {len(opens)}, opening with a tall sign {len(tall)}: {' '.join(tall[:10])}\n"
        )


def described(ids: np.ndarray, row: list[str]) -> str:
    """The places in use by falling share, the share of bare stems and the entropy of the anchors."""
    values, counts = np.unique(ids, return_counts=True)
    share = counts / counts.sum()
    places = [(value, part) for value, part in zip(values, share) if value < spoj.PLACES]
    words = " ".join(f"{row[value]} {part:.3f}" for value, part in sorted(places, key=lambda one: -one[1]))
    others = " ".join(f"{NAMES[value]} {part:.3f}" for value, part in zip(values, share) if value >= spoj.PLACES)
    bits = float(-(share * np.log2(share)).sum())
    return f"{len(places)} places in use, {bits:.2f} bits: {words} | {others}"


def merge_moves(text: spoj_text.Text, rule: str) -> float:
    moved = 0
    for written in text.written:
        units = more.units_by_written()[written]
        merged = (*units[:-3], "d", "y") if units[-4:] == ("e", "o", "d", "y") else units
        moved += stem_runs.anchor(edit_digits.stem(units), rule) != stem_runs.anchor(edit_digits.stem(merged), rule)
    return moved / len(text)


if __name__ == "__main__":
    main()
