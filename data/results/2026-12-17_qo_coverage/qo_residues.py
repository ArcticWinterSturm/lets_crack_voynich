"""Exhaustive residue obstructions and two isolated changes to the cut rule."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations
import numpy as np
from qo_paths import ROOT, Path, ALL, LETTERS, raw, options, match, cuts, read, save, intervals, UNITS, argparse
from alphabet import WHEEL
from writer17 import collision


def check(out):
    bad = defaultdict(list)
    for s in sorted(ALL):
        byword = defaultdict(set)
        for k, row in enumerate(options(31, s)):
            for p, j, w in row:
                byword[raw(w)].add(k)
        assert set(byword) == set(UNITS)
        for a, b in combinations(UNITS, 2):
            if len(byword[a] | byword[b]) == 1:
                bad[a, b].append(s)
    summary = []
    for (a, b), positions in bad.items():
        unavoidable = [k for k in range(17) if set(range(k, 68, 17)) <= set(positions)]
        summary.append(
            dict(
                first=a,
                second=b,
                home=32,
                blocked=" ".join(str(s + 1) for s in positions),
                unavoidable=" ".join(str(k + 1) for k in unavoidable) or "-",
            )
        )
    save(out / "pairs_blocked.tsv", summary)
    print("pairs", len(summary), "unavoidable", sum(r["unavoidable"] != "-" for r in summary))
    assert bad["m", "qo"] == [11, 28, 45, 62]
    for h in sorted(ALL):
        conflict = {(s + h - 31) % 68 for s in bad["m", "qo"]}
        for s in sorted(ALL):
            rows = options(31, (s - h + 31) % 68)
            a = {k for k, row in enumerate(rows) if any(w == "m" for p, j, w in row)}
            b = {k for k, row in enumerate(rows) if any(w == "QO" for p, j, w in row)}
            assert a == {4} and (a == b) == (s in conflict)
            # One possible next input forces this conflict from every start.
            forced = [k for k in range(17) if all((s + p - h) % 68 in conflict for p in range(k, 68, 17))]
            assert len(forced) == 1
    print("home/start pairs checked", 68 * 68)
    assert all({"m", "qo"} <= set(r["alphabet"].split()) for r in read(out, "obstructions.tsv"))


def added(j, mode):
    x = WHEEL.on_spoke(j)[1]
    if not x:
        return False
    if mode == "m":
        return x.signs[x.under] == "am"
    return x.under > 0 and x.signs[x.under - 1] == "p"


@lru_cache(None)
def extra(mode, s):
    row = [[(p, j, raw(w)) for p, j, w in cell] for cell in options(31, s)]
    for p in range(68):
        j = (s + p - 31) % 68
        if added(j, mode):
            row[p % 17].append((p, j, mode))
    return row


def verify(pool, mode, early=False):
    allow = set(pool)
    failed = []
    for s in sorted(ALL):
        row = [[el for el in cell if el[2] in allow] for cell in extra(mode, s)]
        if not match(row, ALL):
            failed.append(s + 1)
            if early:
                break
    return failed


def p_search(out):
    pool = tuple(sorted(UNITS + ("p",)))
    # Exactly two mandatory units, six omissions from the other 21.
    candidates = [
        tuple(w for w in pool if w not in omit) for omit in combinations([w for w in pool if w not in ("p", "qo")], 6)
    ]
    length = len(candidates)
    lookup = {}
    for w in pool:
        a = np.array([w in subset for subset in candidates], dtype=np.uint8)
        lookup[w] = int.from_bytes(np.packbits(a, bitorder="little").tobytes(), "little")
    universe = (1 << length) - 1

    def score(text):
        @lru_cache(None)
        def walk(i):
            if i == len(text):
                return universe, 0
            can = more = 0
            for w in pool:
                if text.startswith(w, i):
                    keep, multi = walk(i + len(w))
                    keep &= lookup[w]
                    more |= (multi & lookup[w]) | (can & keep)
                    can |= keep
            return can, more

        a, b = walk(0)
        return np.unpackbits(
            np.frombuffer((a ^ b).to_bytes((length + 7) // 8, "little"), dtype=np.uint8), bitorder="little"
        )[:length].astype(np.int32)

    scores = np.zeros(length, dtype=np.int32)
    for r in intervals("zl"):
        scores += score(r["interval"]) * int(r["sites"])
    tries = 0
    for i in np.argsort(-scores, kind="stable"):
        tries += 1
        chosen = candidates[int(i)]
        if not verify(chosen, "p", True):
            from qo_sets import direct

            assert sum(int(r["sites"]) for r in intervals("zl") if direct(r["interval"], chosen) == 1) == scores[i]
            print(
                "p sets",
                length,
                "unchecked upper",
                scores.max(),
                "best physical",
                scores[i],
                "tried",
                tries,
                collision(chosen),
                " ".join(chosen),
            )
            return
    print("no physical set with p")


def run(out):
    check(out)
    for w in ("m", "p"):
        print(w, "additional outer contacts", [j + 1 for j in sorted(ALL) if added(j, w)])
    rows = []
    for r in read(out, "obstructions.tsv"):
        failed = verify(r["alphabet"].split(), "m")
        rows.append(dict(id=r["id"], passed=68 - len(failed), failed=" ".join(map(str, failed)) or "-"))
    save(out / "am.tsv", rows)
    print("extra m fully feasible", [r["id"] for r in rows if r["passed"] == 68])
    p_search(out)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
