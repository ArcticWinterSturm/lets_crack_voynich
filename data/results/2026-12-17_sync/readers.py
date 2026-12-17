"""Possible one-unit resets and the two frozen I563-style readers."""

from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse, csv, random, sys
import numpy as np

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "2026-12-17_unit_reset"
sys.path.insert(0, str(OLD))
from writer17 import collision, key, inverse, segment, read, save, LETTERS
from alphabet import WHEEL, ALL, HOMES, options, match, restrict, steps, INVENTORY

BASE = tuple(next(r["alphabet"] for r in read(OLD, "spellings.tsv") if r["id"] == "999").split())
SIGNS = "pdfkstyq"
POS = np.arange(68)


def has_p(j):
    x = WHEEL.on_spoke(j)[1]
    return bool(x and x.under > 0 and x.signs[x.under - 1] == "p")


@lru_cache(None)
def board(offset, alphabet):
    r = restrict(options(offset), set(alphabet))
    if "p" in alphabet:
        for p in range(68):
            j = (offset + p) % 68
            if has_p(j):
                r[p % 17].append((p, j, "p"))
    return r


@lru_cache(None)
def replacement():
    counts = {r["unit"]: int(r["total"]) for r in read(OLD, "counts.tsv")}
    attempts = []
    for drop in BASE:
        if drop in SIGNS:
            continue
        abc = tuple(sorted((set(BASE) - {drop}) | {"p"}))
        n = sum(bool(match(board(s, abc), ALL)) for s in range(68))
        attempts.append(
            dict(
                drop=drop,
                coverage=sum(counts.get(w, 0) for w in abc),
                offsets=n,
                collision=collision(abc),
                alphabet=" ".join(abc),
            )
        )
    ready = [r for r in attempts if r["offsets"] == 68 and r["collision"] == "-"]
    return (
        tuple(min(ready, key=lambda r: (-r["coverage"], r["alphabet"]))["alphabet"].split()) if ready else None
    ), attempts


def alphabets():
    yield "999", BASE
    extra, _ = replacement()
    if extra:
        yield "left_p", extra


def reader(abc, h, seed=None):
    rng = random.Random(seed)
    jump = np.zeros((17, 68), dtype=np.int16)
    plain = np.zeros_like(jump)
    forward = steps(h, 0)[0]
    for s in range(68):
        row = board((s - h) % 68, abc)
        if seed is not None:
            row = [rng.sample(cell, len(cell)) for cell in row]
        assignment = match(row, ALL)
        assert assignment and {t[2] for t in assignment.values()} == set(abc)
        for k, (p, j, w) in assignment.items():
            assert p % 17 == k and forward[s][p] == j
            jump[abc.index(w), s] = j
            plain[abc.index(w), s] = k
    if abc == BASE and seed is None:
        inv = inverse(key(BASE, h))
        assert all(inv[s][w] == (LETTERS[plain[i, s]], jump[i, s]) for i, w in enumerate(abc) for s in range(68))
    return jump, plain


def possible(abc, symbol):
    cnt = Counter()
    for offset in range(68):
        row = board(offset, abc)
        allowed = set()
        for k, cell in enumerate(row):
            for entry in cell:
                p, j, w = entry
                if (
                    w == symbol
                    and j not in allowed
                    and match([([entry] if i == k else x) for i, x in enumerate(row)], ALL)
                ):
                    allowed.add(j)
        cnt.update(allowed)
    return cnt


def run(out):
    extra, attempts = replacement()
    print("p contacts", [j + 1 for j in range(68) if has_p(j)], "replacement", extra)
    save(out / "alphabets.tsv", attempts)
    ceilings = []
    examples = []
    for mode, abc in [("any", INVENTORY), ("any_left_p", INVENTORY + ("p",)), *alphabets()]:
        for w in SIGNS:
            cnt = possible(abc, w)
            full = [j + 1 for j in sorted(cnt) if cnt[j] == 68]
            best = max(cnt.values(), default=0)
            ceilings.append(
                dict(
                    mode=mode,
                    sign=w,
                    available=len(cnt),
                    largest=best,
                    full=" ".join(map(str, full)) or "-",
                    counts=" ".join(f"{j+1}={cnt[j]}" for j in sorted(cnt)) or "-",
                )
            )
            print(mode, w, best, full)
    save(out / "possible.tsv", ceilings)
    for mode, abc in alphabets():
        for h in HOMES:
            maps, plain = reader(abc, h)
            for i, w in enumerate(abc):
                dest = maps[i]
                sizes = Counter(dest.tolist())
                examples.append(
                    dict(
                        mode=mode,
                        home=h + 1,
                        unit=w,
                        states=len(sizes),
                        largest=max(sizes.values()),
                        landing=" ".join(f"{j+1}={sizes[j]}" for j in sorted(sizes)),
                    )
                )
                if w in SIGNS and h == 31:
                    print(mode, w, len(sizes), max(sizes.values()))
    save(out / "frozen.tsv", examples)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
