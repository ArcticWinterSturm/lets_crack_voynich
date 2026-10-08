"""
Does the box of a line leave out writing at its ends? (8 Oct 2026)

The checks of line_boxes.py compare the count of the lines, their lengths and the room between them. A line
whose first or last word is not boxed passes all three: the finder takes off what stands in the left margin
apart from the text (without_margin), and on a page with an uneven left edge that is the first word of a line.
A reader who went through 299 lines beside drawings found such words by chance; this looks at every line.

measure   On every page that passed, the ink of glyphs as the finder sees it (line_boxes.ink_of_glyphs on the
          same working picture and region, labels taken out) that lies in no box of the page. The height of
          a line is that of the boxes of the page (their median), not the pitch of the finder: on a page
          full of drawings the pitch comes out near half, and tall glyphs and joined words then drop out
          of the ink. From each end of a line outward, in the middle BAND of the height of its box there:
          the columns with such ink are counted until a gap wider than WORD_GAP opens or REACH is gone. A
          line is reported when they add up to LEAST or more. All sizes are in line heights of the page.
          The same between two pieces of one line: the columns of the gap with such ink, in the band
          between the two facing ends. A gap is reported when they add up to LEAST or more and fill FILLED
          of it: a word fills its gap, the thin strokes of a drawing the line goes around mostly do not.
control   On the ends that are not reported the box is shortened by CUT, as if the first or the last word had
          not been boxed, and the same count must report it. Printed: how many of the planted are caught.
does not  writing further from the end than WORD_GAP of bare vellum (a part of the line behind a drawing),
see       writing of the line that lies in the box of a neighbour, a first glyph that sticks out by less
          than LEAST, faded writing that is no ink to the finder (f58r.9: two words). It reports what is no writing of the line too: a letter or a mark in the margin, a
          label, a piece of a drawing as thin as a glyph. The list is for a reader to go through.

Writes line_box_ends.json: the reported ends and gaps, [{"locus", "side": "left" | "right" | "between", "inked",
"from", "to", "y"}] with the reach of the unboxed ink in pixels of the scan.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_box_ends.py > line_box_ends_run.txt
"""

from __future__ import annotations

import cv2
import json
import numpy as np
from pathlib import Path
from dataclasses import field
from line_boxes import OUTPUT
from dataclasses import dataclass
from line_boxes import WORK_WIDTH
from line_boxes import label_boxes
from line_boxes import boxes_inside
from line_boxes import told_by_hand
from line_boxes import ink_of_glyphs
from line_boxes import SCAN_DIRECTORY
from concurrent.futures import ProcessPoolExecutor

REPORTED = Path("line_box_ends.json")
WORKERS = 2
BAND = 0.6
REACH = 6.0
WORD_GAP = 1.2
LEAST = 0.9
FILLED = 0.5
CUT = 2.5
SIDES = {"left": -1, "right": 1}


def main() -> None:
    names = sorted(file.stem for file in OUTPUT.glob("*.json"))
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        looked = [page for pages in pool.map(look_at_scan, names) for page in pages]

    reported = [end for page in looked for end in page.reported]
    REPORTED.write_text(json.dumps(reported, indent=1) + "\n")
    print(f"pages {len(looked)}, lines {sum(page.lines for page in looked)}, ends {2 * sum(page.lines for page in looked)}")
    print(f"reported ends: {len(reported)} on {len({end['locus'] for end in reported})} lines of {len({end['locus'].split('.')[0] for end in reported})} pages")
    for side in (*SIDES, "between"):
        print(f"  {side}: {sum(1 for end in reported if end['side'] == side)}")

    planted, caught = sum(page.planted for page in looked), sum(page.caught for page in looked)
    print(f"control: boxes shortened by {CUT} line heights at an end that was not reported: planted {planted}, caught {caught} ({caught / max(planted, 1):.0%})")
    print("\npage      lines  reported  planted  caught")
    for page in looked:
        print(f"{page.name:<9} {page.lines:>5}  {len(page.reported):>8}  {page.planted:>7}  {page.caught:>6}")

    print("\nreported ends (inked in line heights; from, to, y in pixels of the scan)")
    for end in reported:
        print(f"{end['locus']:<12} {end['side']:<6} inked {end['inked']:4.1f}  x {end['from']:>5} to {end['to']:>5}  y {end['y']:>5}")


def look_at_scan(name: str) -> list[Looked]:
    stored = json.loads((OUTPUT / f"{name}.json").read_text())
    passed = [entry for entry in stored["pages"] if entry["status"] == "ok"]
    if not passed:
        return []

    image = cv2.imread(f"../{SCAN_DIRECTORY}/{stored['scan']}")
    return [look_at_page(image, entry) for entry in passed]


def look_at_page(image: np.ndarray, entry: dict) -> Looked:
    left, top, right, bottom = told_by_hand(entry["page"]).get("region", [0, 0, image.shape[1], image.shape[0]])
    scale = WORK_WIDTH / (right - left)
    small = cv2.resize(image[top:bottom, left:right], None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    pitch = scale * float(np.median([polygon[-1][1] - polygon[0][1] for line in entry["lines"] for polygon in line["polygons"]]))
    ink = ink_of_glyphs(small, pitch)
    for x0, y0, x1, y1 in boxes_inside(label_boxes(entry["page"]), left, top, right, bottom):
        ink[round(y0 * scale) : round(y1 * scale) + 1, round(x0 * scale) : round(x1 * scale) + 1] = 0

    owner = np.zeros(ink.shape, dtype=np.int32)
    for number, line in enumerate(entry["lines"], 1):
        for polygon in line["polygons"]:
            cv2.fillPoly(owner, [np.round((np.array(polygon, dtype=np.float64) - (left, top)) * scale).astype(np.int32)], number)

    free = (ink > 0) & (owner == 0)
    looked = Looked(entry["page"], len(entry["lines"]))
    for number, line in enumerate(entry["lines"], 1):
        for side, outward in SIDES.items():
            x, y = end_of(line["polygons"], side, (left, top), scale)
            inked, far = unboxed_ink(free, x, y, outward, pitch)
            if inked >= LEAST * pitch:
                reach = sorted([x / scale + left, far / scale + left])
                looked.reported.append({"locus": line["locus"], "side": side, "inked": round(inked / pitch, 1), "from": round(reach[0]), "to": round(reach[1]), "y": round(y / scale + top)})
                continue

            shortened = x - outward * round(CUT * pitch)
            beyond = np.arange(ink.shape[1]) * outward >= shortened * outward
            own = (ink > 0) & (owner == number) & beyond[None, :]
            if own.any():
                looked.planted += 1
                looked.caught += unboxed_ink(free | own, shortened, y, outward, pitch)[0] >= LEAST * pitch

        for first, second in zip(line["polygons"], line["polygons"][1:]):
            start, end = end_of([first], "right", (left, top), scale), end_of([second], "left", (left, top), scale)
            columns = [column for column in range(start[0] + 1, end[0]) if in_band(free, column, round(np.interp(column, [start[0], end[0]], [start[1], end[1]])), pitch)]
            if len(columns) >= LEAST * pitch and len(columns) >= FILLED * (end[0] - start[0] - 1):
                looked.reported.append(
                    {"locus": line["locus"], "side": "between", "inked": round(len(columns) / pitch, 1), "from": round(columns[0] / scale + left), "to": round(columns[-1] / scale + left), "y": round((start[1] + end[1]) / 2 / scale + top)}
                )

    return looked


def in_band(free: np.ndarray, column: int, y: int, pitch: float) -> bool:
    half = round(BAND * pitch / 2)
    return bool(free[max(y - half, 0) : y + half + 1, column].any())


def end_of(polygons: list[list[list[int]]], side: str, corner: tuple[int, int], scale: float) -> tuple[int, int]:
    """
    The end of a line on the working picture: the outer edge of its first or last piece and the middle of the
    height of the box there. A polygon lists the upper edge from the left and then the lower one from the right.
    """
    polygon = polygons[0] if side == "left" else polygons[-1]
    upper, lower = (polygon[0], polygon[-1]) if side == "left" else (polygon[len(polygon) // 2 - 1], polygon[len(polygon) // 2])
    return round((upper[0] - corner[0]) * scale), round(((upper[1] + lower[1]) / 2 - corner[1]) * scale)


def unboxed_ink(free: np.ndarray, x: int, y: int, outward: int, pitch: float) -> tuple[int, int]:
    """
    Returns:
        The number of columns with ink from the column `x` outward, in the band around the height `y`, up
        to the first gap wider than WORD_GAP or to REACH, and the last such column.
    """
    half = round(BAND * pitch / 2)
    band = free[max(y - half, 0) : y + half + 1]
    inked, gap, far = 0, 0, x
    for step in range(1, round(REACH * pitch) + 1):
        column = x + outward * step
        if not 0 <= column < free.shape[1] or gap > WORD_GAP * pitch:
            break

        if band[:, column].any():
            inked, gap, far = inked + 1, 0, column
            continue

        gap += 1

    return inked, far


@dataclass
class Looked:
    name: str
    lines: int
    planted: int = 0
    caught: int = 0
    reported: list[dict] = field(default_factory=list)


if __name__ == "__main__":
    main()
