"""Reimpose start-state reachability under each candidate's own fixed rule."""

from collections import defaultdict, deque

from delta_lines import ALL, TRAIN, Difference, Discs, blocks, cut, fragments, layout, run

LOCI = ["f86v3.3", "f108v.40", "f75r.38", "f77r.42", "f77r.29"]
HITS = {15: [6, 10, 12], 52: [2, 6, 10, 14]}


def reach(r, allowed=ALL):
    edges = defaultdict(list)
    for (s, c), opts in r.edges.items():
        edges[s].extend(opts)
    zero = (0, 0)
    todo = deque([zero])
    pending = {zero}
    seen = defaultdict(int)
    seen[zero] = allowed
    while todo:
        s = todo.popleft()
        pending.remove(s)
        for w, t, d, k in edges[s]:
            v = seen[s] & r.masks[d, k]
            if v & ~seen[t]:
                seen[t] |= v
                if t not in pending:
                    todo.append(t)
                    pending.add(t)
    return seen


def training(rows):
    return [blocks(rows[l]) for l in LOCI] + [
        [(w, 2 if w in TRAIN[-2:] else 3)] for w in ["qokchy", "okaiin", "chol", "sheol", "qokedy"]
    ]


def fit(r, seqs, initial):
    m = ALL
    for seq in seqs:
        m &= run(r, seq, {s: v & m for s, v in initial.items() if v & m})[0]
        if not m:
            break
    return m


def iter_bits(m):
    while m:
        yield (m & -m).bit_length() - 1
        m &= m - 1


def models(rows, runs):
    rings = layout(Discs.drawn(), cut.UNIT, runs)
    seqs = training(rows)
    for shift, flips in HITS.items():
        for flip in flips:
            r = Difference(rings, shift, flip=flip)
            raw = fit(r, seqs, dict.fromkeys(r.start, ALL))
            states = reach(r, raw)
            m = fit(r, seqs, states)
            yield shift, flip, r, raw, states, m


def main():
    rows = dict(fragments())
    for runs in [True, False]:
        for shift, flip, r, raw, states, m in models(rows, runs):
            aligned = fit(r, training(rows)[:5], {(0, 0): m})
            counts = [run(r, [(w, 3)], {s: v & m for s, v in states.items()})[0] for w in ["or", "dy"]]
            print(
                int(runs),
                shift,
                flip,
                raw.bit_count(),
                m.bit_count(),
                aligned.bit_count(),
                *[v.bit_count() for v in counts],
                (counts[0] & counts[1]).bit_count(),
                ",".join(map(str, iter_bits(m))),
                flush=True,
            )


if __name__ == "__main__":
    main()
