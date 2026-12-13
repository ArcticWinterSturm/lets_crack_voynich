"""Which part of a group predicts the next onset beyond its final EVA character?"""

from collections import Counter, defaultdict

import numpy as np
from mirror import fragments
from textcue import corpus


def features(w):
    return ["", w[-1], w[:1] + w[-1], w[:2] + "|" + w[-1], w[-2:], w, w]


def compute(rows, folds):
    for fold in [0, 1]:
        counts = defaultdict(Counter)
        for p, w, b in rows:
            if folds[p] != fold:
                for i, x in enumerate(features(w)):
                    counts[i, x][b[0]] += 1
        for p, w, b in rows:
            if folds[p] == fold:
                pred = []
                for i, x in enumerate(features(w)):
                    c = counts[i, x]
                    parent = pred[2] if i == 6 else pred[1] if i > 1 else pred[0] if i else np.ones(26) / 26
                    v = np.array([c[chr(97 + j)] for j in range(26)])
                    pred.append((v + 20 * parent) / (v.sum() + 20))
                yield p, w, b[0], np.log2(np.array(pred))


def analyze(obs):
    groups = defaultdict(list)
    for p, w, c, m in obs:
        groups[p, w[-1]].append((w, c, m))
    n = 0
    score = np.zeros(7)
    by = Counter()
    effects = Counter()
    pages = Counter()
    for (p, last), seq in groups.items():
        if len(seq) < 2:
            continue
        n += len(seq)
        for w, c, m in seq:
            v = m[:, ord(c) - 97]
            score += v
            pages[p] += v[2] - v[1]
            by[w[0], last, c] += v[2] - v[1]
            effects[w] += v[5] - v[1]
    print(n, np.round((score - score[1]) / n, 6), "positive pages", sum(v > 0 for v in pages.values()), len(pages))
    print("first,last,next", [(k, round(float(v), 1)) for k, v in by.most_common(10)])
    print("full", [(k, round(float(v), 1)) for k, v in effects.most_common(10)], flush=True)


if __name__ == "__main__":
    rows, folds = corpus(list(fragments()))
    obs = [x for x in rows if x[1] != x[2]]
    analyze(compute(obs, folds))
