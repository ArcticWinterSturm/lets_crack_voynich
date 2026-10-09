"""
Picture for the notes on the centre of the wheel of f57v, over the scan with the readings: every inscription of
the centre joined by a line to the neighbouring items of a ring it is nearest to once the twins are merged
(twin_rank.py). Full line: the nearest of all candidates of the wheel. Dashed: seen by eye, not the nearest by
the count. Nothing is measured here.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import math
import figures
from PIL import ImageDraw

RED, BLUE, GREEN, VIOLET, GREY, ORANGE = figures.RED, figures.BLUE, figures.GREEN, figures.VIOLET, figures.GREY, (215, 120, 0)


def along(draw: ImageDraw.ImageDraw, first: tuple[float, float], last: tuple[float, float], colour: tuple[int, int, int]) -> None:
    draw.line((*figures.at(*first), *figures.at(*last)), fill=colour + (70,), width=46)


def joined(draw: ImageDraw.ImageDraw, first: tuple[float, float], last: tuple[float, float], colour: tuple[int, int, int], dashed: bool = False) -> None:
    (x1, y1), (x2, y2) = figures.at(*first), figures.at(*last)
    if not dashed:
        draw.line((x1, y1, x2, y2), fill=colour + (235,), width=5)
        return
    length = math.hypot(x2 - x1, y2 - y1)
    steps = int(length / 22)
    for step in range(0, steps, 2):
        a, b = step / steps, min(1.0, (step + 1) / steps)
        draw.line((x1 + (x2 - x1) * a, y1 + (y2 - y1) * a, x1 + (x2 - x1) * b, y1 + (y2 - y1) * b), fill=colour + (235,), width=5)


def main() -> None:
    page, draw = figures.canvas()
    ring1, ring3, ring4 = figures.RINGS["1"], figures.RINGS["3"], figures.RINGS["4"]

    figures.sector(draw, 201.9, 220.5, *ring1, BLUE)
    figures.sector(draw, 41.5, 72.5, 405, 505, BLUE)
    joined(draw, (211.2, 1030), (56.8, 405), BLUE)

    figures.sector(draw, 36.6, 52.9, *ring1, GREEN)
    figures.sector(draw, 195.5, 227, 345, 440, GREEN)
    joined(draw, (46.0, 1030), (211.5, 345), GREEN)
    along(draw, (219, 84), (227, 338), GREEN)
    joined(draw, (44.5, 1030), (221, 150), GREEN, True)

    figures.sector(draw, 202.3, 224.5, *ring4, GREEN, 3)

    figures.sector(draw, 267.3, 289.5, *ring3, RED)
    figures.sector(draw, 250, 309, 190, 300, RED)
    joined(draw, (278.4, 648), (279.5, 300), RED)

    figures.sector(draw, 176.2, 192.6, *ring1, VIOLET)
    along(draw, (332, 118), (325.7, 266), VIOLET)
    joined(draw, (184.4, 1030), (329, 190), VIOLET)

    figures.sector(draw, 232.9, 247.5, *ring1, ORANGE)
    along(draw, (57, 122), (58.6, 336), ORANGE)
    joined(draw, (240.2, 1030), (58, 230), ORANGE, True)

    figures.legend(draw, [
        (None, "Nápis středu a sousedé v prstenci, kterým je"),
        (None, "po slití dvojčat nejblíž ze 130 slov a dvojic"),
        (None, "sousedů celého kola. Plná čára: nejbližší."),
        (None, ""),
        (figures.RED, "otal + daro  →  otardaly"),
        (None, "   na místě; l a r prohozené, o → y"),
        (None, ""),
        (figures.BLUE, "okeey + daram  →  otodaram"),
        (None, "   naproti; k → t, ee → o, y na švu vypadlo"),
        (None, ""),
        (figures.GREEN, "o + rkedam  →  olkeedal"),
        (None, "   naproti; r → l, e → ee, m → l"),
        (None, "   a na místě: otodal ve 4. prstenci"),
        (None, "   čárkovaně: f o r|kedam → ocfhor okear"),
        (None, "   (šev posunutý o znak; jen okem)"),
        (None, ""),
        (figures.VIOLET, "dal + karody  →  arkaldy"),
        (None, "   protější čtvrtina; l a r prohozené,"),
        (None, "   d a o vypadly"),
        (None, ""),
        (ORANGE, "okal okal  →  aralarar"),
        (None, "   čárkovaně: přesně naproti paprsku;"),
        (None, "   o → a, k → r dá aral aral (jen okem)"),
        (None, ""),
        (None, "Bez zdroje: oparairdly, okeely."),
    ])
    path = figures.HERE / "obr_naproti.jpg"
    page.save(path, quality=90)
    print(path, page.size)


if __name__ == "__main__":
    main()
