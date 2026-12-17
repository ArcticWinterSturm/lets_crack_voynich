"""All 2^17 opposite-pair lifts for one letter order, under a favorable qo selector."""

import numpy as np
from qo_short import ROOT, Path, LETTERS, K, read, save, fold, sources, samples, argparse
from alphabet import steps

H = 31
T = 52
N = 1 << 17
LIMIT = 5178 / 167192


def transform(a):
    # Signed count differences for all parity masks via the Walsh transform.
    step = 1
    while step < N:
        blocks = a.reshape(-1, 2, step)
        saved = blocks[:, 0, :].copy()
        blocks[:, 0, :] += blocks[:, 1, :]
        blocks[:, 1, :] = saved - blocks[:, 1, :]
        step *= 2
    return a


def phase_counts(delta, parity):
    base = np.bincount(delta % 17, minlength=17)[:, None]
    index = (delta % 17) * N + parity
    raw = np.bincount(index, weights=np.where(delta < 17, 1, -1), minlength=17 * N).astype(np.int32).reshape(17, N)
    signed = transform(raw)
    assert np.all((base - signed) % 2 == 0)
    hits = np.vstack(((base + signed) // 2, (base - signed) // 2))
    assert np.all(hits.sum(axis=0) == len(delta))
    assert np.array_equal(hits[:, 0], np.bincount(delta, minlength=34))
    return hits


def prefixes(seq, boundaries, restart):
    base = np.cumsum(seq - H) % 34
    parity = np.bitwise_xor.accumulate(1 << seq)
    if restart:
        lengths = np.diff(boundaries)
        prior = np.r_[0, base][boundaries[:-1]]
        flags = np.r_[0, parity][boundaries[:-1]]
        base = (base - np.repeat(prior, lengths)) % 34
        parity = parity ^ np.repeat(flags, lengths)
    return base, parity


def replay(seq, boundaries, restart, mask, phase):
    # An upper envelope on hits. No other emissions are required.
    move = steps(H, 0)[0]
    spoke = [k + 17 * ((mask >> k) & 1) for k in range(K)]
    start = (T - phase) % 34
    starts = set(boundaries[:-1]) if restart else {0}
    s = start
    hit = np.zeros(len(seq), dtype=np.int32)
    for i, c in enumerate(seq):
        if i in starts:
            s = start
        p = spoke[c]
        a, b = move[s][p], move[s][p + 34]
        assert a % 34 == b % 34
        s = T if T in (a, b) else (a if s % 2 == 0 else b)
        hit[i] = s == T
    return hit


def verify():
    rng = np.random.default_rng(566)
    seq = rng.integers(K, size=251)
    boundaries = np.array([0, 31, 43, 130, 251])
    for restart in (False, True):
        a, b = prefixes(seq, boundaries, restart)
        hits = phase_counts(a, b)
        for mask in rng.integers(N, size=12):
            alt = seq + 17 * ((mask >> seq) & 1) - H
            sums = np.cumsum(alt)
            if restart:
                sums -= np.repeat(np.r_[0, sums][boundaries[:-1]], np.diff(boundaries))
            expected = np.bincount(sums % 34, minlength=34)
            assert np.array_equal(expected, hits[:, mask])
            for phase in range(34):
                assert replay(seq, boundaries, restart, int(mask), phase).sum() == expected[phase]
    print("direct VM2 phase checks", 12 * 34 * 2)


def best(seq, boundaries, n, restart, name):
    a, b = prefixes(seq, boundaries, restart)
    train = phase_counts(a[:n], b[:n])
    full = train + phase_counts(a[n:], b[n:])
    for label, counts in (("train", train), ("whole", full)):
        per_mask = counts.max(axis=0)
        mask = int(per_mask.argmax())
        phase = int(counts[:, mask].argmax())
        raw = replay(seq, boundaries, restart, mask, phase)
        assert raw[:n].sum() == train[phase, mask] and raw.sum() == full[phase, mask]
        test = int(raw[n:].sum())
        yield dict(
            book=name,
            mode="restart" if restart else "continuous",
            selected=label,
            mask=mask,
            shifted="".join(c for k, c in enumerate(LETTERS) if (mask >> k) & 1) or "-",
            start=(T - phase) % 34 + 1,
            train_letters=n,
            train_hits=int(raw[:n].sum()),
            train_rate=raw[:n].mean(),
            second_letters=len(seq) - n,
            second_hits=test,
            second_rate=raw[n:].mean(),
            all_hits=int(raw.sum()),
            all_rate=raw.mean(),
            masks_reaching=int((per_mask >= (n if label == "train" else len(seq)) * LIMIT).sum()),
        )


def run(out, lang):
    verify()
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
            records.extend(best(seq, boundaries, n, restart, name))
        print("done", name, flush=True)
    save(out / f"{lang}_opposite.tsv", records)


def gather(out):
    data = [r for lang in ("latin", "italian") for r in read(out, f"{lang}_opposite.tsv")]
    assert len(data) == 84
    save(out / "opposite.tsv", data)
    for model in ("continuous", "restart"):
        for selection, key in (("train", "train_rate"), ("train", "second_rate"), ("whole", "all_rate")):
            rows = [r for r in data if r["mode"] == model and r["selected"] == selection]
            values = sorted(float(r[key]) for r in rows)
            print(
                model,
                key,
                "min median max",
                *[round(v, 6) for v in (values[0], values[10], values[-1])],
                "at least lower",
                sum(v >= LIMIT for v in values),
                "at least upper",
                sum(v >= 5178 / 121837 for v in values),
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
