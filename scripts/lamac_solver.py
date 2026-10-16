"""
The annealed rungs of the reverse solver's ladder (reverzni_solver.py --ladder) as queue shards (RemoteFox, 16 Oct
2026, 05:20: the expensive rungs run distributed, top priority). One shard = one cut variant (--cuts 23, 23+12,
23+34, as the sieve), one bench order (--bench ete|eet|tee), one recipe list (--programs), one rung (--rung 3a|3b)
and one annealing seed (--seed). A shard anneals its rung with one budget and seed on four texts: the manuscript,
the null words, the null rings and a planted control, so every shard stands on its own and the shards compare.

Texts      as the ladder: hands 2+3, language B, careful cut, free variants merged, the bench gallows ckh / cph
           expanded per --bench in the manuscript, the nulls, the plant and every wheel piece. The null words
           (words shuffled across lines), the null rings' wheel (lamac_sito.shuffled_wheel) and the planted text
           come from a fixed --data-seed (7, as the ladder): the seeds of one combination anneal the same texts.
Turns      cut 2/3 = 17 turns; with a second cut, 17 x 17 = 289 turn pairs (index = clicks at the second cut * 17
           + clicks at 2/3). The words of a line share one turn (pair): the sieve turns the device once per line.
           A word's turn mask is a row of 64-bit lanes (1 lane for 17 turns, 5 for 289).
Wheel      Wheel.move and Wheel.emit as tables over (position, clicks at the one cut the step crosses), so every
           branch (start ring, path, emit) is evaluated at all turns at once; the texts are exactly Wheel.branch's.
Pool       the recipes of the list merged by the texts they write that can stand INSIDE a word of the texts
           (substrings of the words), per turn and start item: recipes equal there decompose every word alike.
           A recipe writing no such text is left out.
Recipe     a table row's turn masks over the words of a text are decomposed on demand from the merged recipe's
           texts (its representative, as Wheel.run writes them) and kept in a cache of RECIPE_CACHE_MB.
Guide      the annealer's guided move (a recipe that explains a word of a failing line) draws from a uniform
           sample of at most GUIDE_SAMPLE recipes per word, found by one pass of big-int decomposition over a
           uniform sample of at most GUIDE_RECIPES merged recipes (all of them when fewer; the second list
           explains about 200 words per recipe, all pairs would take gigabytes and the pass an hour with two
           cuts). The unguided move draws from every merged recipe.
Rung 3a    a table of <= 10 recipes, one per WORD, the turn shared along the line; annealed as the ladder
           (objective: lines with a reading, then the median of readings, then the mean best-turn share).
Rung 3b    3a plus a rewrite table of <= 10 rows applied to the word first, annealed jointly (as the ladder).
Plant      600 words of Old French enciphered with a planted table of 10 recipes of the list, one drawn per word,
           the k-th line of a paragraph at turn 7 + k at 2/3 (and 3 + k at the second cut); for 3b then rewritten
           by the inverse of a planted rewrite table (the ladder's). The control HOLDS when the planted table (and
           rows) keep the true turn in every planted line; the annealer's own result on the plant is recorded.
Decision   reverzni_solver.separated(): the manuscript's annealed table is SEPARATED when it differs from both
           nulls in the same direction (>= 2x in the share of lines with a reading, the larger covering >= 20
           lines, or >= 2x in the median, both > 0).
Checkpoint {"records": [one per text], "finished", "done": {}, "decision", ...}; a stopped shard keeps the texts
           annealed so far and anneals the rest after a restart (the pool is built again).

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_solver.py --cuts 23 --bench ete --programs wheel_programs_list.jsonl --rung 3a --seed 0 --checkpoint checkpoints/solver_c23_ete_v1_3a_s0.json
"""

from __future__ import annotations

import sys
import json
import time
import random
import hashlib
import resource
import argparse
import itertools
import numpy as np
from pathlib import Path
from scipy import sparse
from collections import Counter
from collections import OrderedDict
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_sito  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import wheel_programs as wp  # noqa: E402
import reverzni_solver as rs  # noqa: E402
from lamac_queue import solver_list_tag  # noqa: E402

RECORD_VERSION = 1
TEXTS = ("manuscript", "null words", "null rings", "plant")
CUT_NAMES = {"23": "23", "23+12": "23+12", "23-12": "23+12", "23+34": "23+34", "23-34": "23+34"}
NT = kolo.TURNS
BLOCK_BITS = 1 << 18
TABLE_ROWS = 10
PLANT_WORDS = 600
TICK_EVERY = 50
GUIDE_SAMPLE = 256
GUIDE_RECIPES = 120_000
RECIPE_CACHE_MB = 128
TEXTS_CACHE = 512
SEAM_END = ("c", "s", "i", "ck", "ct", "cp", "cf")
SEAM_START = ("h", "i", "kh", "th", "ph", "fh")
NONE = -1

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    args = parse_args()
    rs.bench = args.bench
    shard = Shard(args)
    lamac.install_stop()
    print(f"solver {args.rung} · {shard.label} · steps {shard.steps} per text · data seed {args.data_seed}", flush=True)
    if len(shard.records) < len(TEXTS):
        try:
            run(args, shard)
        except Stopped:
            shard.save(False)
            print("   stopped on request, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
    shard.finish()


def run(args, shard: Shard) -> None:
    """Build the texts and pools, then anneal every text the checkpoint does not have yet."""
    shard.status(0, "preparing")
    t = time.time()
    prepared = prepare(args, shard)
    shard.prepare_seconds = round(time.time() - t, 1)
    plant = prepared.plant
    print(f"  planted: {len(plant.lines)} lines, {sum(len(x) for x in plant.lines)} words; table {', '.join(str(prepared.listing.program(k)) for k in plant.table)}" + (f"; rewritten by the inverse of {'; '.join(rs.describe_rule(r) for r in plant.rules)}" if plant.rules else ""), flush=True)
    print(f"  prepared in {shard.prepare_seconds:.0f} s", flush=True)

    for k, name in enumerate(TEXTS):
        if shard.has(name):
            continue
        pool, guide, lines = prepared.texts[name]
        search = TableSearch(pool, guide, lines)
        t = time.time()
        extra = planted_check(search, plant, pool) if name == "plant" else {}
        found = search.anneal(shard.steps, random.Random(args.seed), args.rung == "3b", lambda step, k=k, name=name: shard.tick(k, name, step))
        record = shard.record(name, search, found, pool, round(time.time() - t, 1)) | extra
        shard.add(record)
        print(f"  {name:<11} {describe_record(record)} ({record['seconds']:.0f} s, peak memory {peak_mb()} MB)", flush=True)
        for line in record["table"]:
            print(f"      recipe  {line}", flush=True)
        for line in record["rewrite"]:
            print(f"      rewrite {line}", flush=True)
        if name == "plant":
            print(f"      planted table keeps the true turn in {extra['planted_true_lines']} of {extra['planted_lines']} lines: control {'HOLDS' if extra['plant_holds'] else 'FAILS'}; planted score {extra['planted_score']}", flush=True)


def prepare(args, shard: Shard) -> Prepared:
    """The four texts, the pools of the wheel and of the null rings, and the guides of their words."""
    wheel = wp.Wheel(kolo.load_rings())
    null_wheel = lamac_sito.shuffled_wheel(wheel, random.Random(args.data_seed + 4))
    lines = rs.manuscript_lines()
    if args.lines and args.lines < len(lines):
        lines = random.Random(args.data_seed).sample(lines, args.lines)
    null_words = rs.shuffled_words(lines, random.Random(args.data_seed + 1))
    listing = Listing.read(lamac_sito.programs_file(args.programs), args.list_size, random.Random(args.data_seed + 2))
    plant = planted_text(wheel, listing, args.cuts, args.rung == "3b", args.data_seed)
    book = sorted({w for line in lines for w in line})
    universe = sorted({*book, *(w for x in plant.lines for w in x), *(w for x in plant.source for w in x)})
    print(f"  manuscript {len(lines)} lines, {sum(len(x) for x in lines)} words, {len(book)} distinct; recipes {listing.size} of {args.programs or 'the default list'}", flush=True)

    real = timed("recipe pool, wheel", lambda: Pool(wheel, listing, args.cuts, universe, lambda: shard.status(0, "pool, wheel")))
    null = timed("recipe pool, null rings", lambda: Pool(null_wheel, listing, args.cuts, book, lambda: shard.status(0, "pool, null rings")))
    guide_real = timed("guide, wheel", lambda: guide_of(real, universe, args.data_seed, lambda: shard.status(0, "guide, wheel")))
    guide_null = timed("guide, null rings", lambda: guide_of(null, book, args.data_seed, lambda: shard.status(0, "guide, null rings")))
    print(f"  wheel texts {real.branch_seconds:.0f} s + {null.branch_seconds:.0f} s, recipes merged {real.collect_seconds:.0f} s + {null.collect_seconds:.0f} s", flush=True)
    print(f"  recipes merged: {real.n_q} (wheel), {null.n_q} (null rings); {real.n_turns} turns; (word, recipe) pairs that explain {guide_real.pairs} / {guide_null.pairs} among {guide_real.searched} / {guide_null.searched} recipes searched for the guide", flush=True)
    texts = {"manuscript": (real, guide_real, lines), "null words": (real, guide_real, null_words), "null rings": (null, guide_null, lines), "plant": (real, guide_real, plant.lines)}
    return Prepared(texts, plant, listing)


def timed(what: str, make):
    t = time.time()
    out = make()
    print(f"  [{what}: {time.time() - t:.0f} s, peak memory {peak_mb()} MB]", flush=True)
    return out


def peak_mb() -> int:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024


def check_stop() -> None:
    if lamac.stop_requested():
        raise Stopped


def second_cut(cuts: str) -> tuple[int, int] | None:
    found = lamac_sito.CUTS[cuts]
    return found[1] if len(found) > 1 else None


def turn_dict(t: int, o: int, second: tuple[int, int] | None) -> dict[tuple[int, int], int]:
    return {(2, 3): t, second: o} if second else {(2, 3): t}


def planted_text(wheel: wp.Wheel, listing: Listing, cuts: str, rewritten: bool, seed: int) -> Planted:
    """
    Old French enciphered with a planted table of 10 recipes of the list, one drawn per word, every word's
    pieces by Wheel.run at the line's turn (the k-th line of a paragraph turns 7 + k at 2/3, 3 + k at the second
    cut); for 3b the cipher is then rewritten by the inverse of the ladder's planted rewrite table.
    """
    rng = random.Random(seed + 10)
    plain = lamac_sito.plain_words(lamac_sito.Language("ofr", "medieval"), PLANT_WORDS, rng)
    keys = rs.planted_keys(wheel, plain, rng)
    table = rng.sample(range(listing.size), min(TABLE_ROWS, listing.size))
    programs = [listing.program(k) for k in table]
    second = second_cut(cuts)
    lines, turns, at = [], [], 0
    for paragraph in rs.encipher_shape(len(plain)):
        for k, size in enumerate(paragraph):
            t, o = (7 + k) % NT, ((3 + k) % NT if second else 0)
            turn = turn_dict(t, o, second)
            words = []
            for word in plain[at : at + size]:
                program = rng.choice(programs)
                glyphs: Word = ()
                for letter in word:
                    item = keys[program.start].get(letter)
                    piece = wheel.run(program, item, turn) if item is not None else None
                    if piece:
                        glyphs += rs.merged_glyphs(piece)
                if glyphs:
                    words.append(glyphs)
            at += size
            if words:
                lines.append(words)
                turns.append(o * NT + t)
    if not rewritten:
        return Planted(lines, turns, table, (), lines)

    glyphs = Counter(g for line in lines for w in line for g in w if g not in ("o", "y"))
    a, b, c, d = [g for g, _ in glyphs.most_common(4)]
    rules = (("glyph", a, b), ("glyph", b, a), ("glyph", c, d), ("glyph", d, c), ("reverse", "word", ""), ("beginning", ("o",), ("y",)), ("beginning", ("y",), ("o",)))
    encode = (("beginning", ("o",), ("y",)), ("beginning", ("y",), ("o",)))
    swaps = (("glyph", a, b), ("glyph", b, a), ("glyph", c, d), ("glyph", d, c))
    out = [[rs.rewrite(rs.rewrite(rs.rewrite(w, encode), (("reverse", "word", ""),)), swaps) for w in line] for line in lines]
    return Planted(out, turns, table, rules, lines)


def planted_check(search: TableSearch, plant: Planted, pool: Pool) -> dict:
    """The planted table (and rewrite rows) on the planted text: in how many lines the true turn survives."""
    table = [int(pool.of_listed[k]) for k in plant.table if pool.of_listed[k] >= 0]
    W = search.word_masks(table, plant.rules)
    lm = np.bitwise_and.reduceat(W[search.tok], search.starts, axis=0)
    kept = sum(int(lm[i, t // 64]) >> (t % 64) & 1 for i, t in enumerate(plant.turns))
    return {"planted_lines": len(plant.lines), "planted_true_lines": kept, "plant_holds": kept == len(plant.lines), "planted_score": list(search.score(W)), "planted_table": [str(pool.listing.program(k)) for k in plant.table], "planted_rewrite": [rs.describe_rule(r) for r in plant.rules]}


def guide_of(pool: Pool, words: list[Word], seed: int, tick) -> Guide:
    """
    For every word, a uniform sample of at most GUIDE_SAMPLE merged recipes that write it at some turn (priority
    sampling: a random key per pair, the smallest keys kept), among at most GUIDE_RECIPES merged recipes drawn
    uniformly: per block of recipes one big-int bit set per piece (bit = recipe in the block * turns + turn),
    reverzni_solver.decompose over the glyphs of the word.
    """
    rng = np.random.default_rng(seed)
    n_turns = pool.n_turns
    per_block = max(1, BLOCK_BITS // n_turns)
    chosen = np.arange(pool.n_q) if pool.n_q <= GUIDE_RECIPES else np.sort(rng.choice(pool.n_q, GUIDE_RECIPES, replace=False))
    longest = max((len(w) for w in pool.wanted), default=1)
    sample = [np.zeros(0, dtype=np.int32) for _ in words]
    keys = [np.zeros(0) for _ in words]
    counts = np.zeros(len(words), dtype=np.int64)
    for at in range(0, len(chosen), per_block):
        check_stop()
        tick()
        block = chosen[at : at + per_block]
        nbits = len(block) * n_turns
        ints = pool.block_ints(block)
        full = (1 << nbits) - 1
        for k, w in enumerate(words):
            x = rs.decompose(w, ints, longest, full)
            if not x:
                continue

            q = block[np.unique(rs.bits_of(x, nbits) // n_turns)].astype(np.int32)
            counts[k] += len(q)
            both_q = np.concatenate([sample[k], q])
            both_keys = np.concatenate([keys[k], rng.random(len(q))])
            if len(both_q) > GUIDE_SAMPLE:
                keep = np.argpartition(both_keys, GUIDE_SAMPLE)[:GUIDE_SAMPLE]
                both_q, both_keys = both_q[keep], both_keys[keep]
            sample[k], keys[k] = both_q, both_keys
    return Guide({w: k for k, w in enumerate(words)}, sample, counts, len(chosen))


def describe_record(r: dict) -> str:
    return f"annealed: lines with >= 1 reading {r['share']:.1%}, median {r['median']:g}, words explained {r['words_ok']:.1%}, bins " + " ".join(f"{b} {r['bins'][b]:.1%}" for b in rs.BINS) + f"; score {r['score'][0]} lines, median {r['score'][1]:g}, best-turn share {r['score'][2]:.3f}"


def readings_of(record: dict) -> rs.Readings:
    return rs.Readings(share=record["share"], median=record["median"], bins=record["bins"], words_ok=record["words_ok"])


def decision_of(records: dict[str, dict]) -> dict:
    """reverzni_solver.separated() of the manuscript against both nulls, with the rule in words."""
    book = records["manuscript"]
    n_lines = book["lines"]
    a = rs.separated(readings_of(book), readings_of(records["null words"]), n_lines)
    b = rs.separated(readings_of(book), readings_of(records["null rings"]), n_lines)
    word = {1: "above", -1: "below", 0: "alike"}
    apart = bool(a and a == b)
    return {
        "vs_null_words": word[a],
        "vs_null_rings": word[b],
        "separated": apart,
        "text": f"vs null words: {word[a]}, vs null rings: {word[b]} -> " + ("SEPARATED from both nulls" if apart else "not separated from both"),
    }


def minutes_left(steps_done: int, steps_total: int, seconds: float) -> str:
    """Minutes left at the annealing rate of this run, `?` before the first steps."""
    if not steps_done:
        return "?"
    return f"{(steps_total - steps_done) * seconds / steps_done / 60:.0f}"


def lanes_of(x: int, lanes: int) -> np.ndarray:
    return np.frombuffer(x.to_bytes(lanes * 8, "little"), dtype=np.uint64)


def int_of_lanes(row: np.ndarray) -> int:
    return int.from_bytes(np.ascontiguousarray(row, dtype=np.uint64).tobytes(), "little")


def lanes_of_many(xs: list[int], lanes: int) -> np.ndarray:
    """Turn masks (Python ints) as rows of 64-bit lanes."""
    if lanes == 1:
        return np.array(xs, dtype=np.uint64).reshape(len(xs), 1)
    low = (1 << 64) - 1
    return np.array([[(x >> (64 * lane)) & low for lane in range(lanes)] for x in xs], dtype=np.uint64).reshape(len(xs), lanes)


def scalar(score: tuple[int, float, float], n_turns: int) -> float:
    """Lines with a reading first, then the median (< one line), then the consistency (< half a median step)."""
    ok, median, consistency = score
    return ok + median / (n_turns + 1) + consistency / (2 * (n_turns + 1))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cuts", choices=tuple(CUT_NAMES), default="23", help="the device variant (as the sieve): 23, 23+12 or 23+34 (23-12, 23-34 as in job names)")
    p.add_argument("--bench", choices=tuple(rs.BENCHES), default="ete", help="bench gallows ckh / cph: e + gallows + e in this order, or one glyph")
    p.add_argument("--programs", default=None, help="the recipe list, a path or a file name (lamac_sito.programs_file: beside VOYNICH_PROGRAMS, data/, else the store)")
    p.add_argument("--rung", choices=("3a", "3b"), default="3a")
    p.add_argument("--seed", type=int, default=0, help="the annealing seed (the texts come from --data-seed)")
    p.add_argument("--data-seed", type=int, default=7, help="null words, null rings, the plant and the guide's sample (7 = the ladder's)")
    p.add_argument("--steps", type=int, default=6000, help="annealing steps per text, rung 3a")
    p.add_argument("--steps-3b", type=int, default=3000, help="annealing steps per text, rung 3b")
    p.add_argument("--lines", type=int, default=0, help="random subsample of manuscript lines (0 = all)")
    p.add_argument("--list-size", type=int, default=0, help="random subsample of the recipe list (0 = all; tests)")
    p.add_argument("--tag", default=None, help="appended to the job name, nothing else")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    args = p.parse_args()
    args.cuts = CUT_NAMES[args.cuts]
    return args


class Stopped(Exception):
    """SIGTERM arrived: save what is annealed and leave with lamac.STOPPED."""


class Shard:
    """The checkpoint and the status of one shard."""

    def __init__(self, args):
        self.args = args
        self.steps = args.steps_3b if args.rung == "3b" else args.steps
        self.list = solver_list_tag(args.programs)
        self.label = f"c{args.cuts.replace('+', '-')} {args.bench} {self.list} s{args.seed}"
        self.started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
        self.run_started = time.time()
        self.anneal_seconds = 0.0
        self.anneal_steps = 0
        self.prepare_seconds = None
        self.records: list[dict] = []
        if args.checkpoint:
            lamac.pull_checkpoint(args.checkpoint)
            lamac.yield_to_holder(args.checkpoint, self.started_at)
            if args.checkpoint.exists():
                self.records = [r for r in json.loads(args.checkpoint.read_text()).get("records", []) if r.get("v") == RECORD_VERSION]
        self.step_started = time.time()

    def has(self, name: str) -> bool:
        return any(r["text"] == name for r in self.records)

    def record(self, name: str, search: TableSearch, found: Found, pool: Pool, seconds: float) -> dict:
        counts = search.line_counts(found.W)
        readings = rs.summary(counts.tolist(), search.words_ok(found.W))
        a = self.args
        return {
            "v": RECORD_VERSION,
            "text": name,
            "rung": a.rung,
            "cuts": a.cuts,
            "bench": a.bench,
            "list": self.list,
            "seed": a.seed,
            "data_seed": a.data_seed,
            "steps": self.steps,
            "turns": pool.n_turns,
            "lines": len(search.sizes),
            "words": len(search.tok),
            "share": readings.share,
            "median": readings.median,
            "bins": readings.bins,
            "words_ok": readings.words_ok,
            "score": list(found.score),
            "table": [str(pool.program(q)) for q in found.table],
            "rewrite": [rs.describe_rule(r) for r in found.rules],
            "rewrite_rows": [list(r) for r in found.rules],
            "recipes": pool.n_q,
            "seconds": seconds,
        }

    def add(self, record: dict) -> None:
        self.records.append(record)
        self.anneal_seconds += record["seconds"]
        self.anneal_steps += self.steps
        self.save(False)

    def tick(self, k: int, name: str, step: int) -> None:
        """Every TICK_EVERY annealing steps: a stop request ends the shard, the status goes out (throttled)."""
        check_stop()
        if step == 0:
            self.step_started = time.time()
        done = self.anneal_steps + step
        seconds = self.anneal_seconds + time.time() - self.step_started
        total = self.steps * len(TEXTS)
        self.status(k + 1, name, 100 * done / total, minutes_left(done, total, seconds), done / max(1e-9, seconds))

    def status(self, k: int, phase: str, pct: float = 0.0, left: str = "?", speed: float = 0.0, force: bool = False) -> None:
        """The head line the overview parses (lamac_prehled.PROGRESS), the shard in words, what it means so far."""
        if not self.args.checkpoint:
            return
        now = time.time()
        stem = self.args.checkpoint.stem
        head = f"{stem} @{lamac.machine_name()}  solver {k}/{len(TEXTS)} {phase}  {pct:.0f}%  {speed:,.2f} tahů/s  zbývá {left}{'' if left == '?' else ' min'}  běží {(now - self.run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        words = f"solver {self.args.rung} · {self.label} · {pct:.0f} % · zbývá {left if left == '?' else left + 'm'}"
        lamac.put_status(stem, f"{head}\n{words}\nco to znamená: {self.meaning()}\n", self.args.status_dir, force=force)

    def meaning(self) -> str:
        done = {r["text"]: r for r in self.records}
        parts = [f"{n} {done[n]['share']:.1%} / {done[n]['median']:g}" for n in TEXTS if n in done]
        if all(n in done for n in TEXTS[:3]):
            parts.append(decision_of(done)["text"])
        if "plant" in done:
            parts.append("plant " + ("HOLDS" if done["plant"].get("plant_holds") else "FAILS"))
        return "; ".join(parts) or "nothing annealed yet"

    def finish(self) -> None:
        done = {r["text"]: r for r in self.records}
        decision = decision_of(done)
        for r in self.records:
            r["decision"] = decision
        print("\nDecision rule (fixed before the run): the manuscript's annealed table is SEPARATED when it differs from BOTH nulls in the same direction, by >= 2x in the share of lines with >= 1 reading (the larger share covering >= 20 lines) or by >= 2x in the median (both > 0).", flush=True)
        print(f"DECISION {self.args.rung} {self.label}: {decision['text']}; plant control {'HOLDS' if done['plant'].get('plant_holds') else 'FAILS'}", flush=True)
        self.save(True, decision)
        self.status(len(TEXTS), "done", 100.0, "0", force=True)
        print(f"runtime {time.time() - self.run_started:.0f} s, peak memory {peak_mb()} MB", flush=True)

    def save(self, finished: bool, decision: dict | None = None) -> None:
        path = self.args.checkpoint
        if not path:
            return
        lamac.yield_to_holder(path, self.started_at)
        state = {"records": self.records, "finished": finished, "done": {}, "rung": self.args.rung, "label": self.label, "prepare_seconds": self.prepare_seconds, "decision": decision}
        data = json.dumps(state, ensure_ascii=False).encode()
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(data)
        tmp.replace(path)
        lamac.push_checkpoint_bytes(path.stem, data, force=True)


@dataclass
class Listing:
    """The recipe list as indices of its branches (start ring, path, emit): one or two per recipe, cat or or."""

    branches: list[tuple[int, tuple[str, ...], str]]
    first: np.ndarray
    second: np.ndarray
    either: np.ndarray

    @classmethod
    def read(cls, path: Path, size: int, rng: random.Random) -> Listing:
        keep = None
        if size:
            with path.open() as f:
                n = sum(1 for _ in f)
            if size < n:
                keep = set(rng.sample(range(n), size))
        index: dict[tuple, int] = {}
        first, second, either = [], [], []
        with path.open() as f:
            for k, line in enumerate(f):
                if keep is not None and k not in keep:
                    continue
                d = json.loads(line)
                first.append(index.setdefault((d["start"], tuple(d["path1"]), d["emit1"]), len(index)))
                second.append(index.setdefault((d["start"], tuple(d["path2"]), d["emit2"]), len(index)) if d.get("path2") is not None else -1)
                either.append(d.get("join", "cat") == "or")
        return cls(list(index), np.array(first, dtype=np.int32), np.array(second, dtype=np.int32), np.array(either, dtype=bool))

    @property
    def size(self) -> int:
        return len(self.first)

    def program(self, k: int) -> wp.Program:
        start, path1, emit1 = self.branches[self.first[k]]
        if self.second[k] < 0:
            return wp.Program(start, path1, emit1)
        _, path2, emit2 = self.branches[self.second[k]]
        return wp.Program(start, path1, emit1, path2, emit2, "or" if self.either[k] else "cat")


class Pool:
    """
    The recipes of a listing on one wheel and cut variant, merged by the wanted texts (substrings of the words to
    explain) they write per turn and start item. Texts are raw ids (Wheel strings, int16 per turn and item).
    """

    def __init__(self, wheel: wp.Wheel, listing: Listing, cuts: str, words: list[Word], tick):
        self.listing = listing
        self.n_turns = NT * NT if second_cut(cuts) else NT
        self.lanes = (self.n_turns + 63) // 64
        t = time.time()
        self.tables = WheelTables(wheel, second_cut(cuts))
        self.branch_ids = []
        for k, key in enumerate(listing.branches):
            if k % 100 == 0:
                check_stop()
                tick()
            self.branch_ids.append(self.tables.branch(*key))
        self.raw = self.tables.raw
        self.branch_seconds = time.time() - t
        self.merged = [rs.merged_glyphs(r) for r in self.raw]
        self.wanted = sorted(rs.substrings(words))
        self.wid = {w: k for k, w in enumerate(self.wanted)}
        self.wid_of = np.array([self.wid.get(m, -1) for m in self.merged] + [-1], dtype=np.int64)
        self.seam_end = np.array([r.endswith(SEAM_END) for r in self.raw] + [False])
        self.seam_start = np.array([r.startswith(SEAM_START) for r in self.raw] + [False])
        self.cat_keys, self.cat_values = concat_table(self.wanted, self.wid)
        self.joined: dict[tuple[int, int], Word] = {}
        self.texts_cache: OrderedDict[int, tuple[dict[Word, int], int]] = OrderedDict()
        t = time.time()
        self.representative, self.of_listed = self.collect(tick)
        self.collect_seconds = time.time() - t

    @property
    def n_q(self) -> int:
        return len(self.representative)

    def program(self, q: int) -> wp.Program:
        return self.listing.program(int(self.representative[q]))

    def collect(self, tick) -> tuple[np.ndarray, np.ndarray]:
        """Every recipe of the listing merged by its wanted cells: the representative of every merged recipe, and the
        merged recipe of every listed one (-1: writes no wanted text). Cells are built again where needed."""
        seen: dict[bytes, int] = {}
        representative = []
        of_listed = np.full(self.listing.size, -1, dtype=np.int32)
        for k in range(self.listing.size):
            if k % 2000 == 0:
                check_stop()
                tick()
            cells = self.cells(k)
            if not len(cells):
                continue

            key = hashlib.blake2b(cells.tobytes(), digest_size=16).digest()
            q = seen.get(key)
            if q is None:
                q = seen[key] = len(representative)
                representative.append(k)
            of_listed[k] = q
        return np.array(representative, dtype=np.int64), of_listed

    def cells(self, k: int) -> np.ndarray:
        """Sorted wanted text id * turns + turn of every text the k-th recipe of the listing writes."""
        R = self.row(k)
        tt, ii = np.nonzero(R >= 0)
        return np.unique(R[tt, ii] * self.n_turns + tt)

    def row(self, k: int) -> np.ndarray:
        """Wanted text id (-1 none or not wanted) per turn and start item of the k-th recipe of the listing."""
        b1 = self.branch_ids[self.listing.first[k]]
        s = self.listing.second[k]
        if s < 0:
            return self.wid_of[b1]
        b2 = self.branch_ids[s]
        if self.listing.either[k]:
            return self.wid_of[np.where(b1 >= 0, b1, b2)]

        out = np.full(b1.shape, -1, dtype=np.int64)
        both = (b1 >= 0) & (b2 >= 0)
        seam = both & self.seam_end[b1] & self.seam_start[b2]
        plain = both & ~seam
        if plain.any() and len(self.cat_keys):
            w1, w2 = self.wid_of[b1[plain]], self.wid_of[b2[plain]]
            key = w1 * len(self.wanted) + w2
            j = np.searchsorted(self.cat_keys, key).clip(max=len(self.cat_keys) - 1)
            out[plain] = np.where((w1 >= 0) & (w2 >= 0) & (self.cat_keys[j] == key), self.cat_values[j], -1)
        if seam.any():
            rr, cc = np.nonzero(seam)
            out[rr, cc] = [self.wid.get(self.join(int(b1[r, c]), int(b2[r, c])), -1) for r, c in zip(rr, cc)]
        return out

    def join(self, a: int, b: int) -> Word:
        """Two raw texts written one after the other, merged as one string (Wheel.run joins before the glyphs)."""
        key = (a, b)
        if key not in self.joined:
            self.joined[key] = rs.merged_glyphs(self.raw[a] + self.raw[b])
        return self.joined[key]

    def block_ints(self, block: np.ndarray) -> dict[Word, int]:
        """Wanted text -> big int of its cells among the merged recipes of `block` (bit = place in block * turns + turn)."""
        found = [(self.cells(int(self.representative[q])), d) for d, q in enumerate(block)]
        w = np.concatenate([c // self.n_turns for c, _ in found])
        bits = np.concatenate([d * self.n_turns + c % self.n_turns for c, d in found])
        order = np.argsort(w, kind="stable")
        w, bits = w[order], bits[order]
        nbytes = (len(block) * self.n_turns + 7) // 8
        bounds = np.flatnonzero(np.r_[True, w[1:] != w[:-1], True]) if len(w) else np.zeros(1, dtype=np.int64)
        ints = {}
        for s, e in itertools.pairwise(bounds):
            buf = np.zeros(nbytes, dtype=np.uint8)
            part = bits[s:e]
            np.bitwise_or.at(buf, part >> 3, (1 << (part & 7)).astype(np.uint8))
            ints[self.wanted[w[s]]] = int.from_bytes(buf.tobytes(), "little")
        return ints

    def texts_of(self, q: int) -> tuple[dict[Word, int], int]:
        """Every text (wanted or not) merged recipe q's representative writes -> its turn mask, and the longest."""
        if q in self.texts_cache:
            self.texts_cache.move_to_end(q)
            return self.texts_cache[q]

        k = int(self.representative[q])
        b1 = self.branch_ids[self.listing.first[k]].astype(np.int64)
        s = self.listing.second[k]
        turns = np.broadcast_to(np.arange(self.n_turns)[:, None], b1.shape)
        joined = s >= 0 and not self.listing.either[k]
        if joined:
            b2 = self.branch_ids[s].astype(np.int64)
            ok = (b1 >= 0) & (b2 >= 0)
            keys = b1[ok] * len(self.raw) + b2[ok]
        else:
            ids = b1 if s < 0 else np.where(b1 >= 0, b1, self.branch_ids[s])
            ok = ids >= 0
            keys = ids[ok]
        distinct, inverse = np.unique(keys, return_inverse=True)
        present = np.zeros((len(distinct), self.n_turns), dtype=bool)
        present[inverse, turns[ok]] = True
        masks: dict[Word, int] = {}
        for key, row in zip(distinct.tolist(), np.packbits(present, axis=1, bitorder="little")):
            text = self.join(*divmod(key, len(self.raw))) if joined else self.merged[key]
            masks[text] = masks.get(text, 0) | int.from_bytes(row.tobytes(), "little")
        self.texts_cache[q] = (masks, max((len(p) for p in masks), default=1))
        if len(self.texts_cache) > TEXTS_CACHE:
            self.texts_cache.popitem(last=False)
        return self.texts_cache[q]


class WheelTables:
    """
    Wheel.move and Wheel.emit tabulated over (position, clicks at the cut the step crosses): a step crosses at most
    one cut (below / above / proj_* between neighbouring rings), so a branch is a few table lookups for every turn
    and start item at once. Clicks at a cut the device does not have are 0, as wheel_programs.cut_turn says.
    """

    def __init__(self, wheel: wp.Wheel, second: tuple[int, int] | None):
        self.wheel = wheel
        self.second = second
        self.n_turns = NT * NT if second else NT
        self.positions = [(r, i) for r in (1, 2, 3, 4) for i in range(len(wheel.rings[r]))]
        self.code = {p: k for k, p in enumerate(self.positions)}
        self.raw: list[str] = []
        self.raw_id: dict[str, int] = {}
        index = np.arange(self.n_turns)
        self.at_23 = (index % NT)[:, None]
        self.at_second = (index // NT)[:, None]
        self.moves = {name: self.tabulate(name, moving=True) for name in wp.MOVES}
        self.emits = {name: self.tabulate(name, moving=False) for name in wp.EMITS}

    def tabulate(self, name: str, moving: bool) -> tuple[np.ndarray, np.ndarray]:
        """[position (+ a row for nowhere), clicks] -> next position code (moving) or raw text id; and per position
        which clicks it reads: 0 none, 1 the cut 2/3, 2 the second cut."""
        nowhere = len(self.positions)
        table = np.full((nowhere + 1, NT), nowhere if moving else NONE, dtype=np.int32)
        reads = np.zeros(nowhere + 1, dtype=np.int8)
        for k, (r, i) in enumerate(self.positions):
            cut = crossed_cut(r, name)
            reads[k] = 1 if cut == (2, 3) else 2 if cut is not None and cut == self.second else 0
            for c in range(NT if reads[k] else 1):
                turn = {cut: c} if reads[k] else {}
                if moving:
                    found = self.wheel.move((r, i), name, turn)
                    table[k, c] = self.code[found] if found else nowhere
                else:
                    table[k, c] = self.intern(self.wheel.emit((r, i), name, turn))
            if not reads[k]:
                table[k, 1:] = table[k, 0]
        if len(self.raw) >= np.iinfo(np.int16).max:
            raise ValueError(f"{len(self.raw)} distinct wheel texts do not fit the int16 text ids")
        return table, reads

    def intern(self, piece: str | None) -> int:
        if piece is None:
            return NONE
        k = self.raw_id.get(piece)
        if k is None:
            k = self.raw_id[piece] = len(self.raw)
            self.raw.append(piece)
        return k

    def branch(self, start: int, path: tuple[str, ...], emit: str) -> np.ndarray:
        """Raw text id (-1 none) of Wheel.branch(start, item, path, emit, turn) per turn index and start item."""
        items = len(self.wheel.rings[start])
        pos = np.broadcast_to(np.array([self.code[(start, i)] for i in range(items)]), (self.n_turns, items))
        for name in path:
            pos = self.step(self.moves[name], pos)
        return self.step(self.emits[emit], pos).astype(np.int16)

    def step(self, tabulated: tuple[np.ndarray, np.ndarray], pos: np.ndarray) -> np.ndarray:
        table, reads = tabulated
        r = reads[pos]
        clicks = np.where(r == 1, self.at_23, np.where(r == 2, self.at_second, 0))
        return table[pos, clicks]


def crossed_cut(ring: int, name: str) -> tuple[int, int] | None:
    """The cut between neighbouring rings a move or an emit from `ring` reads its clicks at (wheel_programs.cut_turn)."""
    if name in ("below", "proj_below"):
        return (ring, ring + 1) if ring < 4 else None
    if name in ("above", "proj_above"):
        return (ring - 1, ring) if ring > 1 else None
    return None


def concat_table(wanted: list[Word], wid: dict[Word, int]) -> tuple[np.ndarray, np.ndarray]:
    """Sorted keys a * len(wanted) + b of every split of a wanted text into two wanted texts, and the text's id."""
    n = len(wanted)
    keys, values = [], []
    for s, w in enumerate(wanted):
        for p in range(1, len(w)):
            keys.append(wid[w[:p]] * n + wid[w[p:]])
            values.append(s)
    keys_a = np.array(keys, dtype=np.int64)
    order = np.argsort(keys_a)
    return keys_a[order], np.array(values, dtype=np.int64)[order]


class TableSearch:
    """Annealing of a table of <= 10 recipes (and, for 3b, <= 10 rewrite rows) on one text, as the ladder's."""

    def __init__(self, pool: Pool, guide: Guide, lines: list[Line]):
        self.pool = pool
        self.guide = guide
        self.words = sorted({w for line in lines for w in line})
        self.local = {w: k for k, w in enumerate(self.words)}
        self.tok = np.array([self.local[w] for line in lines for w in line], dtype=np.int64)
        self.sizes = np.array([len(line) for line in lines], dtype=np.int64)
        self.starts = np.r_[0, np.cumsum(self.sizes)[:-1]]
        if self.sizes.max() > np.iinfo(np.uint8).max:
            raise ValueError(f"a line of {self.sizes.max()} words overflows the uint8 counts of score()")
        self.incidence = sparse.csr_matrix((np.ones(len(self.tok), dtype=np.uint8), (np.repeat(np.arange(len(self.sizes)), self.sizes), np.arange(len(self.tok)))), shape=(len(self.sizes), len(self.tok)))
        self.vectors: OrderedDict[int, np.ndarray] = OrderedDict()
        self.vector_cap = max(16, RECIPE_CACHE_MB * 2**20 // max(1, len(self.words) * pool.lanes * 8))
        self.cache: dict[tuple[Word, int], int] = {}
        self.everything = (1 << pool.n_turns) - 1
        self.alphabet = sorted({g for w in self.words for g in w})
        self.beginnings = sorted({rs.word_parts.split(w)[0] for w in self.words})
        self.endings = sorted({rs.word_parts.split(w)[2] for w in self.words})

    def vector(self, q: int) -> np.ndarray:
        """Turn masks of every word of the text under merged recipe q (lanes), decomposed on demand and cached."""
        if q in self.vectors:
            self.vectors.move_to_end(q)
            return self.vectors[q]

        masks, longest = self.pool.texts_of(q)
        found = lanes_of_many([rs.decompose(w, masks, longest, self.everything) for w in self.words], self.pool.lanes)
        self.vectors[q] = found
        if len(self.vectors) > self.vector_cap:
            self.vectors.popitem(last=False)
        return found

    def word_masks(self, table: list[int], rules) -> np.ndarray:
        W = np.zeros((len(self.words), self.pool.lanes), dtype=np.uint64)
        for q in table:
            W |= self.vector(q)
        if rules:
            for k, w in enumerate(self.words):
                r = rs.rewrite(w, rules)
                if r != w:
                    W[k] = lanes_of(self.table_mask(r, table), self.pool.lanes)
        return W

    def table_mask(self, word: Word, table: list[int]) -> int:
        acc = 0
        for q in table:
            key = (word, q)
            if key not in self.cache:
                self.cache[key] = self.recipe_mask(word, q)
            acc |= self.cache[key]
        return acc

    def recipe_mask(self, word: Word, q: int) -> int:
        if not word:
            return 0
        k = self.local.get(word)
        if k is not None:
            return int_of_lanes(self.vector(q)[k])
        masks, longest = self.pool.texts_of(q)
        return rs.decompose(word, masks, longest, self.everything)

    def line_counts(self, W: np.ndarray) -> np.ndarray:
        lm = np.bitwise_and.reduceat(W[self.tok], self.starts, axis=0)
        return np.bitwise_count(lm).sum(axis=1, dtype=np.int64)

    def words_ok(self, W: np.ndarray) -> float:
        return float(np.count_nonzero(W[self.tok].any(axis=1))) / len(self.tok)

    def score(self, W: np.ndarray) -> tuple[int, float, float]:
        tm = W[self.tok]
        counts = np.bitwise_count(np.bitwise_and.reduceat(tm, self.starts, axis=0)).sum(axis=1, dtype=np.int64)
        bits = np.unpackbits(tm.view(np.uint8), axis=1, bitorder="little")[:, : self.pool.n_turns]
        per_turn = self.incidence @ bits
        consistency = float((per_turn.max(axis=1) / self.sizes).mean())
        return int(np.count_nonzero(counts)), float(np.median(counts)), consistency

    def anneal(self, steps: int, rng: random.Random, rewrite_rows: bool, tick) -> Found:
        n_turns = self.pool.n_turns
        table = rng.sample(range(self.pool.n_q), min(TABLE_ROWS, self.pool.n_q))
        rules: tuple = ()
        W = self.word_masks(table, rules)
        score = self.score(W)
        value = scalar(score, n_turns)
        best = Found(list(table), rules, score, W)
        for step in range(steps):
            if step % TICK_EVERY == 0:
                tick(step)
            temperature = 2.0 * (0.01 / 2.0) ** (step / max(1, steps - 1))
            if rewrite_rows and rng.random() < 0.5:
                new_table, new_rules = table, self.propose_rules(rules, rng)
            else:
                new_table, new_rules = self.propose_table(table, rules, W, rng), rules
            new_W = self.word_masks(new_table, new_rules)
            new_score = self.score(new_W)
            new_value = scalar(new_score, n_turns)
            if new_value >= value or rng.random() < pow(2.718281828, (new_value - value) / temperature):
                table, rules, W, score, value = new_table, new_rules, new_W, new_score, new_value
                if value > scalar(best.score, n_turns):
                    best = Found(list(table), rules, score, W)
            if len(self.cache) > 3_000_000:
                self.cache.clear()
        return best

    def propose_table(self, table: list[int], rules, W: np.ndarray, rng: random.Random) -> list[int]:
        """Swap a row (half the time for a recipe that explains a word of a failing line), add or remove one."""
        table = list(table)
        move = rng.random()
        if move < 0.15 and len(table) > 1:
            table.pop(rng.randrange(len(table)))
            return table
        q = self.guided_recipe(rules, W, rng) if rng.random() < 0.5 else None
        if q is None:
            q = rng.randrange(self.pool.n_q)
        if move < 0.3 and len(table) < TABLE_ROWS:
            table.append(q)
        else:
            table[rng.randrange(len(table))] = q
        return table

    def guided_recipe(self, rules, W: np.ndarray, rng: random.Random) -> int | None:
        failing = np.flatnonzero(~W[self.tok].any(axis=1))
        if not len(failing):
            return None
        word = rs.rewrite(self.words[self.tok[failing[rng.randrange(len(failing))]]], rules)
        k = self.guide.index.get(word)
        if k is None or not len(self.guide.sample[k]):
            return None
        return int(self.guide.sample[k][rng.randrange(len(self.guide.sample[k]))])

    def propose_rules(self, rules: tuple, rng: random.Random) -> tuple:
        rules = list(rules)
        move = rng.random()
        if move < 0.25 and rules:
            rules.pop(rng.randrange(len(rules)))
        elif move < 0.6 and len(rules) < TABLE_ROWS:
            rules.append(rs.random_rule(rng, self.alphabet, self.beginnings, self.endings))
        elif rules:
            rules[rng.randrange(len(rules))] = rs.random_rule(rng, self.alphabet, self.beginnings, self.endings)
        else:
            rules.append(rs.random_rule(rng, self.alphabet, self.beginnings, self.endings))
        return tuple(sorted(rules, key=lambda r: rs.RULE_ORDER[r[0]]))


@dataclass
class Planted:
    lines: list[Line]
    turns: list[int]
    table: list[int]
    rules: tuple
    source: list[Line]


@dataclass
class Prepared:
    texts: dict[str, tuple[Pool, Guide, list[Line]]]
    plant: Planted
    listing: Listing


@dataclass
class Found:
    table: list[int]
    rules: tuple
    score: tuple[int, float, float]
    W: np.ndarray


@dataclass(eq=False)
class Guide:
    """Per word of the universe: a uniform sample of the merged recipes that write it, how many of the searched do."""

    index: dict[Word, int]
    sample: list[np.ndarray]
    counts: np.ndarray
    searched: int

    @property
    def pairs(self) -> int:
        return int(self.counts.sum())


if __name__ == "__main__":
    main()
