"""
Hand run of the procedure "row as the measure of the line" on the two leaves with a column of signs.

For every line of f66r (isolog/pack.json, the pairing of signs and lines of the project) and of f49v (the
transliteration): the sign before the line, its place on the row of seventeen, the step from the sign of the line
before, the first word with the sign it carries in front, and the last word with its closing form if it has one.
A closing form is a last word in -m or -g, in y after l or r, or in -ls (the forms the line-end agent measured).
Then the count: lines with a closing form by the place of their sign.

The sign 195 of f66r is taken as 172 (RemoteFox), the sign read 169 on f66r as place 10, e of f49v as c
(place 16), @192 as place 12, @140 (the open curl) as place 17 with a question mark, f and p as place 9.
Nothing is tested; it is a list to look at.

Run: python3 postup_mira.py > postup_mira_run.txt
"""

from __future__ import annotations

import re
import sys
from math import comb
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

import kolo  # noqa: E402

REPO = Path("/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich")
PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "169": 10, "t": 11, "192": 12, "170": 13, "171": 14, "y": 15, "c": 16, "e": 16, "172": 17, "195": 17, "140": 17}
CLOSING = re.compile(r"(m|g|ly|ry|ls)$")
LOCUS = re.compile(r"^<(f49v\.\d+),[^>]*>\s+(.*)$")
END_PLACES = {15, 16, 17}
MIDDLE = {9}


def clean(text: str) -> list[str]:
    text = re.sub(r"<[^>]*>", " ", text)
    text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
    text = re.sub(r"@(\d+);", r"\1", text)
    text = re.sub(r"\{[^}]*\}", "?", text)
    return [word for word in re.split(r"[.,\s]+", text) if word]


def f49v() -> list[tuple[str, str, list[str]]]:
    lines, sign = [], None
    for raw in (REPO / "data" / "ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        found = LOCUS.match(raw)
        if not found:
            continue

        words = clean(found.group(2))
        if "L0" in raw.split(">")[0]:
            sign = words[0]
            continue

        lines.append((sign or "-", found.group(1), words))
        sign = None
    return lines


def f66r() -> list[tuple[str, str, list[str]]]:
    return [(line["sign"], line["locus"], line["words"]) for block in kolo.pack()["leaf_project"] for line in block["lines"] if line["words"]]


def shown(name: str, lines: list[tuple[str, str, list[str]]]) -> dict[str, list[int]]:
    print(f"{name}\n")
    print(f"  {'sign':>5} {'place':>5} {'step':>5}  {'locus':10} {'first word':14} {'last word':14} closing")
    tally = {"end of the row (15 to 17)": [0, 0], "middle (9)": [0, 0], "other places": [0, 0], "not on the row": [0, 0]}
    before = None
    for sign, locus, words in lines:
        place = PLACE.get(sign)
        step = "" if place is None or before is None else f"{(place - before) % 17:+d}"
        closing = CLOSING.search(words[-1])
        where = "not on the row" if place is None else "end of the row (15 to 17)" if place in END_PLACES else "middle (9)" if place in MIDDLE else "other places"
        tally[where][0] += 1
        tally[where][1] += bool(closing)
        print(f"  {sign:>5} {place or '-':>5} {step:>5}  {locus:10} {words[0]:14} {words[-1]:14} {'-' + closing.group(1) if closing else ''}")
        before = place if place is not None else before
    print()
    for where, (count, closed) in tally.items():
        print(f"  sign at {where}: {closed} lines with a closing form of {count}")
    print()
    return tally


def main() -> None:
    both = [shown("LEAF f66r", f66r()), shown("LEAF f49v", f49v())]
    print("BOTH LEAVES\n")
    lines = closings = marked = marked_closed = 0
    for where in both[0]:
        count = sum(tally[where][0] for tally in both)
        closed = sum(tally[where][1] for tally in both)
        print(f"  sign at {where}: {closed} lines with a closing form of {count}")
        lines += count
        closings += closed
        if where in ("end of the row (15 to 17)", "middle (9)"):
            marked += count
            marked_closed += closed
    print(f"\n  beside the find: {closings} closing forms dealt among the {lines} lines without regard to the sign fall all on the")
    print(f"  {marked} lines with a sign at places 15 to 17 or 9 in {comb(marked, closings) / comb(lines, closings):.6f} of deals")
    print("  (f66r.50 okedals counts as -ls; f49v.38 qok[g:d] as -g, on the scan it looks like d; without the two")
    print(f"  doubted lines {closings - 2} closing forms: {comb(marked, closings - 2) / comb(lines, closings - 2):.6f}; the group of places was named partly after looking)")


if __name__ == "__main__":
    main()
