"""
On the ray of a sign of the row that the book puts in front of a line or a paragraph (o d y t k f p), does a
ring carry the glyph the book most often writes right behind that sign at the head of a line?

Followers (from table_run.txt, B and B2; the two commonest of each sign): y: ch k t (t added: before t the sign
is y in 93 %), d: a ch sh, o: k l t, t: o ch, k: o ch, p and f: ch o, taken with sh as ch.
A glyph of a word item is placed by its order in the item (equal shares of the ink). A hit: the middle of the
row sign lies inside the stretch of such a glyph (leeway LEEWAY degrees). Counted per ray and ring.
Next to it: every ring turned by a random angle (the row left where it is), TURNS times.

Run: python ray_followers.py   (reads isolog/pack.json)
"""

from __future__ import annotations

import re
import json
import random
from pathlib import Path

PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"
GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|169v|16\d|17\d|r\?|.")
FOLLOW = {"y": {"ch", "sh", "k", "t"}, "d": {"a", "ch", "sh"}, "o": {"k", "l", "t"}, "t": {"o", "ch", "sh"}, "k": {"o", "ch", "sh"}, "p": {"ch", "sh", "o"}, "f": {"ch", "sh", "o"}}
LEEWAY = 0.8
TURNS = 2000


def main() -> None:
    pack = json.loads(PACK.read_text())
    rings = {name: glyph_stretches(pack[name]) for name in ("ring1", "ring3", "ring4")}
    row = [sign for sign in pack["row"] if sign["sign"] in FOLLOW]
    hits = found(row, rings, {name: 0.0 for name in rings})
    print(f"rays of the signs o d y t k f p of the row: {len(row)}; ray and ring pairs: {3 * len(row)}")
    for sign, name, glyph, item in hits:
        print(f"   quarter {sign['quarter'] + 1} {sign['sign']} at {sign['middle']:.1f}: {name} has {glyph} of {item}")
    print(f"hits as drawn: {len(hits)}; rays with a hit: {len({(s['quarter'], s['sign']) for s, *_ in hits})}")
    by_sign = {}
    for sign, *_ in hits:
        by_sign[sign["sign"]] = by_sign.get(sign["sign"], 0) + 1
    print("   by sign:", by_sign)
    rng = random.Random(8)
    dealt = [len(found(row, rings, {name: rng.uniform(0, 360) for name in rings})) for _ in range(TURNS)]
    print(f"rings turned at random: mean {sum(dealt) / TURNS:.1f} hits; as many or more in {sum(d >= len(hits) for d in dealt)} of {TURNS}")


def glyph_stretches(items: list[dict]) -> list[tuple[float, float, str, str]]:
    out = []
    for item in items:
        glyphs = GLYPHS.findall(item["text"])
        span = (item["end"] - item["start"]) % 360
        for number, glyph in enumerate(glyphs):
            out.append(((item["start"] + span * number / len(glyphs)) % 360, span / len(glyphs), glyph, item["text"]))
    return out


def found(row, rings, turn):
    hits = []
    for sign in row:
        for name, stretches in rings.items():
            for start, width, glyph, item in stretches:
                if glyph in FOLLOW[sign["sign"]] and (sign["middle"] - (start + turn[name]) + LEEWAY) % 360 <= width + 2 * LEEWAY:
                    hits.append((sign, name, glyph, item))
    return hits


if __name__ == "__main__":
    main()
