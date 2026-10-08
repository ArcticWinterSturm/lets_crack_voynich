"""
A picture of the seams of the text that stand on the wheel of f57v side by side (the chapter "Hra s
písmenky" of remotefox_analyza_spojeni_dokumentu.md, section "Je kolo tabulka švu?"; RemoteFox, 8. 10.
2026: "then make it as an illustration, just show it graphically on that wheel on examples")

Drawn     The scan of the wheel; over it every two items standing side by side on a ring, read clockwise,
          whose last and first glyph are a seam of the text at least STRONG times as common as chance gives
          (f57v_seam_on_wheel.Seam, the text of language B as written). A kind of seam has one colour; the
          band of the ring is coloured from the start of the first item to the end of the second, an
          arrow points clockwise over the gap between them, and the two items are written beside it in
          Latin letters.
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

REACH = 1300
SIDE = 1500
PANEL = 760
BANDS = {"prstenec4": (522, 632), "prstenec3": (662, 815), "prstenec2": (852, 1008), "prstenec1": (1068, 1188)}
INKS = ("#d81b60", "#1e88e5", "#43a047", "#fb8c00", "#8e24aa", "#00897b", "#6d4c41", "#c0ca33")
FILL = 95
TAG_OUT = 62
HEAD = 17
MISSING = (("y", "q"), ("n", "ch"))
LEAF = "f66r"


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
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

    scan = Image.open(turntable.SCAN).convert("RGB")
    cx, cy = turntable.CENTRE
    square = scan.crop((cx - REACH, cy - REACH, cx + REACH, cy + REACH)).resize((SIDE, SIDE), Image.LANCZOS).convert("RGBA")
    veil = Image.new("RGBA", square.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(veil)
    scale = SIDE / (2 * REACH)
    for kind in kinds:
        for name, one, other in found[kind]:
            inner, outer = BANDS[name]
            pen.polygon(band(one.start, other.end, inner * scale, outer * scale), fill=tint(inks[kind], FILL), outline=tint(inks[kind], 255))
            arrow(pen, (one.end + (other.start - one.end) % 360 / 2) % 360, (outer + 26) * scale, inks[kind])
    square = Image.alpha_composite(square, veil).convert("RGB")
    pen = ImageDraw.Draw(square)
    tags = ImageFont.truetype(figures.MONO, 21)
    for kind in kinds:
        for name, one, other in found[kind]:
            said = f"{one.text} → {other.text}"
            x, y = point((one.end + (other.start - one.end) % 360 / 2) % 360, (BANDS[name][1] + TAG_OUT) * scale)
            box = pen.textbbox((x, y), said, font=tags, anchor="mm")
            pen.rectangle((box[0] - 5, box[1] - 4, box[2] + 5, box[3] + 4), fill="white", outline=inks[kind], width=2)
            pen.text((x, y), said, font=tags, fill=inks[kind], anchor="mm")

    sheet = Image.new("RGB", (SIDE + PANEL, SIDE), "white")
    sheet.paste(square, (0, 0))
    pen = ImageDraw.Draw(sheet)
    title, letters, small = ImageFont.truetype(figures.MONO, 25), ImageFont.truetype(figures.MONO, 23), ImageFont.truetype(figures.MONO, 18)
    left, top = SIDE + 30, 40
    pen.text((left, top), "Švy textu, které na kole stojí", font=title, fill="black")
    pen.text((left, top + 32), "vedle sebe po směru hodin", font=title, fill="black")
    top += 100
    print("| šev | kolikrát častěji než náhodou | na kole | příklad z textu |")
    print("|---|---|---|---|")
    for kind in kinds:
        places = list(dict.fromkeys(f"{one.text} {other.text}" for _, one, other in found[kind]))
        locus, words = example(kind)
        pen.rectangle((left, top + 4, left + 34, top + 30), fill=inks[kind])
        pen.text((left + 50, top), f"{kind[0]} → {kind[1]}   {czech(seam.times(*kind))}×", font=letters, fill="black")
        pen.text((left + 50, top + 32), f"kolo: {', '.join(places)}" + (f" ({len(found[kind])}×)" if len(found[kind]) > len(places) else ""), font=small, fill="#333333")
        pen.text((left + 50, top + 56), f"text: {words}  ({locus})", font=small, fill="#333333")
        top += 104
        print(f"| {figures.code(kind[0])} → {figures.code(kind[1])} | {czech(seam.times(*kind))} | {', '.join(figures.code(place) for place in places)} ({len(found[kind])}×) | {figures.code(words)} ({locus}) |")

    top += 20
    pen.text((left, top), "Na kole nestojí:", font=letters, fill="black")
    top += 36
    for kind in MISSING:
        locus, words = example(kind)
        pen.text((left, top), f"{kind[0]} → {kind[1]}   {czech(seam.times(*kind))}×, {seam.pairs[kind]} dvojic", font=letters, fill="#b00000")
        pen.text((left + 50, top + 30), f"text: {words}  ({locus})", font=small, fill="#333333")
        top += 70
        print(f"| {figures.code(kind[0])} → {figures.code(kind[1])} | {czech(seam.times(*kind))} | – | {figures.code(words)} ({locus}) |")
    sheet.save(figures.FOLDER / "f57v_svy_na_kole.jpg", quality=90)


def band(start: float, end: float, inner: float, outer: float) -> list[tuple[float, float]]:
    """
    The outline of the piece of a ring between two angles, in the points of the picture.
    """
    span = (end - start) % 360
    angles = [start + span * step / 24 for step in range(25)]
    return [point(angle, outer) for angle in angles] + [point(angle, inner) for angle in reversed(angles)]


def arrow(pen: ImageDraw.ImageDraw, angle: float, radius: float, ink: str) -> None:
    """
    A head of an arrow pointing clockwise, outside the ring over the gap between two items.
    """
    tip = point(angle + 1.4 * 1000 / radius, radius)
    back = [point(angle - 1.4 * 1000 / radius, radius + side) for side in (-HEAD, HEAD)]
    pen.polygon([tip, *back], fill=tint(ink, 255))


def point(angle: float, radius: float) -> tuple[float, float]:
    return SIDE / 2 + radius * math.sin(math.radians(angle)), SIDE / 2 - radius * math.cos(math.radians(angle))


def tint(ink: str, alpha: int) -> tuple[int, int, int, int]:
    return int(ink[1:3], 16), int(ink[3:5], 16), int(ink[5:7], 16), alpha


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
