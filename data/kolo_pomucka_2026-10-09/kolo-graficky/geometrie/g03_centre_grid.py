"""
Play: the centre of the wheel cut from the scan in four windows, enlarged, with a grid in points of the
scan counted from the centre of the wheel (x to the right, y down), so that the hands, forearms and the eye
of the rosette can be read off by eye.

Run from data/: PYTHONPATH=../scripts:<zobacky>:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import geo
import zob
from PIL import Image
from PIL import ImageDraw

ZOOM = 2.5
STEP = 50
WINDOWS = {"nw": (-520, -520, 40, 40), "ne": (-40, -520, 520, 40), "sw": (-520, -40, 40, 520), "se": (-40, -40, 520, 520), "eye": (-130, -130, 130, 130)}


def main() -> None:
    scan = Image.open(zob.SCAN).convert("RGB")
    cx, cy = zob.CENTRE
    for name, (left, top, right, bottom) in WINDOWS.items():
        zoom = ZOOM if name != "eye" else 6.0
        step = STEP if name != "eye" else 10
        cut = scan.crop((cx + left, cy + top, cx + right, cy + bottom))
        cut = cut.resize((int(cut.width * zoom), int(cut.height * zoom)), Image.LANCZOS)
        pen = ImageDraw.Draw(cut)
        for x in range(left - left % step, right + 1, step):
            at = (x - left) * zoom
            strong = x % (step * 2) == 0
            pen.line([(at, 0), (at, cut.height)], fill=(60, 90, 255) if strong else (150, 170, 255), width=1)
            if strong:
                pen.text((at + 3, 3), str(x), fill=(0, 0, 200), font=zob.font(16), stroke_width=2, stroke_fill="white")
        for y in range(top - top % step, bottom + 1, step):
            at = (y - top) * zoom
            strong = y % (step * 2) == 0
            pen.line([(0, at), (cut.width, at)], fill=(60, 90, 255) if strong else (150, 170, 255), width=1)
            if strong:
                pen.text((3, at + 3), str(y), fill=(0, 0, 200), font=zob.font(16), stroke_width=2, stroke_fill="white")
        cut.save(geo.HERE / f"g03_centre_{name}.jpg", quality=88)
        print(f"g03_centre_{name}.jpg {cut.size}")


if __name__ == "__main__":
    main()
