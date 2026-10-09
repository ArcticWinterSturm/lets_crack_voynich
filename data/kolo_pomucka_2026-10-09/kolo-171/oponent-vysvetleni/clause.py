"""
Is 171 the only place of the row whichever way the rule of trial 7 is put? (the opponent's check)

The rule of the page asks for two different signs of a word under one sign of the row in DIFFERENT quarters.
Two signs on one ray (the SAME quarter) would be as natural a rule for a wheel read along its rays, and so
would no clause at all. Here the three are counted place by place.

Drawn     For every place of the row: the words of f66r with two different signs under it in different
          quarters, in the same quarter, and in any; the signs of the column that are of a kind standing
          under the place (of 31, numbered ones left out).
Laid out  The rings turned by an angle and with their items in a new order, DEALS times each: how often
          some place has as many words as the best place as drawn, for each of the three clauses; and how
          often the best of the three clauses at some place reaches six (the clause chosen after looking).

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/clause.py
"""

from __future__ import annotations

import core
import random
import shuffled_wheel as laid
import f66r_signs_under_numbers as under

DEALS = 4000
SEED = 20261009
CLAUSES = ("different quarters", "same quarter", "any quarter")


def main() -> None:
    row, rings = core.drawn_wheel()
    column = core.column_of_leaf()
    pairs = core.pairs_of(column)
    letters = [sign for _, signs in column for sign in under.letters_of(signs)]

    print("== the wheel as drawn, place by place ==")
    cells = core.cells_by_place(row, core.singles_of(rings))
    drawn = [counted(pairs, place) for place in cells]
    for place, found in enumerate(drawn):
        words = {clause: [word for (word, _), of_word in zip(column, pairs) if fits(of_word, cells[place], clause)] for clause in CLAUSES}
        covered = sum(sign in cells[place] for sign in letters)
        standing = "  ".join(f"{sign} q{','.join(str(quarter) for quarter in sorted(quarters))}" for sign, quarters in sorted(cells[place].items()))
        print(f"  {place + 1:>2} {laid.said(row, place):<7} different {found[0]}  same {found[1]}  any {found[2]}   signs of the column of its kinds {covered:>2} of {len(letters)}   {standing}")
        if found[2]:
            print(f"       different: {' '.join(words['different quarters']) or '-'}; same: {' '.join(words['same quarter']) or '-'}")
    best = [max(found[clause] for found in drawn) for clause in range(len(CLAUSES))]
    print(f"  best place: different {best[0]}, same {best[1]}, any {best[2]}\n")

    for way, laid_out in (("angle", laid.angle_turned), ("order", laid.reordered)):
        rng = random.Random(SEED)
        as_many = [0, 0, 0]
        any_clause = 0
        for _ in range(DEALS):
            again = [counted(pairs, place) for place in core.cells_by_place(row, core.singles_of(laid_out(rings, rng)))]
            largest = [max(found[clause] for found in again) for clause in range(len(CLAUSES))]
            for clause in range(len(CLAUSES)):
                as_many[clause] += largest[clause] >= best[clause]
            any_clause += max(largest) >= 6

        print(f"== {way}, {DEALS} wheels ==")
        for clause, name in enumerate(CLAUSES):
            print(f"  {name}: some place with {best[clause]} or more words in {as_many[clause]}")
        print(f"  six or more words at some place under at least one of the three clauses: {any_clause}\n")


def counted(pairs: list[list[tuple[str, str]]], cells: core.Cells) -> tuple[int, int, int]:
    return tuple(sum(fits(word, cells, clause) for word in pairs) for clause in CLAUSES)


def fits(pairs: list[tuple[str, str]], cells: core.Cells, clause: str) -> bool:
    for one, other in pairs:
        ones, others = cells.get(one, set()), cells.get(other, set())
        if not ones or not others:
            continue

        if clause == "any quarter":
            return True

        if clause == "same quarter" and ones & others:
            return True

        if clause == "different quarters" and any(quarter != other_quarter for quarter in ones for other_quarter in others):
            return True

    return False


if __name__ == "__main__":
    main()
