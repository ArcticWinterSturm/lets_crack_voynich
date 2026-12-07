"""
The parts of section_run.py (a text of a cell, the draws of one of its nulls) as quick runs on the pool: the parts the
result file does not have yet are cut into shards of about equal work and packed, with the modules of the probe, into
ONE script a machine can run with nothing but the deployed components; what comes back is appended to the file.

Question  none of its own; it carries section_run.py.
Measure   as section_run.py: the rows are computed by section_run.part_row with the same seeds, so a row of the pool
          is the row a local run would write.
Null      as section_run.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    nothing (section_common, Merged).

The packed script unpacks the modules next to itself and prints every finished row as a line `ROW <json>`; its
progress goes through box.report. The two components this probe added to scripts/box (battery/section_key.py,
control/section_nulls.py) travel inside the script as well and are loaded under their own names, so a machine whose
deployed components are older runs the same code.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva:../workbench/b0/2026-12-07_usek"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_pool.py bundle --mode gate --shards 24 --out <folder>
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_pool.py collect <outputs of the runs>
"""

from __future__ import annotations

import sys
import json
import runpy
import base64
import argparse
import dataclasses
from pathlib import Path

import section_run
import section_common as section

HERE = Path(__file__).resolve().parent
WORKBENCH = HERE.parent
SCRIPTS = HERE.parents[2] / "scripts"
MODULES = (
    WORKBENCH / "2026-11-25_poradi" / "order_common.py",
    WORKBENCH / "2026-12-04_kmen" / "stem_common.py",
    WORKBENCH / "2026-12-05_homofon" / "homofon_common.py",
    WORKBENCH / "2026-12-07_kotva" / "anchor_common.py",
    HERE / "section_common.py",
    HERE / "section_run.py",
)
COMPONENTS = {
    "box.battery.section_key": SCRIPTS / "box" / "battery" / "section_key.py",
    "box.control.section_nulls": SCRIPTS / "box" / "control" / "section_nulls.py",
}
SCRIPT_NAME = "section_parts.py"
ROW_MARK = "ROW "
READS = {"shift": 3, "sign_shift": 3, "regime": 4}
PACKED = '''"""
Parts of the reader with a setting per section (workbench/b0/2026-12-07_usek/section_run.py), packed by
section_pool.py: the modules of the probe travel inside this file, the parts to compute are in SHARDS.
Usage: section_parts.py <shard>. Every finished row is printed as `ROW <json>`.
"""

import sys
import json
import base64
import tempfile
import importlib
import importlib.util
from pathlib import Path

MODULES = {modules!r}
COMPONENTS = {components!r}
SHARDS = {shards!r}


def main() -> None:
    folder = Path(tempfile.mkdtemp()) / "workbench" / "b0" / "packed"
    folder.mkdir(parents=True)
    for name, packed in MODULES.items():
        (folder / name).write_bytes(base64.b64decode(packed))
    sys.path.insert(0, str(folder))
    for target, packed in COMPONENTS.items():
        path = folder / (target.rpartition(".")[2] + ".py")
        path.write_bytes(base64.b64decode(packed))
        spec = importlib.util.spec_from_file_location(target, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[target] = module
        spec.loader.exec_module(module)
        setattr(importlib.import_module(target.rpartition(".")[0]), target.rpartition(".")[2], module)

    import section_run
    import section_common
    from box import report

    work = SHARDS[int(sys.argv[1])]
    total = sum(1 if part == "text" else section_common.DRAWS for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="section", unit="read")
    for fields, part in work:
        cell = section_run.Cell.of(fields)
        row = section_run.part_row(cell, part, lambda: progress.advance(1, part))
        if part == "text":
            progress.advance(1, part)
        print("{mark}" + json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def target_of(mode: str) -> Path:
    return section_run.OUT / ("manuscript.jsonl" if mode == "manuscript" else "plant.jsonl")


def cells_of(mode: str) -> list[section_run.Cell]:
    if mode == "manuscript":
        return section_run.manuscript_cells(section_run.registered())
    return section_run.plant_cells()


def missing(mode: str) -> list[tuple[section_run.Cell, str]]:
    """The parts of a mode the result file does not have (a null of a plant only when its text came back)."""
    have = section_run.stored(target_of(mode))
    out = []
    for cell in cells_of(mode):
        mine = have.get(cell.name, {})
        for part in section_run.parts_of(cell, mode):
            if part not in mine and section_run.worth_running(cell, part, mine):
                out.append((cell, part))
    return out


def work_of(cell: section_run.Cell, part: str) -> int:
    """Words times searches of the key: about what a part costs."""
    words = sum(s.size for s in section.manuscript(cell.unit, cell.pages, "page").sections)
    return words * READS.get(cell.setting.kind, 1) * (1 if part == "text" else section.DRAWS)


def shards_of(parts: list[tuple[section_run.Cell, str]], count: int) -> list[list[tuple[section_run.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[section_run.Cell, str]]] = [[] for _ in range(count)]
    load = [0] * count
    for cell, part in sorted(parts, key=lambda found: -work_of(*found)):
        lightest = load.index(min(load))
        shards[lightest].append((cell, part))
        load[lightest] += work_of(cell, part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[section_run.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    components = {name: base64.b64encode(path.read_bytes()).decode() for name, path in COMPONENTS.items()}
    plain = [[(dataclasses.asdict(cell), part) for cell, part in shard] for shard in shards]
    return PACKED.format(modules=modules, components=components, shards=plain, mark=ROW_MARK)


def bundle(mode: str, count: int, out: Path, local: int | None, only: str | None) -> None:
    parts = [found for found in missing(mode) if only is None or only in found[0].name]
    shards = shards_of(parts, count)
    out.mkdir(parents=True, exist_ok=True)
    script = out / SCRIPT_NAME
    script.write_text(packed(shards))
    print(f"{len(parts)} parts in {len(shards)} shards -> {script} ({script.stat().st_size} bytes)")
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} parts, work {sum(work_of(*found) for found in shard)}")
    if local is not None:
        sys.argv = [str(script), str(local)]
        runpy.run_path(str(script), run_name="__main__")


def collect(files: list[Path]) -> None:
    """The rows of the outputs appended to the result files; a part the file already has is left out."""
    added = 0
    for path in files:
        for line in path.read_text().splitlines():
            if not line.startswith(ROW_MARK):
                continue
            row = json.loads(line[len(ROW_MARK) :])
            target = target_of("plant" if "| plant " in row["cell"] else "manuscript")
            if row["part"] in section_run.stored(target).get(row["cell"], {}):
                continue
            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            added += 1
    print(f"{added} rows added from {len(files)} files")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("bundle", "collect"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--mode", choices=("probe", "gate", "manuscript"), default="gate")
    parser.add_argument("--shards", type=int, default=24)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--only", help="only the cells whose name has this text")
    args = parser.parse_args()
    if args.what == "bundle":
        bundle(args.mode, args.shards, args.out, args.local, args.only)
    else:
        collect(args.files)


if __name__ == "__main__":
    main()
