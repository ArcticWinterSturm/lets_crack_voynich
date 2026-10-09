"""
Opponent's recount of the two candidates the seeker calls dead (K6, K7) and of one count of his dead ends.

K6   Alberti's first way taken word for word: the mark v of ring 4 is turned under the sign of the line in
     the row (its first place); does the first glyph of the line then stand under a numbered sign of the
     row? Counted for the lines whose sign is in the row and whose first glyph ring 4 carries. Control:
     the same with the ring turned for the sign of every other line.
K7   The sign of the line as an address: is the first word of the line that is an item of rings 1, 3 or 4
     (merged; equal or one glyph apart) under the sign of its line or one place beside? Beside it the
     share of the 17 signs that would do as well.
Q    Words of the leaf that are an item of the wheel beginning with o: do they carry q, and does the word
     before them end in y?

Merged here: q before o dropped, edy read as ey, t as k, f as p, sh as ch, cth as ckh, cfh as cph, a run
of i one glyph, a run of e one glyph.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import oplib
import f57v_virtual_wheel as virtual

NUMBERED = {"169v", "170", "171", "172"}
ROW_NAME = {"169": "169v", "195": "172"}
SAME = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
EXTRA = ("p", "t", "k", "f", "y", "d", "s")


def main() -> None:
    leaf = oplib.f66r()
    k6(leaf)
    k7(leaf)
    q_before_o(leaf)


def k6(leaf: list[oplib.LeafLine]) -> None:
    print("== K6: v of ring 4 under the sign of the line; the first glyph of the line under a numbered sign? ==")
    home = oplib.build_wheel()
    row = home.standing(oplib.ROW)
    turns = {}
    for line in leaf:
        place = next((sign for sign in row if sign.text in row_names(line.sign)), None)
        if place is not None:
            index = next(item for item in home.standing(oplib.INNER) if item.text == "v")
            turns[line.number] = (place.middle - index.middle + 180) % 360 - 180

    judged = [line for line in leaf if line.number in turns and first_glyph_on_ring(home, line)]
    own = sum(under_numbered(turns[line.number], line) for line in judged)
    print(f"  lines whose sign is in the row and whose first glyph ring 4 carries: {len(judged)}; first glyph under a numbered sign with the ring turned for their own sign: {own}")
    other = [under_numbered(turn, line) for line in judged for number, turn in turns.items() if number != line.number]
    print(f"  the same lines with the ring turned for the sign of another line: {sum(other)} of {len(other)}, that is {sum(other) / len(other) * len(judged):.1f} of {len(judged)}")

    index = next(item for item in home.standing(oplib.INNER) if item.text == "v")
    for quarter in range(4):
        quarter_turns = {}
        for line in judged:
            places = [sign for sign in row if sign.text in row_names(line.sign)]
            quarter_turns[line.number] = (places[quarter].middle - index.middle + 180) % 360 - 180

        hits = sum(under_numbered(quarter_turns[line.number], line) for line in judged)
        cross = [under_numbered(turn, line) for line in judged for number, turn in quarter_turns.items() if number != line.number]
        print(f"  v under the place of the sign in quarter {quarter + 1}: {hits} of {len(judged)}; with the sign of another line {sum(cross) / len(cross) * len(judged):.1f} of {len(judged)}")


def k7(leaf: list[oplib.LeafLine]) -> None:
    print("\n== K7: the first word that is an item of the wheel, under the sign of its line? ==")
    wheel = oplib.build_wheel()
    row = wheel.standing(oplib.ROW)
    stock = [(merged(item.text), item) for name in (oplib.OUTER, oplib.THIRD, oplib.INNER) for item in wheel.standing(name) if len(merged(item.text)) >= 3 and not item.text.isdigit()]
    judged = hits = 0
    price = 0.0
    for line in leaf:
        wanted = row_names(line.sign)
        if not any(sign.text in wanted for sign in row):
            continue

        covered = covered_signs(row, stock, line)
        if covered is None:
            continue

        judged += 1
        hits += bool({same_ninth(name) for name in wanted} & covered)
        price += len(covered) / oplib.PLACES

    print(f"  lines judged {judged}; under their sign or one place beside {hits}; if the sign did not matter about {price:.1f}")


def q_before_o(leaf: list[oplib.LeafLine]) -> None:
    print("\n== q before o on the leaf, for words that are an item of the wheel beginning with o ==")
    wheel = oplib.build_wheel()
    items = {merged(item.text) for name in (oplib.OUTER, oplib.THIRD, oplib.INNER) for item in wheel.standing(name) if len(merged(item.text)) >= 3 and item.text.startswith("o")}
    tally = {(True, True): 0, (True, False): 0, (False, True): 0, (False, False): 0}
    for line in leaf:
        for before, word in zip(line.words, line.words[1:]):
            if merged(word) in items:
                tally[(word.startswith("q"), before.endswith("y"))] += 1

    after_y = tally[(True, True)] + tally[(False, True)]
    after_other = tally[(True, False)] + tally[(False, False)]
    print(f"  after a word in y: q in {tally[(True, True)]} of {after_y}; after another word: q in {tally[(True, False)]} of {after_other}")


def row_names(sign: str) -> set[str]:
    name = ROW_NAME.get(sign, sign)
    return {"f", "p"} if name in ("f", "p") else {name}


def same_ninth(name: str) -> str:
    return "f" if name == "p" else name


def first_glyph_on_ring(wheel: virtual.Wheel, line: oplib.LeafLine) -> bool:
    first = oplib.glyphs(line.words[0])[0]
    return any(item.text == first for item in wheel.standing(oplib.INNER))


def under_numbered(turn: float, line: oplib.LeafLine) -> bool:
    wheel = oplib.build_wheel()
    wheel.turn(oplib.INNER, turn)
    row = wheel.standing(oplib.ROW)
    first = oplib.glyphs(line.words[0])[0]
    for item in wheel.standing(oplib.INNER):
        if item.text != first:
            continue

        near = min(row, key=lambda sign: virtual.apart(sign.middle, item.middle))
        if virtual.apart(near.middle, item.middle) <= oplib.REACH and near.text in NUMBERED:
            return True

    return False


def covered_signs(row: list[virtual.Standing], stock: list[tuple[tuple[str, ...], virtual.Standing]], line: oplib.LeafLine) -> set[str] | None:
    """
    The signs of the row over the items of the first word of the line that has an item, one place to each
    side included; None when no word of the line has one.
    """
    for place, word in enumerate(line.words):
        shapes = [merged(word)]
        if place == 0 and oplib.glyphs(word)[0] in EXTRA and len(oplib.glyphs(word)) > 3:
            shapes.append(merged("".join(oplib.glyphs(word)[1:])))

        found = [item for shape, item in stock if any(glyphs_apart(mine, shape) <= 1 for mine in shapes)]
        if not found:
            continue

        covered = set()
        for item in found:
            over = [index for index, sign in enumerate(row) if item.covers(sign.middle)]
            if not over:
                over = [min(range(len(row)), key=lambda index: virtual.apart(row[index].middle, item.middle))]

            for index in over:
                covered.update(same_ninth(row[(index + step) % len(row)].text) for step in (-1, 0, 1))

        return covered

    return None


def merged(word: str) -> tuple[str, ...]:
    word = re.sub(r"^q(?=o)", "", word.replace(",", ""))
    word = re.sub(r"edy$", "ey", word)
    out: list[str] = []
    for glyph in oplib.glyphs(word):
        glyph = "i" if glyph.startswith("i") else SAME.get(glyph, glyph)
        if glyph == "e" and out and out[-1] == "e":
            continue

        out.append(glyph)

    return tuple(out)


def glyphs_apart(one: tuple[str, ...], other: tuple[str, ...]) -> int:
    if one == other:
        return 0

    if len(one) == len(other):
        return 1 if sum(a != b for a, b in zip(one, other)) == 1 else 2

    short, long = sorted((one, other), key=len)
    if len(long) - len(short) != 1:
        return 2

    return 1 if any(long[:cut] + long[cut + 1:] == short for cut in range(len(long))) else 2


if __name__ == "__main__":
    main()
