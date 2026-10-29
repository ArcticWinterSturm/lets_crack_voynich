"""
Check 3 of the reading 'veta': the same kind of reading on text that cannot mean it.

The reading: three neighbouring words of ring 3 (source), a line that writes them with changes of dress
(place 1, f66r.50), a table of the changes built on that pair, and a second place found by searching the book
(place 2, f86v5.7) on which the table is 'tested': 15 of 17 signs right.

Part 1, what 15 of 17 is worth. The table's output on f86v5.7 is the first three words of f66r.50, so the
'test' compares two lines of the book. Controls that never saw f66r.50 or the ring:
  (a) no table: the ring words as they stand;
  (b) the commonest forms: the commonest tall sign before the first word of a paragraph + the commonest word
      of class A, the commonest word of class B, the commonest word of class C, counted in text of language B
      with f66r and f86v5 left out;
  (c) a member of each class drawn by its frequency in that text: the whole distribution of 'signs right'.
Classes as the reader searched (formula3.py): A = d + aiin|ain|air|aiir|ar, B = (q)o + k|t + e{1,3} + (d)y,
C = (q)o + p|t|k|f + ch + e{1,3} + (d)y. Signs right = 17 - glyph edit distance summed over the three words.

Part 2, the same reading elsewhere. Every place of the book (lines of all loci but f57v) where three
neighbouring words write a source of three words, with the freedom of the proposal: strict = q before o,
number of e, edy as ey, k as t, p as f, a tall sign before the first word; loose = strict + aiin ain air aiir
ar as one sign + every tall sign as one (what f95v1.8 needs). Sources:
  the opening of ring 3; every other run of three neighbouring words of rings 1 and 3 (marks stepped over);
  the words of ring 3 dealt anew: every ordered three of its 18 words (4896);
  a stretch of another page: every three neighbouring words of paragraph text of hand 1 (who wrote the wheel)
  and of hands 2 and 3, places counted in other lines only.
For a source with two places the reading is built as the proposal's: changes = glyph edits source > place 1,
rules = different kinds of edit among them, signs right at place 2 = glyphs of place 1 - edits place 1 >
place 2. 'As good as the proposal' = at least 3 changes, no more rules than 4, at least 15/17 of signs right.
Places are taken in the order of the book, not picked.

Nothing else is merged. Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> > control_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import itertools
from collections import Counter
from collections import defaultdict

from common import RING1
from common import RING3
from common import book
from common import edits
from common import loose
from common import glyphs
from common import strict
from common import untall
from common import distance
from common import words_of

A = re.compile(r"^d(aiin|ain|air|aiir|ar)$")
B = re.compile(r"^q?o[kt]e{1,3}d?y$")
C = re.compile(r"^q?o[ptkf]che{1,3}d?y$")
TABLE = ("pdaiin", "oteedy", "opchedy")
SOURCE = ("daiin", "otey", "ofchey")
PAGE = ("pdaiin", "qoteedy", "opchey")
LEFT_OUT = ("f57v", "f66r", "f86v5")
GOOD = 15 / 17


def main() -> None:
    lines = book()
    worth(lines)
    elsewhere(lines)


def right(first: tuple[str, ...], second: tuple[str, ...]) -> int:
    return sum(len(glyphs(a)) for a in first) - sum(distance(glyphs(a), glyphs(b)) for a, b in zip(first, second))


def worth(lines: dict) -> None:
    print("==== part 1: what '15 of 17 signs right' on f86v5.7 is worth")
    total = sum(len(glyphs(w)) for w in TABLE)
    print(f"   table output {' '.join(TABLE)} ({total} glyphs) against f86v5.7 {' '.join(PAGE)}: signs right {right(TABLE, PAGE)} of {total}")
    print(f"   (a) no table, ring words {' '.join(SOURCE)}: left wrong {sum(distance(glyphs(a), glyphs(b)) for a, b in zip(SOURCE, PAGE))}, signs right on the same count {total - sum(distance(glyphs(a), glyphs(b)) for a, b in zip(SOURCE, PAGE))} of {total}")
    for label, hands in (("language B, hands 2 3 5", "235"), ("hand 2 alone (the hand of f86v5)", "2"), ("hand 1 (the hand of the wheel)", "1")):
        text = [line for line in lines.values() if line.kind == "P" and line.hand in hands and line.page not in LEFT_OUT]
        pools = {
            "first lines of paragraphs": [line for line in text if line.opens],
            "all lines": text,
        }
        tall = Counter(line.words[0][0] if line.words[0][0] in "ptkf" else "" for line in text if line.opens)
        for pool_name, pool in pools.items():
            words = [word for line in pool for at, word in enumerate(line.words) if not (line.opens and at == 0)]
            members = [Counter(w for w in words if pattern.match(w)) for pattern in (A, B, C)]
            if not all(members):
                print(f"   {label}, {pool_name}: a class is empty {[sum(m.values()) for m in members]}")
                continue
            common = (tall.most_common(1)[0][0] + members[0].most_common(1)[0][0], members[1].most_common(1)[0][0], members[2].most_common(1)[0][0])
            print(f"   {label}, {pool_name}: class sizes A {sum(members[0].values())} B {sum(members[1].values())} C {sum(members[2].values())}; tall sign before a paragraph {dict(tall.most_common())}")
            print(f"      (b) commonest forms: {' '.join(common)}: signs right on f86v5.7 {right(common, PAGE)} of {sum(len(glyphs(w)) for w in common)}, on f66r.50 {right(common, TABLE)} of {sum(len(glyphs(w)) for w in common)}")
            for target_name, target in (("f86v5.7", PAGE), ("f66r.50", TABLE)):
                spread = Counter()
                weight = sum(tall.values()) * sum(members[0].values()) * sum(members[1].values()) * sum(members[2].values())
                for (sign, n0), (a, n1), (b, n2), (c, n3) in itertools.product(tall.items(), members[0].items(), members[1].items(), members[2].items()):
                    drawn = (sign + a, b, c)
                    wrong = sum(distance(glyphs(x), glyphs(y)) for x, y in zip(drawn, target))
                    spread[wrong] += n0 * n1 * n2 * n3 / weight
                mean = sum(wrong * share for wrong, share in spread.items())
                at_most = lambda limit: sum(share for wrong, share in spread.items() if wrong <= limit)
                print(
                    f"      (c) a drawn member of each class against {target_name}: mean left wrong {mean:.2f};"
                    f" left wrong at most 2 (15 of 17 or better) in {100 * at_most(2):.1f} %, at most 3 in {100 * at_most(3):.1f} %, at most 5 (as the bare ring words) in {100 * at_most(5):.1f} %"
                )
    print()


def windows(lines: dict, pages_out: tuple[str, ...] = ("f57v",)) -> list[tuple[str, int, tuple[str, str, str]]]:
    found = []
    for line in lines.values():
        if line.page in pages_out:
            continue
        for at in range(len(line.words) - 2):
            three = line.words[at : at + 3]
            if all("?" not in w for w in three):
                found.append((line.key, at, tuple(three)))
    return found


def index(every: list, norm) -> dict[tuple, list[tuple[str, int]]]:
    places = defaultdict(list)
    for key, at, three in every:
        places[tuple(norm(w) for w in three)].append((key, at))
        bare = untall(three[0])
        if bare:
            places[(norm(bare), norm(three[1]), norm(three[2]))].append((key, at))
    return places


def elsewhere(lines: dict) -> None:
    print("==== part 2: the same reading on other sources")
    every = windows(lines)
    text_of = {(key, at): three for key, at, three in every}
    print(f"   runs of three neighbouring words in the book (f57v left out): {len(every)}")
    indexes = {"strict": (strict, index(every, strict)), "loose": (loose, index(every, loose))}

    def places(source: tuple[str, ...], level: str, not_in: str | None = None) -> list[tuple[str, int]]:
        norm, table = indexes[level]
        found = sorted(set(table.get(tuple(norm(w) for w in source), [])), key=lambda place: order[place[0]] * 100 + place[1])
        return [place for place in found if place[0] != not_in]

    order = {key: at for at, key in enumerate(lines)}

    print("-- the opening of ring 3")
    for level in indexes:
        found = places(SOURCE, level)
        print(f"   {level}: {len(found)} places: " + "; ".join(f"{key} word {at + 1} {' '.join(text_of[(key, at)])}{' (opens a paragraph)' if lines[key].opens and at == 0 else ''}" for key, at in found))
    print(f"   built as the proposal: {describe(SOURCE, places(SOURCE, 'strict'), text_of)}")

    print("-- every other run of three neighbouring words of rings 1 and 3 (marks stepped over, each ring a circle)")
    runs = []
    for name, ring in (("ring 3", words_of(RING3)), ("ring 1", words_of(RING1))):
        for at in range(len(ring)):
            run = tuple(ring[(at + step) % len(ring)] for step in range(3))
            if run != SOURCE:
                runs.append((name, run))
    for level in indexes:
        counts = Counter(min(len(places(run, level)), 2) for _, run in runs)
        print(f"   {level}: {len(runs)} runs; with no place {counts[0]}, one place {counts[1]}, two or more {counts[2]}")
        for name, run in runs:
            found = places(run, level)
            if found:
                print(f"      {name} {' '.join(run)}: {len(found)}: " + "; ".join(f"{key} {' '.join(text_of[(key, at)])}" for key, at in found[:4]))

    print("-- the words of ring 3 dealt anew: every ordered three of its 18 words")
    ring = words_of(RING3)
    threes = [tuple(ring[i] for i in pick) for pick in itertools.permutations(range(len(ring)), 3)]
    threes = [three for three in threes if three != SOURCE]
    for level in indexes:
        counts = Counter()
        good = []
        opening = 0
        for three in threes:
            found = places(three, level)
            counts[min(len(found), 2)] += 1
            if len(found) >= 2:
                opening += sum(lines[key].opens and at == 0 for key, at in found) >= 2
                verdict = judged(three, found, text_of)
                if verdict[0]:
                    good.append((three, found, verdict))
        print(
            f"   {level}: {len(threes)} threes; no place {counts[0]}, one place {counts[1]}, two or more {counts[2]} ({100 * counts[2] / len(threes):.2f} %);"
            f" two or more places that open a paragraph {opening}; as good as the proposal {len(good)}"
        )
        shown = {}
        for three, found, verdict in good:
            shown.setdefault(tuple(sorted(three)), (three, found, verdict))
        for three, found, verdict in list(shown.values())[:8]:
            print(f"      {' '.join(three)}: {describe(three, found, text_of)}")

    print("-- a stretch of another page: every run of three neighbouring words of paragraph text, places in other lines")
    rng = random.Random(7)
    for label, hands in (("hand 1", "1"), ("hands 2 and 3", "23")):
        sources = [(key, at, three) for key, at, three in every if lines[key].kind == "P" and lines[key].hand in hands and lines[key].page not in LEFT_OUT]
        for level in indexes:
            counts = Counter()
            good = []
            changed = Counter()
            for key, at, three in sources:
                found = places(three, level, not_in=key)
                counts[min(len(found), 2)] += 1
                if len(found) >= 2:
                    verdict = judged(three, found, text_of)
                    changed[min(verdict[1], 5)] += 1
                    if verdict[0]:
                        good.append((key, at, three, found))
            print(
                f"   {label}, {level}: {len(sources)} runs; in no other line {counts[0]}, in one {counts[1]}, in two or more {counts[2]} ({100 * counts[2] / len(sources):.2f} %);"
                f" of those by changes source > place 1 {dict(sorted(changed.items()))} (5 = five or more); as good as the proposal {len(good)} ({100 * len(good) / len(sources):.2f} %)"
            )
            for key, at, three, found in rng.sample(good, min(6, len(good))):
                print(f"      {key} word {at + 1} {' '.join(three)}: {describe(three, found, text_of)}")
    print()
    print("-- openings of paragraphs (first three words) that stand at more than one paragraph")
    firsts = [(key, at, three) for key, at, three in every if at == 0 and lines[key].opens and lines[key].kind == "P"]
    for level, (norm, _) in indexes.items():
        seen = defaultdict(list)
        for key, at, three in firsts:
            bare = untall(three[0]) or three[0]
            seen[(norm(bare), norm(three[1]), norm(three[2]))].append(key)
        again = {k: v for k, v in seen.items() if len(v) > 1}
        print(f"   {level} (tall sign before the first word taken off): {len(firsts)} openings, repeated {len(again)}: " + "; ".join(f"{' '.join(k)} at {', '.join(v)}" for k, v in again.items()))


def judged(source: tuple[str, ...], found: list[tuple[str, int]], text_of: dict) -> tuple[bool, int, int, float]:
    one, two = text_of[found[0]], text_of[found[1]]
    kinds = [edit for a, b in zip(source, one) for edit in edits(glyphs(a), glyphs(b))]
    size = sum(len(glyphs(w)) for w in one)
    share = right(one, two) / size
    return len(kinds) >= 3 and len(set(kinds)) <= 4 and share >= GOOD, len(kinds), len(set(kinds)), share


def describe(source: tuple[str, ...], found: list[tuple[str, int]], text_of: dict) -> str:
    if len(found) < 2:
        return "fewer than two places"
    one, two = text_of[found[0]], text_of[found[1]]
    kinds = [edit for a, b in zip(source, one) for edit in edits(glyphs(a), glyphs(b))]
    size = sum(len(glyphs(w)) for w in one)
    return (
        f"place 1 {found[0][0]} {' '.join(one)}; table of {len(set(kinds))} rules for {len(kinds)} changes ({' '.join(sorted(set(kinds)))});"
        f" place 2 {found[1][0]} {' '.join(two)}: signs right {right(one, two)} of {size}; places in all {len(found)}"
    )


if __name__ == "__main__":
    sys.exit(main())
