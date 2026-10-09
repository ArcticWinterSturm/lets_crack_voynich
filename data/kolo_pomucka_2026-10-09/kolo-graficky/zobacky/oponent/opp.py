"""
Opponent's own tools: the rings of f57v unrolled from the scan (independent of the finder's zob.py), the ink
of an item measured on the unrolled strip, and the wheel as items.

Angles: 0 at the top of the page, clockwise, from CENTRE of f57v_turntable. A strip has the angle running to
the right and the outside of the ring up.
"""

from __future__ import annotations

import numpy
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from PIL import Image
from pathlib import Path
from scipy.ndimage import gaussian_filter
from scipy.ndimage import map_coordinates

HERE = Path(__file__).parent
SCAN = Path("scans/f57v.jpg")
CENTRE = (1728.0, 1459.0)
INK = {"prstenec1": (1056, 1200), "prstenec2": (860, 980), "prstenec3": (668, 794), "prstenec4": (506, 612)}
PER_DEGREE = 20
DARKER = 35
WIDE = 8.0
ROW = "prstenec2"
SPECIAL = ("v", "x", "169v", "170", "171", "c", "172")

_scan = None


def scan() -> numpy.ndarray:
    global _scan
    if _scan is None:
        _scan = numpy.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    return _scan


def wheel() -> virtual.Wheel:
    return virtual.Wheel(reading.joined(turntable.ring_items()))


def strip(start: float, span: float, inner: float, outer: float, per_degree: float = PER_DEGREE, centre: tuple[float, float] = CENTRE) -> numpy.ndarray:
    """
    The band between two radii from the angle start over span degrees, unrolled: RGB, outside up.
    """
    width = int(round(span * per_degree))
    height = int(round(outer - inner))
    angles = numpy.radians(start + (numpy.arange(width) + 0.5) / per_degree)
    radii = outer - (numpy.arange(height) + 0.5)
    xs = centre[0] + radii[:, None] * numpy.sin(angles)[None, :]
    ys = centre[1] - radii[:, None] * numpy.cos(angles)[None, :]
    picture = scan()
    return numpy.stack([map_coordinates(picture[:, :, channel], [ys, xs], order=1, mode="nearest") for channel in range(3)], axis=-1)


def ink(band: numpy.ndarray) -> numpy.ndarray:
    """
    Where the band is darker than its surroundings by DARKER grey levels.
    """
    grey = band.mean(axis=-1)
    ground = gaussian_filter(grey, sigma=30)
    return (ground - grey) > DARKER


def measured(name: str, start: float, end: float, pad: float = 1.2, centre: tuple[float, float] = CENTRE) -> tuple[float, float, float] | None:
    """
    The ink of an item of a ring measured on the scan: where its ink starts, ends and has its centre of mass
    (degrees), looked for from pad degrees before the start of the table to pad degrees behind its end; the
    run of ink columns that holds the middle of the table item, with gaps of up to 0.25 degrees bridged. The
    drawn circles the writing stands between are left out: the rows of the band that are ink over more than
    0.4 of a window of WIDE degrees round the item, and two rows on either side of them.
    """
    inner, outer = INK[name]
    width = (end - start) % 360
    band = strip(start - WIDE, width + 2 * WIDE, inner, outer, centre=centre)
    mask = ink(band)
    ruled = numpy.flatnonzero(mask.mean(axis=1) > 0.4)
    for row in ruled:
        mask[max(0, row - 2) : row + 3, :] = False
    first = int(round((WIDE - pad) * PER_DEGREE))
    last = int(round((WIDE + width + pad) * PER_DEGREE))
    columns = mask.sum(axis=0)[first:last]
    filled = columns >= 2
    middle = int(round((pad + width / 2) * PER_DEGREE))
    bridge = int(0.25 * PER_DEGREE)
    on = numpy.flatnonzero(filled)
    if not len(on):
        return None
    nearest = on[numpy.argmin(numpy.abs(on - middle))]
    left = right = nearest
    while True:
        further = on[(on < left) & (on >= left - bridge - 1)]
        if not len(further):
            break
        left = further.min()
    while True:
        further = on[(on > right) & (on <= right + bridge + 1)]
        if not len(further):
            break
        right = further.max()
    weights = columns[left : right + 1].astype(float)
    mass = (numpy.arange(left, right + 1) * weights).sum() / weights.sum()
    to_angle = lambda column: (start - pad + (column + 0.5) / PER_DEGREE) % 360
    return to_angle(left), to_angle(right), to_angle(mass)


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def signed(one: float, other: float) -> float:
    return (one - other + 180) % 360 - 180


def save(band: numpy.ndarray, path: Path, zoom: float = 1.0) -> Path:
    picture = Image.fromarray(numpy.clip(band, 0, 255).astype("uint8"))
    if zoom != 1.0:
        picture = picture.resize((int(picture.width * zoom), int(picture.height * zoom)), Image.LANCZOS)
    picture.save(path, quality=90)
    return path
