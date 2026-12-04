"""
A probe of power before the registration of inserted_held.py: which unit can tell a setting across bodies from a
batch of one body? Planted texts only (inserted_common, Plants) on the words, bodies and shape of each unit; no value
of the manuscript is measured here.

Measure   inserted_held.measure (the measure of the registration), a few texts of each kind, fewer draws.
Nulls     n and c of inserted_common (the nulls of the planted texts of inserted_held.py).
Control   none: this is the probe that picks the unit of the registration.
Merged    as inserted_common.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_vlozene_o/inserted_probe.py --unit "B hands 2 and 3"
"""

from __future__ import annotations

import random
import argparse
import statistics
import collections

import edit_common as edit
import inserted_held as held
import inserted_common as inserted
from box import sources

SEED = 120407
TEXTS = 6
DRAWS = 100
HOLDS = (1.0, 0.5)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--unit", choices=tuple(held.UNITS), required=True)
    parser.add_argument("--texts", type=int, default=TEXTS)
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--kind", action="append", help="only this kind, as `setting paragraph:0.5`; may repeat")
    args = parser.parse_args()

    language, hands = held.UNITS[args.unit]
    text = sources.pages(language=language, hands=hands)
    shape = edit.manuscript_corpus(args.unit, text)
    print(sources.banner(text))
    print(
        f"PROBE {args.unit}: planted texts only, {args.texts} of each kind, {args.draws} draws a null, seed {SEED};"
        f" {len(shape.tokens)} words, share of the o {inserted.share_of_sign(shape):.4f}"
    )
    rng = random.Random(f"{SEED} {args.unit}")
    kinds = [("choice", 1.0)]
    kinds += [(name, hold) for hold in HOLDS for name in (*held.BATCHES, *held.SETTINGS)]
    if args.kind:
        kinds = [(name, float(hold)) for name, hold in (found.split(":") for found in args.kind)]
    for kind, hold in kinds:
        read = collections.Counter()
        found = []
        for _ in range(args.texts):
            values = held.measure(held.Case(planted(kind, shape, hold, rng), draws=args.draws), rng)
            read[held.word_of(values)] += 1
            found.append(values)
        median = lambda key: statistics.median(values[key] for values in found)
        print(
            f"  {kind:18} hold {hold}: different pairs {median('pairs'):.0f}, both {median('both'):.4f} / null n"
            f" {median('both mean n'):.4f}, p {median('both p n'):.3f}, null c {median('both mean c'):.4f}, p"
            f" {median('both p c'):.3f}; same pairs {median('same pairs'):.0f}, both"
            f" {median('same both'):.4f} / {median('same both mean n'):.4f}, p {median('same both p n'):.3f}; drops b p"
            f" {median('drops p b'):.3f} | setting {read['setting']}, batch {read['batch']}, nothing"
            f" {read['nothing']}, undecided {read['undecided']}",
            flush=True,
        )
        worse = sorted(max(values["both p n"], values["both p c"]) for values in found)
        print("      the larger p of both over nulls n and c, sorted: " + " ".join(f"{p:.3f}" for p in worse))
        for null in held.PLANT_NULLS:
            alone = sorted(values[f"both p {null}"] for values in found)
            print(f"      p of both over null {null} alone, sorted: " + " ".join(f"{p:.3f}" for p in alone))


def planted(kind: str, shape: edit.Corpus, hold: float, rng: random.Random) -> edit.Corpus:
    if kind == "choice":
        return inserted.choice(kind, shape, rng)

    family, stretch = kind.split(" ", 1)
    return inserted.held(kind, shape, stretch, hold, family == "setting", rng)


if __name__ == "__main__":
    main()
