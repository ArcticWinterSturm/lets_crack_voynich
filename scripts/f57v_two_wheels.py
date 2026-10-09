"""
The wheel of f57v taken as two wheels of two bands each (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 20; RemoteFox, 10. 10. 2026, over the drawing at the bottom of
f66r: these are two wheels, the wheel is to be taken apart into two wheels of two bands, not into four or
five; the alphabet is there twice, four times in ring 2 and once in ring 4; nothing else is to be turned; and
one of the circles is smaller than the other).

Split     The three empty bands as places where the wheel could part in two: the inner wheel as a share of
          the outer one when the cut lies in each band, beside the two circles of the drawing of f66r
          (f66r_corner_drawing_figure.py).
Bands     What each wheel carries: the outer one ring 1 and the row, the inner one ring 3 and ring 4 with
          the centre. The number of items of each ring.
Inside    The inner wheel as drawn: every item of ring 4 with what ring 3 has over it. Inside one wheel this
          does not change when the wheel is turned.
Turned    The inner wheel (ring 3, ring 4 and the centre) turned as one piece by STEP degrees: at every turn
          the items that face an equal item of the outer wheel on one ray (f57v_virtual_wheel.facing_same),
          the wheel as drawn beside the middle and the top of all turns, and the turns with most. Then the
          turns at which v of ring 4 stands under a v of the row, and those at which vo and v of ring 3 stand
          under v and 169v of the row at once (WITHIN degrees), and how far the two kinds of turn lie apart.

A look, not a test: the counts over all turns say how the drawn position and the best one stand among the
others; nothing is planted. Picture: images/teorie/f57v_dve_kola.jpg, the two wheels tinted on the scan with
our readings, and the drawing of f66r beside them.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_two_wheels.py > f57v_two_wheels_run.txt
"""

from __future__ import annotations

import f57v_reading as reading
import f57v_turntable as turntable
import f57v_empty_bands as measured
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
import f66r_corner_drawing_figure as corner
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

PICTURE = "f57v_dve_kola.jpg"
OUTER_WHEEL = ("prstenec1", virtual.ROW)
INNER_WHEEL = ("prstenec3", "prstenec4")
STEP = 0.5
WITHIN = 2.0
SHOWN = 8
OUTER_INK = "#1e88e5"
INNER_INK = "#fb8c00"
PANEL = 860
DRAWING = (40, 3170, 790, 3590)


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    between = measured.bands(measured.circles(measured.grey(turntable.SCAN)))
    rim = between[-1].outer
    smaller, larger, _ = corner.widths()

    print("== where the wheel could part in two: the inner wheel as a share of the outer one ==")
    for band, said in zip([band for band in between if not band.written], ("between rings 4 and 3", "between ring 3 and the row", "between the row and ring 1")):
        print(f"  cut {said}: {band.inner / rim:.2f} to {band.outer / rim:.2f}, in the middle of the band {band.middle / rim:.2f}")
    print(f"  the drawing of f66r: the smaller circle {smaller} points, the larger {larger}, the smaller is {smaller / larger:.2f} of the larger\n")

    print("== what each wheel carries ==")
    for said, names in (("the outer wheel", OUTER_WHEEL), ("the inner wheel", INNER_WHEEL)):
        print(f"  {said}: " + ", ".join(f"{virtual.SAID[name]} {len(wheel.standing(name))} items" for name in names))
    print()

    print("== the inner wheel as drawn: every item of ring 4 and what ring 3 has over it ==")
    for item in wheel.standing("prstenec4"):
        over = [other.shown for other in wheel.standing("prstenec3") if other.covers(item.middle) or item.covers(other.middle)]
        print(f"  {item.shown:<8} {' '.join(over) or '.'}")
    print()

    turns = [step * STEP for step in range(int(360 / STEP))]
    facing = {turn: equal_facing(turned(wheel, turn)) for turn in turns}
    counts = sorted(len(found) for found in facing.values())
    print("== the inner wheel turned as one piece: equal items facing each other across the two wheels ==")
    print(f"  over {len(turns)} turns: {counts[len(counts) // 2]} in the middle, {counts[int(len(counts) * 0.95)]} at 95 %, {counts[-1]} at most")
    print(f"  as drawn {len(facing[0.0])}: {' '.join(facing[0.0])}")
    for turn in sorted(turns, key=lambda turn: -len(facing[turn]))[:SHOWN]:
        print(f"  turn {turn:5.1f}: {len(facing[turn])}: {' '.join(facing[turn])}")
    print()

    inner_beak = [turn for turn in turns if under(turned(wheel, turn), "prstenec4", "v", "v")]
    ring_beaks = [turn for turn in turns if under(turned(wheel, turn), "prstenec3", "vo", "v") and under(turned(wheel, turn), "prstenec3", "v", "169v")]
    print("== the beaks of the inner wheel under the row ==")
    print(f"  v of ring 4 under a v of the row at turns: {ranges(inner_beak)}")
    print(f"  vo and v of ring 3 under v and 169v of the row at once at turns: {ranges(ring_beaks)}")
    print(f"  the nearest two such turns lie {min(virtual.apart(one, other) for one in inner_beak for other in ring_beaks):.1f} degrees apart")

    pictured(items, between).save(figures.FOLDER / PICTURE, quality=88)


def turned(wheel: virtual.Wheel, turn: float) -> virtual.Wheel:
    moved = wheel.copy()
    for name in INNER_WHEEL + (virtual.CENTRE,):
        moved.turn(name, turn)
    return moved


def equal_facing(wheel: virtual.Wheel) -> list[str]:
    return [f"{item.shown} ({virtual.SAID[inner]} and {virtual.SAID[outer]})" for inner in INNER_WHEEL for outer in OUTER_WHEEL for item, _ in virtual.facing_same(wheel, inner, outer)]


def under(wheel: virtual.Wheel, name: str, text: str, sign: str) -> bool:
    return any(virtual.apart(item.middle, facing.middle) <= WITHIN for item in wheel.standing(name) if item.text == text for facing in wheel.standing(virtual.ROW) if facing.text == sign)


def ranges(turns: list[float]) -> str:
    """
    The turns written as stretches: turns that follow each other by STEP are joined.
    """
    stretches: list[list[float]] = []
    for turn in turns:
        if stretches and turn - stretches[-1][-1] <= STEP:
            stretches[-1].append(turn)
        else:
            stretches.append([turn])
    return ", ".join(f"{stretch[0]:.1f}" if len(stretch) == 1 else f"{stretch[0]:.1f} to {stretch[-1]:.1f}" for stretch in stretches) or "none"


def pictured(items: dict[str, list[reading.Item]], between: list[measured.Band]) -> Image.Image:
    cx, cy = turntable.CENTRE
    side = 2 * turntable.OUTER
    joint = between[3].middle
    rim = between[-1].outer
    middle = turntable.OUTER
    shapes = [
        f'<circle cx="{middle}" cy="{middle}" r="{joint:.1f}" fill="{INNER_INK}" fill-opacity="0.2"/>',
        f'<path d="{disc(middle, rim)} {disc(middle, joint)}" fill="{OUTER_INK}" fill-opacity="0.17" fill-rule="evenodd"/>',
        f'<circle cx="{middle}" cy="{middle}" r="{joint:.1f}" fill="none" stroke="#111" stroke-width="7" stroke-dasharray="26 16"/>',
    ]
    scan = Image.open(turntable.SCAN).convert("RGB")
    square = Image.new("RGB", (side, side), "white")
    square.paste(scan, (turntable.OUTER - cx, turntable.OUTER - cy))
    wheel = figures.overlaid(square, items, shapes)

    sheet = Image.new("RGB", (wheel.width + PANEL, wheel.height), "white")
    sheet.paste(wheel, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters = ImageFont.truetype(figures.MONO, 36), ImageFont.truetype(figures.MONO, 27)
    left = wheel.width + 36
    pen.text((left, 50), "Dvě kola po dvou pásech", font=title, fill="black")
    top = 130
    for ink, rows in ((OUTER_INK, ("vnější kolo:", "1. prstenec (slova a značky)", "a řada sedmnácti, čtyřikrát")), (INNER_INK, ("vnitřní kolo:", "3. prstenec (slova a značky),", "4. prstenec (znaky řady jednou)", "a střed"))):
        pen.rectangle((left, top + 4, left + 30, top + 34), fill=ink)
        for row in rows:
            pen.text((left + 46, top), row, font=letters, fill="black")
            top += 38
        top += 22

    smaller, larger, _ = corner.widths()
    for row in ("Řez je veden středem prázdného", "pásu mezi 3. prstencem a řadou:", f"vnitřní kolo má {joint / rim:.2f} vnějšího.".replace(".", ",", 1), "", "Kresba dole na listu f66r:", f"menší kruh má {smaller / larger:.2f} většího.".replace(".", ",", 1)):
        pen.text((left, top), row, font=letters, fill="black")
        top += 38

    drawing = Image.open(corner.SCAN).convert("RGB").crop(DRAWING)
    drawing = drawing.resize((PANEL - 72, int(drawing.height * (PANEL - 72) / drawing.width)), Image.LANCZOS)
    sheet.paste(drawing, (left, top + 30))
    return sheet


def disc(middle: float, radius: float) -> str:
    return f"M {middle - radius:.1f} {middle} a {radius:.1f} {radius:.1f} 0 1 0 {2 * radius:.1f} 0 a {radius:.1f} {radius:.1f} 0 1 0 {-2 * radius:.1f} 0 Z"


if __name__ == "__main__":
    main()
