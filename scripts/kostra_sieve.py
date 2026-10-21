"""
Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor
3 reads). Under which configurations (device x step x seam, turn vword, group 2-4, form B or A) does the manuscript
unwind into fewer bits on the true wheel of f57v than on every shuffled wheel?

Measure   bits per word of the text unwound by kostra.Unwinder (every word split into the pieces the device writes at
          the setting its place in the line gives it, the seam undone), the pages at the settings align_pages
          chooses: the description of the text in bits over its words. A cut letter costs -log2 of its candidate
          items under the item distribution of the text (kostra.item_em), an uncut word the group's mean letters at
          log2(items) each, a page with a setting of its own log2(settings). Every wheel reads the same words, so
          what the text itself carries (the seam, the pages, the make of the words) is the same on the true and on
          the null wheels; nothing is shuffled. Printed besides: coverage, pages on a setting of their own.
Alignment kostra.align_pages, the same for the manuscript, the plants and every wheel: (1) every page at one common
          setting, the setting with the shortest description; (2) from there rounds in which page after page takes
          the setting that describes it in the fewest bits under the current item distribution, paying
          log2(settings) for leaving the common one, the distribution refitted briefly (kostra.QUICK_ITERS) after every
          move (all pages moving at once fell into a mixture of three offsets on a test text); after the round it
          is refitted in full and the round kept only when the whole description got shorter. So the result is never longer than the best common setting (it starts there and
          only shortens), and a page leaves it only for a gain in bits, coverage included (an uncut word costs its
          letters at log2(items)), not for coverage alone. Until v3 kostra.align_by_coverage chose by coverage from
          setting 0, ties by hard EM; on the manuscript it fell into mixtures of 3 settings, on a held-out half
          ~1.1 bits worse than one common setting (data/kostra_page_setting_check_run.txt).
Null      NULLS shuffled wheels (kostra.shuffled_device, seeds 1..NULLS): every ring's texts shuffled among its arcs,
          the same text and procedure.
Verdict   below = the true wheel's bits per word below every null wheel's (p < 1 / (1 + NULLS) for one
          configuration; 19 null wheels: 0.05); margin = the true wheel's bits minus the median null wheel's.
          stands out = below and the best step of its device and seam (the smallest margin over the steps of the
          grid). The step is chosen because the first word of every line stands at the page's setting whatever the
          step, so the true wheel read at a wrong step still keeps part of a true text and can beat the null wheels
          (the plant of the smoke run: wrong step 0 below the null wheel). A configuration that stands out goes on
          to floor 3; one that does not is ruled out where the control of its seam passed, else it stays (weak) -
          kostra_alphabet's rule. A part of a job holds whole seams, so the best step is chosen over all of them.
Control   per seam of the job: a plain text (kostra.plain_language) through the true device into the shape of the
          first CONTROL_PAGES pages of the form, at a random step k0 > 0 of the grid (the k0 of v3's control) and
          random page settings, with nulls after a piece at share PLANT_NULLS (kostra_unwind.NullChunks: chunks of
          manuscript words the device cannot cut) and the scribe's errors at PLANT_ERRORS each: a wrong piece
          (another item's) for a letter, a word left out (written, the wheel turned, then dropped), a slipped turn
          (one place more or less). Measured on every wheel at every step of the grid as the manuscript is: passed
          = the true wheel at k0 stands out (below every null wheel and the best step); power = the share of the
          wrong steps that do not stand out; also printed: the true step's rank by margin and how many wrong steps
          are below the null wheels. The check job (--check) adds the same plant written at k 0 (a program without
          state).
Audit     --audit plants|manuscript|floor3 (local or try, see audit()): the controls with the plant at k0 > 0,
          at k 0 and the k0 > 0 plant with its words shuffled across all pages; the manuscript at k 0 with the
          per-page settings chosen on one half of the words and tried on the other; floor 3's histogram alignment.
Reading   the manuscript as kostra reads it (fingerprints.readings, alphabet units): ch = e e, a glyph written into a
          bench = e + X + e in every order, sh = a bench with s, r or d (9 readings), the a family one unit, t and k
          apart, q kept, pf and rs as is on wheel and manuscript.
Queue     `kostra_p2v4: --job kostra_p2v4_<device>_g2-4_<form>_s8[_<i>of<n>] <device> --group 2-4 --form X
          [--part i/n] --steps .. --seams .. --nulls N`; the check rows first (`--check`, in parts as well). Part i/n (part_of) = one
          seam x one block of the wheels, n = seams x blocks (a job under an hour). --write-jobs PARTS writes
          data/kostra_p2v4_jobs.txt (devices with state in PARTS parts; a device without state measures 0 by
          construction and is left out). A job without --checkpoint (a try) names its status after the
          script file.
Output    a part's checkpoint holds the raw measures (branches.vword_e0.measures: cell 'k|pf_rs_seam_q' -> wheel ->
          bits, coverage; control_measures: control key -> plant draws and step -> wheel -> measure); merged joins
          the parts of a shard into the verdicts (configs: below, margin, p, stands_out; controls: passed, power).
          Floor 3 reads them by standing_cells (kostra_alphabet --floor2 kostra_p2v4); --standing lists what stands
          out in the local checkpoints into data/kostra_p2v4_standing.txt.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_sieve.py --write-jobs 15
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_sieve.py --standing
"""

from __future__ import annotations

import sys
import re
import json
import math
import time
import random
import argparse
import statistics
from pathlib import Path
from dataclasses import field
from collections import Counter
from dataclasses import replace
from functools import lru_cache
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import kostra  # noqa: E402
import kostra_unwind as uw  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
import fingerprints as fp  # noqa: E402

FAMILY = "kostra_p2v4"
PREFIX = f"{FAMILY}_"
NULLS = 19
CONTROL_PAGES = 20
PLANT_NULLS = 0.25
PLANT_ERRORS = 0.05
SHUFFLE_SEED = 1013
HALF_SEED = 7
DATA = Path(__file__).resolve().parent.parent / "data"
JOBS = DATA / "kostra_p2v4_jobs.txt"
STANDING = DATA / "kostra_p2v4_standing.txt"
STATUS_DIR = Path("lamac_status")
TEXTS = ("manuscript", "shuffled")
AUDITS = ("plants", "manuscript", "floor3")
BRANCH = "vword_e0"


def main() -> None:
    args = parse_args()
    if args.write_jobs is not None:
        write_jobs(args.write_jobs)
        return
    if args.standing:
        write_standing()
        return

    lamac.install_stop()
    if args.audit:
        audit(args)
        return
    run(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kostra.add_arguments(p)
    p.add_argument("--job", default=f"{PREFIX}local")
    p.add_argument("--check", action="store_true", help="the controls only, with the plant at k0 > 0 and at k 0 (the check row)")
    p.add_argument("--part", default=None, help="i/n: the i-th of n contiguous parts of the configurations ordered by seam and step")
    p.add_argument("--steps", type=int, nargs="+", default=list(uw.STEPS_SMALL), help="the steps of the grid (those the device has)")
    p.add_argument("--seams", nargs="+", default=list(uw.SEAMS_PLAIN), help="the seam variants by seam_name")
    p.add_argument("--nulls", type=int, default=NULLS, help="shuffled wheels per configuration (p < 1 / (1 + nulls))")
    p.add_argument("--pages", type=int, default=uw.MANUSCRIPT_PAGES, help="about this many pages of the form, by stride (0 = all)")
    p.add_argument("--plant-nulls", type=float, default=PLANT_NULLS, help="the control plant's null share")
    p.add_argument("--plant-errors", type=float, default=PLANT_ERRORS, help="the control plant's share of each scribe's error")
    p.add_argument("--text", choices=TEXTS, default="manuscript", help="shuffled: the manuscript's words shuffled across all pages (the noise floor; job name segment tsh)")
    p.add_argument("--audit", choices=AUDITS, default=None, help="the audit of the measure (see the module), no checkpoint")
    p.add_argument("--write-jobs", type=int, default=None, metavar="PARTS", help=f"the queue rows into {JOBS.name}")
    p.add_argument("--standing", action="store_true", help=f"what stands out in the local checkpoints into {STANDING.name}")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=STATUS_DIR)
    args = p.parse_args()
    if args.write_jobs is None and not args.standing:
        error = job_error(args)
        if error:
            raise ValueError(error)
    return args


def job_error(args: argparse.Namespace) -> str | None:
    """
    Why the options do not fit the job name, or None: a job kostra_p2v4_..., the segment tsh exactly with --text
    shuffled, a plant other than the default only under the segments nul<F*100> and err<E*100> (no checkpoint of
    one run is ever taken for another's), at least one null wheel.
    """
    if not args.job.startswith(PREFIX):
        return f"--job {args.job}: measure v4 runs only under a job named {PREFIX}..."
    segments = set(args.job.split("_"))
    if ("tsh" in segments) != (args.text == "shuffled"):
        return "--text shuffled needs the job name segment tsh, and tsh needs --text shuffled"
    for option, value, default, tag in (("--plant-nulls", args.plant_nulls, PLANT_NULLS, "nul"), ("--plant-errors", args.plant_errors, PLANT_ERRORS, "err")):
        if not 0 <= value < 1:
            return f"{option} is a share from 0 to under 1"
        named = {x for x in segments if x.startswith(tag) and x[len(tag) :].isdigit()}
        if value != default and named != {f"{tag}{round(value * 100)}"}:
            return f"{option} {value:g} needs the job name segment {tag}{round(value * 100)}"
    if args.nulls < 1:
        return "--nulls needs at least one null wheel"
    return None


def run(args: argparse.Namespace) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    if state.setdefault("measure", "v4") != "v4" or state.setdefault("nulls", args.nulls) != args.nulls:
        raise ValueError(f"the checkpoint holds measure {state['measure']} with {state['nulls']} null wheels, not v4 with {args.nulls}")

    branch = replace(kostra.from_args(args), turn="vword", empty=False)
    record = state["branches"].setdefault(BRANCH, {})
    device = kostra.Device(branch)
    why = p1.impossible_why(device)
    if why:
        record["impossible"] = why
        print(f"== {branch.device_name}: impossible ({why})", flush=True)
        p1.save(args, state, True, started_at, force=True)
        return

    grid = [k for k in kostra.steps(device) if k in args.steps]
    variants = seam_branches(branch, args.seams)
    wheels = list(range(args.nulls + 1))
    if args.part:
        names, wheels = part_of(args.part, [sk.seam_name for sk in variants], wheels)
        variants = [sk for sk in variants if sk.seam_name in names]
    cells = [(replace(sk, step=k), cell_name(replace(sk, step=k))) for sk in variants for k in grid]
    plants = [(sk, None) for sk in variants] + ([(sk, 0) for sk in variants if grid != [0]] if args.check else [])
    pages = [] if args.check else text_pages(branch, args.pages, args.text)
    measures = record.setdefault("measures", {})
    control_measures = record.setdefault("control_measures", {})

    progress = Progress(status_name(args), args.status_dir)
    progress.expect(sum(CONTROL_PAGES * len(grid) for sk, step in plants for w in wheels if str(w) not in control_measures.get(control_key(sk, step), {}).get("wheels", [])))
    progress.expect(sum(len(pages) for w in wheels for _, cell in cells if str(w) not in measures.get(cell, {})))
    print(
        f"== floor 2, measure v4: device {branch.device_name}, vword e0, group {branch.group}, form {branch.form}, q {branch.q}; {len(cells)} configurations,"
        f" steps {grid}, seams {[sk.seam_name for sk in variants]}, wheels {wheels[0]}..{wheels[-1]} of 0..{args.nulls}, {len(pages)} pages ({args.text});"
        f" control plant nulls {args.plant_nulls:g}, errors {args.plant_errors:g} each",
        flush=True,
    )

    for sk, step in plants:
        for w in wheels:
            cm = control_measures.get(control_key(sk, step))
            if cm is None or str(w) not in cm["wheels"]:
                add_control_measures(control_measures, sk, grid, [w], args.plant_nulls, args.plant_errors, progress, step)
                p1.save(args, state, False, started_at)
                stop_if_asked(args, state, started_at)

    for w in wheels:
        todo = [(sk, cell) for sk, cell in cells if str(w) not in measures.get(cell, {})]
        if not todo:
            continue
        unwinder = kostra.Unwinder(wheel_device(branch, w), branch)
        for sk, cell in todo:
            measures.setdefault(cell, {})[str(w)] = measure(unwinder.at(sk), pages)
            progress.advance(len(pages), f"wheel {w}/{args.nulls} {cell}")
            p1.save(args, state, False, started_at)
            stop_if_asked(args, state, started_at)
        del unwinder

    if len(wheels) == args.nulls + 1:
        joined = merged([state | {"finished": True}])
        for key, c in sorted(joined["controls"].items()):
            print(f"   control {key:<20} {shown_control(c)}", flush=True)
        for cell, r in joined["configs"].items():
            controlled = joined["controls"][cell.split("|")[1].split("_")[2]]["passed"]
            print(f"   k {cell.split('|')[0]:>2} {cell.split('|')[1]:<30} {shown(r)}: {'STANDS OUT' if r['stands_out'] else 'ruled out' if controlled else 'weak'}", flush=True)
        print_summary(joined)
    else:
        print(f"   measured wheels {wheels[0]}..{wheels[-1]}: the verdict needs every part of the shard (merged)", flush=True)
    p1.save(args, state, True, started_at, force=True)
    progress.finish()


def merged(datas: list[dict]) -> dict:
    """
    The parts of one shard joined (their checkpoint data, each finished and of measure v4): {"controls": control
    key -> control verdict, "configs": cell -> verdict (sieve: below every null wheel and the best step of its
    seam)}, or {"impossible": why}. Every cell and every control must hold every wheel 0..nulls, else ValueError.
    """
    measures: dict[str, dict] = {}
    controls: dict[str, dict] = {}
    nulls = {data["nulls"] for data in datas}
    if len(nulls) != 1:
        raise ValueError(f"the parts hold different numbers of null wheels: {sorted(nulls)}")
    nulls = nulls.pop()
    for data in datas:
        if data.get("measure") != "v4" or not data.get("finished"):
            raise ValueError("a part is not a finished checkpoint of measure v4")
        record = data["branches"].get(BRANCH, {})
        if "impossible" in record:
            return {"impossible": record["impossible"], "controls": {}, "configs": {}}
        for cell, by_wheel in record.get("measures", {}).items():
            measures.setdefault(cell, {}).update(by_wheel)
        for key, cm in record.get("control_measures", {}).items():
            into = controls.setdefault(key, {k: v for k, v in cm.items() if k not in ("steps", "wheels")} | {"steps": {}, "wheels": []})
            into["wheels"] = sorted(set(into["wheels"]) | set(cm["wheels"]), key=int)
            for k, by_wheel in cm["steps"].items():
                into["steps"].setdefault(k, {}).update(by_wheel)
    every = [str(w) for w in range(nulls + 1)]
    missing = [cell for cell, by_wheel in measures.items() if sorted(by_wheel, key=int) != every] + [key for key, cm in controls.items() if cm["wheels"] != every]
    if missing:
        raise ValueError(f"not every wheel 0..{nulls} measured in {missing[:4]}")

    configs: dict[str, dict] = {}
    by_seam: dict[str, list[str]] = {}
    for cell in measures:
        by_seam.setdefault(cell.split("|")[1].split("_")[2], []).append(cell)
    for cells in by_seam.values():
        ordered = sorted(cells, key=lambda c: int(c.split("|")[0]))
        configs.update(sieve({cell: (measures[cell]["0"], [measures[cell][w] for w in every[1:]]) for cell in ordered}))
    return {"controls": {key: control_verdict(cm) for key, cm in controls.items()}, "configs": configs}


def standing_cells(datas: list[dict]) -> dict[str, set[str]]:
    """Branch key -> the cells floor 3 reads after the joined parts: standing out, or under a failed control of the seam (weak)."""
    joined = merged(datas)
    cells = {cell for cell, r in joined["configs"].items() if r["stands_out"] or not joined["controls"][cell.split("|")[1].split("_")[2]]["passed"]}
    return {BRANCH: cells} if cells else {}


def stop_if_asked(args: argparse.Namespace, state: dict, started_at: str) -> None:
    if not lamac.stop_requested():
        return
    p1.save(args, state, False, started_at, force=True)
    print("   stopped on request, checkpoint saved", flush=True)
    sys.exit(lamac.STOPPED)


def finish(args: argparse.Namespace, state: dict, started_at: str, progress: Progress) -> None:
    p1.save(args, state | {"wheels": {}}, True, started_at, force=True)
    progress.finish()


def seam_branches(branch: kostra.Skeleton, names: list[str]) -> list[kostra.Skeleton]:
    """The branch under every seam variant named (kostra.seam_variants order); an unknown name fails."""
    out = {}
    for seam, mode, prob in kostra.seam_variants():
        sk = replace(branch, seam=seam, seam_mode=mode, seam_prob=prob)
        out[sk.seam_name] = sk
    unknown = [n for n in names if n not in out]
    if unknown:
        raise ValueError(f"unknown seam variants {unknown}")
    return [sk for name, sk in out.items() if name in names]


def cell_name(sk: kostra.Skeleton) -> str:
    """The cell of a configuration as floors 2 and 3 name it: 'k|pf_rs_seam_q'."""
    return f"{sk.step}|{sk.pf}_{sk.rs}_{sk.seam_name}_{sk.q}"


def control_key(sk: kostra.Skeleton, plant_step: int | None) -> str:
    """The control of a seam (floor 3 reads it by the seam's name); the plant at k 0 under <seam>_k0."""
    return sk.seam_name if plant_step is None else f"{sk.seam_name}_k{plant_step}"


def part_of(part: str, seams: list[str], wheels: list[int]) -> tuple[list[str], list[int]]:
    """
    The seam and the block of wheels of part 'i/n' (1-based): n = seams x blocks, the parts run seam after seam,
    the wheels of a seam cut into n / seams contiguous blocks (a wheel's parse cache serves every step of its seam;
    the verdict joins the parts, merged).
    """
    i, n = (int(x) for x in part.split("/"))
    if not 1 <= i <= n or n % len(seams):
        raise ValueError(f"--part {part}: i must be 1..n and n a multiple of the {len(seams)} seams")
    blocks = n // len(seams)
    if blocks > len(wheels):
        raise ValueError(f"--part {part}: {blocks} blocks of {len(wheels)} wheels")
    b = (i - 1) % blocks
    return [seams[(i - 1) // blocks]], wheels[b * len(wheels) // blocks : (b + 1) * len(wheels) // blocks]


def text_pages(branch: kostra.Skeleton, n_pages: int, text: str) -> list[kostra.Page]:
    """The manuscript pages of the form (kostra_unwind.pages_of), or with text shuffled their words shuffled across all pages."""
    pages = uw.pages_of(branch, n_pages)
    return pages if text == "manuscript" else uw.shuffled_pages(pages, random.Random(SHUFFLE_SEED))


def wheel_device(branch: kostra.Skeleton, wheel: int) -> kostra.Device:
    """Wheel 0 is the true wheel of f57v, wheel w > 0 the null wheel of seed w; one Device per wheel whatever the step and seam."""
    return device_of(replace(branch, step=0, seam="none", seam_mode="overwrite", seam_prob=1.0), wheel)


@lru_cache(maxsize=2 * (NULLS + 1))
def device_of(sk: kostra.Skeleton, wheel: int) -> kostra.Device:
    return kostra.Device(sk) if wheel == 0 else kostra.shuffled_device(sk, wheel)


def measure(unwinder: kostra.Unwinder, pages: list[kostra.Page]) -> dict:
    """Bits per word (see the module) of the pages under the unwinder's skeleton, aligned by align_pages."""
    device = unwinder.device
    per_setting = [[unwinder.unwind([page], [s]) for s in range(device.n_settings)] for page in pages]
    a = kostra.align_pages(per_setting, device.n_items, kostra.uncut_word_bits(unwinder.sk.group, device.n_items))
    words = sum(row[0].words for row in per_setting)
    cut = sum(per_setting[q][s].parsed for q, s in enumerate(a.settings))
    return {"bits": round(a.bits / words, 5), "common_bits": round(a.common_bits / words, 5), "coverage": round(cut / words, 4), "own": a.own}


def sieve(group: dict) -> dict:
    """
    The verdicts of the steps of one device and seam (see the module, Verdict): key -> (the true wheel's
    measure, the null wheels' measures) in, key -> verdict out, stands_out on at most one key.
    """
    out = {key: verdict(real, nulls) for key, (real, nulls) in group.items()}
    best = min(out, key=lambda key: out[key]["margin"])
    ranks = sorted(out, key=lambda key: out[key]["margin"])
    for key, v in out.items():
        v["rank"] = ranks.index(key) + 1
        v["stands_out"] = v["below"] and key == best
    return out


def verdict(real: dict, nulls: list[dict]) -> dict:
    """Below: fewer bits per word on the true wheel than on every null wheel; p = (1 + nulls at or under it) / (1 + nulls); margin against the median null."""
    null_bits = [m["bits"] for m in nulls]
    return {
        "bits": real["bits"],
        "common_bits": real["common_bits"],
        "coverage": real["coverage"],
        "own": real["own"],
        "null_bits": null_bits,
        "null_coverage": [m["coverage"] for m in nulls],
        "p": round((1 + sum(b <= real["bits"] for b in null_bits)) / (1 + len(null_bits)), 4),
        "margin": round(real["bits"] - statistics.median(null_bits), 5),
        "below": all(real["bits"] < b for b in null_bits),
    }


def control(branch: kostra.Skeleton, grid: list[int], nulls: int, share: float, errors: float, progress: Progress | None = None, plant_step: int | None = None, shuffled: bool = False) -> dict:
    """
    The plant of the branch (see the module, Control) on every wheel at every step of the grid: the verdict at
    the plant's step k0 (passed: it stands out) and at the wrong steps (power: the share that does not).

    Args:
        plant_step: Write the plant at this step instead of the drawn k0 (0: a program without state).
        shuffled: Measure the plant with its words shuffled across all its pages (the plant broken: nothing may stand out).
    """
    into: dict[str, dict] = {}
    add_control_measures(into, branch, grid, list(range(nulls + 1)), share, errors, progress, plant_step, shuffled)
    return control_verdict(into.popitem()[1])


def add_control_measures(
    into: dict, branch: kostra.Skeleton, grid: list[int], wheels: list[int], share: float, errors: float, progress: Progress | None = None, plant_step: int | None = None, shuffled: bool = False
) -> None:
    """The plant measured on the given wheels at every step of the grid, into into[control_key] (steps -> wheel -> measure; the plant's draws once)."""
    plant, pages, settings, drawn = plant_pages(branch, grid, share, errors, plant_step)
    if shuffled:
        pages = uw.shuffled_pages(pages, random.Random(SHUFFLE_SEED))
    key = control_key(branch, plant_step)
    if key not in into:
        at_true = None if shuffled else kostra.Unwinder(kostra.Device(plant), plant).unwind(pages, settings).coverage
        into[key] = {"k0": plant.step, "plant_nulls": share, "plant_errors": errors, "drawn": dict(drawn), "shuffled": shuffled, "coverage_true_settings": at_true, "steps": {}, "wheels": []}
    cm = into[key]
    for w in wheels:
        unwinder = kostra.Unwinder(wheel_device(branch, w), plant)
        for k in grid:
            cm["steps"].setdefault(str(k), {})[str(w)] = measure(unwinder.at(replace(plant, step=k)), pages)
            if progress is not None:
                progress.advance(CONTROL_PAGES, f"control {branch.seam_name} wheel {w} k {k}")
        cm["wheels"] = sorted(set(cm["wheels"]) | {str(w)}, key=int)


def control_verdict(cm: dict) -> dict:
    """The control's verdict from its measures on every wheel: passed = the plant's step stands out; power = share of the wrong steps that do not."""
    nulls = len(cm["wheels"]) - 1
    by_step = sieve({int(k): (row["0"], [row[str(w)] for w in range(1, nulls + 1)]) for k, row in sorted(cm["steps"].items(), key=lambda x: int(x[0]))})
    true = by_step[cm["k0"]]
    wrong = {k: v for k, v in by_step.items() if k != cm["k0"]}
    return {k: v for k, v in cm.items() if k not in ("steps", "wheels")} | {
        "passed": true["stands_out"],
        "power": round(sum(not v["stands_out"] for v in wrong.values()) / max(1, len(wrong)), 3),
        "wrong_below": sum(v["below"] for v in wrong.values()),
        "coverage_true_settings": None if cm["coverage_true_settings"] is None else round(cm["coverage_true_settings"], 4),
        "true": true,
        "wrong": {str(k): v for k, v in wrong.items()},
    }


def plant_pages(branch: kostra.Skeleton, grid: list[int], share: float, errors: float, plant_step: int | None = None) -> tuple[kostra.Skeleton, list[kostra.Page], list[int], Counter]:
    """
    The control plant (see the module): its skeleton at k0, its pages, page settings and what was drawn (nulls,
    each error). The draws of kostra_unwind.plant_v3 (same seeds: the same k0, key, letters, settings); the errors
    have their own generator.
    """
    rng = random.Random(p1.hash_seed(branch.name + "unwind v3"))
    device = kostra.Device(branch)
    k0 = rng.choice([k for k in grid if k] or grid)
    plant = replace(branch, step=k0 if plant_step is None else plant_step, pf="asis", rs="asis")
    source = kostra.manuscript(branch.form, branch.q, "asis", "asis")[:CONTROL_PAGES]
    words = sum(len(line) for page in source for line in page.lines)
    letters = kostra.plain_letters(kostra.plain_language(), words * kostra.GROUPS[branch.group][1] + 10, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in source]
    nulls = uw.NullChunks(device, source, share, p1.hash_seed(branch.name + "nulls"))
    scribe = Scribe(errors, random.Random(p1.hash_seed(branch.name + "scribe")), device.always)
    pages = encipher(device, plant, key, letters, source, settings, rng, nulls, scribe)
    return plant, pages, settings, scribe.drawn | Counter({"nulls": nulls.count})


def encipher(
    device: kostra.Device, sk: kostra.Skeleton, key: dict[str, int], letters: str, pages: list[kostra.Page], page_settings: list[int], rng: random.Random, nulls: uw.NullChunks, scribe: Scribe
) -> list[kostra.Page]:
    """
    kostra_unwind.encipher_shaped with the scribe's errors: the plain letters through the device into the word
    slots of the manuscript pages, lo..hi letters while the written word is shorter than the manuscript's, nulls
    after a piece, the seam rule per line. A left-out word turns the wheel; a line left without words is dropped.
    """
    lo, hi = kostra.GROUPS[sk.group]
    if sk.turn != "vword" or sk.empty:
        raise ValueError("the plant is written for turn vword, empty no")

    n, at, out = device.n_settings, 0, []
    tables = kostra.seam_tables(sk.pf, sk.rs)
    for p, page in enumerate(pages):
        paragraphs = []
        for paragraph in page.paragraphs:
            lines = []
            for line in paragraph:
                setting = kostra.line_start(sk, page_settings[p], 0, n)
                words = []
                for target in line:
                    length = len(fp.alternatives(target)[0])
                    glyphs: list[str] = []
                    c = 0
                    while c < hi and (c < lo or len(glyphs) < length):
                        if at >= len(letters):
                            raise ValueError("the plain letters ran out")
                        piece = device.tables[setting][scribe.item(key[letters[at]])]
                        at += 1
                        c += 1
                        glyphs.extend(piece)
                        glyphs.extend(nulls.after_piece(piece, setting))
                    if scribe.writes_word():
                        words.append(tuple(glyphs))
                    setting = (setting + scribe.turn(sk.step)) % n
                if words:
                    lines.append(kostra.apply_seam(words, sk, tables, rng))
            if lines:
                paragraphs.append(lines)
        out.append(kostra.Page(f"plant{p}", paragraphs))
    return out


def shown(r: dict) -> str:
    nb = r["null_bits"]
    rank = f", step rank {r['rank']}" if "rank" in r else ""
    return (
        f"bits/word {r['bits']:.3f} (common {r['common_bits']:.3f}, {r['own']} pages own; null wheels {min(nb):.3f}..{max(nb):.3f}) p {r['p']:.2f}, margin {r['margin']:+.3f}{rank},"
        f" coverage {r['coverage']:.3f} (nulls {min(r['null_coverage']):.2f}..{max(r['null_coverage']):.2f})"
    )


def shown_control(c: dict) -> str:
    wrong = " ".join(f"{k}:{v['margin']:+.3f}{'<' if v['below'] else ''}" for k, v in c["wrong"].items())
    drawn = ", ".join(f"{k} {v}" for k, v in sorted(c["drawn"].items()))
    return (
        f"k0 {c['k0']}{' (words shuffled)' if c['shuffled'] else ''}: {shown(c['true'])} {'passed' if c['passed'] else 'FAILED'}; power {c['power']:.0%}"
        f" (wrong steps margin, < below every null wheel: {wrong}; {c['wrong_below']} below); drawn: {drawn}; coverage at the true settings {c['coverage_true_settings']}"
    )


def print_summary(record: dict) -> None:
    """Per seam what stands out, and the best configuration against the best of every null wheel over the same ones (max statistic)."""
    print("\n== summary", flush=True)
    by_seam: dict[str, list[dict]] = {}
    for cell, r in record["configs"].items():
        by_seam.setdefault(cell.split("|")[1].split("_")[2], []).append(r)
    for seam, rows in sorted(by_seam.items()):
        c = record["controls"].get(seam, {})
        best = min(r["bits"] for r in rows)
        nulls = [min(r["null_bits"][j] for r in rows) for j in range(len(rows[0]["null_bits"]))]
        p = (1 + sum(b <= best for b in nulls)) / (1 + len(nulls))
        print(
            f"   {seam:<14} control {'passed' if c.get('passed') else 'FAILED'} (power {c.get('power', 0):.0%}); below the null wheels {sum(r['below'] for r in rows)}/{len(rows)}, stands out {sum(r['stands_out'] for r in rows)};"
            f" best {best:.3f} bits/word, best of each null wheel {min(nulls):.3f}..{max(nulls):.3f}: p {p:.2f}",
            flush=True,
        )


def audit(args: argparse.Namespace) -> None:
    """
    plants: per seam of --seams the control as in a job (plant at k0 > 0), the same plant at k 0, and the k0 > 0
    plant with its words shuffled across all its pages. manuscript: at k 0, every seam of --seams, the true wheel
    and the null wheels as a job measures them, and the per-page settings chosen on one half of every page's words
    (every other word of a line) tried on the other half against the common setting of that half's alignment and
    against kostra.align_by_coverage (v3).
    """
    branch = replace(kostra.from_args(args), turn="vword", empty=False)
    device = kostra.Device(branch)
    grid = [k for k in kostra.steps(device) if k in args.steps]
    variants = seam_branches(branch, args.seams)
    progress = Progress(status_name(args), args.status_dir)
    print(f"== audit {args.audit}, floor 2 measure v4: device {branch.device_name}, vword e0, group {branch.group}, form {branch.form}, steps {grid}, {args.nulls} null wheels", flush=True)
    if args.audit == "plants":
        progress.expect(3 * len(variants) * (args.nulls + 1) * len(grid) * CONTROL_PAGES)
        for sk in variants:
            for label, step, shuffled in (("plant k0>0", None, False), ("plant k 0", 0, False), ("plant shuffled", None, True)):
                c = control(sk, grid, args.nulls, args.plant_nulls, args.plant_errors, progress, plant_step=step, shuffled=shuffled)
                print(f"   {sk.seam_name:<14} {label:<15} {shown_control(c)}", flush=True)
        progress.finish()
        return

    if args.audit == "floor3":
        audit_floor3(branch, grid, variants, args.nulls, args.pages, progress)
        return

    pages = text_pages(branch, args.pages, args.text)
    halves = uw_halves(pages)
    progress.expect(len(variants) * (args.nulls + 1) * len(pages) * 2)
    for sk in variants:
        sk0 = replace(sk, step=0)
        rows = []
        for w in range(args.nulls + 1):
            unwinder = kostra.Unwinder(wheel_device(branch, w), sk0)
            rows.append(measure(unwinder, pages))
            held = held_out(unwinder, halves)
            progress.advance(2 * len(pages), f"manuscript {sk.seam_name} wheel {w}/{args.nulls}")
            print(
                f"   {sk.seam_name:<14} wheel {w:>2} bits/word {rows[-1]['bits']:.3f} (common {rows[-1]['common_bits']:.3f}, {rows[-1]['own']} pages own, coverage {rows[-1]['coverage']:.3f});"
                f" held-out B: at A's v4 settings {held['v4']:.3f}, at A's common {held['common']:.3f}, at A's v3 settings {held['v3']:.3f} ({held['v3_settings']} settings)",
                flush=True,
            )
        r = sieve({0: (rows[0], rows[1:])})[0]
        print(f"   {sk.seam_name:<14} k 0 true wheel: {shown(r)}: {'STANDS OUT' if r['stands_out'] else 'does not stand out'}", flush=True)
    progress.finish()


def audit_floor3(branch: kostra.Skeleton, grid: list[int], variants: list[kostra.Skeleton], nulls: int, n_pages: int, progress: Progress) -> None:
    """
    Floor 3 (kostra_alphabet) sets the pages by kostra.Unwinder.unwind_aligned with align histogram (rounds from
    setting 0, every page at the setting whose item histogram is likeliest under the pooled other pages). Per seam
    of --seams and step of --steps, on the true wheel and the null wheels: (1) the manuscript in halves (every
    other word of a line): the settings chosen on A by histogram, by align_pages and A's best common setting, B's
    bits per word at each (held_out's rule), and how many settings histogram uses; (2) the plant of the control
    (no nulls, no errors, at that step): the share of pages histogram and align_pages put at the true setting up
    to one offset common to all pages (floor 3 tries every offset), on the true wheel only.
    """
    pages = text_pages(branch, n_pages, "manuscript")
    halves = uw_halves(pages)
    progress.expect(len(variants) * len(grid) * ((nulls + 1) * len(pages) + CONTROL_PAGES))
    print("   columns: B bits/word at A's histogram / A's common / A's v4 settings; settings used by histogram on A; plant pages at the true setting up to one offset: histogram, v4", flush=True)
    for sk in variants:
        for k in grid:
            at = replace(sk, step=k)
            plant, plant_pages_, truth, _ = plant_pages(at, grid, 0.0, 0.0, plant_step=k)
            for w in range(nulls + 1):
                device = wheel_device(branch, w)
                unwinder = kostra.Unwinder(device, at)
                held = held_out(unwinder, halves, "histogram")
                recovered = {"histogram": math.nan, "v4": math.nan}
                for align in ("histogram", "v4") if w == 0 else ():
                    chosen = settings_by(kostra.Unwinder(device, plant), plant_pages_, align)
                    offsets = Counter((c - t) % device.n_settings for c, t in zip(chosen, truth))
                    recovered[align] = offsets.most_common(1)[0][1] / len(truth)
                progress.advance(len(pages) + (CONTROL_PAGES if w == 0 else 0), f"floor3 {sk.seam_name} k {k} wheel {w}/{nulls}")
                print(
                    f"   {sk.seam_name:<14} k {k:>2} wheel {w:>2}  B {held['v3']:.3f} / {held['common']:.3f} / {held['v4']:.3f}  ({held['v3_settings']} settings)"
                    f"  plant {recovered['histogram']:.2f} {recovered['v4']:.2f}",
                    flush=True,
                )
    progress.finish()


def settings_by(unwinder: kostra.Unwinder, pages: list[kostra.Page], align: str) -> list[int]:
    """The page settings chosen by kostra's histogram alignment or by align_pages (v4)."""
    if align == "histogram":
        unwinder.unwind_aligned(pages)
        return list(unwinder.aligned[0])
    device = unwinder.device
    per = [[unwinder.unwind([page], [s]) for s in range(device.n_settings)] for page in pages]
    return kostra.align_pages(per, device.n_items, kostra.uncut_word_bits(unwinder.sk.group, device.n_items)).settings


def uw_halves(pages: list[kostra.Page]) -> tuple[list[kostra.Page], list[kostra.Page]]:
    """Every page's words alternately into A and B inside every line (kostra_page_setting_check.halves)."""
    out: tuple[list[kostra.Page], list[kostra.Page]] = ([], [])
    for page in pages:
        for half, start in zip(out, (0, 1)):
            paragraphs = [[line[start::2] for line in paragraph if line[start::2]] for paragraph in page.paragraphs]
            half.append(kostra.Page(page.name, [p for p in paragraphs if p], page.hand))
    return out


def held_out(unwinder: kostra.Unwinder, halves: tuple[list[kostra.Page], list[kostra.Page]], old: str = "coverage") -> dict:
    """
    Bits per word of half B at the settings chosen on half A (by align_pages, its common setting, and by
    kostra.align_by_coverage, or with old histogram by kostra's histogram alignment): the item distribution fitted on B, the cut letters and the uncut words only (what
    choosing the settings cost is paid on A). The halves break the seam context, so this is read at seamnone.
    """
    a, b = halves
    device = unwinder.device
    uncut = kostra.uncut_word_bits(unwinder.sk.group, device.n_items)
    per_a = [[unwinder.unwind([page], [s]) for s in range(device.n_settings)] for page in a]
    per_b = [[unwinder.unwind([page], [s]) for s in range(device.n_settings)] for page in b]
    chosen = kostra.align_pages(per_a, device.n_items, uncut)
    if old == "coverage":
        v3 = kostra.align_by_coverage(per_a, device.n_items)
    else:
        histograms = kostra.Unwinder(device, unwinder.sk, unwinder.cache, "histogram")
        histograms.unwind_aligned(a)
        v3 = list(histograms.aligned[0])
    words = sum(row[0].words for row in per_b)

    def bits_at(settings: list[int]) -> float:
        pool: Counter = Counter()
        for q, s in enumerate(settings):
            pool.update(kostra.letter_sets(per_b[q][s].lines))
        p = kostra.item_em(pool, device.n_items, kostra.EM_ITERS)
        cut_bits = -kostra.set_loglik(pool, p)
        uncut_bits = sum((per_b[q][s].words - per_b[q][s].parsed) * uncut for q, s in enumerate(settings))
        return (cut_bits + uncut_bits) / words

    return {"v4": bits_at(chosen.settings), "common": bits_at([chosen.common] * len(per_b)), "v3": bits_at(v3), "v3_settings": len(set(v3))}


def write_jobs(parts: int) -> None:
    """
    The queue rows: the check row, then devices with state of reach nearest and next (kostra.device_variants),
    forms B then A, each in `parts` parts (part_of: a seam x a block of wheels), into JOBS. Left out: a device
    without state (one table at every setting: a null wheel only renames its items, so the true and the null
    wheels describe the text in exactly the same bits; measured 21 Oct 2026, k2c34copy3wholernearest) and a
    device no key fits under vword e0.
    """
    if parts < 1 or parts % len(uw.SEAMS_PLAIN):
        raise ValueError(f"--write-jobs needs a multiple of the {len(uw.SEAMS_PLAIN)} seams")
    grid = f"--steps {' '.join(map(str, uw.STEPS_SMALL))} --seams {' '.join(uw.SEAMS_PLAIN)} --nulls {NULLS}"
    check = f"{FAMILY}: --job {PREFIX}check{kostra.READING_TAG} --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --check {grid}"
    tag = f"check{kostra.READING_TAG}"
    checks = [check] if parts == 1 else [f"{check.replace(tag, f'{tag}_{i}of{parts}', 1)} --part {i}/{parts}" for i in range(1, parts + 1)]
    rows, counts = [], Counter()
    kinds: dict[tuple, str] = {}
    for form in ("B", "A"):
        for variant in kostra.device_variants():
            if variant[5] == "at":
                continue
            if variant not in kinds:
                ring, cut, fam, out, emit, reach, read = variant
                device = kostra.Device(kostra.Skeleton(ring, cut, fam, out, emit, turn="vword", empty=False, group="2-4", reach=reach, read=read))
                kinds[variant] = "impossible" if p1.impossible_why(device) else "stateful" if device.stateful else "stateless"
            kind = kinds[variant]
            counts[kind] += 1
            if kind != "stateful":
                continue
            row = p1.device_row(FAMILY, variant, f"--group 2-4 --form {form}", f"_g2-4_{form}{kostra.READING_TAG}")
            job = row.split("--job ")[1].split()[0]
            if parts == 1:
                rows.append(f"{row} {grid}")
            else:
                rows.extend(f"{row.replace(job, f'{job}_{i}of{parts}', 1)} {grid} --part {i}/{parts}" for i in range(1, parts + 1))
    JOBS.write_text(
        f"# kostra_sieve.py (floor 2, measure v4: bits per word on the true wheel against {NULLS} null wheels, the same text; pages aligned by align_pages), small grid _s8, group 2-4, forms B then A,"
        f" devices with state in {parts} parts (a seam x a block of wheels; the verdict joins the parts); control plant nulls {PLANT_NULLS:g}, scribe's errors {PLANT_ERRORS:g} each; the check rows first\n"
        + "\n".join([*checks, *rows])
        + "\n"
    )
    print(
        f"{len(checks) + len(rows)} rows into {JOBS} (check {len(checks)}); device x form: stateful {counts['stateful']}; left out: stateless {counts['stateless']}, impossible {counts['impossible']}"
    )


def write_standing() -> None:
    """
    The configurations that stand out in the local checkpoints (data/checkpoints/kostra_p2v4_*.json), the parts of
    every shard joined (merged); a shard with a part missing or unfinished is listed as waiting.
    """
    shards: dict[str, list[Path]] = {}
    for path in sorted((DATA / "checkpoints").glob(f"{PREFIX}*.json")):
        shards.setdefault(re.sub(r"_\d+of\d+$", "", path.stem), []).append(path)
    lines, done, waiting = [], 0, []
    for shard, paths in sorted(shards.items()):
        n = re.search(r"_\d+of(\d+)$", paths[0].stem)
        datas = [json.loads(path.read_text()) for path in paths]
        if (n and len(paths) != int(n.group(1))) or not all(d.get("finished") for d in datas):
            waiting.append(shard)
            continue
        joined = merged(datas)
        done += 1
        controls = " ".join(f"{key}:{'passed' if c['passed'] else 'FAILED'}/{c['power']:.0%}" for key, c in sorted(joined["controls"].items()))
        lines.append(f"{shard} controls {controls}")
        for cell, r in sorted(joined["configs"].items()):
            if r["stands_out"]:
                c = joined["controls"][cell.split("|")[1].split("_")[2]]
                lines.append(
                    f"{shard} STANDS OUT {cell} bits {r['bits']:.4f} nulls {min(r['null_bits']):.4f} margin {r['margin']:+.4f} p {r['p']:.3f} coverage {r['coverage']:.3f} control {'passed' if c['passed'] else 'FAILED'}"
                )
        del datas
    STANDING.write_text(f"# kostra_sieve.py --standing: configurations standing out in {done} joined shards; waiting {len(waiting)}: {' '.join(waiting[:20])}\n" + "\n".join(lines) + "\n")
    print(f"{sum('STANDS OUT' in line for line in lines)} configurations stand out in {done} joined shards ({len(waiting)} waiting), into {STANDING}")


def status_name(args: argparse.Namespace) -> str:
    """The job's status name: its checkpoint's, or in a try the script file's (the runner names it after the try)."""
    return args.checkpoint.stem if args.checkpoint else Path(sys.argv[0]).stem


@dataclass
class Scribe:
    """The scribe's errors of the plant, each at the share: a wrong piece, a word left out, a slipped turn."""

    share: float
    rng: random.Random
    items: list[int]
    drawn: Counter = field(default_factory=Counter)

    def item(self, item: int) -> int:
        if not self.share or self.rng.random() >= self.share:
            return item
        self.drawn["wrong piece"] += 1
        return self.rng.choice([i for i in self.items if i != item])

    def writes_word(self) -> bool:
        if not self.share or self.rng.random() >= self.share:
            return True
        self.drawn["word left out"] += 1
        return False

    def turn(self, step: int) -> int:
        if not self.share or self.rng.random() >= self.share:
            return step
        self.drawn["slipped turn"] += 1
        return step + self.rng.choice((-1, 1))


@dataclass
class Progress:
    """The status head in the form lamac_view.PROGRESS reads (as solver_kolo.Progress): work in pages unwound."""

    name: str
    status_dir: Path
    total: float = 0.0
    done: float = 0.0
    started: float = field(default_factory=time.time)

    def expect(self, work: float) -> None:
        self.total += work

    def advance(self, work: float, what: str) -> None:
        self.done += work
        self.put(what)

    def finish(self) -> None:
        self.done = self.total
        self.put("done", force=True)

    def put(self, what: str, force: bool = False) -> None:
        now = time.time()
        elapsed = now - self.started
        speed = self.done / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / speed / 60:.0f} min" if self.done else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        head = f"{self.name} @{lamac.machine_name()}  {FAMILY} {self.done:.0f}/{self.total:.0f} {what}  {pct:.0f}%  {speed:,.3f} conf/s  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        lamac.put_status(self.name, head + "\n", self.status_dir, force=force)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
