"""
Picture for the notes on the centre of the wheel of f57v: the four places where the hands of the figures meet the
inscriptions, cut from the scan and enlarged, with a line of text under each saying what the hand holds.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import cuts
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PLACES = (
    (312, 250, 150, ("Upper figure, left hand: fingers on the last sign", "of the inscription otardaly (y), wrist at the end of arkaldy.")),
    (41, 440, 150, ("Upper figure, right hand: fingers at the first sign", "of the inscription otodaram (o).")),
    (128, 250, 160, ("Right figure (fist from the right) and lower figure (fingers from below):", "both hands at the end of the inscription okeely.")),
    (226, 400, 170, ("Left figure: hand at the end of okear. Lower figure (pale):", "hand between the arc olkeedal and the word otodal.")),
)
SIDE = 780


def main() -> None:
    scan = Image.open(cuts.SCAN).convert("RGB")
    font = ImageFont.truetype(PLAIN, 24)
    page = Image.new("RGB", (2 * SIDE + 60, 2 * (SIDE + 90) + 20), "white")
    draw = ImageDraw.Draw(page)
    for number, (angle, radius, half, said) in enumerate(PLACES):
        x, y = cuts.at(angle, radius)
        box = scan.crop((int(x - half), int(y - half), int(x + half), int(y + half))).resize((SIDE, SIDE), Image.LANCZOS)
        left, top = 20 + number % 2 * (SIDE + 20), 10 + number // 2 * (SIDE + 90)
        page.paste(box, (left, top))
        for row, line in enumerate(said):
            draw.text((left, top + SIDE + 6 + row * 30), line, fill="black", font=font)
    path = cuts.HERE / "obr_ruce.jpg"
    page.save(path, quality=90)
    print(path, page.size)


if __name__ == "__main__":
    main()
