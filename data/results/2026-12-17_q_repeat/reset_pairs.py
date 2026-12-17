"""Upper bounds on repeated sites when each q leads to one common state."""

import argparse
from collections import Counter
from pathlib import Path
import sys
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_unit_reset"
sys.path.insert(0, str(OLD))
from nested import LETTERS, fold, save, read, sources, collapse
from alphabet import corpus, runs, UNIT

D = 12
W = 6


def lcp(w, d, width=W):
    return next((i for i in range(width) if w[i] != w[i + d]), width)


def pairs(seq, limit=D, width=W):
    last = None
    for i, unit in enumerate(seq):
        if unit != "q":
            continue
        if last is not None and i - last <= limit and i + width < len(seq):
            yield last, i - last, tuple(seq[last + 1 : i + width + 1])
        last = i


def slots():
    zl = corpus("zl")
    it = corpus("it")
    same = {}
    for loc, line in zl.items():
        alt = it.get(loc, [])
        same[loc] = [
            dict(
                t,
                clean=t["clean"] and j < len(alt) and alt[j]["clean"] and t["word"] == alt[j]["word"],
                space=t["space"] and j < len(alt) and alt[j]["space"],
            )
            for j, t in enumerate(line)
        ]
    for name, book in (("zl", zl), ("agreement", same)):
        for group in runs(book):
            pos = [(u, t["position"], k + 1) for t in group for k, u in enumerate(UNIT.findall(t["word"]))]
            seq = tuple(w for w, _, _ in pos)
            for i, d, w in pairs(seq):
                _, a, b = pos[i]
                _, c, e = pos[i + d]
                yield dict(
                    sample=name,
                    locus=group[0]["locus"],
                    first_word=a,
                    first_unit=b,
                    second_word=c,
                    second_unit=e,
                    d=d,
                    lcp=lcp(w, d),
                    units=" ".join(w),
                )


def demands(records):
    result = {}
    for name in ("zl", "agreement"):
        units = [tuple(r["units"].split()) for r in records if r["sample"] == name]
        result[name] = Counter(units)
        result[name + "_collapsed"] = Counter(tuple(map(collapse, w)) for w in units)
    return result


def group(counter, d):
    buckets = [[] for _ in range(W + 1)]
    for w, n in counter.items():
        if len(w) == d + W:
            buckets[lcp(w, d)].append(n)
    return [sorted(a, reverse=True) for a in buckets]


def counts(seq, d):
    n = d + W
    text = np.asarray(seq, dtype=np.uint8)
    block = np.ascontiguousarray(sliding_window_view(text, n))
    keys, freq = np.unique(block.view(f"V{n}").ravel(), return_counts=True)
    words = keys.view(np.uint8).reshape(-1, n)
    neq = words[:, :W] != words[:, d:]
    label = np.where(neq.any(axis=1), neq.argmax(axis=1), W)
    assert freq.sum() == len(seq) - n + 1
    return [np.sort(freq[label == k])[::-1] for k in range(W + 1)]


def deficit(observed, available):
    return sum(max(0, int(n) - (int(available[j]) if j < len(available) else 0)) for j, n in enumerate(observed))


def many(observed, available, m):
    need = 0
    have = 0
    miss = 0
    for j, n in enumerate(observed):
        need += n
        have += int(sum(available[m * j : m * (j + 1)]))
        miss = max(miss, need - have)
    return miss


def evaluate(obs, avail):
    o = sorted((n for a in obs for n in a), reverse=True)
    a = np.sort(np.concatenate(avail))[::-1]
    full = sum(deficit(b, c) for b, c in zip(obs, avail))
    bare = deficit(o, a)
    two = many(o, a, 2)
    three = many(o, a, 3)
    assert full >= bare >= many(o, a, 1) >= two >= three >= 0
    return dict(sites=sum(o), types=len(o), plain=bare, reset=full, extra=full - bare, two=two, three=three)


def check():
    rng = np.random.default_rng(564)
    for i in range(50):
        seq = bytes(rng.integers(0, 1 + i % 6, size=100, dtype=np.uint8))
        for d in range(1, D + 1):
            raw = Counter(seq[j : j + d + W] for j in range(len(seq) - d - W + 1))
            independent = group(raw, d)
            assert independent == [list(v) for v in counts(list(seq), d)]
    assert list(pairs("qqqqqqqq")) == [(0, 1, tuple("qqqqqqq"))]
    assert lcp("abcqbbbbbb", 4) == 0 and lcp("abcqabcqab", 4) == 6
    trace = read(OLD, "trace.tsv")
    seq = [LETTERS.index(r["input"]) for r in trace]
    output = tuple(r["unit"] for r in trace)
    cases = list(pairs(output))
    for i, d, w in cases:
        assert lcp(w, d) == lcp(seq[i + 1 :], d)
    obs = Counter(w for i, d, w in cases)
    for d in range(1, D + 1):
        assert evaluate(group(obs, d), counts(seq, d))["reset"] == 0
    assert cases
    print("checked", len(cases), "planted sites and", 50 * D, "direct counts")


def targets(out):
    records = list(slots())
    save(out / "sites.tsv", records)
    data = demands(records)
    for sample, counter in data.items():
        print(sample, counter.total(), "types", len(counter), "most frequent", counter.most_common(1))
    return {d: {name: group(obs, d) for name, obs in data.items()} for d in range(1, D + 1)}


def run(out, lang, mode):
    check()
    target = targets(out)
    results = []
    classes = []
    for info in read(OLD, "ranges.tsv"):
        name = info["book"]
        if info["sample"] != "zl" or not name.startswith(lang + "_"):
            continue
        seq = fold(next(b for b in sources.corpora.texts(lang) if b.name == name), lang)
        if mode == "equal":
            seq = seq[:131500]
        for d, groups in target.items():
            avail = counts(seq, d)
            for sample, obs in groups.items():
                meta = dict(book=name, mode=mode, n=len(seq), sample=sample, d=d)
                results.append(dict(**meta, **evaluate(obs, avail)))
                for k, (o, a) in enumerate(zip(obs, avail)):
                    if o:
                        classes.append(
                            dict(
                                **meta,
                                lcp=k,
                                sites=sum(o),
                                types=len(o),
                                max_needed=o[0],
                                max_available=int(a[0]) if len(a) else 0,
                                missed=deficit(o, a),
                            )
                        )
        print("done", name, flush=True)
    save(out / f"{lang}_{mode}.tsv", results)
    save(out / f"{lang}_{mode}_classes.tsv", classes)


def gather(out):
    for table in ("", "_classes"):
        rows = [
            r
            for mode in ("whole", "equal")
            for lang in ("latin", "italian")
            for r in read(out, f"{lang}_{mode}{table}.tsv")
        ]
        save(out / ("classes.tsv" if table else "distances.tsv"), rows)
    summary = []
    allrows = read(out, "distances.tsv")
    for book, mode, sample in sorted({(r["book"], r["mode"], r["sample"]) for r in allrows}):
        rows = [r for r in allrows if (r["book"], r["mode"], r["sample"]) == (book, mode, sample)]
        assert len(rows) == D
        summary.append(
            dict(
                book=book,
                mode=mode,
                sample=sample,
                **{
                    k: sum(int(r[k]) for r in rows)
                    for k in ("sites", "types", "plain", "reset", "extra", "two", "three")
                },
            )
        )
    assert len(summary) == 168
    save(out / "summary.tsv", summary)
    for mode, sample in sorted({(r["mode"], r["sample"]) for r in summary}):
        sub = [r for r in summary if r["mode"] == mode and r["sample"] == sample]
        print(
            mode,
            sample,
            sub[0]["sites"],
            {k: min(r[k] for r in sub) for k in ("plain", "reset", "extra", "two", "three")},
            min((r["reset"], r["book"]) for r in sub)[1],
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--lang", choices=("latin", "italian"))
    p.add_argument("--mode", choices=("whole", "equal"), default="whole")
    args = p.parse_args()
    if args.lang:
        run(args.out, args.lang, args.mode)
    else:
        gather(args.out)
