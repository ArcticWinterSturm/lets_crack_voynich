"""
Second count of what the hypotheses 1 to 4 of the report 'sev_zbytek' say stands on the wheel, with deals.

Deals     (i) the words of every ring dealt anew over the word places of that ring, marks stay;
          (ii) keeps more fixed: only the words with a tall sign are dealt, among the places of words with a
               tall sign of the same ring (a tall word stays a tall word, every other word stays where it is);
          (iii) for marks: the single marks of a ring dealt anew among its mark places.
Quarter   Which copy of the row an item stands over: by the middle of its ink and the cuts of the row.

Run from data/: PYTHONPATH=../scripts:<here> uv run --project .. --with quickjs --with cairosvg python <here>/wheel_counts.py
"""

from __future__ import annotations

import lib
import math
import random
import word_parts
from collections import Counter

DEALS = 20000
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
HOOKED, ROUND = ("n", "r", "s", "m"), ("o", "l", "y", "d")


def main() -> None:
    rings = lib.wheel()
    rng = random.Random(27)

    print("===== hypothesis 1: hooked end -> o, round end -> no o (bare, l, d, r)")
    real = two_by_two(rings)
    show(real)
    target = real["fits"]
    for said, deal in (("words of a ring over its word places", deal_words), ("only tall words among the places of tall words of the ring", deal_tall)):
        at_least, judged = 0, Counter()
        for _ in range(DEALS):
            dealt = two_by_two(deal(rings, rng))
            at_least += dealt["fits"] >= target and dealt["judged"] >= real["judged"]
            judged[dealt["fits"] >= target] += 1
        print(f"   dealt ({said}), {DEALS} deals: at least {target} fits in {judged[True]} ({judged[True] / DEALS:.2%}); with at least {real['judged']} judged too: {at_least}")
    a, b, c, d = real["hooked o"], real["hooked not"], real["round o"], real["round not"]
    print(f"   exact (hypergeometric, one side) for the table hooked {a}/{b}, round with o or y {c} / without {d}: {fisher(a, b, c, d):.4f}")
    a2, c2 = real["hooked o"], real["round only o"]
    print(f"   the same with y not counted as o: hooked {a2}/{real['judged hooked'] - a2}, round with o {c2} / without {real['judged round'] - c2}: {fisher(a2, real['judged hooked'] - a2, c2, real['judged round'] - c2):.4f}")

    print("\n===== hypothesis 2: the three words of ring 1 with d, r, l or qo before a tall sign and the cuts of the row")
    for name in ("prstenec1", "prstenec3"):
        words = [item for item in rings[name] if not item.mark]
        special = [item.text for item in words if (form := tall_form(item.text)) and form[0] in ("d", "r", "l", "qo")]
        row = rings["prstenec2"]
        ends_172 = [row[copy * 17 - 1].end for copy in (1, 2, 3)]
        after_172 = [min(words, key=lambda item: (item.start - end) % 360).text for end in ends_172]
        cuts = lib.ROW_CUTS[1:]
        over_cut = [next((item.text for item in rings[name] if item.covers(cut)), "gap") for cut in cuts]
        hits = sum(text in special for text in after_172)
        n, k = len(words), len(special)
        exact_all = math.comb(n - 3, k - 3) / math.comb(n, k) if k >= 3 else 0.0
        at_least_one = 1 - math.comb(n - 3, k) / math.comb(n, k)
        print(f"   {name[-1]}. ring: {n} words, special {special}; first word starting after the end of each 172: {after_172} -> {hits} of 3; the item over each cut: {over_cut} -> {sum(text in special for text in over_cut)} of 3")
        print(f"      chance that words dealt over the {n} word places put a special word on all three places: {exact_all:.6f} (1 in {1 / exact_all if exact_all else float('inf'):.0f}; {exact_all * 20000:.1f} of 20000); on at least one: {at_least_one:.3f}")

    print("\n===== hypothesis 3: which copy of the row every tall word stands over (by the middle of its ink)")
    by_quarter: dict[int, list[str]] = {}
    for item, form in tall_items(rings):
        by_quarter.setdefault(lib.quarter_of(item.middle), []).append(f"{item.text}({form[0]},{item.ring[-1]})")
    for quarter in range(4):
        found = by_quarter.get(quarter, [])
        print(f"   copy {quarter + 1}: {len(found)}: {' '.join(found)}")
    bare = [item for item, form in tall_items(rings) if form[0] == "nic"]
    print("   bare words: " + ", ".join(f"{item.text} {item.ring[-1]}. ring {item.start:.1f}-{item.end:.1f} copy {lib.quarter_of(item.middle) + 1} (start in copy {lib.quarter_of(item.start) + 1}, end in copy {lib.quarter_of(item.end) + 1})" for item in bare))
    for said, deal in (("words of a ring over its word places", deal_words), ("only tall words among the places of tall words of the ring", deal_tall)):
        third = one = 0
        for _ in range(DEALS):
            dealt = [lib.quarter_of(item.middle) for item, form in tall_items(deal(rings, rng)) if form[0] == "nic"]
            third += all(quarter == 2 for quarter in dealt)
            one += len(set(dealt)) == 1
        print(f"   dealt ({said}), {DEALS} deals: all five bare words over the third copy in {third} ({third / DEALS:.3%}); over any one copy in {one} ({one / DEALS:.3%})")
    print("   marks with y:")
    for name in TEXT_RINGS:
        found = [(item.text, round(item.start, 1), lib.quarter_of(item.middle) + 1) for item in rings[name] if item.mark and "y" in item.text]
        print(f"      {name[-1]}. ring: {found}")
    second = any_one = 0
    for _ in range(DEALS):
        quarters = []
        for name in ("prstenec1", "prstenec3"):
            marks = [item for item in rings[name] if item.mark]
            texts = [item.text for item in marks]
            rng.shuffle(texts)
            quarters += [lib.quarter_of(item.middle) for item, text in zip(marks, texts) if "y" in text]
        second += all(quarter == 1 for quarter in quarters)
        any_one += len(set(quarters)) == 1
    print(f"      marks of rings 1 and 3 dealt anew among the mark places of their ring, {DEALS} deals: all three with y over the second copy in {second} ({second / DEALS:.2%}); over any one copy in {any_one} ({any_one / DEALS:.2%})")
    with_o = Counter(lib.quarter_of(item.middle) + 1 for item, form in tall_items(rings) if form[0] == "o")
    print(f"   words with o before a tall sign by copy: {dict(sorted(with_o.items()))}")
    t_signs = [(item.start, item.end) for item in rings["prstenec2"] if item.text == "t"]
    for copy, (start, end) in enumerate(t_signs, 1):
        under = [f"{item.text} ({item.ring[-1]}. ring {item.start:.1f}-{item.end:.1f})" for name in TEXT_RINGS for item in rings[name] if item.covers(start) or item.covers(end) or (start - item.start) % 360 <= (end - start) % 360]
        print(f"   t of copy {copy} ({start:.1f}-{end:.1f}): on its ray {under}")

    print("\n===== hypothesis 4: after an item that ends in y the next word begins with d")
    for name in TEXT_RINGS:
        items = rings[name]
        words = [item for item in items if not item.mark]
        after_y = [(items[place - 1].text, item.text) for place, item in enumerate(items) if not item.mark and items[place - 1].text.endswith("y")]
        with_d = [pair for pair in after_y if pair[1].startswith("d")]
        d_words = [item.text for item in words if item.text.startswith("d")]
        print(f"   {name[-1]}. ring: {len(with_d)} of {len(after_y)}: " + "  ".join(f"{before}>{word}{'*' if word.startswith('d') else ''}" for before, word in after_y) + f"   | words {len(words)}, beginning with d {len(d_words)}: {' '.join(d_words)}")
    items = rings["prstenec1"]
    real_hits = sum(1 for place, item in enumerate(items) if not item.mark and items[place - 1].text.endswith("y") and item.text.startswith("d"))
    real_n = sum(1 for place, item in enumerate(items) if not item.mark and items[place - 1].text.endswith("y"))
    counts = Counter()
    for _ in range(DEALS):
        dealt = deal_words(rings, rng)["prstenec1"]
        hits = sum(1 for place, item in enumerate(dealt) if not item.mark and dealt[place - 1].text.endswith("y") and item.text.startswith("d"))
        places = sum(1 for place, item in enumerate(dealt) if not item.mark and dealt[place - 1].text.endswith("y"))
        counts[hits >= real_hits, places] += 1
    at_least = sum(times for (hit, _), times in counts.items() if hit)
    print(f"   ring 1 dealt (words over its word places), {DEALS} deals: at least {real_hits} words in d after an item in y in {at_least} ({at_least / DEALS:.2%}); places after -y in a deal: {sorted(Counter(places for (_, places), times in counts.items() for _ in range(times)).items())}")
    print(f"   exact when the seven places are fixed and the 8 words in d of 30 are dealt: {sum(math.comb(8, k) * math.comb(22, 7 - k) for k in range(5, 8)) / math.comb(30, 7):.4f}")
    fixed = 0
    for _ in range(DEALS):
        texts = [item.text for item in items if not item.mark]
        places = [place for place, item in enumerate(items) if not item.mark]
        after = [place for place in places if items[place - 1].text.endswith("y")]
        rng.shuffle(texts)
        dealt = dict(zip(places, texts))
        ok = sum(dealt[place].startswith("d") for place in after if not (not items[place - 1].mark))
        ok += sum(dealt[place].startswith("d") for place in after if not items[place - 1].mark)
        fixed += ok >= real_hits
    print(f"   the same seven places kept (after the items that end in y on the wheel as drawn), words dealt: at least {real_hits} in {fixed} ({fixed / DEALS:.2%})")


def tall_form(text: str) -> tuple[str, str] | None:
    word = lib.glyphs(text, False)
    prefix, core, ending = word_parts.split(word)
    rest = core + ending
    if rest and rest[0] in lib.TALL:
        return "".join(prefix) or "nic", rest[0]

    if not prefix and len(rest) > 1 and rest[0] in ("l", "r") and rest[1] in lib.TALL:
        return rest[0], rest[1]

    return None


def tall_items(rings: dict[str, list[lib.Item]]) -> list[tuple[lib.Item, tuple[str, str]]]:
    return [(item, form) for name in TEXT_RINGS for item in rings[name] if not item.mark and (form := tall_form(item.text))]


def two_by_two(rings: dict[str, list[lib.Item]]) -> Counter:
    """
    Every tall word of rings 1, 3 and 4 by the end of the item before it: hooked (n r s m) or round (o l y d);
    fits = hooked with o, or round with neither o nor y.
    """
    out = Counter()
    for name in TEXT_RINGS:
        items = rings[name]
        for place, item in enumerate(items):
            form = None if item.mark else tall_form(item.text)
            if form is None:
                continue

            last = lib.glyphs(items[place - 1].text, False)[-1]
            if last in HOOKED:
                out["judged"] += 1
                out["judged hooked"] += 1
                out["hooked o" if form[0] == "o" else "hooked not"] += 1
                out["fits"] += form[0] == "o"
            elif last in ROUND:
                out["judged"] += 1
                out["judged round"] += 1
                out["round o" if form[0] in ("o", "y") else "round not"] += 1
                out["round only o"] += form[0] == "o"
                out["fits"] += form[0] not in ("o", "y")
            else:
                out["other end"] += 1
    return out


def show(found: Counter) -> None:
    print(f"   hooked end: o {found['hooked o']}, no o {found['hooked not']}; round end: o or y {found['round o']} (o alone {found['round only o']}), neither {found['round not']}; other ends {found['other end']}; fits {found['fits']} of {found['judged']}")


def fisher(a: int, b: int, c: int, d: int) -> float:
    """
    One-sided: the chance of at least a in the first cell with the margins kept.
    """
    row, column, total = a + b, a + c, a + b + c + d
    return sum(math.comb(column, k) * math.comb(total - column, row - k) for k in range(a, min(row, column) + 1)) / math.comb(total, row)


def deal_words(rings: dict[str, list[lib.Item]], rng: random.Random) -> dict[str, list[lib.Item]]:
    out = dict(rings)
    for name in TEXT_RINGS:
        items = rings[name]
        texts = [item.text for item in items if not item.mark]
        rng.shuffle(texts)
        dealt = iter(texts)
        out[name] = [item if item.mark else lib.Item(item.ring, item.place, next(dealt), False, item.start, item.end) for item in items]
    return out


def deal_tall(rings: dict[str, list[lib.Item]], rng: random.Random) -> dict[str, list[lib.Item]]:
    out = dict(rings)
    for name in TEXT_RINGS:
        items = rings[name]
        places = [place for place, item in enumerate(items) if not item.mark and tall_form(item.text)]
        texts = [items[place].text for place in places]
        rng.shuffle(texts)
        made = list(items)
        for place, text in zip(places, texts):
            made[place] = lib.Item(items[place].ring, place, text, False, items[place].start, items[place].end)
        out[name] = made
    return out


if __name__ == "__main__":
    main()
