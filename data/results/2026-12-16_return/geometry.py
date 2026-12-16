"""Audit holes and the role of zero displacement for every possible home."""

from __future__ import annotations

import argparse
from itertools import permutations
from pathlib import Path
import numpy as np
from writer import output_table
from safe import solve, actions
from dial import N, save, sources


def test(a: np.ndarray, b: np.ndarray, zero: bool) -> tuple:
    # home, retained state, selected place
    h, s, p = np.ogrid[:68, :68, :68]
    access = a[p] & b[(s + p - h) % 68]
    if not zero:
        access &= p != h
    good = access.reshape(68, 68, 4, 17).any(2)
    return good, good[:, b, :].all((1, 2))


def main(root: Path) -> None:
    output = output_table()
    outer = np.array([any(i == a for a, _ in output) for i in range(N)])
    inner = np.array([any(i == b for _, b in output) for i in range(N)])
    row = sources.wheel.row()
    assert len(output) == outer.sum() * inner.sum()
    save(
        root / "availability.tsv",
        [dict(place=i + 1, unit=row[i].text, outer=int(outer[i]), inner=int(inner[i])) for i in range(N)],
    )
    results = []
    for name, a, b in (("inner", inner, outer), ("outer", outer, inner)):
        for zero in (True, False):
            ok, all_states = test(a, b, zero)
            for h in range(N):
                choices = actions(output, name == "outer", h)
                if not zero:
                    choices = [[[opt for opt in group if opt[0] != h] for group in state] for state in choices]
                assert np.array_equal(ok[h], [[bool(group) for group in state] for state in choices])
                viable, _ = solve(choices, False)
                blocked = np.argwhere(~ok[h])
                active = [(s, k) for s, k in blocked if b[s]]
                results.append(
                    dict(
                        returns=name,
                        zero=int(zero),
                        home=h + 1,
                        unit=row[h].text,
                        active=int(b.sum()),
                        blocked=len(blocked),
                        blocked_active=len(active),
                        all_active=int(all_states[h]),
                        viable_active=sum(int(b[s]) for s in viable),
                        holes=" ".join(f"{s+1}/{k+1}" for s, k in blocked) or "-",
                    )
                )
            print(
                name,
                "zero",
                zero,
                "all active",
                list(map(int, np.flatnonzero(all_states) + 1)),
                "some viable",
                sum(r["viable_active"] > 0 for r in results[-68:]),
            )
    save(root / "holes.tsv", results)
    controls = []
    for pi in permutations((1, 2, 3)):
        for po in permutations((1, 2, 3)):
            i = inner.reshape(4, 17)[[0, *pi]].ravel()
            o = outer.reshape(4, 17)[[0, *po]].ravel()
            for zero in (True, False):
                _, all_states = test(i, o, zero)
                places = np.flatnonzero(all_states)
                controls.append(
                    dict(
                        inner="0" + "".join(map(str, pi)),
                        outer="0" + "".join(map(str, po)),
                        zero=int(zero),
                        n=len(places),
                        y=int(sum(places % 17 == 14)),
                        homes=" ".join(str(p + 1) for p in places) or "-",
                    )
                )
    save(root / "quarter_holes.tsv", controls)
    for zero in (1, 0):
        group = [r for r in controls if r["zero"] == zero]
        print(
            "quarter controls, zero",
            zero,
            "at least two homes",
            sum(r["n"] >= 2 for r in group),
            "two y",
            sum(r["y"] >= 2 for r in group),
            "of",
            len(group),
        )
    for h in (31, 48):
        assert inner[h] and row[h].text == "y"
        for state in np.flatnonzero(outer):
            assert (int(state), h) in output
            assert (int(state) + h - h) % 68 == state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
