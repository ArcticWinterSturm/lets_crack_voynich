"""
Where the parchment of each leaf begins and ends in its scan (top and bottom edge near the spine), to
register the two halves of the sheet against each other. Brightness profile down a few columns, and cuts.
"""
from pathlib import Path
import numpy
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)


def edges(name: str, columns: list[int]) -> None:
    scan = Image.open(f"scans/{name}.jpg").convert("L")
    grey = numpy.asarray(scan).astype(float)
    print(name, scan.size)
    for x in columns:
        column = grey[:, max(0, x - 15):x + 15].mean(axis=1)
        lit = numpy.where(column > 120)[0]
        runs = []
        start = lit[0]
        for before, after in zip(lit, lit[1:]):
            if after - before > 25:
                runs.append((start, before))
                start = after
        runs.append((start, lit[-1]))
        longest = max(runs, key=lambda run: run[1] - run[0])
        print(f"  x={x}: lit runs {[(int(a), int(b)) for a, b in runs if b - a > 60]}  longest {int(longest[0])}..{int(longest[1])} = {int(longest[1] - longest[0])}")


def cut(name: str, box: tuple[int, int, int, int], out: str) -> None:
    scan = Image.open(f"scans/{name}.jpg").convert("RGB")
    piece = scan.crop(box)
    draw = ImageDraw.Draw(piece)
    for y in range((box[1] // 50 + 1) * 50, box[3], 50):
        draw.line([(0, y - box[1]), (40, y - box[1])], fill=(0, 120, 255), width=2)
        draw.text((44, y - box[1] - 14), str(y), fill=(0, 60, 200), font=FONT)
    piece.save(HERE / out, quality=90)


edges("f57v", [2400, 2600, 2800, 2900])
edges("f66r", [150, 250, 400, 600])
cut("f57v", (2300, 0, 3028, 420), "edge_f57v_top.jpg")
cut("f57v", (2300, 3300, 3028, 3769), "edge_f57v_bottom.jpg")
cut("f66r", (0, 0, 728, 420), "edge_f66r_top.jpg")
cut("f66r", (0, 3250, 728, 3707), "edge_f66r_bottom.jpg")
