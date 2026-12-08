"""
The parts of staged_gate.py (a text of a cell, the draws of one of its nulls, under one seed) as quick runs on the
pool: the parts the result files do not have yet are cut into shards of about equal work and packed, with the
modules of the probes, into ONE script a machine can run with nothing but the deployed components; what comes back
is appended to the files.

Question  none of its own; it carries staged_gate.py.
Measure   as staged_gate.py: the rows are computed by staged_gate.part_row with the same seeds, so a row of the
          pool is the row a local run would write.
Null      as staged_gate.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what each reader merges.

The packed script unpacks the modules next to itself and puts the folder on the path. Every finished row is printed
as a line `ROW <json>`; the progress goes through box.report. Short stretches (LOCAL_PAGES of staged_gate) are run
here, not on the pool: there the battery's solver decides on ties and another machine may break them another way.

Run from data/ (W=../workbench/b0, X as in staged_gate.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_pool.py bundle --mode plant --minutes 40 --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_pool.py submit --out <folder> --api <lamac_api.py>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_pool.py wait --out <folder> --results <folder of outputs>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_hledani/staged_pool.py collect --out <folder> --results <folder of outputs>
"""

from __future__ import annotations

import re
import sys
import json
import time
import base64
import argparse
import subprocess
import dataclasses
from pathlib import Path

import staged_gate as gate

HERE = Path(__file__).resolve().parent
WORKBENCH = HERE.parent
SCRIPTS = HERE.parents[2] / "scripts"
MODULES = (
    WORKBENCH / "2026-11-25_poradi" / "order_common.py",
    WORKBENCH / "2026-12-04_kmen" / "stem_common.py",
    WORKBENCH / "2026-12-05_homofon" / "homofon_common.py",
    WORKBENCH / "2026-12-05_homofon" / "homofon_run.py",
    WORKBENCH / "2026-12-07_skupiny" / "grouped_run.py",
    WORKBENCH / "2026-12-07_kotva" / "anchor_common.py",
    WORKBENCH / "2026-12-07_kotva" / "anchor_run.py",
    WORKBENCH / "2026-12-07_usek" / "section_common.py",
    WORKBENCH / "2026-12-07_usek" / "section_run.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_text.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_common.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_run.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_more.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_more_run.py",
    HERE / "inventory.py",
    HERE / "staged_common.py",
    HERE / "staged_readers.py",
    HERE / "staged_gate.py",
)
ROW_MARK = "ROW "
SECONDS_OF_READING = {"I422": 70.0, "I423": 140.0, "I428": 45.0, "I428+": 45.0}
FULL_PAGES = 12
LEAST_SECONDS = 60.0
PACKED = '''"""
Parts of workbench/b0/2026-12-08_hledani/staged_gate.py, packed by staged_pool.py: the modules of the probes travel
inside this file, the parts to compute are in SHARDS. Usage: <this script> <shard>. Every finished row is printed as
`ROW <json>`.
"""
# shards: {count}

import sys
import json
import base64
import tempfile
from pathlib import Path

MODULES = {modules!r}
SHARDS = {shards!r}


def main() -> None:
    folder = Path(tempfile.mkdtemp()) / "workbench" / "b0" / "packed"
    folder.mkdir(parents=True)
    for name, packed in MODULES.items():
        (folder / name).write_bytes(base64.b64decode(packed))
    sys.path.insert(0, str(folder))

    import staged_gate
    from box import report

    work = [staged_gate.Part(**fields) for fields in SHARDS[int(sys.argv[1])]]
    total = sum(1 if part.part == "text" else staged_gate.DRAWS for part in work)
    progress = report.Progress(report.job_name(), total=total, part="staged", unit="read")
    for part in work:
        row = staged_gate.part_row(part, lambda: progress.advance(1, part.part))
        if part.part == "text":
            progress.advance(1, part.part)
        print("{mark}" + json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("bundle", "submit", "wait", "collect"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--mode", choices=("plant", "manuscript"), default="plant")
    parser.add_argument("--minutes", type=float, default=40.0, help="the work of one shard, by the estimate")
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--facts", nargs="*", default=list(gate.FACTS), help="only the views of these readers")
    parser.add_argument("--without", nargs="*", default=[], help="not the cells whose name holds one of these")
    parser.add_argument("--name", default="hledani_parts", help="the name of the packed script")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--api", type=Path, default=SCRIPTS / "lamac_api.py")
    parser.add_argument("--results", type=Path, help="the folder the outputs of quick runs are gathered in")
    parser.add_argument("--timeout", type=int, default=5400, help="seconds a shard may take on a machine")
    args = parser.parse_args()
    if args.what == "bundle":
        bundle(args.mode, args.minutes, args.only, args.facts, args.without, args.out / f"{args.name}.py", args.local)
    elif args.what == "submit":
        submit(args.out / f"{args.name}.py", args.api, args.timeout)
    elif args.what == "wait":
        wait(args.out, args.results)
    else:
        collect(args.files or outputs(args.out, args.results))


def bundle(
    mode: str, minutes: float, only: str, facts: list[str], without: list[str], script: Path, local: int | None
) -> None:
    parts = [
        part
        for part in gate.missing(mode)
        if only in part.name and part.fact in facts and part.pages not in gate.LOCAL_PAGES
        if not any(found in part.name for found in without)
    ]
    seconds = sum(work_of(part) for part in parts)
    shards = shards_of(parts, max(1, round(seconds / (minutes * 60) + 0.5)))
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(packed(shards))
    print(
        f"{len(parts)} parts, about {seconds / 3600:.1f} core-hours, in {len(shards)} shards -> {script.name} ({script.stat().st_size} bytes)"
    )
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} parts, about {sum(work_of(part) for part in shard) / 60:.0f} min")
    if local is not None:
        import runpy

        sys.argv = [str(script), str(local)]
        runpy.run_path(str(script), run_name="__main__")


def work_of(part: gate.Part) -> float:
    """The seconds a part takes, by the estimate: a reading of 12 pages takes SECONDS_OF_READING of its reader."""
    readings = 1 if part.part == "text" else gate.DRAWS
    return max(LEAST_SECONDS, SECONDS_OF_READING[part.fact] * part.pages / FULL_PAGES * readings)


def shards_of(parts: list[gate.Part], count: int) -> list[list[gate.Part]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[gate.Part]] = [[] for _ in range(count)]
    load = [0.0] * count
    for part in sorted(parts, key=lambda found: -work_of(found)):
        lightest = load.index(min(load))
        shards[lightest].append(part)
        load[lightest] += work_of(part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[gate.Part]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    plain = [[dataclasses.asdict(part) for part in shard] for shard in shards]
    return PACKED.format(modules=modules, shards=plain, mark=ROW_MARK, count=len(shards))


def submit(script: Path, api: Path, timeout: int) -> None:
    """Every shard of a packed script sent as a quick run; the ids of the runs are appended to ids.txt beside it."""
    shards = int(re.search(r"^# shards: (\d+)$", script.read_text(), re.MULTILINE).group(1))
    ids = []
    for shard in range(shards):
        sent = subprocess.run(
            [sys.executable, str(api), "try", "--timeout", str(timeout), str(script), str(shard)],
            capture_output=True, text=True, check=True, cwd=api.parent.parent,
        )  # fmt: skip
        ids.append(re.search(r"try --wait \S+_([0-9a-f]{6})\b", sent.stdout).group(1))
    with (script.parent / "ids.txt").open("a") as out:
        out.write("".join(f"{found}\n" for found in ids))
    print(f"{len(ids)} shards sent: {' '.join(ids)}")


def outputs(folder: Path, results: Path) -> list[Path]:
    """The outputs that are there of the runs whose ids are in ids.txt of a folder."""
    ids = (folder / "ids.txt").read_text().split()
    return [path for found in ids for path in sorted(results.glob(f"*_{found}.txt"))]


def wait(folder: Path, results: Path) -> None:
    """Looks every five minutes, for at most an hour, whether every run of ids.txt has its output."""
    ids = (folder / "ids.txt").read_text().split()
    for _ in range(12):
        if len(outputs(folder, results)) == len(ids):
            break
        time.sleep(300)
    print(f"{len(outputs(folder, results))} of {len(ids)} outputs are there")


def collect(files: list[Path]) -> None:
    """The rows of the outputs appended to the result files; a row the file already has is left out."""
    added = cut = 0
    for path in files:
        for line in path.read_text().splitlines():
            if not line.startswith(ROW_MARK):
                continue

            row = whole_row(line[len(ROW_MARK) :])
            if row is None:
                cut += 1
                continue

            target = gate.OUT / ("manuscript.jsonl" if row["cell"].endswith("| manuscript") else "plant.jsonl")
            if (row["fact"], row["cell"], row["seed"], row["part"]) in gate.stored(target):
                continue

            gate.OUT.mkdir(parents=True, exist_ok=True)
            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            added += 1
    print(f"{added} rows added from {len(files)} files; {cut} rows cut by the limit of the output (bundle again)")


def whole_row(text: str) -> dict | None:
    """The row of a line, None for a line the limit of the output cut."""
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return None

    return row if isinstance(row, dict) and "fact" in row else None


if __name__ == "__main__":
    main()
