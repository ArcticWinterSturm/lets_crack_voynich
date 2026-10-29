"""
Does the string carried by line f66r.50 equal the marks and first signs of the stretch of ring3 it
copies?

Known: the line (sign y) copies the start of ring3 word by word, daiin>pdaiin, otey>oteedy,
ofchey>opchedy, shes>ypches, okeeod>okedals. Between them the line has chap chefchy shddy and
cholpchd, the ring has the marks o d (and after okeeod: l o lkeeol dkedar).

Three measures, for every rule of packing.RULES (the rules that look for a sign of the alphabet take
the single signs of ring4); the paragraph sign p before the first word is taken off:
1. the longest common subsequence of the line's carried string and the ring's string (a word of the
   ring carries by the same rule, a mark stands for itself), for the first 7, 9 and 11 items of ring3;
2. the same with the five copied words left out on both sides: what the four other words of the line
   share with the marks and words of the ring that the line does not copy;
3. the one place where a word of the line stands at marks of the ring: does cholpchd carry o and d?

Nulls: (i) the words of the line shuffled, (ii) the items of ring3 dealt anew among its places (marks
among mark places, words among word places), (iii) the four words that are not copies replaced by
groups of the leaf drawn at random, the five copies kept. Nothing is merged.

Run from data/: PYTHONPATH=<this directory> uv run --project .. python <this file> > line50_run.txt
"""

from __future__ import annotations

import numpy as np
import packing
import pipeline

DRAWS = 2000
SEED = 5063
STRETCHES = (7, 9, 11)
COPIES = {0: 0, 1: 1, 2: 2, 6: 3, 8: 6}


def main() -> None:
    rng = np.random.default_rng(SEED)
    line = line_50()
    ring = [item["text"] for item in packing.PACK["ring3"]]
    kinds = [item["kind"] for item in packing.PACK["ring3"]]
    member = packing.members("R4", 0)
    print("line f66r.50 without the paragraph sign: " + " ".join("".join(word) for word in line))
    print("ring3 from its start bar: " + " ".join(ring[:11]) + "\n")

    print("1. longest common subsequence of the carried strings; shares of nulls (i) line shuffled, (ii) ring dealt, (iii) non-copies replaced")
    lowest = {stretch: 1.0 for stretch in STRETCHES}
    drawn_lowest = {stretch: np.ones(DRAWS) for stretch in STRETCHES}
    for rule in packing.RULES:
        carried_line = carried_string(line, rule, member)
        print(f"   {rule:22s} line: {shown(carried_line)}")
        for stretch in STRETCHES:
            carried_ring = ring_string(ring[:stretch], kinds[:stretch], rule, member)
            real = common(carried_line, carried_ring)
            nulls = null_lengths(line, ring, kinds, stretch, rule, member, rng)
            shares = [packing.share(real, drawn) for drawn in nulls]
            lowest[stretch] = min(lowest[stretch], shares[2])
            drawn_lowest[stretch] = np.minimum(drawn_lowest[stretch], rank_shares(nulls[2]))
            print(f"      first {stretch:2d} items: {shown(carried_ring)} | common {real} | (i) {shares[0]:.4f} (ii) {shares[1]:.4f} (iii) {shares[2]:.4f}")

    print("\n   best rule under null (iii), the copies kept, and the share of null draws whose best rule is at least as good:")
    for stretch in STRETCHES:
        print(f"      first {stretch:2d} items: smallest share {lowest[stretch]:.4f}; corrected for {len(packing.RULES)} rules {packing.share(-lowest[stretch], -drawn_lowest[stretch]):.4f}")

    print("\n2. the four words that are not copies (chap chefchy shddy cholpchd) against the items of the ring the line does not copy")
    others = [word for at, word in enumerate(line) if at not in COPIES]
    for rule in packing.RULES:
        carried_others = carried_string(others, rule, member)
        for stretch in STRETCHES:
            rest = [at for at in range(stretch) if at not in COPIES.values()]
            carried_rest = ring_string([ring[at] for at in rest], [kinds[at] for at in rest], rule, member)
            real = common(carried_others, carried_rest)
            drawn = np.array([common(carried_string(random_groups(len(others), rng), rule, member), carried_rest) for _ in range(DRAWS)])
            print(f"   {rule:22s} first {stretch:2d}: line {shown(carried_others)} | ring {shown(carried_rest)} | common {real} | random groups mean {drawn.mean():.2f}, share {packing.share(real, drawn):.4f}")

    print("\n3. cholpchd stands where the ring has the marks o d")
    holders = 0
    pairs = [(one, two) for one in packing.RULES for two in packing.RULES if one != two]
    carrying = [(one, two) for one, two in pairs if packing.carried(line[7], one, member) == "o" and packing.carried(line[7], two, member) == "d"]
    print(f"   pairs of rules under which cholpchd carries o and d: {len(carrying)} of {len(pairs)}: {carrying}")
    for group in pipeline.POOL:
        holders += any(packing.carried(group, one, member) == "o" and packing.carried(group, two, member) == "d" for one, two in carrying)

    print(f"   groups of the leaf that carry o and d under one of these pairs: {holders} of {len(pipeline.POOL)} ({holders / len(pipeline.POOL):.3f})")
    in_order = sum(holds_in_order(group, ("o", "d")) for group in pipeline.POOL)
    print(f"   groups of the leaf that hold o and later d anywhere: {in_order} of {len(pipeline.POOL)} ({in_order / len(pipeline.POOL):.3f})")


def line_50() -> list[tuple[str, ...]]:
    block = packing.transcript_blocks(("rary",))[0]
    words = list(block.lines[0].units)
    words[0] = words[0][1:]
    return words


def carried_string(words: list[tuple[str, ...]], rule: str, member: frozenset[str]) -> list[str | None]:
    return [packing.carried(word, rule, member) for word in words]


def ring_string(texts: list[str], kinds: list[str], rule: str, member: frozenset[str]) -> list[str | None]:
    """
    The string a stretch of the ring gives: a word carries by the rule, every glyph of a mark stands
    for itself.
    """
    string: list[str | None] = []
    for text, kind in zip(texts, kinds):
        if kind == "word":
            string.append(packing.carried(packing.glyphs(text), rule, member))
            continue

        string.extend(packing.glyphs(text))

    return string


def common(one: list[str | None], two: list[str | None]) -> int:
    """
    Length of the longest common subsequence; a place without a carried sign matches nothing.
    """
    lengths = [[0] * (len(two) + 1) for _ in range(len(one) + 1)]
    for at, first in enumerate(one):
        for to, second in enumerate(two):
            lengths[at + 1][to + 1] = lengths[at][to] + 1 if first is not None and first == second else max(lengths[at][to + 1], lengths[at + 1][to])

    return lengths[-1][-1]


def null_lengths(line: list[tuple[str, ...]], ring: list[str], kinds: list[str], stretch: int, rule: str, member: frozenset[str], rng: np.random.Generator) -> list[np.ndarray]:
    carried_ring = ring_string(ring[:stretch], kinds[:stretch], rule, member)
    shuffled = np.array([common(carried_string([line[at] for at in rng.permutation(len(line))], rule, member), carried_ring) for _ in range(DRAWS)])
    dealt = np.array([common(carried_string(line, rule, member), ring_string(dealt_ring(ring, kinds, rng)[:stretch], kinds[:stretch], rule, member)) for _ in range(DRAWS)])
    replaced = np.array([common(carried_string(with_random_others(line, rng), rule, member), carried_ring) for _ in range(DRAWS)])
    return [shuffled, dealt, replaced]


def dealt_ring(ring: list[str], kinds: list[str], rng: np.random.Generator) -> list[str]:
    dealt = list(ring)
    for kind in ("mark", "word"):
        places = [at for at, known in enumerate(kinds) if known == kind]
        for at, source in zip(places, rng.permutation(places)):
            dealt[at] = ring[source]

    return dealt


def with_random_others(line: list[tuple[str, ...]], rng: np.random.Generator) -> list[tuple[str, ...]]:
    return [word if at in COPIES else pipeline.POOL[rng.integers(len(pipeline.POOL))] for at, word in enumerate(line)]


def random_groups(count: int, rng: np.random.Generator) -> list[tuple[str, ...]]:
    return [pipeline.POOL[rng.integers(len(pipeline.POOL))] for _ in range(count)]


def rank_shares(drawn: np.ndarray) -> np.ndarray:
    """
    For every null draw the share of the other draws that are at least as high.
    """
    return np.array([(np.sum(drawn >= value)) / len(drawn) for value in drawn])


def holds_in_order(group: tuple[str, ...], signs: tuple[str, ...]) -> bool:
    rest = iter(group)
    return all(sign in rest for sign in signs)


def shown(string: list[str | None]) -> str:
    return " ".join(sign if sign is not None else "-" for sign in string)


if __name__ == "__main__":
    main()
