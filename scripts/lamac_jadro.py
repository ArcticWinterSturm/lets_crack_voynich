"""
The core as the letter or the syllable (RemoteFox, 14 Oct 2026, 2 a.m.: "buď slabiky nebo písmena"; the frame of
the word is dressing chosen by the seam rule, the core carries the content): is the sequence of cores of the words
a language, one core = one letter (--unit letter) or one core = one syllable of 1 to 3 letters (--unit syllable)?

Units     every word occurrence -> its core (word_parts); the frame is dropped. Cores with fewer than --min
          occurrences are one symbol "·"; an empty core is the symbol "∅" (a word that is frame only). Both get
          a key cell like any core (a letter, or nothing).
Key       one table core -> 0 or 1 letter (letter) or 0 to 3 letters (syllable); any number of cores may share a
          letter or a syllable (homophones), with lamac.py's prices (a dropped core costs a letter, a longer cell
          costs more, letter frequencies far from the language's cost --freq-cost).
Text      all paragraph lines of hands 2 and 3 (about 2 300 lines, 22 000 words); --sample limits the lines.
Score     trigram bits per word of the letter stream, lines whole (lamac.Scorer).
Null      the cores shuffled across the whole text (DRAWS draws): same cores and counts, no order.
          Gain = null - text.
Control   a held-out text of the language written one letter per word (letter: every letter owns a share of the
          core inventory in proportion to its frequency, Zipf weights) or one crude syllable per word (syllable:
          the commonest syllables own cores, the rest is spelled letter by letter with the letter cores). The
          breaker must gain 0.1 over the null and give back at least 30 % of the units.
Output    the cells of the 150 commonest cores, three decoded lines, the lexicon share.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_jadro.py --unit letter --lang latin --checkpoint checkpoints/jadro_letter_latin.json > lamac_jadro_letter_latin_run.txt
"""

from __future__ import annotations

import re
import sys
import random
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
from lines import GLYPHS  # noqa: E402
from word_parts import parts  # noqa: E402
from language_model import Language  # noqa: E402

RARE = "·"
EMPTY = "∅"


def main() -> None:
    args = parse_args()
    rng = random.Random(11)
    lines = lamac.lines_of(args.hand)
    rng.shuffle(lines)
    lines = lines[:args.sample]
    counts = Counter(core_of(w) for line in lines for w in line)
    frequent = {c for c, n in counts.items() if n >= args.min and c != EMPTY}
    core_lines = [[symbol(w, frequent) for w in line] for line in lines]
    lang = Language(args.lang, "medieval")
    drop_cost = lamac.unigram_entropy(lang)
    job = lamac.Job(args, lang, drop_cost)
    job.name = f"jadro_{args.unit}_{args.lang}" + ("" if args.part == "all" else f"_{args.part}") + lamac.piece_suffix(args)
    n_words = sum(len(l) for l in lines)
    print(f"ruka {args.hand}: {len(lines)} řádků, {n_words} slov; jader {len(counts)} typů, s {args.min}+ výskyty {len(frequent)} (kryjí {sum(counts[c] for c in frequent) / n_words:.0%} slov), prázdné jádro {counts[EMPTY] / n_words:.0%}, vzácná {sum(n for c, n in counts.items() if c not in frequent and c != EMPTY) / n_words:.0%}; jednotka {args.unit}; jazyk {args.lang}; žíhání {args.moves} tahů, nula {args.draws}x zpřeházená jádra, cena za četnosti {args.freq_cost}")
    sys.stdout.flush()

    if args.part != "rukopis":
        print(f"\n== kontrola: jazyk zapsaný {'písmenem' if args.unit == 'letter' else 'slabikou'} na slovo, jádra jako homofony")
        enc, plain_bits, planted = control_lines(lang, random.Random(5), len(lines), sorted(frequent), args.unit)
        bits, keys, gain = report(job, "kontrola", enc, plain_bits, args.unit)
        if "kontrola:states" not in job.state["done"]:
            print("   kus bez fáze kontrola:states, porovnání s klíčem dělá jiný kus")
        else:
            n = sum(len(l) for l in enc)
            right = sum(1 for line in enc for s in line if keys[0].get(s) == planted.get(s)) / n
            ok = gain >= 0.1 and right >= 0.3
            print(f"   jednotek správně {right:.0%}")
            print("   kontrola " + ("prošla: jádra se vrátila k písmenům" if ok else "NEPROŠLA: čísla rukopisu níž nejsou důvěryhodná"))
            job.state["done"]["kontrola:states"]["key_back"] = {"units_right": right, "ok": bool(ok)}
            job.save(None)
        sys.stdout.flush()
    if args.part != "kontrola":
        print("\n== rukopis")
        report(job, "rukopis", core_lines, None, args.unit, counts, lines)
    job.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--unit", choices=("letter", "syllable"), default="letter")
    p.add_argument("--lang", default="latin")
    p.add_argument("--hand", default="23")
    p.add_argument("--sample", type=int, default=100000)
    p.add_argument("--min", type=int, default=5, help="a core with fewer occurrences is the symbol ·")
    p.add_argument("--moves", type=int, default=1500000)
    p.add_argument("--draws", type=int, default=3)
    p.add_argument("--control-draws", type=int, default=1)
    p.add_argument("--freq-cost", type=float, default=0.3)
    p.add_argument("--part", choices=("all", "kontrola", "rukopis"), default="all")
    p.add_argument("--phase", default=None, help="one phase only, e.g. rukopis:null1 (a piece for the queue)")
    p.add_argument("--seed", type=int, default=None, help="the chain's seed of a piece")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    args = p.parse_args()
    args.variant, args.bench, args.restarts, args.cap, args.tie_cost, args.control_deviation, args.null = "jadro", "sign", 1, 100000, 0.0, 1.0, "random"
    return args


def core_of(word: str) -> str:
    _, c, _ = parts(tuple(GLYPHS.findall(word)))
    return EMPTY if c == "-" else c


def symbol(word: str, frequent: set[str]) -> str:
    c = core_of(word)
    return c if c == EMPTY or c in frequent else RARE


def report(job: lamac.Job, label: str, lines: list[list[str]], plain_bits: float | None, unit: str, counts: Counter | None = None, words: list | None = None) -> tuple[float, list[dict], float]:
    floor = plain_bits if plain_bits is not None else job.floor
    items = [[(0, [s]) for s in line] for line in lines]
    big = {s for line in lines for s in line} if unit == "syllable" else set()
    bits, keys, sc = job.anneal(f"{label}:states", items, 1, big, floor)
    draws = job.args.control_draws if label == "kontrola" else job.args.draws
    nulls = []
    for k in range(draws):
        shuffled = shuffle_symbols(lines, random.Random(1000 + k))
        nulls.append(job.anneal(f"{label}:null{k}", [[(0, [s]) for s in line] for line in shuffled], 1, big, floor)[0])
    m = sum(nulls) / len(nulls)
    spread = (max(nulls) - min(nulls)) if len(nulls) > 1 else 0.0
    pieces, share = job.lang.segment(sc.stream(), min_len=5)
    found = " ".join(p for p in pieces if len(p) >= 5 and p in job.lang.lexicon)[:120]
    extra = f", čistý text {plain_bits:.2f}" if plain_bits is not None else ""
    print(f"   {job.args.lang:<10} jádro za {'písmeno' if unit == 'letter' else 'slabiku'} {bits:.3f} | zpřeházená jádra {m:.3f} (rozpětí {spread:.3f}) | zisk pořadí jader {m - bits:+.3f} | slovník {share:.2f}{extra} | {found}")
    if counts:
        common = [c for c, _ in counts.most_common(150) if c in keys[0]]
        print("   klíč nejčastějších jader: " + " ".join(f"{c}→{keys[0].get(c) or '∅'}" for c in common))
        for words_in, text in zip(words[:3], sc.decoded_rows([0, 1, 2])):
            print(f"      {' '.join(words_in)}")
            print(f"      → {text}")
    job.final_status(label, floor)
    sys.stdout.flush()
    return bits, keys, m - bits


def shuffle_symbols(lines: list[list[str]], rng: random.Random) -> list[list[str]]:
    flat = [s for line in lines for s in line]
    rng.shuffle(flat)
    out, i = [], 0
    for line in lines:
        out.append(flat[i:i + len(line)])
        i += len(line)
    return out


def syllabify(word: str) -> list[str]:
    chunks = re.findall(r"[^aeiouy]*[aeiouy]+|[^aeiouy]+$", word)
    out = []
    for i, ch in enumerate(chunks):
        if i and not (set(ch) & set("aeiouy")):
            out[-1] += ch
            continue
        out.append(ch)
    return out or [word]


def control_lines(lang: Language, rng: random.Random, n_lines: int, cores: list[str], unit: str) -> tuple[list[list[str]], float, dict[str, str]]:
    """A held-out text written one unit per word with the real core inventory as homophones: in letter mode every
    letter owns cores in proportion to its frequency (Zipf weights inside); in syllable mode the commonest crude
    syllables own one core each (up to half of the inventory) and the rest is spelled by the letter cores."""
    plain_words = [w for w in lang.held_out]
    rng.shuffle(cores)
    units: list[str] = []
    if unit == "letter":
        for w in plain_words:
            units.extend(w)
    else:
        for w in plain_words:
            units.extend(syllabify(w))
    freq = Counter(units)
    planted: dict[str, str] = {}
    vocab: dict[str, list[str]] = {}
    pool = list(cores)
    if unit == "syllable":
        multi = [u for u, _ in freq.most_common() if len(u) >= 2][:len(cores) // 2]
        for u in multi:
            c = pool.pop()
            vocab[u] = [c]
            planted[c] = u
    letter_counts = Counter(units) if unit == "letter" else Counter(c for u in units for c in u)
    total = sum(letter_counts.values())
    k = 0
    for c, n in letter_counts.most_common():
        size = max(1, round(len(pool) * n / total))
        vocab[c] = pool[k:k + size] or [pool[k % len(pool)]]
        for core in vocab[c]:
            planted[core] = c
        k += size
    lines, i, n_units = [], 0, 0
    while i < len(units) and len(lines) < n_lines:
        n = rng.randint(6, 12)
        chunk = units[i:i + n]
        i += n
        row = []
        for u in chunk:
            if u in vocab:
                choices = vocab[u]
                row.append(choices[min(len(choices) - 1, int(rng.paretovariate(1.0)) - 1)])
                n_units += 1
            else:
                for c in u:
                    choices = vocab.get(c) or [RARE]
                    row.append(choices[min(len(choices) - 1, int(rng.paretovariate(1.0)) - 1)])
                    n_units += 1
        lines.append(row)
    plain = [c for u in units[:i] for c in u]
    return lines, lang.bits(plain), planted


if __name__ == "__main__":
    main()
