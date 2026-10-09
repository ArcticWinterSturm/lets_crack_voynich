"""
Can trial 7 be had from simpler things alone: the signs leaking into the word of the column, the column
following ring 4, or the leaf repeating its own pairs of signs? (the opponent's check, point 2)

Leak      For every word of the column the signs before its lines that are glyphs of the word (strictly, and
          as the table of the page has it: sh as the s of the word, t as its k).
Kept      The leaked signs stay where they are and the other signs of the leaf are dealt among the other
          spots, DEALS times: the words under 171 and the largest count over the places of the row. Next
          to it the dealing of the page (every sign dealt).
Only      Every sign replaced by a glyph of its own word (different glyphs for one word where the word has
          them), DEALS times: what leaking alone would give under 171.
Ring 4    The column of signs taken as a walk along ring 4: thirty-four single signs of ring 4 one after
          another from every start, clockwise and anticlockwise, cut into the groups of the leaf.
Repeats   The leaf by itself, no wheel: the pair of different signs that stands at most words (y and o at
          three), and how often dealing the signs among the lines gives some pair at as many words.
Both      The dealing of the page split by that: of the deals that give six or more words under 171, how
          many have a pair of signs at three or more words.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/leak.py
"""

from __future__ import annotations

import core
import random
import collections
import shuffled_wheel as laid
import f66r_wheel_match as match
import f66r_signs_under_numbers as under

DEALS = 4000
SEED = 20261009
INDEX = 13
ENOUGH = 6
RING_4 = "prstenec4"
AS_THE_PAGE = {"sh": "s", "t": "k"}


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()
    cells = core.cells_by_place(row, core.singles_of(rings))

    print("== the signs that are glyphs of their word ==")
    strict = [leaked(word, signs, {}) for word, signs in column]
    loose = [leaked(word, signs, AS_THE_PAGE) for word, signs in column]
    for (word, signs), of_strict, of_loose in zip(column, strict, loose):
        print(f"  {word:<7} {' '.join(signs):<10} strictly: {' '.join(sign for sign, is_leaked in zip(signs, of_strict) if is_leaked) or '-':<6} as the page: {' '.join(sign for sign, is_leaked in zip(signs, of_loose) if is_leaked) or '-'}")
    print(f"  signs leaked strictly {sum(map(sum, strict))} of {sum(len(signs) for _, signs in column)}, as the page {sum(map(sum, loose))}\n")

    print(f"== the leaked signs kept, the others dealt among the other spots, {DEALS} times ==")
    report("every sign dealt (the page)", cells, [under.deal(column, random.Random(SEED + number)) for number in range(DEALS)])
    report("leaked strictly kept", cells, [dealt_but(column, strict, random.Random(SEED + number)) for number in range(DEALS)])
    report("leaked as the page kept", cells, [dealt_but(column, loose, random.Random(SEED + number)) for number in range(DEALS)])
    print()

    print(f"== every sign replaced by a glyph of its own word, {DEALS} times ==")
    report("glyphs of the word only", cells, [from_own_word(column, random.Random(SEED + number)) for number in range(DEALS)])
    print()

    print("== the column of signs as a walk along ring 4 ==")
    walk = [item[0] for item in rings[RING_4] if under.is_single(item[0])]
    walks = [cut(column, (walk[start:] + walk[:start]) * 2) for start in range(len(walk))]
    walks += [cut(column, (walk[start::-1] + walk[:start:-1]) * 2) for start in range(len(walk))]
    report(f"walks ({len(walks)})", cells, walks)
    print()

    print("== the leaf by itself: the pair of signs that stands at most words ==")
    pair, words = most_repeated(column)
    print(f"  as written: {pair[0]} and {pair[1]} at {words} words")
    for name, paragraphs in (("the whole leaf", None), ("inside paragraphs", laid.paragraphs_of_signs())):
        deals = [under.deal(column, random.Random(SEED + number), paragraphs) for number in range(DEALS)]
        repeats = [most_repeated(again)[1] for again in deals]
        spread = collections.Counter(repeats)
        counts = [core.counts_by_place(core.pairs_of(again), cells)[INDEX][0] for again in deals]
        both = sum(found >= ENOUGH and repeated >= words for found, repeated in zip(counts, repeats))
        print(f"  dealt, {name}: some pair at {words} or more words in {sum(found >= words for found in repeats)} of {DEALS}   ({'  '.join(f'{found}: {spread[found]}' for found in sorted(spread))})")
        print(f"      deals with {ENOUGH} or more words under 171: {sum(found >= ENOUGH for found in counts)}, of them with a pair at {words} or more words: {both}")


def leaked(word: str, signs: list[str], taken_as: dict[str, str]) -> list[bool]:
    glyphs = match.glyphs(word)
    return [sign in glyphs or taken_as.get(sign) in glyphs for sign in signs]


def dealt_but(column: core.Groups, kept: list[list[bool]], rng: random.Random) -> core.Groups:
    """
    The column with the signs marked as kept left in place and the others dealt among the other spots.
    """
    free = [sign for (_, signs), of_word in zip(column, kept) for sign, is_kept in zip(signs, of_word) if not is_kept]
    rng.shuffle(free)
    drawn = iter(free)
    return [(word, [sign if is_kept else next(drawn) for sign, is_kept in zip(signs, of_word)]) for (word, signs), of_word in zip(column, kept)]


def from_own_word(column: core.Groups, rng: random.Random) -> core.Groups:
    out = []
    for word, signs in column:
        glyphs = list(dict.fromkeys(match.glyphs(word)))
        rng.shuffle(glyphs)
        out.append((word, [glyphs[place % len(glyphs)] for place in range(len(signs))]))

    return out


def cut(column: core.Groups, signs: list[str]) -> core.Groups:
    out, at = [], 0
    for word, group in column:
        out.append((word, signs[at : at + len(group)]))
        at += len(group)

    return out


def most_repeated(column: core.Groups) -> tuple[tuple[str, str], int]:
    """
    The pair of different signs that stands together at most words of the column, and at how many.
    """
    together = collections.Counter(pair for of_word in core.pairs_of(column) for pair in of_word)
    return together.most_common(1)[0] if together else (("-", "-"), 0)


def report(name: str, cells: list[core.Cells], columns: list[core.Groups]) -> None:
    at_index, largest = [], []
    for column in columns:
        counts = core.counts_by_place(core.pairs_of(column), cells)
        at_index.append(counts[INDEX][0])
        largest.append(max(found for found, _ in counts))

    spread = collections.Counter(at_index)
    print(f"  {name}: under 171 usually {sorted(at_index)[len(at_index) // 2]}, {ENOUGH} or more in {sum(found >= ENOUGH for found in at_index)} of {len(columns)}; at some place {ENOUGH} or more in {sum(found >= ENOUGH for found in largest)}")
    print("      under 171: " + "  ".join(f"{found}: {spread[found]}" for found in sorted(spread)))


if __name__ == "__main__":
    main()
