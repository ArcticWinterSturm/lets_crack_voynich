"""Evaluate post-contact snap and displacement rules using the VM2 movement table."""

import sys, argparse
from pathlib import Path
from functools import lru_cache
from collections import defaultdict, Counter
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "2026-12-17_unwritten"))
from commands import FLAGS, N, Reader, bits, corpus, runs, steps, save, combined, WHEEL
from dial import rotate

HOMES = (18, 31)
R = Reader(True, False)
ALL = (1 << 68) - 1
FAMILIES = ("snap", "turn")
VM = {h: steps(h, 0) for h in HOMES}


def samples(book, other=None):
    raw = runs(book, Reader(), other)
    return [
        (g[0]["page"], g[0]["fold"], t["locus"] + "." + str(t["position"]), tuple(v["word"] for v in g[i : i + 3]))
        for g in raw
        for i, t in enumerate(g[:-1])
    ]


@lru_cache(None)
def contacts(w):
    if "v" in w or not w.isalpha():
        return ()
    return tuple(sorted({(p, j) for x, y in R.cuts(w) for p in bits(x) for j in bits(y)}))


@lru_cache(None)
def incoming(w, h):
    prev = VM[h][1]
    return sum(1 << s for s in {int(prev[j][p]) for p, j in contacts(w)})


@lru_cache(None)
def land(w, flags):
    if "v" in w or not w.isalpha():
        return 0, 0
    normal = flagged = 0
    for pset, jset in R.cuts(w):
        if flags is None:
            return R.signature(w)[0], R.signature(w)[0]
        if pset & flags:
            flagged |= jset
        if pset & ~flags:
            normal |= jset
    return normal, flagged


def rule_flags(i):
    if i == "optional":
        return None
    ids = FLAGS[1:] if i == "numbered" else tuple((k + int(i)) % 17 for k in FLAGS)
    return sum(1 << p for p in range(N) if p % 17 in ids)


def pack(a):
    return int.from_bytes(np.packbits(a, bitorder="little").tobytes(), "little")


def columns(a):
    return [int.from_bytes(b.tobytes(), "little") for b in np.packbits(a, axis=0, bitorder="little").T]


def binary(vals):
    return np.array([[(v >> i) & 1 for i in range(N)] for v in vals], dtype=np.uint8)


class Batch:
    def __init__(self, rows):
        self.rows = rows
        self.train = pack(np.array([f >= 2 for _, f, *_ in rows]))
        self.held = ((1 << len(rows)) - 1) ^ self.train
        self.triples = pack(np.array([len(t) == 3 for *_, t in rows]))
        self.q = pack(np.array([t[1].startswith("q") for *_, t in rows]))
        self.right = {h: columns(binary([incoming(t[1], h) for *_, t in rows])) for h in HOMES}
        self.by = defaultdict(list)
        for i, (page, *_) in enumerate(rows):
            self.by[page].append(i)

    def prepare(self, flags):
        a, b = zip(*(land(t[0], flags) for *_, t in self.rows))
        self.a = binary(a)
        self.b = binary(b)

    def boards(self, order=None):
        a = columns(self.a if order is None else self.a[order])
        b = columns(self.b if order is None else self.b[order])
        has = 0
        for v in b:
            has |= v
        scores = {}
        for h, right in self.right.items():
            direct = 0
            for x, y in zip(a, right):
                direct |= x & y
            scores["snap", h] = [direct | (has & y) for y in right]
            by = []
            double = right + right
            for d in range(N):
                ok = direct
                for i, x in enumerate(b):
                    ok |= x & double[i + d]
                by.append(ok)
            scores["turn", h] = by
        return scores

    def select(self, scores, kind):
        return min(
            ((h, d) for h in HOMES for d in range(N)),
            key=lambda pair: -(scores[kind, pair[0]][pair[1]] & self.train).bit_count(),
        )


def move(j, p, flags, kind, d):
    if flags is None or flags >> p & 1:
        target = d if kind == "snap" else (j + d) % N
        return (1 << target) | ((1 << j) if flags is None else 0)
    return 1 << j


def feasible(seq, h, flags, kind, d):
    state = ALL
    for w in seq[:-1]:
        nxt = 0
        for p, j in contacts(w):
            if state >> int(VM[h][1][j][p]) & 1:
                nxt |= move(j, p, flags, kind, d)
        state = nxt
        if not state:
            return False
    return bool(state & incoming(seq[-1], h))


def triple_mask(panel, h, flags, kind, d):
    return sum(1 << i for i, (*_, t) in enumerate(panel.rows) if len(t) == 3 and feasible(t, h, flags, kind, d))


def summary(panel, scores, kind, h, d, flags, base3):
    ok = scores[kind, h][d]
    baseline = scores["turn", h][0]
    v = panel.held
    new = ok & ~baseline & v
    gone = baseline & ~ok & v
    triples = triple_mask(panel, h, flags, kind, d)
    return dict(
        train=(panel.train & ok).bit_count(),
        held=(v & ok).bit_count(),
        base=(v & baseline).bit_count(),
        gained=new.bit_count(),
        lost=gone.bit_count(),
        q_gain=(new & panel.q).bit_count(),
        q_loss=(gone & panel.q).bit_count(),
        triples=(triples & v).bit_count(),
        base3=(base3[h] & v).bit_count(),
    )


def run(out):
    z = corpus("zl")
    it = corpus("it")
    panels = {"zl": Batch(samples(z)), "agreement": Batch(samples(z, it))}
    bases = {}
    for name, p in panels.items():
        bases[name] = {h: triple_mask(p, h, 0, "turn", 0) for h in HOMES}
        print(name, len(p.rows), p.train.bit_count(), p.held.bit_count(), (p.triples & p.held).bit_count())
    data = []
    winners = []
    forced = []
    for group in [str(i) for i in range(17)] + ["numbered", "optional"]:
        flags = rule_flags(group)
        boards = {}
        for name, p in panels.items():
            p.prepare(flags)
            scores = boards[name] = p.boards()
            if group == "0":
                for h in HOMES:
                    ordinary = scores["turn", h][0]
                    print(name, h + 1, "baseline", ordinary.bit_count(), bases[name][h].bit_count())
                    if name == "zl":
                        assert (ordinary.bit_count(), bases[name][h].bit_count()) == {
                            18: (5319, 1302),
                            31: (5101, 1224),
                        }[h]
                    for i, (*_, t) in enumerate(p.rows):
                        if not ordinary >> i & 1:
                            b = incoming(t[1], h)
                            if b.bit_count() == 1:
                                page, f, loc, _ = p.rows[i]
                                forced.append(
                                    dict(
                                        sample=name,
                                        home=h + 1,
                                        part="train" if f >= 2 else "held",
                                        where=loc,
                                        left=t[0],
                                        right=t[1],
                                        target=b.bit_length(),
                                    )
                                )
        p = panels["zl"]
        for kind in FAMILIES:
            for h in HOMES:
                baseline = boards["zl"]["turn", h][0]
                for d, ok in enumerate(boards["zl"][kind, h]):
                    data.append(
                        dict(
                            group=group,
                            rule=kind,
                            home=h + 1,
                            parameter=d + int(kind == "snap"),
                            relative=(d - h) % N if kind == "snap" else "-",
                            train=(ok & p.train).bit_count(),
                            held=(ok & p.held).bit_count(),
                            gain=((ok & ~baseline) & p.held).bit_count(),
                            loss=((baseline & ~ok) & p.held).bit_count(),
                        )
                    )
            h, d = p.select(boards["zl"], kind)
            for name, b in panels.items():
                res = summary(b, boards[name], kind, h, d, flags, bases[name])
                record = dict(
                    sample=name,
                    group=group,
                    rule=kind,
                    home=h + 1,
                    parameter=d + int(kind == "snap"),
                    relative=(d - h) % N if kind == "snap" else "-",
                    **res,
                )
                winners.append(record)
                if group in ("0", "optional"):
                    print(*record.values())
    save(out / "grid.tsv", data)
    save(out / "winners.tsv", winners)
    if forced:
        save(out / "forced.tsv", forced)
    print("forced", Counter((r["sample"], r["home"], r["part"]) for r in forced))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=ROOT)
    run(p.parse_args().out)
