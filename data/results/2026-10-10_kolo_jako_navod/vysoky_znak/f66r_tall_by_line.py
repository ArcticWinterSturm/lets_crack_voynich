"""
Which tall sign every word of the lines of f66r carries (k, t, p, f; set in a bench: ckh, cth, cph, cfh),
line by line, with the sign that stands before the line and the word of the column.

Nothing is merged: raw EVA of the project transcription (label_pages.read()).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import json
import label_pages
from pathlib import Path

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
TALL = ("k", "t", "p", "f")
BENCHED = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}


def main() -> None:
    pack = json.loads(PACK.read_text())
    sign_of = {}
    word_of = {}
    for block in pack["leaf_project"]:
        for line in block["lines"]:
            if line["locus"]:
                sign_of[line["locus"]] = line["sign"]
                word_of[line["locus"]] = block["column_word"]

    page = label_pages.read()["f66r"]
    print("locus     sign  block    k  t  p  f  ck ct cp cf | words with their tall sign")
    total = dict.fromkeys(list(TALL) + list(BENCHED), 0)
    for line in page.lines:
        number = int(line.locus.split(".")[1])
        if not line.kind.startswith("P") or number < 50:
            continue

        counts = dict.fromkeys(list(TALL) + list(BENCHED), 0)
        shown = []
        for word in line.words:
            marks = [glyph for glyph in word if glyph in TALL or glyph in BENCHED]
            for glyph in marks:
                counts[glyph] += 1
                total[glyph] += 1
            shown.append("".join(word) + ("[" + ",".join(marks) + "]" if marks else "[-]"))
        print(
            f"{line.locus:<9} {sign_of.get(line.locus, '?'):<5} {word_of.get(line.locus, '?'):<7} "
            + " ".join(f"{counts[glyph]:>2}" for glyph in list(TALL) + list(BENCHED))
            + " | "
            + " ".join(shown)
        )
    print("total: " + " ".join(f"{glyph}={count}" for glyph, count in total.items()))


if __name__ == "__main__":
    main()
