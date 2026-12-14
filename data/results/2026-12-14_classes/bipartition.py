"""Independent comparison with the glyph classes and partition published by Alejo Malia."""

import itertools
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from box.wheel.two_discs import Discs

# Inside written groups the space is absent. Fix q on side zero to remove complements.
CLASSES = ("q v", "o c", "k t p f", "ch sh z", "e h ckh cfh", "d s x cth cph", "a", "i", "n", "l r m j", "y g b u")
INDEX = {g: i for i, group in enumerate(CLASSES) for g in group.split()}
NAMES = [s.split()[0] for s in CLASSES]
DESIGN = tuple(int(i in (1, 4, 6, 8, 10)) for i in range(11))
MASKS = [(0, *x) for x in itertools.product((0, 1), repeat=10) if any(x)]
PAIRS = list(itertools.combinations(range(11), 2))
CROSS = np.array([[m[i] ^ m[j] for m in MASKS] for i, j in PAIRS], dtype=float)
PUBLISHED = MASKS.index(DESIGN)


def encode(word):
    seq = []
    for g in re.findall("c[ktpf]h|[cs]h|.", word):
        i = INDEX.get(g)
        if i is not None and not (seq and seq[-1] == i and i in (4, 7)):
            seq.append(i)
    return tuple(seq)


def words():
    page = None
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+)>\s*<!", line)
        if p:
            page = p[1]
        entry = re.match(r"^<(f\w+)\.\d+[^>]*>\s+(.+)$", line)
        if not entry or page != entry[1] or page == "f57v":
            continue
        text = re.sub(r"<[^>]*>", "", entry[2])
        text = re.sub(r"\[([^:\]]*)(?::[^\]]*)?\]", r"\1", text)
        text = re.sub(r"\{[^}]*\}|@\d+;?|[!%*]", "", text)
        for group in re.split("[.,]", text.strip()):
            code = encode(group)
            if code:
                yield page, code


def label(j):
    return "".join(k for k, b in zip(NAMES, MASKS[j]) if b)


def vector(parts):
    pairs = Counter((min(x, y), max(x, y)) for w in parts for x, y in itertools.pairwise(w))
    return np.array([pairs[k] for k in PAIRS], dtype=float), sum(pairs.values())


def show(name, parts):
    vec, n = vector(parts)
    a = vec @ CROSS
    hits = np.flatnonzero(a == a.max())
    print(
        name,
        "groups",
        len(parts),
        "with pairs",
        sum(len(w) > 1 for w in parts),
        "steps",
        n,
        "published",
        int(a[PUBLISHED]),
        round(a[PUBLISHED] / n, 6),
        "better",
        int((a > a[PUBLISHED]).sum()),
        "tied",
        int((a == a[PUBLISHED]).sum()),
        "best",
        int(a.max()),
        "maxima",
        len(hits),
        [label(j) for j in hits[:10]],
    )
    return hits


def main():
    print("class names", NAMES, "partition", label(PUBLISHED), "choices", len(MASKS))
    disc = Discs.drawn()
    parts = []
    for ring in (1, 3, 4):
        items = [encode("".join(w)) for w in disc.items(ring) if "@" not in "".join(w)]
        show("ring" + str(ring), items)
        parts += items
    optimum = show("wheel", parts)
    pairs = [w for w in parts if len(w) > 1]
    pool = defaultdict(list)
    sample = list(words())
    print("pages outside f57v", len({page for page, x in sample}))
    rest = [x for page, x in sample]
    show("rest", rest)
    vec, n = vector(rest)
    print("wheel best on rest", [(label(j), int(vec @ CROSS[:, j]), n) for j in optimum])
    for w in rest:
        pool[len(w)].append(w)
    rng = np.random.default_rng(57012)
    target = vector(pairs)[0] @ CROSS[:, PUBLISHED]
    for mode in ("shuffle", "sample"):
        batch = []
        for _ in range(999):
            shuffled = [
                rng.permutation(w) if mode == "shuffle" else pool[len(w)][rng.integers(len(pool[len(w)]))]
                for w in pairs
            ]
            batch.append(vector(shuffled)[0])
        score = np.array(batch) @ CROSS
        print(
            mode,
            len(batch),
            "published median",
            np.median(score[:, PUBLISHED]),
            "at least wheel",
            sum(score[:, PUBLISHED] >= target),
            "published wins including ties",
            sum(score[:, PUBLISHED] == score.max(axis=1)),
            "published wins alone",
            sum(score[:, PUBLISHED] > np.delete(score, PUBLISHED, axis=1).max(axis=1)),
        )


if __name__ == "__main__":
    main()
