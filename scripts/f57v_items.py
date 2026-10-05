"""
What do the items "single glyphs + word" on f57v say? (RemoteFox, 5 Oct 2026)

In rings 1 and 3 of f57v single glyphs (marks) stand in ones, twos and threes with a word after them:
[o][d] soefchees, [s][y] daiir ... Question: is the word made from its marks, indexed by them, or do the marks
belong to the word before them? Every idea is stated as a rule, applied to all items and counted.

Items: two sets. "scan" = every run of single glyphs followed by a word in the pieces measured from the scan
(f57v_prstence.tsv, 20 items); "transliteration" = the 15 items the transliteration itself separates
(f57v_polozky.tsv, source "prepis"). The word before an item is the piece before its first mark on the scan.

Controls for the rules on items:
- (a) the groups of marks dealt again among the items (words and the words before them stay),
- (b) every word, and the word before it, replaced by a random word of the manuscript of the same number of
  glyphs (drawn by tokens, all loci, f57v left out).
For both the mean count and the share of runs with a count as high as the real one are printed. Rules about
which words follow marks are compared with the other words of the same two rings. Rings against each other are
compared with the same rings turned by 15 to 345 degrees. Ring 4 against the row of seventeen and against the
marks of rings 1 and 3 is compared with ring 4 in shuffled order.

Independent places: (1) the loose single glyphs of ordinary paragraph text (about 3 % of the pieces) and of the
ring and ray texts of other pages, with the single glyphs dealt again among their places inside the hand;
(2) the two columns of f66r, with the words dealt
again among their places (as in glossary_f66r.py).

Nothing is merged: raw EVA glyphs (ch, sh, ckh.., runs of i as one glyph, a rare sign @NNN; as one glyph on
f57v; the reader of the rest of the manuscript drops words with a rare sign). Alternative readings: the first.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_items.py > f57v_items_run.txt
"""

from __future__ import annotations

import re
import csv
import random
import statistics
from slot_rings import cut
from typing import Callable
from label_pages import read
from word_parts import parts
from collections import Counter
from glossary_f66r import GLYPH
from glossary_f66r import PLACE
from glossary_f66r import WORDS
from dataclasses import dataclass

Word = tuple[str, ...]
Rule = Callable[[Word, Word, "Word | None"], bool]

GLYPHS = re.compile(r"@\d+;|c[ktpf]h|ch|sh|i+|[a-zA-Z]")
ROW = "o l d r v x k m p @169; t r @170; @171; y c @172;".split()
BEGINNINGS = ("o", "d", "y", "s", "q")
DEALS = 10000
DRAWS = 2000
PAD = 3.0
NEAR = 8.0
TURNS = range(15, 346)


def main() -> None:
    rng = random.Random(1)
    pages = read()
    rings = read_rings()
    known = Counter(w for name, page in pages.items() if name != "f57v" for line in page.lines for w in line.words)
    by_length: dict[int, list[Word]] = {}
    for word, count in known.items():
        by_length.setdefault(len(word), []).extend([word] * count)
    sets = {"scan": items_of_scan(rings), "transliteration": items_of_transliteration(rings)}

    list_items(sets, known)
    rules = item_rules(known)
    for name, items in sets.items():
        print(f"\n== rules on the items, set \"{name}\" ({len(items)} items; with a word before: {sum(i.before is not None for i in items)})")
        print(f"   {'rule':<58}{'fits':>5}{'(a) marks dealt again':>24}{'(b) random words':>20}")
        for title, rule in rules.items():
            fits = [i for i in items if rule(i.marks, i.word, i.before)]
            dealt = marks_dealt_again(items, rule, rng)
            drawn = words_drawn_again(items, rule, by_length, rng)
            print(f"   {title:<58}{len(fits):>5}{statistics.mean(dealt):>10.2f} {share(dealt, len(fits)):>12}{statistics.mean(drawn):>8.2f} {share(drawn, len(fits)):>11}   {' '.join(show(i) for i in fits)}")
        group_is_a_word(items, known, rng)
        marks_against_length(items, rng)
        same_mark_same_edge(items, rng)
        same_group_like_word(items, rng)
    words_after_marks(rings, sets["scan"], known, by_length, rng)
    word_before_against_word_after(rings, rng)
    rings_at_the_same_angle(rings)
    ring_four(rings, rng)
    inventory(pages, rings)
    loose_glyphs_of_text(pages, known, sets, rng)
    columns_of_f66r(pages, sets, rng)


def list_items(sets: dict[str, list[Item]], known: Counter) -> None:
    for name, items in sets.items():
        print(f"== items, set \"{name}\": ring, angles, marks, word, word before; times in the manuscript outside f57v; beginning core ending; fits the slot pattern")
        for i in items:
            before = "".join(i.before) if i.before else "-"
            print(f"   {i.ring}  {i.start:6.1f}-{i.end:6.1f}  {'[' + ']['.join(i.marks) + ']':<14}{''.join(i.word):<11}before {before:<10} word {known[i.word]:>4}x  marks+word {known[i.marks + i.word]:>3}x  {' '.join(parts(i.word)):<16} {'fits' if cut(i.word) else 'no'}")


def item_rules(known: Counter) -> dict[str, Rule]:
    """
    The rules that say yes or no for one item; the word before is None at the start of a ring.
    """
    return {
        "1 word begins with the first mark": lambda m, w, b: w[0] == m[0],
        "2 word ends with the last mark": lambda m, w, b: w[-1] == m[-1],
        "3 word holds every one of its marks": lambda m, w, b: all(g in w for g in m),
        "4 word holds at least one of its marks": lambda m, w, b: any(g in w for g in m),
        "5 marks + word written together is a word elsewhere": lambda m, w, b: known[m + w] > 0,
        "6 marks backwards + word is a word elsewhere": lambda m, w, b: known[m[::-1] + w] > 0,
        "7 first mark + word + last mark is a word elsewhere": lambda m, w, b: len(m) > 1 and known[m[:1] + w + m[-1:]] > 0,
        "8 word before ends with one of the marks": lambda m, w, b: b is not None and b[-1] in m,
        "9 word before ends with the last mark": lambda m, w, b: b is not None and b[-1] == m[-1],
        "10 word before holds every one of the marks": lambda m, w, b: b is not None and all(g in b for g in m),
        "11 word before + marks written together is a word": lambda m, w, b: b is not None and known[b + m] > 0,
        "12 word before ends as the word begins (seam skipped)": lambda m, w, b: b is not None and b[-1] == w[0],
    }


def marks_dealt_again(items: list[Item], rule: Rule, rng: random.Random) -> list[int]:
    table = [[rule(a.marks, b.word, b.before) for b in items] for a in items]
    order = list(range(len(items)))
    counts = []
    for _ in range(DEALS):
        rng.shuffle(order)
        counts.append(sum(table[a][b] for b, a in enumerate(order)))

    return counts


def words_drawn_again(items: list[Item], rule: Rule, by_length: dict[int, list[Word]], rng: random.Random) -> list[int]:
    counts = []
    for _ in range(DRAWS):
        count = 0
        for i in items:
            before = rng.choice(by_length[len(i.before)]) if i.before else None
            count += rule(i.marks, rng.choice(by_length[len(i.word)]), before)
        counts.append(count)

    return counts


def group_is_a_word(items: list[Item], known: Counter, rng: random.Random) -> None:
    groups = [i.marks for i in items if len(i.marks) > 1]
    real = sum(known[g] > 0 for g in groups)
    pool = [g for group in groups for g in group]
    mixed = []
    for _ in range(DEALS):
        rng.shuffle(pool)
        dealt, at = [], 0
        for group in groups:
            dealt.append(tuple(pool[at : at + len(group)]))
            at += len(group)
        mixed.append(sum(known[g] > 0 for g in dealt))
    print(f"   13 the group of marks is itself a word elsewhere: {real} of {len(groups)} groups of two or three ({' '.join(''.join(g) + ':' + str(known[g]) for g in groups)}); the same marks dealt among the places: {statistics.mean(mixed):.2f}, as many in {share(mixed, real)}")
    firsts = Counter(g[0] for g in groups)
    lasts = Counter(g[-1] for g in groups)
    print(f"      first marks {dict(firsts)}   last marks {dict(lasts)}")


def marks_against_length(items: list[Item], rng: random.Random) -> None:
    sizes = [len(i.marks) for i in items]
    lengths = [len(i.word) for i in items]
    real = statistics.correlation(sizes, lengths)
    mixed = []
    for _ in range(DEALS):
        rng.shuffle(sizes)
        mixed.append(statistics.correlation(sizes, lengths))
    print(f"   14 number of marks against number of glyphs of the word: correlation {real:+.2f}; dealt again as far from zero in {sum(abs(m) >= abs(real) for m in mixed) / DEALS:.0%}")


def same_mark_same_edge(items: list[Item], rng: random.Random) -> None:
    """
    A table read by coordinates would give the same edge of the word for the same mark at the same place.
    """

    def agreeing(groups: list[Word]) -> tuple[int, int]:
        pairs = [(a, b) for a in range(len(items)) for b in range(a + 1, len(items))]
        first = [(a, b) for a, b in pairs if groups[a][0] == groups[b][0]]
        last = [(a, b) for a, b in pairs if groups[a][-1] == groups[b][-1]]
        return sum(items[a].word[0] == items[b].word[0] for a, b in first) + sum(items[a].word[-1] == items[b].word[-1] for a, b in last), len(first) + len(last)

    groups = [i.marks for i in items]
    real, pairs = agreeing(groups)
    mixed = []
    for _ in range(2000):
        rng.shuffle(groups)
        mixed.append(agreeing(groups)[0])
    print(f"   15 same first mark -> same first glyph of the word, same last mark -> same last glyph: {real} of {pairs} pairs of items; dealt again {statistics.mean(mixed):.2f}, as many in {share(mixed, real)}")


def same_group_like_word(items: list[Item], rng: random.Random) -> None:
    def likeness(groups: list[Word]) -> float:
        values = [alike(items[a].word, items[b].word) for a in range(len(items)) for b in range(a + 1, len(items)) if groups[a] == groups[b]]
        return statistics.mean(values) if values else 0.0

    groups = [i.marks for i in items]
    twins = [(show(a), show(b)) for n, a in enumerate(items) for b in items[n + 1 :] if a.marks == b.marks]
    real = likeness(groups)
    mixed = []
    for _ in range(DEALS):
        rng.shuffle(groups)
        mixed.append(likeness(groups))
    print(f"   16 the same group of marks -> a like word: likeness {real:.2f} over {len(twins)} pairs {twins}; dealt again {statistics.mean(mixed):.2f}, as high in {sum(m >= real for m in mixed) / DEALS:.0%}")


def words_after_marks(rings: dict[int, list[Piece]], items: list[Item], known: Counter, by_length: dict[int, list[Word]], rng: random.Random) -> None:
    """
    Are the words after marks another kind of word than the other words of rings 1 and 3?
    """
    after = [i.word for i in items]
    all_words = [p.glyphs for ring in (1, 3) for p in rings[ring] if len(p.glyphs) > 1]
    rest = list(all_words)
    for word in after:
        rest.remove(word)
    measures: dict[str, Callable[[Word, int], bool]] = {
        "17 word has no beginning (qo o q d y s)": lambda w, own: parts(w)[0] == "-",
        "18 word is nowhere else in the manuscript": lambda w, own: known[w] - own == 0,
        "19 word stands fewer than 5 times elsewhere": lambda w, own: known[w] - own < 5,
        "20 word does not fit the slot pattern": lambda w, own: cut(w) is None,
        "21 word begins with a glyph that seldom begins a word (r l e k t)": lambda w, own: w[0] in ("r", "l", "e", "k", "t"),
    }
    print(f"\n== the words after marks ({len(after)}) against the other words of rings 1 and 3 ({len(rest)}); control: {len(after)} of the {len(all_words)} words picked at random; random words of the manuscript of the same length")
    for title, measure in measures.items():
        real = sum(measure(w, 0) for w in after)
        picked = [sum(measure(w, 0) for w in rng.sample(all_words, len(after))) for _ in range(DEALS)]
        drawn = [sum(measure(rng.choice(by_length[len(w)]), 1) for w in after) for _ in range(DRAWS)]
        print(f"   {title:<68} after marks {real:>2} of {len(after)}, other words {sum(measure(w, 0) for w in rest):>2} of {len(rest)}; picked at random {statistics.mean(picked):.2f}, as many in {share(picked, real)}; random words {statistics.mean(drawn):.2f}, as many in {share(drawn, real)}")
    lengths = [len(w) for w in after]
    picked = [statistics.mean(len(w) for w in rng.sample(all_words, len(after))) for _ in range(DEALS)]
    print(f"   22 mean number of glyphs: after marks {statistics.mean(lengths):.2f}, other words {statistics.mean(len(w) for w in rest):.2f}; picked at random as long in {sum(p >= statistics.mean(lengths) for p in picked) / DEALS:.2%}")
    fourth = [b.glyphs for a, b in zip(rings[4], rings[4][1:]) if len(a.glyphs) == 1 and len(b.glyphs) > 1]
    others = [p.glyphs for p in rings[4] if len(p.glyphs) > 1 and p.glyphs not in fourth]
    lines = transliterated_rings()
    marked = [b for line in lines for a, b in zip(line, line[1:]) if len(a) == 1 and len(b) > 1]
    longer = [w for line in lines for w in line if len(w) > 1]
    picked = [statistics.mean(len(w) for w in rng.sample(longer, len(marked))) for _ in range(DEALS)]
    real = statistics.mean(map(len, marked))
    print(f"      the same with the words as the transliteration divides them (an uncertain space is no space): after marks {real:.2f} over {len(marked)} words, all {len(longer)} words {statistics.mean(map(len, longer)):.2f}; picked at random as long in {sum(p >= real for p in picked) / DEALS:.2%}")
    print(f"      ring 4, for comparison: words after single glyphs {' '.join(''.join(w) for w in fourth)} (mean {statistics.mean(map(len, fourth)):.2f} glyphs), its other words {' '.join(''.join(w) for w in others)} (mean {statistics.mean(map(len, others)):.2f})")


def word_before_against_word_after(rings: dict[int, list[Piece]], rng: random.Random) -> None:
    """
    A worked example "word, setting, result" would make the word after the marks a changed copy of the word before.
    """
    across, plain = [], []
    for ring in (1, 3):
        pieces = rings[ring]
        last, marks = None, 0
        for piece in pieces:
            if len(piece.glyphs) == 1:
                marks += 1
                continue

            if last is not None:
                (across if marks else plain).append(alike(last, piece.glyphs))
            last, marks = piece.glyphs, 0
    real = statistics.mean(across)
    everything = across + plain
    mixed = [statistics.mean(rng.sample(everything, len(across))) for _ in range(DEALS)]
    print(f"\n== 23 likeness of the word before the marks and the word after them: {real:.3f} over {len(across)} pairs; neighbouring words with no marks between: {statistics.mean(plain):.3f} over {len(plain)}; labels dealt again as high in {sum(m >= real for m in mixed) / DEALS:.0%}")


def rings_at_the_same_angle(rings: dict[int, list[Piece]]) -> None:
    """
    Do two rings carry like words, or the same single glyphs, at the same angle? Control: one ring turned.
    """
    print(f"\n== rings against each other at the same angle (control: the second ring turned by {TURNS[0]} to {TURNS[-1]} degrees, {len(TURNS)} turns)")
    for a, b in ((1, 3), (1, 4), (3, 4)):
        real = likeness_at_angle(rings[a], rings[b], 0)
        turned = [likeness_at_angle(rings[a], rings[b], t) for t in TURNS]
        same = same_glyph_at_angle(rings[a], rings[b], 0)
        same_turned = [same_glyph_at_angle(rings[a], rings[b], t) for t in TURNS]
        print(f"   24 rings {a} and {b}: likeness of a word of ring {b} to the likest word of ring {a} over it: {real:.3f}; turned {statistics.mean(turned):.3f}, as high in {sum(t >= real for t in turned) / len(turned):.0%}")
        print(f"   25 rings {a} and {b}: single glyphs of ring {b} with the same single glyph of ring {a} within {NEAR:.0f} degrees: {same}; turned {statistics.mean(same_turned):.2f}, as many in {share(same_turned, same)}")
    for word in (p for p in rings[3] if len(p.glyphs) > 1):
        over = [p for p in rings[1] if len(p.glyphs) > 1 and overlap(word, p, 0)]
        best = max(over, key=lambda p: alike(word.glyphs, p.glyphs), default=None)
        print(f"      ring 3 {word.text:<10}{word.start:6.1f}  over it in ring 1: {' '.join(p.text for p in over):<28} likest {best.text if best else '-':<10}{alike(word.glyphs, best.glyphs) if best else 0:.2f}")


def likeness_at_angle(outer: list[Piece], inner: list[Piece], turn: float) -> float:
    values = []
    for word in inner:
        if len(word.glyphs) == 1:
            continue

        values.append(max((alike(word.glyphs, p.glyphs) for p in outer if len(p.glyphs) > 1 and overlap(word, p, turn)), default=0.0))

    return statistics.mean(values)


def overlap(word: Piece, other: Piece, turn: float) -> bool:
    start = (word.start + turn - PAD) % 360
    width = (word.end - word.start) % 360 + 2 * PAD
    return (other.start - start) % 360 < width or (start - other.start) % 360 < (other.end - other.start) % 360


def same_glyph_at_angle(outer: list[Piece], inner: list[Piece], turn: float) -> int:
    count = 0
    for glyph in inner:
        if len(glyph.glyphs) > 1:
            continue

        middle = (glyph.middle + turn) % 360
        count += any(len(p.glyphs) == 1 and p.glyphs == glyph.glyphs and min((p.middle - middle) % 360, (middle - p.middle) % 360) <= NEAR for p in outer)

    return count


def ring_four(rings: dict[int, list[Piece]], rng: random.Random) -> None:
    """
    Ring 4 is 79 % single glyphs: the row read with a step, or the marks of rings 1 and 3 without their words?
    """
    singles = [p.glyphs[0] for p in rings[4] if len(p.glyphs) == 1]
    print(f"\n== ring 4: {len(singles)} single glyphs: {' '.join(singles)}")
    places = [ROW.index(g) for g in singles if g in ROW]
    print(f"   places in the row of seventeen (r taken as place 4; {len(singles) - len(places)} glyphs are not in the row): {' '.join(str(p + 1) for p in places)}")

    def commonest_step(order: list[int]) -> tuple[int, int]:
        steps = Counter((b - a) % len(ROW) for a, b in zip(order, order[1:]))
        step, count = steps.most_common(1)[0]
        return count, step

    real, step = commonest_step(places)
    mixed = []
    for _ in range(DEALS):
        rng.shuffle(places)
        mixed.append(commonest_step(places)[0])
    print(f"   26 the row read with a fixed step: the commonest step is {step} places, {real} of {len(places) - 1} moves; order shuffled {statistics.mean(mixed):.2f}, as many in {share(mixed, real)}")
    for ring in (1, 3):
        marks = [p.glyphs[0] for p in rings[ring] if len(p.glyphs) == 1]
        real = longest_common_run(singles, marks)
        mixed = []
        order = list(singles)
        for _ in range(2000):
            rng.shuffle(order)
            mixed.append(longest_common_run(order, marks))
        print(f"   27 ring 4 against the single glyphs of ring {ring} in their order ({' '.join(marks)}): longest common subsequence {real} of {len(marks)}; ring 4 shuffled {statistics.mean(mixed):.2f}, as long in {share(mixed, real)}")
    pairs = Counter(zip(singles, singles[1:]))
    seen = Counter(pair for ring in (1, 3) for pair in neighbours(rings[ring]))
    shared = sorted(set(pairs) & set(seen))
    mixed = []
    order = list(singles)
    for _ in range(DEALS):
        rng.shuffle(order)
        mixed.append(len(set(zip(order, order[1:])) & set(seen)))
    print(f"   28 pairs of neighbouring single glyphs of ring 4 that also stand as a pair of marks in rings 1 and 3: {len(shared)} ({' '.join(a + ' ' + b for a, b in shared) or '-'}); ring 4 shuffled {statistics.mean(mixed):.2f}, as many in {share(mixed, len(shared))}")


def neighbours(pieces: list[Piece]) -> list[tuple[str, str]]:
    return [(a.glyphs[0], b.glyphs[0]) for a, b in zip(pieces, pieces[1:]) if len(a.glyphs) == 1 and len(b.glyphs) == 1]


def longest_common_run(first: list[str], second: list[str]) -> int:
    row = [0] * (len(second) + 1)
    for a in first:
        new = [0]
        for k, b in enumerate(second):
            new.append(row[k] + 1 if a == b else max(row[k + 1], new[-1]))
        row = new

    return row[-1]


def inventory(pages: dict, rings: dict[int, list[Piece]]) -> None:
    """
    Which glyphs stand alone: on f57v, on f66r, and in ordinary text?
    """
    loose = Counter(w[0] for name, page in pages.items() if name != "f57v" for line in page.lines if line.kind.startswith("P") for w in line.words if len(w) == 1)
    common = [g for g, _ in loose.most_common(6)]
    total = sum(loose.values())
    print(f"\n== 29 which glyphs stand alone. Ordinary paragraph text: {total} loose single glyphs: " + " ".join(f"{g} {n / total:.0%}" for g, n in loose.most_common(8)))
    print(f"   the six commonest ({' '.join(common)}) are {sum(loose[g] for g in common) / total:.0%} of them")
    sets = {
        "marks of rings 1 and 3": [p.glyphs[0] for ring in (1, 3) for p in rings[ring] if len(p.glyphs) == 1],
        "single glyphs of ring 4": [p.glyphs[0] for p in rings[4] if len(p.glyphs) == 1],
        "row of seventeen": ROW,
        "column of f66r": [g for g in GLYPH if len(GLYPHS.findall(g)) == 1],
    }
    for title, glyphs in sets.items():
        seen = Counter(glyphs)
        print(f"   {title:<26}{len(glyphs):>3} glyphs; among the six commonest loose glyphs of the text {sum(g in common for g in glyphs) / len(glyphs):.0%}; in the row of seventeen {sum(g in ROW for g in glyphs) / len(glyphs):.0%}, of those in its first seven places (o l d r v x k) {sum(g in ROW[:7] for g in glyphs) / max(1, sum(g in ROW for g in glyphs)):.0%}; beginnings (o d y s q) {sum(g in BEGINNINGS for g in glyphs) / len(glyphs):.0%};  " + " ".join(f"{g}:{n}" for g, n in seen.most_common()))


def loose_glyphs_of_text(pages: dict, known: Counter, sets: dict[str, list[Item]], rng: random.Random) -> None:
    """
    The same four questions on the loose single glyphs of ordinary text, hand by hand.
    """
    print("\n== 30 loose single glyphs inside the lines of ordinary paragraph text, and of the ring and ray texts of other pages (not first, not last in the line; both neighbours are words)")
    print("   control: the single glyphs dealt again among their places inside the hand, 200 times; 'words' = the same question for a word in place of the glyph (its first glyph against the word before, its last against the word after)")
    measures: dict[str, Callable[[Word, str, Word], bool]] = {
        "word before ends with the glyph": lambda b, g, a: b[-1] == g,
        "word after begins with the glyph": lambda b, g, a: a[0] == g,
        "glyph + word after is a word elsewhere": lambda b, g, a: known[(g,) + a] > 1,
        "word before + glyph is a word elsewhere": lambda b, g, a: known[b + (g,)] > 1,
    }
    for hands, kinds in (("1", "P"), ("2", "P"), ("3", "P"), ("12345", "P"), ("12345", "CR")):
        places, words = [], []
        for name, page in pages.items():
            if page.hand not in hands or name == "f57v":
                continue

            for line in page.lines:
                if line.kind[0] not in kinds:
                    continue

                for b, g, a in zip(line.words, line.words[1:], line.words[2:]):
                    if len(b) > 1 and len(a) > 1:
                        (places if len(g) == 1 else words).append((b, g, a))
        if len(places) < 20:
            continue

        print(f"   hand {hands}, {'paragraph text' if kinds == 'P' else 'ring and ray texts of other pages'}: {len(places)} loose glyphs, {len(words)} words between two words; mean glyphs of the word after a loose glyph {statistics.mean(len(a) for _, _, a in places):.2f}, of the word after a word {statistics.mean(len(a) for _, _, a in words):.2f}")
        for title, measure in measures.items():
            real = sum(measure(b, g[0], a) for b, g, a in places)
            mixed = []
            glyphs = [g[0] for _, g, _ in places]
            for _ in range(200):
                rng.shuffle(glyphs)
                mixed.append(sum(measure(b, g, a) for (b, _, a), g in zip(places, glyphs)))
            line = f"      {title:<42}{real / len(places):6.1%} ({real}); dealt again {statistics.mean(mixed) / len(places):6.1%}, as many in {share(mixed, real)}"
            if "ends" in title:
                line += f"; words: {sum(b[-1] == w[0] for b, w, _ in words) / len(words):.1%}"
            if "begins" in title:
                line += f"; words: {sum(a[0] == w[-1] for _, w, a in words) / len(words):.1%}"
            print(line)
    for name, items in sets.items():
        marks = [(i.before, i.marks, i.word) for i in items]
        with_before = [m for m in marks if m[0] is not None]
        print(f"   f57v, set \"{name}\": word before ends with the last mark {sum(b[-1] == m[-1] for b, m, _ in with_before)} of {len(with_before)}; word after begins with the last mark {sum(w[0] == m[-1] for _, m, w in marks)} of {len(marks)}; last mark + word is a word elsewhere {sum(known[m[-1:] + w] > 1 for _, m, w in marks)} of {len(marks)}; word before + first mark is a word elsewhere {sum(known[b + m[:1]] > 1 for b, m, _ in with_before)} of {len(with_before)}")


def columns_of_f66r(pages: dict, sets: dict[str, list[Item]], rng: random.Random) -> None:
    """
    The rules of f57v carried to f66r: the word stands left of its glyph, so in reading order it is the word before.
    """
    known = Counter(w for name, page in pages.items() if name != "f66r" for line in page.lines for w in line.words)
    words = [tuple(GLYPHS.findall(w)) for w in WORDS]
    at = [tuple(GLYPHS.findall(GLYPH[p - 1])) for p in PLACE]
    below = [tuple(GLYPHS.findall(GLYPH[p])) if p < len(GLYPH) else () for p in PLACE]
    print("\n== 31 f66r: 15 words, each with the glyph at its place and the glyph below; control: the words dealt again among their places")
    for word, a, b in zip(words, at, below):
        print(f"      {''.join(word):<8}{''.join(a):<7}{''.join(b):<7}times elsewhere {known[word]:>4}  parts {' '.join(parts(word))}")
    tests: dict[str, Callable[[list[Word]], int]] = {
        "word ends with the glyph at its place (f57v rule 9)": lambda order: sum(w[-1:] == a for w, a in zip(order, at)),
        "word begins with the glyph at its place (f57v rule 1)": lambda order: sum(w[:1] == a for w, a in zip(order, at)),
        "word holds the glyph at its place (f57v rule 4)": lambda order: sum(a[0] in w for w, a in zip(order, at) if len(a) == 1),
        "glyph + word is a word elsewhere (f57v rule 5)": lambda order: sum(known[a + w] > 0 for w, a in zip(order, at)),
        "word + glyph is a word elsewhere (f57v rule 11)": lambda order: sum(known[w + a] > 0 for w, a in zip(order, at)),
        "word ends with the two glyphs at and below it": lambda order: sum(w[-2:] == a + b for w, a, b in zip(order, at, below)),
        "word ends with the glyph at its place or the one below": lambda order: sum(w[-1:] in (a, b) for w, a, b in zip(order, at, below)),
    }
    for title, test in tests.items():
        real = test(words)
        mixed = []
        order = list(words)
        for _ in range(DEALS):
            rng.shuffle(order)
            mixed.append(test(order))
        print(f"   {title:<58}{real:>3} of {len(words)}; dealt again {statistics.mean(mixed):.2f}, as many in {share(mixed, real)}")
        if "rule 9" in title:
            column, column_real = list(mixed), real
    ends: Rule = lambda m, w, b: b is not None and b[-1] == m[-1]
    for name, items in sets.items():
        ring = marks_dealt_again(items, ends, rng)
        real = sum(ends(i.marks, i.word, i.before) for i in items) + column_real
        both = [a + b for a, b in zip(ring, column)]
        print(f"   32 both places together, word before the glyph ends with it: f57v \"{name}\" + f66r = {real} of {sum(i.before is not None for i in items) + len(words)}; both dealt again {statistics.mean(both):.2f}, as many in {sum(c >= real for c in both) / len(both):.2%}")
    pool: dict[int, list[Word]] = {}
    for word, count in known.items():
        pool.setdefault(len(word), []).extend([word] * count)
    for title, measure in (("has no beginning", lambda w, own: parts(w)[0] == "-"), ("is nowhere else", lambda w, own: known[w] - own == 0), ("does not fit the slot pattern", lambda w, own: cut(w) is None)):
        real = sum(measure(w, 0) for w in words)
        drawn = [sum(measure(rng.choice(pool[len(w)]), 1) for w in words) for _ in range(DRAWS)]
        print(f"   word {title:<30}{real:>3} of {len(words)}; random words of the same length {statistics.mean(drawn):.2f}, as many in {share(drawn, real)}")


def transliterated_rings() -> list[list[Word]]:
    """
    Rings 1 and 3 as the transliteration writes them: a comma is no space, the first reading is taken.
    """
    lines = []
    with open("ZL3b-n.txt", encoding="latin-1") as file:
        rows = [line for line in file if line.startswith(("<f57v.2,", "<f57v.4,"))]
    for line in rows:
        text = re.sub(r"<[^>]*>", "", line).replace(",", "")
        text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
        lines.append([tuple(GLYPHS.findall(w)) for w in text.split(".") if GLYPHS.findall(w)])

    return lines


def items_of_scan(rings: dict[int, list[Piece]]) -> list[Item]:
    """
    Every run of single glyphs with the word after it in rings 1 and 3; the run at the end of a ring takes the first word.
    """
    items = []
    for ring in (1, 3):
        pieces = rings[ring]
        run: list[Piece] = []
        for piece in pieces + pieces[:1]:
            if len(piece.glyphs) == 1:
                run.append(piece)
                continue

            if run:
                first = pieces.index(run[0])
                before = pieces[first - 1].glyphs if first > 0 else None
                items.append(Item(ring, tuple(p.glyphs[0] for p in run), piece.glyphs, before, run[0].start, piece.end, "scan"))
            run = []

    return items


def items_of_transliteration(rings: dict[int, list[Piece]]) -> list[Item]:
    items = []
    with open("f57v_polozky.tsv", newline="") as file:
        for row in csv.DictReader(file, delimiter="\t"):
            if row["zdroj"] != "prepis":
                continue

            ring = int(row["prstenec"])
            start = float(row["uhel_zacatku"])
            first = next(n for n, p in enumerate(rings[ring]) if p.start == start)
            before = rings[ring][first - 1].glyphs if first > 0 else None
            marks = tuple(g for mark in row["znacky"].split() for g in GLYPHS.findall(mark))
            items.append(Item(ring, marks, tuple(GLYPHS.findall(row["slovo"])), before, start, float(row["uhel_konce"]), "transliteration"))

    return items


def read_rings() -> dict[int, list[Piece]]:
    rings: dict[int, list[Piece]] = {}
    with open("f57v_prstence.tsv", newline="") as file:
        for row in csv.DictReader(file, delimiter="\t"):
            glyphs = tuple(GLYPHS.findall(row["text"]))
            rings.setdefault(int(row["prstenec"]), []).append(Piece(row["text"], glyphs, float(row["uhel_zacatku"]), float(row["uhel_konce"])))

    return rings


def alike(first: Word, second: Word) -> float:
    """
    One minus the edit distance over the longer length, on glyphs.
    """
    row = list(range(len(second) + 1))
    for a in first:
        new = [row[0] + 1]
        for k, b in enumerate(second):
            new.append(min(row[k] + (a != b), row[k + 1] + 1, new[-1] + 1))
        row = new

    return 1 - row[-1] / max(len(first), len(second))


def share(counts: list[int], real: int) -> str:
    return f"{sum(c >= real for c in counts) / len(counts):.1%}"


def show(item: Item) -> str:
    return "[" + "][".join(item.marks) + "]" + "".join(item.word)


@dataclass
class Piece:
    text: str
    glyphs: Word
    start: float
    end: float

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360


@dataclass
class Item:
    ring: int
    marks: Word
    word: Word
    before: Word | None
    start: float
    end: float
    source: str


if __name__ == "__main__":
    main()
