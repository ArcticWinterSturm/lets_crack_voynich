"""
The angle of every glyph inside every item of the wheel of f57v, measured on the scan (RemoteFox 26 Oct 2026: "you
need exact records of the angles of those words ... put a thread through the centre of the wheel, or a ruler, and
copy what is on the other side, and half of the word"). Writes the table box.sources.wheel.glyphs() serves
(box.sources.paths.GLYPH_ANGLES, in the code bundle so that the pool has it), and pictures of every measured item to check the cuts by eye.

Question  Where, in degrees, does every glyph of an item start and end?
Items     Rings 1 to 4 as box.sources.wheel.rings() reads them (his reading: saly one item ...); their start and end
          are the ink of the item as the table of the rings has it (box.sources.wheel.rings) and stay as they are. The inscriptions of the
          centre (box.sources.wheel.centre(), seeded by the arcs and rays of f57v_drawing) and dairal outside ring 1
          (seeded at 317 degrees, f57v_drawing.OUTSIDE) have no measured ends: their ends are measured here too.
Method    The band of the ring is straightened into a strip, a column every STEP degrees (about one point of the
          scan on ring 1). The profile is the ink of each column within the band of the small letters (CORE: the
          radii where the ink of the ring is densest, so the loops of gallows and the tails of y do not join their
          neighbours); darkness under the local paper colour, the circle lines taken out row by row. An item of n
          glyphs is cut n - 1 times by dynamic programming: each cut pays the ink of its column (over the mean ink
          of the item) plus the square of its distance from the cut the widths of the glyphs predict (PRIOR, a
          proposal in units of e: i narrow, gallows and p f wide, signs widest), replaced for every letter that
          stands in at least FITTED_FROM words by its width fitted to the lengths of the words of the rings
          (fitted_widths: n with its curl and r with its tail are twice an e); rare letters keep the prior. A cut in a column with almost no ink is a gap; it is
          moved to the middle of the gap. Inscriptions of the centre and dairal: the path of the writing is fitted
          to the ink (radius by angle for arcs, angle by radius for rays), the ends are where the ink of the path
          stops, the cuts as above; the glyphs of a ray are cut in radius and their angle is the ray at that radius
          plus and minus half the measured width of the ink across it.
Precision The half width of the valley of ink around each cut: a ruler inside it falls between the two glyphs (a gap)
          or on their join. On top of it the centre of the angles: SCAN_CENTRE against the centres of the eight
          circles fitted to the scan, printed here (a few points: up to 0.2 degrees on ring 1, 0.4 on ring 4, about
          1 on the centre).
Check     The pictures data/f57v_glyph_angles_ring{1..4}.png and _centre.png: every item of more than one glyph
          straightened, the cuts drawn, the glyphs written under; the run prints the widths of the glyphs and how
          far the ends of the items found in the ink lie from the ends of the table.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/f57v_glyph_angles.py > f57v_glyph_angles_run.txt
"""

from __future__ import annotations

import math
import statistics
import numpy as np
import f57v_drawing
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from box import sources
from dataclasses import dataclass
from box.sources import paths
from box.sources.wheel import RINGS
from box.sources.wheel import pieces
from box.sources.wheel import INK_BANDS
from box.sources.wheel import CENTRE_RING
from box.sources.wheel import SCAN_CENTRE
from box.sources.wheel import OUTSIDE_RING
from box.sources.wheel import RING_LABELS

STEP = 0.05
PAD = 1.5
CORE = {1: (1100, 1142), 2: (896, 946), 3: (702, 746), 4: (536, 580)}
CIRCLES = (514, 600, 678, 784, 870, 970, 1072, 1182)
NOISE = 18
GAP = 0.1
VALLEY = 0.15
PULL = 0.5
SPREAD = 0.5
WINDOW = 0.8
NARROWEST = 0.3
FIT_ROUNDS = 5
FITTED_FROM = 7
MIN_WIDTH = 0.3
PRIOR = {
    "e": 1.0,
    "c": 1.0,
    "h": 1.1,
    "i": 0.55,
    "n": 1.0,
    "r": 1.0,
    "s": 1.1,
    "a": 1.15,
    "o": 1.15,
    "l": 1.0,
    "d": 1.4,
    "y": 1.2,
    "q": 1.1,
    "m": 1.5,
    "g": 1.5,
    "k": 1.6,
    "t": 1.8,
    "p": 2.0,
    "f": 1.9,
    "x": 1.5,
    "v": 1.0,
    "sign": 2.0,
    " ": 1.2,
}
CENTRE_HALF = 30
PATH_SEARCH = 50
END_INK = 0.12
ARC_REACH = 1.5
RAY_REACH = 15
CENTRE_SEARCH = 4.0
RAY_ACROSS = 40
RAY_SEARCH = 40
OUTSIDE_SEED = (309.0, 317.0, 1192, 1300)
MIN_RUN = 4
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
PICTURE_WIDTH = 1400
PALETTE = 64
COLUMNS = ("ring", "place", "item", "layout", "index", "glyph", "start", "end", "inner", "outer", "quality", "precision")


def main() -> None:
    scan = np.asarray(Image.open(paths.F57V_SCAN).convert("L")).astype(float)
    rings = sources.wheel.rings()
    print(sources.banner([item for ring in rings.values() for item in ring]))
    print_centre_check(scan)

    fitted, counts, scales = fitted_widths(rings)
    print_widths(fitted, counts, scales)
    weights = PRIOR | {letter: width for letter, width in fitted.items() if counts[letter] >= FITTED_FROM}

    measured = {ring: [measure_ring_item(scan, item, weights) for item in rings[ring]] for ring in RINGS}
    measured[CENTRE_RING] = measure_centre(scan, weights)
    measured[OUTSIDE_RING] = [measure_along(scan, OUTSIDE_RING, 0, f57v_drawing.OUTSIDE[0], OUTSIDE_SEED[:2], None, weights)]

    print_ends_check(scan, rings)
    print_precision(measured)
    print_outside(measured[OUTSIDE_RING][0], rings)
    write_table(measured)
    for ring in (*RINGS, CENTRE_RING):
        name = RING_LABELS[ring] if ring != CENTRE_RING else "centre"
        found = measured[ring] + (measured[OUTSIDE_RING] if ring == CENTRE_RING else [])
        checked_picture(scan, found).quantize(PALETTE).save(paths.DATA / f"f57v_glyph_angles_ring{name}.png" if ring in RINGS else paths.DATA / "f57v_glyph_angles_centre.png", optimize=True)


@dataclass
class Measured:
    ring: int
    place: int
    text: str
    layout: str
    glyphs: list[tuple[str, float, float, float, float, str, float]]
    strip: np.ndarray | None = None
    first: float = 0.0
    radii: tuple[float, float] = (0.0, 0.0)
    step: float = STEP


def print_centre_check(scan: np.ndarray) -> None:
    print(f"\nCentre of the angles {SCAN_CENTRE} against the centres of the circles fitted to the scan:")
    print(f"{'circle':>8}{'points':>8}{'centre x':>10}{'centre y':>10}{'off':>6}{'deg at r':>10}")
    for radius in CIRCLES:
        x, y, count = fitted_circle(scan, radius)
        off = math.hypot(x - SCAN_CENTRE[0], y - SCAN_CENTRE[1])
        print(f"{radius:>8}{count:>8}{x:>10.1f}{y:>10.1f}{off:>6.1f}{math.degrees(off / radius):>10.2f}")


def fitted_circle(scan: np.ndarray, radius: int) -> tuple[float, float, int]:
    cx, cy = SCAN_CENTRE
    found = []
    for angle in np.radians(np.arange(0, 360, 2.0)):
        radii = np.arange(radius - 14, radius + 15)
        values = scan[np.rint(cy - radii * np.cos(angle)).astype(int), np.rint(cx + radii * np.sin(angle)).astype(int)]
        darkest = int(np.argmin(values))
        if values[darkest] < np.median(values) - 40 and 2 < darkest < len(radii) - 3:
            found.append((cx + radii[darkest] * np.sin(angle), cy - radii[darkest] * np.cos(angle)))

    x, y = np.array(found).T
    solution, *_ = np.linalg.lstsq(np.c_[2 * x, 2 * y, np.ones(len(x))], x**2 + y**2, rcond=None)
    return float(solution[0]), float(solution[1]), len(found)


def measure_ring_item(scan: np.ndarray, item: sources.wheel.Item, weights: dict[str, float]) -> Measured:
    """One item of rings 1 to 4: its ends from the table, its glyphs cut in the profile of its strip."""
    span = (item.end - item.start) % 360
    first = item.start - PAD
    angles = first + STEP * np.arange(round((span + 2 * PAD) / STEP))
    inner, outer = INK_BANDS[item.ring]
    strip = straightened(scan, angles, np.arange(outer, inner, -1.0))
    profile = ink_profile(strip, outer - np.array(CORE[item.ring])[::-1])
    lo, hi = round(PAD / STEP), round((PAD + span) / STEP)
    letters = pieces(item.text)
    cuts = cut_profile(profile, lo, hi, [weight_of(letter, weights) for letter in letters])
    glyphs = glyph_arcs(letters, cuts, lo, hi, first, (inner, outer))
    return Measured(item.ring, item.place, item.text, "ring", glyphs, strip, first, (inner, outer))


def straightened(scan: np.ndarray, angles: np.ndarray, radii: np.ndarray) -> np.ndarray:
    """The scan at the given angles (columns) and radii (rows, the first row the first radius)."""
    cx, cy = SCAN_CENTRE
    theta = np.radians(angles)[None, :]
    across = np.clip(np.rint(cx + radii[:, None] * np.sin(theta)).astype(int), 0, scan.shape[1] - 1)
    down = np.clip(np.rint(cy - radii[:, None] * np.cos(theta)).astype(int), 0, scan.shape[0] - 1)
    return scan[down, across]


def ink_profile(strip: np.ndarray, rows: tuple[float, float] | np.ndarray) -> np.ndarray:
    """The ink of every column within rows [rows[0], rows[1]) of the strip, the circle lines taken out row by row."""
    paper = np.percentile(strip, 80)
    dark = np.clip(paper - strip - NOISE, 0, None)
    dark = np.clip(dark - np.median(dark, axis=1, keepdims=True), 0, None)
    top, bottom = int(rows[0]), int(rows[1])
    profile = dark[top:bottom].sum(axis=0)
    return np.convolve(profile, np.ones(3) / 3, mode="same")


def weight_of(letter: str, weights: dict[str, float]) -> float:
    return weights["sign"] if letter.startswith("@") else weights[letter]


def cut_profile(profile: np.ndarray, lo: int, hi: int, widths: list[float]) -> list[tuple[int, str, int]]:
    """
    The n - 1 cuts of a stretch [lo, hi) of the profile into glyphs of the given relative widths: each cut its
    column, gap or joined, and the half width of its valley in columns.
    """
    if len(widths) == 1:
        return []

    total = sum(widths)
    size = hi - lo
    mean_ink = max(float(profile[lo:hi].mean()), 1e-9)
    mean_width = size / len(widths)
    expected = [lo + size * sum(widths[: k + 1]) / total for k in range(len(widths) - 1)]
    narrowest = [NARROWEST * size * width / total for width in widths]
    candidates = [range(max(lo + 1, round(at - WINDOW * mean_width)), min(hi - 1, round(at + WINDOW * mean_width)) + 1) for at in expected]

    def cost(k: int, column: int) -> float:
        return profile[column] / mean_ink + PULL * ((column - expected[k]) / (SPREAD * mean_width)) ** 2

    best: list[dict[int, tuple[float, int | None]]] = [{column: (cost(0, column), None) for column in candidates[0] if column - lo >= narrowest[0]}]
    for k in range(1, len(expected)):
        layer = {}
        for column in candidates[k]:
            options = [(score, before) for before, (score, _) in best[-1].items() if column - before >= narrowest[k]]
            if options:
                score, before = min(options)
                layer[column] = (score + cost(k, column), before)
        best.append(layer)
    last = {column: value for column, value in best[-1].items() if hi - column >= narrowest[-1]}
    if not last:
        raise ValueError(f"no cut of {len(widths)} glyphs fits {size} columns")

    column = min(last, key=lambda at: last[at][0])
    chosen = []
    for layer in reversed(best):
        chosen.append(column)
        column = layer[column][1]
    out = []
    for at in reversed(chosen):
        column, quality, half = described_cut(profile, at, mean_ink, lo, hi)
        if out and column <= out[-1][0]:
            column = max(at, out[-1][0] + 1)
        out.append((column, quality, half))
    return out


def described_cut(profile: np.ndarray, column: int, mean_ink: float, lo: int, hi: int) -> tuple[int, str, int]:
    """A cut moved to the middle of its gap if it lies in one, with the half width of its valley."""
    if profile[column] <= GAP * mean_ink:
        left, right = valley(profile, column, GAP * mean_ink, lo, hi)
        return (left + right) // 2, "gap", max(1, (right - left) // 2)

    left, right = valley(profile, column, profile[column] + VALLEY * mean_ink, lo, hi)
    return column, "joined", max(1, (right - left) // 2)


def valley(profile: np.ndarray, column: int, ceiling: float, lo: int, hi: int) -> tuple[int, int]:
    left = right = column
    while left - 1 > lo and profile[left - 1] <= ceiling:
        left -= 1
    while right + 1 < hi and profile[right + 1] <= ceiling:
        right += 1
    return left, right


def glyph_arcs(letters: tuple[str, ...], cuts: list[tuple[int, str, int]], lo: int, hi: int, first: float, radii: tuple[float, float], step: float = STEP) -> list[tuple[str, float, float, float, float, str, float]]:
    """The glyphs of an item along an arc: letter, start, end, inner, outer, quality of the cut after it, precision."""
    edges = [lo] + [column for column, _, _ in cuts] + [hi]
    qualities = [quality for _, quality, _ in cuts] + ["edge"]
    precisions = [half * step for _, _, half in cuts] + [step]
    return [(letter, (first + edges[k] * step) % 360, (first + edges[k + 1] * step) % 360, radii[0], radii[1], qualities[k], precisions[k]) for k, letter in enumerate(letters)]


def fitted_widths(rings: dict[int, list[sources.wheel.Item]]) -> tuple[dict[str, float], dict[str, int], dict[int, float]]:
    """
    The widths of the letters, in units of e, fitted to the lengths of the words of rings 1 to 4 (arc at the middle
    of the band, points of the scan): length = scale of the ring times the sum of the widths of its glyphs, least
    squares, the scales and the widths fitted in turn. Marks stay out: a lone mark has no spacing in its length.
    Returns the widths, in how many items each letter stands, and the scale of every ring (points per e).
    """
    rows = []
    for ring in RINGS:
        radius = sum(INK_BANDS[ring]) / 2
        for item in rings[ring]:
            if item.kind == "word":
                letters = ["sign" if letter.startswith("@") else letter for letter in pieces(item.text)]
                rows.append((ring, letters, math.radians((item.end - item.start) % 360) * radius))

    names = sorted({letter for _, letters, _ in rows for letter in letters})
    widths = {letter: PRIOR[letter] for letter in names}
    scales = dict.fromkeys(sorted({ring for ring, _, _ in rows}), 1.0)
    for _ in range(FIT_ROUNDS):
        for ring in scales:
            scales[ring] = statistics.median(length / sum(widths[letter] for letter in letters) for at, letters, length in rows if at == ring)
        matrix = np.array([[letters.count(letter) * scales[ring] for letter in names] for ring, letters, _ in rows])
        lengths = np.array([length for _, _, length in rows])
        solution, *_ = np.linalg.lstsq(matrix, lengths, rcond=None)
        widths = {letter: max(float(value), MIN_WIDTH * float(solution[names.index("e")])) for letter, value in zip(names, solution)}
        widths = {letter: value / widths["e"] for letter, value in widths.items()}

    counts = {letter: sum(letter in letters for _, letters, _ in rows) for letter in names}
    return widths, counts, scales


def print_widths(widths: dict[str, float], counts: dict[str, int], scales: dict[int, float]) -> None:
    print("\nWidths of the glyphs in units of e: the prior guess, and fitted to the lengths of the words of rings 1 to 4:")
    print(f"{'glyph':<7}{'prior':>7}{'fitted':>8}{'items':>7}")
    for letter in PRIOR:
        print(f"{letter!r:<7}{PRIOR[letter]:>7.2f}{widths.get(letter, float('nan')):>8.2f}{counts.get(letter, 0):>7}")
    print("points of the scan per e, by ring: " + ", ".join(f"{ring}: {scale:.1f}" for ring, scale in scales.items()))
    print(f"the cuts use the fitted width of a letter that stands in at least {FITTED_FROM} words, the prior of the rest (the fit is ill-conditioned for rare letters: m 0.82, f 0.82 from two to four words)")


def measure_centre(scan: np.ndarray, weights: dict[str, float]) -> list[Measured]:
    """The inscriptions of the centre: the arcs of f57v_drawing.ALONG and the rays of RAYS, split into words."""
    out = []
    words = sources.wheel.centre()
    place = 0
    for text, start, end, _radius in f57v_drawing.ALONG:
        out.append(measure_along(scan, CENTRE_RING, place, words[place].text, (start, end), _radius, weights))
        place += 1
    for text, angle, inner, outer in f57v_drawing.RAYS:
        read = [word.text for word in words[place:]][: len(text.split())]
        out.extend(measure_ray(scan, place, read, angle, (inner, outer), weights))
        place += len(read)
    return out


def measure_along(scan: np.ndarray, ring: int, place: int, text: str, seed: tuple[float, float], radius: float | None, weights: dict[str, float]) -> Measured:
    """
    An inscription along an arc: the path of its ink fitted as radius by angle near the seed, its ends where the
    ink along the path stops, its glyphs cut as on a ring.
    """
    start, end = seed
    if end < start:
        end += 360
    if radius is None:
        low, high = OUTSIDE_SEED[2:]
    else:
        low, high = radius - PATH_SEARCH, radius + PATH_SEARCH
    step = math.degrees(1 / ((low + high) / 2))
    angles = np.arange(start - CENTRE_SEARCH, end + CENTRE_SEARCH, step)
    window = straightened(scan, angles, np.arange(low, high, 1.0))
    dark = np.clip(np.percentile(window, 80) - window - NOISE, 0, None)
    dark = np.clip(dark - np.median(dark, axis=1, keepdims=True), 0, None)
    weight = dark.sum(axis=0)
    rows = np.arange(low, high, 1.0)
    centroid = (dark * rows[:, None]).sum(axis=0) / np.maximum(weight, 1e-9)
    strong = weight > np.percentile(weight, 60)
    path = np.poly1d(np.polyfit(angles[strong], centroid[strong], 2, w=np.sqrt(weight[strong])))

    strip = path_strip(scan, angles, path)
    profile = ink_profile(strip, (CENTRE_HALF - CENTRE_HALF // 2, CENTRE_HALF + CENTRE_HALF // 2 + 1))
    lo, hi = ink_ends(profile, round(CENTRE_SEARCH / step), len(angles) - round(CENTRE_SEARCH / step), round(ARC_REACH / step))
    letters = pieces(text)
    cuts = cut_profile(profile, lo, hi, [weight_of(letter, weights) for letter in letters])
    middle = float(path(angles[(lo + hi) // 2]))
    edges = [lo] + [column for column, _, _ in cuts] + [hi]
    glyphs = glyph_arcs(letters, cuts, lo, hi, float(angles[0]), (middle - CENTRE_HALF, middle + CENTRE_HALF), step)
    glyphs = [
        (letter, a, b, float(path(angles[(edges[k] + edges[k + 1]) // 2])) - CENTRE_HALF, float(path(angles[(edges[k] + edges[k + 1]) // 2])) + CENTRE_HALF, quality, precision) for k, (letter, a, b, _, _, quality, precision) in enumerate(glyphs)
    ]
    return Measured(ring, place, text, "along", glyphs, strip, float(angles[0]), (middle - CENTRE_HALF, middle + CENTRE_HALF), step)


def path_strip(scan: np.ndarray, angles: np.ndarray, path: np.poly1d) -> np.ndarray:
    """The scan along a path of radius by angle, 2 CENTRE_HALF + 1 rows, the outer row first."""
    cx, cy = SCAN_CENTRE
    offsets = np.arange(CENTRE_HALF, -CENTRE_HALF - 1, -1.0)[:, None]
    radii = path(angles)[None, :] + offsets
    theta = np.radians(angles)[None, :]
    across = np.clip(np.rint(cx + radii * np.sin(theta)).astype(int), 0, scan.shape[1] - 1)
    down = np.clip(np.rint(cy - radii * np.cos(theta)).astype(int), 0, scan.shape[0] - 1)
    return scan[down, across]


def ink_ends(profile: np.ndarray, lo: int, hi: int, reach: int) -> tuple[int, int]:
    """
    The ends of the ink of an inscription: from the seed [lo, hi) outwards and inwards, the first and last run of
    at least MIN_RUN columns with ink, a gap wider than the widest gap inside the seed ending the search, never
    more than `reach` columns beyond the seed (the drawings of the centre lie close).
    """
    threshold = END_INK * float(np.percentile(profile[lo:hi], 95))
    inked = profile > threshold
    runs = [column for column in range(len(profile)) if inked[column : column + MIN_RUN].all()]
    inside = [column for column in runs if lo <= column < hi]
    if not inside:
        raise ValueError("no ink inside the seed of an inscription")

    widest = max([b - a for a, b in zip(inside, inside[1:])] + [MIN_RUN])
    first = inside[0]
    for column in reversed([column for column in runs if lo - reach <= column < first]):
        if first - column > widest + MIN_RUN:
            break
        first = column
    last = inside[-1]
    for column in [column for column in runs if last < column <= hi + reach]:
        if column - last > widest + MIN_RUN:
            break
        last = column
    return first, min(last + MIN_RUN, len(profile) - 1)


def measure_ray(scan: np.ndarray, place: int, words: list[str], angle: float, seed: tuple[float, float], weights: dict[str, float]) -> list[Measured]:
    """
    The words of one ray, from the centre out: the line of the ink fitted as angle by radius, its ends where the
    ink along the line stops, the glyphs cut in radius; one Measured per word.
    """
    cx, cy = SCAN_CENTRE
    radii = np.arange(seed[0] - RAY_SEARCH, seed[1] + RAY_SEARCH, 1.0)
    across = np.arange(-RAY_ACROSS, RAY_ACROSS + 1, 1.0)
    window = ray_window(scan, radii, across, lambda r: np.full_like(r, angle))
    dark = np.clip(np.percentile(window, 80) - window - NOISE, 0, None)
    weight = dark.sum(axis=1)
    offset = (dark * across[None, :]).sum(axis=1) / np.maximum(weight, 1e-9)
    strong = weight > np.percentile(weight, 60)
    fitted = np.poly1d(np.polyfit(radii[strong], angle + np.degrees(offset[strong] / radii[strong]), 1, w=np.sqrt(weight[strong])))

    window = ray_window(scan, radii, across, fitted)
    dark = np.clip(np.percentile(window, 80) - window - NOISE, 0, None)
    spread = dark.sum(axis=0)
    wide = across[spread > 0.25 * spread.max()]
    half = (wide.max() - wide.min()) / 2
    profile = ink_profile(window.T, (RAY_ACROSS - half, RAY_ACROSS + half + 1))
    lo, hi = ink_ends(profile, RAY_SEARCH, len(radii) - RAY_SEARCH, RAY_REACH)
    letters = [letter for word in words for letter in [*pieces(word), " "]][:-1]
    cuts = cut_profile(profile, lo, hi, [weight_of(letter, weights) for letter in letters])
    edges = [lo] + [column for column, _, _ in cuts] + [hi]
    qualities = [quality for _, quality, _ in cuts] + ["edge"]
    precisions = [half_width for _, _, half_width in cuts] + [1]

    out = []
    glyphs: list[tuple[str, float, float, float, float, str, float]] = []
    for k, letter in enumerate(letters):
        inner, outer = float(radii[0] + edges[k]), float(radii[0] + edges[k + 1])
        middle = (inner + outer) / 2
        if letter == " ":
            out.append(Measured(CENTRE_RING, place + len(out), words[len(out)], "ray", glyphs, window.T[::-1], float(radii[0]), (float(radii[0] + lo), float(radii[0] + hi))))
            glyphs = []
            continue
        sideways = math.degrees(half / middle)
        precision = math.degrees(precisions[k] / middle)
        glyphs.append((letter, float(fitted(middle)) - sideways, float(fitted(middle)) + sideways, inner, outer, qualities[k], precision))
    out.append(Measured(CENTRE_RING, place + len(out), words[len(out)], "ray", glyphs, window.T[::-1], float(radii[0]), (float(radii[0] + lo), float(radii[0] + hi))))
    return out


def ray_window(scan: np.ndarray, radii: np.ndarray, across: np.ndarray, angle_at) -> np.ndarray:
    """The scan along a ray: rows by radius, columns across the ray in points (clockwise positive)."""
    cx, cy = SCAN_CENTRE
    theta = np.radians(angle_at(radii))[:, None]
    x = cx + radii[:, None] * np.sin(theta) + across[None, :] * np.cos(theta)
    y = cy - radii[:, None] * np.cos(theta) + across[None, :] * np.sin(theta)
    return scan[np.clip(np.rint(y).astype(int), 0, scan.shape[0] - 1), np.clip(np.rint(x).astype(int), 0, scan.shape[1] - 1)]


def print_ends_check(scan: np.ndarray, rings: dict[int, list[sources.wheel.Item]]) -> None:
    """
    How far the ink of every item ends from the ends of the table: from each end of the table outwards while the
    column has ink, inwards while it has none (ink: over END_INK of the 95th percentile of the item's profile).
    """
    print("\nEnds of the items: the table against the ink in the profile of the small letters (degrees):")
    print(f"{'ring':<6}{'items':>6}{'median |start|':>16}{'median |end|':>14}{'90%':>7}{'max':>7}")
    for ring in RINGS:
        found = []
        for item in rings[ring]:
            span = (item.end - item.start) % 360
            first = item.start - PAD
            angles = first + STEP * np.arange(round((span + 2 * PAD) / STEP))
            inner, outer = INK_BANDS[ring]
            strip = straightened(scan, angles, np.arange(outer, inner, -1.0))
            profile = ink_profile(strip, outer - np.array(CORE[ring])[::-1])
            lo, hi = round(PAD / STEP), round((PAD + span) / STEP)
            inked = profile > END_INK * np.percentile(profile[lo:hi], 95)
            found.append((abs(ink_edge(inked, lo, -1) - lo) * STEP, abs(ink_edge(inked, hi - 1, 1) - (hi - 1)) * STEP))
        starts, ends = [a for a, _ in found], [b for _, b in found]
        both = sorted(starts + ends)
        print(f"{ring:<6}{len(found):>6}{statistics.median(starts):>16.2f}{statistics.median(ends):>14.2f}{both[int(0.9 * (len(both) - 1))]:>7.2f}{both[-1]:>7.2f}")


def ink_edge(inked: np.ndarray, column: int, outwards: int) -> int:
    """The last inked column going outwards from an inked column, or the first inked one going inwards from a blank."""
    if inked[column]:
        while 0 <= column + outwards < len(inked) and inked[column + outwards]:
            column += outwards
        return column
    while 0 <= column - outwards < len(inked) and not inked[column]:
        column -= outwards
    return column


def print_precision(measured: dict[int, list[Measured]]) -> None:
    print("\nCuts inside items (precision = half width of the valley of ink, degrees):")
    print(f"{'ring':<9}{'items':>6}{'cuts':>6}{'gap':>6}{'joined':>8}{'median ±':>10}{'90% ±':>8}{'max ±':>8}")
    for ring, found in measured.items():
        cuts = [glyph for item in found for glyph in item.glyphs[:-1]]
        if not cuts:
            print(f"{RING_LABELS[ring]:<9}{len(found):>6}{0:>6}")
            continue
        precisions = sorted(glyph[6] for glyph in cuts)
        print(
            f"{RING_LABELS[ring]:<9}{len(found):>6}{len(cuts):>6}{sum(glyph[5] == 'gap' for glyph in cuts):>6}{sum(glyph[5] == 'joined' for glyph in cuts):>8}{statistics.median(precisions):>10.2f}{precisions[int(0.9 * (len(precisions) - 1))]:>8.2f}{precisions[-1]:>8.2f}"
        )


def print_outside(dairal: Measured, rings: dict[int, list[sources.wheel.Item]]) -> None:
    ring_1 = rings[1]
    print(f"\ndairal (outside ring 1): {dairal.glyphs[0][1]:.2f} to {dairal.glyphs[-1][2]:.2f} degrees, radius {dairal.radii[0]:.0f} to {dairal.radii[1]:.0f}")
    for letter, start, end, _, _, quality, precision in dairal.glyphs:
        print(f"  {letter}  {start:7.2f} {end:7.2f}  cut after: {quality} ±{precision:.2f}")
    print("  under it on ring 1: " + ", ".join(f"{item.text} {item.start:.2f}-{item.end:.2f}" for item in ring_1 if (item.start - 300) % 360 < 30))


def write_table(measured: dict[int, list[Measured]]) -> None:
    lines = [
        "# The angle of every glyph of every item of the wheel of f57v, measured on data/scans/f57v.jpg about the centre box.sources.wheel.SCAN_CENTRE",
        "# by scripts/f57v_glyph_angles.py (method and precision in its docstring). Degrees clockwise from the top; inner and outer: radii in points of the scan.",
        "# ring 1-4 the rings as box.sources.wheel.rings() reads them, centre the inscriptions of the centre, outside dairal outside ring 1.",
        "# layout ring/along: glyphs follow one another clockwise; ray: from the centre out, glyphs follow one another in radius.",
        "# quality: how the cut after the glyph was found (gap, joined, edge = end of the item); precision: ± degrees of that cut. Read it through box.sources.wheel.glyphs().",
        "\t".join(COLUMNS),
    ]
    for ring in (OUTSIDE_RING, *RINGS, CENTRE_RING):
        for item in measured[ring]:
            for index, (letter, start, end, inner, outer, quality, precision) in enumerate(item.glyphs):
                lines.append("\t".join((RING_LABELS[ring], str(item.place), item.text, item.layout, str(index), letter, f"{start % 360:.2f}", f"{end % 360:.2f}", f"{inner:.0f}", f"{outer:.0f}", quality, f"{precision:.2f}")))
    paths.GLYPH_ANGLES.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nwrote {paths.relative(paths.GLYPH_ANGLES)}: {len(lines) - 6} glyphs in {sum(len(found) for found in measured.values())} items")


def checked_picture(scan: np.ndarray, found: list[Measured]) -> Image.Image:
    """Every item of more than one glyph straightened, the cuts in red (gap) or orange (joined), the glyphs under it."""
    font = ImageFont.truetype(FONT, 16)
    rows = []
    for item in found:
        if len(item.glyphs) < 2 or item.strip is None:
            continue
        strip = Image.fromarray(np.clip(item.strip, 0, 255).astype(np.uint8)).convert("RGB")
        scale = 2 if item.layout == "ring" else 1
        strip = strip.resize((strip.width * scale, strip.height * scale))
        row = Image.new("RGB", (min(strip.width, PICTURE_WIDTH), strip.height + 40), "white")
        row.paste(strip, (0, 0))
        pen = ImageDraw.Draw(row)
        for letter, start, end, inner, outer, quality, _ in item.glyphs:
            if item.layout == "ray":
                left = (inner - item.first) * scale
                right = (outer - item.first) * scale
            else:
                left = (start - item.first) % 360 / item.step * scale
                right = (end - item.first) % 360 / item.step * scale
            pen.line((right, 0, right, strip.height), fill="#e00000" if quality == "gap" else "#ff9900" if quality == "joined" else "#0050ff", width=2)
            pen.text(((left + right) / 2, strip.height + 20), letter if not letter.startswith("@") else letter[1:-1], fill="#0a2f9c", font=font, anchor="mm")
        pen.text((4, 2), f"{RING_LABELS[item.ring]} {item.place} {item.text}", fill="#0050ff", font=font)
        rows.append(row)

    width = max(row.width for row in rows)
    sheet = Image.new("RGB", (width, sum(row.height + 8 for row in rows)), "white")
    top = 0
    for row in rows:
        sheet.paste(row, (0, top))
        top += row.height + 8
    return sheet


if __name__ == "__main__":
    main()
