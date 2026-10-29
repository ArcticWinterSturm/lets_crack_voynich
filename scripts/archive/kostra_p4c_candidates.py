"""
The candidates of the Rosetta run kostra_p4c (22 Oct 2026): the 990 configurations where the manuscript's table
composes the inscription of f66r all stand on the devices copy4proj_above of the cut 34. What do they compose, is
the device degenerate, does the manuscript's table beat a proper null, and does the device compose any inscription
of that shape just as well?

Question  1 (explain) the Latin reading, the key (letter -> item of the input ring), the program and the pieces of
            the top hits, set against the target in the alphabet of the wheel;
          2 (degeneracy) how free the copy devices are: distinct pieces over all settings, items writing per
            setting, the share of the target's unit stretches some piece writes (with the table and without), and
            the share of settings x patterns a key-free split exists for;
          3 (nulls) the 8 combinations device x turn with NULL_TABLES fresh relabelled tables (seeds apart from
            the run's 3), on the configurations with a letter allowed to write nothing (every hit of the run is
            there); p = (#nulls >= manuscript + 1) / (N + 1) per combination and for their sum, plus the
            correction for having picked 8 combinations out of every combination the run measured;
          4 (shape) the same configurations against other inscriptions of the target's shape (three words, units
            8 | 4 | 9, read from random places of the manuscript) with the manuscript's table, and against an
            inscription planted by a known configuration of the device (a Latin reading of an all-distinct
            pattern, a random key, units replaced by the table with p 1/2, no error): the manuscript's
            inscription must compose clearly more often than the shape-matched ones to be a finding, and the
            planted one must compose at its own configuration.
Measure   configurations composing (pattern x start counted once per configuration), as kostra_p4c's summary.
Null      tables of random pairs, kostra_inscription_subst.random_table (same graph, units relabelled).
Control   part 4's planted inscription (it composes at its own configuration, or the search is broken).
Merged    pf and rs folds as in kostra_p4c (asis and merge); the canon of 20 Oct 2026 (kostra.ALPHABET).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_candidates.py --part explain
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_candidates.py --part degeneracy
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_candidates.py --part nulls --tables 100
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/kostra_p4c_candidates.py --part shape
"""

from __future__ import annotations

import argparse
import itertools
import json
import multiprocessing
import random
import re
import sys
import time
from collections import Counter
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra
import kostra_fingerprints as p1
import kostra_inscription as ki
import kostra_inscription_subst as ks
import kostra_inscription_variants as kv

CHECKPOINTS = ki.DATA / "checkpoints"
COMBOS = (
    ((2, "34", "copy", 4, "proj_above", "next", "angle"), "vword"),
    ((2, "34", "copy", 4, "proj_above", "nearest", "angle"), "vword"),
    ((4, "34", "copy", 4, "proj_above", "at", "angle"), "vword"),
    ((4, "34", "copy", 4, "proj_above", "nearest", "angle"), "vword"),
    ((4, "34", "copy", 4, "proj_above", "next", "angle"), "vword"),
    ((2, "34", "copy", 4, "proj_above", "at", "angle"), "char"),
    ((2, "34", "copy", 4, "proj_above", "at", "angle"), "vword"),
    ((4, "34", "copy", 4, "proj_above", "at", "angle"), "char"),
)
SHOW = 3
TRACE_NODES = 2_000_000
NULL_SEED = "kostra_p4c_candidates"
NULLS = ki.DATA / "kostra_p4c_candidates_nulls.jsonl"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument(
        "--part", choices=("explain", "degeneracy", "nulls", "shape"), required=True
    )
    p.add_argument("--tables", type=int, default=100)
    p.add_argument(
        "--combos", default="", help="comma separated indices into COMBOS (default all)"
    )
    p.add_argument(
        "--targets",
        type=int,
        default=20,
        help="part shape: shape-matched inscriptions per combination",
    )
    args = p.parse_args()
    kv.install("main", "words")
    combos = (
        [COMBOS[int(i)] for i in args.combos.split(",")]
        if args.combos
        else list(COMBOS)
    )
    if args.part == "explain":
        explain(combos)
    elif args.part == "degeneracy":
        degeneracy()
    elif args.part == "nulls":
        nulls(combos, args.tables)
    else:
        shape(combos, args.targets)


def skeleton_of(name: str) -> kostra.Skeleton:
    """A configuration name of kostra_p4c back to its skeleton."""
    m = re.fullmatch(
        r"k(\d)c(\d+)copy(\d)(\w+?)(?:r(nearest|next))?(o4)?_(vword|char|line)(\d+)_seam(none|fwd|rev)(ov|pr)?(\d+)?_e(\d)_g([\d-]+)_pf(\w+?)_rs(\w+?)_q(\w+?)_(\w)_sh(\w+?)_(\w+)",
        name,
    )
    if not m:
        raise ValueError(f"unparsed configuration {name}")
    (
        ring,
        cut,
        out,
        emit,
        reach,
        o4,
        turn,
        step,
        seam,
        mode,
        prob,
        empty,
        group,
        pf,
        rs,
        q,
        form,
        sh,
        order,
    ) = m.groups()
    modes = {"ov": "overwrite", "pr": "prepend", None: "overwrite"}
    return kostra.Skeleton(
        int(ring),
        cut,
        "copy",
        int(out),
        emit,
        turn,
        int(step),
        seam,
        modes[mode],
        int(prob) / 100 if prob else 1.0,
        empty == "1",
        group,
        pf,
        rs,
        q,
        form,
        reach or "at",
        "over4" if o4 else "angle",
        sh,
        order,
    )


def checkpoint_hits(v: tuple, turn: str) -> list[tuple[str, dict]]:
    """(configuration, manuscript hits) of every composing configuration of the combination, one file at a time."""
    name = kostra.Skeleton(*v[:5], reach=v[5], read=v[6]).device_name
    out = []
    for path in sorted(CHECKPOINTS.glob(f"kostra_p4c_{name}_words_{turn}*.json")):
        if not re.fullmatch(
            rf"kostra_p4c_{name}_words_{turn}(_p\d+of\d+)?\.json", path.name
        ):
            continue
        rows = json.loads(path.read_text())["configs"]
        out += [
            (c, r["manuscript"])
            for c, r in rows.items()
            if ks.composing(r["manuscript"])
        ]
        del rows
    return out


def explain(combos: list) -> None:
    print("== part 1: what composes")
    print(
        "   prediction (written before the numbers): the hits are all-distinct patterns whose letters each take a"
    )
    print(
        "   stretch of ring 3 text that the sliding window of ring 4's arc happens to cut; the Latin is any of the"
    )
    print(
        "   hundreds of readings of the pattern (no single phrase), and the key is free (items chosen per letter,"
    )
    print("   several letters silent or long), so no reading is singled out\n")
    pairs = ks.mark_pairs()
    patterns = kv.patterns("main")
    for v, turn in combos:
        hits = checkpoint_hits(v, turn)
        print(
            f"-- {kostra.Skeleton(*v[:5], reach=v[5], read=v[6]).device_name} {turn}: {len(hits)} composing configurations in the checkpoints"
        )
        print(
            f"   patterns: {dict(Counter(p for _, h in hits for t in h for p in t if p not in ('open', 'impossible')).most_common())}"
        )
        print(
            f"   steps: {dict(Counter(skeleton_of(c).step for c, _ in hits).most_common())}; empty: {dict(Counter(skeleton_of(c).empty for c, _ in hits))}"
        )
        clean = sum(error_free(skeleton_of(c), pairs) for c, _ in hits)
        print(f"   composing with 0 errors of the scribe: {clean} of {len(hits)}")
        shown = set()
        for config, manuscript in hits:
            sk = skeleton_of(config)
            if (sk.step, sk.pf, sk.rs) in shown or len(shown) >= SHOW:
                continue
            shown.add((sk.step, sk.pf, sk.rs))
            for target_index, found in enumerate(manuscript):
                for pattern in found:
                    if pattern in ("open", "impossible"):
                        continue
                    describe_solution(
                        sk, tuple(pattern.split("/")), target_index, pairs, patterns
                    )
                    break
                else:
                    continue
                break
        print()


def error_free(sk: kostra.Skeleton, pairs) -> bool:
    device = kostra.Device(sk)
    fold = kostra.fold_of(sk.pf, sk.rs)
    targets = [ki.target_words(t, fold) for t in ki.TARGETS.values()]
    return (
        ks.composing(
            ks.count_hits(
                ks.substituted(device, ks.partners_of(pairs, fold)), sk, targets, 0
            )
        )
        > 0
    )


def describe_solution(
    sk: kostra.Skeleton,
    pattern: tuple[str, ...],
    target_index: int,
    pairs,
    patterns: dict,
) -> None:
    device = kostra.Device(replace(sk, step=sk.step))
    fold = kostra.fold_of(sk.pf, sk.rs)
    partners = ks.partners_of(pairs, fold)
    sub = ks.substituted(device, partners)
    target = ki.target_words(list(ki.TARGETS.values())[target_index], fold)
    tables = kostra.seam_tables(sk.pf, sk.rs)
    options = [kostra.variants(target, g, sk, tables) for g in range(len(target))]
    for s0 in range(device.n_settings):
        solution = trace(sub, sk, s0, pattern, options)
        if solution:
            break
    else:
        print(f"   {sk.name}: no solution found again (pattern {'/'.join(pattern)})")
        return
    cores, path, key = solution
    w = device.wheel
    readings = patterns[pattern]
    print(
        f"   {sk.name}  start {s0}  pattern {'/'.join(pattern)} ({len(readings)} Latin readings, e.g. {'; '.join(readings[:4])})"
    )
    print(f"      target  {' | '.join(' '.join(c.core) for c in cores)}")
    for g, j, letter, s, piece, kind in path:
        item = key.get(letter)
        label = "-" if item is None else f"{item}:{''.join(w.glyphs[sk.ring][item])}"
        own = (
            ""
            if item is None or kind.startswith("ERROR")
            else f"(its piece {' '.join(device.tables[s][item] or ('none',))})"
        )
        print(
            f"      word {g + 1} letter {letter} item {label:14s} setting {s:2d} writes {' '.join(piece) or '(nothing)':16s} {kind} {own}"
        )
    example = readings[0].split()
    letters = {
        c: example[g][j] for g, word in enumerate(pattern) for j, c in enumerate(word)
    }
    pairs_shown = [
        f"{letters[c]}->{key[c]}:{''.join(w.glyphs[sk.ring][key[c]])}"
        for c in sorted(key)
    ]
    print(f"      key for '{readings[0]}': {', '.join(pairs_shown)}")


def trace(
    device: kostra.Device,
    sk: kostra.Skeleton,
    s0: int,
    reading: tuple[str, ...],
    options,
    errors: int = ks.ERRORS,
):
    """kostra_inscription_subst.key_search that returns the split and the key: (cores, path, key) or None."""
    n = device.n_settings
    lengths = [len(word) for word in reading]
    starts = ki.entries(sk, s0, lengths, n)
    step_in_word = sk.step if sk.turn == "char" else 0
    offsets = ks.slips(sk, n) if errors else ()
    everything = frozenset(range(device.n_items))
    silent = [frozenset(x) for x in device.silent]
    budget = [TRACE_NODES]
    for cores in itertools.product(*options):
        found = trace_cores(
            device,
            sk,
            cores,
            starts,
            step_in_word,
            reading,
            errors,
            offsets,
            everything,
            silent,
            n,
            budget,
        )
        if found:
            return cores, *found
    return None


def trace_cores(
    device,
    sk,
    cores,
    starts,
    step_in_word,
    reading,
    errors,
    offsets,
    everything,
    silent,
    n,
    budget,
):
    def go(g: int, p: int, j: int, domains: dict, off: int, used: int, path: list):
        budget[0] -= 1
        if budget[0] < 0:
            return None
        if g == len(reading):
            key = assign({k: v for k, v in domains.items() if k not in kv.UNKNOWN})
            return (path, key) if key is not None else None
        word, variant = reading[g], cores[g]
        if j == len(word):
            return (
                go(g + 1, 0, 0, domains, off, used, path)
                if p == len(variant.core)
                else None
            )
        s = (starts[g] + j * step_in_word + off) % n
        letter = word[j]
        domain = domains.get(letter, everything)
        index = device.by_piece[s]
        left = errors - used
        moves = []
        for size in range(min(device.longest, len(variant.core) - p), 0, -1):
            writers = index.get(kostra.piece_key(variant.core, p, size, variant), ())
            if not writers:
                continue
            if found := domain.intersection(writers):
                moves.append((size, frozenset(found), 0, "own piece"))
            if left:
                moves.append((size, domain, 1, "ERROR wrong piece"))
        if sk.empty and (found := domain & silent[s]):
            moves.append((0, found, 0, "silent item"))
        if left:
            moves.append((0, domain, 1, "ERROR left out"))
        for size, narrowed, cost, kind in sorted(moves, key=lambda m: m[2]):
            piece = tuple(variant.core[p : p + size])
            result = go(
                g,
                p + size,
                j + 1,
                domains | {letter: narrowed},
                off,
                used + cost,
                path + [(g, j, letter, s, piece, kind)],
            )
            if result:
                return result
        if left and not (g == 0 and j == 0):
            for d in offsets:
                result = go(
                    g,
                    p,
                    j,
                    domains,
                    (off + d) % n,
                    used + 1,
                    path + [(g, j, "*", s, (), f"ERROR slipped turn by {d}")],
                )
                if result:
                    return result
        return None

    return go(0, 0, 0, {}, 0, 0, [])


def assign(domains: dict[str, frozenset]) -> dict[str, int] | None:
    """A distinct item per letter from its set (augmenting paths), or None."""
    owner: dict[int, str] = {}

    def place(letter: str, seen: set) -> bool:
        for item in sorted(domains[letter]):
            if item in seen:
                continue
            seen.add(item)
            if item not in owner or place(owner[item], seen):
                owner[item] = letter
                return True
        return False

    if not all(place(letter, set()) for letter in domains):
        return None
    return {letter: item for item, letter in owner.items()}


def degeneracy() -> None:
    print("== part 2: how free is a device")
    print(
        "   prediction: copy4proj_above under cut 34 is a sliding window over the text of ring 3 (ring 4 turns, ring 3"
    )
    print(
        "   stands), so every setting cuts ring 3 anew: an order of magnitude more distinct pieces than the other"
    )
    print(
        "   emits, a high share of the target's stretches writable at every setting, and the null tables compose"
    )
    print(
        "   there most; not an empty ring like copy4proj_below (1ecbfd52), but a writer of nearly any stretch\n"
    )
    pairs = ks.mark_pairs()
    partners = ks.partners_of(pairs, {})
    stretches = target_stretches()
    run = run_counts()
    rows = []
    for v in kostra.device_variants():
        if v[2] != "copy":
            continue
        device = kostra.Device(
            kostra.Skeleton(*v[:5], reach=v[5], read=v[6], empty=True)
        )
        rows.append(
            (
                device.sk.device_name,
                *freedom(device, stretches, partners),
                *run.get(device.sk.device_name, (0, 0, 0)),
            )
        )
    print(
        f"   {len(stretches)} stretches of 1-4 units inside the words of the target (ykeeschem)"
    )
    print(
        "   device | distinct pieces | writing items per setting (of all) | mean piece length | stretches per setting: plain / with table | words split 3/3/4 per setting | run: configurations, manuscript composing, null composing (3 tables)"
    )
    for row in sorted(rows, key=lambda r: (-r[7], -r[1])):
        mark = (
            "  <== candidate"
            if row[0]
            in {
                kostra.Skeleton(*v[:5], reach=v[5], read=v[6]).device_name
                for v, _ in COMBOS
            }
            else ""
        )
        print(
            f"   {row[0]:34s} {row[1]:5d} {row[2]:5.1f}/{row[3]:<3d} {row[4]:5.2f} {row[5]:6.3f} {row[6]:6.3f} {row[7]:6.3f}   {row[8]:7d} {row[9]:6d} {row[10]:7d}{mark}"
        )
    measured = [r for r in rows if r[8]]
    null_rate = [r[10] / r[8] for r in measured]
    print(
        f"\n   Spearman over the {len(measured)} devices the run measured, against null composing per configuration: words split {spearman([r[7] for r in measured], null_rate):.2f}, distinct pieces {spearman([r[1] for r in measured], null_rate):.2f}, stretches with table {spearman([r[6] for r in measured], null_rate):.2f}"
    )


def target_stretches() -> list[tuple[str, ...]]:
    words = [fp_canonical(w) for w in ki.target_words(ki.TARGETS["ykeeschem"], {})]
    return sorted(
        {
            w[i : i + k]
            for w in words
            for k in range(1, 5)
            for i in range(len(w) - k + 1)
        }
    )


def fp_canonical(word) -> tuple[str, ...]:
    return tuple(getattr(word, "alts", (word,))[0])


def freedom(
    device: kostra.Device, stretches: list, partners: dict
) -> tuple[int, float, int, float, float, float, float]:
    """Distinct pieces, writing items per setting, items, mean piece length, share of stretches written per setting (plain, with the table)."""
    pieces = {p for t in device.tables for p in t if p}
    writing = (
        sum(sum(p is not None for p in t) for t in device.tables) / device.n_settings
    )
    lengths = [len(p) for t in device.tables for p in t if p]
    plain = table = 0.0
    for readings in device.readings:
        here = {r for rs in readings if rs for r in rs}
        plain += sum(st in here for st in stretches) / len(stretches)
        table += sum(
            any(matches(st, r, partners) for r in here if len(r) == len(st))
            for st in stretches
        ) / len(stretches)
    n = device.n_settings
    return (
        len(pieces),
        writing,
        device.n_items,
        sum(lengths) / max(len(lengths), 1),
        plain / n,
        table / n,
        splits(device, partners),
    )


def splits(device: kostra.Device, partners: dict) -> float:
    """The share of settings x target words where the word splits key-free into 3 / 3 / 4 pieces (abc/def/ghij), a letter may write nothing, no error."""
    sk = replace(device.sk, turn="vword", step=1, empty=True)
    sub = ks.substituted(device, partners)
    target = ki.target_words(ki.TARGETS["ykeeschem"], {})
    tables = kostra.seam_tables("asis", "asis")
    found = 0
    for g, letters in enumerate((3, 3, 4)):
        variants = kostra.variants(target, g, sk, tables)
        found += sum(
            any(ks.group_ends(sub, v, s, 0, letters, 0, (), True) for v in variants)
            for s in range(device.n_settings)
        )
    return found / (3 * device.n_settings)


def matches(stretch: tuple, piece: tuple, partners: dict) -> bool:
    return all(t == g or t in partners.get(g, ()) for t, g in zip(stretch, piece))


def run_counts() -> dict[str, tuple[int, int, int]]:
    """Device -> (configurations, manuscript composing, null tables composing summed) over the words checkpoints of kostra_p4c."""
    out: dict[str, list[int]] = {}
    for path in sorted(CHECKPOINTS.glob("kostra_p4c_*_words_*.json")):
        rows = json.loads(path.read_text())["configs"]
        for name, r in rows.items():
            e = out.setdefault(
                re.sub(r"_(vword|char|line)\d+$", "", name.split("_seam")[0]), [0, 0, 0]
            )
            e[0] += 1
            e[1] += ks.composing(r["manuscript"]) > 0
            e[2] += sum(x > 0 for x in r["null_tables"])
        del rows
    return {k: tuple(v) for k, v in out.items()}


def spearman(a: list[float], b: list[float]) -> float:
    def ranks(x):
        order = sorted(range(len(x)), key=lambda i: x[i])
        r = [0.0] * len(x)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2
            i = j + 1
        return r

    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    var = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return cov / var if var else 0.0


def slice_of(v: tuple, turn: str) -> list[kostra.Skeleton]:
    """The configurations parts 3 and 4 measure: seam none, a letter may write nothing, pf and rs as is, every step."""
    branch = kostra.Skeleton(*v[:5], reach=v[5], read=v[6], turn=turn, empty=True)
    return [replace(branch, step=k) for k in kostra.steps(kostra.Device(branch))]


def composing_configs(
    device: kostra.Device, configs: list[kostra.Skeleton], partners: dict, targets: list
) -> list[int]:
    """The steps of the configurations where some pattern composes some target from some start."""
    sub = ks.substituted(device, partners)
    out = []
    for sk in configs:
        if composes_anywhere(sub, sk, targets):
            out.append(sk.step)
    return out


def composes_anywhere(
    device: kostra.Device, sk: kostra.Skeleton, targets: list
) -> bool:
    tables = kostra.seam_tables(sk.pf, sk.rs)
    for target in targets:
        options = [kostra.variants(target, g, sk, tables) for g in range(len(target))]
        if not all(options):
            continue
        cache: dict = {}
        for reading in ki.readings():
            if not kv.fits(device, sk, reading):
                continue
            for s0 in range(device.n_settings):
                if (
                    ks.composes(device, sk, s0, reading, options, cache, ks.ERRORS)
                    == "yes"
                ):
                    return True
    return False


DEVICES: dict = {}


def device_of(v: tuple, turn: str) -> kostra.Device:
    if (v, turn) not in DEVICES:
        DEVICES[(v, turn)] = kostra.Device(
            kostra.Skeleton(*v[:5], reach=v[5], read=v[6], turn=turn, empty=True)
        )
    return DEVICES[(v, turn)]


def null_task(task: tuple) -> tuple:
    """(combination, table) -> composing steps; table 0 is the manuscript's, table t > 0 a fresh relabelled one."""
    c, t = task
    v, turn = COMBOS[c]
    kv.install("main", "words")
    device = device_of(v, turn)
    targets = [ki.target_words(x, {}) for x in ki.TARGETS.values()]
    partners = ks.partners_of(ks.mark_pairs(), {})
    if t:
        rng = random.Random(p1.hash_seed(f"{NULL_SEED}/{device.sk.device_name}/{t}"))
        partners = ks.random_table(
            partners, ks.alphabet_of(device, targets, partners), rng
        )
    started = time.time()
    return (
        c,
        t,
        composing_configs(device, slice_of(v, turn), partners, targets),
        time.time() - started,
    )


def nulls(combos: list, n_tables: int) -> None:
    print(
        f"== part 3: {n_tables} fresh null tables on the slice (seam none, empty, pf and rs as is, every step)"
    )
    print(
        "   prediction: on most of the 8 combinations a sizeable share of the null tables composes at least as often"
    )
    print(
        "   as the manuscript's (the run's 3 tables were too few to see the spread), per-combination p in 0.05-0.5,"
    )
    print(
        "   and nothing survives the correction for picking 8 out of every combination the run measured\n"
    )
    indices = [COMBOS.index(c) for c in combos]
    results = stored_nulls(indices)
    tasks = [
        (c, t) for t in range(n_tables + 1) for c in indices if t not in results[c]
    ]
    print(
        f"   {sum(map(len, results.values()))} (combination, table) results already in {NULLS.name}, {len(tasks)} to compute",
        flush=True,
    )
    started, seconds = time.time(), 0.0
    with multiprocessing.Pool(2) as pool, NULLS.open("a") as store:
        for done, (c, t, steps, sec) in enumerate(
            pool.imap_unordered(null_task, tasks), 1
        ):
            results[c][t] = steps
            seconds += sec
            store.write(
                json.dumps(
                    {
                        "combo": combo_name(c),
                        "table": t,
                        "steps": steps,
                        "seconds": round(sec, 1),
                    }
                )
                + "\n"
            )
            store.flush()
            if done % 10 == 0 or done == len(tasks):
                wall = time.time() - started
                print(
                    f"   ... {done}/{len(tasks)} tasks, {wall:.0f} s wall, {seconds / 3600:.2f} core-h, about {wall / done * (len(tasks) - done) / 60:.0f} min left",
                    flush=True,
                )
    k = len(measured_combos())
    print(
        f"\n   combination | configurations | manuscript composing (steps) | nulls: mean, max, #>=manuscript | p | Bonferroni x{k}"
    )
    sums_null = [0] * n_tables
    sum_book = 0
    for c in indices:
        v, turn = COMBOS[c]
        book = len(results[c][0])
        null = [len(results[c][t]) for t in range(1, n_tables + 1)]
        ge = sum(x >= book for x in null)
        p = (ge + 1) / (n_tables + 1)
        sum_book += book
        sums_null = [a + b for a, b in zip(sums_null, null)]
        name = kostra.Skeleton(*v[:5], reach=v[5], read=v[6]).device_name
        print(
            f"   {name:34s} {turn:5s} {len(slice_of(v, turn)):4d} {book:4d} {results[c][0]}  {sum(null) / n_tables:6.1f} {max(null):4d} {ge:4d}  p {p:.3f}  {min(1.0, p * k):.3f}"
        )
        print(
            f"      null distribution (composing configurations per table): {dict(sorted(Counter(null).items()))}"
        )
    ge = sum(x >= sum_book for x in sums_null)
    p = (ge + 1) / (n_tables + 1)
    print(
        f"\n   sum over the combinations: manuscript {sum_book}, nulls mean {sum(sums_null) / n_tables:.1f}, max {max(sums_null)}, #>=manuscript {ge}: p {p:.3f}"
    )
    print(
        f"   the 8 were picked as the best of {k} device x turn combinations the run measured (words); the sum's p is"
    )
    print(
        "   conditional on that pick and needs the same pick on every null (not affordable); Bonferroni on the best"
    )
    print(
        f"   single combination: min p x {k}; the smallest p {n_tables} tables can give is {1 / (n_tables + 1):.4f}, x {k} = {min(1.0, k / (n_tables + 1)):.3f}"
    )


def combo_name(c: int) -> str:
    v, turn = COMBOS[c]
    return f"{kostra.Skeleton(*v[:5], reach=v[5], read=v[6]).device_name}_{turn}"


def stored_nulls(indices: list[int]) -> dict[int, dict[int, list[int]]]:
    """The results of earlier runs (NULLS, one JSON line per combination x table; table 0 is the manuscript's)."""
    out: dict[int, dict[int, list[int]]] = {c: {} for c in indices}
    names = {combo_name(c): c for c in indices}
    if NULLS.exists():
        for line in NULLS.read_text().splitlines():
            row = json.loads(line)
            if row["combo"] in names:
                out[names[row["combo"]]][row["table"]] = row["steps"]
    return out


def measured_combos() -> set[str]:
    out = set()
    for path in CHECKPOINTS.glob("kostra_p4c_*_words_*.json"):
        m = re.fullmatch(
            r"kostra_p4c_(\w+?)_words_(vword|char|line)(_p\d+of\d+)?\.json", path.name
        )
        if m:
            out.add((m.group(1), m.group(2)))
    return out


def shape(combos: list, n_targets: int) -> None:
    print(
        f"== part 4: the shape of the inscription; {n_targets} manuscript inscriptions of the same unit lengths, {n_targets} shuffles of the"
    )
    print(
        "   inscription's own units, and planted inscriptions of a known configuration, all with the manuscript's table;"
    )
    print(
        "   the drawn words in their canonical reading only (f66r's target has no bench, so no alternatives either)"
    )
    print(
        "   prediction: the manuscript-drawn and shuffled inscriptions compose about as often as f66r's (the median"
    )
    print(
        "   within a factor of 2), i.e. the hits are a property of device + pattern; a planted inscription composes at"
    )
    print(
        "   its own step but also at many other steps, so a true program would not stand out by count\n"
    )
    pairs = ks.mark_pairs()
    partners = ks.partners_of(pairs, {})
    rng = random.Random(p1.hash_seed(NULL_SEED + "/shape"))
    real = [ki.target_words(ki.TARGETS["ykeeschem"], {})]
    lengths = [len(fp_canonical(w)) for w in real[0]]
    pool_words = manuscript_words(lengths)
    drawn = [
        [fp_canonical(rng.choice(pool_words[n])) for n in lengths]
        for _ in range(n_targets)
    ]
    shuffled = [
        [tuple(rng.sample(fp_canonical(w), len(fp_canonical(w)))) for w in real[0]]
        for _ in range(n_targets)
    ]
    print(
        f"   target {' | '.join(' '.join(fp_canonical(w)) for w in real[0])}; e.g. drawn {' | '.join(' '.join(w) for w in drawn[0])}; shuffled {' | '.join(' '.join(w) for w in shuffled[0])}"
    )
    for v, turn in combos:
        device = device_of(v, turn)
        configs = slice_of(v, turn)
        started = time.time()
        book = composing_configs(device, configs, partners, real)
        drawn_n = [
            len(composing_configs(device, configs, partners, [t])) for t in drawn
        ]
        shuffled_n = [
            len(composing_configs(device, configs, partners, [t])) for t in shuffled
        ]
        planted = plant_and_find(v, turn, configs, pairs, partners, rng)
        print(
            f"-- {device.sk.device_name} {turn}: {len(configs)} configurations, {time.time() - started:.0f} s"
        )
        print(
            f"   f66r (ykeeschem): {len(book)} composing; drawn: median {median(drawn_n)}, {sorted(drawn_n)}; shuffled: median {median(shuffled_n)}, {sorted(shuffled_n)}"
        )
        print(
            f"   f66r's rank among drawn: {sum(x >= len(book) for x in drawn_n)} of {len(drawn_n)} compose at least as often; among shuffled: {sum(x >= len(book) for x in shuffled_n)} of {len(shuffled_n)}"
        )
        for row in planted:
            print(f"   planted {row}")


def manuscript_words(lengths: list[int]) -> dict[int, list]:
    out: dict[int, list] = {n: [] for n in lengths}
    for form in kostra.FORMS:
        for page in kostra.raw_pages(form):
            for line in page.lines:
                for word in line:
                    n = len(fp_canonical(word))
                    if n in out:
                        out[n].append(word)
    return out


def plant_and_find(
    v: tuple,
    turn: str,
    configs: list,
    pairs,
    partners: dict,
    rng: random.Random,
    n_plants: int = 3,
) -> list[str]:
    """An all-distinct pattern enciphered by a random step of the slice with a random key (no error); where it composes."""
    distinct = [r for r in ki.readings() if len(set("".join(r))) == len("".join(r))]
    every = ki.readings
    out = []
    branch = kostra.Skeleton(*v[:5], reach=v[5], read=v[6], turn=turn)
    for i in range(n_plants):
        ki.readings = lambda: distinct
        plant = ks.plant_inscription(
            branch,
            turn,
            ("none", "overwrite", 1.0),
            pairs,
            0,
            random.Random(rng.random()),
        )
        ki.readings = every
        if "why" in plant:
            out.append(f"{i}: none ({plant['why']})")
            continue
        device = device_of(v, turn)
        steps = composing_configs(device, configs, partners, [plant["target"]])
        own = plant["sk"].step
        out.append(
            f"{i}: step {own} start {plant['start']} pattern {'/'.join(plant['reading'])} target {' | '.join(' '.join(w) for w in plant['target'])}: composes at its own step {own in steps}, at {len(steps)} steps in all"
        )
    return out


def median(x: list[int]) -> float:
    s = sorted(x)
    return (s[(len(s) - 1) // 2] + s[len(s) // 2]) / 2


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
