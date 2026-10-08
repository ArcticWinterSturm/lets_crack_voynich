"""
Are the hooks of ring 4 of the wheel of f57v that the transliteration reads r and s one shape or two? (the
review of FAKTA I70: two of the eight fits of the column of words of f66r with ring 4 stand on reading the
hook at 70 degrees as r and the one at 24 degrees as s; "the shape of the hooks measured beforehand would
decide")

Sheet     Every sign in question and every sign whose reading is not in question, cut upright at one scale,
          in a random order under the letters A to X, with nothing that says where a tile is from: the six
          items of ring 4 read r or s; the eight r of the row and the two marks r of ring 1; the marks s of
          rings 1 and 3 and the first glyph of the six words of ring 1 that begin with s.
Readers   Four readers who saw the sheet and nothing else (runs of a model, each on its own; the sheet
          with a question about the lower part of the sign: a tail running down and left and ending free, a
          bowl turning back and opening to the right, neither, or not to be told). What they said is in
          data/f57v_hook_shapes_raters.tsv.
Control   The signs whose reading is known: the readers do not know which they are. The question tells the
          two letters apart when the r are tails and the s are bowls.

Not predicted in writing before the readers were asked. The readers are runs of one model and the question
was mine.

Run from data/ (the sheet is written to images/teorie/f57v_hacky_naslepo.jpg):
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_hook_shapes.py > f57v_hook_shapes_run.txt
"""

from __future__ import annotations

import csv
import random
import f57v_turntable as wheel
import f66r_wheel_match as match
import theory_page_figures as figures
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from pathlib import Path
from collections import Counter
from f57v_reading import joined
from theory_page_figures import code

RATERS = Path("f57v_hook_shapes_raters.tsv")
SEED = 8
TOP = {"prstenec4": 628, "prstenec2": 985, "prstenec1": 1180, "prstenec3": 790}
RADIUS = {"prstenec4": 565, "prstenec2": 925, "prstenec1": 1125, "prstenec3": 730}
HALF_GLYPH = 15
SAID = {"tail": "ocásek", "bowl": "miska", "other": "jiné", "unclear": "nejde říct"}
KINDS = {"hook4": "háček 4. prstence", "r": "`r` se známým čtením", "s": "`s` se známým čtením"}

Tile = tuple[str, str, str, float]


def main() -> None:
    items = joined(wheel.ring_items())
    tiles = tiles_of(items)
    order = list(range(len(tiles)))
    random.Random(SEED).shuffle(order)
    labels = {chr(ord("A") + place): tiles[which] for place, which in enumerate(order)}
    sheet(labels)

    said: dict[str, list[str]] = {label: [] for label in labels}
    for row in csv.DictReader(RATERS.open(), delimiter="\t"):
        said[row["dlazdice"]].append(row["spodek"])
    readers = len(next(iter(said.values())))

    print("### Arch a co o něm řekli čtenáři\n")
    print("| dlaždice | co to je | prstenec | čtení přepisu | úhel | " + " | ".join(f"čtenář {number}" for number in range(1, readers + 1)) + " |")
    print("|---|---|---|---|---|" + "---|" * readers)
    for label, (kind, name, text, angle) in labels.items():
        print(f"| {label} | {KINDS[kind]} | {name[-1]}. | {code(text)} | {angle:.0f}° | " + " | ".join(SAID[word] for word in said[label]) + " |")
    print()

    agreed = sum(1 for words in said.values() if len(set(words)) == 1)
    print(f"Čtenářů je {readers}; všichni řekli totéž u {agreed} dlaždic z {len(labels)}.\n")

    print("### Znaky se známým čtením a háčky čtvrtého prstence\n")
    print("| co to je | dlaždic | ocásek | miska | nejde říct | jiné |")
    print("|---|---|---|---|---|---|")
    for kind, name in KINDS.items():
        votes = Counter(majority(said[label]) for label, tile in labels.items() if tile[0] == kind)
        print(f"| {name} | {sum(votes.values())} | {votes['tail']} | {votes['bowl']} | {votes['unclear']} | {votes['other']} |")
    print()

    print("### Háčky čtvrtého prstence jednotlivě\n")
    print("| úhel | čtení přepisu | většina čtenářů | hlasy |")
    print("|---|---|---|---|")
    for label, (kind, name, text, angle) in sorted(labels.items(), key=lambda pair: pair[1][3]):
        if kind == "hook4":
            votes = Counter(said[label])
            print(f"| {angle:.0f}° | {code(text)} | {SAID[majority(said[label])]} | " + ", ".join(f"{SAID[word]} {count}" for word, count in votes.most_common()) + " |")
    print()
    odd = [f"{label} ({code(text)}, {name[-1]}. prstenec, {angle:.0f}°): {SAID[majority(said[label])]}" for label, (kind, name, text, angle) in labels.items() if kind != "hook4" and majority(said[label]) != {"r": "tail", "s": "bowl"}[kind]]
    print("Znaky se známým čtením, které čtenáři neřekli podle čtení: " + ("; ".join(odd) if odd else "žádný") + ".")


def tiles_of(items: dict) -> list[Tile]:
    """
    The signs of the sheet in the order they are gathered: what the sign is, its ring, its reading and the
    angle its tile is cut at.
    """
    tiles: list[Tile] = []
    for name, wanted, kind in (("prstenec4", ("r", "s"), "hook4"), ("prstenec2", ("r",), "r"), ("prstenec1", ("r",), "r"), ("prstenec1", ("s",), "s"), ("prstenec3", ("s",), "s")):
        tiles += [(kind, name, item[0], match.middle(item)) for item in items[name] if item[0] in wanted]
    for name in ("prstenec1", "prstenec3"):
        for item in items[name]:
            if item[0][0] == "s" and not item[0].startswith("sh") and len(item[0]) > 1:
                tiles.append(("s", name, f"{item[0]} (první glyf)", item[1] + HALF_GLYPH / RADIUS[name] * 57.2958))
    return tiles


def sheet(labels: dict[str, Tile]) -> None:
    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    letters = ImageFont.truetype(figures.MONO, 26)
    across = 6
    picture = Image.new("RGB", (across * 232, -(-len(labels) // across) * 262), "#ffffff")
    pen = ImageDraw.Draw(picture)
    for place, (label, (_, name, _, angle)) in enumerate(labels.items()):
        turned = scan.rotate(angle, center=(cx, cy), resample=Image.BICUBIC)
        tile = turned.crop((cx - 55, cy - TOP[name], cx + 55, cy - TOP[name] + 110)).resize((220, 220), Image.LANCZOS)
        left, down = place % across * 232, place // across * 262
        picture.paste(tile, (left + 6, down))
        pen.text((left + 116, down + 240), label, font=letters, fill="#000000", anchor="mm")
    picture.save(figures.FOLDER / "f57v_hacky_naslepo.jpg", quality=92)


def majority(words: list[str]) -> str:
    return Counter(words).most_common(1)[0][0]


if __name__ == "__main__":
    main()
