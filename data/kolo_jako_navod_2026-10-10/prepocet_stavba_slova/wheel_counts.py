"""
Second count of the claims of the report 'stavba_slova' that need only the wheel of f57v.

The wheel is the project's reading (wheel_items.json, written by wheel_items.py from f57v_virtual_wheel);
what is a mark and what a word is taken from the task text (marks in square brackets). A word "with e" holds
the glyph e, a word "with a" the glyph a (glyphs by lines.GLYPHS). A quarter is a copy of the row: the cut is
the middle of the gap between the 172 of one copy and the o of the next; an item belongs to the quarter its
middle lies in.

Deals (what stays fixed is printed with each): the words of rings 1 and 3 dealt over the places of words.
Nothing is merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> <wheel_items.json>
"""

from __future__ import annotations

import sys
import json
import math
import random
import itertools
from pathlib import Path
from lines import GLYPHS
from collections import Counter
from dataclasses import dataclass

READING = {
    "prstenec1": "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin",
    "prstenec3": "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]",
    "prstenec4": "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]",
}
ROW = "prstenec2"
ROW_PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "y": 15, "c": 16}
PLAIN = ("o", "l", "d", "r", "k", "m", "f", "t", "y")
TALL = ("k", "t", "p", "f")
OPENING = ("o", "d", "k", "f", "p", "t")
DEALS = 20000
SEED = 20261011


def main() -> None:
    wheel = read_wheel(Path(sys.argv[1]))
    cuts = quarter_cuts(wheel[ROW])
    print("quarter cuts of the row:", " ".join(f"{c:.1f}" for c in cuts))

    words = [item for name in ("prstenec1", "prstenec3") for item in wheel[name] if not item.mark]
    print(f"\n## (a) words with e and words with a, rings 1 and 3, {len(words)} words")
    said_by_quarter("by the angle of the row", words, lambda item: quarter_of(item.middle, cuts))
    said_by_quarter("by count 13/13/13/12 and 8/8/8/7 items", words, lambda item: by_count(wheel, item, bar=False))
    said_by_quarter("by count with the start bar as a cell (12/13/13/13 and 7/8/8/8 items)", words, lambda item: by_count(wheel, item, bar=True))
    said_deals(wheel, words, cuts)
    said_both(wheel)
    said_ring4_and_centre(wheel, cuts)

    print("\n## (c) the walk o l d r")
    said_walk(wheel, words)

    print("\n## (b) the row and ring 4")
    said_row(wheel)
    said_ring4_gaps(wheel)
    said_ring4_stock(wheel)
    said_edges_of_words(wheel)


def read_wheel(path: Path) -> dict[str, list[Item]]:
    found = json.loads(path.read_text())
    wheel = {ROW: [Item(ROW, n, it["shown"], True, it["start"], it["middle"], it["end"]) for n, it in enumerate(found[ROW])]}
    for name, reading in READING.items():
        tokens = reading.split()
        shown = [it["shown"] for it in found[name]]
        if [t.strip("[]") for t in tokens] != shown:
            raise ValueError(f"{name}: the task text and the project's wheel differ: {tokens} / {shown}")

        wheel[name] = [Item(name, n, it["shown"], tokens[n].startswith("["), it["start"], it["middle"], it["end"]) for n, it in enumerate(found[name])]
    return wheel


def quarter_cuts(row: list[Item]) -> list[float]:
    cuts = []
    for n, item in enumerate(row):
        if item.text != "o":
            continue

        before = row[n - 1]
        gap = (item.start - before.end) % 360
        cuts.append((before.end + gap / 2) % 360)
    return cuts


def quarter_of(angle: float, cuts: list[float]) -> int:
    return max(range(4), key=lambda q: -((angle - cuts[q]) % 360))


def by_count(wheel: dict[str, list[Item]], item: Item, bar: bool) -> int:
    size = math.ceil((len(wheel[item.ring]) + 1) / 4)
    return (item.index + 1) // size if bar else item.index // size


def said_by_quarter(title: str, words: list[Item], quarter) -> None:
    print(f"\n{title}")
    for kind in ("e", "a"):
        cells = []
        for q in range(4):
            here = [w for w in words if quarter(w) == q]
            holding = [w.text for w in here if kind in glyphs(w.text)]
            cells.append(f"{len(holding)} of {len(here)} ({' '.join(holding)})")
        print(f"  with {kind}: " + " | ".join(cells))
    for q in range(4):
        here = [w for w in words if quarter(w) == q]
        neither = [w.text for w in here if not set("ea") & set(glyphs(w.text))]
        both = [w.text for w in here if set("ea") <= set(glyphs(w.text))]
        print(f"  quarter {q + 1}: {len(here)} words; neither: {' '.join(neither) or '-'}; both: {' '.join(both) or '-'}")


def said_deals(wheel: dict[str, list[Item]], words: list[Item], cuts: list[float]) -> None:
    rng = random.Random(SEED)
    quarters = [quarter_of(w.middle, cuts) for w in words]
    texts = [w.text for w in words]
    seen = {kind: apart(texts, quarters, kind) for kind in "ea"}
    print(f"\ndeals; first against last quarter: e {seen['e']:+.3f}, a {seen['a']:+.3f} (share in the first minus the last for e, the last minus the first for a)")

    groupings = {
        "all 48 words over all 48 places (kept: which place is a word, the 48 words)": [0] * len(words),
        "inside each ring (kept also: the ring of a word)": [w.ring for w in words],
        "inside each ring, a word behind a mark stays behind a mark": [(w.ring, behind_mark(wheel, w)) for w in words],
        "only among words with the same first and last glyph (kept: both edges of every place)": [(glyphs(w.text)[0], glyphs(w.text)[-1]) for w in words],
    }
    for name, groups in groupings.items():
        hits = Counter()
        for _ in range(DEALS):
            dealt = dealt_in_groups(texts, groups, rng)
            for kind in "ea":
                hits[kind] += apart(dealt, quarters, kind) >= seen[kind] - 1e-9
            hits["both"] += all(apart(dealt, quarters, kind) >= seen[kind] - 1e-9 for kind in "ea")
        print(f"  {name}: as far apart in e {hits['e']} of {DEALS}, in a {hits['a']} of {DEALS}, in both at once {hits['both']} of {DEALS}")

    turned = Counter()
    rings = {name: [n for n, w in enumerate(words) if w.ring == name] for name in ("prstenec1", "prstenec3")}
    total = 0
    for one, three in itertools.product(range(len(rings["prstenec1"])), range(len(rings["prstenec3"]))):
        dealt = list(texts)
        for name, by in (("prstenec1", one), ("prstenec3", three)):
            places = rings[name]
            for n, place in enumerate(places):
                dealt[place] = texts[places[(n + by) % len(places)]]
        total += 1
        for kind in "ea":
            turned[kind] += apart(dealt, quarters, kind) >= seen[kind] - 1e-9
        turned["both"] += all(apart(dealt, quarters, kind) >= seen[kind] - 1e-9 for kind in "ea")
    print(f"  the order of words kept, only the place of the bar moved (every turn of ring 1 by words with every turn of ring 3): e {turned['e']} of {total}, a {turned['a']} of {total}, both {turned['both']} of {total}")

    locked = Counter()
    places = rings["prstenec1"] + rings["prstenec3"]
    for by in range(len(places)):
        dealt = list(texts)
        for n, place in enumerate(places):
            dealt[place] = texts[places[(n + by) % len(places)]]
        for kind in "ea":
            locked[kind] += apart(dealt, quarters, kind) >= seen[kind] - 1e-9
        locked["both"] += all(apart(dealt, quarters, kind) >= seen[kind] - 1e-9 for kind in "ea")
    print(f"  the two rings as one loop of 48 words turned by words: e {locked['e']} of {len(places)}, a {locked['a']} of {len(places)}, both {locked['both']} of {len(places)}")


def apart(texts: list[str], quarters: list[int], kind: str) -> float:
    share = []
    for q in (0, 3):
        here = [t for t, where in zip(texts, quarters) if where == q]
        share.append(sum(kind in glyphs(t) for t in here) / len(here))
    return share[0] - share[1] if kind == "e" else share[1] - share[0]


def dealt_in_groups(texts: list[str], groups: list, rng: random.Random) -> list[str]:
    dealt = list(texts)
    for group in set(groups):
        places = [n for n, g in enumerate(groups) if g == group]
        taken = [texts[n] for n in places]
        rng.shuffle(taken)
        for place, text in zip(places, taken):
            dealt[place] = text
    return dealt


def behind_mark(wheel: dict[str, list[Item]], item: Item) -> bool:
    return item.index == 0 or wheel[item.ring][item.index - 1].mark


def said_both(wheel: dict[str, list[Item]]) -> None:
    words = [item for name in READING for item in wheel[name] if not item.mark]
    with_e = [w.text for w in words if "e" in glyphs(w.text)]
    with_a = [w.text for w in words if "a" in glyphs(w.text)]
    both = [w for w in words if set("ea") <= set(glyphs(w.text))]
    print(f"\nwords of rings 1, 3 and 4: {len(words)}; with e {len(with_e)}, with a {len(with_a)}, with both {len(both)} ({' '.join(w.text for w in both)}); dealt apart {len(with_e) * len(with_a) / len(words):.1f}")
    joints = Counter()
    for w in both:
        g = glyphs(w.text)
        last_e = max(n for n, x in enumerate(g) if x == "e")
        first_a = min(n for n, x in enumerate(g) if x == "a")
        between = "".join(g[last_e + 1 : first_a]) if first_a > last_e else "(a before e)"
        joints[between or "nothing"] += 1
        print(f"  {w.text:<9} ring {w.ring[-1]} at {w.middle:5.1f}: between the run of e and the a stands {between or 'nothing'}")
    print("  joints:", dict(joints))
    neither = [w for w in words if not set("ea") & set(glyphs(w.text))]
    print(f"  neither e nor a: {len(neither)} ({' '.join(f'{w.text}@{w.middle:.0f}' for w in neither)})")


def said_ring4_and_centre(wheel: dict[str, list[Item]], cuts: list[float]) -> None:
    print("\nring 4, words by quarter of the row")
    for w in wheel["prstenec4"]:
        if not w.mark:
            print(f"  {w.text:<8} at {w.middle:5.1f} quarter {quarter_of(w.middle, cuts) + 1}: e {'e' in glyphs(w.text)}, a {'a' in glyphs(w.text)}")


def said_walk(wheel: dict[str, list[Item]], words: list[Item]) -> None:
    for text in ("okeeod", "lkeeol", "dkedar", "rkedam"):
        item = next(w for w in words if w.text == text)
        g = glyphs(text)
        print(f"  {text}: ring {item.ring[-1]}, {item.start:.1f} to {item.end:.1f}, middle {item.middle:.1f}; first glyph {g[0]} = place {ROW_PLACE.get(g[0])} of the row, second glyph {g[1]}")
    third = next(w for w in words if w.text == "dkedar")
    fourth = next(w for w in words if w.text == "rkedam")
    print(f"  overlap of rkedam and dkedar: {overlap(third, fourth):.1f} deg; ring 1 items over dkedar: {' '.join(i.text for i in wheel['prstenec1'] if overlap(third, i) > 0)}")
    second_copy = [i for i in wheel[ROW] if 44 < i.middle < 63]
    print("  row over them:", " ".join(f"{i.text}@{i.middle:.0f}" for i in second_copy))
    led = {w.text: ROW_PLACE.get(glyphs(w.text)[0]) for w in words}
    tall_second = [w.text for w in words if len(glyphs(w.text)) > 1 and glyphs(w.text)[1] in TALL]
    print(f"  words with a tall sign as second glyph: {len(tall_second)}: {' '.join(tall_second)}")
    print("  first glyphs of the 48 words:", dict(Counter(glyphs(w.text)[0] for w in words)))

    rng = random.Random(SEED + 1)
    texts = [w.text for w in words]
    print(f"  as drawn: run of three {runs(words, texts, wrap=False)}, with the fourth over the third {fourth_over(words, texts, wrap=False)}")
    groupings = {
        "all 48 words over all 48 places": [0] * len(words),
        "inside each ring": [w.ring for w in words],
        "inside each ring, a word behind a mark stays behind a mark": [(w.ring, behind_mark(wheel, w)) for w in words],
    }
    for name, groups in groupings.items():
        hits = Counter()
        for _ in range(DEALS):
            dealt = dealt_in_groups(texts, groups, rng)
            hits["three"] += bool(runs(words, dealt, wrap=False))
            hits["three, ring ends joined"] += bool(runs(words, dealt, wrap=True))
            hits["four"] += bool(fourth_over(words, dealt, wrap=False))
            hits["o l d"] += any(run[0] == 1 for run in runs(words, dealt, wrap=False))
        print(f"  {name}: {dict(hits)} of {DEALS}")
    del led


def runs(words: list[Item], texts: list[str], wrap: bool) -> list[tuple[int, int]]:
    """
    Every run of three neighbouring words of one ring whose first glyphs stand on three places of the row
    in a row and are each followed by a tall sign: (place of the first, index of the third word in words).
    """
    found = []
    for name in ("prstenec1", "prstenec3"):
        ring = [n for n, w in enumerate(words) if w.ring == name]
        starts = range(len(ring)) if wrap else range(len(ring) - 2)
        for s in starts:
            three = [ring[(s + k) % len(ring)] for k in range(3)]
            leads = [lead(texts[n]) for n in three]
            if None not in leads and leads[1] == leads[0] + 1 and leads[2] == leads[0] + 2:
                found.append((leads[0], three[2]))
    return found


def lead(text: str) -> int | None:
    g = glyphs(text)
    if len(g) < 2 or g[1] not in TALL:
        return None

    return ROW_PLACE.get(g[0])


def fourth_over(words: list[Item], texts: list[str], wrap: bool) -> list[str]:
    found = []
    for first, third in runs(words, texts, wrap):
        for n, w in enumerate(words):
            if w.ring != words[third].ring and overlap(words[third], w) > 0 and lead(texts[n]) == first + 3:
                found.append(texts[n])
    return found


def overlap(one: Item, other: Item) -> float:
    start = (other.start - one.start + 180) % 360 - 180
    end = start + (other.end - other.start) % 360
    return min(end, (one.end - one.start) % 360) - max(start, 0)


def said_row(wheel: dict[str, list[Item]]) -> None:
    row = [i.text for i in wheel[ROW][:17]]
    print("  one copy of the row:", " ".join(f"{n + 1}:{t}" for n, t in enumerate(row)))
    plain = [(n + 1, t) for n, t in enumerate(row) if t in PLAIN]
    print(f"  plain signs: {len(plain)}; on odd places {[t for n, t in plain if n % 2]}, on even places {[t for n, t in plain if not n % 2]}")
    print(f"  ways to pick the signs of the three even places from nine: {math.comb(9, 3)}; from l r m y: {math.comb(4, 3)}")
    others = [(n + 1, t) for n, t in enumerate(row) if t not in PLAIN]
    print(f"  signs the text does not write: {len(others)}; odd {[t for n, t in others if n % 2]}, even {[t for n, t in others if not n % 2]}")
    copies = [[i.text for i in wheel[ROW][q * 17 : q * 17 + 17]] for q in range(4)]
    print("  copies differ at places:", sorted({n + 1 for n in range(17) if len({c[n] for c in copies}) > 1}), [c[8] for c in copies])


def said_ring4_gaps(wheel: dict[str, list[Item]]) -> None:
    ring = wheel["prstenec4"]
    singles = [i for i in ring[:27]]
    print("  the 27 items before the words of ring 4:", " ".join(i.text for i in singles))
    for name, opening in (("o d k f t", OPENING), ("o d k f t y", OPENING + ("y",))):
        places = [n for n, i in enumerate(singles) if i.text in opening]
        gaps = [b - a for a, b in zip(places, places[1:])]
        groups = " ".join(f"{singles[a].text}@{singles[a].middle:.0f}[{' '.join(i.text for i in singles[a + 1 : b])}]" for a, b in zip(places, places[1:] + [len(singles)]))
        print(f"  opening signs {name}: {len(places)} standings, steps {gaps}, smallest {min(gaps)}; {groups}")
        k, n = len(places), len(singles)
        for least in (min(gaps), 3):
            ways = math.comb(n - (least - 1) * (k - 1), k)
            print(f"    orders of the {n} items with every step {least} or more: {ways} of {math.comb(n, k)} ways to place {k} = {ways / math.comb(n, k) * DEALS:.1f} of {DEALS}")
    rng = random.Random(SEED + 2)
    texts = [i.text for i in singles]
    hits = Counter()
    for _ in range(DEALS):
        rng.shuffle(texts)
        places = [n for n, t in enumerate(texts) if t in OPENING]
        steps = [b - a for a, b in zip(places, places[1:])]
        hits["line"] += min(steps) >= 3
        hits["round"] += min(steps + [places[0] + len(texts) - places[-1]]) >= 3
    print(f"  dealt (kept: the 27 items; places free): smallest step 3 or more {hits['line']} of {DEALS}; with the ring closed on itself {hits['round']} of {DEALS}")
    whole = [i.text for i in ring]
    places = [n for n, t in enumerate(whole) if t in OPENING]
    print(f"  whole ring of {len(whole)} items, closed: steps {[b - a for a, b in zip(places, places[1:])] + [places[0] + len(whole) - places[-1]]}")
    ok = Counter()
    kinds = [i.mark for i in ring]
    marks = [i.text for i in ring if i.mark]
    for _ in range(DEALS):
        rng.shuffle(marks)
        dealt = iter(marks)
        texts = [next(dealt) if mark else "word" for mark in kinds]
        places = [n for n, t in enumerate(texts) if t in OPENING]
        ok["kept: a mark stays a mark, a word a word"] += min(b - a for a, b in zip(places, places[1:])) >= 3
    print(f"  dealt over the 30 places of single signs of the whole ring, words left where they stand: {dict(ok)} of {DEALS}")


def said_ring4_stock(wheel: dict[str, list[Item]]) -> None:
    singles = [i.text for i in wheel["prstenec4"] if i.mark or i.text == "aiin"]
    seen = Counter(singles)
    back = {t: n for t, n in seen.items() if t in ("l", "s", "y", "r", "d", "o", "m", "aiin", "ar")}
    tall = {t: n for t, n in seen.items() if t in TALL}
    rest = {t: n for t, n in seen.items() if t not in back and t not in tall}
    print(f"  ring 4 single items (marks and aiin): {len(singles)}; back places {sum(back.values())} {back}; tall {sum(tall.values())} {tall}; the rest {sum(rest.values())} {rest}")
    print("  head of ring 4:", " ".join(f"{i.text}@{i.middle:.0f}" for i in wheel["prstenec4"][:7]))
    print("  items of more than one glyph among the single signs:", [i.text for i in wheel["prstenec4"][:27] if len(glyphs(i.text)) > 1 and not i.text[0].isdigit()])
    for name in ("prstenec1", "prstenec3"):
        print(f"  marks of more than one glyph in {name}:", [i.text for i in wheel[name] if i.mark and len(glyphs(i.text)) > 1 and not i.text[0].isdigit()])
    for name in ("prstenec3", "prstenec4"):
        print(f"  signs the text does not write in {name}:", " ".join(f"{i.text}@{i.middle:.0f}" for i in wheel[name] if i.mark and i.text in ("x", "170", "171", "172", "c", "r?", "v", "vo")))


def said_edges_of_words(wheel: dict[str, list[Item]]) -> None:
    pairs = [("o", "l"), ("l", "d"), ("d", "r"), ("k", "m"), ("m", "f"), ("m", "p")]
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        words = [i.text for i in wheel[name] if not i.mark]
        framed = [w for w in words if (glyphs(w)[0], glyphs(w)[-1]) in pairs]
        print(f"  {name}: words whose first and last glyph are neighbouring places of the row: {len(framed)} of {len(words)} ({' '.join(framed)})")
    for name in ("prstenec1", "prstenec3"):
        groups = mark_groups(wheel[name])
        print(f"  {name} mark groups:", " | ".join(" ".join(g) for g in groups))
        kept = [g for g in groups if alternates(g)]
        print(f"    groups of plain signs that go opening, closing in turn or the other way: {len(kept)} of {len(groups)}")


def mark_groups(ring: list[Item]) -> list[list[str]]:
    groups, here = [], []
    for item in ring:
        if item.mark:
            here.append(item.text)
        elif here:
            groups.append(here)
            here = []
    if here:
        groups.append(here)
    return groups


def alternates(group: list[str]) -> bool:
    kinds = ["open" if t in OPENING else "close" if t in ("l", "r", "m") else None for t in group]
    return None not in kinds and len(kinds) > 1 and all(a != b for a, b in zip(kinds, kinds[1:]))


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(text))


@dataclass
class Item:
    ring: str
    index: int
    text: str
    mark: bool
    start: float
    middle: float
    end: float


if __name__ == "__main__":
    main()
