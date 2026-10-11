"""
Second count: the procedures of the hypotheses of the report 'pocty' run literally on places the report did
not use, and three small counts for the ledgers.

  twin          at which turns two neighbouring words of ring 3 lie under two neighbouring like words of
                ring 1, and how often a dealt ring 3 has such a turn
  spokes        the four spokes turned together the whole way round: how often three or four of them point
                into a word of the two series
  bench rule    'three curves: a bench and e, or eee; two curves: ee after k, a bench after t, ee with no tall
                sign' word by word on leaf f66r and on rings 1 and 4 and the centre
  lines         the lines used for the runs by hand, with the counts of their words and their tall signs
  cuts          the column sign of f66r at line 60 and lines 57 to 62, cut out of the scan

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import random
import label_pages
import wheel_common as common
from PIL import Image
from pathlib import Path
from collections import Counter

HALF = 0.5
DEALS = 300
SERIES = ("ofchey", "shes", "okeeod", "lkeeol", "dkedar", "aros", "chedaiin", "eeety", "deeodal", "tchor", "kedar", "dal")
SPOKES = (57.2, 134.6, 225.5, 327.2)
LINES = ("f34v.7", "f103r.45", "f66r.50", "f66r.54", "f66r.57", "f66r.63", "f86v5.7", "f49v.16", "f49v.24")
OUT = Path(__file__).parent / "cuts"
CENTRE_WORDS = ("otodaram", "oparairdly", "olkeedal", "otardaly", "arkaldy", "aralarar", "okeely", "ocfhor", "okear")


def main() -> None:
    ring1 = common.items_of("prstenec1")
    ring3 = common.items_of("prstenec3")
    rng = random.Random(3)

    print("## twin: two neighbouring words of ring 3 under two neighbouring like words of ring 1")
    drawn = twin_turns(ring1, ring3)
    print(f"  as drawn: {len(drawn)} of 720 turns: {drawn}")
    for label, deal in (("A: new order", new_order), ("B: inside the kind, places as drawn", inside_kind)):
        found = sum(bool(twin_turns(ring1, deal(ring3, rng))) for _ in range(DEALS))
        print(f"  deal {label}: some such turn in {found} of {DEALS} deals")
    print()

    print("## spokes turned together: how many point into a word of the two series")
    series = [item for item in ring3 if item.text in SERIES and item.word]
    covered = sum((item.end - item.start) % 360 for item in series)
    spread = Counter()
    for step in range(720):
        spread[sum(any(item.covers((spoke + step * HALF) % 360) for item in series) for spoke in SPOKES)] += 1
    print(f"  the twelve words cover {covered:.1f} degrees of 360; as drawn {sum(any(item.covers(spoke) for item in series) for spoke in SPOKES)} of 4; over 720 turns of the four spokes together: {dict(sorted(spread.items()))}")
    print()

    pages = label_pages.read()
    print("## bench rule word by word")
    leaf = [word for line in pages["f66r"].lines if line.kind.startswith("P") for word in line.words]
    wheel = [item.glyphs for name in ("prstenec1", "prstenec4") for item in common.items_of(name) if item.word] + [common.glyphs(text) for text in CENTRE_WORDS]
    for label, words in (("leaf f66r", leaf), ("rings 1 and 4 and the centre", wheel), ("hand 1 paragraphs", text_of(pages, "1")), ("hands 2 and 3 paragraphs", text_of(pages, "23"))):
        found = Counter()
        shown = Counter()
        for word in words:
            verdict = by_rule(word)
            if verdict:
                found[verdict] += 1
                if len(words) < 400:
                    shown[verdict, "".join(word)] += 1
        print(f"  {label}: " + "; ".join(f"{key} {value}" for key, value in sorted(found.items())))
        if shown:
            for key in sorted({verdict for verdict, _ in shown}):
                print(f"      {key}: " + " ".join(f"{text}" + (f"x{n}" if n > 1 else "") for (verdict, text), n in sorted(shown.items()) if verdict == key))
    print()

    print("## the lines used for the runs by hand")
    for locus in LINES:
        page = pages[locus.split(".")[0]]
        line = next(line for line in page.lines if line.locus == locus)
        print(f"  {locus} (hand {page.hand}): " + " ".join(f"{''.join(word)}[{common.curves(word, 2, 2)}{common.tall_of(word) or '-'}]" for word in line.words))
    print()

    cut_leaf()


def twin_turns(ring1: list[common.Item], ring3: list[common.Item]) -> str:
    turns = []
    for step in range(720):
        turn = step * HALF
        under = []
        for item in ring3:
            above = next((place for place, high in enumerate(ring1) if high.covers((item.middle + turn) % 360)), None)
            like = above is not None and item.word and ring1[above].word and alike(item.glyphs, ring1[above].glyphs)
            under.append(above if like else None)
        if any(a is not None and b is not None and b == a + 1 for a, b in zip(under, under[1:])):
            turns.append(turn)
    return ", ".join(f"{turn:g}" for turn in turns) if len(turns) < 20 else f"{len(turns)} turns"


def alike(one: tuple[str, ...], other: tuple[str, ...]) -> bool:
    if one == other:
        return True

    if len(one) == len(other):
        return sum(a != b for a, b in zip(one, other)) == 1

    short, long = sorted((one, other), key=len)
    return len(long) - len(short) == 1 and any(long[:cut] + long[cut + 1 :] == short for cut in range(len(long)))


def new_order(ring: list[common.Item], rng: random.Random) -> list[common.Item]:
    gaps = [(following.start - item.end) % 360 for item, following in zip(ring, ring[1:] + ring[:1])]
    order = rng.sample(ring, len(ring))
    rng.shuffle(gaps)
    out, where = [], 0.0
    for place, (item, gap) in enumerate(zip(order, gaps)):
        width = (item.end - item.start) % 360
        out.append(common.Item(item.ring, place, item.text, where % 360, (where + width) % 360, item.word))
        where += width + gap
    return out


def inside_kind(ring: list[common.Item], rng: random.Random) -> list[common.Item]:
    texts = {True: [item.text for item in ring if item.word], False: [item.text for item in ring if not item.word]}
    for pool in texts.values():
        rng.shuffle(pool)
    return [common.Item(item.ring, item.place, texts[item.word].pop(), item.start, item.end, item.word) for item in ring]


def text_of(pages: dict, hands: str) -> list[tuple[str, ...]]:
    return [word for page in pages.values() if page.hand in hands for line in page.lines if line.kind.startswith("P") for word in line.words]


def by_rule(word: tuple[str, ...]) -> str:
    """
    How the word with two or three curves writes them, against the rule of the hypothesis; '' for other counts.
    """
    count = common.curves(word, 2, 2)
    benches = sum(glyph in common.BENCHES or glyph in common.INSET for glyph in word)
    tall = common.tall_of(word)
    if count == 3:
        return "three: bench and e or eee (fits)" if (benches == 1) or common.run_of_e(word) == 3 else "three: written otherwise"

    if count != 2:
        return ""

    if tall == "k":
        return "two with k: loose (fits)" if not benches else "two with k: joined"

    if tall == "t":
        return "two with t: joined (fits)" if benches else "two with t: loose"

    if tall in ("p", "f"):
        return "two with p or f: joined" if benches else "two with p or f: loose"

    return "two with no tall sign: loose (fits)" if not benches else "two with no tall sign: joined"


def cut_leaf() -> None:
    OUT.mkdir(exist_ok=True)
    boxes = json.loads(Path("line_boxes/f66r.json").read_text())["pages"][0]["lines"]
    by_locus = {line["locus"]: [point for polygon in line["polygons"] for point in polygon] for line in boxes}
    scan = Image.open("scans/f66r.jpg")
    top = min(y for _, y in by_locus["f66r.57"])
    bottom = max(y for _, y in by_locus["f66r.62"])
    scan.crop((60, top - 40, 2400, bottom + 30)).save(OUT / "f66r_lines_57_62.jpg", quality=90)
    ys = [y for _, y in by_locus["f66r.60"]]
    sign = scan.crop((200, min(ys) - 45, 520, max(ys) + 25))
    sign.resize((sign.width * 4, sign.height * 4), Image.LANCZOS).save(OUT / "f66r_sign_line_60.jpg", quality=92)
    for number in (58, 59, 60, 61, 62):
        ys = [y for _, y in by_locus[f"f66r.{number}"]]
        print(f"  f66r.{number}: y {min(ys)} to {max(ys)}")
    print("  cuts written: f66r_lines_57_62.jpg, f66r_sign_line_60.jpg")


if __name__ == "__main__":
    main()
