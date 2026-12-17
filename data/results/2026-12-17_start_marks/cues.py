"""Check one or two known leading inputs under every starting position."""

from collections import defaultdict
from functools import lru_cache
from itertools import product, combinations
from labels import ROOT, Path, Compare, save, LETTERS, tables, argparse
from graph import residual, encode


def cue_cases(table, cue):
    ends = {}
    lengths = []
    for start in table:
        s = start
        word = ""
        for letter in cue:
            w, s, _, _ = table[s][letter]
            word += w
        lengths.append(len(word))
        ends[start] = (s, word)
    candidates = []
    for a, b in combinations(table, 2):
        s, u = ends[a]
        t, v = ends[b]
        if u.startswith(v) or v.startswith(u):
            x, y = residual(u, v)
            candidates.append((a, b, (s, t, x, y)))
    return lengths, candidates


def run(out):
    stats = []
    detail = []
    for i, table in tables():
        cases = {"".join(cue): cue_cases(table, cue) for n in (1, 2) for cue in product(LETTERS, repeat=n)}
        extra = {node for lengths, candidates in cases.values() for _, _, node in candidates}
        engine = Compare(table, False, extra)

        @lru_cache(None)
        def visit(node):
            s, t, x, y = node
            # Include empty payloads. Equal cue outputs already prevent
            # recovery of the start, even with no following characters.
            if node not in engine.finish:
                return None, None
            overlap, conflict = engine.visit(node)
            if not x and not y:
                overlap = ("", "")
            return overlap, conflict

        rows = []
        for cue, (lengths, candidates) in cases.items():
            ambiguous = 0
            shared = 0
            example = "-"
            for a, b, node in candidates:
                overlap, conflict = visit(node)
                if overlap is not None:
                    shared += 1
                if conflict is not None:
                    ambiguous += 1
                    if example == "-":
                        x, y = conflict
                        left = "".join(encode(table, a, cue + x))
                        assert x != y and left == "".join(encode(table, b, cue + y))
                        example = f"{a+1}/{x or '-'} {b+1}/{y or '-'} {left}"
            rows.append(
                dict(
                    cue=cue,
                    low=min(lengths),
                    high=max(lengths),
                    total=sum(lengths),
                    same_opening=sum(not x and not y for _, _, (_, _, x, y) in candidates),
                    prefix_pairs=len(candidates),
                    shared=shared,
                    ambiguous=ambiguous,
                    example=example,
                )
            )
        if i == 57:
            detail = rows
        for n in (1, 2):
            subset = [r for r in rows if len(r["cue"]) == n]
            for goal, metric in (("message", "ambiguous"), ("start", "shared")):
                wins = [r for r in subset if not r[metric]]
                best = min(wins, key=lambda r: (r["high"], r["total"], r["cue"])) if wins else None
                stats.append(
                    dict(
                        writer=i,
                        n=n,
                        goal=goal,
                        count=len(wins),
                        best=best["cue"] if best else "-",
                        low=best["low"] if best else "-",
                        high=best["high"] if best else "-",
                        total=best["total"] if best else "-",
                        minimum=min(r[metric] for r in subset),
                    )
                )
                if i == 57:
                    print(stats[-1])
    save(out / "cues.tsv", stats)
    save(out / "cue57.tsv", detail)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
