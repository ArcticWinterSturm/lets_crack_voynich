"""
Floor 4 with RemoteFox's dictated readings (kostra_inscription_variants.py, set main: 1 920 readings in 41
patterns, words and merged) and a substitution table after the wheel (RemoteFox, 17 Oct 2026): on the Voynich
output of the wheel every glyph may be replaced by its partner from the marks of rings 1 and 3, or kept, each
occurrence on its own. The key still maps a Latin letter to an item of the wheel; nothing is replaced on the
Latin side.

Pairs     the groups of marks of rings 1 and 3 (f57v_mark_readings.RING1 / RING3) in the alphabet of the pieces: a
          group of single-glyph marks gives every pair of them ([o d], [l m], [f o], [s y], [a r], [v r], [o k],
          [l o]; [d o l] gives d-o, o-l, d-l), a mark of two glyphs is a pair of its own ([yf], [vo], and v-s,
          a-r of [vs ar]); single marks ([sh], [k], [x], [172]) give none. 12 pairs, both directions; folded by pf
          and rs, a pair folded into one glyph dropped.
Alphabet  the pieces' and the targets' (fingerprints.piece_glyphs: ch -> e e, sh one glyph, a run of i one i,
          aiin = a i n): the pair a-r replaces the a alone, the i n after it stay.
Order     the wheel writes, the table replaces, the seam rule then reads the written text (kostra.variants as in
          floor 4).
Search    exact CSP as floor 4: kostra's index of pieces per setting is replaced by one that answers a stretch of
          the target with the items whose piece matches it glyph by glyph (target glyph = the piece's glyph or
          one of its partners); the open first / last glyph of the seam stays open. No variants of the target
          are spelled out.
Nulls     on every configuration, NULL_TABLES tables of random pairs: the graph of the true table with its glyphs
          relabelled at random among the glyphs the device's pieces and the targets use (same number of pairs,
          same degrees, `o` keeps a partner set of the same size on some other glyph). A finding is a
          configuration the manuscript's table composes more often than every null table.
Control   per turn x seam variant: a random pattern enciphered by a random configuration with a random key, every
          glyph with partners replaced by a random partner with probability 1/2, then the seam rule; the search
          with the true table must find it.

Queue     `kostra_p4s: --job NAME --mode words|merged --ring R --cut C --family F --out O --emit E` (one device
          per job); rows: --write-jobs (data/kostra_p4s_jobs.txt), the check row first.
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
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import fingerprints as fp  # noqa: E402
import f57v_mark_readings as marks  # noqa: E402
import kostra_inscription as ki  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
import kostra_inscription_variants as kv  # noqa: E402

FAMILY = "kostra_p4s"
NULL_TABLES = 3
REPLACE_PROB = 0.5
JOBS = ki.DATA / "kostra_p4s_jobs.txt"


def mark_pairs() -> frozenset[frozenset[str]]:
    """The unfolded pairs of the marks of rings 1 and 3 (see the module)."""
    out = set()
    for written in (marks.RING1, marks.RING3):
        for group in re.findall(r"\[([^\]]*)\]", written):
            tokens = [fp.piece_glyphs(t) for t in group.split() if not any(c.isdigit() for c in t)]
            sets = [tuple(t[0] for t in tokens)] if len(tokens) > 1 and all(len(t) == 1 for t in tokens) else [t for t in tokens if len(t) == 2]
            for glyphs in sets:
                out.update(frozenset(p) for p in itertools.combinations(glyphs, 2) if p[0] != p[1])
    return frozenset(out)


def partners_of(pairs, fold: dict[str, str]) -> dict[str, frozenset[str]]:
    """Glyph -> the glyphs it may be replaced by (folded, both directions)."""
    out: dict[str, set[str]] = {}
    for pair in pairs:
        a, b = (fold.get(g, g) for g in sorted(pair))
        if a != b:
            out.setdefault(a, set()).add(b)
            out.setdefault(b, set()).add(a)
    return {g: frozenset(p) for g, p in out.items()}


def random_table(partners: dict[str, frozenset[str]], alphabet: list[str], rng: random.Random) -> dict[str, frozenset[str]]:
    """The same graph with its glyphs relabelled at random among the alphabet."""
    glyphs = sorted(partners)
    image = dict(zip(glyphs, rng.sample(alphabet, len(glyphs))))
    return {image[g]: frozenset(image[p] for p in ps) for g, ps in partners.items()}


class SubstitutedIndex(dict):
    """kostra.index_pieces of one setting answered up to the table: a key matches a piece glyph by glyph when the
    target glyph is the piece's glyph or one of its partners; answers are cached in the dict itself."""

    def __init__(self, table: list, partners: dict[str, frozenset[str]]):
        super().__init__()
        self.partners = partners
        self.by_length: dict[int, list[tuple[tuple, tuple[int, ...]]]] = {}
        grouped: dict[tuple, list[int]] = {}
        for item, piece in enumerate(table):
            if piece is not None:
                grouped.setdefault(piece, []).append(item)
        for piece, items in grouped.items():
            self.by_length.setdefault(len(piece), []).append((piece, tuple(items)))

    def get(self, key, default=None):
        found = dict.get(self, key)
        if found is None:
            found = self[key] = self.lookup(key)
        return found or default

    def lookup(self, key) -> tuple[int, ...]:
        if len(key) == 2 and isinstance(key[1], tuple):
            side, segment = key
            pieces = self.by_length.get(len(segment) + 1, ())
            cut = (lambda piece: piece[1:]) if side == "first" else (lambda piece: piece[:-1])
        else:
            segment, pieces, cut = key, self.by_length.get(len(key), ()), (lambda piece: piece)
        empty = frozenset()
        out: list[int] = []
        for piece, items in pieces:
            if all(t == g or t in self.partners.get(g, empty) for t, g in zip(segment, cut(piece))):
                out.extend(items)
        return tuple(sorted(out))


def substituted(device: kostra.Device, partners: dict[str, frozenset[str]]) -> kostra.Device:
    out = copy.copy(device)
    out.by_piece = [SubstitutedIndex(t, partners) for t in device.tables]
    return out


def alphabet_of(device: kostra.Device, targets: list) -> list[str]:
    glyphs = {g for t in device.tables for p in t if p for g in p}
    glyphs |= {g for target in targets for w in target for g in w}
    return sorted(glyphs)


def composing(hits) -> int:
    return sum(v for h in hits for r, v in h.items() if r not in ("open", "impossible"))


def parse_args() -> tuple[argparse.Namespace, str, bool]:
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--mode", choices=("words", "merged"), default="words")
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--every", type=int, default=1)
    p.add_argument("--limit", type=int, default=0)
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
    table = kv.install("main", mode)
    ki.FAMILY = FAMILY
    args = ki.parse_args()
    if args.job == "kostra_p4_local":
        args.job = f"{FAMILY}_local"
    pairs = mark_pairs()
    print(f"== floor 4 with dictated readings and the substitution table: mode {mode}: {sum(map(len, table.values()))} readings in {len(table)} patterns", flush=True)
    print(f"   pairs ({len(pairs)}): {' '.join('-'.join(sorted(p)) for p in sorted(pairs, key=sorted))}", flush=True)
    ki.lamac.install_stop()
    run(args, mine.every, mine.limit, pairs)


def run(args: argparse.Namespace, every: int, limit: int, pairs) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    state.setdefault("configs", {})
    base = kostra.from_args(args)
    print(f"== device {base.device_name}; {len(ki.readings())} patterns x {len(ki.TARGETS)} targets, {NULL_TABLES} null tables per configuration", flush=True)
    if "control" not in state:
        p1.status(args, FAMILY, 0, 1, "configurations (controls)", time.time(), 0)
        state["control"] = [control(base, turn, variant, pairs) for turn in args.turns for variant in kostra.seam_variants()]
        p1.save(args, state, False, started_at)
    for c in state["control"]:
        if c["found"] is None:
            print(f"   control {c['planted']}: {c['why']}", flush=True)
        else:
            print(f"   control: planted {c['planted']} start {c['start']} reading {c['reading']} target {c['target']} ({c['replaced']} replaced): {'FOUND' if c['found'] else 'MISSED'}", flush=True)
    print(f"   controls found {sum(bool(c['found']) for c in state['control'])}, missed {sum(c['found'] is False for c in state['control'])}, no plant {sum(c['found'] is None for c in state['control'])}", flush=True)
    if args.check:
        p1.save(args, state, True, started_at, force=True)
        return

    configs = list(ki.configurations(base, args.turns, args.max_steps))[::every]
    if limit:
        configs = configs[:limit]
    print(f"   configurations {len(configs)}", flush=True)
    run_started, done_here = time.time(), 0
    for sk, device in configs:
        if sk.name in state["configs"]:
            continue
        fold = kostra.fold_of(sk.pf, sk.rs)
        targets = [ki.target_words(t, fold) for t in ki.TARGETS.values()]
        partners = partners_of(pairs, fold)
        manuscript = ki.count_hits(substituted(device, partners), sk, targets, False)
        alphabet = alphabet_of(device, targets)
        nulls = []
        for seed in range(1, NULL_TABLES + 1):
            rng = random.Random(p1.hash_seed(f"{device.sk.device_name}/{sk.pf}/{sk.rs}/{seed}"))
            nulls.append(composing(ki.count_hits(substituted(device, random_table(partners, alphabet, rng)), sk, targets, False)))
        record = {"manuscript": [dict(h) for h in manuscript], "null_tables": nulls}
        book = composing(manuscript)
        if book > max(nulls):
            print(f"   {sk.name}: manuscript {[composing([h]) for h in manuscript]} composing (pattern x start), null tables {nulls}", flush=True)
        state["configs"][sk.name] = record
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


def control(base: kostra.Skeleton, turn: str, variant: tuple[str, str, float], pairs) -> dict:
    """A planted composing configuration, glyphs replaced by the table, must be found with the true table."""
    rng = random.Random(p1.hash_seed(FAMILY + base.device_name + turn + str(variant)))
    seam, mode, prob = variant
    for _ in range(50):
        branch = replace(base, turn=turn, empty=True)
        device = kostra.Device(branch)
        k = rng.choice(list(kostra.steps(device)))
        sk = replace(branch, step=k, seam=seam, seam_mode=mode, seam_prob=prob)
        possible = [r for r in ki.readings() if ki.fits(device, sk, r)]
        if not possible:
            return {"planted": f"{base.device_name} {turn} {variant}", "found": None, "why": f"impossible: {len(device.writing)} writing items"}
        reading = rng.choice(possible)
        letters = sorted(set("".join(reading)))
        items = list(device.writing)
        rng.shuffle(items)
        key = dict(zip(letters, items))
        s0 = rng.randrange(device.n_settings)
        starts = ki.entries(sk, s0, [len(w) for w in reading], device.n_settings)
        step_in_word = k if turn == "char" else 0
        partners = partners_of(pairs, kostra.fold_of(sk.pf, sk.rs))
        words, replaced = [], 0
        for word, entry in zip(reading, starts):
            glyphs = []
            for j, letter in enumerate(word):
                for g in device.tables[(entry + j * step_in_word) % device.n_settings][key[letter]] or ():
                    if g in partners and rng.random() < REPLACE_PROB:
                        g = rng.choice(sorted(partners[g]))
                        replaced += 1
                    glyphs.append(g)
            words.append(tuple(glyphs))
        if not all(words):
            continue
        tables = kostra.seam_tables(sk.pf, sk.rs)
        target = kostra.apply_seam(words, sk, tables, rng)
        options = [kostra.variants(target, g, sk, tables) for g in range(len(target))]
        found = ki.composes(substituted(device, partners), sk, s0, reading, options, {}) == "yes"
        return {"planted": sk.name, "start": s0, "reading": "/".join(reading), "target": " ".join("".join(w) for w in target), "replaced": replaced, "found": found}
    return {"planted": f"{base.device_name} {turn} {variant}", "found": None, "why": "no plant writes every word in 50 draws"}


def print_summary(state: dict) -> None:
    rows = state["configs"]
    book = [composing(r["manuscript"]) for r in rows.values()]
    nulls = [r["null_tables"] for r in rows.values()]
    above = [(b, name) for b, n, name in zip(book, nulls, rows) if b > max(n)]
    print(f"\n== summary: configurations {len(rows)}", flush=True)
    print(f"   composing on the manuscript's table: {sum(b > 0 for b in book)} configurations, {sum(book)} (pattern x start)", flush=True)
    for seed in range(NULL_TABLES):
        print(f"   null table {seed + 1}: {sum(n[seed] > 0 for n in nulls)} configurations, {sum(n[seed] for n in nulls)} (pattern x start)", flush=True)
    print(f"   the manuscript above every null table: {len(above)} configurations", flush=True)
    for b, name in sorted(above, reverse=True)[: ki.SHOW]:
        print(f"   {name}: {b}, nulls {rows[name]['null_tables']}", flush=True)


def write_jobs() -> None:
    rows = [f"{FAMILY}: --job {FAMILY}_check --mode words --ring 2 --cut 23 --family copy --out 4 --emit whole --check"]
    for mode in ("words", "merged"):
        rows += [p1.device_row(FAMILY, v, f"--mode {mode}", f"_{mode}") for v in kostra.device_variants()]
    JOBS.write_text("# kostra_inscription_subst.py: the control first, then device x (words, merged)\n" + "\n".join(rows) + "\n")
    print(f"{len(rows)} job rows into {JOBS}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
