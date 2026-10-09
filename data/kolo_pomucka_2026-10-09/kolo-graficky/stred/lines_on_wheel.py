"""
Play, nothing measured: for every line of f66r the words that stand on the wheel of f57v as items (rings 1, 3, 4,
the inscriptions of the centre and the word outside), and where: the quarter and the angle. A word matches
literally, or after the beginning q is taken off the word of the leaf (qoty for oty). The lines are grouped under the word of
the left column they stand beside, with the signs of the second column.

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
CENTRE = (("otodaram", 56.8), ("oparairdly", 140.5), ("olkeedal", 211.5), ("otardaly", 279.5), ("aralarar", 57.2), ("okeely", 134.6), ("ocfhor", 225.5), ("okear", 225.5), ("arkaldy", 327.2), ("dairal", 317.0))
BOUNDS = (304.0, 44.5, 133.8, 218.8)


def quarter(angle: float) -> int:
    return next(number for number, (start, end) in enumerate(zip(BOUNDS, BOUNDS[1:] + BOUNDS[:1]), 1) if (angle - start) % 360 < (end - start) % 360)


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    places: dict[str, list[tuple[str, float]]] = {}
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in wheel.standing(name):
            if len(item.text) >= 2 and not item.text.isdigit():
                places.setdefault(item.text, []).append((name[-1], item.middle))
    for text, angle in CENTRE:
        places.setdefault(text, []).append(("s", angle))

    lines = {line.number: line.words for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")}
    for word, signs, numbers in BLOCKS:
        print(f"\n== {word}  [{signs}]")
        for number in numbers:
            found = []
            for said in lines[str(number)] if str(number) in lines else lines[number]:
                for shown in (said, said[1:] if said.startswith("q") else None):
                    if shown and shown in places:
                        where = " ".join(f"{ring}:{angle:.0f}°Q{quarter(angle)}" for ring, angle in places[shown])
                        found.append(f"{said}{'' if shown == said else '~' + shown} ({where})")
                        break
            print(f"   {number}: {' '.join(lines[str(number)] if str(number) in lines else lines[number])}")
            print(f"        on the wheel: {';  '.join(found) or '-'}")


if __name__ == "__main__":
    main()
