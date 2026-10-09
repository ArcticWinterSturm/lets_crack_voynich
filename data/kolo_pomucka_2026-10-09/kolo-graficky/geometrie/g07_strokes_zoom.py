"""
Play: the three strokes drawn across the bands at the start of the rings, cut from the scan and enlarged
with a grid in points of the scan (absolute), so that their ends can be read off anew.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import geo
import zob
import g02_start_line as start
from PIL import Image
from PIL import ImageDraw

ZOOM = 4
STEP = 20


def main() -> None:
    scan = Image.open(zob.SCAN).convert("RGB")
    cx, cy = zob.CENTRE
    for name, stroke in start.STROKES.items():
        ends = [start.from_centre(angle, radius) for angle, radius in stroke]
        left = int(min(end[0] for end in ends) + cx - 70)
        right = int(max(end[0] for end in ends) + cx + 70)
        top = int(min(end[1] for end in ends) + cy - 60)
        bottom = int(max(end[1] for end in ends) + cy + 60)
        cut = scan.crop((left, top, right, bottom))
        cut = cut.resize((cut.width * ZOOM, cut.height * ZOOM), Image.LANCZOS)
        pen = ImageDraw.Draw(cut)
        for x in range(left - left % STEP + STEP, right, STEP):
            at = (x - left) * ZOOM
            pen.line([(at, 0), (at, cut.height)], fill=(120, 150, 255), width=1)
            pen.text((at + 2, 2), str(x), fill=(0, 0, 200), font=zob.font(15), stroke_width=2, stroke_fill="white")
        for y in range(top - top % STEP + STEP, bottom, STEP):
            at = (y - top) * ZOOM
            pen.line([(0, at), (cut.width, at)], fill=(120, 150, 255), width=1)
            pen.text((2, at + 2), str(y), fill=(0, 0, 200), font=zob.font(15), stroke_width=2, stroke_fill="white")
        cut.save(geo.HERE / f"g07_stroke_{name[-1]}.jpg", quality=90)
        print(name, [(round(end[0] + cx), round(end[1] + cy)) for end in ends], cut.size)


if __name__ == "__main__":
    main()
