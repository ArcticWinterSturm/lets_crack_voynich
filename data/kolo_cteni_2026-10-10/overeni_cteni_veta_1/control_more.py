"""
Check 3, second part: what the numbers of control.py rest on.

1. Given that a source of three words has two places in other lines (class strict or loose), how many signs
   are right at place 2 when place 1 is taken as the table's output? If most such pairs give 15 of 17 or
   better, the 'test on a third writing' could hardly have failed.
2. The words of ring 3 dealt anew, only threes as common as the opening: places expected if the three word
   classes stood independently (runs of three in the book * share of each class among the words), and how
   many threes with at least half the opening's expectation have two places.
3. Where the book writes a tall sign straight before daiin (pdaiin, tdaiin, kdaiin, fdaiin) and the classes
   of the opening.
4. One repeated three-word opening among the paragraphs of the book: how often chance gives one. Null: the
   third words dealt anew among the openings (first two words kept), and the second and third words dealt
   anew independently; 2000 deals each; counted: deals with at least one repeated opening.
5. The table as a change from hand 1 to hands 2, 3, 5 on ordinary text (my own part of check 1): every word
   of a run of three of hand 1 that a line of hands 2 3 5 writes (class strict, place 1 in the order of the
   book), each rule alone: where the rule changes the word, does it come closer to the word of the place,
   stay as far, or go farther (glyph edit distance)?

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> > control_more_run.txt
"""

from __future__ import annotations

import sys
import random
import itertools
from collections import Counter
from collections import defaultdict

from common import RING3
from common import book
from common import d4
from common import loose
from common import glyphs
from common import strict
from common import untall
from common import distance
from common import d2_narrow
from common import d3_narrow
from common import d2_literal
from common import d3_literal
from common import words_of
from control import SOURCE
from control import LEFT_OUT
from control import index
from control import right
from control import windows

GOOD = 15 / 17


def main() -> None:
    lines = book()
    every = windows(lines)
    text_of = {(key, at): three for key, at, three in every}
    order = {key: at for at, key in enumerate(lines)}
    tables = {"strict": (strict, index(every, strict)), "loose": (loose, index(every, loose))}

    def places(source: tuple[str, ...], level: str, not_in: str | None = None) -> list[tuple[str, int]]:
        norm, table = tables[level]
        found = sorted(set(table.get(tuple(norm(w) for w in source), [])), key=lambda place: order[place[0]] * 100 + place[1])
        return [place for place in found if place[0] != not_in]

    print("==== 1. signs right at place 2, given that two places exist")
    for label, hands in (("hand 1", "1"), ("hands 2 and 3", "23")):
        sources = [(key, at, three) for key, at, three in every if lines[key].kind == "P" and lines[key].hand in hands and lines[key].page not in LEFT_OUT]
        for level in tables:
            shares = []
            changed = []
            for key, at, three in sources:
                found = places(three, level, not_in=key)
                if len(found) < 2:
                    continue
                one, two = text_of[found[0]], text_of[found[1]]
                size = sum(len(glyphs(w)) for w in one)
                share = right(one, two) / size
                shares.append(share)
                if sum(distance(glyphs(a), glyphs(b)) for a, b in zip(three, one)) >= 3:
                    changed.append(share)
            for name, values in (("all", shares), ("source > place 1 with three or more changes", changed)):
                values = sorted(values)
                if values:
                    print(
                        f"   {label}, {level}, {name}: {len(values)} sources; signs right at place 2: median {100 * values[len(values) // 2]:.0f} %,"
                        f" lower quarter {100 * values[len(values) // 4]:.0f} %; 15 of 17 or better in {100 * sum(v >= GOOD for v in values) / len(values):.0f} %"
                    )
    print()

    print("==== 2. ring 3 dealt anew, threes as common as the opening")
    words = [word for line in lines.values() if line.page != "f57v" for word in line.words]
    for level, (norm, _) in tables.items():
        share = Counter(norm(word) for word in words)
        for word in words:
            bare = untall(word)
            if bare:
                share[("first", norm(bare))] += 1

        def expected(three: tuple[str, ...]) -> float:
            first = share[norm(three[0])] + share[("first", norm(three[0]))]
            return len(every) * first * share[norm(three[1])] * share[norm(three[2])] / len(words) ** 3

        ring = words_of(RING3)
        threes = sorted({tuple(ring[i] for i in pick) for pick in itertools.permutations(range(len(ring)), 3)} - {SOURCE})
        real = expected(SOURCE)
        print(
            f"   {level}: the opening: class sizes {[share[norm(w)] for w in SOURCE]} (+ {share[('first', norm(SOURCE[0]))]} with a tall sign before the first),"
            f" places expected {real:.3f}, places found {len(places(SOURCE, level))}"
        )
        common = [three for three in threes if expected(three) >= real / 2]
        counts = Counter(min(len(places(three, level)), 2) for three in common)
        print(
            f"      different dealt threes {len(threes)}; with at least half that expectation {len(common)}: no place {counts[0]}, one {counts[1]}, two or more {counts[2]};"
            f" sum of their expectations {sum(expected(three) for three in common):.1f}, places found in all {sum(len(places(three, level)) for three in common)}"
        )
        for three in threes:
            found = places(three, level)
            if len(found) >= 2:
                print(f"      two or more: {' '.join(three)} (expected {expected(three):.3f}): " + "; ".join(f"{key} {' '.join(text_of[(key, at)])}{' ¶' if lines[key].opens and at == 0 else ''}" for key, at in found[:5]))
    print()

    print("==== 3. a tall sign straight before daiin, and the classes of the opening")
    for word in ("pdaiin", "tdaiin", "kdaiin", "fdaiin", "pdain", "tdain", "kdain", "pdar", "tdar", "kdar", "otey", "oteedy", "qoteedy", "ofchey", "opchedy", "opchey"):
        found = [(line.key, at, line) for line in lines.values() for at, w in enumerate(line.words) if w == word]
        heads = sum(line.opens and at == 0 for _, at, line in found)
        first_lines = sum(line.opens for _, _, line in found)
        hands = Counter(line.hand for _, _, line in found)
        where = ", ".join(key for key, _, _ in found[:6])
        print(f"   {word:8s} {len(found):4d} in the book; first word of a paragraph {heads}; in a first line of a paragraph {first_lines}; hands {dict(hands.most_common())}; {where}")
    print()

    print("==== 4. one repeated three-word opening among the paragraphs: how often by chance")
    firsts = [three for key, at, three in every if at == 0 and lines[key].opens and lines[key].kind == "P"]
    rng = random.Random(3)
    for level, (norm, _) in tables.items():
        forms = [(norm(untall(a) or a), norm(b), norm(c)) for a, b, c in firsts]
        real = sum(count > 1 for count in Counter(forms).values())
        pairs = sum(count > 1 for count in Counter(form[:2] for form in forms).values())
        thirds = [form[2] for form in forms]
        seconds = [form[1] for form in forms]
        dealt_third = dealt_both = 0
        deals = 2000
        for _ in range(deals):
            rng.shuffle(thirds)
            dealt_third += any(count > 1 for count in Counter((a, b, c) for (a, b, _), c in zip(forms, thirds)).values())
            rng.shuffle(seconds)
            dealt_both += any(count > 1 for count in Counter((a, b, c) for (a, _, _), b, c in zip(forms, seconds, thirds)).values())
        print(
            f"   {level}: {len(forms)} openings; repeated three-word openings {real}; repeated two-word openings {pairs};"
            f" deals with a repeated three-word opening: third words dealt {100 * dealt_third / deals:.1f} %, second and third dealt {100 * dealt_both / deals:.1f} %"
        )
    print()

    print("==== 5. each rule alone, from hand 1 to hands 2 3 5, on runs of three that both write (class strict)")
    rules = {"D2 as worded (te > tee)": d2_literal, "D2 narrowest (single e after t)": d2_narrow, "D3 as worded (d before the last y)": d3_literal, "D3 narrowest (final ey > edy)": d3_narrow, "D4 (f > p)": d4}
    pairs = []
    for key, at, three in every:
        line = lines[key]
        if line.kind != "P" or line.hand != "1" or line.page in LEFT_OUT:
            continue
        found = [place for place in places(three, "strict", not_in=key) if lines[place[0]].hand in "235" and lines[place[0]].page not in LEFT_OUT]
        if found:
            pairs += list(zip(three, text_of[found[0]]))
    print(f"   word pairs (hand 1 form, form of hands 2 3 5): {len(pairs)}; the same form {sum(a == b for a, b in pairs)}")
    for name, rule in rules.items():
        outcome = Counter()
        for source, page in pairs:
            made = rule(source)
            if made == source:
                continue
            before, after = distance(glyphs(source), glyphs(page)), distance(glyphs(made), glyphs(page))
            outcome["closer" if after < before else "as far" if after == before else "farther"] += 1
        print(f"   {name:36s} changes {sum(outcome.values()):3d} words: closer {outcome['closer']}, as far {outcome['as far']}, farther {outcome['farther']}")
    kinds = Counter()
    for source, page in pairs:
        if source != page:
            kinds[(source, page)] += 1
    print("   commonest changed pairs: " + ", ".join(f"{a}>{b} {n}" for (a, b), n in kinds.most_common(14)))


if __name__ == "__main__":
    sys.exit(main())
