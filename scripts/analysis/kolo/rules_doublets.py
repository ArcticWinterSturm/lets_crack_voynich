"""
Doubled words as the fingerprint of a quarter turn (RemoteFox 4 Nov 2026: under quarter turns a doubled word is two
letters "so far apart that they make the doubling", his "anti-písmena"). Plants in the shape of f58r (wheel_rules.write,
the probe's setting: family, starts, Latin through a drawn permutation, no slips) under rules off, turn by word of 17,
34, 51 places and turn by line of 17; per plant the share of neighbouring words of a line that are the same (exact) and
the same up to the count of e and i (babble). The same shares of f58r in his reading. Several programs, seeds.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/rules_doublets.py 3
"""

import re
import random
import sys

import numpy as np

from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import wheel_rules_probe as probe

PROGRAMS = ("q1+below+bench2+unit", "q1+below+bench2+sign", "q4+thread4+sign", "q1+thread3+unit")
RULES = {
    "off": wr.Rules(),
    "word17": wr.Rules(turn="word", turn_step=17),
    "word34": wr.Rules(turn="word", turn_step=34),
    "word51": wr.Rules(turn="word", turn_step=51),
    "line17": wr.Rules(turn="line", turn_step=17),
}
SEEDS = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def text_of(word) -> str:
    """The first spelling of a word: chain = units, unit = alternatives, alternative = (letters, flag)."""
    return "".join("".join(unit[0][0]) for unit in word[0])


def shares(sections, lines) -> tuple[float, float]:
    exact = near = pairs = 0
    for section, line_of in zip(sections, lines):
        words = [text_of(w) for w in section]
        for k in range(1, len(words)):
            if line_of[k] != line_of[k - 1]:
                continue

            pairs += 1
            a, b = words[k - 1], words[k]
            exact += a == b
            near += re.sub(r"[ei]+", "e", a) == re.sub(r"[ei]+", "e", b)
    return exact / max(1, pairs), near / max(1, pairs)


def plant_under(world, bound, family, rules, seed):
    sections, lines, _ = probe.page_of(rd.PAGE)
    rng = random.Random(seed)
    perm = np.random.default_rng(seed).permutation(pl.ALPHABET)
    plain = [int(perm[x]) for x in pl.latin_letters(pl.PAGE_LETTERS * 3)]
    alive = np.flatnonzero(bound.alive(family))
    shape = [[len(w[0]) for w in s] for s in sections]
    for _ in range(probe.DRAW_TRIES):
        starts = [int(rng.choice(alive)) for _ in sections]
        try:
            made = wr.write(world.universe, bound, family, rules, shape, lines, plain, starts, rng)
        except wr.DeadTurn:
            continue
        lost = made.left_out / max(1, made.left_out + made.written)
        if lost <= probe.LOST_MAX:
            return made.sections, lines
    return None, None


def main():
    world = probe.World.__new__(probe.World)
    world.wheel = st.Wheel(fixed_cuts=True)
    world.composer = st.Composer(world.wheel)
    world.universe = rd.Universe.of(world.wheel)
    sections, lines, _ = probe.page_of(rd.PAGE)
    ex, ne = shares(sections, lines)
    print(f"f58r: exact {ex:.3f}, babble {ne:.3f}", flush=True)
    for name in PROGRAMS:
        bound = world.bound(name)
        families = [f for f in wr.FAMILIES if bound.alive(f).sum() >= 8]
        for label, rules in RULES.items():
            got = []
            for seed in range(1, SEEDS + 1):
                made, made_lines = plant_under(world, bound, families[seed % len(families)], rules, seed)
                if made is not None:
                    got.append(shares(made, made_lines))
            if not got:
                print(f"{name} {label}: no plant", flush=True)
                continue
            exact = [round(g[0], 3) for g in got]
            near = [round(g[1], 3) for g in got]
            print(f"{name} {label}: exact {exact} babble {near}", flush=True)


main()
