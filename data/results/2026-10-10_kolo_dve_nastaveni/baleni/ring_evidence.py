"""
Do the rings of f57v show packing, i.e. does a word hold the single signs that stand next to it?

Two looks are measured, both on the wheel only (design phase):

1. rings 1 and 3: a run of marks stands before a word ('o d' before okeeod, 'l o' before lkeeol).
   Measures: runs whose glyphs all occur in the next word in order; mark glyphs found in the next
   word; runs whose first glyph is the first glyph of the next word.
2. ring 4: the item standing `offset` places further holds the mark (ar>dar, o>teodar, y>sheky,
   t>oteeody, s>s at offset 9). Measure: number of such places, at offset 9 and at the best offset.

Null: the items of the ring dealt anew among its places, marks among mark places and words among
word places. Nothing is merged; glyphs are split by the regex of the pack.

Run from anywhere: python3 ring_evidence.py > ring_evidence_run.txt
"""

from __future__ import annotations

import re
import json
import random
from pathlib import Path

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"169v|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")
DRAWS = 5000
SEED = 20261010


def main() -> None:
    rng = random.Random(SEED)
    for name in ("ring3", "ring1"):
        marks_before_words(name, rng)

    held_further_on(rng)


def marks_before_words(name: str, rng: random.Random) -> None:
    ring = PACK[name]
    real = run_measures(ring)
    print(f"== {name}: a run of marks before a word ({len(mark_runs(ring))} runs)")
    for run, word in mark_runs(ring):
        print(f"   [{' '.join(run)}] -> {word}: in order {in_order(glyphs_of_run(run), glyphs(word))}, glyphs held {held_count(glyphs_of_run(run), glyphs(word))}, first sign {glyphs_of_run(run)[0] == glyphs(word)[0]}")

    dealt = [run_measures(deal(ring, rng)) for _ in range(DRAWS)]
    for at, label in enumerate(("runs held in order", "mark glyphs held", "first glyph of run = first glyph of word")):
        share = sum(draw[at] >= real[at] for draw in dealt) / DRAWS
        mean = sum(draw[at] for draw in dealt) / DRAWS
        print(f"   {label}: real {real[at]}, dealt mean {mean:.2f}, share of {DRAWS} deals at least as high {share:.4f}")

    print()


def run_measures(ring: list[dict]) -> tuple[int, int, int]:
    runs = [(glyphs_of_run(run), glyphs(word)) for run, word in mark_runs(ring)]
    return (
        sum(in_order(run, word) for run, word in runs),
        sum(held_count(run, word) for run, word in runs),
        sum(run[0] == word[0] for run, word in runs),
    )


def mark_runs(ring: list[dict]) -> list[tuple[list[str], str]]:
    """
    Every maximal run of marks with the word that follows it, going round the ring.
    """
    count = len(ring)
    found = []
    for at, item in enumerate(ring):
        if item["kind"] != "word" or ring[at - 1]["kind"] != "mark":
            continue

        run = []
        back = at - 1
        while ring[back % count]["kind"] == "mark" and len(run) < count:
            run.insert(0, ring[back % count]["text"])
            back -= 1

        found.append((run, item["text"]))

    return found


def glyphs_of_run(run: list[str]) -> list[str]:
    return [glyph for mark in run for glyph in glyphs(mark)]


def glyphs(text: str) -> list[str]:
    return GLYPH.findall(text)


def in_order(run: list[str], word: list[str]) -> bool:
    rest = iter(word)
    return all(glyph in rest for glyph in run)


def held_count(run: list[str], word: list[str]) -> int:
    left = list(word)
    held = 0
    for glyph in run:
        if glyph in left:
            left.remove(glyph)
            held += 1

    return held


def deal(ring: list[dict], rng: random.Random) -> list[dict]:
    """
    The texts of the ring dealt anew: marks among mark places, words among word places.
    """
    dealt = [dict(item) for item in ring]
    for kind in ("mark", "word"):
        places = [at for at, item in enumerate(ring) if item["kind"] == kind]
        texts = [ring[at]["text"] for at in places]
        rng.shuffle(texts)
        for at, text in zip(places, texts):
            dealt[at]["text"] = text

    return dealt


def held_further_on(rng: random.Random) -> None:
    ring = PACK["ring4"]
    print("== ring4: the item `offset` places further holds the mark")
    for bar in (0, 1):
        cells = len(ring) + bar
        real = [holding_places(ring, offset, cells) for offset in range(1, cells)]
        print(f"   ring of {cells} cells ({'with' if bar else 'without'} the start bar as a cell)")
        print("   offset: places  " + " ".join(f"{offset}:{count}" for offset, count in enumerate(real, start=1) if count))
        at_nine = real[8]
        best = max(real)
        dealt_nine = 0
        dealt_best = 0
        mean_nine = 0.0
        for _ in range(DRAWS):
            dealt = deal(ring, rng)
            counts = [holding_places(dealt, offset, cells) for offset in range(1, cells)]
            dealt_nine += counts[8] >= at_nine
            dealt_best += max(counts) >= best
            mean_nine += counts[8] / DRAWS

        print(f"   offset 9: real {at_nine}, dealt mean {mean_nine:.2f}, share at least as high {dealt_nine / DRAWS:.4f}")
        print(f"   best offset: real {best}, share of deals whose best offset is at least as high {dealt_best / DRAWS:.4f}")
        pairs = [(ring[at]["text"], ring[(at + 9) % cells]["text"]) for at in range(len(ring)) if (at + 9) % cells < len(ring) and holds(ring[at], ring[(at + 9) % cells])]
        print("   at offset 9: " + ", ".join(f"{mark}>{holder}" for mark, holder in pairs))

    print()


def holding_places(ring: list[dict], offset: int, cells: int) -> int:
    count = 0
    for at, item in enumerate(ring):
        further = (at + offset) % cells
        if further < len(ring) and holds(item, ring[further]):
            count += 1

    return count


def holds(mark: dict, holder: dict) -> bool:
    if mark["kind"] != "mark":
        return False

    inner = glyphs(mark["text"])
    outer = glyphs(holder["text"])
    return any(outer[at : at + len(inner)] == inner for at in range(len(outer) - len(inner) + 1))


if __name__ == "__main__":
    main()
