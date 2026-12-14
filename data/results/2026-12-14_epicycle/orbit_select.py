"""Fit uniform and epicycle schedules by attainable intervals and test order."""

import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

from orbit_grid import grid, shuffles, write


def scores(p):
    rows = defaultdict(Counter)
    for line in p.read_text().splitlines():
        key, _i, _f, total, free, hit, mass = line.split()
        assert int(mass) <= int(hit) * 68 * 17 and int(hit) <= int(free) <= int(total)
        rows[key].update({"total": int(total), "free": int(free), "hit": int(hit), "mass": int(mass)})
    return rows


def objective(row):
    return row["hit"], row["mass"]


def selected(work, h, i):
    data = scores(work / f"train{h}-{i}")
    bank = dict(grid(h))
    assert set(data) == set(bank)
    control = max((k for k in bank if k.startswith("U")), key=lambda k: objective(data[k]))
    best = max((k for k in bank if k.startswith("E")), key=lambda k: objective(data[k]))
    return [(k, bank[k]) for k in [control, best]], data


def main():
    directory = Path(sys.argv[1])
    h, i = map(int, sys.argv[2:4])
    picks, fit = selected(directory, h, i)
    path = directory / f"test{h}-{i}"
    u, e = [name for name, _ in picks]
    if len(sys.argv) > 4 and sys.argv[4] == "make":
        write(directory / "select", shuffles(picks))
        with path.open("w") as stream:
            subprocess.run(
                [
                    str(directory / "orbit"),
                    str(directory / f"graph{h}"),
                    str(directory / f"set{i+1}"),
                    str(directory / "select"),
                ],
                stdout=stream,
                check=True,
            )
    data = scores(path)
    print(
        "offset,train set",
        h,
        i,
        "fit",
        u,
        objective(fit[u]),
        e,
        objective(fit[e]),
        "train free/total",
        fit[e]["free"],
        fit[e]["total"],
    )
    print(
        "test", data[e]["total"], "free", data[e]["free"], "uniform", objective(data[u]), "epicycle", objective(data[e])
    )
    for metric in ("hit", "mass"):
        other = sorted(row[metric] for k, row in data.items() if "-" in k)
        assert len(other) == 19
        print(
            metric,
            "ordered",
            data[e][metric],
            "null min median max",
            other[0],
            other[9],
            other[-1],
            "at least as high",
            sum(n >= data[e][metric] for n in other),
        )
    if h == 52 and i in (2, 4):
        actual = "U34" if i == 2 else "E31_13_75"
        print(
            "true clock",
            actual,
            objective(fit[actual]),
            "attaining all",
            sum(row["total"] == row["hit"] for row in fit.values()),
        )


if __name__ == "__main__":
    main()
