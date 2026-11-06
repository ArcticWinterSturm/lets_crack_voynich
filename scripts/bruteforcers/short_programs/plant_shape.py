"""
Does a plant of practical.py / null_power.py write a letter as a piece of 1 to 10 units, as in RemoteFox's envelope?

Question  RemoteFox 6 Nov 2026: "šifra neobsahuje výplň ... písmeno expanduje náhodně na 1-10 písmen". The plants write
          each plain letter as the piece the code book gives it under the paragraph's setting, the words cut to the
          page's word lengths. How long are those pieces, how many letters make a word, and how do the plant's words
          compare in length with f58r's?
Measure   per true program and draw (F = 0, no slips): the lengths in wheel units of the pieces written (per letter
          written), letters per word, units per word; the same units per word over f58r (his reading).
Null      none; a description of the plants beside the manuscript.
Control   none needed (it counts what the plant wrote).
Merges    units as the wheel's (`a` family one unit).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/plant_shape.py > results/<dir>/plant_shape_run.txt
"""

from __future__ import annotations

from collections import Counter

import numpy as np

from bruteforcers.short_programs import practical as pr

PROGRAMS = (
    "q1+next2+thread4+item",
    "q1+opposite+find4+thread1+item",
    "q1+opposite+find4+thread1+unit",
    "q1+below+bench2+sign",
)
DRAWS = (("favourable", 1), ("valid", 11))


def main() -> None:
    pr.init_worker()
    ctx = pr._WORKER["ctx"]
    manuscript = [len(word[0]) for section in ctx.sections for word in section]
    print(f"f58r: words {len(manuscript)}, units per word {describe(manuscript)}\n")
    for program in PROGRAMS:
        for draw, seed in DRAWS:
            print_plant(ctx, program, draw, seed)


def print_plant(ctx, program: str, draw: str, seed: int) -> None:
    try:
        book, made = pr.make_plant(pr.Case("shape", draw, program, seed, False))
    except ValueError as e:
        print(f"{program} {draw}: no draw ({e})\n")
        return

    pieces = written_pieces(ctx, book, made)
    letters = [len(places) for section in made.truth for places in section]
    units = [len(word[0]) for section in made.sections for word in section]
    lengths = Counter(round(x) for x in pieces)
    print(f"{program}  {draw} seed {seed}")
    print(f"  piece units per letter written: {describe(pieces)}")
    print("  share by length: " + "  ".join(f"{k}:{lengths[k] / len(pieces):.2f}" for k in sorted(lengths)))
    print(f"  letters per word: {describe(letters)}")
    print(f"  units per word:   {describe(units)}\n")


def written_pieces(ctx, book: np.ndarray, made) -> list[float]:
    """
    The units of the piece of every letter written: the pieces its cell holds under the paragraph's setting (the mean
    when the cell has several choices).
    """
    out = []
    for plains, setting in zip(made.truth, made.settings):
        for places in plains:
            for place in places:
                cell = [len(ctx.universe.pieces[int(i)]) for i in book[setting, place].reshape(-1) if i >= 0]
                out.append(float(np.mean(cell)))
    return out


def describe(values: list[int]) -> str:
    a = np.array(values, dtype=float)
    return (
        f"mean {a.mean():.2f}, median {np.median(a):.0f}, p10 {np.percentile(a, 10):.0f}, "
        f"p90 {np.percentile(a, 90):.0f}, max {a.max():.0f}"
    )


if __name__ == "__main__":
    main()
