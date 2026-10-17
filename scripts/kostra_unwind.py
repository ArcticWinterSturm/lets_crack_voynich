"""
Floor 2 of the stateful breaker with the skeleton of the wheel (kostra.py): the manuscript unwound onto the places of
the wheel, without a key. Under a configuration that floor 1 left standing, does the manuscript unwind (every word
split into the pieces the device writes at the setting the schedule gives it) better than on a shuffled wheel, and
do the unwound words run on into each other as the letters of one running text do?

Unwind    kostra.Unwinder.unwind_aligned: every page unwound at every setting (every line from the page's setting,
          the seam undone), the settings chosen without a key by aligning the item histograms of the pages (right
          up to one common offset); choosing by the words parsed fails (a null wheel parses a plant as fully).
          Coverage = share of the words parsed. The manuscript: about MANUSCRIPT_PAGES pages of the form by stride.
Concentration  the entropy (bits) of the pooled items of the aligned pages: one substitution of a language under
          the right configuration, a mixture on a wrong one.
Continuity  (printed) over the pairs of neighbouring parsed words of a line: the item(s) of the last written letter of the
          first word and of the first written letter of the second (several candidate items share a unit weight);
          mutual information of the pair, as z against SHUFFLES shuffles of the parsed words inside every line (the
          plain letters run on across the word boundary, so the right unwinding has letter-pair information there;
          a shuffle inside the line removes it, and so does a wrong unwinding).
Nulls     the same configuration on NULL_WHEELS shuffled wheels (lamac_sito.shuffled_wheel), unwound the same way.
Verdict   stands out = item entropy below every null's by ENTROPY_MARGIN (under reach at, the first version's
          coverage and continuity failed the control: null wheels parse 91-100 % of a plant). A configuration that does
          not stand out is ruled out only where the control of its branch passed; else "weak".
Control   per branch (turn x empty x seam; pf, rs asis, q strip): a plain text enciphered by the branch at a random
          k0 into the layout of the first CONTROL_PAGES pages of the form, unwound by the same procedure (page
          settings searched) on the true wheel and on the null wheels: the plant must stand out (sound). Power
          (printed): the share of POWER_STEPS other steps under which the plant does not stand out.
Input     the configurations floor 1 did not rule out: the checkpoint of the floor 1 job of the same device, group
          and form (checkpoints/kostra_p1_<device>_g<group>_<form>.json, pulled from the store), close or weak;
          the job exits NOT_YET when that checkpoint is missing (the runner returns it later) and fails when it is unfinished. --all takes
          every configuration (local runs).
Merges    kostra's alphabet, pf and rs folds on both sides, q on the manuscript.

Queue     `kostra_p2: --job NAME --ring R --cut C --family F --out O --emit E --group G --form X` (same shards as
          floor 1); rows: --write-jobs (data/kostra_p2_jobs.txt), the check row first (--check: the controls of the
          shard only). The e1 branch over the close configurations of floor 1 only: --write-e1-jobs
          (data/kostra_p2e1_jobs.txt, rows --turns vword --empties yes --close-only), each shard in parts of at most
          PART_CONFIGS configurations (--part i/n, jobs kostra_p2e1_<shard>_<i>of<n>; floor 3 joins them with --floor2-parts).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_unwind.py --check > kostra_unwind_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_unwind.py --write-jobs
"""

from __future__ import annotations

import sys
import json
import math
import time
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import kostra  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402

FAMILY = "kostra_p2"
SHUFFLES = 20
ENTROPY_MARGIN = 0.05
NULL_WHEELS = 2
CONTROL_PAGES = 20
POWER_STEPS = 4
MANUSCRIPT_PAGES = 40
DATA = Path(__file__).resolve().parent.parent / "data"
JOBS = DATA / "kostra_p2_jobs.txt"
JOBS_E1 = DATA / "kostra_p2e1_jobs.txt"
PART_CONFIGS = 60


def main() -> None:
    args = parse_args()
    if args.write_jobs:
        write_jobs()
        return
    if args.write_e1_jobs:
        write_e1_jobs()
        return

    lamac.install_stop()
    run(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kostra.add_arguments(p)
    p.add_argument("--job", default="kostra_p2_local")
    p.add_argument("--turns", nargs="+", default=list(kostra.TURNS), choices=kostra.TURNS)
    p.add_argument("--empties", nargs="+", default=["no", "yes"], choices=("no", "yes"))
    p.add_argument("--check", action="store_true", help="the controls of the shard only (the Pi check before the pool)")
    p.add_argument("--all", action="store_true", help="every configuration, not only what floor 1 left standing")
    p.add_argument("--close-only", action="store_true", help="of what floor 1 left standing only the close configurations (not the weak ones)")
    p.add_argument("--part", default=None, help="i/n: the i-th of n parts of the shard's configurations (ordered by branch and seam, so a part carries few controls)")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--pages", type=int, default=MANUSCRIPT_PAGES, help="about this many pages of the form, by stride (0 = all)")
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--write-e1-jobs", action="store_true", help=f"rows of the e1 branch over the close configurations into {JOBS_E1.name}, from the local floor 1 checkpoints")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def run(args: argparse.Namespace) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    base = kostra.from_args(args)
    standing = None if args.all or args.check else floor1_standing(base, args.close_only)
    print(
        f"== floor 2, unwinding: device {base.device_name}, group {base.group}, form {base.form}; configurations from floor 1: {'all' if standing is None else sum(len(v) for v in standing.values())}",
        flush=True,
    )

    branches = [replace(base, turn=t, empty=e == "yes") for t in args.turns for e in args.empties]
    todo = []
    for branch in branches:
        key = f"{branch.turn}_e{int(branch.empty)}"
        if not p1.n_steps(branch, 0):
            state["branches"].setdefault(key, {})["impossible"] = p1.impossible_why(kostra.Device(branch))
            continue
        steps = list(kostra.steps(kostra.Device(branch)))
        if args.max_steps:
            steps = steps[: args.max_steps]
        for k in steps:
            for pf in kostra.SENT_PF:
                for rs in kostra.SENT_RS:
                    for seam, mode, prob in kostra.seam_variants():
                        for q in ("strip", "keep"):
                            sk = replace(branch, step=k, pf=pf, rs=rs, seam=seam, seam_mode=mode, seam_prob=prob, q=q)
                            name = f"{pf}_{rs}_{sk.seam_name}_{q}"
                            if standing is None or name in standing.get((key, str(k)), set()):
                                todo.append((key, sk, name))

    if args.part:
        todo = part_of(todo, args.part)
    seams = sorted(
        {(sk.turn, sk.empty, sk.seam, sk.seam_mode, sk.seam_prob) for _, sk, _ in todo}
        if not args.check
        else {(b.turn, b.empty, s, m, pr) for b in branches if p1.n_steps(b, 0) for s, m, pr in kostra.seam_variants()}
    )
    run_started, done_here = time.time(), 0
    for n, (turn, empty, seam, mode, prob) in enumerate(seams, start=1):
        branch = replace(base, turn=turn, empty=empty, seam=seam, seam_mode=mode, seam_prob=prob)
        key = f"{turn}_e{int(empty)}"
        record = state["branches"].setdefault(key, {"controls": {}, "configs": {}})
        record.setdefault("controls", {})
        record.setdefault("configs", {})
        if branch.seam_name not in record["controls"]:
            p1.status(args, FAMILY, 0, len(todo), f"configurations (control {n}/{len(seams)} {key} {branch.seam_name})", run_started, 0)
            try:
                record["controls"][branch.seam_name] = control(branch)
            except ValueError as e:
                record["impossible"] = str(e)
                print(f"   control {key} {branch.seam_name}: impossible ({e})", flush=True)
                continue
            p1.save(args, state, False, started_at)
        c = record["controls"][branch.seam_name]
        print(
            f"   control {key} {branch.seam_name:<16} k0 {c['k0']}: items entropy {c['entropy']:.3f} (nulls {c['null_entropy']}), coverage {c['coverage']:.3f} (nulls {c['null_coverage']}), continuity z {c['z']:+.1f} (nulls {c['null_z']}) {'passed' if c['passed'] else 'FAILED'}; power {c['power']:.0%}",
            flush=True,
        )
    if args.check:
        p1.save(args, state | {"finished": True}, True, started_at, force=True)
        return

    pages_cache: dict = {}
    for key, sk, name in todo:
        record = state["branches"][key]
        cell = f"{sk.step}|{name}"
        if cell in record["configs"] or "impossible" in record or sk.seam_name not in record["controls"]:
            continue
        manuscript = pages_cache.setdefault((sk.q, sk.pf, sk.rs), pages_of(sk, args.pages))
        record["configs"][cell] = judge(sk, manuscript)
        done_here += 1
        r = record["configs"][cell]
        controlled = record["controls"][sk.seam_name]["passed"]
        verdict = "stands out" if r["stands_out"] else ("ruled out" if controlled else "weak")
        print(f"   {key} k {sk.step:>2} {name:<34} entropy {r['entropy']:.3f} (nulls {r['null_entropy']}), coverage {r['coverage']:.3f}, z {r['z']:+.1f} (nulls {r['null_z']}): {verdict}", flush=True)
        write_status(args, len(todo), sum(len(b.get("configs", {})) for b in state["branches"].values()), run_started, done_here)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            print("   stopped on request, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)
    print_summary(state)


def floor1_standing(base: kostra.Skeleton, close_only: bool = False) -> dict[tuple[str, str], set[str]]:
    """(branch key, step) -> the configurations floor 1 did not rule out (close, or far under a failed control; close only with close_only)."""
    path = Path("checkpoints") / f"kostra_p1_{base.device_name}_g{base.group}_{base.form}.json"
    lamac.pull_checkpoint(path)
    if not path.exists():
        lamac.not_yet(f"floor 1 has no checkpoint {path}: queue floor 2 after floor 1")
    data = json.loads(path.read_text())
    if not data.get("finished"):
        raise ValueError(f"floor 1 checkpoint {path} is not finished")
    return standing_of(data, close_only)


def standing_of(data: dict, close_only: bool = False) -> dict[tuple[str, str], set[str]]:
    out: dict[tuple[str, str], set[str]] = {}
    for key, record in data["branches"].items():
        for k, row in record.get("steps", {}).items():
            if "impossible" in row:
                continue
            for name, v in row.items():
                seam = name.split("_")[2]
                if v["close"] or (not close_only and not record["controls"]["seams"][seam]["passed"]):
                    out.setdefault((key, k), set()).add(name)
    return out


def part_of(todo: list, part: str) -> list:
    """The i-th of n contiguous parts ('i/n', 1-based) of the configurations ordered by branch key and seam."""
    i, n = (int(x) for x in part.split("/"))
    if not 1 <= i <= n:
        raise ValueError(f"--part {part}: i must be 1..n")
    ordered = sorted(todo, key=lambda t: (t[0], t[1].seam_name))
    return ordered[(i - 1) * len(ordered) // n : i * len(ordered) // n]


def pages_of(sk: kostra.Skeleton, n_pages: int) -> list[kostra.Page]:
    """About n_pages pages of the form taken by stride (every section of it), all pages when n_pages is 0."""
    pages = kostra.manuscript(sk.form, sk.q, sk.pf, sk.rs)
    return pages[:: max(1, len(pages) // n_pages)] if n_pages else pages


def judge(sk: kostra.Skeleton, pages: list[kostra.Page]) -> dict:
    """Coverage and continuity of the pages under sk and under the null wheels."""
    rng = random.Random(p1.hash_seed(sk.name))
    real = measure(kostra.Device(sk), sk, pages, rng)
    nulls = [measure(kostra.shuffled_device(sk, seed), sk, pages, rng) for seed in range(1, NULL_WHEELS + 1)]
    return verdict(real, nulls)


def measure(device: kostra.Device, sk: kostra.Skeleton, pages: list[kostra.Page], rng: random.Random) -> tuple[float, float, float]:
    """Coverage, boundary continuity z and the entropy of the pooled items, the pages at their aligned settings."""
    unwound = kostra.Unwinder(device, sk).unwind_aligned(pages)
    return unwound.coverage, continuity(unwound.lines, rng), entropy(kostra.item_histogram(unwound.lines))


def entropy(histogram) -> float:
    total = sum(histogram.values())
    return -sum(c / total * math.log2(c / total) for c in histogram.values() if c) if total else math.inf


def verdict(real: tuple[float, float, float], nulls: list[tuple[float, float, float]]) -> dict:
    """Stands out: the pooled items of the aligned pages are more concentrated than on every null wheel by ENTROPY_MARGIN."""
    coverage, z, h = real
    stands_out = all(h < hh - ENTROPY_MARGIN for _, _, hh in nulls)
    return {
        "coverage": round(coverage, 4),
        "z": round(z, 2),
        "entropy": round(h, 3),
        "null_coverage": [round(c, 4) for c, _, _ in nulls],
        "null_z": [round(zz, 2) for _, zz, _ in nulls],
        "null_entropy": [round(hh, 3) for _, _, hh in nulls],
        "stands_out": stands_out,
    }


def continuity(lines: list[list], rng: random.Random) -> float:
    """
    z of the boundary mutual information against SHUFFLES shuffles of the parses inside every line; 0 (undetermined)
    when the unwinding has too few pairs, or fewer than two shuffles have enough of them (a shuffle moves the
    unparsed words, so its pair count differs; the short ones are left out of the null).
    """
    real = boundary_information(lines)
    if math.isnan(real):
        return 0.0
    shuffled = []
    for _ in range(SHUFFLES):
        mixed = []
        for line in lines:
            line = list(line)
            rng.shuffle(line)
            mixed.append(line)
        shuffled.append(boundary_information(mixed))
    shuffled = [s for s in shuffled if not math.isnan(s)]
    if len(shuffled) < 2:
        return 0.0
    spread = statistics.pstdev(shuffled)
    if not spread:
        return 0.0
    return (real - statistics.fmean(shuffled)) / spread


def boundary_information(lines: list[list]) -> float:
    """Mutual information (bits) of (last written letter of a word, first written letter of the next), items weighted."""
    joint: Counter = Counter()
    for line in lines:
        for a, b in zip(line, line[1:]):
            if a is None or b is None:
                continue
            left = next((c for c in reversed(a) if c is not None), None)
            right = next((c for c in b if c is not None), None)
            if left is None or right is None:
                continue
            weight = 1.0 / (len(left) * len(right))
            for x in left:
                for y in right:
                    joint[x, y] += weight
    total = sum(joint.values())
    if total < 50:
        return math.nan
    rows: Counter = Counter()
    cols: Counter = Counter()
    for (x, y), n in joint.items():
        rows[x] += n
        cols[y] += n
    return sum(n / total * math.log2(n * total / (rows[x] * cols[y])) for (x, y), n in joint.items())


def control(branch: kostra.Skeleton) -> dict:
    """The plant of the branch at a random k0, unwound on the true wheel and the null wheels (see the module)."""
    rng = random.Random(p1.hash_seed(branch.name + "unwind"))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis", q="strip")
    layout = kostra.shape(kostra.manuscript(branch.form, "strip", "asis", "asis")[:CONTROL_PAGES])
    words = sum(sum(sum(p) for p in page) for page in layout)
    letters = kostra.plain_letters(kostra.plain_language(), words * kostra.GROUPS[branch.group][1] + 10, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, plant, key, letters, layout, settings, rng)
    real = measure(device, plant, pages, rng)
    nulls = [measure(kostra.shuffled_device(plant, seed), plant, pages, rng) for seed in range(1, NULL_WHEELS + 1)]
    out = verdict(real, nulls)
    others = [k for k in steps if k != k0]
    rng.shuffle(others)
    wrong = [verdict(measure(device, replace(plant, step=k), pages, rng), nulls)["stands_out"] for k in others[:POWER_STEPS]]
    return out | {"k0": k0, "passed": out["stands_out"], "power": round(sum(not w for w in wrong) / max(1, len(wrong)), 3)}


def print_summary(state: dict) -> None:
    print("\n== summary: stands out / ruled out (control passed) / weak (control failed)", flush=True)
    for key, record in state["branches"].items():
        if "impossible" in record:
            print(f"   {key}: impossible ({record['impossible']})", flush=True)
            continue
        counts = Counter()
        for cell, r in record.get("configs", {}).items():
            seam = cell.split("|")[1].split("_")[2]
            counts["stands out" if r["stands_out"] else "ruled out" if record["controls"][seam]["passed"] else "weak"] += 1
        print(f"   {key}: " + ", ".join(f"{k} {v}" for k, v in counts.items()), flush=True)


def write_status(args: argparse.Namespace, total: int, done: int, run_started: float, done_here: int, family: str = FAMILY) -> None:
    p1.status(args, family, done, total, "configurations", run_started, done_here)


def write_jobs() -> None:
    rows = [row.replace(p1.FAMILY, FAMILY) for row in p1.job_lines() if " --reach " in row]
    check = f"{FAMILY}: --job {FAMILY}_check --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --check"
    JOBS.write_text(
        "# kostra_unwind.py (floor 2): the controls of one shard first, then the shards of floor 1 (each reads what floor 1 left standing; queue after floor 1)\n" + "\n".join([check, *rows]) + "\n"
    )
    print(f"{1 + len(rows)} job rows into {JOBS}")


def write_e1_jobs() -> None:
    """Rows of the vword e1 branch over the close configurations, for the shards whose floor 1 finished with at least
    one, in parts of at most PART_CONFIGS configurations (jobs kostra_p2e1_<shard>_<i>of<n>)."""
    rows, configs, shards = [], 0, 0
    for row in p1.job_lines():
        if " --reach " not in row:
            continue
        job = row.split("--job ")[1].split()[0]
        path = DATA / "checkpoints" / f"{job}.json"
        if not path.exists():
            continue
        data = json.loads(path.read_text())
        if not data.get("finished"):
            continue
        n = sum(len(v) for (key, _), v in standing_of(data, close_only=True).items() if key == "vword_e1")
        if n:
            configs += n
            shards += 1
            parts = math.ceil(n / PART_CONFIGS)
            shard, rest = job.removeprefix(f"{p1.FAMILY}_"), row.split(job, 1)[1]
            for i in range(1, parts + 1):
                rows.append(f"{FAMILY}: --job {FAMILY}e1_{shard}_{i}of{parts}{rest} --turns vword --empties yes --close-only --part {i}/{parts}")
    JOBS_E1.write_text("# kostra_unwind.py (floor 2), branch vword e1 (keys may take items that write nothing): only the configurations floor 1 found close\n" + "\n".join(rows) + "\n")
    print(f"{len(rows)} job rows ({shards} shards), {configs} close configurations, into {JOBS_E1}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
