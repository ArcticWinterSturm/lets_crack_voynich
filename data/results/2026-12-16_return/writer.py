"""Turn both discs to a real folded Latin letter, leave one there, return the other."""

from __future__ import annotations

import argparse
from itertools import islice
from pathlib import Path
import numpy as np
from box import sources
from box.plaintext import latin17
from dial import N, Reader, save
from pairs import Panel


def output_table() -> dict:
    reader = Reader()

    def choose(inventory: dict, i: int):
        return max(
            (w for (w, omit), m in inventory.items() if not omit and m >> i & 1 and w.isalpha()),
            key=lambda w: (len(w), w),
            default="",
        )

    a = [choose(reader.head, i) for i in range(N)]
    b = [choose(reader.tail, i) for i in range(N)]
    return {(i, j): x + y for i, x in enumerate(a) for j, y in enumerate(b) if x and y}


def emit(letters: list, table: dict, outer: bool, home: int, state: int, rng: np.random.Generator) -> tuple:
    steps = []
    for letter in letters:
        for copy in rng.permutation(4):
            p = letter + 17 * int(copy)
            j = (state + p - home) % N
            w = table.get((p, j) if outer else (j, p))
            if w:
                steps.append(
                    dict(letter=latin17.LETTERS17[letter], before=state + 1, selected=p + 1, after=j + 1, word=w)
                )
                state = j
                break
        else:
            return steps, False
    return steps, True


def holes(reader: Reader, table: dict, home: int) -> list:
    missing = []
    for s in range(N):
        for k in range(17):
            if not any(
                ((p, (s + p - home) % N) if reader.outer else ((s + p - home) % N, p)) in table for p in range(k, N, 17)
            ):
                missing.append((s + 1, latin17.LETTERS17[k]))
    return missing


def main(root: Path) -> None:
    source = sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
    letters = list(islice((k for seq in source for word in seq for k in latin17.fold(word)), 1200))
    assert len(letters) == 1200
    table = output_table()
    results, traces = [], []
    for outer in (True, False):
        reader = Reader(True, outer)
        for h in (0, 18, 51):
            rng = np.random.default_rng(8555)
            name = "outer" if outer else "inner"
            tag = dict(returns=name, home=h + 1)
            starts = holes(reader, table, h)
            blocks = []
            failed = 0
            for i in range(200):
                plain = letters[6 * i : 6 * i + 6]
                steps, ok = emit(plain, table, outer, h, int(rng.integers(N)), rng)
                for k, step in enumerate(steps):
                    traces.append(dict(**tag, run=i, complete=int(ok), index=k + 1, **step))
                if not ok:
                    failed += 1
                    continue
                words = [step["word"] for step in steps]
                for k in range(4):
                    assert reader.triple(*words[k : k + 3]) >> h & 1
                blocks.append([dict(word=w, fold=i % 5) for w in words])
            test = Panel(blocks, reader)
            real, null = test.simulate(19)
            assert test.counts[h] == len(test.pair)
            winners = np.flatnonzero(test.counts == test.counts.max()) + 1
            results.append(
                dict(
                    **tag,
                    missing=len(starts),
                    examples=" ".join(f"{i}/{x}" for i, x in starts[:6]) or "-",
                    complete=len(blocks),
                    stopped=failed,
                    n_pairs=len(test.pair),
                    held=real["held"],
                    best=" ".join(map(str, winners)),
                    shuffled=round(np.mean([r["held"] for r in null]), 3),
                )
            )
    save(root / "writers.tsv", results)
    save(root / "planted.tsv", traces)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
