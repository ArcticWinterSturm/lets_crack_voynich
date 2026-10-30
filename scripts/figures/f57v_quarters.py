"""
The quarters of the wheel of f57v, for the chapter on the graphic relations of the wheel in
remotefox_analyza_kola.md.

Four kinds of picture. The scan with the transliteration and the four bounds of the quarters drawn as
lines from the hub to the rim (f57v_kolo_ctvrtiny.jpg). The start of the rings straightened and enlarged,
with the strokes the scribe drew across the bands there pointed at (f57v_zacatek_cary.jpg). Every quarter
cut out and straightened into rows of text, one picture a quarter (f57v_ctvrtina_N.jpg): angle runs to the
right, the outer rings stand above the inner ones, and what stands on one ray of the wheel stands one above
the other. And the scan with a spoke through every sign of the row of seventeen, from ring 4 out to ring 1
(f57v_kolo_loukote.jpg), with tables of what every spoke crosses in the rings of text. Last, the scan with
a line from the centre through every inscription of the centre written along a ray, out to the rim
(f57v_kolo_cary_z_napisu.jpg; a suggestion of Indy), and a table of what the lines cross; and the lines
that do pass through the same sign of the row in all four quarters and through the inscriptions at once
(f57v_kolo_cary_jednim_znakem.jpg). And a line from the centre to every sign v of the wheel
(f57v_kolo_cary_do_v.jpg), with a table of their angles; the same for every sign written by a number
that stands only on the wheel (f57v_kolo_cary_do_169.jpg and so on). And the centre drawn as a graph of transitions
between the four quarters, as RemoteFox reads it (f57v_prechodovy_graf.svg), with its table.

Bounds    A quarter is one repetition of the row of seventeen in ring 2. Its bound is the middle of the gap
          between the last sign of one repetition and the first sign of the next.
Angles    From data/f57v_prstence.tsv (the ink of every item, measured on the scan; 0 degrees at the top,
          clockwise). Readings as RemoteFox reads the wheel, from f57v_reading.py.
Scale     The straightened pictures have one scale of angle for all rings, the natural one at ring 2; ring 1
          comes out narrower than on the scan and rings 3 and 4 wider.
Strokes   STROKES: both ends of every stroke drawn across a band at the start of the rings (angle, distance
          from the centre), read off the straightened scan by eye. One straight line is fitted through the
          six ends; it does not pass through the centre of the wheel. In the picture of the quarters the
          first bound follows this line across the rings (DRAWN_INK) and the computed ray only from the hub
          to ring 4.
Rays      For every inscription written along a ray two lines are drawn. Solid: from the centre of the
          wheel through the middle of the ink of the inscription. Dashed: the axis of the ink itself, which
          need not pass through the centre. The ink is what is darker than the parchment by DARKER in a
          corridor of CORRIDOR points to each side of the chord between the first and the last point of
          CENTRE_INK; the axis is the main direction of that ink, fitted TRIMS times over on the ink within
          TRIM points of the line, so that the loop of a tall sign or a bit of the rosette caught in the
          corridor does not turn it. A short word gives its axis to a few degrees only.
One sign  For every place of the row four lines are laid, one a quarter: from the middle of the sign at that
          place through the middle of the ink of the inscription of that quarter. The point nearest to all
          four (least squares) and how far each line passes from it say whether the four lines meet. The
          picture shows the place where they meet best.
Sign v    The angle of a v that stands in an item of more signs (169v, vs, vo) is taken in proportion to
          its place among the signs of the item, so it is approximate; a v that is an item of its own has
          the middle of its ink. Two signs count as standing on one ray, or on one line through the centre,
          when their angles differ from that by ON_ONE_LINE degrees at most.
Graph     The reading of RemoteFox: the four figures of the centre are four states, one a quarter, and the
          eight inscriptions are the transitions. An inscription written along the circle lies on a bound
          and leads from either quarter beside that bound to the other. An inscription written along a ray
          lies in one quarter and leads from it to the opposite quarter. Which bound and which quarter is
          taken from the angles (f57v_drawing.ALONG, the middle of the ink of the rays).
Crossing  A spoke crosses an item when the middle of the sign of the row lies between the start and the end
          of the ink of the item.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_quarters.py > f57v_quarters_run.txt
"""

from __future__ import annotations

import re
import math
import numpy as np
import f57v_drawing
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from f57v_reading import RED
from f57v_reading import Item
from f57v_reading import DOUBT
from f57v_reading import CENTRE
from f57v_reading import joined
from f57v_reading import doubted
from f57v_reading import NUMBERED
from figures.theory_page_figures import at
from figures import f57v_turntable as wheel
from figures.theory_page_figures import ROW
from figures.theory_page_figures import MONO
from figures.theory_page_figures import WIDE
from figures.theory_page_figures import code
from figures.theory_page_figures import RINGS
from figures.theory_page_figures import FOLDER
from figures.theory_page_figures import LABELS
from figures.theory_page_figures import middle
from figures.theory_page_figures import single
from figures.theory_page_figures import OUTSIDE
from figures.theory_page_figures import RING_INK
from figures.theory_page_figures import WORD_INK
from figures.theory_page_figures import overlaid
from figures.theory_page_figures import CENTRE_INK
from figures.theory_page_figures import MARKED_INK
from figures.theory_page_figures import OUTSIDE_ANGLE

INNERMOST = 500
OUTERMOST = 1320
PER_DEGREE = 16
LEAD = 7
TAIL = 3
SCALE_ROOM = 34
LETTER = 26
HUB = 130
RIM = 1250
NUMERAL_AT = 1282
BOUND_INK = "#111111"
QUARTER_INKS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6")
SPOKE = (505, 1185)
START_VIEW = (285, 40)
START_ZOOM = 1.5
STROKES = {"prstenec1": ((307.3, 1175), (306.8, 1070)), "prstenec2": ((304.05, 970), (304.05, 880)), "prstenec3": ((303.0, 790), (301.3, 690))}
DRAWN_INK = "#e6007e"
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
CENTRE_REACH = 420
CORRIDOR = 30
MARGIN = 8
DARKER = 38
TRIM = 12
TRIMS = 3
V_INKS = {"řada sedmnácti": "#e6007e", "u znaku 169": "#7b1fa2", "značka": "#00a651"}
ON_ONE_LINE = 3
ONLY_HERE = ("171", "169", "170", "172")
GRAPH_SIDE = 900
GRAPH_REACH = 300
NODE = 64
APART = 20
EDGE_INK = "#444444"


def main() -> None:
    items = joined(wheel.ring_items())
    scan = Image.open(wheel.SCAN).convert("RGB")
    row = items["prstenec2"]
    gaps = gaps_between_repetitions(row)
    bounds = [(end + ((start - end) % 360) / 2) % 360 for end, start in gaps]
    nearest, direction, off_line = line_through_strokes()

    overlaid(wheel_square(scan), items, bound_lines(bounds, nearest, direction)).save(FOLDER / "f57v_kolo_ctvrtiny.jpg", quality=88)
    start_of_rings(scan, items).save(FOLDER / "f57v_zacatek_cary.jpg", quality=90)
    for quarter in range(len(bounds)):
        straightened_quarter(scan, items, bounds, quarter).save(FOLDER / f"f57v_ctvrtina_{quarter + 1}.jpg", quality=90)
    overlaid(wheel_square(scan), items, spokes(row)).save(FOLDER / "f57v_kolo_loukote.jpg", quality=88)
    rays = ray_inscriptions(scan)
    overlaid(wheel_square(scan), items, ray_lines(rays, bounds)).save(FOLDER / "f57v_kolo_cary_z_napisu.jpg", quality=88)
    words = [middle_of_ink for _, middle_of_ink, _, _ in sorted(rays, key=lambda ray: (wheel_angle(ray[1]) - bounds[0]) % 360)]
    meetings = [lines_through_one_place(words, row, place) for place in range(ROW)]
    best = min(range(ROW), key=lambda place: meetings[place][1].max())
    overlaid(wheel_square(scan), items, lines_to_one_sign(meetings[best][0], row, best)).save(FOLDER / "f57v_kolo_cary_jednim_znakem.jpg", quality=88)
    steps = transitions(bounds, rays)
    (FOLDER / "f57v_prechodovy_graf.svg").write_text(transition_graph(steps))
    signs_v = places_of_sign(items, "v")
    overlaid(wheel_square(scan), items, lines_to_v(signs_v)).save(FOLDER / "f57v_kolo_cary_do_v.jpg", quality=88)
    only_here = {number: places_of_sign(items, f"@{number};") for number in ONLY_HERE}
    for number, found in only_here.items():
        overlaid(wheel_square(scan), items, lines_to_v(found)).save(FOLDER / f"f57v_kolo_cary_do_{number}.jpg", quality=88)

    print("### Hranice čtvrtin\n")
    print("| čtvrtina | mezera před prvním znakem řady | hranice | šířka čtvrtiny |")
    print("|---|---|---|---|")
    for quarter, ((end, start), bound) in enumerate(zip(gaps, bounds)):
        following = bounds[(quarter + 1) % len(bounds)]
        print(f"| {quarter + 1}. | {end:.1f}° až {start:.1f}° ({(start - end) % 360:.1f}°) | {bound:.1f}° | {(following - bound) % 360:.1f}° |")
    print()

    print("### Čára na začátku\n")
    print("| prstenec | přímka protíná střed pásu na | první položka za ní začíná na | o kolik za přímkou |")
    print("|---|---|---|---|")
    for name in RINGS:
        crossing = angle_on_line(nearest, direction, sum(RING_INK[name]) / 2)
        text, start, _ = min(items[name], key=lambda item: (item[1] - crossing) % 360)
        print(f"| {name[-1]} | {crossing:.1f}° | {start:.1f}° ({code(text)}) | {(start - crossing) % 360:.1f}° |")
    print(f"\nPřímka míjí střed kola o {math.hypot(*nearest):.0f} bodů skenu (nejblíž mu je na {wheel_angle(nearest):.0f}°) a běží směrem {wheel_angle(-direction):.1f}°; konce tahů leží od přímky " + ", ".join(f"{abs(off):.0f}" for off in off_line) + " bodů.")
    print("Směr jednotlivých tahů (od vnějšího konce k vnitřnímu): " + ", ".join(f"prstenec {name[-1]} {stroke_heading(stroke):.0f}°" for name, stroke in STROKES.items()) + ".\n")

    print("### Čáry ze středu skrz nápisy\n")
    print("| nápis | čára | úhel u nápisu | úhel na okraji | míjí střed o | řada | prstenec 1 | prstenec 3 | prstenec 4 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for reading, middle_of_ink, on_axis, axis in rays:
        outward = middle_of_ink / np.linalg.norm(middle_of_ink)
        for kind, nearest_point, toward in (("ze středu skrz střed slova", np.zeros(2), outward), ("osa slova", on_axis - axis * (on_axis @ axis), axis)):
            angles = {name: angle_on_line(nearest_point, toward, sum(RING_INK[name]) / 2) for name in RINGS}
            sign = crossed_item(row, angles["prstenec2"])
            in_row = f"{row.index(sign) % ROW + 1}. místo {row.index(sign) // ROW + 1}. čtvrtiny, {code(sign[0])}" if sign else "mezera"
            crossed = " | ".join(code(found[0]) if (found := crossed_item(items[name], angles[name])) else "mezera" for name in TEXT_RINGS)
            at_word = angle_on_line(nearest_point, toward, np.linalg.norm(middle_of_ink))
            print(f"| {code(reading)} | {kind} | {at_word:.1f}° | {angle_on_line(nearest_point, toward, RIM):.1f}° | {np.linalg.norm(nearest_point):.0f} | {in_row} | {crossed} |")
    print()

    print("### Čáry od stejného místa řady skrz nápisy\n")
    print("| místo | znak | společný bod: bodů od středu, směr | čáry ho míjejí o (bodů skenu, 1. až 4. čtvrtina) | úhly mezi sousedními čarami |")
    print("|---|---|---|---|---|")
    for place, (meeting, misses, headings) in enumerate(meetings):
        between = ", ".join(f"{(headings[(quarter + 1) % len(headings)] - headings[quarter]) % 360:.0f}°" for quarter in range(len(headings)))
        print(f"| {place + 1} | {code(row[place][0])} | {np.linalg.norm(meeting):.0f}, {wheel_angle(meeting):.0f}° | " + ", ".join(f"{miss:.0f}" for miss in misses) + f" | {between} |")
    print(f"\nNejlíp se čáry scházejí u místa {best + 1} ({code(row[best][0])}).\n")

    print("### Přímky dvojicí protějších nápisů\n")
    print("| přímka | konec v 1. nebo 2. čtvrtině | konec ve 3. nebo 4. čtvrtině |")
    print("|---|---|---|")
    directions = [words[quarter + 2] - words[quarter] for quarter in range(2)]
    for quarter, direction in enumerate(directions):
        ends = []
        for word, toward in ((words[quarter], -direction), (words[quarter + 2], direction)):
            toward = toward / np.linalg.norm(toward)
            angle = angle_on_line(word - toward * (word @ toward), toward, sum(RING_INK["prstenec2"]) / 2)
            sign = min(row, key=lambda item: abs((angle - middle(item) + 180) % 360 - 180))
            ends.append(f"{angle:.1f}°, nejblíž {row.index(sign) % ROW + 1}. místo {row.index(sign) // ROW + 1}. čtvrtiny {code(sign[0])} ({(angle - middle(sign) + 180) % 360 - 180:+.1f}°)")
        print(f"| nápisy {quarter + 1}. a {quarter + 3}. čtvrtiny | {ends[0]} | {ends[1]} |")
    angle, crossing = cross_through(words)
    print(f"\nPřímky svírají {angle:.1f}° a kříží se {np.linalg.norm(crossing):.0f} bodů od středu kola směrem {wheel_angle(crossing):.0f}°.\n")

    print("### Přímky protějšími stejnými znaky řady\n")
    print("| místo | znak | úhel mezi přímkami | kříží se: bodů od středu, směr |")
    print("|---|---|---|---|")
    for place in range(ROW):
        angle, crossing = cross_through([from_centre(middle(row[quarter * ROW + place]), sum(RING_INK["prstenec2"]) / 2) for quarter in range(len(bounds))])
        print(f"| {place + 1} | {code(row[place][0])} | {angle:.1f}° | {np.linalg.norm(crossing):.0f}, {wheel_angle(crossing):.0f}° |")
    print()

    print("### Přechodový graf\n")
    print("| ze čtvrtiny | nápis | do čtvrtiny | jak je nápis psaný |")
    print("|---|---|---|---|")
    for source, reading, target, kind in steps:
        print(f"| {source + 1} | {code(reading)} | {target + 1} | {kind} |")
    print()
    print("| nápis | jak je psaný | kde leží | od hranice |")
    print("|---|---|---|---|")
    for inscription, start, end, _ in f57v_drawing.ALONG:
        bound = next(bound for bound in bounds if (bound - start) % 360 <= (end - start) % 360)
        print(f"| {code(CENTRE.get(inscription, inscription))} | obloukem | {start}° až {end}° | hranice {bound:.1f}° leží uvnitř, {(bound - start) % 360:.0f}° od začátku nápisu |")
    for reading, middle_of_ink, _, _ in rays:
        angle = wheel_angle(middle_of_ink)
        print(f"| {code(reading)} | paprskem | {angle:.1f}° | {(angle - bounds[quarter_at(angle, bounds)]) % 360:.1f}° za hranicí své čtvrtiny |")
    print()

    print("### Čáry ze středu do každého v\n")
    print("| č. | prstenec | položka | co to je | úhel |")
    print("|---|---|---|---|---|")
    for number, (name, item, kind, angle) in enumerate(signs_v):
        print(f"| {number + 1} | {name[-1]} | {code(item)} | {kind} | {angle:.1f}° |")
    pairs = [(first, second, (signs_v[second][3] - signs_v[first][3]) % 360) for first in range(len(signs_v)) for second in range(first + 1, len(signs_v))]
    one_ray = [f"{first + 1} a {second + 1} ({min(turn, 360 - turn):.1f}°)" for first, second, turn in pairs if min(turn, 360 - turn) <= ON_ONE_LINE]
    one_line = [f"{first + 1} a {second + 1} ({abs(turn - 180):.1f}° od přímky)" for first, second, turn in pairs if abs(turn - 180) <= ON_ONE_LINE]
    print("\nNa jednom paprsku: " + ("; ".join(one_ray) or "žádná dvojice") + ".")
    print("Na jedné přímce přes střed: " + ("; ".join(one_line) or "žádná dvojice") + ".\n")

    print("### Čáry ze středu do znaků psaných číslem\n")
    print("| znak | prstenec | položka | úhel | co leží na téže loukoti v řadě |")
    print("|---|---|---|---|---|")
    for number, found in only_here.items():
        for name, item, _, angle in found:
            above = crossed_item(row, angle) if name != "prstenec2" else None
            print(f"| {number} | {name[-1]} | {code(item)} | {angle:.1f}° | {code(above[0]) if above else '–'} |")
    print()

    print("### Co hranice protíná\n")
    print("| hranice | prstenec 1 | prstenec 3 | prstenec 4 |")
    print("|---|---|---|---|")
    for quarter, bound in enumerate(bounds):
        crossed = " | ".join(code(found[0]) if (found := crossed_item(items[name], bound)) else "mezera" for name in TEXT_RINGS)
        print(f"| před {quarter + 1}. čtvrtinou, {bound:.1f}° | {crossed} |")
    print()

    for quarter in range(len(bounds)):
        print(f"### Loukotě, {quarter + 1}. čtvrtina\n")
        print("| místo | znak řady | úhel | prstenec 1 | prstenec 3 | prstenec 4 |")
        print("|---|---|---|---|---|---|")
        for place in range(ROW):
            sign = row[quarter * ROW + place]
            crossed = " | ".join(code(found[0]) if (found := crossed_item(items[name], middle(sign))) else "·" for name in TEXT_RINGS)
            print(f"| {place + 1} | {code(sign[0])} | {middle(sign):.0f}° | {crossed} |")
        print()

    print("### Kolik loukotí na co padne\n")
    print("| prstenec | na značku | z toho na tentýž znak, jaký má řada | na slovo | do mezery |")
    print("|---|---|---|---|---|")
    for name in TEXT_RINGS:
        hit = [crossed_item(items[name], middle(sign)) for sign in row]
        marks = sum(1 for found in hit if found and is_mark(name, found[0]))
        words = sum(1 for found in hit if found and not is_mark(name, found[0]))
        same = [code(sign[0]) for sign, found in zip(row, hit) if found and found[0] == sign[0]]
        print(f"| {name[-1]} | {marks} | {len(same)} ({', '.join(same) or 'žádný'}) | {words} | {len(hit) - marks - words} |")

    again = []
    for name in TEXT_RINGS:
        for place in range(ROW):
            under = [found[0] for quarter in range(len(bounds)) if (found := crossed_item(items[name], middle(row[quarter * ROW + place])))]
            again += [f"místo {place + 1}, prstenec {name[-1]}: {code(text)}" for text in sorted(set(under)) if under.count(text) > 1]
    print("\nStejná položka pod stejným místem řady ve dvou nebo více čtvrtinách: " + ("; ".join(again) or "žádná"))


def gaps_between_repetitions(row: list[Item]) -> list[tuple[float, float]]:
    """
    For every repetition of the row of seventeen the gap before it: the end of the ink of the last sign of
    the repetition before and the start of the ink of its own first sign.
    """
    return [(row[quarter * ROW - 1][2], row[quarter * ROW][1]) for quarter in range(len(row) // ROW)]


def wheel_square(scan: Image.Image) -> Image.Image:
    cx, cy = wheel.CENTRE
    return scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER))


def line_through_strokes() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    The straight line that fits the ends of the drawn strokes best, in points of the scan from the centre of
    the wheel (x to the right, y down): the point of the line nearest to the centre, the direction of the
    line (from the centre outward) and how far every end lies off the line.
    """
    ends = np.array([from_centre(angle, radius) for stroke in STROKES.values() for angle, radius in stroke])
    mean = ends.mean(axis=0)
    direction = np.linalg.svd(ends - mean)[2][0]
    if direction @ mean < 0:
        direction = -direction

    return mean - direction * (mean @ direction), direction, (ends - mean) @ np.array([-direction[1], direction[0]])


def stroke_heading(stroke: tuple[tuple[float, float], tuple[float, float]]) -> float:
    """
    The direction of one stroke from its outer end to its inner end, as an angle of the wheel.
    """
    outer, inner = [from_centre(angle, radius) for angle, radius in stroke]
    return wheel_angle(inner - outer)


def angle_on_line(nearest: np.ndarray, outward: np.ndarray, radius: float) -> float:
    """
    The angle at which a line crosses the circle of the given radius, on the side its direction points to.
    The line is given by its point nearest to the centre and its direction.
    """
    return wheel_angle(nearest + outward * math.sqrt(radius**2 - nearest @ nearest))


def from_centre(angle: float, radius: float) -> np.ndarray:
    return np.array([radius * math.sin(math.radians(angle)), -radius * math.cos(math.radians(angle))])


def wheel_angle(vector: np.ndarray) -> float:
    return math.degrees(math.atan2(vector[0], -vector[1])) % 360


def bound_lines(bounds: list[float], nearest: np.ndarray, direction: np.ndarray) -> list[str]:
    """
    The four bounds of the quarters as lines from the hub to the rim, and the number of every quarter
    outside the wheel in the middle of it. The first bound is the computed ray only up to ring 4; across
    the rings it is the line through the strokes drawn there, in DRAWN_INK.
    """
    lines = [(at(HUB, bounds[0]), at(INNERMOST, bounds[0]), BOUND_INK), (at(INNERMOST, angle_on_line(nearest, direction, INNERMOST)), at(RIM, angle_on_line(nearest, direction, RIM)), DRAWN_INK)]
    lines += [(at(HUB, bound), at(RIM, bound), BOUND_INK) for bound in bounds[1:]]
    shapes = []
    for (x1, y1), (x2, y2), colour in lines:
        path = f'd="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke-linecap="round"'
        shapes += [f'<path {path} stroke="#ffffff" stroke-width="13" stroke-opacity="0.85"/>', f'<path {path} stroke="{colour}" stroke-width="6"/>']

    for quarter, bound in enumerate(bounds):
        following = bounds[(quarter + 1) % len(bounds)]
        x, y = at(NUMERAL_AT, bound + ((following - bound) % 360) / 2)
        numeral = f'<text x="{x:.1f}" y="{y:.1f}" dy="0.35em" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-weight="bold" font-size="76"'
        shapes += [f'{numeral} stroke="#ffffff" stroke-width="12" stroke-linejoin="round" fill="#ffffff">{quarter + 1}</text>', f'{numeral} fill="{BOUND_INK}">{quarter + 1}</text>']

    return shapes


def start_of_rings(scan: Image.Image, items: dict[str, list[Item]]) -> Image.Image:
    """
    The start of the rings straightened and enlarged, the readings written over the items, and a red arrow
    beside every stroke drawn across a band (STROKES).
    """
    first, span = START_VIEW
    sheet, pen = sheet_with_readings(scan, items, first, span, START_ZOOM)
    for (upper_angle, upper), (lower_angle, lower) in STROKES.values():
        x = across((upper_angle + lower_angle) / 2 + 0.9, first, START_ZOOM)
        y = down((upper + lower) / 2, START_ZOOM)
        pen.polygon(((x, y), (x + 30, y - 13), (x + 30, y + 13)), fill=MARKED_INK, outline="#ffffff")

    return sheet


def straightened_quarter(scan: Image.Image, items: dict[str, list[Item]], bounds: list[float], quarter: int) -> Image.Image:
    """
    One quarter of the wheel straightened into rows of text, from LEAD degrees before its bound to TAIL
    degrees past the next one, with the readings written over the items and both bounds drawn as lines.
    """
    first = bounds[quarter] - LEAD
    following = bounds[(quarter + 1) % len(bounds)]
    span = (following + TAIL - first) % 360
    sheet, pen = sheet_with_readings(scan, items, first, span, 1)
    for bound in (bounds[quarter], following):
        x = across(bound, first, 1)
        pen.line((x, SCALE_ROOM, x, sheet.height), fill=BOUND_INK, width=2)

    return sheet


def sheet_with_readings(scan: Image.Image, items: dict[str, list[Item]], first: float, span: float, zoom: float) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    """
    The straightened band on a white sheet with a scale of degrees over it and the reading of every item
    written just above its ink: single marks red, words blue, numbered signs in their own colour, a green
    question mark after a reading that is doubted.
    """
    band = straightened(scan, first, span, zoom)
    sheet = Image.new("RGB", (band.width, SCALE_ROOM + band.height), "#ffffff")
    sheet.paste(band, (0, SCALE_ROOM))
    pen = ImageDraw.Draw(sheet)
    small = ImageFont.truetype(MONO, 17)
    for degree in range(int(first // 10 + 1) * 10, int(first + span) + 1, 10):
        x = across(degree, first, zoom)
        pen.line((x, SCALE_ROOM - 8, x, SCALE_ROOM), fill="#666666", width=2)
        pen.text((x, SCALE_ROOM - 20), f"{degree % 360}°", fill="#666666", font=small, anchor="mm")

    written = [(name, text, start, end, LABELS[name]) for name in RINGS for text, start, end in items[name]]
    written.append(("outside", wheel.OUTSIDE[0], OUTSIDE_ANGLE - 5, OUTSIDE_ANGLE + 5, OUTSIDE))
    for name, text, start, end, radius in written:
        ink = (end - start) % 360
        where = (start + ink / 2 - first) % 360
        if not 0 < where < span:
            continue

        shown = code(text).strip("`")
        size = min(LETTER * zoom, (ink * PER_DEGREE * zoom + 14) / (WIDE * len(shown)))
        colour = NUMBERED if "@" in text else MARKED_INK if is_mark(name, text) else WORD_INK
        font = ImageFont.truetype(MONO, round(size))
        pen.text((across(first + where, first, zoom), down(radius, zoom)), shown, fill=colour, font=font, anchor="ms", stroke_width=3, stroke_fill="#ffffff")
        if name != "outside" and doubted(name, (text, start, end)):
            pen.text((across(first + where, first, zoom) + font.getlength(shown) / 2 + 3, down(radius, zoom)), "?", fill=DOUBT, font=font, anchor="ls", stroke_width=3, stroke_fill="#ffffff")

    return sheet, pen


def straightened(scan: Image.Image, first: float, span: float, zoom: float) -> Image.Image:
    """
    The band of the wheel between INNERMOST and OUTERMOST points from the centre, from the angle `first` over
    `span` degrees clockwise, straightened: the angle runs to the right, the rim is at the top. What lies
    off the scan is left white.
    """
    pixels = np.asarray(scan)
    cx, cy = wheel.CENTRE
    wide, tall = round(span * PER_DEGREE * zoom), round((OUTERMOST - INNERMOST) * zoom)
    angle = np.radians(first + span * (np.arange(wide) + 0.5) / wide)[None, :]
    radius = (OUTERMOST - (OUTERMOST - INNERMOST) * (np.arange(tall) + 0.5) / tall)[:, None]
    column = np.rint(cx + radius * np.sin(angle)).astype(int)
    line = np.rint(cy - radius * np.cos(angle)).astype(int)
    on_scan = (column >= 0) & (column < pixels.shape[1]) & (line >= 0) & (line < pixels.shape[0])
    band = np.full((tall, wide, 3), 255, dtype=np.uint8)
    band[on_scan] = pixels[line[on_scan], column[on_scan]]
    return Image.fromarray(band)


def across(angle: float, first: float, zoom: float) -> float:
    return ((angle - first) % 360) * PER_DEGREE * zoom


def down(radius: float, zoom: float) -> float:
    return SCALE_ROOM + (OUTERMOST - radius) * zoom


def spokes(row: list[Item]) -> list[str]:
    """
    A spoke through the middle of every sign of the row of seventeen, from ring 4 out to ring 1, in the
    colour of its quarter; it is left out over the ink of the row itself.
    """
    inner, outer = RING_INK["prstenec2"]
    shapes = []
    for number, sign in enumerate(row):
        for near, far in ((SPOKE[0], inner - 12), (outer + 12, SPOKE[1])):
            (x1, y1), (x2, y2) = at(near, middle(sign)), at(far, middle(sign))
            shapes.append(f'<path d="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke="{QUARTER_INKS[number // ROW]}" stroke-width="4" stroke-opacity="0.8"/>')

    return shapes


def ray_inscriptions(scan: Image.Image) -> list[tuple[str, np.ndarray, np.ndarray, np.ndarray]]:
    """
    For every inscription of the centre written along a ray: its reading, the middle of its ink, a point on
    the axis of its ink and the direction of that axis (from the centre outward); all in points of the scan
    from the centre of the wheel.
    """
    cx, cy = wheel.CENTRE
    lines, columns = np.mgrid[cy - CENTRE_REACH : cy + CENTRE_REACH, cx - CENTRE_REACH : cx + CENTRE_REACH]
    x, y = columns - cx, lines - cy
    shade = np.asarray(scan.convert("L")).astype(float)[cy - CENTRE_REACH : cy + CENTRE_REACH, cx - CENTRE_REACH : cx + CENTRE_REACH]
    along_rays = {text for text, *_ in f57v_drawing.RAYS}
    found = []
    for text, ink, _, _ in CENTRE_INK:
        if text not in along_rays:
            continue

        first, last = from_centre(*ink[0]), from_centre(*ink[-1])
        chord = (last - first) / np.linalg.norm(last - first)
        along = (x - first[0]) * chord[0] + (y - first[1]) * chord[1]
        aside = (y - first[1]) * chord[0] - (x - first[0]) * chord[1]
        corridor = (along > -MARGIN) & (along < np.linalg.norm(last - first) + MARGIN) & (np.abs(aside) < CORRIDOR)
        dark = corridor & (shade < np.median(shade[corridor]) - DARKER)
        points = np.stack([x[dark], y[dark]], axis=1).astype(float)
        kept = points
        for _ in range(TRIMS):
            on_axis = kept.mean(axis=0)
            axis = np.linalg.svd(kept - on_axis, full_matrices=False)[2][0]
            kept = points[np.abs((points - on_axis) @ np.array([-axis[1], axis[0]])) < TRIM]

        found.append((CENTRE.get(text, text), points.mean(axis=0), on_axis, axis if axis @ on_axis > 0 else -axis))

    return found


def ray_lines(rays: list[tuple[str, np.ndarray, np.ndarray, np.ndarray]], bounds: list[float]) -> list[str]:
    """
    Two lines for every inscription written along a ray, in the colour of the quarter it lies in: solid from
    the centre of the wheel through the middle of its ink to the rim, dashed along the axis of its ink from
    where that axis comes nearest to the centre to the rim.
    """
    shapes = []
    for _, middle_of_ink, on_axis, axis in rays:
        colour = QUARTER_INKS[quarter_at(wheel_angle(middle_of_ink), bounds)]
        nearest = on_axis - axis * (on_axis @ axis)
        (x1, y1), (x2, y2) = at(0, 0), at(RIM, wheel_angle(middle_of_ink))
        solid = f'd="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke-linecap="round"'
        (x3, y3), (x4, y4) = at(float(np.linalg.norm(nearest)), wheel_angle(nearest)), at(RIM, angle_on_line(nearest, axis, RIM))
        dashed = f'd="M {x3:.1f} {y3:.1f} L {x4:.1f} {y4:.1f}" fill="none"'
        shapes += [f'<path {solid} stroke="#ffffff" stroke-width="12" stroke-opacity="0.85"/>', f'<path {solid} stroke="{colour}" stroke-width="6"/>']
        shapes += [f'<path {dashed} stroke="#ffffff" stroke-width="9" stroke-opacity="0.85"/>', f'<path {dashed} stroke="{colour}" stroke-width="4" stroke-dasharray="22 14"/>']

    return shapes


def cross_through(points: list[np.ndarray]) -> tuple[float, np.ndarray]:
    """
    Two straight lines through four points given in the order of the quarters, one through the first and the
    third, one through the second and the fourth: the angle between them and where they cross.
    """
    first, second = points[2] - points[0], points[3] - points[1]
    cosine = abs(first @ second) / (np.linalg.norm(first) * np.linalg.norm(second))
    along = np.linalg.solve(np.array([first, -second]).T, points[1] - points[0])
    return math.degrees(math.acos(cosine)), points[0] + along[0] * first


def lines_through_one_place(words: list[np.ndarray], row: list[Item], place: int) -> tuple[np.ndarray, np.ndarray, list[float]]:
    """
    Four lines, one a quarter: from the sign at the given place of the row through the middle of the ink of
    the inscription of that quarter (`words`, in the order of the quarters). Returned are the point nearest
    to all four lines, how far each line passes from it, and the direction of each line from the inscription
    to the sign.
    """
    normals, offsets, headings = [], [], []
    for quarter, word in enumerate(words):
        sign = from_centre(middle(row[quarter * ROW + place]), sum(RING_INK["prstenec2"]) / 2)
        along = (sign - word) / np.linalg.norm(sign - word)
        normals.append((-along[1], along[0]))
        offsets.append(-along[1] * word[0] + along[0] * word[1])
        headings.append(wheel_angle(along))

    meeting = np.linalg.lstsq(np.array(normals), np.array(offsets), rcond=None)[0]
    return meeting, np.abs(np.array(normals) @ meeting - np.array(offsets)), headings


def lines_to_one_sign(meeting: np.ndarray, row: list[Item], place: int) -> list[str]:
    """
    The lines from the point where they meet through the sign at one place of the row in every quarter, out
    to the rim, each in the colour of its quarter; a ring round every such sign and a dot at the meeting
    point.
    """
    shapes = []
    for quarter, colour in enumerate(QUARTER_INKS):
        sign = from_centre(middle(row[quarter * ROW + place]), sum(RING_INK["prstenec2"]) / 2)
        toward = (sign - meeting) / np.linalg.norm(sign - meeting)
        end = meeting + toward * (-(meeting @ toward) + math.sqrt((meeting @ toward) ** 2 - meeting @ meeting + RIM**2))
        path = f'd="M {wheel.OUTER + meeting[0]:.1f} {wheel.OUTER + meeting[1]:.1f} L {wheel.OUTER + end[0]:.1f} {wheel.OUTER + end[1]:.1f}" fill="none" stroke-linecap="round"'
        shapes += [f'<path {path} stroke="#ffffff" stroke-width="12" stroke-opacity="0.85"/>', f'<path {path} stroke="{colour}" stroke-width="6"/>']
        shapes.append(f'<circle cx="{wheel.OUTER + sign[0]:.1f}" cy="{wheel.OUTER + sign[1]:.1f}" r="42" fill="none" stroke="{colour}" stroke-width="7"/>')

    shapes.append(f'<circle cx="{wheel.OUTER + meeting[0]:.1f}" cy="{wheel.OUTER + meeting[1]:.1f}" r="11" fill="{BOUND_INK}" stroke="#ffffff" stroke-width="4"/>')
    return shapes


def transitions(bounds: list[float], rays: list[tuple[str, np.ndarray, np.ndarray, np.ndarray]]) -> list[tuple[int, str, int, str]]:
    """
    The centre read as a graph of transitions between the quarters: the quarter left, the inscription, the
    quarter entered and how the inscription is written; quarters counted from 0.
    """
    found = []
    for text, start, end, _ in f57v_drawing.ALONG:
        after = next(quarter for quarter, bound in enumerate(bounds) if (bound - start) % 360 <= (end - start) % 360)
        before = (after - 1) % len(bounds)
        found += [(before, CENTRE.get(text, text), after, "obloukem"), (after, CENTRE.get(text, text), before, "obloukem")]

    for reading, middle_of_ink, _, _ in rays:
        quarter = quarter_at(wheel_angle(middle_of_ink), bounds)
        found.append((quarter, reading, (quarter + 2) % len(bounds), "paprskem"))

    return sorted(found, key=lambda step: (step[0], step[2]))


def transition_graph(steps: list[tuple[int, str, int, str]]) -> str:
    """
    The graph of transitions as a drawing: the four quarters as nodes laid out as on the wheel (1 at the top,
    then clockwise); a grey line with an arrow at both ends for an inscription written along the circle, a
    line in the colour of the quarter left, with one arrow, for an inscription written along a ray.
    """
    middle_of_sheet = GRAPH_SIDE / 2
    spots = [np.array(spot) for spot in ((middle_of_sheet, middle_of_sheet - GRAPH_REACH), (middle_of_sheet + GRAPH_REACH, middle_of_sheet), (middle_of_sheet, middle_of_sheet + GRAPH_REACH), (middle_of_sheet - GRAPH_REACH, middle_of_sheet))]
    lettering = 'font-family="DejaVu Sans Mono, monospace" font-weight="bold" font-size="27"'
    shapes = [f'<rect width="{GRAPH_SIDE}" height="{GRAPH_SIDE}" fill="#ffffff"/>']
    for source, reading, target, kind in steps:
        heading = (spots[target] - spots[source]) / np.linalg.norm(spots[target] - spots[source])
        aside = np.array([-heading[1], heading[0]])
        if kind == "obloukem":
            if target != (source + 1) % len(spots):
                continue

            start, end = spots[source] + heading * (NODE + 4), spots[target] - heading * (NODE + 4)
            shapes += [arrow(end, start, EDGE_INK), arrow(start, end, EDGE_INK)]
            label = (start + end) / 2 + ((start + end) / 2 - middle_of_sheet) / np.linalg.norm((start + end) / 2 - middle_of_sheet) * 26
            anchor = "start" if label[0] > middle_of_sheet else "end"
            shapes.append(f'<text x="{label[0]:.0f}" y="{label[1] + (22 if label[1] > middle_of_sheet else 0):.0f}" text-anchor="{anchor}" fill="{EDGE_INK}" {lettering}>{reading}</text>')
            continue

        reach = math.sqrt(NODE**2 - APART**2) + 4
        start, end = spots[source] + aside * APART + heading * reach, spots[target] + aside * APART - heading * reach
        shapes.append(arrow(start, end, QUARTER_INKS[source]))
        label = start + (end - start) * 0.24 + aside * 16
        if abs(heading[0]) > abs(heading[1]):
            shapes.append(f'<text x="{label[0]:.0f}" y="{label[1] + (20 if aside[1] > 0 else 0):.0f}" text-anchor="middle" fill="{QUARTER_INKS[source]}" {lettering}>{reading}</text>')
        else:
            shapes.append(f'<text x="{label[0]:.0f}" y="{label[1] + 9:.0f}" text-anchor="{"start" if aside[0] > 0 else "end"}" fill="{QUARTER_INKS[source]}" {lettering}>{reading}</text>')

    for quarter, (x, y) in enumerate(spots):
        shapes.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{NODE}" fill="{QUARTER_INKS[quarter]}" fill-opacity="0.16" stroke="{QUARTER_INKS[quarter]}" stroke-width="6"/>')
        shapes.append(f'<text x="{x:.0f}" y="{y + 20:.0f}" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-weight="bold" font-size="58" fill="#111111">{quarter + 1}</text>')

    notes = ("šedá čára: nápis psaný obloukem, vede oběma směry", "barevná čára: nápis psaný paprskem, vede jedním směrem")
    shapes += [f'<text x="24" y="{GRAPH_SIDE - 50 + 28 * number}" font-family="DejaVu Sans, sans-serif" font-size="19" fill="#333333">{note}</text>' for number, note in enumerate(notes)]
    shown = round(GRAPH_SIDE * 0.6)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{shown}" height="{shown}" viewBox="0 0 {GRAPH_SIDE} {GRAPH_SIDE}">'
        + "".join(shapes)
        + "</svg>"
    )


def arrow(start: np.ndarray, end: np.ndarray, colour: str) -> str:
    heading = (end - start) / np.linalg.norm(end - start)
    aside = np.array([-heading[1], heading[0]])
    back = end - heading * 24
    head = " ".join(f"{x:.1f},{y:.1f}" for x, y in (end, back + aside * 10, back - aside * 10))
    return f'<path d="M {start[0]:.1f} {start[1]:.1f} L {back[0]:.1f} {back[1]:.1f}" fill="none" stroke="{colour}" stroke-width="5"/><polygon points="{head}" fill="{colour}"/>'


def places_of_sign(items: dict[str, list[Item]], sign: str) -> list[tuple[str, str, str, float]]:
    """
    Every place where one sign stands on the wheel: its ring, the item it stands in, what kind of place that
    is (the row of seventeen, a v beside the sign 169, a mark outside the row) and its angle.
    """
    found = []
    for name in RINGS:
        for item, start, end in items[name]:
            signs = re.findall(r"@\d+;|.", item)
            if sign not in signs:
                continue

            kind = "u znaku 169" if sign == "v" and "@169;" in signs else "řada sedmnácti" if name == "prstenec2" else "značka"
            found.append((name, item, kind, (start + ((end - start) % 360) * (signs.index(sign) + 0.5) / len(signs)) % 360))

    return found


def lines_to_v(signs_v: list[tuple[str, str, str, float]]) -> list[str]:
    """
    A line from the centre of the wheel to every sign v, ending at a ring drawn round the sign, in the
    colour of the kind of place (V_INKS).
    """
    shapes = []
    for name, _, kind, angle in signs_v:
        radius = sum(RING_INK[name]) / 2
        (x1, y1), (x2, y2), (x3, y3) = at(0, 0), at(radius - 44, angle), at(radius, angle)
        path = f'd="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke-linecap="round"'
        shapes += [f'<path {path} stroke="#ffffff" stroke-width="11" stroke-opacity="0.85"/>', f'<path {path} stroke="{V_INKS[kind]}" stroke-width="5"/>']
        shapes.append(f'<circle cx="{x3:.1f}" cy="{y3:.1f}" r="44" fill="none" stroke="{V_INKS[kind]}" stroke-width="7"/>')

    return shapes


def quarter_at(angle: float, bounds: list[float]) -> int:
    return min(range(len(bounds)), key=lambda quarter: (angle - bounds[quarter]) % 360)


def crossed_item(ring: list[Item], angle: float) -> Item | None:
    for item in ring:
        if (angle - item[1]) % 360 <= (item[2] - item[1]) % 360:
            return item

    return None


def is_mark(name: str, text: str) -> bool:
    return single(text) or (name, text) in RED


if __name__ == "__main__":
    main()
