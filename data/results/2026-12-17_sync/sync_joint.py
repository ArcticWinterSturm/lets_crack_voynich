"""Enumerate compatible one-step synchronization constraints on a common table."""

from itertools import product
from readers import (
    ROOT,
    Path,
    argparse,
    read,
    save,
    alphabets,
    board,
    match,
    ALL,
    HOMES,
    LETTERS,
    steps,
    segment,
    np,
    POS,
    Counter,
)


def assignment(abc, desired, offset):
    row = board(offset, abc)
    fixed = {}
    for w, j in desired.items():
        p = (j - offset) % 68
        k = p % 17
        if k in fixed or (p, j, w) not in row[k]:
            return None
        fixed[k] = [(p, j, w)]
    return match([fixed.get(k, x) for k, x in enumerate(row)], ALL)


def solve(abc, desired):
    if len({j % 17 for j in desired.values()}) != len(desired):
        return False
    return all(assignment(abc, desired, s) is not None for s in range(68))


def table(abc, h, desired):
    jump = np.empty((17, 68), dtype=np.int16)
    plain = np.empty_like(jump)
    forward = []
    for s in range(68):
        row = assignment(abc, desired, (s - h) % 68)
        assert len(row) == 17 and {w for p, j, w in row.values()} == set(abc)
        for k, (p, j, w) in row.items():
            assert p % 17 == k and steps(h, 0)[0][s][p] == j and desired.get(w, j) == j
            jump[abc.index(w), s] = j
            plain[abc.index(w), s] = k
            forward.append(dict(start=s + 1, input=LETTERS[k], spoke=p + 1, unit=w, after=j + 1))
    return jump, plain, forward


def run(out):
    data = []
    maxima = []
    for mode, abc in alphabets():
        targets = {
            r["sign"]: tuple(int(x) - 1 for x in r["full"].split())
            for r in read(out, "possible.tsv")
            if r["mode"] == mode and r["full"] != "-"
        }
        groups = Counter()
        examples = {}
        successes = []
        for entry in product(*[t if w == "q" else (None,) + t for w, t in targets.items()]):
            desired = {w: j for w, j in zip(targets, entry) if j is not None}
            if not solve(abc, desired):
                continue
            successes.append(desired)
            tag = "".join(sorted(desired))
            groups[tag] += 1
            examples.setdefault(tag, desired)
        maxn = max(map(len, successes))
        print(mode, len(successes), "largest including q", maxn, "examples", sum(len(d) == maxn for d in successes))
        for tag, n in sorted(groups.items(), key=lambda x: (-len(x[0]), x[0])):
            d = examples[tag]
            data.append(dict(mode=mode, signs=tag, count=n, example=" ".join(f"{w}={j+1}" for w, j in d.items())))
            if len(tag) == maxn:
                print(data[-1])
        for d in successes:
            if len(d) == maxn:
                maxima.append(dict(mode=mode, targets=" ".join(f"{w}={j+1}" for w, j in d.items())))
        if mode == "left_p":
            best = max(successes, key=lambda d: (len(d), "p" in d, "t" in d, "y" in d))
            h = 18
            jump, plain, forward = table(abc, h, best)
            save(out / "example_key.tsv", forward)
            print("chosen at home 19", best.keys(), [j + 1 for j in best.values()])
            for word in ("pdaiin", "ydaiin", "tdaiin", "fdaiin", "qokeedy"):
                x = POS
                trace = []
                for w in segment(abc, word):
                    i = abc.index(w)
                    letters = "".join(LETTERS[k] for k in sorted(set(plain[i, x])))
                    x = jump[i, x]
                    trace.append((w, letters, len(set(x)), int(x[0]) + 1))
                print(word, trace)
    save(out / "joint.tsv", data)
    save(out / "largest.tsv", maxima)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
