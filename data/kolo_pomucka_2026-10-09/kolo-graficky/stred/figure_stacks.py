"""
Picture for the notes on the centre of the wheel of f57v: three sectors unrolled from the centre to the outer ring
(what stands on one ray stands in one column), the reading over every item, the letters of the inscription of
the centre under it, and a pale band down every column where a letter of the inscription stands over the same
letter or its twin in the rings. Nothing is measured; the places of the letters of the inscriptions are read
off the scan by eye.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import numpy
import stack
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

PER_DEGREE = 34.0
OUTER = 1215
LABEL = {"prstenec1": 1203, "prstenec2": 1008, "prstenec3": 822, "prstenec4": 640}
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BLUE, RED, VIOLET, GREEN = (10, 47, 156), (192, 0, 0), (123, 31, 162), (0, 130, 60)
PANELS = (
    {
        "title": ("Hranice 1. a 2. čtvrtiny. Oblouk otodaram; pod jeho středem dkedar (3. prstenec), vedle rkedam (1.).", "Pruhy: t nad k; d pod d řady, nad x; r pod r řady a pod r slova dkedar, nad l; m nad háčkem."),
        "span": (40, 76), "inner": 340,
        "letters": (("o", 43.0, 455), ("t", 47.7, 455), ("o", 51.5, 455), ("d", 54.7, 455), ("a", 58.0, 458), ("r", 61.5, 460), ("a", 65.2, 462), ("m", 69.5, 464)),
        "bands": ((47.2, 400, 660), (55.6, 400, 1010), (61.7, 400, 1010), (69.5, 400, 660)),
    },
    {
        "title": ("Hranice 3. a 4. čtvrtiny. Oblouk olkeedal stojí písmeno nad písmenem nad otodal (4. prstenec);", "nad tím kedar (3.) a daram (1.). Pruhy: k / t / k;  ee / o / e;  d / d;  a / a;  l / l."),
        "span": (194, 233), "inner": 270,
        "letters": (("o", 197.2, 398), ("l", 201.0, 397), ("k", 207.2, 394), ("e", 211.5, 392), ("e", 214.0, 391), ("d", 217.0, 389), ("a", 220.2, 387), ("l", 223.5, 385)),
        "bands": ((207.8, 330, 830), (211.6, 330, 830), (215.6, 330, 660), (219.0, 330, 660), (222.8, 330, 660)),
    },
    {
        "title": ("Hranice 4. a 1. čtvrtiny. Oblouk otardaly (dole, u středu roztažený) nad otal | daro (3. prstenec).", "Pruh: spoj r|d oblouku stojí nad spojem l|d; prstence 1, 3 a 4 tam mají mezeru naráz."),
        "span": (246, 312), "inner": 105,
        "letters": (("o", 251.0, 273), ("t", 258.0, 266), ("a", 265.5, 258), ("r", 276.0, 247), ("d", 284.0, 238), ("a", 291.0, 230), ("l", 297.0, 224), ("y", 303.7, 217)),
        "bands": ((279.8, 180, 1215),),
    },
)


def panel(pixels: numpy.ndarray, wheel: virtual.Wheel, given: dict) -> Image.Image:
    start, end = given["span"]
    inner = given["inner"]
    image = stack.unrolled(pixels, start, end, inner, OUTER, PER_DEGREE)
    top = 78
    page = Image.new("RGB", (image.width, image.height + top), "white")
    page.paste(image, (0, top))
    draw = ImageDraw.Draw(page, "RGBA")
    bold, plain = ImageFont.truetype(BOLD, 30), ImageFont.truetype(PLAIN, 24)

    def place(angle: float, radius: float) -> tuple[float, float]:
        return ((angle - start) % 360) * PER_DEGREE, top + (OUTER - radius)

    for angle, low, high in given["bands"]:
        x, y_low = place(angle, low)
        _, y_high = place(angle, high)
        draw.rectangle((x - 22, y_high, x + 22, y_low), fill=(255, 200, 0, 48), outline=(200, 140, 0, 150), width=2)
    for name, radius in LABEL.items():
        for item in wheel.standing(name):
            middle = item.middle
            if (middle - start) % 360 > (end - start) % 360:
                continue
            x, y = place(middle, radius)
            text = item.shown
            colour = VIOLET if text[:1].isdigit() else RED if len(text) <= 2 and name != "prstenec4" or len(text) == 1 else BLUE
            width = draw.textlength(text, font=bold)
            draw.rectangle((x - width / 2 - 3, y - 2, x + width / 2 + 3, y + 32), fill=(255, 255, 255, 200))
            draw.text((x - width / 2, y), text, fill=colour + (255,), font=bold)
    for text, angle, radius in given["letters"]:
        x, y = place(angle, radius - 62)
        width = draw.textlength(text, font=bold)
        draw.rectangle((x - width / 2 - 3, y - 2, x + width / 2 + 3, y + 32), fill=(255, 255, 255, 215))
        draw.text((x - width / 2, y), text, fill=GREEN + (255,), font=bold)
    for row, said in enumerate(given["title"]):
        draw.text((8, 6 + row * 34), said, fill=(0, 0, 0, 255), font=plain)
    return page


def main() -> None:
    pixels = numpy.asarray(Image.open(stack.SCAN).convert("RGB"))
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    panels = [panel(pixels, wheel, given) for given in PANELS]
    wide = max(image.width for image in panels)
    page = Image.new("RGB", (wide, sum(image.height for image in panels) + 20 * (len(panels) - 1)), "white")
    y = 0
    for image in panels:
        page.paste(image, (0, y))
        y += image.height + 20
    path = stack.HERE / "obr_sloupce_pod_oblouky.jpg"
    page.save(path, quality=90)
    print(path, page.size)
    for number, image in enumerate(panels, 1):
        image.save(stack.HERE / f"obr_sloupec_{number}.jpg", quality=90)


if __name__ == "__main__":
    main()
