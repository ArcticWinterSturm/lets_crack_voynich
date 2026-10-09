"""
The words of the wheel of f57v in the five forms of the corpus, and the check of the rules that cut them.

Question  What are the units of the wheel (the whole, rings 1, 3 and 4, the centre) in every form of the
          corpus, when its words are cut by the rules learned on the manuscript and not on the wheel?
Measure   The units by place and form; for every written word whether it is one word of the pattern and how
          often it stands elsewhere in the book (all loci, paragraphs, labels, circles and rays).
Control   The same rules on every row of the table of the corpus but those of f57v: the careful, the loose
          and the standing cut of the stem of the row against the stored columns, and the buckets of every
          piece of writing against the stored ones. They must come out the same; the rows that do not are
          counted and shown (the rules here are learned without f57v, the stored ones with it).
Null      The rules learned with f57v against the rules learned without it, on the words of the wheel.
Merged    Nothing; the pattern and the standing cut read the word with the free variants merged.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/a_forms.py > <this folder>/a_forms_run.txt
"""

from __future__ import annotations

import corpus
import unglued
import wheel_kind as wk
from collections import Counter

SHOWN = 12


def main() -> None:
    runs = wk.wheel_runs()
    print("the words of the wheel by place, runs between marks (| ends a run)")
    for place, found in runs.items():
        if place != "wheel":
            print(f"  {place:<8}{sum(map(len, found)):>3} words in {len(found):>2} runs: " + " | ".join(" ".join("".join(word) for word in run) for run in found))
    print(f"  wheel   {sum(map(len, runs['wheel'])):>3} words, {len({word for run in runs['wheel'] for word in run})} different")

    print("\nthe units of the wheel in every form")
    for form in wk.FORMS:
        print(f"\n  {form}")
        for place in wk.PARTS + ("outside",):
            units = wk.in_form(runs[place], form)
            print(f"    {place:<8}{len(units):>3} units, in the pattern {sum(unglued.fits(wk.merged(unit)) for unit in units):>3}: " + " ".join("".join(unit) for unit in units))

    check_rules()
    with_and_without(runs["wheel"])
    words_elsewhere(runs)


def check_rules() -> None:
    found = wk.rules()
    rows = [row for row in corpus.tokens() if row.page != wk.WHEEL and row.noise != "unreadable"]
    print(f"\ncontrol: the rules learned without f57v on the {len(rows)} readable rows of the table outside f57v, against the stored columns")
    cuts = {
        "careful": (lambda word: found.cutter.careful(word), "careful_stem"),
        "loose": (lambda word: found.cutter.loose(word), "loose_stem"),
        "standing": (lambda word: wk.standing(word, found), "standing_stem"),
    }
    for form, (rule, column) in cuts.items():
        other = [(row, mine) for row in rows if (mine := " ".join("".join(part) for part in rule(wk.glyphs(row.stem)))) != getattr(row, column)]
        print(f"  {form:<9} rows that come out other than stored: {len(other)} of {len(rows)}" + "".join(f"\n      {row.page}.{row.locus} {row.stem}: stored {getattr(row, column)!r}, here {mine!r}" for row, mine in other[:SHOWN]))

    kept = [row for row in corpus.tokens() if row.page != wk.WHEEL and row.noise == "-"]
    parts = corpus.writing(kept)
    other = []
    for part in parts:
        mine = wk.glued([wk.standing(wk.glyphs(row.stem), found) for row in part], found.pieces)
        stored = [unit for row in part for unit in corpus.words_of(row, wk.FORMS["bucket"])]
        if mine != stored:
            other.append((part[0], mine, stored))
    print(f"  bucket    pieces of writing that come out other than stored: {len(other)} of {len(parts)}" + "".join(f"\n      {row.page}.{row.locus}: stored {' '.join(''.join(u) for u in stored)!r}, here {' '.join(''.join(u) for u in mine)!r}" for row, mine, stored in other[:SHOWN]))
    print(f"  pieces of the layer bucket ({len(found.pieces)}): " + " ".join(sorted("".join(piece) for piece in found.pieces)))
    print(f"  words standing alone {corpus.COMMON} times and more: {len(found.alone)}")


def with_and_without(wheel: list[list[wk.Word]]) -> None:
    print("\nnull: the words of the wheel cut by the rules learned with f57v and without it")
    without, with_wheel = wk.rules(), wk.rules(True)
    for form in wk.FORMS:
        mine, other = wk.in_form(wheel, form, without), wk.in_form(wheel, form, with_wheel)
        print(f"  {form:<9} {len(mine)} units without f57v, {len(other)} with it; the same: {mine == other}")
        if mine != other:
            print("      without: " + " ".join("".join(unit) for unit in mine))
            print("      with:    " + " ".join("".join(unit) for unit in other))
    print(f"  pieces the same: {without.pieces == with_wheel.pieces}; words standing alone the same: {without.alone == with_wheel.alone}; pieces of the careful cut the same: {without.cutter.pieces == with_wheel.cutter.pieces}")
    for label, mine, other in (("only with f57v", with_wheel.cutter, without.cutter), ("only without f57v", without.cutter, with_wheel.cutter)):
        for side, piece in sorted(mine.pieces - other.pieces):
            met = {name: cutter.met.get((side, piece), (0, 0)) for name, cutter in (("with", with_wheel.cutter), ("without", without.cutter))}
            print(f"    piece of the careful cut {label}: {side} {''.join(piece)}; glued / apart with f57v {met['with'][0]} / {met['with'][1]}, without it {met['without'][0]} / {met['without'][1]} (taken from {unglued.APART:.0%} apart)")


def words_elsewhere(runs: dict[str, list[list[wk.Word]]]) -> None:
    found = wk.book("written")
    print("\nevery written word of the wheel: in the pattern, and how often it stands elsewhere in the book as written (all loci / paragraphs / labels / circles and rays)")
    for place in ("ring 1", "ring 3", "ring 4", "centre", "outside"):
        print(f"  {place}")
        for run in runs[place]:
            for word in run:
                counts = [found.elsewhere(word, None)] + [found.elsewhere(word, None, group) for group in wk.GROUPS]
                print(f"    {''.join(word):<12}{'pattern' if unglued.fits(wk.merged(word)) else '-':<9}" + "".join(f"{count:>6}" for count in counts))

    words = [word for run in runs["wheel"] for word in run]
    seen = Counter("0" if (count := found.elsewhere(word, None)) == 0 else "1-5" if count <= 5 else "more" for word in set(words))
    print(f"\n  different words {len(set(words))}: only on the wheel {seen['0']}, elsewhere 1 to 5 times {seen['1-5']}, more often {seen['more']}")
    print(f"  written words {len(words)}: stand elsewhere {sum(found.elsewhere(word, None) > 0 for word in words)}, in the pattern {sum(unglued.fits(wk.merged(word)) for word in words)}")


if __name__ == "__main__":
    main()
