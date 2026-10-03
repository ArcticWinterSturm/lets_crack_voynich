"""
Hypothesis (a) with a memory of the sheet: can a content-free procedure also give the bursts and the hapaxes?

gen_a.py passes the fact sieve except for the share of one-off words, and its frequent words are spread too
evenly (dispersion.py). Here the writer also looks at what is already written on the same sheet: with
probability COPY a word is taken from a random earlier place on the sheet and, with probability MUTATE,
changed on the way:
- its ending or its prefix is replaced by that of another word on the sheet, or
- it is kept up to a random glyph and finished anew by the spelling rules (the glyph model).
Everything else is gen_a: no Voynich word list, glyph trigram model for word shapes, a global Zipf lexicon,
the boundary table, qo-/o- by the previous final glyph, a little ABA, line lengths of Voynich B.
A "sheet" is SHEET consecutive words of the template.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/gen_c.py [grid]
"""

from __future__ import annotations

import sys
import random
import itertools
from facts import FACTS
from facts import score
from gen_a import ABA
from gen_a import LOCAL
from gen_a import FRESH
from gen_a import LOCAL_SHARE
from order_null import split
from gen_a import glyph_model
from gen_a import sample_word
from gen_a import boundary_lift
from gen_a import global_lexicon
from multiprocessing import Pool
from order_null import prefix_table
from lines import voynich_paragraphs
from word_parts import split as cut

SHEET = 1100
GRID = {
    "copy": (0.2, 0.4, 0.6),
    "mutate": (0.3, 0.6),
    "local": (True, False),
}
BEST = (0.4, 0.6, True)

Word = tuple[str, ...]


def main() -> None:
    template = voynich_paragraphs("B")
    if len(sys.argv) > 1 and sys.argv[1] == "grid":
        configs = list(itertools.product(*GRID.values()))
        with Pool(4) as pool:
            for config, results in zip(configs, pool.map(run, configs)):
                failed = ", ".join(f"{name} {value:.3f}" for name, (value, ok) in results.items() if not ok)
                passed = sum(ok for _, ok in results.values())
                print(f"  copy {config[0]}  mutate {config[1]}  local {config[2]!s:<5}  {passed}/{len(FACTS)}   fails: {failed}", flush=True)
        return

    reference = score(template)
    for seed in (101, 7, 8):
        results = score(generate(template, random.Random(seed), *BEST))
        print(f"\n  seed {seed}: passed {sum(ok for _, ok in results.values())}/{len(FACTS)}")
        if seed == 101:
            for fact in FACTS:
                value, ok = results[fact.name]
                print(f"  {fact.name:<34}{f'{fact.low:g}–{fact.high:g}':>14}{value:10.3f} {'ok' if ok else 'NO'}   (B {reference[fact.name][0]:.3f})")
        else:
            print("  fails: " + ", ".join(f"{name} {value:.3f}" for name, (value, ok) in results.items() if not ok))


def run(config: tuple) -> dict:
    return score(generate(voynich_paragraphs("B"), random.Random(101), *config))


def generate(template: list[list[list[Word]]], rng: random.Random, copy: float, mutate: float, local_lexicon: bool) -> list[list[list[Word]]]:
    tokens = [w for p in template for line in p for w in line]
    model = glyph_model(tokens)
    lexicon = global_lexicon(model, rng)
    words, weights = zip(*lexicon.items())
    boundary = boundary_lift(template)
    prefixes = prefix_table(template)

    output = []
    sheet: list[Word] = []
    for p in template:
        local = rng.choices(words, weights=weights, k=LOCAL) + [sample_word(model, rng) for _ in range(FRESH)]
        paragraph = []
        for line in p:
            out: list[Word] = []
            for position in range(len(line)):
                if len(sheet) >= SHEET:
                    sheet = []
                if position >= 2 and rng.random() < ABA:
                    out.append(out[-2])
                    sheet.append(out[-1])
                    continue
                last = out[-1][-1] if out else "^"
                for _ in range(30):
                    if len(sheet) >= 20 and rng.random() < copy:
                        word = varied(rng.choice(sheet), sheet, model, mutate, rng)
                    elif local_lexicon and rng.random() < LOCAL_SHARE:
                        word = rng.choice(local)
                    else:
                        word = rng.choices(words, weights=weights)[0]
                    stem = split(word)[1]
                    if rng.random() < min(boundary.get((last, stem[0]), 0.2) / 3, 1):
                        break
                if stem[0] in ("k", "p"):
                    options = prefixes.get((last, stem[0])) or prefixes[None, stem[0]]
                    word = rng.choices(list(options), weights=list(options.values()))[0] + stem
                out.append(word)
                sheet.append(word)
            paragraph.append(out)
        output.append(paragraph)
    return output


def varied(word: Word, sheet: list[Word], model: dict, mutate: float, rng: random.Random) -> Word:
    if rng.random() >= mutate:
        return word
    prefix, core, ending = cut(word)
    kind = rng.random()
    other = cut(rng.choice(sheet))
    if kind < 0.4:
        changed = prefix + core + other[2]
    elif kind < 0.6:
        changed = other[0] + core + ending
    else:
        changed = finished(word[: rng.randrange(1, len(word) + 1)], model, rng)
    return changed if 2 <= len(changed) <= 9 else word


def finished(start: Word, model: dict, rng: random.Random) -> Word:
    """
    Keep the start of a word and write the rest anew by the glyph model.
    """
    for _ in range(20):
        out = list(start)
        context = (("^", "^") + start)[-2:]
        while len(out) <= 9:
            options = model.get(context)
            if not options:
                break
            glyph = rng.choices(list(options), weights=list(options.values()))[0]
            if glyph == "$":
                if len(out) >= 2:
                    return tuple(out)
                break
            out.append(glyph)
            context = (context[1], glyph)
    return start


if __name__ == "__main__":
    main()
