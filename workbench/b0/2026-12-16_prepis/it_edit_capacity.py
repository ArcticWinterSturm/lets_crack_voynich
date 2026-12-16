"""
I412 (the adjustment of a word carries about 0.4 letters) on Takahashi's transcription.

The measure of edit_capacity.py (registered 4 Dec) called as it is, on B hand 2 and B hand 3, under the reading of the
registered run ("remotefox", must give its numbers again: hand 2 upper 1.911, after the surroundings 1.846, after all
1.812; hand 3 2.001 / 1.931 / 1.886), under "zl" and under "it". The registration of 4 Dec cannot be resumed (its
sha covers every module of box.sources, edited since), so this is a check of one number, not a new verdict: the
reference of the language (share and spread of the Latin texts) is read from the stored rows of that run.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 uv run --project .. python ../workbench/b0/2026-12-16_prepis/it_edit_capacity.py > results/2026-12-16_transcription_check/edit_capacity_run.txt
"""

from __future__ import annotations

import json
import random
import statistics
from pathlib import Path

from box import sources

import edit_common as edit
import edit_capacity as capacity

READINGS = ("remotefox", "zl", "it")
HANDS = ("2", "3")
ROWS = Path("results/2026-12-04_stem_edit_capacity")


def main() -> None:
    reference = stored_reference()
    print(sources.banner(*(sources.pages(r, language="B", hands="23") for r in READINGS)))
    print(f"reference {capacity.REFERENCE} from {ROWS}: mean share {reference[0]:.3f}, sd {reference[1]:.3f}")
    print("unit: words; upper bits, after the surroundings, after all; share; z against the language; letters of 23 per word")
    for hand in HANDS:
        for reading in READINGS:
            name = f"B hand {hand}"
            corpus = edit.manuscript_corpus(name, sources.pages(reading, language="B", hands=hand))
            values = capacity.measure(capacity.Case(corpus, reference=reference), random.Random(capacity.SEED))
            letters = values["after surroundings"] / capacity.LETTER_BITS
            print(
                f"  {name:9s} {reading:9s} {int(values['words']):6d} words; {values['upper']:.3f} / {values['after surroundings']:.3f}"
                f" / {values['after all']:.3f}; share {values['share']:.3f} (sd {values['sd share']:.3f});"
                f" z {values['z language']:+.2f}; letters {letters:.2f}",
                flush=True,
            )


def stored_reference() -> tuple[float, float]:
    """The share of the reference language as edit_capacity.reference_of takes it, from the stored rows."""
    rows = []
    for path in sorted(ROWS.glob("rows_language_*.json")):
        found = json.loads(path.read_text())
        rows += [r["values"] for r in found["rows"] if r["kind"] == "candidate" and r["name"] == capacity.REFERENCE]
    folds = [share for row in rows for share in row["fold shares"]]
    return statistics.fmean(row["share"] for row in rows), statistics.stdev(folds)


if __name__ == "__main__":
    main()
