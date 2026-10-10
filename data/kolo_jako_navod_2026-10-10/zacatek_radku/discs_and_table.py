"""
The table 'sign before a word x start of the word' looked for on two discs turned against each other.

Outer disc: the row (ring 2). Inner disc: ring 3 and ring 4, turned together by rho (clockwise, steps of half a
degree). For every item of the inner disc the sign of the row that stands over its beginning (a single sign:
over its middle; a word: over its first glyph), within REACH degrees. The pair (sign of the row, first glyph
of the item) is a cell of the table when the book puts that sign before a word with that start: the cells are
the top signs of the first words of lines and of paragraphs before each second glyph (CELLS, read off
table_from_text_run.txt and wheel_words_as_line_starts_run.txt). Counted for every rho; the drawn position is
rho = 0. Then the same with the items of the inner disc dealt anew over their places (the best position of each
dealing), so that a high count can be read against what any stock of these signs gives.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import json
import random
import numpy as np
from pathlib import Path
from lines import GLYPHS

PACK = json.loads((Path(__file__).parent.parent.parent / "isolog" / "pack.json").read_text())
REACH = 2.0
STRICT = {("y", "ch"), ("d", "ch"), ("d", "sh"), ("y", "sh"), ("d", "a"), ("y", "k"), ("y", "t"), ("y", "d"), ("d", "y"), ("p", "ch"), ("p", "o"), ("p", "a"), ("t", "sh"), ("t", "a"), ("t", "o")}
WIDE = STRICT | {("t", "ch"), ("p", "sh"), ("k", "o"), ("k", "ch"), ("k", "sh"), ("o", "k"), ("o", "t"), ("o", "d"), ("o", "y"), ("o", "l"), ("o", "r"), ("t", "e")}


def first_glyph(text: str, bench: bool) -> str:
    if text == "c":
        return "ch" if bench else "c"
    if any(ch.isdigit() for ch in text) or text in ("v", "vo", "x", "r?"):
        return text
    return GLYPHS.findall(text)[0]


def anchors(bench: bool) -> list[tuple[str, str, str, float]]:
    out = []
    for ring in ("ring3", "ring4"):
        for item in PACK[ring]:
            span = (item["end"] - item["start"]) % 360
            n = max(len(GLYPHS.findall(item["text"])), 1) if item["kind"] == "word" else 1
            angle = item["middle"] if item["kind"] == "mark" else (item["start"] + span / (2 * n)) % 360
            out.append((ring, item["text"], first_glyph(item["text"], bench), angle))
    return out


def over_table() -> list[str | None]:
    """
    For every half degree the sign of the row standing there (its middle within REACH), or None.
    """
    table = []
    for k in range(720):
        angle = k / 2
        best = min(PACK["row"], key=lambda r: abs((r["middle"] - angle + 180) % 360 - 180))
        near = abs((best["middle"] - angle + 180) % 360 - 180) <= REACH
        table.append(("p" if best["sign"] in ("f", "p") else best["sign"]) if near else None)
    return table


OVER = over_table()


def hits_of(items, cells) -> np.ndarray:
    """
    One row for an item, one column for a position of the inner disc: is the pair a cell of the table?
    """
    out = np.zeros((len(items), 720), dtype=bool)
    for i, (_, _, start, angle) in enumerate(items):
        base = int(round(angle * 2))
        for r in range(720):
            sign = OVER[(base + r) % 720]
            out[i, r] = sign is not None and (sign, start) in cells
    return out


def cells_at(rho: float, items, cells) -> list[str]:
    found = []
    for ring, text, start, angle in items:
        sign = OVER[(int(round(angle * 2)) + int(round(rho * 2))) % 720]
        if sign and (sign, start) in cells:
            found.append(f"{sign}|{text}")
    return found


def scan(items, cells) -> list[tuple[int, float]]:
    totals = hits_of(items, cells).sum(axis=0)
    return [(int(totals[r]), r / 2) for r in range(720)]


def best_dealt(items, cells, rng, times: int) -> list[int]:
    """
    The best position of the disc for the same items dealt anew over the places of their ring.
    """
    starts = sorted({i[2] for i in items})
    by_start = {}
    for start in starts:
        by_start[start] = np.array([[OVER[k] is not None and (OVER[k], start) in cells for k in range(720)]], dtype=bool)[0]
    tops = []
    for _ in range(times):
        total = np.zeros(720, dtype=int)
        for ring in ("ring3", "ring4"):
            own = [i for i in items if i[0] == ring]
            dealt = [i[2] for i in own]
            rng.shuffle(dealt)
            for start, item in zip(dealt, own):
                total += np.roll(by_start[start], -int(round(item[3] * 2)))
        tops.append(int(total.max()))
    return sorted(tops)


def main() -> None:
    rng = random.Random(7)
    for bench in (True, False):
        items = anchors(bench)
        for name, cells in (("strict cells", STRICT), ("wide cells", WIDE)):
            scores = scan(items, cells)
            drawn = scores[0][0]
            ranked = sorted(scores, reverse=True)
            top = ranked[0][0]
            print(f"\nc of ring 4 read as a bench: {bench}; {name} ({len(cells)})")
            print(f"  drawn position: {drawn} cells: {' '.join(cells_at(0, items, cells))}; positions with as many or more: {sum(s >= drawn for s, _ in scores)} of 720")
            print(f"  best: {top} cells at rho = " + ", ".join(f"{rho:g}" for s, rho in sorted(ranked[:14], key=lambda x: x[1]) if s == top))
            for s, rho in sorted(ranked[:6], key=lambda x: -x[0])[:3]:
                print(f"    rho {rho:g}: {' '.join(cells_at(rho, items, cells))}")
            for rho in (74.5, 107.8, 244.5, 22.5, 89.0, 63.5):
                print(f"    rho {rho:g}: {len(cells_at(rho, items, cells))} cells: {' '.join(cells_at(rho, items, cells))}")
            tops = best_dealt(items, cells, rng, 300)
            print(f"  items dealt anew over the places of their ring, best position of each of 300 dealings: median {tops[150]}, 95th {tops[285]}, max {tops[-1]}; as good as the real best or better: {sum(t >= top for t in tops)} of 300")


main()
