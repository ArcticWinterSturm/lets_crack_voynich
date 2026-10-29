"""
J.'s ciphers "done in the head" against the fact sieve (1 Oct 2026).

- pairs: every plaintext letter is written as one of K two-glyph codes from a small table, picked by a mental
  dice throw,
- padding: every letter keeps one glyph of its own and a random filler glyph is put after it,
- habit: like pairs, but the "dice" is a human one: with probability STICKY the writer takes the code whose
  first glyph he wrote most recently (a hand that repeats itself instead of throwing a fair dice).
Glyphs are abstract symbols; the table is drawn at random. Plaintext: real period texts, 23 000 words, 10 words
per line. Scored with the 18 facts that do not name Voynich glyphs (sieve_scan.py).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/j_cipher.py
"""

from __future__ import annotations

import random
import itertools
from facts import score
from lm_gain import read_text
from sieve_scan import GENERAL
from multiprocessing import Pool
from lines import voynich_paragraphs

GLYPHS = "abcdefghijklmnopqrst"
FILLERS = "uvwxy"
STICKY = 0.7
WORDS = 23_000
TEXTS = {
    "Italian (Crescenzi)": "italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento",
    "Latin (Platearius)": "latin_platearius_practica",
}
SHOWN = ("bits per glyph", "positional rigidity", "word length spread", "hapax share", "type/token (9000 words)", "word boundary coupling", "word entropy (bits)", "top-10 word coverage", "word-bigram gain (bits)")


def main() -> None:
    jobs = [(text, mode, k) for text in TEXTS for mode, k in (("plain", 1), ("pairs", 2), ("pairs", 3), ("habit", 3), ("padding", 1))]
    with Pool(4) as pool:
        results = pool.map(run, jobs)
    reference = score(voynich_paragraphs("B"))
    print(f"  {'':<34}{'passed':>7}" + "".join(f"{name[:15]:>17}" for name in SHOWN))
    print(f"  {'Voynich B':<34}{sum(reference[f][1] for f in GENERAL):>4}/{len(GENERAL)}" + "".join(f"{reference[name][0]:>17.3f}" for name in SHOWN))
    for (text, mode, k), result in zip(jobs, results):
        label = f"{text[:18]} {mode}" + (f" k={k}" if mode in ("pairs", "habit") else "")
        print(f"  {label:<34}{sum(result[f][1] for f in GENERAL):>4}/{len(GENERAL)}" + "".join(f"{result[name][0]:>17.3f}" for name in SHOWN))
        print(f"  {'':<34}fails: " + ", ".join(f for f in GENERAL if not result[f][1]))


def run(job: tuple[str, str, int]) -> dict:
    text, mode, k = job
    rng = random.Random(7)
    words = read_text(TEXTS[text])[:WORDS]
    alphabet = sorted({c for w in words for c in w})
    pairs = [a + b for a, b in itertools.product(GLYPHS, repeat=2)]
    rng.shuffle(pairs)
    table = {c: [pairs.pop() for _ in range(k)] for c in alphabet}
    single = dict(zip(alphabet, rng.sample(GLYPHS + "ABCDEFGHIJKLMNOPQRSTUVWXYZ", len(alphabet))))

    last = None
    out = []
    for w in words:
        glyphs = []
        for c in w:
            if mode == "plain":
                glyphs.append(c)
            elif mode == "padding":
                glyphs.extend((single[c], rng.choice(FILLERS)))
            else:
                options = table[c]
                habitual = [o for o in options if o[0] == last]
                code = habitual[0] if mode == "habit" and habitual and rng.random() < STICKY else rng.choice(options)
                last = code[1]
                glyphs.extend(code)
        out.append(tuple(glyphs))
    lines = [out[i : i + 10] for i in range(0, len(out), 10)]
    return score([lines[i : i + 8] for i in range(0, len(lines), 8)])


if __name__ == "__main__":
    main()
