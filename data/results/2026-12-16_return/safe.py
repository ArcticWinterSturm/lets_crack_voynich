"""Find states supporting every next letter and optionally a decodable selection."""

from __future__ import annotations

import argparse
from itertools import permutations
from pathlib import Path
import numpy as np
from writer import output_table
from dial import N, read, save


def actions(table, outer, h):
    choices = []
    for s in range(N):
        by_letter = [[] for _ in range(17)]
        for p in range(N):
            j = (s + p - h) % N
            w = table.get((p, j) if outer else (j, p))
            if w:
                by_letter[p % 17].append((p, j, w))
        choices.append(by_letter)
    return choices


def match(options: list, alive: set) -> dict | None:
    used = {}

    def insert(k, seen):
        for p, j, w in options[k]:
            if j not in alive or w in seen:
                continue
            seen.add(w)
            if w not in used or insert(used[w][0], seen):
                used[w] = (k, p, j)
                return True
        return False

    if all(insert(k, set()) for k in sorted(range(17), key=lambda k: len(options[k]))):
        return {k: (p, j, w) for w, (k, p, j) in used.items()}
    return None


def solve(options: list, invert: bool) -> tuple:
    states = set(range(N))
    sizes = []
    while True:
        if invert:
            keep = {s for s in states if match(options[s], states) is not None}
        else:
            keep = {s for s in states if all(any(j in states for _, j, _ in acts) for acts in options[s])}
        sizes.append(len(keep))
        if keep == states or not keep:
            return keep, sizes
        states = keep


def priority(options: list) -> tuple:
    # Decide by the first available copy in a fixed order, even when its
    # destination will later prove bad. Eliminate all states leading to failure.
    best = safe = 0
    winner = None
    for order in permutations(range(4)):
        rank = np.argsort(order)
        successors = []
        for row in options:
            nxt = [min(group, key=lambda e: rank[e[0] // 17])[1] if group else -1 for group in row]
            successors.append(set(nxt))
        keep = set(range(N))
        while True:
            active = {s for s in keep if successors[s] <= keep}
            if active == keep:
                break
            keep = active
        if keep:
            safe += 1
        if len(keep) > best:
            best = len(keep)
            winner = "".join(str(i + 1) for i in order)
    return safe, best, winner or "-"


def main(root: Path) -> None:
    table = output_table()
    results, settings = [], []
    for outer in (True, False):
        for h in range(N):
            tag = dict(returns="outer" if outer else "inner", home=h + 1)
            options = actions(table, outer, h)
            usable, steps = solve(options, False)
            decoded, depth = solve(options, True)
            count, best, order = priority(options)
            assert decoded <= usable and best <= len(usable)
            results.append(
                dict(
                    **tag,
                    initial=steps[0],
                    safe=len(usable),
                    decodable=len(decoded),
                    priorities=count,
                    best=best,
                    order=order,
                    remaining=" ".join(map(str, steps)),
                    invert=" ".join(map(str, depth)),
                )
            )
            if h in (0, 18, 51):
                for s in sorted(decoded):
                    chosen = match(options[s], decoded)
                    assert len(chosen) == len({w for _, _, w in chosen.values()}) == 17
                    for k, (p, j, w) in sorted(chosen.items()):
                        assert p % 17 == k and j == (s + p - h) % 68 and j in decoded
                        settings.append(dict(**tag, state=s + 1, letter=k + 1, p=p + 1, next=j + 1, word=w))
    save(root / "safe.tsv", results)
    if settings:
        save(root / "policy.tsv", settings)
    rows = [row for row in read(root, "contributions.tsv") if row["kind"] == "pair"]
    save(
        root / "trim.tsv",
        [
            dict(
                drop=k,
                hits=sum(int(r["hits"]) for r in rows[k:]),
                excess=round(sum(float(r["delta"]) for r in rows[k:]), 5),
            )
            for k in (0, 1, 5, 10)
        ],
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
