"""
Does a wheel laid out anew have SOME place of the row under which two different signs of six or more words
of the column of f66r stand in different quarters? (the opponent's main check of trial 7 of the chapter
"The wheel is a decipherment aid"; the place 171 was found after looking, so the question is put for any place)

Drawn     The wheel as drawn, place by place of the row: the single signs of rings 1, 3 and 4 under it with
          their quarters, the words that count there and those with opposite quarters.
Laid out  The row stays; rings 1, 3 and 4 are laid out anew DEALS times in five ways, and each time the
          largest count over the seventeen places is taken:
            angle     every ring turned by an angle of its own
            places    every ring turned by a whole number of places of the row
            order     the items of every ring in a new order (widths kept, the gaps left where they are),
                      the ring then turned by an angle
            in ring   the single signs of a ring dealt among the spots of single signs of that ring
            across    the single signs dealt among the spots of single signs of all three rings
          and ring 4 alone turned to each of the other 67 places (the check of the page, asked for any place).
Dealt     The wheel as drawn and the signs of the leaf dealt again among its lines (the check of the page),
          with the largest count over the seventeen places instead of the count under the numbered signs;
          inside the paragraphs twice, as the script of the page assigns the sign without a line and with it
          assigned to the line before it.

No merging of glyphs; signs are compared as the page reads them.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/shuffled_wheel.py
"""

from __future__ import annotations

import core
import random
import collections
import f66r_figure as leaf
import f66r_line_decoding as decoding
import f66r_signs_under_numbers as under

DEALS = 4000
SEED = 20261009
ENOUGH = 6
ENOUGH_OPPOSITE = 4
CHECKED = 40


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()
    pairs = core.pairs_of(column)

    print("== the wheel as drawn, place by place of the row ==")
    cells = core.cells_by_place(row, core.singles_of(rings))
    for place, (found, opposite) in enumerate(core.counts_by_place(pairs, cells)):
        standing = "  ".join(f"{sign} q{','.join(str(quarter) for quarter in sorted(quarters))}" for sign, quarters in sorted(cells[place].items()))
        words = " ".join(word for (word, _), of_word in zip(column, pairs) if core.across(of_word, cells[place], None))
        print(f"  {place + 1:>2} {said(row, place):<7} singles {sum(len(quarters) for quarters in cells[place].values())}  words {found} opposite {opposite}   {standing:<44} {words}")
    print()

    check(row, rings)

    print(f"== the wheel laid out anew, {DEALS} times each way: the largest count over the seventeen places ==")
    ways = (("angle", angle_turned), ("places", place_turned), ("order", reordered), ("in ring", relabelled_in_ring), ("across", relabelled_across))
    for name, laid_out in ways:
        rng = random.Random(SEED)
        report(name, [largest(row, laid_out(rings, rng), pairs) for _ in range(DEALS)])

    others = [largest(row, rings | {under.INNER: core.turned(rings[under.INNER], places * 360 / core.PLACES)}, pairs) for places in range(1, core.PLACES)]
    report("ring 4 by places", others)
    print()

    print(f"== the wheel as drawn, the signs of the leaf dealt again among its lines, {DEALS} times ==")
    singles = core.singles_of(rings)
    cells = core.cells_by_place(row, singles)
    said_paragraphs = (("the whole leaf", None), ("inside paragraphs, as the page's script", under.paragraphs_of_signs()), ("inside paragraphs, sign without a line with the line before", paragraphs_of_signs()))
    for name, paragraphs in said_paragraphs:
        dealt = [core.pairs_of(under.deal(column, random.Random(SEED + number), paragraphs)) for number in range(DEALS)]
        report(name, [largest_of(core.counts_by_place(again, cells)) for again in dealt])


def said(row: core.Ring, place: int) -> str:
    return "/".join(dict.fromkeys(row[place + quarter * core.QUARTER][0] for quarter in range(core.QUARTERS)))


def check(row: core.Ring, rings: dict[str, core.Ring]) -> None:
    """
    The fast table against the test of the repository's script, on the drawn wheel and on CHECKED turned ones.
    """
    rng = random.Random(SEED)
    wheels = [rings] + [angle_turned(rings, rng) for _ in range(CHECKED)]
    same = sum(core.cells_by_place(row, core.singles_of(wheel)) == core.cells_by_place_slowly(row, core.singles_of(wheel)) for wheel in wheels)
    print(f"== check: the fast table gives the same as the script's test on {same} of {len(wheels)} wheels ==\n")


def largest(row: core.Ring, rings: dict[str, core.Ring], pairs: list[list[tuple[str, str]]]) -> tuple[int, int, bool]:
    return largest_of(core.counts_by_place(pairs, core.cells_by_place(row, core.singles_of(rings))))


def largest_of(counts: list[tuple[int, int]]) -> tuple[int, int, bool]:
    """
    The largest count of words at one place, the largest count of opposite ones, and whether one place has
    both ENOUGH words and ENOUGH_OPPOSITE opposite ones.
    """
    found, opposite = core.most(counts)
    return found, opposite, any(words >= ENOUGH and facing >= ENOUGH_OPPOSITE for words, facing in counts)


def report(name: str, tried: list[tuple[int, int, bool]]) -> None:
    spread = collections.Counter(found for found, _, _ in tried)
    typical = sorted(found for found, _, _ in tried)[len(tried) // 2]
    print(f"  {name}: {ENOUGH} or more words at some place {sum(found >= ENOUGH for found, _, _ in tried)} of {len(tried)}; {ENOUGH_OPPOSITE} or more opposite at some place {sum(opposite >= ENOUGH_OPPOSITE for _, opposite, _ in tried)}; both at one place {sum(both for _, _, both in tried)}; usually {typical}")
    print("      largest count: " + "  ".join(f"{found}: {spread[found]}" for found in sorted(spread)))


def angle_turned(rings: dict[str, core.Ring], rng: random.Random) -> dict[str, core.Ring]:
    return {name: core.turned(ring, rng.uniform(0, 360)) for name, ring in rings.items()}


def place_turned(rings: dict[str, core.Ring], rng: random.Random) -> dict[str, core.Ring]:
    return {name: core.turned(ring, rng.randrange(core.PLACES) * 360 / core.PLACES) for name, ring in rings.items()}


def reordered(rings: dict[str, core.Ring], rng: random.Random) -> dict[str, core.Ring]:
    return {name: in_new_order(ring, rng) for name, ring in rings.items()}


def in_new_order(ring: core.Ring, rng: random.Random) -> core.Ring:
    """
    The items of the ring in a random order: each keeps its width, the gaps stay in their places of the
    sequence, and the ring starts at a random angle.
    """
    gaps = [(following[1] - item[2]) % 360 for item, following in zip(ring, ring[1:] + ring[:1])]
    moved = [(text, (end - start) % 360) for text, start, end in ring]
    rng.shuffle(moved)
    at = rng.uniform(0, 360)
    laid = []
    for (text, width), gap in zip(moved, gaps):
        laid.append((text, at % 360, (at + width) % 360))
        at += width + gap

    return laid


def relabelled_in_ring(rings: dict[str, core.Ring], rng: random.Random) -> dict[str, core.Ring]:
    return {name: relabelled(ring, rng) for name, ring in rings.items()}


def relabelled_across(rings: dict[str, core.Ring], rng: random.Random) -> dict[str, core.Ring]:
    names = list(rings)
    together = relabelled([item for name in names for item in rings[name]], rng)
    out, at = {}, 0
    for name in names:
        out[name] = together[at : at + len(rings[name])]
        at += len(rings[name])

    return out


def relabelled(ring: core.Ring, rng: random.Random) -> core.Ring:
    """
    The single signs dealt among the spots where a single sign stands; every spot keeps its angles.
    """
    spots = [place for place, item in enumerate(ring) if under.is_single(item[0])]
    texts = [ring[place][0] for place in spots]
    rng.shuffle(texts)
    out = list(ring)
    for place, text in zip(spots, texts):
        out[place] = (text, ring[place][1], ring[place][2])

    return out


def paragraphs_of_signs() -> list[int]:
    """
    For every sign of the column the paragraph of its line; a sign without a line goes with the line
    before it (what the docstring of the page's script says it does).
    """
    ends = leaf.paragraph_ends()
    paragraphs, paragraph, closed = [], 0, False
    for block in decoding.blocks_of_leaf():
        for line in block.lines:
            if line.locus and closed:
                paragraph += 1
                closed = False

            paragraphs.append(paragraph)
            closed = closed or line.locus in ends

    return paragraphs


if __name__ == "__main__":
    main()
