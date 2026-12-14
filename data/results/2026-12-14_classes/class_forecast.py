"""Predict within-group transition frequencies directly from the measured wheel."""

import itertools
from collections import Counter, defaultdict
from functools import lru_cache

import numpy as np
from bipartition import NAMES, encode, words
from box.wheel.knife import SPECIAL
from flow_data import corpus
from mirror import Discs, cut, layout

K = 11
RINGS = (1, 3, 4)
TRIALS = 199


@lru_cache(None)
def convert(w):
    return encode(w)


def tables(device, items, atom=cut.UNIT, whole=False):
    """Count every legal single move and every pair of consecutive moves once."""
    slots = layout(device, atom, False, inscriptions=items)
    if whole:
        outer = device.standing(0, "drawn")
        for i in range(68):
            hit = outer.on_spoke(i)[1]
            if hit:
                slots[1][i] = ("".join(a.text for a in items[1][hit.item]), "")
    # Store class sequence multiplicities at both sides of each state.
    inflow = np.zeros((K, 136), int)
    outflow = np.zeros((136, K), int)
    local_in = np.zeros((136, K * K), int)
    local_out = np.zeros((136, K * K), int)
    starts = []
    ends = []
    a = []
    b = []
    src = []
    dst = []
    pair = []
    for gap, last in itertools.product(range(68), (3, 4)):
        s = 2 * gap + last - 3
        outer = 13 if last == 3 else gap + 32
        for p in range(68):
            head = slots[1][(p - outer) % 68][0]
            for r, old, t in ((3, 0, 2 * ((gap - p) % 68)), (4, gap, 2 * p + 1)):
                w = head + slots[r][(p - old) % 68][int(bool(head))]
                if not w or "@" in w:
                    continue
                # No ch, sh or benched glyph may be split across moves.
                assert not w.startswith("h") and not w.endswith("c")
                z = convert(w)
                starts.append(s)
                ends.append(t)
                a.append(z[0])
                b.append(z[-1])
                for i, j in itertools.pairwise(z):
                    src.append(s)
                    dst.append(t)
                    pair.append(i * K + j)
    np.add.at(inflow, (b, ends), 1)
    np.add.at(outflow, (starts, a), 1)
    np.add.at(local_in, (dst, pair), 1)
    np.add.at(local_out, (src, pair), 1)
    within = local_in.sum(axis=0).reshape(K, K)
    both = outflow.sum(axis=1) @ local_in + inflow.sum(axis=0) @ local_out
    joint = inflow @ outflow
    for i in [4, 7]:
        joint[i, i] = 0
    return within, both.reshape(K, K) + joint


def shuffle(items, rng):
    result = {}
    for ring, spans in items.items():
        pools = defaultdict(list)
        row = list(spans)
        for i, span in enumerate(row):
            if not any(a.text in SPECIAL for a in span):
                pools[len(span)].append(i)
        for ix in pools.values():
            for i, j in zip(ix, rng.permutation(ix)):
                row[i] = spans[j]
        result[ring] = row
    return result


def transitions(groups):
    c = Counter(edge for z in groups for edge in itertools.pairwise(z))
    return np.array([[c[i, j] for j in range(K)] for i in range(K)])


def model(c, eps):
    n = c.sum(axis=-1, keepdims=True)
    return (1 - eps) * np.divide(c, n, out=np.full(c.shape, 1 / K), where=n != 0) + eps / K


def loss(counts, p):
    return -(counts * np.log2(p)).sum(axis=(-2, -1)) / counts.sum()


def report(key, test, options, eps):
    scores = loss(test, model(options, eps))
    print(
        key,
        "noise",
        eps,
        "pairs",
        test.sum(),
        "bits",
        round(float(scores[0]), 6),
        "control median",
        round(float(np.median(scores[1:])), 6),
        "as good",
        sum(scores[1:] <= scores[0] + 1e-12),
        "of",
        len(scores) - 1,
    )


def contrast_variants(device, items, physical, target):
    # Every possible outer-head and inner-piece combination, even unaligned.
    slots = layout(device, cut.UNIT, False, inscriptions=items)
    variants = set()
    for head, _ in slots[1]:
        for inner in slots[3] + slots[4]:
            w = head + inner[int(bool(head))]
            if not w or "@" in w:
                continue
            variants.add(w)
    print("outer cuts containing i", sorted({h for h, t in slots[1] if "i" in h}))
    print("inner cuts containing i", sorted({w for k in (3, 4) for pair in slots[k] for w in pair if "i" in w}))
    print(
        "all combinations",
        len(variants),
        "contain i",
        sum("i" in w for w in variants),
        "i outside aiin",
        sum("i" in w.replace("aiin", "") for w in variants),
    )
    print(
        "intact items with aiir",
        ["".join(a.text for a in w) for k in RINGS for w in items[k] if "aiir" in "".join(a.text for a in w)],
    )
    for i, j in zip(*np.where((target > 0) & (physical[1] == 0))):
        print("absent", NAMES[i], NAMES[j], target[i, j])
    for name, pair in [
        ("unit", physical),
        ("sign", tables(device, None, cut.SIGN)),
        ("whole outer", tables(device, items, whole=True)),
    ]:
        for sample, matrix in [
            ("local", target),
            (
                "canonical",
                transitions(encode(w) for loc, _, gs in corpus("zl") if not loc.startswith("f57v.") for w in gs),
            ),
        ]:
            print(
                name,
                sample,
                "pairs",
                matrix.sum(),
                "missing",
                matrix[pair[1] == 0].sum(),
                "i to l class",
                matrix[7, 9],
                "model i to l class",
                pair[1][7, 9],
                "bits",
                round(float(loss(matrix, model(pair[1], 0.01))), 6),
            )
    print(
        "pairs after i",
        target[7].sum(),
        "other than n",
        target[7].sum() - target[7, 8],
        "model other than n",
        physical[1][7].sum() - physical[1][7, 8],
    )


def main():
    device = Discs.drawn()
    items = {r: cut.ring_atoms(r, cut.UNIT) for r in RINGS}
    intact = transitions(
        [encode("".join(a.text for a in w)) for k in RINGS for w in items[k] if not any("@" in a.text for a in w)]
    )
    target = transitions(w for page, w in words())
    assert intact.sum() == 185 and target.sum() == 124528
    rng = np.random.default_rng(140616)
    physical = tables(device, items)
    assert physical[0].sum() == 24497 and physical[1].sum() == 7921315
    contrast_variants(device, items, physical, target)
    draws = [physical] + [tables(device, shuffle(items, rng)) for _ in range(TRIALS)]
    single, double = (np.stack(m) for m in zip(*draws))
    print("order", *NAMES)
    for name, c in [("manuscript", target), ("intact", intact), ("one", single[0]), ("two", double[0])]:
        print(
            name,
            "seen cells",
            np.count_nonzero(c),
            "of",
            K * K,
            "missing pair mass",
            target[c == 0].sum(),
            "of",
            target.sum(),
        )
        for i, row in enumerate(c):
            print(name, NAMES[i], *row)
    print("empirical conditional entropy", round(float(loss(target, np.maximum(model(target, 0.0), 1e-30))), 6))
    for eps in (0.01, 0.001, 0.05):
        print("intact noise", eps, "bits", round(float(loss(target, model(intact, eps))), 6))
        report("one", target, single, eps)
        report("two", target, double, eps)
    # Synthetic response counts for independent events with the same row exposure.
    truth = model(double[0], 0.01)
    plant = np.array([rng.multinomial(int(n), p) for n, p in zip(target.sum(axis=1), truth)])
    report("planted", plant, double, 0.01)
    for i, k in enumerate(NAMES):
        r = target[i]
        p = truth[i]
        j = r.argmax()
        print(
            "row",
            k,
            "largest",
            NAMES[j],
            r[j],
            "of",
            r.sum(),
            "predicted",
            round(float(p[j]), 5),
            "model top",
            NAMES[p.argmax()],
            "loss",
            round(float(loss(r[None, :], p[None, :])), 6),
        )
    for k in sorted(range(K * K), key=lambda j: -target.flat[j])[:12]:
        i, j = divmod(k, K)
        print(
            "common",
            NAMES[i],
            NAMES[j],
            "observed",
            round(float(target[i, j] / target[i].sum()), 5),
            "intact",
            round(float(model(intact, 0.01)[i, j]), 5),
            "one",
            round(float(model(single[0], 0.01)[i, j]), 5),
            "two",
            round(float(truth[i, j]), 5),
        )


if __name__ == "__main__":
    main()
