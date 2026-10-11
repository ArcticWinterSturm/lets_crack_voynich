"""
The lines of the book that begin with p or f and do not open a paragraph: which they are and what they end
in (follow-up of b_kniha.py).

Deal     The closed ends dealt anew among the lines of the same page and the same place in the paragraph
         (first, last, other), DEALS times: how often as many of the looked-at lines come out closed.
         Kept fixed: the number of closed lines of every page and place; the signs before the lines.
Closed   REPORT (m, g, ls, ly, ry) and PROJECT (m, ly, ry).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import corpus
from lines import GLYPHS
from collections import defaultdict

LEFT_OUT = ("f66r", "f49v")
DEALS = 5000
RULES = {
    "REPORT": lambda word: word.endswith(("m", "g", "ls", "ly", "ry")),
    "PROJECT": lambda word: word.endswith(("m", "ly", "ry")),
}


def main() -> None:
    lines: dict[tuple[str, str], list] = defaultdict(list)
    for token in corpus.tokens():
        if token.kind == "P" and token.page not in LEFT_OUT:
            lines[(token.page, token.locus)].append(token)
    rows = []
    for (page, locus), tokens in lines.items():
        tokens.sort(key=lambda token: token.place)
        if len(tokens) < 2:
            continue
        first, last = tokens[0], tokens[-1]
        where = "first" if first.opens else "last" if first.closes else "other"
        rows.append({"page": page, "locus": int(locus), "hand": first.hand, "where": where, "letter": first.letter, "glyph": GLYPHS.findall(first.written)[0], "first": first.written, "last": last.written, "words": len(tokens), "broken": first.broken})
    by_place = {(row["page"], row["locus"]): row for row in rows}

    print("=== lines that begin with p or f and do not open a paragraph ===")
    for row in rows:
        if row["glyph"] in ("p", "f") and row["where"] != "first":
            before = by_place.get((row["page"], row["locus"] - 1))
            said = f"line before: {before['words']} words, ends {before['last']}, {before['where']}" if before else "no line before in the table"
            print(f"  hand {row['hand']} {row['page']}.{row['locus']:<3} {row['where']:5} sign {row['letter']:4} {row['words']:2} words  {row['first']:12} ... {row['last']:12} {'CLOSED' if RULES['REPORT'](row['last']) else 'open  '}   {said}")

    rng = random.Random(7)
    looks = {
        "first glyph p or f, not a first line": lambda row: row["glyph"] in ("p", "f") and row["where"] != "first",
        "sign p taken off a line (L:p)": lambda row: row["letter"] == "L:p",
        "first glyph y": lambda row: row["glyph"] == "y",
        "sign y taken off a line (L:y)": lambda row: row["letter"] == "L:y",
        "first glyph y or p or f, not a first line": lambda row: row["glyph"] in ("y", "p", "f") and row["where"] != "first",
        "first glyph p or f, first line": lambda row: row["glyph"] in ("p", "f") and row["where"] == "first",
    }
    for rule_name, rule in RULES.items():
        print(f"\n=== closed as {rule_name}: dealt inside the page and the place in the paragraph, {DEALS} deals ===")
        for hands in ("1", "2", "3", "123"):
            chosen = [row for row in rows if row["hand"] in hands]
            cells: dict[tuple, list[int]] = defaultdict(list)
            for at, row in enumerate(chosen):
                cells[(row["page"], row["where"])].append(at)
            hits = [rule(row["last"]) for row in chosen]
            for name, test in looks.items():
                looked = [at for at, row in enumerate(chosen) if test(row)]
                real = sum(hits[at] for at in looked)
                counts = []
                for _ in range(DEALS):
                    dealt = hits[:]
                    for where in cells.values():
                        part = [hits[at] for at in where]
                        rng.shuffle(part)
                        for at, hit in zip(where, part):
                            dealt[at] = hit
                    counts.append(sum(dealt[at] for at in looked))
                mean = sum(counts) / DEALS
                print(f"  hands {hands:3} {name:44} {real:3} of {len(looked):3}; dealt mean {mean:5.1f}; as many or more in {sum(c >= real for c in counts):4} of {DEALS}; as few or fewer in {sum(c <= real for c in counts):4}")


if __name__ == "__main__":
    main()
