from __future__ import annotations

import cv2
import sys
import numpy as np
from pathlib import Path
from dataclasses import dataclass
from glyphs.eva_text import read_page_lines
from scipy.ndimage import gaussian_filter1d

INK_THRESHOLD = 0.70
MIN_COMPONENT_AREA = 14
MAX_COMPONENT_WIDTH = 320
MAX_ASPECT = 6.0
EDGE_MARGIN = 0.05
LINE_HALF_HEIGHT = 40
MAX_LINE_DISTANCE = 32
RECENTRE_ROUNDS = 8
LOCAL_BIN = 220
LOCAL_LIMIT = 22
RECENTRE_MIN_AREA = 120
RECENTRE_MIN_COMPONENTS = 5
MAX_COMPONENT_HEIGHT = 200
WINDOW = 300
STRIDE = 100
PROFILE_SIGMA = 4
REFINE_RANGE = 16
MIN_WINDOWS_PER_LINE = 3
SCAN_DIR = Path("scans")
DEBUG_DIR = Path("/tmp/claude-1000/-home-bystrousak-Syncthing-c0d3z-ai-voynich/955b4dac-642b-49c8-8ded-7a92d357bcb7/scratchpad/glyphs")


@dataclass
class LineCurve:
    coefficients: np.ndarray
    x_min: int
    x_max: int
    local_x: np.ndarray | None = None
    local_offset: np.ndarray | None = None

    def y_at(self, x: np.ndarray | float) -> np.ndarray | float:
        base = np.polyval(self.coefficients, x)
        if self.local_x is None:
            return base

        return base + np.interp(x, self.local_x, self.local_offset)


@dataclass
class Component:
    label: int
    x: int
    y: int
    width: int
    height: int
    area: int
    line: int
    x_centre: float
    y_median: float


@dataclass
class PageSegmentation:
    folio: str
    ink: np.ndarray
    labels: np.ndarray
    block: tuple[int, int, int, int]
    curves: list[LineCurve]
    components: list[Component]

    def line_strip(self, line: int) -> np.ndarray:
        """
        Straightened binary ink strip of the components assigned to one line.
        """
        owner = np.full(self.labels.max() + 1, -1, dtype=np.int32)
        for comp in self.components:
            owner[comp.label] = comp.line

        mask = (owner[self.labels] == line).astype(np.uint8)
        return straighten_line(mask, self.curves[line], interpolation=cv2.INTER_NEAREST)


def main() -> None:
    for folio in sys.argv[1:]:
        line_count = len(read_page_lines(Path("ZL3b-n.txt"), folio))
        segmentation = segment_page(folio, line_count)
        print(folio, "block", segmentation.block, "lines", len(segmentation.curves))
        draw_overview(segmentation)


def segment_page(folio: str, line_count: int) -> PageSegmentation:
    image = cv2.imread(str(SCAN_DIR / f"{folio}.jpg"))
    ink = binarize(image)
    ink = drop_junk_components(ink)
    ink = clear_page_edges(ink)
    block = find_text_block(ink)
    x, y, w, h = block
    block_ink = np.zeros_like(ink)
    block_ink[y : y + h, x : x + w] = ink[y : y + h, x : x + w]
    count, labels, stats, _ = cv2.connectedComponentsWithStats(block_ink, connectivity=8)
    curves = trace_lines(block_ink, block, line_count)
    components = assign_components(labels, stats, curves)
    for _ in range(RECENTRE_ROUNDS):
        curves = recentre_curves(curves, components)
        components = assign_components(labels, stats, curves)

    return PageSegmentation(folio, block_ink, labels, block, curves, components)


def binarize(image: np.ndarray) -> np.ndarray:
    """
    Separate ink from vellum on the green channel.

    Brown ink is darkest in green. The vellum brightness varies, so the channel
    is divided by a local background estimate (grayscale closing plus blur).
    """
    green = image[:, :, 1].astype(np.float32)
    closed = cv2.morphologyEx(green, cv2.MORPH_CLOSE, np.ones((25, 25)))
    background = cv2.GaussianBlur(closed, (0, 0), 15)
    return ((green / background) < INK_THRESHOLD).astype(np.uint8)


def drop_junk_components(ink: np.ndarray) -> np.ndarray:
    count, labels, stats, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    width = stats[:, cv2.CC_STAT_WIDTH]
    height = stats[:, cv2.CC_STAT_HEIGHT]
    area = stats[:, cv2.CC_STAT_AREA]
    keep = (area >= MIN_COMPONENT_AREA) & (width < MAX_COMPONENT_WIDTH) & (height < MAX_COMPONENT_HEIGHT)
    keep &= width < MAX_ASPECT * np.maximum(height, 1)
    keep[0] = False
    return keep[labels].astype(np.uint8)


def clear_page_edges(ink: np.ndarray) -> np.ndarray:
    rows, columns = ink.shape
    margin_y, margin_x = int(rows * EDGE_MARGIN), int(columns * EDGE_MARGIN)
    cleared = ink.copy()
    cleared[:margin_y] = 0
    cleared[rows - margin_y :] = 0
    cleared[:, :margin_x] = 0
    cleared[:, columns - margin_x :] = 0
    return cleared


def find_text_block(ink: np.ndarray) -> tuple[int, int, int, int]:
    density = cv2.GaussianBlur(ink.astype(np.float32), (0, 0), 40)
    dense = (density > 0.35 * np.percentile(density, 97)).astype(np.uint8)
    dense = cv2.morphologyEx(dense, cv2.MORPH_OPEN, np.ones((60, 60)))
    count, _, stats, _ = cv2.connectedComponentsWithStats(dense)
    biggest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    x, y, w, h, _ = stats[biggest]
    return trim_block(ink, int(x), int(y), int(w), int(h))


def trim_block(ink: np.ndarray, x: int, y: int, w: int, h: int) -> tuple[int, int, int, int]:
    region = ink[y : y + h, x : x + w]
    columns = gaussian_filter1d(region.sum(0).astype(float), 20)
    rows = gaussian_filter1d(region.sum(1).astype(float), 20)
    kept_columns = np.flatnonzero(columns > 0.3 * np.percentile(columns, 90))
    kept_rows = np.flatnonzero(rows > 0.3 * np.percentile(rows, 90))
    return (
        x + int(kept_columns[0]),
        y + int(kept_rows[0]),
        int(kept_columns[-1] - kept_columns[0]),
        int(kept_rows[-1] - kept_rows[0]),
    )


def trace_lines(ink: np.ndarray, block: tuple[int, int, int, int], line_count: int) -> list[LineCurve]:
    """
    Fit line_count roughly equidistant text lines to the ink density.

    Each x window gets a comb (first line offset, pitch) that best matches its row
    profile; every comb tooth is then refined locally and the refined points of
    one tooth over all windows are fitted by a low-degree polynomial.
    """
    x0, y0, width, height = block
    starts = list(range(x0, x0 + width - WINDOW + 1, STRIDE))
    profiles = [smooth_profile(ink[:, start : start + WINDOW]) for start in starts]
    global_profile = smooth_profile(ink[:, x0 : x0 + width])
    pitch0, offset0 = fit_comb(global_profile, line_count, range(y0, y0 + int(height / line_count)), (40.0, 70.0))
    windows = []
    for profile in profiles:
        offsets = range(int(offset0 - pitch0 * 0.4), int(offset0 + pitch0 * 0.4))
        windows.append(fit_comb(profile, line_count, offsets, (pitch0 * 0.93, pitch0 * 1.07)))

    return refine_curves(profiles, windows, starts, line_count)


def smooth_profile(region: np.ndarray) -> np.ndarray:
    profile = gaussian_filter1d(region.sum(1).astype(float), PROFILE_SIGMA)
    positive = profile[profile > 0]
    return np.minimum(profile, 2.0 * np.median(positive)) if len(positive) else profile


def fit_comb(profile: np.ndarray, line_count: int, offsets: range, pitch_range: tuple[float, float]) -> tuple[float, float]:
    best, best_score = (pitch_range[0], float(offsets[0])), -1.0
    for pitch in np.arange(pitch_range[0], pitch_range[1], 0.25):
        for offset in offsets:
            teeth = (offset + pitch * np.arange(line_count)).astype(int)
            teeth = teeth[teeth < len(profile)]
            score = float(profile[teeth].sum())
            if score > best_score:
                best, best_score = (float(pitch), float(offset)), score

    return best


def refine_curves(profiles: list[np.ndarray], windows: list[tuple[float, float]], starts: list[int], line_count: int) -> list[LineCurve]:
    centres = np.array([start + WINDOW / 2 for start in starts])
    pitches = np.array([pitch for pitch, _ in windows])
    offsets = np.array([offset for _, offset in windows])
    curves = []
    for k in range(line_count):
        comb_y = offsets + pitches * k
        coefficients = robust_polyfit(centres, comb_y, 2)
        shifts, valid = measure_line_shifts(profiles, np.polyval(coefficients, centres))
        if valid.sum() < MIN_WINDOWS_PER_LINE:
            continue

        coefficients = np.polyadd(coefficients, [float(np.median(shifts[valid]))])
        curves.append(LineCurve(coefficients, int(centres[valid].min() - WINDOW / 2), int(centres[valid].max() + WINDOW / 2)))

    return curves


def robust_polyfit(xs: np.ndarray, ys: np.ndarray, degree: int, floor: float = 6.0) -> np.ndarray:
    keep = np.ones(len(xs), dtype=bool)
    for _ in range(3):
        coefficients = np.polyfit(xs[keep], ys[keep], degree)
        residuals = np.abs(np.polyval(coefficients, xs) - ys)
        keep = residuals < max(floor, 2.5 * float(np.median(residuals)))
    return coefficients


def measure_line_shifts(profiles: list[np.ndarray], base: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    shifts = np.zeros(len(profiles))
    valid = np.zeros(len(profiles), dtype=bool)
    for i, (profile, y) in enumerate(zip(profiles, base)):
        lo, hi = int(y - REFINE_RANGE), int(y + REFINE_RANGE) + 1
        if lo < 0 or hi >= len(profile):
            continue

        peak = lo + int(np.argmax(profile[lo:hi]))
        shifts[i] = peak - y
        valid[i] = profile[peak] >= 0.35 * np.median(profile[profile > 0])

    return shifts, valid


def recentre_curves(curves: list[LineCurve], components: list[Component]) -> list[LineCurve]:
    """
    Refit each curve to the medians of the components currently assigned to it.
    """
    refitted = []
    for index, curve in enumerate(curves):
        owned = [comp for comp in components if comp.line == index and comp.area >= RECENTRE_MIN_AREA]
        if len(owned) < RECENTRE_MIN_COMPONENTS:
            refitted.append(curve)
            continue

        xs = np.array([comp.x_centre for comp in owned])
        ys = np.array([comp.y_median for comp in owned])
        degree = 2 if len(owned) >= 16 else 1
        coefficients = robust_polyfit(xs, ys, degree, 10.0)
        refitted.append(add_local_offsets(LineCurve(coefficients, curve.x_min, curve.x_max), xs, ys))

    return refitted


def add_local_offsets(curve: LineCurve, xs: np.ndarray, ys: np.ndarray) -> LineCurve:
    """
    Add a piecewise-linear correction: the median residual of the owned
    components in sliding x bins.
    """
    residuals = ys - np.polyval(curve.coefficients, xs)
    centres = np.arange(curve.x_min, curve.x_max + LOCAL_BIN, LOCAL_BIN / 2)
    offsets = np.zeros(len(centres))
    for i, centre in enumerate(centres):
        near = np.abs(xs - centre) <= LOCAL_BIN
        offsets[i] = np.median(residuals[near]) if near.sum() >= 2 else np.nan

    valid = ~np.isnan(offsets)
    if valid.sum() == 0:
        return curve

    offsets = np.interp(centres, centres[valid], offsets[valid])
    return LineCurve(curve.coefficients, curve.x_min, curve.x_max, centres, np.clip(offsets, -LOCAL_LIMIT, LOCAL_LIMIT))


def assign_components(labels: np.ndarray, stats: np.ndarray, curves: list[LineCurve]) -> list[Component]:
    components = []
    for label in range(1, len(stats)):
        x, y, w, h, area = stats[label]
        if area < MIN_COMPONENT_AREA:
            continue

        ys, xs = np.nonzero(labels[y : y + h, x : x + w] == label)
        centre_x = x + float(np.mean(xs))
        centre_y = y + float(np.median(ys))
        distances = [abs(curve.y_at(np.clip(centre_x, curve.x_min, curve.x_max)) - centre_y) for curve in curves]
        nearest = int(np.argmin(distances))
        if distances[nearest] > MAX_LINE_DISTANCE:
            continue

        components.append(Component(label, int(x), int(y), int(w), int(h), int(area), nearest, centre_x, centre_y))

    return components


def straighten_line(image: np.ndarray, curve: LineCurve, interpolation: int = cv2.INTER_LINEAR) -> np.ndarray:
    half_height = LINE_HALF_HEIGHT
    xs = np.arange(curve.x_min, curve.x_max)
    centre = curve.y_at(xs.astype(float))
    ys = centre[None, :] + np.arange(-half_height, half_height)[:, None]
    map_x = np.broadcast_to(xs[None, :].astype(np.float32), ys.shape)
    return cv2.remap(image, map_x, ys.astype(np.float32), interpolation)


def draw_overview(segmentation: PageSegmentation) -> None:
    ink = segmentation.ink
    canvas = cv2.cvtColor((255 - ink * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
    rng = np.random.RandomState(3)
    palette = rng.randint(0, 220, (len(segmentation.curves) + 1, 3))
    for comp in segmentation.components:
        colour = tuple(int(v) for v in palette[comp.line])
        cv2.rectangle(canvas, (comp.x, comp.y), (comp.x + comp.width, comp.y + comp.height), colour, 2)

    for curve in segmentation.curves:
        xs = np.arange(curve.x_min, curve.x_max, 20)
        points = np.stack([xs, curve.y_at(xs)], 1).astype(np.int32)
        cv2.polylines(canvas, [points], False, (0, 0, 255), 3)

    x, y, w, h = segmentation.block
    cv2.imwrite(str(DEBUG_DIR / f"overview_{segmentation.folio}.png"), canvas[y : y + h, x : x + w])


if __name__ == "__main__":
    main()
