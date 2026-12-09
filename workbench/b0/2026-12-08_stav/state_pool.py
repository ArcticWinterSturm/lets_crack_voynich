"""
The parts of state_run.py (the text of a cell, the draws of one of its nulls) as quick runs on the pool: the parts
the result files do not have yet are cut into shards of about equal work and packed, with the modules of the probes,
into ONE script a machine can run with nothing but the deployed components; what comes back is appended to the files.

Question  none of its own; it carries state_run.py.
Measure   as state_run.py: the rows are computed by state_run.part_row with the same seeds, so a row of the pool is
          the row a local run would write.
Null      as state_run.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what state_common says.

Rounds    probe       the text and the null `line` of every plant, search 1
          gate        for the plants that passed the probe: the other nulls of search 1, and every part of search 2
          cross       the cross check (state_run.cross_cells), text and `line`
          manuscript  every part of the registered cells
The packed script unpacks the modules next to itself and puts the folder on the path. Every finished row is printed
as a line `ROW <json>`; the progress goes through box.report. The stretch with f66r is run here, not on the pool:
on a few hundred letters the battery's solver decides on ties and another machine may break them another way.

Run from data/ (W=../workbench/b0, X as in state_run.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_pool.py bundle --mode probe --minutes 30 --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_pool.py submit --out <folder> --api <lamac_api.py>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_pool.py wait --out <folder> --results <folder of outputs>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_pool.py collect --out <folder> --results <folder of outputs>
"""

from __future__ import annotations

import re
import ast
import sys
import json
import time
import base64
import argparse
import subprocess
import dataclasses
from pathlib import Path

import state_run
import state_common as st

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
    WORKBENCH / "2026-12-08_hledani" / "staged_common.py",
    HERE / "state_common.py",
    HERE / "state_run.py",
)
ROW_MARK = "ROW "
MODES = ("probe", "gate", "cross", "manuscript")
FILE_OF = {"probe": "plant", "gate": "plant", "cross": "cross", "manuscript": "manuscript"}
SECONDS_OF_READING = {"additive": 70.0, "free": 15.0, "walk": 50.0, "pair": 60.0}
PLANT_SECONDS = 20.0
FULL_PAGES = 12
PACKED = '''"""
Parts of workbench/b0/2026-12-08_stav/state_run.py, packed by state_pool.py: the modules of the probes travel inside
this file, the parts to compute are in SHARDS. Usage: <this script> <shard>. Every finished row is printed as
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

    import state_run
    import state_common
    from box import report

    work = [(state_run.cell_of(cell), part) for cell, part in map(tuple, SHARDS[int(sys.argv[1])])]
    total = sum(1 if part == "text" else state_common.DRAWS for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="state", unit="read")
    for cell, part in work:
        row = state_run.part_row(cell, part, lambda: progress.advance(1, part))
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
    parser.add_argument("--mode", choices=MODES, default="probe")
    parser.add_argument("--minutes", type=float, default=30.0, help="the work of one shard, by the estimate")
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--without", nargs="*", default=[], help="not the cells whose name holds one of these")
    parser.add_argument("--skip", nargs="*", default=[], type=Path, help="packed scripts whose parts are on their way")
    parser.add_argument("--name", default="stav_parts", help="the name of the packed script")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--api", type=Path, default=SCRIPTS / "lamac_api.py")
    parser.add_argument("--results", type=Path, help="the folder the outputs of quick runs are gathered in")
    parser.add_argument("--timeout", type=int, default=5400, help="seconds a shard may take on a machine")
    args = parser.parse_args()
    if args.what == "bundle":
        script = args.out / f"{args.name}.py"
        bundle(args.mode, args.minutes, args.only, args.without, args.skip, script, args.local)
    elif args.what == "submit":
        submit(args.out / f"{args.name}.py", args.api, args.timeout)
    elif args.what == "wait":
        wait(args.out, args.results)
    else:
        collect(args.files or outputs(args.out, args.results))


def missing(mode: str) -> list[tuple[state_run.Cell, str]]:
    """The parts of a round (module, Rounds) the result file does not have yet; nothing of the stretch with f66r."""
    rows = state_run.stored(state_run.OUT / f"{FILE_OF[mode]}.jsonl")
    if mode == "manuscript":
        cells = [
            cell
            for addition in (False, True)
            if state_run.registration_path(addition).exists()
            for cell in state_run.manuscript_cells(state_run.registered(addition))
        ]
    elif mode == "cross":
        cells = state_run.cross_cells()
    else:
        cells = state_run.plant_cells()

    parts = []
    for cell in cells:
        if cell.unit == state_run.SPECIAL:
            continue

        if rows.get(cell.name, {}).get("text", {}).get("unwritable"):
            continue

        first = rows.get(dataclasses.replace(cell, search=1).name, {})
        for part in state_run.parts_of(cell):
            if part in rows.get(cell.name, {}):
                continue
            if mode == "probe" and (cell.search != 1 or part not in ("text", "line")):
                continue
            if mode == "gate" and state_run.probed(first) is not True:
                continue
            parts.append((cell, part))
    return parts


def bundle(
    mode: str, minutes: float, only: str, without: list[str], skip: list[Path], script: Path, local: int | None
) -> None:
    sent = {found for path in skip for found in sent_parts(path)}
    parts = [
        (cell, part)
        for cell, part in missing(mode)
        if only in cell.name and not any(found in cell.name for found in without) and (cell.name, part) not in sent
    ]
    seconds = sum(work_of(cell, part) for cell, part in parts)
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


def sent_parts(script: Path) -> set[tuple[str, str]]:
    """The parts (name of the cell, part) a packed script holds."""
    shards = re.search(r"^SHARDS = (.*)$", script.read_text(), re.MULTILINE).group(1)
    return {(state_run.cell_of(cell).name, part) for shard in ast.literal_eval(shards) for cell, part in shard}


def work_of(cell: state_run.Cell, part: str) -> float:
    """The seconds a part takes, by the estimate: a reading of 12 pages by its kind, and the plant written once."""
    readings = 1 if part == "text" else st.DRAWS
    plant = PLANT_SECONDS if cell.writer is not None else 0.0
    return plant + SECONDS_OF_READING[cell.view.kind] * cell.pages / FULL_PAGES * readings


def shards_of(parts: list[tuple[state_run.Cell, str]], count: int) -> list[list[tuple[state_run.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[state_run.Cell, str]]] = [[] for _ in range(count)]
    load = [0.0] * count
    for found in sorted(parts, key=lambda one: -work_of(*one)):
        lightest = load.index(min(load))
        shards[lightest].append(found)
        load[lightest] += work_of(*found)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[state_run.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    plain = [[(dataclasses.asdict(cell), part) for cell, part in shard] for shard in shards]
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

            target = state_run.OUT / f"{file_of(row['cell'])}.jsonl"
            if row["part"] in state_run.stored(target).get(row["cell"], {}):
                continue

            state_run.OUT.mkdir(parents=True, exist_ok=True)
            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            added += 1
    print(f"{added} rows added from {len(files)} files; {cut} rows cut by the limit of the output (bundle again)")


def file_of(name: str) -> str:
    """The result file of a cell, from its name: the manuscript, a plant read by its own view, or a cross check."""
    fields = name.split(" | ")
    if fields[3] == "manuscript":
        return "manuscript"
    stateless = fields[1].split()[0] in ("K0", "A0")
    return "plant" if fields[3].startswith(f"plant by {fields[1]} seed") and not stateless else "cross"


def whole_row(text: str) -> dict | None:
    """The row of a line, None for a line the limit of the output cut."""
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return None

    return row if isinstance(row, dict) and "cell" in row else None


if __name__ == "__main__":
    main()
