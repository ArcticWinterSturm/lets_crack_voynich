"""
The Rosetta step of the Stateful Wheel on f66r (f66r_stateful_wheel.py) as queue shards: does the Latin `u en mue
clef` encipher to the inscription `otcheodaiin chty ykeeschem` / `ykeischem` under more configurations (program x
turning rule x start turn) on the wheel of f57v than on shuffled wheels or for random targets of the same lengths?
The analysis is f66r_stateful_wheel's (search, rules_for, Grid); this script adds what a queue job needs.

Shard   the programs of one input ring (2 or 4) and cut, every N-th from the K-th (--shard K --shards N), from a list
        enumerated once (--make-list, 20 min for ring 2 on the Pi) and fetched by lamac_sito.programs_file (data/,
        else voynich/programs/<name>.gz in the store).
Units   both input modes (merged letters, Latin words) x [each target x (the wheel, --null-wheels shuffled wheels),
        --null-targets random targets on the wheel]: 2 x 13 units, each saved to the checkpoint when done.
Nulls   inside the shard: the same program codes on lamac_sito.shuffled_wheel seeds 1..3, and random targets
        (f66r_stateful_wheel.random_target_groups, --seed 7) on the real wheel. The verdict sums the shards: the
        manuscript's count against the nulls' (never the bare count).
Merges  as f66r_stateful_wheel: the canon of the wheel's alphabet on the wheel, the targets and the nulls.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_f66r.py --make-list --ring 2
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_f66r.py --ring 2 --shard 0 --shards 625 --checkpoint checkpoints/f66r_k2_c23_0of625.json
Queue line: f66r_stateful: --ring 2 --shard K --shards 625
"""

from __future__ import annotations

import sys
import gzip
import json
import time
import random
import hashlib
import argparse
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_sito  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import wheel_programs as wp  # noqa: E402
import f66r_stateful_wheel as sw  # noqa: E402

RECORD_VERSION = 1
CHUNK = 10
HITS_KEPT = 200
MODES = ("merged", "words")


def main() -> None:
    args = parse_args()
    sw.SOLUTIONS_CAP = args.keys_cap
    if args.make_list:
        make_list(args)
        return

    lamac.install_stop()
    shard = Shard(args)
    print(f"f66r rosetta · {shard.label} · list {list_name(args)}", flush=True)
    if not shard.finished:
        try:
            run(args, shard)
        except Stopped:
            shard.save(False)
            print("   stopped on request, checkpoint saved", flush=True)
            sys.exit(lamac.STOPPED)
    shard.finish()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ring", type=int, choices=sw.INPUT_RINGS, required=True)
    p.add_argument("--cuts", default="23", choices=tuple(lamac_sito.CUTS))
    p.add_argument("--second-turn", type=int, default=0)
    p.add_argument("--max-moves", type=int, default=sw.MAX_MOVES)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--programs", default=None, help="the program list (a file name; default f66r_programs_<cut>_<ring>.jsonl)")
    p.add_argument("--limit", type=int, default=0, help="only the first N programs of the shard (tests)")
    p.add_argument("--mute", action="store_true")
    p.add_argument("--homophones", type=int, default=1, choices=(1, 2))
    p.add_argument("--null-wheels", type=int, default=3)
    p.add_argument("--null-targets", type=int, default=5)
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--keys-cap", type=int, default=sw.SOLUTIONS_CAP)
    p.add_argument("--tag", default=None, help="appended to the job name, nothing else")
    p.add_argument("--make-list", action="store_true", help="enumerate the program list of --ring and --cuts into data/ (and the store with --upload)")
    p.add_argument("--upload", action="store_true")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def list_name(args) -> str:
    if args.programs:
        return Path(args.programs).name
    second = f"_t{args.second_turn}" if args.cuts != "23" else ""
    return f"f66r_programs_c{args.cuts.replace('+', '-')}{second}_m{args.max_moves}_k{args.ring}.jsonl"


def make_list(args) -> None:
    """The distinct programs (path x emit) of the input ring in Grid.programs order, one JSON line each."""
    started = time.time()
    grid = sw.Grid(wp.Wheel(kolo.load_rings()), args.cuts, args.second_turn)
    codes = grid.programs(args.ring, args.max_moves)
    data = "".join(json.dumps({"path": list(path), "emit": emit}) + "\n" for path, emit in codes).encode()
    target = lamac_sito.DATA / list_name(args)
    target.write_bytes(data)
    sha = hashlib.sha256(data).hexdigest()
    print(f"{target.name}: {len(codes)} programs, {len(data):,} B, sha256 {sha}, {time.time() - started:.0f} s", flush=True)
    if args.upload:
        api = lamac.remote_store()
        api.kv_put_bytes(f"{lamac_sito.STORE_PROGRAMS}/{target.name}.gz", gzip.compress(data), "application/gzip")
        api.kv_put(f"{lamac_sito.STORE_PROGRAMS}/{target.stem}.meta", {"sha256": sha, "programs": len(codes), "ring": args.ring, "cuts": args.cuts, "second_turn": args.second_turn, "max_moves": args.max_moves})
        print(f"   uploaded to {lamac_sito.STORE_PROGRAMS}/{target.name}.gz", flush=True)


def read_codes(args) -> list[tuple[tuple[str, ...], str]]:
    path = lamac_sito.programs_file(args.programs or list_name(args))
    out = []
    with path.open() as f:
        for k, line in enumerate(f):
            if k % args.shards == args.shard:
                row = json.loads(line)
                out.append((tuple(row["path"]), row["emit"]))
    return out[: args.limit] if args.limit else out


class Stopped(Exception):
    """SIGTERM arrived: save the finished units and leave with lamac.STOPPED."""


def units(args) -> list[tuple[str, str, str, int]]:
    """(mode, label, target name or random index, null wheel 0 = the real wheel) in the order they run."""
    out = []
    for mode in MODES:
        for name in sw.TARGETS:
            out.append((mode, f"manuscript {name}", name, 0))
            out += [(mode, f"shuffled wheel {k} {name}", name, k) for k in range(1, args.null_wheels + 1)]
        out += [(mode, f"random target {k}", str(k), 0) for k in range(1, args.null_targets + 1)]
    return out


def run(args, shard: Shard) -> None:
    shard.status("preparing")
    started = time.time()
    codes = read_codes(args)
    wheel = wp.Wheel(kolo.load_rings())
    grids = [sw.Grid(wheel, args.cuts, args.second_turn)]
    grids += [sw.Grid(lamac_sito.shuffled_wheel(wheel, random.Random(seed)), args.cuts, args.second_turn) for seed in range(1, args.null_wheels + 1)]
    programs = [[g.program(args.ring, path, emit) for path, emit in codes] for g in grids]
    randoms = sw.random_target_groups(args.null_targets, random.Random(args.seed))
    shard.programs = len(codes)
    shard.prepare_seconds = round(time.time() - started, 1)
    print(f"   {len(codes)} programs of this shard, prepared in {shard.prepare_seconds:.0f} s", flush=True)

    for mode, label, target, null in shard.todo:
        rules = sw.rules_for(mode)
        groups = sw.target_groups(sw.TARGETS[target]) if target in sw.TARGETS else randoms[int(target) - 1]
        t = time.time()
        hits = []
        progs = programs[null]
        for i in range(0, len(progs), CHUNK):
            if lamac.stop_requested():
                raise Stopped
            hits += sw.search(grids[null], progs[i : i + CHUNK], rules, sw.LATIN, groups, mode, args)
            for prog in progs[i : i + CHUNK]:
                # Program._matches keeps a 68 x target table per target: kept over 26 units and 4 wheels the shard
                # grew ~0.5 MB/s and 4 GB machines killed it (16 Oct)
                prog._matches.clear()
            shard.tick(label, mode, (i + CHUNK) / max(len(progs), 1))
        shard.add(record(args, mode, label, groups, hits, len(progs) * len(rules) * sw.FULL_TURNS, time.time() - t))


def record(args, mode: str, label: str, groups, hits: list, configs: int, seconds: float) -> dict:
    keep = hits[:HITS_KEPT] if label.startswith("manuscript") else hits[:20]
    return {
        "v": RECORD_VERSION,
        "mode": mode,
        "label": label,
        "target": " ".join("".join(w) for w in groups),
        "ring": args.ring,
        "configs_tried": configs,
        "configs": len(hits),
        "programs": len({h.program.code for h in hits}),
        "rules": len({h.rule.name for h in hits}),
        "families": dict(Counter(h.rule.kind for h in hits)),
        "hits": [{"program": h.program.code, "rule": h.rule.name, "start": h.start, "keys": len(h.keys), "key": sw.format_key(h.keys[0])} for h in keep],
        "seconds": round(seconds, 1),
    }


class Shard:
    """The checkpoint and the status of one shard."""

    def __init__(self, args):
        self.args = args
        self.label = f"ring {args.ring} cut {args.cuts} shard {args.shard}/{args.shards}"
        self.started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
        self.run_started = time.time()
        self.prepare_seconds = None
        self.programs = None
        self.records: list[dict] = []
        if args.checkpoint:
            lamac.pull_checkpoint(args.checkpoint)
            lamac.yield_to_holder(args.checkpoint, self.started_at)
            if args.checkpoint.exists():
                self.records = [r for r in json.loads(args.checkpoint.read_text()).get("records", []) if r.get("v") == RECORD_VERSION]
        done = {(r["mode"], r["label"]) for r in self.records}
        self.all = units(args)
        self.todo = [u for u in self.all if (u[0], u[1]) not in done]
        self.finished = not self.todo
        self.unit_started = time.time()

    def add(self, rec: dict) -> None:
        self.records.append(rec)
        print(f"   {rec['mode']:<7} {rec['label']:<32} {rec['configs']:>6} configs {rec['programs']:>5} programs {rec['rules']:>4} rules  ({rec['seconds']:.0f} s)", flush=True)
        self.unit_started = time.time()
        self.save(False)

    def tick(self, label: str, mode: str, fraction: float) -> None:
        done = len(self.records) + min(fraction, 1.0)
        elapsed = sum(r["seconds"] for r in self.records) + time.time() - self.unit_started
        pct = 100 * done / len(self.all)
        left = f"{elapsed / done * (len(self.all) - done) / 60:.0f}" if done > 0.05 else "?"
        self.status(f"{mode} {label}", pct, left, done * 1000 / max(elapsed, 1e-9))

    def status(self, phase: str, pct: float = 0.0, left: str = "?", speed: float = 0.0, force: bool = False) -> None:
        """The head line the overview parses (lamac_prehled.PROGRESS), the shard in words, what it means so far."""
        if not self.args.checkpoint:
            return
        stem = self.args.checkpoint.stem
        k = len(self.records)
        head = f"{stem} @{lamac.machine_name()}  f66r {k}/{len(self.all)} {phase}  {pct:.0f}%  {speed:,.2f} tahů/s  zbývá {left}{'' if left == '?' else ' min'}  běží {(time.time() - self.run_started) / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        words = f"f66r rosetta · {self.label} · {pct:.0f} % · zbývá {left if left == '?' else left + 'm'}"
        lamac.put_status(stem, f"{head}\n{words}\nco to znamená: {self.meaning()}\n", self.args.status_dir, force=force)

    def meaning(self) -> str:
        book = sum(r["configs"] for r in self.records if r["label"].startswith("manuscript"))
        nulls = [r["configs"] for r in self.records if not r["label"].startswith("manuscript")]
        return f"manuscript {book} composing configs; nulls {sum(nulls)} over {len(nulls)} null texts" if self.records else "nothing searched yet"

    def finish(self) -> None:
        print(f"\n== Rosetta step 1, {self.label}: {self.programs if self.programs is not None else '?'} programs", flush=True)
        for mode in MODES:
            rows = [r for r in self.records if r["mode"] == mode]
            if rows:
                print(f"-- {mode}: {rows[0]['configs_tried']:,} configurations per text")
            for r in rows:
                print(f"{r['label'] + ' ' + r['target']:<60} {r['configs']:>6} configs {r['programs']:>5} programs {r['rules']:>4} rules")
            for r in rows:
                if r["label"].startswith("manuscript"):
                    for h in r["hits"][:5]:
                        print(f"   {r['label']}: {h['program']:<40} {h['rule']:<10} start {h['start']:>2} keys {h['keys']}: {h['key']}")
        book = [r for r in self.records if r["label"].startswith("manuscript")]
        nulls = [r for r in self.records if not r["label"].startswith("manuscript")]
        print(f"SUMMARY {self.label}: manuscript {sum(r['configs'] for r in book)} configs over {len(book)} texts; nulls {sum(r['configs'] for r in nulls)} over {len(nulls)} texts", flush=True)
        self.save(True)
        self.status("done", 100.0, "0", force=True)
        print(f"runtime {time.time() - self.run_started:.0f} s", flush=True)

    def save(self, finished: bool) -> None:
        path = self.args.checkpoint
        if not path:
            return
        lamac.yield_to_holder(path, self.started_at)
        state = {"records": self.records, "finished": finished, "done": {}, "label": self.label, "programs": self.programs, "prepare_seconds": self.prepare_seconds}
        data = json.dumps(state, ensure_ascii=False).encode()
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(data)
        tmp.replace(path)
        lamac.push_checkpoint_bytes(path.stem, data, force=True)


if __name__ == "__main__":
    main()
