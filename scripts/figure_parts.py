"""
Drawn parts for the figures of the machines: things one could hold in the hand.

A machine is drawn as the object it is, with the part that moves and the place that is read marked: a wheel of
concentric rings with a fixed pointer, a rod with rings of several faces threaded on it (a prism one turns), a
fixed strip with a strip sliding along it, and a table with the row, the column and the cell picked out. Every
function appends svg to a list and returns the bottom edge of what it drew, so that parts can be stacked. The
helpers for text and shapes come from mechanism_figures.py.

Try it: PYTHONPATH=scripts uv run python scripts/figure_parts.py (writes images/stroje/dily_ukazka.svg)
"""

from __future__ import annotations

import math
from pathlib import Path

INK = "#1d2733"
SOFT = "#6b7785"
PALE = "#eef1f4"
MARK = "#ffd98a"
BLUE = "#cfe3f7"
GREEN = "#d5ecd0"
RUST = "#b3541e"
WOOD = "#e9d9b8"
FONT = "DejaVu Sans, Verdana, Arial, sans-serif"
MONO = "DejaVu Sans Mono, Consolas, monospace"


def svg(width: int, height: int, items: list[str]) -> str:
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="{FONT}" fill="{INK}">'
    return head + f'<rect width="{width}" height="{height}" fill="#ffffff"/>' + "".join(items) + "</svg>\n"


def text(x: float, y: float, value: str, size: int = 14, anchor: str = "middle", weight: str = "normal", fill: str = INK, mono: bool = False, turn: float | None = None) -> str:
    family = f' font-family="{MONO}"' if mono else ""
    if turn is not None:
        family += f' transform="rotate({turn:.1f} {x:.1f} {y:.1f})" dominant-baseline="middle"'
    value = value.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}"{family}>{value}</text>'


def polygon(points: list[tuple[float, float]], fill: str, stroke: str = INK, width: float = 1.2) -> str:
    path = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{path}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>'


def polar(cx: float, cy: float, r: float, degrees: float) -> tuple[float, float]:
    angle = math.radians(degrees - 90)
    return cx + r * math.cos(angle), cy + r * math.sin(angle)


def sector(cx: float, cy: float, inner: float, outer: float, start: float, end: float, fill: str, stroke: str = INK, width: float = 1.0) -> str:
    large = 1 if end - start > 180 else 0
    a, b = polar(cx, cy, outer, start), polar(cx, cy, outer, end)
    c, d = polar(cx, cy, inner, end), polar(cx, cy, inner, start)
    path = f"M{a[0]:.1f},{a[1]:.1f} A{outer},{outer} 0 {large} 1 {b[0]:.1f},{b[1]:.1f} L{c[0]:.1f},{c[1]:.1f} A{inner},{inner} 0 {large} 0 {d[0]:.1f},{d[1]:.1f} Z"
    return f'<path d="{path}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def arrow(x0: float, y0: float, x1: float, y1: float, stroke: str = RUST, width: float = 2.5) -> str:
    angle = math.atan2(y1 - y0, x1 - x0)
    tips = [(x1 - 11 * math.cos(angle + s), y1 - 11 * math.sin(angle + s)) for s in (0.4, -0.4)]
    line = f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{stroke}" stroke-width="{width}"/>'
    return line + polygon([(x1, y1), *tips], stroke, stroke, 1)


def turning(cx: float, cy: float, r: float, start: float, end: float, stroke: str = RUST) -> str:
    """
    A curved arrow round a centre: the part turns from the first angle to the second (degrees, 0 at the top).
    """
    a, b = polar(cx, cy, r, start), polar(cx, cy, r, end)
    large = 1 if abs(end - start) > 180 else 0
    sweep = 1 if end > start else 0
    path = f'<path d="M{a[0]:.1f},{a[1]:.1f} A{r},{r} 0 {large} {sweep} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{stroke}" stroke-width="2.5"/>'
    heading = math.radians(end - 90) + (math.pi / 2 if sweep else -math.pi / 2)
    tips = [(b[0] - 11 * math.cos(heading + s), b[1] - 11 * math.sin(heading + s)) for s in (0.4, -0.4)]
    return path + polygon([b, *tips], stroke, stroke, 1)


def wheel(items: list[str], cx: float, cy: float, rings: list[dict], hub: str = "") -> float:
    """
    Concentric rings seen from above with a fixed pointer at the top.

    Every ring is a dict: labels (round the ring, clockwise), inner and outer radius, offset (how many places
    the ring is turned; the label with index offset stands under the pointer), fill, picked (index of the label
    to mark, or None), turns (True draws the arrow of turning next to it), name (written beside the ring).
    """
    for ring in rings:
        labels = ring["labels"]
        step = 360 / len(labels)
        for i, label in enumerate(labels):
            centre = (i - ring.get("offset", 0)) * step
            chosen = ring.get("picked") == i
            items.append(sector(cx, cy, ring["inner"], ring["outer"], centre - step / 2, centre + step / 2, MARK if chosen else ring.get("fill", "#ffffff"), INK if chosen else SOFT, 1.6 if chosen else 0.8))
            x, y = polar(cx, cy, (ring["inner"] + ring["outer"]) / 2, centre)
            radial = ring["outer"] - ring["inner"] < 9 * len(label)
            size = ring.get("size", 12)
            if radial:
                items.append(text(x, y, label, size, weight="bold" if chosen else "normal", mono=True, turn=centre - 90 if centre % 360 <= 180 else centre + 90))
            else:
                items.append(text(x, y + size / 3, label, size, weight="bold" if chosen else "normal", mono=True))
        if ring.get("turns"):
            items.append(turning(cx, cy, ring["outer"] + 7, 12, 40))
    top = max(ring["outer"] for ring in rings)
    low = min(ring["inner"] for ring in rings)
    items.append(f'<circle cx="{cx}" cy="{cy}" r="{low - 3:.1f}" fill="{PALE}" stroke="{SOFT}"/>')
    items.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{INK}"/>')
    if hub:
        items.append(text(cx, cy + low / 2, hub, 10, fill=SOFT))
    items.append(polygon([(cx, cy - top - 2), (cx - 9, cy - top - 20), (cx + 9, cy - top - 20)], RUST, RUST, 1))
    items.append(text(cx, cy - top - 26, "ukazatel", 11, fill=RUST))
    return cy + top + 12


def prism(items: list[str], x: float, y: float, rings: list[dict], width: float = 64, face: float = 40) -> float:
    """
    A rod with rings of several faces threaded on it, seen from the side: of every ring the face turned to the
    reader is drawn large and the faces above and below it foreshortened, so that one sees what comes next when
    the ring is turned.

    Every ring is a dict: faces (the labels round the ring), front (index of the face turned to the reader),
    name (written under it), turns (True draws the arrow of turning), picked (True marks the front face).
    """
    middle = y + face * 1.6
    items.append(f'<rect x="{x - 26:.1f}" y="{middle - 7:.1f}" width="{len(rings) * (width + 10) + 42:.1f}" height="14" fill="{WOOD}" stroke="{SOFT}" stroke-width="1"/>')
    for n, ring in enumerate(rings):
        left = x + n * (width + 10)
        faces = ring["faces"]
        front = ring.get("front", 0)
        above, below = faces[(front - 1) % len(faces)], faces[(front + 1) % len(faces)]
        inset = width * 0.14
        thin = face * 0.55
        items.append(polygon([(left + inset, middle - face / 2 - thin), (left + width - inset, middle - face / 2 - thin), (left + width, middle - face / 2), (left, middle - face / 2)], "#e6e9ed", SOFT, 1))
        items.append(text(left + width / 2, middle - face / 2 - thin / 2 + 4, above, 10, fill=SOFT, mono=True))
        items.append(polygon([(left, middle + face / 2), (left + width, middle + face / 2), (left + width - inset, middle + face / 2 + thin), (left + inset, middle + face / 2 + thin)], "#d9dde2", SOFT, 1))
        items.append(text(left + width / 2, middle + face / 2 + thin / 2 + 4, below, 10, fill=SOFT, mono=True))
        items.append(f'<rect x="{left:.1f}" y="{middle - face / 2:.1f}" width="{width:.1f}" height="{face:.1f}" fill="{MARK if ring.get("picked", True) else "#ffffff"}" stroke="{INK}" stroke-width="1.6"/>')
        items.append(text(left + width / 2, middle + 6, faces[front], 16, weight="bold", mono=True))
        items.append(text(left + width / 2, middle + face / 2 + thin + 18, ring.get("name", ""), 11, fill=SOFT))
        items.append(text(left + width / 2, middle + face / 2 + thin + 32, f"{len(faces)} stran", 10, fill=SOFT))
        if ring.get("turns"):
            items.append(arrow(left + width + 4, middle + face / 2 + thin - 2, left + width + 4, middle - face / 2 - thin + 2))
    items.append(text(x - 30, middle + 4, "čte se", 11, "end", fill=RUST))
    items.append(arrow(x - 26, middle, x - 6, middle))
    return middle + face / 2 + face * 0.55 + 40


def slider(items: list[str], x: float, y: float, fixed: list[str], sliding: list[str], shift: int, picked: int | None = None, cell: float = 44, names: tuple[str, str] = ("pevný pásek", "posuvný pásek")) -> float:
    """
    A fixed strip and a strip sliding under it, shifted by a number of cells; the picked cell of the fixed strip
    and the cell of the sliding strip under it are marked.
    """
    for i, label in enumerate(fixed):
        items.append(f'<rect x="{x + i * cell:.1f}" y="{y:.1f}" width="{cell:.1f}" height="30" fill="{MARK if picked == i else BLUE}" stroke="{INK}" stroke-width="1"/>')
        items.append(text(x + i * cell + cell / 2, y + 20, label, 13, weight="bold" if picked == i else "normal", mono=True))
    for i, label in enumerate(sliding):
        at = (i + shift) % len(sliding)
        items.append(f'<rect x="{x + at * cell:.1f}" y="{y + 36:.1f}" width="{cell:.1f}" height="30" fill="{MARK if picked == at else GREEN}" stroke="{INK}" stroke-width="1"/>')
        items.append(text(x + at * cell + cell / 2, y + 56, label, 13, weight="bold" if picked == at else "normal", mono=True))
    items.append(text(x - 8, y + 20, names[0], 11, "end", fill=SOFT))
    items.append(text(x - 8, y + 56, names[1], 11, "end", fill=SOFT))
    items.append(arrow(x + 4, y + 82, x + 4 + min(shift, 4) * cell + 30, y + 82))
    items.append(text(x + 4 + min(shift, 4) * cell + 38, y + 86, f"posunuto o {shift}", 11, "start", fill=RUST))
    if picked is not None:
        items.append(arrow(x + picked * cell + cell / 2, y - 16, x + picked * cell + cell / 2, y - 2))
    return y + 96


def table(items: list[str], x: float, y: float, columns: list[str], rows: list[str], cells: list[list[str]], pick: tuple[int, int] | None = None, cell: tuple[float, float] = (70, 30), head: float = 90, corner: str = "") -> float:
    """
    A table with the head row and the head column; the picked row, column and cell are marked and arrows lead
    from the two heads to the cell.
    """
    w, h = cell
    items.append(text(x + head / 2, y + 20, corner, 11, fill=SOFT))
    for c, label in enumerate(columns):
        chosen = pick is not None and pick[1] == c
        items.append(f'<rect x="{x + head + c * w:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{MARK if chosen else GREEN}" stroke="{INK}" stroke-width="1"/>')
        items.append(text(x + head + c * w + w / 2, y + h * 0.68, label, 12, weight="bold", mono=True))
    for r, label in enumerate(rows):
        chosen = pick is not None and pick[0] == r
        top = y + (r + 1) * h
        items.append(f'<rect x="{x:.1f}" y="{top:.1f}" width="{head:.1f}" height="{h:.1f}" fill="{MARK if chosen else BLUE}" stroke="{INK}" stroke-width="1"/>')
        items.append(text(x + head / 2, top + h * 0.68, label, 12, weight="bold", mono=True))
        for c, value in enumerate(cells[r]):
            here = pick == (r, c)
            lane = pick is not None and (pick[0] == r or pick[1] == c)
            items.append(f'<rect x="{x + head + c * w:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{MARK if here else "#fff6e0" if lane else "#ffffff"}" stroke="{INK if here else SOFT}" stroke-width="{2.2 if here else 0.7}"/>')
            items.append(text(x + head + c * w + w / 2, top + h * 0.68, value, 13 if here else 12, weight="bold" if here else "normal", mono=True))
    if pick is not None:
        row_y = y + (pick[0] + 1) * h + h / 2
        column_x = x + head + pick[1] * w + w / 2
        items.append(arrow(x - 28, row_y, x - 4, row_y))
        items.append(arrow(column_x, y - 26, column_x, y - 3))
    return y + (len(rows) + 1) * h + 10


def main() -> None:
    items = [text(500, 28, "Díly pro obrázky strojů", 18, weight="bold")]
    bottom = wheel(
        items,
        170,
        230,
        [
            {"labels": list("ABCDEFGHILMNOPRSTU"), "inner": 120, "outer": 145, "fill": "#ffffff", "picked": 2, "size": 13},
            {"labels": ["ch", "qok", "d", "sh", "-", "ok", "o", "ot", "s", "qot", "k", "cth", "qo", "t", "yk", "yt", "y", "kch"], "inner": 80, "outer": 118, "fill": BLUE, "offset": 3, "picked": 5, "turns": True},
            {"labels": ["-", "e", "ee"], "inner": 52, "outer": 78, "fill": GREEN, "picked": 1},
        ],
        "osa",
    )
    prism(
        items,
        420,
        90,
        [
            {"faces": ["-", "o", "qo", "d", "y", "s"], "front": 2, "name": "začátek", "turns": True},
            {"faces": ["-", "ch", "sh"], "front": 0, "name": "lavice"},
            {"faces": ["-", "k", "t", "p", "cth", "ckh"], "front": 1, "name": "vysoký znak"},
            {"faces": ["-", "e", "ee"], "front": 1, "name": "počet e"},
            {"faces": ["-", "l", "n", "r", "s", "m"], "front": 3, "name": "koncový znak"},
            {"faces": ["y", "-"], "front": 1, "name": "y"},
        ],
    )
    slider(items, 470, 290, list("ABCDEFGHIL"), ["ol", "al", "ar", "ain", "y", "dy", "ey", "edy", "or", "am"], 3, picked=4)
    table(items, 420, bottom + 60, ["-al", "-ar", "-ain", "-ol", "-y"], ["k-", "t-", "ch-"], [["kal", "kar", "kain", "kol", "ky"], ["tal", "tar", "tain", "tol", "ty"], ["chal", "char", "chain", "chol", "chy"]], pick=(1, 2), corner="jádro \\ konc.")
    out = Path("images/stroje")
    out.mkdir(parents=True, exist_ok=True)
    (out / "dily_ukazka.svg").write_text(svg(1000, int(bottom + 230), items), encoding="utf-8")


if __name__ == "__main__":
    main()
