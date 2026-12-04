"""
POST HOC rows to ending_held.py, written after its one measurement of the manuscript; no verdict, not registered.

Skips     ending_held.py applied its gate of counts to every row, so the rows of the main unit without the first
          and last words of lines and without the first lines of paragraphs fell out (1771 and 1998 pairs, the gate
          is 2376). They are measured here on B hands 2 and 3, where they are large enough, by the same
          ending_common.measured: does what is held stand without the edge words (I394: the edge words made the
          line's hold of the run of `e`) and without the first lines of paragraphs (I395)?
Repeat    where the hold sits. Pairs of words of the same free stem of family y, by the kind of pair and the
          distance (1 to NEAR words, beyond): the four cells (same ending or not) x (same runs of `e` or not),
          against the same cells when whole words are dealt among the words of the same stem within the page (null
          a) and among those with the same stem after (null n). A setting of the ending predicts more pairs with
          the same ending whatever the runs of `e`; a word written again predicts more pairs only in the cell
          where both are the same. Two more cells split that one by the prefix: the whole word the same, or the
          ending and the runs of `e` the same under another prefix.
Merged    what N4 merges (stem_common); the first reading of a word.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_beside.py > results/2026-12-04_ending_held_by_stretch/beside_post_hoc_run.txt
"""

from __future__ import annotations

import numpy as np

import edit_common as edit
import ending_held as held
import ending_common as endings
from box import sources

SEED = 120406
DRAWS = 1000
NEAR = 4
SKIP_UNIT = "B hands 2 and 3"
REPEAT_UNITS = ("B hand 2", "B hands 2 and 3")
CELLS = (
    "same ending, same e",
    "same ending, other e",
    "other ending, same e",
    "other ending, other e",
    "the same word",
    "same ending and e, other prefix",
)


def main() -> None:
    texts = {name: sources.pages(language=language, hands=hands) for name, (language, hands) in held.UNITS.items()}
    print(sources.banner(*(texts[name] for name in dict.fromkeys((SKIP_UNIT, *REPEAT_UNITS)))))
    print(f"ending_beside: POST HOC, no verdict; stem {held.MAIN_LEVEL}, family {held.MAIN_FAMILY}; seed {SEED}")
    rng = np.random.default_rng(SEED)

    corpus = edit.manuscript_corpus(SKIP_UNIT, texts[SKIP_UNIT])
    field = endings.field_of(corpus, held.MAIN_LEVEL)
    for skip in endings.SKIPS[1:]:
        gauge = endings.gauge_of(field, held.MAIN_FAMILY, skip)
        values = {**endings.sizes(gauge), **endings.measured(gauge, endings.NULLS, DRAWS, rng)}
        print(f"\nPOST HOC {SKIP_UNIT} {held.MAIN_LEVEL} {held.MAIN_FAMILY} without {skip}")
        print(skip_table(values), flush=True)

    for name in REPEAT_UNITS:
        field = endings.field_of(edit.manuscript_corpus(name, texts[name]), held.MAIN_LEVEL)
        print(
            f"\nPOST HOC {name}: the ending with the runs of `e`, pairs of one free stem; share of the pairs of the row"
        )
        print(repeat_table(field, rng), flush=True)


def skip_table(values: dict) -> str:
    lines = [
        f"  pairs near {values['pairs']} ("
        + " / ".join(str(values[f"pairs {kind}"]) for kind in endings.KINDS)
        + f"), beyond {values['pairs beyond']}; movable "
        + ", ".join(f"{null} {values[f'movable {null}']:.2f}" for null in endings.NULLS)
    ]
    for name in ("near", "hold", "distance fall"):
        cells = [
            f"{null} {values[f'{name} mean {null}']:+.4f} (p {values[f'{name} p {null}']:.3f})"
            for null in endings.NULLS
        ]
        lines.append(f"    {name:16} {values[name]:+.4f}   nulls: " + ", ".join(cells))
    for name in ("line drop", "paragraph drop"):
        lines.append(
            f"    {name:16} {values[name]:+.4f}   null b: {values[f'{name} mean b']:+.4f} (p {values[f'{name} p b']:.3f})"
        )
    lines.append(f"    {'drops':16} {values['drops b']:+.2f} spreads over null b (p {values['drops p b']:.3f})")
    return "\n".join(lines)


def repeat_table(field: endings.Field, rng: np.random.Generator, draws: int = DRAWS) -> str:
    pairs = endings.pairs_of(field, held.MAIN_FAMILY, endings.DISTANCES)
    runs = endings.phrases.numbered([token.parts[1] for token in field.tokens])
    prefix = endings.phrases.numbered([token.parts[0] for token in field.tokens])
    rows = {
        f"one line, 1 to {NEAR} words": (pairs.kind == 0) & (pairs.distance <= NEAR),
        f"one line, {NEAR + 1} to {endings.DISTANCES}": (pairs.kind == 0) & (pairs.distance > NEAR),
        f"across a line's break, 1 to {NEAR}": (pairs.kind == 1) & (pairs.distance <= NEAR),
        f"across a line's break, {NEAR + 1} to {endings.DISTANCES}": (pairs.kind == 1) & (pairs.distance > NEAR),
        "across a paragraph's break": pairs.kind == 2,
    }
    real = cell_shares(pairs, field.long, runs, prefix, rows)
    lines = []
    dealt = {}
    for null in ("a", "n"):
        found = []
        for _ in range(draws):
            source = endings.phrases.dealt(field.groups[null], rng)
            found.append(cell_shares(pairs, field.long[source], runs[source], prefix[source], rows))
        dealt[null] = np.array(found)
    for k, (name, chosen) in enumerate(rows.items()):
        lines.append(f"  {name}: {int(chosen.sum())} pairs")
        for c, cell in enumerate(CELLS):
            of_nulls = []
            for null, found in dealt.items():
                p = (1 + (found[:, k, c] >= real[k, c]).sum()) / (1 + draws)
                of_nulls.append(f"null {null} {found[:, k, c].mean():.3f} (p {p:.3f})")
            lines.append(f"      {cell:34} {real[k, c]:.3f}   " + ", ".join(of_nulls))
    return "\n".join(lines)


def cell_shares(
    pairs: endings.Pairs, long: np.ndarray, runs: np.ndarray, prefix: np.ndarray, rows: dict[str, np.ndarray]
) -> np.ndarray:
    """[row][cell of CELLS] the share of the pairs of the row."""
    ending = long[pairs.first] == long[pairs.second]
    e = runs[pairs.first] == runs[pairs.second]
    front = prefix[pairs.first] == prefix[pairs.second]
    cells = [ending & e, ending & ~e, ~ending & e, ~ending & ~e, ending & e & front, ending & e & ~front]
    return np.array([[cell[chosen].mean() if chosen.any() else np.nan for cell in cells] for chosen in rows.values()])


if __name__ == "__main__":
    main()
