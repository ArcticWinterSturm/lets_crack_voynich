"""Fit starts by Latin prefix on alternate books. Transfer to the other books."""

import numpy as np
from settings import boundaries, choices, corpora, fragments, penalties, phases, source


def codes(x, starts, lengths, k):
    code = np.zeros(len(starts), dtype=int)
    for i in range(k):
        code = 18 * code + np.where(lengths > i, 1 + x[np.minimum(starts + i, len(x) - 1)], 0)
    return code


def main():
    lengths = boundaries()
    pieces = []
    for i, doc in enumerate(corpora.texts("latin")):
        x = np.array([v for w in source(doc) for v in w])
        n, row, t, a, b = fragments(x, lengths)
        starts = np.cumsum(lengths[:n]) - lengths[:n]
        prefixes = [codes(x, starts, lengths[:n], k) for k in range(5)]
        pieces.append((i % 2, len(a), prefixes, [penalties(n, row, t, a, b, s) for s in (12, 13)]))
    for j in (0, 1):
        for fold in (0, 1):
            train = [r for r in pieces if r[0] != fold]
            test = [r for r in pieces if r[0] == fold]
            pairs = sum(z[1] for z in test)
            cap = 83 * pairs // 46750
            observed = np.vstack([r[3][j] for r in test])
            fitted = np.vstack([r[3][j] for r in train])
            phase = fitted.sum(axis=0).argmin()
            print(
                "speed", 12 + j, "test fold", fold, "pairs", pairs, "cap", cap, "adaptive", observed.min(axis=1).sum()
            )
            _, ids = choices(fitted)
            for size in (1, 2, 3, 4):
                subset = phases(ids[size - 1])
                print("repertoire", subset, "test adaptive", observed[:, subset].min(axis=1).sum())
            for k in range(5):
                src = np.concatenate([r[2][k] for r in train])
                dst = np.concatenate([r[2][k] for r in test])
                hist = np.zeros((18**k, 17), dtype=np.int64)
                np.add.at(hist, src, fitted)
                choice = hist.argmin(axis=1)
                missing = np.bincount(src, minlength=18**k) == 0
                choice[missing] = phase
                pred = observed[np.arange(len(observed)), choice[dst]].sum()
                print("prefix", k, "test cost", pred, "unseen fragments", missing[dst].sum())


if __name__ == "__main__":
    main()
