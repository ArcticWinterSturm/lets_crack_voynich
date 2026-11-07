"""
Thread path on the wheel of f57v: how many consecutive words of a line ONE position of the wheel spells, and whether
the shape of the path (along the outer ring up to the thread, a jump down, along the inner ring on from the thread)
holds as a rule of the whole page (RemoteFox 7 Nov 2026: "no second thread, that is shit to use and it gets tangled;
they are steps"; "what makes you cut off the left part once and the right part the next time?").

Question  For a line of f66r or f58r: which runs of consecutive words have placements that share one position of the
          wheel (one thread angle, one turn of the inner disc), and from which pieces of which rings they are spelled.
          For every word of f66r and f58r: does the shape "outer ring before the thread + inner ring after the thread"
          (the rule) spell more words than its mirror "outer ring after + inner ring before", or than the other
          two-piece shapes?
Data      Wheel 12|34 (rings 1 + 2 fixed, 3 + 4 one turning disc), front side, a thread (no ruler), placements over
          every reading of the word (box.wheel.compose.placements) in the alphabet WheelSigns: ch and sh are one sign
          of the wheel on both sides, items and words, never ee (RemoteFox 1 Nov 2026, again 7 Nov: "ch is not to be
          read as ee"); a bench with a tall sign stays the canon (tee / ete / eet).
          First listing: words of three lines as RemoteFox reads them (f58r paragraph 0 line 4 without `qor dchairam`
          and `cham` at its ends, f66r paragraph 0 line 4 without the last word `kodary`, f66r paragraph 3 line 0
          whole), up to three pieces. Second listing: every word of f66r and f58r in his reading (box.sources.page),
          two pieces of different rings.
Measure   None: an observation. First listing: for every run the box of thread angle x disc psi common to all its
          words, and the chain of placements with the fewest pieces. Second listing: the count of words of the page a
          placement of each shape spells (rule, mirror, before+before, after+after), with the turn of the disc free
          per word and with one turn per paragraph (the best turn for each shape separately).
Null      None (observation). The mirror shape measured by the same code on the same words stands in for a null of
          the shape; missing: a wheel with its items shuffled.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/thread_path.py > results/2026-11-07_thread_path/thread_path_run.txt
"""

import re
import itertools
import collections
import numpy as np
from box import wheel
from box import sources
from box.wheel import FRONT
from box.wheel import pieces
from box.wheel import placements
from box.sources.alphabet import Units
from box.sources.alphabet import Alphabet


class WheelSigns(Alphabet):
    """The canon with ch and sh as one sign of the wheel on both sides (RemoteFox 1 Nov 2026), benches as the canon."""

    __slots__ = ()

    def units(self, eva: str) -> Units:
        return tuple(
            (("ch",),) if readings and all(r == ("e", "e") for r in readings) and "ch" in eva else readings
            for readings in super().units(eva)
        )


def readings_of(eva: str, alphabet: Alphabet) -> tuple[tuple[str, ...], ...]:
    return tuple(tuple(itertools.chain.from_iterable(choice)) for choice in itertools.product(*alphabet.units(eva)))


alphabet = WheelSigns(sh_bench=False)
state = wheel.Wheel("12|34", False, alphabet=alphabet)
available = pieces(state, (FRONT,))
FULL = (0.0, 360.0)


def linear(arc):
    lo, hi = arc
    lo %= 360
    length = (hi - arc[0]) if hi >= arc[0] else (hi - arc[0]) % 360
    hi = lo + length
    return [(lo, min(hi, 360.0))] + ([(0.0, hi - 360.0)] if hi > 360 else [])


def meet(a, b):
    out = []
    for x in linear(a):
        for y in linear(b):
            lo, hi = max(x[0], y[0]), min(x[1], y[1])
            if hi - lo > 1e-6:
                out.append((lo, hi))
    return out


def boxes_of(placement):
    arcs = dict(placement.arcs)
    return [(t, p) for t in linear(arcs.get(0, FULL)) for p in linear(arcs.get(1, FULL))]


lines = {
    "f58r 0/4": "otar otar char ar al char ar ary ytalar".split(),
    "f66r 0/4": "qokeeody qokeody qokeody qokar sheky qokeeody okedy".split(),
    "f66r 3/0": "psheody cfhol shofol okeody qokaldy ytarody shedy shedy dair".split(),
}
for name, words in lines.items():
    print(f"== {name}: {' '.join(words)}")
    found = {w: placements(readings_of(w, alphabet), available, 3) for w in set(words)}
    k = 0
    while k < len(words):
        if not found[words[k]]:
            print(f"  {words[k]}: no placement up to 3 pieces, skipped")
            k += 1
            continue

        current = [(b, [p]) for p in found[words[k]] for b in boxes_of(p)]
        j = k
        while j + 1 < len(words) and found[words[j + 1]]:
            nxt = []
            for (t, p), chain in current:
                for q in found[words[j + 1]]:
                    for t2, p2 in boxes_of(q):
                        for tt in meet(t, t2):
                            for pp in meet(p, p2):
                                nxt.append(((tt, pp), chain + [q]))
            if not nxt:
                break
            current = nxt[:400]
            j += 1

        (t, p), chain = min(current, key=lambda c: sum(len(x.pieces) for x in c[1]))
        turn = f"disc turn {t[0] - p[1]:+.1f}..{t[1] - p[0]:+.1f}" if p != FULL and t != FULL else "disc free"
        print(
            f"  words {k + 1}-{j + 1} ({' '.join(words[k:j + 1])}) at ONE position: "
            f"thread {t[0]:.1f}..{t[1]:.1f}, inner disc psi {p[0]:.1f}..{p[1]:.1f} ({turn})"
        )
        for w, q in zip(words[k:j + 1], chain):
            print(f"      {w:10s} = {q.describe()}")
        k = j + 1


ORDER = {"outside": 5, "1": 4, "2": 3, "3": 2, "4": 1, "centre": 0}
PIECE = re.compile(r"(outside|centre|\d) front (\S+)(?: (before|after|on the line) '[^']*')?")
GRID = 0.5
T = np.arange(0, 360, GRID)
KINDS = ("rule", "mirror", "before+before", "after+after")


def kind_of(placement):
    parts = sorted(((ORDER[r], k or "whole") for r, _, k in PIECE.findall(placement.describe())), reverse=True)
    if len(parts) != 2 or parts[0][0] == parts[1][0]:
        return None

    (_, k1), (_, k2) = parts
    if k1 == "before" and k2 == "after":
        return "rule"
    if k1 == "after" and k2 == "before":
        return "mirror"
    if k1 == "before" and k2 == "before":
        return "before+before"
    if k1 == "after" and k2 == "after":
        return "after+after"
    return None


def turns_of(placement):
    arcs = dict(placement.arcs)
    if 1 not in arcs:
        return np.ones(len(T), dtype=bool)

    tlo, thi = arcs.get(0, (0.0, 360.0))
    plo, phi = arcs[1]
    span = (thi - tlo) % 360 if thi != tlo else 360
    pspan = (phi - plo) % 360 if phi != plo else 360
    lo = (tlo - plo - pspan) % 360
    rel = (T - lo) % 360
    return rel <= span + pspan + 1e-9


for page in ("f66r", "f58r"):
    text = sources.page(page)[0]
    paragraphs = [[w.written for line in par for w in line] for par in text.paragraphs]
    n = sum(len(p) for p in paragraphs)
    cache = {}
    free = collections.Counter()
    fixed = collections.Counter()
    for par in paragraphs:
        masks = {k: np.zeros(len(T), dtype=int) for k in KINDS}
        for w in par:
            if w not in cache:
                per = {k: np.zeros(len(T), dtype=bool) for k in KINDS}
                for p in placements(readings_of(w, alphabet), available, 2):
                    k = kind_of(p)
                    if k:
                        per[k] |= turns_of(p)
                cache[w] = per
            for k in KINDS:
                free[k] += bool(cache[w][k].any())
                masks[k] += cache[w][k]
        for k in KINDS:
            fixed[k] += int(masks[k].max())
    print(f"== {page}: {n} words, {len(paragraphs)} paragraphs; two pieces of one thread, 12|34")
    for k in KINDS:
        print(
            f"   {k:14s} turn free per word {free[k]:4d} ({free[k] / n:.3f})"
            f"   one turn per paragraph {fixed[k]:4d} ({fixed[k] / n:.3f})"
        )
