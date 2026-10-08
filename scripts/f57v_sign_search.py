"""
Where else in the manuscript does the sign of the twelfth place of the row of f57v stand? (the chapter "Hra
s písmenky" of remotefox_analyza_spojeni_dokumentu.md, section "Geometrie kola"; RemoteFox, 8. 10. 2026, of
the sign the transliteration reads r: "it is neither s nor r ... find it anywhere else in the text ... it is
something like a bloody rotated 2")

The transliteration cannot be asked, it reads the sign r; the search goes by the shape of the ink.

Sign      The twelfth place of the row in each of the four quarters, cut upright from the scan: ink is what
          is darker than its surroundings by DARKER (the mean of AROUND points). The sign is written in two
          or three strokes that do not always touch, so strokes nearer than JOIN points are taken as one
          piece; the piece nearest the middle of the cut is the sign. Four patterns. (The first run took
          the largest stroke alone, the hook, which every r and s has, and found nothing but those.)
Pieces    On every scan of data/scans the pieces of ink, joined the same way, whose longer side is between
          SMALLER and LARGER times that of the sign and whose ink is at least LEAST points.
Likeness  A piece and a pattern are each set in a square, shrunk to SIZE by SIZE points and blurred; the
          likeness is the cosine of the two. A piece is set against the four patterns turned by every TURN
          degrees and keeps the best (the signs of a ring stand at every angle); the turn is kept, so that
          a piece standing as the pattern stands (within UPRIGHT degrees) can be told from one that only
          fits when turned.
Shown     How like one another the four patterns are, and how like them the fourth place of the row is
          (read r as well) and the other single signs of the wheel read r or s; then the pieces of f57v
          most like the sign, and the pieces of every other scan most like it, standing upright and turned,
          each cut from its scan on a sheet (images/teorie/f57v_znak_12_jinde.jpg).

No test: a search by eye with a sieve before it. A sign that touches its neighbour is one piece with it and
is missed, and inside a word the letters stand nearer than JOIN points, so this finds signs that stand by
themselves; a sign written smaller or larger than the bounds is missed.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_sign_search.py > f57v_sign_search_run.txt
"""

from __future__ import annotations

import sys
import cv2
import numpy as np
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path

SCANS = Path("scans")
PLACE = 11
OTHER_PLACE = 3
QUARTER = 17
CUT = 150
AROUND = 24
DARKER = 26
LEAST = 60
JOIN = 9
SMALLER = 0.45
LARGER = 1.4
SIZE = 32
TURN = 15
UPRIGHT = 20
KEPT = 48
TILE = 150
OWN = "f57v"

Piece = tuple[float, int, str, int, int, int, int]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    scan = np.asarray(Image.open(turntable.SCAN).convert("L"))
    row = wheel.standing(virtual.ROW)
    signs = [sign_at(scan, row[quarter * QUARTER + PLACE].middle, virtual.ROW) for quarter in range(4)]
    longer = float(np.mean([max(sign.shape) for sign in signs]))
    patterns, turns = turned_patterns(signs)

    print("### Znak dvanáctého místa řady: jak si jsou čtyři vzory podobné a co je jim podobné na kole\n")
    print(f"Delší strana znaku je v průměru {longer:.0f} bodů skenu. Podobnost 1 je totéž, 0 nic společného.\n")
    print("| co | kde | podobnost vzorům (bez otáčení) |")
    print("|---|---|---|")
    for quarter, sign in enumerate(signs):
        others = np.stack([set_square(other) for place, other in enumerate(signs) if place != quarter])
        print(f"| 12. místo řady | {quarter + 1}. čtvrtina | {czech(float((others @ set_square(sign)).max()))} (proti zbylým třem) |")
    upright = np.stack([set_square(sign) for sign in signs])
    for quarter in range(4):
        other = sign_at(scan, row[quarter * QUARTER + OTHER_PLACE].middle, virtual.ROW)
        print(f"| 4. místo řady (čteno `r`) | {quarter + 1}. čtvrtina | {czech(float((upright @ set_square(other)).max()))} |")
    for name in ("prstenec4", "prstenec3", "prstenec1"):
        for item in wheel.standing(name):
            if item.text in ("r", "s"):
                other = sign_at(scan, item.middle, name)
                print(f"| {virtual.SAID[name]}, čteno {figures.code(item.text)} | {item.middle:.0f}° | {czech(float((upright @ set_square(other)).max()))} |")

    found: list[Piece] = []
    paths = sorted(SCANS.glob("*.jpg"))
    for number, path in enumerate(paths):
        found += pieces_like(path, patterns, turns, longer)
        print(f"{number + 1}/{len(paths)} {path.stem}", file=sys.stderr)

    own = sorted((piece for piece in found if piece[2] == OWN), reverse=True)[:KEPT]
    elsewhere = [piece for piece in found if piece[2] != OWN]
    standing = sorted((piece for piece in elsewhere if min(piece[1], 360 - piece[1]) <= UPRIGHT), reverse=True)[:KEPT]
    turned = sorted((piece for piece in elsewhere if min(piece[1], 360 - piece[1]) > UPRIGHT), reverse=True)[:KEPT]
    for said, pieces, name in (("Na f57v", own, "f57v_znak_12_na_kole.jpg"), ("Jinde, stojící jako vzor", standing, "f57v_znak_12_jinde.jpg"), ("Jinde, otočené", turned, "f57v_znak_12_jinde_otocene.jpg")):
        print(f"\n### {said}: {len(pieces)} kusů inkoustu nejpodobnějších znaku\n")
        print("| pořadí | podobnost | otočení | sken | místo na skenu (x, y) |")
        print("|---|---|---|---|---|")
        for place, (likeness, turn, page, x, y, wide, high) in enumerate(pieces):
            print(f"| {place + 1} | {czech(likeness)} | {turn}° | {page} | {x + wide // 2}, {y + high // 2} |")
        sheet_of(pieces, signs).save(figures.FOLDER / name, quality=90)
    print(f"\nProhledáno {len(paths)} skenů, kusů inkoustu vhodné velikosti {len(found)}.")


def sign_at(scan: np.ndarray, angle: float, name: str) -> np.ndarray:
    """
    The ink of the single sign of a ring that stands at an angle, cut upright: the piece of ink nearest the
    middle of the cut, as a tight array of ink and no ink.
    """
    cx, cy = turntable.CENTRE
    inner, outer = figures.RING_INK[name]
    radius = (inner + outer) // 2
    turned = np.asarray(Image.fromarray(scan).rotate(angle, center=(cx, cy), resample=Image.BICUBIC))
    cut = turned[cy - radius - CUT // 2 : cy - radius + CUT // 2, cx - CUT // 2 : cx + CUT // 2]
    ink, count, labels, stats, middles = joined_pieces(cut)
    kept = [label for label in range(1, count) if stats[label, cv2.CC_STAT_AREA] >= LEAST]
    label = min(kept, key=lambda label: np.hypot(middles[label][0] - CUT / 2, middles[label][1] - CUT / 2))
    return ink_in(ink, labels, stats, label)


def joined_pieces(gray: np.ndarray) -> tuple[np.ndarray, int, np.ndarray, np.ndarray, np.ndarray]:
    """
    The ink of a picture and its pieces, strokes nearer than JOIN points taken as one piece.
    """
    ink = ink_of(gray)
    closed = cv2.morphologyEx(ink.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (JOIN, JOIN)))
    count, labels, stats, middles = cv2.connectedComponentsWithStats(closed, connectivity=8)
    return ink, count, labels, stats, middles


def ink_in(ink: np.ndarray, labels: np.ndarray, stats: np.ndarray, label: int) -> np.ndarray:
    """
    The ink of one piece, cut tight.
    """
    x, y, wide, high = stats[label, :4]
    piece = ink[y : y + high, x : x + wide] & (labels[y : y + high, x : x + wide] == label)
    ys, xs = np.nonzero(piece)
    return piece[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1] if len(ys) else piece


def ink_of(gray: np.ndarray) -> np.ndarray:
    blurred = cv2.GaussianBlur(gray.astype(np.float32), (0, 0), AROUND)
    return gray.astype(np.float32) < blurred - DARKER


def set_square(ink: np.ndarray) -> np.ndarray:
    """
    A piece of ink set in the middle of a square, shrunk to SIZE by SIZE, blurred, as a vector of length 1.
    """
    side = max(ink.shape)
    square = np.zeros((side, side), dtype=np.float32)
    top, left = (side - ink.shape[0]) // 2, (side - ink.shape[1]) // 2
    square[top : top + ink.shape[0], left : left + ink.shape[1]] = ink
    small = cv2.GaussianBlur(cv2.resize(square, (SIZE, SIZE), interpolation=cv2.INTER_AREA), (0, 0), 1.0).ravel()
    return small / (np.linalg.norm(small) or 1.0)


def turned_patterns(signs: list[np.ndarray]) -> tuple[np.ndarray, list[int]]:
    """
    The patterns turned by every TURN degrees, each cut tight again and set in its square; the turn of each.
    """
    vectors, turns = [], []
    for sign in signs:
        side = int(np.hypot(*sign.shape)) + 4
        canvas = np.zeros((side, side), dtype=np.uint8)
        top, left = (side - sign.shape[0]) // 2, (side - sign.shape[1]) // 2
        canvas[top : top + sign.shape[0], left : left + sign.shape[1]] = sign * 255
        for turn in range(0, 360, TURN):
            matrix = cv2.getRotationMatrix2D((side / 2, side / 2), -turn, 1.0)
            rotated = cv2.warpAffine(canvas, matrix, (side, side), flags=cv2.INTER_LINEAR) > 127
            ys, xs = np.nonzero(rotated)
            vectors.append(set_square(rotated[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]))
            turns.append(turn)
    return np.stack(vectors), turns


def pieces_like(path: Path, patterns: np.ndarray, turns: list[int], longer: float) -> list[Piece]:
    gray = np.asarray(Image.open(path).convert("L"))
    ink, count, labels, stats, _ = joined_pieces(gray)
    chosen = [label for label in range(1, count) if stats[label, cv2.CC_STAT_AREA] >= LEAST and SMALLER * longer <= max(stats[label, 2], stats[label, 3]) <= LARGER * longer]
    if not chosen:
        return []

    vectors = [set_square(ink_in(ink, labels, stats, label)) for label in chosen]
    likeness = np.stack(vectors) @ patterns.T
    best = likeness.argmax(axis=1)
    return [(float(likeness[place, best[place]]), turns[best[place]], path.stem, int(stats[label, 0]), int(stats[label, 1]), int(stats[label, 2]), int(stats[label, 3])) for place, label in enumerate(chosen)]


def sheet_of(pieces: list[Piece], signs: list[np.ndarray]) -> Image.Image:
    """
    The pieces cut from their scans, the best first, under a line with the four patterns.
    """
    columns = 8
    lines = -(-len(pieces) // columns) + 1
    sheet = Image.new("RGB", (columns * TILE, lines * (TILE + 24)), "white")
    pen = ImageDraw.Draw(sheet)
    letters = ImageFont.truetype(figures.MONO, 13)
    for place, sign in enumerate(signs):
        tile = Image.fromarray((~sign).astype(np.uint8) * 255).convert("RGB")
        tile.thumbnail((TILE - 30, TILE - 30))
        sheet.paste(tile, (place * TILE + 15, 24 + 15))
        pen.text((place * TILE + 4, 4), f"vzor, {place + 1}. čtvrtina", font=letters, fill="black")
    opened: dict[str, Image.Image] = {}
    for place, (likeness, turn, page, x, y, wide, high) in enumerate(pieces):
        if page not in opened:
            opened[page] = Image.open(SCANS / f"{page}.jpg").convert("RGB")
        cx, cy = x + wide // 2, y + high // 2
        tile = opened[page].crop((cx - TILE // 2, cy - TILE // 2, cx + TILE // 2, cy + TILE // 2))
        left, top = (place % columns) * TILE, (place // columns + 1) * (TILE + 24)
        sheet.paste(tile, (left, top + 24))
        pen.text((left + 4, top + 5), f"{place + 1}. {page} {czech(likeness)} {turn}°", font=letters, fill="black")
    return sheet


def czech(number: float) -> str:
    return f"{number:.2f}".replace(".", ",")


if __name__ == "__main__":
    main()
