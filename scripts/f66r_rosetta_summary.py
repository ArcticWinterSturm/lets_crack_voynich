"""
Summary of the full Rosetta run of the Stateful Wheel on f66r (I129, family `f66r_stateful:`).

Question  Over the whole space (rings 2 and 4, cut 2/3, every program, every turning rule, every start), does any
          configuration encipher the Latin `u en mue clef` into the inscription `otcheodaiin chty ykeeschem` (or
          `ykeischem`), merged or by words, and does the manuscript compose more often than the nulls?
Measure   configurations that compose the target (`configs`), summed over the shards, against `configs_tried`;
          per ring x target x mode (merged / words).
Nulls     the same programs on three shuffled wheels (`shuffled wheel N <target>`) and the real wheel against five
          random manuscript targets (`random target N`); the verdict is the manuscript count against theirs.
Control   the shards carry no control; the planted configuration (`plant` in f66r_stateful_wheel_run.txt) is the
          control of this code. A shard that carries one (record label with `plant`) is counted here.
Merges    none here; the canon is applied by f66r_stateful_wheel.py.
Memory    checkpoints are read one at a time and dropped (data/checkpoints/f66r_k*_c23_*of*.json, and the same
          names in checkpoints/zpracovano/ once put aside; a name is counted once, the live copy first).

Run from data/:
~/voynich_venv/bin/python3 ../scripts/f66r_rosetta_summary.py > f66r_rosetta_summary_run.txt
"""

import re
import json
from pathlib import Path
from collections import defaultdict

NAME = re.compile(r"^f66r_k(\d)_c23_(\d+)of(\d+)\.json$")
TARGETS = ("ykeeschem", "ykeischem")


def kind_of(label: str) -> tuple[str, str]:
    if label.startswith("manuscript "):
        return "manuscript", label.split()[-1]
    if label.startswith("shuffled wheel "):
        return "shuffled wheels", label.split()[-1]
    if label.startswith("random target "):
        return "random targets", "random"
    return label, "?"


def main() -> None:
    tried = defaultdict(int)
    hit = defaultdict(int)
    programs = defaultdict(int)
    no_programs = defaultdict(int)
    shards = defaultdict(set)
    expected = {}
    unfinished = []
    controls_seen = 0
    controls_passed = 0
    hits_listed = []

    seen = set()
    paths = [*sorted(Path("checkpoints").glob("f66r_k*_c23_*of*.json"))]
    paths += sorted(Path("checkpoints/zpracovano").glob("f66r_k*_c23_*of*.json"))
    for path in paths:
        match = NAME.match(path.name)
        if not match or path.name in seen:
            continue
        seen.add(path.name)
        ring, shard, of = int(match[1]), int(match[2]), int(match[3])
        expected[ring] = of
        data = json.loads(path.read_text())
        if not data.get("finished"):
            unfinished.append(path.name)
            del data
            continue
        shards[ring].add(shard)
        if data.get("programs") is None:
            no_programs[ring] += 1
        else:
            programs[ring] += data["programs"]
        for record in data["records"]:
            label = record["label"]
            if "plant" in label:
                controls_seen += 1
                controls_passed += bool(record.get("configs"))
                continue
            kind, target = kind_of(label)
            key = (ring, target, record["mode"], kind)
            tried[key] += record["configs_tried"]
            hit[key] += record["configs"]
            for one in record.get("hits", []):
                hits_listed.append((path.name, label, record["mode"], one))
        del data

    print("Rosetta, Stateful Wheel on f66r (I129): full run, cut 2/3")
    for ring in sorted(expected):
        print(
            f"ring {ring}: shards finished {len(shards[ring])} of {expected[ring]}, "
            f"programs {programs[ring]:,} (shards without the count: {no_programs[ring]})"
        )
    print(f"unfinished checkpoints: {len(unfinished)} {' '.join(unfinished)}")
    print(f"controls carried by shards: {controls_seen}, passed {controls_passed}")
    print("  (the control of this code is the planted run in f66r_stateful_wheel_run.txt)")
    print()
    print(f"{'ring':>4} {'target':<10} {'mode':<7} {'kind':<16} {'configs_tried':>16} {'composing':>10}")
    for ring in sorted(expected):
        for target in (*TARGETS, "random"):
            for mode in ("merged", "words"):
                for kind in ("manuscript", "shuffled wheels", "random targets"):
                    key = (ring, target, mode, kind)
                    if key in tried:
                        print(
                            f"{ring:>4} {target:<10} {mode:<7} {kind:<16} "
                            f"{tried[key]:>16,} {hit[key]:>10,}"
                        )
    print()
    for mode in ("merged", "words"):
        for kind in ("manuscript", "shuffled wheels", "random targets"):
            keys = [k for k in tried if k[2] == mode and k[3] == kind]
            print(
                f"total {mode:<7} {kind:<16} configs_tried {sum(tried[k] for k in keys):>16,} "
                f"composing {sum(hit[k] for k in keys):>6,}"
            )
    print()
    print(f"hits listed: {len(hits_listed)}")
    for name, label, mode, one in hits_listed[:50]:
        print(f"  {name} {mode} {label}: {one}")


if __name__ == "__main__":
    main()
