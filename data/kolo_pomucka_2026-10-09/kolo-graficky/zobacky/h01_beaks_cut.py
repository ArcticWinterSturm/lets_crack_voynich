"""
Play 1: every v of the wheel cut from the scan with the rings over and under it, the wheel as drawn, so
that the shape of the beak and what its tip points at can be looked at.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
from PIL import Image


def main() -> None:
    wheel = zob.build()
    cuts = []
    for name, place, item in zob.beaks(wheel):
        angle = zob.beak_angle(item)
        sheet = zob.Sheet(wheel, angle - 9, 18, per_degree=34.0, zoom=1.0)
        sheet.ray(angle, colour=(230, 0, 0), width=1)
        path = sheet.save(f"h01_beak_{name[-1]}_{item.text}_{round(item.middle):03d}.jpg", f"ring {name[-1]} {item.text} at {item.middle:.0f} (v itself at {angle:.0f})")
        cuts.append(Image.open(path))
        print(f"ring {name[-1]} {item.text:<4} {item.start:6.1f}-{item.end:6.1f}  v at {angle:6.1f}  1: {zob.at(wheel, zob.OUTER, angle):<14} 2: {zob.at(wheel, zob.ROW, angle):<10} 3: {zob.at(wheel, zob.THIRD, angle):<16} 4: {zob.at(wheel, zob.INNER, angle)}")
    for number in range(0, len(cuts), 4):
        part = cuts[number : number + 4]
        page = Image.new("RGB", (sum(cut.width for cut in part) + 10 * (len(part) + 1), max(cut.height for cut in part) + 20), "white")
        left = 10
        for cut in part:
            page.paste(cut, (left, 10))
            left += cut.width + 10
        page.save(zob.HERE / f"h01_beaks_sheet_{number // 4 + 1}.jpg", quality=88)
        print(f"sheet {number // 4 + 1}: {page.width} x {page.height}")


if __name__ == "__main__":
    main()
