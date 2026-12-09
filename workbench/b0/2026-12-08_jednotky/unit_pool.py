"""
The parts of unit_run.py (a text of a cell, the draws of one of its nulls) as quick runs on the pool: the parts the
result file does not have yet are cut into shards of about equal work and packed, with the modules of the probe, into
ONE script a machine can run with nothing but the deployed components; what comes back is appended to the file.

Question  none of its own; it carries unit_run.py.
Measure   as unit_run.py: the rows are computed by unit_run.part_row with the same seeds, so a row of the pool is
          the row a local run would write.
Null      as unit_run.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what unit_common says.

The packed script unpacks the modules of the probe next to itself into a folder it puts at the front of the path, so
the run does not wait for a deploy and reads the very files the registration has the prints of (the components of
the box it needs are deployed; none travels with it). Every
finished row is printed as a line `ROW <json>`; the progress goes through box.report. A plant goes in rounds: its
text and the null `line` first (the probe), the other nulls once the file says it stands above every draw of
`line`, then the second search of the plants that were read.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice:$W/2026-12-08_jednotky"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_pool.py bundle --mode plant --minutes 40 --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_pool.py submit --out <folder> --api <lamac_api.py>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_pool.py wait --out <folder> --results <folder of outputs>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_pool.py collect --out <folder> --results <folder of outputs>
`submit` sends every shard of the packed script as a quick run and keeps the ids of the runs in <folder>/ids.txt;
`wait` looks every five minutes, for at most an hour, whether every id has its output; `collect` appends the rows of
the outputs of those ids (or of the files given) to the result file. Small texts (under a few hundred letters) are
run here, not on the pool: there the battery's solver decides on ties and another machine may break them another way.
"""

from __future__ import annotations

import re
import sys
import json
import time
import base64
import argparse
import functools
import subprocess
import dataclasses
from pathlib import Path

import unit_run
import unit_common as unit

HERE = Path(__file__).resolve().parent
WORKBENCH = HERE.parent
SCRIPTS = HERE.parents[2] / "scripts"
MODULES = (
    WORKBENCH / "2026-11-25_poradi" / "order_common.py",
    WORKBENCH / "2026-12-04_kmen" / "stem_common.py",
    WORKBENCH / "2026-12-05_homofon" / "homofon_common.py",
    WORKBENCH / "2026-12-07_kotva" / "anchor_common.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_text.py",
    WORKBENCH / "2026-12-07_spoj" / "spoj_common.py",
    WORKBENCH / "2026-12-08_dvojice" / "pair_common.py",
    HERE / "unit_common.py",
    HERE / "unit_run.py",
)
COMPONENTS: dict[str, tuple[Path, ...]] = {}
ROW_MARK = "ROW "
WORDS_OF_THAT = 4500
LEAST_SECONDS = 120.0
PACKED = '''"""
Parts of the readers of workbench/b0/2026-12-08_jednotky/unit_run.py, packed by unit_pool.py: the modules of the probe
travel inside this file, the parts to compute are in SHARDS. Usage: <this script> <shard>.
Every finished row is printed as `ROW <json>`.
"""
# shards: {count}

import sys
import json
import base64
import tempfile
import importlib
from pathlib import Path

MODULES = {modules!r}
COMPONENTS = {components!r}
SHARDS = {shards!r}


def main() -> None:
    folder = Path(tempfile.mkdtemp()) / "workbench" / "b0" / "packed"
    folder.mkdir(parents=True)
    for name, packed in MODULES.items():
        (folder / name).write_bytes(base64.b64decode(packed))
    for package, files in COMPONENTS.items():
        home = folder / package
        home.mkdir()
        for name, packed in files.items():
            (home / name).write_bytes(base64.b64decode(packed))
        importlib.import_module(package).__path__.insert(0, str(home))
    sys.path.insert(0, str(folder))

    import unit_run
    import unit_common
    from box import report

    work = SHARDS[int(sys.argv[1])]
    total = sum(1 if part == "text" else unit_common.DRAWS for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="unit", unit="read")
    for fields, part in work:
        axes = {{key: unit_common.Axis(**fields[key]) for key in ("axis", "writer") if fields[key] is not None}}
        cell = unit_run.Cell(**(fields | axes))
        row = unit_run.part_row(cell, part, lambda: progress.advance(1, part))
        if part == "text":
            progress.advance(1, part)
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
    parser.add_argument("--skip", default="#none", help="not the cells whose name holds this text")
    parser.add_argument(
        "--stage", choices=("probe", "gate"), default="gate", help="plants: the probe of power only, or all"
    )
    parser.add_argument("--name", default="jednotky_parts", help="the name of the packed script")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--api", type=Path, default=SCRIPTS / "lamac_api.py")
    parser.add_argument("--results", type=Path, help="the folder the outputs of quick runs are gathered in")
    parser.add_argument("--timeout", type=int, default=5400, help="seconds a shard may take on a machine")
    args = parser.parse_args()
    if args.what == "bundle":
        bundle(args.mode, args.stage, args.minutes, args.only, args.skip, args.out / f"{args.name}.py", args.local)
    elif args.what == "submit":
        submit(args.out / f"{args.name}.py", args.api, args.timeout)
    elif args.what == "wait":
        wait(args.out, args.results)
    else:
        collect(args.files or outputs(args.out, args.results))


def bundle(mode: str, stage: str, minutes: float, only: str, skip: str, script: Path, local: int | None) -> None:
    parts = [(cell, part) for cell, part in missing(mode, stage) if only in cell.name and skip not in cell.name]
    seconds = sum(work_of(*found) for found in parts)
    shards = shards_of(parts, max(1, round(seconds / (minutes * 60) + 0.5)))
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(packed(shards))
    print(
        f"{len(parts)} parts, about {seconds / 3600:.1f} core-hours, in {len(shards)} shards -> {script.name} ({script.stat().st_size} bytes)"
    )
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} parts, about {sum(work_of(*found) for found in shard) / 60:.0f} min")
    if local is not None:
        import runpy

        sys.argv = [str(script), str(local)]
        runpy.run_path(str(script), run_name="__main__")


def wanted(cell: unit_run.Cell, part: str, stage: str, have: dict[str, dict[str, dict]]) -> bool:
    """
    The stages of the plants: `probe` = the text and the null `line` of the first search; `gate` = the other nulls
    of the views whose plant keeps the shape and passed the probe in every unit, and the second search of the views
    READ in every unit (nothing a probe still under way would compute).
    """
    probe = part in ("text", "line") and cell.search == 1
    if stage == "probe" or cell.writer is None or cell.foreign:
        return probe or stage != "probe"
    return not probe and unit_run.view_stands(cell, have, "probe")


def missing(mode: str, stage: str = "gate") -> list[tuple[unit_run.Cell, str]]:
    """The parts of a mode the result file does not have and that are worth running now (module: rounds)."""
    manuscript = mode == "manuscript"
    have = unit_run.stored(unit_run.OUT / ("manuscript.jsonl" if manuscript else "plant.jsonl"))
    cells = unit_run.manuscript_cells(unit_run.registered()) if manuscript else unit_run.plant_cells()
    out = []
    for cell in cells:
        mine = have.get(cell.name, {})
        for part in unit_run.parts_of(cell):
            if part in mine or not unit_run.worth_running(cell, part, mine) or not wanted(cell, part, stage, have):
                continue
            out.append((cell, part))
    return out


def work_of(cell: unit_run.Cell, part: str) -> float:
    """
    The seconds a part takes, by the estimate: a reading of 4500 words takes seconds_per_reading. At least
    LEAST_SECONDS, so that a shard of short parts does not print more rows than the output of a quick run holds.
    """
    readings = 1 if part == "text" else unit.DRAWS
    seconds = words_of(cell.unit, cell.pages) / WORDS_OF_THAT * seconds_per_reading(cell) * readings
    return max(LEAST_SECONDS, seconds)


def seconds_per_reading(cell: unit_run.Cell) -> float:
    """What one reading of 4500 words takes (measured on one core of this machine, the battery in)."""
    axis = cell.axis
    if cell.foreign.startswith("reader"):
        return 30.0
    if axis.family == "K":
        return 6.0 if axis.keyless else 110.0 if axis.edit else 22.0
    if axis.key == "modes":
        return 10.0 + 15.0 * axis.modes
    if axis.key == "shift":
        return 50.0
    return 35.0 if axis.split == "canon" else 25.0


@functools.cache
def words_of(name: str, pages: int) -> int:
    return len(unit.manuscript(name, pages))


def shards_of(parts: list[tuple[unit_run.Cell, str]], count: int) -> list[list[tuple[unit_run.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[unit_run.Cell, str]]] = [[] for _ in range(count)]
    load = [0.0] * count
    for cell, part in sorted(parts, key=lambda found: -work_of(*found)):
        lightest = load.index(min(load))
        shards[lightest].append((cell, part))
        load[lightest] += work_of(cell, part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[unit_run.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    components = {
        package: {path.name: base64.b64encode(path.read_bytes()).decode() for path in paths}
        for package, paths in COMPONENTS.items()
    }
    plain = [[(dataclasses.asdict(cell), part) for cell, part in shard] for shard in shards]
    return PACKED.format(modules=modules, components=components, shards=plain, mark=ROW_MARK, count=len(shards))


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
    """
    The rows of the outputs appended to the result files; a part the file already has is left out. A row of a plant
    that is no cell of unit_run any more (the plants of family U written with words of the stretch only, until
    8 Dec 2026 18:40) goes to plant_own_words.jsonl.
    """
    added = 0
    known = {cell.name for cell in unit_run.plant_cells()}
    for path in files:
        for line in path.read_text().splitlines():
            if not line.startswith(ROW_MARK):
                continue

            row = json.loads(line[len(ROW_MARK) :])
            target = unit_run.OUT / ("plant.jsonl" if "| plant by " in row["cell"] else "manuscript.jsonl")
            if target.name == "plant.jsonl" and row["cell"] not in known:
                target = unit_run.OUT / "plant_own_words.jsonl"
            if row["part"] in unit_run.stored(target).get(row["cell"], {}):
                continue

            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            added += 1
    print(f"{added} rows added from {len(files)} files")


if __name__ == "__main__":
    main()
