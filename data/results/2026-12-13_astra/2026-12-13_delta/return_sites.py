"""Look for exceptions to the proposed ytaiin loop throughout joined text."""

import re
from collections import Counter, defaultdict

from orientation import KEYS, corpus, machine, normal
from return_windows import narrow
from spoke_length import boundary
from wheel_return import LOOP


def sites():
    for loc, _, parts in corpus():
        text = "".join(parts)
        marks = {0: 0}
        for part in parts:
            marks[max(marks) + len(part)] = len(marks)
        for m in re.finditer(r"ytai{1,3}n", text):
            a, x, b = text[: m.start()], m[0], text[m.end() :]
            label = "inside"
            if m.start() in marks and m.end() in marks:
                label = "group" if marks[m.end()] - marks[m.start()] == 1 else "several"
            yield loc, label, normal(a), x, normal(b)


def survey(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}
    left, right = [boundary(r, rev, ids) for rev in (False, True)]
    labels = ["any", "input", "moves", "return"]
    arcs = defaultdict(lambda: [0] * len(labels))
    for s, u in ids.items():
        for t, z in r.walk(s, "ytaiin"):
            c = arcs[u]
            c[0] |= ids[t]
            if tuple(d % 17 for d in z) == (13, 14, 7):
                c[1] |= ids[t]
            if z == LOOP:
                c[2] |= ids[t]
                if r.replay(z, (0, *s))[0] == (0, *s):
                    c[3] |= ids[t]
            else:
                assert r.replay(z, (0, *s))[0] != (0, *s)

    def assess(a, b):
        score = Counter()
        exceptions = {}
        ends = narrow(right, b[::-1])
        for i, m in narrow(left, a):
            targets = [0] * len(labels)
            for u, choices in arcs.items():
                if u & m:
                    for idx, v in enumerate(choices):
                        targets[idx] |= v
            for j, q in ends:
                if not q & targets[0]:
                    break
                for name, row in zip(labels, targets):
                    if not row & q:
                        v = i + j, i, j
                        if name not in exceptions or v < exceptions[name]:
                            exceptions[name] = v
        for w in [3, 6, 9, 12, 10000]:
            x = left(a[-w:])
            y = right(b[:w][::-1])
            for idx, name in enumerate(labels):
                score[w, name] = int(any(u & x and z[idx] & y for u, z in arcs.items()))
        return exceptions, score

    return assess


def main():
    data = list(sites())
    print(Counter((z, x, a.endswith("n")) for loc, z, a, x, b in data))
    for k in KEYS:
        assess = survey(machine(k))
        for label in ("group", "several", "inside", "after n"):
            total = Counter()
            bad = Counter()
            n = 0
            for loc, z, a, x, b in data:
                if z != label and not (label == "after n" and a.endswith("n")):
                    continue
                n += 1
                ex, scores = assess(a, b)
                total.update(scores)
                bad.update(ex.keys())
                if "return" in ex and label != "after n":
                    for reason in dict.fromkeys(ex.values()):
                        _, i, j = reason
                        print(
                            k,
                            loc,
                            z,
                            a[len(a) - i :] + "[" + x + "]" + b[:j],
                            ",".join(l for l, v in ex.items() if v == reason),
                        )
            print(k, label, n, "at least one failure", bad)
            for w in [3, 6, 9, 12, 10000]:
                print(w, *[total[w, c] for c in ("any", "input", "moves", "return")])


if __name__ == "__main__":
    main()
