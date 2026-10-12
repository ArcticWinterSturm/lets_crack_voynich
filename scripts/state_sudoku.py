"""
Sudoku by states: a free key glyph -> letter for every state of the device, one language score over all of them
(RemoteFox, 12 Oct 2026: "a co ten pořádnej bruteforce"). The last of the three parts of the breaker: I109 tried
the row as an alphabet with turning (no free key), I108 a free key with one symbol per word (no state); this is a
free key at the glyph level with the state partition measured today.

State of a word: its class (E, EA, A, N; quarter_walk.klass with benches as e) x the half of the line (first,
second) x the last glyph of the word before (y, n, r, l, o, d, s, other, none at the line start) = 4 x 2 x 9 keys.
Signs: the glyphs of the word under the reading of the alphabet page: `ch` -> e e, `sh` -> e e, a gallows in a
bench -> gallows e e, runs of i kept as one sign, everything else as written. Every state has its own one-to-one
key sign -> letter (letters of the language under the "medieval" fold; when there are more signs than letters, a
letter may take two). Score: the trigram bits per letter of the decoded text of a SAMPLE of lines (lines kept
whole, words joined without spaces) under one language (scripts/language_model). Annealing over the keys of all
states at once (a move changes one sign of one state); MOVES moves, RESTARTS restarts; the decoded text is
re-scored in full after every move.
Comparisons, for every language: (1) one key for everything (the plain substitution baseline); (2) the keys by
state; (3) null: the keys by a random partition of the words into the same number of states with the same sizes
(DRAWS draws) - more keys always fit better, so (2) counts only above (3); (4) the lexicon share after the best
keys (Language.segment). Control: a chunk of the language's held-out text cut into fake words of 3..7 letters
with states assigned by the same rule from the fake words, every state enciphered by its own random key into
signs; the breaker must bring it back near the bits of the plain text, and (2) must beat (3) there.
Text: hands 2 and 3 (language B) unless HAND says otherwise.
Environment: LANGS (comma list, default latin,ofr,frm,oldczech,mhg,italianmed), SAMPLE (lines, 400), MOVES (20000),
RESTARTS (2), DRAWS (2), HAND ("23" or "1"); POSITION=1 gives every state three keys, one per part of the word
(start, core, ending of word_parts), so that a replacement around the core can differ from one inside it
(RemoteFox: "děláme i replacementy těch věcí kolem kořenů?"); MERGE=1 reads the family of `a` (aiin, ar, al, am)
and `qo` as single signs.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/state_sudoku.py > state_sudoku_run.txt
"""

from __future__ import annotations

import math
import os
import re
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from label_pages import read as read_pages  # noqa: E402
from language_model import Language  # noqa: E402
from lines import GLYPHS  # noqa: E402
from quarter_walk import klass  # noqa: E402
from word_parts import parts  # noqa: E402

LANGS = os.environ.get("LANGS", "latin,ofr,frm,oldczech,mhg,italianmed").split(",")
SAMPLE = int(os.environ.get("SAMPLE", 400))
MOVES = int(os.environ.get("MOVES", 20000))
RESTARTS = int(os.environ.get("RESTARTS", 2))
DRAWS = int(os.environ.get("DRAWS", 2))
HAND = os.environ.get("HAND", "23")
POSITION = os.environ.get("POSITION", "0") == "1"
MERGE = os.environ.get("MERGE", "0") == "1"
A_FAMILY = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")
BENCH_GALLOWS = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
PREV = {"y", "n", "r", "l", "o", "d", "s"}


def signs_of(word: str) -> list[str]:
    out = []
    tokens = A_FAMILY.findall(word) if MERGE else GLYPHS.findall(word)
    if MERGE:
        merged = []
        for g in tokens:
            if g[0] == "a" and len(g) > 1:
                merged.append("aiin" if g.endswith("n") else "ar" if g.endswith("r") else "al" if g.endswith("l") else "am")
            else:
                merged.append(g)
        tokens = merged
        if len(tokens) >= 2 and tokens[0] == "q" and tokens[1] == "o":
            tokens = ["qo"] + tokens[2:]
    for g in tokens:
        if g in ("ch", "sh"):
            out += ["e", "e"]
        elif g in BENCH_GALLOWS:
            out += [BENCH_GALLOWS[g], "e", "e"]
        else:
            out.append(g)
    return out


def state_of(word: str, place: int, n: int, prev: str | None) -> tuple:
    last = "none" if prev is None else (prev if prev in PREV else "other")
    return (klass(word, True), 0 if place < n / 2 else 1, last)


def lines_of(hand: str) -> list:
    out = []
    for page in read_pages().values():
        if page.name == "f57v" or page.hand not in set(hand):
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))]
                if len(words) >= 5:
                    out.append(words)
    return out


def prepare(lines: list):
    """Every word as (state, signs); states numbered."""
    items = []
    states: dict = {}
    for words in lines:
        prev = None
        row = []
        for i, w in enumerate(words):
            st = state_of(w, i, len(words), prev)
            if st not in states:
                states[st] = len(states)
            if POSITION:
                g = GLYPHS.findall(w)
                start, core, ending = parts(tuple(g))
                for pi, part in enumerate((start, core, ending)):
                    if part != "-":
                        key = (st, pi)
                        if key not in states:
                            states[key] = len(states)
                        row.append((states[key], signs_of(part)))
            else:
                row.append((states[st], signs_of(w)))
            g = GLYPHS.findall(w)
            prev = g[-1] if g else None
        items.append(row)
    return items, states


def relabel_random(items: list, n_states: int, rng: random.Random) -> list:
    labels = [s for row in items for s, _ in row]
    rng.shuffle(labels)
    out, k = [], 0
    for row in items:
        new = []
        for _s, signs in row:
            new.append((labels[k], signs))
            k += 1
        out.append(new)
    return out


def decode(items: list, keys: list) -> list[str]:
    out = []
    for row in items:
        for s, signs in row:
            k = keys[s]
            out += [k[x] for x in signs]
    return out


def anneal(items: list, n_states: int, lang: Language, rng: random.Random, single: bool = False) -> tuple[float, list]:
    signs = sorted({x for row in items for _, ss in row for x in ss})
    letters = [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]
    cap = max(1, math.ceil(len(signs) / len(letters)))
    best_bits, best_keys = math.inf, None
    for _ in range(RESTARTS):
        keys = []
        for _s in range(1 if single else n_states):
            pool = [c for c in letters for _ in range(cap)]
            rng.shuffle(pool)
            keys.append(dict(zip(signs, pool)))
        if single:
            keys = [keys[0]] * n_states
        cur = lang.bits(decode(items, keys))
        for i in range(MOVES):
            t = 0.05 * (1 - i / MOVES) + 0.002
            s = 0 if single else rng.randrange(n_states)
            k = dict(keys[s])
            x = rng.choice(signs)
            if rng.random() < 0.5:
                used = Counter(k.values())
                free = [c for c in letters if used[c] < cap]
                if not free:
                    continue
                k[x] = rng.choice(free)
            else:
                y = rng.choice(signs)
                if y == x:
                    continue
                k[x], k[y] = k[y], k[x]
            cand = [k] * n_states if single else keys[:s] + [k] + keys[s + 1:]
            new = lang.bits(decode(items, cand))
            if new <= cur or rng.random() < math.exp((cur - new) / t):
                cur, keys = new, cand
        if cur < best_bits:
            best_bits, best_keys = cur, keys
    return best_bits, best_keys


def control_items(lang: Language, n_states_target: int, rng: random.Random):
    plain = lang.control(6000, rng)
    letters = sorted(set(plain))
    names = [f"S{i}" for i in range(len(letters))]
    lines, i = [], 0
    while i < len(plain) - 10 and len(lines) < 120:
        words = []
        for _ in range(rng.randint(6, 10)):
            n = rng.randint(3, 7)
            if i + n > len(plain):
                break
            words.append(plain[i:i + n])
            i += n
        if len(words) >= 5:
            lines.append(words)
    # states from the fake words: class by first letter bucket x half x last letter of the word before
    items, states = [], {}
    for words in lines:
        prev = None
        row = []
        for j, w in enumerate(words):
            st = ("abcde".find(w[0]) % 4, 0 if j < len(words) / 2 else 1, prev if prev in set("aeiou") else ("none" if prev is None else "other"))
            if st not in states:
                states[st] = len(states)
            row.append((states[st], w))
            prev = w[-1]
        items.append(row)
    keys = []
    for _ in range(len(states)):
        nm = names[:]
        rng.shuffle(nm)
        keys.append(dict(zip(letters, nm)))
    enc = [[(s, [keys[s][c] for c in w]) for s, w in row] for row in items]
    return enc, len(states), lang.bits(list(plain[:sum(len(w) for row in lines for w in row)]))


def report(label: str, items: list, n_states: int, lang: Language, rng: random.Random, plain_bits: float | None = None):
    b1, _k1 = anneal(items, n_states, lang, rng, single=True)
    bs, ks = anneal(items, n_states, lang, rng)
    nulls = []
    for _ in range(DRAWS):
        nulls.append(anneal(relabel_random(items, n_states, rng), n_states, lang, rng)[0])
    m = sum(nulls) / len(nulls)
    pieces, share = lang.segment(decode(items, ks), min_len=4)
    words = " ".join(p for p in pieces if len(p) >= 4 and p in lang.lexicon)[:90]
    extra = f", čistý text {plain_bits:.2f}" if plain_bits is not None else ""
    print(f"   {label:<10} jeden klíč {b1:.3f} | klíče po stavech {bs:.3f} | náhodné stavy {m:.3f} | zisk stavů nad náhodnými {m - bs:+.3f} | slovník {share:.2f}{extra} | {words}")
    sys.stdout.flush()


def main() -> None:
    rng = random.Random(11)
    lines = lines_of(HAND)
    rng.shuffle(lines)
    lines = lines[:SAMPLE]
    items, states = prepare(lines)
    n_glyphs = sum(len(ss) for row in items for _, ss in row)
    print(f"ruka {HAND}: {len(lines)} řádků, {sum(len(r) for r in items)} slov, {n_glyphs} znaků; {len(states)} stavů; jazyky {LANGS}; žíhání {RESTARTS} x {MOVES}, nula {DRAWS}x náhodné stavy\n")
    sys.stdout.flush()
    langs = {g: Language(g, "medieval") for g in LANGS}
    print("== kontrola: jazyk pod klíčem závislým na stavu (bity na písmeno)")
    for g in LANGS[:2]:
        enc, n_st, plain_bits = control_items(langs[g], len(states), rng)
        report(g, enc, n_st, langs[g], rng, plain_bits)
    print("\n== rukopis")
    for g in LANGS:
        report(g, items, len(states), langs[g], rng)


if __name__ == "__main__":
    main()
