"""
The opponent's picture for what is left of K4: three arcs of the centre of f57v straightened under ring 4 (the band
of ring 4 above, the band of the arc below, one scale of the angle, so that what stands on one ray stands in one
column), with the reading of every glyph and a frame round the glyphs that stand under the same glyph of ring 4
(green) or under its twin, k with t and l with r (orange); grey is a consonant under a sign that is neither.

The places of the glyphs (degrees) are read by eye off the straightened strips (pas_*.jpg), not computed.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""
from __future__ import annotations
import numpy
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
HERE = Path(__file__).parent
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PER_DEGREE = 34
TALL = 210
RING_4 = (510, 640)
WIDE = 50
SAME, TWIN, PLACE = (0, 140, 60), (225, 110, 0), (120, 120, 120)
MARK, WORD, ARC = (192, 0, 0), (10, 47, 156), (150, 60, 10)
PANELS = (
    (
        "otodaram: čtyři znaky čtvrtého prstence a pod každým souhláska oblouku, do půldruhého stupně (k nad t, l nad r)",
        28, (410, 505),
        (("y", 31.7, MARK), ("l", 38.2, MARK), ("k", 46.6, MARK), ("x", 54.9, MARK), ("l", 62.2, MARK), ("r?", 69.6, MARK)),
        (("o", 43.2), ("t", 48.0), ("o", 50.9), ("d", 54.9), ("a", 58.5), ("r", 62.3), ("a", 66.0), ("m", 70.0)),
        ((46.6, 48.0, TWIN), (54.9, 54.9, PLACE), (62.2, 62.3, TWIN), (69.6, 70.0, PLACE)),
    ),
    (
        "oparairdly: r u háčku, d u d a y u y, ale o půl znaku (asi dva stupně) vedle; háček čte přepis r nebo s",
        112, (415, 505),
        (("y", 113.0, MARK), ("t", 121.7, MARK), ("l", 128.3, MARK), ("s", 137.4, MARK), ("d", 146.4, MARK), ("y", 153.0, MARK)),
        (("o", 124.5), ("p", 127.5), ("a", 130.5), ("r", 135.5), ("a", 138.2), ("i", 142.0), ("r", 144.2), ("d", 148.4), ("l", 151.5), ("y", 154.3)),
        ((137.4, 135.5, TWIN), (146.4, 148.4, SAME), (153.0, 154.3, SAME)),
    ),
    (
        "olkeedal: pod slovem otodal písmeno pod písmenem, do půldruhého stupně (t nad k, o nad ee, d, a, l)",
        184, (345, 440),
        (("r", 196.0, WORD), ("o", 203.9, WORD), ("t", 209.0, WORD), ("o", 212.1, WORD), ("d", 215.5, WORD), ("a", 219.4, WORD), ("l", 222.8, WORD), ("sh", 230.0, WORD)),
        (("o", 197.6), ("l", 201.8), ("k", 207.6), ("e", 210.5), ("e", 212.3), ("d", 216.3), ("a", 218.4), ("l", 224.1)),
        ((209.0, 207.6, TWIN), (215.5, 216.3, SAME), (219.4, 218.4, SAME), (222.8, 224.1, SAME)),
    ),
)


def unrolled(pixels: numpy.ndarray, start: float, inner: float, outer: float) -> Image.Image:
    wide = WIDE * PER_DEGREE
    angle = numpy.radians(start + WIDE * (numpy.arange(wide) + 0.5) / wide)[None, :]
    radius = (outer - (outer - inner) * (numpy.arange(TALL) + 0.5) / TALL)[:, None]
    across = numpy.clip(numpy.rint(CENTRE[0] + radius * numpy.sin(angle)).astype(int), 0, pixels.shape[1] - 1)
    down = numpy.clip(numpy.rint(CENTRE[1] - radius * numpy.cos(angle)).astype(int), 0, pixels.shape[0] - 1)
    return Image.fromarray(pixels[down, across])


def main() -> None:
    pixels = numpy.asarray(Image.open(SCAN).convert("RGB"))
    mono = ImageFont.truetype(MONO, 26)
    small = ImageFont.truetype(SANS, 19)
    bold = ImageFont.truetype(BOLD, 22)
    head, label = 44, 36
    panel_tall = head + label + 2 * TALL + label + 14
    top = 150
    sheet = Image.new("RGB", (WIDE * PER_DEGREE + 190, top + panel_tall * len(PANELS) + 20), "white")
    pen = ImageDraw.Draw(sheet)
    pen.text((16, 12), "Kolo f57v: tři oblouky středu narovnané pod čtvrtým prstencem (co je na jednom paprsku, stojí pod sebou)", font=bold, fill=(0, 0, 0))
    pen.text((16, 46), "Zeleně: znak oblouku pod týmž znakem čtvrtého prstence. Oranžově: pod jeho dvojčetem (k a t, l a r). Šedě: souhláska pod znakem, který není ani jedno.", font=small, fill=(0, 0, 0))
    pen.text((16, 72), "Středem otáčeno proti čtvrtému prstenci po půl stupni: nakreslená poloha dá 6 až 8 takových souhlásek (podle toho, jak daleko smějí stát), kterékoli jiné natočení nejvýš 5 až 6.", font=small, fill=(0, 0, 0))
    pen.text((16, 98), "Když se počítá jen týž znak, nakreslená poloha nevyčnívá (3 až 4 proti 3 až 4). Čtvrtý oblouk (otardaly) takhle nestojí; stojí středem nad spojem slov otal daro třetího prstence.", font=small, fill=(0, 0, 0))
    for place, (said, start, band, ring, arc, pairs) in enumerate(PANELS):
        y = top + place * panel_tall
        pen.text((16, y + 8), said, font=bold, fill=(0, 0, 0))
        left = 170
        ring_top, arc_top = y + head + label, y + head + label + TALL
        sheet.paste(unrolled(pixels, start, *RING_4), (left, ring_top))
        sheet.paste(unrolled(pixels, start, *band), (left, arc_top))
        pen.line((left, arc_top, left + WIDE * PER_DEGREE, arc_top), fill=(0, 0, 0), width=2)
        pen.text((12, ring_top + TALL // 2 - 12), "4. prstenec", font=small, fill=(0, 0, 0))
        pen.text((12, arc_top + TALL // 2 - 12), "oblouk středu", font=small, fill=(0, 0, 0))
        for text, angle, colour in ring:
            if start <= angle <= start + WIDE:
                x = left + (angle - start) * PER_DEGREE
                pen.text((x, ring_top - 4), text, font=mono, fill=colour, anchor="mb")
        for text, angle in arc:
            x = left + (angle - start) * PER_DEGREE
            pen.text((x, arc_top + TALL + 4), text, font=mono, fill=ARC, anchor="mt")
        for above, below, colour in pairs:
            low, high = min(above, below) - 2.3, max(above, below) + 2.3
            x1, x2 = left + (low - start) * PER_DEGREE, left + (high - start) * PER_DEGREE
            pen.rectangle((x1, ring_top + 6, x2, arc_top + TALL - 6), outline=colour, width=4)
    sheet.save(HERE / "obr_rejstrik_stred_prstenec4.jpg", quality=90)
    print(f"obr_rejstrik_stred_prstenec4.jpg {sheet.size}")


if __name__ == "__main__":
    main()
