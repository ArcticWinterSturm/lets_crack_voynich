"""
The rest of the second count and the ledger carried further: the walk with the share as the measure, the sets
of signs behind '71 % and 33 %' and 'six of six in 6 %' of hypothesis 5, '14 of 22' of hypothesis 0, the sign by
the number of the line in its paragraph, how often the book writes x and v, the centre of the wheel, the
procedure of hypothesis 0 run over the first words of lines (does the wheel show this sign before this start
of the stem?), the first words of paragraphs and lines against the places of the row hypothesis 1 names, and
the quarters by count of ring 4 and the eighths of rings 1 and 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python f_more.py
"""

from __future__ import annotations

import math
import random
import corpus
import common
import bcd_columns
from collections import Counter
from collections import defaultdict

DEALS = 20000
FIVE = ("d", "y", "s", "t", "p")
CENTRE = ("otodaram", "oparairdly", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "olkeedal")


def main() -> None:
    walk_by_share()
    sets_of_hypothesis_5()
    fourteen_of_22()
    by_line_number()
    rare_signs()
    centre()
    procedure_0()
    procedure_1()
    quarters()


def walk_by_share() -> None:
    signs = list(common.F66R_COLUMN)
    pairs = bcd_columns.pairs_of(signs, {})
    real = sum(1 <= pair[3] <= 8 for pair in pairs) / len(pairs)
    rng = random.Random(7)
    as_many = 0
    for _ in range(DEALS):
        dealt = signs[:]
        rng.shuffle(dealt)
        found = bcd_columns.pairs_of(dealt, {})
        as_many += sum(1 <= pair[3] <= 8 for pair in found) / max(1, len(found)) >= real
    print(f"walk of f66r, the share of forward pairs as the measure ({real:.2f}): shuffled order as far in {as_many} of {DEALS}")


def sets_of_hypothesis_5() -> None:
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-" and row.length > 1]
    lines = [row for row in rows if row.place == 1 and not row.opens]
    inside = [row for row in rows if row.place > 1]
    print("\nhypothesis 5: share of words that begin with a sign of the set")
    for label, signs in (("d s q", ("d", "s", "q")), ("d y s t p f q", ("d", "y", "s", "t", "p", "f", "q")), ("d y s t p f k q", ("d", "y", "s", "t", "p", "f", "k", "q"))):
        first = sum(common.glyphs(row.written)[0] in signs for row in lines)
        within = sum(common.glyphs(row.written)[0] in signs for row in inside)
        print(f"  {label}: first words of lines {first} of {len(lines)} ({first / len(lines):.1%}); inside {within} of {len(inside)} ({within / len(inside):.1%})")
        chance = 1.0
        for name, taken in (("prstenec1", 4), ("prstenec3", 2)):
            items = [item.text for item in common.ring(name)]
            free = []
            for at, text in enumerate(items):
                if not common.is_word(name, text):
                    continue

                before = items[at - 1] if at else "|"
                if before == "|" or common.is_word(name, before) or before in common.NOT_WRITTEN:
                    free.append(text)
            good = sum(common.glyphs(word)[0] in signs for word in free)
            chance *= math.comb(good, taken) / math.comb(len(free), taken)
            print(f"     {name}: {good} of its {len(free)} words with no written mark begin so")
        print(f"     six words drawn from the words with no written mark (four of ring 1, two of ring 3) all begin so with chance {chance:.3f}")
    for name in common.RING_NAMES:
        items = [item.text for item in common.ring(name)]
        count = len(items)
        cuts = [at for at in range(count) if at * 4 // count != (at - 1) * 4 // count or at == 0]
        print(f"  {name} by count ({count} items): after the cuts {[items[at] for at in cuts]}; before the cuts {[items[at - 1] for at in cuts]}; the first word after each cut {[next(items[(at + step) % count] for step in range(count) if common.is_word(name, items[(at + step) % count], True)) for at in cuts]}")
        eighths = [at for at in range(count) if at * 8 // count != (at - 1) * 8 // count or at == 0]
        print(f"     eighths: after the cuts {[items[at] for at in eighths]}")


def fourteen_of_22() -> None:
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-" and row.length > 1 and row.place == 1 and not row.opens]
    two = defaultdict(Counter)
    for row in rows:
        word = common.glyphs(row.written)
        if len(word) > 1:
            two[word[1]][word[0]] += 1
    words = "saly soeos defo sar ddal yty dshdy dkals pchchy dal daram dydas saiin daiin dkedar deeodal tchor dal daiin daro teodar dairal".split()
    fits, others = [], []
    for word in words:
        first, second = common.glyphs(word)[:2]
        top = [sign for sign, _ in two[second].most_common(2)]
        rank = [sign for sign, _ in two[second].most_common()].index(first) + 1 if first in two[second] else None
        (fits if first in top else others).append(f"{word}({first} before {second}: rank {rank}, {two[second][first]} of {sum(two[second].values())})")
    print(f"\nhypothesis 0: of the 22 words {len(fits)} carry the first or second commonest first glyph of first words of lines before their second glyph")
    print("  fits:  " + " ".join(fits))
    print("  other: " + " ".join(others))
    among_signs = []
    for word in words:
        first, second = common.glyphs(word)[:2]
        only = Counter({sign: count for sign, count in two[second].items() if sign in FIVE})
        among_signs.append(first in [sign for sign, _ in only.most_common(2)])
    print(f"  the same among the five line signs only (q, o, sh, ch left out of the ranking): {sum(among_signs)} of 22")


def by_line_number() -> None:
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.noise == "-"]
    lines = defaultdict(list)
    for row in rows:
        lines[(row.page, row.locus)].append(row)
    number = 0
    table = defaultdict(Counter)
    for found in lines.values():
        number = 1 if found[0].opens else number + 1
        head = found[0]
        if head.place == 1 and head.letter.startswith("L:"):
            table[min(number, 6)][head.letter[2:]] += 1
    print("\nthe sign taken off by the number of the line in its paragraph:")
    for slot in sorted(table):
        whole = sum(table[slot].values())
        print(f"  line {slot}{'+' if slot == 6 else ''} ({whole}): " + ", ".join(f"{sign} {table[slot][sign] / whole:.0%}" for sign in "ydtsp"))


def rare_signs() -> None:
    every = [row for row in corpus.tokens()]
    with_x = [row for row in every if "x" in row.written and row.page not in ("f57v",)]
    with_v = [row for row in every if "v" in row.written and row.page not in ("f57v",)]
    print(f"\nwords with x outside f57v: {len(with_x)} (in paragraph text {sum(row.kind == 'P' for row in with_x)}; as a single sign {sum(row.written == 'x' for row in with_x)}); words with v outside f57v: {len(with_v)} {[f'{row.page}.{row.locus} {row.written}' for row in with_v]}")
    a_two = sum(1 for row in every if row.kind == "P" and row.noise == "-" and row.length > 1 and row.place > 1 and common.glyphs(row.written)[:2] == ("a", "ii"))
    a_any = sum(1 for row in every if row.kind == "P" and row.noise == "-" and row.length > 1 and row.place > 1 and common.glyphs(row.written)[0] == "a" and len(common.glyphs(row.written)) > 1 and common.glyphs(row.written)[1].startswith("i"))
    print(f"words inside lines that begin with a and a double stroke {a_two}; with a and any run of strokes {a_any}")
    de = [f"{row.page}.{row.locus} {row.written}" for row in every if row.kind == "P" and row.place == 1 and common.glyphs(row.written)[:2] == ("d", "e")]
    dd = [f"{row.page}.{row.locus} {row.written}" for row in every if row.kind == "P" and row.place == 1 and common.glyphs(row.written)[:2] == ("d", "d")]
    print(f"first words of lines on de: {de}; on dd: {dd}")
    pch = [row for row in every if row.kind == "P" and common.glyphs(row.written)[:2] == ("p", "ch")]
    print(f"words on pch in paragraph text {len(pch)}: first of a paragraph {sum(row.place == 1 and row.opens for row in pch)}, first of another line {sum(row.place == 1 and not row.opens for row in pch)}, inside {sum(row.place > 1 for row in pch)}")


def centre() -> None:
    hits = [word for word in CENTRE if common.glyphs(word)[0] in FIVE]
    print(f"\nthe centre: {len(hits)} of {len(CENTRE)} words of the inscriptions begin with d y s t p: first glyphs {Counter(common.glyphs(word)[0] for word in CENTRE).most_common()}")


def procedure_0() -> None:
    """
    The table the wheel carries by hypothesis 0: for every word with no written mark before it that begins
    with a line sign, the sign and the glyph behind it.
    """
    wheel = defaultdict(set)
    bare = Counter()
    for word in "saly soeos defo sar ddal yty dshdy dkals pchchy dal daram dydas saiin daiin dkedar deeodal tchor dal daiin daro teodar dairal".split():
        first, second = common.glyphs(word)[:2]
        wheel[second].add(first)
    for word in "okey otey oty karody qokar okal okal otey ofchey shes aiin otal otodal sheky oteeody".split():
        bare[common.glyphs(word)[0]] += 1
    print("\nprocedure of hypothesis 0 run over lines: the sign the wheel shows before each start of the stem: " + "; ".join(f"{start}: {' '.join(sorted(signs))}" for start, signs in sorted(wheel.items())))
    print(f"  words of the wheel with no written mark that begin otherwise, by first glyph: {dict(bare)}")
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.place == 1 and not row.opens and row.noise == "-"]
    for label, group in (("f66r", [row for row in rows if row.page == "f66r"]), ("f49v", [row for row in rows if row.page == "f49v"]), ("f57r, the other side of the leaf of the wheel", [row for row in rows if row.page == "f57r"]), ("f66v", [row for row in rows if row.page == "f66v"]), ("hand 1, all pages", [row for row in rows if row.hand == "1"]), ("all hands", rows)):
        with_sign = [row for row in group if common.glyphs(row.written)[0] in FIVE and len(common.glyphs(row.written)) > 1]
        fits = [row for row in with_sign if common.glyphs(row.written)[0] in wheel.get(common.glyphs(row.written)[1], ())]
        no_entry = [row for row in with_sign if common.glyphs(row.written)[1] not in wheel]
        other = [row for row in with_sign if common.glyphs(row.written)[1] in wheel and row not in fits]
        print(f"  {label}: lines {len(group)}, with a sign of their own {len(with_sign)}; the wheel shows that sign before that glyph {len(fits)}; it shows another sign {len(other)}; it has no entry for that glyph {len(no_entry)}")
        if len(group) < 60:
            print("     fits: " + " ".join(row.written for row in fits))
            print("     another sign on the wheel: " + " ".join(row.written for row in other))
            print("     no entry: " + " ".join(row.written for row in no_entry))
    inside = [row for row in corpus.tokens() if row.kind == "P" and row.place > 1 and row.noise == "-"]
    with_sign = [row for row in inside if common.glyphs(row.written)[0] in FIVE and len(common.glyphs(row.written)) > 1]
    fits = [row for row in with_sign if common.glyphs(row.written)[0] in wheel.get(common.glyphs(row.written)[1], ())]
    print(f"  words inside lines that begin with d y s t p: {len(with_sign)}; the wheel shows that sign before that glyph {len(fits)} ({len(fits) / len(with_sign):.0%})")
    lines_with = [row for row in rows if common.glyphs(row.written)[0] in FIVE and len(common.glyphs(row.written)) > 1]
    fits = [row for row in lines_with if common.glyphs(row.written)[0] in wheel.get(common.glyphs(row.written)[1], ())]
    print(f"  first words of lines that begin with d y s t p: {len(lines_with)}; the wheel shows that sign before that glyph {len(fits)} ({len(fits) / len(lines_with):.0%})")
    pairs = Counter((common.glyphs(row.written)[0], common.glyphs(row.written)[1]) for row in lines_with)
    print("  the commonest pairs sign + glyph at line starts and whether the wheel has them: " + ", ".join(f"{a}+{b} {count}{'' if a in wheel.get(b, ()) else ' (not on the wheel)'}" for (a, b), count in pairs.most_common(14)))


def procedure_1() -> None:
    rows = [row for row in corpus.tokens() if row.kind == "P" and row.place == 1 and row.noise == "-" and row.length > 1]
    paragraphs = Counter(common.glyphs(row.written)[0] for row in rows if row.opens)
    lines = Counter(common.glyphs(row.written)[0] for row in rows if not row.opens)
    whole_p, whole_l = sum(paragraphs.values()), sum(lines.values())
    middle = sum(paragraphs[sign] for sign in ("k", "p", "f", "t"))
    outer = sum(lines[sign] for sign in ("d", "y", "t"))
    print(f"\nhypothesis 1, step 2: first words of paragraphs ({whole_p}) begin with k p f t (places 7 9 11) {middle} ({middle / whole_p:.0%}); with d y (places 3 15) {paragraphs['d'] + paragraphs['y']}; with s {paragraphs['s']}; with o {paragraphs['o']}; with q {paragraphs['q']}; top: {paragraphs.most_common(8)}")
    print(f"hypothesis 1, step 3: first words of other lines ({whole_l}) begin with d y t {outer} ({outer / whole_l:.0%}); with s {lines['s']} ({lines['s'] / whole_l:.0%}); with p f k {lines['p'] + lines['f'] + lines['k']}; with o {lines['o']}; with q {lines['q']}; top: {lines.most_common(8)}")
    taken = Counter(row.letter for row in corpus.tokens() if row.letter != "-")
    line_taken = {key[2:]: count for key, count in taken.items() if key.startswith("L:")}
    print(f"  signs the rule takes off first words of lines: {line_taken}: d y t {line_taken['d'] + line_taken['y'] + line_taken['t']} of {sum(line_taken.values())}; s {line_taken['s']}; p {line_taken['p']}")


def quarters() -> None:
    print("\nhypothesis 5: the items of ring 4 after and before the cuts by count are printed above; ring 1 and 3 eighths too")


if __name__ == "__main__":
    main()
