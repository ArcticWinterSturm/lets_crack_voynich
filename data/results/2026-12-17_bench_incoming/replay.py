"""I544: isolate incoming-pointer effects; run with Python from the repo root."""

import csv
import itertools
import re
import sys
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
from random import Random

SOURCE = Path(__file__).resolve().parents[1] / "2026-12-16_benchreader"
sys.path.insert(0, str(SOURCE))
from layout import segments  # noqa: E402


def table():
    """Read the public table independently of the project encoder."""
    rows = (SOURCE / "README.md").read_text(encoding="utf-8").splitlines()
    head, middle, tail = [
        next(row.split()[1:] for row in rows if row.startswith(label + "  "))
        for label in ("head", "middle", "tail")
    ]
    assert len(head) == len(middle) == len(tail) == 17
    out = {}
    for size in (2, 3, 4):
        bands = [head] + [middle] * (size - 2) + [tail]
        for indices in itertools.product(range(17), repeat=size):
            pieces = tuple(band[i] for band, i in zip(bands, indices))
            out["".join(pieces)] = tuple(zip(indices, pieces))
    assert len(out) == 88723
    return out


PATHS = table()
ALL = frozenset(range(17))


@cache
def mask(word, reset):
    path = PATHS.get(re.sub(r"c([ktpf])h", r"\1", word))
    if not path:
        return frozenset()
    allowed = set()
    for start in ALL:
        pointer, emitted = start, ""
        for index, piece in path:
            mark = index < pointer and piece[-1] in "ktpf"
            emitted += piece[:-1] + "c" + piece[-1] + "h" if mark else piece
            pointer = 0 if reset and mark else index
        if emitted == word:
            allowed.add(start)
    return frozenset(allowed)


def check(archive):
    counts = Counter()
    classes = [defaultdict(list), defaultdict(list)]
    for row, start, words in segments():
        prev = 0
        size = 0
        position = int(row["odd"])
        width = len(row["real"].split())
        local, fresh = [], []
        for i, word in enumerate(words, start + 1):
            path = PATHS.get(re.sub(r"c([ktpf])h", r"\1", word))
            allowed = mask(word, True)
            carry = mask(word, False)
            ok = bool(allowed) if prev is None else prev in allowed
            alt = bool(carry) if prev is None else prev in carry
            home = 0 in allowed
            observed = [row["page"], row["line"], str(i), str(position), word,
                        "?" if prev is None else str(prev), str(int(bool(path))), str(int(ok)), str(int(alt))]
            assert next(archive) == observed, observed
            counts["total"] += 1
            local.append(ok)
            fresh.append(home)
            # An unsplittable predecessor supplies '?' in I544. A previous
            # shape with illegal marks still has a tail for the LOCAL test.
            if i > start + 1 and prev is not None and allowed and allowed != ALL:
                counts["passes_sensitive"] += ok
                counts["lost_at_home"] += ok and not home
                counts["gained_at_home"] += home and not ok
            if i > start + 1 and prev is not None and path:
                classes[position][row["page"], 4 * (i - 1) // width, size].append((prev, allowed))
            prev = path[-1][0] if path else None
            size = len(path) if path else 0
        counts["reset_local"] += sum(local)
        counts["home_local"] += sum(fresh)
        counts["reset_intact"] += all(local)
        counts["home_intact"] += all(fresh)
    assert next(archive, None) is None
    return counts, classes


def matched(cells):
    """Conditional expectation and an upper-tail check for actual tail advantage."""
    rng = Random(54417)
    trials = [0] * 1999
    n = observed = 0
    expected = 0.0
    for pairs in cells.values():
        use = [(t, v) for t, v in pairs if v and v != ALL]
        if not use:
            continue
        n += len(use)
        observed += sum(tail in valid for tail, valid in use)
        tails = [t for t, _ in pairs]
        expected += sum(t in valid for _, valid in use for t in tails) / len(pairs)
        if len(set(tails)) == 1:
            fixed = sum(t in valid for t, valid in use)
            trials = [x + fixed for x in trials]
        else:
            for i in range(len(trials)):
                rng.shuffle(tails)
                trials[i] += sum(t in valid for t, (_, valid) in zip(tails, pairs) if valid and valid != ALL)
    print(f"n={n} observed={observed} mean={expected:.2f} draws_ge={sum(x >= observed for x in trials)}/1999")


if __name__ == "__main__":
    with (SOURCE / "words.tsv").open(encoding="utf-8") as stream:
        archive = csv.reader(stream, delimiter="\t")
        next(archive)
        result, groups = check(archive)
    assert (result["total"], result["reset_local"], result["home_local"]) == (22782, 11701, 11952)
    assert (result["reset_intact"], result["home_intact"]) == (84, 98)
    assert (result["passes_sensitive"], result["lost_at_home"], result["gained_at_home"]) == (147, 25, 321)
    for k, v in sorted(result.items()):
        print(k, v)
    for split, group in enumerate(groups):
        print("split", split, end=" ")
        matched(group)
