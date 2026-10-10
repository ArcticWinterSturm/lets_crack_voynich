"""
Planted control for the measures of b_tail.py and c_openings.py: would they see a true 'long form'?

A first line of the book (nine words or more, not the two paragraph lines) gets, at two neighbouring places
among 4 to 9, the word f66r.50 has there, changed: (ONE) one sign replaced by a sign drawn from the text,
(TWO) two signs replaced. Its tail is then ranked among the 513 real first lines against f66r.50 by the three
measures (mean likeness of the rests at places 4 to 9; the two highest; the two highest at neighbouring places),
and the pattern of b_tail (two neighbouring places at 0.5 and 0.75) is looked for. 400 plants each.
Beside it: where the real f86v5.7 stands.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > i_plant_run.txt
"""

from __future__ import annotations

import base
import random

SEED = 20261010
PLANTS = 400


def main() -> None:
    rng = random.Random(SEED)
    lines, meta = base.read()
    first = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and meta[locus]["opens"] and len(words) >= 9 and not locus.startswith("f57v.")}
    leaf_words = base.letter_off(first["f66r.50"])
    leaf = [base.bare(word, "L2") for word in leaf_words]
    others = {locus: base.rests(words, "L2") for locus, words in first.items() if locus != "f66r.50"}
    alphabet = [glyph for words in first.values() for word in words for glyph in base.glyphs(word)]
    measures = {"mean of the six": mean_six, "two highest": top_two, "two highest, neighbouring": top_next}
    real = {name: sorted((measure(leaf, rests) for rests in others.values()), reverse=True) for name, measure in measures.items()}
    mine = others["f86v5.7"]
    print("the real f86v5.7: " + "; ".join(f"{name} {measure(leaf, mine):.2f}, rank {1 + sum(value > measure(leaf, mine) for value in real[name])} of {len(others)}" for name, measure in measures.items()) + f"; pattern {'yes' if pattern(leaf, mine) else 'no'}")
    hosts = [words for locus, words in first.items() if locus not in ("f66r.50", "f86v5.7")]
    for label, changes in (("ONE sign changed in each of the two words", 1), ("TWO signs changed in each of the two words", 2)):
        ranks = {name: [] for name in measures}
        seen = 0
        for _ in range(PLANTS):
            fake = list(base.letter_off(rng.choice(hosts))[:9])
            at = rng.randrange(3, 8)
            for place in (at, at + 1):
                signs = list(base.glyphs(leaf_words[place]))
                for spot in rng.sample(range(len(signs)), min(changes, len(signs))):
                    signs[spot] = rng.choice(alphabet)
                fake[place] = "".join(signs)
            rests = [base.bare(word, "L2") for word in fake]
            for name, measure in measures.items():
                ranks[name].append(1 + sum(value > measure(leaf, rests) for value in real[name]))
            seen += pattern(leaf, rests)
        print(f"{label}, {PLANTS} plants: pattern seen in {seen / PLANTS:.0%}")
        for name, found in ranks.items():
            found.sort()
            print(f"   {name}: median rank {found[len(found) // 2]} of {len(others) + 1}; among the first ten in {sum(rank <= 10 for rank in found) / PLANTS:.0%}; no better than rank 149 in {sum(rank >= 149 for rank in found) / PLANTS:.0%}")


def six(one: list[str], two: list[str]) -> list[float]:
    return [base.likeness(one[at], two[at]) for at in range(3, 9)]


def mean_six(one: list[str], two: list[str]) -> float:
    return sum(six(one, two)) / 6


def top_two(one: list[str], two: list[str]) -> float:
    return sum(sorted(six(one, two))[-2:])


def top_next(one: list[str], two: list[str]) -> float:
    values = six(one, two)
    return max(a + b for a, b in zip(values, values[1:]))


def pattern(one: list[str], two: list[str]) -> bool:
    values = six(one, two)
    return any(min(a, b) >= 0.5 and max(a, b) >= 0.75 for a, b in zip(values, values[1:]))


if __name__ == "__main__":
    main()
