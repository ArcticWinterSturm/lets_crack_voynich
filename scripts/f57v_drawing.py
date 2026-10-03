"""
A clean drawing of f57v with the writing transliterated into Latin letters (EVA), every word at the angle and in
the ring where it stands on the scan.

The angles come from data/f57v_prstence.tsv (measured on the scan, 0 degrees at the top, clockwise) and the radii
of the eight circles from docs/pozorovani/f57v_kotouc.md. Single glyphs are marked yellow, the series of seventeen
in the second ring is numbered 1 to 17 in every quarter, the eight inscriptions round the centre stand where
they were measured (four along the circle, four along a ray), rare glyphs that the transliteration cannot write with a
letter are shown by their number in angle brackets.

Run from the project root: PYTHONPATH=scripts uv run python scripts/f57v_drawing.py
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from figure_parts import svg
from figure_parts import text
from figure_parts import polar

CIRCLES = (514, 601, 677, 783, 871, 971, 1069, 1180)
BANDS = {1: (1069, 1180), 2: (871, 971), 3: (677, 783), 4: (514, 601)}
FIGURES = ((12, "postava"), (93, "postava"), (182, "postava"), (270, "postava"))
ALONG = (("otodaram", 43, 72, 462), ("oparairdly", 124, 156, 450), ("olkeedal", 196, 226, 390), ("otardaly", 255, 306, 245))
RAYS = (("ara?arar", 57, 126, 337), ("okeely", 135, 105, 235), ("ocfhor okear", 224, 100, 356), ("arkaldy", 334, 119, 262))
SCALE = 0.44
CENTRE = 560
RUST = "#b3541e"
SOFT = "#6b7785"


def main() -> None:
    rows = list(csv.DictReader(Path("data/f57v_prstence.tsv").open(encoding="utf-8"), delimiter="\t"))
    items = [text(CENTRE, 26, "f57v: nákres s přepisem do latinky", 19, weight="bold")]
    for radius in CIRCLES:
        items.append(f'<circle cx="{CENTRE}" cy="{CENTRE + 20}" r="{radius * SCALE:.1f}" fill="none" stroke="{SOFT}" stroke-width="0.8"/>')
    for ring, (inner, outer) in BANDS.items():
        x, y = polar(CENTRE, CENTRE + 20, (inner + outer) / 2 * SCALE, 300)
        items.append(text(x, y, f"{ring}. prstenec", 9, fill=SOFT, turn=300))
    place = 0
    for row in rows:
        ring = int(row["prstenec"])
        start, end = float(row["uhel_zacatku"]), float(row["uhel_konce"])
        if end < start:
            end += 360
        middle = ((start + end) / 2) % 360
        inner, outer = BANDS[ring]
        radius = (inner + outer) / 2 * SCALE
        label = re.sub(r"@(\d+);", r"‹\1›", row["text"])
        single = len(re.sub(r"‹\d+›", "X", label)) == 1 or label in ("sh", "ch")
        x, y = polar(CENTRE, CENTRE + 20, radius, middle)
        turn = middle if not 90 < middle < 270 else middle + 180
        if ring == 2:
            place = place % 17 + 1
            if place == 1:
                a, b = polar(CENTRE, CENTRE + 20, inner * SCALE - 4, start - 0.8), polar(CENTRE, CENTRE + 20, outer * SCALE + 4, start - 0.8)
                items.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{RUST}" stroke-width="2.5"/>')
            items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#ffd98a" stroke="{RUST}" stroke-width="0.8"/>')
            items.append(text(x, y, label, 11 if len(label) < 3 else 8, weight="bold", mono=True, turn=turn))
            nx, ny = polar(CENTRE, CENTRE + 20, outer * SCALE + 9, middle)
            items.append(text(nx, ny, str(place), 8, fill=RUST, turn=turn))
            continue
        if single:
            items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#ffd98a" stroke="{SOFT}" stroke-width="0.6"/>')
        size = 12 if (end - start) * radius * 0.01745 > len(label) * 7.4 else 10 if (end - start) * radius * 0.01745 > len(label) * 6 else 8
        items.append(text(x, y, label, size, weight="bold" if single else "normal", mono=True, turn=turn))
    for angle, name in FIGURES:
        x, y = polar(CENTRE, CENTRE + 20, 340 * SCALE, angle)
        items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="#eef1f4" stroke="{SOFT}" stroke-width="1"/>')
        items.append(text(x, y - 1, name, 8, fill=SOFT))
        items.append(text(x, y + 9, f"{angle}°", 8, fill=SOFT))
    for label, start, end, radius in ALONG:
        step = (end - start) / max(len(label) - 1, 1)
        flipped = 90 < (start + end) / 2 < 270
        for k, glyph in enumerate(label[::-1] if flipped else label):
            angle = start + k * step
            x, y = polar(CENTRE, CENTRE + 20, radius * SCALE, angle)
            items.append(text(x, y, glyph, 13, weight="bold", fill=RUST, mono=True, turn=angle if not 90 < angle < 270 else angle + 180))
    for label, angle, inner, outer in RAYS:
        step = (outer - inner) / max(len(label) - 1, 1)
        for k, glyph in enumerate(label[::-1] if angle > 180 else label):
            x, y = polar(CENTRE, CENTRE + 20, (inner + k * step) * SCALE, angle)
            items.append(text(x, y, glyph, 13, weight="bold", fill="#1f6f43", mono=True, turn=angle - 90 if angle <= 180 else angle + 90))
    items.append(f'<circle cx="{CENTRE}" cy="{CENTRE + 20}" r="30" fill="#ffffff" stroke="{SOFT}" stroke-width="1"/>')
    items.append(text(CENTRE, CENTRE + 18, "střed:", 8, fill=SOFT))
    items.append(text(CENTRE, CENTRE + 29, "laločnatý", 8, fill=SOFT))
    items.append(text(CENTRE, CENTRE + 39, "obrys", 8, fill=SOFT))
    bottom = CENTRE + 20 + CIRCLES[-1] * SCALE + 40
    notes = [
        "Žlutě: jednotlivé znaky. Druhý prstenec: řada sedmnácti značek čtyřikrát dokola, očíslovaná 1 až 17; červená čárka je začátek každého opakování.",
        "Znaky v lomených závorkách ‹169› jsou vzácné tvary, které přepis neumí zapsat písmenem. Čte se po směru hodin, začátek textu každého prstence je vlevo nahoře (asi 300°).",
        "Uprostřed: červeně čtyři nápisy běžící po obvodu (otodaram, oparairdly, olkeedal, otardaly), zeleně čtyři nápisy běžící od středu ven po paprsku",
        "(ara?arar, okeely, ocfhor okear, arkaldy). Polohy jsou změřené na skenu; které slovo přepisu patří ke kterému nápisu, je určeno podle podoby slov a u bledého arkaldy je nejisté.",
    ]
    for k, note in enumerate(notes):
        items.append(text(20, bottom + 18 * k, note, 11, "start", fill=SOFT))
    Path("images/cisla/f57v_prepis.svg").write_text(svg(2 * CENTRE, int(bottom + 18 * len(notes)), items), encoding="utf-8")


if __name__ == "__main__":
    main()
