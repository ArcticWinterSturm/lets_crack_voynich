"""
Claims (b), (c), (d) of the report and what hangs on them: the places of the row the signs of a line stand
on; the columns of single signs of f66r, f49v and f76r against the odd places of the row; the walk of a
column forward along the row; the first words of the lines beside a column.

The columns are read from the transliteration (loci L of one glyph or of a numbered sign before the lines,
through label_pages.read); a sign is paired with the next locus P after it (f49v, f76r) or by the pairing of
the project (f66r: the 34 signs against lines 50 to 81, signs 18 and 25 have no line).

Forward is a step of 1 to 8 places of 17 round the row (the nearer half of the circle); 0 and 9 to 16 are not.

Deals printed beside each count: (1) the signs of the column in shuffled order; (2) the signs of the row kept
at their places of the column and only the signs that stand in the row shuffled among those places; (3) the
pairs f 169 and c 172, which were known before the walk was looked at, kept glued; (4) for the odd places:
the binomial with 9 of 17, and the row dealt anew (which sign sits on an odd place), the column kept as it is.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python bcd_columns.py
"""

from __future__ import annotations

import re
import math
import random
import corpus
import common
import itertools
from pathlib import Path
from collections import Counter
from collections import defaultdict

DEALS = 20000
SOURCE = Path("ZL3b-n.txt")
LOCUS = re.compile(r"^<(f\d+[rv]\d?)\.(\d+),(.)(..)>\s+(.*)$")
FIVE = ("d", "y", "s", "t", "p")


def main() -> None:
    row_places()
    columns = {"f66r": list(common.F66R_COLUMN), "f49v": [sign for sign, _ in column_of("f49v")], "f76r": [sign for sign, _ in column_of("f76r")]}
    for page, signs in columns.items():
        print(f"\n{page} column ({len(signs)}): {' '.join(signs)}")
    odd_places(columns)
    walk(columns)
    own_sign(columns)
    column_sign_and_first_word()
    rings_as_columns()


def column_of(page: str) -> list[tuple[str, str]]:
    """
    The signs before the lines of a page with the locus of the line that follows each.
    """
    found = []
    waiting = None
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        locus = LOCUS.match(raw)
        if not locus or locus.group(1) != page:
            continue

        text = re.sub(r"<![^>]*>", "", locus.group(5)).strip()
        if locus.group(4).startswith("L"):
            waiting = text.strip("@;")
        elif waiting is not None:
            found.append((waiting, f"{page}.{locus.group(2)}"))
            waiting = None
    return found


def row_places() -> None:
    print("the row, one copy: " + " ".join(f"{place}:{sign}" for place, sign in enumerate(common.ROW_ORDER, 1)))
    signs = {"d": 3, "k": 7, "f/p": 9, "t": 11, "y": 15}
    print("signs put before a line or a paragraph and their places: " + ", ".join(f"{sign} {place} ({'odd' if place % 2 else 'even'})" for sign, place in signs.items()) + "; s is not in the row")
    wheel_row = common.ring("prstenec2")
    order = sorted(wheel_row, key=lambda item: (item.middle - 304.3) % 360)
    for quarter in range(4):
        print(f"  copy {quarter + 1} on the wheel: " + " ".join(item.shown for item in order[quarter * 17 : quarter * 17 + 17]))

    rows = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-"]
    begins = Counter(common.glyphs(row.written)[0] for row in rows)
    ends = Counter(common.glyphs(row.written)[-1] for row in rows)
    whole = len(rows)
    print(f"\nshare of the words of paragraph text ({whole}) that begin and end with each written sign of the row:")
    for place, sign in ((1, "o"), (2, "l"), (3, "d"), (4, "r"), (7, "k"), (8, "m"), (9, "f"), (9, "p"), (11, "t"), (15, "y")):
        print(f"  {place:>2} {sign}: begins {begins[sign] / whole:.1%}, ends {ends[sign] / whole:.1%}")
    taken = Counter(row.letter[2:] for row in rows if row.letter != "-")
    in_row = {sign: count for sign, count in taken.items() if sign != "s"}
    print(f"signs taken off by the rule: {dict(taken)}; those that stand in the row {sum(in_row.values())}; d {taken['d']}, k {taken['k']}, f+p {taken['f'] + taken['p']}, t {taken['t']}, y {taken['y']}, s {taken['s']}")
    print(f"three ending signs on three of the nine places of written signs: one arrangement of {math.comb(9, 3)}; the written signs stand on places 1 2 3 4 7 8 9 11 15, of them even 2 4 8")
    for first, last in (("o", "l"), ("d", "r"), ("k", "m")):
        frame = sum(1 for row in rows if common.glyphs(row.written)[0] == first and common.glyphs(row.written)[-1] == last and len(common.glyphs(row.written)) > 1)
        print(f"  frame {first}...{last}: {frame} words, {frame / (begins[first] * ends[last] / whole):.2f} times chance")


def odd_places(columns: dict[str, list[str]]) -> None:
    print("\n--- (b) do the columns take from the odd places of the row? ---")
    readings = {
        "f66r, 195 read as 172": (columns["f66r"], {}),
        "f66r, 195 left out": (columns["f66r"], {"195": None}),
        "f49v, e and 140 not in the row, r as place 4, 192 as place 12": (columns["f49v"], {"192": 12}),
        "f49v, e as c (16) and 140 as 172 (17)": (columns["f49v"], {"192": 12, "e": 16, "140": 17}),
        "f49v, e as c (16), 140 not in the row": (columns["f49v"], {"192": 12, "e": 16}),
        "f76r": (columns["f76r"], {}),
    }
    for label, (signs, extra) in readings.items():
        places = [place for sign in signs if (place := (extra[sign] if sign in extra else common.place_of(sign))) is not None]
        kept = [sign for sign in signs if (extra[sign] if sign in extra else common.place_of(sign)) is not None]
        odd = sum(place % 2 for place in places)
        binomial = sum(math.comb(len(places), k) * (9 / 17) ** k * (8 / 17) ** (len(places) - k) for k in range(odd, len(places) + 1))
        counts = Counter(places)
        distinct = sorted(counts)
        rng = random.Random(4)
        as_many = 0
        for _ in range(DEALS):
            new = dict(zip(distinct, rng.sample(range(1, 18), len(distinct))))
            as_many += sum(count * (new[place] % 2) for place, count in counts.items()) >= odd
        print(f"  {label}: {odd} of {len(places)} on odd places ({' '.join(kept)}); binomial 9/17: {binomial:.3f}; the row dealt anew, column kept: {as_many} of {DEALS} ({as_many / DEALS:.1%}); distinct signs {len(distinct)}, of them on odd places {sum(place % 2 for place in distinct)}")


def forward(one: int, other: int) -> bool:
    return 1 <= (other - one) % 17 <= 8


def pairs_of(signs: list[str], extra: dict[str, int | None]) -> list[tuple[int, str, str, int]]:
    out = []
    for at in range(len(signs) - 1):
        one = extra[signs[at]] if signs[at] in extra else common.place_of(signs[at])
        other = extra[signs[at + 1]] if signs[at + 1] in extra else common.place_of(signs[at + 1])
        if one is not None and other is not None:
            out.append((at, signs[at], signs[at + 1], (other - one) % 17))
    return out


def walk(columns: dict[str, list[str]]) -> None:
    print("\n--- (c) the walk of the column forward along the row ---")
    readings = {
        "f66r, 195 as 172, r as place 4": (columns["f66r"], {}),
        "f66r, 195 left out": (columns["f66r"], {"195": None}),
        "f66r, 195 as 172, r as place 12": (columns["f66r"], {"r": 12}),
        "f49v, e and 140 not in the row": (columns["f49v"], {"192": 12}),
        "f49v, e as c (16) and 140 as 172 (17)": (columns["f49v"], {"192": 12, "e": 16, "140": 17}),
        "f76r, r as place 4": (columns["f76r"], {}),
        "f76r, r as place 12": (columns["f76r"], {"r": 12}),
    }
    for label, (signs, extra) in readings.items():
        pairs = pairs_of(signs, extra)
        ahead = [pair for pair in pairs if 1 <= pair[3] <= 8]
        print(f"  {label}: {len(ahead)} of {len(pairs)} pairs go forward")
        print("     forward: " + " ".join(f"{a}>{b}+{step}" for _, a, b, step in ahead))
        print("     not:     " + " ".join(f"{a}>{b}+{step}" for _, a, b, step in pairs if not 1 <= step <= 8))
        rng = random.Random(5)
        whole = partial = glued = 0
        in_row = [at for at, sign in enumerate(signs) if (extra[sign] if sign in extra else common.place_of(sign)) is not None]
        for _ in range(DEALS):
            dealt = signs[:]
            rng.shuffle(dealt)
            found = pairs_of(dealt, extra)
            whole += sum(1 <= pair[3] <= 8 for pair in found) >= len(ahead)
            kept = signs[:]
            moved = [signs[at] for at in in_row]
            rng.shuffle(moved)
            for at, sign in zip(in_row, moved):
                kept[at] = sign
            partial += sum(1 <= pair[3] <= 8 for pair in pairs_of(kept, extra)) >= len(ahead)
        print(f"     as many forward pairs or more: all signs shuffled {whole} of {DEALS}; only the signs of the row shuffled among their places {partial} of {DEALS}")
        if label.startswith("f66r, 195 as 172, r as place 4"):
            from_65 = [pair for pair in pairs if pair[0] >= 15]
            before = [pair for pair in pairs if pair[0] < 15]
            print(f"     from the sign of line 65 (the sixteenth sign) down: {sum(1 <= pair[3] <= 8 for pair in from_65)} of {len(from_65)}; above it {sum(1 <= pair[3] <= 8 for pair in before)} of {len(before)}")
            steps = [pair[3] for pair in from_65 if pair[0] < 32]
            print(f"     steps from sign 16 (f, line 65) to sign 33 (p, line 80), pairs in the row only: {steps}, sum {sum(steps)}; with o>195 as one step back {sum(steps) - 17}")
            rng = random.Random(6)
            blocks = glue(signs)
            as_many = 0
            for _ in range(DEALS):
                dealt_blocks = blocks[:]
                rng.shuffle(dealt_blocks)
                dealt = [sign for block in dealt_blocks for sign in block]
                as_many += sum(1 <= pair[3] <= 8 for pair in pairs_of(dealt, extra)) >= len(ahead)
            print(f"     with f 169 and c 172 kept glued (known before the walk was looked at): {as_many} of {DEALS}")
            best = Counter()
            for low, high in itertools.product(range(1, 17), repeat=2):
                if low <= high:
                    best[(low, high)] = sum(low <= pair[3] <= high for pair in pairs)
            print("     other windows of the step: " + ", ".join(f"{low} to {high}: {count} of {len(pairs)}" for (low, high), count in sorted(best.items(), key=lambda item: -item[1])[:6]) + f"; window 1 to 9: {best[(1, 9)]}")
            split = max(range(2, len(signs) - 2), key=lambda cut: sum(1 <= pair[3] <= 8 for pair in pairs if pair[0] >= cut) / max(1, sum(1 for pair in pairs if pair[0] >= cut)) if sum(1 for pair in pairs if pair[0] >= cut) >= 8 else 0)
            print(f"     the cut that makes the lower part best (at least eight pairs): from sign {split + 1}")


def glue(signs: list[str]) -> list[list[str]]:
    blocks: list[list[str]] = []
    at = 0
    while at < len(signs):
        if at + 1 < len(signs) and (signs[at], signs[at + 1]) in (("f", "169"), ("c", "172")):
            blocks.append([signs[at], signs[at + 1]])
            at += 2
        else:
            blocks.append([signs[at]])
            at += 1
    return blocks


def own_sign(columns: dict[str, list[str]]) -> None:
    print("\n--- (d) do the lines beside a column begin with their own sign (d y s t p)? ---")
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.place == 1]
    for page in ("f49v", "f66r", "f76r"):
        here = [row for row in rows if row.page == page]
        later = [row for row in here if not row.opens]
        hits = [row.written for row in later if common.glyphs(row.written)[0] in FIVE]
        print(f"  {page}: lines {len(here)}, not opening a paragraph {len(later)}, of them begin with d y s t p {len(hits)}: {' '.join(hits)}")
        print(f"     opening a paragraph: {' '.join(f'{row.locus}:{row.written}' for row in here if row.opens)}")
        bench = [f"{row.locus}:{row.written}" for row in later if common.glyphs(row.written)[0] in ("ch", "sh")]
        print(f"     bare bench {len(bench)}: {' '.join(bench)}; on oai: {' '.join(row.written for row in later if row.written.startswith('oai'))}")
    for minimum in (5, 8, 10, 12, 15):
        by_page = defaultdict(list)
        for row in rows:
            if not row.opens:
                by_page[(row.hand, row.page)].append(common.glyphs(row.written)[0] in FIVE)
        for hand, page in (("1", "f49v"), ("5", "f66r")):
            shares = sorted(sum(found) / len(found) for (h, _), found in by_page.items() if h == hand and len(found) >= minimum)
            mine = by_page[(hand, page)]
            median = shares[len(shares) // 2] if len(shares) % 2 else (shares[len(shares) // 2 - 1] + shares[len(shares) // 2]) / 2
            print(f"  pages of hand {hand} with {minimum} such lines and more: {len(shares)}, median {median:.0%}; {page} {sum(mine)}/{len(mine)}; as low or lower {sum(1 for share in shares if share <= sum(mine) / len(mine))}, as high or higher {sum(1 for share in shares if share >= sum(mine) / len(mine))}")
    f49v = [row for row in rows if row.page == "f49v" and not row.opens]
    signs = dict((locus.split(".")[1], sign) for sign, locus in column_of("f49v"))
    cycle = {"p", "f", "o", "r", "192", "y", "e", "140"}
    order = [sign for sign, _ in column_of("f49v")]
    in_cycle = set()
    for start in (0, 8, 15):
        in_cycle.update(range(start, start + 6))
    loci = [locus.split(".")[1] for _, locus in column_of("f49v")]
    cycled = [row for row in f49v if loci.index(row.locus) in in_cycle]
    others = [row for row in f49v if loci.index(row.locus) not in in_cycle]
    print(f"  f49v, lines under a sign of one of the three cycles: {sum(common.glyphs(row.written)[0] in FIVE for row in cycled)} of {len(cycled)} have their own sign; under a sign outside the cycles: {sum(common.glyphs(row.written)[0] in FIVE for row in others)} of {len(others)} ({' '.join(order[loci.index(row.locus)] + ':' + row.written for row in others)})")
    print(f"  the cycle on f49v: signs {' '.join(order)}; cycles at signs 1-6, 9-14, 16-21: {order[0:6]} {order[8:14]} {order[15:21]}")
    f76r = [row for row in rows if row.page == "f76r" and not row.opens]
    beside = {locus.split(".")[1] for _, locus in column_of("f76r")}
    with_sign = [row for row in f76r if row.locus in beside]
    without = [row for row in f76r if row.locus not in beside]
    print(f"  f76r: lines beside a sign {sum(common.glyphs(row.written)[0] in FIVE for row in with_sign)} of {len(with_sign)} begin with d y s t p ({' '.join(row.written for row in with_sign)}); the other lines {sum(common.glyphs(row.written)[0] in FIVE for row in without)} of {len(without)}")


def column_sign_and_first_word() -> None:
    print("\n--- the sign of the column against the first word of its line ---")
    rows = {(row.page, row.locus): row for row in corpus.tokens() if row.kind == "P" and row.place == 1}
    taken = [row for row in corpus.tokens() if row.kind == "P" and row.letter.startswith("L:")]
    table = defaultdict(Counter)
    for row in taken:
        table[common.glyphs(row.stem)[0]][row.letter[2:]] += 1
    two_glyph = defaultdict(Counter)
    for row in corpus.tokens():
        if row.kind == "P" and row.place == 1 and not row.opens and len(common.glyphs(row.written)) > 1:
            two_glyph[common.glyphs(row.written)[1]][common.glyphs(row.written)[0]] += 1
    pairings = {"f66r": f66r_pairs(), "f49v": column_of("f49v"), "f76r": column_of("f76r")}
    for page, pairs in pairings.items():
        same = []
        best_two_stem = []
        best_two_word = []
        counted = 0
        for sign, locus in pairs:
            row = rows.get((page, locus.split(".")[1]))
            if row is None:
                continue

            word = common.glyphs(row.written)
            if word[0] == sign:
                same.append(f"{sign}:{row.written}")
            if row.opens:
                continue

            counted += 1
            stem_start = common.glyphs(row.stem)[0]
            if sign in [g for g, _ in table[stem_start].most_common(2)]:
                best_two_stem.append(f"{sign}:{row.written}")
            if sign in [g for g, _ in table[word[0]].most_common(2)]:
                best_two_word.append(f"{sign}:{row.written}")
        letters = [sign for sign, _ in pairs if not sign.isdigit()]
        print(f"  {page}: sign is the first glyph of its line {len(same)} of {len(pairs)} signs with a line ({len(letters)} of them letters): {' '.join(same)}")
        print(f"     sign is one of the two signs the rule most often takes off before such a stem (stem of the corpus): {len(best_two_stem)} of {counted} lines that do not open a paragraph: {' '.join(best_two_stem)}")
        print(f"     the same with the first word as written taken for the stem: {len(best_two_word)} of {counted}: {' '.join(best_two_word)}")
    print("  the two commonest signs by first glyph of the stem (lines): " + "; ".join(f"{start}: {' '.join(g for g, _ in signs.most_common(2))}" for start, signs in sorted(table.items(), key=lambda item: -sum(item[1].values()))))

    print("\n--- hypothesis 4: the first lines of the paragraphs of f66r, the sign in the margin against the line sign for the stem ---")
    paragraph_table = defaultdict(Counter)
    for row in corpus.tokens():
        if row.kind == "P" and row.letter.startswith("P:"):
            paragraph_table[common.glyphs(row.stem)[0]][row.letter[2:]] += 1
    for page, pairs in pairings.items():
        for sign, locus in pairs:
            row = rows.get((page, locus.split(".")[1]))
            if row is None or not row.opens:
                continue

            word = common.glyphs(row.written)
            rest = word[1:]
            print(f"  {locus} {row.written}, margin {sign}: letter of the corpus {row.letter}, stem {row.stem}; after the first glyph the word starts with {rest[0]}: paragraph signs before it {dict(paragraph_table[rest[0]].most_common(3))}, line signs before it {dict(table[rest[0]].most_common(3))}")


def f66r_pairs() -> list[tuple[str, str]]:
    """
    The pairing of the project: the 34 signs of the column against lines 50 to 81, the eighteenth and the
    twenty-fifth sign have no line of their own.
    """
    pairs = []
    line = 50
    for at, sign in enumerate(common.F66R_COLUMN):
        if at in common.F66R_NO_LINE:
            continue

        pairs.append((sign, f"f66r.{line}"))
        line += 1
    return pairs


def rings_as_columns() -> None:
    print("\n--- more places for the walk and for the odd places: the single signs of the rings of the wheel, clockwise ---")
    for name in common.RING_NAMES:
        items = [item.text for item in common.ring(name)]
        signs = []
        for text in items:
            if common.is_word(name, text, True) and (name, text) not in common.RED:
                signs.append("-")
            elif (name, text) in common.RED:
                signs += list(common.glyphs(text))
            else:
                signs.append(text)
        places = [common.place_of("r" if sign == "r?" else sign) for sign in signs]
        with_place = [(sign, place) for sign, place in zip(signs, places) if place is not None]
        odd = sum(place % 2 for _, place in with_place)
        pairs = [(signs[at], signs[at + 1], (places[at + 1] - places[at]) % 17) for at in range(len(signs) - 1) if places[at] is not None and places[at + 1] is not None]
        ahead = [pair for pair in pairs if 1 <= pair[2] <= 8]
        print(f"  {name}: single signs that stand in the row {len(with_place)}, on odd places {odd}: {' '.join(sign for sign, _ in with_place)}")
        print(f"     neighbouring signs (no word between): {len(ahead)} of {len(pairs)} go forward: " + " ".join(f"{a}>{b}+{step}" for a, b, step in pairs))


if __name__ == "__main__":
    main()
