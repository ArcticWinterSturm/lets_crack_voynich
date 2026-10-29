"""
The check of kostra_p4c (kostra_inscription_subst.py) before it goes to the pool: does the search, in the units of
the canon and with at most one error of the scribe, find planted inscriptions of the real inscription's length,
and do the null tables (relabelled pairs) stay low?

Plants    on a sample of devices (SAMPLE_DEVICES of those whose units, with the table's partners, hold every unit
          of the target, plus OFF_DEVICES that do not), both modes (words, merged), every turn, PLANT_SEAMS seam
          variants: a pattern enciphered by a random configuration with a random key, 0.8-1.25 x the 21 units of
          the target, units replaced by the table with p 1/2, the seam rule; once clean, once with one error of a
          random kind (wrong piece, left-out piece, slipped turn). Per plant: found with errors 0 and 1; at the
          planted configuration the number of (pattern x start) composing with the true table and with the
          NULL_TABLES null tables, errors 1 (and 0): the plant stands out when the true table composes more than
          every null table (the verdict of the run).
Manuscript every MANUSCRIPT_EVERY-th configuration of the sample devices (words and merged), the real targets,
          errors 0 and 1: configurations where the true table composes, where a null table composes, open
          searches, seconds per configuration (true table + null tables, as a job spends them).
Cost      the configurations of the job file (every device x turn x mode) times the mean seconds per
          configuration at errors 1, in core hours; the longest job.
Prediction printed before the numbers.

Run from data/ (2 processes):
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_inscription_canon_check.py > kostra_p4s_canon_check_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
from pathlib import Path
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
import kostra_inscription_subst as ks  # noqa: E402
import kostra_inscription_variants as kv  # noqa: E402

JOB = "kostra_p4c_canon_check"
SAMPLE_DEVICES = 6
OFF_DEVICES = 2
PLANT_SEAMS = (("none", "overwrite", 1.0), ("fwd", "overwrite", 1.0), ("rev", "prepend", 0.8), ("fwd", "prepend", 0.6))
MANUSCRIPT_EVERY = 400
PROCESSES = 2
SEED = 22


def variant_skeleton(v: tuple) -> kostra.Skeleton:
    return kostra.Skeleton(*v[:5], reach=v[5], read=v[6])


def capable(device: kostra.Device, partners: dict) -> bool:
    have = {u for t in device.readings for r in t if r for p in r for u in p}
    have |= {q for u in have for q in partners.get(u, ())}
    need = {u for t in ki.TARGETS.values() for w in ki.target_words(t, {}) for u in w}
    return need <= have


def survey() -> tuple[list[tuple], list[tuple], dict[tuple, int]]:
    """Capable devices, the others, and per device the configurations of one mode (all turns)."""
    partners = ks.partners_of(ks.mark_pairs(), {})
    yes, no, n_configs = [], [], {}
    for v in kostra.device_variants():
        sk = variant_skeleton(v)
        device = kostra.Device(sk)
        steps = len(kostra.steps(device))
        branches = 1 + bool(device.always)
        n_configs[v] = len(kostra.TURNS) * len(kostra.SENT_PF) * len(kostra.SENT_RS) * len(kostra.seam_variants()) * steps * branches
        (yes if capable(device, partners) else no).append(v)
    return yes, no, n_configs


def plant_task(task: tuple) -> list[dict]:
    v, mode, turn = task
    kv.install("main", mode)
    pairs = ks.mark_pairs()
    base = variant_skeleton(v)
    out = []
    for seam in PLANT_SEAMS:
        for planted in (0, 1):
            rng = random.Random(p1.hash_seed(f"{SEED}/{base.device_name}/{mode}/{turn}/{seam}/{planted}"))
            plant = ks.plant_inscription(base, turn, seam, pairs, planted, rng)
            row = {"device": base.device_name, "mode": mode, "turn": turn, "seam": "/".join(map(str, seam)), "planted": planted}
            if "why" in plant:
                out.append(row | {"why": plant["why"]})
                continue
            sk, device, partners = plant["sk"], plant["device"], plant["partners"]
            tables = kostra.seam_tables(sk.pf, sk.rs)
            target = plant["target"]
            options = [kostra.variants(target, g, sk, tables) for g in range(len(target))]
            true_device = ks.substituted(device, partners)
            row |= {"units": sum(map(len, target)), "error": plant["error"]}
            for errors in (0, 1):
                row[f"found{errors}"] = ks.composes(true_device, sk, plant["start"], plant["reading"], options, {}, errors)
            alphabet = ks.alphabet_of(device, [target], partners)
            for errors in (0, 1):
                t0 = time.time()
                true = ks.count_hits(true_device, sk, [target], errors)
                nulls = []
                for seed in range(1, ks.NULL_TABLES + 1):
                    r = random.Random(p1.hash_seed(f"{device.sk.device_name}/{sk.pf}/{sk.rs}/{seed}"))
                    nulls.append(ks.composing(ks.count_hits(ks.substituted(device, ks.random_table(partners, alphabet, r)), sk, [target], errors)))
                row[f"true{errors}"], row[f"nulls{errors}"], row[f"open{errors}"], row[f"sec{errors}"] = ks.composing(true), nulls, ks.opened(true), time.time() - t0
            out.append(row)
    return out


def manuscript_task(task: tuple) -> list[dict]:
    v, mode = task
    kv.install("main", mode)
    pairs = ks.mark_pairs()
    base = variant_skeleton(v)
    configs = list(ki.configurations(base, list(kostra.TURNS), 0))
    rng = random.Random(p1.hash_seed(f"{SEED}/{base.device_name}/{mode}"))
    first = rng.randrange(MANUSCRIPT_EVERY)
    out = []
    for sk, device in configs[first::MANUSCRIPT_EVERY]:
        row = {"device": base.device_name, "mode": mode, "config": sk.name}
        for errors in (0, 1):
            t0 = time.time()
            r = ks.measure(sk, device, pairs, errors)
            row[f"true{errors}"] = ks.composing(r["manuscript"])
            row[f"nulls{errors}"] = r["null_tables"]
            row[f"open{errors}"] = ks.opened(r["manuscript"]) + sum(r["null_open"])
            row[f"sec{errors}"] = time.time() - t0
        out.append(row)
    return out


def status(args: argparse.Namespace, part: str, done: int, total: int, started: float, done_here: int) -> None:
    p1.status(args, part, done, total, "tasks", started, done_here)


def run_tasks(fn, tasks: list, part: str, args: argparse.Namespace) -> list[dict]:
    rows: list[dict] = []
    started = time.time()
    status(args, part, 0, len(tasks), started, 0)
    with Pool(PROCESSES) as pool:
        for k, result in enumerate(pool.imap_unordered(fn, tasks), 1):
            rows.extend(result)
            status(args, part, k, len(tasks), started, k)
    return rows


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    args = p.parse_args()
    args.checkpoint = Path(f"{JOB}.json")
    t_start = time.time()

    print("== kostra_p4c check: the inscription of f66r in the units of the canon, at most 1 error of the scribe")
    print(f"   targets: {' | '.join(' '.join(' '.join(w) for w in ki.target_words(t, {})) for t in ki.TARGETS.values())} ({ks.target_length()} units)")
    print("\n-- prediction (written before the numbers)")
    print("   plants clean: found with errors 0 and 1 in every plant (errors 1 only widens the search)")
    print("   plants with 1 error: found with errors 1 in every plant (unless a search runs out of nodes), with errors 0 in under 20 %")
    print("   planted configuration: the true table composes more than every null table in >= 80 % of the plants at errors 1")
    print("   manuscript sample: no configuration composes with the true table at errors 0 (as kostra_p4s); null tables compose")
    print("   in under 1 % of the configurations at errors 0 and under 5 % at errors 1; errors 1 costs 1.5-3 x the time of errors 0")

    yes, no, n_configs = survey()
    rng = random.Random(SEED)
    sample = rng.sample(yes, SAMPLE_DEVICES) + rng.sample(no, OFF_DEVICES)
    print(f"\n-- devices: {len(yes)} of {len(yes) + len(no)} hold every unit of the target (with the table's partners); sample: {', '.join(variant_skeleton(v).device_name for v in sample)}")

    tasks = [(v, mode, turn) for v in sample for mode in ("words", "merged") for turn in kostra.TURNS]
    plants = run_tasks(plant_task, tasks, f"{JOB}_plants", args)
    print_plants(plants)

    tasks = [(v, mode) for v in sample for mode in ("words", "merged")]
    sample_rows = run_tasks(manuscript_task, tasks, f"{JOB}_manuscript", args)
    print_manuscript(sample_rows)
    print_cost(sample_rows, n_configs, sample)
    print(f"\n   check ran {(time.time() - t_start) / 60:.1f} min on {PROCESSES} processes")


def share(rows: list[dict], test) -> str:
    hits = sum(1 for r in rows if test(r))
    return f"{hits}/{len(rows)} ({100 * hits / max(1, len(rows)):.0f} %)"


def print_plants(rows: list[dict]) -> None:
    made = [r for r in rows if "why" not in r]
    print(f"\n-- plants: {len(rows)} asked, {len(made)} made, {len(rows) - len(made)} without a plant of the inscription's length")
    for planted in (0, 1):
        group = [r for r in made if r["planted"] == planted]
        print(f"   planted with {planted} error(s): {len(group)}")
        print(f"     found with errors 0: {share(group, lambda r: r['found0'] == 'yes')}, open {share(group, lambda r: r['found0'] == 'open')}")
        print(f"     found with errors 1: {share(group, lambda r: r['found1'] == 'yes')}, open {share(group, lambda r: r['found1'] == 'open')}")
        for errors in (0, 1):
            print(
                f"     planted configuration, errors {errors}: true table above every null table {share(group, lambda r: r[f'true{errors}'] > max(r[f'nulls{errors}']))}, "
                f"some null table composes {share(group, lambda r: max(r[f'nulls{errors}']) > 0)}; "
                f"composing (pattern x start) true median {median([r[f'true{errors}'] for r in group])}, null max median {median([max(r[f'nulls{errors}']) for r in group])}"
            )
        for kind in ks.ERROR_KINDS if planted else ():
            sub = [r for r in group if r["error"].startswith(kind)]
            print(f"     error {kind}: {len(sub)}, found with errors 1 {share(sub, lambda r: r['found1'] == 'yes')}, with errors 0 {share(sub, lambda r: r['found0'] == 'yes')}, stands out at errors 1 {share(sub, lambda r: r['true1'] > max(r['nulls1']))}")
    missed = [r for r in made if r["found1"] != "yes" or (r["planted"] == 0 and r["found0"] != "yes")]
    for r in missed[:20]:
        print(f"   MISSED {r}")
    lacking = sorted({(r["device"], r["mode"], r["why"]) for r in rows if "why" in r})
    for device, mode, why in lacking[:20]:
        print(f"   no plant: {device} {mode}: {why}")


def median(values: list) -> float:
    s = sorted(values)
    return s[len(s) // 2] if s else 0


def print_manuscript(rows: list[dict]) -> None:
    print(f"\n-- manuscript sample: {len(rows)} configurations (every {MANUSCRIPT_EVERY}-th of the sample devices, words and merged)")
    for errors in (0, 1):
        print(
            f"   errors {errors}: true table composes {share(rows, lambda r: r[f'true{errors}'] > 0)}, a null table composes {share(rows, lambda r: max(r[f'nulls{errors}']) > 0)}, "
            f"true above every null {share(rows, lambda r: r[f'true{errors}'] > max(r[f'nulls{errors}']))}, open searches {sum(r[f'open{errors}'] for r in rows)}, "
            f"seconds per configuration mean {sum(r[f'sec{errors}'] for r in rows) / max(1, len(rows)):.2f}, max {max((r[f'sec{errors}'] for r in rows), default=0):.1f}"
        )
    for r in rows:
        if r["true1"] or max(r["nulls1"]):
            print(f"   {r['config']} {r['mode']}: errors 0 true {r['true0']} nulls {r['nulls0']}; errors 1 true {r['true1']} nulls {r['nulls1']}")


def print_cost(rows: list[dict], n_configs: dict, sample: list) -> None:
    per_device = {}
    for r in rows:
        per_device.setdefault((r["device"], r["mode"]), []).append(r["sec1"])
    mean = sum(r["sec1"] for r in rows) / max(1, len(rows))
    total = 2 * sum(n_configs.values())
    print(f"\n-- cost at errors 1: {total:,} configurations in the job file (device x turn x mode), mean {mean:.2f} s each = {total * mean / 3600:,.0f} core-h")
    worst = max(sum(s) / len(s) for s in per_device.values())
    largest = max(n_configs.values()) / len(kostra.TURNS)
    print(f"   longest job (one device x one turn x one mode): {largest:,.0f} configurations; at the sample mean {largest * mean / 3600:.1f} h, at the slowest sample device's mean ({worst:.2f} s) {largest * worst / 3600:.1f} h")
    for (device, mode), secs in sorted(per_device.items()):
        print(f"   {device} {mode}: {len(secs)} configurations, mean {sum(secs) / len(secs):.2f} s")


if __name__ == "__main__":
    main()
