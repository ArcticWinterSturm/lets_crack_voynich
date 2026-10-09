"""
Does "in different quarters" do any work in trial 7, and can a sign under 171 tell the quarter? (the
opponent's checks of the hypothesis "171 is the index and the sign before the line says the quarter")

Pairs     The signs that stand under 171 with their quarters, and of all pairs of two different ones how
          many have a place in different quarters (and in opposite ones).
No clause The words of the column with two different signs under 171, quarters not asked.
Dealt     The nine spots under 171 keep their signs and get their quarters anew, DEALS times: by dealing
          the nine quarter numbers among the spots, and by a quarter drawn for each spot. How many words
          then count, and how many with opposite quarters.
Naming    For every sign under 171 the quarters it stands in: which signs name one quarter and which two;
          which quarters have a sign of their own.
Leaf      Every line of the leaf with its sign, the quarter the sign would say, whether the line writes f or
          p (the first glyph of the first word of a paragraph left out, as on the page), and the first
          glyph of the line. The half of the wheel the quarter lies in has f in the row (quarters 1 and 2)
          or p (3 and 4); trial 9 of the page reads f and p as that half.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/quarters.py
"""

from __future__ import annotations

import core
import random
import itertools
import collections
import f66r_figure as leaf
import f66r_line_decoding as decoding
import f66r_signs_under_numbers as under

DEALS = 4000
SEED = 20261009
INDEX = 13
F_LIKE = ("f", "cfh")
P_LIKE = ("p", "cph")
F_HALF = (1, 2)


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()
    pairs = core.pairs_of(column)
    cells = core.cells_by_place(row, core.singles_of(rings))[INDEX]

    print("== the signs under 171 and the pairs of them ==")
    print("  " + "   ".join(f"{sign}: q{','.join(str(quarter) for quarter in sorted(quarters))}" for sign, quarters in sorted(cells.items())))
    couples = list(itertools.combinations(sorted(cells), 2))
    apart = [couple for couple in couples if core.across([couple], cells, None)]
    facing = [couple for couple in couples if core.across([couple], cells, core.OPPOSITE)]
    print(f"  pairs of different signs: {len(couples)}; with a place in different quarters {len(apart)}; in opposite quarters {len(facing)}")
    print(f"  pairs that never stand in different quarters: {', '.join('-'.join(couple) for couple in couples if couple not in apart)}\n")

    print("== words of the column with two different signs under 171 ==")
    any_quarter = [word for (word, _), of_word in zip(column, pairs) if any(one in cells and other in cells for one, other in of_word)]
    different = [word for (word, _), of_word in zip(column, pairs) if core.across(of_word, cells, None)]
    print(f"  quarters not asked: {len(any_quarter)} ({' '.join(any_quarter)})")
    print(f"  in different quarters: {len(different)} ({' '.join(different)})\n")

    print(f"== the nine spots under 171 keep their signs, the quarters dealt anew, {DEALS} times ==")
    spots = [(sign, quarter) for sign, quarters in sorted(cells.items()) for quarter in sorted(quarters)]
    ways = (("the nine quarter numbers dealt among the spots", dealt_quarters), ("a quarter drawn for every spot", drawn_quarters))
    for name, quarters_anew in ways:
        rng = random.Random(SEED)
        words, opposite = [], []
        for _ in range(DEALS):
            again: core.Cells = {}
            for (sign, _), quarter in zip(spots, quarters_anew(spots, rng)):
                again.setdefault(sign, set()).add(quarter)

            words.append(sum(core.across(word, again, None) for word in pairs))
            opposite.append(sum(core.across(word, again, core.OPPOSITE) for word in pairs))

        spread = collections.Counter(words)
        facing_spread = collections.Counter(opposite)
        print(f"  {name}:")
        print(f"    words: usually {sorted(words)[DEALS // 2]}; six or more in {sum(found >= 6 for found in words)} of {DEALS}   ({'  '.join(f'{found}: {spread[found]}' for found in sorted(spread))})")
        print(f"    opposite: usually {sorted(opposite)[DEALS // 2]}; four or more in {sum(found >= 4 for found in opposite)} of {DEALS}   ({'  '.join(f'{found}: {facing_spread[found]}' for found in sorted(facing_spread))})")
    print()

    print("== what a sign under 171 can say ==")
    for sign, quarters in sorted(cells.items()):
        print(f"  {sign:<3} stands in quarter {' and '.join(str(quarter) for quarter in sorted(quarters))}")
    for quarter in range(1, core.QUARTERS + 1):
        own = [sign for sign, quarters in sorted(cells.items()) if quarters == {quarter}]
        shared = [sign for sign, quarters in sorted(cells.items()) if quarter in quarters and len(quarters) > 1]
        print(f"  quarter {quarter}: signs of its own {' '.join(own) or '-'}; signs it shares with another quarter {' '.join(shared) or '-'}")
    print()

    print("== the lines of the leaf: sign, the quarter it would say, f or p in the line, first glyph of the line ==")
    ends = leaf.paragraph_ends()
    first_of_paragraph = True
    told = collections.Counter()
    fits = []
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            quarters = sorted(cells.get(line.sign, ()))
            told["one quarter" if len(quarters) == 1 else "two quarters" if quarters else "no quarter"] += 1
            if not line.locus:
                print(f"  {block.word:<7} {line.sign:<4} quarter {said(quarters):<6} (no line)")
                continue

            written = [list(word) for word in line.written]
            first = written[0][0]
            if first_of_paragraph:
                written[0] = written[0][1:]
            first_of_paragraph = line.locus in ends

            glyphs = [glyph for word in written for glyph in word]
            f_count = sum(glyph in F_LIKE for glyph in glyphs)
            p_count = sum(glyph in P_LIKE for glyph in glyphs)
            verdict = fitting(quarters, f_count, p_count)
            if verdict:
                fits.append((line.locus, line.sign, verdict))
            print(f"  {block.word:<7} {line.sign:<4} quarter {said(quarters):<6} f {f_count} p {p_count}  {verdict:<24} {line.locus}  first glyph {first}")

    print(f"\n  signs of the column: {sum(told.values())}; saying one quarter {told['one quarter']}, two quarters {told['two quarters']}, none {told['no quarter']}")
    print(f"  lines whose sign says one quarter and which write f or p: {len(fits)}; " + "; ".join(f"{locus} ({sign}): {verdict}" for locus, sign, verdict in fits))


def dealt_quarters(spots: list[tuple[str, int]], rng: random.Random) -> list[int]:
    quarters = [quarter for _, quarter in spots]
    rng.shuffle(quarters)
    return quarters


def drawn_quarters(spots: list[tuple[str, int]], rng: random.Random) -> list[int]:
    return [rng.randrange(1, core.QUARTERS + 1) for _ in spots]


def said(quarters: list[int]) -> str:
    return ",".join(str(quarter) for quarter in quarters) or "-"


def fitting(quarters: list[int], f_count: int, p_count: int) -> str:
    """
    Whether the f or p of the line is that of the half of the wheel the sign's quarter lies in; empty when
    the sign says no single quarter or the line has neither.
    """
    if len(quarters) != 1 or not f_count + p_count:
        return ""

    wanted = "f" if quarters[0] in F_HALF else "p"
    has = "f" if f_count > p_count else "p" if p_count > f_count else "both"
    return f"wants {wanted}, has {has}: " + ("fits" if has == wanted else "does not fit")


if __name__ == "__main__":
    main()
