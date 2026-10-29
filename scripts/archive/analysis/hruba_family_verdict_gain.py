"""
The s3b families of the brute force ranked by the gain alone, without the null of the words shuffled across the
lines (nsh), and the verdict of scripts/hruba_family_verdict.py on the programs that only this ranking brings into
the top (21 Oct 2026: in s3c the same rank min(gain, gain - gain_shuffled) only lowered the score and took 15 to
45 % of a true plant's gain, so the morning's verdict, which read the top 20 by that rank, could have missed a
program).

Question  rerank: per family x language, which programs enter the top 20 by gain that were not in the top 20 by
          the old rank min(gain, gain_diff) (gain_diff = gain - gain_shuffled), and does every plant of
          hruba_s3 (lamac_hruba --plant) stay rank 1 by gain? verdict: does any of those new programs read (page:
          test A) or read better at the true places of the row (prevword: test B)?
Programs  the finished s3b checkpoints of page, prevword_k0, k1, km1, k0_rev, k1_rev, one file at a time; annealed
          programs whose turn matters, tables left out (as hruba_family_verdict.top_programs). New = in the top
          --top by gain and not in the top --top by the old rank.
Measure   A and B as in hruba_family_verdict (scripts/lamac_verdict.py, same arguments, same code): A d =
          lexicon(text) - lexicon(shuffled words), READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of
          the family x language's programs, here the morning's 20 by the old rank and the new ones together;
          B PASS when the true places beat all 20 permutations.
Control   rerank: the s3b plants (k3 msh, A msh ins80) rank 1 by gain. verdict: the morning's plant checkpoints
          (verdict_*_plant*) for page, prevword_k0, prevword_k1; new plant jobs (verdictg_B_*_plant*) for the
          families the morning did not read.
Prediction (written before the run) rerank: every plant rank 1 by gain too (plant gain 0.24 to 0.8 against rivals
          at most ~0.07); 10 to 15 of the top 20 by gain new in every cell, as the s3b null's one draw (sd 0.07 to
          0.088) is as wide as the spread of the top gains; the new ones carry a gain_shuffled of about half their
          gain or more (gain the shuffling of the words does not take away). verdict: the new programs mostly
          noise: page A at most one READABLE per family x language, as in the morning; prevword B PASS about as
          often as the morning's manuscript programs (22 of 180, 12 %) with min gains of 0.0005 to 0.015, far
          below the plants' 0.004 to 0.07.

Run from data/:
python3 ../scripts/hruba_family_verdict_gain.py rerank > hruba_s3b_gain_rerank_run.txt   (writes hruba_s3b_gain_new.json)
python3 ../scripts/hruba_family_verdict_gain.py jobs > hruba_family_verdict_gain_jobs.txt
python3 ../scripts/hruba_family_verdict_gain.py report > hruba_family_verdict_gain_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import heapq
import argparse
import statistics
from array import array
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hruba_family_verdict as verdict  # noqa: E402

CHECKPOINTS = Path("checkpoints")
NEW_FILE = Path("hruba_s3b_gain_new.json")
PREFIX = "verdictg"
TOP = 20
MORNING = ("page", "prevword_k0", "prevword_k1")
MANUSCRIPT = re.compile(r"^hruba_\d+of\d+_([a-z]+)_shbench_open_s3b_cap1(?:_(prevword_km?\d+(?:_rev)?))?_nsh_s18\.json$")
PLANT = re.compile(r"^hruba_plant_\d+of\d+_([a-z]+)_shbench_open_s3b_cap1(?:_(prevword_km?\d+(?:_rev)?))?_nsh_s18_msh(_ins80)?\.json$")
VERDICT = re.compile(r"^(verdictg?)_([AB])_(page|prevword_km?\d+(?:_rev)?)_([a-z]+)_(\w+)\.json$")
PREDICTION = __doc__.split("Prediction")[1].split("Run from")[0].strip()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    rerank_p = sub.add_parser("rerank", help="top by gain against top by the old rank, plants (stdout; writes the new programs)")
    rerank_p.add_argument("--top", type=int, default=TOP)
    jobs_p = sub.add_parser("jobs", help="the verdict job lines of the new programs (stdout)")
    jobs_p.add_argument("--families", nargs="+", default=None, help="default: every family of the new file with all its shards finished")
    sub.add_parser("report", help="the verdict of the new programs from the collected checkpoints (stdout)")
    args = p.parse_args()
    if args.command == "rerank":
        rerank(args.top)
        return
    if args.command == "jobs":
        write_jobs(args.families)
        return
    report()


@dataclass
class Cell:
    """A family x language: every program's gain and old rank, the tops by both."""

    gains: array
    ranks: array
    by_gain: list
    by_rank: list
    finished: int = 0
    unfinished: int = 0


def rerank(top: int) -> None:
    cells: dict[tuple[str, str], Cell] = {}
    plants = []
    for path in sorted(CHECKPOINTS.iterdir()):
        m = MANUSCRIPT.match(path.name)
        if m:
            add_shard(cells, m[2] or "page", m[1], path, top)
            continue
        m = PLANT.match(path.name)
        if m:
            plants.append(plant_ranks(m[2] or "page", m[1], verdict.PLANT_A if m[3] else verdict.PLANT_K3, path))

    print("s3b families ranked by gain alone against the old rank min(gain, gain - gain_shuffled) (scripts/hruba_family_verdict_gain.py rerank)")
    print(f"Prediction (before the run): {' '.join(PREDICTION.split())}\n")
    print("== Plants (hruba_s3 plant checkpoints): family language planted | rank by gain, by old rank (of programs with a gain) | plant gain, gain_shuffled | best rival by gain, by old rank")
    for family, lang, planted, n, rank_gain, rank_old, gain, shuffled, rival_gain, rival_old in sorted(plants):
        print(f"  {family:16} {lang:11} {'A ins80' if planted == verdict.PLANT_A else 'k3':7} | {rank_gain} {rank_old} of {n} | {gain:+.3f} {shuffled:+.3f} | {rival_gain:+.3f} {rival_old:+.3f}")
    ones = sum(1 for p in plants if p[4] == 1)
    print(f"  rank 1 by gain: {ones} of {len(plants)}; by old rank: {sum(1 for p in plants if p[5] == 1)} of {len(plants)}\n")

    new: dict[str, dict[str, list[str]]] = {}
    print(f"== Top {top} by gain against top {top} by old rank: family language | shards finished (unfinished) | programs | new | gain at 1 and {top} | new: gain (pos by gain), old rank score (pos by old rank), gain_shuffled, written, program")
    for (family, lang), cell in sorted(cells.items()):
        by_gain = sorted(cell.by_gain, reverse=True)
        old = {item[1] for item in cell.by_rank}
        fresh = [item for item in by_gain if item[1] not in old]
        new.setdefault(family, {})[lang] = [item[1] for item in fresh]
        print(f"  {family:16} {lang:11} | {cell.finished} ({cell.unfinished}) | {len(cell.gains)} | {len(fresh):2} | {by_gain[0][0]:+.3f} {by_gain[-1][0]:+.3f}")
        for gain, name, rec in fresh:
            rank = min(gain, rec.get("gain_diff", gain))
            pos_gain = position(cell.gains, gain)
            pos_rank = position(cell.ranks, rank)
            print(f"      {gain:+.3f} (#{pos_gain:2}) {rank:+.3f} (#{pos_rank:4}) {rec.get('gain_shuffled', float('nan')):+.3f} {rec.get('written')} | {name}")

    print(f"\n== New programs in the top {top} by gain, per family (languages in order {sorted({k[1] for k in cells})})")
    for family in sorted(new):
        counts = [len(new[family][lang]) for lang in sorted(new[family])]
        shards = [cells[(family, lang)].finished for lang in sorted(new[family])]
        print(f"  {family:16} new {sum(counts):3} of {top * len(counts)} | per language {counts} | finished shards {shards}")
    NEW_FILE.write_text(json.dumps({"top": top, "finished": {f"{k[0]} {k[1]}": c.finished for k, c in cells.items()}, "new": new}, indent=1) + "\n")
    print(f"\nnew programs written to {NEW_FILE}")


def add_shard(cells: dict[tuple[str, str], Cell], family: str, lang: str, path: Path, top: int) -> None:
    cell = cells.setdefault((family, lang), Cell(array("d"), array("d"), [], []))
    saved = json.loads(path.read_text())
    if not saved.get("finished"):
        cell.unfinished += 1
        return

    cell.finished += 1
    for r in saved["records"]:
        if "gain" not in r or "skipped" in r or not r.get("turn_matters"):
            continue
        rank = min(r["gain"], r.get("gain_diff", r["gain"]))
        cell.gains.append(r["gain"])
        cell.ranks.append(rank)
        small = {k: r.get(k) for k in ("gain_shuffled", "gain_diff", "written", "cover")}
        push(cell.by_gain, (r["gain"], r["program"], small), top)
        push(cell.by_rank, (rank, r["program"], small), top)


def push(heap: list, item: tuple, n: int) -> None:
    (heapq.heappush if len(heap) < n else heapq.heappushpop)(heap, item)


def position(values: array, x: float) -> int:
    return 1 + sum(1 for v in values if v > x)


def plant_ranks(family: str, lang: str, planted: str, path: Path) -> tuple:
    """The planted program's rank by gain and by the old rank among the plant run's programs with a gain."""
    records = [r for r in json.loads(path.read_text())["records"] if "gain" in r and "skipped" not in r]
    gain = {r["program"]: r["gain"] for r in records}
    old = {r["program"]: min(r["gain"], r.get("gain_diff", r["gain"])) for r in records}
    mine = next(r for r in records if r["program"] == planted)
    rivals = [r["program"] for r in records if r["program"] != planted]
    return (
        family,
        lang,
        planted,
        len(records),
        position(array("d", gain.values()), gain[planted]),
        position(array("d", old.values()), old[planted]),
        mine["gain"],
        mine.get("gain_shuffled", float("nan")),
        max(gain[p] for p in rivals),
        max(old[p] for p in rivals),
    )


def write_jobs(families: list[str] | None) -> None:
    """Plants first (only where the morning has none), then page A one program a job, prevword B five a job."""
    saved = json.loads(NEW_FILE.read_text())
    new = saved["new"]
    if families is None:
        families = [f for f in new if all(saved["finished"][f"{f} {lang}"] == 100 for lang in new[f])]
    for family in families:
        if family in MORNING:
            continue
        for lang in sorted(new[family]):
            for plant_name, plant in verdict.plants_of(family):
                test, letter = ("read", "A") if family == "page" else ("perm", "B")
                print(verdict.job_line(test, letter, family, lang, f"plant{plant_name}", [plant], plant, PREFIX))
    for family in families:
        for lang in sorted(new[family]):
            chosen = new[family][lang]
            if family == "page":
                for i, name in enumerate(chosen):
                    print(verdict.job_line("read", "A", family, lang, f"{i:02d}", [name], None, PREFIX))
                continue
            for part in range(0, len(chosen), verdict.PERM_PER_JOB):
                print(verdict.job_line("perm", "B", family, lang, f"p{part // verdict.PERM_PER_JOB}", chosen[part : part + verdict.PERM_PER_JOB], None, PREFIX))


def report() -> None:
    """A for page and B for prevword over the new programs, the morning's programs and plants beside them."""
    new_programs = {(family, lang): set(names) for family, langs in json.loads(NEW_FILE.read_text())["new"].items() for lang, names in langs.items()}
    reads: dict[tuple[str, str], dict[str, tuple[bool, dict]]] = {}
    perms: dict[tuple[str, str], dict[str, list[tuple[bool, dict]]]] = {}
    unfinished = 0
    for path in sorted(CHECKPOINTS.iterdir()):
        m = VERDICT.match(path.name)
        if not m:
            continue
        prefix, letter, family, lang, part = m[1], m[2], m[3], m[4], m[5]
        if prefix == "verdict" and family not in MORNING:
            continue
        saved = json.loads(path.read_text())
        if not saved.get("finished"):
            unfinished += 1
            continue
        is_new = prefix == PREFIX
        for r in saved["records"]:
            if letter == "A":
                reads.setdefault((family, lang), {})[part if part.startswith("plant") else r["program"]] = (is_new, r)
                continue
            group = part if part.startswith("plant") else "programs"
            if group == "programs" and is_new != (r["program"] in new_programs.get((family, lang), set())):
                raise ValueError(f"{path.name}: {r['program']} new {is_new} against {NEW_FILE}")
            perms.setdefault((family, lang), {}).setdefault(group, []).append((is_new, r))

    print(f"Verdict of the programs new in the top {TOP} by gain (scripts/hruba_family_verdict_gain.py; jobs {PREFIX}_*, scripts/lamac_verdict.py). Unfinished checkpoints skipped: {unfinished}.")
    print(f"Prediction (before the run): {' '.join(PREDICTION.split())}\n")
    report_reads(reads)
    report_perms(perms)


def report_reads(reads: dict[tuple[str, str], dict[str, tuple[bool, dict]]]) -> None:
    print("== A (read, page): language | new, morning programs | d of the new: median, max | threshold (new and morning together) | READABLE new | plant d (pass)")
    total_new = total_readable = 0
    samples = []
    for (family, lang), rows in sorted(reads.items()):
        programs = {k: v for k, v in rows.items() if not k.startswith("plant")}
        fresh = {k: r for k, (is_new, r) in programs.items() if is_new}
        if not fresh:
            continue
        ds = [r["lexicon_diff"] for _, r in programs.values()]
        med = statistics.median(ds)
        threshold = max(verdict.D_FLOOR, med + 3 * 1.4826 * statistics.median(abs(d - med) for d in ds))
        readable = [k for k, r in fresh.items() if r["lexicon_diff"] > threshold]
        new_ds = [r["lexicon_diff"] for r in fresh.values()]
        plants = verdict.plant_cells({k: r for k, (_, r) in rows.items() if k.startswith("plant")}, threshold)
        print(f"  {family} {lang:11} | {len(fresh):2} {len(programs) - len(fresh):2} | {statistics.median(new_ds):+.3f} {max(new_ds):+.3f} | {threshold:.3f} | {len(readable)} | {plants}")
        for k in readable:
            r = fresh[k]
            print(f"      READABLE {k}: d {r['lexicon_diff']:+.3f}, lexicon {r['text']['lexicon']:.3f} against {r['shuffled']['lexicon']:.3f}, bits/letter {r['text']['bits_per_letter']:.3f} against {r['shuffled']['bits_per_letter']:.3f}, written {r['text']['written']}")
        total_new += len(fresh)
        total_readable += len(readable)
        samples.extend((r["lexicon_diff"], f"{lang} {k}", r) for k, r in fresh.items())
    print(f"  READABLE new: {total_readable} of {total_new}\n")
    if samples:
        verdict.report_samples({"page (new)": samples})
        print()


def report_perms(perms: dict[tuple[str, str], dict[str, list[tuple[bool, dict]]]]) -> None:
    print("== B (perm, prevword): family language | new programs | PASS | true better than k of 20, per program | plants: min gain, better than (PASS)")
    total = passed_total = 0
    for (family, lang), groups in sorted(perms.items()):
        programs = [r for is_new, r in groups.get("programs", []) if is_new]
        if not programs:
            continue
        passed = [r for r in programs if r["above"] == r["perms"]]
        plants = ", ".join(
            f"{k.removeprefix('plant')} {r['min_gain']:+.4f} {r['above']}/{r['perms']}{' PASS' if r['above'] == r['perms'] else ' FAIL'}" for k in sorted(g for g in groups if g.startswith("plant")) for _, r in groups[k]
        )
        print(f"  {family:18} {lang:11} | {len(programs):2} | {len(passed)} | {' '.join(str(r['above']) for r in programs)} | {plants or 'none'}")
        for r in passed:
            print(f"      PASS {r['program']}: min gain {r['min_gain']:+.4f}, true bits {r['true']['bits']:.4f}, turn cover {r['true']['turn_cover']:.3f}, letters {r['true']['letters']:.3f}")
        total += len(programs)
        passed_total += len(passed)
    print(f"  PASS new: {passed_total} of {total} (morning, manuscript top 10 by the old rank: 22 of 180)")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
