"""Compare equal miss budgets against equal effective thresholds in I532."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from random import Random
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/archive")]
from f66r_column_latin import Search, pattern  # noqa: E402

# I532 centre_run.txt, independent of the ink and of the ring's physical order.
ROWS = [
    tuple(s.split()) for s in (
        "o t o d ar am", "o p ar air d l y", "o l k e e d al", "o t ar d al y",
        "ar al ar ar", "o k e e l y", "o cfh o r", "o k e ar", "ar k al d y",
    )
]
USE = ROWS[:4] + ROWS[5:]
SEED = 53217
N = 394


def latin():
    """The battery has already applied the j/v/w folds. Check the remaining Latin17 fold."""
    raw = json.loads((ROOT / "scripts/box/battery/data/latin.json").read_text(encoding="utf-8"))["forms"]
    folded = sorted({w.translate(str.maketrans("ykqxzp", "iccssf")) for w in raw})
    assert len(raw) == 29847 and len(folded) == 29638
    assert set("".join(folded)) <= set("abcdefghilmnorstu")
    return Search(folded)


def score(search, rows, misses, cap=0):
    _, solutions, cut = search.best(rows, max_skips=misses, signs_given=True, count_cap=cap)
    if cut:
        raise RuntimeError("Search hit the node cap; no result reported.")
    return solutions


def swap_pair(words, rng):
    """Swap two letter identities on three rows, preserving the entire marginal histogram."""
    letters = sorted(set("".join(words)))
    rng.shuffle(letters)
    for a, b in combinations(letters, 2):
        affected = [i for i, word in enumerate(words) if a in word or b in word]
        if len(affected) < 6:
            continue
        rng.shuffle(affected)
        for changed in combinations(affected, 3):
            group = "".join(words[i] for i in changed)
            if group.count(a) != group.count(b):
                continue
            swap = str.maketrans(a + b, b + a)
            other = [w.translate(swap) if i in changed else w for i, w in enumerate(words)]
            assert Counter("".join(other)) == Counter("".join(words))
            assert [pattern(w) for w in other] == [pattern(w) for w in words]
            assert sum(x != y for x, y in zip(words, other)) == 3
            return other
    return None


def paired(search):
    rng = Random(SEED)
    pools = [search.candidates(row) for row in USE]
    assert all(pools) and not search.candidates(ROWS[4])
    for _ in range(N):
        while True:
            words = [rng.choice(pool) for pool in pools]
            letters = sorted(set("".join(words)))
            if len(letters) != 14:
                continue
            other = swap_pair(words, rng)
            if other:
                break
        # An arbitrary common relabelling of signs is immaterial to this solver.
        a, b = rng.sample(letters, 2)
        yield words, other, a + b + a + a


def main():
    search = latin()
    assert not score(search, ROWS, 2) and not score(search, USE, 2)
    print("real: no fit at 7/9 or 6/8")
    total = Counter()
    for words, other, impossible in paired(search):
        assert pattern(impossible) == pattern(ROWS[4])
        for name, rows in [("one", words), ("two", other)]:
            strict = bool(score(search, rows, 1))
            loose = bool(score(search, rows, 2))
            full = bool(score(search, rows[:4] + [impossible] + rows[4:], 2))
            assert strict == full and (loose or not strict)
            total[name, "7/9"] += full
            total[name, "6/8"] += loose
            total[name, "7/8"] += strict
        total["multiple"] += score(search, words, 0, cap=2) > 1
    print("panels", N, "seed", SEED)
    for name in ["one", "two"]:
        print(name, *(f"{gate}: {total[name, gate]}" for gate in ["7/9", "6/8", "7/8"]))
    print("multiple perfect mappings in one-key plants:", total["multiple"])


if __name__ == "__main__":
    main()
