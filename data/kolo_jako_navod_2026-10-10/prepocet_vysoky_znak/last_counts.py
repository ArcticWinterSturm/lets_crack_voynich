"""
Second count, key vysoky_znak: the last counts, made after the first agent's scripts were read, to say why two
numbers differ and to extend the ledgers of the hypotheses.

  a  lines that hold a word starting with s (not sh) at the second place or later: t among the k and t of the
     line, first word left out (the measure of sector_words_in_text.py, counted again)
  b  the paragraphs of hand 1 cut into runs of 15 free signs (the measure of other_rings.py, counted again),
     and the same runs sorted by how many of the 15 are looped
  c  the two-legged free sign next to a p, in first lines of paragraphs and in the other lines
  d  the leaf f66r line by line: the two-legged signs at open places and at forced places
  e  hand 5 and the leaf f66r: k and t after l, after y, first after -l and -y
  f  what stands under the c of the row when the inner disc is turned to the positions of trial 24
  g  the distances between the f or p and the t of the row, against the distance of the marks f and t of ring 4

The free sign as in the report (wheel rule): a two-legged sign is left out after l, r, d, s, sh inside the
word, after the start qo, after che or she, and as the first sign of a word that follows a word on -l.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import corpus
import label_pages
import wheel_chance
from pathlib import Path
from lines import GLYPHS
from collections import Counter
from collections import defaultdict

HERE = Path(__file__).parent
HANDS = ("1", "2", "3")
PLAIN = ("k", "t", "p", "f")
Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    tokens = {hand: corpus.paragraph_tokens(hands=hand) for hand in HANDS}
    dropped = {hand: [[[tuple(GLYPHS.findall(token.written)) for token in line if "?" not in token.written] for line in paragraph] for paragraph in tokens[hand]] for hand in HANDS}

    print("# a  lines that hold a word starting with s (not sh) at the second place or later")
    got, expected, lines_with = Counter(), 0.0, 0
    for hand in HANDS:
        by_page = defaultdict(list)
        for paragraph, rows in zip(dropped[hand], tokens[hand]):
            for line in paragraph[1:]:
                by_page[rows[0][0].page].append(line[1:])
        for lines in by_page.values():
            held = [any(len(word) > 1 and word[0] == "s" for word in line) for line in lines]
            rest = Counter(glyph for line, has in zip(lines, held) if not has for word in line for glyph in word if glyph in ("k", "t"))
            for line, has in zip(lines, held):
                if not has:
                    continue
                seen = Counter(glyph for word in line for glyph in word if glyph in ("k", "t"))
                lines_with += 1
                got.update(seen)
                if rest["k"] + rest["t"]:
                    expected += (seen["k"] + seen["t"]) * rest["t"] / (rest["k"] + rest["t"])
    print(f"  lines {lines_with}: t {got['t']} of {got['k'] + got['t']} ({100 * got['t'] / (got['k'] + got['t']):.1f} %); the other lines of the page give {expected:.1f}")

    print("\n# b  the paragraphs of a hand cut into runs of 15 free signs, one after another")
    for hand in ("1", "2", "3"):
        stream = []
        for page in pages.values():
            if page.hand != hand:
                continue
            for line in page.lines:
                if line.kind.startswith("P"):
                    stream += free(line.words)
        runs = [stream[start : start + 15] for start in range(0, len(stream) - 14, 15)]
        mixed = [run for run in runs if len({sign in ("t", "p") for sign in run}) == 2]
        clean = [run for run in mixed if changes(run) <= 2]
        by_looped = Counter(min(looped(run), 15 - looped(run)) for run in mixed)
        clean_by = Counter(min(looped(run), 15 - looped(run)) for run in clean)
        print(f"  hand {hand}: runs {len(runs)}, with both kinds {len(mixed)}, two changes round the run or fewer {len(clean)}")
        print("      by the size of the smaller kind (clean of all): " + "  ".join(f"{size}: {clean_by[size]} of {by_looped[size]}" for size in sorted(by_looped)))
        print("      the clean runs: " + "  ".join("".join(run) for run in clean))
        like = [run for run in mixed if 4 <= min(looped(run), 15 - looped(run))]
        print(f"      runs with 4 or more of each kind: {len(like)}, clean {sum(changes(run) <= 2 for run in like)}")

    print("\n# c  the two-legged free sign next to a p or an f: nearest on each side in the line")
    for name, pick in (("first lines of paragraphs", lambda paragraph: paragraph[:1]), ("other lines of paragraphs", lambda paragraph: paragraph[1:])):
        near, base = Counter(), Counter()
        for hand in HANDS:
            for paragraph in dropped[hand]:
                for line in pick(paragraph):
                    signs = free(line)
                    base.update(sign for sign in signs if sign in ("k", "t"))
                    for place, sign in enumerate(signs):
                        if sign not in ("p", "f"):
                            continue
                        before = next((other for other in reversed(signs[:place]) if other in ("k", "t")), None)
                        after = next((other for other in signs[place + 1 :] if other in ("k", "t")), None)
                        near.update((sign, other) for other in (before, after) if other)
        for leg in ("p", "f"):
            both = near[leg, "k"] + near[leg, "t"]
            print(f"  {name}, next to {leg}: t {near[leg, 't']} of {both} ({100 * near[leg, 't'] / both:.0f} %); t among the free two-legged signs {base['t']} of {base['k'] + base['t']} ({100 * base['t'] / (base['k'] + base['t']):.0f} %)")

    print("\n# d  f66r line by line: two-legged signs at open places and at forced places (rule of the report)")
    leaf = {line.locus: line.words for line in pages["f66r"].lines}
    signs_of_lines = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 195 l r t o x p d".split()
    sums = defaultdict(Counter)
    one_kind = [0, 0]
    for number, sign in zip(range(50, 82), signs_of_lines):
        open_signs, held = split(leaf[f"f66r.{number}"])
        stretch = "50-72" if number < 73 else "73-76" if number < 77 else "77-81"
        sums[stretch].update({"open k": open_signs.count("k"), "open t": open_signs.count("t"), "forced k": held.count("k"), "forced t": held.count("t")})
        if len(open_signs) >= 2:
            one_kind[1] += 1
            one_kind[0] += len(set(open_signs)) == 1
        print(f"  {number} {sign:<4} open {''.join(open_signs) or '-':<8} forced {''.join(held) or '-':<8}")
    for stretch, seen in sums.items():
        print(f"  lines {stretch}: open k {seen['open k']} t {seen['open t']}; forced places k {seen['forced k']} t {seen['forced t']}")
    print(f"  lines with two or more open signs that hold one of them only: {one_kind[0]} of {one_kind[1]}")

    print("\n# e  hand 5 and the leaf f66r: what stands before the two-legged sign")
    for name, texts in (("f66r, lines 50 to 81", [leaf[f"f66r.{n}"] for n in range(50, 82)]), ("hand 5, all paragraph lines", [line.words for page in pages.values() if page.hand == "5" for line in page.lines if line.kind.startswith("P")]), ("hand 4, all loci", [line.words for page in pages.values() if page.hand == "4" for line in page.lines])):
        seen = defaultdict(Counter)
        shown = defaultdict(list)
        for line in texts:
            for number, word in enumerate(line):
                for index, glyph in enumerate(word):
                    if glyph not in ("k", "t"):
                        continue
                    if index:
                        key = "after " + word[index - 1] + " inside"
                        if word[:2] == ("q", "o") and index == 2:
                            key = "after the start qo"
                    elif number:
                        key = "first after -" + line[number - 1][-1]
                    else:
                        key = "first sign of the line"
                    seen[key][glyph] += 1
                    shown[key].append("".join(word))
        print(f"  {name}:")
        for key in ("after l inside", "after y inside", "after o inside", "after the start qo", "after e inside", "after d inside", "after r inside", "after ch inside", "after sh inside", "first after -l", "first after -y", "first after -r", "first sign of the line"):
            if seen[key]:
                words = " ".join(shown[key]) if len(shown[key]) <= 14 else ""
                print(f"      {key:<24} k {seen[key]['k']:>3} t {seen[key]['t']:>3}  {words}")

    print("\n# f  what stands under the four c of the row when the inner disc is turned (rings 3 and 4 as one)")
    signs = json.loads((HERE / "wheel_inventory.json").read_text())
    for sign in signs:
        sign["angle"] = wheel_chance.LEGS.get((sign["band"], sign["item"]), sign["angle"])
        if sign["band"] == "prstenec3" and sign["item"] == "kedar":
            sign.update(item="tedar", sign="t")
    pack = json.loads(wheel_chance.PACK.read_text())
    cs = [item["middle"] for item in pack["row"] if item["sign"] == "c"]
    inner = [sign for sign in signs if sign["band"] in ("prstenec3", "prstenec4")]
    blocks = (("as drawn", 0.0, ""), ("rary: y under o and o under y", 107.8, "lines 50, 51: no ckh, no cth"), ("salf with y and f (RemoteFox's blocks)", 102.9, "lines 63, 64: none"), ("qolsa with o and x", 34.6, "lines 78, 79: cph"), ("raral with p and d", 300.5, "lines 80, 81: cth, ckh"))
    for name, turn, lines in blocks:
        under = []
        for c in cs:
            near = [f"{sign['item']}:{sign['sign']} (ring {sign['band'][-1]}, {wheel_chance.apart(sign['angle'] + turn, c):.1f} off)" for sign in inner if wheel_chance.apart(sign["angle"] + turn, c) <= 2.5]
            under.append(" + ".join(near) or "-")
        print(f"  {name}, turned by {turn}: " + " | ".join(under) + (f"    [{lines}]" if lines else ""))

    print("\n# g  the distances between an f or p and a t of the row")
    row = pack["row"]
    ones = [item["middle"] for item in row if item["sign"] in ("f", "p")]
    ts = [item["middle"] for item in row if item["sign"] == "t"]
    ks = [item["middle"] for item in row if item["sign"] == "k"]
    gaps = sorted((t - one) % 360 for one in ones for t in ts)
    print("  from f or p clockwise to t: " + " ".join(f"{gap:.1f}" for gap in gaps))
    for reach in (0.5, 1.0):
        covered = sum(any(wheel_chance.apart(step / 10, gap) <= reach for gap in gaps) for step in range(3600))
        print(f"  share of all distances that lie within {reach} of one of them: {covered / 36:.1f} % (1 in {3600 / covered:.0f})")
    print(f"  marks f and t of ring 4: {(121.1 - 15.5):.1f} apart by the legs, 104.7 by the middles of the ink")
    print(f"  marks k and t of ring 4: {(121.1 - 45.5):.1f} apart; row k to t clockwise: " + " ".join(f"{(t - k) % 360:.1f}" for k in ks for t in ts if (t - k) % 360 < 120))


def free(words: list[Word]) -> list[str]:
    found = []
    for number, word in enumerate(words):
        for place, glyph in enumerate(word):
            if glyph not in PLAIN:
                continue
            if glyph in ("k", "t") and forced(words, number, place):
                continue
            found.append(glyph)
    return found


def forced(words: list[Word], number: int, place: int) -> bool:
    word = words[number]
    if place == 0:
        return bool(number) and words[number - 1][-1] == "l"
    return word[place - 1] in ("l", "r", "d", "s", "sh") or word[:place] == ("q", "o") or word[place - 2 : place] in (("ch", "e"), ("sh", "e"))


def split(words: list[Word]) -> tuple[list[str], list[str]]:
    open_signs, held = [], []
    for number, word in enumerate(words):
        for place, glyph in enumerate(word):
            if glyph in ("k", "t"):
                (held if forced(words, number, place) else open_signs).append(glyph)
    return open_signs, held


def looped(run: list[str]) -> int:
    return sum(sign in ("t", "p") for sign in run)


def changes(run: list[str]) -> int:
    states = [sign in ("t", "p") for sign in run]
    return sum(state != states[number - 1] for number, state in enumerate(states))


if __name__ == "__main__":
    main()
