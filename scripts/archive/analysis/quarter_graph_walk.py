"""
The transition graph in the centre of the wheel as the step of the device: does the text along the line walk
the quarters by jumps of the graph, and is the word an output of the transition (Mealy) or of the state (Moore)?
(RemoteFox, 12 Oct 2026: "možná to skáče po těch čtvrtinách a zároveň po úhlech otáček"; "moje teorie
původně byla, že to dělá stavový stroj, Mealy machine".)

State of a word: its class by what the quarters of the wheel hold (scripts/quarter_walk.py): E (glyph `e`, no
family of `a`), EA (both), A (family of `a`, no `e`), N (neither); as a cycle E -> EA -> A -> N -> E, so that a
step between consecutive words is stay (0), forward to the neighbour (+1), opposite (+2) or back (-1).
1. Kinds of step along the line (inner words of lines of 5+ words) against lines with their words shuffled
   (DRAWS draws): the share of each kind, z. The graph of inscriptions allows every kind; the gazes of the figures
   (RemoteFox) allow only forward and 3 <-> 4 at the end; the arcs only neighbours, the rays only opposite.
2. Mealy or Moore: bits saved per word when predicting the start of a word (its first glyph) from the class of
   the word itself (Moore), from the class of the word before as well (Mealy), from the last glyph of the word
   before (the seam), and from all three; held-out halves of the lines, part_attention.gain. The increment of
   the class of the word before beyond its last glyph is what a transition output would leave.
3. The fine step: the share of `t` against `k` (gallows of the word, bench gallows by their letter) by the place
   of the word in the line (1..6 from the start) and by the place of the word in its run of the same class
   (1..4); which of the two carries the drift (I96) and whether the drift restarts at a change of class.
Texts: paragraph lines, hands 1, 2, 3 and all (label_pages, as written).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/quarter_graph_walk.py > quarter_graph_walk_run.txt
"""

from __future__ import annotations

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from lines import GLYPHS  # noqa: E402
from part_attention import gain  # noqa: E402
from quarter_walk import klass  # noqa: E402

CYCLE = {"E": 0, "EA": 1, "A": 2, "N": 3}
KINDS = {0: "stání", 1: "dopředu k sousedovi", 2: "naproti", 3: "zpět k sousedovi"}
DRAWS = 100


def lines_by_hand() -> dict:
    by_hand: dict = defaultdict(list)
    for page in read_pages().values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w)]
                if len(words) >= 5:
                    by_hand[page.hand].append(words)
                    by_hand["all"].append(words)
    return by_hand


def steps(lines: list) -> Counter:
    c: Counter = Counter()
    for words in lines:
        cls = [CYCLE[klass(w, False)] for w in words[1:-1]]
        for a, b in zip(cls, cls[1:]):
            c[(b - a) % 4] += 1
    return c


def shuffled(lines: list, rng: random.Random) -> list:
    out = []
    for w in lines:
        x = w[:]
        rng.shuffle(x)
        out.append(x)
    return out


def gallows(word: str) -> str | None:
    for g in GLYPHS.findall(word):
        letter = g[1] if len(g) == 3 and g[0] == "c" else g
        if letter in "kt":
            return letter
    return None


def main() -> None:
    rng = random.Random(2)
    by_hand = lines_by_hand()
    print("== 1. druhy kroků mezi třídami sousedních slov (vnitřek řádku), podíl; nula = slova řádku přeházená")
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand]
        obs = steps(lines)
        tot = sum(obs.values())
        nulls = [steps(shuffled(lines, rng)) for _ in range(DRAWS)]
        cells = []
        for k in (0, 1, 2, 3):
            vals = [n[k] / max(sum(n.values()), 1) for n in nulls]
            m = sum(vals) / len(vals)
            sd = (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5
            cells.append(f"{KINDS[k]} {obs[k] / tot:.3f} (nula {m:.3f}, z {(obs[k] / tot - m) / sd if sd else 0:+.1f})")
        print(f"   ruka {hand:<3} {tot:6d} kroků: " + "; ".join(cells))
    print()
    print("== 2. Mealy nebo Moore: bity na slovo při předpovědi prvního glyfu slova (půlky řádků, průměr obou směrů)")
    print("   klíče: třída slova (Moore); + třída slova před (Mealy); poslední glyf slova před (šev); třída + poslední glyf; všechno")
    for hand in ("1", "2", "3", "all"):
        lines = by_hand[hand][:]
        rng.shuffle(lines)
        h = len(lines) // 2
        halves = (lines[:h], lines[h:])

        def pairs(ls, key):
            out = []
            for words in ls:
                for prev, w in zip(words, words[1:]):
                    g = GLYPHS.findall(w)
                    pg = GLYPHS.findall(prev)
                    if not g or not pg:
                        continue
                    c, pc = klass(w, False), klass(prev, False)
                    k = {"třída": c, "třída+před": (c, pc), "šev": pg[-1], "třída+šev": (c, pg[-1]), "vše": (c, pc, pg[-1])}[key]
                    out.append((k, g[0]))
            return out

        cells = []
        for key in ("třída", "třída+před", "šev", "třída+šev", "vše"):
            a, b = pairs(halves[0], key), pairs(halves[1], key)
            cells.append(f"{key} {(gain(a, b) + gain(b, a)) / 2:.3f}")
        print(f"   ruka {hand:<3} " + "; ".join(cells))
    print()
    print("== 3. jemný posun: podíl t mezi slovy s k nebo t, podle místa v řádku (1..6 od začátku) a podle místa v běhu stejné třídy (1..4)")
    for hand in ("1", "2", "3", "all"):
        lines = [w for w in by_hand[hand] if len(w) >= 7]
        by_place: dict = defaultdict(lambda: [0, 0])
        by_run: dict = defaultdict(lambda: [0, 0])
        by_both: dict = defaultdict(lambda: [0, 0])
        for words in lines:
            run = 0
            prev_cls = None
            for i, w in enumerate(words):
                c = klass(w, False)
                run = run + 1 if c == prev_cls else 1
                prev_cls = c
                g = gallows(w)
                if g is None or i == 0 or i == len(words) - 1:
                    continue
                for d, k in ((by_place, min(i, 6)), (by_run, min(run, 4)), (by_both, (min(i, 6), min(run, 4)))):
                    d[k][1] += 1
                    d[k][0] += g == "t"
        print(f"   ruka {hand:<3} podle místa v řádku: " + " ".join(f"{k}:{v[0]/v[1]:.2f}({v[1]})" for k, v in sorted(by_place.items())))
        print(f"            podle místa v běhu třídy: " + " ".join(f"{k}:{v[0]/v[1]:.2f}({v[1]})" for k, v in sorted(by_run.items())))
        rows = defaultdict(dict)
        for (p, r), v in by_both.items():
            rows[p][r] = v
        print("            místo v řádku × místo v běhu (podíl t, n):")
        for p in sorted(rows):
            print(f"               místo {p}: " + " ".join(f"běh {r}: {v[0]/v[1]:.2f}({v[1]})" for r, v in sorted(rows[p].items()) if v[1] >= 30))
    print()


if __name__ == "__main__":
    main()
