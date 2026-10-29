"""
Two counts: (1) the one place where the leaf does follow ring 3 beyond the header, by a rule fixed here and
tried on dealt rings and on other lines; (2) the runs of three ring words in the book, done again.

1 THREE IN A ROW  ring 3 after its third word goes shes, [o d], okeeod; the leaf's line ends ypches cholpchd
           okedals. Rule: a word unit is matched by a word whose rest (L2) is alike at the floor (0.75, 0.5),
           or that has the same start and the same first two signs of the rest (the proposal's 'o.ke'); a group
           by a word that ends in the sign of its last mark. Counted: three neighbouring words matching the
           three units in order. That rule is cut to the leaf, so beside it a neutral one: the whole words
           (start left on, spelling L2) alike at 0.5 and at 0.4, nothing else.
           a  the leaf (words 4 to 9 of f66r.50) and f86v5.7
           b  ring 3 dealt anew (word units among word places, groups among group places, header kept): how
              often its three units after the header stand so in the leaf, 20 000 deals
           c  every other first line of a paragraph (words 4 to the end), and every line of the book
           d  the same for the two units 'group, word' alone ([o d] okeeod as an entry): neighbouring pairs
              in the leaf, in dealt rings, in the book
2 RUNS     every run of three neighbouring words of rings 3 and 1 (marks stepped over), rests at L2 and L3,
           looked for in every locus of the book; the same for the ring words dealt anew (500 deals). And the
           runs that stand at the head of a line (f66r.50, f86v5.7, f86v6.40): how many, against deals.
3 DAIRAL   the word after dairal in the book, and how often daiin follows a word.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > f_runs_run.txt
"""

from __future__ import annotations

import base
import random
from collections import Counter
from collections import defaultdict

SEED = 20261010
CACHE: dict[tuple[str, str, float], bool] = {}


def main() -> None:
    rng = random.Random(SEED)
    lines, meta = base.read()
    print("kinds of locus in the table: " + ", ".join(f"{kind} {times}" for kind, times in Counter(meta[locus]["kind"] for locus in lines).most_common()))
    text = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and not locus.startswith("f57v.")}
    ring = units(base.RING3)
    after = ring[3:]
    triple = after[:3]

    print("\n1 THREE IN A ROW: shes, [o d], okeeod as three neighbouring words")
    for floor in (0.75, 0.5, -0.5, -0.4):
        print(f"   floor {floor}" if floor > 0 else f"   neutral rule: whole words alike at {-floor}")
        for locus in ("f66r.50", "f86v5.7"):
            words = base.letter_off(lines[locus])[3:]
            print(f"      a  {locus}: {found(triple, words, floor) or 'nothing'}")
        leaf = base.letter_off(lines["f66r.50"])[3:]
        deals, hits = 20000, 0
        for _ in range(deals):
            dealt = deal(after, rng)[:3]
            hits += bool(found(dealt, leaf, floor))
        print(f"      b  ring 3 dealt anew: its three units after the header stand so in the leaf in {hits} of {deals} deals = {hits / deals:.2%}")
        firsts = [locus for locus, words in text.items() if meta[locus]["opens"] and len(words) >= 6 and locus != "f66r.50"]
        so = [locus for locus in firsts if found(triple, base.letter_off(text[locus])[3:], floor)]
        print(f"      c  other first lines of paragraphs with six words or more: {len(so)} of {len(firsts)}: {', '.join(so)}")
        anywhere = [(locus, hit) for locus, words in lines.items() if not locus.startswith("f57v.") for hit in found(triple, words, floor)]
        print(f"         every line of the book, anywhere in the line: {len(anywhere)}: " + "; ".join(f"{locus} {hit}" for locus, hit in anywhere[:12]))
        pair = after[1:3]
        pairs_leaf = found(pair, leaf, floor)
        hits = sum(bool(found(pick_entry(after, rng), leaf, floor)) for _ in range(deals))
        book = [(locus, hit) for locus, words in lines.items() if not locus.startswith("f57v.") for hit in found(pair, words, floor)]
        total_pairs = sum(max(len(words) - 1, 0) for locus, words in lines.items() if not locus.startswith("f57v."))
        print(f"      d  the entry alone (a word ending in d, then a word like okeeod): in the leaf {pairs_leaf or 'nothing'}; a group and a word of ring 3 picked at random stand so in the leaf in {hits / deals:.1%}; in the book {len(book)} of {total_pairs} neighbouring pairs = {len(book) / total_pairs:.3%}")

    print("\n2 RUNS of three neighbouring ring words in the book")
    every = {locus: words for locus, words in lines.items() if not locus.startswith("f57v.")}
    for level in ("L2", "L3"):
        index = defaultdict(list)
        for locus, words in every.items():
            rests = base.rests(words, level)
            for at in range(len(rests) - 2):
                index[tuple(rests[at : at + 3])].append((locus, at))
        for name, written in (("ring 3", base.RING3), ("ring 1", base.RING1)):
            words = base.ring_words(written)
            rests = [base.bare(word, level) for word in words]
            hits = [(words[at : at + 3], index[tuple(rests[at : at + 3])]) for at in range(len(rests) - 2) if tuple(rests[at : at + 3]) in index]
            heads = [(run, [locus for locus, at in places if at == 0]) for run, places in hits]
            heads = [(run, loci) for run, loci in heads if loci]
            print(f"   {level} {name}: runs found {len(hits)} at {sum(len(places) for _, places in hits)} places: " + "; ".join(f"{' '.join(run)} at {', '.join(locus for locus, _ in places)}" for run, places in hits))
            print(f"      of them at the head of a line: {len(heads)} runs: " + "; ".join(f"{' '.join(run)} at {', '.join(loci)}" for run, loci in heads))
            dealt_runs, dealt_heads = [], []
            for _ in range(500):
                mixed = rng.sample(rests, len(rests))
                got = [index[tuple(mixed[at : at + 3])] for at in range(len(mixed) - 2) if tuple(mixed[at : at + 3]) in index]
                dealt_runs.append(len(got))
                dealt_heads.append(sum(any(at == 0 for _, at in places) for places in got))
            print(f"      ring words dealt anew: runs {sum(dealt_runs) / 500:.2f} on average, as many as the ring in {sum(value >= len(hits) for value in dealt_runs) / 500:.1%}; runs at the head of a line {sum(dealt_heads) / 500:.2f}, as many in {sum(value >= len(heads) for value in dealt_heads) / 500:.1%}")

    print("\n3 DAIRAL")
    after_dairal = [(locus, words[at + 1] if at + 1 < len(words) else "(end of line)") for locus, words in every.items() for at, word in enumerate(words) if word == "dairal"]
    follows = [words[at + 1] for words in text.values() for at in range(len(words) - 1)]
    share = sum(word == "daiin" for word in follows) / len(follows)
    print(f"   dairal and the word after it: {after_dairal}")
    print(f"   daiin is {share:.2%} of the words that follow a word; at least one daiin after {len(after_dairal)} places by chance: {1 - (1 - share) ** len(after_dairal):.1%}")


def units(written: str) -> list[tuple[str, bool, str]]:
    found_units: list[tuple[str, bool, str]] = []
    group: list[str] = []
    for token, is_mark in base.items(written):
        if is_mark:
            group.append(token)
            continue
        if group:
            found_units.append((" ".join(group), True, base.merged_glyphs(group[-1])[-1]))
            group = []
        found_units.append((token, False, ""))
    if group:
        found_units.append((" ".join(group), True, base.merged_glyphs(group[-1])[-1]))
    return found_units


def deal(ring: list[tuple[str, bool, str]], rng: random.Random) -> list[tuple[str, bool, str]]:
    words = [unit for unit in ring if not unit[1]]
    groups = [unit for unit in ring if unit[1]]
    rng.shuffle(words)
    rng.shuffle(groups)
    words_at, groups_at = iter(words), iter(groups)
    return [next(groups_at) if unit[1] else next(words_at) for unit in ring]


def pick_entry(ring: list[tuple[str, bool, str]], rng: random.Random) -> list[tuple[str, bool, str]]:
    return [rng.choice([unit for unit in ring if unit[1]]), rng.choice([unit for unit in ring if not unit[1]])]


def match(unit: tuple[str, bool, str], word: str, floor: float) -> bool:
    """
    floor 0.75 or 0.5: the rests alike at the floor, or the same start and the same first two signs of the rest.
    floor below 0 (the neutral rule): the whole words (start left on, spelling L2) alike at minus the floor.
    """
    item, is_group, sign = unit
    if is_group:
        return len(word) > 1 and base.merged_glyphs(word)[-1] == sign
    key = (item, word, floor)
    if key not in CACHE:
        if floor < 0:
            CACHE[key] = base.likeness(base.spell(item, "L2"), base.spell(word, "L2")) >= -floor - 1e-9
        else:
            start_a, rest_a = base.cut(item)
            start_b, rest_b = base.cut(word)
            a, b = base.spell(rest_a, "L2"), base.spell(rest_b, "L2")
            head = start_a == start_b and base.glyphs(a)[:2] == base.glyphs(b)[:2] and len(base.glyphs(a)) >= 2
            CACHE[key] = head or base.likeness(a, b) >= floor - 1e-9
    return CACHE[key]


def found(row: list[tuple[str, bool, str]], words: list[str], floor: float) -> list[str]:
    size = len(row)
    return [" ".join(words[at : at + size]) for at in range(len(words) - size + 1) if all(match(unit, word, floor) for unit, word in zip(row, words[at : at + size]))]


if __name__ == "__main__":
    main()
