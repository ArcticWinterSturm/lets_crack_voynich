"""
The sieve of machines with every axis as a pool family (RemoteFox, 22 Oct 2026: "build something that tests all of
them, as several families if need be, put it into the pool and learn something"; every scribe may have used his own
setting and algorithm, so the conditions are judged PER HAND). The machine, readback and targets are sieve_axes.py.

Question  which values of which axes can the mechanism have, per hand: which cores (program x rule x cell x quarter
          automaton) survive floor 1, the readback and floors 2+3 for hand 1, 2, 3, and with which scribe.
Floors    in order, the cheapest first: floor 1 (static on the program with the core's output control,
          sieve_grammar.floor1 against the widest hand band), readback (sieve_axes.judge_readback: some of 3 keys
          reads back with amb2 <= 0.10; --readback: mark = floors 2+3 for every floor-1 survivor, cut = only for
          the cores that read back, complement = only for those that do not; cut + complement = mark, without a
          core run twice; RemoteFox 23 Oct: cut first, the complement after it), floors 2+3 per hand (sieve_axes.floors23: SCRIBES_PER_CORE scribe settings drawn from the 672
          of sieve_axes.SCRIBES by the core's seed, the same ones for every hand; a hand passes when some setting
          gives, in some language at some F of (0.14, 0.23, 0.32, 0.41, 0.5), ONE text with every kept condition
          inside the hand's band). A core that fails floor 1 is not tried further. The summary and the cost count
          survivors twice: without the readback and with it. Hands 4 and 5 have no targets (544 and 874 words):
          undecidable, never cut; a hand whose floors 2+3 cut under POWER is reported as undecidable too.
          MARK_ONLY (RemoteFox 23 Oct 2026: M11 for hand 2): a kept condition that marks the hand, never cuts it; the
          record keeps its value and the verdict with it as a cut ("full"), and the exception it was made under ("mo").
Kept      the conditions of floors 2+3 the check kept (scripts/sieve_pool_check.json via sieve_data, or --kept); run refuses without a passed check.
Space     a preset of SPACES: program lengths x rules (driver x k; l2x with the drivers of 23 Oct 2026, autokey,
          prevfirst and the word skip, sieve_axes.NEW_DRIVERS; l3k5 only k 0, 1, 3, 6, 10, the places of o l r k t
          on the row, row_shift_geometry.py) x cell/automaton (sieve_axes.automata: 4 without an
          automaton, 4 graphs x 3 triggers x 3 controls x 3 cell rules with one). The cores are visited in an affine
          permutation of their index, so the first shards are a uniform sample and the summary is valid at any point.
Check     (check) planted machines over every value of every new axis (cell, graph, trigger, control, in and out ring,
          out mode arc, every driver incl. those of 23 Oct, every marker setting, null, state, q, unit C), each a
          readable machine; a plant of a new driver (sieve_axes.NEW_DRIVERS) also has its text read with the turns of
          its twin without the axis (sieve_axes.twin_of): that must fail, or the sieve does not see the axis: floor 1
          against its own M19/M22; readback in >= 95 % of SEEDS seeds; floors 2+3 against the plant's OWN text (its hand's
          shape, its scribe, F drawn in [0.14, 0.5], a language drawn) +- tol: per condition P(pass) over DRAWS draws
          (a fresh key in each of the 9 languages x 5 F, as run scans them); a condition stays when every plant passes >= 95 %, then
          while some plant's joint P(pass) is under 95 % the condition whose removal raises the lowest joint most is
          dropped (sieve_grammar.check3). Negative control: a garbled machine (every cell a random o/l/d string) must
          fail the readback. Errors only local (sieve_axes). The bench (23 Oct 2026): the plant's own text is read
          with the bare bench as e e and as e (the wheel's pieces and the nulls, sieve_grammar.bench_reading), the
          band is the hull of the two (as the run's band over the manuscript's two readings, sieve_axes.bands); the
          summary prints the joint with the e e centre alone and the e centre alone beside it: the plant read with
          the bench as e must pass as with e e.
Skip      (skip-pilot, 23 Oct 2026) whether the sieve sees the FULL periodic skip (every N letters, N 2..12): 240
          cores of l2 and each with a skip, cut mode, beside the twin with another seed as noise; if not, the axis
          belongs to the decryption, not to the sieve (skip-pilot-summary).
Summary   (summary) the records of the shards (checkpoints or RESULT lines): the share each floor cuts; per hand the
          survival share by every axis value (what the mechanism must have, by hand), the scribe values of the
          passing settings, the cores that survive for several hands; survivors to sieve_pool_survivors.txt.
          A record made under another MARK_ONLY is left out of the hands it concerns (redo-jobs lists their jobs).

What RemoteFox said vs what the agent added: sieve_axes.py docstring; here the agent chose SCRIBES_PER_CORE (a
lower bound on survival: a core with an untried passing scribe is counted as cut), POWER, the order of floors.

Run from data/ (the check and the pilot in the pool by try, parts <= 1 h; the summaries locally):
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --timeout 3600 ../scripts/sieve_pool.py check --plants 0:5   (check-jobs lists the parts)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py check-summary try/<part 1>.txt ... > sieve_pool_check_run.txt
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --timeout 3600 ../scripts/sieve_pool.py run --space l2 --shard 0 --shards 20000 --kept M3y,M4,...
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py jobs --space l2 --cores-per-job 100 > sieve_pool_jobs.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py summary [files] > sieve_pool_summary_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py redo-jobs sieve_pool_l2x_cut_jobs.txt > sieve_pool_l2x_cut_redo_jobs.txt
~/voynich_venv/bin/python3 ../scripts/lamac_api.py try --timeout 3600 ../scripts/sieve_pool.py skip-pilot --pairs 0:40
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_pool.py skip-pilot-summary try/<part 1>.txt ... > sieve_pool_skip_pilot_run.txt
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
import sieve_grammar as sg  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_data  # noqa: E402

SURVIVORS = Path("sieve_pool_survivors.txt")
STATUS_DIR = Path("lamac_status")
SCRIBES_PER_CORE = 4
POWER = 0.05
SEEDS = 20
DRAWS = 20
CHECK_LANGUAGES = len(sg.LANGUAGES)
KEEP = 0.95
SEED = 23
PERM_A = 2_654_435_761
CORE_SECONDS = 12.0
# Kept conditions that only mark, never cut, per hand. RemoteFox 23 Oct 2026: M11 (clustering of the 20 commonest
# words in blocks of 200) off as a cut for hand 2; after 126 jobs hand 2 had no survivor and 680 of the 934 cores that
# reached floors 2+3 failed M11 in every text. Natural texts 1.05 to 1.80, hand 2 2.2 to 2.7 (band hull 1.68 to 3.19):
# above every natural text, so the cut most likely measures the plain text (the content), not the machine.
MARK_ONLY = {"2": ("M11",)}

SPACES = {
    "full": {"lengths": (2, 3, 4), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l23": {"lengths": (2, 3), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l2": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l3": {"lengths": (3,), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS},
    "l3k5": {"lengths": (3,), "graphs": tuple(sx.GRAPHS), "drivers": sg.DRIVERS, "steps": (0, 1, 3, 6, 10)},
    "l2x": {"lengths": (2,), "graphs": tuple(sx.GRAPHS), "drivers": sx.DRIVERS},
}


class Space:
    """The cores of a preset, by index; visited in an affine permutation (a uniform sample shard by shard)."""

    def __init__(self, name: str) -> None:
        spec = SPACES[name]
        self.name = name
        self.lengths = spec["lengths"]
        self.rules = [r for r in sx.rules(spec["drivers"]) if r[1] in spec.get("steps", range(sg.STEPS))]
        self.autos = [a for a in sx.automata() if a[1] in spec["graphs"]]
        self.programs = sum(sx.program_count(n) for n in self.lengths)
        self.size = self.programs * len(self.rules) * len(self.autos)
        self.a = PERM_A
        while math.gcd(self.a, self.size) != 1:
            self.a += 2

    def core(self, position: int) -> tuple[int, sx.Core]:
        index = (self.a * position + 7) % self.size
        rest, auto = divmod(index, len(self.autos))
        prog, rule = divmod(rest, len(self.rules))
        program = sx.program_at(prog, self.lengths)
        return index, sx.Core(program, *self.rules[rule], *self.autos[auto])

    def shard(self, shard: int, shards: int) -> range:
        return range(shard * self.size // shards, (shard + 1) * self.size // shards)


_DEVICES: dict[sg.Program, sx.Device] = {}
_FLOOR1: dict[tuple, list[str]] = {}


def device_of(program: sg.Program) -> sx.Device:
    if program not in _DEVICES:
        if len(_DEVICES) > 64:
            _DEVICES.clear()
        _DEVICES[program] = sx.Device(sg.wheel(), program)
    return _DEVICES[program]


def kept_conditions() -> list[str]:
    data = sieve_data.load("sieve_pool_check")
    if not data.get("passed"):
        raise SystemExit("scripts/sieve_pool_check.json: the check did not pass, nothing runs")
    return data["kept"]


def scribes_for(seed: int, n: int = SCRIBES_PER_CORE) -> list[sx.Scribe]:
    return random.Random(seed).sample(sx.SCRIBES, n)


READBACK_MODES = ("mark", "cut", "complement")


def mark_only(kept: list[str]) -> dict[str, list[str]]:
    """MARK_ONLY limited to the kept conditions, per hand with any: what the records carry as "mo"."""
    return {h: [c for c in cs if c in kept] for h, cs in MARK_ONLY.items() if any(c in kept for c in cs)}


def evaluate(index: int, core: sx.Core, kept: list[str], scribes: int = SCRIBES_PER_CORE, readback: str = "mark") -> dict:
    """
    Floor 1, readback, floors 2+3 per hand; the compact record of a core. The readback (rb, rbp) is not verified yet
    (FAKTA I158): mark runs floors 2+3 for every floor-1 survivor; cut only for a core that reads back; complement
    only for one that does not (the other cores of a complement run carry "in_cut": they are the cut run's).

    MARK_ONLY: for a hand with mark-only conditions the verdict p (and s, at, m1, fails) is over the other kept
    conditions; the scan runs as with every kept condition (the same texts and random draws, so the hands after it
    stay bit for bit), "full" says whether some text passed every kept condition (the verdict before the exception),
    "mk" per marked condition [its value in the passing text, inside the band there, texts inside of those measured].
    The record carries the exception it was made under as "mo".
    """
    t0 = time.time()
    seed = SEED * 1_000_003 + index
    out: dict = {"i": index, "core": str(core)}
    device = device_of(core.program)
    moves_output = core.graph != "none" and core.control in ("output", "both")
    key = (core.program, core.cell, moves_output)
    if key not in _FLOOR1:
        _FLOOR1[key] = sx.floor1(sx.static(device, core))
    out["f1"] = _FLOOR1[key]
    if out["f1"]:
        out["sec"] = round(time.time() - t0, 2)
        return out
    rb = sx.judge_readback(device, core, seed)
    out["rb"] = round(rb["amb2"], 3)
    out["lost"] = round(rb["lost"], 3)
    out["rbp"] = rb["passed"]
    out["rb_sec"] = round(time.time() - t0, 2)
    if (readback == "cut" and not rb["passed"]) or (readback == "complement" and rb["passed"]):
        out["sec"] = out["rb_sec"]
        if readback == "complement":
            out["in_cut"] = True
        return out
    rng = random.Random(seed)
    mo = mark_only(kept)
    hands = {}
    for hand in sx.HANDS:
        marks = mo.get(hand, [])
        fails: set[str] | None = None
        rec = {"p": False, "t": 0}
        mk = {c: [None, False, 0, 0] for c in marks}
        for scribe in scribes_for(seed, scribes):
            r = floors23_m1(device, core, scribe, hand, kept, rng, marks)
            rec["t"] += r["texts"]
            if marks:
                for c in marks:
                    mk[c][2] += r["mk"][c][0]
                    mk[c][3] += r["mk"][c][1]
                if r["cut"]["passed"] and not rec["p"]:
                    rec.update(p=True, s=str(scribe), at=r["cut"]["at"], m1=r["cut"]["m1"])
                    for c in marks:
                        mk[c][:2] = r["cut"]["mk"][c]
                elif not rec["p"]:
                    fails = set(r["cut"]["fails"]) if fails is None else fails & set(r["cut"]["fails"])
            elif r["passed"]:
                rec.update(p=True, s=str(scribe), at=r["at"], m1=r["m1"])
            else:
                fails = set(r["fails"]) if fails is None else fails & set(r["fails"])
            if r["passed"]:
                break
        if not rec["p"]:
            rec["fails"] = sorted(fails or ())
        if marks:
            rec["full"] = r["passed"]
            rec["mk"] = mk
        hands[hand] = rec
    if mo:
        out["mo"] = mo
    out["hands"] = hands
    out["sec"] = round(time.time() - t0, 2)
    return out


def floors23_m1(device: sx.Device, core: sx.Core, scribe: sx.Scribe, hand: str, kept: list[str], rng: random.Random, marks: list[str] = ()) -> dict:
    """
    sieve_axes.floors23, and whether the seam M1 is inside the hand's band in SOME text of the scan (M1 on its own,
    not jointly: the check kept it at 95 % alone and dropped it from the joint set over one plant). Once the kept
    conditions pass, the scan goes on for M1 alone until found.

    marks (MARK_ONLY of the hand): the scan, its texts and its random draws stay those of every kept condition (the
    return without "cut" is the verdict with them); "cut" is the verdict over the kept conditions but the marks, taken
    at its first passing text of the same scan, with the marks' [value, inside] there; "mk" counts per mark the texts
    it was inside of those measured.
    """
    band = sx.bands()[hand]
    want = set(kept) | {"M1"}
    cut = [c for c in kept if c not in marks]
    order = list(sg.LANGUAGES)
    rng.shuffle(order)
    fails_every: set[str] | None = None
    cut_fails: set[str] | None = None
    cut_at = None
    cut_mk: dict[str, list] = {}
    mk = {c: [0, 0] for c in marks}
    texts = 0
    passed_at = None
    m1 = False

    def result(passed: bool, at: str | None = None) -> dict:
        r = {"passed": True, "texts": texts, "at": at, "m1": m1} if passed else {"passed": False, "texts": texts, "fails": sorted(fails_every or ())}
        if marks:
            r["mk"] = mk
            r["cut"] = {"passed": True, "at": cut_at, "m1": m1, "mk": cut_mk} if cut_at else {"passed": False, "fails": sorted(cut_fails or ())}
        return r

    for group in order:
        key_seed = rng.randrange(2**31)
        for f in sx.AXIS_F:
            pages, _ = sx.generate(device, core, scribe, group, f, random.Random(key_seed), hand)
            values = st.measures(pages, rng, want if passed_at is None else {"M1"})
            texts += 1
            m1 = m1 or sg.inside(values["M1"], *band["M1"])
            if passed_at is None:
                fails = {c for c in kept if not sg.inside(values[c], *band[c])}
                fails_every = fails if fails_every is None else fails_every & fails
                if not fails:
                    passed_at = f"{group} F {f}"
                if marks:
                    for c in marks:
                        mk[c][0] += c not in fails
                        mk[c][1] += 1
                    if cut_at is None:
                        cf = fails - set(marks)
                        cut_fails = cf if cut_fails is None else cut_fails & cf
                        if not cf:
                            cut_at = f"{group} F {f}"
                            cut_mk = {c: [round(values[c], 4), c not in fails] for c in marks}
            if passed_at is not None and m1:
                return result(True, passed_at)
    return result(passed_at is not None, passed_at)


class Progress:
    """The status head in the form lamac_view.PROGRESS reads (as solver_kolo.Progress)."""

    def __init__(self, name: str, total: int, done: int) -> None:
        self.name, self.total, self.done, self.start_done = name, total, done, done
        self.started = time.time()

    def put(self, what: str, force: bool = False) -> None:
        import lamac

        elapsed = time.time() - self.started
        speed = (self.done - self.start_done) / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / speed / 60:.0f} min" if speed > 0 else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        head = f"{self.name} @{lamac.machine_name()}  sieve {self.done}/{self.total} {what}  {pct:.0f}%  {speed:,.3f} conf/s  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        lamac.put_status(self.name, head + "\n", STATUS_DIR, force=force)


def save(path: Path, state: dict, force: bool) -> None:
    import lamac

    data = json.dumps(state).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    lamac.push_checkpoint_bytes(path.stem, data, force=force)


def run(args: argparse.Namespace) -> None:
    import lamac

    kept = args.kept.split(",") if args.kept else kept_conditions()
    space = Space(args.space)
    positions = space.shard(args.shard, args.shards)
    if args.limit:
        positions = positions[: args.limit]
    name = status_name(args) or f"sieve_pool_{args.space}_{args.shard}of{args.shards}"
    state = {"space": args.space, "shard": args.shard, "shards": args.shards, "kept": kept, "mark_only": mark_only(kept), "records": [], "finished": False}
    if args.checkpoint:
        lamac.pull_checkpoint(args.checkpoint)
        if args.checkpoint.exists():
            old = json.loads(args.checkpoint.read_text())
            if old.get("mark_only", {}) == state["mark_only"]:
                state = old
            else:
                print(f"checkpoint made under mark-only {old.get('mark_only', {})}, now {state['mark_only']}: {len(old['records'])} records dropped, the shard starts afresh", flush=True)
    lamac.install_stop()
    print(__doc__.split("\n\n")[0].strip())
    print(f"space {space.name}: {space.size:,} cores; shard {args.shard}/{args.shards}: {len(positions)} cores, {len(state['records'])} done; kept {', '.join(kept)}", flush=True)
    progress = Progress(name, len(positions), len(state["records"]))
    for position in positions[len(state["records"]) :]:
        if lamac.stop_requested():
            if args.checkpoint:
                save(args.checkpoint, state, force=True)
            progress.put("stopped", force=True)
            sys.exit(lamac.STOPPED)
        index, core = space.core(position)
        rec = evaluate(index, core, kept, readback=args.readback)
        state["records"].append(rec)
        print("RESULT " + json.dumps(rec), flush=True)
        progress.done += 1
        progress.put("cores")
        if args.checkpoint:
            save(args.checkpoint, state, force=False)
    state["finished"] = True
    if args.checkpoint:
        save(args.checkpoint, state, force=True)
    progress.put("done", force=True)
    report(state["records"])


VARIANTS = (("kept conditions", "plain"), ("+ readback as a cut", "readback"), ("+ M1 on its own", "m1"), ("+ marked as a cut", "full"))


def stale(r: dict, hand: str) -> bool:
    """A record whose floors 2+3 for the hand ran under another MARK_ONLY than now (records before it carry no "mo")."""
    return "hands" in r and r.get("mo", {}).get(hand, []) != list(MARK_ONLY.get(hand, ()))


def alive(r: dict, hand: str, variant) -> bool:
    """
    variant: plain / readback (also the readback mark) / m1 (also M1 inside in some text; None when not recorded) /
    full (also the MARK_ONLY conditions as a cut, the verdict before the exception). A stale record is never alive.
    """
    if variant is True:
        variant = "readback"
    elif variant is False:
        variant = "plain"
    ok = "hands" in r and not stale(r, hand) and r["hands"][hand]["p"]
    if variant == "readback":
        return ok and r.get("rbp", False)
    if variant == "m1":
        return ok and r["hands"][hand].get("m1", False)
    if variant == "full":
        return ok and r["hands"][hand].get("full", True)
    return ok


def cost(records: list[dict]) -> None:
    """
    Core-seconds a core and the cores left for each variant, from the same records: a readback cut skips floors 2+3;
    M1 on its own is scanned for in the run (records without it, from before, cannot say: counted apart).
    """
    f23 = [r["sec"] - r["rb_sec"] for r in records if "hands" in r]
    rb = [r["rb_sec"] for r in records if "rb_sec" in r]
    with_m1 = [r for r in records if "hands" not in r or any("m1" in r["hands"][h] or not r["hands"][h]["p"] for h in sx.HANDS)]
    print(f"\n  COST from {len(records)} cores: floor 1 + readback {statistics.fmean(rb) if rb else 0:.2f} s a floor-1 survivor, floors 2+3 {statistics.fmean(f23) if f23 else 0:.1f} s a core that reaches them")
    for label, variant in VARIANTS:
        rows = with_m1 if variant == "m1" else records
        if variant == "full":
            continue
        secs = [r["rb_sec"] if variant == "readback" and "rb_sec" in r and not r.get("rbp", False) else r["sec"] for r in rows]
        if not secs:
            print(f"   {label}: no records that hold it")
            continue
        mean = statistics.fmean(secs)
        left = statistics.fmean(any(alive(r, h, variant) for h in sx.HANDS) for r in rows)
        print(f"   {label} (n {len(rows)}): {mean:.2f} core-s a core (median {statistics.median(secs):.2f}, max {max(secs):.0f}); a job of {max(1, int(1200 / mean))} cores ~ 20 min; left for some hand {left:.2%}")
        for name in SPACES:
            space = Space(name)
            core_s = space.size * mean
            print(f"     space {name:5}: {space.size:>15,} cores x {mean:.2f} s = {core_s / 3600:,.0f} core-h = {core_s / 86400 / 60:,.1f} days of a 60-slot pool; {space.size * left:,.0f} cores left")


def report(records: list[dict]) -> None:
    n = len(records)
    if not n:
        print("  no records")
        return
    f1 = [r for r in records if not r["f1"]]
    reached = [r for r in f1 if "hands" in r]
    rbp = [r for r in f1 if r.get("rbp")]
    print(f"\n  floor 1 cuts {n - len(f1)} of {n} = {(n - len(f1)) / n:.1%}; reasons " + ", ".join(f"{k} {v}" for k, v in Counter(x for r in records for x in r["f1"]).most_common()))
    print(f"  readback (a mark, not verified, FAKTA I158) would cut {len(f1) - len(rbp)} of {len(f1)} floor-1 survivors = {(len(f1) - len(rbp)) / max(1, len(f1)):.1%}")
    for hand in sx.HANDS:
        old = [r for r in reached if stale(r, hand)]
        if old:
            print(f"  hand {hand}: {len(old)} records that reached floors 2+3 under another mark-only (before {', '.join(MARK_ONLY.get(hand, ())) or 'it'} was lifted) LEFT OUT of this hand (its cores counted as not surviving; send their jobs again)")
        fresh = [r for r in reached if not stale(r, hand)]
        if reached and not fresh:
            print(f"  hand {hand}: no record under today's mark-only reached floors 2+3")
            continue
        ok = [r for r in fresh if r["hands"][hand]["p"]]
        cut = 1 - len(ok) / max(1, len(fresh))
        power = "" if cut >= POWER or not fresh else "  UNDECIDABLE (no power)"
        fails = Counter(c for r in fresh if not r["hands"][hand]["p"] for c in r["hands"][hand].get("fails", ()))
        alive_n = {v: sum(alive(r, hand, v) for r in records) for _, v in VARIANTS}
        print(f"  hand {hand}: floors 2+3 cut {len(fresh) - len(ok)} of {len(fresh)} = {cut:.1%}{power}; survive of {n}: " + ", ".join(f"{label} {alive_n[v]} = {alive_n[v] / n:.2%}" for label, v in VARIANTS) + "; failing in every text: " + ", ".join(f"{c} {k}" for c, k in fails.most_common(8)))
        for c in MARK_ONLY.get(hand, ()):
            mk = [r["hands"][hand]["mk"][c] for r in fresh]
            out_there = sum(not r["hands"][hand]["mk"][c][1] for r in ok)
            print(f"    {c} only marks hand {hand}: of its {len(ok)} floors-2+3 survivors {c} is outside the band in the passing text of {out_there}, and {len(ok) - sum(r['hands'][hand]['full'] for r in ok)} pass no text with {c} as a cut; {c} inside in {sum(m[2] for m in mk)} of {sum(m[3] for m in mk)} measured texts")
    print(f"  hands {', '.join(sx.UNDECIDABLE_HANDS)}: undecidable (no targets), never cut")


def summary(args: argparse.Namespace) -> None:
    records = load_records(args.files)
    print("SUMMARY of the sieve pool: survivors per hand and axis value (share of all cores of the value that survive")
    print("every floor for the hand; n = cores with the value). A lower bound: SCRIBES_PER_CORE scribe settings a core.")
    report(records)
    if not records:
        return
    cost(records)
    axes = defaultdict(lambda: defaultdict(lambda: Counter()))
    for r in records:
        values = sx.axis_values(sx.parse_core(r["core"]))
        for axis, v in values.items():
            axes[axis][v]["n"] += 1
            for hand in sx.HANDS:
                for _, with_rb in VARIANTS:
                    axes[axis][v][hand, with_rb] += alive(r, hand, with_rb)
    print("\n  SURVIVAL BY AXIS VALUE, % of the value's cores, hand 1 / 2 / 3, " + " || ".join(label for label, _ in VARIANTS) + " (- = none)")
    for axis in ("length", "in_ring", "in", "out_ring", "out_mode", "driver", "cell", "graph", "trigger", "control"):
        print(f"   {axis}:")
        for v, c in sorted(axes[axis].items()):
            cols = [" / ".join(f"{100 * c[h, w] / c['n']:5.2f}" if c[h, w] else "    -" for h in sx.HANDS) for _, w in VARIANTS]
            print(f"     {v:14} n {c['n']:6}  " + "  ||  ".join(cols))
    print("\n  SCRIBE VALUES of the passing settings, per hand (counts):")
    for hand in sx.HANDS:
        sc = defaultdict(Counter)
        for r in records:
            if alive(r, hand, False):
                s = r["hands"][hand]["s"].split()
                vals = {"unit": s[0], "null": s[2], "nullstate": s[4], "q": s[6], "marker": " ".join(s[8:])}
                for k, v in vals.items():
                    sc[k][v] += 1
        print(f"   hand {hand}: " + "; ".join(f"{k} " + ", ".join(f"{v} {c}" for v, c in cs.most_common()) for k, cs in sc.items()))
    for label, w in VARIANTS:
        combos = Counter(tuple(h for h in sx.HANDS if alive(r, h, w)) for r in records)
        print(f"\n  CORES BY THE SET OF HANDS THEY SURVIVE FOR, {label}: " + ", ".join(f"{'+'.join(k) or 'none'} {v}" for k, v in sorted(combos.items(), key=lambda x: (-len(x[0]), x[0]))))
    kept_rows = [r for r in records if any(alive(r, h, False) for h in sx.HANDS)]
    SURVIVORS.write_text("\n".join(f"{r['core']} | hands {'+'.join(h for h in sx.HANDS if alive(r, h, False))} | readback amb2 {r.get('rb')} {'pass' if r.get('rbp') else 'FAIL'}" for r in kept_rows) + "\n")
    print(f"\n  survivors without readback (any hand) listed in {SURVIVORS} with the readback mark: {len(kept_rows)}")


def load_records(files: list[str]) -> list[dict]:
    """
    One record a core from the checkpoints or RESULT lines; a cut run and its complement are merged: the record where
    floors 2+3 ran wins, a complement's "in_cut" placeholder never does, one under today's MARK_ONLY beats a stale one.
    """
    best: dict[int, dict] = {}
    paths = [Path(f) for f in files] if files else sorted(Path("checkpoints").glob("sieve_pool_*.json")) + sorted(Path(".").glob("lamac_sieve_pool_*_run.txt"))
    for path in paths:
        if path.suffix == ".json":
            recs = json.loads(path.read_text()).get("records", [])
        else:
            recs = (json.loads(line[7:]) for line in path.read_text().splitlines() if line.startswith("RESULT "))
        for r in recs:
            old = best.get(r["i"])
            if old is None or ("hands" in r and "hands" not in old) or (old.get("in_cut") and not r.get("in_cut")) or (any(stale(old, h) for h in sx.HANDS) and "hands" in r and not any(stale(r, h) for h in sx.HANDS)):
                best[r["i"]] = r
    return [r for r in best.values() if not r.get("in_cut")]


JOB_TAG = {"mark": "", "cut": "cut_", "complement": "compl_"}


def redo_jobs(jobs_file: str) -> list[str]:
    """
    The lines of a job file whose checkpoint in checkpoints/ (run from data/) was made under another MARK_ONLY than
    now and holds a core that reached floors 2+3 (a shard where none did reads the same under any MARK_ONLY).
    """
    out = []
    for line in Path(jobs_file).read_text().splitlines():
        if "--job" not in line.split():
            continue
        words = line.split()
        path = Path("checkpoints") / f"{words[words.index('--job') + 1]}.json"
        if path.exists():
            state = json.loads(path.read_text())
            if state.get("mark_only", {}) != mark_only(state["kept"]) and any("hands" in r for r in state["records"]):
                out.append(line)
    return out


def job_lines(space_name: str, shards: int, readback: str = "mark") -> list[str]:
    tag = JOB_TAG[readback]
    return [f"sieve_pool: run --space {space_name} --readback {readback} --shard {i} --shards {shards} --job sieve_pool_{space_name}_{tag}{i}of{shards}" for i in range(shards)]


NEW_AXIS_PROGRAM = sg.Program((3, "item"), (), (1, "arc"))
NEW_AXIS_PLANTS = (("autokey", 3), ("prevfirst", 2), ("letter/w1+1", 2), ("letter/w1-1", 5), ("letter/w1+k", 4), ("letter/w1-k", 6))
NOT_CANDIDATES = ("M28c", "M28w")


def plants() -> list[tuple[sx.Core, sx.Scribe, str]]:
    """Readable planted machines over every value of every new axis; the scribe axes cycled over them."""
    P = sg.Program
    cores = [
        (sx.Core(P((1, "sign"), (), (1, "spoke")), "none", 0, "any"), "ring 1 writes its own sign, no turn"),
        (sx.Core(P((2, "sign"), (), (2, "spoke")), "page", 0, "beak"), "the row, beak, page"),
        (sx.Core(P((2, "item"), (), (2, "spoke")), "line", 1, "quarter"), "the row from quarter 1"),
        (sx.Core(P((3, "sign"), (), (3, "spoke")), "word", 3, "one", "inscriptions", "char", "input"), "ring 3, inscriptions after a letter on the input"),
        (sx.Core(P((2, "item"), (), (2, "spoke")), "letter", 2, "one", "inscriptions", "word", "output"), "the row, inscriptions after a word on the output"),
        (sx.Core(P((2, "item"), (), (2, "arc")), "prevword", 1, "one", "inscriptions", "line", "both"), "the row's arc, inscriptions after a line on both"),
        (sx.Core(P((1, "sign"), (), (1, "arc")), "indicator", 2, "any", "hands", "char", "input"), "ring 1 arc, hands after a letter"),
        (sx.Core(P((2, "sign"), (), (2, "arc")), "word", 1, "beak", "hands", "word", "output"), "the row's arc, hands after a word on the output"),
        (sx.Core(P((2, "sign"), (), (2, "arc")), "line", 2, "one", "hands", "line", "both"), "the row's arc, hands after a line on both"),
        (sx.Core(P((2, "item"), ("cut>aiin",), (2, "spoke")), "letter", 2, "one", "views", "word", "output"), "the row cut at aiin, views after a word"),
        (sx.Core(P((3, "sign"), (), (3, "arc")), "page", 0, "any", "views", "char", "input"), "ring 3 arc, views after a letter"),
        (sx.Core(P((2, "unit"), (), (2, "spoke")), "word", 5, "one", "views", "line", "both"), "the row by unit, views after a line"),
        (sx.Core(P((1, "item"), (), (1, "spoke")), "prevword", 0, "beak", "free", "char", "input"), "ring 1 item, free after a letter"),
        (sx.Core(P((2, "sign"), (), (2, "spoke")), "indicator", 1, "one", "free", "word", "output"), "the row, free after a word on the output"),
        (sx.Core(P((2, "item"), (), (2, "arc")), "line", 4, "beak", "free", "line", "both"), "the row's arc, free after a line on both"),
        (sx.Core(P((2, "sign"), (), (2, "spoke")), "word", 2, "any", "inscriptions", "char", "both"), "the row, inscriptions after a letter on both"),
        (sx.Core(P((1, "sign"), (), (1, "spoke")), "letter", 1, "quarter"), "ring 1, quarter 1"),
        (sx.Core(P((3, "item"), (), (4, "above")), "page", 0, "beak"), "ring 3 in, the stretch of ring 3 over ring 4 out"),
        (sx.Core(P((3, "sign"), (), (2, "below")), "line", 3, "one"), "ring 3 in, the stretch of ring 3 under the row out"),
        (sx.Core(P((1, "sign"), (), (2, "arc")), "word", 1, "one"), "ring 1 in, the row's arc out"),
        (sx.Core(P((1, "item"), (), (1, "arc")), "prevword", 2, "beak"), "ring 1 item, its arc"),
        (sx.Core(P((4, "sign"), (), (4, "spoke")), "letter", 2, "one", "inscriptions", "word", "input"), "ring 4, inscriptions after a word on the input"),
        (sx.Core(P((4, "sign"), (), (4, "arc")), "line", 2, "one", "hands", "line", "input"), "ring 4 arc, hands after a line on the input"),
    ] + [(sx.Core(NEW_AXIS_PROGRAM, d, k, "one"), f"new axis {d} on ring 3 item -> ring 1 arc (sees the turn)") for d, k in NEW_AXIS_PLANTS]
    out = []
    for i, (core, name) in enumerate(cores):
        marker, mode = sx.MARKER_SETTINGS[i % len(sx.MARKER_SETTINGS)]
        scribe = sx.Scribe(sx.UNITS_OF_C[i % 4], sx.NULLS[i % 3], sx.NULLSTATES[(i // 3) % 2], sx.QS[(i // 2) % len(sx.QS)], marker, mode)
        out.append((core, scribe, name))
    return out


class Garbled(sx.Device):
    """Every cell writes a fixed random string of 1 or 2 units over o, l, d: must not read back."""

    def compute(self, pos, turn, quarter=None):
        cell = next(i for i, ps in enumerate(self.cells) if pos in ps)
        r = random.Random(cell * 1000 + turn)
        return tuple(r.choice("old") for _ in range(r.choice((1, 2))))


def candidates() -> list[str]:
    """
    Every condition of floors 2 and 3 in sieve_targets.json but NOT_CANDIDATES: the check decides which stay
    (M28 in, decided 23 Oct 2026; M28c and M28w not decided).
    """
    return [c for c, v in sg.load_targets()["conditions"].items() if v["floor"] in (2, 3) and c not in NOT_CANDIDATES]


def centre_of(i: int) -> tuple[str, float]:
    """The language and F of plant i's own 'manuscript' (F anywhere in the range, not on the grid)."""
    rng = random.Random(SEED * 7919 + i)
    return rng.choice(sg.LANGUAGES), rng.uniform(*sg.F_RANGE)


def draw_languages(i: int, d: int) -> list[str]:
    """The languages of draw d: the plant's own first, then CHECK_LANGUAGES - 1 others (all 9 = what run scans)."""
    own = centre_of(i)[0]
    others = random.Random(SEED * 31 + i * 1009 + d).sample([g for g in sg.LANGUAGES if g != own], CHECK_LANGUAGES - 1)
    return [own] + others


def check_text(i: int, d: int, l: int, fi: int, device: sx.Device | None = None) -> dict[str, float]:
    """
    Plant i, draw d (0 = its own 'manuscript'), language l of the draw, F index fi: the values of every candidate.
    device: another Device of the plant's program (one built under sieve_grammar.bench_reading for the bench as e).
    """
    core, scribe, _ = plants()[i]
    device = device or device_of(core.program)
    if d == 0:
        rng = random.Random(SEED * 7919 + i)
        group, f = centre_of(i)
    else:
        rng = random.Random(SEED * 1_000_003 + i * 10007 + d * 101 + l)
        group, f = draw_languages(i, d)[l], sx.AXIS_F[fi]
    pages, _ = sx.generate(device, core, scribe, group, f, rng, sx.HANDS[i % 3])
    return st.measures(pages, rng, set(candidates()))


def status_name(args: argparse.Namespace) -> str | None:
    """--job in the pool, else the checkpoint's name; a try runs the script as <try name>.py, so its stem is the job."""
    if args.job:
        return args.job
    if args.checkpoint:
        return args.checkpoint.stem
    stem = Path(sys.argv[0]).stem
    return stem if stem.startswith("try_") else None


def bench_centre(i: int) -> dict[str, float]:
    """Plant i's own 'manuscript' read with the bare bench as e: the wheel's pieces and the nulls (same seed, fresh Device)."""
    core = plants()[i][0]
    with sg.bench_reading("e"):
        return check_text(i, 0, 0, 0, sx.Device(sg.wheel(), core.program))


def hull(a: tuple[float | None, float | None], b: tuple[float | None, float | None]) -> tuple[float | None, float | None]:
    return (None if a[0] is None else min(a[0], b[0]), None if a[1] is None else max(a[1], b[1]))


def pack_masks(*lists: list[int]) -> str:
    """Equal lists of bit masks (< 2**32) as one zlib-compressed base85 string (~4 to 5 characters a text for three)."""
    import zlib
    import base64

    data = b"".join(x.to_bytes(4, "little") for xs in lists for x in xs)
    return base64.b85encode(zlib.compress(data, 9)).decode()


def unpack_masks(packed: str, parts: int = 3) -> list[list[int]]:
    import zlib
    import base64

    data = zlib.decompress(base64.b85decode(packed))
    xs = [int.from_bytes(data[k : k + 4], "little") for k in range(0, len(data), 4)]
    n = len(xs) // parts
    return [xs[k * n : (k + 1) * n] for k in range(parts)]


def check_part(args: argparse.Namespace) -> None:
    """
    The plants a:b (--plants), one process: per plant one RESULT line with floor 1, the SEEDS readback judgements and,
    for every text of the draws, a bit mask of the candidates inside the plant's band (compact: a try's output is cut
    at ~40 kB). check-summary joins the parts.

    The band (23 Oct 2026, bench): the plant's own text read with the bare bench as e e (the canon, centre) and as e
    (bench_centre), each +- its reading's tol (sieve_targets plain / plain_bench_e), the hull of the two, as the
    run's band is the hull over the manuscript's two readings (sieve_axes.bands). masks = inside the hull (the
    verdict); xee / xe = the bits inside the hull but outside the band of the e e / e centre alone (mostly 0).
    The draws are the machine as the run writes it (canonical reading).
    """
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    ps = plants()
    a, b = (int(x) for x in args.plants.split(":"))
    b = min(b, len(ps))
    codes = candidates()
    if len(codes) > 32:
        raise ValueError(f"{len(codes)} candidates do not fit the 32-bit masks of pack_masks")
    name = status_name(args)
    print(f"CHECK PART plants {a}:{b} of {len(ps)}; candidates {' '.join(codes)}", flush=True)
    per_plant = SEEDS + 1 + DRAWS * CHECK_LANGUAGES * len(sx.AXIS_F)
    progress = Progress(name, (b - a) * per_plant, 0) if name else None
    if a == 0:
        garbled_core = sx.Core(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "one")
        g = sx.judge_readback(Garbled(sg.wheel(), garbled_core.program), garbled_core, 1)
        print("RESULT " + json.dumps({"kind": "garbled", "amb2": round(g["amb2"], 3), "passed": g["passed"]}), flush=True)
    for i in range(a, b):
        core, scribe, label = ps[i]
        device = device_of(core.program)
        rb = []
        for s_ in range(SEEDS):
            r = sx.judge_readback(device, core, 1000 * i + s_)
            rb.append([round(r["amb2"], 3), r["passed"], round(r["lost"], 3)])
            if progress:
                progress.done += 1
                progress.put(f"plant {i} readback")
        twin = sx.twin_of(core)
        tw = []
        for s_ in range(SEEDS if twin else 0):
            r = sx.judge_readback(device, core, 1000 * i + s_, twin=twin)
            tw.append([round(r["wrong"], 3), r["passed"]])
        centre = check_text(i, 0, 0, 0)
        centre_e = bench_centre(i)
        f1 = sg.floor1(sx.static(device, core), max(centre["M19"], centre_e["M19"]), max(centre["M22"], centre_e["M22"]))
        nan = [c for c in codes if centre[c] != centre[c] or centre_e[c] != centre_e[c]]
        band_ee = {c: sg.band_around(centre, targets, conditions, c) for c in codes if c not in nan}
        band_e = {c: sg.band_around(centre_e, targets_e, conditions, c) for c in codes if c not in nan}
        bands = {c: hull(band_ee[c], band_e[c]) for c in band_ee}
        masks, xee, xe = [], [], []
        for d in range(1, DRAWS + 1):
            for l in range(CHECK_LANGUAGES):
                for fi in range(len(sx.AXIS_F)):
                    v = check_text(i, d, l, fi)
                    bits = sum(1 << k for k, c in enumerate(codes) if c in nan or sg.inside(v[c], *bands[c]))
                    out_ee = sum(1 << k for k, c in enumerate(codes) if c not in nan and not sg.inside(v[c], *band_ee[c]))
                    out_e = sum(1 << k for k, c in enumerate(codes) if c not in nan and not sg.inside(v[c], *band_e[c]))
                    masks.append(bits)
                    xee.append(bits & out_ee)
                    xe.append(bits & out_e)
                    if progress:
                        progress.done += 1
                        progress.put(f"plant {i} texts")
        print(f"  plant {i}: {core} || {scribe} ({label})", flush=True)
        shift = {c: round(centre_e[c] - centre[c], 4) for c in codes if c not in nan}
        print("RESULT " + json.dumps({"kind": "plant", "i": i, "core": str(core), "f1": f1, "rb": rb, "tw": tw, "nan": nan, "codes": codes, "packed": pack_masks(masks, xee, xe), "shift": shift}), flush=True)
    if progress:
        progress.put("done", force=True)


def check_summary(args: argparse.Namespace) -> None:
    conditions = sg.load_targets()["conditions"]
    ps = plants()
    recs: dict[int, dict] = {}
    garbled = None
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if not line.startswith("RESULT "):
                continue
            r = json.loads(line[7:])
            if r["kind"] == "garbled":
                garbled = r
            elif r["core"] == str(ps[r["i"]][0]):
                if "packed" in r:
                    r["masks"], r["xee"], r["xe"] = unpack_masks(r.pop("packed"))
                else:
                    r["masks"] = [int(x, 16) for x in r["masks"]]
                recs[r["i"]] = r
    missing = [i for i in range(len(ps)) if i not in recs]
    codes = candidates()
    print("CHECK of the sieve pool: planted machines over every value of every new axis must pass every floor >= 95 %.")
    print(f"  {len(ps)} plants; plant i in the shape of hand {', '.join(sx.HANDS)}[i % 3]; scribe axes cycled; errors only local ({sx.ERRORS:.0%}:")
    print("  a wrong piece or a copy error inside a piece, never a slipped state). Parts run in the pool (check --plants a:b).")
    print(f"  floor 1 against the plant's own M19/M22; readback over {SEEDS} seeds (3 keys each); floors 2+3 against the")
    print(f"  plant's own text +- tol over {DRAWS} draws x {CHECK_LANGUAGES} languages (its own + {CHECK_LANGUAGES - 1} drawn) x F {sx.AXIS_F}; candidates {', '.join(codes)}.")
    print(PREDICTION)
    for i, (core, scribe, name) in enumerate(ps):
        print(f"  plant {i:2} hand {sx.HANDS[i % 3]}: {core} || {scribe}   ({name})")
    if missing or garbled is None:
        print(f"  INCOMPLETE: plants missing {missing}, garbled {'missing' if garbled is None else 'present'}")
        return
    texts = DRAWS * CHECK_LANGUAGES * len(sx.AXIS_F)
    per_draw = CHECK_LANGUAGES * len(sx.AXIS_F)

    def p_pass(i: int, cs: list[str], alone: str | None = None) -> float:
        """alone: None the hull (the verdict), "xee" / "xe" the band of the e e / e centre alone."""
        need = sum(1 << codes.index(c) for c in cs)
        m = recs[i]["masks"]
        if alone:
            m = [a & ~x for a, x in zip(m, recs[i][alone])]
        return statistics.fmean(any(m[d * per_draw + k] & need == need for k in range(per_draw)) for d in range(texts // per_draw))

    print("\n  FLOOR 1 and READBACK per plant:")
    f1_ok = rb_ok = True
    rb_rates = []
    for i, (_, _, name) in enumerate(ps):
        r = recs[i]
        rate = statistics.fmean(x[1] for x in r["rb"])
        rb_rates.append(rate)
        f1_ok &= not r["f1"]
        rb_ok &= rate >= KEEP
        print(f"   plant {i:2}: floor 1 {'pass' if not r['f1'] else 'FAIL ' + ','.join(r['f1'])}; readback {rate:.0%} (amb2 median {statistics.median(x[0] for x in r['rb']):.3f}, lost {statistics.median(x[2] for x in r['rb']):.3f})  {name}")
    print(f"   garbled machine (must fail): amb2 {garbled['amb2']:.3f} -> {'FAILS, OK' if not garbled['passed'] else 'PASSES, CHECK BROKEN'}")
    print("\n  FLOORS 2+3, P(pass) per condition and plant (some language x F of a draw inside the plant's own value +- tol; . = not computable on the plant's own text):")
    print("  cond  " + " ".join(f"{i:>4}" for i in range(len(ps))) + "   min  verdict")
    keep = []
    for c in codes:
        rates = [float("nan") if c in recs[i]["nan"] else p_pass(i, [c]) for i in range(len(ps))]
        finite = [r for r in rates if r == r]
        low = min(finite) if finite else float("nan")
        if finite and low >= KEEP:
            keep.append(c)
        print(f"  {c:5} " + " ".join("   ." if r != r else f"{100 * r:4.0f}" for r in rates) + f"  {low:4.0%}  {'KEEP' if low >= KEEP else 'DROP'}  [floor {conditions[c]['floor']}]")
    joint = [p_pass(i, keep) for i in range(len(ps))]
    print(f"\n  joint of the {len(keep)} kept in one text: " + " ".join(f"{100 * j:.0f}" for j in joint) + f"; min {min(joint):.0%}")
    while min(joint) < KEEP and keep:
        low_plants = [i for i in range(len(ps)) if joint[i] < KEEP]

        def misses(c: str) -> int:
            bit = 1 << codes.index(c)
            return sum(not x & bit for i in low_plants for x in recs[i]["masks"])

        def gain(c: str) -> tuple[float, float, int]:
            after = [p_pass(i, [k for k in keep if k != c]) for i in range(len(ps))]
            return min(after), statistics.fmean(after), misses(c)

        worst = max(keep, key=gain)
        keep.remove(worst)
        joint = [p_pass(i, keep) for i in range(len(ps))]
        print(f"  joint under {KEEP:.0%}: dropped {worst}; joint min now {min(joint):.0%}")
    bench = None
    if all("xe" in recs[i] for i in range(len(ps))):
        print("\n  BENCH (23 Oct 2026): the plant's own text read with the bare bench as e e and as e, the band the hull of both")
        print("  (as the run's band over the manuscript's two readings); joint of the kept per plant, hull / e e alone / e alone:")
        j_ee = [p_pass(i, keep, "xee") for i in range(len(ps))]
        j_e = [p_pass(i, keep, "xe") for i in range(len(ps))]
        for i in range(len(ps)):
            moved = sorted(recs[i]["shift"].items(), key=lambda kv: -abs(kv[1]))[:3]
            print(f"   plant {i:2}: {100 * joint[i]:4.0f} / {100 * j_ee[i]:4.0f} / {100 * j_e[i]:4.0f}   centre e - e e, largest: " + ", ".join(f"{c} {v:+.3f}" for c, v in moved))
        print(f"   min: hull {min(joint):.0%}, e e alone {min(j_ee):.0%}, e alone {min(j_e):.0%} -> the plant read with the bench as e "
              + ("passes as with e e" if min(j_e) >= KEEP else "passes only through the hull"))
        bench = {"joint_min_ee": min(j_ee), "joint_min_e": min(j_e)}
    else:
        print("\n  BENCH: parts from before 23 Oct 2026 (masks without the bench): the band is the e e centre alone, no bench check")

    print("\n  NEW AXES (23 Oct 2026): the plant of every new driver value must pass floor 1, read back >= 95 %, pass floors 2+3")
    print(f"  jointly >= 95 % on its own text, and its text read by a reader WITHOUT the axis (sieve_axes.twin_of) must fail the")
    print(f"  readback (share of letters not read exactly > {sx.TAU}) in >= 95 % of {SEEDS} seeds; else the sieve does not see the axis.")
    axes = {}
    for i, (core, _, _) in enumerate(ps):
        if core.driver not in sx.NEW_DRIVERS:
            continue
        r = recs[i]
        twin_fail = statistics.fmean(not x[1] for x in r["tw"]) if r.get("tw") else 0.0
        ok = {"floor 1": not r["f1"], "readback": rb_rates[i] >= KEEP, "floors 2+3": joint[i] >= KEEP, "twin fails": twin_fail >= KEEP}
        axes[core.driver] = all(ok.values())
        wrong = statistics.median(x[0] for x in r["tw"]) if r.get("tw") else float("nan")
        print(f"   {core.driver:12} plant {i:2} ({sx.twin_of(core).driver} as the twin): readback {rb_rates[i]:.0%}, floors 2+3 joint {joint[i]:.0%}, twin fails {twin_fail:.0%} (wrong median {wrong:.3f}) -> {'INCLUDE' if axes[core.driver] else 'EXCLUDE: ' + ', '.join(k for k, v in ok.items() if not v)}")
    for hand, marks in MARK_ONLY.items():
        own = [i for i in range(len(ps)) if sx.HANDS[i % 3] == hand]
        lifted = [p_pass(i, [c for c in keep if c not in marks]) for i in own]
        print(f"\n  MARK ONLY for hand {hand} ({', '.join(marks)} marks, never cuts): joint of its plants without it "
              + " ".join(f"{100 * x:.0f}" for x in lifted) + f" (with it {' '.join(f'{100 * joint[i]:.0f}' for i in own)}); a subset of the kept conditions passes at least as often")
    overall = [rb_rates[i] * joint[i] for i in range(len(ps))]
    print("\n  ALL FLOORS per plant (readback x floors 2+3): " + " ".join(f"{100 * o:.0f}" for o in overall) + f"; min {min(overall):.0%}")
    passed = f1_ok and not garbled["passed"] and min(joint) >= KEEP and bool(keep)
    print(f"  kept: {', '.join(keep)}")
    print(f"  dropped: {', '.join(c for c in codes if c not in keep)}")
    print(f"  CHECK {'PASSED' if passed else 'FAILED'} (floor 1 {f1_ok}, garbled fails {not garbled['passed']}, floors 2+3 joint min {min(joint):.0%}; readback >= {KEEP:.0%} for all {rb_ok}: a mark, not a floor, FAKTA I158)")
    sieve_data.put("sieve_pool_check", {"kept": keep, "passed": passed, "joint_min": min(joint), "readback_ok": rb_ok, "floor1_ok": f1_ok, "new_axes": axes, "bench": bench})


PREDICTION = """PREDICTION (written before the numbers of this run, 23 Oct 2026; the run before kept M2 M3y M4 M6 M7 M8
  M9e M9a M11 M13 M15 M27h M27x at joint min 95 %, plant 17 read back 10 %): 29 plants (6 new: autokey, prevfirst,
  the word skip +1/-1/+k/-k, all on ring 3 item -> ring 1 arc, the only kind of readable program that sees the
  turn). M28 (inner word link, tol 0.13 around the plant's own value) stays alone >= 95 % on every plant; the joint
  may drop one more condition. The new plants read back >= 95 % (amb2 median ~0.06 locally, max 0.099: close to
  TAU, one may fall under 95 %), their twins fail 100 % (wrong 0.55 to 0.92 locally). Floor 1 all, garbled fails.
  Bench (added the same day, 3 plants x 2 draws locally): the plant read with the bench as e passes about as with e e
  (joint per text 0.07 / 0.48 / 0.30 against 0.09 / 0.53 / 0.29); the hull widens the band, so the kept set holds
  or grows. The e centre is a fresh draw as well (its nulls are shorter, the random stream parts): the hull of the
  two centres also carries the noise of a second draw, a margin the run's hull (two fixed readings) does not have."""


SKIP_PILOT = 240
NOISE_SEED = 7_777_777


def skip_pilot_pairs() -> list[tuple[int, sx.Core, sx.Core]]:
    """
    The first SKIP_PILOT cores of l2 (a uniform sample) and each with a periodic skip (driver/pN+-1|+-k: N 2..12,
    a shift distinct mod 17 for its step, kostra_p4c_skip_readback's schedule 'period'), drawn by the core's index.
    """
    space = Space("l2")
    out = []
    for position in range(SKIP_PILOT):
        index, core = space.core(position)
        rng = random.Random(SEED * 131 + index)
        n = rng.randint(2, 12)
        spec = rng.choice(sx.shifts_for(core.step))
        out.append((index, core, sx.replace(core, driver=f"{core.driver}/p{n}{spec}")))
    return out


def turn_blind(device: sx.Device, core: sx.Core) -> bool:
    """Every cell writes the same piece at every turn (in every quarter): no rule of turning can show in the text."""
    return all(len({device.write(c, t, q, core, None) for t in range(sg.STEPS)}) == 1 for c in range(len(device.cells)) for q in range(4))


def short(r: dict) -> list:
    hands = "".join(h for h in sx.HANDS if r["hands"][h]["p"]) if "hands" in r else None
    return [int(bool(r["f1"])), r.get("rb"), int(r.get("rbp", False)), hands]


def skip_pilot_part(args: argparse.Namespace) -> None:
    """
    Pairs a:b (--pairs) of skip_pilot_pairs, cut mode (floors 2+3 only for a core that reads back): the twin without
    the skip, the machine with it (same seed), the twin again with another seed (noise of the verdicts), and the
    machine's text read with the twin's turns (share of letters not read exactly). One compact RESULT line a pair.
    """
    kept = args.kept.split(",") if args.kept else kept_conditions()
    pairs = skip_pilot_pairs()
    a, b = (int(x) for x in args.pairs.split(":"))
    b = min(b, len(pairs))
    name = status_name(args)
    print(f"SKIP PILOT pairs {a}:{b} of {len(pairs)}; kept {','.join(kept)}", flush=True)
    progress = Progress(name, b - a, 0) if name else None
    for index, core, skip in pairs[a:b]:
        device = device_of(core.program)
        rec = {"i": index, "skip": skip.driver.split("/")[1], "blind": int(turn_blind(device, core))}
        rec["t"] = short(evaluate(index, core, kept, readback="cut"))
        rec["k"] = short(evaluate(index, skip, kept, readback="cut"))
        rec["n"] = short(evaluate(index + NOISE_SEED, core, kept, readback="cut"))
        if not rec["t"][0]:
            rec["x"] = round(sx.judge_readback(device, skip, SEED * 1_000_003 + index, twin=core)["wrong"], 3)
        print("RESULT " + json.dumps(rec, separators=(",", ":")), flush=True)
        if progress:
            progress.done += 1
            progress.put("pairs")
    if progress:
        progress.put("done", force=True)


def skip_pilot_summary(args: argparse.Namespace) -> None:
    recs = {}
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if line.startswith("RESULT "):
                r = json.loads(line[7:])
                recs[r["i"]] = r
    pairs = {i: (core, skip) for i, core, skip in skip_pilot_pairs()}
    rows = [r for i, r in recs.items() if i in pairs]
    print("SKIP PILOT: does the sieve (readback, floors 2+3 per hand) tell a machine with a periodic skip (every N letters,")
    print("N 2..12, shift +-1 or +-k, phase per line) from its twin without it? Pairs of l2 (uniform sample), cut mode; noise =")
    print("the twin again with another seed (how often the verdicts differ by chance). Cross = the skip machine's text read")
    print(f"with the twin's turns (share of letters not read exactly; > {sx.TAU} = the reader without the skip fails).")
    print(f"  pairs {len(rows)} of {len(pairs)}" + ("" if len(rows) == len(pairs) else "  INCOMPLETE"))
    for label, sub in (("all", rows), ("turn-blind programs", [r for r in rows if r["blind"]]), ("programs that see the turn", [r for r in rows if not r["blind"]])):
        f1 = [r for r in sub if not r["t"][0]]
        if not f1:
            print(f"\n  {label}: no floor-1 survivors")
            continue
        rb_tk = statistics.fmean(r["t"][2] != r["k"][2] for r in f1)
        rb_tn = statistics.fmean(r["t"][2] != r["n"][2] for r in f1)
        rb_pass = [statistics.fmean(r[a][2] for r in f1) for a in "tkn"]
        both_k = [r for r in f1 if r["t"][3] is not None and r["k"][3] is not None]
        both_n = [r for r in f1 if r["t"][3] is not None and r["n"][3] is not None]
        h_tk = statistics.fmean(r["t"][3] != r["k"][3] for r in both_k) if both_k else float("nan")
        h_tn = statistics.fmean(r["t"][3] != r["n"][3] for r in both_n) if both_n else float("nan")
        surv = [sum(bool(r[a][3]) for r in f1) for a in "tkn"]
        cross = [r["x"] for r in f1 if "x" in r]
        cross_fail = statistics.fmean(x > sx.TAU for x in cross) if cross else float("nan")
        print(f"\n  {label}: {len(sub)} pairs, {len(f1)} pass floor 1 (the skip does not change floor 1)")
        print(f"    readback passes: twin {rb_pass[0]:.1%}, skip {rb_pass[1]:.1%}, twin other seed {rb_pass[2]:.1%}; verdict differs twin/skip {rb_tk:.1%}, twin/noise {rb_tn:.1%}")
        print(f"    floors 2+3 (pairs where both reached them): the set of surviving hands differs twin/skip {h_tk:.1%} of {len(both_k)}, twin/noise {h_tn:.1%} of {len(both_n)}; cores surviving some hand: twin {surv[0]}, skip {surv[1]}, noise {surv[2]}")
        print(f"    cross-read (skip text, twin's reader): fails {cross_fail:.1%} of {len(cross)}, wrong median {statistics.median(cross) if cross else float('nan'):.3f}")
    f1 = [r for r in rows if not r["t"][0]]
    if f1:
        rb_gap = statistics.fmean(r["t"][2] != r["k"][2] for r in f1) - statistics.fmean(r["t"][2] != r["n"][2] for r in f1)
        both = [r for r in f1 if r["t"][3] is not None and r["k"][3] is not None and r["n"][3] is not None]
        h_gap = (statistics.fmean(r["t"][3] != r["k"][3] for r in both) - statistics.fmean(r["t"][3] != r["n"][3] for r in both)) if both else 0.0
        sees = rb_gap > POWER or h_gap > POWER
        print(f"\n  VERDICT: twin/skip minus twin/noise: readback {rb_gap:+.1%}, floors 2+3 {h_gap:+.1%} (of {len(both)} pairs with all three); the sieve {'SEES' if sees else 'DOES NOT SEE'} the periodic skip (threshold {POWER:.0%})")


def check_jobs(per: int) -> list[str]:
    n = len(plants())
    return [f"sieve_pool.py check --plants {a}:{min(n, a + per)}" for a in range(0, n, per)]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("check", "check-summary", "check-jobs", "jobs", "run", "summary", "skip-pilot", "skip-pilot-summary", "redo-jobs"))
    p.add_argument("--plants", default="0:999")
    p.add_argument("--pairs", default="0:999")
    p.add_argument("--readback", default="mark", choices=READBACK_MODES, help="run, jobs: mark (floors 2+3 for every floor-1 survivor), cut (only cores that read back), complement (only cores that do not)")
    p.add_argument("--kept", default=None, help="run: comma-separated kept conditions instead of sieve_pool_check.json (a try on a machine without it)")
    p.add_argument("--space", default="l2", choices=tuple(SPACES))
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--cores-per-job", type=int, default=0)
    p.add_argument("--job", default=None)
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("files", nargs="*")
    a = p.parse_args()
    if a.what == "check":
        check_part(a)
    elif a.what == "check-summary":
        check_summary(a)
    elif a.what == "check-jobs":
        for line in check_jobs(3):
            print(line)
    elif a.what == "jobs":
        space = Space(a.space)
        per = a.cores_per_job or max(1, int(1200 / CORE_SECONDS))
        for line in job_lines(a.space, math.ceil(space.size / per), a.readback):
            print(line)
    elif a.what == "run":
        run(a)
    elif a.what == "skip-pilot":
        skip_pilot_part(a)
    elif a.what == "skip-pilot-summary":
        skip_pilot_summary(a)
    elif a.what == "redo-jobs":
        for line in redo_jobs(a.files[0]):
            print(line)
    else:
        summary(a)


if __name__ == "__main__":
    main()
