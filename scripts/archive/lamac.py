"""
The breaker of 13 Oct 2026 (docs/archiv/lamac_design_2026-10-15.md): a free key sign -> 0 to 3 letters for every state of the
device, one language score, against random states, with a control and a checkpoint.

Question  Is the text a language written by a substitution whose key depends on the state of the device?
Signs     Every glyph of lines.GLYPHS is a sign; the benches ch sh ckh cth cph cfh and the family of a (ain aiin
          air aiir al ar am an, every shape its own sign, never merged) are signs of their own (--bench sign, the
          main reading); --bench ee reads the benches as runs of e (the alternative). Runs of i are one sign.
State     states64:  class of the word (E, EA, A, N by quarter_walk.klass) x half of the line x last glyph of the
                     word before (y n r l o d s, other, none at the line start)
          states144: the same with the quarter of the line instead of the half
          position:  states64 x part of the word (start, core, ending of word_parts), every part its own key
          page:      the page the line stands on (the sample is then whole pages, --sample of them), the colour of
                     the page (I112) as the state
Homophones  --cap N lets up to N signs of a state share one letter (default 2; the cipher letter -> several signs
          reads back as several signs -> one letter). With a cap above 2 a price keeps the letter frequencies
          of the decoded text near those of the language (--freq-cost bits per letter of divergence), or the
          search collapses on the commonest letters.
Key       one table per state, sign -> string of letters: 0 letters (the sign is a setting, carries nothing),
          1 letter, and for the benches and the family of a up to 3 letters. Within a state no two signs give the
          same string, a letter is the whole output of at most two signs, and at most a quarter of the signs of
          the state give nothing: without this the search collapses on the commonest trigrams of the language
          (`estes entre teste`) and the control does not come back. And a price for describing the key (MDL): a
          cell of one letter is free, every letter beyond the first and every dropped sign costs log2(letters)
          bits once per cell, so that a frequent sign can earn a second letter by its occurrences and a rare
          one stays at one letter; without it the breaker found keys scoring below the plain text and wrong.
          And a price for a state's cell that differs from the commonest string of that sign across states
          (half a letter), so that the states differ only where their occurrences pay for it: with three to
          eight occurrences per cell nothing else keeps 64 free keys from fitting noise.
Score     bits per SIGN of the decoded text under the trigrams of a language (scripts/language_model), lines
          whole, words joined: the bits of all letters a sign gives, so that two letters cost what two letters
          cost; a sign that gives no letter costs the bits of a letter without context (the unigram entropy of the
          language), so that dropping a sign pays as a letter nothing predicts. Per letter the breaker cheated
          (dropped nearly everything and kept `se`, `et`). Annealing over the cells of all states, MOVES moves,
          only the letters a move touches are re-scored.
Compared  (1) one key for all states; (2) the keys by state; (3) the keys by a random partition into states of
          the same sizes, DRAWS draws; (4) the lexicon share after the best keys. Gain = (3) - (2).
Control   held-out text of the language with four frequent bigrams written as single signs, cut into fake words,
          states by the same rule, one base key (letters among letters, bigram signs among bigram signs, so that
          the breaker's big signs are exactly the planted two-letter ones) and in every state 40 % of the cells
          swapped at random; the
          breaker passes when it comes back within 0.25 bits per sign of the plain text AND its gain over random
          states is at least 0.1 bits (the planted key differs between states in 40 % of the cells only, so its
          gain is smaller than a fully random key per state would give), else the run says NEPROŠLA. The share of planted cells given back is
          printed as information: with a few occurrences per cell it cannot be high.
Output    the four numbers, the key of every state (signs -> letters, states in order of size), three decoded
          lines, one key of a null draw, index of coincidence of the decoded text.
Status    data/lamac_status/<job>.txt every 30 s: phase, move, moves per second, time left, current and best
          bits; `watch cat data/lamac_status/*.txt` shows every machine (the folder is synced).
Checkpoint  --checkpoint data/checkpoints/<job>.json, written every five minutes: finished phases with their
          numbers, the running phase with move, keys and random state. A run started again with the same checkpoint
          continues; a finished job is skipped. Never run one job on two machines at once.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac.py --variant states64 --lang ofr --checkpoint checkpoints/states64_ofr.json > lamac_states64_ofr_run.txt
Smoke test: --sample 30 --moves 150000 --draws 1
"""

from __future__ import annotations

import os
import re
import sys
import json
import math
import time
import random
import argparse
from pathlib import Path
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac_native  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from quarter_walk import klass  # noqa: E402
from language_model import ioc  # noqa: E402
from language_model import Language  # noqa: E402
from lamac_api import machine_name  # noqa: E402
from lamac_api import checkpoint_progress  # noqa: E402

SIGNS = re.compile(r"ai*[nrlm]|c[ktpf]h|ch|sh|i+|.")
BENCHES = {"ch", "sh", "ckh", "cth", "cph", "cfh"}
BENCH_GALLOWS = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
PREV = {"y", "n", "r", "l", "o", "d", "s"}
VOWELS = set("aeiou")
CHECKPOINT_SECONDS = 300
LOCK_MINUTES = 15
TAKEN_ELSEWHERE = 3
STOPPED = 4
NOT_YET = 5
STOP_REQUESTED = False
PUSH_EVERY = 60
STATUS_EVERY = 20
NATIVE_CHUNK = 2000
PUSHED_AT: dict[str, float] = {}
STATUS_AT: dict[str, float] = {}
STATUS_SECONDS = 30


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    if args.variant == "page":
        lines = page_lines(args.hand, args.sample, rng)
    else:
        lines = lines_of(args.hand)
        rng.shuffle(lines)
        lines = lines[:args.sample]
    items, n_states = prepare(lines, args.variant, args.bench)
    groups = state_groups(lines, args.variant, args.bench, args.null)
    big = {x for row in items for _, xs in row for x in xs if is_big(x)}
    n_signs = sum(len(xs) for row in items for _, xs in row)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(len(r) for r in items)} kusů, {n_signs} znaků; {n_states} stavů; varianta {args.variant}, lavice {args.bench}; jazyk {args.lang}; žíhání {args.restarts} x {args.moves}, nula {args.draws}x náhodné stavy")
    sys.stdout.flush()
    lang = Language(args.lang, "medieval", held_out_from=args.control_text)
    if args.control_text:
        print(f"   kontrolní text z jiného žánru: period/{args.control_text}.txt ({len(lang.held_out)} slov), model bez něj")
    drop_cost = unigram_entropy(lang)
    job = Job(args, lang, drop_cost)

    if args.part != "rukopis":
        print(f"\n== kontrola: jazyk pod klíčem závislým na stavu, čtyři dvojice písmen jako jeden znak (vyhozený znak stojí {drop_cost:.2f} bitu)")
        enc, n_st, big_c, control_bits, planted = control_items(lang, args.variant, random.Random(5), args.cap, args.control_deviation)
        bs, ks, gain = job.report("kontrola", enc, n_st, big_c, control_bits, draws=args.control_draws, groups=control_groups(enc, n_st, args.null))
        right = planted_share(planted, ks, enc)
        ok = bs <= control_bits + 0.25 and gain >= 0.1
        print(f"   zasazených políček správně {right:.0%}")
        print("   kontrola " + ("prošla: zasazený klíč se vrací" if ok else "NEPROŠLA: zasazený klíč se nevrací, čísla rukopisu níž nejsou důvěryhodná"))
        sys.stdout.flush()

    if args.part != "kontrola":
        print("\n== rukopis")
        job.report("rukopis", items, n_states, big, None, lines, draws=args.draws, groups=groups)
    job.finish()


def unigram_entropy(lang: Language) -> float:
    total = sum(lang.uni.values())
    return -sum(n / total * math.log2(n / total) for n in lang.uni.values())


def planted_share(planted: list[dict], keys: list[dict], enc: list) -> float:
    """How many sign occurrences of the control get back the letters they were planted with."""
    right = total = 0
    for row in enc:
        for s, signs in row:
            for x in signs:
                total += 1
                right += keys[s].get(x) == planted[s][x]
    return right / total if total else 0.0


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--variant", choices=("states64", "states144", "position", "page"), default="states64")
    p.add_argument("--cap", type=int, default=2, help="how many signs of a state may share one letter (homophones)")
    p.add_argument("--tie-cost", type=float, default=0.5, help="price, in letters, of a cell differing from the common string of its sign; 0 lets every state have a key of its own")
    p.add_argument("--control-deviation", type=float, default=0.4, help="share of the cells swapped per state in the planted control key; 1 = a random key in every state")
    p.add_argument("--freq-cost", type=float, default=0.0, help="price in bits per letter for letter frequencies away from the language's; used with --cap above 2")
    p.add_argument("--lang", default="ofr")
    p.add_argument("--control-text", default=None, help="stem of a file in data/period to draw the control's plain text from (another genre); the model is trained without it")
    p.add_argument("--bench", choices=("sign", "ee"), default="sign")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=250)
    p.add_argument("--moves", type=int, default=1000000)
    p.add_argument("--restarts", type=int, default=1)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--phase", default=None, help="run one phase only, e.g. rukopis:null1 (a piece of a run cut up for the queue; --part follows)")
    p.add_argument("--seed", type=int, default=None, help="the chain's seed: pieces with different seeds are independent annealings, the best counts")
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all", help="run only the control or only the manuscript (own checkpoint)")
    p.add_argument("--null", choices=("random", "class", "classbin", "classpart"), default="random", help="how the states are shuffled for the null: freely, within the class of the word, within class x half, or (position) within class x part of the word")
    return p.parse_args()


def lines_of(hand: str) -> list[list[str]]:
    return [words for _page, words in lines_with_pages(hand)]


def lines_with_pages(hand: str) -> list[tuple[str, list[str]]]:
    out = []
    for page in read_pages().values():
        if page.name == "f57v" or page.hand not in set(hand):
            continue
        for line in page.lines:
            if line.kind.startswith("P"):
                words = ["".join(w) for w in line.words if "?" not in "".join(w) and GLYPHS.findall("".join(w))]
                if len(words) >= 5:
                    out.append((page.name, words))
    return out


def page_lines(hand: str, n_pages: int, rng: random.Random) -> list[list[str]]:
    """Whole pages, the largest first among a random draw, every line tagged with its page as the first word `@page`."""
    by_page: dict = defaultdict(list)
    for name, words in lines_with_pages(hand):
        by_page[name].append(words)
    names = sorted(by_page)
    rng.shuffle(names)
    chosen = sorted(names[:n_pages * 2], key=lambda n: -len(by_page[n]))[:n_pages]
    return [["@" + name] + words for name in chosen for words in by_page[name]]


def signs_of(word: str, bench: str) -> list[str]:
    tokens = SIGNS.findall(word)
    if bench == "sign":
        return tokens

    out = []
    for g in tokens:
        if g in ("ch", "sh"):
            out += ["e", "e"]
        elif g in BENCH_GALLOWS:
            out += [BENCH_GALLOWS[g], "e", "e"]
        else:
            out.append(g)
    return out


def is_big(sign: str) -> bool:
    return sign in BENCHES or (sign[0] == "a" and len(sign) > 1) or sign.startswith("S+")


def state_of(word: str, place: int, n: int, prev: str | None, variant: str, bench: str) -> tuple:
    last = "none" if prev is None else (prev if prev in PREV else "other")
    bins = 4 if variant == "states144" else 2
    return (klass(word, bench == "ee"), min(bins - 1, place * bins // n), last)


def prepare(lines: list[list[str]], variant: str, bench: str) -> tuple[list, int]:
    """Every word as (state number, signs); with position every part of the word is its own piece."""
    items, states = [], {}
    for words in lines:
        page = None
        if words and words[0].startswith("@"):
            page, words = words[0][1:], words[1:]
        prev, row = None, []
        for i, w in enumerate(words):
            st = page if variant == "page" else state_of(w, i, len(words), prev, variant, bench)
            if variant == "position":
                g = GLYPHS.findall(w)
                for pi, part in enumerate(parts(tuple(g))):
                    if part != "-":
                        key = (st, pi)
                        states.setdefault(key, len(states))
                        row.append((states[key], signs_of(part, bench)))
            else:
                states.setdefault(st, len(states))
                row.append((states[st], signs_of(w, bench)))
            prev = GLYPHS.findall(w)[-1]
        items.append(row)
    return items, len(states)


def state_groups(lines: list[list[str]], variant: str, bench: str, null: str) -> list[int] | None:
    """For the null: the group of every state (its class, or class x half), None for a free shuffle."""
    if null == "random" or variant == "page":
        return None
    items, states = {}, {}
    groups = {}
    for words in lines:
        page = None
        if words and words[0].startswith("@"):
            page, words = words[0][1:], words[1:]
        prev = None
        for i, w in enumerate(words):
            st = state_of(w, i, len(words), prev, variant, bench)
            if variant == "position":
                keys = [(st, pi) for pi, part in enumerate(parts(tuple(GLYPHS.findall(w)))) if part != "-"]
            else:
                keys = [st]
            for key in keys:
                if key not in states:
                    states[key] = len(states)
                    base = key[0] if variant == "position" else key
                    part = key[1] if variant == "position" else 0
                    groups[states[key]] = {"class": (base[0],), "classbin": (base[0], base[1]), "classpart": (base[0], part)}[null]
            prev = GLYPHS.findall(w)[-1]
    names = {g: i for i, g in enumerate(sorted(set(groups.values())))}
    return [names[groups[s]] for s in range(len(states))]


def control_groups(enc: list, n_states: int, null: str) -> list[int] | None:
    """The control's states are numbered in order of appearance; their class is not kept, so the control uses
    a free shuffle (its gain is measured the same way the night's was)."""
    return None


def relabel_random(items: list, rng: random.Random, groups: list[int] | None = None) -> list:
    """The states of the words shuffled: freely, or only among words whose states are in the same group."""
    labels = [s for row in items for s, _ in row]
    if groups is None:
        rng.shuffle(labels)
    else:
        by_group: dict = defaultdict(list)
        for i, s in enumerate(labels):
            by_group[groups[s]].append(i)
        for positions in by_group.values():
            drawn = [labels[i] for i in positions]
            rng.shuffle(drawn)
            for i, s in zip(positions, drawn):
                labels[i] = s
    out, k = [], 0
    for row in items:
        new = []
        for _s, signs in row:
            new.append((labels[k], signs))
            k += 1
        out.append(new)
    return out


def shuffled_copy(group: list, rng: random.Random) -> list:
    out = group[:]
    rng.shuffle(out)
    return out


def control_items(lang: Language, variant: str, rng: random.Random, cap: int = 2, deviation: float = 0.4) -> tuple[list, int, set, float, list[dict]]:
    """A held-out text of the language, four frequent bigrams as single signs, fake words, states by the same rule,
    a random key per state; with cap above 2 the six commonest letters get `cap - 1` signs each (homophones)
    and every occurrence takes one at random. Returns the enciphered items, the number of states, the big signs,
    the plain bits per token, the planted keys sign -> token."""
    plain = lang.control(6000, rng)
    bigrams = Counter(zip(plain, plain[1:]))
    digraphs = [a + b for (a, b), _ in bigrams.most_common(4)]
    tokens, i = [], 0
    while i < len(plain):
        pair = plain[i] + plain[i + 1] if i + 1 < len(plain) else ""
        if pair in digraphs:
            tokens.append(pair)
            i += 2
        else:
            tokens.append(plain[i])
            i += 1
    lines, i = [], 0
    while i < len(tokens) - 10 and len(lines) < 120:
        words = []
        for _ in range(rng.randint(6, 10)):
            n = rng.randint(3, 7)
            if i + n > len(tokens):
                break
            words.append(tokens[i:i + n])
            i += n
        if len(words) >= 5:
            lines.append(words)
    bins = 4 if variant == "states144" else 2
    items, states = [], {}
    for li, words in enumerate(lines):
        prev, row = None, []
        for j, w in enumerate(words):
            st = (li // 10,) if variant == "page" else ("abcde".find(w[0][0]) % 4, min(bins - 1, j * bins // len(words)), prev if prev in VOWELS else ("none" if prev is None else "other"))
            if variant == "position" and len(w) >= 3:
                pieces = [(st, 0, w[:1]), (st, 1, w[1:-1]), (st, 2, w[-1:])]
            else:
                pieces = [(st, 0, w)]
            for key_state, pi, piece in pieces:
                key = (key_state, pi)
                states.setdefault(key, len(states))
                row.append((states[key], piece))
            prev = w[-1][-1]
        items.append(row)
    alphabet = sorted(set(tokens))
    common = [t for t, _ in Counter(tokens).most_common(6) if len(t) == 1] if cap > 2 else []
    slots = [t for t in alphabet for _ in range(cap - 1 if t in common else 1)]
    names = {}
    for k, t in enumerate(slots):
        names.setdefault(t, []).append(f"S+{k}" if len(t) == 2 else f"S{k}")
    singles = [t for t in alphabet if len(t) == 1]
    doubles = [t for t in alphabet if len(t) == 2]
    base = {t: u for group in (singles, doubles) for t, u in zip(group, shuffled_copy(group, rng))}
    keys = []
    for _ in range(len(states)):
        own = dict(base)
        for group in (singles, doubles):
            if deviation >= 1:
                own.update(zip(group, shuffled_copy([own[t] for t in group], rng)))
                continue
            for _k in range(int(deviation * len(group))):
                a, b = rng.choice(group), rng.choice(group)
                own[a], own[b] = own[b], own[a]
        keys.append({t: names[own[t]] for t in alphabet})
    enc = [[(s, [rng.choice(keys[s][t]) for t in w]) for s, w in row] for row in items]
    big = {n for group in names.values() for n in group if n.startswith("S+")}
    planted = [{sign: token for token, group in key.items() for sign in group} for key in keys]
    n_tokens = sum(len(w) for row in lines for w in row)
    n_letters = sum(len(t) for row in lines for w in row for t in w)
    bits_per_token = lang.bits(plain[:n_letters]) * n_letters / n_tokens
    return enc, len(states), big, bits_per_token, planted


class Scorer:
    """The decoded text as one string per sign occurrence, scored by trigrams; a change of some occurrences is
    scored only on the letters it touches: their own letters and the two letters after each of them."""

    def __init__(self, items: list, lang: Language, drop_cost: float, freq_cost: float = 0.0, tie_cost: float = 0.5, drop_weight=None):
        """`drop_weight(sign)` scales the drop price of a sign (a unit of several glyphs dropped pays for each)."""
        self.lang = lang
        self.drop_cost = drop_cost
        self.freq_cost = freq_cost
        self.tie_weight = tie_cost
        self.signs: list[str] = []
        self.states: list[int] = []
        self.row_of: list[int] = []
        for r, row in enumerate(items):
            for s, xs in row:
                for x in xs:
                    self.signs.append(x)
                    self.states.append(s)
                    self.row_of.append(r)
        self.n = len(self.signs)
        self.drop_w = [drop_weight(x) for x in self.signs] if drop_weight else [1] * self.n
        self.where: dict = defaultdict(list)
        for i, (s, x) in enumerate(zip(self.states, self.signs)):
            self.where[(s, x)].append(i)
        self.cache: dict = {}
        self.letters = [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]
        self.weights = [lang.uni[c] for c in self.letters]
        self.cell_unit = math.log2(len(self.letters))
        total = sum(lang.uni[c] for c in self.letters)
        self.expected = {c: lang.uni[c] / total for c in self.letters}
        self.counts: Counter = Counter()
        self.out: list[str] = [""] * self.n
        self.total_bits = 0.0

    def logp(self, a, b, c) -> float:
        key = (a, b, c)
        v = self.cache.get(key)
        if v is None:
            v = -math.log2(self.lang.prob(a, b, c))
            self.cache[key] = v
        return v

    def cell_cost(self, string: str) -> float:
        return self.cell_unit * (1 if not string else len(string) - 1)

    def tie_cost(self, sign: str) -> float:
        """Half a letter for every state whose cell of the sign differs from the commonest string of the sign."""
        counts = self.strings[sign]
        return self.tie_weight * self.cell_unit * (sum(counts.values()) - max(counts.values()))

    def set_keys(self, keys: list[dict]) -> None:
        self.out = [keys[s][x] for s, x in zip(self.states, self.signs)]
        self.cells = sorted({(s, x) for s, x in zip(self.states, self.signs)})
        self.strings: dict = defaultdict(Counter)
        for s, x in self.cells:
            self.strings[x][keys[s][x]] += 1
        self.total_bits = (sum(self.term(i, k) for i in range(self.n) for k in range(len(self.out[i])))
                           + self.drop_cost * sum(w for w, o in zip(self.drop_w, self.out) if not o)
                           + sum(self.cell_cost(keys[s][x]) for s, x in self.cells)
                           + sum(self.tie_cost(x) for x in self.strings))
        self.counts = Counter(c for o in self.out for c in o)
        self.total_bits += self.freq_penalty(self.counts)

    def freq_penalty(self, counts: Counter) -> float:
        """Bits for letter frequencies of the decoded text away from the language's: freq_cost x letters x KL."""
        if not self.freq_cost:
            return 0.0
        total = sum(counts.values())
        if not total:
            return 0.0
        kl = 0.0
        for c, n in counts.items():
            if n <= 0:
                continue
            p = n / total
            kl += p * math.log2(p / self.expected.get(c, 1e-6))
        return self.freq_cost * total * kl

    def score(self) -> float:
        return self.total_bits / self.n

    def before(self, i: int, k: int) -> tuple:
        """The two letters before letter k of occurrence i (None where the text begins)."""
        got: list = []
        piece = self.out[i][:k]
        j = i
        while len(got) < 2:
            for c in reversed(piece):
                got.append(c)
                if len(got) == 2:
                    break
            j -= 1
            if j < 0 or len(got) == 2:
                break
            piece = self.out[j]
        while len(got) < 2:
            got.append(None)
        return got[1], got[0]

    def term(self, i: int, k: int) -> float:
        a, b = self.before(i, k)
        return self.logp(a, b, self.out[i][k])

    def after(self, i: int, count: int = 2) -> list[tuple[int, int]]:
        """The first `count` letter positions after occurrence i."""
        got, j = [], i + 1
        while len(got) < count and j < self.n:
            for k in range(len(self.out[j])):
                got.append((j, k))
                if len(got) == count:
                    break
            j += 1
        return got

    def touched(self, occurrences: list[int]) -> set:
        """
        The letter positions whose term depends on the outputs of `occurrences`: their own letters and the first
        two letters after each. A run of empty outputs is walked once per call, not once per occurrence before it.
        """
        out, n = self.out, self.n
        next_full: dict[int, int] = {}

        def full_from(j: int) -> int:
            walked = []
            while j < n and not out[j]:
                hit = next_full.get(j)
                if hit is not None:
                    j = hit
                    break
                walked.append(j)
                j += 1
            for w in walked:
                next_full[w] = j
            return j

        positions = set()
        for i in occurrences:
            positions.update((i, k) for k in range(len(out[i])))
            j = full_from(i + 1)
            if j >= n:
                continue
            positions.add((j, 0))
            if len(out[j]) > 1:
                positions.add((j, 1))
                continue
            j2 = full_from(j + 1)
            if j2 < n:
                positions.add((j2, 0))
        return positions

    def try_changes(self, changes: list[tuple[str, list[int], str, str]]) -> tuple[float, list[tuple[int, str]], float]:
        """The change of the score when every occurrence of each group (of one sign) gives its new string instead
        of the old; what to undo. The counts of strings per sign are updated and must be rolled back on undo."""
        occurrences = [i for _, group, _, _ in changes for i in group]
        old_positions = self.touched(occurrences)
        old_bits = sum(self.term(i, k) for i, k in old_positions)
        undo = [(i, self.out[i]) for i in occurrences]
        old_drops = sum(self.drop_w[i] for i, s in undo if not s)
        ties_before = sum(self.tie_cost(x) for x, _, _, _ in changes)
        for x, group, old, new in changes:
            for i in group:
                self.out[i] = new
            self.strings[x][new] += 1
            self.forget(x, old)
        ties_after = sum(self.tie_cost(x) for x, _, _, _ in changes)
        new_positions = self.touched(occurrences)
        new_bits = sum(self.term(i, k) for i, k in new_positions)
        new_drops = sum(self.drop_w[i] for _, group, _, new in changes if not new for i in group)
        cells = sum(self.cell_cost(new) - self.cell_cost(old) for _, _, old, new in changes)
        freq = 0.0
        if self.freq_cost:
            before = self.freq_penalty(self.counts)
            for _, group, old, new in changes:
                for c in old:
                    self.counts[c] -= len(group)
                for c in new:
                    self.counts[c] += len(group)
            freq = self.freq_penalty(self.counts) - before
        bits = self.total_bits - old_bits + new_bits + self.drop_cost * (new_drops - old_drops) + cells + ties_after - ties_before + freq
        self.pending = changes
        return (bits - self.total_bits) / self.n, undo, bits

    def undo_all(self, undo: list[tuple[int, str]]) -> None:
        for i, s in undo:
            self.out[i] = s
        for x, _, old, new in self.pending:
            self.strings[x][old] += 1
            self.forget(x, new)
        if self.freq_cost:
            for _, group, old, new in self.pending:
                for c in old:
                    self.counts[c] += len(group)
                for c in new:
                    self.counts[c] -= len(group)

    def forget(self, sign: str, string: str) -> None:
        """One use of a string less; a string no state uses leaves the counter, or it grows with every move."""
        counts = self.strings[sign]
        counts[string] -= 1
        if counts[string] <= 0:
            del counts[string]

    def decoded_rows(self, rows: list[int]) -> list[str]:
        text = defaultdict(list)
        for i, o in enumerate(self.out):
            if self.row_of[i] in rows:
                text[self.row_of[i]].append(o)
        return ["".join(text[r]) for r in rows]

    def stream(self) -> list[str]:
        return [c for o in self.out for c in o]


def install_stop() -> None:
    """SIGTERM asks the job to stop cleanly: the move loop saves its checkpoint at the next move and exits with
    STOPPED, so a machine can be taken out of the pool (the notebook) without losing anything."""
    import signal

    def request(signum, frame):
        global STOP_REQUESTED
        STOP_REQUESTED = True

    signal.signal(signal.SIGTERM, request)


def stop_requested() -> bool:
    return STOP_REQUESTED


def remote_store():
    """The rfox_api client (lamac_api.Api) when this machine has credentials, else None; one per process."""
    global _REMOTE
    if _REMOTE is False:
        from lamac_api import Api
        _REMOTE = Api.from_config_or_none()
    return _REMOTE


_REMOTE = False


def not_yet(why: str) -> None:
    """
    The job cannot start yet (a lower floor's checkpoint is missing): exit NOT_YET, which the runner answers by
    returning the message into the queue later, not into the DLQ.
    """
    print(f"not yet: {why}", file=sys.stderr)
    sys.exit(NOT_YET)


def pull_checkpoint(path: Path) -> None:
    """Before a job starts: the copy in the store replaces the local file when it got further (another machine
    ran the job last), or when there is no local file at all."""
    api = remote_store()
    if api is None:
        return
    try:
        remote = api.fetch_checkpoint(path.stem)
    except (OSError, ValueError) as error:
        print(f"   checkpoint ze store nejde stáhnout: {str(error)[:100]}", flush=True)
        return
    if remote is None:
        return
    remote_state = json.loads(remote)
    local_state = json.loads(path.read_text()) if path.exists() else None
    if local_state is None or checkpoint_progress(remote_state) > checkpoint_progress(local_state):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(remote)
        print(f"   checkpoint vzat ze store ({checkpoint_progress(remote_state)} proti {checkpoint_progress(local_state) if local_state else 'nic'} tady)", flush=True)


def piece_suffix(args: argparse.Namespace) -> str:
    """What a part or a piece of a run adds to the job's name: `_kontrola` for a part, `_rukopis-null1_s2` for a
    piece (one phase, one seed; the part is in the phase). The runner's part_suffix builds the same from the
    command line, so the checkpoint and the status of a job share one name."""
    phase, seed = getattr(args, "phase", None), getattr(args, "seed", None)
    if phase:
        return f"_{phase.replace(':', '-')}" + ("" if seed is None else f"_s{seed}")
    return "" if getattr(args, "part", "all") == "all" else f"_{args.part}"


def is_my_phase(args: argparse.Namespace, name: str) -> bool:
    """Without --phase every phase runs; with it only that one, the others are set up and skipped."""
    phase = getattr(args, "phase", None)
    return phase is None or phase == name


def chain_seed(args: argparse.Namespace, name: str) -> str:
    return name if getattr(args, "seed", None) is None else f"{name}#{args.seed}"


def push_checkpoint(path: Path) -> None:
    """A checkpoint file into the store, so any machine can take the job over."""
    push_checkpoint_bytes(path.stem, path.read_bytes(), force=True)


def push_due(job: str, force: bool = False) -> bool:
    """Whether the store gets this job's checkpoint now: at most once in PUSH_EVERY seconds per job unless
    forced (a phase end, a stop). The sieve pushed after every program, eleven gzipped checkpoints a second
    across the machines (15 Oct 2026), and the API's server fell behind."""
    now = time.time()
    if not force and now - PUSHED_AT.get(job, 0.0) < PUSH_EVERY:
        return False
    PUSHED_AT[job] = now
    return True


def push_checkpoint_bytes(job: str, data: bytes, force: bool = False) -> None:
    api = remote_store()
    if api is None or not push_due(job, force):
        return
    try:
        if would_undo_finished(api, job, data):
            print("   the store checkpoint is finished (another machine finished the job), an unfinished state does not overwrite it, exiting", flush=True)
            sys.exit(TAKEN_ELSEWHERE)
        api.put_checkpoint_bytes(job, data)
    except (OSError, ValueError) as error:
        print(f"   checkpoint do store nejde uložit: {str(error)[:100]}", flush=True)


def would_undo_finished(api, job: str, data: bytes) -> bool:
    """
    Whether pushing this unfinished checkpoint would overwrite a finished one in the store. The process the
    in-flight record names (host and PID) holds the lease and writes without looking. Any other process may be an
    older holder whose job was put back and finished elsewhere while it ran on: yield_to_holder lets it write once
    the finisher has cleared the record. On 17 Oct 2026 t14 lost its heartbeat at 09:52, nine rosetta shards were
    finished elsewhere by 10:26 and the pause at 10:28 stopped t14's copies, whose stop-save overwrote all nine.
    """
    info = api.inflight_record(job)
    if info and info.get("host") == api.host and str(info.get("pid")) == str(os.getpid()):
        return False
    if json.loads(data).get("finished"):
        return False
    return api.checkpoint_finished(job)


def pid_alive(pid: str) -> bool:
    """Running, and not a zombie (a child nobody has reaped answers a signal but does nothing any more)."""
    try:
        os.kill(int(pid), 0)
        state = Path(f"/proc/{int(pid)}/stat").read_text().rsplit(")", 1)[1].split()[0]
    except (OSError, ValueError, IndexError):
        return False
    return state != "Z"


def yield_to_holder(checkpoint: Path, started_at: str) -> None:
    """
    Two machines may hold the same job for a moment (a reaper that put back a job whose machine stood or whose
    heartbeat lapsed). The in-flight record is the lease: the one it does not name gives up at its next save,
    whoever started first. Exit code 3 tells the queue runner "taken by another machine".
    """
    api = remote_store()
    if api is None:
        return
    try:
        other = api.held_by_me(checkpoint.stem, started_at)
    except (OSError, ValueError):
        return
    if other:
        host, pid, started = other
        print(f"   úlohu drží {host} (PID {pid}, od {started}), končím", flush=True)
        sys.exit(TAKEN_ELSEWHERE)


def bundle_file(name: str) -> Path:
    """
    A data file of the code bundle (scripts/*.json, lamac_api.code_files) beside the deployed scripts. Found by this
    module's place, never by the main script's: a try runs its script from a folder in /tmp, a pool job from data/.

    Raises:
        FileNotFoundError: When the file is not there (not in the bundle, or not deployed yet).
    """
    path = Path(__file__).resolve().parent / name
    if not path.is_file():
        raise FileNotFoundError(f"{name} is not beside the deployed scripts in {path.parent}: is it a scripts/*.json of the code bundle, and deployed?")
    return path


def put_status(name: str, text: str, status_dir: Path, force: bool = False) -> None:
    """The status of a job: into the store; into data/lamac_status/<job>.txt only without the store. At most
    once in STATUS_EVERY seconds per job unless forced (the final status)."""
    now = time.time()
    if not force and now - STATUS_AT.get(name, 0.0) < STATUS_EVERY:
        return
    STATUS_AT[name] = now
    api = remote_store()
    if api is not None:
        try:
            api.put_status(name, text)
            return
        except (OSError, ValueError) as error:
            print(f"   stav do store nejde uložit: {str(error)[:100]}", flush=True)
    status_dir.mkdir(parents=True, exist_ok=True)
    (status_dir / f"{name}.txt").write_text(text)


class Job:
    """The phases of one run with a checkpoint: every finished phase keeps its numbers, the running one its move."""

    def __init__(self, args: argparse.Namespace, lang: Language, drop_cost: float):
        self.args = args
        self.lang = lang
        self.drop_cost = drop_cost
        self.drop_weight = None
        self.floor = lang.control_bits(20000, 1)
        self.path = args.checkpoint
        if getattr(args, "phase", None):
            args.part = args.phase.split(":")[0]
        self.name = f"{args.variant}_{args.lang}" + ("" if args.bench == "sign" else "_ee") + ("" if not getattr(args, "control_text", None) else f"_ctext_{args.control_text.split('_')[1]}") + ("" if args.cap == 2 else f"_cap{args.cap}") + ("" if args.tie_cost == 0.5 else f"_tie{args.tie_cost:g}") + ("" if args.null == "random" else f"_null{args.null}") + piece_suffix(args)
        self.started = time.time()
        self.started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
        self.status_at = 0.0
        install_stop()
        control = [f"kontrola:{p}" for p in ("single", "states", *(f"null{k}" for k in range(args.control_draws)))]
        manuscript = [f"rukopis:{p}" for p in ("single", "states", *(f"null{k}" for k in range(args.draws)))]
        self.all_phases = control + manuscript
        self.phases = (control if args.part != "rukopis" else []) + (manuscript if args.part != "kontrola" else [])
        if getattr(args, "phase", None):
            if args.phase not in self.all_phases:
                raise ValueError(f"--phase {args.phase}: not one of {self.all_phases}")
            self.phases = [args.phase]
        self.state: dict = {"done": {}, "phase": None, "phases": self.all_phases, "floor": self.floor, "seed": getattr(args, "seed", None)}
        if self.path:
            pull_checkpoint(self.path)
        if self.path and self.path.exists():
            self.state = json.loads(self.path.read_text())
            self.state.setdefault("phases", self.all_phases)
            self.state.setdefault("floor", self.floor)
            self.state.setdefault("seed", getattr(args, "seed", None))
            if self.state.get("finished"):
                print("   checkpoint říká hotovo, nic se nepočítá")
                sys.exit(0)
            running = self.state.get("phase")
            print(f"   checkpoint: hotové fáze {sorted(self.state['done'])}, rozdělaná {running['name'] + ' od tahu ' + str(running['move']) if running else 'žádná'}")
        self.saved_at = time.time()
        self.save(self.state.get("phase"))

    def status(self, phase: str, move: int, cur: float, best: float, phase_started: float, moves_done: int, floor: float, start_bits: float) -> None:
        """
        The state of the job for `watch`, in data/lamac_status/<job>.txt: the phase, the move, the speed, and the
        bits on a gauge from the floor (the plain text of the language) to the start (a random key); ● the best,
        ○ the current; the goal is the floor plus 0.25. Finished phases with their numbers below. A job run
        inside another one (the brute force anneals a job per program) has no status dir and writes nothing.
        """
        now = time.time()
        if self.args.status_dir is None or now - self.status_at < STATUS_SECONDS:
            return
        self.status_at = now
        speed = moves_done / max(1e-9, now - phase_started)
        left = f"{(self.args.moves - move) / speed / 60:.0f} min" if moves_done else "?"
        k = self.phases.index(phase) + 1 if phase in self.phases else 0
        part, sub = phase.split(":")
        label = {"single": "jeden klíč", "states": "klíče po stavech"}.get(sub, "nula " + sub[4:])
        head = (f"{self.name} @{machine_name()}  {part} {k}/{len(self.phases)} {label}  {move / self.args.moves:.0%}  {speed:,.0f} tahů/s  "
                f"zbývá {left}  běží {(now - self.started) / 60:.0f} min  {time.strftime('%H:%M:%S')}")
        gauge = self.gauge(cur, best, floor, start_bits, manuscript=part == "rukopis")
        done = [(p.split(":")[1], v["bits"]) for p, v in self.state["done"].items() if p.startswith(part + ":")]
        summary = " · ".join(f"{ {'single': 'jeden klíč', 'states': 'stavy'}.get(n, 'nula') } {b:.2f}" for n, b in done) or "–"
        verdict = self.verdict(part, done, floor)
        sample = self.state["done"].get(f"{part}:states", {}).get("sample")
        if sample:
            verdict += f"\nrozluštěno (první řádek): {sample}   (čti: slova jazyka, nebo salát?)"
        put_status(self.name, f"{head}\n{gauge}\nhotové fáze: {summary}{verdict}\n", self.args.status_dir)

    def final_status(self, part: str, floor: float) -> None:
        """The status file after the last phase of a part: all phases done, the verdict."""
        if self.args.status_dir is None:
            return
        done = [(p.split(":")[1], v["bits"]) for p, v in self.state["done"].items() if p.startswith(part + ":")]
        summary = " · ".join(f"{ {'single': 'jeden klíč', 'states': 'stavy'}.get(n, 'nula') } {b:.2f}" for n, b in done) or "–"
        verdict = self.verdict(part, done, floor)
        sample = self.state["done"].get(f"{part}:states", {}).get("sample")
        if sample:
            verdict += f"\nrozluštěno (první řádek): {sample}"
        text = f"{self.name} @{machine_name()}  {part} HOTOVO  {time.strftime('%H:%M:%S')}  (celý výpis: data/pool/lamac_{self.name}_run.txt)\nhotové fáze: {summary}{verdict}\n"
        put_status(self.name, text, self.args.status_dir, force=True)

    @staticmethod
    def gauge(cur: float, best: float, floor: float, start: float, width: int = 28, manuscript: bool = False) -> str:
        best = min(best, cur)
        if best < floor - 0.05:
            return f"bity  teď {cur:.2f}  nejlepší {best:.2f}  POD DNEM {floor:.2f}: podezřelé, skóre se dá ošidit"
        span = max(0.3, start - floor)
        cells = [" "] * width
        for value, mark in ((cur, "○"), (best, "●")):
            i = int(round((value - floor) / span * (width - 1)))
            cells[max(0, min(width - 1, i))] = mark
        goal = f"cíl ≤ {floor + 0.25:.2f}" if manuscript is False else "u rukopisu bity samy nic neříkají, rozhodne zisk nad nulami"
        return f"bity  dno {floor:.2f} ├{''.join(cells).replace(' ', '─')}┤ {start:.2f} náhodný klíč    teď {cur:.2f}  nejlepší {best:.2f}  {goal}"

    def verdict(self, part: str, done: list, floor: float) -> str:
        """What the finished phases say, in words: nothing yet, or the gain and a verdict."""
        bits = dict(done)
        nulls = [b for n, b in done if n.startswith("null")]
        wanted = self.args.control_draws if part == "kontrola" else self.args.draws
        if "states" not in bits or len(nulls) < wanted:
            return "\nco to znamená: zatím nic k posouzení, verdikt až po fázi nul (klíče po stavech proti náhodným stavům)"
        m = sum(nulls) / len(nulls)
        spread = max(nulls) - min(nulls)
        gain = m - bits["states"]
        head = f"\n{'KONTROLA' if part == 'kontrola' else 'VOYNICH'}: klíče po stavech {bits['states']:.2f} · náhodné stavy {m:.2f} (rozpětí {spread:.2f}) · zisk {gain:+.2f}"
        if part == "kontrola":
            ok = bits["states"] <= floor + 0.25 and gain >= 0.1
            why = "lamač umí vrátit zasazený klíč" if ok else ("bity nedošly k čistému textu" if bits["states"] > floor + 0.25 else "zisk pod 0,10, stavy nepomohly")
            return head + f"\nverdikt: {'✔ PROŠLA' if ok else '✖ NEPROŠLA'} — {why}" + ("" if ok else "; čísla rukopisu se tím pádem nedají číst")
        if gain >= 0.1 and gain > 2 * spread:
            if self.args.null == "random" or (self.args.variant == "position" and self.args.null != "classpart"):
                return head + "\nverdikt: ? NAD NULOU — ale ta nula je slabá (stavy jsou dané obsahem a částí slova); rozhodne nula držící třídu, u místa ve slově třídu i část (--null classpart)"
            return head + f"\nverdikt: ✔ ANO — klíč závislý na stavu vysvětlí text líp než nula držící {'třídu' if self.args.null == 'class' else 'třídu i půlku'}; číst klíče a rozluštěné řádky ve výpisu"
        if gain < 0.05 or gain <= spread:
            return head + "\nverdikt: ✖ NE — zisk je v rozpětí nul nebo pod 0,05; stavy neříkají, jak číst znaky"
        return head + "\nverdikt: ? NEROZHODNUTO — zisk nad nulami, ale menší než vrací zasazený klíč (0,10); víc nul nebo delší běh"

    def save(self, running: dict | None = None) -> None:
        """The checkpoint into the store; onto the local disk only when a phase ends (running is None), on a
        clean stop, or when there is no store at all (RemoteFox 14 Oct: spare the disks, the API is atomic)."""
        if not self.path:
            return
        force = running is None or STOP_REQUESTED or remote_store() is None
        if not push_due(self.path.stem, force):
            return
        yield_to_holder(self.path, self.started_at)
        self.state["phase"] = running
        data = json.dumps(self.state).encode()
        if force:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(".tmp")
            tmp.write_bytes(data)
            tmp.replace(self.path)
        self.saved_at = time.time()
        push_checkpoint_bytes(self.path.stem, data, force=True)

    def finish(self) -> None:
        self.state["finished"] = True
        self.save(None)

    def anneal(self, name: str, items: list, n_states: int, big: set, floor: float, start_keys: list[dict] | None = None) -> tuple[float, list[dict], Scorer]:
        """One annealing, resumed from the checkpoint when it is the running phase; its numbers kept when done.
        `start_keys` warm-starts the keys (cells for signs they lack are drawn as usual)."""
        sc = Scorer(items, self.lang, self.drop_cost, self.args.freq_cost, self.args.tie_cost, self.drop_weight)
        signs_in = defaultdict(set)
        for s, x in zip(sc.states, sc.signs):
            signs_in[s].add(x)
        all_signs = sorted(set(sc.signs))
        rng = random.Random(chain_seed(self.args, name))
        running = self.state.get("phase")
        if name in self.state["done"]:
            keys = [dict(k) for k in self.state["done"][name]["keys"]]
            sc.set_keys(keys)
            return self.state["done"][name]["bits"], keys, sc
        if running and running["name"] == name:
            keys = [dict(k) for k in running["keys"]]
            start = running["move"]
            rng.setstate(json_to_rng(running["rng"]))
            best_bits, best_keys = running["best_bits"], [dict(k) for k in running["best_keys"]]
            start_bits = running.get("start_bits", best_bits)
            print(f"   {name}: pokračuju od tahu {start}")
            sc.set_keys(keys)
        else:
            keys = [starting_key(all_signs, sc.letters, rng, self.args.cap) for _ in range(n_states)]
            if start_keys:
                for k, (key, warm) in enumerate(zip(keys, start_keys)):
                    for x in key:
                        if x in warm:
                            key[x] = warm[x]
                    keys[k] = within_cap(key, set(warm), self.args.cap)
            start, best_bits, best_keys = 0, math.inf, None
            sc.set_keys(keys)
            start_bits = sc.score()
        cur = sc.score()
        if not is_my_phase(self.args, name):
            print(f"   {name}: jiný kus, přeskočeno", flush=True)
            return math.nan, keys, sc
        moves = self.args.moves
        phase_started = time.time()
        annealer = self.native_single(sc, n_states, keys, big, rng, running if running and running["name"] == name else None)
        if annealer is not None:
            self.anneal_single_native(annealer, name, start, moves, rng, start_bits, floor, phase_started)
            keys, cur, best_bits = [annealer.key()], annealer.cur, annealer.best_bits
            best_keys = None if annealer.best() is None else [annealer.best()[1]]
        else:
            for m in range(start, moves):
                if m % 20 == 0:
                    self.status(name, m, cur, best_bits, phase_started, m - start, floor, start_bits)
                if STOP_REQUESTED:
                    self.save({"name": name, "move": m, "keys": keys, "rng": rng_to_json(rng), "best_bits": best_bits, "best_keys": best_keys or keys, "start_bits": start_bits})
                    print(f"   zastaveno na požádání v tahu {m}, checkpoint uložen", flush=True)
                    sys.exit(STOPPED)
                if self.path and time.time() - self.saved_at > CHECKPOINT_SECONDS:
                    self.save({"name": name, "move": m, "keys": keys, "rng": rng_to_json(rng), "best_bits": best_bits, "best_keys": best_keys or keys, "start_bits": start_bits})
                t = 0.08 * (1 - m / moves) + 0.001
                s = rng.randrange(n_states)
                if not signs_in[s]:
                    continue
                x = rng.choice(tuple(signs_in[s]))
                if rng.random() < 0.4 and len(signs_in[s]) > 1:
                    x2 = rng.choice(tuple(signs_in[s]))
                    a, b = keys[s][x], keys[s][x2]
                    if x2 == x or a == b or len(a) > (3 if x2 in big else 1) or len(b) > (3 if x in big else 1):
                        continue
                    changes = [(x, b), (x2, a)]
                else:
                    new = self.proposal(keys[s][x], x in big, sc, rng, keys[s], all_signs)
                    if new is None or not allowed(new, x, keys[s], signs_in[s], self.args.cap):
                        continue
                    changes = [(x, new)]
                d, undo, bits = sc.try_changes([(y, sc.where[(s, y)], keys[s][y], new) for y, new in changes])
                touched = sum(len(sc.where[(s, y)]) for y, _ in changes)
                if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * max(1, touched))):
                    for y, new in changes:
                        keys[s][y] = new
                    sc.total_bits = bits
                    cur = sc.score()
                    if cur < best_bits - 0.001:
                        best_bits, best_keys = cur, [dict(k) for k in keys]
                else:
                    sc.undo_all(undo)
        if best_keys is None or cur <= best_bits:
            best_bits, best_keys = cur, [dict(k) for k in keys]
        sc.set_keys(best_keys)
        if annealer is not None and abs(sc.score() - best_bits) > 1e-6:
            raise RuntimeError(f"{name}: the native annealer's best {best_bits!r} is {sc.score()!r} recomputed in Python")
        self.state["done"][name] = {"bits": best_bits, "keys": best_keys, "sample": sc.decoded_rows([0])[0][:70], "seconds": time.time() - phase_started}
        self.save(None)
        return best_bits, best_keys, sc

    def native_single(self, sc: Scorer, n_states: int, keys: list[dict], big: set, rng: random.Random, running: dict | None) -> lamac_native.Annealer | None:
        """
        The moves of a one-state phase in native code, or None for the Python loop: no native library, several
        states (their tie price is not in the native scorer), a frequency price or weighted drops.
        """
        lamac_native.announce()
        if lamac_native.LIB is None or n_states != 1 or self.args.freq_cost or self.drop_weight is not None:
            return None

        seeds = running["native_rng"] if running and "native_rng" in running else [rng.getrandbits(64) for _ in range(4)]
        annealer = lamac_native.Annealer(lamac_native.single_spec(sc, keys[0], big, self.args.cap, seeds))
        if running and math.isfinite(running["best_bits"]):
            annealer.set_best(running["best_bits"], [0], running["best_keys"][0])
        return annealer

    def anneal_single_native(self, annealer: lamac_native.Annealer, name: str, start: int, moves: int, rng: random.Random, start_bits: float, floor: float, phase_started: float) -> None:
        """The moves NATIVE_CHUNK at a time; between chunks the status, the stop and the checkpoint of the Python loop."""
        for m in range(start, moves, NATIVE_CHUNK):
            self.status(name, m, annealer.cur, annealer.best_bits, phase_started, m - start, floor, start_bits)
            if STOP_REQUESTED or (self.path and time.time() - self.saved_at > CHECKPOINT_SECONDS):
                keys = [annealer.key()]
                best = annealer.best()
                self.save({"name": name, "move": m, "keys": keys, "rng": rng_to_json(rng), "native_rng": annealer.rng_state(), "best_bits": annealer.best_bits,
                           "best_keys": keys if best is None else [best[1]], "start_bits": start_bits})
                if STOP_REQUESTED:
                    print(f"   zastaveno na požádání v tahu {m}, checkpoint uložen", flush=True)
                    sys.exit(STOPPED)
            annealer.run(m, min(moves, m + NATIVE_CHUNK), moves)

    @staticmethod
    def proposal(current: str, big: bool, sc: Scorer, rng: random.Random, key: dict, all_signs: list[str]) -> str | None:
        """A new string for one cell: one letter changed, a letter added or taken away, dropped or brought back."""
        max_len = 3 if big else 1
        r = rng.random()
        if r < 0.5 and current:
            k = rng.randrange(len(current))
            new = current[:k] + rng.choices(sc.letters, sc.weights)[0] + current[k + 1:]
        elif r < 0.75:
            if current and (len(current) == max_len or rng.random() < 0.5):
                new = current[:-1]
            else:
                new = current + rng.choices(sc.letters, sc.weights)[0]
        else:
            new = "" if current else rng.choices(sc.letters, sc.weights)[0]
        if new == current or len(new) > max_len:
            return None
        return new

    def report(self, label: str, items: list, n_states: int, big: set, plain_bits: float | None, lines: list | None = None, draws: int = 1, groups: list[int] | None = None) -> tuple[float, list[dict], float]:
        floor = plain_bits if plain_bits is not None else self.floor
        single = [[(0, xs) for _, xs in row] for row in items]
        b1, _k1, _ = self.anneal(f"{label}:single", single, 1, big, floor)
        bs, ks, sc = self.anneal(f"{label}:states", items, n_states, big, floor)
        decoded = sc.decoded_rows([0, 1, 2])
        pieces, share = self.lang.segment(sc.stream(), min_len=5)
        words = " ".join(p for p in pieces if len(p) >= 5 and p in self.lang.lexicon)[:120]
        nulls, null_keys = [], None
        for k in range(draws):
            nb, nk, _ = self.anneal(f"{label}:null{k}", relabel_random(items, random.Random(1000 + k), groups), n_states, big, floor)
            nulls.append(nb)
            null_keys = null_keys or nk
        m = sum(nulls) / len(nulls)
        spread = (max(nulls) - min(nulls)) if len(nulls) > 1 else 0.0
        extra = f", čistý text {plain_bits:.2f} na znak" if plain_bits is not None else ""
        print(f"   {self.args.lang:<10} jeden klíč {b1:.3f} | klíče po stavech {bs:.3f} | náhodné stavy {m:.3f} (rozpětí {spread:.3f}) | zisk stavů nad náhodnými {m - bs:+.3f} | slovník {share:.2f}{extra} | ioc {ioc(sc.stream()):.4f} | {words}")
        self.final_status(label, floor)
        print_keys("klíče po stavech", ks, sc, n_states)
        if null_keys:
            print_keys("klíč jedné nuly (jen volnost)", null_keys, sc, n_states, limit=3)
        if lines:
            for words_in, text in zip(lines[:3], decoded):
                print(f"      {' '.join(words_in)}")
                print(f"      → {text}")
        sys.stdout.flush()
        return bs, ks, m - bs


def starting_key(signs: list[str], letters: list[str], rng: random.Random, cap: int = 2) -> dict:
    """
    A random key that keeps the cap over all its cells: one letter per sign, every letter at most `cap` times; past
    cap x letters signs the rest empty (20 Oct 2026: the pool used to repeat the letters as often as the signs
    needed, so the anneal started with a letter on four or more signs and kept them, swaps never undoing it).
    """
    pool = letters * cap
    rng.shuffle(pool)
    pool += [""] * max(0, len(signs) - len(pool))
    return dict(zip(signs, pool))


def within_cap(key: dict, kept: set, cap: int) -> dict:
    """The key with the cap restored: the cells of `kept` stay, any other cell whose letter is over the cap goes empty."""
    count = Counter(v for x, v in key.items() if x in kept and len(v) == 1)
    out = {}
    for x, v in key.items():
        if x not in kept and len(v) == 1:
            if count[v] >= cap:
                v = ""
            count[v] += 1
        out[x] = v
    return out


def allowed(new: str, sign: str, key: dict, signs: set, cap: int = 2) -> bool:
    """
    The constraints of one key: distinct strings, a letter whole for at most `cap` cells, at most a quarter dropped.
    The cap counts every cell of the key, occurring or not, so a cell that comes back with a turn cannot break it
    (20 Oct 2026: counted over the occurring signs, the brute force's plant ended with s on nine item signs and
    beat its own key). The quarter counts `signs`, the signs that occur in the text being scored (`occurring`),
    never key entries without an occurrence: those would raise the quarter above what the text has and let the
    annealer drop every sign it reads.
    """
    if not new:
        return sum(1 for y in signs if not key[y] and y != sign) + 1 <= max(1, len(signs) // 4)
    same = sum(1 for y, v in key.items() if y != sign and v == new)
    return same == 0 if len(new) > 1 else same < cap


def occurring(by_sign: dict) -> set:
    """The signs of a sign -> positions index that have at least one position in the text."""
    return {x for x, at in by_sign.items() if at}


def print_keys(title: str, keys: list[dict], sc: Scorer, n_states: int, limit: int = 1000) -> None:
    sizes = Counter(sc.states)
    print(f"   {title}:")
    for s, n in sizes.most_common(limit):
        cells = " ".join(f"{x}→{keys[s][x] or '∅'}" for x in sorted(keys[s]) if (s, x) in sc.where)
        print(f"      stav {s:>3} ({n:>5} znaků): {cells}")


def rng_to_json(rng: random.Random) -> list:
    version, state, gauss = rng.getstate()
    return [version, list(state), gauss]


def json_to_rng(saved: list) -> tuple:
    version, state, gauss = saved
    return version, tuple(state), gauss


if __name__ == "__main__":
    main()
