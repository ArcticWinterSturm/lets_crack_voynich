"""Is the number of required starts specific to the earlier fitted key?"""

import random
import sys

import numpy as np
from settings import KEY, boundaries, choices, corpora, fragments, penalties, phases, source


def trials():
    yield KEY
    rng = random.Random(175732)
    for _ in range(19):
        yield "".join(rng.sample(KEY, len(KEY)))


def main():
    lengths = boundaries()
    pieces = []
    for i, doc in enumerate(corpora.texts("latin")):
        x = np.array([v for w in source(doc) for v in w])
        pieces.append((i % 2, fragments(x, lengths)))
    for speed in map(int, sys.argv[1:] or [12, 13]):
        for fold in [0, 1]:
            train = [r for i, r in pieces if i != fold]
            test = [r for i, r in pieces if i == fold]
            cap = 83 * sum(len(r[1]) for r in test) // 46750
            results = []
            for key in trials():
                costs = np.vstack([penalties(*row, speed, key) for row in train])
                held = np.vstack([penalties(*row, speed, key) for row in test])
                _, ids = choices(costs)
                scores = [int(held[:, phases(i)].min(axis=1).sum()) for i in ids[:4]]
                print("trial", speed, fold, key, cap, *scores)
                results.append(scores)
            for k in (1, 2, 3, 4):
                ref = results[0][k - 1]
                null = sorted(row[k - 1] for row in results[1:])
                print(
                    "summary",
                    speed,
                    fold,
                    k,
                    "cap",
                    cap,
                    "fitted",
                    ref,
                    "min median max",
                    null[0],
                    null[9],
                    null[-1],
                    "at most fitted cost",
                    sum(x <= ref for x in null),
                    "pass",
                    sum(x <= cap for x in null),
                    "of",
                    len(null),
                    flush=True,
                )


if __name__ == "__main__":
    main()
