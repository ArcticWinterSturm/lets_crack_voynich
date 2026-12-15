"""Post hoc attribution of the 1234 paired difference to written boundaries."""

from collections import Counter, defaultdict
from pathlib import Path
import ctypes as ct
import sys
import numpy as np
from six import segments, NAMES, NNULL, table, save


def reader(root):
    lib = ct.CDLL(str(root / "orders.so"))
    lib.prepare.argtypes = [ct.c_char_p]
    lib.prepare.restype = ct.c_int
    lib.assess.argtypes = [ct.c_char_p, ct.c_char_p, ct.c_int, ct.c_void_p]
    lib.assess.restype = None
    assert lib.prepare(str(root / "edges").encode()) == 16258
    memo = {}

    def classify(cases):
        unknown = sorted({w for w, _, _ in cases if w not in memo})
        if unknown:
            buf = np.empty(len(unknown), dtype=np.uint8)
            lib.assess(b"1234", "".join(unknown).encode(), len(unknown), buf.ctypes.data)
            memo.update(zip(unknown, buf.tolist()))
        return [memo[w] for w, _, _ in cases]

    return classify


def sampler(docs, seed):
    words = [w for line in docs for w in line]
    lines = np.repeat(np.arange(len(docs)), list(map(len, docs)))
    rng = np.random.default_rng(seed)
    for rep in range(NNULL + 1):
        order = np.lexsort((rng.random(len(words)), lines)) if rep else range(len(words))
        parts = [words[j] for j in order]
        out = []
        a = 0
        for line in docs:
            b = a + len(line)
            for i in range(a, b):
                word = parts[i]
                j = word.find("q")
                while j != -1:
                    start = word[j:][:7]
                    w = start
                    k = i + 1
                    while len(w) < 7 and k < b:
                        w += parts[k]
                        k += 1
                    if len(w) >= 7:
                        out.append((w[:7], start, w[len(start)] if len(start) < 7 else "within"))
                    j = word.find("q", j + 1)
            a = b
        yield out


def main(root):
    ref = {(r["name"], r["panel"], int(r["rep"])): r for r in table(root / "counts.tsv")}
    classify = reader(root)
    results = []
    detail = []
    for number, name in enumerate(NAMES):
        for panel in ("odd", "all"):
            docs = [words for odd, words in segments(root, name) if odd or panel == "all"]
            reps = list(sampler(docs, 952900 + number * 2 + int(panel == "odd")))
            classify([x for rep in reps for x in rep])
            counts = defaultdict(Counter)
            for rep, cases in enumerate(reps):
                r = ref[name, panel, rep]
                codes = classify(cases)
                assert (len(cases), codes.count(1), codes.count(2)) == (
                    int(r["q"]),
                    int(r["free"]) - int(r["1234"]),
                    int(r["1234"]),
                )
                for (w, start, nxt), code in zip(cases, codes):
                    if code == 1:
                        counts["next", nxt][rep] += 1
                        if name == "real":
                            counts["split", start + "|" + w[len(start) :]][rep] += 1
            for (kind, label), freq in sorted(counts.items()):
                rates = [100 * freq[i] / len(rep) for i, rep in enumerate(reps)]
                item = dict(
                    name=name,
                    panel=panel,
                    label=label,
                    lost=freq[0],
                    shuffle_lost=sum(freq[i] for i in range(1, 40)) / 39,
                    contribution=sum(rates[1:]) / 39 - rates[0],
                )
                if kind == "next":
                    results.append(item)
                else:
                    detail.append(item)
    for r in table(root / "statistics.tsv"):
        if r["order"] == "1234":
            for rows in [results, detail] if r["name"] == "real" else [results]:
                effect = sum(
                    a["contribution"] for a in rows if (a["panel"], a["name"]) == (r["panel"], r["name"])
                )
                assert abs(float(r["difference_gain"]) - effect) < 1e-10
    save(root / "boundary.tsv", results)
    save(root / "splits.tsv", detail)
    print("All contributions sum to the original paired differences")
    for panel in ("odd", "all"):
        for rows in (results, detail):
            chosen = [r for r in rows if r["panel"] == panel and r["name"] == "real"]
            print(panel, "largest absolute contributions in points")
            for r in sorted(chosen, key=lambda r: -abs(r["contribution"]))[:6]:
                print(r["label"], r["lost"], round(r["shuffle_lost"], 3), round(r["contribution"], 4))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
