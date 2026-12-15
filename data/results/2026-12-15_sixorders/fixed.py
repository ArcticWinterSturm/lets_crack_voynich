"""Exploratory repeat after noticing qokam at line ends. Hold both segment edges fixed."""

from pathlib import Path
from statistics import mean
import sys
import numpy as np
from explain import reader, sampler
from six import segments, NAMES, NNULL, table, save, SOURCE


def interior(docs, seed):
    words = [w for line in docs for w in line]
    lines = np.repeat(np.arange(len(docs)), list(map(len, docs)))
    movable = np.flatnonzero((lines[1:-1] == lines[2:]) & (lines[:-2] == lines[1:-1])) + 1
    stops = np.cumsum([len(x) for x in docs])
    rng = np.random.default_rng(seed)
    for rep in range(NNULL + 1):
        ids = np.arange(len(words))
        if rep:
            ids[movable] = movable[np.lexsort((rng.random(len(words))[movable], lines[movable]))]
        out = []
        start = 0
        for line, stop in zip(docs, stops):
            new = [words[j] for j in ids[start:stop]]
            assert new[0] == line[0] and new[-1] == line[-1]
            out.append(new)
            start = stop
        yield next(sampler(out, seed))


def positions():
    for panel in ("odd", "all"):
        for target in ("qokam", "qotal", "qol", "qokeey", "qoky"):
            n = last = br = before = 0
            for row in table(SOURCE / "eva.tsv"):
                if panel == "odd" and row["odd"] == "0":
                    continue
                words = row["real"].split()
                for j, word in enumerate(words):
                    if word != target:
                        continue
                    n += 1
                    if j == len(words) - 1:
                        last += 1
                    elif str(j) in row["breaks"].split(","):
                        br += 1
                    else:
                        before += words[j + 1].startswith("q")
            yield dict(panel=panel, word=target, tokens=n, line_end=last, break_after=br, next_q=before)


def main(root):
    ref = {(r["name"], r["panel"]): r for r in table(root / "counts.tsv") if r["rep"] == "0"}
    classify = reader(root)
    rows = []
    for number, name in enumerate(NAMES):
        for panel in ("odd", "all"):
            docs = [words for odd, words in segments(root, name) if odd or panel == "all"]
            reps = list(interior(docs, 952900 + number * 2 + int(panel == "odd")))
            classify([x for rep in reps for x in rep])
            local = []
            for rep, cases in enumerate(reps):
                codes = classify(cases)
                qcodes = [code for (_, _, nxt), code in zip(cases, codes) if nxt == "q"]
                if not rep:
                    r = ref[name, panel]
                    assert (len(cases), codes.count(1), codes.count(2)) == (
                        int(r["q"]),
                        int(r["free"]) - int(r["1234"]),
                        int(r["1234"]),
                    )
                local.append(
                    dict(
                        name=name,
                        panel=panel,
                        rep=rep,
                        q=len(cases),
                        lost=codes.count(1),
                        next_q=len(qcodes),
                        next_q_free=len(qcodes) - qcodes.count(0),
                        next_q_lost=qcodes.count(1),
                    )
                )
            rows.extend(local)
            if name == "real":
                print(panel, "observed and mean with both ends fixed")
                for k in ("lost", "next_q", "next_q_free", "next_q_lost"):
                    print(k, local[0][k], round(mean(z[k] for z in local[1:]), 3))
                for k in ("lost", "next_q_lost"):
                    rates = [100 * r[k] / r["q"] for r in local]
                    print(k, "gain", round(mean(rates[1:]) - rates[0], 4))
    summary = []
    for name in NAMES:
        for panel in ("odd", "all"):
            block = [z for z in rows if z["name"] == name and z["panel"] == panel]
            assert [z["rep"] for z in block] == list(range(40))
            item = dict(name=name, panel=panel)
            for label, n, d in (
                ("loss", "lost", "q"),
                ("q_contribution", "next_q_lost", "q"),
                ("conditional", "next_q_lost", "next_q_free"),
            ):
                rates = [100 * r[n] / r[d] for r in block]
                item[label] = rates[0]
                item[label + "_mean"] = mean(rates[1:])
                item[label + "_gain"] = mean(rates[1:]) - rates[0]
            summary.append(item)
    save(root / "fixed_summary.tsv", summary)
    save(root / "fixed.tsv", rows)
    save(root / "positions.tsv", list(positions()))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
