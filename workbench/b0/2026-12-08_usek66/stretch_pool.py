"""
The jobs of stretch_gate.py (a cell under both seeds: its texts and some of its nulls) as quick runs on the pool: the
jobs a round still needs are cut into shards of about equal work and packed, with the modules of the probes, into
ONE script a machine can run with nothing but the deployed components; what comes back is appended to the files.

Question  none of its own; it carries stretch_gate.py.
Measure   as stretch_gate.py: the rows are computed by stretch_gate.rows_of with the same seeds, so a row of the
          pool is the row a local run would write. `collect` counts the text rows that came back with another C or E
          than the file has (a solver of the battery that breaks a tie another way on another machine).
Null      as stretch_gate.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what each reader merges.

The packed script unpacks the modules next to itself and puts the folder on the path. Every finished row is printed
as a line `ROW <json>`; the progress goes through box.report.

Run from data/ (W=../workbench/b0, X as in stretch_gate.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_pool.py bundle --round probe --name usek66_probe --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_pool.py submit --name usek66_probe --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_pool.py wait --out <folder> --results <folder of outputs>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_usek66/stretch_pool.py collect --out <folder> --results <folder of outputs>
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

import stretch_gate as gate
import stretch_units as units
import stretch_families as families

HERE = Path(__file__).resolve().parent
WORKBENCH = HERE.parent
SCRIPTS = HERE.parents[2] / "scripts"
ROW_MARK = "ROW "
SECONDS_OF_READING = {"section": 25.0, "pair": 8.0}
SECONDS_DEFAULT = 12.0
ROWS_OF_SHARD = 45
PACKED = '''"""
Jobs of workbench/b0/2026-12-08_usek66/stretch_gate.py, packed by stretch_pool.py: the modules of the probes travel
inside this file, the jobs to compute are in SHARDS. Usage: <this script> <shard>. Every finished row is printed as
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

    import stretch_gate
    from box import report

    if "stretch_more.py" in MODULES:
        import stretch_more  # noqa: F401

    work = [
        stretch_gate.Job(**(fields | {{"nulls": tuple(fields["nulls"]), "seeds": tuple(fields["seeds"])}}))
        for fields in SHARDS[int(sys.argv[1])]
    ]
    progress = report.Progress(report.job_name(), total=sum(job.readings for job in work), part="stretch", unit="read")
    for job in work:
        for row in stretch_gate.rows_of(job, lambda: progress.advance(1, job.family)):
            row.pop("latin", None)
            print("{mark}" + json.dumps(row, ensure_ascii=False, separators=(",", ":")), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("bundle", "submit", "wait", "collect"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--round", choices=gate.ROUNDS, default="probe")
    parser.add_argument("--split", choices=units.SPLITS, default=gate.MAIN)
    parser.add_argument("--times", type=int, default=1)
    parser.add_argument("--families", nargs="*", default=list(families.FAMILIES))
    parser.add_argument("--only", nargs="*", default=[""], help="only the cells whose name holds one of these")
    parser.add_argument("--more", action="store_true", help="with the family of stretch_more.py (its own registration)")
    parser.add_argument("--first", type=int, help="only the first so many jobs (a trial shard)")
    parser.add_argument("--minutes", type=float, default=30.0, help="the work of one shard, by the estimate")
    parser.add_argument("--name", default="usek66_parts", help="the name of the packed script")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--api", type=Path, default=SCRIPTS / "lamac_api.py")
    parser.add_argument("--results", type=Path, help="the folder the outputs of quick runs are gathered in")
    parser.add_argument("--timeout", type=int, default=5400, help="seconds a shard may take on a machine")
    args = parser.parse_args()
    if args.more:
        import stretch_more  # noqa: F401
    if args.what == "bundle":
        jobs = [
            job
            for job in gate.jobs_of(args.round, args.split, args.times, args.families)
            if any(text in job.cell for text in args.only)
        ][: args.first]
        bundle(jobs, args.minutes, args.out / f"{args.name}.py", args.local)
    elif args.what == "submit":
        submit(args.out / f"{args.name}.py", args.api, args.timeout)
    elif args.what == "wait":
        wait(args.out, args.results)
    else:
        collect(args.files or outputs(args.out, args.results))


def bundle(jobs: list[gate.Job], minutes: float, script: Path, local: int | None) -> None:
    seconds = sum(work_of(job) for job in jobs)
    rows = sum(len(job.seeds) * (1 + len(job.nulls)) for job in jobs)
    count = max(1, round(seconds / (minutes * 60) + 0.5), -(-rows // ROWS_OF_SHARD))
    shards = shards_of(jobs, count)
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(packed(shards))
    print(
        f"{len(jobs)} jobs, at most {seconds / 3600:.1f} core-hours, in {len(shards)} shards -> {script.name} ({script.stat().st_size} bytes)"
    )
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} jobs, at most {sum(work_of(job) for job in shard) / 60:.0f} min")
    if local is not None:
        import runpy

        sys.argv = [str(script), str(local)]
        runpy.run_path(str(script), run_name="__main__")


def work_of(job: gate.Job) -> float:
    """The seconds a job takes at most (every null run), by the estimate; a laid stretch by its length."""
    lays = units.parsed(job.unit)[1]
    return SECONDS_OF_READING.get(job.family, SECONDS_DEFAULT) * job.readings * lays


def shards_of(jobs: list[gate.Job], count: int) -> list[list[gate.Job]]:
    """The jobs in `count` shards of about equal work: the heaviest job first, each to the lightest shard."""
    shards: list[list[gate.Job]] = [[] for _ in range(count)]
    load = [0.0] * count
    for job in sorted(jobs, key=lambda found: -work_of(found)):
        lightest = load.index(min(load))
        shards[lightest].append(job)
        load[lightest] += work_of(job)
    return [shard for shard in shards if shard]


def packed(shards: list[list[gate.Job]]) -> str:
    modules = {
        Path(name).name: base64.b64encode((WORKBENCH / name).read_bytes()).decode() for name in gate.WORKBENCH_FILES
    }
    plain = [[dataclasses.asdict(job) for job in shard] for shard in shards]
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
    """The rows of the outputs appended to the result files; a row the file already has is compared and left out."""
    added = cut = other = unfinished = 0
    for path in files:
        text = path.read_text()
        unfinished += "Traceback" in text
        for line in text.splitlines():
            if not line.startswith(ROW_MARK):
                continue

            row = whole_row(line[len(ROW_MARK) :])
            if row is None:
                cut += 1
            elif gate.kept(row):
                added += 1
            elif row["part"] == "text":
                have = gate.stored(gate.target(row))[row["family"], row["cell"], row["seed"], "text"]
                other += any(have[key] != row[key] and have[key] == have[key] for key in gate.MEASURES)
    print(
        f"{added} rows added from {len(files)} files; {cut} rows cut by the limit of the output; "
        f"{other} text rows with another C or E than the file has; {unfinished} outputs with an error"
    )


def whole_row(text: str) -> dict | None:
    """The row of a line, None for a line the limit of the output cut."""
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return None

    return row if isinstance(row, dict) and "family" in row else None


if __name__ == "__main__":
    main()
