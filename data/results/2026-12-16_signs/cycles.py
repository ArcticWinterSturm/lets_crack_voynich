"""Exploratory conditional y/o test with two simultaneous margins. See cycle_plan.md."""

from __future__ import annotations

import random

import numpy as np
from seam import Record
from seam import material
from signs import save
from box.language import attached


class Graph:
    """Edges are individual marked lines. Only outgoing lists change."""

    def __init__(self, ends: list[tuple[int, int]], signs: list[bool]) -> None:
        self.ends = ends
        self.other = [a ^ b for a, b in ends]
        self.out = [[] for _ in range(max(max(x) for x in ends) + 1)]
        for i, ((a, b), y) in enumerate(zip(ends, signs, strict=True)):
            self.out[a if y else b].append(i)
        self.degrees = [len(g) for g in self.out]

    def walk(self, rng: random.Random, steps: int) -> None:
        """Reverse just the cycle at the end of a path. A path reaching a sink does nothing."""
        pick = rng.randrange
        out = self.out
        for _ in range(steps):
            v = pick(len(out))
            seen = {}
            path = []
            while out[v] and v not in seen:
                seen[v] = len(path)
                slot = pick(len(out[v]))
                path.append((v, slot))
                v ^= self.other[out[v][slot]]

            if v in seen:
                tail, index = path[-1]
                edge = out[tail][index]
                for vertex, slot in path[seen[v] :]:
                    out[vertex][slot], edge = edge, out[vertex][slot]

    def assignment(self) -> list[bool]:
        """Verify both margins and that each edge has exactly one valid tail."""
        assert [len(g) for g in self.out] == self.degrees
        answer = [False] * len(self.ends)
        used = set()
        for v, group in enumerate(self.out):
            for e in group:
                assert v in self.ends[e] and e not in used
                answer[e] = v == self.ends[e][0]
                used.add(e)
        assert len(used) == len(self.ends)
        return answer


def simulate(rows: list[Record], ending: bool, seed: int) -> tuple[dict, list[dict]]:
    rng = random.Random(seed)
    vertices = {}
    edges = []
    for r in rows:
        a = vertices.setdefault(r.page, len(vertices))
        b = vertices.setdefault((r.hand, r.language, r.base, r.ending if ending else ""), len(vertices))
        edges.append((a, b))

    original = [r.y for r in rows]
    root = Graph(edges, original)
    assert root.assignment() == original
    root.walk(rng, 1000)
    root.assignment()
    draws = [original]
    for _ in range(1999):
        branch = Graph(edges, original)
        branch.out = [group.copy() for group in root.out]
        branch.walk(rng, 1000)
        draws.append(branch.assignment())

    states = np.array(draws, dtype=np.int16)
    o = np.array([r.o[0] for r in rows], dtype=np.int16)
    moving = np.ptp(states, axis=0).astype(bool)
    scores = states[:, moving] @ o[moving]
    distance = np.sum(states[1:] != states[0], axis=1)
    details = []
    for i in np.flatnonzero(moving):
        r = rows[i]
        details.append(
            dict(
                locus=r.locus,
                base=r.base,
                middle=r.middle,
                ending=r.ending,
                third=r.last,
                y=int(r.y),
                o3=int(r.o[0]),
                y_draws=int(states[1:, i].sum()),
            )
        )
    return (
        dict(
            n=len(rows),
            moved=int(moving.sum()),
            median_changes=float(np.median(distance)),
            observed=int(scores[0]),
            mean=round(float(scores[1:].mean()), 3),
            sd=round(float(scores[1:].std()), 3),
            upper=float(np.mean(scores >= scores[0])),
        ),
        details,
    )


def main() -> None:
    checks = []
    details = []
    index = attached.evidence()
    for i, reading in enumerate(("zl", "it")):
        rows = material(reading)
        for ending in (False, True):
            result, sites = simulate(rows, ending, 72561 + 2 * i + ending)
            for site in sites:
                gallery = index[site["locus"] + ".1"]["gallery"] if reading == "zl" else "-"
                details.append(dict(reading=reading, match_ending=int(ending), **site, gallery=gallery))
            print(reading, ending, result, flush=True)
            checks.append(dict(reading=reading, ending=int(ending), **result))

    save("cycles.tsv", checks)
    save("movable.tsv", details)


if __name__ == "__main__":
    main()
