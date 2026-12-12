"""
Opponent O18, picture to K6: the row of the second quarter unrolled from the scan (44 to 135 degrees), the
ink of every sign as the table of the wheel has it, and the threads of the fifteen words of the column of
f66r for three widths of the gutter: as seen on the photographs, 40 points more and 80 points more.

Also printed: the foldings of the column (which word is paired with which) and the twin pairs each gives,
for the column as written and for the words dealt anew.
"""
import math
import random
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont
import arch
import lines as glyph_lines

OUT = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent")
made = arch.wheel()
ROW = arch.quarter_row(made, 2)
NAMES = [word for word, _, _ in arch.WORDS]
LOW, HIGH = 44.0, 135.0
INNER, OUTER = 868, 978
PER_DEGREE = 30
ZOOM = 2.2


def glyphs(word: str) -> list[str]:
    return glyph_lines.GLYPHS.findall(word)


def twins(one: str, other: str) -> bool:
    a, b = glyphs(one), glyphs(other)
    return a[:2] == b[:2] or (a[0] == b[0] and a[-1] == b[-1])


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

TOP, BOTTOM = 190, 330
sheet = Image.new("RGB", (width, TOP + height + BOTTOM), (255, 255, 255))
sheet.paste(strip, (0, TOP))
pen = ImageDraw.Draw(sheet)
at = lambda angle: (angle - LOW) * PER_DEGREE
pen.text((10, 8), "K6: the row of the second quarter unrolled from the scan; under it the threads of the fifteen words of the column of f66r from the centre of the wheel", fill=(0, 0, 0), font=font(30))
pen.text((10, 46), "black: the spine as seen on both photographs; orange: 40 points (2.5 mm) more parchment in the fold; red: 80 points more", fill=(0, 0, 0), font=font(26))
pen.text((10, 112), "violet brackets: the ink of the sign according to the table of the wheel; the number is the place of the row", fill=(110, 0, 140), font=font(26))
for place, item in enumerate(ROW, start=1):
    pen.line((at(item.start), TOP - 8, at(item.end), TOP - 8), fill=(110, 0, 140), width=5)
    pen.line((at(item.start), TOP - 16, at(item.start), TOP), fill=(110, 0, 140), width=2)
    pen.line((at(item.end), TOP - 16, at(item.end), TOP), fill=(110, 0, 140), width=2)
    pen.text((at(item.middle), TOP - 36), f"{place} {item.shown}", fill=(110, 0, 140), font=font(24), anchor="mm")
INKS = {0: (0, 0, 0), 40: (230, 120, 0), 80: (210, 0, 0)}
for level, hidden in enumerate((0, 40, 80)):
    base = TOP + height + 30 + level * 95
    for index, (word, x, y) in enumerate(arch.WORDS):
        angle = arch.thread(x, y, hidden=hidden)
        ink = INKS[hidden]
        pen.line((at(angle), TOP if hidden == 0 else base - 22, at(angle), base), fill=ink, width=3 if hidden == 0 else 2)
        place, near, _ = arch.place_of(ROW, angle)
        pen.text((at(angle), base + 16 + (index % 2) * 26), f"{word}→{ROW[place - 1].shown}", fill=ink, font=font(22), anchor="mm")
sheet.save(OUT / "obr_k6_nite_na_rade.jpg", quality=90)
print("picture", sheet.size)

print()
print("FOLDINGS OF THE COLUMN: the first b words are paired about the middle c, the rest about c minus a half or c plus a half")
COLUMN = NAMES


def folding(centre: float, breaks_at: int, step: float) -> list[tuple[int, int]]:
    pairs = []
    for index in range(1, 16):
        middle = centre if index <= breaks_at else centre + step
        other = int(round(2 * middle - index))
        if other > index and 1 <= other <= 15:
            pairs.append((index, other))
    return pairs


family = {}
for centre in (7.5, 8.0, 8.5):
    for breaks_at in range(0, 8):
        for step in (-0.5, 0.5):
            pairs = tuple(folding(centre, breaks_at, step))
            family.setdefault(pairs, (centre, breaks_at, step))
print(f"   different foldings: {len(family)}")


def best(words: list[str]) -> tuple[int, tuple]:
    scored = [(sum(1 for a, b in pairs if twins(words[a - 1], words[b - 1])), pairs) for pairs in family]
    return max(scored)


counts = sorted(((sum(1 for a, b in pairs if twins(COLUMN[a - 1], COLUMN[b - 1])), how) for pairs, how in family.items()), reverse=True)
print("   column as written, twin pairs by folding (best five): " + "; ".join(f"{count} (middle {how[0]}, first {how[1]} words, then {how[2]:+})" for count, how in counts[:5]))
print("   column as written, twin pairs over all foldings: " + " ".join(str(count) for count, _ in counts))
rng = random.Random(15)
dealt_best = []
for _ in range(2000):
    dealt = COLUMN[:]
    rng.shuffle(dealt)
    dealt_best.append(best(dealt)[0])
print("   words dealt anew, the best folding of each deal: " + "  ".join(f"{value}: {dealt_best.count(value)}" for value in sorted(set(dealt_best))))
