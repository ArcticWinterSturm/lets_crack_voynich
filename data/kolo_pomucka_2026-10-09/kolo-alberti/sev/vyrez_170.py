"""
Cut of the scan of f57v: the doubted sign of ring 4 after ar and o (read r?, 104 to 108.5 degrees) beside
the sign 170 of the row in all four quarters, the 170 of ring 4 (359.6 to 4.4), the twelfth place of the row
(the other doubted r) and the hooks of ring 4 read r and s.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg --with scipy python <this file>
"""
from __future__ import annotations
import numpy
import sevlib
import vyrezy
from PIL import Image
from PIL import ImageDraw


def main() -> None:
    pixels = numpy.asarray(Image.open(vyrezy.SCAN).convert("RGB"))
    made = sevlib.wheel()
    cuts = []
    for name, wanted, said in (
        ("prstenec4", {"r"}, "ring 4, doubted"),
        ("prstenec4", {"170"}, "ring 4, 170"),
        ("prstenec2", {"170"}, "row, 170"),
        ("prstenec2", {"r"}, "row, r"),
        ("prstenec4", {"s"}, "ring 4, s"),
        ("prstenec3", {"s"}, "ring 3, s"),
    ):
        inner, outer = vyrezy.BANDS[name]
        for item in made.standing(name):
            if item.text not in wanted:
                continue
            if said == "ring 4, doubted" and not item.doubted:
                said_here = "ring 4, r"
            else:
                said_here = said
            cuts.append((f"{said_here} {item.shown} {item.middle:.0f}", vyrezy.strip(pixels, inner, outer, item.start - 1.5, item.end + 1.5, 4.0)))
    cuts.sort(key=lambda found: found[0])
    wide = max(cut.width for _, cut in cuts) + 14
    high = max(cut.height for _, cut in cuts) + 28
    columns = 6
    rows = -(-len(cuts) // columns)
    page = Image.new("RGB", (wide * columns + 14, high * rows + 14), "white")
    draw = ImageDraw.Draw(page)
    for at, (text, cut) in enumerate(cuts):
        left, top = 14 + at % columns * wide, 8 + at // columns * high
        draw.text((left, top), text, fill="black")
        page.paste(cut, (left, top + 16))
    page.save(vyrezy.HERE / "znak_170.jpg", quality=92)
    print("znak_170.jpg", page.size, len(cuts))


if __name__ == "__main__":
    main()
