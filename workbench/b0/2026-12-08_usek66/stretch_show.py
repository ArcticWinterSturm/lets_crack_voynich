"""
What the key of a registered cell of stretch_gate.py writes on f66r over the blocks `rary | sals | qor` (lines 50 to
56, the HELD-OUT page) and on f57r over the edge of its paragraphs (lines 5 and 6, a LEARNING page: the key was
searched on it), beside one draw of the null `line` and beside the plant of the same cell on the same lines.

Question  none of its own: the key found for a cell, shown word by word.
Measure   per line the words, the place of every anchor, what the reader takes from the word, the letter of the
          reader's key, the solver's letter for it and the letter under the key of draw 0 of the null `line`; under
          it the plant: the words it stands in on that line, the letters its key reads and the solver's letters.
          Letters are classes, not a claim that `a` is a.
Null      draw 0 of `line` of the cell, searched anew.
Control   the plant of the same cell, read by the same code.
Merged    what spoj_common says. The words of the margin of f66r (`rary`, `sals`, `qor`) are not in the lines: the
          readers read the text of the paragraphs.

Families  C, R (the ring named by the edit), B, A, S of I428 and their families beside; the section reader of I423
          (per line also the section, its sign word, whether it is learning or held out, and its setting: the shift
          or the table); the grouped edits of I421 (per line the digit of every word and the letter of every
          group at its first word). The search is the gate's (seed 1).

Run from data/ (X as in stretch_gate.py; after the manuscript was run by the registration):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_show.py --family R --only "ring by e rule tall" > results/2026-12-08_f66r_stretch_all_readers/show_R_e_tall_run.txt
"""

from __future__ import annotations

import argparse

import numpy as np

import spoj_run
import grouped_run
import spoj_show
import section_run
import section_show
import spoj_more_run
import spoj_more_show
import spoj_more as more
import spoj_common as spoj
import stretch_gate as gate
import stretch_units as units
import staged_common as staged
import section_common as section
import stretch_families as families
from box import sources
from box.battery import models
from box.battery import decrypt
from box.control import streams
from box.plaintext import folded17

SHOWN = (*(f"f66r.{number}" for number in range(50, 57)), "f57r.5", "f57r.6")
BLOCKS = {"f66r.50": "block rary", "f66r.52": "block sals", "f66r.54": "block qor", "f57r.6": "second paragraph"}
FIRST_RUN = ("B", "C")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--family", choices=tuple(families.FAMILIES), required=True)
    parser.add_argument("--split", choices=units.SPLITS, default=gate.MAIN)
    parser.add_argument("--only", default="", help="the registered cell whose name holds this text")
    args = parser.parse_args()
    print(sources.banner([sources.page(name)[0] for name in ("f57r", "f66r", "f88v")]))
    registered = gate.registered(args.family, args.split)["manuscript"]
    for name in registered:
        if args.only in name and args.family == "grouped":
            show_groups(name, units.unit_of(args.split))
        elif args.only in name and args.family.startswith("section"):
            show_sections(args.family, name, units.unit_of(args.split))
        elif args.only in name:
            show(args.family, name, units.unit_of(args.split))


def show(family: str, name: str, unit: str) -> None:
    """The lines of SHOWN under the key of the manuscript cell, the key of one draw of `line`, and the plant."""
    plant_cell = gate.cells_of(family, unit)[name]
    cell = families.FAMILIES[family].manuscript(plant_cell)
    unit = cell.unit
    first = family[0] in FIRST_RUN
    family = family[0]
    run = spoj_run if first else spoj_more_run
    reader = spoj if first else more
    views = spoj_run.views_of(unit)
    model = spoj_run.model_of(cell)
    held = units.NAMES[unit][1::2]
    with staged.searching(families.SEARCH, 1):
        text, _ = run.text_of(cell)
        found = reader.read(text, cell.axis, views, model, streams.np_rng(spoj.SEED, cell.name, "text"))
        null = reader.null_read(
            text, cell.axis, "line", views, model,
            streams.np_rng(spoj.SEED, cell.name, "line", 0), streams.np_rng(spoj.SEED, cell.name, "line", 0, "search"),
        )  # fmt: skip
        planted, _ = run.text_of(plant_cell)
        plant_found = reader.read(planted, cell.axis, views, model, streams.np_rng(spoj.SEED, plant_cell.name, "text"))
    judged, plant_judged = spoj.judged(found), spoj.judged(plant_found)
    latin = decrypt.solve(spoj.anchor.reading_of(found.letters), shifts=False).mapping
    plant_latin = decrypt.solve(spoj.anchor.reading_of(plant_found.letters), shifts=False).mapping
    print(f"\ncell: {cell.name}")
    print(
        f"held out: {', '.join(held)}; C {judged.c:.3f} E {judged.e:.3f}; the plant of the cell C {plant_judged.c:.3f} E {plant_judged.e:.3f}"
    )
    if "table" in found.found:
        print(f"found: ring by {cell.axis.part} {found.found['table']}, quarter {found.found['quarter'] + 1}")
    print("the solver's letter for each letter of the reader: " + " ".join(
        f"{mine}>{models.LATIN[int(latin[at])]}" for at, mine in enumerate(folded17.LETTERS)
    ))  # fmt: skip
    print(f"what the solver writes from the held-out page (first 240 letters): {judged.latin[:240]}")
    print(f"the same from the plant: {plant_judged.latin[:240]}")

    under = spoj_show.letters_under if first or family == "R" else spoj_more_show.letters_under
    shown = spoj_show.shown if first or family == "R" else spoj_more_show.shown
    axis = more.ring_axis(cell.axis) if family == "R" else cell.axis
    lines = {text.loci[line[0]]: line for line in spoj_show.lines_of(text, SHOWN, None, 0)}
    theirs, _ = under(planted, axis, views, plant_found.found)
    for locus in SHOWN:
        line = lines[locus]
        side = "HELD OUT" if locus.split(".")[0] in held else "a learning page: read with the key searched on it"
        print(f"\n== {locus} ({side}){' | ' + BLOCKS[locus] + ' begins' if locus in BLOCKS else ''}")
        shown(text, axis, views, found, null, latin, [line])
        print("  plant words:  " + " ".join(planted.written[at] for at in line))
        print("  plant key:    " + "".join(spoj_show.letter(theirs[at]) for at in line if theirs[at] != spoj_show.IDLE))
        print(
            "  plant solver: "
            + "".join(spoj_show.solved(theirs[at], plant_latin) for at in line if theirs[at] != spoj_show.IDLE)
        )


def show_sections(family: str, name: str, unit: str) -> None:
    """The lines of SHOWN under the key and the settings of a cell of the section reader, the null, the plant."""
    plant_cell = gate.cells_of(family, unit)[name]
    cell = families.FAMILIES[family].manuscript(plant_cell)
    axis, setting = cell.axis, cell.setting
    model = section.latin_model("latin")
    with staged.searching(families.SEARCH, 1):
        cut, _ = section_run.text_of(cell)
        found = section.read(cut, axis, setting, model, streams.np_rng(section.SEED, cell.name, "text"))
        null_cut = section.null_cut(cut, "line", cell.grain, streams.np_rng(section.SEED, cell.name, "line", 0))
        null = section.read(
            null_cut, axis, setting, model, streams.np_rng(section.SEED, cell.name, "line", 0, "search")
        )
        planted, _ = section_run.text_of(plant_cell)
        plant_found = section.read(planted, axis, setting, model, streams.np_rng(section.SEED, plant_cell.name, "text"))
    judged, plant_judged = section_run.anchor.judged(found), section_run.anchor.judged(plant_found)
    letters = section_show.all_letters(cut, axis, found)
    null_letters = section_show.all_letters(null_cut, axis, null)
    plant_letters = section_show.all_letters(planted, axis, plant_found)
    names, plant_names = section_show.solver_names(found), section_show.solver_names(plant_found)
    settings = section.setting_of(found.state, setting)
    print(f"\ncell: {cell.name}")
    print(
        f"held out: f66r; C {judged.c:.3f} E {judged.e:.3f}; the plant of the cell C {plant_judged.c:.3f} E {plant_judged.e:.3f}"
    )
    signs = " ".join(f"{''.join(one.sign)}:{value}" for one, value in zip(cut.sections, settings))
    print(
        f"the setting of every section (its sign word : its {'shift' if setting.kind in section.SHIFTED else 'table'}): {signs}"
    )
    print(f"what the solver writes from the held-out page (first 240 letters): {judged.latin[:240]}")
    print(f"the same from the plant: {plant_judged.latin[:240]}")

    loci = units.section_loci(cell.unit)
    lines = [line for page in cut.text.pages for line in page]
    plant_lines = [line for page in planted.text.pages for line in page]
    starts = np.cumsum([0, *map(len, lines)])
    of_word, learning = cut.of_word(), cut.learning()
    unfold = folded17.LETTERS
    for locus in SHOWN:
        at = loci.index(locus)
        span = range(starts[at], starts[at + 1])
        number = int(of_word[span[0]])
        side = "a learning page: read with the key searched on it" if learning[number] else "HELD OUT"
        begins = " | " + BLOCKS[locus] + " begins" if locus in BLOCKS else ""
        print(
            f"\n== {locus} ({side}){begins} | section {number}, sign word {''.join(cut.sections[number].sign)}, setting {settings[number]}"
        )
        print(f"    {'stem+adjustment':<38}key  solver  null")
        for word in span:
            stem, adjustment = lines[at][word - span[0]]
            edit = f"{adjustment.prefix or '-'}/e{sum(adjustment.e_runs) or '-'}/{adjustment.ending or '-'}"
            mine = unfold[letters[word]] if letters[word] >= 0 else "."
            other = unfold[null_letters[word]] if null_letters[word] >= 0 else "."
            print(f"    {''.join(stem) + '+' + edit:<38}{mine:<5}{names.get(int(letters[word]), '.'):<8}{other}")
        print("  key:    " + "".join(unfold[letters[word]] if letters[word] >= 0 else "." for word in span))
        print("  solver: " + "".join(names.get(int(letters[word]), ".") for word in span))
        print("  null:   " + "".join(unfold[null_letters[word]] if null_letters[word] >= 0 else "." for word in span))
        print("  plant words:  " + " ".join("".join(stem) for stem, _ in plant_lines[at]))
        print(
            "  plant key:    "
            + "".join(unfold[plant_letters[word]] if plant_letters[word] >= 0 else "." for word in span)
        )
        print("  plant solver: " + "".join(plant_names.get(int(plant_letters[word]), ".") for word in span))


def group_letters(
    text: grouped_run.Text, cell: grouped_run.Cell, found: grouped_run.Read
) -> tuple[np.ndarray, np.ndarray]:
    """Per word its digit, and the letter of its group at the first word of the group (IDLE elsewhere, -1 unseen)."""
    view = grouped_run.hand_views(cell.hand)[cell.view]
    digits = view.digits(text.edits)
    weights = view.states ** np.arange(view.k - 1, -1, -1)
    seen = np.zeros(view.size, dtype=bool)
    letters = np.full(len(text), spoj_show.IDLE, dtype=np.int64)
    groups = []
    for number, segments in enumerate(text.segments(cell.reset)):
        for segment in segments:
            for group in grouped_run.grouped_words(segment[found.phase :], view.k):
                symbol = int(digits[group] @ weights)
                groups.append((group[0], symbol))
                seen[symbol] |= number % 2 == 0
    for at, symbol in groups:
        letters[at] = found.key[symbol] if seen[symbol] else -1
    return digits, letters


def show_groups(name: str, unit: str) -> None:
    """The lines of SHOWN under the key of a cell of the grouped edits, the null `line`, the plant."""
    plant_cell = gate.cells_of("grouped", unit)[name]
    cell = families.FAMILIES["grouped"].manuscript(plant_cell)
    model = families.readers.homofon_model(cell)
    text, _, view = families.grouped_text_of(cell)
    planted, _, _ = families.grouped_text_of(plant_cell)
    with staged.searching(families.SEARCH, 1):
        found = grouped_run.read(text, view, cell.reset, model, streams.np_rng(grouped_run.SEED, cell.name, "text"))
        null_text = grouped_run.null_text(text, "line", streams.np_rng(grouped_run.SEED, cell.name, "line", 0))
        null = grouped_run.read(
            null_text, view, cell.reset, model, streams.np_rng(grouped_run.SEED, cell.name, "line", 0, "search")
        )
        plant_found = grouped_run.read(
            planted, view, plant_cell.reset, model, streams.np_rng(grouped_run.SEED, plant_cell.name, "text")
        )
    (c, e, wrote), (plant_c, plant_e, plant_wrote) = grouped_run.judged(found), grouped_run.judged(plant_found)

    def mapping(read: grouped_run.Read) -> np.ndarray:
        reading = decrypt.Reading([[(int(letter),) for letter in page] for page in read.letters if len(page)])
        return decrypt.solve(reading, shifts=False).mapping

    latin, plant_latin = mapping(found), mapping(plant_found)
    digits, letters = group_letters(text, cell, found)
    _, null_letters = group_letters(null_text, cell, null)
    _, plant_letters = group_letters(planted, plant_cell, plant_found)
    print(f"\ncell: {cell.name} (the plant: {plant_cell.name})")
    print(f"view: {view.rule()}; groups of {view.k} words, phase {found.phase}, reset by {cell.reset}")
    print(f"held out: f66r; C {c:.3f} E {e:.3f}; the plant of the cell C {plant_c:.3f} E {plant_e:.3f}")
    print(f"what the solver writes from the held-out page (first 240 letters): {wrote[:240]}")
    print(f"the same from the plant: {plant_wrote[:240]}")
    held = units.NAMES[unit][1::2]
    for locus in SHOWN:
        line = [at for at in range(len(text)) if text.loci[at] == locus]
        side = "HELD OUT" if locus.split(".")[0] in held else "a learning page: read with the key searched on it"
        print(f"\n== {locus} ({side}){' | ' + BLOCKS[locus] + ' begins' if locus in BLOCKS else ''}")
        print("  words:   " + " ".join(text.written[at] for at in line))
        print("  edits:   " + " ".join(str(text.edits[at]) for at in line))
        print("  digits:  " + " ".join(str(digits[at]) for at in line))
        print("  key:    " + "".join(spoj_show.letter(letters[at]) for at in line if letters[at] != spoj_show.IDLE))
        print(
            "  solver: " + "".join(spoj_show.solved(letters[at], latin) for at in line if letters[at] != spoj_show.IDLE)
        )
        print(
            "  null:   "
            + "".join(spoj_show.letter(null_letters[at]) for at in line if null_letters[at] != spoj_show.IDLE)
        )
        print("  plant edits:  " + " ".join(str(planted.edits[at]) for at in line))
        print(
            "  plant key:    "
            + "".join(spoj_show.letter(plant_letters[at]) for at in line if plant_letters[at] != spoj_show.IDLE)
        )
        print(
            "  plant solver: "
            + "".join(
                spoj_show.solved(plant_letters[at], plant_latin) for at in line if plant_letters[at] != spoj_show.IDLE
            )
        )


if __name__ == "__main__":
    main()
