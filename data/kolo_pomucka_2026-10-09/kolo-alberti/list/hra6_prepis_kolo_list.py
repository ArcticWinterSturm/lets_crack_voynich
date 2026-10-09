"""
Play 6, nothing measured against chance: the forms a word of the wheel takes on the leaf f66r, and what
goes with the change.

Pairs     Every word of the leaf that is an item of rings 1, 3 or 4 of the wheel once both are merged (q
          before o dropped, k/t, p/f, ch/sh one sign, runs of e and i one glyph, edy read as ey; items of
          three glyphs and more). Printed by item: the forms on the leaf with the line, the sign of the
          line and the word of the column.
Q         For the items that begin with o: does the form on the leaf carry q, and does the word before it
          in the line end in y?
Numbered  The first word of every line, with the lines whose sign is a numbered one marked.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
import hra2_kde_lezi_radek as play2
from collections import Counter, defaultdict

NUMBERED = {"169", "172"}


def main() -> None:
    wheel = listlib.build()
    stock = defaultdict(set)
    for ring, item, shape in play2.items_of(wheel):
        stock[shape].add(item.text)
    forms = defaultdict(list)
    q_table = Counter()
    q_told = []
    for line in listlib.leaf():
        before = None
        for place, word in enumerate(line.words):
            for piece in word.split(","):
                shape = play2.merged(piece)
                if shape in stock:
                    for item in sorted(stock[shape]):
                        forms[item].append(f"{piece} (line {line.number}, sign {line.sign}, {line.column})")
                    if any(item.startswith("o") for item in stock[shape]) and before is not None:
                        has_q, after_y = piece.startswith("q"), before.endswith("y")
                        q_table[(has_q, after_y)] += 1
                        q_told.append(f"  line {line.number:>2} {before:>10} | {piece:<10} {'q' if has_q else '-'} {'after y' if after_y else ''}")
                before = piece
    print("== forms of the items of the wheel on the leaf ==")
    for item in sorted(forms, key=lambda name: -len(forms[name])):
        print(f"{item}: {len(forms[item])}")
        for form in forms[item]:
            print(f"    {form}")
    print("\n== items that begin with o: q on the leaf, and the word before ==")
    print("\n".join(q_told))
    print(f"\nwith q after a word in y: {q_table[(True, True)]}; with q after another word: {q_table[(True, False)]}")
    print(f"without q after a word in y: {q_table[(False, True)]}; without q after another word: {q_table[(False, False)]}")

    print("\n== first word of every line ==")
    aii = 0
    for line in listlib.leaf():
        first = line.words[0].split(",")[0]
        marked = "aii" in first or first.endswith("air")
        aii += marked
        print(f"  line {line.number:>2} sign {line.sign:<4} {'NUMBERED' if line.sign in NUMBERED else '':<9} {first:<12} {'-aii-/-air' if marked else ''}")
    print(f"lines whose first word has aii or ends in air: {aii} of 32")


if __name__ == "__main__":
    main()
