"""
POST HOC, after the look at phrase_runs.py (no registration, no verdict): is the agreement of the adjustments at two
places of the same run of stems on different pages what the seam on BOTH sides gives? phrase_runs.py found each
component alone at the level of one seam null: the prefix under null s (the stem before held), the runs of `e` and
the ending under null n (the stem after held), while the whole adjustment stood over each of them.

Measure   phrase_common.agreement: `positions` and `phrases` of the whole adjustment, pairs of places on different
          pages; stem N4 and N3, runs of 2 and 3 stems.
Nulls     by the same code:
            x   split: the prefix dealt among the words of the same stem and the same stem before within the page,
                and (runs of e, ending) together dealt among the words of the same stem and the same stem after
                within the page, the two dealings independent
            sn  the whole adjustment dealt among the words of the same stem, the same stem before and the same stem
                after within the page (few words can move)
Control   planted texts on the words, stems and shape of B hand 2, measured BEFORE the manuscript in this run: H1
          drawn (silent), `copied` (a share of the places of repeated runs of 3 copied from another page) and H2
          chunk (both must stay visible over the nulls, else a silence of the manuscript says nothing).
Merged    what the level merges (stem_common); the first reading of a word.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_split.py
"""

from __future__ import annotations

import random
import dataclasses

import numpy as np

import edit_common as edit
import phrase_common as phrases
from box import sources
from analysis.stranka import bifolio_page_memory

SEED = 120405
UNITS = {"B hands 2 and 3": ("B", "23"), "B hand 2": ("B", "2"), "B hand 3": ("B", "3"), "A hand 1": ("A", "1")}
PLANT_UNIT = "B hand 2"
LENGTHS = (2, 3)
NULLS = ("x", "sn")
DRAWS = 500
PLANT_DRAWS = 200
PLANTS = 10
COPIED = (0.1, 0.2)
SEEN = 0.01
SHOWN_SCOPES = ("other pages", "same quire other page", "other quires")


def main() -> None:
    texts = {name: sources.pages(language=language, hands=hands) for name, (language, hands) in UNITS.items()}
    shape = edit.manuscript_corpus(PLANT_UNIT, texts[PLANT_UNIT])
    latin = [
        text
        for text in sources.corpora.texts("latin")
        if len(next(sources.corpora.words("latin", only=text.name))) >= len(shape.tokens)
    ][:PLANTS]
    print(sources.banner(*texts.values(), *(text.source for text in latin)))
    print(
        "POST HOC (after the look at phrase_runs.py; no registration, no verdict). Nulls: x = the prefix dealt with"
        " the stem before held and (runs of e, ending) dealt with the stem after held, independently; sn = the whole"
        " adjustment dealt with both neighbouring stems held. p = (1 + nulls >= value) / (1 + draws)."
    )
    quire_of = {page: place.quire for page, place in bifolio_page_memory.bind().items()}
    rng = np.random.default_rng(SEED)
    plants_part(shape, latin, quire_of, rng)
    for name, text in texts.items():
        corpus = edit.manuscript_corpus(name, text)
        for level in phrases.LEVELS:
            unit = phrases.unit_of(corpus, level, quire_of)
            print(f"\nUNIT {name}, stem {level}: {len(unit.stem)} words; {DRAWS} draws a null")
            for length in LENGTHS:
                print(unit_lines(unit, length, rng))


def plants_part(shape: edit.Corpus, latin: list, quire_of: dict, rng: np.random.Generator) -> None:
    print(
        f"\nPLANTS on the words, stems and shape of {PLANT_UNIT}, stem N4, {PLANTS} texts each, {PLANT_DRAWS} draws a"
        f" null; seen = positions over the null at p <= {SEEN}"
    )
    hand = phrases.unit_of(shape, "N4", quire_of)
    runs = phrases.runs_of(hand, 3)
    kinds: dict[str, list[phrases.Unit]] = {"H1 drawn": [], "H2 chunk": [], **{f"copied 3 at {s}": [] for s in COPIED}}
    for k, text in enumerate(latin):
        draws = random.Random(SEED * 1000 + k)
        base = phrases.redrawn(f"H1 drawn {k}", shape, shape, 1.0, draws)
        kinds["H1 drawn"].append(phrases.unit_of(base, "N4", quire_of))
        for share in COPIED:
            copy = phrases.copied(f"copied {share} {k}", base, hand, runs, share, draws)
            kinds[f"copied 3 at {share}"].append(phrases.unit_of(copy, "N4", quire_of))
        pieces = phrases.pieces_of(next(sources.corpora.words("latin", only=text.name)), "chunk")
        written = phrases.encoded(f"H2 chunk {text.name}", pieces, shape)
        plant = phrases.redrawn(written.name, written, shape, phrases.ERRORS, draws)
        kinds["H2 chunk"].append(phrases.unit_of(plant, "N4", quire_of))
    for kind, units in kinds.items():
        for length in LENGTHS:
            found = [measured(unit, phrases.runs_of(unit, length), PLANT_DRAWS, rng) for unit in units]
            cells = []
            for null in NULLS:
                seen = sum(one[null][2][0, 0] <= SEEN for one in found)
                gain = np.median([one["value"][0, 0] - one[null][0][0, 0] for one in found])
                share = np.median([one[null][3] for one in found])
                cells.append(
                    f"null {null}: seen {seen} of {len(found)}, median excess {gain:+.4f}, movable {share:.2f}"
                )
            print(f"  {kind:16} runs of {length}: " + "; ".join(cells), flush=True)


def measured(unit: phrases.Unit, runs: phrases.Runs, draws: int, rng: np.random.Generator) -> dict:
    """
    The agreement of a unit and per null (its mean, its sd, the p of the value, the share of positions that can move).

    Returns:
        `value` = [scope][measure]; per null a tuple of three such arrays and the movable share.
    """
    value = phrases.agreement(unit, runs)[:, 0, :]
    before, after = phrases.null_groups(unit, "s"), phrases.null_groups(unit, "n")
    both = phrases.compact_columns(np.stack([before, after], axis=1))
    out: dict = {"value": value}
    for null in NULLS:
        found = np.array(
            [phrases.agreement(dealt_unit(unit, null, before, after, both, rng), runs)[:, 0, :] for _ in range(draws)]
        )
        p = (1 + (found >= value).sum(axis=0)) / (1 + draws)
        share = (
            phrases.movable(both, runs)
            if null == "sn"
            else min(phrases.movable(before, runs), phrases.movable(after, runs))
        )
        out[null] = (found.mean(axis=0), found.std(axis=0, ddof=1), np.where(np.isnan(value), np.nan, p), share)
    return out


def dealt_unit(
    unit: phrases.Unit, null: str, before: np.ndarray, after: np.ndarray, both: np.ndarray, rng: np.random.Generator
) -> phrases.Unit:
    """The unit with its adjustments dealt by null x or sn (module, Nulls)."""
    if null == "sn":
        return dataclasses.replace(unit, adj=unit.adj[phrases.dealt(both, rng)])

    front, back = phrases.dealt(before, rng), phrases.dealt(after, rng)
    return dataclasses.replace(unit, adj=np.column_stack([unit.adj[front, 0], unit.adj[back, 1], unit.adj[back, 2]]))


def unit_lines(unit: phrases.Unit, length: int, rng: np.random.Generator) -> str:
    runs = phrases.runs_of(unit, length)
    pairs = phrases.scope_pairs(runs)
    found = measured(unit, runs, DRAWS, rng)
    lines = [
        f"  runs of {length}: movable x {found['x'][3]:.2f} (the smaller of its two dealings), sn {found['sn'][3]:.2f}"
    ]
    for scope in SHOWN_SCOPES:
        s = phrases.SCOPES.index(scope)
        for m, name in enumerate(phrases.MEASURES):
            cells = [
                f"{null} {found[null][0][s, m]:.4f} (sd {found[null][1][s, m]:.4f}, p {found[null][2][s, m]:.3f})"
                for null in NULLS
            ]
            lines.append(
                f"    {scope:22} {pairs[scope]:>6} pairs  {name:9} {found['value'][s, m]:.4f}   nulls: "
                + ", ".join(cells)
            )
    return "\n".join(lines)


if __name__ == "__main__":
    main()
