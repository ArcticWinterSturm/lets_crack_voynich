"""Descriptive partition of the already selected I549 residual. Keep the original groups and margins intact."""

import csv
import argparse
from pathlib import Path
from collections import defaultdict

from diameter import save
from middle import permitted


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    folder = Path(__file__).resolve().parent.parent / "2026-12-16_signs"
    with (folder / "sites.tsv").open(encoding="utf-8") as stream:
        lines = [r for r in csv.DictReader(stream, delimiter="\t") if r["scope"] == "line"]
    paths = permitted()
    possibilities = {
        "centre": {p["unit"] for p in paths if p["centre"] and p["ring"] == 4},
        "full_width": {p["unit"] for p in paths if p["ring"] == 4},
        "any_ring": {p["unit"] for p in paths},
    }
    records = []
    for group in [("hand", "language", "base"), ("page", "right"), ("page", "base")]:
        cells = defaultdict(list)
        for r in lines:
            cells[tuple(r[k] for k in group)].append(r)

        for name, units in possibilities.items():
            total = 0
            for compatible in (True, False):
                observed = 0
                expected = 0
                for c in cells.values():
                    y = sum(r["sign"] == "y" for r in c)
                    if y == 0 or y == len(c):
                        continue

                    eligible = [r for r in c if r["third"] == "o" and (r["second"] in units) == compatible]
                    observed += sum(r["sign"] == "y" for r in eligible)
                    expected += len(eligible) * y / len(c)
                total += observed - expected
                records.append(
                    dict(
                        match="+".join(group),
                        rule=name,
                        compatible=int(compatible),
                        observed=observed,
                        expected=round(expected, 6),
                        excess=round(observed - expected, 6),
                    )
                )
            if group[0] == "hand":
                assert abs(total - 19.242693524323037) < 1e-8
    save(root / "excess.tsv", records)


if __name__ == "__main__":
    main()
