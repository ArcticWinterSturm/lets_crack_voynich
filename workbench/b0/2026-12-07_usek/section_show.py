"""
The reader with a setting per section on real lines: what it makes of the words of chosen loci, with the setting
each section got.

Question  what do the lines read as, word by word, under the key and the settings the reader found?
Measure   none; a show. Per word: the stem and the adjustment, the setting of its section (the shift, or the mode),
          the letter by the reader's key, the letter after the battery's solver renamed the seventeen (the pairing
          is taken from the held-out words, where the solver ran, and laid on the learning words too).
Null      one draw of the null `sections` read by the same code, beside, as letters of its own key.
Control   none here; section_run.py has the planted texts.
Merged    nothing (section_common, Merged).

The letters are classes, not a claim that `a` is a. `*` marks a line of a held-out section, `|` a new section.
Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva:../workbench/b0/2026-12-07_usek"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_show.py --unit special --pages 3 --kind shift --loci f57r.1-f57r.6 f66r.50-f66r.55
"""

from __future__ import annotations

import argparse
import collections

import numpy as np

import section_run
import anchor_common as anchor
import section_common as section
from box import sources
from box.control import streams
from box.battery import decrypt
from box.plaintext import folded17


def loci_of(unit: str, pages: int) -> list[str]:
    """The locus of every line of the unit that has a read word, in reading order."""
    out = []
    for name in section.UNITS[unit][:pages]:
        out += [line[0].locus for line in sources.page(name)[0].lines() if any(word.readings()[0] for word in line)]
    return out


def all_letters(cut: section.Cut, axis: anchor.Axis, found: section.Read) -> np.ndarray:
    """Every word of the text, learning and held out, read with the found table and settings."""
    words = section.Words(cut, axis, None)
    every = np.arange(len(words.labels))
    sections = words.of_word[every]
    return words.letters(every, found.table, found.state.shift[sections], found.state.mode[sections])


def solver_names(found: section.Read) -> dict[int, str]:
    """The letter the battery's solver gave every letter of the reader's key, by its held-out words."""
    reading = anchor.reading_of(found.letters)
    if reading.letters() < 3:
        return {}
    solution = decrypt.solve(reading, shifts=False)
    named = [letter for part in solution.text(reading) for letter in part]
    mine = [int(letter) for run in found.letters if (run >= 0).any() for letter in run]
    votes: dict[int, collections.Counter] = {}
    for key, name in zip(mine, named):
        if key >= 0 and name:
            votes.setdefault(key, collections.Counter())[name] += 1
    return {key: counted.most_common(1)[0][0] for key, counted in votes.items()}


def wanted(loci: list[str], spans: list[str]) -> list[int]:
    out = []
    for span in spans:
        first, _, last = span.partition("-")
        low, high = loci.index(first), loci.index(last or first)
        out += range(low, high + 1)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--unit", default="special")
    parser.add_argument("--pages", type=int, default=3)
    parser.add_argument("--kind", default="shift")
    parser.add_argument("--grain", default="paragraph")
    parser.add_argument("--modes", type=int, default=1)
    parser.add_argument("--sign", default="")
    parser.add_argument("--delta", default="sum")
    parser.add_argument("--anchor", default="tall")
    parser.add_argument("--loci", nargs="+", required=True)
    args = parser.parse_args()

    axis = anchor.Axis(args.delta, "near", False, args.anchor)
    setting = section.Setting(args.kind, args.grain, args.modes, args.sign)
    cell = section_run.Cell(args.unit, args.pages, axis, setting)
    cut, _ = section_run.text_of(cell)
    model = section.latin_model("latin")
    print(sources.banner(sources.pages(language="B")))
    print(f"{cell.name}: key and settings searched as section_run.py does (same seed), one draw of `sections` beside")

    found = section.read(cut, axis, setting, model, streams.np_rng(section.SEED, cell.name, "text"))
    null_cut = section.null_cut(cut, "sections", cell.grain, streams.np_rng(section.SEED, cell.name, "sections", 0))
    null = section.read(
        null_cut, axis, setting, model, streams.np_rng(section.SEED, cell.name, "sections", 0, "search")
    )
    letters, null_letters = all_letters(cut, axis, found), all_letters(null_cut, axis, null)
    names = solver_names(found)
    together = section.held_together(found.state, cut, setting)
    settings = section.setting_of(found.state, setting)
    print(f"settings of the sections in reading order: {' '.join(map(str, settings))}")
    print(
        f"distinct {together['distinct']}, neighbours of a page with the same setting {together['same_next']}, by chance {together['by_chance']}"
    )

    loci = loci_of(args.unit, args.pages)
    lines = [line for page in cut.text.pages for line in page]
    starts = np.cumsum([0, *map(len, lines)])
    of_word, learning = cut.of_word(), cut.learning()
    first_of = np.cumsum([0, *(s.size for s in cut.sections)])
    unfold = folded17.LETTERS
    for at in wanted(loci, args.loci):
        span = range(starts[at], starts[at + 1])
        number = int(of_word[span[0]])
        mark = "*" if not learning[number] else " "
        new = "|" if span[0] == first_of[number] else " "
        sign = "".join(cut.sections[number].sign)
        print(f"\n{loci[at]} {mark}{new} section {number} (sign word {sign}) setting {settings[number]}")
        print(f"    {'word':<14}{'stem':<10}{'adjustment':<14}key  solver  null")
        key, solved, beside = [], [], []
        for word in span:
            stem, adjustment = lines[at][word - span[0]]
            shown = f"{adjustment.prefix or '-'}/e{sum(adjustment.e_runs) or '-'}/{adjustment.ending or '-'}"
            mine = unfold[letters[word]] if letters[word] >= 0 else "."
            name = names.get(int(letters[word]), ".")
            other = unfold[null_letters[word]] if null_letters[word] >= 0 else "."
            key.append(mine)
            solved.append(name)
            beside.append(other)
            written = "".join(stem) + "+" + shown
            print(f"    {written:<38}{mine:<5}{name:<8}{other}")
        print(f"    key: {''.join(key)}   solver: {''.join(solved)}   null (its own words there): {''.join(beside)}")


if __name__ == "__main__":
    main()
