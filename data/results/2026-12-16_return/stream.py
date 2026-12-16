"""Read across uncertain spaces without changing the home or secretly resetting the other disc."""

from __future__ import annotations

import argparse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from dial import ALL, N, Reader, bits, corpus, read, rotate, runs, save, discs, places


def strict_tables() -> tuple:
    wheel = discs("unit").standing(0)
    head, tail = defaultdict(int), defaultdict(int)
    for i in range(N):
        for ring, h in wheel.on_spoke(i).items():
            if h is None:
                continue
            table, side = (head, "head") if ring == 1 else (tail, "tail")
            for how in (".with", ".row"):
                span = tuple(h.signs[k] for k in h.span(side + how))
                table["".join(span), 0] |= 1 << i
                for k in range(1, len(span) - 1):
                    if span[k] == "o":
                        table["".join(span[:k] + span[k + 1 :]), 1] |= 1 << i
    return dict(head), dict(tail)


class PathReader(Reader):
    def __init__(self, outer: bool, mode: str):
        super().__init__(True, outer)
        self.mode = mode
        if mode == "strict":
            self.head, self.tail = strict_tables()
        self.silent = mode == "silent"
        self.options = set()
        for x, a in self.head:
            for y, b in self.tail:
                if a + b <= 1:
                    self.options.add(x + y)
        if self.silent:
            self.options.update(w for w, _ in self.head)
            self.options.update(w for w, _ in self.tail)
        self.lengths = sorted({len(w) for w in self.options})
        self.single = {w for lookup in (self.head, self.tail) for w, _ in lookup}

    def edges(self, text: str, i: int):
        for n in self.lengths:
            if i + n > len(text):
                return
            word = text[i : i + n]
            if word in self.options:
                yield i + n, self.states(word, self.silent)

    def homes(self, text: str, allow: int = ALL) -> int:
        # At a given output boundary the 68 entries are masks of all
        # homes that can arrive there with that retained disc position.
        if self.silent:
            # A single side can write any of its fragments from every state.
            # Two-sided emissions split into two such single-sided emissions.
            can = {0}
            for start in range(len(text)):
                if start in can:
                    can.update(
                        start + n
                        for n in self.lengths
                        if start + n <= len(text) and text[start : start + n] in self.single
                    )
            return allow if len(text) in can else 0
        pool = [{} for _ in range(len(text) + 1)]
        answer = 0
        for i in range(len(text)):
            if i and not pool[i]:
                continue
            for end, groups in self.edges(text, i):
                target = pool[end]
                for j, diff in groups:
                    old = target.get(j, 0)
                    if old == allow:
                        continue
                    new = allow if i == 0 else old
                    if i:
                        for prev, mask in pool[i].items():
                            new |= mask & rotate(diff, prev)
                            if new == allow:
                                break
                    if new:
                        target[j] = new
                        if end == len(text):
                            answer |= new
                            if answer == allow:
                                return answer
        return answer

    def witness(self, text: str, h: int, cuts: set | None = None) -> list:
        @lru_cache(None)
        def walk(i: int, s: int):
            if i == len(text):
                return ()
            for j, groups in self.edges(text, i):
                if cuts is not None and j != min(k for k in cuts if k > i):
                    continue
                for b, diff in groups:
                    d = (h - s) % N if s >= 0 else next(bits(diff))
                    if not (diff >> d) & 1:
                        continue
                    rest = walk(j, b)
                    if rest is not None:
                        return ((text[i:j], (h - d) % N, (b + d) % N, b),) + rest
            return None

        return list(walk(0, -1) or [])


def strips(data: dict) -> list:
    out = []
    for line in data.values():
        run = []
        for row in line:
            if not row["space"] or not row["clean"]:
                if len(run) >= 3:
                    out.append(run)
                run = []
            if row["clean"]:
                run.append(row)
        if len(run) >= 3:
            out.append(run)
    return out


def selected(root: Path, outer: bool) -> list:
    name = "outer" if outer else "inner"
    rows = [r for r in read(root, "homes.tsv") if r["sample"] == "zl" and r["returns"] == name]
    chosen = [sum(1 << (int(r["place"]) - 1) for r in rows if str(k) in r["wins"].split()) for k in range(5)]
    assert all(v.bit_count() == 1 for v in chosen)
    return chosen


def evaluate(root: Path, outer: bool, mode: str, data: dict, triples: list, whole: list) -> tuple:
    tag = dict(returns="outer" if outer else "inner", mode=mode)
    machine = PathReader(outer, mode)
    fitted = selected(root, outer)
    scores = []
    detail = []
    for group, blocks in (("triples", triples), ("strips", whole)):
        count = some = every = 0
        for b in blocks:
            text = "".join(r["word"] for r in b)
            home = fitted[b[0]["fold"]]
            allowed = ALL if group == "triples" else home
            mask = machine.homes(text, allowed)
            hit = int(bool(mask & home))
            count += hit
            some += int(bool(mask))
            every += int(mask == ALL)
            if mode == "free":
                detail.append(
                    dict(
                        **tag,
                        group=group,
                        locus=b[0]["locus"],
                        position=b[0]["position"],
                        words=" ".join(x["word"] for x in b),
                        home=places(home),
                        hit=hit,
                        eligible_homes=mask.bit_count() if group == "triples" else "-",
                    )
                )
        scores.append(
            dict(
                **tag,
                group=group,
                n=len(blocks),
                held=count,
                some=some if group == "triples" else "-",
                every=every if group == "triples" else "-",
            )
        )
        print(scores[-1], flush=True)
    machine.states.cache_clear()
    return scores, detail


def main(root: Path, mode: str) -> None:
    data = corpus("zl")
    groups = runs(data, Reader())
    triples = [b[i : i + 3] for b in groups for i in range(len(b) - 2)]
    whole = strips(data)
    scores, detail = [], []
    for outer in (True, False):
        rows, records = evaluate(root, outer, mode, data, triples, whole)
        scores.extend(rows)
        detail.extend(records)
    save(root / (mode + ".tsv"), scores)
    if detail:
        save(root / "spans.tsv", detail)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--mode", choices=("free", "strict", "silent"), required=True)
    args = parser.parse_args()
    main(args.out, args.mode)
