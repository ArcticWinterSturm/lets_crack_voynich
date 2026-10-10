"""
Side looks at the series of ring 3 (curves of its words in order: 0 1 | 3 3 2 2 1 0 | 3 3 2 2 1 0 | 0 0 0 0).

1. The rings with their words dealt anew: how often as many steps one down and as few one up.
2. The text: steps one down and one up between neighbours, against the words shuffled inside the line and
   against a shuffle that keeps the seam (inside the page, only among places with the same first and last glyph).
3. The count of curves against the back of the word (what stands after the last curve) in the text, and whether
   the words of the two series carry the commonest count of their back.
4. The inner disc turned by half degrees: on how many rays a word of ring 1 stands over a word of ring 3 with
   the same count of curves (not zero).
5. The tall sign of neighbours: is it changed more often after a word with no curve?

Curves: e is one, a bench two. Raw EVA. Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import label_pages
from curves import BENCHES, GLYPHS, curves

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
READ_ON_SCAN = {"kedar": "tedar"}
DEALS = 20000
SHUFFLES = 100
TALL = re.compile(r"c?([ktpf])h?")


def main() -> None:
    pack = json.loads(PACK.read_text())
    rng = random.Random(11)
    dealt_rings(pack, rng)
    pages = label_pages.read()
    text_steps(pages, rng)
    backs(pages, pack)
    turning(pack)
    tall_after_zero(pages)


def steps(counts: list[int]) -> tuple[int, int, int]:
    """
    Steps one down, steps one up, rises of any size, along the list.
    """
    pairs = list(zip(counts, counts[1:]))
    return sum(b == a - 1 for a, b in pairs), sum(b == a + 1 for a, b in pairs), sum(b > a for a, b in pairs)


def dealt_rings(pack: dict, rng: random.Random) -> None:
    print("== 1. the rings with their words dealt anew")
    for ring in ("ring3", "ring1"):
        counts = [curves(item["text"]) for item in pack[ring] if item["kind"] == "word"]
        down, up, rises = steps(counts)
        as_good_down = as_good_up = as_few_rises = both = 0
        for _ in range(DEALS):
            dealt = rng.sample(counts, len(counts))
            d, u, r = steps(dealt)
            as_good_down += d - u >= down - up
            as_good_up += u - d >= up - down
            as_few_rises += r <= rises
            both += d >= down and u <= up
        print(f"{ring}: {' '.join(map(str, counts))}")
        print(f"   one down {down}, one up {up}, rises of any size {rises} in {len(counts) - 1} steps")
        print(f"   dealt anew {DEALS} times: down minus up as large {100 * as_good_down / DEALS:.2f} %, up minus down as large {100 * as_good_up / DEALS:.2f} %, as few rises {100 * as_few_rises / DEALS:.2f} %, as many down and as few up {100 * both / DEALS:.2f} %")


def text_steps(pages: dict, rng: random.Random) -> None:
    print("\n== 2. the text: steps between neighbours, found | shuffled inside the line | shuffled with the seam kept")
    for hands in (("1",), ("2",), ("3",), ("5",)):
        text = [[[word for word in line.words] for line in page.lines if line.kind.startswith("P") and len(line.words) >= 2] for page in pages.values() if page.hand in hands]
        text = [page for page in text if page]
        found = tally(text)
        line_null, seam_null = Counter(), Counter()
        for _ in range(SHUFFLES):
            line_null.update(tally([[rng.sample(line, len(line)) for line in page] for page in text]))
            seam_null.update(tally(seam_shuffle(text, rng)))
        print(f"hand {hands[0]}: {found['pairs']} pairs")
        for name in ("one down", "one up", "three down by one", "three up by one", "rise not from zero"):
            print(f"   {name:<20} {found[name]:6d} | {line_null[name] / SHUFFLES:8.1f} | {seam_null[name] / SHUFFLES:8.1f}")


def tally(text: list[list[list[tuple[str, ...]]]]) -> Counter:
    out = Counter()
    for page in text:
        for line in page:
            counts = [count_of(word) for word in line]
            for a, b in zip(counts, counts[1:]):
                out["pairs"] += 1
                out["one down"] += b == a - 1
                out["one up"] += b == a + 1
                out["rise not from zero"] += b > a > 0
            for a, b, c in zip(counts, counts[1:], counts[2:]):
                out["three down by one"] += b == a - 1 and c == b - 1
                out["three up by one"] += b == a + 1 and c == b + 1
    return out


def count_of(word: tuple[str, ...]) -> int:
    return sum(2 if glyph in BENCHES else 1 if glyph == "e" else 0 for glyph in word)


def seam_shuffle(text: list, rng: random.Random) -> list:
    out = []
    for page in text:
        pools = defaultdict(list)
        for line in page:
            for word in line:
                pools[word[0], word[-1]].append(word)
        for pool in pools.values():
            rng.shuffle(pool)
        out.append([[pools[word[0], word[-1]].pop() for word in line] for line in page])
    return out


def back_of(word: str) -> tuple[int, str]:
    glyphs = GLYPHS.findall(word)
    last = max((i for i, glyph in enumerate(glyphs) if glyph == "e" or glyph in BENCHES), default=-1)
    return curves(word), "".join(glyphs[last + 1 :])


def backs(pages: dict, pack: dict) -> None:
    print("\n== 3. the count of curves by the back of the word (words with at least one curve): 1 / 2 / 3 / 4+")
    series = [READ_ON_SCAN.get(item["text"], item["text"]) for item in pack["ring3"] if item["kind"] == "word"][2:14]
    for hands in (("1",), ("2", "3"), ("4",)):
        table = defaultdict(Counter)
        for page in pages.values():
            if page.hand not in hands:
                continue
            for line in page.lines:
                for word in line.words:
                    count, back = back_of("".join(word))
                    if count:
                        table[back][min(count, 4)] += 1
        print(f"hand {'+'.join(hands)}:")
        fits = 0
        told = 0
        for word in series:
            count, back = back_of(word)
            if not count:
                continue
            row = table[back]
            if sum(row.values()) < 5:
                print(f"   {word:<9} {count} curves, back {back or '-':<6} too few words in the text ({sum(row.values())})")
                continue
            told += 1
            commonest = max(row, key=row.get)
            fits += commonest == count
            print(f"   {word:<9} {count} curves, back {back or '-':<6} text: {row[1]:5d} {row[2]:5d} {row[3]:5d} {row[4]:5d}   commonest {commonest}{'  fits' if commonest == count else ''}   share of this count {100 * row[min(count, 4)] / sum(row.values()):.0f} %")
        print(f"   the word of the series carries the commonest count of its back: {fits} of {told}")


def turning(pack: dict) -> None:
    print("\n== 4. the inner disc turned: rays where a word of ring 1 stands over a word of ring 3 with the same count of curves (not zero)")
    outer = [(item["start"], item["end"], curves(item["text"]), item["text"]) for item in pack["ring1"] if item["kind"] == "word" and curves(item["text"])]
    inner = [(item["start"], item["end"], curves(item["text"]), READ_ON_SCAN.get(item["text"], item["text"])) for item in pack["ring3"] if item["kind"] == "word" and curves(item["text"])]
    rows = []
    for half in range(720):
        turn = half / 2
        met = []
        for a_start, a_end, a_count, a_text in outer:
            for b_start, b_end, b_count, b_text in inner:
                if a_count == b_count and overlap(a_start, a_end, (b_start + turn) % 360, (b_end + turn) % 360) >= 2.0:
                    met.append(f"{a_text}/{b_text}")
        rows.append((len(met), turn, met))
    by_count = Counter(count for count, _, _ in rows)
    print("   turns by the number of such rays: " + ", ".join(f"{count} rays {n} turns" for count, n in sorted(by_count.items())))
    print(f"   as drawn: {rows[0][0]} ({', '.join(rows[0][2])})")
    best = max(count for count, _, _ in rows)
    for count, turn, met in rows:
        if count >= best - 1:
            print(f"   turn {turn:5.1f}: {count} ({', '.join(met)})")


def overlap(a_start: float, a_end: float, b_start: float, b_end: float) -> float:
    a_length = (a_end - a_start) % 360
    b_length = (b_end - b_start) % 360
    offset = (b_start - a_start) % 360
    best = 0.0
    for shift in (offset, offset - 360):
        best = max(best, min(a_length, shift + b_length) - max(0.0, shift))
    return best


def tall_after_zero(pages: dict) -> None:
    print("\n== 5. the tall sign (k or t) of two words with one word between them or none: is it changed more often when a word with no curve stands between?")
    for hands in (("1",), ("2",), ("3",)):
        direct, over_zero, over_curved = Counter(), Counter(), Counter()
        for page in pages.values():
            if page.hand not in hands:
                continue
            for line in page.lines:
                if not line.kind.startswith("P"):
                    continue
                words = ["".join(word) for word in line.words]
                signs = [tall(word) for word in words]
                for i in range(len(words) - 1):
                    if signs[i] in "kt" and signs[i + 1] in "kt":
                        direct[signs[i] == signs[i + 1]] += 1
                for i in range(len(words) - 2):
                    if signs[i] in "kt" and signs[i + 2] in "kt" and signs[i + 1] not in "ktpf":
                        (over_zero if curves(words[i + 1]) == 0 else over_curved)[signs[i] == signs[i + 2]] += 1
        print(f"hand {hands[0]}: neighbours the same sign {share(direct)}; over a word with no curve {share(over_zero)}; over a word with curves {share(over_curved)}")


def tall(word: str) -> str:
    found = TALL.search(word)
    return found.group(1) if found else "-"


def share(counts: Counter) -> str:
    total = sum(counts.values())
    return f"{counts[True]} of {total} ({100 * counts[True] / total:.1f} %)" if total else "-"


if __name__ == "__main__":
    sys.exit(main())
