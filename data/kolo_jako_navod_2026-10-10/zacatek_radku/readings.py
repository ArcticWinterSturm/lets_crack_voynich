"""
The table 'sign before a word x start of the word' looked for on the wheel as it is drawn, under every way of
reading asked for. A reading gives pairs (single sign, first glyph of an item); a pair is a cell when the book
puts that sign before a word with that start (STRICT: the top signs of lines and paragraphs; WIDE: also the
second ones and the plain starts o before k, t, d, y, l, r).

Readings  clock      a single mark and the item after it on the same ring
          second     a single mark and the item two after it
          back       a single mark and the item before it
          ray out    a sign of the row and the item of ring 1 over it (beginning of the item within REACH)
          ray in     a sign of the row and the item of ring 3 / of ring 4 under it
          mirror     the same with the sign of the row taken from the opposite place across the ninth place
          next       a single mark of ring 4 under a place of the row, and the item of ring 3, 4 or 1 under the
                     same place one quarter on; 'across': two quarters on
          spoke      the four rays the inscriptions of the centre point along: neighbours along the ray
Null      the first glyphs of the second members dealt anew among the pairs of the reading (2000 times).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import json
import random
from pathlib import Path
from lines import GLYPHS

PACK = json.loads((Path(__file__).parent.parent.parent / "isolog" / "pack.json").read_text())
REACH = 2.0
STRICT = {("y", "ch"), ("d", "ch"), ("d", "sh"), ("y", "sh"), ("d", "a"), ("s", "o"), ("s", "a"), ("y", "k"), ("y", "t"), ("y", "d"), ("d", "y"), ("p", "ch"), ("p", "o"), ("p", "a"), ("t", "sh"), ("t", "a"), ("t", "o")}
WIDE = STRICT | {("t", "ch"), ("s", "ch"), ("s", "sh"), ("p", "sh"), ("k", "o"), ("k", "ch"), ("k", "sh"), ("o", "k"), ("o", "t"), ("o", "d"), ("o", "y"), ("o", "l"), ("o", "r"), ("t", "e")}
SPOKES = {"aralarar": 57.2, "okeely": 134.6, "ocfhor okear": 225.5, "arkaldy": 327.2}
SINGLE = {"o", "l", "d", "r", "k", "m", "f", "t", "y", "s", "p", "a", "sh"}


def start_of(text: str) -> str:
    if any(ch.isdigit() for ch in text) or text in ("v", "vo", "vs", "x", "r?", "c"):
        return text
    return GLYPHS.findall(text)[0]


def sign_of(text: str) -> str | None:
    glyph = "p" if text == "f" else text
    return glyph if text in SINGLE else None


def beginning(item: dict) -> float:
    span = (item["end"] - item["start"]) % 360
    n = max(len(GLYPHS.findall(item["text"])), 1) if item["kind"] == "word" else 1
    return item["middle"] if item["kind"] == "mark" else (item["start"] + span / (2 * n)) % 360


def apart(a: float, b: float) -> float:
    return abs((a - b + 180) % 360 - 180)


def row_at(angle: float) -> dict | None:
    best = min(PACK["row"], key=lambda r: apart(r["middle"], angle))
    return best if apart(best["middle"], angle) <= REACH else None


def readings() -> dict[str, list[tuple[str, str, str]]]:
    out = {name: [] for name in ("clock", "second", "back", "ray out", "ray in", "mirror", "next", "across", "spoke")}
    for ring in ("ring1", "ring3", "ring4"):
        items = PACK[ring]
        for i, item in enumerate(items):
            sign = sign_of(item["text"]) if item["kind"] == "mark" else None
            if not sign:
                continue
            for name, step in (("clock", 1), ("second", 2), ("back", -1)):
                other = items[(i + step) % len(items)]
                out[name].append((sign, start_of(other["text"]), f"{ring[-1]}: {item['text']} {other['text']}"))
    under = {}
    for ring in ("ring1", "ring3", "ring4"):
        for item in PACK[ring]:
            cell = row_at(beginning(item))
            if not cell:
                continue
            under.setdefault((cell["quarter"], cell["place"]), []).append((ring, item))
            sign = "p" if cell["sign"] in ("f", "p") else cell["sign"]
            mirrored = next(r for r in PACK["row"] if r["quarter"] == cell["quarter"] and r["place"] == 16 - cell["place"])["sign"]
            mirrored = "p" if mirrored in ("f", "p") else mirrored
            name = "ray out" if ring == "ring1" else "ray in"
            if sign in SINGLE:
                out[name].append((sign, start_of(item["text"]), f"{ring[-1]}: {sign} of the row, quarter {cell['quarter'] + 1}, over {item['text']}"))
            if mirrored in SINGLE:
                out["mirror"].append((mirrored, start_of(item["text"]), f"{ring[-1]}: {mirrored} opposite place {cell['place'] + 1}, quarter {cell['quarter'] + 1}, {item['text']}"))
    for (quarter, place), found in under.items():
        for ring, item in found:
            sign = sign_of(item["text"]) if item["kind"] == "mark" and ring == "ring4" else None
            if not sign:
                continue
            for name, step in (("next", 1), ("across", 2)):
                for other_ring, other in under.get(((quarter + step) % 4, place), []):
                    out[name].append((sign, start_of(other["text"]), f"place {place + 1}: {item['text']} of ring 4 in quarter {quarter + 1}, {other['text']} of ring {other_ring[-1]} {step} on"))
    for name, angle in SPOKES.items():
        on_ray = []
        for ring in ("ring4", "ring3", "row", "ring1"):
            for item in PACK[ring]:
                text = item.get("text", item.get("sign"))
                if (angle - item["start"]) % 360 <= (item["end"] - item["start"]) % 360 + 1.0 and (angle - item["start"] + 1.0) % 360 <= (item["end"] - item["start"]) % 360 + 2.0:
                    on_ray.append((ring, text))
        for (ra, a), (rb, b) in list(zip(on_ray, on_ray[1:])) + list(zip(on_ray[1:], on_ray)):
            sign = sign_of(a)
            if sign:
                out["spoke"].append((sign, start_of(b), f"{name} {angle}: {a} ({ra}) then {b} ({rb})"))
    return out


def main() -> None:
    rng = random.Random(13)
    for name, pairs in readings().items():
        for label, cells in (("strict", STRICT), ("wide", WIDE)):
            hits = [where for sign, start, where in pairs if (sign, start) in cells]
            starts = [start for _, start, _ in pairs]
            as_many = 0
            for _ in range(2000):
                rng.shuffle(starts)
                as_many += sum((sign, start) in cells for (sign, _, _), start in zip(pairs, starts)) >= len(hits)
            print(f"{name:<8} {label:<6}: {len(hits)} of {len(pairs)} pairs are cells; second members dealt anew give as many or more in {as_many} of 2000")
            for where in hits:
                print(f"      {where}")
        print()


main()
