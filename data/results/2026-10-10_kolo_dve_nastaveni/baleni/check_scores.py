"""
Check of the scoring in packing.py: four frozen variants counted again by plain loops, without the
tables and without numpy, on the design blocks and on the held-out blocks, and the shuffle mean of
one of them drawn again by hand.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > check_scores_run.txt
"""

from __future__ import annotations

import random
import packing

ROW = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "169v", "t", "r?", "170", "171", "y", "c", "172"]
RING4 = [item["text"] for item in packing.PACK["ring4"]]
BENCH_AS_C = {"ch": "c", "sh": "c", "p": "f"}
SHUFFLES = 3000


def main() -> None:
    design = packing.transcript_blocks(packing.DESIGN)
    held_out = packing.transcript_blocks(packing.HELD_OUT_TRANSCRIPT) + packing.project_only_blocks()
    checks = (
        ((("G4", 2), "penult", 0, 1), bucket_row_to_ring4),
        ((("SIGN-", "R4Q"), "penult", 0, 1), cell_in_quarter_minus_sign),
        ((("PAIR+", "R4Q"), "first", 0, 1), cell_in_quarter_plus_pair),
        ((("ZERO",), "after_e", 0, 0), same_sign_after_e),
    )
    for variant, plain_of_line in checks:
        for name, blocks in (("design", design), ("held-out", held_out)):
            by_hand = sum(agreeing(plain_of_line(block, one), plain_of_line(block, two)) for block in blocks for one in range(len(block.lines)) for two in range(one + 1, len(block.lines)))
            print(f"{packing.name_of(variant):45s} {name:8s} by hand {by_hand:3d}  packing.score {packing.score(variant, blocks, packing.REAL):3d}")

    rng = random.Random(11)
    total = 0
    for _ in range(SHUFFLES):
        for block in held_out:
            lines = [same_sign_after_e(block, at) for at in range(len(block.lines))]
            for line in lines[1:]:
                rng.shuffle(line)

            total += sum(agreeing(lines[one], lines[two]) for one in range(len(lines)) for two in range(one + 1, len(lines)))

    print(f"\nZERO | after_e on the held-out blocks: shuffle mean by hand {total / SHUFFLES:.2f} (heldout_run.txt gives 10.82)")


def agreeing(one: list, two: list) -> int:
    return sum(first is not None and first == second for first, second in zip(one, two))


def bucket_row_to_ring4(block: packing.Block, at: int) -> list:
    """
    G4 with two quarters, second-to-last glyph, bench as c: row cells from the line's sign to the
    carried sign two quarters on, times 9/17, give the cell of ring4 whose item is read.
    """
    setting = row_place(block.lines[at].sign)
    plain = []
    for unit in block.lines[at].units:
        place = row_place(unit[-2]) if len(unit) > 1 else None
        if setting is None or place is None:
            plain.append(None)
            continue

        cell = round(((place - setting + 34) % 68) * 9 / 17) % 36
        plain.append(RING4[cell] if cell < 35 else "bar")

    return plain


def row_place(sign: str) -> int | None:
    sign = as_sign(sign)
    return ROW.index(sign) if sign in ROW else None


def as_sign(sign: str) -> str:
    """
    The conventions of the family: a gallows inside a bench is the plain gallows, p is f, a bench is
    the sign c, 169 is 169v and air is ar.
    """
    sign = packing.GALLOWS.get(packing.sign_token(sign), packing.sign_token(sign))
    return BENCH_AS_C.get(sign, sign)


def cell_in_quarter_minus_sign(block: packing.Block, at: int) -> list:
    setting = cell_in_quarter(block.lines[at].sign)
    plain = []
    for unit in block.lines[at].units:
        cell = cell_in_quarter(unit[-2]) if len(unit) > 1 else None
        plain.append(None if setting is None or cell is None else (cell - setting) % 9)

    return plain


def cell_in_quarter(sign: str) -> int | None:
    sign = as_sign(sign)
    return RING4.index(sign) % 9 if sign in RING4 else None


def cell_in_quarter_plus_pair(block: packing.Block, at: int) -> list:
    here = cell_in_quarter(block.lines[at].sign)
    there = cell_in_quarter(block.lines[(at + 1) % len(block.lines)].sign)
    plain = []
    for unit in block.lines[at].units:
        cell = cell_in_quarter(unit[0])
        plain.append(None if here is None or there is None or cell is None else (cell + here - there) % 9)

    return plain


def same_sign_after_e(block: packing.Block, at: int) -> list:
    plain = []
    for unit in block.lines[at].units:
        if "e" not in unit:
            plain.append(None)
            continue

        place = unit.index("e")
        while place < len(unit) and unit[place] == "e":
            place += 1

        sign = unit[place] if place < len(unit) else None
        plain.append({"f": "p", "cfh": "p", "cph": "p", "ckh": "k", "cth": "t"}.get(sign, sign))

    return plain


if __name__ == "__main__":
    main()
