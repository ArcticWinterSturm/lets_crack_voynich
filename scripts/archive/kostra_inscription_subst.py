"""
Floor 4 with RemoteFox's dictated readings (kostra_inscription_variants.py, set main: 1 920 readings in 41
patterns, words and merged) and a substitution table after the wheel (RemoteFox, 17 Oct 2026): on the Voynich
output of the wheel every unit may be replaced by its partner from the marks of rings 1 and 3, or kept, each
occurrence on its own. The key still maps a Latin letter to an item of the wheel; nothing is replaced on the
Latin side. Family kostra_p4c (22 Oct 2026): the run kostra_p4s redone in the units of the canon and with the
scribe's errors; rows named kostra_p4s_* hold checkpoints of the glyph alphabet and are refused.

Question  does a configuration of the skeleton (device x turn x step x start x seam variant x empty x pf x rs)
          write the inscription of f66r `otcheodaiin | chty | ykeeschem` (or `... ykeischem`) from one of the
          dictated Latin readings, with at most ERRORS slips of the scribe, more often with the manuscript's table
          than with relabelled tables?
Alphabet  kostra.ALPHABET (the canon of 20 Oct 2026, fingerprints.piece_readings): ch -> e e, the a family one
          unit (aiin, ar, al ...), a glyph written into a bench -> e + X + e in every order, sh -> a bench with s,
          r or d (9 readings), t and k apart. Every reading of a piece is an alternative (Device.readings); the
          targets read o t e e e o d aiin | e e t y | y k e e s e e e m. pf and rs folded per configuration.
Pairs     the groups of marks of rings 1 and 3 (f57v_mark_readings.RING1 / RING3) in units: a group of single-unit
          marks gives every pair of them ([o d], [l m], [f o], [s y], [a r], [v r], [o k], [l o]; [d o l] gives
          d-o, o-l, d-l), a mark of two units is a pair of its own ([yf], [vo], v-s of [vs ar]; `ar` is one unit
          and pairs with nothing); single marks ([sh], [k], [x], [172]) give none. 12 pairs, both directions;
          folded by pf and rs, a pair folded into one unit dropped. The pair a-r replaces a bare `a` only.
Errors    (RemoteFox, 20 Oct 2026: the scribe is a human with a few operations per letter and gets half of them
          wrong) at most ERRORS (default 1) per inscription, each one of
            wrong piece  a letter writes the piece of some item of the wheel at its setting (any item, so its
                         letter is not tied to that item there),
            left out     a letter writes nothing (whatever its item writes there),
            slipped turn from a letter on (not the first) every setting is off by one place either way, or, under
                         a turning schedule (vword, char), by the step k either way (a turn left out or made twice).
          A copying error inside a piece is not modelled (the table and the open ends of the seam are the only
          freedom inside a piece).
Order     the wheel writes, the table replaces, the seam rule then reads the written text (kostra.variants as in
          floor 4).
Search    exact CSP: first key-free (feasible: every group splits into its letters' pieces at the scheduled
          settings, with the errors spent across the groups), then the key (letter -> item injective; a letter
          keeps its item at every setting; a letter with a wrong or left-out piece stays in the matching).
          At most NODES steps per search; an unfinished search is counted as `open`.
Nulls     on every configuration, NULL_TABLES tables of random pairs: the graph of the true table with its units
          relabelled at random among the units the device's pieces and the targets use (same number of pairs,
          same degrees). A finding is a configuration the manuscript's table composes more often than every null
          table. With errors the null tables compose more often too: the power is read off the check
          (kostra_inscription_canon_check.py), never assumed.
Control   per turn x seam variant: a pattern enciphered by a random configuration with a random key, of the
          inscription's length in units (CONTROL_LENGTH), every unit with partners replaced by a random partner
          with probability 1/2, then the seam rule; once clean and once with one error of the scribe (when ERRORS
          >= 1); the search with the true table must find both.

Queue     `kostra_p4c: --job NAME --mode words|merged --turns T --part i/n --ring R --cut C --family F --out O
          --emit E` (one device x turn x mode per job, cut into parts of at most PART_SECONDS); rows: --write-jobs
          (data/kostra_p4c_jobs.txt), the check row first.
Measure   --every N --limit M: every N-th configuration of the device, at most M of them, no checkpoint (the
          tempo and the hit rate on a sample).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription_subst.py --mode words --check
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_inscription_subst.py --write-jobs
"""

from __future__ import annotations

import re
import sys
import copy
import time
import random
import argparse
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import fingerprints as fp  # noqa: E402
import f57v_mark_readings as marks  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
import kostra_inscription_variants as kv  # noqa: E402

FAMILY = "kostra_p4c"
OLD_FAMILY = "kostra_p4s"
ERRORS = 1
ERROR_KINDS = ("wrong", "left_out", "slip")
NULL_TABLES = 3
REPLACE_PROB = 0.5
NODES = 20000
CONTROL_LENGTH = (0.8, 1.25)
CONTROL_DRAWS = 300
# seconds per configuration at errors 1 on the slowest device of the check (kostra_inscription_canon_check.py), per
# mode, and the length of a job they set (a device x turn x mode is cut into parts of at most PART_SECONDS)
SECONDS = {"words": 0.35, "merged": 1.05}
PART_SECONDS = 1800
JOBS = ki.DATA / "kostra_p4c_jobs.txt"


def units(text: str) -> kostra.Word:
    return fp.piece_readings(text, alphabet=kostra.ALPHABET)[0]


def mark_pairs() -> frozenset[frozenset[str]]:
    """The unfolded pairs of the marks of rings 1 and 3 in units (see the module)."""
    out = set()
    for written in (marks.RING1, marks.RING3):
        for group in re.findall(r"\[([^\]]*)\]", written):
            tokens = [units(t) for t in group.split() if not any(c.isdigit() for c in t)]
            sets = [tuple(t[0] for t in tokens)] if len(tokens) > 1 and all(len(t) == 1 for t in tokens) else [t for t in tokens if len(t) == 2]
            for glyphs in sets:
                out.update(frozenset(p) for p in itertools.combinations(glyphs, 2) if p[0] != p[1])
    return frozenset(out)


def partners_of(pairs, fold: dict[str, str]) -> dict[str, frozenset[str]]:
    """Unit -> the units it may be replaced by (folded, both directions)."""
    out: dict[str, set[str]] = {}
    for pair in pairs:
        a, b = (fold.get(g, g) for g in sorted(pair))
        if a != b:
            out.setdefault(a, set()).add(b)
            out.setdefault(b, set()).add(a)
    return {g: frozenset(p) for g, p in out.items()}


def random_table(partners: dict[str, frozenset[str]], alphabet: list[str], rng: random.Random) -> dict[str, frozenset[str]]:
    """The same graph with its units relabelled at random among the alphabet."""
    glyphs = sorted(partners)
    image = dict(zip(glyphs, rng.sample(alphabet, len(glyphs))))
    return {image[g]: frozenset(image[p] for p in ps) for g, ps in partners.items()}


class SubstitutedIndex(dict):
    """kostra.index_readings of one setting answered up to the table: a key matches a reading of a piece unit by
    unit when the target unit is the piece's unit or one of its partners; answers are cached in the dict itself."""

    def __init__(self, readings: list[tuple[kostra.Word, ...] | None], partners: dict[str, frozenset[str]]):
        super().__init__()
        self.partners = partners
        self.by_length: dict[int, list[tuple[tuple, tuple[int, ...]]]] = {}
        grouped: dict[tuple, list[int]] = {}
        for item, pieces in enumerate(readings):
            for piece in pieces or ():
                items = grouped.setdefault(piece, [])
                if item not in items:
                    items.append(item)
        for piece, items in grouped.items():
            self.by_length.setdefault(len(piece), []).append((piece, tuple(items)))

    def get(self, key, default=None):
        found = dict.get(self, key)
        if found is None:
            found = self[key] = self.lookup(key)
        return found or default

    def lookup(self, key) -> tuple[int, ...]:
        if key[0] in ("first", "last") and isinstance(key[1], tuple):
            side, segment = key
            pieces = self.by_length.get(len(segment) + 1, ())
            cut = (lambda piece: piece[1:]) if side == "first" else (lambda piece: piece[:-1])
        else:
            segment, pieces, cut = key, self.by_length.get(len(key), ()), (lambda piece: piece)
        empty = frozenset()
        out: set[int] = set()
        for piece, items in pieces:
            if all(t == g or t in self.partners.get(g, empty) for t, g in zip(segment, cut(piece))):
                out.update(items)
        return tuple(sorted(out))


def substituted(device: kostra.Device, partners: dict[str, frozenset[str]]) -> kostra.Device:
    out = copy.copy(device)
    out.by_piece = [SubstitutedIndex(t, partners) for t in device.readings]
    return out


def alphabet_of(device: kostra.Device, targets: list, partners: dict[str, frozenset[str]]) -> list[str]:
    """The units a null table relabels among: the device's pieces, the targets and the true table's own units (so a
    device that writes few units, or nothing, still leaves room for the whole graph)."""
    found = {u for t in device.readings for r in t if r for p in r for u in p}
    found |= {u for target in targets for w in target for a in fp.alternatives(w) for u in a}
    found |= set(partners)
    return sorted(found)


def slips(sk: kostra.Skeleton, n: int) -> tuple[int, ...]:
    """The setting offsets of a slipped turn: one place either way; under vword / char also the step either way."""
    out = {1 % n, -1 % n}
    if sk.turn != "line":
        out |= {sk.step % n, -sk.step % n}
    out.discard(0)
    return tuple(sorted(out))


def group_ends(device: kostra.Device, variant: kostra.Variant, entry: int, step_in_word: int, length: int, budget: int, offsets: tuple[int, ...], first: bool) -> frozenset:
    """
    Key-free: every (offset, errors spent) at the end of a group of `length` letters whose first letter stands at
    `entry`, when the group splits into pieces any item writes there. A wrong piece is such a piece already; a
    left-out piece and a slipped turn (not before the first letter of the inscription) cost an error each.
    """
    core, n_core, n = variant.core, len(variant.core), device.n_settings
    empty = device.sk.empty
    out: set = set()
    seen: set = set()

    def go(p: int, j: int, off: int, used: int) -> None:
        if (p, j, off, used) in seen:
            return
        seen.add((p, j, off, used))
        if j == length:
            if p == n_core:
                out.add((off, used))
            return
        s = (entry + j * step_in_word + off) % n
        index = device.by_piece[s]
        for size in range(min(device.longest, n_core - p), 0, -1):
            if index.get(kostra.piece_key(core, p, size, variant)):
                go(p + size, j + 1, off, used)
        if empty and device.silent[s]:
            go(p, j + 1, off, used)
        if used < budget:
            go(p, j + 1, off, used + 1)
            if not (first and j == 0):
                for d in offsets:
                    go(p, j, (off + d) % n, used + 1)

    go(0, 0, 0, 0)
    return frozenset(out)


def feasible(device: kostra.Device, starts: list[int], step_in_word: int, lengths: list[int], options, budget: int, offsets: tuple[int, ...], cache: dict) -> bool:
    """Whether the groups chain key-free with at most `budget` errors (group_ends, the offset carried on)."""
    n = device.n_settings
    states = {(0, 0)}
    for g, (opts, entry, length) in enumerate(zip(options, starts, lengths)):
        reached = set()
        for off, used in states:
            at = (entry + off) % n
            key = (opts, at, step_in_word, length, budget - used, offsets, g == 0)
            if key not in cache:
                cache[key] = frozenset().union(*(group_ends(device, v, at, step_in_word, length, budget - used, offsets, g == 0) for v in opts))
            reached |= {((off + d) % n, used + u) for d, u in cache[key]}
        if not reached:
            return False
        states = reached
    return True


def composes(device: kostra.Device, sk: kostra.Skeleton, s0: int, reading: tuple[str, ...], options, cache: dict, errors: int) -> str:
    """'yes' (a key exists with at most `errors` errors of the scribe), 'no', or 'open' (the search ran out of NODES)."""
    n = device.n_settings
    lengths = [len(w) for w in reading]
    starts = ki.entries(sk, s0, lengths, n)
    step_in_word = sk.step if sk.turn == "char" else 0
    offsets = slips(sk, n) if errors else ()
    if not feasible(device, starts, step_in_word, lengths, options, errors, offsets, cache):
        return "no"
    return key_search(device, sk, starts, step_in_word, reading, options, errors, offsets)


def key_search(device: kostra.Device, sk: kostra.Skeleton, starts: list[int], step_in_word: int, reading: tuple[str, ...], options, errors: int, offsets: tuple[int, ...]) -> str:
    """
    kostra_inscription.key_search with the errors of the scribe: at every letter the pieces of its own item first
    (the letter's item set narrowed), then, while errors are left, a wrong piece (any item writing the stretch,
    the set kept), a left-out piece (the set kept) and a slipped turn (the offset carried on). A step is taken only
    when the rest of the inscription can still be split key-free with the errors left (finishes, memoized), so the
    error branches die at once where the pieces do not fit. Unknown letters (kostra_inscription_variants.UNKNOWN)
    stay out of the matching.
    """
    n = device.n_settings
    budget = [NODES]
    everything = frozenset(range(device.n_items))
    silent = [frozenset(x) for x in device.silent]
    unknown = kv.UNKNOWN
    empty = sk.empty

    def search(cores: tuple) -> bool | None:
        memo: dict = {}

        def finishes(g: int, p: int, j: int, off: int, left: int) -> bool:
            state = (g, p, j, off, left)
            if state in memo:
                return memo[state]
            memo[state] = False
            if g == len(reading):
                memo[state] = True
                return True
            core, variant = cores[g].core, cores[g]
            if j == len(reading[g]):
                memo[state] = p == len(core) and finishes(g + 1, 0, 0, off, left)
                return memo[state]
            s = (starts[g] + j * step_in_word + off) % n
            index = device.by_piece[s]
            ok = any(index.get(kostra.piece_key(core, p, size, variant)) and finishes(g, p + size, j + 1, off, left) for size in range(min(device.longest, len(core) - p), 0, -1))
            ok = ok or (empty and bool(silent[s]) and finishes(g, p, j + 1, off, left))
            if not ok and left:
                ok = finishes(g, p, j + 1, off, left - 1) or (not (g == 0 and j == 0) and any(finishes(g, p, j, (off + d) % n, left - 1) for d in offsets))
            memo[state] = ok
            return ok

        def go(g: int, p: int, j: int, domains: dict, off: int, used: int) -> bool | None:
            budget[0] -= 1
            if budget[0] < 0:
                return None
            if g == len(reading):
                return ki.distinct_items({k: v for k, v in domains.items() if k not in unknown})
            word, variant = reading[g], cores[g]
            if j == len(word):
                return go(g + 1, 0, 0, domains, off, used) if p == len(variant.core) else False
            s = (starts[g] + j * step_in_word + off) % n
            letter = word[j]
            domain = domains.get(letter, everything)
            index = device.by_piece[s]
            left = errors - used
            moves = []
            wrong = []
            for size in range(min(device.longest, len(variant.core) - p), 0, -1):
                writers = index.get(kostra.piece_key(variant.core, p, size, variant), ())
                if not writers:
                    continue
                if (found := domain.intersection(writers)) and finishes(g, p + size, j + 1, off, left):
                    moves.append((size, frozenset(found), 0))
                if left and finishes(g, p + size, j + 1, off, left - 1):
                    wrong.append((size, domain, 1))
            if empty and (found := domain & silent[s]) and finishes(g, p, j + 1, off, left):
                moves.append((0, found, 0))
            if left:
                moves += wrong
                if finishes(g, p, j + 1, off, left - 1):
                    moves.append((0, domain, 1))
            undecided = False
            for size, narrowed, cost in moves:
                result = go(g, p + size, j + 1, domains | {letter: narrowed}, off, used + cost)
                if result:
                    return True
                undecided |= result is None
            if left and not (g == 0 and j == 0):
                for d in offsets:
                    if not finishes(g, p, j, (off + d) % n, left - 1):
                        continue
                    result = go(g, p, j, domains, (off + d) % n, used + 1)
                    if result:
                        return True
                    undecided |= result is None
            return None if undecided else False

        if not finishes(0, 0, 0, 0, errors):
            return False
        return go(0, 0, 0, {}, 0, 0)

    undecided = False
    for cores in itertools.product(*options):
        result = search(cores)
        if result:
            return "yes"
        undecided |= result is None
    return "open" if undecided else "no"


def count_hits(device: kostra.Device, sk: kostra.Skeleton, targets: list[list[kostra.Word]], errors: int) -> list[Counter]:
    """Per target: pattern -> number of start settings under which it composes ('open' and 'impossible' apart)."""
    out = []
    tables = kostra.seam_tables(sk.pf, sk.rs)
    for target in targets:
        options = [kostra.variants(target, g, sk, tables) for g in range(len(target))]
        hits: Counter = Counter()
        if not all(options):
            out.append(hits)
            continue
        cache: dict = {}
        for reading in ki.readings():
            if not kv.fits(device, sk, reading):
                hits["impossible"] += 1
                continue
            for s0 in range(device.n_settings):
                result = composes(device, sk, s0, reading, options, cache, errors)
                if result == "yes":
                    hits["/".join(reading)] += 1
                elif result == "open":
                    hits["open"] += 1
        out.append(hits)
    return out


def composing(hits) -> int:
    return sum(v for h in hits for r, v in h.items() if r not in ("open", "impossible"))


def opened(hits) -> int:
    return sum(h.get("open", 0) for h in hits)


def parse_args() -> tuple[argparse.Namespace, str, bool]:
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--mode", choices=("words", "merged"), default="words")
    p.add_argument("--errors", type=int, default=ERRORS)
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--every", type=int, default=1)
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--part", default="1/1", help="i/n: every n-th configuration from the i-th (a job of the pool)")
    mine, rest = p.parse_known_args()
    if mine.write_jobs:
        return mine, "", True
    sys.argv = [sys.argv[0], *rest]
    return mine, mine.mode, False


def main() -> None:
    mine, mode, write = parse_args()
    if write:
        write_jobs()
        return
    if mine.errors < 0:
        raise ValueError(f"--errors {mine.errors}: at least 0")
    table = kv.install("main", mode)
    ki.FAMILY = FAMILY
    args = ki.parse_args()
    if args.job == "kostra_p4_local":
        args.job = f"{FAMILY}_local"
    if not args.job.startswith(FAMILY):
        raise ValueError(f"job {args.job}: {OLD_FAMILY} and older names hold checkpoints of the glyph alphabet; this run writes {FAMILY}_* only")
    pairs = mark_pairs()
    print(f"== floor 4 in the units of the canon, dictated readings, substitution table, at most {mine.errors} error(s) of the scribe: mode {mode}: {sum(map(len, table.values()))} readings in {len(table)} patterns", flush=True)
    print(f"   targets: {' | '.join(' '.join(' '.join(w) for w in ki.target_words(t, {})) for t in ki.TARGETS.values())}", flush=True)
    print(f"   pairs ({len(pairs)}): {' '.join('-'.join(sorted(p)) for p in sorted(pairs, key=sorted))}", flush=True)
    ki.lamac.install_stop()
    part, parts = (int(x) for x in mine.part.split("/"))
    if not 1 <= part <= parts:
        raise ValueError(f"--part {mine.part}: i/n with 1 <= i <= n")
    run(args, mine.every, mine.limit, pairs, mine.errors, part, parts)


def run(args: argparse.Namespace, every: int, limit: int, pairs, errors: int, part: int = 1, parts: int = 1) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    state.setdefault("configs", {})
    state["errors"] = errors
    base = kostra.from_args(args)
    print(f"== device {base.device_name}, turns {' '.join(args.turns)}; {len(ki.readings())} patterns x {len(ki.TARGETS)} targets, {NULL_TABLES} null tables per configuration", flush=True)
    if "control" not in state:
        p1.status(args, FAMILY, 0, 1, "configurations (controls)", time.time(), 0)
        state["control"] = [control(base, turn, variant, pairs, planted, errors) for turn in args.turns for variant in kostra.seam_variants() for planted in sorted({0, min(errors, 1)})]
        p1.save(args, state, False, started_at)
    for c in state["control"]:
        if c["found"] is None:
            print(f"   control {c['planted']}: {c['why']}", flush=True)
        else:
            print(f"   control: planted {c['planted']} start {c['start']} reading {c['reading']} target {c['target']} ({c['replaced']} replaced, error {c['error'] or 'none'}): {'FOUND' if c['found'] else 'MISSED'}", flush=True)
    print(f"   controls found {sum(bool(c['found']) for c in state['control'])}, missed {sum(c['found'] is False for c in state['control'])}, no plant {sum(c['found'] is None for c in state['control'])}", flush=True)
    if args.check:
        p1.save(args, state, True, started_at, force=True)
        return

    configs = list(ki.configurations(base, args.turns, args.max_steps))[part - 1 :: parts][::every]
    if limit:
        configs = configs[:limit]
    print(f"   configurations {len(configs)} (part {part}/{parts})", flush=True)
    if configs and not any(device.writing for _, device in configs):
        print(f"   {base.device_name} writes nothing at any setting (emit {base.emit} of ring {base.out}): every configuration is impossible", flush=True)
    run_started, done_here = time.time(), 0
    for sk, device in configs:
        if sk.name in state["configs"]:
            continue
        state["configs"][sk.name] = measure(sk, device, pairs, errors)
        record = state["configs"][sk.name]
        book = composing(record["manuscript"])
        if book > max(record["null_tables"]):
            print(f"   {sk.name}: manuscript {[composing([h]) for h in record['manuscript']]} composing (pattern x start), null tables {record['null_tables']}", flush=True)
        done_here += 1
        ki.p2_status(args, len(configs), len(state["configs"]), run_started, done_here)
        p1.save(args, state, False, started_at)
        if ki.lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            sys.exit(ki.lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)
    elapsed = time.time() - run_started
    print(f"   tempo: {done_here} configurations in {elapsed:.1f} s = {done_here / max(elapsed, 1e-9):.2f} conf/s", flush=True)
    print_summary(state)


def measure(sk: kostra.Skeleton, device: kostra.Device, pairs, errors: int) -> dict:
    """The manuscript's table and NULL_TABLES relabelled tables on one configuration."""
    fold = kostra.fold_of(sk.pf, sk.rs)
    targets = [ki.target_words(t, fold) for t in ki.TARGETS.values()]
    partners = partners_of(pairs, fold)
    manuscript = count_hits(substituted(device, partners), sk, targets, errors)
    alphabet = alphabet_of(device, targets, partners)
    nulls, nulls_open = [], []
    for seed in range(1, NULL_TABLES + 1):
        rng = random.Random(p1.hash_seed(f"{device.sk.device_name}/{sk.pf}/{sk.rs}/{seed}"))
        hits = count_hits(substituted(device, random_table(partners, alphabet, rng)), sk, targets, errors)
        nulls.append(composing(hits))
        nulls_open.append(opened(hits))
    return {"manuscript": [dict(h) for h in manuscript], "null_tables": nulls, "null_open": nulls_open}


def target_length() -> int:
    return max(sum(len(w) for w in ki.target_words(t, {})) for t in ki.TARGETS.values())


def control(base: kostra.Skeleton, turn: str, variant: tuple[str, str, float], pairs, planted_errors: int, errors: int) -> dict:
    """
    A planted composing configuration of the inscription's length (CONTROL_LENGTH x the target's units, every
    group at least one unit), units replaced by the table, with `planted_errors` (0 or 1) errors of the scribe of
    a random kind, must be found with the true table and `errors` allowed.
    """
    rng = random.Random(p1.hash_seed(FAMILY + base.device_name + turn + str(variant) + str(planted_errors)))
    plant = plant_inscription(base, turn, variant, pairs, planted_errors, rng)
    if "why" in plant:
        return {"planted": f"{base.device_name} {turn} {variant}", "found": None, "why": plant["why"]}
    sk, device, partners = plant["sk"], plant["device"], plant["partners"]
    tables = kostra.seam_tables(sk.pf, sk.rs)
    options = [kostra.variants(plant["target"], g, sk, tables) for g in range(len(plant["target"]))]
    found = composes(substituted(device, partners), sk, plant["start"], plant["reading"], options, {}, errors) == "yes"
    return {
        "planted": sk.name,
        "start": plant["start"],
        "reading": "/".join(plant["reading"]),
        "target": " ".join(".".join(w) for w in plant["target"]),
        "replaced": plant["replaced"],
        "error": plant["error"],
        "found": found,
    }


def plant_inscription(base: kostra.Skeleton, turn: str, variant: tuple[str, str, float], pairs, planted_errors: int, rng: random.Random, empty: bool = True) -> dict:
    """A random inscription of a random configuration of the branch (see control); 'why' when none can be made."""
    seam, mode, prob = variant
    want = target_length()
    lo, hi = CONTROL_LENGTH[0] * want, CONTROL_LENGTH[1] * want
    branch = replace(base, turn=turn, empty=empty)
    device = kostra.Device(branch)
    n = device.n_settings
    possible = [r for r in ki.readings() if kv.fits(device, branch, r)]
    if not possible:
        return {"why": f"impossible: {len(device.writing)} writing items"}
    partners = partners_of(pairs, kostra.fold_of(branch.pf, branch.rs))
    longest = 0
    for _ in range(CONTROL_DRAWS):
        k = rng.choice(list(kostra.steps(device)))
        sk = replace(branch, step=k, seam=seam, seam_mode=mode, seam_prob=prob)
        reading = rng.choice(possible)
        letters = sorted({c for c in "".join(reading) if c not in kv.UNKNOWN})
        items = list(device.writing)
        rng.shuffle(items)
        key = dict(zip(letters, items))
        key |= {c: rng.choice(items) for c in sorted(set("".join(reading)) & set(kv.UNKNOWN))}
        s0 = rng.randrange(n)
        starts = ki.entries(sk, s0, [len(w) for w in reading], n)
        step_in_word = k if turn == "char" else 0
        places = [(g, j) for g, w in enumerate(reading) for j in range(len(w))]
        kind = rng.choice(ERROR_KINDS) if planted_errors else None
        at = rng.randrange(1 if kind == "slip" else 0, len(places)) if kind else -1
        slip = rng.choice(slips(sk, n)) if kind == "slip" else 0
        words, replaced, off, ok = [], 0, 0, True
        for g, (word, entry) in enumerate(zip(reading, starts)):
            out = []
            for j, letter in enumerate(word):
                here = places.index((g, j))
                if here == at and kind == "slip":
                    off = slip
                s = (entry + j * step_in_word + off) % n
                piece = device.tables[s][key[letter]] or ()
                if here == at and kind == "left_out":
                    if not piece:
                        ok = False
                    piece = ()
                elif here == at and kind == "wrong":
                    others = sorted({p for p in device.tables[s] if p and p != piece})
                    if not others:
                        ok = False
                        break
                    piece = rng.choice(others)
                for u in piece:
                    if u in partners and rng.random() < REPLACE_PROB:
                        u = rng.choice(sorted(partners[u]))
                        replaced += 1
                    out.append(u)
            words.append(tuple(out))
        length = sum(map(len, words))
        longest = max(longest, length)
        if not ok or not all(words) or not lo <= length <= hi:
            continue
        target = kostra.apply_seam(words, sk, kostra.seam_tables(sk.pf, sk.rs), rng)
        return {"sk": sk, "device": device, "partners": partners, "start": s0, "reading": reading, "target": target, "replaced": replaced, "error": f"{kind} at letter {at}" + (f" by {slip}" if kind == "slip" else "") if kind else ""}
    return {"why": f"no plant of {lo:.0f}-{hi:.0f} units in {CONTROL_DRAWS} draws (longest {longest})"}


def print_summary(state: dict) -> None:
    rows = state["configs"]
    book = [composing(r["manuscript"]) for r in rows.values()]
    nulls = [r["null_tables"] for r in rows.values()]
    above = [(b, name) for b, n, name in zip(book, nulls, rows) if b > max(n)]
    print(f"\n== summary: configurations {len(rows)}, errors allowed {state.get('errors')}", flush=True)
    print(f"   composing on the manuscript's table: {sum(b > 0 for b in book)} configurations, {sum(book)} (pattern x start); open {sum(opened(r['manuscript']) for r in rows.values())}", flush=True)
    for seed in range(NULL_TABLES):
        print(f"   null table {seed + 1}: {sum(n[seed] > 0 for n in nulls)} configurations, {sum(n[seed] for n in nulls)} (pattern x start)", flush=True)
    print(f"   the manuscript above every null table: {len(above)} configurations", flush=True)
    for b, name in sorted(above, reverse=True)[: ki.SHOW]:
        print(f"   {name}: {b}, nulls {rows[name]['null_tables']}", flush=True)


def write_jobs() -> None:
    """The check row, then device x mode x turn, cut into parts of at most PART_SECONDS at SECONDS per configuration."""
    rows = [f"{FAMILY}: --job {FAMILY}_check --mode words --ring 2 --cut 23 --family copy --out 4 --emit whole --check"]
    hours = 0.0
    n_configs = {v: configurations_per_turn(v) for v in kostra.device_variants()}
    for mode in ("words", "merged"):
        for turn in kostra.TURNS:
            for v, n in n_configs.items():
                parts = max(1, -(-round(n * SECONDS[mode]) // PART_SECONDS))
                hours += n * SECONDS[mode] / 3600
                for part in range(1, parts + 1):
                    suffix = f"_{mode}_{turn}" + (f"_p{part}of{parts}" if parts > 1 else "")
                    rows.append(p1.device_row(FAMILY, v, f"--mode {mode} --turns {turn} --part {part}/{parts}", suffix))
    JOBS.write_text(
        f"# kostra_inscription_subst.py (kostra_p4c, units of the canon, at most {ERRORS} error of the scribe): the control first, then device x mode x turn in parts of at most {PART_SECONDS // 60} min; about {hours:,.0f} core-h at the slowest tempo of the check\n"
        + "\n".join(rows)
        + "\n"
    )
    print(f"{len(rows)} job rows into {JOBS}, about {hours:,.0f} core-h")


def configurations_per_turn(v: tuple) -> int:
    """The configurations of one device and one turn (kostra_inscription.configurations: empty, pf, rs, seams, steps)."""
    device = kostra.Device(kostra.Skeleton(*v[:5], reach=v[5], read=v[6]))
    return (1 + bool(device.always)) * len(kostra.SENT_PF) * len(kostra.SENT_RS) * len(kostra.seam_variants()) * len(kostra.steps(device))

if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
