"""
How much of the 53 % of f66r's words that q3+find4+thread1+sign^1.2.34q reads line by line is just more tables? The same
program and reading (lines as sections, quick straightener) on (a) whole words dealt among the lines of the page and
(b) the units dealt among the words (reading.dealt_words: units and lengths kept, the order inside the words gone),
DRAWS each; the same for the program with one turn (12|34, wave 1's settings) beside.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/h2_null53.py 3
"""

import random
import sys

from box.sources import f66r
from vm2 import lattices
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import two_turns as tt

SPACE = "1|2|34q"
NAME = "q3+find4+thread1+sign"
DRAWS = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def words_read(ctx, book, sections, seed):
    got = sg.straighten(ctx.universe, book, rd.page_of(ctx.universe, sections), seed, **sg.QUICK)
    return 0.0 if got is None else got.read.words_read


def main():
    sections = [[lattices.chains_of(w, bench_units=True) for w in line] for line in f66r.lines("paper")]
    ctx = tt.Context.of_turned(sections, layouts=(SPACE,))
    base = st.Program("q3", ("find4", "thread1"), "sign")
    books = {"two turns": ctx.distinct(tt.TwoTurnProgram(base, SPACE)).book, "one turn": ctx.book(base)}
    rng = random.Random(11)
    for label, book in books.items():
        real = words_read(ctx, book, sections, 1)
        lines_null, atoms_null = [], []
        for d in range(DRAWS):
            flat = [w for line in sections for w in line]
            rng.shuffle(flat)
            dealt, at = [], 0
            for line in sections:
                dealt.append(flat[at : at + len(line)])
                at += len(line)
            lines_null.append(words_read(ctx, book, dealt, d + 2))
            atoms_null.append(words_read(ctx, book, [rd.dealt_words(line, rng) for line in sections], d + 2))
        print(f"{label}: f66r {real:.3f}; words dealt among lines {[round(x, 3) for x in lines_null]}; "
              f"units dealt among words {[round(x, 3) for x in atoms_null]}", flush=True)


main()
