"""
Opponent O21, picture to K7: ring 3 of the second quarter unrolled from the scan (44 to 135 degrees) with
the ink of its items, and under it the paragraphs of f66r as the threads of their first and last sign give
them; the breaks between paragraphs are the white spans between the bars.
"""
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont
import arch

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
made = arch.wheel()
LOW, HIGH = 44.0, 135.0
INNER, OUTER = 672, 790
PER_DEGREE = 30
ZOOM = 2.2


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


scan = numpy.asarray(Image.open("scans/f57v.jpg").convert("RGB"))
width = int((HIGH - LOW) * PER_DEGREE)
height = int((OUTER - INNER) * ZOOM)
columns = LOW + numpy.arange(width) / PER_DEGREE
rows = OUTER - numpy.arange(height) / ZOOM
theta = numpy.radians(columns)[None, :]
xs = numpy.clip(arch.CENTRE[0] + rows[:, None] * numpy.sin(theta), 0, scan.shape[1] - 1).astype(int)
ys = numpy.clip(arch.CENTRE[1] - rows[:, None] * numpy.cos(theta), 0, scan.shape[0] - 1).astype(int)
strip = Image.fromarray(scan[ys, xs])
TOP, BOTTOM = 160, 250
sheet = Image.new("RGB", (width, TOP + height + BOTTOM), (255, 255, 255))
sheet.paste(strip, (0, TOP))
pen = ImageDraw.Draw(sheet)
at = lambda angle: (angle - LOW) * PER_DEGREE
pen.text((10, 8), "K7: the third ring of the second quarter unrolled from the scan; under it the paragraphs of folio f66r according to the threads to the signs before the lines", fill=(0, 0, 0), font=font(30))
pen.text((10, 46), "violet brackets: ink of the item; blue bars: a paragraph from the thread of the first to the thread of the last line; vertical ticks: threads of the lines", fill=(0, 0, 0), font=font(26))
pen.text((10, 80), "red: by how many degrees the break between paragraphs coincides with a gap of the ring (the first two breaks hold within a quarter and half a degree)", fill=(190, 0, 0), font=font(26))
for item in made.standing("prstenec3"):
    if not (LOW <= item.middle <= HIGH):
        continue
    pen.line((at(item.start), TOP - 8, at(item.end), TOP - 8), fill=(110, 0, 140), width=5)
    pen.line((at(item.start), TOP - 16, at(item.start), TOP + height), fill=(110, 0, 140), width=1)
    pen.line((at(item.end), TOP - 16, at(item.end), TOP + height), fill=(110, 0, 140), width=1)
    pen.text((at(item.middle), TOP - 34), item.shown, fill=(110, 0, 140), font=font(24), anchor="mm")
angles = [arch.thread(x, y) for _, x, y in arch.SIGNS]
base = TOP + height + 40
names = list(arch.PARAGRAPHS)
for name, members in arch.PARAGRAPHS.items():
    low, high = angles[members[0] - 1], angles[members[-1] - 1]
    pen.rectangle((at(low), base, max(at(high), at(low) + 3), base + 40), fill=(40, 110, 220))
    for number in members:
        pen.line((at(angles[number - 1]), base - 12, at(angles[number - 1]), base + 52), fill=(0, 0, 0), width=2)
    said = {"P1": "1st paragraph (7 lines)", "P2": "2nd paragraph (6)", "P3": "3rd (4)", "o": "sign without a line", "P4": "4th (3)", "P5": "5th paragraph (12 lines)"}[name]
    pen.text(((at(low) + at(high)) / 2, base + 74 + (26 if name == "o" else 0)), said, fill=(20, 60, 160), font=font(22), anchor="mm")
gaps = []
items = made.standing("prstenec3")
for one, other in zip(items, items[1:]):
    gaps.append((one.end, other.start))
for before, after in zip(names, names[1:]):
    low, high = angles[arch.PARAGRAPHS[before][-1] - 1], angles[arch.PARAGRAPHS[after][0] - 1]
    best = max((min(high, gap_high) - max(low, gap_low) for gap_low, gap_high in gaps), default=-1)
    pen.text(((at(low) + at(high)) / 2, base + 150), f"{best:.2f}°", fill=(190, 0, 0), font=font(22), anchor="mm")
sheet.save(OUT / "obr_k7_odstavce_na_prstenci.jpg", quality=90)
print(sheet.size)
