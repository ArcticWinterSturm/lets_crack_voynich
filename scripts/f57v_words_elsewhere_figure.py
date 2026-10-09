"""
The words of the wheel of f57v coloured by how often the book writes them elsewhere, drawn into the scan with
our readings (remotefox_analyza_kola.md; the question of RemoteFox of 9. 10. 2026: if the whole text is
enciphered, what is the cipher aid itself written in).

Picture   images/teorie/f57v_slova_jinde.jpg: a band over every word of rings 1, 3 and 4 and over the word
          outside the circle, a stroke along every inscription of the centre. Blue when the word stands
          elsewhere in the book more than FEW times, orange when FEW times at most, red when nowhere else.
          Single signs and marks are left as they are. Beside the wheel the number of words of each colour
          at every place, and the words that stand nowhere else.
Counted   As f57v_words.py counts for the tables of the page: every locus of the transliteration but those of
          f57v, the words as written, nothing merged.

Nothing is measured here.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_words_elsewhere_figure.py > f57v_words_elsewhere_figure_run.txt
"""

from __future__ import annotations

import f57v_drawing
import f57v_words as words
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f57v_under_171_figure as bands
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from collections import Counter

PICTURE = "f57v_slova_jinde.jpg"
FEW = words.FEW
COMMON_INK = "#1e88e5"
FEW_INK = "#fb8c00"
NOWHERE_INK = "#d81b60"
SAID = {COMMON_INK: f"stojí jinde víc než {FEW}krát", FEW_INK: f"stojí jinde nejvýš {FEW}krát", NOWHERE_INK: "nestojí nikde jinde"}
CENTRE = "střed"
OUTSIDE = "vně kruhu"
STEPS = 24
STROKE = 54
HALF_WORD = 4.5
HALF_BAND = 40
PANEL = 900
LETTERS = 30
WIDE = 44


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    lines, _ = words.lines_elsewhere()
    elsewhere = Counter(word for line in lines for word in line.words)

    shapes: list[str] = []
    seen: dict[str, list[tuple[str, str]]] = {}
    for name, place in words.PLACES.items():
        for item in wheel.standing(name):
            if item.text[0].isdigit() or figures.single(item.text) or (name, item.text) in reading.RED:
                continue

            ink = ink_of(elsewhere[item.text])
            shapes.append(bands.band_over(name, item, ink))
            seen.setdefault(place, []).append((item.text, ink))

    for text, points, *_ in turntable.CENTRE_INK:
        read = reading.CENTRE.get(text, text).split()
        for number, word in enumerate(read):
            ink = ink_of(elsewhere[word])
            shapes.append(stroke(points, number / len(read), (number + 1) / len(read), ink))
            seen.setdefault(CENTRE, []).append((word, ink))

    word, angle, distance = f57v_drawing.OUTSIDE
    ink = ink_of(elsewhere[word])
    shapes.append(patch(angle, distance, ink))
    seen.setdefault(OUTSIDE, []).append((word, ink))

    for place, found in seen.items():
        print(f"{place}: {len(found)} words; " + "; ".join(f"{said} {sum(ink == colour for _, ink in found)}" for colour, said in SAID.items()))
        print("  nowhere else: " + (" ".join(text for text, ink in found if ink == NOWHERE_INK) or "-"))
    everything = [entry for found in seen.values() for entry in found]
    print(f"the whole wheel: {len(everything)} words; " + "; ".join(f"{said} {sum(ink == colour for _, ink in everything)}" for colour, said in SAID.items()))

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")
    sheet = Image.new("RGB", (square.width + PANEL, square.height), "white")
    sheet.paste(square, (0, 0))
    written(ImageDraw.Draw(sheet), square.width + 36, seen)
    sheet.save(figures.FOLDER / PICTURE, quality=88)


def ink_of(count: int) -> str:
    return COMMON_INK if count > FEW else FEW_INK if count else NOWHERE_INK


def stroke(points: tuple[tuple[float, float], ...], start: float, end: float, ink: str) -> str:
    """
    A part of an inscription of the centre as a thick line: the inscription runs through its three points of
    ink (angle and distance from the centre), and the part is taken between two shares of its length.
    """
    along = []
    for step in range(STEPS + 1):
        share = (start + (end - start) * step / STEPS) * (len(points) - 1)
        before = min(int(share), len(points) - 2)
        (angle, radius), (next_angle, next_radius) = points[before], points[before + 1]
        along.append(turntable.at(radius + (next_radius - radius) * (share - before), angle + (next_angle - angle) * (share - before)))

    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in along)}" fill="none" stroke="{ink}" stroke-width="{STROKE}" stroke-opacity="0.4"/>'


def patch(angle: float, distance: float, ink: str) -> str:
    corners = [turntable.at(distance + radius, angle + turn) for radius, turn in ((HALF_BAND, -HALF_WORD), (HALF_BAND, HALF_WORD), (-HALF_BAND, HALF_WORD), (-HALF_BAND, -HALF_WORD))]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in corners)}" fill="{ink}" fill-opacity="0.4" stroke="{ink}" stroke-width="5"/>'


def written(pen: ImageDraw.ImageDraw, left: int, seen: dict[str, list[tuple[str, str]]]) -> None:
    title, letters = ImageFont.truetype(figures.MONO, 34), ImageFont.truetype(figures.MONO, LETTERS)
    top = 60
    pen.text((left, top), "Slova kola podle toho,", font=title, fill="black")
    pen.text((left, top + 46), "kolikrát stojí jinde v knize", font=title, fill="black")
    top += 130
    everything = [entry for found in seen.values() for entry in found]
    for colour, said in SAID.items():
        pen.rectangle((left, top + 4, left + 34, top + 34), fill=colour)
        pen.text((left + 50, top), f"{said}: {sum(ink == colour for _, ink in everything)}", font=letters, fill="black")
        top += 50

    top += 40
    for place, found in seen.items():
        pen.text((left, top), f"{place}: {len(found)} slov", font=title, fill="black")
        top += 48
        across = left
        for colour in SAID:
            count = str(sum(ink == colour for _, ink in found))
            pen.rectangle((across, top + 4, across + 26, top + 30), fill=colour)
            pen.text((across + 36, top), count, font=letters, fill="black")
            across += 130
        top += 46
        for row in folded([text for text, ink in found if ink == NOWHERE_INK]):
            pen.text((left, top), row, font=letters, fill=NOWHERE_INK)
            top += 40
        top += 26


def folded(texts: list[str]) -> list[str]:
    rows: list[str] = []
    for text in texts:
        if rows and len(rows[-1]) + 1 + len(text) <= WIDE:
            rows[-1] += " " + text
        else:
            rows.append(text)

    return rows


if __name__ == "__main__":
    main()
