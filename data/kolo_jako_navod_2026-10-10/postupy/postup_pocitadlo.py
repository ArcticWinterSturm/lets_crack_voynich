"""
Hand run of the procedure "counter" (the finger goes one item of a word ring per word; the item under it gives
the number of curves and the form of the tall sign).

For every line of f66r: word by word the dials a word shows (curves: e is one, a bench two, a tall sign set in a
bench two; the tall sign and its loops: k and f one loop, t and p two; the strokes of an a-sign) and what is left
when the start and the dials are taken off (the kind of head and the tail). Under the line the steps of the count
from word to word. Then the same for the word rings of the wheel, so that the two can be laid side by side.

Lines of the leaf are those of isolog/pack.json (the reading of the project). Nothing is tested.

Run: python3 postup_pocitadlo.py > postup_pocitadlo_run.txt
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "sev_zbytek"))

import kolo  # noqa: E402
import seamlib as s  # noqa: E402

GLYPHS = re.compile(r"ckh|cth|cph|cfh|ch|sh|i+|.")
CURVES = {"e": 1, "ch": 2, "sh": 2, "ckh": 2, "cth": 2, "cph": 2, "cfh": 2}
LOOPS = {"k": 1, "f": 1, "t": 2, "p": 2, "ckh": 1, "cfh": 1, "cth": 2, "cph": 2}
TALL = "ktpf"


def dials(word: str) -> dict:
    glyphs = GLYPHS.findall(word)
    merged = s.glyphs(word)
    start, _ = s.shape(merged)
    tall = [glyph for glyph in glyphs if glyph in LOOPS]
    strokes = [len(glyph) for glyph in glyphs if glyph.startswith("i")]
    head = "".join("K" if glyph in TALL else "B" if glyph in ("ch", "sh") else "KB" if glyph in LOOPS else "" for glyph in glyphs)
    tail = re.sub(r"^.*?(?=(a|o)?(i*)[nrlmsdy]*$)", "", "".join(glyph for glyph in glyphs if glyph not in LOOPS and glyph not in ("ch", "sh", "e")))
    return {
        "word": word,
        "start": "" if start == "nic" else start,
        "curves": sum(CURVES.get(glyph, 0) for glyph in glyphs),
        "tall": "".join(tall),
        "loops": "".join(str(LOOPS[glyph]) for glyph in tall),
        "strokes": "".join(str(count) for count in strokes),
        "head": head or "-",
        "tail": tail or "-",
    }


def steps(counts: list[int]) -> str:
    said = []
    for before, after in zip(counts, counts[1:]):
        said.append("=" if after == before else "+1" if after - before == 1 else "-1" if before - after == 1 else "up" if after > before else "dn")
    return " ".join(said)


def shown(words: list[str]) -> list[str]:
    found = [dials(word) for word in words]
    lines = ["    " + "  ".join(f"{one['word']}" for one in found)]
    lines.append("    curves  " + " ".join(str(one["curves"]) for one in found) + "     steps: " + steps([one["curves"] for one in found]))
    lines.append("    tall    " + " ".join(one["tall"] or "." for one in found) + "     loops: " + " ".join(one["loops"] or "." for one in found))
    lines.append("    head    " + " ".join(one["head"] for one in found) + "     tail: " + " ".join(one["tail"] for one in found))
    return lines


def main() -> None:
    pack = kolo.pack()
    print("LEAF f66r, line by line (sign before the line, locus)\n")
    for block in pack["leaf_project"]:
        for line in block["lines"]:
            if not line["words"]:
                continue

            print(f"  {line['sign']:>4} {line['locus']}  (column word {block['column_word']})")
            print("\n".join(shown(line["words"])) + "\n")

    print("WHEEL, the word rings clockwise from the bar (marks in brackets are passed over)\n")
    for name in ("ring1", "ring3", "ring4"):
        words = [item.text for item in kolo.ring(name) if item.kind == "word"]
        print(f"  {name}")
        print("\n".join(shown(words)) + "\n")


if __name__ == "__main__":
    main()
