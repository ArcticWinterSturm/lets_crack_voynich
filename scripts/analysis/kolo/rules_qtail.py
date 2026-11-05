"""
q as a jump under qokar (RemoteFox 28 Oct, I242; wheel_rules q_aim): after the prefix qok the beak is aimed under qokar,
so the tails of q-words are written from one position of the disc and should be less varied than the tails of the other
words. Measure: entropy (bits) of the first unit of the tail of q-words over the entropy of the first unit of the other
words (ratio), and the same for the second unit. Plants in the shape of f58r (wheel_rules.write): q_prefix qok with
q_aim (the rule) and without (the prefix cut only, the control of the jump); f58r in his reading beside.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/rules_qtail.py 4
"""

import math
import random
import sys
from collections import Counter

import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import wheel_rules_probe as probe

PROGRAMS = ("q1+below+bench2+unit", "q1+thread3+unit", "q1+below+bench2+sign")
PREFIX = "qok"
SEEDS = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def units_of(word) -> list[str]:
    return ["".join(unit[0][0]) for unit in word[0]]


def entropy(counts: Counter) -> float:
    n = sum(counts.values())
    return -sum(c / n * math.log2(c / n) for c in counts.values()) if n else float("nan")


def ratios(sections, cut) -> tuple[float, float, int]:
    q1, o1, q2, o2 = Counter(), Counter(), Counter(), Counter()
    nq = 0
    for section, cuts in zip(sections, cut):
        for word, c in zip(section, cuts):
            units = units_of(word)
            tail = units[len(c):] if c else units
            if not tail:
                continue

            if c:
                nq += 1
                q1[tail[0]] += 1
                if len(tail) > 1:
                    q2[tail[1]] += 1
            else:
                o1[tail[0]] += 1
                if len(tail) > 1:
                    o2[tail[1]] += 1
    return entropy(q1) / entropy(o1), entropy(q2) / entropy(o2), nq


def plant_under(world, bound, family, rules, seed, sections, lines, cut):
    rng = random.Random(seed)
    perm = np.random.default_rng(seed).permutation(pl.ALPHABET)
    plain = [int(perm[x]) for x in pl.latin_letters(pl.PAGE_LETTERS * 3)]
    alive = np.flatnonzero(bound.alive(family))
    shape = [[max(1, len(w[0]) - len(c)) for w, c in zip(s, cs)] for s, cs in zip(sections, cut)]
    for _ in range(probe.DRAW_TRIES):
        starts = [int(rng.choice(alive)) for _ in sections]
        try:
            made = wr.write(world.universe, bound, family, rules, shape, lines, plain, starts, rng, None, cut)
        except wr.DeadTurn:
            continue
        if made.left_out / max(1, made.left_out + made.written) <= probe.LOST_MAX:
            return made.sections
    return None


def main():
    world = probe.World.__new__(probe.World)
    world.wheel = st.Wheel(fixed_cuts=True)
    world.composer = st.Composer(world.wheel)
    world.universe = rd.Universe.of(world.wheel)
    sections, lines, _ = probe.page_of(rd.PAGE)
    _, _, cut = wr.strip_q(sections, PREFIX)
    r1, r2, nq = ratios(sections, cut)
    print(f"f58r: q-words {nq}; entropy ratio q/other, first tail unit {r1:.3f}, second {r2:.3f}", flush=True)
    for name in PROGRAMS:
        bound = world.bound(name)
        families = [f for f in wr.FAMILIES if bound.alive(f).sum() >= 8]
        for label, rules in (("jump", wr.Rules(q_prefix=PREFIX, q_aim=True)), ("prefix only", wr.Rules(q_prefix=PREFIX))):
            got = []
            for seed in range(1, SEEDS + 1):
                made = plant_under(world, bound, families[seed % len(families)], rules, seed, sections, lines, cut)
                if made is not None:
                    got.append(ratios(made, cut))
            shown = [(round(a, 3), round(b, 3)) for a, b, _ in got]
            print(f"{name} {label}: (first, second) {shown}", flush=True)


main()
