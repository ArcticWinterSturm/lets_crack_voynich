"""Audit predicted units, continuous aim ranges, scores and row offsets from a run directory."""

import csv
import argparse
import statistics
from pathlib import Path
from collections import Counter
from collections import defaultdict

from diameter import ROW
from box.wheel import cut
from diameter import save
from box.wheel import thread


def load(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    pairs = []
    for a, b in zip(ROW[:34], ROW[34:], strict=True):
        delta = (b.middle - a.middle) % 360
        pairs.append(
            dict(
                place=a.place + 1,
                unit=a.text,
                angle=round(a.middle, 5),
                copy=b.place + 1,
                copy_unit=b.text,
                copy_angle=round(b.middle, 5),
                clockwise=round(delta, 5),
                error=round(thread.signed(delta - 180), 5),
            )
        )
    save(root / "pairs.tsv", pairs)
    errors = [abs(r["error"]) for r in pairs]
    print("Absolute offset in degrees, min / median / max", min(errors), statistics.median(errors), max(errors))
    print("Offsets at least ten degrees", sum(v >= 10 for v in errors), "of", len(errors))
    print("Places 1 to 35 and 32 to 66", pairs[0]["clockwise"], pairs[31]["clockwise"])

    paths = load(root / "paths.tsv")
    p = ROW[31]
    for step in (90, -90):
        for ring in (1, 3, 4):
            actual = Counter()
            for i in range(210):
                ray = p.start + (i + 0.5) / 100
                assert cut.cross(4, ray + 180, cut.UNIT)[0].item.text == "o"
                actual.update(a.text for a in cut.cross(ring, ray + step, cut.UNIT)[0].through)
            expected = Counter()
            for r in paths:
                if int(r["step"]) == step and int(r["ring"]) == ring:
                    expected[r["unit"]] += round((float(r["end"]) - float(r["start"])) * 100)
            assert actual == expected
    print("All six intermediate paths verified at 0.01 degree spacing")
    sites = load(root / "sites.tsv")
    for result in load(root / "scores.tsv"):
        cells = defaultdict(list)
        for r in sites:
            assert r["sign"] in ("s", "d", "t")
            assert r["predicted"] == {"d": "e", "s": "s", "t": "x"}[r["sign"]]
            if r["reading"] == result["reading"]:
                cells[tuple(r[k] for k in result["match"].split("+"))].append(r)
        groups = [g for g in cells.values() if len({r["sign"] for r in g}) > 1]
        assert len(groups) == int(result["cells"]) and sum(map(len, groups)) == int(result["sites"])
        assert sum(r["initial"] == r["predicted"] for g in groups for r in g) == int(result["hits"])
        exact = sum(sum(a["initial"] == b["predicted"] for a in g for b in g) / len(g) for g in groups)
        print(result["reading"], result["match"], "exact expected", round(exact, 4))
    middle = load(root / "middle.tsv")
    admitted = {r["unit"] for r in paths}
    assert all(int(r["any_ring"]) == int(r["unit"] in admitted) for r in middle)
    assert sum(int(r["any_ring"]) for r in middle if r["selected"] == "1") == 13
    print("Y excluded in all transfer samples. Compatibility counts agree with the available paths.")


if __name__ == "__main__":
    main()
