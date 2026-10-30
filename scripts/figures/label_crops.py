"""
Composite pictures for label words that stand at more than one drawing, for checking by eye whether the same
word stands at the same kind of thing. (RemoteFox, 4 Oct 2026)

For every word of three glyphs or more that is a label at least MINIMUM_USES times, one picture
../images/popisky_opakovane/<count>_<word>.jpg: a tile for every use, with the label framed in red, the
drawing around it, a thumbnail of the whole scan with the place marked, and the page, locus and label number
(as in docs/popisky/<page>.md). No measure, no null: the pictures are read by eye and the verdicts are written
by hand into docs/pozorovani/popisky_opakovane.md. Words are raw EVA, nothing is merged.

Prints one line per use: word, locus, label number, kind, section, the whole label, relative position on the
scan, or "no box" when data/labels has no rectangle for it.

With --chance no pictures are made. Question: do repeated label words stand at one kind of thing more often
than by chance? Measure: the number of repeated words whose uses are all of one kind (kind from the locus type
of the transcription; figures of the zodiac and of the baths are one kind), over all repeated words and over
those that stand on two pages or more. Null: the words shuffled among all label places, SHUFFLES times, so the
number of labels of every kind and the number of uses of every word stay. No planted control. The null does
not keep the page: a word bound to a page or a section for any reason counts as bound to a kind.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/label_crops.py [--chance] [word ...]
"""

from __future__ import annotations

import json
import random
import argparse
import statistics
from pathlib import Path
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from dataclasses import dataclass
from collections import defaultdict
from box.sources.labels import read
from box.sources.labels import Page
from box.sources.labels import MINIMUM

MINIMUM_USES = 2
TILE = 400
STRIP = 96
THUMBNAIL = 150
PER_ROW = 4
WINDOW = 3.6
SMALLEST_WINDOW = 760
RED = (215, 0, 0)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUTPUT = Path("../images/popisky_opakovane")
SHUFFLES = 2000
KINDS = {"Lz": "figure", "Ln": "figure", "Lf": "plant", "Lp": "plant", "Lc": "vessel", "Ls": "star", "Lt": "water"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chance", action="store_true")
    parser.add_argument("words", nargs="*")
    arguments = parser.parse_args()
    if arguments.chance:
        compare_with_chance(read())
        return

    Image.MAX_IMAGE_PIXELS = None
    OUTPUT.mkdir(parents=True, exist_ok=True)
    wanted = set(arguments.words)
    uses = repeated_uses(read())
    if wanted:
        uses = {word: found for word, found in uses.items() if word in wanted}

    tiles = cut_tiles([use for found in uses.values() for use in found])
    for word, found in sorted(uses.items(), key=lambda item: (-len(item[1]), item[0])):
        for use in found:
            place = f"x={use.x:.2f} y={use.y:.2f}" if use.boxes else "no box"
            print(f"{word}\t{use.locus}\t{use.number}\t{use.kind}\t{use.section}\t{use.label}\t{place}")

        shown = [tiles[use.locus, use.number] for use in found if (use.locus, use.number) in tiles]
        if shown:
            compose(shown).save(OUTPUT / f"{len(found):02d}_{word}.jpg", quality=72, optimize=True)


def compare_with_chance(pages: dict[str, Page]) -> None:
    places = []
    words = []
    for page in pages.values():
        for line in page.lines:
            if not line.kind.startswith("L"):
                continue

            for word in line.words:
                if len(word) >= MINIMUM:
                    places.append((KINDS.get(line.kind, "other"), page.name))
                    words.append("".join(word))

    observed = of_one_kind(words, places)
    rng = random.Random(1)
    shuffled = []
    for _ in range(SHUFFLES):
        rng.shuffle(words)
        shuffled.append(of_one_kind(words, places))

    print(f"label places {len(places)}, shuffles {SHUFFLES}")
    for index, name in enumerate(["repeated words", "of one kind", "on two pages or more", "of them of one kind"]):
        column = [row[index] for row in shuffled]
        mean = statistics.mean(column)
        deviation = statistics.pstdev(column)
        above = sum(value >= observed[index] for value in column) / SHUFFLES
        print(f"{name}\tmanuscript {observed[index]}\tshuffled {mean:.1f} +- {deviation:.1f}\tshare of shuffles at or above {above:.3f}")


def of_one_kind(words: list[str], places: list[tuple[str, str]]) -> tuple[int, int, int, int]:
    found = defaultdict(list)
    for word, place in zip(words, places):
        found[word].append(place)

    repeated = [uses for uses in found.values() if len(uses) >= MINIMUM_USES]
    spread = [uses for uses in repeated if len({page for _, page in uses}) > 1]
    return len(repeated), sum(one_kind(uses) for uses in repeated), len(spread), sum(one_kind(uses) for uses in spread)


def one_kind(uses: list[tuple[str, str]]) -> bool:
    return len({kind for kind, _ in uses}) == 1


def repeated_uses(pages: dict[str, Page]) -> dict[str, list[Use]]:
    uses = defaultdict(list)
    for page in pages.values():
        boxes, scan = located(page.name)
        labels = [line for line in page.lines if line.kind.startswith("L") and line.words]
        for number, line in enumerate(labels, 1):
            label = " ".join("".join(word) for word in line.words)
            for word in line.words:
                if len(word) < MINIMUM:
                    continue

                found = boxes.get(number, {})
                use = Use(page.name, line.locus, number, line.kind, page.section, label, found.get("scan", scan), found.get("boxes", []))
                uses["".join(word)].append(use)

    return {word: found for word, found in uses.items() if len(found) >= MINIMUM_USES}


def located(page: str) -> tuple[dict[int, dict], str]:
    path = Path(f"labels/{page}.json")
    if not path.exists():
        return {}, ""

    data = json.loads(path.read_text())
    return {label["n"]: label for label in data["labels"]}, data["scan"]


def cut_tiles(uses: list[Use]) -> dict[tuple[str, int], Image.Image]:
    by_scan = defaultdict(list)
    for use in uses:
        if use.boxes:
            by_scan[use.scan].append(use)

    tiles = {}
    for name, found in sorted(by_scan.items()):
        with Image.open(Path("scans") / name) as opened:
            scan = opened.convert("RGB")

        shrink = min(STRIP / scan.height, THUMBNAIL / scan.width)
        thumbnail = scan.resize((round(scan.width * shrink), round(scan.height * shrink)))
        for use in found:
            use.x = (use.left + use.right) / 2 / scan.width
            use.y = (use.top + use.bottom) / 2 / scan.height
            tiles[use.locus, use.number] = tile(scan, thumbnail, use)

    return tiles


def tile(scan: Image.Image, thumbnail: Image.Image, use: Use) -> Image.Image:
    side = max(WINDOW * (use.right - use.left), WINDOW * (use.bottom - use.top), SMALLEST_WINDOW)
    left = round((use.left + use.right) / 2 - side / 2)
    top = round((use.top + use.bottom) / 2 - side / 2)
    scale = TILE / side
    window = scan.crop((left, top, round(left + side), round(top + side))).resize((TILE, TILE))
    draw = ImageDraw.Draw(window)
    for x0, y0, x1, y1 in use.boxes:
        draw.rectangle(((x0 - left) * scale - 3, (y0 - top) * scale - 3, (x1 - left) * scale + 3, (y1 - top) * scale + 3), outline=RED, width=2)

    picture = Image.new("RGB", (TILE, TILE + STRIP), "white")
    picture.paste(window, (0, 0))
    picture.paste(thumbnail, (0, TILE))
    draw = ImageDraw.Draw(picture)
    cx = use.x * thumbnail.width
    cy = TILE + use.y * thumbnail.height
    draw.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), outline=RED, width=3)

    font = ImageFont.truetype(FONT, 17)
    draw.text((158, TILE + 8), f"{use.locus}  (č. {use.number})", fill="black", font=font)
    draw.text((158, TILE + 34), use.label[:24], fill=RED, font=font)
    draw.text((158, TILE + 60), f"{use.kind} {use.section}  x={use.x:.2f} y={use.y:.2f}", fill="black", font=ImageFont.truetype(FONT, 13))
    draw.rectangle((0, 0, TILE - 1, TILE + STRIP - 1), outline="black")
    return picture


def compose(tiles: list[Image.Image]) -> Image.Image:
    columns = min(PER_ROW, len(tiles))
    rows = -(-len(tiles) // columns)
    picture = Image.new("RGB", (columns * TILE, rows * (TILE + STRIP)), "white")
    for index, one in enumerate(tiles):
        picture.paste(one, (index % columns * TILE, index // columns * (TILE + STRIP)))

    return picture


@dataclass
class Use:
    page: str
    locus: str
    number: int
    kind: str
    section: str
    label: str
    scan: str
    boxes: list[list[int]]
    x: float = 0.0
    y: float = 0.0

    @property
    def left(self) -> int:
        return min(box[0] for box in self.boxes)

    @property
    def top(self) -> int:
        return min(box[1] for box in self.boxes)

    @property
    def right(self) -> int:
        return max(box[2] for box in self.boxes)

    @property
    def bottom(self) -> int:
        return max(box[3] for box in self.boxes)


if __name__ == "__main__":
    main()
