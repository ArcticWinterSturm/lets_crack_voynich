"""
Word coverage of floor 2 of the skeleton (kostra_unwind --measure v2) per device, read from the finished
checkpoints checkpoints/kostra_p2v2_*.json: the share of the manuscript's words a configuration unwinds (the
`coverage` of every configuration of every branch), the best and the median over the device's configurations,
and the best gap of the real wheel under its nulls. Pieces `_<i>of<n>` of one device are summed into the device.

Why: measure v2 charges a word it cannot unwind a fixed penalty (the group's mean letters at log2(items) each),
so at coverage c only c of the bits depend on the wheel. A device with coverage 0.01 is measured on 1 % of the
text and its real and null bits agree to three decimals (audit of 19 Oct 2026: k2c23copy3wholernearest_g4_A,
coverage 0.011, bits 6.0465, nulls 6.0458 to 6.0467). No nulls, no control here: a reading of stored checkpoints.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_p2v2_coverage.py > kostra_p2v2_coverage_run.txt
"""

from __future__ import annotations

import re
import json
import statistics
from pathlib import Path
from collections import Counter
from collections import defaultdict
from dataclasses import field
from dataclasses import dataclass

CHECKPOINTS = Path("checkpoints")
FAMILY = "kostra_p2v2_"
PIECE = re.compile(r"_\d+of\d+$")
BANDS = ((0.05, "under 0.05"), (0.15, "0.05 to 0.15"), (0.30, "0.15 to 0.30"), (0.50, "0.30 to 0.50"), (1.01, "0.50 and above"))


@dataclass
class DeviceCoverage:
    pieces: int = 0
    configs: int = 0
    coverage: list[float] = field(default_factory=list)
    gap: list[float] = field(default_factory=list)

    @property
    def best(self) -> float | None:
        return max(self.coverage) if self.coverage else None

    @property
    def median(self) -> float | None:
        return statistics.median(self.coverage) if self.coverage else None

    @property
    def best_gap(self) -> float | None:
        return min(self.gap) if self.gap else None


def main() -> None:
    devices = read_checkpoints()
    rows = sorted(devices.items(), key=lambda kv: -(kv[1].best if kv[1].best is not None else -1))
    print(f"floor 2 (measure v2) coverage per device from {sum(d.pieces for d in devices.values())} checkpoints, {len(devices)} devices")
    print(f"{'device':52} {'pieces':>6} {'configs':>7} {'best cov':>8} {'median':>7} {'best gap':>8}")
    for name, device in rows:
        print(f"{name:52} {device.pieces:6d} {device.configs:7d} {shown(device.best):>8} {shown(device.median):>7} {shown(device.best_gap, '+.3f'):>8}")

    print()
    print("devices and configurations by the device's best coverage:")
    by_band_devices: Counter = Counter()
    by_band_configs: Counter = Counter()
    for name, device in rows:
        band = band_of(device.best)
        by_band_devices[band] += 1
        by_band_configs[band] += device.configs
    for band in ["no measurable branch"] + [label for _, label in BANDS]:
        print(f"  {band:22} devices {by_band_devices[band]:4d}   configurations {by_band_configs[band]:6d}")


def read_checkpoints() -> dict[str, DeviceCoverage]:
    devices: dict[str, DeviceCoverage] = defaultdict(DeviceCoverage)
    for path in sorted(CHECKPOINTS.glob(f"{FAMILY}*.json")):
        name = path.stem[len(FAMILY) :]
        if name == "check":
            continue

        device = devices[PIECE.sub("", name)]
        device.pieces += 1
        for branch in json.loads(path.read_text()).get("branches", {}).values():
            if not isinstance(branch, dict):
                continue
            for config in branch.get("configs", {}).values():
                if not isinstance(config, dict) or "coverage" not in config:
                    continue
                device.configs += 1
                device.coverage.append(config["coverage"])
                if config.get("null_bits"):
                    device.gap.append(config["bits"] - min(config["null_bits"]))
    return dict(devices)


def band_of(best: float | None) -> str:
    if best is None:
        return "no measurable branch"
    return next(label for top, label in BANDS if best < top)


def shown(value: float | None, form: str = ".3f") -> str:
    return "" if value is None else format(value, form)


if __name__ == "__main__":
    main()
