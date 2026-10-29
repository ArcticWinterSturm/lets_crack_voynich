"""
Does the first glyph of a line change the relations inside the line, with the frequencies left as they are?

What was measured about the first glyph of the line so far (scripts/line_groups.py, scripts/line_key.py,
scripts/group_keys.py) is whether the words of the line differ in their shares and whether shapes are renamed.
A key that mixes something else passes all of that: it can leave every share alone and change which part goes
with which, how neighbours follow each other, or where in the line a thing stands (RemoteFox, 3 Oct 2026).

For every relation X -> Y of the list below: how much the relation itself differs between the groups of lines,
I(Y; first glyph | X) - I(Y; first glyph). The second term takes out a share of Y that only goes up or down
with the group (which the first run of this script, without it, counted as a changed relation); what is left
is positive when X and Y go together differently under different first glyphs. Lines that begin with a tall
glyph are left out: they are the first lines of paragraphs, where p and f gather in the whole line (FAKTA E5).
Measured over the words of the line after the first one. Relations:
- inside a word: beginning -> core, core -> ending, beginning -> ending,
- between neighbours: last glyph -> first glyph of the next word (the seam), ending -> next beginning, ending
  -> next core, core -> next core, ending -> next ending, tall glyph -> tall glyph of the next word,
- by the place in the line (second word, third, ..., last): place -> beginning, place -> ending, place -> tall
  glyph, place -> core.
Null: the first glyphs dealt anew among the lines of the same page (the lines stay as they are).

Planted control, invisible to the shares: in every line the beginnings of the words after the first are moved
along the line by a number of places given by the first glyph of the line (0, 1 or 2; the beginnings that fall
off the end come back at the front). Every line keeps its beginnings, cores and endings; only their pairing
and the seam move.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_key_relations.py > line_key_relations_run.txt
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from label_pages import read
from word_parts import parts
from null_readings import TALL
from null_readings import MERGE
from collections import defaultdict
from word_parts import PREFIXES

HANDS = ("1", "2", "3")
DEALS = 200
GROUPS = 6
CORES = 12
PLACES = 6
SHIFTS = 3

Glyphs = tuple[str, ...]
Line = tuple[int, str, list[Glyphs]]
Item = tuple[int, object, object]


def main() -> None:
    for hand in HANDS:
        lines = lines_of(hand)
        rng = random.Random(hand)
        print(f"\nhand {hand}: {len(lines)} lines not beginning with a tall glyph; bits by which a relation differs between lines by their first glyph, against the first glyphs dealt among the lines of a page")
        show("as written", lines, rng)
        show("planted: beginnings moved along the line by the key", shifted(lines), rng)


def lines_of(hand: str) -> list[Line]:
    out = []
    for number, page in enumerate(read().values()):
        if page.hand != hand:
            continue

        for line in page.lines:
            words = [tuple(MERGE.get(g, g) for g in w) for w in line.words]
            if line.kind.startswith("P") and len(words) >= 4 and words[0][0] not in TALL:
                out.append((number, words[0][0], words))
    common = [g for g, _ in Counter(first for _, first, _ in out).most_common(GROUPS)]
    return [(page, first if first in common else "other", words) for page, first, words in out]


def shifted(lines: list[Line]) -> list[Line]:
    step = {g: i % SHIFTS for i, g in enumerate(sorted({first for _, first, _ in lines}))}
    out = []
    for page, first, words in lines:
        rest = words[1:]
        cut = [parts_of(w) for w in rest]
        move = step[first] % len(rest)
        begins = [c[0] for c in cut]
        begins = begins[-move:] + begins[:-move] if move else begins
        out.append((page, first, [words[0]] + [b + c[1] + c[2] for b, c in zip(begins, cut)]))
    return out


def parts_of(word: Glyphs) -> tuple[Glyphs, Glyphs, Glyphs]:
    prefix = next((p for p in PREFIXES if word[: len(p)] == p and len(word) > len(p)), ())
    begin, core, ending = parts(word)
    rest = word[len(prefix) :]
    size = len(rest) - (0 if ending == "-" else sum(1 for _ in _glyphs_of(rest, ending)))
    return prefix, rest[:size], rest[size:]


def _glyphs_of(rest: Glyphs, ending: str) -> Glyphs:
    for size in range(1, len(rest) + 1):
        if "".join(rest[-size:]) == ending:
            return rest[-size:]
    return ()


def show(label: str, lines: list[Line], rng: random.Random) -> None:
    cores = {c for c, _ in Counter(parts(w)[1] for _, _, words in lines for w in words[1:]).most_common(CORES)}
    relations = relations_of(lines, cores)
    groups = [first for _, first, _ in lines]
    pages = [page for page, _, _ in lines]
    deals = [dealt(groups, pages, rng) for _ in range(DEALS)]
    print(f"  {label}")
    for name, items in relations.items():
        real = added(items, groups)
        null = [added(items, deal) for deal in deals]
        spread = statistics.stdev(null)
        print(f"    {name:<28} {real:.4f}   (dealt {statistics.fmean(null):.4f} ± {spread:.4f})   z {(real - statistics.fmean(null)) / spread:+.1f}")


def relations_of(lines: list[Line], cores: set[str]) -> dict[str, list[Item]]:
    out = defaultdict(list)
    for number, (_, _, words) in enumerate(lines):
        rest = words[1:]
        cut = [parts(w) for w in rest]
        cut = [(b, c if c in cores else "other", e) for b, c, e in cut]
        tall = [any(g in TALL for g in w) for w in rest]
        for at, (word, (begin, core, ending)) in enumerate(zip(rest, cut)):
            place = "last" if at == len(rest) - 1 else min(at, PLACES)
            out["beginning -> core"].append((number, begin, core))
            out["core -> ending"].append((number, core, ending))
            out["beginning -> ending"].append((number, begin, ending))
            out["place -> beginning"].append((number, place, begin))
            out["place -> ending"].append((number, place, ending))
            out["place -> core"].append((number, place, core))
            out["place -> tall glyph"].append((number, place, tall[at]))
            if at + 1 < len(rest):
                following = cut[at + 1]
                out["seam: last -> next first"].append((number, word[-1], rest[at + 1][0]))
                out["ending -> next beginning"].append((number, ending, following[0]))
                out["ending -> next core"].append((number, ending, following[1]))
                out["core -> next core"].append((number, core, following[1]))
                out["ending -> next ending"].append((number, ending, following[2]))
                out["tall -> next tall"].append((number, tall[at], tall[at + 1]))
    return out


def dealt(groups: list[str], pages: list[int], rng: random.Random) -> list[str]:
    pools = defaultdict(list)
    for group, page in zip(groups, pages):
        pools[page].append(group)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[page].pop() for page in pages]


def added(items: list[Item], groups: list[str]) -> float:
    """
    I(Y; group of the line | X) - I(Y; group of the line), plug-in, in bits an item.
    """
    xyg, xy, xg, x = Counter(), Counter(), Counter(), Counter()
    yg, y, g = Counter(), Counter(), Counter()
    for line, left, right in items:
        group = groups[line]
        xyg[left, right, group] += 1
        xy[left, right] += 1
        xg[left, group] += 1
        x[left] += 1
        yg[right, group] += 1
        y[right] += 1
        g[group] += 1

    n = len(items)
    held = sum(c * math.log2(c * x[left] / (xy[left, right] * xg[left, group])) for (left, right, group), c in xyg.items()) / n
    bare = sum(c * math.log2(c * n / (y[right] * g[group])) for (right, group), c in yg.items()) / n
    return held - bare


if __name__ == "__main__":
    main()
