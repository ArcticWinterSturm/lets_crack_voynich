"""
Summary of floor 2 of the skeleton on the small grid, group 2-4 (family kostra_p2v2_s8_g24 of
docs/distributed/rodiny/rodiny.toml), read from its finished checkpoints, one file at a time.

Question  did any configuration of the group 2-4 small grid stand out, and was any of them measured at all?
Measure   per configuration of the manuscript: bits per letter of the unwound text and the word coverage; a
          configuration is measured when coverage >= kostra_unwind.MIN_COVERAGE (0.5), and stands out when it
          is measured and has fewer bits than each of its null wheels (kostra_unwind.verdict_v2).
Null      the shuffled wheels stored with every configuration (5 per configuration on this grid).
Control   the planted text of every seam (kostra_unwind.control_v2): counted as passed / failed. Control rows
          are left out of the coverage maximum (their plant is unwound in full).
Merging   none here; the reading is the one the jobs ran with (tag s8, units alphabet).

The verdict labels are those of kostra_unwind.print_summary: "stands out", else "ruled out" when the seam's
control passed, else "weak". print_summary does not look at coverage, so below 0.5 a "ruled out" or "weak"
label means unmeasured; the counts below split every label by measured / unmeasured.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_p2v2_s8_g24_summary.py > kostra_p2v2_s8_g24_summary_run.txt
"""

from __future__ import annotations

import re
import json
import tomllib
from pathlib import Path
from collections import Counter

CHECKPOINTS = Path("checkpoints")
REGISTRY = Path("../docs/distributed/rodiny/rodiny.toml")
FAMILY_ID = "kostra_p2v2_s8_g24"
MIN_COVERAGE = 0.5
PIECE = re.compile(r"_\d+of\d+$")
BANDS = (
    (0.05, "under 0.05"),
    (0.15, "0.05 to 0.15"),
    (0.30, "0.15 to 0.30"),
    (0.50, "0.30 to 0.50"),
    (1.01, "0.50 and above"),
)


def main() -> None:
    pattern = family_pattern(FAMILY_ID)
    paths = [p for p in sorted(CHECKPOINTS.glob("kostra_p2v2_*.json")) if pattern.search(p.stem)]

    counts: Counter = Counter()
    verdicts: Counter = Counter()
    bands: Counter = Counter()
    devices: set[str] = set()
    devices_with_configs: set[str] = set()
    best = (-1.0, "", "")
    standing_out: list[str] = []

    for path in paths:
        state = json.loads(path.read_text())
        counts["checkpoints"] += 1
        counts["finished"] += bool(state.get("finished"))
        device = PIECE.sub("", path.stem)
        devices.add(device)

        for branch_name, branch in state.get("branches", {}).items():
            counts["branches"] += 1
            if "impossible" in branch:
                counts["branches impossible"] += 1
                continue

            for control in branch.get("controls", {}).values():
                counts["controls"] += 1
                counts["controls passed"] += bool(control.get("passed"))

            for cell, config in branch.get("configs", {}).items():
                devices_with_configs.add(device)
                seam = cell.split("|")[1].split("_")[2]
                passed = branch["controls"][seam]["passed"]
                label = "stands out" if config["stands_out"] else "ruled out" if passed else "weak"
                measured = config["coverage"] >= MIN_COVERAGE
                verdicts[(label, "measured" if measured else "unmeasured")] += 1
                bands[band_of(config["coverage"])] += 1
                counts["configurations"] += 1
                if config["stands_out"]:
                    standing_out.append(
                        f"{path.stem} {branch_name} {cell} bits {config['bits']} coverage {config['coverage']}"
                    )
                if config["coverage"] > best[0]:
                    best = (config["coverage"], path.stem, f"{branch_name} {cell}")

    print(f"family {FAMILY_ID}, pattern {pattern.pattern}")
    print(
        f"checkpoints {counts['checkpoints']}, finished {counts['finished']}, devices {len(devices)}, devices with configurations {len(devices_with_configs)}"
    )
    print(f"branches {counts['branches']}, impossible {counts['branches impossible']}")
    print(f"controls {counts['controls']}, passed {counts['controls passed']}")
    print(f"configurations of the manuscript {counts['configurations']}")
    print(f"max coverage (manuscript, without control rows) {best[0]:.4f}: {best[1]} {best[2]}")
    print()
    print(f"verdicts (label of kostra_unwind.print_summary) by measured = coverage >= {MIN_COVERAGE}:")
    for label in ("stands out", "ruled out", "weak"):
        print(
            f"  {label:10} measured {verdicts[(label, 'measured')]:5d}   unmeasured {verdicts[(label, 'unmeasured')]:5d}"
        )
    print()
    print("configurations by coverage:")
    for _, band in BANDS:
        print(f"  {band:15} {bands[band]:5d}")
    print()
    print(f"standing out: {len(standing_out)}")
    for line in standing_out:
        print(f"  {line}")


def family_pattern(family_id: str) -> re.Pattern:
    families = tomllib.loads(REGISTRY.read_text())["family"]
    return re.compile(next(f["pattern"] for f in families if f["id"] == family_id))


def band_of(coverage: float) -> str:
    return next(label for top, label in BANDS if coverage < top)


if __name__ == "__main__":
    main()
