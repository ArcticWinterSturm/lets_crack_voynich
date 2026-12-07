"""
How much of a planted text the additive reader of anchor_common.py could return at best, and where its search stops
short: the plant's own key, the key with the stems searched anew, and the key the reader finds.

Question  on the planted texts of the gate, is the share of letters the reader returns bounded by the text (too few
          words per stem) or by the search?
Measure   the share of the read held-out words read as the letter the plant wrote (letters back) and the score on
          the learning pages in bits per word, for: the plant's key; the plant's shifts and alphabet with every stem
          searched anew from a random place (annealing of the stems alone, everything else frozen); the plant's
          stems with the shifts and the alphabet searched anew; the key of the reader's own search.
Null      none; this is about the tool, not the manuscript.
Control   the plant's key reads its own text whole (1.00).
Merged    what the axis says (anchor_common, Word).

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_ceiling.py > results/2026-12-07_anchor_shift_reader/ceiling_run.txt
"""

from __future__ import annotations

import numpy as np

import anchor_common as anchor
from box import sources
from box.battery import additive_key
from box.control import streams
from box.plaintext import folded17

AXES = (anchor.Axis("whole", "free", False), anchor.Axis("sum", "near", False))
UNITS = ("hand 2", "hand 3")


def main() -> None:
    print(sources.banner(sources.pages(language="B")))
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    print("letters back / bits per learning word")
    for unit in UNITS:
        for axis in AXES:
            plant = anchor.planted(anchor.manuscript(unit, 12, axis.merge), axis, "latin", 0.0, 1)
            learned = [label for page in plant.text.learning() for label in anchor.page_labels(page)]
            numbering = anchor.numbered(learned, axis)
            stream = additive_key.Stream(
                [numbering.rows(anchor.page_labels(page), axis) for page in plant.text.learning()], numbering.spans
            )
            held = [numbering.rows(anchor.page_labels(page), axis) for page in plant.text.held_out()]
            wrote = np.concatenate(plant.truth[1::2])
            is_stem = np.array([part[0] == "stem" for part in numbering.number])
            own = additive_key.Key(
                np.array([plant.key.theta[plant.numbering.number[part]] for part in numbering.number]), plant.key.sigma
            )
            rng = streams.np_rng(anchor.SEED, "ceiling", unit, str(axis))
            heats = np.geomspace(anchor.BUDGET.hot, anchor.BUDGET.cold, anchor.BUDGET.heats)

            theta = own.theta.copy()
            theta[is_stem] = rng.integers(0, additive_key.LETTERS, int(is_stem.sum()))
            stems_anew = stream.climb(
                additive_key.Key(theta, own.sigma),
                model,
                rng,
                heats,
                anchor.BUDGET.moves,
                anchor.BUDGET.sweeps,
                frozen=~is_stem,
                swaps=False,
            )
            theta = own.theta.copy()
            theta[~is_stem] = stream.random_values(np.flatnonzero(~is_stem), rng)
            wide = np.geomspace(10 * anchor.BUDGET.hot, anchor.BUDGET.cold, anchor.BUDGET.heats)
            shifts_anew = stream.climb(
                additive_key.Key(theta, rng.permutation(additive_key.LETTERS)),
                model,
                rng,
                wide,
                anchor.BUDGET.moves,
                anchor.BUDGET.sweeps,
                frozen=is_stem,
            )
            found = additive_key.search(stream, model, anchor.BUDGET, rng, anchor.STAGES)
            print(
                f"{unit} | {axis} | plant's key {marked(own, stream, held, wrote, model)} | stems anew {marked(stems_anew, stream, held, wrote, model)}"
                f" | shifts and alphabet anew {marked(shifts_anew, stream, held, wrote, model)} | reader's search {marked(found.key, stream, held, wrote, model)}",
                flush=True,
            )


def marked(
    key: additive_key.Key, stream: additive_key.Stream, held: list[np.ndarray], wrote: np.ndarray, model: folded17.Model
) -> str:
    """Letters back on the held-out pages / bits per word of the learning pages."""
    read = np.concatenate(additive_key.apply(key, held))
    back = ((read == wrote) & (read >= 0)).sum() / max(1, (read >= 0).sum())
    return f"{back:.2f} / {stream.score(key, model) / stream.letters:.3f}"


if __name__ == "__main__":
    main()
