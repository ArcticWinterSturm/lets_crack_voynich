import sys
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiment import dataset, control, prepare, verify, ABC, cost, message
from box.battery import many_to_one as solver
from box.plaintext import folded17
from data_astra import lat
from box.battery import models
import json

uni, bi, tri = lat()
padded = np.zeros((18, 18, 18))
padded[:, :, :17] = cost
model = folded17.Model("latin", models.HELD_OUT["latin"], 0, uni, bi, padded)
keys = np.array([(1, e, o, d) for e in range(17) for o in range(17) for d in range(17)], np.int32)


def rank(data):
    x, s = data
    use = np.flatnonzero(s == 0)
    out = []
    for base in range(0, len(keys), 64):
        batch = keys[base : base + 64]
        y = (batch @ x.T) % 17
        idx = (y[:, use - 1] * 17 + y[:, use]) + 289 * np.arange(len(batch))[:, None]
        big = np.bincount(idx.ravel(), minlength=len(batch) * 289).reshape(-1, 17, 17) / len(use)
        p = big.sum(1)
        q = big.sum(2)
        mi = (big * np.log2((big + 1e-10) / (q[:, :, None] * p[:, None, :] + 1e-10))).sum((1, 2))
        kl = (np.sort(p) * np.log2((np.sort(p) + 1e-10) / np.sort(2**uni))).sum(1)
        out.extend(mi - kl)
    return np.argsort(out)[::-1], np.array(out)


def solve(v, rows, tags, k=1):
    train = [r for r, (n, _) in zip(rows, tags) if n % 2 == 0]
    test = [r for r, (n, _) in zip(rows, tags) if n % 2]
    x, s = prepare(v, train)
    order, ranks = rank((x, s))
    best = None
    for i in order[:k]:
        seq = x @ keys[i] % 17
        chains = np.split(seq, np.flatnonzero(s)[1:])
        stream = solver.Stream(chains, 17)
        budget = solver.Budget(restarts=16, heats=65, moves=50, kicks=8)
        found = solver.search(stream, model, budget, np.random.default_rng(182))
        if len(set(found.key)) < 17:
            second = solver.search(stream, model, budget, np.random.default_rng(9281))
            if second.score > found.score:
                found = second
        if best is None or found.per_letter > best[0]:
            best = found.per_letter, i, found.key
    value, i, mapping = best
    pos = v @ keys[i] % 17
    y = verify([pos[row] for row in test], [0] * len(test))
    xx, ss = prepare(v, test)
    assert np.array_equal(y, xx @ keys[i] % 17)
    assert np.all(mapping >= 0)
    pred = mapping[y]
    return keys[i], mapping, pred, order, value, ss, ranks[i]


def run(h, seed):
    v, rows, tags, words, total = dataset(h, "tall")
    rng = np.random.default_rng(seed)
    abc = rng.permutation(17)
    text = message()[seed * 810 :]
    sample, target, key = control(v, rows, rng, abc[text], 0.05)
    truth = np.argsort(abc)[np.concatenate([t for t, (p, l) in zip(target, tags) if p % 2])]
    candidate, m, pred, order, val, s, rankval = solve(v, sample, tags)
    match = np.flatnonzero((keys[order] == key[:4]).all(1))[0] + 1
    print(
        h,
        seed,
        key,
        "rank",
        match,
        "picked",
        candidate,
        "acc",
        round(np.mean(truth == pred), 3),
        "letters",
        len(set(m)),
        round(val, 3),
        round(rankval, 3),
        "".join(ABC[i] for i in pred[:60]),
        flush=True,
    )


if __name__ == "__main__":
    for i in range(int(sys.argv[1])):
        for h in "231":
            run(h, i + int(h) * 10)
