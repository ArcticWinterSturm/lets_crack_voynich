"""
A picture of the geometry of the wheel of f57v as a table with a state: the four quarters of the row, the
middle place of each, the signs that face each other across it, and where the inscriptions of the centre
written as a ray head (the chapter "Hra s písmenky" of remotefox_analyza_spojeni_dokumentu.md, section
"Geometrie kola"; RemoteFox, 8. 10. 2026: "it will all be given by the geometry and the drawing. The
middle defines the state of the transition ... pick a letter from the second ring, find its counterpart on
the other side in this quadrant? ... why are they there at all when the second ring repeats the same
alphabet four times? maybe something is read backwards at times?")

Drawn     On the scan with our reading written over every item (theory_page_figures.overlaid): the bounds
          of the quarters of the row (between 172 and o), the ray through the ninth place of every quarter
          (f in the first two quarters, p in the other two), the pairs of places that face each other
          across it (PAIRS, the same distance from the ninth place on either side) joined by an arc, and
          the four inscriptions of the centre written as a ray, each with an arrow from the centre outward
          (they are written from the centre outward) to the row.
Printed   The seventeen places of the row with the sign facing each across the ninth place, the sign on the
          ninth place of every quarter, and for every ray of the centre the place of the row it meets.

Nothing is counted and nothing is tested: the order of the row is read off the wheel, the directions of the
rays are those of data/f57v_quarters_run.txt (f57v_virtual_wheel.SPOKES).

Run from data/ (the picture is written to images/teorie/f57v_geometrie_ctvrtin.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_geometry_figure.py > f57v_geometry_figure_run.txt
"""

from __future__ import annotations

import math
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from f57v_seam_figure import said
from f57v_seam_figure import band
from f57v_seam_figure import point

QUARTER = 17
MIDDLE = 8
PAIRS = ((6, 10, "#8e24aa", 872), (2, 14, "#1e88e5", 854), (0, 16, "#43a047", 836))
AXIS_INK = "#d81b60"
RAY_INK = "#e65100"
MIDDLE_INKS = {"f": "#d81b60", "p": "#00897b"}
HUB = 150
RIM = 1215
PANEL = 900
MARGIN = 14
HEAD = 26


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    row = wheel.standing(virtual.ROW)
    inner, outer = figures.RING_INK[virtual.ROW]

    shapes = []
    for quarter in range(4):
        places = [row[(quarter * QUARTER + place) % len(row)] for place in range(QUARTER)]
        before = row[(quarter * QUARTER - 1) % len(row)]
        bound = (before.end + (places[0].start - before.end) % 360 / 2) % 360
        shapes.append(line(bound, turntable.CUTS["stred"][1], RIM, "#111111", 3, "14 10"))
        shapes.append(line(places[MIDDLE].middle, turntable.CUTS["stred"][1], RIM, AXIS_INK, 5, ""))
        ink = MIDDLE_INKS[places[MIDDLE].text]
        shapes.append(f'<polygon points="{said(band(places[MIDDLE].start, places[MIDDLE].end, inner - MARGIN, outer + MARGIN))}" fill="{ink}" fill-opacity="0.45" stroke="{ink}" stroke-width="4"/>')
        for one, other, colour, radius in PAIRS:
            for place in (one, other):
                shapes.append(f'<polygon points="{said(band(places[place].start, places[place].end, inner - MARGIN, outer + MARGIN))}" fill="{colour}" fill-opacity="0.4" stroke="{colour}" stroke-width="4"/>')
            shapes.append(arc(places[one].middle, places[other].middle, radius, colour))

    for heading in virtual.SPOKES.values():
        shapes.append(line(heading, HUB, inner - MARGIN - HEAD, RAY_INK, 6, ""))
        reach = math.degrees(HEAD / (inner - MARGIN - HEAD))
        head = [point(heading, inner - MARGIN), point(heading - reach, inner - MARGIN - 2 * HEAD), point(heading + reach, inner - MARGIN - 2 * HEAD)]
        shapes.append(f'<polygon points="{said(head)}" fill="{RAY_INK}"/>')

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")

    side = square.width
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 25), ImageFont.truetype(figures.MONO, 21)
    left, top = side + 36, 48
    pen.text((left, top), "Čtvrtiny řady, osa a protějšky", font=title, fill="black")
    top += 84
    first = [item.text for item in row[:QUARTER]]
    legend = [
        ("#111111", "hranice čtvrtiny", ["mezi 172 a o; řada má 17 znaků", "čtyřikrát dokola"]),
        (AXIS_INK, "osa čtvrtiny: 9. místo", ["f v 1. a 2. čtvrtině (růžově),", "p ve 3. a 4. (zeleně)"]),
    ]
    for one, other, colour, _ in PAIRS:
        legend.append((colour, f"protějšky {first[one]} a {first[other]}", [f"{one + 1}. a {other + 1}. místo, stejně daleko od osy"]))
    legend.append((RAY_INK, "paprsky středu", ["psané od středu ven; šipka ukazuje,", "kam v řadě míří"]))
    for colour, head, lines in legend:
        pen.rectangle((left, top + 4, left + 40, top + 34), fill=colour)
        pen.text((left + 58, top), head, font=letters, fill="black")
        for number, text in enumerate(lines):
            pen.text((left + 58, top + 36 + 28 * number), text, font=small, fill="#333333")
        top += 60 + 28 * len(lines)

    top += 20
    pen.text((left, top), "Kam míří paprsky:", font=letters, fill="black")
    top += 40
    print("### Řada: místo, znak a jeho protějšek přes deváté místo\n")
    print("| místo | znak | protějšek | místo protějšku |")
    print("|---|---|---|---|")
    for place in range(QUARTER):
        facing = QUARTER - 1 - place
        print(f"| {place + 1} | {figures.code(first[place])} | {figures.code(first[facing]) if facing != place else 'osa'} | {facing + 1 if facing != place else ''} |")
    print("\n### Deváté místo po čtvrtinách\n")
    print("| čtvrtina | znak | úhel |")
    print("|---|---|---|")
    for quarter in range(4):
        item = row[quarter * QUARTER + MIDDLE]
        print(f"| {quarter + 1} | {figures.code(item.text)} | {item.middle:.0f}° |")
    print("\n### Paprsky středu a místo řady, kam míří\n")
    print("| nápis | směr | místo řady |")
    print("|---|---|---|")
    for text, heading in virtual.SPOKES.items():
        met = [place for place, item in enumerate(row) if item.covers(heading) or virtual.apart(item.middle, heading) <= virtual.REACH]
        if met:
            where = ", ".join(f"{place % QUARTER + 1}. místo {place // QUARTER + 1}. čtvrtiny, {row[place].text}" for place in met)
        else:
            after = min(range(len(row)), key=lambda place: (row[place].start - heading) % 360)
            where = f"mezi {row[after - 1].text} a {row[after].text} ({(after - 1) % QUARTER + 1}. a {after % QUARTER + 1}. místo {after // QUARTER + 1}. čtvrtiny)"
        pen.text((left, top), f"{text} ({heading:.0f}°)", font=small, fill="black")
        pen.text((left + 30, top + 26), where, font=small, fill="#333333")
        top += 66
        print(f"| {figures.code(text)} | {heading:.1f}° | {where} |")
    sheet.save(figures.FOLDER / "f57v_geometrie_ctvrtin.jpg", quality=88)


def line(angle: float, start: float, end: float, ink: str, width: int, dashes: str) -> str:
    (x1, y1), (x2, y2) = point(angle, start), point(angle, end)
    dashed = f' stroke-dasharray="{dashes}"' if dashes else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="{width}"{dashed}/>'


def arc(start: float, end: float, radius: float, ink: str) -> str:
    """
    An arc clockwise from one angle to another, inside the row.
    """
    (x1, y1), (x2, y2) = point(start, radius), point(end, radius)
    return f'<path d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{ink}" stroke-width="6"/>'


if __name__ == "__main__":
    main()
