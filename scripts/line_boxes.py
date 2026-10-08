"""
Where on the scan does every line of the transliteration stand? (RemoteFox, 5 Oct 2026)

For the gallery page of a scan: the reader points at a line of the manuscript and sees its transliteration.
The positions of the lines are found on the scan WITHOUT the transliteration (no line count goes in), and only
then compared with it, so that the comparison is a check and not a fit.

detection  The scan is brought to WORK_WIDTH pixels; all sizes below are in line heights (the pitch, found
           as the shift at which the rows of ink repeat). Ink is what is darker than the vellum around it.
           Dropped: everything outside the leaf, pieces too big or too thin to be a glyph, what the outline
           of a drawing encloses, painted places, and the labels whose boxes data/labels/<page>.json knows.
           The page is cut into upright stripes STRIPE wide; in every stripe the rows with most ink are the
           lines. Peaks of neighbouring stripes at the same height are chained into pieces of lines and cut
           where no ink stands for WIDE_GAP. Then, one rule for all scans:
           - a glyph or a word in the left margin, CUT_GAP apart from the text, is taken off its line;
           - a piece narrower than SHORTEST is not a line; nor is a row made of the tops of tall glyphs, a
             piece with less than THIN of the ink of the long lines, a piece closer than SAME_LINE to a
             stronger one or squeezed between two lines NO_ROOM apart, a short piece that begins left of
             where the long lines begin or right of where they end;
           - pieces at the same height on both sides of a drawing are one line (the transliteration writes
             such a line as one locus with <->);
           - a line shorter than LONG counts only as the end of a paragraph, under a long line and beginning
             where it begins; other short things are folio numbers, labels, stars, flourishes, quire marks.
             A page with a short title or a short centred line therefore fails the count and gets no lines.
pairing    The lines from top to bottom against the loci of paragraph text (P) of the page in their order.
check 1    The number of lines found equals the number of the loci.
check 2    The length of every line on the scan agrees with the number of glyphs of its locus: with one width
           of a glyph for the page (the median), no line may differ by more than OFF of the longest line,
           and the inked lengths and the glyph counts must correlate (r at least RELATED). This is
           independent of the count: the lengths of the loci never enter the detection, and a pairing that
           is one line off shows wherever a short line (the end of a paragraph) stands among long ones.
check 3    Between two neighbouring lines of one paragraph there is no room for another line (more than GAP).
           A line that was not found leaves such a room, and the transliteration says where a new paragraph
           opens, so a room is allowed only there.

Left out without trying: scans with several pages (foldouts), pages with circular or radial text, pages whose
text stands in several columns (loci P1), pages without paragraph text. A page a reader has taken in hand (it
has a file in line_boxes_by_hand, see below) is tried whatever it is, except one without paragraph text. Where
a check fails the page gets its status and the reason and NO line; nothing is tuned page by page.

by hand    Where the finder fails, a reader may correct it on the picture: line_boxes_by_hand/<page>.json
           names the found lines that are no lines of the text ("drop": their numbers on the picture, from
           the top), found lines that are two halves of one line ("join": pairs of numbers), a piece of a
           found line that is no writing ("trim": the number of the line and of the piece, from the left),
           a piece a found line lacks ("extend": the number of the line, then the ends of the piece) and
           lines the finder missed ("add": the left and the right end of the middle of the line, x0, y0, x1,
           y1 in pixels of the scan; a line in several pieces, as beside a drawing or where it steps up,
           is a list of such ends). The numbers are those of the finder alone, before any correction. The
           lines are then put in the order of reading: of two that share columns the higher goes first,
           two on one row with a gap between them go from the left. The checks run as on every page, so a
           correction that pairs the lines wrongly still fails; a page that passes this way carries
           "by_hand" in its file, and the site says so. A piece drawn by hand has no ink measured: its
           inked length is its reach times the share the found lines have inked.
           "region" (x0, y0, x1, y1 in pixels of the scan) says where on a scan with several pages the page
           lies: the finder then works on that part alone, brought to WORK_WIDTH as a whole scan is, so
           the region is to be the whole leaf and not its text alone. It is no correction of lines: a
           page with a region and nothing else is the finder's own. Two pages that share one leaf (the
           text left and right of a plant written as two pages) need no region: each drops and trims
           what belongs to the other.
           Two checks measure differently on a page corrected by hand, because there their yardstick is
           known to break. Check 3 takes for the height of a line the larger of the pitch and the median
           distance of the corrected lines: where drawings fill the page the pitch comes out near half
           the distance of the lines (f15v 22.5 against 50; on the 68 pages that passed by themselves the
           two agree within 0.97 to 1.16), and every ordinary gap then looks like a missing line. The
           boxes of such a page are as high as that same height and not as the pitch. And the
           correlation of check 2 is not asked for where the loci differ by less than OFF of the longest:
           no line is then shorter than the tolerance of one line, and the correlation is noise.

--control plants the error the checks are for into the pages that passed: one line is taken away and another
is counted twice, so that the count still fits and the lines between the two are paired one off. It prints
how many of the planted errors the checks 2 and 3 catch, by the number of lines paired wrongly. What they
cannot catch: neighbouring lines of the same length and regular spacing that change places.

Writes line_boxes/<scan>.json: {"scan", "width", "height", "pages": [{"page", "status": "ok" | "failed" |
"left out", "reason", "found", "loci", "pitch", "lines": [{"locus": "f76r.5", "polygons": [[[x, y], ...]]}]}]},
polygons in pixels of the scan; "lines" only when the status is ok. A scan that already has its file is
skipped unless --again is given, so an interrupted run goes on where it stopped.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_boxes.py > line_boxes_run.txt
               ... line_boxes.py --pictures DIR f76r f2r     (draws the found lines for the eye, writes no data;
                                                              with a correction by hand a second picture
                                                              <scan>_by_hand.jpg with the lines as corrected;
                                                              scans or pages by name, the pictures of a
                                                              scan with several pages are named by the page)
               ... line_boxes.py --control > line_boxes_control_run.txt
"""

from __future__ import annotations

import cv2
import json
import random
import argparse
import numpy as np
from pathlib import Path
from corpus import tokens
from build_site import Site
from label_pages import read
from dataclasses import field
from functools import cmp_to_key
from dataclasses import dataclass
from scipy.signal import find_peaks
from build_site import SCAN_DIRECTORY
from scipy.ndimage import gaussian_filter1d
from concurrent.futures import ProcessPoolExecutor

OUTPUT = Path("line_boxes")
LABELS = Path("labels")
BY_HAND = Path("line_boxes_by_hand")
LINE_CORRECTIONS = {"drop", "join", "trim", "extend", "add"}
CORRECTIONS = LINE_CORRECTIONS | {"region", "note"}
TRANSLITERATION = Path("ZL3b-n.txt")
WORKERS = 3
WORK_WIDTH = 1500
INK = 0.72
PAGE_BRIGHTNESS = 70
PITCH_GUESS = 30
PAINT_GREEN = 2
PAINT_RED = 70
PITCH_RANGE = (18, 60)
GLYPH_WIDEST = 4.0
GLYPH_TALLEST = 1.5
STROKE = 6
STRIPE = 3.0
PEAK_APART = 0.6
PEAK_FLOOR = 0.12
SAME_HEIGHT = 0.4
JOINED_HEIGHT = 0.45
HALF_BAND = 0.5
INK_BAND = 0.38
SHORTEST = 1.5
CUT_GAP = 0.6
WIDE_GAP = 2.0
ALONE = 2.2
INDENT = 3.0
UNDER = (0.6, 1.6)
HANGING = 0.65
THIN = 0.45
SAME_LINE = 0.65
NO_ROOM = 1.6
LONG = 6.0
SPARSE = 0.4
OFF = 0.3
RELATED = 0.6
GAP = 1.7
ENOUGH_GAPS = 4
ONE_ROW = 0.5
PLANTED = 20
PICTURE = 1500
RULER = 200


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("scans", nargs="*", help="names of scans or pages (f76r); all scans when none")
    parser.add_argument("--again", action="store_true", help="find the lines again on scans that have a file")
    parser.add_argument("--pictures", type=Path, help="draw the found lines into this folder and write no data")
    parser.add_argument("--control", action="store_true", help="plant shifted pairings and count the caught ones")
    arguments = parser.parse_args()

    pages = pages_by_scan()
    wanted = [name for name in sorted(pages) if not arguments.scans or name in arguments.scans or any(page.name in arguments.scans for page in pages[name])]
    if arguments.control:
        run_control(wanted, pages)
        return

    if arguments.pictures:
        arguments.pictures.mkdir(parents=True, exist_ok=True)
        for name in wanted:
            draw_found_lines(name, pages[name], arguments.pictures, arguments.scans)
        return

    OUTPUT.mkdir(exist_ok=True)
    waiting = [name for name in wanted if arguments.again or not (OUTPUT / f"{name}.json").exists()]
    print(f"{len(wanted)} scans with pages of the transliteration, {len(wanted) - len(waiting)} done before", flush=True)
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        for done, line in enumerate(pool.map(write_scan, waiting, [pages[name] for name in waiting]), 1):
            print(f"[{done}/{len(waiting)}] {line}", flush=True)

    report_yield(wanted)


def pages_by_scan() -> dict[str, list[TextPage]]:
    """
    The pages of the transliteration by the scan that shows them, as the site assigns them (Site.scan_of).
    The size of a locus is the number of its characters in the corpus table and one for every space.
    """
    sizes: dict[tuple[str, str], Locus] = {}
    for token in tokens():
        if token.kind != "P":
            continue

        locus = sizes.setdefault((token.page, token.locus), Locus(f"{token.page}.{token.locus}", bool(token.opens) or token.mark in "@*"))
        locus.glyphs += len(token.written) + 1

    site = Site()
    found: dict[str, list[TextPage]] = {}
    for page in read().values():
        scan = site.scan_of(page.name)
        if scan is None:
            continue

        kinds = {line.kind for line in page.lines}
        loci = [sizes[tuple(line.locus.split("."))] for line in page.lines if line.kind.startswith("P")]
        found.setdefault(Path(scan).stem, []).append(TextPage(page.name, page.hand, page.section, kinds, loci))
    return found


def write_scan(name: str, pages: list[TextPage]) -> str:
    image = cv2.imread(f"../{SCAN_DIRECTORY}/{name}.jpg")
    height, width = image.shape[:2]
    stored = []
    for page in pages:
        result = examine(image, page, pages)
        entry = {"page": page.name, "hand": page.hand, "status": result.status, "reason": result.reason, "found": len(result.lines), "loci": len(page.loci), "pitch": round(result.pitch / result.scale, 1) if result.scale else 0}
        if result.by_hand:
            entry["by_hand"] = True
        if result.status == "ok":
            entry["lines"] = [{"locus": locus.name, "polygons": [polygon_of(piece, result) for piece in line.pieces]} for locus, line in zip(page.loci, result.lines)]
        stored.append(entry)

    (OUTPUT / f"{name}.json").write_text(json.dumps({"scan": f"{name}.jpg", "width": width, "height": height, "pages": stored}, separators=(",", ":")) + "\n")
    return name + "  " + "; ".join(f"{entry['page']} {entry['status']} {entry['reason']}".strip() for entry in stored)


def examine(image: np.ndarray, page: TextPage, on_scan: list[TextPage]) -> Examined:
    """
    Find the lines of a page and check them against its loci; nothing is looked for on pages left out.
    """
    reason = reason_to_leave_out(page, on_scan)
    if reason:
        return Examined("left out", reason)

    told = told_by_hand(page.name)
    left, top, right, bottom = told.get("region", [0, 0, image.shape[1], image.shape[0]])
    found, pitch, scale = find_lines(image[top:bottom, left:right], boxes_inside(label_boxes(page.name), left, top, right, bottom))
    lines = corrected_by_hand(found, told, (left, top), pitch, scale)
    by_hand = lines is not found
    reason = failed_check(lines, page.loci, pitch, by_hand)
    return Examined("failed" if reason else "ok", reason, lines, pitch, scale, found, by_hand, [left, top, right, bottom], height_of_a_line(lines, pitch, by_hand) if lines else pitch)


def told_by_hand(page: str) -> dict:
    """
    What a reader told about a page (BY_HAND/<page>.json); nothing when nobody did.
    """
    file = BY_HAND / f"{page}.json"
    if not file.exists():
        return {}

    told = json.loads(file.read_text())
    if set(told) - CORRECTIONS:
        raise ValueError(f"{file}: unknown {sorted(set(told) - CORRECTIONS)}")

    return told


def boxes_inside(boxes: list[list[int]], left: int, top: int, right: int, bottom: int) -> list[list[int]]:
    """
    The boxes that reach into a region of the scan, cut to it and counted from its corner.
    """
    inside = [box for box in boxes if box[0] < right and box[2] >= left and box[1] < bottom and box[3] >= top]
    return [[max(x0 - left, 0), max(y0 - top, 0), x1 - left, y1 - top] for x0, y0, x1, y1 in inside]


def corrected_by_hand(found: list[ScanLine], told: dict, corner: tuple[int, int], pitch: float, scale: float) -> list[ScanLine]:
    """
    The lines of the finder as a reader corrected them on the picture, in the order of reading; the same
    list when nobody did. `corner` is where on the scan the picture the finder worked on begins.
    """
    if not set(told) & LINE_CORRECTIONS:
        return found

    inked_share = float(np.median([line.inked / (line.pieces[-1].right - line.pieces[0].left + 1) for line in found])) if found else 1.0
    kept = {number: ScanLine(list(line.pieces)) for number, line in enumerate(found, 1)}
    for number, piece in sorted(told.get("trim", []), reverse=True):
        del kept[number].pieces[piece - 1]
    for first, second in told.get("join", []):
        kept[first] = ScanLine(from_the_left(kept[first].pieces + kept.pop(second).pieces))
    for number, *ends in told.get("extend", []):
        kept[number] = ScanLine(from_the_left([*kept[number].pieces, drawn_piece(ends, corner, scale, inked_share)]))
    for number in told.get("drop", []):
        del kept[number]

    emptied = [number for number, line in kept.items() if not line.pieces]
    if emptied:
        raise ValueError(f"every piece of the lines {emptied} is trimmed; drop them")

    added = [ScanLine(from_the_left([drawn_piece(ends, corner, scale, inked_share) for ends in pieces_told(entry)])) for entry in told.get("add", [])]
    return sorted([*kept.values(), *added], key=cmp_to_key(lambda first, second: order_of(first, second, pitch)))


def pieces_told(entry: list) -> list[list[float]]:
    """
    The pieces of an added line: one when the entry is the four numbers of its ends, else one for each.
    """
    return [entry] if isinstance(entry[0], (int, float)) else entry


def from_the_left(pieces: list[Piece]) -> list[Piece]:
    return sorted(pieces, key=lambda piece: piece.left)


def drawn_piece(ends: list[float], corner: tuple[int, int], scale: float, inked_share: float) -> Piece:
    """
    A piece of a line a reader drew, from the two ends of its middle in pixels of the scan; of its reach
    `inked_share` counts as inked, in two runs that keep its ends.
    """
    x0, y0, x1, y1 = ((value - corner[k % 2]) * scale for k, value in enumerate(ends))
    half = round((x1 - x0 + 1) * inked_share / 2)
    return Piece([x0, x1], [y0, y1], [InkRun(round(x0), round(x0) + half - 1, 0), InkRun(round(x1) - half + 1, round(x1), 0)])


def order_of(first: ScanLine, second: ScanLine, pitch: float) -> float:
    """
    Negative when `first` is read before `second`. Where the two share columns, the one that stands higher
    in the middle of them goes first: a line that climbs across the page is then not put before a short
    line it starts under. Two lines that share no column and stand on one row (less than ONE_ROW line
    heights apart between their facing ends) go from the left; other such lines by their height there.
    """
    left = max(first.pieces[0].left, second.pieces[0].left)
    right = min(first.pieces[-1].right, second.pieces[-1].right)
    apart = first.height_at((left + right) / 2, 0.0) - second.height_at((left + right) / 2, 0.0)
    if left > right and abs(apart) < ONE_ROW * pitch:
        return first.pieces[0].left - second.pieces[0].left

    return apart


def reason_to_leave_out(page: TextPage, on_scan: list[TextPage]) -> str:
    if not page.loci:
        return "no paragraph text"
    if (BY_HAND / f"{page.name}.json").exists():
        return ""
    if len(on_scan) > 1:
        return "several pages on one scan"
    if any(kind[0] in "CR" for kind in page.kinds):
        return "circular or radial text"
    if "P1" in page.kinds:
        return "text in several columns"
    return ""


def label_boxes(page: str) -> list[list[int]]:
    """
    The boxes of the labels of a page that lie on its own scan, in pixels of the scan.
    """
    located = LABELS / f"{page}.json"
    if not located.exists():
        return []

    return [box for label in json.loads(located.read_text())["labels"] if "scan" not in label for box in label["boxes"]]


def find_lines(image: np.ndarray, labels: list[list[int]]) -> tuple[list[ScanLine], float, float]:
    """
    Returns:
        The lines of text from top to bottom, the distance of two lines and the scale of the working picture
        against the scan; lines and pitch are in pixels of the working picture.
    """
    scale = WORK_WIDTH / image.shape[1]
    small = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    ink = ink_of_glyphs(small, PITCH_GUESS)
    for x0, y0, x1, y1 in labels:
        ink[round(y0 * scale) : round(y1 * scale) + 1, round(x0 * scale) : round(x1 * scale) + 1] = 0

    pitch = pitch_of(ink)
    if pitch is None:
        return [], 0.0, scale

    ink = ink_of_glyphs(small, pitch) & (ink > 0)
    pieces = [part for chain in chain_peaks(ink, pitch) for part in cut_where_ink_stops(chain, ink, pitch)]
    pieces = [piece for piece in without_margin(pieces, pitch) if piece.inked >= SHORTEST * pitch]
    pieces = without_rows_of_tops(pieces, ink, pitch)
    pieces = inside_text_block(without_doubles(dense_as_text(pieces, pitch), pitch), pitch)
    slope = slope_of(pieces)
    centre = ink.shape[1] / 2
    lines = one_line_per_height(join_across_drawings(pieces, pitch, slope), pitch, centre, slope)
    return without_marks_around(lines, pitch, centre, slope), pitch, scale


def ink_of_glyphs(picture: np.ndarray, pitch: float) -> np.ndarray:
    """
    Ink on the page in pieces no bigger than a glyph. Brown ink is darkest in the green channel; the vellum
    is uneven, so the channel is divided by its own smoothed surroundings.
    """
    green = picture[:, :, 1].astype(np.float32)
    closed = cv2.morphologyEx(green, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    background = cv2.GaussianBlur(closed, (0, 0), 9)
    dark = ((green / np.maximum(background, 1)) < INK).astype(np.uint8)
    dark &= page_of(picture)

    _, labels, stats, _ = cv2.connectedComponentsWithStats(dark, connectivity=8)
    wide, tall = stats[:, cv2.CC_STAT_WIDTH], stats[:, cv2.CC_STAT_HEIGHT]
    kept = (stats[:, cv2.CC_STAT_AREA] >= 4) & (wide <= GLYPH_WIDEST * pitch) & (tall <= GLYPH_TALLEST * pitch)
    kept &= (wide <= STROKE * np.maximum(tall, 3)) & (tall <= STROKE * np.maximum(wide, 3))
    kept[0] = False
    glyphs = kept[labels].astype(np.uint8)
    return glyphs & ~inside_of_drawings(dark & ~glyphs) & ~paint_of(picture, pitch) & 1


def inside_of_drawings(big: np.ndarray) -> np.ndarray:
    """
    What the outlines of drawings enclose: hatching and dots there are not text.
    """
    outlines, _ = cv2.findContours(big, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    filled = np.zeros_like(big)
    cv2.drawContours(filled, outlines, -1, 1, cv2.FILLED)
    return filled


def paint_of(picture: np.ndarray, pitch: float) -> np.ndarray:
    """
    Painted places with a little room around them. Ink and vellum are both brown (red a little above green);
    green and blue paint has green above red, red paint has red far above green.
    """
    blue, green, red = (picture[:, :, k].astype(np.int16) for k in range(3))
    coloured = (((red - green) < PAINT_GREEN) | ((red - green) > PAINT_RED)).astype(np.uint8)
    size = max(3, round(0.25 * pitch))
    coloured = cv2.morphologyEx(coloured, cv2.MORPH_OPEN, np.ones((size, size), np.uint8))
    return cv2.dilate(coloured, np.ones((size, size), np.uint8))


def page_of(picture: np.ndarray) -> np.ndarray:
    """
    The leaf itself without the dark surroundings of the photograph and without its ragged edge.
    """
    bright = (cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY) > PAGE_BRIGHTNESS).astype(np.uint8)
    bright = cv2.morphologyEx(bright, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    _, labels, stats, _ = cv2.connectedComponentsWithStats(bright)
    leaf = (labels == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    return cv2.erode(leaf, np.ones((2 * PITCH_GUESS, 2 * PITCH_GUESS), np.uint8))


def pitch_of(ink: np.ndarray) -> float | None:
    """
    The distance of two lines: the shift at which the rows of ink of a stripe repeat best, the median over
    the stripes that carry text.
    """
    found = []
    for start in stripe_starts(ink.shape[1], STRIPE * PITCH_GUESS):
        profile = gaussian_filter1d(ink[:, start : start + round(STRIPE * PITCH_GUESS)].sum(1).astype(float), 2)
        if profile.sum() < 40 * PITCH_GUESS:
            continue

        profile -= profile.mean()
        repeats = np.correlate(profile, profile, "full")[len(profile) - 1 :]
        shifts = np.arange(*PITCH_RANGE)
        best = int(shifts[np.argmax(repeats[shifts])])
        if repeats[best] > 0.2 * repeats[0]:
            found.append(best)

    return float(np.median(found)) if len(found) >= 3 else None


def stripe_starts(width: int, stripe: float) -> list[int]:
    return list(range(0, max(width - round(stripe), 1), round(stripe / 2)))


def chain_peaks(ink: np.ndarray, pitch: float) -> list[Piece]:
    """
    The rows with most ink of every stripe, chained through neighbouring stripes while the height stays;
    where the ink of the chains stands is measured afterwards.
    """
    width = round(STRIPE * pitch)
    starts = stripe_starts(ink.shape[1], width)
    profiles = [gaussian_filter1d(ink[:, start : start + width].sum(1).astype(float), 0.12 * pitch) for start in starts]
    tops = np.concatenate([profile[find_peaks(profile, distance=PEAK_APART * pitch)[0]] for profile in profiles])
    tops = tops[tops > 0]
    if len(tops) == 0:
        return []

    floor = PEAK_FLOOR * np.percentile(tops, 90)
    open_pieces: list[Piece] = []
    pieces: list[Piece] = []
    for start, profile in zip(starts, profiles):
        peaks = find_peaks(profile, distance=PEAK_APART * pitch, height=floor, prominence=0.5 * floor)[0]
        centre = start + width / 2
        nearest = sorted((abs(peak - piece.ys[-1]), k, int(peak)) for k, piece in enumerate(open_pieces) for peak in peaks)
        going_on: dict[int, Piece] = {}
        taken = set()
        for apart, k, peak in nearest:
            if apart > SAME_HEIGHT * pitch or k in going_on or peak in taken:
                continue

            taken.add(peak)
            open_pieces[k].xs.append(centre)
            open_pieces[k].ys.append(float(peak))
            going_on[k] = open_pieces[k]

        waiting = [piece for k, piece in enumerate(open_pieces) if k not in going_on and centre - piece.xs[-1] <= width / 2]
        fresh = [Piece([centre], [float(peak)], []) for peak in peaks if int(peak) not in taken]
        pieces += fresh
        open_pieces = [*going_on.values(), *waiting, *fresh]
    return pieces


def cut_where_ink_stops(piece: Piece, ink: np.ndarray, pitch: float) -> list[Piece]:
    """
    Where along a chain ink really stands. Gaps between glyphs and words are closed; where nothing stands for
    more than WIDE_GAP the chain is cut, so that a line does not reach over an empty margin to the edge of
    the leaf. Every part knows its first and last inked column, how many columns are inked and how much ink.
    """
    half = STRIPE * pitch / 2
    columns = np.arange(max(0, round(piece.xs[0] - half)), min(ink.shape[1], round(piece.xs[-1] + half)))
    centres = np.interp(columns, piece.xs, piece.ys)
    offsets = np.arange(-round(INK_BAND * pitch), round(INK_BAND * pitch) + 1)
    rows = np.clip(np.rint(centres[None, :] + offsets[:, None]).astype(int), 0, ink.shape[0] - 1)
    band = ink[rows, columns[None, :]]
    inked = cv2.morphologyEx(band.any(0).astype(np.uint8)[None, :], cv2.MORPH_CLOSE, np.ones((1, max(3, round(0.6 * pitch))), np.uint8))[0]
    joined = cv2.morphologyEx(inked[None, :], cv2.MORPH_CLOSE, np.ones((1, round(WIDE_GAP * pitch)), np.uint8))[0]
    edges = np.flatnonzero(np.diff(np.concatenate([[0], joined, [0]])))
    parts = []
    for first, after in zip(edges[0::2], edges[1::2]):
        left, right = float(columns[first]), float(columns[after - 1])
        xs = [left] + [x for x in piece.xs if left < x < right] + [right]
        ys = [float(y) for y in np.interp(xs, piece.xs, piece.ys)]
        ends = np.flatnonzero(np.diff(np.concatenate([[0], inked[first:after], [0]]))) + first
        runs = [InkRun(int(columns[start]), int(columns[stop - 1]), int(band[:, start:stop].sum())) for start, stop in zip(ends[0::2], ends[1::2])]
        if runs:
            parts.append(Piece(xs, ys, runs))
    return parts


def without_margin(pieces: list[Piece], pitch: float) -> list[Piece]:
    """
    A glyph or a word in the left margin stands at the height of a line and gets chained to it. Where the
    text begins is told by the long pieces that begin a line (three quarters of them begin there or further
    left); what a piece carries wholly left of that, apart from the rest by CUT_GAP or more, is taken off.
    """
    beginnings = [piece.left for piece in pieces if piece.inked >= LONG * pitch and not any(stands_before(other, piece, pitch) for other in pieces)]
    if not beginnings:
        return pieces

    edge = np.percentile(beginnings, 75)
    for piece in pieces:
        while len(piece.runs) > 1 and piece.runs[0].right < edge and piece.runs[1].left - piece.runs[0].right >= CUT_GAP * pitch:
            piece.runs.pop(0)
            piece.ys = [float(y) for y in np.interp([piece.left] + [x for x in piece.xs if x > piece.left], piece.xs, piece.ys)]
            piece.xs = [float(piece.left)] + [x for x in piece.xs if x > piece.left]
    return pieces


def stands_before(other: Piece, piece: Piece, pitch: float) -> bool:
    return other.right < piece.left + pitch and other is not piece and abs(other.ys[-1] - piece.ys[0]) < SAME_LINE * pitch


def without_rows_of_tops(pieces: list[Piece], ink: np.ndarray, pitch: float) -> list[Piece]:
    """
    The tops of the tall glyphs of a line make a row of their own above it. The ink of such a row belongs to
    glyphs that stand on the line below: a piece is dropped when most of its ink is of glyphs whose foot is
    more than HANGING under its middle.
    """
    _, labels, stats, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    feet = stats[:, cv2.CC_STAT_TOP] + stats[:, cv2.CC_STAT_HEIGHT]
    kept = []
    for piece in pieces:
        columns = np.arange(piece.left, piece.right + 1)
        centres = np.interp(columns, piece.xs, piece.ys)
        offsets = np.arange(-round(INK_BAND * pitch), round(INK_BAND * pitch) + 1)
        rows = np.clip(np.rint(centres[None, :] + offsets[:, None]).astype(int), 0, ink.shape[0] - 1)
        glyphs = labels[rows, columns[None, :]]
        hanging = (glyphs > 0) & (feet[glyphs] > centres[None, :] + HANGING * pitch)
        if hanging.sum() < 0.5 * (glyphs > 0).sum():
            kept.append(piece)
    return kept


def dense_as_text(pieces: list[Piece], pitch: float) -> list[Piece]:
    """
    A piece of a line carries about as much ink for its length as the long lines of the page do; the row of
    the tops of tall glyphs, the edge of the leaf and loose strokes of a drawing carry much less.
    """
    long_ones = [piece.density for piece in pieces if piece.inked >= LONG * pitch]
    if not long_ones:
        return []

    return [piece for piece in pieces if piece.density >= THIN * float(np.median(long_ones))]


def without_doubles(pieces: list[Piece], pitch: float) -> list[Piece]:
    """
    Pieces are taken from the one with most ink down. A piece under or over one already taken, closer than
    SAME_LINE, is the same line seen twice (or the row of the tops of its tall glyphs). A piece between two
    taken ones that are less than NO_ROOM apart has no room to be a line (a star in the margin between two
    lines, a stroke between them).
    """
    kept: list[Piece] = []
    for piece in sorted(pieces, key=lambda piece: -piece.mass):
        if any(shared_columns(other, piece) >= 0.5 * (piece.right - piece.left) and abs(height_between(other, piece)) < SAME_LINE * pitch for other in kept):
            continue

        apart = [height_between(other, piece) for other in kept if shared_columns(other, piece) > -WIDE_GAP * pitch]
        above = [-d for d in apart if d <= -SAME_LINE * pitch]
        below = [d for d in apart if d >= SAME_LINE * pitch]
        if above and below and min(above) + min(below) < NO_ROOM * pitch:
            continue

        kept.append(piece)
    return sorted(kept, key=lambda piece: piece.left)


def shared_columns(other: Piece, piece: Piece) -> float:
    """
    How many columns two pieces share; negative is the gap between them.
    """
    return min(other.right, piece.right) - max(other.left, piece.left)


def height_between(other: Piece, piece: Piece) -> float:
    """
    How far the other piece stands below the piece (negative: above), at the middle of what they share or at
    the end of the other that is nearest to the piece.
    """
    middle = (max(other.left, piece.left) + min(other.right, piece.right)) / 2
    return float(np.interp(middle, other.xs, other.ys) - np.interp(middle, piece.xs, piece.ys))


def inside_text_block(pieces: list[Piece], pitch: float) -> list[Piece]:
    """
    Text stands where the long lines stand. A short piece that begins left of where they begin is a glyph
    or a word in the margin or a star, not the beginning of a line; a short piece right of where they end
    is a label or the edge of the next leaf.
    """
    long_ones = [piece for piece in pieces if piece.inked >= LONG * pitch]
    if not long_ones:
        return []

    left = np.median([piece.left for piece in long_ones]) - pitch
    right = np.percentile([piece.right for piece in long_ones], 90) + pitch
    return [piece for piece in pieces if piece.inked >= LONG * pitch or (piece.left >= left and piece.left <= right)]


def slope_of(pieces: list[Piece]) -> float:
    """
    How much the lines of the page fall to the right, the median of the long pieces.
    """
    slopes = [np.polyfit(piece.xs, piece.ys, 1)[0] for piece in pieces if len(piece.xs) >= 6]
    return float(np.median(slopes)) if slopes else 0.0


def join_across_drawings(pieces: list[Piece], pitch: float, slope: float) -> list[ScanLine]:
    """
    Pieces that follow each other at the same height are one line broken by a drawing; the closest in height
    are joined first, and a piece has one neighbour to the left and one to the right at most. A piece right
    beside another may stand higher or lower (the last word of a line squeezed up by the next line), up to
    the distance at which it would be a line of its own.
    """
    pairs = []
    for a, first in enumerate(pieces):
        for b, second in enumerate(pieces):
            if a == b or second.left <= first.right - pitch:
                continue

            end_x, end_y = np.mean(first.xs[-3:]), np.median(first.ys[-3:])
            start_x, start_y = np.mean(second.xs[:3]), np.median(second.ys[:3])
            apart = abs(start_y - (end_y + slope * (start_x - end_x)))
            near = second.left - first.right <= WIDE_GAP * pitch
            if apart <= (SAME_LINE if near else JOINED_HEIGHT) * pitch:
                pairs.append((apart, second.left - first.right, a, b))

    follows: dict[int, int] = {}
    led: set[int] = set()
    for _, _, a, b in sorted(pairs):
        if a not in follows and b not in led:
            follows[a] = b
            led.add(b)

    lines = []
    for a in range(len(pieces)):
        if a in led:
            continue

        chain = [pieces[a]]
        while a in follows:
            a = follows[a]
            chain.append(pieces[a])
        lines.append(ScanLine(chain))
    return lines


def one_line_per_height(lines: list[ScanLine], pitch: float, centre: float, slope: float) -> list[ScanLine]:
    """
    The lines from top to bottom. Two that are closer than SAME_LINE where they share columns (or where their
    ends meet) cannot be two lines of text: the one with less ink is the same line found twice, the row of
    the tops of its tall glyphs or a stroke between the lines, and is dropped where it lies over the other
    and joined to it where it goes on beyond it.
    """
    kept: list[ScanLine] = []
    for line in sorted(lines, key=lambda line: -line.inked):
        same = [other for other in kept if lines_apart(other, line, pitch) < SAME_LINE * pitch]
        if not same:
            kept.append(line)
            continue

        beyond = [piece for piece in line.pieces if all(shared_columns(other, piece) < 0.5 * (piece.right - piece.left) for other in same[0].pieces)]
        same[0].pieces = sorted(same[0].pieces + beyond, key=lambda piece: piece.left)
    return sorted(kept, key=lambda line: line.height_at(centre, slope))


def lines_apart(first: ScanLine, second: ScanLine, pitch: float) -> float:
    """
    The distance in height of two lines where they share columns or, when they share none, where their
    nearest ends meet; lines whose ends are further than WIDE_GAP line heights from each other are apart.
    """
    left = max(first.pieces[0].left, second.pieces[0].left)
    right = min(first.pieces[-1].right, second.pieces[-1].right)
    if right - left < -WIDE_GAP * pitch:
        return np.inf

    middle = (left + right) / 2
    return abs(first.height_at(middle, 0.0) - second.height_at(middle, 0.0))


def without_marks_around(lines: list[ScanLine], pitch: float, centre: float, slope: float) -> list[ScanLine]:
    """
    What is not paragraph text among the lines found. A long line with no other long line within ALONE line
    heights is the edge of the leaf or a row of strokes of a drawing. A short line is text only as the end of
    a paragraph: one line height under a long line and beginning where that line begins. Everything else
    that is short is a folio number, a label, a star, the flourish of a tall glyph, a quire mark.
    """
    long_ones = [line for line in lines if line.is_long(pitch)]
    heights = [line.height_at(centre, slope) for line in long_ones]
    text = [line for line, height in zip(long_ones, heights) if any(other != height and abs(other - height) <= ALONE * pitch for other in heights)]
    return [line for line in lines if any(line is other for other in text) or (not line.is_long(pitch) and any(ends_paragraph_under(line, other, pitch) for other in text))]


def ends_paragraph_under(short: ScanLine, long_one: ScanLine, pitch: float) -> bool:
    first, above = short.pieces[0], long_one.pieces[0]
    if abs(first.left - above.left) > INDENT * pitch or short.pieces[-1].right > long_one.pieces[-1].right + pitch:
        return False

    middle = (first.left + short.pieces[-1].right) / 2
    return UNDER[0] * pitch <= short.height_at(middle, 0.0) - long_one.height_at(middle, 0.0) <= UNDER[1] * pitch


def failed_check(lines: list[ScanLine], loci: list[Locus], pitch: float, by_hand: bool = False) -> str:
    """
    Returns:
        Why the lines found cannot be trusted to be the loci of the page, empty when all checks pass.
    """
    if len(lines) != len(loci):
        return f"count: {len(lines)} lines found, {len(loci)} in the transliteration"

    return length_disagrees(lines, loci, by_hand) or room_inside_paragraph(lines, loci, pitch, by_hand)


def length_disagrees(lines: list[ScanLine], loci: list[Locus], by_hand: bool = False) -> str:
    inked = np.array([line.inked for line in lines], dtype=float)
    glyphs = np.array([locus.glyphs for locus in loci], dtype=float)
    expected = glyphs * np.median(inked / glyphs)
    off = np.abs(inked - expected) / max(inked.max(), expected.max())
    worst = int(np.argmax(off))
    if off[worst] > OFF:
        return f"length: {loci[worst].name} is {off[worst]:.2f} of the longest line off"

    if by_hand and (glyphs.max() - glyphs.min()) / glyphs.max() < OFF:
        return ""

    related = np.corrcoef(inked, glyphs)[0, 1] if len(lines) > 2 else 0.0
    if not related >= RELATED:
        return f"length: lengths and glyph counts correlate {related:.2f}"
    return ""


def room_inside_paragraph(lines: list[ScanLine], loci: list[Locus], pitch: float, by_hand: bool = False) -> str:
    height = height_of_a_line(lines, pitch, by_hand)
    for room, locus in zip(rooms_between(lines), loci[1:]):
        if room > GAP * height and not locus.opens:
            return f"room: {room / height:.1f} line heights above {locus.name} inside a paragraph"
    return ""


def height_of_a_line(lines: list[ScanLine], pitch: float, by_hand: bool) -> float:
    """
    The height of a line that check 3 and the boxes go by: the pitch; on a page corrected by hand the larger
    of the pitch and the median distance of the corrected lines, when there are ENOUGH_GAPS of them.
    """
    rooms = rooms_between(lines)
    if by_hand and len(rooms) >= ENOUGH_GAPS:
        return max(pitch, float(np.median(rooms)))

    return pitch


def rooms_between(lines: list[ScanLine]) -> list[float]:
    centre = np.mean([piece.xs[0] for line in lines for piece in line.pieces])
    return [lower.height_at(shared_place(upper, lower, centre), 0.0) - upper.height_at(shared_place(upper, lower, centre), 0.0) for upper, lower in zip(lines, lines[1:])]


def shared_place(upper: ScanLine, lower: ScanLine, fallback: float) -> float:
    left = max(upper.pieces[0].xs[0], lower.pieces[0].xs[0])
    right = min(upper.pieces[-1].xs[-1], lower.pieces[-1].xs[-1])
    return (left + right) / 2 if left <= right else fallback


def polygon_of(piece: Piece, result: Examined) -> list[list[int]]:
    """
    The band of a piece of a line in pixels of the scan: half a line height above and below its middle.
    """
    xs = [float(piece.left)] + [x for x in piece.xs if piece.left < x < piece.right] + [float(piece.right)]
    ys = np.interp(xs, piece.xs, piece.ys)
    half = HALF_BAND * result.height
    left, top = result.region[:2]
    upper = [[round(x / result.scale) + left, round((y - half) / result.scale) + top] for x, y in zip(xs, ys)]
    lower = [[round(x / result.scale) + left, round((y + half) / result.scale) + top] for x, y in zip(xs, ys)]
    return upper + lower[::-1]


def report_yield(names: list[str]) -> None:
    stored = [page for name in names for page in json.loads((OUTPUT / f"{name}.json").read_text())["pages"]]
    print(f"\n{len(stored)} pages on {len(names)} scans")
    for status in ("ok", "failed", "left out"):
        group = [page for page in stored if page["status"] == status]
        print(f"\n{status}: {len(group)} pages, {sum(page['loci'] for page in group)} loci of paragraph text")
        reasons: dict[str, list[dict]] = {}
        for page in group:
            reasons.setdefault(page["reason"].split(":")[0], []).append(page)
        for reason, pages in sorted(reasons.items(), key=lambda item: -len(item[1])):
            if reason:
                print(f"  {reason}: {len(pages)}  " + " ".join(page["page"] for page in pages))

    print(f"\nok after a correction by hand: {sum(1 for page in stored if page['status'] == 'ok' and page.get('by_hand'))} pages; corrected and still failed: " + (" ".join(page["page"] for page in stored if page["status"] == "failed" and page.get("by_hand")) or "none"))
    for hand in sorted({page["hand"] for page in stored}):
        tried = [page for page in stored if page["hand"] == hand and page["status"] != "left out"]
        if tried:
            print(f"hand {hand}: ok {sum(page['status'] == 'ok' for page in tried)} of {len(tried)} tried")

    print("\npages where the scan and the transliteration disagree in the number of lines (found - loci):")
    for page in stored:
        if page["status"] == "failed" and page["reason"].startswith("count"):
            print(f"  {page['page']:<8} hand {page['hand']}  found {page['found']:>3}  loci {page['loci']:>3}  {page['found'] - page['loci']:>+3}")


def run_control(names: list[str], pages: dict[str, list[TextPage]]) -> None:
    """
    On the pages that pass, pair the lines one off between two places, the way one line not found and one
    found twice would, and count how often the checks of length and of room see it; by how many lines are
    paired wrongly, because two neighbours of the same length cannot be told apart by length.
    """
    rng = random.Random(5)
    spans = {"1 line": (1, 1), "2 or 3 lines": (2, 3), "4 lines and more": (4, 10**6)}
    planted = {span: 0 for span in spans}
    caught = {span: 0 for span in spans}
    for name in names:
        page = pages[name][0]
        if reason_to_leave_out(page, pages[name]):
            continue

        lines, pitch, _ = find_lines(cv2.imread(f"../{SCAN_DIRECTORY}/{name}.jpg"), label_boxes(page.name))
        if failed_check(lines, page.loci, pitch) or len(lines) < 4:
            continue

        seen = 0
        for _ in range(PLANTED):
            lost, doubled = rng.sample(range(len(lines)), 2)
            shifted = [line for k, line in enumerate(lines) if k != lost]
            shifted.insert(doubled, lines[doubled])
            span = next(label for label, (least, most) in spans.items() if least <= abs(doubled - lost) <= most)
            is_seen = bool(length_disagrees(shifted, page.loci) or room_inside_paragraph(shifted, page.loci, pitch))
            planted[span] += 1
            caught[span] += is_seen
            seen += is_seen
        print(f"{page.name:<8} lines {len(lines):>3}  planted {PLANTED}  caught {seen}", flush=True)

    print("\npairings one line off between two random places, by the number of lines paired wrongly")
    for span in spans:
        print(f"  {span:<17} planted {planted[span]:>5}  caught {caught[span]:>5}  ({caught[span] / max(planted[span], 1):.0%})")
    print(f"  {'all':<17} planted {sum(planted.values()):>5}  caught {sum(caught.values()):>5}  ({sum(caught.values()) / max(sum(planted.values()), 1):.0%})")


def draw_found_lines(name: str, pages: list[TextPage], folder: Path, asked: list[str]) -> None:
    """
    The pictures of the pages of a scan for the reader who corrects by hand. Of a scan with several pages only
    the pages a reader has taken in hand are drawn, and only the asked ones when pages are asked for by name;
    their pictures carry the name of the page, not of the scan.
    """
    image = cv2.imread(f"../{SCAN_DIRECTORY}/{name}.jpg")
    if len(pages) == 1:
        draw_page(image, name, pages[0], pages, folder / name)
        return

    for page in pages:
        if not reason_to_leave_out(page, pages) and (name in asked or page.name in asked or not asked):
            draw_page(image, name, page, pages, folder / page.name)


def draw_page(image: np.ndarray, name: str, page: TextPage, on_scan: list[TextPage], file: Path) -> None:
    """
    The picture of what the finder found, the lines numbered from the top (the numbers a correction by hand
    names), with rulers in pixels of the scan; with a correction a second picture of the lines as corrected.
    The loci of the page, the found lines and the lines as they stand are printed for the reader who corrects.
    """
    result = examine(image, page, on_scan)
    numbers = [f"?{k + 1}" for k in range(len(result.found))]
    names = [locus.name.split(".")[1] for locus in page.loci] if result.status == "ok" else [f"#{k + 1}" for k in range(len(result.lines))]
    drawn_picture(image.copy(), result.found, numbers, f"{page.name}: found by the finder", result, file.with_name(f"{file.name}.jpg"))
    if result.by_hand:
        drawn_picture(image.copy(), result.lines, names, f"{page.name} by hand: {result.status} {result.reason}", result, file.with_name(f"{file.name}_by_hand.jpg"))

    print(f"{name}: {page.name} {result.status} {result.reason}; found {len(result.found)}, {'by hand ' + str(len(result.lines)) + ', ' if result.by_hand else ''}loci {len(page.loci)}", flush=True)
    print("  loci (glyphs; * opens a paragraph): " + "  ".join(f"{locus.name.split('.')[1]}:{locus.glyphs}{'*' if locus.opens else ''}" for locus in page.loci), flush=True)
    print("  loci as the transliteration writes them (<-> is a drawing the line goes on behind):", flush=True)
    for written in written_loci(page.name):
        print(f"    {written}", flush=True)
    for number, line in zip(numbers, result.found):
        left, right = line.pieces[0].left / result.scale + result.region[0], line.pieces[-1].right / result.scale + result.region[0]
        height = float(np.mean([y for piece in line.pieces for y in piece.ys])) / result.scale + result.region[1]
        print(f"  {number:<4} y {height:5.0f}  x {left:5.0f} to {right:5.0f}  inked {line.inked / result.scale:5.0f}  pieces {len(line.pieces)}: {printed_pieces(line, result)}", flush=True)

    print("  the lines as they stand now (the locus, where the line comes from, its pieces):", flush=True)
    for written, line in zip(names, result.lines):
        print(f"  {written:<4} {origin_of(line, result.found):<14} {printed_pieces(line, result)}", flush=True)


def printed_pieces(line: ScanLine, result: Examined) -> str:
    left, top = result.region[:2]
    return "  ".join(
        f"[{k}] x {piece.left / result.scale + left:.0f} to {piece.right / result.scale + left:.0f} y {np.mean(piece.ys) / result.scale + top:.0f}" for k, piece in enumerate(line.pieces, 1)
    )


def origin_of(line: ScanLine, found: list[ScanLine]) -> str:
    """
    The lines of the finder a line has a piece of, as a correction by hand names them; a line with none was
    added by hand.
    """
    numbers = [f"?{number}" for number, other in enumerate(found, 1) if any(piece is mine for piece in other.pieces for mine in line.pieces)]
    return "+".join(numbers) or "added by hand"


def written_loci(page: str) -> list[str]:
    """
    The loci of paragraph text of a page as the transliteration writes them, number and text.
    """
    found = []
    for line in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        if line.startswith(f"<{page}.") and ",+P" in line.split(">")[0].replace("@P", "+P").replace("*P", "+P").replace("=P", "+P"):
            found.append(line.split(".", 1)[1].split(",")[0] + ": " + line.split(">", 1)[1].strip())

    return found


def drawn_picture(image: np.ndarray, lines: list[ScanLine], names: list[str], title: str, result: Examined, file: Path) -> None:
    colours = [(0, 0, 220), (200, 90, 0), (0, 140, 0), (170, 0, 170)]
    for k, (line, written) in enumerate(zip(lines, names)):
        for piece in line.pieces:
            points = np.array(polygon_of(piece, result), dtype=np.int32)
            cv2.polylines(image, [points], True, colours[k % len(colours)], 4)
        x, y = polygon_of(line.pieces[0], result)[0]
        cv2.putText(image, written, (max(x - 110, 5), y + round(0.8 * result.pitch / result.scale)), cv2.FONT_HERSHEY_SIMPLEX, 1.3, colours[k % len(colours)], 4)

    left, top, right, bottom = result.region if result.region[2] else [0, 0, image.shape[1], image.shape[0]]
    image = np.ascontiguousarray(image[top:bottom, left:right])
    for at in range(RULER, max(bottom, right), RULER):
        if top < at < bottom:
            cv2.line(image, (0, at - top), (34, at - top), (0, 0, 0), 4)
            cv2.putText(image, str(at), (40, at - top + 12), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 3)
        if left < at < right:
            cv2.line(image, (at - left, 0), (at - left, 34), (0, 0, 0), 4)
            cv2.putText(image, str(at), (at - left - 40, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 3)

    cv2.putText(image, title, (120, 120), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 0, 255), 4)
    shrink = PICTURE / max(image.shape[:2])
    cv2.imwrite(str(file), cv2.resize(image, None, fx=shrink, fy=shrink, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 82])


@dataclass
class Locus:
    name: str
    opens: bool
    glyphs: int = 0


@dataclass
class TextPage:
    name: str
    hand: str
    section: str
    kinds: set[str]
    loci: list[Locus]


@dataclass
class InkRun:
    left: int
    right: int
    mass: int


@dataclass
class Piece:
    xs: list[float]
    ys: list[float]
    runs: list[InkRun]

    @property
    def left(self) -> int:
        return self.runs[0].left

    @property
    def right(self) -> int:
        return self.runs[-1].right

    @property
    def inked(self) -> int:
        return sum(run.right - run.left + 1 for run in self.runs)

    @property
    def mass(self) -> int:
        return sum(run.mass for run in self.runs)

    @property
    def density(self) -> float:
        return self.mass / (self.right - self.left + 1)


@dataclass
class ScanLine:
    pieces: list[Piece]

    @property
    def inked(self) -> int:
        return sum(piece.inked for piece in self.pieces)

    def is_long(self, pitch: float) -> bool:
        """
        Long enough to be a line of text by itself, and not just two small things far apart joined into one.
        """
        reach = self.pieces[-1].right - self.pieces[0].left + 1
        return self.inked >= LONG * pitch and self.inked >= SPARSE * reach

    def height_at(self, x: float, slope: float) -> float:
        """
        The height of the line at a column; outside the line it goes on with the slope of the page.
        """
        xs = [x for piece in self.pieces for x in piece.xs]
        ys = [y for piece in self.pieces for y in piece.ys]
        if x < xs[0]:
            return ys[0] + slope * (x - xs[0])
        if x > xs[-1]:
            return ys[-1] + slope * (x - xs[-1])
        return float(np.interp(x, xs, ys))


@dataclass
class Examined:
    status: str
    reason: str
    lines: list[ScanLine] = field(default_factory=list)
    pitch: float = 0.0
    scale: float = 0.0
    found: list[ScanLine] = field(default_factory=list)
    by_hand: bool = False
    region: list[int] = field(default_factory=lambda: [0, 0, 0, 0])
    height: float = 0.0


if __name__ == "__main__":
    main()
