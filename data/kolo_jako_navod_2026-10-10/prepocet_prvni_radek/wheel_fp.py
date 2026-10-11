"""
Second count of the wheel side of hypothesis 0 of the report prvni_radek: every item of rings 1, 3, 4 that
holds f or p, with the quarter of the row over it; every tall sign of every word with the glyph behind it;
every word that begins with a bench. Items and angles from the pack (the project's reading with angles);
the place of a glyph inside an item is estimated from the order of its glyphs, as the project does.
"""

from __future__ import annotations

import math
import random
import itertools
from base import pack
from base import TALL
from base import BENCH
from base import glyphs
from base import BENCHED
from collections import Counter

CENTRE_WORDS = ("otodaram", "oparairdly", "olkeedal", "otardaly", "arkaldy", "aralarar", "okeely", "ocfhor", "okear")


def quarter_at(angle: float, starts: list[float]) -> int:
    for number in range(4):
        start, end = starts[number], starts[(number + 1) % 4]
        if (angle - start) % 360 < (end - start) % 360:
            return number + 1
    raise ValueError(angle)


def glyph_span(item: dict, place: int, count: int) -> tuple[float, float]:
    width = (item["end"] - item["start"]) % 360
    return (item["start"] + width * place / count) % 360, (item["start"] + width * (place + 1) / count) % 360


def middle_of(span: tuple[float, float]) -> float:
    return (span[0] + ((span[1] - span[0]) % 360) / 2) % 360


def main() -> None:
    data = pack()
    starts = data["row_quarter_starts"]
    row = data["row"]
    print("row quarter starts:", starts)
    print("ninth place of the row in the four quarters:", [(r["sign"], r["start"], r["middle"], r["end"]) for r in row if r["place"] == 8])
    print("places 7, 9, 11 (k, f/p, t):", [(r["quarter"] + 1, r["place"] + 1, r["sign"], r["middle"]) for r in row if r["place"] in (6, 8, 10)])
    rings = {"ring1": data["ring1"], "ring3": data["ring3"], "ring4": data["ring4"]}
    print()
    print("every item with f or p (plain or benched):")
    listed = []
    for name, items in rings.items():
        for item in items:
            found = glyphs(item["text"]) if not item["text"].isdigit() else (item["text"],)
            for place, glyph in enumerate(found):
                if glyph in ("f", "p", "cfh", "cph"):
                    span = glyph_span(item, place, len(found))
                    at = middle_of(span)
                    whole = (quarter_at(item["start"], starts), quarter_at(item["end"], starts))
                    over = quarter_at(at, starts)
                    half = "f" if over in (1, 2) else "p"
                    nearest = min(row, key=lambda r: abs((r["middle"] - at + 180) % 360 - 180))
                    listed.append((name, item["text"], glyph, at, over, half == glyph))
                    print(f"  {name} {item['text']:10} {item['kind']:5} {item['start']:6.1f}-{item['end']:6.1f}  glyph {glyph} at about {at:6.1f}  quarter over the glyph {over} (item spans quarters {whole[0]}-{whole[1]}), row writes {half} there: {'fits' if half == glyph else 'DOES NOT FIT'}; nearest row sign {nearest['sign']} of quarter {nearest['quarter'] + 1} at {nearest['middle']}")
    fits = sum(1 for *_, ok in listed if ok)
    print(f"  fits {fits} of {len(listed)}")
    order = sorted(listed, key=lambda x: (x[3] - starts[0]) % 360)
    print("  clockwise from the start of quarter 1:", " ".join(f"{g}({t})" for _, t, g, *_ in order))
    count_f, count_p = sum(1 for x in listed if x[2] == "f"), sum(1 for x in listed if x[2] == "p")
    ways = math.comb(len(listed), count_p)
    fitting = 0
    for chosen in itertools.combinations(range(len(listed)), count_p):
        if all(("p" if i in chosen else "f") == ("f" if listed[i][4] in (1, 2) else "p") for i in range(len(listed))):
            fitting += 1
    print(f"  {count_f} f and {count_p} p dealt over these {len(listed)} places: {fitting} of {ways} ways fit the halves of the row")
    print("  any f/p at each place freely: 1 of", 2 ** len(listed))
    print()
    print("where could a cut of the wheel into two halves lie so that all f stand in one half and all p in the other?")
    angles = sorted((x[3], x[2]) for x in listed)
    good = []
    for tenth in range(0, 1800):
        cut = tenth / 10
        side = {g: set() for g in "fp"}
        for at, g in angles:
            side[g].add((at - cut) % 360 < 180)
        if len(side["f"]) == 1 and len(side["p"]) == 1 and side["f"] != side["p"]:
            good.append(cut)
    print(f"  cuts (a diameter, angle of one end, 0 to 180 in tenths) that part them: {len(good)} of 1800, from {min(good) if good else '-'} to {max(good) if good else '-'}; the row's own cut is at {starts[0]:.1f}/{starts[2]:.1f} (mod 180: {starts[0] % 180:.1f} and {starts[2] % 180:.1f})")
    print()
    print("every tall sign of every word of rings 1, 3, 4, the centre and dairal, with the glyph behind it:")
    words = [(name, item["text"]) for name, items in rings.items() for item in items if item["kind"] == "word"] + [("centre", w) for w in CENTRE_WORDS] + [("outside", "dairal")]
    by_behind: dict[str, list[str]] = {}
    tall_by_ring = Counter()
    for name, text in words:
        found = glyphs(text)
        for place, glyph in enumerate(found):
            if glyph in TALL:
                behind = found[place + 1] if place + 1 < len(found) else "-"
                by_behind.setdefault(behind, []).append(f"{text}[{glyph}]({name})")
                tall_by_ring[(name, glyph in "pf")] += 1
            if glyph in BENCHED:
                by_behind.setdefault("benched", []).append(f"{text}[{glyph}]({name})")
    for behind, found in sorted(by_behind.items()):
        pf = sum("[p]" in f or "[f]" in f for f in found)
        print(f"  behind {behind:7}: {len(found)} tall signs, p or f {pf}: {' '.join(found)}")
    print("  tall signs of the words by ring (ring, is p or f):", sorted(tall_by_ring.items()))
    for scope in (("ring1",), ("ring1", "ring3"), ("ring1", "ring3", "ring4"), ("ring1", "ring3", "ring4", "centre"), ("ring1", "ring3", "ring4", "centre", "outside")):
        pf = sum(n for (name, is_pf), n in tall_by_ring.items() if name in scope and is_pf)
        whole = sum(n for (name, _), n in tall_by_ring.items() if name in scope)
        print(f"  p+f among the plain tall signs of the words of {'+'.join(scope)}: {pf} of {whole}")
    print()
    print("words that begin with a bench:")
    for name, text in words:
        found = glyphs(text)
        if found and found[0] in BENCH:
            print(f"  {name} {text}: {found[0]}")
    print("single marks that are a bench:", [(name, item["text"], item["middle"]) for name, items in rings.items() for item in items if item["kind"] == "mark" and item["text"] in ("sh", "ch")])
    print("benches inside words (not first):", [(name, text, [g for g in glyphs(text)[1:] if g in BENCH]) for name, text in words if any(g in BENCH for g in glyphs(text)[1:])])
    print()
    print("single marks that are a tall sign, clockwise:")
    for name, items in rings.items():
        print(f"  {name}:", [(item["text"], item["middle"], quarter_at(item["middle"], starts)) for item in items if item["kind"] == "mark" and item["text"] in TALL])
    print("the row:", [(r["sign"], r["quarter"] + 1, r["middle"]) for r in row if r["sign"] in TALL])


if __name__ == "__main__":
    main()
