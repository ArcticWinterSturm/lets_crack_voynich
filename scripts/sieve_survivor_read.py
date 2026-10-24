"""
The survivors of the sieve l2xd2 cut under measure 2, alphabet fold (hand 1 263, hand 2 891 with M11 only a mark,
hand 3 9 cores): does any of them READ its hand? Every survivor is broken as hand2_survivor_read.py breaks one
(FAKTA I179; its trigram, anneal and plant, imported unchanged), with a planted check of its own machine.

Reading  the hand (ZL through the canon, coarse; RemoteFox's reading of f49v and f66r in place of ZL) read back by
         the core's machine without the key (inverse_sieve.Reader, the scribe's marker; word_last state is not
         built in the reader: read with none), the key cell -> letter annealed under a letter trigram of each of
         the 9 period languages on the EVEN pages, scored on the ODD pages (held-out code bits a symbol); the
         language with the fewest held-out bits wins. gain = held-out bits of the same reading with its cells
         shuffled inside every line minus those of the reading (what the order of the cells is worth).
Check    Latin and Old Czech (their last 30 % of words, never trained on) enciphered by the SAME machine with the
         scribe the core passed its hand with (unit, nulls, F, q, marker of the sieve record; local errors 4 %),
         in the page shape of the hand, read and annealed the same way (with the plant's own language). The plant
         reads when the key is recovered for at least KEY_SHARE of what the key's folding allows (ceiling: the
         most frequent letter a cell) AND its gain is rank 1 among FAR random machines (any core of l2xd, another
         program) reading the same plant. NEAR machines (the same program, another rule or automaton, another
         reading) are reported, not a criterion: the bench (hand 2, core 77) read the Old Czech plant with the key
         97.5 % and a near machine of the program still had the higher gain (0.553 against 0.514), so the gain
         does not tell rules of one program apart (criterion set after the bench of the plant, before any hand).
Null     of the hand: random machines reading the hand (null jobs: NULL_N cores of the same program, another
         reading, for every program x hand of the survivors, and NULL_N of any program), pooled per hand x
         program with the far ones.
Verdict  (written before the numbers; summary): reads = both plants read AND the hand's gain is above every
         random machine of its pool AND z >= Z_READS (median / MAD of the pool); does not read = both plants read
         and the hand does not; undecidable = some plant does not read (the tool cannot read this machine).
What is merged: the coarse alphabet of the sieve (sieve_targets.coarse) on both sides. Rule-blind cores whose
reader is the same (program, cell rule, automaton, marker) are one group: the same reading bit for bit.

What RemoteFox said vs what the agent added: RemoteFox said pour the manuscript into the machine and look, check
every promising candidate by reading another text, errors are local. The agent chose: everything of
hand2_survivor_read.py (trigram, anneal, even / odd pages), Latin and Old Czech as plants, the plant annealed with
its own language only, NEAR / FAR / NULL_N, KEY_SHARE, Z_READS.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py jobs > sieve_survivor_read_jobs_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py part --hand 2 --groups <i/scribe/lang/F,...> --job survread_h2_0of9
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py null --hand 2 --programs 17,40 --job survread_null_h2_0of9
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py summary > sieve_survivor_read_run.txt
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
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import inverse_sieve as inv  # noqa: E402
import hand2_survivor_read as hr  # noqa: E402

SEED = 2510
CHECK_LANGUAGES = ("latin", "oldczech")
NEAR = 4
FAR = 4
NULL_N = 8
KEY_SHARE = 0.5
Z_READS = 3.0
GROUPS_FILE = Path("sieve_survivor_read_groups.json")
JOBS_FILE = Path("sieve_survivor_read_jobs.txt")
STATUS_DIR = Path("lamac_status")
NONE = ("none", "state")
SCRIBE_PLACES = (0, 2, 4, 6, 8, 9)
# seconds of one reading on a ~10 000-word hand (x86 of the try; part = hand with 9 languages + 2 plants
# x (1 + NEAR + FAR) readings with one language): sizes the jobs
SEC_HAND = 60.0
SEC_PLANT = 12.5
JOB_SEC = 900.0

HANDS: dict[str, list] = {}
HELD: dict[str, list[str]] = {}


def space():
    import sieve_pool

    return sieve_pool.space_of("l2xd")


def setup(hands: tuple[str, ...]) -> None:
    corpus.use_reading("remotefox")
    for group in sg.LANGUAGES:
        words = sg.language_words(group)
        cut = int(hr.TRAIN * len(words))
        hr.MODELS[group] = hr.Trigram(hr.streams(words[:cut]))
        HELD[group] = words[cut:]
    for h in hands:
        HANDS[h] = st.manuscript(metrics.STACKS["bucket"], h, False)


def scribe_code(text: str) -> str:
    t = text.split()
    return ".".join(t[i] for i in SCRIBE_PLACES)


def scribe_text(code: str) -> str:
    v = code.split(".")
    return f"{v[0]} null {v[1]} state {v[2]} q {v[3]} marker {v[4]} {v[5]}"


def parse_groups(text: str) -> list[dict]:
    out = []
    for g in text.split(","):
        i, code, lang, f = g.split("/")
        out.append({"i": int(i), "scribe": scribe_text(code), "lang": lang, "f": float(f)})
    return out


def signature(core: sx.Core, marker: tuple[str, str], device: sx.Device) -> tuple:
    """Cores with the same signature read every text bit for bit the same (a rule-blind reader ignores the rule)."""
    if sx.rule_blind(device, core):
        return (str(core.program), core.cell, core.graph, core.trigger, core.control, marker)
    return (str(core), marker)


def read(core: sx.Core, marker: tuple[str, str], pages: list, groups: tuple[str, ...], rng: random.Random, truth: dict | None = None, sample: bool = False, link: bool = False) -> dict:
    """hand2_survivor_read.score on pages given directly: the gain, the best language, optionally key, link, decoded lines."""
    t0 = time.time()
    reader = inv.Reader(core, marker)
    n_cells = reader.book.cells
    r = reader.read(pages)
    even, odd = hr.halves(pages, r.lines)
    even_s, odd_s = hr.cell_words(even), hr.cell_words(odd)
    text = hr.fit_held(even_s, odd_s, groups, n_cells, rng)
    shuf = hr.fit_held(hr.line_shuffled(even_s, rng), hr.line_shuffled(odd_s, rng), groups, n_cells, rng)
    out = {"cover": round(r.coverage, 4), "amb": round(r.ambiguity, 4), "lang": text["group"], "held": text["held"], "held_shuf": shuf["held"], "gain": shuf["held"] - text["held"]}
    m = text["m"]
    model = hr.MODELS[text["group"]] if text["group"] else None
    if link:
        out["word"] = inv.link_excess(r.lines, 0, inv.DRAWS, SEED)
        out["inner"] = inv.link_excess(r.lines, 1, inv.DRAWS, SEED)
        seam = reader.read(inv.seam_shuffled(pages, random.Random(SEED))).lines
        out["word_seam"] = inv.link_excess(seam, 0, inv.DRAWS, SEED)
        out["inner_seam"] = inv.link_excess(seam, 1, inv.DRAWS, SEED)
    if truth is not None and m is not None:
        cells = Counter(x for w in hr.cell_words(r.lines) for x in w if x in truth)
        out["key"] = sum(v for x, v in cells.items() if model.letters[m[x]] == truth[x]) / max(1, sum(cells.values()))
    if sample and m is not None:
        first_odd = pages[1::2][0]
        out["sample"] = [[" ".join("".join(w) for w in line), hr.decode(model, m, odd[k]).replace("   [cipher words kept apart]", "")] for k, line in enumerate(first_odd[: hr.SAMPLE_LINES])]
    out["sec"] = round(time.time() - t0, 1)
    return {k: (round(v, 4) if isinstance(v, float) and v == v else v) for k, v in out.items()}


def random_cores(core: sx.Core, marker: tuple[str, str], rng: random.Random, near: int, far: int) -> list[sx.Core]:
    """near: the same program, another reading signature; far: any core of l2xd, another program."""
    sp = space()
    import sieve_pool

    prog = program_number(core.program)
    mine = signature(core, marker, sieve_pool.device_of(core.program))
    out, seen = [], {mine}
    while len(out) < near:
        c = sp.core_at(sp.index_of(prog, rng.randrange(len(sp.rules)), rng.randrange(len(sp.autos))))
        sig = signature(c, NONE, sieve_pool.device_of(c.program))
        if sig not in seen:
            seen.add(sig)
            out.append(c)
    while len(out) < near + far:
        c = sp.core_at(rng.randrange(sp.size))
        if c.program != core.program:
            out.append(c)
    return out


_PROGRAMS: dict[sg.Program, int] = {}


def program_number(program: sg.Program) -> int:
    if not _PROGRAMS:
        sp = space()
        _PROGRAMS.update({sx.program_at(p, sp.lengths): p for p in range(sp.programs)})
    return _PROGRAMS[program]


class Progress:
    def __init__(self, name: str, total: int, done: int) -> None:
        self.name, self.total, self.done, self.start_done = name, total, done, done
        self.started = time.time()

    def put(self, what: str, force: bool = False) -> None:
        import lamac

        elapsed = time.time() - self.started
        speed = (self.done - self.start_done) / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / speed / 60:.0f} min" if speed > 0 else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        head = f"{self.name} @{lamac.machine_name()}  survivors {self.done}/{self.total} {what}  {pct:.0f}%  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        lamac.put_status(self.name, head + "\n", STATUS_DIR, force=force)


def load_state(args: argparse.Namespace, what: dict) -> dict:
    import lamac

    state = {**what, "results": [], "finished": False}
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
        if args.checkpoint.exists():
            old = json.loads(args.checkpoint.read_text())
            if all(old.get(k) == v for k, v in what.items()):
                state = old
            else:
                print("checkpoint made for other work: dropped", flush=True)
    return state


def save(args: argparse.Namespace, state: dict, force: bool) -> None:
    if not args.checkpoint:
        return
    import lamac

    data = json.dumps(state).encode()
    args.checkpoint.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.checkpoint.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(args.checkpoint)
    lamac.push_checkpoint_bytes(args.checkpoint.stem, data, force=force)


def stop_point(args: argparse.Namespace, state: dict, progress: Progress) -> None:
    import lamac

    if lamac.stop_requested():
        save(args, state, force=True)
        progress.put("stopped", force=True)
        sys.exit(lamac.STOPPED)


def part(args: argparse.Namespace) -> None:
    """One job: the groups of --groups on hand --hand, each its hand reading, its two plants and their random machines."""
    import lamac

    name = args.job or Path(sys.argv[0]).stem
    groups = parse_groups(args.groups)
    state = load_state(args, {"hand": args.hand, "groups": args.groups})
    lamac.install_stop()
    setup((args.hand,))
    pages = HANDS[args.hand]
    shape = hr.page_shape(pages)
    per = 1 + len(CHECK_LANGUAGES) * (1 + NEAR + FAR)
    print(f"survivor read, hand {args.hand}: {len(groups)} groups, {len(state['results'])} done; {per} readings a group", flush=True)
    progress = Progress(name, len(groups) * per, len(state["results"]) * per)
    sp = space()
    for g in groups[len(state["results"]) :]:
        t0 = time.time()
        core = sp.core_at(g["i"])
        scribe = hr.scribe_of(g["scribe"])
        marker = hr.reader_marker(scribe)
        rng = random.Random(f"{SEED}/{g['i']}/{args.hand}")
        rec = {"i": g["i"], "core": str(core), "hand": args.hand, "scribe": g["scribe"], "at": f"{g['lang']} F {g['f']}", "marker": " ".join(marker), "program": program_number(core.program)}
        stop_point(args, state, progress)
        rec["read"] = read(core, marker, pages, sg.LANGUAGES, rng, sample=True, link=True)
        progress.done += 1
        progress.put("readings")
        rec["plants"] = {}
        for lang in CHECK_LANGUAGES:
            planted, key = hr.plant(core, scribe, lang, g["f"], shape, HELD[lang], random.Random(f"{SEED}/plant/{g['i']}/{lang}").randrange(2**32))
            truth: dict[int, str] = {}
            for letter, cell in key.items():
                truth.setdefault(cell, letter)
            freq = Counter("".join(HELD[lang]))
            by_cell: dict[int, list[int]] = defaultdict(list)
            for letter, cell in key.items():
                by_cell[cell].append(freq[letter])
            ceiling = sum(max(v) for v in by_cell.values()) / max(1, sum(sum(v) for v in by_cell.values()))
            stop_point(args, state, progress)
            true = read(core, marker, planted, (lang,), rng, truth=truth, sample=True)
            progress.done += 1
            nulls = []
            for c in random_cores(core, marker, rng, NEAR, FAR):
                stop_point(args, state, progress)
                nulls.append(read(c, NONE, planted, (lang,), rng)["gain"])
                progress.done += 1
                progress.put("readings")
            rec["plants"][lang] = {**true, "ceiling": round(ceiling, 4), "nulls": nulls}
        rec["sec"] = round(time.time() - t0, 1)
        state["results"].append(rec)
        print("RESULT " + json.dumps(rec, separators=(",", ":")), flush=True)
        save(args, state, force=False)
    state["finished"] = True
    save(args, state, force=True)
    progress.put("done", force=True)


def null(args: argparse.Namespace) -> None:
    """One job: NULL_N random machines of each program of --programs (another reading than the survivors') reading hand --hand; program -1 = any program."""
    import lamac

    name = args.job or Path(sys.argv[0]).stem
    programs = [int(p) for p in args.programs.split(",")]
    state = load_state(args, {"hand": args.hand, "programs": args.programs, "null": True})
    lamac.install_stop()
    setup((args.hand,))
    pages = HANDS[args.hand]
    sp = space()
    todo = [(p, k) for p in programs for k in range(args.n)]
    print(f"survivor read null, hand {args.hand}: programs {args.programs}, {args.n} machines each, {len(state['results'])} done", flush=True)
    progress = Progress(name, len(todo), len(state["results"]))
    for p, k in todo[len(state["results"]) :]:
        stop_point(args, state, progress)
        rng = random.Random(f"{SEED}/null/{args.hand}/{p}/{k}")
        if p < 0:
            core = sp.core_at(rng.randrange(sp.size))
        else:
            core = sp.core_at(sp.index_of(p, rng.randrange(len(sp.rules)), rng.randrange(len(sp.autos))))
        r = read(core, NONE, pages, sg.LANGUAGES, rng)
        rec = {"hand": args.hand, "program": p, "core": str(core), **r}
        state["results"].append(rec)
        print("RESULT " + json.dumps(rec, separators=(",", ":")), flush=True)
        progress.done += 1
        progress.put("readings")
        save(args, state, force=False)
    state["finished"] = True
    save(args, state, force=True)
    progress.put("done", force=True)


def jobs(args: argparse.Namespace) -> None:
    """The survivors (sieve_pool.load_records, alive plain per hand: M11 only marks hand 2), grouped by reading signature, packed into jobs."""
    import sieve_pool

    records = sieve_pool.load_records([])
    sp = space()
    groups: dict[tuple, dict] = {}
    alive = Counter()
    for r in records:
        for h in sx.HANDS:
            if not sieve_pool.alive(r, h, "plain"):
                continue
            alive[h] += 1
            core = sp.core_at(r["i"])
            if str(core) != r["core"]:
                raise SystemExit(f"index {r['i']}: core_at gives {core}, the record {r['core']}")
            s = r["hands"][h]["s"]
            marker = hr.reader_marker(hr.scribe_of(s))
            key = (h, signature(core, marker, sieve_pool.device_of(core.program)))
            lang, _, f = r["hands"][h]["at"].split()
            g = groups.setdefault(key, {"hand": h, "i": r["i"], "scribe": s, "lang": lang, "f": float(f), "program": program_number(core.program), "members": []})
            g["members"].append({"i": r["i"], "core": r["core"], "full": sieve_pool.alive(r, h, "full")})
    del records
    out = sorted(groups.values(), key=lambda g: (g["hand"], g["program"], g["i"]))
    GROUPS_FILE.write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(f"survivors per hand (plain): {dict(alive)}; groups by reading: {dict(Counter(g['hand'] for g in out))}; in {GROUPS_FILE}")
    per_group = SEC_HAND + len(CHECK_LANGUAGES) * (1 + NEAR + FAR) * SEC_PLANT
    size = max(1, round(JOB_SEC / per_group))
    lines = []
    for h in sx.HANDS:
        mine = [g for g in out if g["hand"] == h]
        chunks = [mine[k : k + size] for k in range(0, len(mine), size)]
        for n, chunk in enumerate(chunks):
            spec = ",".join(f"{g['i']}/{scribe_code(g['scribe'])}/{g['lang']}/{g['f']}" for g in chunk)
            lines.append(f"survread: part --hand {h} --groups {spec} --job survread_h{h}_{n}of{len(chunks)}")
    null_size = max(1, round(JOB_SEC / (SEC_HAND * NULL_N)))
    for h in sx.HANDS:
        progs = sorted({g["program"] for g in out if g["hand"] == h}) + [-1]
        if len(progs) == 1:
            continue
        chunks = [progs[k : k + null_size] for k in range(0, len(progs), null_size)]
        for n, chunk in enumerate(chunks):
            lines.append(f"survread: null --hand {h} --programs {','.join(map(str, chunk))} --job survread_null_h{h}_{n}of{len(chunks)}")
    JOBS_FILE.write_text("\n".join(lines) + "\n")
    parts = sum(l.split()[1] == "part" for l in lines)
    core_h = (len(out) * per_group + sum(len({g['program'] for g in out if g['hand'] == h}) + 1 for h in sx.HANDS if any(g['hand'] == h for g in out)) * NULL_N * SEC_HAND) / 3600
    print(f"{len(lines)} jobs in {JOBS_FILE}: {parts} part jobs of <= {size} groups, {len(lines) - parts} null jobs of <= {null_size} programs x {NULL_N} machines; estimate {core_h:.0f} core-h (SEC_HAND {SEC_HAND:.0f} s, SEC_PLANT {SEC_PLANT:.0f} s)")


def results(paths: list[Path]) -> list[dict]:
    out = []
    for path in paths:
        if path.suffix == ".json":
            out += json.loads(path.read_text()).get("results", [])
        else:
            out += [json.loads(line[7:]) for line in path.read_text().splitlines() if line.startswith("RESULT ")]
    return out


def mad_z(x: float, xs: list[float]) -> float:
    med = statistics.median(xs)
    mad = statistics.median(abs(v - med) for v in xs) * 1.4826
    return (x - med) / mad if mad > 0 else math.inf if x > med else 0.0


def plant_reads(p: dict) -> tuple[bool, str]:
    """p["nulls"]: the gains of NEAR machines first, then of FAR ones (random_cores)."""
    near, far = p["nulls"][:NEAR], p["nulls"][NEAR:]
    rank = 1 + sum(v >= p["gain"] for v in far if v == v)
    near_rank = 1 + sum(v >= p["gain"] for v in near if v == v)
    key_ok = p.get("key", 0.0) >= KEY_SHARE * p["ceiling"]
    return rank == 1 and key_ok, f"key {p.get('key', 0.0):.0%} of ceiling {p['ceiling']:.0%}, gain {p['gain']:+.3f}, rank {rank}/{len(far) + 1} among far (max {max(far):+.3f}), near rank {near_rank}/{len(near) + 1} (max {max(near):+.3f})"


def summary(args: argparse.Namespace) -> None:
    paths = [Path(f) for f in args.files] if args.files else sorted(Path("checkpoints").glob("survread_*.json"))
    recs = results(paths)
    groups = {(g["hand"], g["i"]): g for g in json.loads(GROUPS_FILE.read_text())}
    parts = {(r["hand"], r["i"]): r for r in recs if "plants" in r}
    nulls = defaultdict(list)
    for r in recs:
        if "plants" not in r:
            nulls[r["hand"], r["program"]].append(r["gain"])
    print(__doc__.split("\n\n")[0].strip())
    print(f"\n{len(paths)} files, {len(parts)} of {len(groups)} groups read, {sum(map(len, nulls.values()))} null readings")
    verdicts = Counter()
    for key, g in sorted(groups.items()):
        r = parts.get(key)
        if r is None:
            verdicts[g["hand"], "missing"] += len(g["members"])
            continue
        checks = {lang: plant_reads(p) for lang, p in r["plants"].items()}
        pool = [x for x in nulls[g["hand"], g["program"]] + nulls[g["hand"], -1] if x == x]
        h = r["read"]
        z = mad_z(h["gain"], pool) if len(pool) >= 3 else math.nan
        above = bool(pool) and h["gain"] > max(pool)
        if not all(ok for ok, _ in checks.values()):
            verdict = "undecidable"
        elif above and z >= Z_READS:
            verdict = "reads"
        else:
            verdict = "does not read"
        verdicts[g["hand"], verdict] += len(g["members"])
        print(f"\nhand {g['hand']} | {r['core']} | {len(g['members'])} cores ({sum(m['full'] for m in g['members'])} full) | scribe {r['scribe']} | passed with {r['at']} | VERDICT {verdict}")
        for lang, (ok, why) in checks.items():
            print(f"  plant {lang:8}: {'reads' if ok else 'does not read'}: {why}")
        print(f"  hand {g['hand']}: cover {h['cover']:.3f}, best {h['lang']}, held out {h['held']:.3f} bits (shuffled {h['held_shuf']:.3f}), gain {h['gain']:+.3f}; random machines of the program and far (n {len(pool)}): median {statistics.median(pool) if pool else math.nan:+.3f}, max {max(pool) if pool else math.nan:+.3f}, z {z:+.1f}; link word {hr.fmt(h['word'])} (seam-kept {hr.fmt(h['word_seam'])}), inner {hr.fmt(h['inner'])} (seam-kept {hr.fmt(h['inner_seam'])})")
        if verdict != "undecidable" or args.samples:
            for cipher, plain in h.get("sample", [])[:2]:
                print(f"    {cipher}\n    -> {plain}")
    print("\nVERDICTS (cores): " + "; ".join(f"hand {h} {v} {n}" for (h, v), n in sorted(verdicts.items())))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("what", choices=("jobs", "part", "null", "summary"))
    p.add_argument("--hand", default="2", choices=sx.HANDS)
    p.add_argument("--groups", default="")
    p.add_argument("--programs", default="-1")
    p.add_argument("--n", type=int, default=NULL_N)
    p.add_argument("--samples", action="store_true", help="summary: decoded lines also for undecidable groups")
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("files", nargs="*")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    {"jobs": jobs, "part": part, "null": null, "summary": summary}[args.what](args)


if __name__ == "__main__":
    main()
