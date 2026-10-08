"""
A picture of the seams of the text that stand on the wheel of f57v side by side (the chapter "Hra s
písmenky" of remotefox_analyza_spojeni_dokumentu.md, section "Je kolo tabulka švu?"; RemoteFox, 8. 10.
2026: "then make it as an illustration, just show it graphically on that wheel on examples")

Drawn     The scan of the wheel with our reading written over every item (theory_page_figures.overlaid,
          the picture RemoteFox asked to be used: "use the picture that has the transliterations in it");
          on it, under the readings, every two items standing side by side on a ring, read clockwise,
          whose last and first glyph are a seam of the text at least STRONG times as common as chance gives
          (f57v_seam_on_wheel.Seam, the text of language B as written). A kind of seam has one colour; the
          ink of the ring is coloured from the start of the first item to the end of the second and an
          arrow inside the ring points clockwise over the gap between them.
Beside    For every kind of seam: how many times more common than chance it is in the text, the items of the
          wheel, and an example of two words side by side on a line (from f66r where there is one, else the
          first in the text of language B). Under it the two commonest seams that do not stand on the wheel.

Nothing is counted here that f57v_seam_on_wheel.py does not count; this draws it.

Run from data/ (the picture is written to images/teorie/f57v_svy_na_kole.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_seam_figure.py > f57v_seam_figure_run.txt
"""

from __future__ import annotations

import math
import corpus
import metrics
import f57v_reading as reading
import f66r_wheel_match as match
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
import f57v_seam_on_wheel as on_wheel
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

PANEL = 900
MARGIN = 20
HEAD = 22
INKS = ("#d81b60", "#1e88e5", "#43a047", "#fb8c00", "#8e24aa", "#00897b", "#6d4c41", "#c0ca33")
MISSING = (("y", "q"), ("n", "ch"))
LEAF = "f66r"


def main() -> None:
    items = reading.joined(turntable.ring_items())
    wheel = virtual.Wheel(items)
    seam = on_wheel.Seam(metrics.STACKS["written"], on_wheel.TEXTS["podoba B"])

    found: dict[tuple[str, str], list[tuple[str, virtual.Standing, virtual.Standing]]] = {}
    for name in wheel.rings:
        ring = wheel.standing(name)
        for one, other in zip(ring, ring[1:] + ring[:1]):
            if one.text[0].isdigit() or other.text[0].isdigit():
                continue

            kind = (match.glyphs(one.text)[-1], match.glyphs(other.text)[0])
            if (seam.times(*kind) or 0) >= on_wheel.STRONG:
                found.setdefault(kind, []).append((name, one, other))
    kinds = sorted(found, key=lambda kind: -seam.times(*kind))
    inks = {kind: INKS[place % len(INKS)] for place, kind in enumerate(kinds)}

    shapes = []
    for kind in kinds:
        for name, one, other in found[kind]:
            inner, outer = figures.RING_INK[name]
            shapes.append(f'<polygon points="{said(band(one.start, other.end, inner - MARGIN, outer + MARGIN))}" fill="{inks[kind]}" fill-opacity="0.4" stroke="{inks[kind]}" stroke-width="4"/>')
            shapes.append(f'<polygon points="{said(arrow((one.end + (other.start - one.end) % 360 / 2) % 360, inner - MARGIN - HEAD))}" fill="{inks[kind]}"/>')

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = figures.overlaid(scan.crop((cx - turntable.OUTER, cy - turntable.OUTER, cx + turntable.OUTER, cy + turntable.OUTER)), items, shapes).convert("RGB")

    side = square.width
    sheet = Image.new("RGB", (side + PANEL, side), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 30), ImageFont.truetype(figures.MONO, 27), ImageFont.truetype(figures.MONO, 21)
    left, top = side + 36, 48
    pen.text((left, top), "Švy textu, které na kole stojí", font=title, fill="black")
    pen.text((left, top + 38), "vedle sebe po směru hodin", font=title, fill="black")
    top += 124
    print("| šev | kolikrát častěji než náhodou | na kole | příklad z textu |")
    print("|---|---|---|---|")
    for kind in kinds:
        places = list(dict.fromkeys(f"{one.shown} {other.shown}" for _, one, other in found[kind]))
        locus, words = example(kind)
        pen.rectangle((left, top + 4, left + 40, top + 36), fill=inks[kind])
        pen.text((left + 58, top), f"{kind[0]} → {kind[1]}   {czech(seam.times(*kind))}×", font=letters, fill="black")
        pen.text((left + 58, top + 38), f"kolo: {', '.join(places)}" + (f" ({len(found[kind])}×)" if len(found[kind]) > len(places) else ""), font=small, fill="#333333")
        pen.text((left + 58, top + 66), f"text: {words}  ({locus})", font=small, fill="#333333")
        top += 124
        print(f"| {figures.code(kind[0])} → {figures.code(kind[1])} | {czech(seam.times(*kind))} | {', '.join(figures.code(place) for place in places)} ({len(found[kind])}×) | {figures.code(words)} ({locus}) |")

    top += 24
    pen.text((left, top), "Na kole nestojí:", font=letters, fill="black")
    top += 44
    for kind in MISSING:
        locus, words = example(kind)
        pen.text((left, top), f"{kind[0]} → {kind[1]}   {czech(seam.times(*kind))}×, {seam.pairs[kind]} dvojic", font=letters, fill="#b00000")
        pen.text((left + 58, top + 36), f"text: {words}  ({locus})", font=small, fill="#333333")
        top += 84
        print(f"| {figures.code(kind[0])} → {figures.code(kind[1])} | {czech(seam.times(*kind))} | – | {figures.code(words)} ({locus}) |")
    sheet.save(figures.FOLDER / "f57v_svy_na_kole.jpg", quality=88)


def band(start: float, end: float, inner: float, outer: float) -> list[tuple[float, float]]:
    """
    The outline of the piece of a ring between two angles, in the points of the scan cut round the wheel.
    """
    span = (end - start) % 360
    angles = [start + span * step / 24 for step in range(25)]
    return [point(angle, outer) for angle in angles] + [point(angle, inner) for angle in reversed(angles)]


def arrow(angle: float, radius: float) -> list[tuple[float, float]]:
    """
    The head of an arrow pointing clockwise, inside the ring under the gap between two items.
    """
    reach = math.degrees(HEAD / radius)
    return [point(angle + reach, radius), point(angle - reach, radius - HEAD), point(angle - reach, radius + HEAD)]


def point(angle: float, radius: float) -> tuple[float, float]:
    return turntable.OUTER + radius * math.sin(math.radians(angle)), turntable.OUTER - radius * math.cos(math.radians(angle))


def said(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def example(kind: tuple[str, str]) -> tuple[str, str]:
    """
    Two words side by side on a line whose seam is of the kind: from f66r when there is one, else the first
    in the paragraphs of language B.
    """
    lines: dict[tuple[str, str], list[tuple[str, ...]]] = {}
    for token in corpus.tokens():
        if token.kind == "P" and token.language == "B":
            lines.setdefault((token.page, token.locus), []).extend(corpus.words_of(token, metrics.STACKS["written"]))

    ordered = sorted(lines.items(), key=lambda found: found[0][0] != LEAF)
    for (page, locus), words in ordered:
        for one, other in zip(words, words[1:]):
            if (one[-1], other[0]) == kind:
                return f"{page}.{locus}", f"{''.join(one)} {''.join(other)}"
    return "", "–"


def czech(number: float) -> str:
    return f"{number:.1f}".replace(".", ",")


if __name__ == "__main__":
    main()
