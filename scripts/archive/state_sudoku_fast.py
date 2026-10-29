"""
Sudoku by states, with incremental scoring (scripts/state_sudoku.py with 40000 moves did not converge: the
planted state-dependent key of the control was not recovered, and the keys by state scored worse than one key).

Same data, states, readings and comparisons as state_sudoku.py (it is imported for them). The difference: a move
changes the letter of one sign in one state (or swaps two signs of one state), and only the positions of the
decoded text that the move touches are re-scored: the positions of that sign in that state and the two letters
after each of them (the trigram context). That is some tens of positions instead of the whole text, so the
annealing can take MOVES in the millions. Letters' log-probabilities are cached per trigram.
Acceptance test built in: the control (a language under a state-dependent key) must come back within 0.25 bits
of its plain text, else the run says so and does not trust the manuscript's numbers.

Environment as state_sudoku.py (LANGS, SAMPLE, MOVES default 2000000, RESTARTS 1, DRAWS 2, HAND, POSITION, MERGE).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/state_sudoku_fast.py > state_sudoku_fast_run.txt
"""

from __future__ import annotations

import math
import os
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import state_sudoku as base  # noqa: E402
from language_model import Language  # noqa: E402

MOVES = int(os.environ.get("MOVES", 2000000))
RESTARTS = int(os.environ.get("RESTARTS", 1))
DRAWS = int(os.environ.get("DRAWS", 2))


class Scorer:
    def __init__(self, items: list, lang: Language):
        self.lang = lang
        self.signs, self.states = [], []
        for row in items:
            for s, ss in row:
                for x in ss:
                    self.signs.append(x)
                    self.states.append(s)
        self.n = len(self.signs)
        self.where: dict = defaultdict(list)
        for i, (s, x) in enumerate(zip(self.states, self.signs)):
            self.where[(s, x)].append(i)
        self.cache: dict = {}
        self.letters = [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]

    def logp(self, a, b, c) -> float:
        key = (a, b, c)
        v = self.cache.get(key)
        if v is None:
            v = -math.log2(self.lang.prob(a, b, c))
            self.cache[key] = v
        return v

    def term(self, text: list, i: int) -> float:
        return self.logp(text[i - 2] if i >= 2 else None, text[i - 1] if i >= 1 else None, text[i])

    def total(self, text: list) -> float:
        return sum(self.term(text, i) for i in range(self.n))

    def decode(self, keys: list) -> list:
        return [keys[s][x] for s, x in zip(self.states, self.signs)]

    def delta(self, text: list, positions: list, new_letters: dict) -> float:
        """Change of the total when the letters at `positions` become new_letters[i]; touched = positions and the
        two after each."""
        touched = set()
        for i in positions:
            touched.update((i, i + 1, i + 2))
        touched = [i for i in touched if i < self.n]
        old = sum(self.term(text, i) for i in touched)
        saved = {i: text[i] for i in positions}
        for i, c in new_letters.items():
            text[i] = c
        new = sum(self.term(text, i) for i in touched)
        for i, c in saved.items():
            text[i] = c
        return new - old


def anneal(items: list, n_states: int, lang: Language, rng: random.Random, single: bool = False) -> tuple[float, list]:
    sc = Scorer(items, lang)
    all_signs = sorted(set(sc.signs))
    signs_in = defaultdict(set)
    for s, x in zip(sc.states, sc.signs):
        signs_in[s].add(x)
    cap = max(1, math.ceil(len(all_signs) / len(sc.letters)))
    best_bits, best_keys = math.inf, None
    for _ in range(RESTARTS):
        if single:
            pool = [c for c in sc.letters for _ in range(cap)]
            rng.shuffle(pool)
            k0 = dict(zip(all_signs, pool))
            keys = [dict(k0) for _ in range(n_states)]
        else:
            keys = []
            for _s in range(n_states):
                pool = [c for c in sc.letters for _ in range(cap)]
                rng.shuffle(pool)
                keys.append(dict(zip(all_signs, pool)))
        text = sc.decode(keys)
        cur = sc.total(text)
        used = [Counter(k.values()) for k in keys]
        for m in range(MOVES):
            t = 0.08 * (1 - m / MOVES) + 0.001
            s = rng.randrange(n_states)
            if not signs_in[s]:
                continue
            x = rng.choice(tuple(signs_in[s]))
            if single:
                target_states = range(n_states)
            else:
                target_states = (s,)
            if rng.random() < 0.5:
                free = [c for c in sc.letters if used[s][c] < cap]
                if not free:
                    continue
                y = rng.choice(free)
                positions, new_letters, changes = [], {}, []
                for st in target_states:
                    old_letter = keys[st][x]
                    for i in sc.where.get((st, x), ()):
                        positions.append(i)
                        new_letters[i] = y
                    changes.append((st, x, old_letter, y))
            else:
                x2 = rng.choice(all_signs)
                if x2 == x:
                    continue
                positions, new_letters, changes = [], {}, []
                for st in target_states:
                    a, b = keys[st][x], keys[st][x2]
                    for i in sc.where.get((st, x), ()):
                        positions.append(i)
                        new_letters[i] = b
                    for i in sc.where.get((st, x2), ()):
                        positions.append(i)
                        new_letters[i] = a
                    changes.append((st, x, a, b))
                    changes.append((st, x2, b, a))
            if not positions:
                continue
            d = sc.delta(text, positions, new_letters)
            if d <= 0 or rng.random() < math.exp(-d / (t * max(1, len(positions)))):
                for i, c in new_letters.items():
                    text[i] = c
                for st, sign, old_letter, new_letter in changes:
                    keys[st][sign] = new_letter
                    used[st][old_letter] -= 1
                    used[st][new_letter] += 1
                cur += d
        if cur < best_bits:
            best_bits, best_keys = cur, [dict(k) for k in keys]
    return best_bits / sc.n, best_keys


def report(label: str, items: list, n_states: int, lang: Language, rng: random.Random, plain_bits: float | None = None) -> float:
    b1, _ = anneal(items, n_states, lang, rng, single=True)
    bs, ks = anneal(items, n_states, lang, rng)
    nulls = [anneal(base.relabel_random(items, n_states, rng), n_states, lang, rng)[0] for _ in range(DRAWS)]
    m = sum(nulls) / len(nulls)
    pieces, share = lang.segment(base.decode(items, ks), min_len=4)
    words = " ".join(p for p in pieces if len(p) >= 4 and p in lang.lexicon)[:90]
    extra = f", čistý text {plain_bits:.2f}" if plain_bits is not None else ""
    print(f"   {label:<10} jeden klíč {b1:.3f} | klíče po stavech {bs:.3f} | náhodné stavy {m:.3f} | zisk stavů nad náhodnými {m - bs:+.3f} | slovník {share:.2f}{extra} | {words}")
    sys.stdout.flush()
    return bs


def main() -> None:
    rng = random.Random(11)
    lines = base.lines_of(base.HAND)
    rng.shuffle(lines)
    lines = lines[:base.SAMPLE]
    items, states = base.prepare(lines)
    n_glyphs = sum(len(ss) for row in items for _, ss in row)
    print(f"ruka {base.HAND}: {len(lines)} řádků, {sum(len(r) for r in items)} kusů, {n_glyphs} znaků; {len(states)} stavů; jazyky {base.LANGS}; žíhání {RESTARTS} x {MOVES} (přírůstkové skóre), nula {DRAWS}x náhodné stavy; místo ve slově {base.POSITION}, sloučené znaky {base.MERGE}\n")
    sys.stdout.flush()
    langs = {g: Language(g, "medieval") for g in base.LANGS}
    print("== kontrola: jazyk pod klíčem závislým na stavu")
    ok = True
    for g in base.LANGS[:2]:
        enc, n_st, plain_bits = base.control_items(langs[g], len(states), rng)
        bs = report(g, enc, n_st, langs[g], rng, plain_bits)
        if bs > plain_bits + 0.25:
            ok = False
    print("   kontrola " + ("prošla: zasazený klíč se vrací" if ok else "NEPROŠLA: zasazený klíč se nevrací, čísla rukopisu níž nejsou důvěryhodná"))
    print("\n== rukopis")
    for g in base.LANGS:
        report(g, items, len(states), langs[g], rng)


if __name__ == "__main__":
    main()
