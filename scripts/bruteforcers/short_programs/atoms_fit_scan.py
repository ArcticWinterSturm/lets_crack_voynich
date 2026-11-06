"""
How far does any program of waves 1 to 4 prefer the manuscript's words to the same atoms dealt among them?

Question  null_power.py: the true program on a plant reads its text far better than the atoms null (V +3 400 to +4 400
          bits, +0.3 words read), while the gains the floors pick candidates by (over `words`, `dealt`) stay at +200 to
          +500. Every record of the waves carries the atoms null of the same program, code and freedom, so the fit can be
          read off the checkpoints for every program without reading the page again.
Measure   per record: dV = V(text) - V(atoms), dW = words_read(text) - words_read(atoms); their distribution per wave and
          the programs on top, beside the same numbers of the true program on plants (null_power_run.txt).
Null      the atoms null inside each record (the paragraph's atoms dealt among its words, the same straightener).
Control   null_power.py (the true program on favourable and valid plants, clean and with slips).
Merges    nothing; records are counted per program name and wave.

Reads JSON only, one file at a time. Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/atoms_fit_scan.py > results/<dir>/atoms_fit_scan_run.txt
"""

from __future__ import annotations

import json
import glob
import argparse

import numpy as np

WAVES = {
    "w1": "checkpoints/short_programs_w1*.json",
    "w2": "checkpoints/short_programs_w2*.json",
    "w3cut": "checkpoints/short_programs_w3cut*.json",
    "w3ei": "checkpoints/short_programs_w3ei*.json",
    "w4rot": "checkpoints/short_programs_w4rot*.json",
}
TOP = 25


def main() -> None:
    args = parse_args()
    rows = []
    for wave, pattern in WAVES.items():
        files = sorted(glob.glob(pattern))
        for path in files:
            rows += fits_of_file(wave, path)
        print(f"{wave}: {len(files)} checkpoints", flush=True)

    print(f"\nrecords with both V: {len(rows)}\n")
    print_distribution(rows)
    print_top(rows, "dV", args.top)
    print_top(rows, "dW", args.top)

    without_any = [r for r in rows if not r["program"].startswith("any")]
    print(f"without `any` (its key goes through pairs only, text and null are read differently): {len(without_any)}\n")
    print_distribution(without_any)
    print_top(without_any, "dV", args.top)
    print_top(without_any, "dW", args.top)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--top", type=int, default=TOP)
    return p.parse_args()


def fits_of_file(wave: str, path: str) -> list[dict]:
    with open(path) as f:
        data = json.load(f)

    out = []
    for record in data.get("records", []):
        text, atoms = record.get("text") or {}, record.get("atoms") or {}
        if text.get("V") is None or atoms.get("V") is None:
            continue
        out.append(
            {
                "wave": wave,
                "program": record["program"],
                "letters": text.get("letters"),
                "V": text["V"],
                "dV": round(text["V"] - atoms["V"], 1),
                "W": text.get("words_read"),
                "dW": round(text.get("words_read", 0) - atoms.get("words_read", 0), 3),
                "gain_words": record.get("gain_words"),
                "gain_order": record.get("gain_order"),
            }
        )
    return out


def print_distribution(rows: list[dict]) -> None:
    print("wave      n        dV p10 / p50 / p90 / p99 / max            dW p10 / p50 / p90 / p99 / max     dW > 0.1")
    for wave in [*WAVES, "all"]:
        part = [r for r in rows if wave in ("all", r["wave"])]
        if not part:
            continue
        dv = np.array([r["dV"] for r in part])
        dw = np.array([r["dW"] for r in part])
        qv = np.percentile(dv, [10, 50, 90, 99])
        qw = np.percentile(dw, [10, 50, 90, 99])
        print(
            f"{wave:7} {len(part):6}   "
            + " / ".join(f"{x:+.0f}" for x in qv)
            + f" / {dv.max():+.0f}      "
            + " / ".join(f"{x:+.3f}" for x in qw)
            + f" / {dw.max():+.3f}   {int((dw > 0.1).sum())}"
        )
    print()


def print_top(rows: list[dict], key: str, top: int) -> None:
    print(f"top {top} by {key}:")
    for r in sorted(rows, key=lambda r: -r[key])[:top]:
        print(
            f"  {r['wave']:6} dV {r['dV']:+8.1f}  dW {r['dW']:+.3f}  words {r['W']}  letters {r['letters']}  "
            f"V {r['V']:.1f}  gain_words {r['gain_words']}  gain_order {r['gain_order']}  {r['program']}"
        )
    print()


if __name__ == "__main__":
    main()
