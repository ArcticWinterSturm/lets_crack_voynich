"""
One more family of stretch_gate.py, added after its first registrations and kept in a file of its own so that the
registered files stay as they are: the ring reader (family R of spoj_more.py) with `e` NOT a sign of an anchor.

Why       spoj_more.read hands family R to spoj_common.read_ringed through ring_axis(), which drops the axis
          `variant`: under `own` / `noe` only the PLANT of R is written with the other anchor, the reader takes the
          anchor as ever. The cells of the family R-anchor with a variant are therefore the reader R again under
          another name of the cell (other draws of the nulls); only its cells on the merged text are another reading.
Family    R-noe: the nine axes of R on the units "<split> noe" and "<split> merge+noe" of stretch_units.py. Here the
          variant is in the TEXT: the stem of every word is taken without its `e` (a function put under
          spoj_text.manuscript, over the one of stretch_units), so the reader's own rule falls on the next sign of
          the row, the plant is written by the same rule, and the nulls deal among the same stems. The variant
          `own` is not here: a stem anchored on `ch` / `sh` has no ray on the wheel.
Not read  one plant of the family `section` (NOT_READ) is held as not READ by hand: the machine of the probe wrote
          its text with the key back under both seeds (0.97), the three machines that ran its gate found the key
          under seed 2 at 0.10 of the letters and the plant under `adjust` (7 / 14 of 20), and stopped; the file
          keeps the first text row, so by the rows alone the cell would never be through the gate. A plant that is
          read under both seeds on one machine of four is not READ.
Entered   importing this module enters the family into stretch_families.FAMILIES and this file into the files a
          registration prints (stretch_gate.WORKBENCH_FILES), and puts a function of this module under
          stretch_gate.judged (Not read). The registrations written without it are checked without it: run
          stretch_gate.py for them and this file for R-noe and for `section` on the first split.
Merged    what spoj_common merges, and `e` out of the stem.

Run from data/ (X as in stretch_gate.py), every command of stretch_gate.py with --families R-noe:
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_more.py table --families R-noe
"""

from __future__ import annotations

import dataclasses

import spoj_run
import spoj_text
import spoj_more as more
import stretch_gate as gate
import stretch_units as units
import stretch_families as families

FAMILY = "R-noe"
TEXTS = ("noe", "merge+noe")
BEFORE = spoj_text.manuscript
JUDGED = gate.judged
NOT_READ = {
    (
        "section",
        "f57r+f88v>f66r 3 pages | sum near anchor last bare common | sign_place by paragraph | latin | plant errors 0.0 seed 1",
    ): "the key under seed 2 came back on one machine of four",
}


def manuscript(unit: str, pages: int | None = None) -> spoj_text.Text:
    """spoj_text.manuscript; on a unit with the text variant `noe` every stem without its `e` (module, Family)."""
    text = BEFORE(unit, pages)
    if "noe" not in units.FLAGS.get(unit, ()):
        return text
    return dataclasses.replace(text, stems=tuple(tuple(sign for sign in stem if sign != "e") for stem in text.stems))


def cells(unit: str) -> list[spoj_run.Cell]:
    split, times, _ = units.parsed(unit)
    out = []
    for text in TEXTS:
        varied = units.unit_of(split, times, text)
        out += [spoj_run.Cell(varied, units.pages_of(varied), axis, True) for axis in more.axes_r()]
    return out


def judged(rows: dict, family: str, name: str, seed: int, nulls: tuple[str, ...]) -> dict:
    """stretch_gate.judged; a plant of NOT_READ is not READ whatever its rows say (module, Not read)."""
    out = JUDGED(rows, family, name, seed, nulls)
    if out and (family, name) in NOT_READ:
        out["read"] = False
    return out


spoj_text.manuscript = manuscript
gate.judged = judged
families.FAMILIES[FAMILY] = families.Family(
    FAMILY,
    "I428",
    "which ring, `e` not a sign of an anchor (the stem without its `e`), on the text as it is and merged",
    cells,
    families.exchanged_text("I428+"),
    families.exchanged_null("I428+"),
    families.spoj_nulls,
    families.not_planted,
)
gate.WORKBENCH_FILES = (*gate.WORKBENCH_FILES, "2026-12-08_usek66/stretch_more.py")

if __name__ == "__main__":
    gate.main()
