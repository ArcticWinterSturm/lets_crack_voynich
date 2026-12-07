"""
The parts of disc_reader.py (a text of a cell, the draws of one of its nulls) as quick runs on the pool: the parts the
result file does not have yet are cut into shards of about equal work and packed, with the modules of the probe and
the component box.wheel.two_discs, into ONE script a machine can run with nothing but the deployed components; what
comes back is appended to the file.

Question  none of its own; it carries disc_reader.py.
Measure   as disc_reader.py: the rows are computed by disc_reader.part_row with the same seeds, so a row of the pool
          is the row a local run would write.
Null      as disc_reader.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    nothing (disc_common, Word).

The packed script unpacks the modules next to itself, puts two_discs in the place of box.wheel.two_discs (the
component travels with the probe until it is deployed), imports disc_reader from there and prints every finished row
as a line `ROW <json>`; its progress goes through box.report. `--parts text` packs only the texts of the cells (the
trial shard: every path once, minutes).

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_pool.py bundle --set probe --shards 12 --out <folder>
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_pool.py collect <outputs of the runs>
"""

from __future__ import annotations

import sys
import json
import base64
import argparse
import dataclasses
from pathlib import Path

import disc_reader
import disc_common as common

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
COMPONENT = REPO / "scripts" / "box" / "wheel" / "two_discs.py"
MODULES = (COMPONENT, HERE / "disc_common.py", HERE / "disc_reader.py")
SCRIPT_NAME = "disc_parts.py"
ROW_MARK = "ROW "
FULL_WEIGHT = 1.5
PACKED = '''"""
Parts of the reader of the wheel of two discs (workbench/b0/2026-12-07_disky/disc_reader.py), packed by disc_pool.py:
the modules of the probe travel inside this file, the parts to compute are in SHARDS. Usage: disc_parts.py <shard>.
Every finished row is printed as `ROW <json>`.
"""

import sys
import json
import base64
import tempfile
import importlib.util
from pathlib import Path

MODULES = {modules!r}
SHARDS = {shards!r}
DRAWS = {draws!r}


def main() -> None:
    folder = Path(tempfile.mkdtemp()) / "workbench" / "b0" / "packed"
    folder.mkdir(parents=True)
    for name, packed in MODULES.items():
        (folder / name).write_bytes(base64.b64decode(packed))
    sys.path.insert(0, str(folder))

    import box.wheel

    spec = importlib.util.spec_from_file_location("box.wheel.two_discs", folder / "two_discs.py")
    component = importlib.util.module_from_spec(spec)
    sys.modules["box.wheel.two_discs"] = component
    spec.loader.exec_module(component)
    box.wheel.two_discs = component

    import disc_reader
    from box import report

    work = SHARDS[int(sys.argv[1])]
    total = sum(1 if part == "text" else DRAWS for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="discs", unit="read")
    for fields, part in work:
        cell = disc_reader.Cell(**(fields | {{"view": disc_reader.View(**fields["view"])}}))
        row = disc_reader.part_row(cell, part, lambda: progress.advance(1, part))
        if part == "text":
            progress.advance(1, part)
        print("{mark}" + json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def missing(which: str, parts: tuple[str, ...]) -> list[tuple[disc_reader.Cell, str]]:
    """The parts of a set the result file does not have."""
    have = disc_reader.stored(disc_reader.path_of(which))
    return [
        (cell, part) for cell in disc_reader.cells_of(which) for part in parts if part not in have.get(cell.name, {})
    ]


def work_of(cell: disc_reader.Cell, part: str) -> float:
    weight = FULL_WEIGHT if cell.plant == "full" else 1.0
    return weight * (0.05 if part == "text" else common.DRAWS)


def shards_of(parts: list[tuple[disc_reader.Cell, str]], count: int) -> list[list[tuple[disc_reader.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[disc_reader.Cell, str]]] = [[] for _ in range(count)]
    load = [0.0] * count
    for cell, part in sorted(parts, key=lambda found: -work_of(*found)):
        lightest = load.index(min(load))
        shards[lightest].append((cell, part))
        load[lightest] += work_of(cell, part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[disc_reader.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    plain = [[(dataclasses.asdict(cell), part) for cell, part in shard] for shard in shards]
    return PACKED.format(modules=modules, shards=plain, draws=common.DRAWS, mark=ROW_MARK)


def bundle(which: str, parts: tuple[str, ...], count: int, out: Path, local: int | None) -> None:
    found = missing(which, parts)
    shards = shards_of(found, count)
    out.mkdir(parents=True, exist_ok=True)
    script = out / SCRIPT_NAME
    script.write_text(packed(shards))
    print(f"{len(found)} parts in {len(shards)} shards -> {script} ({script.stat().st_size} bytes)")
    for number, shard in enumerate(shards):
        print(f"  shard {number}: {len(shard)} parts, work {sum(work_of(*one) for one in shard):.1f}")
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
            target = disc_reader.path_of("probe" if "| plant " in row["cell"] else "manuscript")
            if row["part"] in disc_reader.stored(target).get(row["cell"], {}):
                continue
            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            added += 1
    print(f"{added} rows added from {len(files)} files")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("bundle", "collect"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--set", default="probe")
    parser.add_argument("--parts", default="text," + ",".join(disc_reader.NULLS))
    parser.add_argument("--shards", type=int, default=12)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    args = parser.parse_args()
    if args.what == "bundle":
        bundle(args.set, tuple(args.parts.split(",")), args.shards, args.out, args.local)
    else:
        collect(args.files)


if __name__ == "__main__":
    main()
