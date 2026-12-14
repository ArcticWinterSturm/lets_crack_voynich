"""Verify fitted policies with absolute pointers and tabulate controls."""

import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from bipartition import encode
from class_forecast import loss, transitions
from plain import BUDGET, DEALS, LIMIT, TEST, TRAIN, inputs, latin17, planted, rings, targets


def write(slots, policy, letters):
    pos = [0, 0]
    last = 1
    out = []
    fallback = 0
    for target in letters:
        prev = pos[last]
        delta = (int(target) - prev) % 17
        key = policy[17 * last + delta]
        for j in range(8):
            action = (key + j) % 8
            p = (prev + delta + 17 * (action // 2)) % 68
            assert p % 17 == target
            k = action % 2
            h = slots[1][(p - prev - (13, 32)[last]) % 68][0]
            text = h + slots[3 + k][(p - pos[k]) % 68][int(bool(h))]
            if text and "@" not in text:
                pos[k] = p
                last = k
                out.append(text)
                fallback += int(j != 0)
                break
        else:
            raise ValueError("no legal copy")
    assert len(out) == len(letters)
    return "".join(out), fallback, out


def submatrix(table, core):
    if not core:
        return table
    keep = [j for j in range(11) if j not in (4, 7)]
    return table[np.ix_(keep, keep)]


def calc(ref, output, core):
    counts = submatrix(transitions([encode(output)]), core)
    sums = counts.sum(axis=1, keepdims=True)
    uniform = np.full(counts.shape, 1.0 / len(counts))
    fitted = np.divide(counts, sums, out=uniform.copy(), where=sums != 0)
    return float(loss(submatrix(ref, core), 0.99 * fitted + 0.01 * uniform))


def histogram(label, blocks):
    counts = Counter()
    for word in blocks:
        for unit in re.findall("e+|i+|c[ktpf]h", word):
            counts[unit[0] if unit[0] == "c" else unit[0] + str(min(4, len(unit)))] += 1
    print(
        label,
        "e 1 2 3 4+, i 1 2 3 4+, benches",
        *[counts[key] for key in ["e1", "e2", "e3", "e4", "i1", "i2", "i3", "i4", "c"]],
    )


def main():
    directory = Path(sys.argv[1])
    print("order", latin17.LETTERS17, "train", LIMIT, TRAIN, "test", TEST, latin17.PLANT_TEXT)
    print("deals", DEALS, "budget per restart", BUDGET, "restarts", 2, "plant", "".join(map(str, planted())))
    core = "--core" in sys.argv
    prefix = "core_" if core else ""
    sample = list(targets(core))
    ref = []
    for f in (0, 1):
        rows = [row for parity, page, row, w in sample if parity == f]
        ref.append(transitions(rows))
        print(
            "parity",
            f,
            "pages",
            len({p for h, p, _, _ in sample if h == f}),
            "lines",
            len(rows),
            "pairs",
            submatrix(ref[f], core).sum(),
        )
        histogram("manuscript " + str(f), (w for h, p, row, words in sample if h == f for w in words))
    wheels = list(rings())
    for f in (0, 1):
        text = inputs(f)
        assert all(Counter(x) == Counter(y) for x, y in zip(*text))
        plant = [transitions([encode(write(wheels[0], planted(), v)[0])]) for v in text[0]]
        values = {}
        records = (directory / f"{prefix}fit{f}_run.txt").read_text().splitlines()
        for row in records:
            parity, d, c, m, code, tr, te = row.split()
            assert int(parity) == f
            values[int(d), int(c), int(m)] = ([int(i) for i in code], float(tr), float(te))
        assert len(values) == len(records) == 4 * (DEALS + 1)
        for c in (0, 1):
            train, test = plant if c else (ref[1 - f], ref[f])
            for m in (0, 1):
                policy, fit, score = values[0, c, m]
                controls = [values[z, c, m][-1] for z in range(1, DEALS + 1)]
                print(
                    "test",
                    f,
                    "planted",
                    c,
                    "shuffled",
                    m,
                    "fit",
                    fit,
                    "test",
                    score,
                    "best redeal",
                    min(controls),
                    "median",
                    round(float(np.median(controls)), 8),
                    "as good",
                    sum(t <= score + 1e-9 for t in controls),
                    "of",
                    DEALS,
                )
                best = 1 + int(np.argmin(controls))
                for z in (0, best):
                    policy, fit, score = values[z, c, m]
                    for letters, target, expected in zip(text[m], (train, test), (fit, score)):
                        raw, fallback, pieces = write(wheels[z], policy, letters)
                        assert abs(calc(target, raw, core) - expected) < 1e-8
                    if z == 0 and m == 0:
                        print(
                            "fixed policy",
                            f,
                            c,
                            "fallback",
                            fallback,
                            "of",
                            TEST,
                            "cost on shuffled input",
                            round(calc(test, write(wheels[z], policy, text[1][1])[0], core), 8),
                        )
                        if not c:
                            histogram("emitted " + str(f), [raw])
                            print("input", "".join(latin17.LETTERS17[k] for k in letters[:30]))
                            print("output", "|".join(pieces[:30]))
                            (directory / f"{prefix}literal{f}_run.txt").write_text(raw + "\n")
        print("absolute checks", f, 16, "passed")


if __name__ == "__main__":
    main()
