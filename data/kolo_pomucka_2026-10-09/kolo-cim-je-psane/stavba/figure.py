"""
The picture to places.py: the wheel of f57v on the scan with our reading over every item, the words the book
does not have marked over in one colour, the words that stand elsewhere five times at most in another, and a
black arc along every word that stands right before a group of marks.

Nothing is measured here; the classes are those of material.py (the book as written, f57v left out) and the
places those of places.Layout. The picture is written beside this script.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/figure.py > <this folder>/figure_run.txt
"""

from __future__ import annotations

import places
import material
import f57v_turntable as wheel
import theory_page_figures as figures
from PIL import Image
from pathlib import Path
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import CENTRE
from f57v_reading import joined

OWN = "#e6007e"
RARE = "#ff8c00"
BEFORE_MARKS = "#111111"
NAMES = {"1": "prstenec1", "3": "prstenec3", "4": "prstenec4"}
EDGE = 14
LEGEND = (
    (OWN, "word that the book has nowhere else"),
    (RARE, "elsewhere five times at most"),
    (BEFORE_MARKS, "arc: the word stands right before a group of marks"),
)
STRIP = 70
FACE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PICTURE = Path(__file__).with_name("kolo_vlastni_slova.jpg")


def main() -> None:
    layout = places.Layout()
    shapes = []
    for ring, name in NAMES.items():
        for item, after in zip(layout.words[ring], layout.marks_after[ring]):
            colour = colour_of(item.text)
            if colour:
                shapes.append(figures.marked_over(name, (item.text, item.start, item.end), colour))
            if after and ring in places.TEXT_RINGS:
                shapes.append(arc_along(name, item))

    shapes += centre_shapes()
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    square = scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER))
    with_legend(figures.overlaid(square, joined(wheel.ring_items()), shapes)).save(PICTURE, quality=88)
    print(f"written {PICTURE}")
    for ring in places.TEXT_RINGS:
        before = [item.text for item, after in zip(layout.words[ring], layout.marks_after[ring]) if after]
        print(f"ring {ring}, right before marks: " + " ".join(text + ("*" if material.stands_elsewhere(text) == 0 else "") for text in before))


def colour_of(text: str) -> str | None:
    count = material.stands_elsewhere(text)
    return OWN if count == 0 else RARE if count <= material.FEW else None


def arc_along(name: str, item: material.OnWheel) -> str:
    """
    A thin arc just inside the ink of a word of a ring, on the side away from its label.
    """
    inner, _ = figures.RING_INK[name]
    radius = inner - EDGE
    (x1, y1), (x2, y2) = wheel.at(radius, item.start), wheel.at(radius, item.start + (item.end - item.start) % 360)
    return f'<path d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{BEFORE_MARKS}" stroke-width="9"/>'


def centre_shapes() -> list[str]:
    """
    The inscriptions of the centre marked over along their ink; the inscription of two words in two halves.
    The word outside the circle gets a short arc where it stands.
    """
    shapes = []
    for text, ink, _, _ in wheel.CENTRE_INK:
        words = CENTRE.get(text, text).split()
        points = [wheel.at(radius, angle) for angle, radius in ink]
        spans = [(points[0], points[-1])] if len(words) == 1 else [(points[0], points[1]), (points[1], points[2])]
        for word, ((x1, y1), (x2, y2)) in zip(words, spans):
            colour = colour_of(word)
            if colour:
                shapes.append(f'<path d="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke="{colour}" stroke-width="54" stroke-opacity="0.35" stroke-linecap="round"/>')

    word, _, radius = wheel.OUTSIDE
    colour = colour_of(word)
    if colour:
        (x1, y1), (x2, y2) = wheel.at(radius, wheel.OUTSIDE_ANGLE - 4), wheel.at(radius, wheel.OUTSIDE_ANGLE + 4)
        shapes.append(f'<path d="M {x1:.1f} {y1:.1f} A {radius} {radius} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{colour}" stroke-width="60" stroke-opacity="0.35"/>')
    return shapes


def with_legend(picture: Image.Image) -> Image.Image:
    """
    The picture with a strip under it that says what the colours are.
    """
    out = Image.new("RGB", (picture.width, picture.height + STRIP), "#ffffff")
    out.paste(picture, (0, 0))
    pen = ImageDraw.Draw(out, "RGBA")
    face = ImageFont.truetype(FACE, 30)
    x = 30
    for colour, said in LEGEND:
        y = picture.height + STRIP // 2
        pen.rectangle((x, y - 16, x + 56, y + 16), fill=colour + ("ff" if colour == BEFORE_MARKS else "59"))
        pen.text((x + 70, y), said, font=face, fill="#111111", anchor="lm")
        x += 70 + int(pen.textlength(said, font=face)) + 50
    return out


if __name__ == "__main__":
    main()
