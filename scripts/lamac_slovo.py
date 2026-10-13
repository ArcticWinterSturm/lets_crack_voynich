"""
The word as a letter (RemoteFox, 13 Oct 2026 evening: the wheel turns a letter into a word of the Voynich text;
the words of the wheel are too few for the book, so the question is asked without the wheel): is every word of the
text one letter of a language, with thousands of words standing for the same letter?

Units     every word occurrence; the key is one table word type -> 0 or 1 letter, no limit on how many types share
          a letter (homophones), a price for letter frequencies away from the language's (--freq-cost) and the
          prices of lamac.py (a type giving nothing costs a letter without context and one cell).
Text      all paragraph lines of hands 2 and 3 with five words or more (about 2 400 lines, 21 000 words, 7 000
          types); --sample limits the lines.
Score     trigram bits per word of the letter sequence, lines whole (lamac.Scorer).
Null      the words shuffled across the whole text (DRAWS draws): the same types and counts, no order; what the
          breaker finds there is what a free table can do with the frequencies alone. Gain = null - text.
Control   a held-out text of the language: every letter gets a vocabulary of fake words, as many as its share of
          7 000 types, with Zipf weights; the text is written word by word; the breaker must bring it back within
          0.25 bits of the plain text and give back at least 30 % of the letters (by occurrences).
Output    the letter of the 200 commonest types, three decoded lines, the lexicon share.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_slovo.py --lang latin --checkpoint checkpoints/slovo_latin.json > lamac_slovo_latin_run.txt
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
from language_model import Language  # noqa: E402

TYPES = 7000


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    lines = lamac.lines_of(args.hand)
    rng.shuffle(lines)
    lines = lines[:args.sample]
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    job = lamac.Job(args, lang, drop_cost)
    types = Counter(w for line in lines for w in line)
    print(f"ruka {args.hand}: {len(lines)} řádků, {sum(types.values())} slov, {len(types)} typů (jednou {sum(1 for c in types.values() if c == 1)}); jazyk {args.lang}; žíhání {args.moves} tahů, nula {args.draws}x zpřeházená slova, cena za četnosti {args.freq_cost}")
    sys.stdout.flush()

    if args.part != "rukopis":
        print("\n== kontrola: jazyk zapsaný slovem za písmeno, tisíce slov na písmeno")
        enc, plain_bits, planted = control_lines(lang, random.Random(5), len(lines))
        bits, keys, gain = report(job, "kontrola", enc, plain_bits)
        right = sum(1 for line in enc for w in line if keys[0].get(w) == planted[w]) / sum(len(l) for l in enc)
        ok = bits <= plain_bits + 0.25 and right >= 0.3
        print(f"   písmen správně {right:.0%}")
        print("   kontrola " + ("prošla: slova se vrátila k písmenům" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
        sys.stdout.flush()
    if args.part != "kontrola":
        print("\n== rukopis")
        report(job, "rukopis", lines, None, types)
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="latin")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=100000)
    p.add_argument("--moves", type=int, default=2000000)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--freq-cost", type=float, default=0.3)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.cap, args.tie_cost, args.control_deviation, args.null = "slovo", "sign", 1, 100000, 0.0, 1.0, "random"
    return args


def report(job: lamac.Job, label: str, lines: list[list[str]], plain_bits: float | None, types: Counter | None = None) -> tuple[float, list[dict], float]:
    floor = plain_bits if plain_bits is not None else job.floor
    items = [[(0, [w]) for w in line] for line in lines]
    bits, keys, sc = job.anneal(f"{label}:states", items, 1, set(), floor)
    draws = job.args.control_draws if label == "kontrola" else job.args.draws
    nulls = []
    for k in range(draws):
        shuffled = shuffle_words(lines, random.Random(1000 + k))
        nulls.append(job.anneal(f"{label}:null{k}", [[(0, [w]) for w in line] for line in shuffled], 1, set(), floor)[0])
    m = sum(nulls) / len(nulls)
    spread = (max(nulls) - min(nulls)) if len(nulls) > 1 else 0.0
    pieces, share = job.lang.segment(sc.stream(), min_len=5)
    words = " ".join(p for p in pieces if len(p) >= 5 and p in job.lang.lexicon)[:120]
    extra = f", čistý text {plain_bits:.2f}" if plain_bits is not None else ""
    print(f"   {job.args.lang:<10} slovo za písmeno {bits:.3f} | zpřeházená slova {m:.3f} (rozpětí {spread:.3f}) | zisk pořadí slov {m - bits:+.3f} | slovník {share:.2f}{extra} | {words}")
    if types:
        common = [w for w, _ in types.most_common(200)]
        print("   písmena nejčastějších slov: " + " ".join(f"{w}→{keys[0].get(w) or '∅'}" for w in common))
        for words_in, text in zip(lines[:3], sc.decoded_rows([0, 1, 2])):
            print(f"      {' '.join(words_in)}")
            print(f"      → {text}")
    job.final_status(label, floor)
    sys.stdout.flush()
    return bits, keys, m - bits


def shuffle_words(lines: list[list[str]], rng: random.Random) -> list[list[str]]:
    flat = [w for line in lines for w in line]
    rng.shuffle(flat)
    out, i = [], 0
    for line in lines:
        out.append(flat[i:i + len(line)])
        i += len(line)
    return out


def control_lines(lang: Language, rng: random.Random, n_lines: int) -> tuple[list[list[str]], float, dict[str, str]]:
    """A held-out text written word by word: every letter owns fake word types in proportion to its frequency,
    drawn with Zipf weights."""
    plain = lang.control(min(20000, n_lines * 9), rng)
    counts = Counter(plain)
    total = sum(counts.values())
    vocab: dict[str, list[str]] = {}
    planted: dict[str, str] = {}
    k = 0
    for c, n in counts.items():
        size = max(1, round(TYPES * n / total))
        vocab[c] = [f"w{k + j}" for j in range(size)]
        for w in vocab[c]:
            planted[w] = c
        k += size
    lines, i = [], 0
    while i < len(plain):
        n = rng.randint(6, 12)
        chunk = plain[i:i + n]
        i += n
        words = []
        for c in chunk:
            words.append(vocab[c][min(len(vocab[c]) - 1, int(rng.paretovariate(1.0)) - 1)])
        lines.append(words)
    return lines, lang.bits(plain), planted


if __name__ == "__main__":
    main()
