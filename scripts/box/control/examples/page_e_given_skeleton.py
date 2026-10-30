"""
page_e_given_skeleton (88b7b6b5) through box.control: does the page tell the number of e at the gallows beyond the
word the e sit in? The same measure, plants and rule as the night run; a regression, so it must print the numbers
of data/page_e_given_skeleton_run.txt (tests/box/test_control_examples.py checks them).

The family brings   the measure (page_e_given_skeleton.measure: I(number of e in the core; page | word without e),
                    pages permuted inside every word without e as its null) and the generator of the planted
                    setting (gallows_e_setting.set_core_e: the e of the core set per page / word / paragraph in a
                    share of the words with a high sign, on top of plant W).
The box brings      the hands through box.sources (MDL reading per type), the book and plant W on the lines of
                    hand 2 (25 Latin texts, seam start phi 0.5, 4 % local errors), the registration of the rule
                    before anything is measured, the checks K1 to K4, the power and the verdict.
Post hoc (side stream, not in the rule): the negative "book words" in the plant's frame (the book's own words by
                    the seam row, no page in them: must give no page beyond the word).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.control.examples.page_e_given_skeleton
"""

from __future__ import annotations

import sys
import argparse
from analysis.stranka import gallows_e_setting as ges
from analysis.stranka import page_e_given_skeleton as pe

from box import control
from box import sources

SEED = pe.SEED
SHARES = pe.SHARES
SCOPES = pe.SCOPES
ROMAN = pe.ROMAN
TOP = SHARES[0]
SPEC = control.PlantSpec(language="latin", shape="hand 2")
RULE = control.Rule(
    holds="z >= 3",
    checks=(
        control.Check("K1", f"(ii) page {TOP}", "z >= 3"),
        control.Check("K2", f"(iii) word {TOP}", "z < 2"),
        control.Check("K3", f"(iv) paragraph {TOP}", "z >= 3"),
        control.Check("K4 page", f"(ii) page {TOP}", "agree_z >= 3"),
        control.Check("K4 word", f"(iii) word {TOP}", "agree_z < 2"),
    ),
    power=control.Power(effect="excess", sd="sd", reference=f"(ii) page {TOP}", share=0.25),
    show=pe.CONTROL_KEYS,
    prediction=pe.PREDICTION,
    changes=pe.TOOL_CHANGES,
)


def main(argv: list[str] | None = None) -> control.Control:
    args = parse_args(argv)
    hands = control.hands()
    run = control.Control("page_e_given_skeleton", RULE, measure, SEED, SPEC, __file__)
    print(run.header(sources.banner(*hands.values())))

    for variable in pe.VARIABLES:
        for name, text in hands.items():
            run.manuscript(name if variable == "e" else f"{name}, {variable}", pe.tokens_of(text, variable), verdict=variable == "e")

    book = control.Book.of(hands, run.rng)
    numbers = [ges.count_core_e(w) for hand in hands.values() for line in hand.lines for w in line if ges.has_high(w)]
    spec = control.PlantSpec(language="latin", shape="hand 2", stride=args.stride)
    for k, plant in enumerate(control.plants(spec, book, hands, run.rng), 1):
        texts = {"0 base": plant.base}
        for share in SHARES:
            for scope in SCOPES:
                texts[f"({ROMAN[scope]}) {scope} {share}"] = ges.set_core_e(plant.base, scope, share, numbers, run.rng)
        for candidate, text in texts.items():
            run.candidate(candidate, plant.name, pe.tokens_of(text, "e"))
        if not args.no_post_hoc:
            run.post_hoc("book words", plant.name, pe.tokens_of(control.negative("book words", plant, book, spec, run.side_rng), "e"))
        print(f"  {k} {plant.name}", file=sys.stderr, flush=True)

    verdict = run.verdict()
    print(run.report(verdict))
    for unit in verdict.units:
        row = next(r.values for r in run.rows if r.kind == "manuscript" and r.name == unit.unit)
        kind = "a setting of the page" if row["agree_z"] >= 3 else "a vocabulary of whole types or a setting (the agreement across words does not tell)"
        print(f"  {unit.unit}: agreement across words z {row['agree_z']:+.1f}, cross-word z {row['cross_z']:+.1f}  -> {kind if unit.word == 'holds' else '-'} (the header's rule on the agreement)")
    return run


def measure(tokens: list[pe.Token], rng) -> pe.Result:
    return pe.measure(tokens, rng)


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test; the numbers then differ)")
    parser.add_argument("--no-post-hoc", action="store_true", help="leave out the post hoc negative")
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
