"""One fixed phase for a continuous excerpt or the same phase at every restart."""

import ctypes
import random
import subprocess
import tempfile
import re
import numpy as np
from qo_short import ROOT, Path, LETTERS, K, read, save, fold, sources, intervals, samples, optimize, events, argparse
from qo_paths import UNITS

TRIALS = 2048
LABELS = ("continuous", "restart")


def compile_scorer():
    lib = Path(tempfile.mkdtemp()) / "qo_phase.so"
    subprocess.run(
        [
            "cc",
            "-O3",
            "-std=c99",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-fPIC",
            "-shared",
            str(ROOT / "qo_phase.c"),
            "-o",
            str(lib),
        ],
        check=True,
    )
    func = ctypes.CDLL(str(lib)).score
    byte = np.ctypeslib.ndpointer(np.uint8, flags="C_CONTIGUOUS")
    func.argtypes = [ctypes.c_int, ctypes.c_int] + [byte] * 5 + [np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")]
    func.restype = None
    return func


def assignments(w):
    # All trials keep the first nonzero pair at 1 and -1.
    rng = random.Random(566)
    offsets = list(range(2, 9))
    values = [tuple(w)]
    seen = set(values)
    while len(values) < TRIALS:
        rng.shuffle(offsets)
        mapping = [0] * K
        mapping[1], mapping[-1] = 1, 16
        for i, v in enumerate(offsets, 2):
            mapping[i] = rng.choice((v, 17 - v))
            mapping[-i] = 17 - mapping[i]
        key = tuple(mapping[j] for j in w)
        if key not in seen:
            values.append(key)
            seen.add(key)
    return np.array(values, dtype=np.uint8)


def sequential(seq, starts, eligible, w, model, phase):
    # Directly mark every step reaching the target, then inspect the next two.
    x = -phase
    mark = []
    for i, c in enumerate(seq):
        if model == "restart" and starts[i]:
            x = -phase
        x = (x + int(w[c])) % 17
        mark.append(x == 0)
    hits = [j for j, hit in enumerate(mark) if hit and eligible[j]]
    return len(hits), sum(mark[i + 1] or mark[i + 2] for i in hits)


def fit(scorer, seq, starts, eligible, n, info):
    stats, w = optimize(seq[:n])
    choices = assignments(w)
    flags = np.zeros(len(seq), dtype=np.uint8)
    flags[:-2] = events(seq[1:], w)
    output = np.zeros((TRIALS, 2, 2, K), dtype=np.int32)
    scorer(n, TRIALS, seq, starts, eligible, flags, choices, output)
    assert np.all(output[:, :, 0, :].sum(axis=2) == eligible[:n].sum())
    assert np.all(output[:, :, 1, :].sum(axis=2) == (flags[:n] * eligible[:n]).sum())
    for k, model in enumerate(LABELS):
        anchor = output[:, k, 0, :]
        short = output[:, k, 1, :]
        assert np.all(anchor > 0)
        # Exact fractions are separated by at least 1/n^2.
        rates = short / anchor
        winners = np.argwhere(rates == rates.min())
        j, x = min(((int(j), int(x)) for j, x in winners), key=lambda p: (-int(anchor[p]), *p))
        key = choices[j]
        assert sequential(seq[:n], starts, eligible, key, model, x) == (anchor[j, x], short[j, x])
        assert np.array_equal(events(seq, w), events(seq, key))
        a, b = sequential(seq, starts, eligible, key, model, x)
        row = dict(
            **info,
            model=model,
            train_letters=n,
            pooled=stats["total"] / (n - 1),
            trial=j,
            initial_residue=(52 - x) % 17 + 1,
            alphabet="".join(LETTERS[i] for i in np.argsort(key)),
            anchors=int(anchor[j, x]),
            short=int(short[j, x]),
            rate=float(rates[j, x]),
        )
        if n < len(seq):
            ta, tb = a - row["anchors"], b - row["short"]
            row.update(held_anchors=ta, held_short=tb, held_rate=tb / ta)
        else:
            assert (a, b) == (row["anchors"], row["short"])
        yield row


def run(out, lang):
    groups = samples()
    for name in groups:
        room = [
            text[m.end() :]
            for g in groups[name]
            for text in ["".join(g)]
            for m in re.finditer("qo", text)
            if len(text) - m.end() >= 6
        ]
        allowed = {u + "qo" for u in UNITS if u != "qo"} | {"qo"}
        print(name, "physical short", sum(any(t.startswith(w) for w in allowed) for t in room), len(room))
    lengths = list(map(len, groups["zl"]))
    boundaries = np.cumsum([0] + lengths)
    n = int(min(boundaries, key=lambda i: abs(i - 65750)))
    starts = np.zeros(131500, dtype=np.uint8)
    eligible = np.ones_like(starts)
    for a, b in zip(boundaries, boundaries[1:]):
        if a == b:
            continue
        starts[a] = 1
        eligible[max(a, b - 2) : b] = 0
    assert sum(lengths) == 131500
    scorer = compile_scorer()
    records = []
    for r in read(out, "optima.tsv"):
        name = r["book"]
        if r["mode"] != "equal" or not name.startswith(lang + "_"):
            continue
        book = next(b for b in sources.corpora.texts(lang) if b.name == name)
        seq = np.array(fold(book, lang)[:131500], dtype=np.uint8)
        for size in (n, len(seq)):
            rows = list(fit(scorer, seq, starts, eligible, size, dict(book=name)))
            if size == len(seq):
                assert rows[0]["pooled"] == float(r["rate"])
            records.extend(rows)
        print("checked", name, flush=True)
    for key in ("held", "all"):
        save(out / f"{lang}_{key}.tsv", [r for r in records if ("held_rate" in r) == (key == "held")])


def gather(out):
    for key in ("held", "all"):
        rows = [r for lang in ("latin", "italian") for r in read(out, f"{lang}_{key}.tsv")]
        assert len(rows) == 42
        save(out / f"phase_{key}.tsv", rows)
        for model in LABELS:
            selected = [r for r in rows if r["model"] == model]
            for metric in (["rate", "held_rate"] if key == "held" else ["rate"]):
                scores = sorted((float(r[metric]), r["book"]) for r in selected)
                print(
                    key,
                    model,
                    metric,
                    "min",
                    scores[0],
                    "median",
                    scores[10][0],
                    "at most 56/4535",
                    sum(x <= 56 / 4535 for x, b in scores),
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
