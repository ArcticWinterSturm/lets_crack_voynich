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

Version 2 (--version 2, jobs survdl; 24 Oct 2026 evening, after the probe): version 1 left 780 of 1163 cores
undecidable. Why (probe, check): a null of measure 2 is the piece of a random letter's cell, so the reader decodes
it into the same cells as the letters (no cell can be the null), it is 29 to 45 % of the plant's units at F 0.32
to 0.41, and it halves the true machine's gain (F 0 against the group's F: +0.683 / +0.294, +0.889 / +0.257); a
far machine's gain does not fall with F, because it comes from cutting the true pieces into shorter cells (0.6
cells a unit against the true 0.3), which a letter trigram learns, so bits a cell and the gain do not compare
machines. A null target in the key (a letter trigram whose cells may be nulls that leave the context) was tried on
Latin as cells: it lowers the held-out bits (F 0.5: 4.635 -> 4.264) but the shuffled ones more, the gain falls
(+0.187 -> +0.082): random insertions carry entropy no model removes. Version 2 therefore compares machines by
the description of the TEXT:
dl       bits a coarse unit of the odd pages: held-out bits of the reading x (its cells + one end a line) plus
         the units the reader skipped (the text's skip share x the odd units) at the entropy of the text's unit
         unigram, divided by the odd units. The same text has one denominator for every machine.
surface  bits a unit of the odd pages under an interpolated trigram of the text's own units fitted on the even
         pages (hand2_survivor_read.Trigram): what the text says about itself without any machine. Absolute bar.
clean    held-out bits of the same anneal on the true cells of a plant without nulls and errors (the ceiling of a
         perfect reading; for the hand, a plant of its best language). Reported, not a criterion: a far machine
         reads a plant below it (3.62 against 3.86) because its cells are shorter.
Verdict  (written before any number of version 2 on a hand): a plant reads = key >= KEY_SHARE of the ceiling
         of its folding AND its dl below the dl of every one of FAR2 far machines reading it AND below its surface
         AND gain > 0. The hand reads = both plants read AND its dl below every machine of its null pool (the null
         jobs, as version 1) AND dl below its surface AND its gain >= GAIN_SHARE x the lower gain of its two
         plants (the same machine at the same F: the nulls and the machine's cells cancel). does not read /
         undecidable as version 1. summary prints the verdict of version 1 on the same readings beside it, and z
         (median / MAD of the pool's dl) as a column. z <= -Z_READS was a criterion until the first check (8
         groups): a pseudo-hand of the Latin shuffled had z -1.9 to -4.1 (a machine covers its own text whatever
         the language), the second Latin plant read 1 of 3 with it (z -2.5, -2.8 against a machine of the same
         program reading almost as well) and 3 of 3 without; the shuffled one read 0 of 8 either way (its gain
         0.002 to 0.030 is below the floor). Dropped before any number of version 2 on a hand.

What RemoteFox said vs what the agent added: RemoteFox said pour the manuscript into the machine and look, check
every promising candidate by reading another text, errors are local. The agent chose: everything of
hand2_survivor_read.py (trigram, anneal, even / odd pages), Latin and Old Czech as plants, the plant annealed with
its own language only, NEAR / FAR / NULL_N, KEY_SHARE, Z_READS; version 2: dl with the unigram price of a
skipped unit, the surface trigram, FAR2, GAIN_SHARE, the check's pseudo-hands and pools.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py jobs > sieve_survivor_read_jobs_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py part --hand 2 --groups <i/scribe/lang/F,...> --job survread_h2_0of9
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py null --hand 2 --programs 17,40 --job survread_null_h2_0of9
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py summary > sieve_survivor_read_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py probe --groups 1:144/letter.inside.update.prefix_o_next.line_first.state/castilian/0.32 > sieve_survivor_read_probe_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py check --groups 1:144/letter.inside.update.prefix_o_next.line_first.state/castilian/0.32 > sieve_survivor_read2_check_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py nulltarget > sieve_survivor_read_nulltarget_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py jobs --version 2 > sieve_survivor_read2_jobs_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_survivor_read.py summary --version 2 > sieve_survivor_read2_run.txt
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

import numpy as np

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
FAR2 = 12
GAIN_SHARE = 0.5
CHECK_POOL_NEAR = 6
CHECK_POOL_FAR = 6
PREFIX2 = "survdl"
JOBS_FILE2 = Path("sieve_survivor_read2_jobs.txt")
# seconds on x86 of the version 2 try (part: the hand with 9 languages and its clean ceiling; a plant reading with
# one language; a null reading with 9 languages): sizes the version 2 jobs
SEC_HAND2 = 55.0
SEC_PLANT2 = 15.0
SEC_NULL2 = 40.0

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


def parse_hand_groups(text: str) -> list[dict]:
    """hand:i/scribe/lang/F,... (probe and check run where GROUPS_FILE is not: the pool's data/)."""
    out = []
    for item in text.split(","):
        hand, spec = item.split(":", 1)
        out += [{**g, "hand": hand} for g in parse_groups(spec)]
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
    stats = text_stats(pages)
    events = sum(map(len, odd_s)) + len(odd_s)
    skipped = r.skipped / max(1, r.units) * stats["units_odd"] * stats["h_unit"]
    out["skip"] = 1 - r.coverage
    out["tok_unit"] = (events - len(odd_s)) / stats["units_odd"]
    out["dl"] = (text["held"] * events + skipped) / stats["units_odd"]
    out["dl_shuf"] = (shuf["held"] * events + skipped) / stats["units_odd"]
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


_STATS: dict[int, tuple[list, dict]] = {}


def text_stats(pages: list) -> dict:
    """
    What version 2 measures a reading against, per text (no machine): the coarse units of the odd pages, the
    entropy of the text's unit unigram (the price of a unit the reader skips) and the surface: bits a unit of the
    odd pages under an interpolated trigram of the text's own units fitted on the even pages (the same Trigram).
    """
    cached = _STATS.get(id(pages))
    if cached is not None and cached[0] is pages:
        return cached[1]
    lines = [[u for w in line for u in w] for page in pages for line in page]
    even, odd = hr.halves(pages, lines)
    counts = Counter(u for line in lines for u in line)
    total = sum(counts.values())
    code = {u: chr(256 + i) for i, u in enumerate(sorted(counts))}
    model = hr.Trigram(["".join(code[u] for u in line) for line in even])
    odd_s = ["".join(code[u] for u in line) for line in odd]
    units = sum(map(len, odd_s))
    stats = {
        "units_odd": units,
        "h_unit": -sum(v / total * math.log2(v / total) for v in counts.values()),
        "surface": model.bits(odd_s) * (units + len(odd_s)) / units,
    }
    if len(_STATS) > 8:
        _STATS.clear()
    _STATS[id(pages)] = (pages, stats)
    return stats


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
    v2 = args.version == 2
    near, far = (0, FAR2) if v2 else (NEAR, FAR)
    per = 1 + len(CHECK_LANGUAGES) * (1 + near + far)
    print(f"survivor read, hand {args.hand}, version {args.version}: {len(groups)} groups, {len(state['results'])} done; {per} readings a group", flush=True)
    progress = Progress(name, len(groups) * per, len(state["results"]) * per)
    sp = space()
    for g in groups[len(state["results"]) :]:
        t0 = time.time()
        core = sp.core_at(g["i"])
        scribe = hr.scribe_of(g["scribe"])
        marker = hr.reader_marker(scribe)
        rng = random.Random(f"{SEED}/{g['i']}/{args.hand}")
        rec = {"i": g["i"], "core": str(core), "hand": args.hand, "scribe": g["scribe"], "at": f"{g['lang']} F {g['f']}", "marker": " ".join(marker), "program": program_number(core.program), "version": args.version}
        stop_point(args, state, progress)
        rec["read"] = read(core, marker, pages, sg.LANGUAGES, rng, sample=True, link=True)
        if v2:
            rec["read"]["surface"] = round(text_stats(pages)["surface"], 4)
            rec["read"]["clean"] = clean_ceiling(core, scribe, rec["read"]["lang"], shape, f"{SEED}/clean/{g['i']}/hand")
        progress.done += 1
        progress.put("readings")
        rec["plants"] = {}
        for lang in CHECK_LANGUAGES:
            stop_point(args, state, progress)
            rec["plants"][lang] = plant_check(core, scribe, marker, lang, g["f"], shape, random.Random(f"{SEED}/plant/{g['i']}/{lang}").randrange(2**32), rng, near, far, v2, progress, lambda: stop_point(args, state, progress))
        rec["sec"] = round(time.time() - t0, 1)
        state["results"].append(rec)
        print("RESULT " + json.dumps(rec, separators=(",", ":")), flush=True)
        save(args, state, force=False)
    state["finished"] = True
    save(args, state, force=True)
    progress.put("done", force=True)


def plant_check(core: sx.Core, scribe: sx.Scribe, marker: tuple[str, str], lang: str, f: float, shape: list[list[int]], seed: int, rng: random.Random, near: int, far: int, v2: bool, progress: Progress | None, stop) -> dict:
    """
    The plant of `lang` by the core's own machine and scribe, read by the core and by near + far random machines
    (gains in "nulls", near first). Version 2 adds the far machines' dl and held, the plant's surface and the clean
    ceiling (the same anneal on the true cells of the plant without nulls and errors).
    """
    planted, key = hr.plant(core, scribe, lang, f, shape, HELD[lang], seed)
    truth: dict[int, str] = {}
    for letter, cell in key.items():
        truth.setdefault(cell, letter)
    freq = Counter("".join(HELD[lang]))
    by_cell: dict[int, list[int]] = defaultdict(list)
    for letter, cell in key.items():
        by_cell[cell].append(freq[letter])
    ceiling = sum(max(v) for v in by_cell.values()) / max(1, sum(sum(v) for v in by_cell.values()))
    true = read(core, marker, planted, (lang,), rng, truth=truth, sample=True)
    if progress is not None:
        progress.done += 1
    nulls = []
    for c in random_cores(core, marker, rng, near, far):
        stop()
        nulls.append(read(c, NONE, planted, (lang,), rng))
        if progress is not None:
            progress.done += 1
            progress.put("readings")
    out = {**true, "ceiling": round(ceiling, 4), "nulls": [x["gain"] for x in nulls]}
    if v2:
        out["null_dl"] = [x["dl"] for x in nulls]
        out["null_held"] = [x["held"] for x in nulls]
        out["surface"] = round(text_stats(planted)["surface"], 4)
        out["clean"] = clean_ceiling(core, scribe, lang, shape, seed)
    return out


def clean_ceiling(core: sx.Core, scribe: sx.Scribe, lang: str, shape: list[list[int]], seed: int | str) -> float:
    """Held-out bits of the anneal on the clean true cells of a plant of `lang` (no nulls, no errors, a perfect reader)."""
    seed = seed if isinstance(seed, int) else random.Random(seed).randrange(2**32)
    lines, n_cells = clean_streams(core, scribe, lang, shape, HELD[lang], seed)
    by_page = [[0] * len(page) for page in shape]
    even, odd = hr.halves(by_page, lines)
    return round(hr.fit_held(even, odd, (lang,), n_cells, random.Random(seed))["held"], 4)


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
    if args.version == 2:
        jobs2()
        return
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


PROBE_FAR = 8
PROBE_LANGUAGE = "latin"


def probe(args: argparse.Namespace) -> None:
    """
    Diagnosis of the undecidable verdicts: the Latin plant of each group of --groups (hand:i/scribe/lang/F,...) at the group's F
    and at F 0 (one seed, so one key), read by its own machine and by PROBE_FAR far machines (the same ones at both
    F); the share of the plant's units that are nulls (counted where walk writes them); the ceiling: the same
    anneal on the clean stream of the true cells (no nulls, no errors, the reader perfect).
    """
    groups = parse_hand_groups(args.groups)
    setup(tuple(sorted({g["hand"] for g in groups})))
    print(probe.__doc__.strip())
    print("PREDICTION (written before the numbers): if the nulls are the cause, at F 0 the true machine's held-out bits fall")
    print("  toward the ceiling, its gain rises and it is rank 1 among the far machines in most groups, while at the group's F it")
    print("  is not; the null share of the units is about F for nulls inside and higher for null words. If at F 0 far machines")
    print("  still out-gain the true one, the cause is the gain itself, not the nulls.")
    sp = space()
    lang = PROBE_LANGUAGE
    for g in groups:
        t0 = time.time()
        pages = HANDS[g["hand"]]
        shape = hr.page_shape(pages)
        core = sp.core_at(g["i"])
        scribe = hr.scribe_of(g["scribe"])
        marker = hr.reader_marker(scribe)
        seed = random.Random(f"{SEED}/probe/{g['i']}/{lang}").randrange(2**32)
        far = random_cores(core, marker, random.Random(f"{SEED}/probe-far/{g['i']}"), 0, PROBE_FAR)
        print(f"\nhand {g['hand']} | {core} | scribe {g['scribe']} | F {g['f']}", flush=True)
        clean, n_cells = clean_streams(core, scribe, lang, shape, HELD[lang], seed)
        even, odd = hr.halves(pages, clean)
        ceiling = hr.fit_held(even, odd, (lang,), n_cells, random.Random(seed))
        print(f"  ceiling (clean true cells, same anneal): held {ceiling['held']:.3f} bits")
        for f in (g["f"], 0.0):
            planted, key, share = counted_plant(core, scribe, lang, f, shape, HELD[lang], seed)
            truth: dict[int, str] = {}
            for letter, cell in key.items():
                truth.setdefault(cell, letter)
            rng = random.Random(f"{SEED}/probe-read/{g['i']}/{f}")
            true = read(core, marker, planted, (lang,), rng, truth=truth)
            nulls = [read(c, NONE, planted, (lang,), rng) for c in far]
            gains = [x["gain"] for x in nulls]
            rank = 1 + sum(v >= true["gain"] for v in gains)
            held_rank = 1 + sum(x["held"] <= true["held"] for x in nulls)
            print(f"  F {f:.2f}: null units {share:.1%}; true: cover {true['cover']:.3f} key {true['key']:.0%} held {true['held']:.3f} shuffled {true['held_shuf']:.3f} gain {true['gain']:+.3f}; gain rank {rank}/{len(far) + 1}, held rank {held_rank}/{len(far) + 1}", flush=True)
            print("    far: " + "  ".join(f"{x['held']:.2f}/{x['held_shuf']:.2f}/{x['gain']:+.2f}" for x in nulls) + "   (held/shuffled/gain)", flush=True)
        print(f"  {time.time() - t0:.0f} s", flush=True)


def clean_streams(core: sx.Core, scribe: sx.Scribe, group: str, shape: list[list[int]], heldout: list[str], seed: int) -> tuple[list, int]:
    """The plant's walk with clean=True (key from the same seed): per line the stream of the true cells of its letters."""
    device = sx.Device(sg.wheel(), core.program)
    saved = sg._LANG[group]
    sg._LANG[group] = heldout
    try:
        lines, line = [], []
        for kind, value in sx.walk(device, core, scribe, group, random.Random(seed), shape, 0.0, 0.0, clean=True):
            if kind == "word":
                line.append(tuple(cell for cell, _ in value.cut) or None)
            elif kind == "line":
                lines.append(line)
                line = []
    finally:
        sg._LANG[group] = saved
    return [[x for w in ln if w for x in w] for ln in lines], len(device.cells)


def counted_plant(core: sx.Core, scribe: sx.Scribe, group: str, f: float, shape: list[list[int]], heldout: list[str], seed: int) -> tuple[list, dict[str, int], float]:
    """
    hr.plant, and the share of its coarse units that are nulls. A null inside is a piece sieve_axes.walk writes
    through its null_piece straight into the word; a null word is the tuple walk binds to `null` before coarsening
    it. Both are recognised by the caller's frame (diagnosis only: sieve_axes is not touched).
    """
    counts = {"null": 0}
    write, coarse = sx.Device.write, st.coarse

    def counting_write(self, *a, **kw):
        piece = write(self, *a, **kw)
        caller = sys._getframe(1)
        if piece and caller.f_code.co_name == "null_piece" and caller.f_back.f_code.co_name == "walk":
            counts["null"] += len(coarse(tuple(piece)))
        return piece

    def counting_coarse(units, *a, **kw):
        out = coarse(units, *a, **kw)
        caller = sys._getframe(1)
        if caller.f_code.co_name == "walk" and caller.f_locals.get("null") is units:
            counts["null"] += len(out)
        return out

    sx.Device.write, st.coarse = counting_write, counting_coarse
    try:
        pages, key = hr.plant(core, scribe, group, f, shape, heldout, seed)
    finally:
        sx.Device.write, st.coarse = write, coarse
    total = sum(len(w) for page in pages for line in page for w in line)
    return pages, key, counts["null"] / max(1, total)


def jobs2() -> None:
    """Version 2 jobs over the groups of GROUPS_FILE (the survivors of the version 1 run, unchanged), prefix PREFIX2."""
    out = json.loads(GROUPS_FILE.read_text())
    per_group = SEC_HAND2 + len(CHECK_LANGUAGES) * (1 + FAR2) * SEC_PLANT2
    size = max(1, round(JOB_SEC / per_group))
    lines = []
    for h in sx.HANDS:
        mine = [g for g in out if g["hand"] == h]
        chunks = [mine[k : k + size] for k in range(0, len(mine), size)]
        for n, chunk in enumerate(chunks):
            spec = ",".join(f"{g['i']}/{scribe_code(g['scribe'])}/{g['lang']}/{g['f']}" for g in chunk)
            lines.append(f"{PREFIX2}: part --version 2 --hand {h} --groups {spec} --job {PREFIX2}_h{h}_{n}of{len(chunks)}")
    null_size = max(1, round(JOB_SEC / (SEC_NULL2 * NULL_N)))
    n_null = 0
    for h in sx.HANDS:
        progs = sorted({g["program"] for g in out if g["hand"] == h}) + [-1]
        if len(progs) == 1:
            continue
        n_null += len(progs) * NULL_N
        chunks = [progs[k : k + null_size] for k in range(0, len(progs), null_size)]
        for n, chunk in enumerate(chunks):
            lines.append(f"{PREFIX2}: null --hand {h} --programs {','.join(map(str, chunk))} --job {PREFIX2}_null_h{h}_{n}of{len(chunks)}")
    JOBS_FILE2.write_text("\n".join(lines) + "\n")
    parts = sum(line.split()[1] == "part" for line in lines)
    core_h = (len(out) * per_group + n_null * SEC_NULL2) / 3600
    print(f"{len(lines)} jobs in {JOBS_FILE2}: {parts} part jobs of <= {size} groups ({len(out)} groups), {len(lines) - parts} null jobs of <= {null_size} programs x {NULL_N} machines ({n_null} readings); estimate {core_h:.0f} core-h (x86: SEC_HAND2 {SEC_HAND2:.0f} s, SEC_PLANT2 {SEC_PLANT2:.0f} s, SEC_NULL2 {SEC_NULL2:.0f} s)")


def plant_reads2(p: dict) -> tuple[bool, str]:
    """Version 2: the key, the plant's dl below every far machine's and below its surface, and a positive gain."""
    far = [v for v in p["null_dl"] if v == v]
    key_ok = p.get("key", 0.0) >= KEY_SHARE * p["ceiling"]
    rank = 1 + sum(v <= p["dl"] for v in far)
    ok = key_ok and rank == 1 and p["dl"] < p["surface"] and p["gain"] > 0
    why = f"key {p.get('key', 0.0):.0%} of ceiling {p['ceiling']:.0%}, dl {p['dl']:.3f} rank {rank}/{len(far) + 1} among far (best far {min(far) if far else math.nan:.3f}), surface {p['surface']:.3f}, gain {p['gain']:+.3f}, held {p['held']:.3f} (clean ceiling {p['clean']:.3f})"
    return ok, why


def hand_verdict2(h: dict, plants: dict, pool_dl: list[float]) -> tuple[str, str]:
    """Version 2 verdict of a reading of a hand (or a pseudo-hand) given its machine's plants and the dl of its null pool."""
    checks = {lang: plant_reads2(p) for lang, p in plants.items()}
    pool = [v for v in pool_dl if v == v]
    z = -mad_z(-h["dl"], [-v for v in pool]) if len(pool) >= 3 else math.nan
    below = bool(pool) and h["dl"] < min(pool)
    gain_floor = GAIN_SHARE * min(p["gain"] for p in plants.values())
    why = f"dl {h['dl']:.3f} (pool n {len(pool)}: median {statistics.median(pool) if pool else math.nan:.3f}, best {min(pool) if pool else math.nan:.3f}, z {z:+.1f}), surface {h['surface']:.3f}, gain {h['gain']:+.3f} (floor {gain_floor:+.3f} = {GAIN_SHARE} x the plants' lowest)"
    if not all(ok for ok, _ in checks.values()):
        return "undecidable", why
    if below and h["dl"] < h["surface"] and h["gain"] >= gain_floor:
        return "reads", why
    return "does not read", why


def old_verdict(h: dict, plants: dict, pool_gain: list[float]) -> str:
    """The verdict of version 1 (plant_reads: rank among the first FAR far gains; the hand's gain above its pool by Z_READS) on any record."""
    pool = [x for x in pool_gain if x == x]
    if not all(plant_reads({**p, "nulls": [0.0] * NEAR + p["nulls"][:FAR]})[0] for p in plants.values()):
        return "undecidable"
    z = mad_z(h["gain"], pool) if len(pool) >= 3 else math.nan
    return "reads" if pool and h["gain"] > max(pool) and z >= Z_READS else "does not read"


def summary2(args: argparse.Namespace) -> None:
    paths = [Path(f) for f in args.files] if args.files else sorted(Path("checkpoints").glob(f"{PREFIX2}_*.json"))
    recs = results(paths)
    groups = {(g["hand"], g["i"]): g for g in json.loads(GROUPS_FILE.read_text())}
    parts = {(r["hand"], r["i"]): r for r in recs if "plants" in r}
    pool_dl, pool_gain = defaultdict(list), defaultdict(list)
    for r in recs:
        if "plants" not in r:
            pool_dl[r["hand"], r["program"]].append(r["dl"])
            pool_gain[r["hand"], r["program"]].append(r["gain"])
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nversion 2; {len(paths)} files, {len(parts)} of {len(groups)} groups read, {sum(map(len, pool_dl.values()))} null readings")
    table = Counter()
    for key, g in sorted(groups.items()):
        r = parts.get(key)
        if r is None:
            table[g["hand"], "missing", "missing"] += len(g["members"])
            continue
        pk = (g["hand"], g["program"])
        h = r["read"]
        verdict, why = hand_verdict2(h, r["plants"], pool_dl[pk] + pool_dl[g["hand"], -1])
        before = old_verdict(h, r["plants"], pool_gain[pk] + pool_gain[g["hand"], -1])
        table[g["hand"], before, verdict] += len(g["members"])
        print(f"\nhand {g['hand']} | {r['core']} | {len(g['members'])} cores | scribe {r['scribe']} | passed with {r['at']} | VERDICT {verdict} (version 1 on the same readings: {before})")
        for lang, p in r["plants"].items():
            ok, pw = plant_reads2(p)
            print(f"  plant {lang:8}: {'reads' if ok else 'does not read'}: {pw}")
        print(f"  hand {g['hand']}: cover {h['cover']:.3f}, best {h['lang']}, held {h['held']:.3f} (clean ceiling {h['clean']:.3f}), {why}")
        if verdict == "reads" or args.samples:
            for cipher, plain in h.get("sample", [])[:2]:
                print(f"    {cipher}\n    -> {plain}")
    print("\nVERDICTS (cores), version 1 -> version 2 on the same readings:")
    for (hand, before, after), n in sorted(table.items()):
        print(f"  hand {hand}: {before:13} -> {after:13} {n}")


def check(args: argparse.Namespace) -> None:
    """
    Step 3 of the fix: for each group of --groups (hand:i/scribe/lang/F,...) the plants of both versions, a pseudo-hand that is
    another Latin plant of the same machine (it must read), a pseudo-hand of the same machine on Latin with its
    letters shuffled (it must not read), each read with CHECK_LANGUAGES against a pool of CHECK_POOL_NEAR machines
    of the same program and CHECK_POOL_FAR of any; and the pool machines themselves, each against the rest of its
    pool, as candidates under the hand's criteria with the true machine's plants (a random machine must not read).
    """
    groups = parse_hand_groups(args.groups)
    setup(tuple(sorted({g["hand"] for g in groups})))
    print(check.__doc__.strip())
    print("PREDICTION (written before the numbers): version 2 reads the plants of most groups at every F (version 1 fails")
    print("  most of them from F 0.32 up); the second Latin plant reads under version 2 wherever the plants read, the shuffled")
    print("  one never; no pool machine reads as the candidate.")
    sp = space()
    table = Counter()
    for g in groups:
        t0 = time.time()
        pages = HANDS[g["hand"]]
        shape = hr.page_shape(pages)
        core = sp.core_at(g["i"])
        scribe = hr.scribe_of(g["scribe"])
        marker = hr.reader_marker(scribe)
        rng = random.Random(f"{SEED}/check/{g['i']}")
        print(f"\nhand {g['hand']} | {core} | scribe {g['scribe']} | F {g['f']}", flush=True)
        plants = {lang: plant_check(core, scribe, marker, lang, g["f"], shape, random.Random(f"{SEED}/plant/{g['i']}/{lang}").randrange(2**32), rng, 0, FAR2, True, None, lambda: None) for lang in CHECK_LANGUAGES}
        for lang, p in plants.items():
            ok2, why = plant_reads2(p)
            ok1 = plant_reads({**p, "nulls": [0.0] * NEAR + p["nulls"][:FAR]})[0]
            table["plant", ok1, ok2] += 1
            print(f"  plant {lang:8}: v1 {'reads' if ok1 else 'no'}, v2 {'reads' if ok2 else 'no'}: {why}", flush=True)
        pool_cores = random_cores(core, marker, rng, CHECK_POOL_NEAR, CHECK_POOL_FAR)
        words = HELD["latin"]
        letters = list("".join(words))
        random.Random(f"{SEED}/shuffle/{g['i']}").shuffle(letters)
        shuffled, k = [], 0
        for w in words:
            shuffled.append("".join(letters[k : k + len(w)]))
            k += len(w)
        for name, source in (("second latin plant", words), ("shuffled latin", shuffled)):
            text, _ = hr.plant(core, scribe, "latin", g["f"], shape, source, random.Random(f"{SEED}/pseudo/{g['i']}/{name}").randrange(2**32))
            h = read(core, marker, text, CHECK_LANGUAGES, rng)
            h["surface"] = round(text_stats(text)["surface"], 4)
            pool = [read(c, NONE, text, CHECK_LANGUAGES, rng) for c in pool_cores]
            v2, why = hand_verdict2(h, plants, [x["dl"] for x in pool])
            v1 = old_verdict(h, plants, [x["gain"] for x in pool])
            table[name, v1, v2] += 1
            floor = GAIN_SHARE * min(p["gain"] for p in plants.values())
            stand = 0
            for j, x in enumerate(pool):
                rest = [y["dl"] for k2, y in enumerate(pool) if k2 != j]
                if x["dl"] < min(rest) and x["dl"] < h["surface"] and x["gain"] >= floor:
                    stand += 1
            table[f"{name}: pool machines reading as the candidate", stand] += 1
            print(f"  {name}: v1 {v1}, v2 {v2}: cover {h['cover']:.3f} held {h['held']:.3f} {why}; pool machines that read as the candidate (dl below the rest and the surface, gain >= the floor): {stand} of {len(pool)}", flush=True)
            print("    pool dl/gain: " + "  ".join(f"{x['dl']:.2f}/{x['gain']:+.2f}" for x in pool), flush=True)
        print(f"  {time.time() - t0:.0f} s", flush=True)
    print("\nCHECK TABLE (what, version 1, version 2): count")
    for key, n in sorted(table.items(), key=str):
        print(f"  {key}: {n}")


NT_ROUNDS = 3
NT_STEPS = 8000
NT_PHI = (0.02, 0.6)
NT_PHI0 = 0.25


def nt_padded(streams: list[list[int]], m: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    n = len(streams)
    t = max((len(s) for s in streams), default=0)
    cells = np.zeros((n, max(1, t)), dtype=np.int64)
    lengths = np.array([len(s) for s in streams], dtype=np.int64)
    for k, s in enumerate(streams):
        cells[k, : len(s)] = s
    return cells, m[cells], lengths


def nt_costs(m: np.ndarray, streams: list[list[int]], real: list[list[bool]] | None, n_cells: int) -> tuple[np.ndarray, np.ndarray]:
    """-log2 e(c | m(c)) and -log2 q(c): emission from the real tokens, the null distribution from the null ones (all tokens when none)."""
    ur, un = np.zeros(n_cells), np.zeros(n_cells)
    for k, s in enumerate(streams):
        for j, c in enumerate(s):
            if real is None or real[k][j]:
                ur[c] += 1
            if real is None or not real[k][j]:
                un[c] += 1
    ur += 0.1
    un += 0.1
    big = np.bincount(m[:n_cells], weights=ur, minlength=m.max() + 1)
    emit = -np.log2(ur / big[m[:n_cells]])
    q = -np.log2(un / un.sum())
    return emit, q


def nt_viterbi(model: hr.Trigram, m: np.ndarray, streams: list[list[int]], phi: float, emit: np.ndarray, q: np.ndarray) -> tuple[list[list[bool]], float]:
    """The cheapest labelling of every token as letter (True) or null, and its total bits."""
    nll = -model.logp
    s_n = nll.shape[0]
    b = model.boundary
    cells, letters, lengths = nt_padded(streams, m)
    n, t_max = cells.shape
    v = np.full((n, s_n, s_n), np.inf)
    v[:, b, b] = 0.0
    flags = np.zeros((n, t_max, s_n), dtype=bool)
    back = np.zeros((n, t_max, s_n), dtype=np.int16)
    real_c = -math.log2(1 - phi) + emit
    null_c = -math.log2(phi) + q
    for t in range(t_max):
        idx = np.nonzero(lengths > t)[0]
        if not idx.size:
            break
        x, c = letters[idx, t], cells[idx, t]
        va = v[idx]
        cand = va + nll[:, :, x].transpose(2, 0, 1)
        best_a = cand.argmin(axis=1)
        real = np.take_along_axis(cand, best_a[:, None, :], axis=1)[:, 0, :] + real_c[c][:, None]
        vn = va + null_c[c][:, None, None]
        k = np.arange(idx.size)
        col = vn[k, :, x]
        flag = real < col
        vn[k, :, x] = np.where(flag, real, col)
        v[idx] = vn
        flags[idx, t] = flag
        back[idx, t] = best_a
    end = v + nll[:, :, b][None]
    flat = end.reshape(n, -1).argmin(axis=1)
    total = float(end.reshape(n, -1)[np.arange(n), flat].sum())
    labels = []
    for k in range(n):
        s1, s2 = divmod(int(flat[k]), s_n)
        lab = [False] * int(lengths[k])
        for j in range(int(lengths[k]) - 1, -1, -1):
            if s2 == letters[k, j] and flags[k, j, s1]:
                lab[j] = True
                s1, s2 = int(back[k, j, s1]), s1
        labels.append(lab)
    return labels, total


def nt_forward(model: hr.Trigram, m: np.ndarray, streams: list[list[int]], phi: float, emit: np.ndarray, q: np.ndarray) -> float:
    """Total bits of the streams summed over every labelling (the mixture's description length)."""
    p = np.exp2(model.logp)
    s_n = p.shape[0]
    b = model.boundary
    cells, letters, lengths = nt_padded(streams, m)
    n, t_max = cells.shape
    alpha = np.zeros((n, s_n, s_n))
    alpha[:, b, b] = 1.0
    logz = np.zeros(n)
    pr = (1 - phi) * np.exp2(-emit)
    pn = phi * np.exp2(-q)
    for t in range(t_max):
        idx = np.nonzero(lengths > t)[0]
        if not idx.size:
            break
        x, c = letters[idx, t], cells[idx, t]
        a = alpha[idx]
        v = np.einsum("kab,kab->kb", a, p[:, :, x].transpose(2, 0, 1))
        an = a * pn[c][:, None, None]
        k = np.arange(idx.size)
        an[k, :, x] += pr[c][:, None] * v
        z = an.sum(axis=(1, 2))
        an /= z[:, None, None]
        logz[idx] += np.log2(z)
        alpha[idx] = an
    logz += np.log2((alpha * p[:, :, b][None]).sum(axis=(1, 2)))
    return float(-logz.sum())


def nt_anneal_from(model: hr.Trigram, words: list[list[int]], n_cells: int, m0: np.ndarray, rng: random.Random, steps: int) -> np.ndarray:
    tri = hr.triples(words, n_cells)
    freq = Counter(x for w in words for x in w)
    u = np.array([freq[c] for c in range(n_cells)], dtype=np.float64)
    letters = len(model.letters)
    m = m0.copy()
    cur = hr.code_bits(model, m, tri, u, n_cells)
    t0, t1 = hr.T0 / 4, hr.T1
    for step in range(steps):
        temp = t0 * (t1 / t0) ** (step / steps)
        x = rng.randrange(n_cells)
        if rng.random() < hr.SWAP:
            y = rng.randrange(n_cells)
            m[x], m[y] = m[y], m[x]
            undo = (x, y, None)
        else:
            undo = (x, None, m[x])
            m[x] = rng.randrange(letters)
        s = hr.code_bits(model, m, tri, u, n_cells)
        if s <= cur or rng.random() < math.exp((cur - s) / temp):
            cur = s
        elif undo[1] is not None:
            m[x], m[y] = m[y], m[x]
        else:
            m[x] = undo[2]
    return m


def nt_fit(model: hr.Trigram, even: list[list[int]], n_cells: int, rng: random.Random, m0: np.ndarray | None = None) -> tuple[np.ndarray, float, list]:
    m = hr.anneal(model, even, n_cells, rng)[0] if m0 is None else m0
    phi = NT_PHI0
    real = None
    for _ in range(NT_ROUNDS):
        emit, q = nt_costs(m, even, real, n_cells)
        real, _ = nt_viterbi(model, m, even, phi, emit, q)
        tokens = sum(map(len, real))
        phi = min(NT_PHI[1], max(NT_PHI[0], 1 - sum(map(sum, real)) / max(1, tokens)))
        kept = [[c for c, r in zip(s, lab) if r] for s, lab in zip(even, real)]
        m = nt_anneal_from(model, kept, n_cells, m, rng, NT_STEPS)
    return m, phi, real


def nt_held(model: hr.Trigram, m: np.ndarray, odd: list[list[int]], phi: float, n_cells: int) -> float:
    emit, q = nt_costs(m, odd, None, n_cells)
    events = sum(map(len, odd)) + len(odd)
    return nt_forward(model, m, odd, phi, emit, q) / events


def nulltarget(args: argparse.Namespace) -> None:
    """
    The null target of the controller's hypothesis, tried where it can only win: Latin held-out letters as cells (a
    random injective key, lines of 20 letters), random nulls inserted at F (a null = a random letter's cell, as the
    nulls of measure 2), read by the trigram of version 1 and by the trigram with nulls (nt_*: every cell is a letter
    or a null that leaves the context and pays -log2 phi + its unigram; hard EM: Viterbi labels, the map annealed on
    the letters, NT_ROUNDS rounds from version 1's map; held-out = the mixture summed over every labelling on the odd
    lines). If the null target is the fix, its gain (shuffled minus held) stays near F 0's as F grows.
    """
    words = sg.language_words("latin")
    cut = int(hr.TRAIN * len(words))
    model = hr.Trigram(hr.streams(words[:cut]))
    hr.MODELS["latin"] = model
    text = "".join(words[cut : cut + 3000])
    rng = random.Random(1)
    letters = sorted(set(text))
    cells = list(range(len(letters)))
    rng.shuffle(cells)
    key = dict(zip(letters, cells))
    n_cells = len(letters)
    print(nulltarget.__doc__.strip())
    print("PREDICTION (written before the numbers): the null target lowers the held-out bits under nulls but does not keep the gain.")
    for f in (0.0, 0.3, 0.5):
        t0 = time.time()
        lines = []
        nulls = random.Random(2)
        for i in range(0, len(text), 20):
            s = []
            for ch in text[i : i + 20]:
                s.append(key[ch])
                while nulls.random() < f:
                    s.append(key[nulls.choice(letters)])
            lines.append(s)
        even, odd = lines[0::2], lines[1::2]
        sh_e, sh_o = hr.line_shuffled(even, rng), hr.line_shuffled(odd, rng)
        old = hr.fit_held(even, odd, ("latin",), n_cells, rng)
        old_s = hr.fit_held(sh_e, sh_o, ("latin",), n_cells, rng)
        m, phi, _ = nt_fit(model, even, n_cells, rng, old["m"])
        h2 = nt_held(model, m, odd, phi, n_cells)
        ms, phis, _ = nt_fit(model, sh_e, n_cells, rng, old_s["m"])
        h2s = nt_held(model, ms, sh_o, phis, n_cells)
        inv_key = {c: ch for ch, c in key.items()}
        k_old = np.mean([model.letters[old["m"][c]] == inv_key[c] for s in odd for c in s])
        k_new = np.mean([model.letters[m[c]] == inv_key[c] for s in odd for c in s])
        print(f"F {f}: version 1 held {old['held']:.3f} shuffled {old_s['held']:.3f} gain {old_s['held'] - old['held']:+.3f} key {k_old:.0%} | null target held {h2:.3f} shuffled {h2s:.3f} gain {h2s - h2:+.3f} phi {phi:.2f} / {phis:.2f} key {k_new:.0%}  ({time.time() - t0:.0f} s)", flush=True)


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
    p.add_argument("what", choices=("jobs", "part", "null", "summary", "probe", "check", "nulltarget"))
    p.add_argument("--version", type=int, default=1, choices=(1, 2), help="1: the verdict of 24 Oct (survread); 2: dl a unit against the surface and far machines (survdl)")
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
    if args.what == "summary" and args.version == 2:
        summary2(args)
        return
    {"jobs": jobs, "part": part, "null": null, "summary": summary, "probe": probe, "check": check, "nulltarget": nulltarget}[args.what](args)


if __name__ == "__main__":
    main()
