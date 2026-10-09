"""
Pictures to the empty bands of the wheel of f57v (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 18).

Bands     images/teorie/f57v_prazdne_pasy.jpg: the scan of the wheel with the three empty bands tinted, and
          beside it the seven bands from the rim to the centre as bars of their widths. The scan is bare:
          our other pictures write the readings into exactly those empty bands.
Around    images/teorie/f57v_prazdne_pasy_dokola.jpg: the three empty bands unrolled quarter by quarter with
          the contrast raised, to see whether anything stands in them.
Sectors   images/teorie/kruhy_knihy_vysece.jpg: one straightened sector of the wheel and of every other
          circular drawing of the book that has rings of writing (the rim at the top, the centre below),
          with the hand of the page from the header of the transliteration. The centre of a drawing is read
          off the scan by eye and then moved, within SOUGHT points, to where the ink lies most sharply in
          circles.

Nothing is measured here; the widths are those of f57v_empty_bands.py. Whether a band of another drawing is
empty is judged by eye on the sector, one sector of SPAN degrees a drawing.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_empty_bands_figure.py > f57v_empty_bands_figure_run.txt
"""

from __future__ import annotations

import re
import math
import numpy as np
import f57v_turntable as turntable
import f57v_empty_bands as measured
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from scipy import ndimage
from pathlib import Path

BANDS_PICTURE = "f57v_prazdne_pasy.jpg"
AROUND_PICTURE = "f57v_prazdne_pasy_dokola.jpg"
SECTORS_PICTURE = "kruhy_knihy_vysece.jpg"
TRANSLITERATION = Path("ZL3b-n.txt")
HAND = re.compile(r"^<(f\w+)>\s+<!.*\$H=(\d)")
WHEEL = "f57v"
EMPTY_INK = (255, 212, 0)
WRITTEN_INK = (190, 190, 190)
SHOWN = 1800
PANEL = 820
BAR = 4.2
NAMES = ("4. prstenec, znaky", "prázdný pás", "3. prstenec, písmo", "prázdný pás", "řada sedmnácti", "prázdný pás", "1. prstenec, písmo")
BETWEEN = ("mezi 4. a 3. prstencem", "mezi 3. prstencem a řadou", "mezi řadou a 1. prstencem")
UNROLLED = 1500
BRIM = 8
SPAN = 26
WIDE = 228
TALL = 420
A_ROW = 13
DEEP = 0.28
SOUGHT = ((48, 16), (12, 4))
DRAWINGS = (
    ("f57v", "f57v", (1728, 1459), 1240, 20),
    ("f67r1", "f67r", (1267, 1836), 1130, 90),
    ("f67r2", "f67r", (3721, 1454), 1200, 90),
    ("f67v2", "f67v", (3670, 1645), 1150, 180),
    ("f68r3", "f68r", (5825, 1815), 1330, 180),
    ("f68v3", "f68v", (2073, 1900), 1250, 90),
    ("f68v2", "f68v", (4559, 1675), 1050, 90),
    ("f68v1", "f68v", (6818, 1635), 1150, 180),
    ("f69r", "f69r", (1328, 1802), 1050, 180),
    ("f69v", "f70r", (1902, 1684), 1180, 180),
    ("f70r1", "f70r", (4124, 1684), 1130, 180),
    ("f70r2", "f70r", (6447, 1568), 1250, 180),
    ("f70v2", "c_70v_part", (1699, 1626), 1300, 180),
    ("f70v1", "c_70v_part_2", (2005, 1702), 1500, 180),
    ("f71r", "f71r", (1297, 1838), 1330, 180),
    ("f71v", "c_71v_and_72r", (1391, 1347), 1050, 180),
    ("f72r1", "c_71v_and_72r", (3202, 1420), 1050, 180),
    ("f72r2", "c_71v_and_72r", (5086, 1420), 1050, 180),
    ("f72r3", "c_71v_and_72r", (7013, 1420), 1050, 180),
    ("f72v3", "c_72v_part", (1601, 1807), 1280, 180),
    ("f72v2", "c_72v_part_2", (2256, 1885), 1330, 180),
    ("f72v1", "c_72v_part_2", (4668, 1738), 1330, 180),
    ("f73r", "f73r", (1266, 1807), 1230, 180),
    ("f73v", "f73v", (1619, 1728), 1200, 180),
    ("f85r2", "c_85r_part_86v_part_part_of_85_86_foldout", (1723, 1812), 1250, 180),
    ("f86v4", "c_85r_part_86v_part_part_of_85_86_foldout", (4194, 1723), 1200, 180),
)


def main() -> None:
    grey = measured.grey(turntable.SCAN)
    between = measured.bands(measured.circles(grey))
    with_bands(grey, between).save(figures.FOLDER / BANDS_PICTURE, quality=88)
    around(grey, between).save(figures.FOLDER / AROUND_PICTURE, quality=88)
    sectors().save(figures.FOLDER / SECTORS_PICTURE, quality=88)


def with_bands(grey: np.ndarray, between: list[measured.Band]) -> Image.Image:
    cx, cy = turntable.CENTRE
    scan = Image.open(turntable.SCAN).convert("RGB")
    square = Image.new("RGB", (2 * turntable.OUTER, 2 * turntable.OUTER), "white")
    square.paste(scan, (turntable.OUTER - cx, turntable.OUTER - cy))
    crop = square.resize((SHOWN, SHOWN), Image.LANCZOS)
    scale = SHOWN / (2 * turntable.OUTER)
    tint = Image.new("RGBA", crop.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(tint)
    for band in reversed(between):
        if band.written:
            pen.ellipse(box(band.outer * scale), fill=(0, 0, 0, 0))
        else:
            pen.ellipse(box(band.outer * scale), fill=EMPTY_INK + (88,))
            pen.ellipse(box(band.inner * scale), fill=(0, 0, 0, 0))

    sheet = Image.new("RGB", (SHOWN + PANEL, SHOWN), "white")
    sheet.paste(Image.alpha_composite(crop.convert("RGBA"), tint).convert("RGB"), (0, 0))
    panel(ImageDraw.Draw(sheet), SHOWN + 40, grey, between)
    return sheet


def box(radius: float) -> tuple[float, float, float, float]:
    return SHOWN / 2 - radius, SHOWN / 2 - radius, SHOWN / 2 + radius, SHOWN / 2 + radius


def panel(pen: ImageDraw.ImageDraw, left: int, grey: np.ndarray, between: list[measured.Band]) -> None:
    title, letters, small = (ImageFont.truetype(figures.MONO, size) for size in (38, 30, 25))
    pen.text((left, 60), "Sedm pásů kola,", font=title, fill="black")
    pen.text((left, 108), "od okraje ke středu", font=title, fill="black")
    top = 210
    for name, band in zip(reversed(NAMES), reversed(between)):
        ink = WRITTEN_INK if band.written else EMPTY_INK
        print(f"{name}\t{band.inner:.1f}\t{band.outer:.1f}\t{band.width:.1f}\t{measured.dark_share(grey, band):.2%}")
        pen.text((left, top), name, font=letters, fill="black")
        pen.rectangle((left, top + 44, left + band.width * BAR, top + 84), fill=ink, outline="black")
        pen.text((left + band.width * BAR + 16, top + 48), f"{band.width:.0f}", font=letters, fill="black")
        top += 128

    pen.text((left, top + 6), "střed: čtyři postavy", font=letters, fill="black")
    top += 110
    for row in ("Čísla jsou šířka pásu v bodech skenu;", "milimetr je asi 15 bodů.", "", "Inkoust: psané pásy 9 až 12 % plochy,", "prázdné pod 1 %.", "", "Sken je tu bez přepisu: jiné naše", "obrázky píšou latinku právě do", "prázdných pásů."):
        pen.text((left, top), row, font=small, fill="#333333")
        top += 36


def around(grey: np.ndarray, between: list[measured.Band]) -> Image.Image:
    cx, cy = turntable.CENTRE
    font = ImageFont.truetype(figures.MONO, 24)
    strips = []
    for said, band in zip(BETWEEN, [band for band in between if not band.written]):
        for quarter in range(4):
            radii = np.linspace(band.outer + BRIM, band.inner - BRIM, int(band.width) + 2 * BRIM)
            radius, angle = np.meshgrid(radii, np.radians(np.linspace(quarter * 90, quarter * 90 + 90, UNROLLED)), indexing="ij")
            strip = ndimage.map_coordinates(grey, [cy - radius * np.cos(angle), cx + radius * np.sin(angle)], order=1)
            low, high = np.percentile(strip, (0.5, 99.5))
            strips.append((f"{said}, {quarter * 90}° až {quarter * 90 + 90}°", np.clip((strip - low) / (high - low) * 255, 0, 255).astype(np.uint8)))

    sheet = Image.new("L", (UNROLLED + 20, sum(strip.shape[0] + 36 for _, strip in strips) + 10), 255)
    pen = ImageDraw.Draw(sheet)
    top = 6
    for said, strip in strips:
        pen.text((10, top), said, font=font, fill=0)
        sheet.paste(Image.fromarray(strip), (10, top + 30))
        top += strip.shape[0] + 36
    return sheet.convert("RGB")


def sectors() -> Image.Image:
    hands = dict(HAND.match(line).groups() for line in TRANSLITERATION.read_text(encoding="latin-1").splitlines() if HAND.match(line))
    font = ImageFont.truetype(figures.MONO, 22)
    rows = math.ceil(len(DRAWINGS) / A_ROW)
    sheet = Image.new("RGB", (A_ROW * (WIDE + 10) + 10, rows * (TALL + 44) + 10), "white")
    pen = ImageDraw.Draw(sheet)
    loaded: tuple[str, np.ndarray] = ("", np.zeros((1, 1, 3), dtype=np.uint8))
    for number, (page, scan, guess, rim, towards) in enumerate(DRAWINGS):
        if loaded[0] != scan:
            loaded = (scan, np.asarray(Image.open(f"scans/{scan}.jpg").convert("RGB")))

        pixels = loaded[1]
        centre = centred(pixels[:, :, 1], guess, rim)
        print(f"{page}\thand {hands[page]}\tcentre by eye {guess}\tcentre used {centre}\trim {rim}\tsector towards {towards}")
        left, top = 10 + (number % A_ROW) * (WIDE + 10), 6 + (number // A_ROW) * (TALL + 44)
        sheet.paste(Image.fromarray(sector(pixels, centre, rim, towards)), (left, top + 34))
        pen.text((left + 2, top + 4), f"{page}  r.{hands[page]}", font=font, fill="#d81b60" if page == WHEEL else "black")
        if page == WHEEL:
            pen.rectangle((left - 3, top + 31, left + WIDE + 2, top + 36 + TALL), outline="#d81b60", width=4)

    return sheet


def centred(green: np.ndarray, guess: tuple[int, int], rim: float) -> tuple[int, int]:
    """
    The centre near `guess` around which the ink of the drawing lies most sharply in circles: for every
    centre tried the mean brightness at every radius, and the sum of squares of what is left of that profile
    when its running mean is taken away.
    """
    best = guess
    for reach, step in SOUGHT:
        tried = [(best[0] + across, best[1] + down) for across in range(-reach, reach + 1, step) for down in range(-reach, reach + 1, step)]
        best = max(tried, key=lambda centre: sharpness(green, centre, rim))
    return best


def sharpness(green: np.ndarray, centre: tuple[int, int], rim: float) -> float:
    radius, angle = np.meshgrid(np.arange(DEEP * rim, 1.02 * rim, 3.0), np.radians(np.arange(0, 360, 2.0)), indexing="ij")
    xs = np.clip((centre[0] + radius * np.sin(angle)).astype(int), 0, green.shape[1] - 1)
    ys = np.clip((centre[1] - radius * np.cos(angle)).astype(int), 0, green.shape[0] - 1)
    profile = green[ys, xs].mean(axis=1)
    left = profile - np.convolve(profile, np.ones(9) / 9, mode="same")
    return float((left[6:-6] ** 2).sum())


def sector(pixels: np.ndarray, centre: tuple[int, int], rim: float, towards: float) -> np.ndarray:
    radius, angle = np.meshgrid(np.linspace(rim, DEEP * rim, TALL), np.radians(np.linspace(towards - SPAN / 2, towards + SPAN / 2, WIDE)), indexing="ij")
    xs, ys = centre[0] + radius * np.sin(angle), centre[1] - radius * np.cos(angle)
    return np.dstack([ndimage.map_coordinates(pixels[:, :, channel], [ys, xs], order=1, mode="constant", cval=255, output=np.float32) for channel in range(3)]).astype(np.uint8)


if __name__ == "__main__":
    main()
