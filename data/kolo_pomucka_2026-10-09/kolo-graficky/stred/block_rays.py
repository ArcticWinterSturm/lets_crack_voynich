"""
Play with one control: do the words of the lines of a block of f66r (a word of the left column, its signs and
the lines beside it) stand on the wheel on the rays of the signs of that block?

A word of a line counts when it is an item of ring 1, 3 or 4 (two glyphs and more), literally or with the q taken
off the word of the leaf. It fits when one of its places on the wheel covers (within REACH degrees) the middle of
a sign of the row that is one of the signs of the block (f and p are one sign, 195 is 172, r is the fourth and
the twelfth place). The control gives every block the signs of another block (all fifteen shifts) and says how
many fit then. Only "fits at k of n" is printed.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from q_marker import read_lines

BLOCKS = (
    ("rary", "y o", (50, 51)), ("sals", "s sh", (52, 53)), ("qor", "y d o", (54, 55, 56)), ("dary", "f 169", (57, 58)),
    ("ykeol", "x air d", (59, 60, 61)), ("saly", "sh", (62,)), ("-", "y", (63,)), ("salf", "f f", (64, 65)), ("fary", "y", (66,)),
    ("qotesy", "d s f", (67, 68, 69)), ("ykaly", "c 172", (70, 71)), ("doly", "x", (72,)), ("saiin", "o 195 l", (73, 74, 75)),
    ("qokal", "r t", (76, 77)), ("qolsa", "o x p", (78, 79, 80)), ("raral", "d", (81,)),
)
ROW = {"f": ("f", "p"), "p": ("f", "p"), "169": ("169v",), "195": ("172",), "r": ("r", "r?")}
REACH = 1.0


def rays(wheel: virtual.Wheel, signs: str) -> list[float]:
    wanted = {name for sign in signs.split() for name in ROW.get(sign, (sign,))}
    return [item.middle for item in wheel.standing("prstenec2") if item.shown in wanted]


def on_ray(item: virtual.Standing, angles: list[float]) -> bool:
    return any((angle - item.start + REACH) % 360 <= (item.end - item.start) % 360 + 2 * REACH for angle in angles)


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    places: dict[str, list[virtual.Standing]] = {}
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in wheel.standing(name):
            if len(item.text) >= 2 and not item.text.isdigit():
                places.setdefault(item.text, []).append(item)
    lines = {int(line.number): line.words for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")}

    found = []
    for word, signs, numbers in BLOCKS:
        for number in numbers:
            for said in lines[number]:
                shown = said if said in places else said[1:] if said.startswith("q") and said[1:] in places else None
                if shown:
                    found.append((word, signs, number, said, shown))

    def fitting(shift: int) -> list[tuple[str, str, int, str, str]]:
        out = []
        for word, signs, number, said, shown in found:
            block = next(place for place, given in enumerate(BLOCKS) if given[0] == word and number in given[2])
            taken = BLOCKS[(block + shift) % len(BLOCKS)][1]
            if any(on_ray(item, rays(wheel, taken)) for item in places[shown]):
                out.append((word, taken, number, said, shown))
        return out

    own = fitting(0)
    print(f"words of the lines that are items of the wheel: {len(found)}")
    print(f"on a ray of a sign of their own block: {len(own)} of {len(found)}")
    for word, signs, number, said, shown in own:
        print(f"   {word:<7} [{signs}]  line {number}: {said}")
    others = [len(fitting(shift)) for shift in range(1, len(BLOCKS))]
    print(f"with the signs of another block (fifteen shifts): {' '.join(str(count) for count in others)}; mean {sum(others) / len(others):.1f} of {len(found)}")

    print("\nonly the sign d: items on a ray of d, in the blocks with d and in the others")
    d_rays = rays(wheel, "d")
    with_d = [given for given in found if "d" in given[1].split()]
    without = [given for given in found if "d" not in given[1].split()]
    for said, group in (("blocks with d", with_d), ("blocks without d", without)):
        hits = [given for given in group if any(on_ray(item, d_rays) for item in places[given[4]])]
        print(f"   {said}: {len(hits)} of {len(group)}: {' '.join(f'{given[3]}({given[2]})' for given in hits)}")


if __name__ == "__main__":
    main()
