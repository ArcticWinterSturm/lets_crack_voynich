"""
The brute force over wheel procedures (lamac_hruba.py), all shards read and ranked: every program with its cover,
bits without the wheel, bits with the program, the null, the gain over the null and the lexicon share; the best
first. Programs skipped for low cover are counted, not listed.

Run from the root or data/:
python scripts/lamac_hruba_rank.py [--top 40] [--lang ofr]
"""

from __future__ import annotations

import json
import argparse
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--top", type=int, default=40)
    p.add_argument("--lang", default=None)
    args = p.parse_args()
    records, skipped, shards = [], 0, 0
    for path in sorted(DATA.glob("checkpoints/hruba_*.json")) + sorted(DATA.glob("checkpoints/zpracovano/hruba_*.json")):
        if args.lang and not path.stem.endswith(f"_{args.lang}"):
            continue
        shards += 1
        for r in json.loads(path.read_text()).get("records", []):
            r["lang"] = path.stem.split("_")[-1]
            if "skipped" in r:
                skipped += 1
            else:
                records.append(r)
    records.sort(key=lambda r: -min(r["gain"], r["vs_single"]))
    print(f"střípků {shards}, programů prožíhaných {len(records)}, vynechaných pro malé krytí {skipped}")
    print("řazeno podle menšího ze dvou zisků: nad nulou (nula − prog) a nad čtením bez kola (bez − prog); hledaný program má oba kladné")
    print(f"{'program':<58} {'jazyk':<6} {'krytí':>6} {'bez':>6} {'prog':>6} {'nula':>6} {'nad nulou':>9} {'nad bez':>8} {'slovn':>6} {'verdikt':<12} {'otočení'}")
    for r in records[:args.top]:
        turns = " ".join(f"{t}×{n}" for t, n in r.get("turns", [])[:3])
        print(f"{r['program']:<58} {r['lang']:<6} {r['cover']:>6.0%} {r['single']:>6.3f} {r['program_bits']:>6.3f} {r['null']:>6.3f} {r['gain']:>+9.3f} {r['vs_single']:>+8.3f} {r['lexicon']:>6.2f} {verdict(r):<12} {turns}")
    counts = {}
    for r in records:
        counts[verdict(r)] = counts.get(verdict(r), 0) + 1
    print("verdikty: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])))
    if records:
        gains = sorted(r["gain"] for r in records)
        print(f"\nzisk: medián {gains[len(gains) // 2]:+.3f}, 90. percentil {gains[int(len(gains) * 0.9)]:+.3f}, nejvyšší {gains[-1]:+.3f}; program lepší než bez kola: {sum(1 for r in records if r['vs_single'] > 0)} z {len(records)}")


def verdict(r: dict) -> str:
    """One word by the smaller of the two gains (the control of the wheel breaker had +0.5 and +0.7)."""
    g = min(r["gain"], r["vs_single"])
    if g >= 0.3:
        return "velmi dobrý"
    if g >= 0.15:
        return "dobrý"
    if g >= 0.05:
        return "nevíme"
    if g > -0.05:
        return "meh"
    return "špatný"


if __name__ == "__main__":
    main()
