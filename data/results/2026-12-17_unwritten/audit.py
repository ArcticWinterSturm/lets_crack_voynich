"""Find paths that need literal copying inside a multi-character unit."""

import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from canon_alphabet import BENCH_GALLOWS, UNIT
from continuous import ROOT, LETTERS17, compile_graph, contacts, corpus, edges, index, match, save, steps, strips
from commands import combined, parts


def family(unit):
    if unit in BENCH_GALLOWS:
        return "bench"
    if unit in ("sh", "ch"):
        return unit
    if unit.startswith("a"):
        return "aiin" if unit == "aiin" else "other_a"
    assert set(unit) == {"i"}
    return "i_run"


def trace(seq, tags, focus):
    text = "".join(t["word"] for t in seq)
    prior = steps(18, 0)[1]
    pool = defaultdict(list)
    for p, j, r, code, left, right in contacts("output5", 0):
        s = prior[j][p]
        words = combined(r, j, p) if code is None else (LETTERS17[p % 17],)
        for word in words:
            if word in text:
                pool[s].append((word, j, p, r, left, right))

    @lru_cache(None)
    def walk(i, s):
        if i == len(text):
            return []
        for word, j, p, r, left, right in pool[s]:
            if text.startswith(word, i):
                tail = walk(i + len(word), j)
                if tail is not None:
                    return [
                        dict(
                            family=focus,
                            locus=seq[0]["locus"],
                            start_word=seq[0]["position"],
                            strip=" ".join(t["word"] for t in seq),
                            first_char=i + 1,
                            start=s + 1,
                            input=p + 1,
                            outer=j + 1,
                            inner_ring=r,
                            copy=("both" if left and right else "outer" if left else "inner" if right else "-"),
                            emitted=word,
                            partial_unit=tags[i] if left or right else "-",
                        )
                    ] + tail
        return None

    for s in range(68):
        result = walk(0, s)
        if result:
            assert any(row["partial_unit"] == focus for row in result)
            return result
    raise AssertionError(text)


def run(out):
    groups = strips(corpus("zl"))
    ids, rows = index(["".join(t["word"] for t in seq) for seq in groups])
    units = [[unit for t in seq for unit in UNIT.findall(t["word"]) for c in unit] for seq in groups]
    tags = [["-" if len(unit) == 1 else family(unit) for unit in seq] for seq in units]
    graph = compile_graph(ids, edges("output5", 0, "literal"))
    full = match(graph, rows)
    assert sum(full) == 2883
    table = []
    traces = []
    for group in sorted({tag for row in tags for tag in row} - {"-"}):
        keep = [
            [[(j, k) for j, k in words if j > i + 1] if label[i] == group else words for i, words in enumerate(row)]
            for row, label in zip(rows, tags)
        ]
        hits = match(graph, keep)
        lost = [i for i, (before, after) in enumerate(zip(full, hits)) if before and not after]
        assert sum(hits) + len(lost) == sum(full)
        table.append(
            dict(
                family=group,
                contains=sum(group in row for row in tags),
                accepted_with=sum(group in row and ok for row, ok in zip(tags, full)),
                real=sum(hits),
                lost=len(lost),
            )
        )
        if lost:
            i = min(lost, key=lambda x: len(tags[x]))
            traces.extend(trace(groups[i], tags[i], group))
    separate = []
    for unit in sorted({u for seq in units for u in seq if len(u) > 1 and family(u) in ("other_a", "aiin")}):
        keep = [
            [[(j, k) for j, k in words if j > i + 1] if label[i] == unit else words for i, words in enumerate(row)]
            for row, label in zip(rows, units)
        ]
        hits = match(graph, keep)
        separate.append(
            dict(
                unit=unit,
                contains=sum(unit in row for row in units),
                accepted_with=sum(unit in row and ok for row, ok in zip(units, full)),
                contacts=" ".join(
                    f"{r}/{i+1}" for r in (1, 3, 4) for i in range(68) if any(w == unit for w, x in parts(r, i))
                )
                or "-",
                real=sum(hits),
                lost=sum(full) - sum(hits),
            )
        )
    save(out / "individual.tsv", separate)
    save(out / "audit.tsv", table)
    save(out / "paths.tsv", traces)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
