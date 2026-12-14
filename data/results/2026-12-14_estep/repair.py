"""Find one shared local repair per fit and replay the unchanged I484 test inputs."""

import itertools
from collections import Counter

import numpy as np

from estep import compatible, delta, fits, graph, paths
from plain import inputs, rings
from replay import write

FORMS = ("qoteedy", "qoteey", "oteey", "oteedy", "tee", "oee")


def edits(fit, path_masks):
    wrong = [j for j, (f, m) in enumerate(zip(fit, path_masks)) if not f & m]
    if len(wrong) > 2:
        return
    allowed = [[k for k in range(8) if (1 << k) & path_masks[j]] for j in wrong]
    for digits in itertools.product(*allowed):
        yield tuple(zip(wrong, digits))


def apply(fit, changes):
    new = fit.copy()
    for j, k in changes:
        new[j] = 1 << k
    return new


def supports(fit, masks):
    return any(all(a & b for a, b in zip(fit, m)) for m in masks)


def reachable(g, fit):
    seen = {1}
    queue = [1]
    for s in queue:
        for _, t, d, _, mask in g[s]:
            if mask & fit[17 * (s % 2) + d % 17] and t not in seen:
                queue.append(t)
                seen.add(t)
    return seen


def differences(seq):
    a = np.asarray(seq, dtype=np.int8)
    return ((a[1:] - a[:-1]) % 17).tobytes()


def main():
    g = graph()
    slots = next(rings())
    records = {w: sorted({(p[0][0], tuple(m)) for p in paths(g, w)
                          if (m := compatible(p))}) for w in FORMS}
    allowed = {w: sorted({m for _, m in records[w]}) for w in FORMS}
    print("order", *FORMS, "and rare qoeeeety")
    target = [(p[0][0], bytes([p[0][2] % 17]) + bytes(delta(p)), m) for p in paths(g, FORMS[0]) if (m := compatible(p))]
    for i, fit in enumerate(fits()):
        candidates = {c for m in allowed[FORMS[0]] for c in edits(fit, m)}
        size = min(map(len, candidates))
        joint = [c for c in sorted(candidates) if len(c) == size
                 and all(supports(apply(fit, c), allowed[w]) for w in FORMS)]
        print("fit", i, "minimum", size, "joint repairs", len(joint), "first", joint[0])
        test = inputs(i % 2)[0][1]
        print("input length", len(test))
        counts = Counter()
        possible = Counter()
        states = []
        viable = []
        diff = differences([0] + test)
        for j, changes in enumerate([()] + joint):
            current = apply(fit, changes)
            policy = [v.bit_length() - 1 for v in current]
            if j:
                seen = reachable(g, current)
                states.append(len(seen))
                windows = {d for s, d, m in target if s in seen and all(a & b for a, b in zip(current, m))}
                starts = set()
                for w in windows:
                    at = diff.find(w)
                    while at >= 0:
                        starts.add(at)
                        at = diff.find(w, at + 1)
                viable.append(len(starts))
                for w in FORMS:
                    possible[w] += supports(current, (m for s, m in records[w] if s in seen))
            text, _, _ = write(slots, policy, test)
            values = [text.count(w) for w in FORMS + ("qoeeeety",)]
            if j < 2:
                print("first" if j else "original", *values)
            if j:
                counts.update(k for k, v in enumerate(values) if v)
        print("reachable states", states)
        print("qoteedy candidate input starts if the incoming state is free", viable)
        print("joint repairs allowing from reachable states", *[possible[w] for w in FORMS])
        print("joint repairs producing at least one", *[counts[k] for k in range(len(FORMS) + 1)])


if __name__ == "__main__":
    main()
