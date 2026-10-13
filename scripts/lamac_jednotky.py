"""
Units chosen by the breaker (RemoteFox, 13 Oct 2026 night: "můžeme prostě kombinovat víc glyphů"): is the text a
language once the right GROUPS of glyphs are read as letters? Every breaker so far took the glyph (with ch, sh, ii,
ai*n as one sign) as the unit; this one lets the units be found.

Units     a set of candidate groups: the commonest glyph bigrams and trigrams inside words (--bigrams, --trigrams).
          Each candidate is on or off; the text is cut greedily, longest active unit first, the rest glyph by glyph.
Key       one table unit -> 0 or 1 letter (lamac.py key, prices and constraints; a unit is one letter).
Search    outer steps toggle one candidate (or swap one in for one out), re-cut the text and anneal the key from
          the previous key (warm start, --inner moves); accepted by simulated annealing on the TOTAL bits of the
          text per glyph: the key's cell prices and drop prices (lamac.Scorer), where a dropped unit of L glyphs
          pays L drop prices (else merging two glyphs and dropping them would delete two letters for the price of
          one). Merging frequent pairs shortens the output and so saves bits even in plain language; that is why
          the null below merges too, and why the control is judged by the planted groups it turns on.
Compared  glyph key (no units) and units + key, both on the text; the null: the same two on the text with the
          glyphs shuffled inside every line (word lengths kept; DRAWS draws). Gain = (glyph - units) on the text
          minus (glyph - units) on the null: how much the groups explain beyond what grouping random text buys.
Control   a held-out text of the language written as a verbose cipher: every letter a fixed prefix-free group of
          1 to 3 glyphs of the book (60 % one glyph, 30 % two, 10 % three), words of 3 to 7 letters. Passes when
          the breaker turns on at least 60 % of the planted groups of two and three glyphs and gains 0.1.
Output    the active units with their letters, bits, three decoded lines.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_jednotky.py --lang ofr --checkpoint checkpoints/jednotky_ofr.json > lamac_jednotky_ofr_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
from lines import GLYPHS  # noqa: E402
from language_model import Language  # noqa: E402


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    lines = lamac.lines_of(args.hand)
    rng.shuffle(lines)
    lines = lines[:args.sample]
    glyph_lines = [[tuple(GLYPHS.findall(w)) for w in words] for words in lines]
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    job = UnitJob(args, lang, drop_cost)
    job.name = f"jednotky_{args.lang}" + ("" if args.part == "all" else f"_{args.part}")
    candidates = candidate_units(glyph_lines, args.bigrams, args.trigrams)
    n_glyphs = sum(len(w) for row in glyph_lines for w in row)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(len(r) for r in glyph_lines)} slov, {n_glyphs} glyfů; kandidáti {len(candidates)} ({args.bigrams} dvojic, {args.trigrams} trojic); jazyk {args.lang}; {args.steps} kroků po {args.inner} tazích, nula {args.draws}x glyfy zpřeházené v řádku")
    print(f"   kandidáti: {' '.join(''.join(c) for c in candidates)}")
    sys.stdout.flush()

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zapsaný rozvláčnou záměnou (písmeno = pevná skupina 1 až 3 glyfů)")
        enc, plain_bits, planted = control_lines(lang, glyph_lines, random.Random(5))
        enc_candidates = candidate_units(enc, args.bigrams, args.trigrams)
        multi = {g for g in planted if len(g) >= 2}
        print(f"   zasazených skupin o dvou a třech glyfech {len(multi)}, z nich mezi kandidáty {sum(1 for g in multi if g in enc_candidates)}")
        gain, active, key = job.report("kontrola", enc, enc_candidates, plain_bits)
        found = sum(1 for g in multi if g in active)
        letters_right = sum(1 for g, c in planted.items() if key.get("".join(g)) == c) / len(planted)
        print(f"   zasazené skupiny zapnuté: {found} z {len(multi)}; písmen správně {letters_right:.0%}")
        ok = found >= 0.6 * len(multi) and gain >= 0.1
        print("   kontrola " + ("prošla" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
        sys.stdout.flush()
    if args.part != "kontrola":
        print("\n== rukopis")
        job.report("rukopis", glyph_lines, candidates, None, lines)
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=250)
    p.add_argument("--steps", type=int, default=120, help="outer steps toggling units")
    p.add_argument("--inner", type=int, default=8000, help="key moves per outer step")
    p.add_argument("--moves", type=int, default=150000, help="key moves of the first (glyph key) and the last annealing")
    p.add_argument("--bigrams", type=int, default=40)
    p.add_argument("--trigrams", type=int, default=20)
    p.add_argument("--unit-cost", type=float, default=0.0, help="extra bits per active unit beyond the key's cell price")
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--cap", type=int, default=2)
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.tie_cost, args.control_deviation, args.null, args.freq_cost = "jednotky", "sign", 1, 0.0, 0.4, "random", 0.0
    return args


def candidate_units(glyph_lines: list, n_bigrams: int, n_trigrams: int) -> list[tuple[str, ...]]:
    """The commonest glyph bigrams and trigrams inside words, longest first."""
    pairs: Counter = Counter()
    triples: Counter = Counter()
    for row in glyph_lines:
        for w in row:
            pairs.update(zip(w, w[1:]))
            triples.update(zip(w, w[1:], w[2:]))
    chosen = [g for g, _ in triples.most_common(n_trigrams)] + [g for g, _ in pairs.most_common(n_bigrams)]
    return sorted(chosen, key=lambda g: -len(g))


def cut(word: tuple[str, ...], active: list[tuple[str, ...]]) -> list[str]:
    """The word cut greedily into active units (longest first) and single glyphs; a unit is its glyphs joined."""
    out, i = [], 0
    while i < len(word):
        for unit in active:
            if word[i:i + len(unit)] == unit:
                out.append("".join(unit))
                i += len(unit)
                break
        else:
            out.append(word[i])
            i += 1
    return out


def items_of(glyph_lines: list, active: list[tuple[str, ...]]) -> list:
    return [[(0, cut(w, active)) for w in row] for row in glyph_lines]


def shuffle_in_lines(glyph_lines: list, rng: random.Random) -> list:
    """The glyphs of every line shuffled among its words, word lengths kept."""
    out = []
    for row in glyph_lines:
        flat = [g for w in row for g in w]
        rng.shuffle(flat)
        words, i = [], 0
        for w in row:
            words.append(tuple(flat[i:i + len(w)]))
            i += len(w)
        out.append(words)
    return out


class UnitJob(lamac.Job):
    """lamac.Job with the outer search over the set of active units; a dropped unit pays the drop price per glyph."""

    def __init__(self, args: argparse.Namespace, lang: Language, drop_cost: float):
        super().__init__(args, lang, drop_cost)
        self.drop_weight = lambda x: max(1, len(GLYPHS.findall(x)))

    def search(self, label: str, glyph_lines: list, candidates: list[tuple[str, ...]], floor: float) -> tuple[float, float, list[tuple[str, ...]], dict, lamac.Scorer]:
        """Returns bits per glyph with the glyph key alone, bits per glyph with units, the active units, the key, the
        scorer of the units' cutting."""
        n_glyphs = sum(len(w) for row in glyph_lines for w in row)
        rng = random.Random(label)
        big = set()
        plain_items = items_of(glyph_lines, [])
        b0, keys0, sc0 = self.anneal(f"{label}:glyfy", plain_items, 1, big, floor)
        bits0 = b0 * sc0.n / n_glyphs
        saved = self.state.setdefault("units", {}).get(label)
        if saved:
            active = [tuple(u) for u in saved["active"]]
            cur_bits, keys = saved["bits_glyph"], [dict(saved["key"])]
            start = saved["step"]
        else:
            active, keys, cur_bits, start = [], keys0, bits0, 0
        best = (cur_bits, list(active), [dict(k) for k in keys])
        off = [c for c in candidates if c not in active]
        for step in range(start, self.args.steps):
            t = 0.02 * (1 - step / self.args.steps) + 0.001
            r = rng.random()
            if active and (r < 0.3 or not off):
                proposal = [u for u in active if u != rng.choice(active)]
            elif active and r < 0.5 and off:
                proposal = [u for u in active if u != rng.choice(active)] + [rng.choice(off)]
            else:
                proposal = active + [rng.choice(off)]
            proposal = sorted(proposal, key=lambda g: -len(g))
            items = items_of(glyph_lines, proposal)
            self.args.moves, full = self.args.inner, self.args.moves
            b, new_keys, sc = self.anneal(f"{label}:k{step}", items, 1, big, floor, start_keys=keys)
            self.args.moves = full
            bits = b * sc.n / n_glyphs + self.args.unit_cost * len(proposal) / n_glyphs
            d = bits - cur_bits
            if d <= 0 or rng.random() < math.exp(-d / t):
                active, keys, cur_bits = proposal, new_keys, bits
                off = [c for c in candidates if c not in active]
                if cur_bits < best[0]:
                    best = (cur_bits, list(active), [dict(k) for k in keys])
            self.state["units"][label] = {"active": [list(u) for u in active], "bits_glyph": cur_bits, "key": keys[0], "step": step + 1, "best": [list(u) for u in best[1]]}
            self.save(None)
            if step % 10 == 0:
                print(f"   {label} krok {step}: jednotek {len(active)}, bity na glyf {cur_bits:.3f} (glyfy samy {bits0:.3f}); zapnuté {' '.join(''.join(u) for u in active)}")
                sys.stdout.flush()
        active = best[1]
        items = items_of(glyph_lines, active)
        b, keys, sc = self.anneal(f"{label}:konec", items, 1, big, floor, start_keys=best[2])
        return bits0, b * sc.n / n_glyphs, active, keys[0], sc

    def report(self, label: str, glyph_lines: list, candidates: list[tuple[str, ...]], plain_bits: float | None, lines: list | None = None) -> tuple[float, list[tuple[str, ...]], dict]:
        floor = plain_bits if plain_bits is not None else self.floor
        bits0, bits, active, key, sc = self.search(label, glyph_lines, candidates, floor)
        draws = self.args.control_draws if label == "kontrola" else self.args.draws
        null_gaps = []
        for k in range(draws):
            shuffled = shuffle_in_lines(glyph_lines, random.Random(1000 + k))
            n0, n1, _, _, _ = self.search(f"{label}_null{k}", shuffled, candidates, floor)
            null_gaps.append(n0 - n1)
        null_gap = sum(null_gaps) / len(null_gaps)
        spread = (max(null_gaps) - min(null_gaps)) if len(null_gaps) > 1 else 0.0
        gain = (bits0 - bits) - null_gap
        pieces, share = self.lang.segment(sc.stream(), min_len=5)
        words = " ".join(p for p in pieces if len(p) >= 5 and p in self.lang.lexicon)[:120]
        extra = f", čistý text {plain_bits:.2f} na písmeno" if plain_bits is not None else ""
        print(f"   {self.args.lang:<10} bity na glyf: glyfy samy {bits0:.3f} | s jednotkami {bits:.3f} | zpřeházený text získá jednotkami {null_gap:.3f} (rozpětí {spread:.3f}) | zisk jednotek nad zpřeházeným {gain:+.3f} | slovník {share:.2f}{extra} | {words}")
        print(f"   jednotky ({len(active)}): " + " ".join(f"{''.join(u)}→{key.get(''.join(u)) or '∅'}" for u in active))
        print("   glyfy: " + " ".join(f"{z}→{key[z] or '∅'}" for z in sorted(key) if len(GLYPHS.findall(z)) == 1 and z in set(sc.signs)))
        if lines:
            for words_in, text in zip(lines[:3], sc.decoded_rows([0, 1, 2])):
                print(f"      {' '.join(words_in)}")
                print(f"      → {text}")
        self.state["done"][f"{label}:states"] = {"bits": bits, "keys": [key]}
        self.state["done"][f"{label}:single"] = {"bits": bits0, "keys": [key]}
        for k, gap in enumerate(null_gaps):
            self.state["done"][f"{label}:null{k}"] = {"bits": bits + (bits0 - bits) - gap, "keys": [key]}
        self.save(None)
        self.final_status(label, floor)
        sys.stdout.flush()
        return gain, active, key


def control_lines(lang: Language, glyph_lines: list, rng: random.Random) -> tuple[list, float, dict[tuple[str, ...], str]]:
    """A held-out text written as a verbose cipher over the book's glyphs: a prefix-free group of 1 to 3 glyphs per
    letter, with the lines shaped like the manuscript's."""
    plain = lang.control(20000, rng)
    glyphs = sorted({g for row in glyph_lines for w in row for g in w})
    weights = Counter(g for row in glyph_lines for w in row for g in w)
    pool = [g for g in glyphs for _ in range(max(1, weights[g] // 50))]
    letters = [c for c, _ in Counter(plain).most_common()]
    rng.shuffle(letters)
    n_multi = round(0.4 * len(letters))
    heads = [g for g, _ in weights.most_common(6)]
    tails = [g for g in glyphs if g not in heads]
    groups: dict[tuple[str, ...], str] = {}
    for i, c in enumerate(letters):
        for _ in range(1000):
            if i < n_multi:
                n = 2 if rng.random() < 0.75 else 3
                g = (rng.choice(heads),) + tuple(rng.choice(pool) for _ in range(n - 1))
            else:
                g = (rng.choice(tails),)
            if g in groups or any(h[:len(g)] == g or g[:len(h)] == h for h in groups):
                continue
            groups[g] = c
            break
    to_group = {c: g for g, c in groups.items()}
    lines, i = [], 0
    for row in glyph_lines:
        if i >= len(plain):
            break
        words = []
        for _ in row:
            n = rng.randint(3, 7)
            chunk = plain[i:i + n]
            i += n
            if chunk:
                words.append(tuple(g for c in chunk for g in to_group[c]))
        if words:
            lines.append(words)
    n_letters = sum(len(w) for row in lines for w in row)
    return lines, lang.bits(plain[:i]), groups


if __name__ == "__main__":
    main()
