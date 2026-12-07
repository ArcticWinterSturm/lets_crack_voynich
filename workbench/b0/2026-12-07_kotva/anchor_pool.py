"""
The parts of anchor_run.py (a text of a cell, the draws of one of its nulls) as quick runs on the pool: the parts the
result file does not have yet are cut into shards of about equal work and packed, with the modules of the probe, into
ONE script a machine can run with nothing but the deployed components; what comes back is appended to the file.

Question  none of its own; it carries anchor_run.py.
Measure   as anchor_run.py: the rows are computed by anchor_run.part_row with the same seeds, so a row of the pool
          is the row a local run would write.
Null      as anchor_run.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what the axis says (anchor_common, Word).

The packed script unpacks the modules next to itself, imports anchor_run from there and prints every finished row as
a line `ROW <json>`; its progress goes through box.report. For a plant, a null after `line` is packed only when the
file says its C stands above every draw of `line`, or when `line` is packed with it.

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_pool.py bundle --mode gate --shards 12 --out <folder>
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_pool.py collect <outputs of the runs>
"""

from __future__ import annotations

import sys
import json
import base64
import argparse
import dataclasses
from pathlib import Path

import anchor_run
import anchor_common as anchor
import homofon_common as homofon

HERE = Path(__file__).resolve().parent
WORKBENCH = HERE.parent
MODULES = (
    WORKBENCH / "2026-11-25_poradi" / "order_common.py",
    WORKBENCH / "2026-12-04_kmen" / "stem_common.py",
    WORKBENCH / "2026-12-05_homofon" / "homofon_common.py",
    HERE / "anchor_common.py",
    HERE / "anchor_run.py",
)
SCRIPT_NAME = "anchor_parts.py"
ROW_MARK = "ROW "
PACKED = '''"""
Parts of the anchor and shift reader (workbench/b0/2026-12-07_kotva/anchor_run.py), packed by anchor_pool.py: the
modules of the probe travel inside this file, the parts to compute are in SHARDS. Usage: anchor_parts.py <shard>.
Every finished row is printed as `ROW <json>`.
"""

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

    import anchor_run
    import anchor_common
    from box import report

    work = SHARDS[int(sys.argv[1])]
    total = sum(1 if part == "text" else anchor_common.DRAWS for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="anchor", unit="read")
    for fields, part in work:
        cell = anchor_run.Cell(**(fields | {{"axis": anchor_common.Axis(**fields["axis"])}}))
        row = anchor_run.part_row(cell, part, lambda: progress.advance(1, part))
        if part == "text":
            progress.advance(1, part)
        print("{mark}" + json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def cells_of(mode: str) -> list[anchor_run.Cell]:
    if mode == "manuscript":
        return anchor_run.manuscript_cells(anchor_run.registered())
    return anchor_run.plant_cells(mode)


def missing(mode: str) -> list[tuple[anchor_run.Cell, str]]:
    """The parts of a mode the result file does not have (module: which nulls of a plant are worth running)."""
    have = anchor_run.stored(anchor_run.OUT / ("manuscript.jsonl" if mode == "manuscript" else "plant.jsonl"))
    out = []
    for cell in cells_of(mode):
        mine = have.get(cell.name, {})
        for part in anchor_run.parts_of(cell, mode):
            if part in mine or not anchor_run.worth_running(cell, part, mine):
                continue
            out.append((cell, part))
    return out


def work_of(cell: anchor_run.Cell, part: str) -> int:
    words = sum(len(page.tokens()) for page in homofon.manuscript(cell.unit, cell.pages).pages)
    return words * (1 if part == "text" else anchor.DRAWS)


def shards_of(parts: list[tuple[anchor_run.Cell, str]], count: int) -> list[list[tuple[anchor_run.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[anchor_run.Cell, str]]] = [[] for _ in range(count)]
    load = [0] * count
    for cell, part in sorted(parts, key=lambda found: -work_of(*found)):
        lightest = load.index(min(load))
        shards[lightest].append((cell, part))
        load[lightest] += work_of(cell, part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[anchor_run.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    plain = [[(dataclasses.asdict(cell), part) for cell, part in shard] for shard in shards]
    return PACKED.format(modules=modules, shards=plain, mark=ROW_MARK)


def bundle(mode: str, count: int, out: Path, local: int | None) -> None:
    parts = missing(mode)
    shards = shards_of(parts, count)
    out.mkdir(parents=True, exist_ok=True)
    script = out / SCRIPT_NAME
    script.write_text(packed(shards))
    print(f"{len(parts)} parts in {len(shards)} shards -> {script} ({script.stat().st_size} bytes)")
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} parts, work {sum(work_of(*found) for found in shard)}")
    if local is not None:
        import runpy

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
            target = anchor_run.OUT / ("plant.jsonl" if "| plant " in row["cell"] else "manuscript.jsonl")
            if row["part"] in anchor_run.stored(target).get(row["cell"], {}):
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
    parser.add_argument("--shards", type=int, default=12)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    args = parser.parse_args()
    if args.what == "bundle":
        bundle(args.mode, args.shards, args.out, args.local)
    else:
        collect(args.files)


if __name__ == "__main__":
    main()
