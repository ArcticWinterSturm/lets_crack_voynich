"""
The parts of spoj_run.py (a text of a cell, the draws of one of its nulls) as quick runs on the pool: the parts the
result file does not have yet are cut into shards of about equal work and packed, with the modules of the probe, into
ONE script a machine can run with nothing but the deployed components; what comes back is appended to the file.

Question  none of its own; it carries spoj_run.py.
Measure   as spoj_run.py: the rows are computed by spoj_run.part_row with the same seeds, so a row of the pool is
          the row a local run would write.
Null      as spoj_run.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what spoj_common says.

`--addition` takes the cells of spoj_more_run.py (families A, S, Q, R) instead; `collect` sorts the rows by family.

The packed script unpacks the modules of the probe next to itself and the two components the probe added to the box
(box.battery.stem_runs, box.wheel.rays) into folders it puts at the front of the path of their packages, so the run
does not wait for a deploy and reads the very files the registration has the prints of. Every finished row is
printed as a line `ROW <json>`; the progress goes through box.report. A plant goes in two rounds: its text and the
null `line` first (the probe), the other nulls once the file says its C stands above every draw of `line`.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_pool.py bundle --mode plant --shards 12 --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_pool.py collect <outputs of the runs>
"""

from __future__ import annotations

import sys
import json
import base64
import argparse
import functools
import dataclasses
from pathlib import Path

import spoj_run
import spoj_text
import spoj_more_run
import spoj_common as spoj

HERE = Path(__file__).resolve().parent
WORKBENCH = HERE.parent
SCRIPTS = HERE.parents[2] / "scripts"
MODULES = (
    WORKBENCH / "2026-11-25_poradi" / "order_common.py",
    WORKBENCH / "2026-12-04_kmen" / "stem_common.py",
    WORKBENCH / "2026-12-05_homofon" / "homofon_common.py",
    WORKBENCH / "2026-12-07_kotva" / "anchor_common.py",
    HERE / "spoj_text.py",
    HERE / "spoj_common.py",
    HERE / "spoj_run.py",
    HERE / "spoj_more.py",
    HERE / "spoj_more_run.py",
)
COMPONENTS = {
    "box.battery": SCRIPTS / "box" / "battery" / "stem_runs.py",
    "box.wheel": SCRIPTS / "box" / "wheel" / "rays.py",
}
SCRIPT_NAME = "spoj_parts.py"
ROW_MARK = "ROW "
FAMILY_WORK = {"B": 1.0, "C": 2.0, "A": 1.6, "S": 1.3, "P": 1.3, "Q": 2.5, "R": 2.5}
ADDITION = "ASPQR"
PACKED = '''"""
Parts of the readers of workbench/b0/2026-12-07_spoj/spoj_run.py, packed by spoj_pool.py: the modules of the probe
and its two new components travel inside this file, the parts to compute are in SHARDS. Usage: spoj_parts.py <shard>.
Every finished row is printed as `ROW <json>`.
"""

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
    for package, (name, packed) in COMPONENTS.items():
        home = folder / package
        home.mkdir()
        (home / name).write_bytes(base64.b64decode(packed))
        importlib.import_module(package).__path__.insert(0, str(home))
    sys.path.insert(0, str(folder))

    import spoj_run
    import spoj_common
    import spoj_more_run
    from box import report

    work = SHARDS[int(sys.argv[1])]
    total = sum(1 if part == "text" else spoj_common.DRAWS for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="spoj", unit="read")
    for fields, part in work:
        runner = spoj_more_run if "symbol" in fields["axis"] else spoj_run
        axis = (spoj_more_run.more if runner is spoj_more_run else spoj_common).Axis(**fields["axis"])
        row = runner.part_row(spoj_run.Cell(**(fields | {{"axis": axis}})), part, lambda: progress.advance(1, part))
        if part == "text":
            progress.advance(1, part)
        print("{mark}" + json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("bundle", "collect"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--mode", choices=("plant", "manuscript"), default="plant")
    parser.add_argument("--addition", action="store_true", help="the cells of spoj_more_run.py")
    parser.add_argument("--shards", type=int, default=12)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--only", nargs="*", default=[""], help="only the cells whose name holds one of these texts")
    args = parser.parse_args()
    if args.what == "bundle":
        bundle(args.mode, args.addition, args.shards, args.out, args.local, args.only)
    else:
        collect(args.files)


def bundle(mode: str, addition: bool, count: int, out: Path, local: int | None, only: list[str]) -> None:
    parts = [(cell, part) for cell, part in missing(mode, addition) if any(text in cell.name for text in only)]
    shards = shards_of(parts, count)
    out.mkdir(parents=True, exist_ok=True)
    script = out / SCRIPT_NAME
    script.write_text(packed(shards))
    print(f"{len(parts)} parts in {len(shards)} shards -> {script} ({script.stat().st_size} bytes)")
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} parts, work {sum(work_of(*found) for found in shard):.0f}")
    if local is not None:
        import runpy

        sys.argv = [str(script), str(local)]
        runpy.run_path(str(script), run_name="__main__")


def missing(mode: str, addition: bool) -> list[tuple[spoj_run.Cell, str]]:
    """The parts of a mode the result file does not have and that are worth running now (module: two rounds)."""
    if addition:
        have = spoj_run.stored(spoj_more_run.FILE_OF[mode])
        registered = spoj_more_run.registered() if mode == "manuscript" else {}
        cells = spoj_more_run.manuscript_cells(registered) if mode == "manuscript" else spoj_more_run.plant_cells()
    else:
        have = spoj_run.stored(spoj_run.OUT / f"{mode}.jsonl")
        registered = spoj_run.registered() if mode == "manuscript" else {}
        cells = spoj_run.manuscript_cells(registered) if mode == "manuscript" else spoj_run.plant_cells()
    out = []
    for cell in cells:
        mine = have.get(cell.name, {})
        for part in spoj_run.parts_of(cell):
            if part in mine or not spoj_run.worth_running(cell, part, mine):
                continue
            out.append((cell, part))
    return out


def work_of(cell: spoj_run.Cell, part: str) -> float:
    draws = 1 if part == "text" else spoj.DRAWS
    return words_of(cell.unit, cell.pages) * draws * FAMILY_WORK[cell.axis.family] * getattr(cell.axis, "phases", 1)


@functools.cache
def words_of(unit: str, pages: int) -> int:
    return len(spoj_text.manuscript(unit, pages))


def shards_of(parts: list[tuple[spoj_run.Cell, str]], count: int) -> list[list[tuple[spoj_run.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[spoj_run.Cell, str]]] = [[] for _ in range(count)]
    load = [0.0] * count
    for cell, part in sorted(parts, key=lambda found: -work_of(*found)):
        lightest = load.index(min(load))
        shards[lightest].append((cell, part))
        load[lightest] += work_of(cell, part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[spoj_run.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    components = {
        package: (path.name, base64.b64encode(path.read_bytes()).decode()) for package, path in COMPONENTS.items()
    }
    plain = [[(dataclasses.asdict(cell), part) for cell, part in shard] for shard in shards]
    return PACKED.format(modules=modules, components=components, shards=plain, mark=ROW_MARK)


def collect(files: list[Path]) -> None:
    """The rows of the outputs appended to the result files; a part the file already has is left out."""
    added = 0
    for path in files:
        for line in path.read_text().splitlines():
            if not line.startswith(ROW_MARK):
                continue

            row = json.loads(line[len(ROW_MARK) :])
            mode = "plant" if "| plant " in row["cell"] else "manuscript"
            addition = spoj_run.family_of(row["cell"]) in ADDITION
            target = spoj_more_run.FILE_OF[mode] if addition else spoj_run.OUT / f"{mode}.jsonl"
            if row["part"] in spoj_run.stored(target).get(row["cell"], {}):
                continue

            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            added += 1
    print(f"{added} rows added from {len(files)} files")


if __name__ == "__main__":
    main()
