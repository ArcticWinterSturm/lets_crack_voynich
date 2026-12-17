"""Restrict single-letter commands and then all stroke ends to unit boundaries."""

import argparse
from pathlib import Path
from canon_alphabet import UNIT
from continuous import LETTERS17, ROOT, compile_graph, corpus, edges, index, match, save, strips


def limits(words):
    pos = 0
    cuts = {0}
    for w in words:
        for unit in UNIT.findall(w):
            pos += len(unit)
            cuts.add(pos)
    assert pos == sum(map(len, words))
    return cuts


def run(out):
    words = [[t["word"] for t in seq] for seq in strips(corpus("zl"))]
    ids, rows = index(["".join(seq) for seq in words])
    plain = compile_graph(ids, edges("input5", 0, "plain"))
    literal = compile_graph(ids, edges("output5", 0, "literal"))
    result = []
    for mode in ("copy", "every"):
        batch = []
        for seq, row in zip(words, rows):
            cuts = limits(seq)
            batch.append(
                [
                    [(j, k) for j, k in parts if (i in cuts and j in cuts) or (mode == "copy" and j > i + 1)]
                    for i, parts in enumerate(row)
                ]
            )
        baseline = match(plain, batch)
        if mode == "copy":
            assert sum(baseline) == 1750
        for rotation in range(17):
            graph = literal.copy()
            for k, c in enumerate(LETTERS17):
                graph[ids[c]] = literal[ids[LETTERS17[(k - rotation) % 17]]]
            accepted = match(graph, batch)
            result.append(
                dict(
                    limit=mode,
                    rotation=rotation,
                    n=len(rows),
                    baseline=sum(baseline),
                    real=sum(accepted),
                    gained=sum(a and not b for a, b in zip(accepted, baseline)),
                    lost=sum(b and not a for a, b in zip(accepted, baseline)),
                )
            )
        print(mode, result[-17], "rank", sum(r["real"] >= result[-17]["real"] for r in result[-17:]))
    save(out / "boundaries.tsv", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
