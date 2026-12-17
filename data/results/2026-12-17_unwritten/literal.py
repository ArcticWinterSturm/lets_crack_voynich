"""Diagnose the literal-copy result using the same sample and the same contacts."""

import argparse
from continuous import ROOT, Path, LETTERS17, compile_graph, contacts, edges, index, match, sample, save, steps


def run(out):
    original, shuffle, _ = sample()
    ids, rows = index(original + shuffle)
    plain = compile_graph(ids, edges("input5", 0, "plain"))
    base = match(plain, rows)
    size = len(original)
    prior = steps(18, 0)[1]
    result = []
    for mode in ("both", "inner", "outer"):

        def rest():
            from commands import combined

            for p, j, r, code, left, right in contacts("output5", 0):
                if (left and mode != "inner") or (right and mode != "outer"):
                    yield prior[j][p], j, (LETTERS17[p % 17],)
                else:
                    yield prior[j][p], j, combined(r, j, p)

        graph = compile_graph(ids, rest())
        literal = [graph[ids[c]] if c in ids else (0, ()) for c in LETTERS17]
        # All 17 letters are in this evaluation set. No reassignment can
        # introduce a missing character transition.
        assert all(c in ids for c in LETTERS17)

        def trial(rotation, drop="-", keep="-"):
            g = graph.copy()
            for k, c in enumerate(LETTERS17):
                g[ids[c]] = literal[(k - rotation) % 17] if c != drop and keep in ("-", c) else (0, ())
            answer = match(g, rows)
            real = answer[:size]
            result.append(
                dict(
                    triggers=mode,
                    rotation=rotation,
                    drop=drop,
                    keep=keep,
                    real=sum(real),
                    shuffle=sum(answer[size:]),
                    gained=sum(a and not b for a, b in zip(real, base)),
                    lost=sum(b and not a for a, b in zip(real, base)),
                )
            )
            if not rotation and mode == "both" and drop == keep == "-":
                assert answer == match(compile_graph(ids, edges("output5", 0, "literal")), rows)

        trial(0)
        if mode == "both":
            for k in range(1, 17):
                trial(k)
            for c in LETTERS17:
                trial(0, drop=c)
            trial(0, keep="i")
    save(out / "literal.tsv", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
