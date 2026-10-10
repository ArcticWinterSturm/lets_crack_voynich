"""
The play of RemoteFox on the two wheels (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 21; RemoteFox, 10. 10. 2026: "align the letters, take the words
apart and jump over the segments"; "when you align y and o and then look up the signs of the words, many give
nothing, but something always comes out"; "xmy dar lvk fell out of the first three words at rary/y").

Aligned   The turns of the inner wheel (rings 3 and 4 as one piece) at which the two signs before the lines
          of a word of the column of f66r face each other both ways: the first on ring 4 under the second in
          the row and the second on ring 4 under the first in the row (WITHIN degrees). The middle turn of
          the first stretch of such turns is taken.
Table     At that turn, for every place of the row what stands on its ray in each of the four quarters: the
          item of ring 3 and the item of ring 4 (a dot where the ray meets a gap).
Lines     The lines of the word from the transcript of RemoteFox (papir_prepis.txt, his own file in the root,
          not in the repository; an uncertain reading {a/b} is read a): for every word its signs that stand
          in the row, each with the four items of ring 4 the table gives.
Words     How many places of the row have a whole word of ring 4 under them in some quarter, at the aligned
          turn and over all turns: what "something always comes out" is worth.

Word      The way RemoteFox does it himself (seen on his screenshot of the turntable): the inner wheel is
          turned until the first o of ring 4 stands under the y of the first quarter of the row, a word of
          the line is found on ring 3 without its added start (pdaiin is daiin), and the sign of the row
          over it is read. Printed for that turn: every item of ring 3 with the signs of the row over it,
          what ring 1 has over it and what ring 4 has under it.

Pictures: images/teorie/f57v_srovnane_y_o.jpg, the wheel with rings 3 and 4 turned to the place where y and o
face each other both ways (the centre is left as drawn) and the rays of the signs p or f, t and d of the row;
images/teorie/f57v_o_pod_y.jpg, the wheel as RemoteFox turned it, a red ray through the y of the row and the
o of ring 4 and a green ray through the daiin of ring 3 he reads.

Nothing is tested; the tables are what anyone reads off the turned wheel.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_aligned_pair.py > f57v_aligned_pair_run.txt
"""

from __future__ import annotations

import re
import f57v_reading as reading
import f66r_along_rings as along
import f57v_turntable as turntable
import f57v_empty_bands as measured
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from lines import GLYPHS
from pathlib import Path

TRANSCRIPT = Path("../papir_prepis.txt")
PICTURE = "f57v_srovnane_y_o.jpg"
HIS_PICTURE = "f57v_o_pod_y.jpg"
HIS_WORD = ("daiin", 1)
EDGE = 1.0
INNER = ("prstenec3", "prstenec4")
WITHIN = 2.5
STEP = 0.5
QUARTER = 17
ONE_OF = re.compile(r"\{((?:\([a-z]+\)|[^/{}()])+)/(?:\([a-z]+\)|[^{}()])*[})]")
SAME_PLACE = {"169v": "169", "p": "f"}
RAYS = {"f": "#fb8c00", "t": "#1e88e5", "d": "#43a047"}


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    turns = [step * STEP for step in range(int(360 / STEP))]
    for number, (word, signs, lines) in enumerate(blocks()):
        found = [turn for turn in turns if faces(moved(wheel, turn), signs[0], signs[1]) and faces(moved(wheel, turn), signs[1], signs[0])]
        print(f"===== {word}: signs {' '.join(signs)} =====")
        print(f"  turns at which {signs[0]} and {signs[1]} face each other both ways: {stretches(found)}")
        if not found:
            print()
            continue

        first = [turn for turn in found if turn - found[0] <= 5]
        turn = first[len(first) // 2]
        turned = moved(wheel, turn)
        table = under_the_row(turned)
        print(f"  the inner wheel turned by {turn}: under every place of the row, quarter by quarter, ring 3 / ring 4")
        for place, quarters in table.items():
            print(f"    {place:<5}" + "".join(f"{third + ' / ' + fourth:<22}" for third, fourth in quarters))
        for sign, line in zip(signs, lines):
            print(f"  line {sign}:")
            for written in line:
                looked = [f"{glyph} > {' '.join(fourth for _, fourth in table[SAME_PLACE.get(glyph, glyph)])}" for glyph in dict.fromkeys(GLYPHS.findall(written)) if SAME_PLACE.get(glyph, glyph) in table]
                print(f"    {written:<14} " + ";  ".join(looked))

        counts = sorted(places_over_words(under_the_row(moved(wheel, other))) for other in turns[::4])
        print(f"  places of the row with a whole word of ring 4 under them: {places_over_words(table)} at this turn; over all turns {counts[len(counts) // 2]} in the middle, {counts[0]} to {counts[-1]}")
        if number == 0:
            rays = [(figures.middle(item), RAYS[place_of(match_shown(item[0]))]) for item in items[virtual.ROW] if place_of(match_shown(item[0])) in RAYS]
            pictured(items, turn, rays).save(figures.FOLDER / PICTURE, quality=88)
        print()

    as_remotefox(wheel, items)


def as_remotefox(wheel: virtual.Wheel, items: dict[str, list[reading.Item]]) -> None:
    row = wheel.standing(virtual.ROW)
    under = wheel.standing("prstenec4")[0]
    over = next(sign for sign in row if sign.text == "y")
    turn = (over.middle - under.middle) % 360
    turned = moved(wheel, turn)
    print("===== as RemoteFox does it: the first o of ring 4 under the y of the first quarter of the row =====")
    print(f"  o stands at {under.middle:.1f}, y at {over.middle:.1f}: the inner wheel is turned by {turn:.1f}")
    print("  every item of ring 3: the signs of the row over it | ring 1 over it | ring 4 under it")
    for item in turned.standing("prstenec3"):
        signs = [sign.shown for sign in row if inside(item, sign.middle)]
        outer = [other.shown for other in turned.standing("prstenec1") if overlap(item, other)]
        inner = [other.shown for other in turned.standing("prstenec4") if overlap(item, other)]
        print(f"    {item.shown:<10} {' '.join(signs) or '.':<14} | {' '.join(outer) or '.':<22} | {' '.join(inner) or '.'}")

    read = [item for item in turned.standing("prstenec3") if item.text == HIS_WORD[0]][HIS_WORD[1]]
    pictured(items, turn, [(over.middle, "#d32f2f"), (read.middle, "#2e7d32")]).save(figures.FOLDER / HIS_PICTURE, quality=88)


def inside(item: virtual.Standing, angle: float) -> bool:
    return (angle - item.start + EDGE) % 360 <= (item.end - item.start + 2 * EDGE) % 360


def overlap(item: virtual.Standing, other: virtual.Standing) -> bool:
    return inside(item, other.start) or inside(item, other.end) or inside(other, item.start)


def match_shown(text: str) -> str:
    return text.replace("@", "").replace(";", "")


def blocks() -> list[tuple[str, list[str], list[list[str]]]]:
    """
    The words of the column with the signs before their lines and the lines, from the transcript.
    """
    found: list[tuple[str, list[str], list[list[str]]]] = []
    for raw in TRANSCRIPT.read_text().splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue

        tokens = [ONE_OF.sub(r"\1", token).replace("(", "").replace(")", "").replace("|", "") for token in raw.split()]
        if not raw[0].isspace():
            found.append((tokens[0], [], []))
            tokens = tokens[1:]
        found[-1][1].append(tokens[0])
        found[-1][2].append([piece for token in tokens[1:] for piece in token.split(",") if piece])
    return found


def moved(wheel: virtual.Wheel, turn: float) -> virtual.Wheel:
    turned = wheel.copy()
    for name in INNER + (virtual.CENTRE,):
        turned.turn(name, turn)
    return turned


def faces(wheel: virtual.Wheel, below: str, above: str) -> bool:
    """
    Whether the sign `below` stands alone on ring 4 under the sign `above` of the row.
    """
    return any(virtual.apart(item.middle, sign.middle) <= WITHIN for item in wheel.standing("prstenec4") if place_of(item.text) == place_of(below) for sign in wheel.standing(virtual.ROW) if place_of(sign.text) == place_of(above))


def place_of(text: str) -> str:
    return SAME_PLACE.get(text, text)


def under_the_row(wheel: virtual.Wheel) -> dict[str, list[tuple[str, str]]]:
    row = sorted(wheel.standing(virtual.ROW), key=lambda sign: (sign.middle - along.DRAWN_START) % 360)
    table: dict[str, list[tuple[str, str]]] = {}
    for at, sign in enumerate(row):
        table.setdefault(place_of(row[at % QUARTER].shown), []).append(tuple(on_ray(wheel, name, sign.middle) for name in INNER))
    return table


def on_ray(wheel: virtual.Wheel, name: str, angle: float) -> str:
    found = [item.shown for item in wheel.standing(name) if item.covers(angle) or virtual.apart(item.middle, angle) <= WITHIN]
    return " ".join(found) or "."


def places_over_words(table: dict[str, list[tuple[str, str]]]) -> int:
    return sum(any(len(GLYPHS.findall(fourth)) >= 3 and not fourth[0].isdigit() and " " not in fourth for _, fourth in quarters) for quarters in table.values())


def stretches(turns: list[float]) -> str:
    joined: list[list[float]] = []
    for turn in turns:
        if joined and turn - joined[-1][-1] <= STEP:
            joined[-1].append(turn)
        else:
            joined.append([turn])
    return ", ".join(f"{stretch[0]:.1f}" if len(stretch) == 1 else f"{stretch[0]:.1f} to {stretch[-1]:.1f}" for stretch in joined) or "none"


def pictured(items: dict[str, list[reading.Item]], turn: float, rays: list[tuple[float, str]]) -> Image.Image:
    cx, cy = turntable.CENTRE
    side = 2 * turntable.OUTER
    between = measured.bands(measured.circles(measured.grey(turntable.SCAN)))
    hub, joint, rim = between[0].inner, between[3].middle, between[4].outer
    square = Image.new("RGB", (side, side), "white")
    square.paste(Image.open(turntable.SCAN).convert("RGB"), (turntable.OUTER - cx, turntable.OUTER - cy))
    mask = Image.new("L", square.size, 0)
    pen = ImageDraw.Draw(mask)
    pen.ellipse((turntable.OUTER - joint, turntable.OUTER - joint, turntable.OUTER + joint, turntable.OUTER + joint), fill=255)
    pen.ellipse((turntable.OUTER - hub, turntable.OUTER - hub, turntable.OUTER + hub, turntable.OUTER + hub), fill=0)
    square.paste(square.rotate(-turn, center=(turntable.OUTER, turntable.OUTER), resample=Image.BICUBIC), (0, 0), mask)

    shifted = {name: [(text, (start + turn) % 360, (end + turn) % 360) if name in INNER else (text, start, end) for text, start, end in ring] for name, ring in items.items()}
    shapes = [f'<circle cx="{turntable.OUTER}" cy="{turntable.OUTER}" r="{joint:.1f}" fill="none" stroke="#111" stroke-width="6" stroke-dasharray="24 16"/>']
    for angle, ink in rays:
        (x1, y1), (x2, y2) = turntable.at(hub, angle), turntable.at(rim, angle)
        shapes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="9" stroke-opacity="0.55"/>')
    return figures.overlaid(square, shifted, shapes)


if __name__ == "__main__":
    main()
