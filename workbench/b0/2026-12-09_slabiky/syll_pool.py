"""
The parts of syll_run.py as quick runs on the pool: the parts a result file does not have yet are cut into shards of
about equal work and packed, with the modules of the probe and the new component box.battery.syllable_key, into ONE
script a machine can run with nothing but the deployed components; what comes back is appended to the file.

Question  none of its own; it carries syll_run.py.
Measure   as syll_run.py: the rows are computed by syll_run.part_row with the same seeds.
Null      as syll_run.py.
Control   `bundle --local K` runs shard K of the packed script here, the same path a machine takes.
Merged    what syll_common says.

Run from data/ (X as in syll_run.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_pool.py bundle --stage probe --minutes 30 --out <folder>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_pool.py submit --out <folder> --api <lamac_api.py>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_pool.py wait --out <folder> --results <folder of outputs>
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_pool.py collect --out <folder> --results <folder of outputs>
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
from pathlib import Path

import syll_run
import syll_text
import syll_common as syll
from box.battery import syllable_key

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
    WORKBENCH / "2026-12-08_jednotky" / "unit_common.py",
    WORKBENCH / "2026-12-08_stav" / "state_common.py",
    HERE / "syll_text.py",
    HERE / "syll_common.py",
    HERE / "syll_i386.py",
    HERE / "syll_run.py",
)
COMPONENTS = {"box.battery": (Path(syllable_key.__file__),)}
ROW_MARK = "ROW "
WORDS_OF_THAT = 2400
SECONDS_OF_READING = {"K": 60.0 * syll.RESTARTS, "S": 30.0 * syll.RESTARTS}
PACKED = '''"""
Parts of the syllable reader of workbench/b0/2026-12-09_slabiky/syll_run.py, packed by syll_pool.py: the modules of
the probe travel inside this file, the parts to compute are in SHARDS. Usage: <this script> <shard>.
Every finished row is printed as `ROW <json>`.
"""
# shards: {count}

import sys
import json
import time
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

    import syll_run
    from box import report

    work = SHARDS[int(sys.argv[1])]
    total = sum(1 if part == "text" else syll_run.CHUNK for _, part in work)
    progress = report.Progress(report.job_name(), total=total, part="syllables", unit="read")
    for fields, part in work:
        started = time.time()
        row = syll_run.part_row(syll_run.cell_of(fields), part, lambda: progress.advance(1, part))
        row["seconds"] = round(time.time() - started)
        print("{mark}" + json.dumps(row, ensure_ascii=False), flush=True)
    progress.finish()


if __name__ == "__main__":
    main()
'''


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("bundle", "submit", "wait", "collect"))
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--stage", choices=("probe", "gate", "text"), default="probe")
    parser.add_argument("--file", default="plant.jsonl")
    parser.add_argument("--minutes", type=float, default=30.0, help="the work of one shard, by the estimate")
    parser.add_argument("--only", default="", help="only the cells whose name holds this text")
    parser.add_argument("--name", default="slabiky_parts", help="the name of the packed script")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--local", type=int)
    parser.add_argument("--api", type=Path, default=SCRIPTS / "lamac_api.py")
    parser.add_argument("--results", type=Path, help="the folder the outputs of quick runs are gathered in")
    parser.add_argument("--timeout", type=int, default=5400, help="seconds a shard may take on a machine")
    args = parser.parse_args()
    target = syll_run.OUT / args.file
    if args.what == "bundle":
        bundle(target, args.stage, args.minutes, args.only, args.out / f"{args.name}.py", args.local)
    elif args.what == "submit":
        submit(args.out / f"{args.name}.py", args.api, args.timeout)
    elif args.what == "wait":
        wait(args.out, args.results)
    else:
        collect(args.files or outputs(args.out, args.results), target)


def bundle(target: Path, stage: str, minutes: float, only: str, script: Path, local: int | None) -> None:
    parts = [(cell, part) for cell, part in missing(target, stage) if only in cell.name]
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


def missing(target: Path, stage: str) -> list[tuple[syll_run.Cell, str]]:
    """
    The parts the result file does not have. The gate takes only the views whose plant stood above the draws of the
    probe on the stretch (the first seed's text and `line:0`), with both seeds and every null.
    """
    have = syll_run.stored(target)
    out = []
    for cell in syll_run.cells_of(target):
        if stage == "gate" and target.name == "plant.jsonl" and not probed(cell, have):
            continue
        out += [(cell, part) for part in syll_run.parts_of(cell, stage) if part not in have.get(cell.name, {})]
    return out


def probed(cell: syll_run.Cell, have: dict[str, dict[str, dict]]) -> bool:
    if cell.kind != "plant":
        return True

    first = have.get(syll_run.Cell(cell.stretch, cell.view, cell.kind, syll_run.SEEDS[0]).name, {})
    return "text" in first and "line:0" in first and syll_run.verdict_of(first)["probe"]


def work_of(cell: syll_run.Cell, part: str) -> float:
    """The seconds a part takes, by the estimate: a search over WORDS_OF_THAT learning words takes SECONDS_OF_READING."""
    readings = 1 if part == "text" else syll_run.CHUNK
    if cell.kind.startswith("i386"):
        return 60.0 + readings * int(cell.stretch.split("@")[1]) / 4000 * 4.0 * syll.RESTARTS
    if cell.kind.startswith(("in ", "out ")):
        return 60.0 + readings * 60.0

    words = learning_words(cell.stretch, cell.view.clean)
    share = 0.2 if cell.view.top else 1.0
    return 20.0 + readings * (15.0 + words / WORDS_OF_THAT * SECONDS_OF_READING[cell.view.form] * share)


@functools.cache
def learning_words(stretch: str, clean: str) -> int:
    return int(syll_text.learning(syll_text.manuscript(stretch, clean)).sum())


def shards_of(parts: list[tuple[syll_run.Cell, str]], count: int) -> list[list[tuple[syll_run.Cell, str]]]:
    """The parts in `count` shards of about equal work: the heaviest part first, each to the lightest shard."""
    shards: list[list[tuple[syll_run.Cell, str]]] = [[] for _ in range(count)]
    load = [0.0] * count
    for cell, part in sorted(parts, key=lambda found: -work_of(*found)):
        lightest = load.index(min(load))
        shards[lightest].append((cell, part))
        load[lightest] += work_of(cell, part)
    return [shard for shard in shards if shard]


def packed(shards: list[list[tuple[syll_run.Cell, str]]]) -> str:
    modules = {path.name: base64.b64encode(path.read_bytes()).decode() for path in MODULES}
    components = {
        package: {path.name: base64.b64encode(path.read_bytes()).decode() for path in paths}
        for package, paths in COMPONENTS.items()
    }
    plain = [[(syll_run.fields_of(cell), part) for cell, part in shard] for shard in shards]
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


def collect(files: list[Path], target: Path) -> None:
    """The rows of the outputs appended to the result file; a part the file already has is left out."""
    added = 0
    have = syll_run.stored(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    for path in files:
        for line in path.read_text().splitlines():
            if not line.startswith(ROW_MARK):
                continue

            row = json.loads(line[len(ROW_MARK) :])
            if row["part"] in have.get(row["cell"], {}):
                continue

            with target.open("a") as out:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
            have.setdefault(row["cell"], {})[row["part"]] = row
            added += 1
    print(f"{added} rows added from {len(files)} files")


if __name__ == "__main__":
    main()
