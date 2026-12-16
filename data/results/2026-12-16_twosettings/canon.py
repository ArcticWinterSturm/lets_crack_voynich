"""Use CANON on the three inscription rings while preserving all 68 dial signs."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import csv

from box.wheel import cut, two_discs
from inputs import save, bounds


def main(root: Path) -> None:
    target = root / "canon"
    target.mkdir(exist_ok=True, parents=True)
    wheels = {r: cut.ring_atoms(r, cut.SIGN if r == 2 else cut.UNIT) for r in cut.ROUND_RINGS}
    model = two_discs.Discs(wheels).standing(0)
    rows = []
    for i in range(68):
        result = dict(place=i + 1)
        for k in (1, 3, 4):
            h = model.on_spoke(i)[k]
            result[f"r{k}"] = h.signs[h.under] if h else "-"
        rows.append(result)
    save(target / "spokes.tsv", rows)
    shutil.copyfile(root / "lines.tsv", target / "lines.tsv")

    outside = root / "outside"
    outside.mkdir(parents=True, exist_ok=True)
    save(outside / "spokes.tsv", rows)
    with (target / "lines.tsv").open(encoding="utf-8") as handle:
        keep = [r for r in csv.DictReader(handle, delimiter="\t") if r["locus"].split(".")[0] not in ("f57v", "f66r")]
    save(outside / "lines.tsv", keep)
    limits = []
    for sample, sign in sorted({(r["sample"], r["sign"]) for r in keep}):
        rows = [r for r in keep if r["sample"] == sample and r["sign"] == sign]
        for merge in (False, True):
            limits.append(dict(sample=sample, sign=sign, **bounds(rows, merge)))
    save(outside / "limits.tsv", limits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
