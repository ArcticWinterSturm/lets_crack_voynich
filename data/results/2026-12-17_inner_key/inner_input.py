"""Exact shared-letter renaming bound for the six I564 paths at home 7."""

import numpy as np
from itertools import permutations
from scipy.optimize import linear_sum_assignment
from inner_keys import ROOT, Path, LETTERS, read, save, intervals, decode, segment, START, argparse
from reset_pairs import fold, sources, OLD as I563

SYMBOLS = "ticgsumoa"
BASE = SYMBOLS[:5]
PATHS = ("tiicgs", "siicgt", "ticgu", "tiigm", "tigo", "sicga")
UNITS = ("keedyqo", "teedyqo", "kedyqo", "keeyqo", "keyqo", "tedyqo")
K = 17


def counts(a, n):
    code = np.zeros(len(a) - n + 1, dtype=np.int32)
    for j in range(n):
        code = code * K + a[j : j + len(code)]
    return np.bincount(code, minlength=K**n).astype(np.int32)


def tables(seq):
    # For paths with a repeated second letter remove its second
    # occurrence before assigning the index, retaining its test.
    a = np.asarray(seq, dtype=np.int32)
    idx = np.flatnonzero(a[1:-4] == a[2:-3])
    compressed = np.zeros(len(idx), dtype=np.int32)
    for j in (0, 1, 3, 4, 5):
        compressed = K * compressed + a[idx + j]
    six = np.bincount(compressed, minlength=K**5).astype(np.int32)
    return six, counts(a, 5).reshape(-1, K), counts(a, 4).reshape(-1, K)


def demands(out, name):
    key = read(out, "keys.tsv")[51]["units"].split()
    assert tuple(decode(6, key, START, segment(key + ["qo"], w)) for w in UNITS) == PATHS
    freq = {r["interval"]: int(r["sites"]) for r in intervals(name)}
    return np.array([freq[w] for w in UNITS], dtype=np.int32)


def columns(core, tab):
    t, i, c, g, s = core
    six, five, four = tab

    def code(a, b, c, d):
        return ((a * K + b) * K + c) * K + d

    u = code(t, i, c, g)
    a = code(s, i, c, g)
    first = six[u * K + s]
    second = six[a * K + t]
    return np.stack((first, second)), ((five, u), (five, code(t, i, i, g)), (four, (t * K + i) * K + g), (five, a))


def best_tails(scores):
    cols = linear_sum_assignment(scores, maximize=True)[1]
    return int(scores[np.arange(len(cols)), cols].sum()), cols


def verify_small():
    rng = np.random.default_rng(567)
    for _ in range(100):
        a = rng.integers(30, size=(4, 6))
        assert best_tails(a)[0] == max(sum(a[j, k] for j, k in enumerate(p)) for p in permutations(range(6), 4))
    print("checked 100 tail assignments")


def evaluate(raw, tab, core, need):
    front, tail = columns(core, tab)
    pair = np.minimum(front, need[:2, None]).sum(axis=0, dtype=np.int32)
    upper = pair.copy()
    independent = np.minimum(front.max(axis=1), need[:2]).tolist()
    # Relax collisions between the four last letters but reserve the
    # five core letters. Any individual path can be extended with
    # arbitrary names for unused letters, so maxima are exact per path.
    for j, (freq, idx) in enumerate(tail):
        best = 0
        for start in range(0, len(idx), 50000):
            stop = min(start + 50000, len(idx))
            scores = freq[idx[start:stop]]
            scores[np.arange(stop - start), core[:, start:stop]] = 0
            values = np.minimum(scores.max(axis=1), need[j + 2])
            best = max(best, int(values.max()))
            upper[start:stop] += values
        independent.append(best)
    best = -1
    visits = 0
    # Resolve only the most promising rows. Remaining upper bounds
    # can never improve the running maximum once their maximum is <= it.
    for index in np.argsort(-upper, kind="stable"):
        if upper[index] <= best:
            break
        visits += 1
        permitted = np.array([k for k in range(K) if k not in core[:, index]])
        scores = np.stack([freq[idx[index], permitted] for freq, idx in tail])
        score, choice = best_tails(np.minimum(scores, need[2:, None]))
        total = int(pair[index]) + score
        if total > best:
            best = total
            mapping = list(core[:, index]) + list(permitted[choice])

    def replay(names, paths):
        alphabet = "".join(LETTERS[k] for k in names)
        trans = str.maketrans(SYMBOLS[: len(names)], alphabet)
        rows = []
        for j, path in enumerate(paths):
            word = path.translate(trans)
            start = raw.find(word)
            count = 0
            while start >= 0:
                count += 1
                start = raw.find(word, start + 1)
            rows.append(
                dict(
                    interval=UNITS[j],
                    pattern=path,
                    word=word,
                    demand=int(need[j]),
                    available=count,
                    kept=min(int(need[j]), count),
                )
            )
        return alphabet, rows

    label, records = replay(mapping, PATHS)
    label2, pair_records = replay(core[:, int(pair.argmax())], PATHS[:2])
    assert len(set(label)) == 9 and sum(r["kept"] for r in records) == best
    assert sum(r["kept"] for r in pair_records) == pair.max()
    return (
        dict(
            sites=int(need.sum()),
            independent=sum(independent),
            best=best,
            missed=int(need.sum()) - best,
            pair_sites=int(need[:2].sum()),
            pair_best=int(pair.max()),
            pair_missed=int(need[:2].sum() - pair.max()),
            key=label,
            pair_key=label2,
            visits=visits,
        ),
        records,
        pair_records,
    )


def run(out, lang):
    verify_small()
    core = np.fromiter((x for p in permutations(range(17), 5) for x in p), dtype=np.int32).reshape(-1, 5).T.copy()
    assert core.shape == (5, 742560)
    results = []
    details = []
    for info in read(I563, "ranges.tsv"):
        name = info["book"]
        if info["sample"] != "zl" or not name.startswith(lang + "_"):
            continue
        seq = fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang)
        raw = "".join(LETTERS[k] for k in seq)
        tab = tables(seq)
        for sample in ("zl", "agreement"):
            need = demands(out, sample)
            result, records, pair = evaluate(raw, tab, core, need)
            results.append(dict(book=name, sample=sample, **result))
            for panel, rows in [("all", records), ("pair", pair)]:
                details.extend(dict(book=name, sample=sample, panel=panel, **r) for r in rows)
        print(name, result["missed"], result["visits"], flush=True)
    save(out / f"{lang}_input.tsv", results)
    save(out / f"{lang}_replay.tsv", details)


def gather(out):
    for table in ("input", "replay"):
        rows = [r for lang in ("latin", "italian") for r in read(out, f"{lang}_{table}.tsv")]
        save(out / f"{table}.tsv", rows)
    data = read(out, "input.tsv")
    assert len(data) == 42
    for sample in ("zl", "agreement"):
        rows = [r for r in data if r["sample"] == sample]
        print(
            sample,
            rows[0]["sites"],
            "max independent",
            max(int(r["independent"]) for r in rows),
            "min missed",
            min((int(r["missed"]), r["book"]) for r in rows),
            "pair",
            rows[0]["pair_sites"],
            "min missed",
            min((int(r["pair_missed"]), r["book"]) for r in rows),
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--lang", choices=("latin", "italian"))
    args = p.parse_args()
    if args.lang:
        run(args.out, args.lang)
    else:
        gather(args.out)
