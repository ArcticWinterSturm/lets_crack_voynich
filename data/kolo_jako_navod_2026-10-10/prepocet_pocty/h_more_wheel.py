"""
Second count, the ledgers extended on the wheel.

  ring 4      what ring 4 (it turns with ring 3) holds under the four copies of 171 at the two places
  new signs   the procedure of the two places run on other signs of the row (169v, t, 170, 172, y) and with
              the other beak (the v of ring 4 under the v of a 169v, then a quarter of the row on)
  spokes      where the four spokes of the centre point at the two places
  window      the procedure of the window run from every word with no curve of rings 3, 1 and 4
  register    marks under marks, like words and equal counts at every half degree, as the report counts them
              (middle of the item of ring 3 inside the item of ring 1, marks with 1.5 degrees of reach), and
              two deals counted at every half degree as well: (A) the items of ring 3 in a new order with
              their widths, gaps in a new order; (B) a mark stays a mark and a word a word: the texts change
              places only inside their kind, the places stay as drawn
  leaf        words with no curve in the column of words of f66r and in its lines

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import random
import label_pages
import wheel_common as common
import f57v_virtual_wheel as virtual
from collections import Counter

ROW_SIGNS = 17
HALF = 0.5
DEALS = 300
BINS = 7200
REACH = 1.5
SPOKES = {"aralarar": 57.2, "okeely": 134.6, "ocfhor okear": 225.5, "arkaldy": 327.2}
COLUMN = ("rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral")


def main() -> None:
    row = common.items_of(virtual.ROW)
    ring1 = common.items_of("prstenec1")
    ring3 = [retold(item) for item in common.items_of("prstenec3")]
    ring4 = common.items_of("prstenec4")

    print("## ring 4 under the four copies of 171 (ink over ink), with ring 1 above")
    for turn in (64.0, 157.1):
        for copy in range(4):
            sign = row[13 + copy * ROW_SIGNS]
            print(f"  turn {turn}, copy {copy + 1}: ring 1 {over(ring1, sign, 0.0)} | ring 3 {over(ring3, sign, turn)} | ring 4 {over(ring4, sign, turn)}")
    print()

    beak3 = ring3[-1].middle
    beak4 = next(item for item in ring4 if item.text == "v").middle
    tops = [(item.start + 0.75 * ((item.end - item.start) % 360)) % 360 for item in row if item.text == "169v"]
    print(f"## new signs: beak of ring 3 at {beak3:.1f}, beak of ring 4 at {beak4:.1f}, v of the four 169v at {[round(t, 1) for t in tops]}")
    places = {"beak of ring 3 under 169v top": (tops[0] - beak3) % 360, "a quarter on": (tops[1] - beak3) % 360, "beak of ring 4 under 169v top": (tops[0] - beak4) % 360, "beak of ring 4, a quarter on": (tops[1] - beak4) % 360}
    for label, turn in places.items():
        print(f"  {label}: turn {turn:.1f}")
        for wanted in ("169v", "t", "170", "171", "y", "172"):
            place = next(place for place in range(ROW_SIGNS) if row[place].text == wanted)
            told = []
            for copy in range(4):
                sign = row[place + copy * ROW_SIGNS]
                told.append(f"{over(ring1, sign, 0.0)} / {over(ring3, sign, turn)}")
            print(f"    {wanted:<5} " + "   |   ".join(told))
    print()

    print("## spokes of the centre at the two places against the rays of 171")
    rays = [row[13 + copy * ROW_SIGNS] for copy in range(4)]
    for turn in (0.0, 64.0, 157.1):
        told = []
        for text, heading in SPOKES.items():
            where = (heading + turn) % 360
            hit = [f"171 of copy {copy + 1}" for copy, sign in enumerate(rays) if sign.covers(where)]
            near = min(common.apart(where, sign.middle) for sign in rays)
            told.append(f"{text} at {where:.1f} ({hit[0] if hit else f'{near:.1f} from the nearest 171'}; ring 1 {on(ring1, where, 0.0)}, ring 3 {on(ring3, where, turn)})")
        print(f"  turn {turn}: " + "; ".join(told))
    print()

    print("## window: from every word with no curve, the words that come under the finger as the disc is turned clockwise (counts)")
    for name in ("prstenec3", "prstenec1", "prstenec4"):
        words = [retold(item) for item in common.items_of(name) if item.word]
        for place, item in enumerate(words):
            if common.curves(item.glyphs):
                continue

            coming = [words[(place - step) % len(words)] for step in range(1, 6)]
            print(f"  {name} from {item.text} ({item.middle:.0f}): " + " ".join(f"{other.text} {common.curves(other.glyphs)}" for other in coming))
    print()

    print("## register at every half degree, as the report counts")
    table1 = lookup(ring1)
    rows = [score(table1, ring1, ring3, step * HALF) for step in range(720)]
    best_sum = max(sum(found) for found in rows)
    best_marks = max(found[0] for found in rows)
    best_like = max(found[1] for found in rows)
    print(f"  as drawn: {rows[0]}; best sum {best_sum} at {turns_of(rows, lambda f: sum(f) == best_sum)}; most marks {best_marks} at {turns_of(rows, lambda f: f[0] == best_marks)}; two like words at {turns_of(rows, lambda f: f[1] >= 2)}; most equal counts {max(f[2] for f in rows)} at {turns_of(rows, lambda f: f[2] == max(g[2] for g in rows))}")
    rng = random.Random(64)
    for label, deal in (("A: new order, widths kept, gaps in a new order", new_order), ("B: a mark stays a mark and a word a word, places as drawn", inside_kind)):
        found = Counter()
        for _ in range(DEALS):
            dealt = deal(ring3, rng)
            scores = [score(table1, ring1, dealt, step * HALF) for step in range(720)]
            found["sum"] += max(sum(s) for s in scores) >= best_sum
            found["marks"] += max(s[0] for s in scores) >= best_marks
            found["like"] += max(s[1] for s in scores) >= best_like
            found["like and equal"] += any(s[1] >= 2 and s[2] >= 3 for s in scores)
        print(f"  deal {label}: {DEALS} deals at every half degree: sum as large as {best_sum} in {found['sum']}; marks under marks as many as {best_marks} in {found['marks']}; {best_like} like words at one turn in {found['like']}; two like words and three equal counts at one turn in {found['like and equal']}")
    print()

    print("## leaf f66r: words with no curve")
    pages = label_pages.read()
    lines = [line for line in pages["f66r"].lines if line.kind.startswith("P") and line.words]
    words = [word for line in lines for word in line.words]
    bare = sum(common.curves(word, 2, 2) == 0 for word in words)
    column = [common.curves(common.glyphs(text), 2, 2) for text in COLUMN]
    firsts = [common.curves(line.words[0], 2, 2) for line in lines]
    print(f"  lines: {bare} of {len(words)} words have no curve ({bare / len(words):.1%}); first words of lines: {sum(c == 0 for c in firsts)} of {len(firsts)}; column of words: {sum(c == 0 for c in column)} of {len(column)}")
    hand5 = [word for page in pages.values() if page.hand == "5" for line in page.lines if line.kind.startswith("P") for word in line.words]
    print(f"  hand 5, all paragraph text: {sum(common.curves(word, 2, 2) == 0 for word in hand5)} of {len(hand5)} words have no curve")


def retold(item: common.Item) -> common.Item:
    return common.Item(item.ring, item.place, "tedar", item.start, item.end, item.word) if item.text == "kedar" else item


def overlaps(item: common.Item, sign: common.Item, turn: float) -> bool:
    start, width = (item.start + turn) % 360, (item.end - item.start) % 360
    return (sign.start - start) % 360 <= width or (start - sign.start) % 360 <= (sign.end - sign.start) % 360


def over(ring: list[common.Item], sign: common.Item, turn: float) -> str:
    return " ".join(item.text if item.word else f"[{item.text}]" for item in ring if overlaps(item, sign, turn)) or "."


def on(ring: list[common.Item], where: float, turn: float) -> str:
    found = [item.text for item in ring if item.covers((where - turn) % 360)]
    return found[0] if found else "gap"


def lookup(ring1: list[common.Item]) -> tuple[list[list[int]], list[list[int]]]:
    """
    For every bin of angle the items of ring 1 whose ink covers it, and the marks of ring 1 whose ink with the
    reach covers it.
    """
    covers = [[] for _ in range(BINS)]
    marks = [[] for _ in range(BINS)]
    for index, item in enumerate(ring1):
        for bin_ in range(BINS):
            angle = (bin_ + 0.5) * 360 / BINS
            if item.covers(angle):
                covers[bin_].append(index)
            if not item.word and item.covers(angle, REACH):
                marks[bin_].append(index)
    return covers, marks


def score(table: tuple[list[list[int]], list[list[int]]], ring1: list[common.Item], ring3: list[common.Item], turn: float) -> tuple[int, int, int]:
    covers, near_marks = table
    marks = like = same = 0
    for low in ring3:
        bin_ = int(((low.middle + turn) % 360) / 360 * BINS) % BINS
        if not low.word:
            marks += len(near_marks[bin_])
            continue

        for index in covers[bin_]:
            high = ring1[index]
            if not high.word:
                continue

            like += alike(high.glyphs, low.glyphs)
            count = common.curves(low.glyphs)
            same += bool(count) and count == common.curves(high.glyphs)
    return marks, like, same


def alike(one: tuple[str, ...], other: tuple[str, ...]) -> bool:
    if one == other:
        return True

    if len(one) == len(other):
        return sum(a != b for a, b in zip(one, other)) == 1

    short, long = sorted((one, other), key=len)
    return len(long) - len(short) == 1 and any(long[:cut] + long[cut + 1 :] == short for cut in range(len(long)))


def new_order(ring: list[common.Item], rng: random.Random) -> list[common.Item]:
    gaps = [(following.start - item.end) % 360 for item, following in zip(ring, ring[1:] + ring[:1])]
    order = rng.sample(ring, len(ring))
    rng.shuffle(gaps)
    out, where = [], 0.0
    for place, (item, gap) in enumerate(zip(order, gaps)):
        width = (item.end - item.start) % 360
        out.append(common.Item(item.ring, place, item.text, where % 360, (where + width) % 360, item.word))
        where += width + gap
    return out


def inside_kind(ring: list[common.Item], rng: random.Random) -> list[common.Item]:
    texts = {True: [item.text for item in ring if item.word], False: [item.text for item in ring if not item.word]}
    for pool in texts.values():
        rng.shuffle(pool)
    return [common.Item(item.ring, item.place, texts[item.word].pop(), item.start, item.end, item.word) for item in ring]


def turns_of(rows: list[tuple[int, int, int]], wanted) -> str:
    turns = [step * HALF for step, found in enumerate(rows) if wanted(found)]
    if not turns:
        return "none"

    out, start, last = [], turns[0], turns[0]
    for turn in turns[1:]:
        if turn - last > HALF + 1e-9:
            out.append((start, last))
            start = turn
        last = turn
    out.append((start, last))
    return ", ".join(f"{a:g}-{b:g}" if a != b else f"{a:g}" for a, b in out)


if __name__ == "__main__":
    main()
