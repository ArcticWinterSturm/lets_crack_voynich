"""
How much of trial 7 stands on the reading of single signs of the wheel and on which signs are taken with
which word of the column? (the opponent's check)

Readings  The count of words under 171 and the largest count over the seventeen places of the row, with the
          signs of the wheel read otherwise: the sign of ring 4 at 111 degrees as the transliteration has it
          (a, with a question mark), the sign of ring 3 at 199 degrees as the transliteration has it ({ch'},
          no sign of the leaf), the three hooks of ring 4 the transliteration gives as [s:r] read r, all six
          hooks of ring 4 read s, and r and s taken as one sign on the wheel and on the leaf.
Words     Which words of the column lose their place under 171 when each single spot under it is taken
          away: how many words stand on one sign of the wheel.
Groups    The same count with the signs of the leaf taken with the words in other ways: every sign with the
          word nearest to it (heights of data/f66r_sloupce.tsv), pairs of signs in the order of the column
          (seventeen pairs), and the blocks of the page begun one sign earlier.

Nothing is dealt here; the counts are those of the wheel as drawn.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/readings.py
"""

from __future__ import annotations

import core
import f66r_figure as leaf
import f66r_wheel_match as match
import f66r_signs_under_numbers as under

INDEX = 13
RING_3 = "prstenec3"
RING_4 = "prstenec4"
DOUBTED_Y = 111.40
DOUBTED_SH = 198.90
WAVERING_HOOKS = (22.45, 135.30, 280.05)
OTHER_HOOKS = (321.15, 67.30, 103.95)
ONE_SIGN = {"r": "s"}


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()

    print("== other readings of the wheel ==")
    readings = (
        ("as the page reads it", rings, column),
        ("ring 4 at 111 degrees read a", reread(rings, RING_4, {DOUBTED_Y: "a"}), column),
        ("ring 3 at 199 degrees read ch'", reread(rings, RING_3, {DOUBTED_SH: "ch'"}), column),
        ("both as the transliteration has them", reread(reread(rings, RING_4, {DOUBTED_Y: "a"}), RING_3, {DOUBTED_SH: "ch'"}), column),
        ("the three [s:r] hooks of ring 4 read r", reread(rings, RING_4, dict.fromkeys(WAVERING_HOOKS, "r")), column),
        ("all six hooks of ring 4 read s", reread(rings, RING_4, dict.fromkeys(OTHER_HOOKS, "s")), column),
        ("r and s one sign, on the wheel and on the leaf", as_one(rings), [(word, [ONE_SIGN.get(sign, sign) for sign in signs]) for word, signs in column]),
    )
    for name, wheel, groups in readings:
        print(f"  {name:<48} {counted(row, wheel, groups)}")
    print()

    print("== each single spot under 171 taken away ==")
    singles = core.singles_of(rings)
    pairs = core.pairs_of(column)
    for spot in singles:
        if not any(core.stands_under(spot, row[INDEX + quarter * core.QUARTER]) for quarter in range(core.QUARTERS)):
            continue

        left = core.cells_by_place(row, [item for item in singles if item != spot])[INDEX]
        kept = [word for (word, _), of_word in zip(column, pairs) if core.across(of_word, left, None)]
        lost = [word for (word, _), of_word in zip(column, pairs) if core.across(of_word, core.cells_by_place(row, singles)[INDEX], None) and word not in kept]
        print(f"  {spot[0]:<3} at {spot[1]:6.1f}°: words left {len(kept)}; lost: {' '.join(lost) or '-'}")
    print()

    print("== the signs of the leaf taken with the words in other ways ==")
    rows = leaf.read_rows()
    groupings = (
        ("as the page takes them (from the nearest sign down)", column),
        ("every sign with the word nearest to it", nearest_word(rows)),
        ("pairs of signs in the order of the column", in_pairs(rows)),
        ("the blocks of the page begun one sign earlier", begun_earlier(rows)),
    )
    for name, groups in groupings:
        print(f"  {name}:")
        print("      " + " | ".join(f"{word}: {' '.join(signs)}" for word, signs in groups))
        print(f"      {counted(row, rings, groups)}")


def counted(row: core.Ring, rings: dict[str, core.Ring], groups: core.Groups) -> str:
    pairs = core.pairs_of(groups)
    cells = core.cells_by_place(row, core.singles_of(rings))
    counts = core.counts_by_place(pairs, cells)
    words = [word for (word, _), of_word in zip(groups, pairs) if core.across(of_word, cells[INDEX], None)]
    largest, _ = core.most(counts)
    return f"under 171: {counts[INDEX][0]} words, {counts[INDEX][1]} opposite ({' '.join(words) or '-'}); largest over the places {largest}"


def reread(rings: dict[str, core.Ring], name: str, readings: dict[float, str]) -> dict[str, core.Ring]:
    """
    The rings with the items of one ring that start at the given angles read as told.
    """
    changed = [(next((text for start, text in readings.items() if abs(item[1] - start) < 0.01), item[0]), item[1], item[2]) for item in rings[name]]
    if sum(new[0] != old[0] for new, old in zip(changed, rings[name])) != len(readings):
        raise ValueError(f"{name}: not every item to be read anew was found")

    return rings | {name: changed}


def as_one(rings: dict[str, core.Ring]) -> dict[str, core.Ring]:
    return {name: [(ONE_SIGN.get(text, text), start, end) for text, start, end in ring] for name, ring in rings.items()}


def nearest_word(rows: dict) -> core.Groups:
    words = rows["slovo"]
    groups: core.Groups = [(word.text, []) for word in words]
    for sign in rows["znak"]:
        nearest = min(range(len(words)), key=lambda place: abs(words[place].middle - sign.middle))
        groups[nearest][1].append(match.shown(sign.text))

    return groups


def in_pairs(rows: dict) -> core.Groups:
    signs = [match.shown(sign.text) for sign in rows["znak"]]
    return [(f"pair {place // 2 + 1}", signs[place : place + 2]) for place in range(0, len(signs), 2)]


def begun_earlier(rows: dict) -> core.Groups:
    signs = rows["znak"]
    words = rows["slovo"]
    firsts = [max(min(range(len(signs)), key=lambda place: abs(signs[place].middle - word.middle)) - 1, 0) for word in words]
    return [(word.text, [match.shown(sign.text) for sign in signs[first:last]]) for word, first, last in zip(words, firsts, firsts[1:] + [len(signs)])]


if __name__ == "__main__":
    main()
