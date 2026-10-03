"""
Sheets for blind rating of plant pairs by picture only.

The CROPS pharma plant fragments with the best image match (pairs.tsv, DINOv2), each next to its three
candidate herbal pages in random order, marked A, B, C (no folio names on the sheet). ROWS fragments per
sheet. Writes plants/rating/sheet_NN.jpg and plants/rating/key.tsv (sheet, row, crop, folio of A, B, C).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/rating_sheets.py
"""

from __future__ import annotations

import csv
import random
from pathlib import Path
from PIL import Image
from PIL import ImageDraw

CROPS = 96
ROWS = 4
HEIGHT = 330
MIN_SIDE = 90


def main() -> None:
    rng = random.Random(151)
    rows = [r for r in csv.DictReader(open("plants/pairs.tsv"), delimiter="\t") if r["crop_class"] == "plant"]
    rows.sort(key=lambda r: -float(r["score1"]))
    chosen = []
    for r in rows:
        image = Image.open(f"plants/pharma/{r['crop_id']}.png")
        if min(image.size) >= MIN_SIDE:
            chosen.append(r)
        if len(chosen) == CROPS:
            break
    rng.shuffle(chosen)
    out = Path("plants/rating")
    out.mkdir(exist_ok=True)
    key = ["sheet\trow\tcrop\tA\tB\tC"]
    for sheet in range(0, len(chosen), ROWS):
        strips = []
        for number, r in enumerate(chosen[sheet : sheet + ROWS], 1):
            candidates = [r["herbal_top1"], r["herbal_top2"], r["herbal_top3"]]
            rng.shuffle(candidates)
            images = [fit(Image.open(f"plants/pharma/{r['crop_id']}.png"))] + [fit(Image.open(f"plants/herbal/{c}.png")) for c in candidates]
            strip = Image.new("RGB", (sum(i.width for i in images) + 30 * len(images), HEIGHT + 34), "white")
            draw = ImageDraw.Draw(strip)
            x = 0
            for image, label in zip(images, (f"{number}: fragment", "A", "B", "C")):
                draw.text((x + 6, 8), label, fill=(200, 0, 0))
                strip.paste(image, (x, 34))
                x += image.width + 30
            strips.append(strip)
            key.append(f"{sheet // ROWS + 1}\t{number}\t{r['crop_id']}\t" + "\t".join(candidates))
        page = Image.new("RGB", (max(s.width for s in strips), sum(s.height for s in strips)), "white")
        y = 0
        for strip in strips:
            page.paste(strip, (0, y))
            y += strip.height
        page.save(out / f"sheet_{sheet // ROWS + 1:02d}.jpg", quality=82)
    (out / "key.tsv").write_text("\n".join(key) + "\n")
    print(f"{len(chosen)} fragments on {len(chosen) // ROWS} sheets")


def fit(image: Image.Image) -> Image.Image:
    image = image.convert("RGB")
    width = min(int(image.width * HEIGHT / image.height), 520)
    return image.resize((width, HEIGHT))


if __name__ == "__main__":
    main()
