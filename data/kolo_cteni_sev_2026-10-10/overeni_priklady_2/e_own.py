"""
A part the proposal was not built on, chosen by the checker: step 5 carried on. 'The leaf then writes the
table's first entry' says the leaf goes on along ring 3 after the header. So: the items of ring 3 after its
third word, in order, looked for in the leaf beyond the header, by one mechanical rule, against a ring dealt
anew and against other first lines.

A STEP 5 ON  items of ring 3 after 'daiin otey ofchey': shes [o d] okeeod [l o] lkeeol dkedar [yf] aros [s y]
           chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]. A word item
           is matched by a word whose rest (L2) is equal (EQ), or alike at 0.67 (NEAR), or at 0.5 (LOOSE, what
           the proposal's 'kshdy against shddy' needs); a group by a word that ends in the sign of its last
           mark. Score: the longest chain of items found in order (gaps allowed on both sides).
           Leaf texts: words 4 to 9 of f66r.50; these and line f66r.51; these and lines 51 to 53.
           Control 1 (ring dealt anew): the word items dealt among the word places and the groups among the
           group places, 2000 deals; how often the dealt ring is followed as far.
           Control 2 (other lines): the same count for words 4 to 9 of each of the 513 other first lines of
           nine words or more (and with the lines after them, to the same number of words); rank of the leaf
           and of f86v5.7.
B FOURTH   two places where a fourth writing should stand if the header is a wording known by heart: ring 1
           after the group s y (daiir otey dshdy dkals oty pchchy; the first run's reader named it) and line
           f66r.63, where the leaf writes the end of ring 3 and its start (dar odair ...). Rests equal to the
           header's, place by place.
C DRESS    'each hand spells its own way, so the number of e, the d before y, f or p and o or qo carry nothing
           here': for the two words that differ between the writings, the forms each hand writes in the whole
           book (rest class key: tey teey tedy teedy and with k; rest class pchey: with p or f, with or
           without d), and whether the form in each writing is the commonest form of its hand.
D CORE     every place of the book where the rests 'key pchey' stand side by side (the two words of the
           header that carry its dress), with hand and written forms: does the dress go with the hand?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > e_own_run.txt
"""

from __future__ import annotations

import re
import base
import random
from collections import Counter
from collections import defaultdict

SEED = 20261010
DEALS = 2000
RULES = {"EQ": 1.0, "NEAR": 0.67, "LOOSE": 0.5}
CACHE: dict[tuple[str, str], float] = {}


def main() -> None:
    rng = random.Random(SEED)
    lines, meta = base.read()
    text = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and not locus.startswith("f57v.")}
    order = list(text)
    ring = units(base.RING3)[3:]
    print("A STEP 5 CARRIED ON")
    print("   ring 3 after its third word: " + " ".join(f"[{sign}]" if is_group else word for word, is_group, sign in ring))

    def following(locus: str, extra: int) -> list[str]:
        at = order.index(locus)
        words = base.letter_off(text[locus])[3:9]
        for step in range(1, extra + 1):
            if at + step < len(order) and order[at + step].rsplit(".", 1)[0] == locus.rsplit(".", 1)[0]:
                words = words + text[order[at + step]]
        return words

    first9 = [locus for locus, words in text.items() if meta[locus]["opens"] and len(words) >= 9]
    for label, extra in (("words 4 to 9 of the first line", 0), ("and the next line", 1), ("and the next three lines", 3)):
        leaf = following("f66r.50", extra)
        print(f"\n   leaf text ({label}, {len(leaf)} words): {' '.join(leaf)}")
        for rule, floor in RULES.items():
            real, chain = longest(ring, leaf, floor)
            dealt = [longest(deal(ring, rng), leaf, floor)[0] for _ in range(DEALS)]
            others = []
            for locus in first9:
                if locus == "f66r.50":
                    continue
                words = following(locus, extra)[: len(leaf)]
                others.append((longest(ring, words, floor)[0], locus))
            mine = next(score for score, locus in others if locus == "f86v5.7")
            print(f"      {rule}: chain {real}: " + (", ".join(f"{item}>{word}" for item, word in chain) or "nothing"))
            print(f"         control 1, ring dealt anew: mean {sum(dealt) / DEALS:.2f}; as long or longer in {sum(value >= real for value in dealt) / DEALS:.1%}")
            print(f"         control 2, other first lines: mean {sum(score for score, _ in others) / len(others):.2f}; as long or longer than the leaf {sum(score >= real for score, _ in others)} of {len(others)} = {sum(score >= real for score, _ in others) / len(others):.1%}; f86v5.7 has {mine} (as long or longer {sum(score >= mine for score, _ in others)})")

    print("\nB A FOURTH WRITING where one should stand")
    header = ["daiin", "otey", "ofchey", "shes"]
    candidates = {
        "ring 1 after [s y]": "daiir otey dshdy dkals oty pchchy".split(),
        "f66r.63 from 'dar odair'": lines["f66r.63"][6:] + lines["f66r.64"][:3],
        "f66r.63 from 'odair'": lines["f66r.63"][7:] + lines["f66r.64"][:3],
        "f66r.63 whole": base.letter_off(lines["f66r.63"]),
        "f86v6.36 after dairal": lines["f86v6.36"][1:],
        "f66r.68 after dairal": lines["f66r.68"][8:] + lines["f66r.69"][:3],
    }
    print(f"   f66r.62: {' '.join(lines['f66r.62'])} | f66r.63: {' '.join(lines['f66r.63'])} | f66r.64: {' '.join(lines['f66r.64'])}")
    print(f"   f66r.68: {' '.join(lines['f66r.68'])} | f66r.69: {' '.join(lines['f66r.69'])}")
    for level in ("L1", "L2", "L3"):
        aim = [base.bare(word, level) for word in header]
        for name, words in candidates.items():
            cut = [base.bare(word, level) for word in words]
            same = [place + 1 for place, (a, b) in enumerate(zip(cut, aim)) if a == b]
            print(f"   {level} {name}: {' '.join(f'{s}.{r}' for s, r in (base.cut(word) for word in words[:6]))} | rests {' '.join(cut[:4])} against {' '.join(aim)}: equal at places {same}")

    print("\nC DRESS against the habit of the hand")
    every = [(locus, word) for locus, words in lines.items() if not locus.startswith("f57v.") for word in words]
    forms: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for locus, word in every:
        rest = base.cut(word)[1]
        klass = base.spell(rest, "L2")
        if klass in ("key", "pchey"):
            forms[klass, meta[locus]["hand"]][rest] += 1
    writings = {"wheel": ("1", "tey", "fchey"), "f66r.50": ("5", "teedy", "pchedy"), "f86v5.7": ("2", "teedy", "pchey")}
    for klass in ("key", "pchey"):
        print(f"   rest class {klass}:")
        for hand in "12345":
            found = forms[klass, hand]
            total = sum(found.values())
            if not total:
                print(f"      hand {hand}: none")
                continue
            with_d = sum(times for form, times in found.items() if form.endswith("dy"))
            two_e = sum(times for form, times in found.items() if "ee" in form)
            with_f = sum(times for form, times in found.items() if "f" in form)
            with_t = sum(times for form, times in found.items() if "t" in form)
            print(f"      hand {hand} ({total}): " + ", ".join(f"{form} {times}" for form, times in found.most_common(8)) + f" | d before y {with_d / total:.0%}; two or more e {two_e / total:.0%}; f {with_f / total:.0%}; t {with_t / total:.0%}")
    for name, (hand, second, third) in writings.items():
        for klass, form in (("key", second), ("pchey", third)):
            found = forms[klass, hand]
            total = sum(found.values())
            rank = 1 + sum(times > found[form] for times in found.values())
            print(f"   {name} (hand {hand}) writes {form}: {found[form]} of {total} of its hand's words of the class = {found[form] / total if total else 0:.0%}; place {rank} among the forms of the hand")
    starts: dict[str, Counter] = defaultdict(Counter)
    for locus, words in text.items():
        for before, word in zip(words, words[1:]):
            start, rest = base.cut(word)
            if base.spell(rest, "L2") == "key" and before.endswith("n"):
                starts[meta[locus]["hand"]][start or "nothing"] += 1
    print("   the start before the rest class key after a word ending in n, by hand: " + "; ".join(f"hand {hand}: " + ", ".join(f"{start} {times}" for start, times in found.most_common()) for hand, found in sorted(starts.items())))

    print("\nD THE CORE 'key pchey' side by side, every locus of the book")
    rows = []
    for locus, words in lines.items():
        if locus.startswith("f57v."):
            continue
        cut = [base.bare(word, "L2") for word in (base.letter_off(words) if meta[locus]["kind"] == "P" else words)]
        for at in range(len(cut) - 1):
            if cut[at] == "key" and cut[at + 1] == "pchey":
                before = words[at - 1] if at else "(head of line)"
                rows.append((locus, meta[locus]["hand"], meta[locus]["kind"], meta[locus]["opens"], at + 1, before, words[at], words[at + 1]))
    print(f"   places: {len(rows)}")
    for locus, hand, kind, opens, place, before, one, two in rows:
        print(f"      {locus:10} hand {hand} {kind}{' first line of a paragraph' if opens else ''}, word {place}: {before} | {one} {two}")
    by_hand: dict[str, Counter] = defaultdict(Counter)
    for _, hand, _, _, _, _, one, two in rows:
        by_hand[hand]["word 2 with d" if one.endswith("dy") else "word 2 without d"] += 1
        by_hand[hand]["word 3 with d" if two.endswith("dy") else "word 3 without d"] += 1
        by_hand[hand]["word 3 with f" if "f" in two else "word 3 with p"] += 1
        by_hand[hand]["word 2 with qo" if one.startswith("qo") else "word 2 with o" if one.startswith("o") else "word 2 other start"] += 1
    for hand, found in sorted(by_hand.items()):
        print(f"   hand {hand}: " + ", ".join(f"{name} {times}" for name, times in sorted(found.items())))
    first_line = sum(opens for _, _, _, opens, _, _, _, _ in rows)
    print(f"   of them in the first line of a paragraph: {first_line}; share of all words of text that stand in a first line of a paragraph: {sum(len(words) for locus, words in text.items() if meta[locus]['opens']) / sum(len(words) for words in text.values()):.1%}")


def units(written: str) -> list[tuple[str, bool, str]]:
    """
    A ring as units in order: a word (word, False, '') or a group of marks (marks, True, sign of the last mark).
    """
    found: list[tuple[str, bool, str]] = []
    group: list[str] = []
    for token, is_mark in base.items(written):
        if is_mark:
            group.append(token)
            continue
        if group:
            found.append((" ".join(group), True, base.merged_glyphs(group[-1])[-1]))
            group = []
        found.append((token, False, ""))
    if group:
        found.append((" ".join(group), True, base.merged_glyphs(group[-1])[-1]))
    return found


def deal(ring: list[tuple[str, bool, str]], rng: random.Random) -> list[tuple[str, bool, str]]:
    words = [unit for unit in ring if not unit[1]]
    groups = [unit for unit in ring if unit[1]]
    rng.shuffle(words)
    rng.shuffle(groups)
    words_at, groups_at = iter(words), iter(groups)
    return [next(groups_at) if unit[1] else next(words_at) for unit in ring]


def match(unit: tuple[str, bool, str], word: str, floor: float) -> bool:
    item, is_group, sign = unit
    if is_group:
        return len(word) > 1 and base.merged_glyphs(word)[-1] == sign
    key = (item, word)
    if key not in CACHE:
        CACHE[key] = base.likeness(base.bare(item, "L2"), base.bare(word, "L2"))
    return CACHE[key] >= floor - 1e-9


def longest(ring: list[tuple[str, bool, str]], words: list[str], floor: float) -> tuple[int, list[tuple[str, str]]]:
    rows = [[0] * (len(words) + 1) for _ in range(len(ring) + 1)]
    for i, unit in enumerate(ring, 1):
        for j, word in enumerate(words, 1):
            rows[i][j] = max(rows[i - 1][j], rows[i][j - 1], rows[i - 1][j - 1] + match(unit, word, floor))
    chain = []
    i, j = len(ring), len(words)
    while i and j:
        if rows[i][j] == rows[i - 1][j]:
            i -= 1
        elif rows[i][j] == rows[i][j - 1]:
            j -= 1
        else:
            unit = ring[i - 1]
            chain.append((f"[{unit[0]}]" if unit[1] else unit[0], words[j - 1]))
            i -= 1
            j -= 1
    return rows[-1][-1], chain[::-1]


if __name__ == "__main__":
    main()
