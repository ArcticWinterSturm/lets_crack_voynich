"""Joint resets with a gallows immediately left of an outer ch."""
import argparse
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_sync"))
from readers import WHEEL, ALL, HOMES, LETTERS, alphabets, match, options, save, steps
from alphabet import under

ABC = dict(alphabets())["left_p"]
X = ("k", "t", "p", "f")
WANTED = X + ("ch", "q")
N = range(68)
BENCH = [j for j in N if under(j, 1) == "ch"]
BEAK = [j for j in BENCH if WHEEL.on_spoke(j)[1].under in WHEEL.on_spoke(j)[1].beaked]


def beside():
    for j in BENCH:
        item = WHEEL.on_spoke(j)[1]
        if item.under and (w := item.signs[item.under - 1]) in X:
            yield w, j


def contact(p, j, omit):
    if not (omit and j in BEAK):
        yield under(j, 1)
    yield under(p, 3)
    yield under(p, 4)


@lru_cache(None)
def direct(offset, omit):
    if not omit:
        return options(offset)
    row = [[] for _ in LETTERS]
    for p in N:
        j = (p + offset) % 68
        for w in contact(p, j, omit):
            if w:
                row[p % 17].append((p, j, w))
    return row


def row_for(offset, desired, omit):
    # All extra signs are forced. Any unforced sign must use a direct contact.
    row = [[e for e in cell if e[2] in ABC and e[2] not in desired]
           for cell in direct(offset, omit)]
    for w, j in desired.items():
        p = (j - offset) % 68
        row[p % 17] = [(p, j, w)]
    return match(row, ALL)


@lru_cache(None)
def feasible(items, omit):
    d = dict(items)
    if len({v % 17 for v in d.values()}) < len(d):
        return False
    return all(row_for(o, d, omit) for o in N)


def check(d, extra, omit, write=False):
    # Separate matching on the full physical board, including forced signs.
    h = HOMES[0]
    forward = steps(h, 0)[0]
    key = []
    for s in N:
        mat = np.zeros((17, 17), dtype=np.int8)
        for p, j in enumerate(forward[s]):
            assert j == (s - h + p) % 68
            for w in contact(p, j, omit):
                if w in ABC and d.get(w, j) == j:
                    mat[p % 17, ABC.index(w)] = 1
            for w, dest in extra.items():
                if dest == j and d[w] == j:
                    mat[p % 17, ABC.index(w)] = 1
        if min(maximum_bipartite_matching(csr_matrix(mat))) < 0:
            return False, []
        if write:
            row = row_for((s - h) % 68, d, omit)
            assert {a[2] for a in row.values()} == set(ABC)
            for k, (p, j, w) in sorted(row.items()):
                assert p % 17 == k and forward[s][p] == j == d.get(w, j)
                assert w in contact(p, j, omit) or extra.get(w) == j
                key.append(dict(start=s+1, input=LETTERS[k], spoke=p+1, unit=w, after=j+1))
    return True, key


def candidates(extra, omit, wanted):
    for w in wanted:
        # A fixed destination visits every inner spoke as the start varies.
        inner = all(w in (under(p, 3), under(p, 4)) for p in N)
        yield [j for j in N if inner or extra.get(w) == j or
               (under(j, 1) == w and not (omit and j in BEAK))]


def layouts(actual):
    yield "actual", 0, actual, False, WANTED
    yield "direct", 0, {}, False, WANTED
    for require in (True, False):
        yield "omit_beak", int(require), actual, True, WANTED if require else X + ("q",)
    for i, (p, f) in enumerate(permutations(BENCH, 2)):
        yield "paired", i, {"p": p, "f": f}, False, WANTED
    for i in N:
        yield "rotate", i, {w: (j+i) % 68 for w, j in actual.items()}, False, WANTED


def describe(d):
    return " ".join(f"{w}={j+1}" for w, j in d.items()) or "-"


def expand(key, idx):
    read = {(r['start'], r['unit']): r for r in key}
    for x in X:
        for a, b in [('ch', x), (x, 'ch')]:
            for h in HOMES:
                first = [read[(1 + (s - h + HOMES[0]) % 68, a)] for s in N]
                second = [read[(1 + (r['after']-1 - h + HOMES[0]) % 68, b)] for r in first]
                assert len({r['input'] for r in first}) == 17
                assert len({r['input'] for r in second}) == 1
                yield dict(example=idx, home=h+1, first=a, second=b, from_spoke=first[0]['after'],
                           to_spoke=second[0]['after'], input2=second[0]['input'])


def run(out):
    actual = dict(beside())
    assert actual == {"p": 37, "f": 10} and BEAK == [38]
    print("ch", [j+1 for j in BENCH], "beaked", [j+1 for j in BEAK], describe(actual))
    rows, readings = [], []
    for mode, i, extra, omit, wanted in layouts(actual):
        found = []
        for vals in product(*candidates(extra, omit, wanted)):
            d = dict(zip(wanted, vals))
            ok = feasible(tuple(d.items()), omit)
            independent, key = check(d, extra, omit, mode == 'actual' and ok)
            assert independent == ok
            if ok:
                found.append(describe(d))
                if mode == "actual":
                    save(out / f"key_{len(found)}.tsv", key)
                    readings.extend(expand(key, len(found)))
        rows.append(dict(mode=mode, index=i, extra=describe(extra), require_ch=int('ch' in wanted),
                         count=len(found), solutions=" | ".join(found) or "-"))
    assert len(readings) == 32
    assert [r["input2"] for r in readings[:16]] == [r["input2"] for r in readings[16:]]
    save(out / "layouts.tsv", rows)
    save(out / "two_steps.tsv", readings)
    for row in rows[:10]:
        print(*row.values())
    for mode in ('paired', 'rotate'):
        counts = [r["count"] for r in rows if r["mode"] == mode]
        print(mode, len(counts), "positive", sum(x > 0 for x in counts),
              "at least observed", sum(x >= rows[0]['count'] for x in counts), "maximum", max(counts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    run(parser.parse_args().out)
