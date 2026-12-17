"""Audit the parity trap and remove it from the search over opposite pairs."""

from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from qo_opposite import (
    ROOT,
    Path,
    LETTERS,
    K,
    read,
    save,
    fold,
    sources,
    samples,
    argparse,
    phase_counts,
    prefixes,
    replay,
    LIMIT,
)
from qo_paths import ALL, UNITS, raw, options, match

EVEN = 87381
UPPER = 5178 / 121837


def restricted(h, s, force):
    result = []
    for row in options(h, s):
        avail = [e for e in row if e[0] % 2 == h % 2]
        assert all(j % 2 == s % 2 for p, j, w in avail)
        qo = [e for e in avail if e[2] == "QO"]
        result.append(qo if force and qo else avail)
    return result


def accuracy(out):
    records = []
    for h in (18, 31):
        for force in (False, True):
            rows = {s: restricted(h, s, force) for s in ALL if s % 2 == 0}
            eligible = set(rows)
            sizes = []
            while eligible:
                eligible = {s for s in eligible if match(rows[s], eligible)}
                if sizes and sizes[-1] == len(eligible):
                    break
                sizes.append(len(eligible))
            hist = Counter()
            for s, row in rows.items():
                grid = np.zeros((K, len(UNITS)), dtype=np.int8)
                for k, cell in enumerate(row):
                    for p, j, w in cell:
                        grid[k, UNITS.index(raw(w))] = 1
                best = int(np.count_nonzero(maximum_bipartite_matching(csr_matrix(grid), perm_type="column") >= 0))
                assert (best == 17) == bool(match(row, ALL))
                hist[best] += 1
                records.append(
                    dict(home=h + 1, force=int(force), before=s + 1, matched=best, closed=int(s in eligible))
                )
            print("physical", h + 1, int(force), dict(sorted(hist.items())), "survival", sizes)
    save(out / "parity.tsv", records)


def check(name, seq, boundaries, n, restart):
    a, b = prefixes(seq, boundaries, restart)
    train = phase_counts(a[:n], b[:n])
    test = phase_counts(a[n:], b[n:])
    pooled = train + test
    mode = "restart" if restart else "continuous"
    row = dict(book=name, mode=mode)
    for label, counts in (("train", train), ("whole", pooled)):
        best = counts.max(axis=0)
        assert best.argmax() == EVEN
        best[EVEN] = -1
        mask = int(best.argmax())
        phase = int(counts[:, mask].argmax())
        rawhits = replay(seq, boundaries, restart, mask, phase)
        assert rawhits[:n].sum() == train[phase, mask] and rawhits[n:].sum() == test[phase, mask]
        row[label + "_mask"] = mask
        row[label + "_start"] = (52 - phase) % 34 + 1
        if label == "train":
            row["train_rate"] = rawhits[:n].mean()
            row["held_rate"] = rawhits[n:].mean()
        else:
            row["whole_rate"] = rawhits.mean()
    for title, threshold in (("low", LIMIT), ("high", UPPER)):
        hits = (pooled >= threshold * len(seq)).any(axis=0)
        both = ((train >= n * threshold) & (test >= (len(seq) - n) * threshold)).any(axis=0)
        hits[EVEN] = both[EVEN] = False
        assert np.all(hits >= both)
        row[title + "_all"] = int(hits.sum())
        row[title + "_both"] = int(both.sum())
    return row


def run(out, lang):
    boundaries = np.cumsum([0] + list(map(len, samples()["zl"])))
    n = int(min(boundaries, key=lambda i: abs(i - 65750)))
    records = []
    for r in read(out, "optima.tsv"):
        name = r["book"]
        if r["mode"] != "equal" or not name.startswith(lang + "_"):
            continue
        book = next(b for b in sources.corpora.texts(lang) if b.name == name)
        seq = np.array(fold(book, lang)[:131500], dtype=np.int64)
        for restart in (False, True):
            records.append(check(name, seq, boundaries, n, restart))
        print("checked", name, flush=True)
    save(out / f"{lang}_parity.tsv", records)


def gather(out):
    accuracy(out)
    data = [r for lang in ("latin", "italian") for r in read(out, f"{lang}_parity.tsv")]
    assert len(data) == 42
    save(out / "without_even.tsv", data)
    for mode in ("continuous", "restart"):
        rows = [r for r in data if r["mode"] == mode]
        for key in ("train_rate", "held_rate", "whole_rate"):
            v = sorted(float(r[key]) for r in rows)
            print(
                mode,
                key,
                *(round(v[i], 5) for i in (0, 10, 20)),
                sum(x >= LIMIT for x in v),
                sum(x >= UPPER for x in v),
            )
        for key in ("low_all", "low_both", "high_all", "high_both"):
            v = sorted(int(r[key]) for r in rows)
            print(mode, key, v[0], v[10], v[-1])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--lang", choices=("latin", "italian"))
    args = p.parse_args()
    if args.lang:
        run(args.out, args.lang)
    else:
        gather(args.out)
