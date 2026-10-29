"""
Does the sieve (lamac_sito.py) have a ceiling because the manuscript side holds forms no wheel program can write?
(RemoteFox, 16 Oct 2026.) The rings of f57v have no bench gallows (ckh cth cph cfh), the manuscript (language B,
stack careful, free variants merged: cth->ckh, cfh->cph) has them. The alphabet canon (remotefox_abeceda.md) reads
a bench with a gallows as e + gallows + e, the order inside open (T2). A second asymmetry of the same kind: the
manuscript side is merged (t->k, f->p, sh->ch, ii->i), the enciphered text is not (the wheel writes t, f, sh, ii).

Census   bench gallows in B: glyphs, words, lines; which kinds of beginnings, endings, frames and cores
         (word_parts) hold one.
Variants of the manuscript side: as today; ckh -> e k e / e e k / k e e and cph -> e p e / e e p / p e e. The
         ranges are made again from B, B1, B2 as metrics.tables makes them (as today reproduces the stored table),
         the known words and the counts of kinds from the expanded text.
Cipher   as the sieve writes it, and with the free variants merged as the manuscript is (cipher and null alike).
Programs the calibration program k2 below proj_below on the three cuts, with the rng flow of
         lamac_sito.calibrate (seed, plain sample, glyph shuffle, cuts in order), so the plain text, the keys and the
         turns are the same in every variant; only the reference changes. The null is the sieve's own (rings
         shuffled). The plant mode (--plant) never reads the manuscript (the book is the planted text), so it is
         run once for the record.
Verdict  hypothesis 1 holds when the expanded variants lift the program's measures in range and its null's not.

Run from data/: PYTHONPATH=../scripts python ../scripts/sito_lavice_check.py > sito_lavice_check_run.txt
"""

from __future__ import annotations

import time
import corpus
import random
import metrics
import argparse
import lamac_kolo as kolo
import lamac_sito as sito
import wheel_programs as wp
from word_parts import split
from collections import Counter
from language_model import Language

BENCH = {"ckh": "k", "cth": "k", "cph": "p", "cfh": "p"}
ORDERS = ("ete", "eet", "tee")
VARIANTS = ("as today", *ORDERS)
PIECES = ("B", "B1", "B2")
SUBSTITUTION = ["o", "e", "ch", "d", "y", "a", "k", "l", "r", "s", "t", "q", "n", "i", "m", "sh", "p", "f", "g", "x", "v", "c", "ii", "ee", "ckh", "cth"]

Word = tuple[str, ...]


def main() -> None:
    args = parse_args()
    started = time.time()
    texts = {piece: metrics.sample_text(sito.STACK, piece) for piece in PIECES}
    print_census(texts["B"])

    wheel = wp.Wheel(kolo.load_rings())
    lang = Language(args.lang, "medieval")
    program = sito.parse_program(args.program)
    rows = []
    references = {}
    for variant in VARIANTS:
        expanded = {piece: expand_text(text, variant) for piece, text in texts.items()}
        known = frozenset(w for paragraph in expanded["B"] for line in paragraph for w in line)
        values = {piece: metrics.measured(text, known) for piece, text in expanded.items()}
        bounds = {name: metrics.range_of([values[piece][name] for piece in PIECES]) for name in values["B"] if metrics.ranged(sito.STACK, name)}
        book = sito.count_kinds(first_words(expanded["B"], args.words))
        references[variant] = (bounds, values["B"])
        print(f"\nmanuscript {variant}: endings {book['endings']}, beginnings {book['beginnings']}, frames {book['frames']}; B itself {len(metrics.inside(values['B'], bounds))}/{len(bounds)} in range; {time.time() - started:.0f} s", flush=True)
        for cipher_merged in (False, True):
            rows.extend(sieve_calibration(wheel, lang, program, variant, cipher_merged, book, bounds, known, args))

    print_table(rows)
    print_measures(rows, references)
    print_plant(wheel, lang, program, args)
    print(f"\nruntime {time.time() - started:.0f} s")


def print_census(text: metrics.Text) -> None:
    lines = [line for paragraph in text for line in paragraph]
    words = [w for line in lines for w in line]
    glyphs = Counter(g for w in words for g in w if g in BENCH)
    holding = [w for w in words if any(g in BENCH for g in w)]
    print(f"census of B (stack {sito.STACK}, free variants merged): {len(words)} words, {len(lines)} lines")
    lines_holding = sum(any(g in BENCH for w in line for g in w) for line in lines)
    print(f"  bench gallows glyphs {dict(glyphs)}; words holding one {len(holding)} ({len(holding) / len(words):.1%}); lines holding one {lines_holding} ({lines_holding / len(lines):.1%})")
    print("  commonest such words: " + ", ".join(f"{''.join(w)} {n}" for w, n in Counter(holding).most_common(8)))
    for name, kinds in classes_of(words).items():
        with_bench = [k for k in kinds if any(g in BENCH for g in k)]
        print(f"  kinds of {name}: {len(kinds)}, holding a bench gallows {len(with_bench)}" + (f" (commonest: {', '.join(''.join(k) for k in with_bench[:6])})" if with_bench else ""))


def classes_of(words: list[Word]) -> dict[str, list[Word]]:
    """The kinds of beginnings, endings, frames and cores of word_parts.split, commonest first."""
    found: dict[str, Counter] = {"beginnings": Counter(), "endings": Counter(), "frames": Counter(), "cores": Counter()}
    for w in words:
        prefix, core, ending = split(w)
        found["beginnings"][prefix] += 1
        found["endings"][ending] += 1
        found["frames"][prefix + ending] += 1
        found["cores"][core] += 1
    return {name: [k for k, _ in counter.most_common()] for name, counter in found.items()}


def expand_text(text: metrics.Text, variant: str) -> metrics.Text:
    return [[[expand_word(w, variant) for w in line] for line in paragraph] for paragraph in text]


def expand_word(word: Word, variant: str) -> Word:
    """A bench gallows as e + gallows + e in the order `variant` (ete, eet, tee); "as today" leaves the word."""
    if variant == "as today":
        return word

    out: list[str] = []
    for glyph in word:
        if glyph not in BENCH:
            out.append(glyph)
            continue
        out.extend(BENCH[glyph] if c == "t" else "e" for c in variant)
    return tuple(out)


def first_words(text: metrics.Text, n_words: int) -> metrics.Text:
    """The paragraphs of `text` up to n words, cut as lamac_sito.manuscript_reference cuts them."""
    kept, taken = [], 0
    for paragraph in text:
        kept.append([])
        for line in paragraph:
            if taken >= n_words:
                break
            kept[-1].append(line)
            taken += len(line)
    return [p for p in kept if p]


def sieve_calibration(wheel: wp.Wheel, lang: Language, program: wp.Program, variant: str, cipher_merged: bool, book: dict, bounds: dict, known: frozenset, args) -> list[dict]:
    """The program on the three cuts with the rng flow of lamac_sito.calibrate, plus its plain substitution."""
    rng = random.Random(args.seed)
    plain = sito.plain_words(lang, args.words, rng)
    glyphs = list(SUBSTITUTION)
    rng.shuffle(glyphs)
    letters = sorted({c for w in plain for c in w})
    key = {letter: glyphs[i % len(glyphs)] for i, letter in enumerate(letters)}
    substituted = expand_text(metrics.in_lines_of_b([tuple(key[c] for c in w) for w in plain]), variant)
    substitution_inside = len(metrics.inside(metrics.measured(substituted, known), bounds))

    encipher = sito.encipher
    if cipher_merged:
        sito.encipher = lambda *a, **k: merged_text(encipher(*a, **k))
    rows = []
    try:
        for cuts in ("23", "23+12", "23+34"):
            sieve_args = argparse.Namespace(cuts=cuts, keys=2, homophones=1, choose="cycle", ratio=2.0, min_ratio=0.2)
            line = sito.sieve(wheel, program, sito.CUTS[cuts], plain, book, bounds, known, sieve_args, rng)
            line.update(variant=variant, cipher_merged=cipher_merged, substitution_inside=substitution_inside, program=str(program))
            rows.append(line)
            print(f"   {variant:<8} cipher {'merged' if cipher_merged else 'as is ':<6} cuts {cuts:<5} " + sito.describe(line), flush=True)
    finally:
        sito.encipher = encipher
    return rows


def merged_text(text: metrics.Text) -> metrics.Text:
    """The free variants merged as the manuscript's are (corpus.VARIANTS: t->k, f->p, sh->ch, ii->i...)."""
    return [[[corpus.glyphs_of("".join(w), True) for w in line] for line in paragraph] for paragraph in text]


def print_table(rows: list[dict]) -> None:
    print("\nvariant   cipher   cuts   in range  null  gain  book words (null)   endings x  frames x  substitution")
    for r in rows:
        if "inside" not in r or r.get("gain") is None:
            print(f"{r['variant']:<9} {'merged' if r['cipher_merged'] else 'as is':<8} {r['cuts']:<6} {sito.describe(r)}")
            continue
        print(f"{r['variant']:<9} {'merged' if r['cipher_merged'] else 'as is':<8} {r['cuts']:<6} {r['inside']:>4}/{r['measures']}  {r['null_inside']:>4}  {r['gain']:+4d}  {r['known_share']:6.1%} ({r['null_known_share']:5.1%})      {r['endings_ratio']:5.2f}    {r['frames_ratio']:5.2f}     {r['substitution_inside']}")


def print_measures(rows: list[dict], references: dict) -> None:
    """Per measure: the value of B and the range in every variant; marked * where an order moves the range."""
    bounds0, value0 = references["as today"]
    print("\nmeasure                              B as today  range as today       " + "  ".join(f"B {v:<5} range {v:<14}" for v in ORDERS))
    for name, (low, high) in bounds0.items():
        width = high - low
        moved = max(abs(sum(references[v][0][name]) / 2 - (low + high) / 2) / width for v in ORDERS) if width else 0.0
        cells = "  ".join(f"{references[v][1][name]:9.4g} [{references[v][0][name][0]:.4g}, {references[v][0][name][1]:.4g}]".ljust(29) for v in ORDERS)
        print(f"{'*' if moved > 0.1 else ' '}{name:<36} {value0[name]:9.4g}  [{low:.4g}, {high:.4g}]".ljust(75) + cells + f"  shift {moved:.2f} widths")


def print_plant(wheel: wp.Wheel, lang: Language, program: wp.Program, args) -> None:
    """The plant mode as lamac_sito runs it: the book is the planted text, the manuscript is not read."""
    rng = random.Random(args.seed)
    plain = sito.plain_words(lang, args.words, rng)
    plant_args = argparse.Namespace(cuts="23", keys=2, homophones=1, choose="cycle", ratio=2.0, min_ratio=0.2, seed=args.seed, words=args.words)
    book, bounds, known = sito.planted_reference(wheel, program, sito.CUTS["23"], lang, plant_args)
    line = sito.sieve(wheel, program, sito.CUTS["23"], plain, book, bounds, known, plant_args, rng)
    print(f"\nplant mode (manuscript not read, the same in every variant): {program} cuts 23: " + sito.describe(line))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", default="ofr")
    p.add_argument("--program", default="k2 below proj_below")
    p.add_argument("--words", type=int, default=3000)
    p.add_argument("--seed", type=int, default=7)
    return p.parse_args()


if __name__ == "__main__":
    main()
