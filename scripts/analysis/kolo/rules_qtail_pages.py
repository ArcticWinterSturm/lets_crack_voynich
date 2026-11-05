"""
q as a jump under qokar (RemoteFox 28 Oct, I242; wheel_rules q_aim) measured page by page and summed over the pages of a
hand: after the prefix qok the beak is aimed under qokar, so the tails of q-words are written from one position of the
disc and are less varied than the other words of the same page.

Measure   per page with at least MIN_Q q-words: d = entropy (bits) of the first unit of the tails of its q-words (after
          the prefix PREFIX, wheel_rules.strip_q) minus the mean entropy of the first unit of SUBSAMPLES random sets of
          the page's other words of the same size (the small-sample bias of entropy cancels); S = sum of d over the
          pages. Beside: the same for the second unit.
Control   plants page by page in the shape of every page (wheel_rules.write: lengths in units, the q prefix where the
          page has it), the same program, family, starts and Latin, with the jump (q_prefix PREFIX, q_aim) and with the
          prefix only (the control of the jump): S of the jump must lie below S of the prefix only in every draw.
Manuscript S of the hand's pages in his reading (box.sources), against the plants' two sides.
Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/rules_qtail_pages.py --hand 2 --seeds 2
"""

from __future__ import annotations

import math
import random
import argparse
from collections import Counter

import numpy as np

from box import sources
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import wheel_rules_probe as probe

PREFIX = "qok"
MIN_Q = 5
SUBSAMPLES = 200
PROGRAMS = ("q1+below+bench2+unit", "q1+thread3+unit")


def main() -> None:
    args = parse_args()
    names = [page.name for page in sources.pages(hands=args.hand)]
    pages = []
    for name in names:
        sections = rd.manuscript_sections(name)
        lines = rd.manuscript_lines(name)
        _, _, cut = wr.strip_q(sections, PREFIX)
        if sum(bool(c) for cs in cut for c in cs) >= MIN_Q:
            pages.append((name, sections, lines, cut))
    print(f"hand {args.hand}: {len(names)} pages, {len(pages)} with at least {MIN_Q} q-words", flush=True)
    rng = random.Random(1)
    s1, s2 = total(pages, [p[1] for p in pages], rng)
    print(f"manuscript: S first {s1:+.2f}, second {s2:+.2f}", flush=True)
    world = probe.World.__new__(probe.World)
    world.wheel = st.Wheel(fixed_cuts=True)
    world.composer = st.Composer(world.wheel)
    world.universe = rd.Universe.of(world.wheel)
    plain = pl.latin_letters(pl.PAGE_LETTERS * 3)
    for name in PROGRAMS:
        bound = world.bound(name)
        families = [f for f in wr.FAMILIES if bound.alive(f).sum() >= 8]
        for seed in range(1, args.seeds + 1):
            row = {}
            for label, rules in (("jump", wr.Rules(q_prefix=PREFIX, q_aim=True)), ("prefix", wr.Rules(q_prefix=PREFIX))):
                written = [plant_page(world, bound, families[seed % len(families)], rules, seed * 1000 + k, page, plain) for k, page in enumerate(pages)]
                kept = [(p, w) for p, w in zip(pages, written) if w is not None]
                row[label] = (total([p for p, _ in kept], [w for _, w in kept], random.Random(seed)), len(kept))
            (j1, j2), nj = row["jump"]
            (p1, p2), npf = row["prefix"]
            print(f"{name} seed {seed}: jump S {j1:+.2f} / {j2:+.2f} ({nj} pages), prefix only S {p1:+.2f} / {p2:+.2f} ({npf} pages)", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--hand", default="2")
    parser.add_argument("--seeds", type=int, default=2)
    return parser.parse_args()


def total(pages: list, texts: list, rng: random.Random) -> tuple[float, float]:
    """S over the pages: the sum of d for the first and the second unit of the tail."""
    first = second = 0.0
    for (_, _, _, cut), sections in zip(pages, texts):
        d1, d2 = page_difference(sections, cut, rng)
        first += d1
        second += d2
    return first, second


def page_difference(sections: list, cut: list, rng: random.Random) -> tuple[float, float]:
    q_units, other_units = [], []
    for section, cuts in zip(sections, cut):
        for word, c in zip(section, cuts):
            units = units_of(word)
            tail = units[len(c):] if c else units
            (q_units if c else other_units).append(tail)
    out = []
    for at in (0, 1):
        q = [t[at] for t in q_units if len(t) > at]
        other = [t[at] for t in other_units if len(t) > at]
        if len(q) < 2 or len(other) < len(q):
            out.append(0.0)
            continue

        mean = sum(entropy(Counter(rng.sample(other, len(q)))) for _ in range(SUBSAMPLES)) / SUBSAMPLES
        out.append(entropy(Counter(q)) - mean)
    return out[0], out[1]


def plant_page(world, bound, family, rules, seed, page, plain):
    """The page written by the program under the rules, or None when no draw keeps enough letters."""
    _, sections, lines, cut = page
    rng = random.Random(seed)
    start = (seed * 7919) % max(1, len(plain) - 4000)
    perm = np.random.default_rng(seed).permutation(pl.ALPHABET)
    letters = [int(perm[x]) for x in plain[start:] + plain[:start]]
    alive = np.flatnonzero(bound.alive(family))
    shape = [[max(1, len(w[0]) - len(c)) for w, c in zip(s, cs)] for s, cs in zip(sections, cut)]
    for _ in range(probe.DRAW_TRIES):
        starts = [int(rng.choice(alive)) for _ in sections]
        try:
            made = wr.write(world.universe, bound, family, rules, shape, lines, letters, starts, rng, None, cut)
        except wr.DeadTurn:
            continue
        if made.left_out / max(1, made.left_out + made.written) <= probe.LOST_MAX:
            return made.sections
    return None


def units_of(word) -> list[str]:
    """The first spelling of a word: chain = units, unit = alternatives, alternative = (letters, flag)."""
    return ["".join(unit[0][0]) for unit in word[0]]


def entropy(counts: Counter) -> float:
    n = sum(counts.values())
    return -sum(c / n * math.log2(c / n) for c in counts.values()) if n else 0.0


if __name__ == "__main__":
    main()
