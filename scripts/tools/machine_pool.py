"""Summarise the pool collector's private log by the dashboard's job families.

Read one receipt at a time. Count distinct job names across hosts and retries.
This measures evidence of collection, not successful runs or machine counts.
The output contains only public registry fields and aggregate counts and dates.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from datetime import date
from pathlib import Path

from pool import lamac_dashboard as dashboard


def snapshot(log: Path, target: Path) -> None:
    families = dashboard.load_registry()
    dates = {key: Counter() for key in families}
    counts = Counter()
    seen = set()
    notes = 0
    digest = hashlib.sha256()
    with log.open("rb") as handle:
        for line in handle:
            digest.update(line)
            row = json.loads(line)
            if set(row) == {"note", "receipt", "name"}:
                notes += 1
                continue
            name = row["name"]
            family = dashboard.family_of_name(name)
            when = date.fromisoformat(row["collected"][:10])
            if not name or family not in families:
                raise ValueError("Check registry coverage before publishing the snapshot")
            dates[family][when] += 1
            if name not in seen:
                counts[family] += 1
                seen.add(name)
    with target.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("family", "title", "receipts", "distinct_names", "first_collected", "last_collected"))
        for key, family in families.items():
            ds = dates[key]
            writer.writerow(
                (key, family.title, sum(ds.values()), counts[key], min(ds, default="-"), max(ds, default="-"))
            )
    print("SHA256", digest.hexdigest())
    print("receipts", sum(sum(d.values()) for d in dates.values()), "names", len(seen), "notes excluded", notes)
    print("represented", len(counts), "of", len(families))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    snapshot(args.log, args.target)
