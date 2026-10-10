"""
Three small things left over from the check of the proposal 'lepidlo'.

1  The count on the lines of the leaf f66r that RemoteFox has transcribed so far (the pack, 13 lines), in his
   reading and in the project's reading of the same lines, each with the words in shuffled order.
2  Step 1 of the proposal, 'take off the paragraph letter': where the project's own layer 'letters' takes a
   sign off the first word of a line of the leaf, next to where the proposal did (only at the two 'pdaiin').
3  The planted control of rest_checks.py B drawn DRAWS times, to see how far one draw moves.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > more_run.txt
"""

from __future__ import annotations

import own
import json
import corpus
import random
import own_rest
import statistics
from pathlib import Path
from controls import seen
from controls import told
from controls import count
from rest_checks import rewritten
from rest_checks import rest_adds

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
SHUFFLES = 2000
DRAWS = 6
SHARES = (0.0, 0.05, 0.1, 0.15, 0.25)
SEED = 20261011
HANDS = ("1", "2", "3")


def main() -> None:
    rng = random.Random(SEED)
    table = own.seam_table()
    cells = lambda end, first: own.named_by_cells(table, end, first)
    pack = json.loads(PACK.read_text())

    print("########## 1. the lines of the leaf RemoteFox has transcribed")
    his = [[word for column in line["columns"] for word in column] for block in pack["leaf_remotefox"] for line in block["lines"]]
    ours = [line["words"] for block in pack["leaf_project"] for line in block["lines"]][: len(his)]
    for name, reading in (("RemoteFox", his), ("project, the same lines", ours)):
        features = [[seen(word) for word in line] for line in reading]
        real = count(cells, features)
        dealt = [count(cells, [rng.sample(line, len(line)) for line in features])[0] for _ in range(SHUFFLES)]
        print(f"   {name:24} lines {len(reading)} words {sum(len(line) for line in reading)} | {told(real)} | shuffled {statistics.mean(dealt):.1f} (sd {statistics.pstdev(dealt):.1f}), at least the real in {sum(one >= real[0] for one in dealt)} of {SHUFFLES}")

    print("\n########## 2. the first word of every line of the leaf: as written, and with the sign the layer 'letters' takes off")
    taken = 0
    for paragraph in corpus.paragraph_tokens(hands="5", pages=frozenset({"f66r"})):
        for line in paragraph:
            token = line[0]
            off = token.written != token.stem
            taken += off
            print(f"   {token.locus:6} {'opens a paragraph' if token.opens else '':18} written {token.written:12} stem {token.stem:12} letter {token.letter:3} {'<- a sign taken off' if off else ''}")
    print(f"   lines where the layer takes a sign off: {taken}; the proposal takes one off at f66r.50 only (and at f86v5.7)")

    print(f"\n########## 3. the planted control {DRAWS} times: bits the rest adds to the guess of its start (mean, lowest, highest)")
    print(f"   {'hand':5} | {'as it is':>8} | " + " | ".join(f"{'glue only' if not share else f'{share:.0%} of words own start':>26}" for share in SHARES))
    for hand in HANDS:
        halves = own_rest.page_halves(hand)
        cells_ = []
        for share in SHARES:
            values = [rest_adds(rewritten(halves, share, rng)) for _ in range(DRAWS)]
            cells_.append(f"{statistics.mean(values):+.3f} ({min(values):+.3f} to {max(values):+.3f})")
        print(f"   {hand:5} | {rest_adds(halves):+8.3f} | " + " | ".join(f"{cell:>26}" for cell in cells_))


if __name__ == "__main__":
    main()
