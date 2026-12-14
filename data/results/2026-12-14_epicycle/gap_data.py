"""One marked bench per type. Shift it among all atom boundaries after q."""

import random
import re
import sys
from pathlib import Path

from flow_data import compact
from orbit_data import Mirror, clock, corpora, latin17, qwindows, states, synth
from orientation import corpus
from rigid_report import tables

BENCH = re.compile("c([kfpt])h")


def moves():
    rings = Mirror(False).rings
    graph = states(rings, 32)
    for u in range(136):
        g = u // 2
        for d in range(68):
            p = (g * (u % 2) + d) % 68
            if rings[1][(d - 32) % 68][0]:
                continue
            for k, old in enumerate([0, g]):
                if not rings[3 + k][(p - old) % 68][0]:
                    v = 2 * (p if k else (g - p) % 68) + k
                    graph[u, d % 17].append((v, d, "~"))
    return graph


def plant():
    text = [
        c
        for row in corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
        for word in row
        for c in latin17.fold(word)
    ]
    seen = set()
    for x in synth(moves(), text, clock(13), 570013):
        for w in qwindows(x):
            if w.count("~") == 1 and w not in seen:
                yield w
                seen.add(w)
                if len(seen) == 254:
                    return


def atomize(w):
    return re.findall("ch|sh|.", w)


def choices(w):
    if "~" in w:
        a, b = w.split("~")
        k = "k"
    else:
        a, k, b = BENCH.split(w)
    left, right = atomize(a), atomize(b)
    seq = left + right
    cut = len(left)
    assert a.startswith("q")
    at = ["".join(seq[:i]) + "~" + "".join(seq[i:]) for i in range(1, len(seq) + 1)]
    following = [(seq + ["q"])[i] for i in range(1, len(seq) + 1)]
    return cut - 1, following, at, [a + t + b for t in ["", k, "ch", "ch" + k, k + "ch"]]


def samples(work):
    data = []
    for line in (work / "strata0").read_text().splitlines():
        _, n, w = line.split()
        if len(BENCH.findall(w)) == 1:
            data.append((0, w, int(n)))
    for w in plant():
        data.append((1, w, 1))
    return data


def rules(work):
    data = tables([work / f"rotations{i}" for i in range(3)])
    for line in (work / "turns").read_text().splitlines():
        i, r, s = map(int, line.split())
        v = data[i]
        h, a = max(v, key=lambda key: (v[key][1], v[key][3]))
        yield i, h, a, r, s
    yield 40, 32, 12, 0, 0
    yield 41, 52, 27, 0, 0


def main():
    directory = Path(sys.argv[1])
    items = samples(directory)
    with (directory / "gap-types").open("w") as stream:
        for i, w, n in items:
            print(i, w, n, file=stream)
    with (directory / "gap-rules").open("w") as stream:
        for r in rules(directory):
            print(*r, file=stream)
    out = {}
    for i, w, n in items:
        _, _, at, subs = choices(w)
        out.update(dict.fromkeys(at + subs))
    print("different gap queries", len(out))
    for label in (0, 1):
        chosen = [(w, n) for i, w, n in items if i == label]
        print("source", label, "types", len(chosen), "events", sum(n for w, n in chosen))
    (directory / "gap-words").write_text("".join(x + "\n" for x in out))
    rng = random.Random(57140)
    with (directory / "other-words").open("w") as stream:
        n = 0
        for loc, _, z in corpus():
            x = compact("".join(z))
            if "q" in x or len(x) < 20:
                continue
            start = rng.randrange(len(x) - 19)
            print("!" + x[start : start + 20], file=stream)
            n += 1
        print("fragments without q", n)


if __name__ == "__main__":
    main()
