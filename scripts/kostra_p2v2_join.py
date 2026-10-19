"""
Floor 2, measure v2, of one shard that ran in parts (--part i/n of kostra_unwind, jobs <prefix>_<shard>_<i>of<n>):
are the parts complete, and does the manuscript, over every configuration of the shard joined, unwind into fewer
bits per letter on the real wheel than on the null wheels?

Completeness  every i of 1..n exactly once, every part finished and measured with v2, and the cells of part i are
          exactly the i-th slice of the shard's configurations rebuilt from its queue row the way kostra_unwind.run
          does (floor 1 checkpoint of the device, the steps, pf x rs x seam x q, part_of): no cell missing, none extra,
          none in two parts. Controls of the same seam carried by several parts must be identical.
Measure   bits per letter of kostra_unwind.measure_v2 as stored in the parts (nothing is recomputed).
Max statistic  per branch and over the whole shard: the best (fewest bits) configuration of the real wheel against
          the best of every null wheel j over the same configurations (null wheel j = lamac_sito.shuffled_wheel with
          seed j, independent of the configuration, so the index is shared across cells and parts);
          p = (1 + #null bests <= real best) / (1 + nulls); gap = lowest null best - real best (> 0: the manuscript
          below every null). Also without k = 0 (the step that does not turn the wheel).
Null      the NULL_WHEELS_V2 = 19 shuffled wheels of the parts (smallest p 0.05).
Control   the per-seam controls of kostra_unwind.control_v2 stored in the parts (plant at a random k0 on 20 pages,
          coverage 1.0): passed (plant below every null), margin = lowest null - plant, power = share of 4 wrong
          steps the true step beats.
Verdict   stands out: p <= 0.05 over all steps without k = 0 and every control passed; ruled out: p > 0.05, every
          control passed and the lowest power >= 0.5; weak: p > 0.05 and a control failed or power < 0.5;
          undetermined: p <= 0.05 under a failed control, or a device without steps.
Merges    as kostra_unwind --measure v2 (kostra's alphabet, pf and rs folds on both sides, q on the manuscript).

Shared     floor 3 (kostra_alphabet --floor2 kostra_p2v2 --floor2-parts N) joins a split shard with part_count,
          expected_parts and join_parts of this module; a part not finished yet raises PartNotFinished there.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_p2v2_join.py --shard k4c23copy3proj_abovernearest_g2-4_B > kostra_p2v2_join_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import shlex
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import replace
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import kostra_unwind as p2  # noqa: E402

CONTROL_FIELDS = ("bits", "coverage", "k0", "passed", "power", "null_bits", "wrong_steps_bits")
MIN_POWER = 0.5
P_STANDS_OUT = 0.05


def main() -> None:
    args = parse_args()
    row = queue_row(args.jobs, args.prefix, args.shard)
    base = kostra.from_args(row)
    expected = expected_parts(base, row, args.checkpoints)
    n = len(expected)
    print(f"== join of floor 2 parts, measure v2: {args.prefix}_{args.shard}, {n} parts, {sum(len(v) for v in expected)} configurations expected", flush=True)

    joined = join_parts(args.checkpoints, args.prefix, args.shard, expected)
    print(f"   completeness: {n} distinct parts 1..{n}, all finished, measure v2, {len(joined.cells)} configurations = the shard's list, none duplicated", flush=True)

    print_controls(joined)
    print_steps(joined)
    print_verdict(joined, base)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--shard", required=True, help="device_g<group>_<form>, e.g. k4c23copy3proj_abovernearest_g2-4_B")
    p.add_argument("--prefix", default="kostra_p2v2")
    p.add_argument("--jobs", type=Path, default=Path("kostra_p2v2_parts.txt"), help="the queue rows of the parts")
    p.add_argument("--checkpoints", type=Path, default=Path("checkpoints"))
    return p.parse_args()


def part_count(jobs: Path, prefix: str, shard: str) -> int:
    """n of the shard's part rows <prefix>_<shard>_<i>of<n> in the jobs file (checked as queue_row does), 0 when it has none (the shard ran whole)."""
    if not part_rows(jobs, prefix, shard):
        return 0
    return int(queue_row(jobs, prefix, shard).part.split("/")[1])


def queue_row(jobs: Path, prefix: str, shard: str) -> argparse.Namespace:
    """The options of the shard's part rows (all parts share them but --job and --part), checked to agree."""
    rows = part_rows(jobs, prefix, shard)
    if not rows:
        raise ValueError(f"no rows of {prefix}_{shard}_<i>of<n> in {jobs}")

    shared = {key: vars(o) | {"job": None, "part": None} for key, o in rows.items()}
    if len({json.dumps(v, sort_keys=True) for v in shared.values()}) != 1:
        raise ValueError(f"the part rows of {shard} differ in their options")
    ns = {n for _, n in rows}
    if len(ns) != 1 or sorted(i for i, _ in rows) != list(range(1, ns.pop() + 1)):
        raise ValueError(f"the part rows of {shard} are not exactly 1..n of one n: {sorted(rows)[:5]}...")
    for (i, n), o in rows.items():
        if o.part != f"{i}/{n}":
            raise ValueError(f"row {i}of{n} runs --part {o.part}")
    return next(iter(rows.values()))


def part_rows(jobs: Path, prefix: str, shard: str) -> dict[tuple[int, int], argparse.Namespace]:
    """(i, n) -> the parsed options of every row of the jobs file that runs part i of n of the shard."""
    pattern = re.compile(rf"--job {re.escape(prefix)}_{re.escape(shard)}_(\d+)of(\d+) ")
    rows = {}
    with jobs.open() as f:
        for line in f:
            m = pattern.search(line)
            if m:
                rows[(int(m.group(1)), int(m.group(2)))] = parse_row(line)
    return rows


def parse_row(line: str) -> argparse.Namespace:
    """A kostra_p2 queue row parsed with the options kostra_unwind takes."""
    family, rest = line.split(":", 1)
    if family.strip() != p2.FAMILY:
        raise ValueError(f"not a {p2.FAMILY} row: {line[:80]}")
    p = argparse.ArgumentParser()
    kostra.add_arguments(p)
    p.add_argument("--job")
    p.add_argument("--turns", nargs="+", default=list(kostra.TURNS))
    p.add_argument("--empties", nargs="+", default=["no", "yes"])
    p.add_argument("--close-only", action="store_true")
    p.add_argument("--p1-only", choices=p2.P1_SELECTIONS, default="all")
    p.add_argument("--part")
    p.add_argument("--measure")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--pages", type=int, default=p2.MANUSCRIPT_PAGES)
    p.add_argument("--all", action="store_true")
    p.add_argument("--steps", type=int, nargs="+", default=None)
    p.add_argument("--seams", nargs="+", default=None)
    p.add_argument("--folds", choices=("asis", "sent"), default="sent")
    p.add_argument("--qs", nargs="+", default=["keep"])
    p.add_argument("--nulls", type=int, default=p2.NULL_WHEELS_V2)
    options = p.parse_args(shlex.split(rest))
    if options.measure != "v2":
        raise ValueError(f"row {options.job} is measure {options.measure}, not v2")
    if options.close_only:
        options.p1_only = "close"
    return options


def expected_parts(base: kostra.Skeleton, row: argparse.Namespace, checkpoints: Path) -> list[set[tuple[str, str]]]:
    """The cells (branch key, 'k|name') of every part, as kostra_unwind.run builds the todo and part_of cuts it."""
    path = checkpoints / f"kostra_p1_{base.device_name}_g{base.group}_{base.form}.json"
    data = json.loads(path.read_text())
    if not data.get("finished"):
        raise ValueError(f"floor 1 checkpoint {path} is not finished")
    standing = p2.standing_of(data, row.p1_only)
    del data

    todo = []
    for turn in row.turns:
        for empty in row.empties:
            branch = replace(base, turn=turn, empty=empty == "yes")
            key = f"{branch.turn}_e{int(branch.empty)}"
            if not p2.p1.n_steps(branch, 0):
                continue
            steps = list(kostra.steps(kostra.Device(branch)))
            if row.max_steps:
                steps = steps[: row.max_steps]
            for k in steps:
                for pf in kostra.SENT_PF:
                    for rs in kostra.SENT_RS:
                        for seam, mode, prob in kostra.seam_variants():
                            for q in ("strip", "keep"):
                                sk = replace(branch, step=k, pf=pf, rs=rs, seam=seam, seam_mode=mode, seam_prob=prob, q=q)
                                name = f"{pf}_{rs}_{sk.seam_name}_{q}"
                                if name in standing.get((key, str(k)), set()):
                                    todo.append((key, sk, name))

    n = int(row.part.split("/")[1])
    return [{(key, f"{sk.step}|{name}") for key, sk, name in p2.part_of(todo, f"{i}/{n}")} for i in range(1, n + 1)]


def join_parts(checkpoints: Path, prefix: str, shard: str, expected: list[set[tuple[str, str]]]) -> Joined:
    """
    The n = len(expected) part checkpoints <prefix>_<shard>_<i>of<n>.json, read one at a time, each checked against
    its slice of expected_parts, folded into one Joined.

    Raises:
        PartNotFinished: A part checkpoint is there but not finished.
        ValueError: A part is incomplete, duplicated, of another measure, or a stray checkpoint of the shard is there.
    """
    n = len(expected)
    joined = Joined()
    for i in range(1, n + 1):
        read_part(checkpoints / f"{prefix}_{shard}_{i}of{n}.json", expected[i - 1], joined)
    check_no_strays(checkpoints, prefix, shard, n)
    return joined


def read_part(path: Path, expected: set[tuple[str, str]], joined: Joined) -> None:
    """One part checkpoint checked against its slice and folded into joined, then dropped."""
    data = json.loads(path.read_text())
    if not data.get("finished"):
        raise PartNotFinished(f"{path.name} is not finished")
    if data.get("measure") != "v2":
        raise ValueError(f"{path.name} holds measure {data.get('measure')}")

    got = set()
    for key, record in data["branches"].items():
        if "impossible" in record:
            raise ValueError(f"{path.name} {key}: impossible ({record['impossible']})")
        for seam, c in record["controls"].items():
            joined.add_control(key, seam, {f: c[f] for f in CONTROL_FIELDS}, path.name)
        for cell, r in record["configs"].items():
            if (key, cell) in joined.cells:
                raise ValueError(f"{path.name}: {key} {cell} already in {joined.cells[(key, cell)].part}")
            seam = cell.split("|")[1].split("_")[2]
            if seam not in record["controls"]:
                raise ValueError(f"{path.name}: {key} {cell} without the control of {seam}")
            joined.cells[(key, cell)] = Cell(r["bits"], r["coverage"], tuple(r["null_bits"]), path.name, f"{key} k {cell.replace('|', ' ')}", r["stands_out"])
            got.add((key, cell))
    if got != expected:
        raise ValueError(f"{path.name}: {len(expected - got)} configurations missing, {len(got - expected)} extra (e.g. {sorted(expected ^ got)[:3]})")


def check_no_strays(checkpoints: Path, prefix: str, shard: str, n: int) -> None:
    """No checkpoint of the shard under another n, and no whole-shard checkpoint."""
    names = {p.name for p in [*checkpoints.glob(f"{prefix}_{shard}_*of*.json"), *checkpoints.glob(f"{prefix}_{shard}.json")]}
    wanted = {f"{prefix}_{shard}_{i}of{n}.json" for i in range(1, n + 1)}
    if names - wanted:
        raise ValueError(f"other checkpoints of the shard: {sorted(names - wanted)[:5]}")


def print_controls(joined: Joined) -> None:
    print("\n== controls (plant at k0, 20 pages): plant bits/letter (nulls), margin = lowest null - plant, power", flush=True)
    for (key, seam), c in sorted(joined.controls.items()):
        margin = min(c["null_bits"]) - c["bits"]
        print(
            f"   {key} {seam:<14} k0 {c['k0']:>2}: {c['bits']:.3f} (nulls {min(c['null_bits']):.3f}..{max(c['null_bits']):.3f}), coverage {c['coverage']:.3f}, margin {margin:.3f}, "
            f"{'passed' if c['passed'] else 'FAILED'}, power {c['power']:.2f} (wrong steps {min(c['wrong_steps_bits']):.3f}..{max(c['wrong_steps_bits']):.3f}), in {joined.control_parts[(key, seam)]} parts",
            flush=True,
        )


def print_steps(joined: Joined) -> None:
    print("\n== per step (all configurations of the step): best real, best of each null, nulls <= real, p", flush=True)
    for key in joined.branches():
        for k in sorted({int(cell.split("|")[0]) for kk, cell in joined.cells if kk == key}):
            cells = joined.select(key, lambda step, k=k: step == k)
            print(f"   {key} k {k:>2}: {max_statistic(cells).shown()}", flush=True)


def print_verdict(joined: Joined, base: kostra.Skeleton) -> None:
    print("\n== max statistic over the steps", flush=True)
    for key in [*joined.branches(), None]:
        label = key or "shard"
        all_steps = max_statistic(joined.select(key, lambda step: True))
        turning = joined.select(key, lambda step: step != 0)
        print(f"   {label} all steps: {all_steps.shown()}", flush=True)
        if turning:
            print(f"   {label} without k 0: {max_statistic(turning).shown()}", flush=True)
    per_config = sum(all(c.bits < b for b in c.null_bits) for c in joined.cells.values())
    print(f"   single configurations below all their nulls: {per_config} of {len(joined.cells)} (expected ~{len(joined.cells) / 20:.0f} by chance, cells correlated)", flush=True)

    turning = joined.select(None, lambda step: step != 0)
    controls = list(joined.controls.values())
    passed = sum(c["passed"] for c in controls)
    min_power = min(c["power"] for c in controls)
    min_margin = min(min(c["null_bits"]) - c["bits"] for c in controls)
    steps = sorted({int(cell.split("|")[0]) for _, cell in joined.cells})
    print("\n== verdict", flush=True)
    print(f"   device {base.device_name}, group {base.group}, form {base.form}: {len(joined.cells)} configurations, {len(steps)} steps ({steps[0]}..{steps[-1]})", flush=True)
    print(f"   controls passed {passed} of {len(controls)}, lowest power {min_power:.2f}, lowest margin {min_margin:.3f}", flush=True)
    if not turning:
        print("   UNDETERMINED: no step but k 0 (stateless device)", flush=True)
        return

    ms = max_statistic(turning)
    controlled = passed == len(controls)
    if ms.p <= P_STANDS_OUT:
        word = "STANDS OUT" if controlled else "UNDETERMINED (a control failed)"
    else:
        word = "RULED OUT" if controlled and min_power >= MIN_POWER else "WEAK"
    print(f"   {word}: without k 0 p {ms.p:.2f}, gap {ms.gap:+.3f}", flush=True)


def max_statistic(cells: list[Cell]) -> MaxStatistic:
    """Over the measured cells only (coverage at least kostra_unwind.MIN_COVERAGE); every cell unmeasured raises."""
    cells = [c for c in cells if c.coverage >= p2.MIN_COVERAGE]
    if not cells:
        raise ValueError(f"no cell parses {p2.MIN_COVERAGE:.0%} of the words: unmeasured")
    best = min(cells, key=lambda c: c.bits)
    nulls = [min(c.null_bits[j] for c in cells) for j in range(len(best.null_bits))]
    below = sum(b <= best.bits for b in nulls)
    return MaxStatistic(best, len(cells), nulls, below, (1 + below) / (1 + len(nulls)), min(nulls) - best.bits)


class PartNotFinished(ValueError):
    """A part of the shard is still running (or waits): the join cannot be made yet."""


@dataclass
class Cell:
    bits: float
    coverage: float
    null_bits: tuple[float, ...]
    part: str
    name: str
    stands_out: bool = False


@dataclass
class MaxStatistic:
    best: Cell
    n_cells: int
    nulls: list[float]
    below: int
    p: float
    gap: float

    def shown(self) -> str:
        return (
            f"{self.n_cells} configurations, best {self.best.name} {self.best.bits:.3f} (coverage {self.best.coverage:.3f}), "
            f"null bests {min(self.nulls):.3f}..{max(self.nulls):.3f}, {self.below} of {len(self.nulls)} <= real, p {self.p:.2f}, gap {self.gap:+.3f}"
        )


@dataclass
class Joined:
    cells: dict[tuple[str, str], Cell] = field(default_factory=dict)
    controls: dict[tuple[str, str], dict] = field(default_factory=dict)
    control_parts: dict[tuple[str, str], int] = field(default_factory=dict)

    def add_control(self, key: str, seam: str, control: dict, part: str) -> None:
        """Every part recomputes the control of its seams; the copies must agree."""
        known = self.controls.setdefault((key, seam), control)
        if known != control:
            raise ValueError(f"{part}: control {key} {seam} differs from an earlier part")
        self.control_parts[(key, seam)] = self.control_parts.get((key, seam), 0) + 1

    def branches(self) -> list[str]:
        return sorted({key for key, _ in self.cells})

    def standing(self) -> dict[str, set[str]]:
        """Branch key -> the cells 'k|pf_rs_seam_q' floor 2 did not rule out: the cell stands out, or the control of its seam failed (weak)."""
        out: dict[str, set[str]] = {}
        for (key, cell), c in self.cells.items():
            seam = cell.split("|")[1].split("_")[2]
            if c.stands_out or not self.controls[(key, seam)]["passed"]:
                out.setdefault(key, set()).add(cell)
        return out

    def select(self, key: str | None, step_wanted) -> list[Cell]:
        out = []
        for (kk, cell), c in self.cells.items():
            if (key is None or kk == key) and step_wanted(int(cell.split("|")[0])):
                out.append(c)
        return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
