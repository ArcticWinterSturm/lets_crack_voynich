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
Control   per branch (turn x empty x seam; pf, rs asis, q keep): a plain text enciphered by the branch at a random
          k0 into the layout of the first CONTROL_PAGES pages of the form, unwound by the same procedure (page
          settings searched) on the true wheel and on the null wheels: the plant must stand out (sound). Power
          (printed): the share of POWER_STEPS other steps under which the plant does not stand out.
Measure v2 (--measure v2; v1 above stays the default). v1 is blind: on a plant the histogram alignment loses the
          true page settings (signs: 15 of 20 pages on the common offset, coverage 1.0 -> 0.81), and the even split
          of a letter's 2.3-2.9 candidate items adds 1-1.5 bits and pushes every wheel to the ceiling log2(items).
          v2: every page at a setting that parses the most of its words, ties by hard EM (kostra.align_by_coverage;
          only the true setting parses a plant wholly on signs); bits per letter = - log2 likelihood of the letters'
          candidate sets under the EM item distribution (kostra.item_em: a plain letter is one item at every
          setting, its partners in a piece change with the setting), an unparsed word counted as the group's mean
          letters at log2(items) each. Stands out: fewer bits than all NULL_WHEELS_V2 nulls; per branch the summary
          also gives the max statistic (the best configuration of the real wheel against the best of every null
          wheel over the same configurations). Continuity is not computed. The control and its power as in v1.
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
          Measure v2 over reach next and read over4: --write-nx-jobs (data/kostra_p2v2nx_close_jobs.txt and
          data/kostra_p2v2nx_weak_jobs.txt, rows --p1-only close|weak, see write_nx_jobs).
Selection --p1-only close|weak|all (default all, as before): of what floor 1 left standing only the close
          configurations, only the weak ones (far under a failed control), or both; --close-only = --p1-only close.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_unwind.py --check > kostra_unwind_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_unwind.py --write-jobs
"""

from __future__ import annotations

import sys
import json
import math
import time
import shlex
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
MEASURES = ("v1", "v2")
P1_SELECTIONS = ("all", "close", "weak")
NX_JOBS = {only: DATA / f"kostra_p2v2nx_{only}_jobs.txt" for only in ("close", "weak")}
NX_DIR = DATA / "kostra_p2v2nx"
NX_PART_CONFIGS = 18
NX_SPLIT_ABOVE = 180
NX_SECONDS_PER_CONFIG = 150
PI_SLOWDOWN = 3
MIN_COVERAGE = 0.5
NULL_WHEELS_V2 = 19
NULLS_V2 = NULL_WHEELS_V2  # set from --nulls in main
STEPS_SMALL = (0, 1, 2, 3, 4, 17, 34, 51)
SEAMS_PLAIN = ("seamnone", "seamfwdov100", "seamrevov100", "seamfwdpr100", "seamrevpr100")
EM_FINAL_ITERS = 60


def main() -> None:
    args = parse_args()
    if args.write_jobs:
        write_jobs()
        return
    if args.write_e1_jobs:
        write_e1_jobs()
        return
    if args.write_nx_jobs:
        write_nx_jobs()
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
    p.add_argument("--p1-only", choices=P1_SELECTIONS, default="all", help="of what floor 1 left standing: all, only the close configurations, or only the weak ones (far, under a failed control)")
    p.add_argument("--close-only", action="store_true", help="the same as --p1-only close (the rows of kostra_p2e1)")
    p.add_argument("--part", default=None, help="i/n: the i-th of n parts of the shard's configurations (ordered by branch and seam, so a part carries few controls)")
    p.add_argument("--measure", choices=MEASURES, default="v1", help="v1: item entropy on the histogram alignment against NULL_WHEELS; v2: see the module")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--steps", type=int, nargs="+", default=None, help=f"only these steps of the device (e.g. {' '.join(map(str, STEPS_SMALL))}: little turning and the quarters); default every step")
    p.add_argument("--seams", nargs="+", default=None, help=f"only these seam variants by seam_name (e.g. {' '.join(SEAMS_PLAIN)}); default all 13")
    p.add_argument("--folds", choices=("asis", "sent"), default="sent", help="asis: pf and rs as is only; sent: every fold of kostra.SENT_PF x SENT_RS (default)")
    p.add_argument("--qs", nargs="+", choices=("strip", "keep"), default=["keep"], help="q readings in the grid; default keep only (stripping q was never RemoteFox's reading)")
    p.add_argument("--nulls", type=int, default=NULL_WHEELS_V2, help=f"shuffled wheels per configuration for measure v2 (default {NULL_WHEELS_V2}; 5 for a sieve, p >= 1/6)")
    p.add_argument("--pages", type=int, default=MANUSCRIPT_PAGES, help="about this many pages of the form, by stride (0 = all)")
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--write-e1-jobs", action="store_true", help=f"rows of the e1 branch over the close configurations into {JOBS_E1.name}, from the local floor 1 checkpoints")
    p.add_argument("--write-nx-jobs", action="store_true", help="measure v2 rows of reach next and read over4, close and weak apart, from the local floor 1 checkpoints (see the module)")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    args = p.parse_args()
    if args.close_only:
        if args.p1_only == "weak":
            raise ValueError("--close-only with --p1-only weak")
        args.p1_only = "close"
    return args


def run(args: argparse.Namespace) -> None:
    global NULLS_V2
    NULLS_V2 = args.nulls
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    if state.setdefault("measure", args.measure if not state["branches"] else "v1") != args.measure:
        raise ValueError(f"the checkpoint holds measure {state['measure']}, not {args.measure}: another --job or --checkpoint")
    base = kostra.from_args(args)
    standing = None if args.all or args.check else floor1_standing(base, args.p1_only)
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
        if args.steps is not None:
            steps = [k for k in steps if k in args.steps]
        folds = [("asis", "asis")] if args.folds == "asis" else [(pf, rs) for pf in kostra.SENT_PF for rs in kostra.SENT_RS]
        for k in steps:
            for pf, rs in folds:
                for seam, mode, prob in kostra.seam_variants():
                    for q in args.qs:
                        sk = replace(branch, step=k, pf=pf, rs=rs, seam=seam, seam_mode=mode, seam_prob=prob, q=q)
                        if args.seams is not None and sk.seam_name not in args.seams:
                            continue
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
                record["controls"][branch.seam_name] = control(branch) if args.measure == "v1" else control_v2(branch)
            except ValueError as e:
                record["impossible"] = str(e)
                print(f"   control {key} {branch.seam_name}: impossible ({e})", flush=True)
                continue
            p1.save(args, state, False, started_at)
        c = record["controls"][branch.seam_name]
        print(f"   control {key} {branch.seam_name:<16} k0 {c['k0']}: {shown(c)} {'passed' if c['passed'] else 'FAILED'}; power {c['power']:.0%}", flush=True)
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
        record["configs"][cell] = judge(sk, manuscript) if args.measure == "v1" else judge_v2(sk, manuscript)
        done_here += 1
        r = record["configs"][cell]
        controlled = record["controls"][sk.seam_name]["passed"]
        verdict = "stands out" if r["stands_out"] else ("ruled out" if controlled else "weak")
        print(f"   {key} k {sk.step:>2} {name:<34} {shown(r)}: {verdict}", flush=True)
        write_status(args, len(todo), sum(len(b.get("configs", {})) for b in state["branches"].values()), run_started, done_here)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            print("   stopped on request, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
    print_summary(state)
    p1.save(args, state, True, started_at, force=True)


def floor1_standing(base: kostra.Skeleton, only: str = "all") -> dict[tuple[str, str], set[str]]:
    """(branch key, step) -> the configurations floor 1 did not rule out (close, or far under a failed control), of them only as standing_of says."""
    path = Path("checkpoints") / f"kostra_p1_{base.device_name}_g{base.group}_{base.form}.json"
    lamac.pull_checkpoint(path)
    if not path.exists():
        lamac.not_yet(f"floor 1 has no checkpoint {path}: queue floor 2 after floor 1")
    data = json.loads(path.read_text())
    if not data.get("finished"):
        raise ValueError(f"floor 1 checkpoint {path} is not finished")
    return standing_of(data, only)


def standing_of(data: dict, only: str = "all") -> dict[tuple[str, str], set[str]]:
    """
    What floor 1 left standing in its checkpoint data, (branch key, step) -> configuration names.

    Args:
        data: A finished floor 1 checkpoint.
        only: "all": close, or far under a failed control of the seam; "close": the close ones only (also under a
            failed control); "weak": far under a failed control only. close and weak split all.
    """
    if only not in P1_SELECTIONS:
        raise ValueError(f"floor 1 selection {only!r}, not one of {P1_SELECTIONS}")

    out: dict[tuple[str, str], set[str]] = {}
    for key, record in data["branches"].items():
        for k, row in record.get("steps", {}).items():
            if "impossible" in row:
                continue
            for name, v in row.items():
                weak = not v["close"] and not record["controls"]["seams"][name.split("_")[2]]["passed"]
                if (only != "weak" and v["close"]) or (only != "close" and weak):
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
    pages = kostra.manuscript(sk.form, sk.q, sk.pf, sk.rs, sk.sh, sk.bench_order)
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
    plant = replace(branch, step=k0, pf="asis", rs="asis")
    layout = kostra.shape(kostra.manuscript(branch.form, branch.q, "asis", "asis")[:CONTROL_PAGES])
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


def measure_v2(device: kostra.Device, sk: kostra.Skeleton, pages: list[kostra.Page]) -> tuple[float, float]:
    """Bits per letter (see the module) and coverage, the pages at the settings align_by_coverage chooses."""
    unwound = kostra.Unwinder(device, sk, align="coverage").unwind_aligned(pages)
    sets = kostra.letter_sets(unwound.lines)
    p = kostra.item_em(sets, device.n_items, EM_FINAL_ITERS)
    letters = sum(sets.values())
    return -kostra.set_loglik(sets, p) / max(1.0, letters), unwound.coverage


def verdict_v2(real: tuple[float, float], nulls: list[tuple[float, float]]) -> dict:
    """
    Stands out: measured (the real wheel parses at least MIN_COVERAGE of the words) and fewer bits per letter than
    every one of the NULL_WHEELS_V2 null wheels (p < 1/20). Below MIN_COVERAGE the configuration is unmeasured, not
    ruled out: the bits are over the parsed letters only (an unparsed word costs nothing; until 19 Oct 2026 it
    paid a fixed penalty, the same on the real and the shuffled wheel, so a device parsing few words measured
    mostly the penalty).
    """
    return {
        "bits": round(real[0], 4),
        "coverage": round(real[1], 4),
        "measured": real[1] >= MIN_COVERAGE,
        "null_bits": [round(b, 4) for b, _ in nulls],
        "null_coverage": [round(c, 4) for _, c in nulls],
        "stands_out": real[1] >= MIN_COVERAGE and all(real[0] < b for b, _ in nulls),
    }


def judge_v2(sk: kostra.Skeleton, pages: list[kostra.Page]) -> dict:
    real = measure_v2(kostra.Device(sk), sk, pages)
    return verdict_v2(real, [measure_v2(kostra.shuffled_device(sk, seed), sk, pages) for seed in range(1, NULLS_V2 + 1)])


def control_v2(branch: kostra.Skeleton) -> dict:
    """The plant of control(), measured by measure_v2 against NULL_WHEELS_V2 null wheels; power as in control()."""
    rng = random.Random(p1.hash_seed(branch.name + "unwind"))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis")
    layout = kostra.shape(kostra.manuscript(branch.form, branch.q, "asis", "asis")[:CONTROL_PAGES])
    words = sum(sum(sum(p) for p in page) for page in layout)
    letters = kostra.plain_letters(kostra.plain_language(), words * kostra.GROUPS[branch.group][1] + 10, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, plant, key, letters, layout, settings, rng)
    nulls = [measure_v2(kostra.shuffled_device(plant, seed), plant, pages) for seed in range(1, NULLS_V2 + 1)]
    out = verdict_v2(measure_v2(device, plant, pages), nulls)
    others = [k for k in steps if k != k0]
    rng.shuffle(others)
    wrong = [measure_v2(device, replace(plant, step=k), pages)[0] for k in others[:POWER_STEPS]]
    power = sum(w >= out["bits"] for w in wrong) / max(1, len(wrong))
    return out | {"k0": k0, "passed": out["stands_out"], "power": round(power, 3), "wrong_steps_bits": [round(w, 4) for w in wrong]}


def shown(r: dict) -> str:
    """One record (control or configuration) of either measure, for the log."""
    if "bits" in r:
        return f"bits/letter {r['bits']:.3f} (nulls {min(r['null_bits']):.3f}..{max(r['null_bits']):.3f}), coverage {r['coverage']:.3f} (nulls {min(r['null_coverage']):.2f}..{max(r['null_coverage']):.2f})"
    return f"items entropy {r['entropy']:.3f} (nulls {r['null_entropy']}), coverage {r['coverage']:.3f} (nulls {r['null_coverage']}), continuity z {r['z']:+.1f} (nulls {r['null_z']})"


def max_statistic(configs: list[dict]) -> tuple[float, list[float], float]:
    """
    The best (fewest bits) configuration of the real wheel against the best of every null wheel over the same
    configurations (null wheel j is the same shuffled wheel in every configuration): p = (1 + #nulls at or below
    the real best) / (1 + nulls).
    """
    measured = [r for r in configs if r.get("coverage", 1.0) >= MIN_COVERAGE]
    if not measured:
        return math.nan, [], math.nan
    real = min(r["bits"] for r in measured)
    nulls = [min(r["null_bits"][j] for r in measured) for j in range(len(measured[0]["null_bits"]))]
    return real, nulls, (1 + sum(b <= real for b in nulls)) / (1 + len(nulls))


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
        configs = [r for r in record.get("configs", {}).values() if "bits" in r]
        if configs:
            real, nulls, p = max_statistic(configs)
            if math.isnan(p):
                record["max_statistic"] = {"unmeasured": len(configs)}
                print(f"      unmeasured: no configuration parses {MIN_COVERAGE:.0%} of the words", flush=True)
                continue
            record["max_statistic"] = {"bits": round(real, 4), "null_bits": [round(b, 4) for b in nulls], "p": round(p, 4)}
            print(f"   {key}: best of {len(configs)} configurations {real:.3f} bits/letter, best of each null wheel {min(nulls):.3f}..{max(nulls):.3f}: p {p:.2f}", flush=True)


def write_status(args: argparse.Namespace, total: int, done: int, run_started: float, done_here: int, family: str = FAMILY) -> None:
    p1.status(args, family, done, total, "configurations", run_started, done_here)


def write_jobs() -> None:
    rows = [row.replace(p1.FAMILY, FAMILY) for row in p1.job_lines() if " --reach " in row]
    check = f"{FAMILY}: --job {FAMILY}_check{kostra.READING_TAG} --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --check"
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
        n = sum(len(v) for (key, _), v in standing_of(data, "close").items() if key == "vword_e1")
        if n:
            configs += n
            shards += 1
            parts = math.ceil(n / PART_CONFIGS)
            shard, rest = job.removeprefix(f"{p1.FAMILY}_"), row.split(job, 1)[1]
            for i in range(1, parts + 1):
                rows.append(f"{FAMILY}: --job {FAMILY}e1_{shard}_{i}of{parts}{rest} --turns vword --empties yes --close-only --part {i}/{parts}")
    JOBS_E1.write_text("# kostra_unwind.py (floor 2), branch vword e1 (keys may take items that write nothing): only the configurations floor 1 found close\n" + "\n".join(rows) + "\n")
    print(f"{len(rows)} job rows ({shards} shards), {configs} close configurations, into {JOBS_E1}")


def write_nx_jobs() -> None:
    """
    Measure v2 rows of reach next and read over4 under reach nearest or next (reach nearest, read angle went first,
    kostra_p2v2_jobs.txt; under reach at the branch vword e0 leaves nothing standing in floor 1): branch vword e0,
    devices with state only (more than one step of kostra.steps, as kostra_alphabet.is_stateless; it does not depend on
    group and form, so it is computed once per device), shards whose floor 1 checkpoint is here and finished (a branch
    that cannot write the letters left nothing standing in floor 1, so it gets no row). The close
    configurations of floor 1 into NX_JOBS["close"], the weak ones into NX_JOBS["weak"], jobs
    kostra_p2v2_<close|weak>_<shard>, a shard of more than NX_SPLIT_ABOVE configurations in parts of about
    NX_PART_CONFIGS (_<i>of<n>, --part i/n; kostra_p2v2_join.py --prefix kostra_p2v2_<close|weak>), the check row
    first. Every shard with its configurations and n, or not_yet, into NX_DIR/parts_<time>.txt with the totals.
    """
    stamp = time.strftime("%Y%m%dT%H%M")
    rows: dict[str, list[str]] = {only: [] for only in NX_JOBS}
    listing, totals, check = [], Counter(), None
    stateful: dict[str, bool] = {}
    for row in p1.job_lines():
        options = p1_row_options(row)
        if options.reach == "at" or (options.reach, options.read) == ("nearest", "angle"):
            continue
        branch = replace(kostra.from_args(options), turn="vword", empty=False)
        if branch.device_name not in stateful:
            stateful[branch.device_name] = len(kostra.steps(kostra.Device(branch))) > 1
        if not stateful[branch.device_name]:
            continue

        totals["stateful"] += 1
        shard = options.job.removeprefix(f"{p1.FAMILY}_")
        data = finished_checkpoint(DATA / "checkpoints" / f"{options.job}.json")
        if data is None:
            listing.append(f"{shard} - not_yet - -")
            continue
        totals["finished"] += 1
        rest = row.split(options.job, 1)[1] + " --turns vword --empties no --measure v2"
        check = check or rest
        for only, out in rows.items():
            n = sum(len(v) for (key, _), v in standing_of(data, only).items() if key == "vword_e0")
            parts = 0 if not n else 1 if n <= NX_SPLIT_ABOVE else math.ceil(n / NX_PART_CONFIGS)
            job = f"{FAMILY}v2_{only}_{shard}"
            if parts == 1:
                out.append(f"{FAMILY}: --job {job}{rest} --p1-only {only}")
            elif parts > 1:
                out.extend(f"{FAMILY}: --job {job}_{i}of{parts}{rest} --p1-only {only} --part {i}/{parts}" for i in range(1, parts + 1))
            totals[f"{only} configs"] += n
            listing.append(f"{shard} {only} finished {n} {parts}")
        del data
    if check is None:
        raise ValueError("no finished floor 1 checkpoint of a stateful next / over4 shard here")

    lines = [f"stateful shards of reach next / read over4 (vword e0) {totals['stateful']}, floor 1 finished here {totals['finished']}"]
    scale = totals["stateful"] / totals["finished"] if totals["finished"] else 0.0
    for only, path in NX_JOBS.items():
        path.write_text(
            f"# kostra_unwind.py (floor 2, measure v2), reach next / read over4, devices with state, vword e0, only the {only} configurations of floor 1;"
            f" the check row first, then the shards whose floor 1 finished (list {NX_DIR.name}/parts_{stamp}.txt)\n"
            + "\n".join([f"{FAMILY}: --job {FAMILY}v2_{only}_check{check} --check", *rows[only]])
            + "\n"
        )
        configs = totals[f"{only} configs"]
        hours = configs * NX_SECONDS_PER_CONFIG / 3600
        lines.append(
            f"{only}: {1 + len(rows[only])} rows into {path.name}, {configs} configurations, ~{hours:.0f} core-h at {NX_SECONDS_PER_CONFIG} s (Pi ~{hours * PI_SLOWDOWN:.0f});"
            f" extrapolated to all {totals['stateful']} shards ~{configs * scale:.0f} configurations, ~{hours * scale:.0f} core-h"
        )
    NX_DIR.mkdir(exist_ok=True)
    header = "\n".join(f"# {line}" for line in lines)
    columns = "# shard  selection  floor1  configurations  parts (0: no row, 1: the whole shard, n: parts _<i>of<n>)"
    (NX_DIR / f"parts_{stamp}.txt").write_text("\n".join([header, columns, *listing]) + "\n")
    print("\n".join(lines))


def p1_row_options(row: str) -> argparse.Namespace:
    """The job name and device options of a floor 1 queue row."""
    p = argparse.ArgumentParser()
    kostra.add_arguments(p)
    p.add_argument("--job")
    return p.parse_args(shlex.split(row.split(":", 1)[1]))


def finished_checkpoint(path: Path) -> dict | None:
    """The checkpoint data when it is here and finished, else None."""
    if not path.exists():
        return None
    data = json.loads(path.read_text())
    return data if data.get("finished") else None


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
