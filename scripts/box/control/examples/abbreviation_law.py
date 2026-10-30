"""
abbreviation_law (dd76ab8d) through box.control: does frequency buy shortness in the manuscript? The same measure,
texts and checks POS / NEG as the night run; a regression, so it must print the numbers of
data/abbreviation_law_run.txt (tests/box/test_control_examples.py checks them).

The family brings   the measure (abbreviation_law.measure: Spearman between the log count of a type and its
                    length, the lengths permuted among the types as its null) and what a token's length is (units
                    of the MDL reading in the hands; letters or orthographic syllables in the period texts).
The box brings      the hands through box.sources (and beside them rs_hook), the period texts through
                    box.sources.corpora, the registration, the checks POS (every Latin text in letters below its
                    null, z < -3) and NEG (the null's mean rho within 0.01 of 0 on every text), power and verdict.
No plant: prescribed so by the controller for the night run; the Latin texts are the positive check.
Post hoc (side stream, not in the rule): plant W and two texts without content in the plant's frame (bigram words,
                    garbled), and the units dealt across plant W: which machines show the law of abbreviation too.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.control.examples.abbreviation_law
"""

from __future__ import annotations

import sys
import argparse
import core_vocabulary as cv
from analysis.slovo import abbreviation_law as al

from box import control
from box import sources
from box.control.plant import plain_words

SEED = al.SEED
SIZE = al.SIZE
GROUPS = ("latin", "italianmed")
POST_HOC = ("base", "bigram words", "garbled")
POST_HOC_STRIDE = 5
RESTATED = """\
Restated for box.control on 26 Oct 2026 after the night run (this is a regression of its numbers, not a new test):
  the night run fixed POS and NEG before it ran, but no verdict rule; the rule here (rho below its null by z < -3
  in a hand) is the usual bar, under the agent's predicted z < -10, and power at half of Latin's median."""
RULE = control.Rule(
    holds="z < -3",
    checks=(
        control.Check("POS", "latin, letters", "z < -3", "every"),
        control.Check("NEG", "*", "|null mean| <= 0.01", "every"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="latin, letters", share=0.5),
    show=("rho", "z", "null mean", "rho2", "types", "mean", "sd", "cv"),
    prediction=al.PREDICTION + "\n" + RESTATED,
    changes="none",
)


def main(argv: list[str] | None = None) -> control.Control:
    args = parse_args(argv)
    hands = control.hands(size=SIZE)
    hooked = control.hands(size=SIZE, alphabet=sources.RS_HOOK)
    run = control.Control("abbreviation_law", RULE, measure, SEED, None, __file__)
    print(run.header(sources.banner(*hands.values()), sources.banner(*hooked.values())))

    for name, text in hands.items():
        run.manuscript(name, [(w, len(w)) for w in text.tokens()])
    for name, text in hooked.items():
        run.manuscript(f"{name}, rs_hook", [(w, len(w)) for w in text.tokens()], verdict=False)

    for group in GROUPS:
        for text in sources.corpora.texts(group):
            words = plain_words(text.name, group, cv.READ_LIMIT)[:SIZE]
            if len(words) < SIZE:
                print(f"  {text.name}: {len(words)} words, left out (under {SIZE})", file=sys.stderr)
                continue

            syllables = {w: len(cv.syllabify(w)) for w in set(words)}
            run.candidate(f"{group}, letters", text.name, [(w, len(w)) for w in words])
            run.candidate(f"{group}, syllables", text.name, [(w, syllables[w]) for w in words])

    if not args.no_post_hoc:
        post_hoc(run, hands)
    print(run.report())
    return run


def post_hoc(run: control.Control, hands: dict[str, control.Written]) -> None:
    """Plant W, bigram words, garbled (plant's frame) and plant W with its units dealt across the text, every POST_HOC_STRIDE-th Latin text."""
    book = control.Book.of(hands, run.side_rng)
    spec = control.PlantSpec(stride=POST_HOC_STRIDE, min_words=SIZE)
    for plant in control.plants(spec, book, hands, run.side_rng):
        for name in POST_HOC:
            text = control.negative(name, plant, book, spec, run.side_rng)
            run.post_hoc(name, plant.name, [(w, len(w)) for w in text.tokens()])
        dealt = control.null_text(plant.base, "units in text", run.side_rng)
        run.post_hoc("base, units in text", plant.name, [(w, len(w)) for w in dealt.tokens()])


def measure(tokens: list[tuple[object, int]], rng) -> dict[str, float]:
    """abbreviation_law.measure with the excess over the null and the null's sd for the power."""
    r = al.measure(tokens, rng)
    excess = r["rho"] - r["null mean"]
    return {**r, "excess": excess, "null sd": excess / r["z"] if r["z"] else float("nan")}


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--no-post-hoc", action="store_true", help="leave out the post hoc rows")
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
