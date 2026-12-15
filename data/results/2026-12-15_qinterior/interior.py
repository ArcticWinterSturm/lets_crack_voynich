"""Condition on page, exact raw boundaries, lengths, all q offsets and segment edge status."""

from collections import defaultdict, Counter
from itertools import product
from pathlib import Path
import json
import sys
import numpy as np
from explain import reader
from six import table, save, NAMES

N = 999


def slots(pages):
    pools = defaultdict(list)
    windows = []
    for page, pg in enumerate(pages):
        for line_no, line in enumerate(pg["lines"], 1):
            start = 0
            for stop in sorted(set(line["break_after"]) | {len(line["words"]) - 1}):
                words = line["words"][start : stop + 1]
                refs = []
                for i, w in enumerate(words):
                    key = (
                        page,
                        len(w),
                        w[0],
                        w[-1],
                        tuple(j for j, x in enumerate(w) if x == "q"),
                        i == 0,
                        i == len(words) - 1,
                    )
                    refs.append((key, len(pools[key])))
                    pools[key].append(w)
                for i, w in enumerate(words[:-1]):
                    if not words[i + 1].startswith("q"):
                        continue
                    for j in refs[i][0][4]:
                        if len(w) - j >= 7:
                            continue
                        parts = []
                        need = 7
                        for z in range(i, len(words)):
                            a = j if z == i else 0
                            b = min(len(words[z]), a + need)
                            parts.append((*refs[z], a, b))
                            need -= b - a
                            if not need:
                                break
                        if not need:
                            info = dict(
                                page=pg["page"], odd=page % 2, line=line_no, word=start + i + 1, offset=j
                            )
                            windows.append((info, parts))
                start = stop + 1
    return pools, windows


def alternatives(pools, parts):
    # Enumerate exactly possible pieces, retaining token identity if a pool repeats.
    times = Counter(k for k, _, _, _ in parts)
    options = []
    for k, _, a, b in parts:
        if times[k] == 1:
            options.append([(None, t) for t in sorted({s[a:b] for s in pools[k]})])
        else:
            options.append([((k, i), s[a:b]) for i, s in enumerate(pools[k])])
    for seq in product(*options):
        ids = [t for t, s in seq if t is not None]
        if len(set(ids)) == len(ids):
            yield "".join(s for _, s in seq)


def run(root, number, classify, ref):
    name = NAMES[number]
    pools, windows = slots(json.loads((root / (name + ".json")).read_text()))
    rng = np.random.default_rng(531000 + number)
    used = {k for _, parts in windows for k, _, _, _ in parts}
    order = {}
    for k, words in pools.items():
        if k not in used:
            continue
        m = len(words)
        arr = np.tile(np.arange(m), (N + 1, 1))
        if m > 1:
            arr[1:] = rng.permuted(arr[1:], axis=1)
        assert np.all(np.sort(arr, axis=1) == np.arange(m))
        order[k] = arr
    support = [set(alternatives(pools, parts)) for _, parts in windows]
    unique = sorted(set.union(*support))
    assert all(len(w) == 7 and w.startswith("q") for w in unique)
    codes = dict(zip(unique, classify([(w, None, None) for w in unique])))
    detail = []
    values = []
    for (info, parts), possible in zip(windows, support):
        seq = [""] * (N + 1)
        for k, pos, a, b in parts:
            substr = [w[a:b] for w in pools[k]]
            seq = [s + substr[j] for s, j in zip(seq, order[k][:, pos])]
        assert set(seq) <= possible
        v = [codes[w] for w in seq]
        values.append(v)
        detail.append(
            dict(
                name=name,
                **info,
                window=seq[0],
                category=v[0],
                strings=len(possible),
                categories="".join(map(str, sorted({codes[w] for w in possible}))),
                lost_draws=v[1:].count(1),
                free_draws=N - v[1:].count(0),
            )
        )
    counts = np.array(values)
    summaries = []
    draws = []
    for panel in ("odd", "all"):
        keep = np.array([bool(z["odd"]) or panel == "all" for z in detail])
        m = counts[keep]
        q = len(m)
        free = (m > 0).sum(axis=0)
        lost = (m == 1).sum(axis=0)
        assert free.min() > 0
        r = ref[name, panel]
        assert (q, free[0], lost[0]) == tuple(int(r[k]) for k in ("next_q", "next_q_free", "next_q_lost"))
        rates = 100 * lost / free
        all_rates = 100 * lost / q
        ties = int((lost[1:] * free[0] == lost[0] * free[1:]).sum())
        low = int((lost[1:] * free[0] <= lost[0] * free[1:]).sum())
        row = dict(
            name=name,
            panel=panel,
            q=q,
            free=free[0],
            lost=lost[0],
            mutable=sum(x["strings"] > 1 for x, t in zip(detail, keep) if t),
            decisions=sum(len(x["categories"]) > 1 for x, t in zip(detail, keep) if t),
            loss_mutable=sum(
                len(x["categories"]) > 1 and "1" in x["categories"] for x, t in zip(detail, keep) if t
            ),
            observed=rates[0],
            minimum=rates[1:].min(),
            mean=rates[1:].mean(),
            maximum=rates[1:].max(),
            gain=rates[1:].mean() - rates[0],
            ties=ties,
            p=(low + 1) / (N + 1),
            passed=int(low < 50),
            all_observed=all_rates[0],
            all_mean=all_rates[1:].mean(),
            all_gain=all_rates[1:].mean() - all_rates[0],
            all_p=(1 + int((lost[1:] <= lost[0]).sum())) / (1 + N),
        )
        summaries.append(row)
        draws.extend(
            dict(name=name, panel=panel, rep=i, free=a, lost=b) for i, (a, b) in enumerate(zip(free, lost))
        )
    return summaries, draws, detail


def main(root, src):
    ref = {(r["name"], r["panel"]): r for r in table(src / "fixed.tsv") if r["rep"] == "0"}
    classify = reader(root)
    scores = []
    draws = []
    details = []
    for i, name in enumerate(NAMES):
        a, b, c = run(root, i, classify, ref)
        scores.extend(a)
        draws.extend(b)
        details.extend(c)
    save(root / "scores.tsv", scores)
    save(root / "draws.tsv", draws)
    save(root / "sites.tsv", details)
    print("All 34 original panels match I530 and every sampled window is in its exact support")
    for panel in ("odd", "all"):
        sub = [r for r in scores if r["panel"] == panel]
        print(panel, "manuscript", {k: v.item() if hasattr(v, "item") else v for k, v in sub[0].items()})
        for arm in ("b0", "b5"):
            rr = [r for r in sub if r["name"].startswith(arm)]
            print(
                panel,
                arm,
                "passes",
                sum(r["passed"] for r in rr),
                "gain min median max",
                *[round(f([r["gain"] for r in rr]), 4) for f in (min, np.median, max)],
            )


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
