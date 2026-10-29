"""
One table of every leaf that went through the two stages, read from the JSON records.

Run: python3 summary.py (in this directory)
"""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).parent


def main() -> None:
    print("GRID (9072 variants). design: highest excess and the share of null (a) draws whose best variant is as high; held out: the frozen variant")
    print(f"{'leaf':<24} {'design top':>10} {'share':>7}  {'held-out excess':>15} {'(a)':>7} {'(a) corr':>8} {'(b)':>7} {'(c)':>7} {'found':>6}  {'best on held-out':>16} {'share':>7}  frozen")
    for path in sorted(HERE.glob("*_heldout.json")):
        if "_scan_" in path.name:
            continue

        report = json.loads(path.read_text())
        name = path.name.removesuffix("_heldout.json")
        frozen = json.loads((HERE / f"{'real' if name == 'real_project' else name}_frozen.json").read_text())
        held = report["held_out"]
        print(f"{name:<24} {frozen['design_top_excess']:10.2f} {frozen['design_top_share_best_of_variants']:7.4f}  {held['excess']:15.2f} {held['share_a']:7.4f} {held['share_a_best_of_variants']:8.4f} {report['signs_dealt_anew']['share']:7.4f} {report['wheel_dealt_anew']['share']:7.4f} {str(report['found']):>6}  {held['best_variant_excess']:16.2f} {held['best_variant_share_best_of_variants']:7.4f}  {report['frozen']}")

    print()
    print("SCAN (168 scans, the signs are not read). found here = null (a) corrected for the scans at most 0.01")
    print(f"{'leaf':<24} {'design top':>10} {'share':>7}  {'held-out excess':>15} {'(a)':>7} {'(a) corr':>8} {'(c)':>7} {'found':>6}  {'best on held-out':>16} {'share':>7}  frozen")
    for path in sorted(HERE.glob("*_scan_heldout.json")):
        report = json.loads(path.read_text())
        name = path.name.removesuffix("_scan_heldout.json")
        frozen = json.loads((HERE / f"{name}_scan_frozen.json").read_text())
        held = report["held_out"]
        print(f"{name:<24} {frozen['design_excess']:10.2f} {frozen['design_share_best_of_scans']:7.4f}  {held['excess']:15.2f} {held['share_a']:7.4f} {held['share_a_best_of_scans']:8.4f} {report['wheel_dealt_anew']['share']:7.4f} {str(held['share_a_best_of_scans'] <= 0.01):>6}  {held['best_scan_excess']:16.2f} {held['best_scan_share_best_of_scans']:7.4f}  {report['frozen']}")


if __name__ == "__main__":
    main()
