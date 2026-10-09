"""
Cuts of the scan of f57v for the opponent of direction "citelnost": a band of a ring straightened straight
from the scan (angle runs to the right, clockwise; the outer edge is on top), and a plain cut around a
point of a ring with the ray turned upright.

The centre and the radii of the rings are those of f57v_turntable (points of the scan).

Imported by the other scripts of this folder.
"""

from __future__ import annotations

import math
import numpy
from PIL import Image
from pathlib import Path

SCAN = Path("scans/f57v.jpg")
CENTRE = (1728, 1459)
CUTS = {"prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1340)}


def read_scan() -> numpy.ndarray:
    return numpy.asarray(Image.open(SCAN).convert("RGB"), dtype=float)


def straightened(scan: numpy.ndarray, inner: float, outer: float, start: float, end: float, per_degree: float, per_point: float = 1.0) -> Image.Image:
    """
    The band between two radii from one angle to another, straightened: a column is an angle, a row a radius.

    Args:
        scan: The scan as an array.
        inner: The inner radius in points of the scan.
        outer: The outer radius.
        start: The angle at the left edge, degrees clockwise from the top.
        end: The angle at the right edge.
        per_degree: Points of the picture for a degree.
        per_point: Points of the picture for a point of the scan along the radius.
    """
    width = int(((end - start) % 360) * per_degree)
    height = int((outer - inner) * per_point)
    angles = numpy.radians(start + numpy.arange(width) / per_degree)
    radii = outer - numpy.arange(height) / per_point
    x = CENTRE[0] + numpy.outer(radii, numpy.sin(angles))
    y = CENTRE[1] - numpy.outer(radii, numpy.cos(angles))
    return Image.fromarray(sampled(scan, x, y).astype("uint8"))


def upright(scan: numpy.ndarray, radius: float, angle: float, half_width: int, half_height: int, zoom: float) -> Image.Image:
    """
    A plain cut of the scan around a point of a ring, turned so that its ray points up; nothing is
    stretched, so the shapes of the signs are those of the parchment.
    """
    turn = math.radians(angle)
    across = numpy.arange(-half_width * zoom, half_width * zoom) / zoom
    along = numpy.arange(half_height * zoom, -half_height * zoom, -1) / zoom
    middle_x = CENTRE[0] + radius * math.sin(turn)
    middle_y = CENTRE[1] - radius * math.cos(turn)
    x = middle_x + numpy.outer(along, numpy.full(len(across), math.sin(turn))) + numpy.outer(numpy.ones(len(along)), across * math.cos(turn))
    y = middle_y - numpy.outer(along, numpy.full(len(across), math.cos(turn))) + numpy.outer(numpy.ones(len(along)), across * math.sin(turn))
    return Image.fromarray(sampled(scan, x, y).astype("uint8"))


def sampled(scan: numpy.ndarray, x: numpy.ndarray, y: numpy.ndarray) -> numpy.ndarray:
    """
    The scan read at points between its points (bilinear); outside the scan white.
    """
    height, width, _ = scan.shape
    inside = (x >= 0) & (x < width - 1) & (y >= 0) & (y < height - 1)
    x0 = numpy.clip(numpy.floor(x).astype(int), 0, width - 2)
    y0 = numpy.clip(numpy.floor(y).astype(int), 0, height - 2)
    fx = (x - x0)[..., None]
    fy = (y - y0)[..., None]
    top = scan[y0, x0] * (1 - fx) + scan[y0, x0 + 1] * fx
    bottom = scan[y0 + 1, x0] * (1 - fx) + scan[y0 + 1, x0 + 1] * fx
    out = top * (1 - fy) + bottom * fy
    out[~inside] = 255
    return out
