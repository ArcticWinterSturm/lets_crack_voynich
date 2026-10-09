"""
A piece of the wheel of f57v cut out of the scan and turned upright: the span of clock angles and of radii
is brought to the top of the wheel (the outward direction up), so the writing reads from left to right.
"""
from __future__ import annotations

import math
from PIL import Image

CENTRE = (1728, 1459)
_scan = None


def scan() -> Image.Image:
    global _scan
    if _scan is None:
        _scan = Image.open("scans/f57v.jpg").convert("RGB")
    return _scan


def cut(start: float, end: float, inner: float, outer: float, zoom: float = 3.0) -> Image.Image:
    """
    The part of the wheel between two clock angles and two radii, turned so that its middle stands at the top.
    """
    span = (end - start) % 360
    middle = (start + span / 2) % 360
    reach = int(outer + 40)
    box = (CENTRE[0] - reach, CENTRE[1] - reach, CENTRE[0] + reach, CENTRE[1] + reach)
    square = Image.new("RGB", (2 * reach, 2 * reach), (255, 255, 255))
    source = scan()
    clipped = (max(box[0], 0), max(box[1], 0), min(box[2], source.width), min(box[3], source.height))
    square.paste(source.crop(clipped), (clipped[0] - box[0], clipped[1] - box[1]))
    turned = square.rotate(middle, resample=Image.BICUBIC, center=(reach, reach))
    half = outer * math.sin(math.radians(span / 2)) + 12
    piece = turned.crop((int(reach - half), int(reach - outer - 8), int(reach + half), int(reach - inner * math.cos(math.radians(span / 2)) + 8)))
    return piece.resize((int(piece.width * zoom), int(piece.height * zoom)), Image.LANCZOS)
