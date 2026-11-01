"""
Why the plants of the blind reading fail: what the language can tell on one paragraph, at the plant's true program
and setting (the plants as f58r_blind.py draws them, plant.py).

Question  Does the period language tell itself apart on f58r.1-15's amount of letters at all, and how much of it does
          the reading back keep?
Measure   per plant: (a) the plain text itself (the letters the program wrote): log-likelihood ratio of every language
          against the pooled model (search.letters_ratio), the rank of the plant's language; (b) the true program at
          the true setting on the plant with its scribe and on the same writing without one (no slips, no foreign
          units): letters back (latin17.letters_back), slips, the ratio and rank of the plant's language, read under
          the pooled model and under the plant's language; (c) every program of the plant's checkpoint at its best
          pooled setting: bits a letter under the pooled model above a flat one (log2 17), the paragraph's against
          the null's (is the letter string language-like at all).
Null      the plant's units dealt among its words (plant.null_page), as the jobs.
Control   none: this is the anatomy of a failed control, not a test of the manuscript.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/f58r_blind/f58r_blind_power.py results/2026-11-02_f58r_blind/controls > results/2026-11-02_f58r_blind/f58r_blind_power_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
from pathlib import Path

import numpy as np

from vm2 import core
from box import sources
from box.wheel import readback
from box.plaintext import latin17
from bruteforcers.f58r_blind import plant
from bruteforcers.f58r_blind import search
from bruteforcers.f58r_blind import paragraph
from bruteforcers.f58r_blind import languages
from bruteforcers.f58r_blind import f58r_blind as blind

KINDS = ("plant_latin", "plant_enhg")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("controls", help="the folder of the plants' checkpoints (f58r_blind_<kind>.json)")
    args = p.parse_args()
    print(sources.banner(sources.page(blind.PAGE)))
    world = readback.World.build()
    lines = paragraph.words(blind.PAGE, blind.PARAGRAPH)
    for kind in KINDS:
        anatomy(kind, lines, world, Path(args.controls) / f"f58r_blind_{kind}.json")


def anatomy(kind: str, lines: list, world: readback.World, checkpoint: Path) -> None:
    made = plant.make(kind, lines, world, blind.wave(1), 6, random.Random(blind.PLANT_SEEDS[kind]))
    truth = made.truth
    null = plant.null_page(made.page, random.Random(blind.NULL_SEED))
    ctx = search.Context(world, languages.load(), {"text": made.page, "null": null})
    names = ctx.languages.names
    own = names.index(truth["language"])
    plain = [tuple(w) for w in truth["plain"]]
    print(
        f"\n{kind}: {truth['label']}, {truth['setting_text']}; {sum(map(len, plain))} plain letters in {len(plain)} words"
    )

    ratio, n = search.letters_ratio(plain, ctx)
    print(
        f"  (a) the plain itself: {truth['language']} {ratio[own]:+.1f} bits against the pooled model over {n} letters, rank {rank(ratio, own)} of {len(names)}; best {names[int(np.argmax(ratio))]} {ratio.max():+.1f}"
    )

    program = next(p for p in made.programs if p.name == truth["program"])
    clean = clean_page(made, lines, world, program)
    for label, page in (("with the scribe", made.page), ("without a scribe", clean.page)):
        reader = search.Reader(search.Context(world, ctx.languages, {"text": page}))
        bound = search.bind(program, reader.side(program, "text"), "reset")
        for model, lattice in (
            ("pooled", bound.shape.under(*ctx.pooled)),
            (truth["language"], bound.shape.under(ctx.languages.log_unigram[own], ctx.languages.log_bigram[own])),
        ):
            got = core.decode(bound.vm, lattice, bound.text(program, truth["setting"]))
            value, n = search.letters_ratio(got.letters, ctx)
            back = latin17.letters_back(got.letters, plain if page is made.page else clean.plain)
            slips = sum(w is None for w in got.letters)
            print(
                f"  (b) {label:16s} read under {model:8s}: letters back {back:.3f}, {slips} slips, {n} letters; {truth['language']} {value[own]:+.1f} bits, rank {rank(value, own)}"
            )

    record = json.loads(checkpoint.read_text())
    reader = search.Reader(ctx)
    print("  (c) bits a letter above flat at the best pooled setting (paragraph / null, letters):")
    for got in record["records"]:
        program = next(p for p in made.programs if p.name == got["program"])
        e = got["variants"]["reset"]
        values = []
        for page in ("text", "null"):
            bound = search.bind(program, reader.side(program, page), "reset")
            decoded = core.decode(bound.vm, bound.shape.under(*ctx.pooled), bound.text(program, e[page]["setting"]))
            values.append(above_flat(decoded.letters, ctx))
        (bt, nt), (bn, nn) = values
        mark = "  <- plant" if got["program"] == truth["program"] else ""
        print(f"      {got['program']:14s} {bt:+.3f} ({nt}) / {bn:+.3f} ({nn}), raw gain {search.gain(e):+.0f}{mark}")


def rank(values: np.ndarray, k: int) -> int:
    return int((values > values[k]).sum()) + 1


def above_flat(letters: list, ctx: search.Context) -> tuple[float, int]:
    """Mean bits a letter of the pooled model above the flat one (log2 17), over the explained words in order."""
    uni, bi = ctx.pooled
    bits, n, previous = 0.0, 0, None
    for word in letters:
        if word is None:
            previous = None
            continue
        for x in word:
            bits += (uni[x] if previous is None else bi[previous, x]) + math.log2(latin17.NPLACE)
            n += 1
            previous = x
    return (bits / n if n else float("nan")), n


class Clean:
    def __init__(self, page: readback.Page, plain: list[tuple[int, ...]]) -> None:
        self.page = page
        self.plain = plain


def clean_page(made: plant.Made, lines: list, world: readback.World, program) -> Clean:
    """The plant's program, setting and text written again without the scribe (the ceiling of the reading back)."""
    truth = made.truth
    lengths = [
        max(1, round(len(readback.Page.canonical(frozenset(w.readings()))) * 0.9)) for line in lines for w in line
    ]
    language, name = ("latin", latin17.PLANT_TEXT) if truth["kind"] != "plant_enhg" else languages.SECOND_PLANT
    letters = plant.letters(language, name, 12 * len(lengths))
    words, taken = plant.write(
        world, paragraph.text_page(lines), program, truth["setting"], letters, lengths, False, random.Random(1)
    )
    out, at = [], 0
    for line in lines:
        out.append([frozenset([words[at + k]]) for k in range(len(line))])
        at += len(line)
    plains, at = [], 0
    for n in taken:
        plains.append(tuple(letters[at : at + n]))
        at += n
    return Clean(paragraph.page_of(out), plains)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
