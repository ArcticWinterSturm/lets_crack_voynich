"""
Floor 1 of the stateful breaker with the skeleton of the wheel (kostra.py): the fingerprints of the mechanism,
without a key search. Which configurations of the skeleton write a text whose fingerprints lie as close to the
manuscript as the manuscript lies to itself?

Measure   fingerprints.measure, eight of the ten: seam bits, tall after -y -n vs -l, seam across line end, A drift
          (e -> a along the line), t drift (k -> t), t by run of a class (I101), colour by paragraph A and e;
          without `q after -y` (the wheel writes no q) and `t drift inside a class` (the planted cipher cannot have
          it, fingerprints_report_run.txt). Distance = root mean square of the z over the eight, in units of the
          reference's spread (|z| = NAN_Z where a text cannot have a fingerprint).
Reference the pages of the form (B: hands 2 and 3, A: hand 1; kostra.manuscript, q, pf and rs applied) in GROUPS
          groups by stride; mean and spread over the groups. Threshold: the manuscript against itself, the
          largest distance of a group from the reference of the other groups (fingerprints_report: B max 2.00).
Cipher    kostra.encipher: plain Old French in the layout of group 0's pages (its line word counts), KEYS random
          keys (letter -> item; empty no: items that write at every setting), each with random page settings, the
          closest of them counts (the manuscript's key is unknown; the fingerprints move with the key); the seam
          variants (none, fwd / rev x overwrite / prepend x 1.0 / 0.8 / 0.6) put on the same written text.
Verdict   per configuration (step k x pf x rs x seam x q): close (distance <= threshold) or far. Far rules the
          configuration out only where the branch's control passed (otherwise "weak", nothing ruled out).
Null      the same configuration on the shuffled wheel (lamac_sito.shuffled_wheel, same key and settings) and the
          same branch at k = 0; printed beside, they rule nothing out.
Null run  --null-wheel SEED: the whole grid of the shard (every step, fold, seam, q, the closest of the same KEYS
          random keys) on the wheel shuffled with SEED, against the same references and thresholds, no controls:
          the number of close configurations a wheel without content reaches with the same attempts. Its own
          checkpoint (job kostra_p1null_...); the floors above never read it.
Control   per branch (turn x empty x seam, pf and rs asis): the plant = the branch at a random k0 with one key,
          enciphered into the GROUPS layouts with fresh plain windows, is the reference; its threshold is the plant
          against itself. Sound: SOUND_WINDOWS fresh trials of the same configuration, each scored as a candidate (the closest
          of KEYS new random keys with new page settings), must all lie within the plant's threshold, or the
          branch and seam rule nothing out. Power (printed): the share of 8 other steps and k = 0 beyond it.
Merges    kostra's alphabet (fingerprints.to_alphabet: ch -> e e, t and f kept), pf and rs folds on both sides,
          q kept on the manuscript unless --q strip (stripping it was never RemoteFox's reading).

Queue     `kostra_p1: --job NAME --ring R --cut C --family F --out O --emit E --group G --form X` (lamac_queue.SCRIPTS):
          one device, group and form; turns, empty, steps, folds, seams and q inside; checkpoint after every
          (turn, empty, step), status for the overview. Rows: --write-jobs (data/kostra_p1_jobs.txt), the control
          row first (--check: the controls of the shard only, on the Pi).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_fingerprints.py --check --emit whole > kostra_fingerprints_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_fingerprints.py --write-jobs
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
from functools import lru_cache
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import kostra  # noqa: E402
import fingerprints as fp  # noqa: E402

NAMES = tuple(n for n in fp.NAMES if n not in ("q after -y", "t drift inside a class"))
GROUPS = 8
NAN_Z = fp.NAN_Z
POWER_STEPS = 8
SOUND_WINDOWS = 8
KEYS = 3
DATA = Path(__file__).resolve().parent.parent / "data"
JOBS = DATA / "kostra_p1_jobs.txt"
REACH_JOBS = DATA / "kostra_p1_reach_jobs.txt"
FAMILY = "kostra_p1"


def main() -> None:
    args = parse_args()
    if args.write_jobs:
        write_jobs()
        return

    lamac.install_stop()
    run(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kostra.add_arguments(p)
    p.add_argument("--job", default="kostra_p1_local")
    p.add_argument("--turns", nargs="+", default=list(kostra.TURNS), choices=kostra.TURNS)
    p.add_argument("--empties", nargs="+", default=["no", "yes"], choices=("no", "yes"))
    p.add_argument("--check", action="store_true", help="the controls of the shard only (the Pi check before the pool)")
    p.add_argument("--max-steps", type=int, default=0, help="a smaller run: this many steps per branch (0 = all)")
    p.add_argument("--null-wheel", type=int, default=0, help="the null run: the grid on the wheel shuffled with this seed (0 = the real wheel)")
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def run(args: argparse.Namespace) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = load(args, started_at)
    base = kostra.from_args(args)
    print(f"== floor 1, fingerprints: device {base.device_name}, group {base.group}, form {base.form}; fingerprints {', '.join(NAMES)}" + (f"; NULL RUN, wheel shuffled with seed {args.null_wheel}" if args.null_wheel else ""), flush=True)
    refs = references(base.form)
    for (q, pf, rs), (ref, threshold) in refs.items():
        print(f"   reference form {base.form} q {q} pf {pf} rs {rs}: threshold (manuscript against itself, max of {GROUPS} groups) {threshold:.2f}", flush=True)

    run_started, done_here = time.time(), 0
    branches = [replace(base, turn=t, empty=e == "yes") for t in args.turns for e in args.empties]
    total = sum(n_steps(b, args.max_steps, args.null_wheel) for b in branches)
    write_status(args, state, total, run_started, done_here, "steps (starting)")
    for i, branch in enumerate(branches, start=1):
        key = f"{branch.turn}_e{int(branch.empty)}"
        record = state["branches"].setdefault(key, {"controls": None, "steps": {}})
        device = kostra.Device(branch)
        if not n_steps(branch, 0, args.null_wheel):
            record["impossible"] = impossible_why(device)
            print(f"\n-- branch {branch.turn}, empty {'yes' if branch.empty else 'no'}: impossible ({record['impossible']})", flush=True)
            continue

        if record["controls"] is None and args.null_wheel:
            record["controls"] = {"null_wheel": args.null_wheel}
        if record["controls"] is None:
            write_status(args, state, total, run_started, done_here, f"steps (controls of branch {i}/{len(branches)} {key})")
            try:
                record["controls"] = controls(branch, device)
            except ValueError as e:
                record["impossible"] = str(e)
                print(f"\n-- branch {branch.turn}, empty {'yes' if branch.empty else 'no'}: impossible ({e})", flush=True)
                continue
            save(args, state, False, started_at)
        if not args.null_wheel:
            print_controls(branch, record["controls"])
        write_status(args, state, total, run_started, done_here, f"steps (branch {i}/{len(branches)} {key})")
        if args.check:
            continue

        steps = list(kostra.steps(device))
        if args.max_steps:
            steps = steps[: args.max_steps]
        for k in steps:
            if str(k) in record["steps"]:
                continue
            try:
                record["steps"][str(k)] = measure_step(replace(branch, step=k), refs, args.null_wheel)
            except ValueError as e:
                record["steps"][str(k)] = {"impossible": str(e)}
            done_here += 1
            print_step(branch, k, record["steps"][str(k)], record["controls"])
            write_status(args, state, total, run_started, done_here, f"steps (branch {i}/{len(branches)} {key} k {k})")
            save(args, state, False, started_at)
            if lamac.stop_requested():
                save(args, state, False, started_at, force=True)
                print("   stopped on request, checkpoint saved", flush=True)
                sys.exit(lamac.STOPPED)
    state["finished"] = True
    write_status(args, state, total, run_started, done_here, "steps (done)")
    save(args, state, True, started_at, force=True)
    print_summary(state)


@lru_cache(maxsize=2)
def references(form: str) -> dict[tuple[str, str, str], tuple[fp.Reference, float]]:
    """(q, pf, rs) -> the reference of the form's page groups and its threshold."""
    out = {}
    for q in ("strip", "keep"):
        for pf in kostra.SENT_PF:
            for rs in kostra.SENT_RS:
                groups = page_groups(kostra.manuscript(form, q, pf, rs))
                out[q, pf, rs] = (fp.reference_of(groups), self_threshold(groups))
    return out


def page_groups(pages: list[kostra.Page]) -> list[fp.Text]:
    return [[paragraph for page in pages[rest::GROUPS] for paragraph in page.paragraphs] for rest in range(GROUPS)]


def self_threshold(texts: list[fp.Text]) -> float:
    """The largest distance of one text from the reference of the others."""
    values = [fp.measure(t) for t in texts]
    worst = 0.0
    for i, v in enumerate(values):
        others = reference_from(values[:i] + values[i + 1 :])
        worst = max(worst, distance(v, others))
    return worst


def reference_from(values: list[dict[str, float]]) -> fp.Reference:
    mean, spread = {}, {}
    for n in fp.NAMES:
        seen = [float(v[n]) for v in values]
        nan = any(math.isnan(x) for x in seen)
        mean[n] = math.nan if nan else statistics.fmean(seen)
        spread[n] = math.nan if nan else statistics.stdev(seen)
    return fp.Reference(mean, spread, tuple(values))


def distance(values: dict[str, float], reference: fp.Reference) -> float:
    """fingerprints.distance over NAMES only."""
    z = []
    for name in NAMES:
        value, spread = values[name], reference.spread[name]
        if math.isnan(value) or math.isnan(spread):
            z.append(NAN_Z)
        elif not spread:
            z.append(0.0 if value == reference.mean[name] else NAN_Z)
        else:
            z.append((value - reference.mean[name]) / spread)
    return math.sqrt(statistics.fmean(x * x for x in z))


@lru_cache(maxsize=2)
def layouts(form: str) -> tuple:
    """The line word counts of the GROUPS page groups of the form (the cipher is written into group 0's)."""
    pages = kostra.manuscript(form, "strip", "asis", "asis")
    return tuple(kostra.shape(pages[rest::GROUPS]) for rest in range(GROUPS))


def cipher(sk: kostra.Skeleton, device: kostra.Device, layout: list, rng: random.Random, key: dict | None = None) -> tuple[list[kostra.Page], dict]:
    """The written text without the seam (seam none), a random key unless given, random page settings."""
    words = sum(sum(sum(p) for p in page) for page in layout)
    lo, hi = kostra.GROUPS[sk.group]
    letters = kostra.plain_letters(kostra.plain_language(), words * hi + 10, rng)
    key = key or kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, replace(sk, seam="none"), key, letters, layout, settings, rng)
    return pages, key


def seamed(pages: list[kostra.Page], sk: kostra.Skeleton, rng: random.Random) -> fp.Text:
    """The paragraphs of the text with the seam rule of sk applied to every line."""
    tables = kostra.seam_tables(sk.pf, sk.rs)
    return [[kostra.apply_seam(line, sk, tables, rng) for line in paragraph] for page in pages for paragraph in page.paragraphs]


def measure_step(sk: kostra.Skeleton, refs: dict, null_wheel: int = 0) -> dict:
    """Every fold, seam and q at one step: distance, the shuffled wheel's distance, close or far (null_wheel: the
    grid itself on the wheel shuffled with that seed, without the side null)."""
    out = {}
    rng = random.Random(hash_seed(sk.name))
    for pf in kostra.SENT_PF:
        for rs in kostra.SENT_RS:
            folded = replace(sk, pf=pf, rs=rs)
            device = kostra.shuffled_device(folded, null_wheel) if null_wheel else kostra.Device(folded)
            null_device = kostra.shuffled_device(folded, rng.randrange(1 << 30))
            layout = layouts(sk.form)[0]
            seeds = [rng.randrange(1 << 30) for _ in range(KEYS)]
            texts = [cipher(folded, device, layout, random.Random(seed)) for seed in seeds]
            null_pages = None if null_wheel else cipher(folded, null_device, layout, random.Random(seeds[0]), key=usable_key(null_device, texts[0][1], folded))[0]
            for seam, mode, prob in kostra.seam_variants():
                variant = replace(folded, seam=seam, seam_mode=mode, seam_prob=prob)
                values = [fp.measure(seamed(pages, variant, random.Random(seed))) for (pages, _), seed in zip(texts, seeds)]
                null_values = fp.measure(seamed(null_pages, variant, random.Random(seeds[0]))) if null_pages else None
                for q in ("strip", "keep"):
                    ref, threshold = refs[q, pf, rs]
                    d = min(distance(v, ref) for v in values)
                    row = {"d": round(d, 3), "close": d <= threshold}
                    if null_values is not None:
                        row["null"] = round(distance(null_values, ref), 3)
                    out[f"{pf}_{rs}_{variant.seam_name}_{q}"] = row
    return out


def usable_key(device: kostra.Device, key: dict, sk: kostra.Skeleton) -> dict | None:
    """The real key on the null device when its items still write there (empty no: at every setting), else None."""
    allowed = set(device.writing if sk.empty else device.always)
    return key if all(item in allowed for item in key.values()) else None


def controls(branch: kostra.Skeleton, device: kostra.Device) -> dict:
    """The control of the branch for every seam variant (see the module)."""
    rng = random.Random(hash_seed(branch.name + "control"))
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0)
    all_layouts = layouts(branch.form)
    seeds = [rng.randrange(1 << 30) for _ in all_layouts]
    first_key = None
    windows = []
    for layout, seed in zip(all_layouts, seeds):
        pages, first_key = cipher(plant, device, layout, random.Random(seed), key=first_key)
        windows.append((pages, seed))
    fresh = [trial(plant, device, all_layouts[0], rng) for _ in range(SOUND_WINDOWS)]
    others = [k for k in steps if k != k0]
    rng.shuffle(others)
    picked = sorted(set(others[:POWER_STEPS]) | ({0} if k0 else set()))
    wrong = [(k, trial(replace(branch, step=k), device, all_layouts[0], rng)) for k in picked]

    out = {"k0": k0, "seams": {}}
    for seam, mode, prob in kostra.seam_variants():
        variant = replace(plant, seam=seam, seam_mode=mode, seam_prob=prob)
        texts = [seamed(pages, variant, random.Random(seed)) for pages, seed in windows]
        ref = fp.reference_of(texts)
        threshold = self_threshold(texts)
        sound = [closest(t, variant, ref) for t in fresh]
        far = [closest(t, replace(variant, step=k), ref) for k, t in wrong]
        out["seams"][variant.seam_name] = {
            "threshold": round(threshold, 3),
            "sound": [round(x, 3) for x in sound],
            "passed": all(x <= threshold for x in sound),
            "power": round(sum(x > threshold for x in far) / max(1, len(far)), 3),
            "wrong": {str(k): round(x, 3) for (k, _), x in zip(wrong, far)},
        }
    return out


def trial(sk: kostra.Skeleton, device: kostra.Device, layout: list, rng: random.Random) -> list[tuple[list[kostra.Page], int]]:
    """KEYS texts of one configuration, each with its own random key and page settings, as a candidate is scored."""
    out = []
    for _ in range(KEYS):
        seed = rng.randrange(1 << 30)
        out.append((cipher(sk, device, layout, random.Random(seed))[0], seed))
    return out


def closest(texts: list[tuple[list[kostra.Page], int]], sk: kostra.Skeleton, ref: fp.Reference) -> float:
    return min(distance(fp.measure(seamed(pages, sk, random.Random(seed))), ref) for pages, seed in texts)


def hash_seed(text: str) -> int:
    return sum((i + 1) * ord(c) for i, c in enumerate(text)) % (1 << 30)


def print_controls(branch: kostra.Skeleton, controls_of: dict) -> None:
    print(f"\n-- branch {branch.turn}, empty {'yes' if branch.empty else 'no'}: control at k0 = {controls_of['k0']}", flush=True)
    for name, c in controls_of["seams"].items():
        print(
            f"   control {name:<16} threshold {c['threshold']:5.2f}  fresh windows {c['sound']}  {'passed' if c['passed'] else 'FAILED'}  power {c['power']:.0%} of {len(c['wrong'])} other steps beyond",
            flush=True,
        )


def print_step(branch: kostra.Skeleton, k: int, row: dict, controls_of: dict) -> None:
    if "impossible" in row:
        print(f"   k {k:>2}: impossible ({row['impossible']})", flush=True)
        return
    close = [name for name, v in row.items() if v["close"]]
    best = min(row.items(), key=lambda kv: kv[1]["d"])
    print(f"   k {k:>2}: close {len(close)}/{len(row)}; closest {best[0]} {best[1]['d']:.2f} (shuffled wheel {best[1].get('null', math.nan):.2f})", flush=True)


def print_summary(state: dict) -> None:
    print("\n== summary: configurations close to the manuscript, ruled out (far, control passed), far but weak (control failed)", flush=True)
    for key, record in state["branches"].items():
        if "impossible" in record:
            print(f"   {key}: impossible ({record['impossible']})", flush=True)
            continue
        close = ruled = weak = 0
        for row in record["steps"].values():
            for name, v in row.items() if "impossible" not in row else ():
                seam = name.split("_")[2]
                if v["close"]:
                    close += 1
                elif "null_wheel" in record["controls"] or record["controls"]["seams"][seam]["passed"]:
                    ruled += 1
                else:
                    weak += 1
        if "null_wheel" in record["controls"]:
            print(f"   {key}: close {close}, far {ruled} (null wheel {record['controls']['null_wheel']})", flush=True)
            continue
        print(f"   {key}: close {close}, ruled out {ruled}, weak {weak}", flush=True)


def load(args: argparse.Namespace, started_at: str) -> dict:
    empty = {"branches": {}, "finished": False}
    if not args.checkpoint:
        return empty
    lamac.pull_checkpoint(args.checkpoint)
    lamac.yield_to_holder(args.checkpoint, started_at)
    return json.loads(args.checkpoint.read_text()) if args.checkpoint.exists() else empty


def save(args: argparse.Namespace, state: dict, finished: bool, started_at: str, force: bool = False) -> None:
    """As sito_stateful.save: into the store at most once a minute, onto the disk at the end, on a stop, or without a store."""
    if not args.checkpoint:
        return
    force = force or finished or lamac.remote_store() is None
    if not lamac.push_due(args.checkpoint.stem, force):
        return
    lamac.yield_to_holder(args.checkpoint, started_at)
    data = json.dumps(state | {"finished": finished}, ensure_ascii=False).encode()
    tmp = args.checkpoint.with_suffix(".tmp")
    args.checkpoint.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_bytes(data)
    tmp.replace(args.checkpoint)
    lamac.push_checkpoint_bytes(args.checkpoint.stem, data, force=True)


def write_status(args: argparse.Namespace, state: dict, total: int, run_started: float, done_here: int, what: str) -> None:
    done = sum(len(r.get("steps", {})) for r in state["branches"].values())
    status(args, FAMILY, done, total, what, run_started, done_here)


def status(args: argparse.Namespace, family: str, done: int, total: int, what: str, run_started: float, done_here: int) -> None:
    """The status line of every kostra floor, in the form lamac_view.PROGRESS reads (what: one word or more, no double space)."""
    if not args.checkpoint:
        return
    now = time.time()
    speed = done_here / max(1e-9, now - run_started)
    left = f"{(total - done) / speed / 60:.0f} min" if done_here else "?"
    head = f"{args.checkpoint.stem} @{lamac.machine_name()}  {family} {done}/{total} {what}  {100 * done / max(1, total):.0f}%  {speed:,.3f} conf/s  left {left}  running {(now - run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    lamac.put_status(args.checkpoint.stem, head + "\n", args.status_dir, force=done >= total)


def n_steps(sk: kostra.Skeleton, max_steps: int, null_wheel: int = 0) -> int:
    """The steps a branch runs; 0 when no key can be made (fewer usable items than letters of the plain language)."""
    device = kostra.shuffled_device(sk, null_wheel) if null_wheel else kostra.Device(sk)
    if impossible_why(device):
        return 0
    n = len(kostra.steps(device))
    return min(n, max_steps) if max_steps else n


def impossible_why(device: kostra.Device) -> str | None:
    """Why no key fits the device (every letter of the whole plain text needs its own usable item), or None."""
    letters = kostra.plain_alphabet()
    items = device.writing if device.sk.empty else device.always
    if len(items) < len(letters):
        return f"{device.sk.device_name} empty {'yes' if device.sk.empty else 'no'}: {len(items)} usable items for {len(letters)} letters"
    return None


def job_lines(new_only: bool = False) -> list[str]:
    """One row per device (x reach x read) x group x form, in the order of the hypotheses; new_only: without reach at, read angle (queued first)."""
    rows = []
    for group in kostra.GROUPS_ORDER:
        for form in ("B", "A"):
            for variant in kostra.device_variants():
                if not new_only or variant[5:] != ("at", "angle"):
                    rows.append(device_row(FAMILY, variant, f"--group {group} --form {form}", f"_g{group}_{form}{kostra.READING_TAG}"))
    return rows


def device_row(family: str, variant: tuple, extra: str, suffix: str) -> str:
    """A queue row of one device: its job name (the device name, so later floors find the checkpoint) and options."""
    ring, cut, fam, out, emit, reach, read = variant
    name = kostra.Skeleton(ring, cut, fam, out, emit, reach=reach, read=read).device_name
    options = f"--ring {ring} --cut {cut} --family {fam} --out {out} --emit {emit}" + ("" if reach == "at" else f" --reach {reach}") + ("" if read == "angle" else f" --read {read}")
    return f"{family}: --job {family}_{name}{suffix} {options} {extra}".rstrip()


NULL_JOBS = DATA / "kostra_p1null_jobs.txt"


def null_rows() -> list[str]:
    """The null run of every 10th floor 1 row of reach nearest / next and read over4 (shuffled with seed 1; a sample:
    how many configurations come out close by chance), reach nearest first, group-major as the rows of floor 1."""
    rows = [row.replace(f"--job {FAMILY}_", f"--job {FAMILY}null_") + " --null-wheel 1" for row in job_lines(new_only=True)]
    return sorted(rows, key=lambda r: (kostra.GROUPS_ORDER.index(r.split(" --group ")[1].split()[0]), " --reach nearest" not in r))[::10]


def write_jobs() -> None:
    rows = job_lines()
    check = f"{FAMILY}: --job {FAMILY}_check{kostra.READING_TAG} --ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B --check"
    JOBS.write_text("# kostra_fingerprints.py (floor 1): the controls of one shard first, then device x reach x read x group x form (turns, empty, steps, folds, seams, q inside)\n" + "\n".join([check, *rows]) + "\n")
    print(f"{1 + len(rows)} job rows into {JOBS}")
    new = job_lines(new_only=True)
    REACH_JOBS.write_text("# kostra_fingerprints.py (floor 1): only the rows of reach nearest / next and read over4 (the rows of reach at, read angle went to the queue first)\n" + "\n".join(new) + "\n")
    print(f"{len(new)} job rows into {REACH_JOBS}")
    nulls = null_rows()
    NULL_JOBS.write_text("# kostra_fingerprints.py --null-wheel (floor 1 null run): the grid of every reach nearest / next, read over4 shard on a shuffled wheel, same keys and attempts; every 10th shard (a sample), reach nearest first\n" + "\n".join(nulls) + "\n")
    print(f"{len(nulls)} job rows into {NULL_JOBS}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
