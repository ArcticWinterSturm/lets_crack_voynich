"""
Hypothesis (a) completed: a content-free procedure with a setting per sheet and with new words made on the way.

gen_a.py fails three facts: too few one-off words, frequent words spread too evenly, endings that do not
change with the place in the text. gen_c.py showed that copying from the own sheet does not create a sheet
state. Here the sheet gets a real setting:
- every SHEET words a taste is drawn for each ending and for each first glyph of the core (log-normal, width
  TASTE); a candidate word is accepted in proportion to the taste of its ending and core start (on top of the
  boundary table of gen_a),
- with probability FRESH a word is not taken from the stock but made new by the spelling rules (glyph model),
  and such a new word is long (at least LONG glyphs), as the one-off words of Voynich are,
- the stock itself follows a Zipf law with exponent ZIPF.
Everything else is gen_a: no Voynich word list, a global Zipf lexicon, a small lexicon per paragraph, the
boundary table, qo-/o- by the previous final glyph, a little ABA, line lengths of Voynich B.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/gen_d.py [grid]
"""

from __future__ import annotations

import sys
import math
import random
import itertools
from facts import FACTS
from facts import score
from gen_a import ABA
from gen_a import LOCAL
from gen_a import FRESH as LOCAL_FRESH
from gen_a import LOCAL_SHARE
from order_null import split
from gen_a import glyph_model
from gen_a import sample_word
from gen_a import boundary_lift
from gen_a import word_probability
from multiprocessing import Pool
from order_null import prefix_table
from lines import voynich_paragraphs
from word_parts import split as cut

SHEET = 1100
GRID = {
    "taste": (0.6,),
    "fresh": (0.11, 0.14, 0.17),
    "zipf": (0.95, 1.0),
    "long": (6, 7),
}
BEST = (0.6, 0.11, 0.95, 6)
GLOBAL = 3000

Word = tuple[str, ...]


def main() -> None:
    template = voynich_paragraphs("B")
    if len(sys.argv) > 1 and sys.argv[1] == "grid":
        configs = list(itertools.product(*GRID.values()))
        with Pool(4) as pool:
            for config, results in zip(configs, pool.map(run, configs)):
                failed = ", ".join(f"{name} {value:.3f}" for name, (value, ok) in results.items() if not ok)
                print(f"  taste {config[0]}  fresh {config[1]}  zipf {config[2]}  long {config[3]}  {sum(ok for _, ok in results.values())}/{len(FACTS)}   fails: {failed}", flush=True)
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


def generate(template: list[list[list[Word]]], rng: random.Random, taste_width: float, fresh: float, zipf: float, long: int) -> list[list[list[Word]]]:
    tokens = [w for p in template for line in p for w in line]
    model = glyph_model(tokens)
    lexicon = stock(model, zipf, rng)
    words, weights = zip(*lexicon.items())
    boundary = boundary_lift(template)
    prefixes = prefix_table(template)

    output = []
    written = 0
    taste: dict = {}
    for p in template:
        local = rng.choices(words, weights=weights, k=LOCAL) + [sample_word(model, rng) for _ in range(LOCAL_FRESH)]
        paragraph = []
        for line in p:
            out: list[Word] = []
            for position in range(len(line)):
                if written % SHEET == 0:
                    taste = {}
                written += 1
                if position >= 2 and rng.random() < ABA:
                    out.append(out[-2])
                    continue
                last = out[-1][-1] if out else "^"
                for _ in range(40):
                    if rng.random() < fresh:
                        word = sample_word(model, rng)
                        while len(word) < long:
                            word = sample_word(model, rng)
                    elif rng.random() < LOCAL_SHARE:
                        word = rng.choice(local)
                    else:
                        word = rng.choices(words, weights=weights)[0]
                    stem = split(word)[1]
                    _, core, ending = cut(word)
                    liking = liked(taste, ("e", ending), taste_width, rng) * liked(taste, ("c", core[:1]), taste_width, rng)
                    if rng.random() < min(boundary.get((last, stem[0]), 0.2) / 3, 1) * liking:
                        break
                if stem[0] in ("k", "p"):
                    options = prefixes.get((last, stem[0])) or prefixes[None, stem[0]]
                    word = rng.choices(list(options), weights=list(options.values()))[0] + stem
                out.append(word)
            paragraph.append(out)
        output.append(paragraph)
    return output


def stock(model: dict, zipf: float, rng: random.Random) -> dict[Word, float]:
    """
    The writer's stock of words: GLOBAL words made by the spelling rules, the likelier shapes used more often.
    """
    found = set()
    while len(found) < GLOBAL:
        found.add(sample_word(model, rng))
    ranked = sorted(found, key=lambda w: -word_probability(model, w))
    return {w: 1 / (rank + 1) ** zipf for rank, w in enumerate(ranked)}


def liked(taste: dict, key: tuple, width: float, rng: random.Random) -> float:
    """
    Acceptance factor in (0, 1] for this ending or core start on the current sheet.
    """
    if key not in taste:
        taste[key] = min(math.exp(rng.gauss(-width, width)), 1.0)
    return taste[key]


if __name__ == "__main__":
    main()
