"""
The power of wheel_vm's floor 1 over many draws: does the program first by excess (wheel_vm.ReadBack, the default
order since 798f2346) find the settings and READ a planted text back well enough that its "nothing" on the
manuscript means something? Success is the winner reading the text (a twin of the true program counts), not the
true program coming first. wheel_vm_known ran one draw a phase, which is noise; this runs many.

A draw of a phase (A no step, B a step, C align), seeded by --seed and the phase:
Text      a fresh Latin passage of box.sources.corpora that the Latin model never saw: geo_readback.LatinModel takes
          the first LM_LETTERS / 24 letters of every Latin text but PLANT_TEXT (held out whole), line by line, so a
          text is drawn among those with PLAIN_LETTERS unseen letters and a passage from a random unseen line;
          folded into the 17 classes of the row (geo_readback.fold).
Program   the true program drawn from the live programs of the phase's human space (wheel_vm.human_space, not
          wheel_vm.dead), letter unit, not 1|2|3|4 (its D2 start would multiply the search by 17); a program the
          plain text cannot be written with at its drawn settings (wheel_vm.Unwritable) is redrawn and counted.
Settings  drawn: the alphabet's start ORIGIN, the beak B of every line, the marker count of every word.
Writing   f66r's lines and word lengths (his reading; the plain letters run across the words), then box.control's
          scribe on every word: 4 % local slips, F 0.1 foreign units (geo_readback.ERR, FOREIGN).
Search    floor 1 as wheel_vm.ReadBack: every program of the space x 17 starts, B x 68 per line, a line the max over
          B of its log2 likelihood ratio, a program its best start; excess = that score minus the same search on
          random words of the same lengths of the same page (wheel_vm.random_words_page). The space: the true
          program, every live program one axis away from it, a random draw of the rest of the phase (PROGRAMS).
          A pool job ranks one shard of the space (every SHARDS-th program); the merge puts the shards together.
Measure   (in wheel_vm_power_merge.py, which redraws the draw from its seed and checks its fingerprint)
          (a) the true program's rank by excess (1 + programs strictly above), the raw rank beside, the programs tied
          with it; (b) letters back (geo_readback.letters_back) of the WINNER (first by excess; a tie goes to the
          lower index, the true program first) at the start and B per line its search found, and chance = the same
          reading against the plain text moved by MOVE words; (c) twin = the winner differs from the true program in
          one axis (winner = true program counted apart); (d) ceiling = letters back of the true program at the
          drawn settings (what any search can reach under this scribe), its chance beside; the winner's z over the
          far programs (distance > 1): the guard against the rest of the phase, which the space only samples.
          A draw reads when (b) >= READ_SHARE and (b) >= OVER_CHANCE x chance.
Summary   per phase the distribution of (b), the share of draws that read = the power.
Null      chance (the reading against the wrong words) per draw; the excess itself is against random words.
Control   box.control, registered before the search in every job (rule, prediction, script and measure sha256 in its
          checkpoint) and again by the merge before it measures; a draw is a unit (holds: it reads).
Merges    the plain text into the 17 classes of the row; nothing on the cipher side.

Run from data/ (one job; the pool passes --checkpoint):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_power.py --phase A --seed 1 --shard 0 --shards 2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_power.py jobs > wheel_vm_power_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_power_merge.py checkpoints/wheel_vm_power_*.json > wheel_vm_power_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import hashlib
import argparse
import functools
import numpy as np
import wheel_vm as vm
from box.plaintext import latin17
from box.score import search_result
from box.wheel import readback
from box import report
from box import control
from box import sources
from pathlib import Path
from dataclasses import dataclass

PHASE_LIST = tuple(vm.PHASES)
PROGRAMS = {"A": 120, "B": 60, "C": 60}
SHARDS = {"A": 4, "B": 4, "C": 8}
PLAIN_LETTERS = 2500
MOVE = 7
READ_SHARE = 0.3
OVER_CHANCE = 2.0
SHOW_LINES = 6
SEEDS = range(1, 21)
MAX_REDRAWS = 50
RECORD = "RECORD "
SCRIBE = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=readback.FOREIGN)

RULE = control.Rule(
    holds="reads >= 1",
    checks=(),
    power=None,
    show=("true rank", "raw rank", "ties", "programs", "winner is true", "twin", "distance", "winner back", "chance", "reads", "true back", "start right", "ceiling", "ceiling chance", "winner z far", "redraws"),
    prediction=(
        "27 Oct, before any draw of this family (from wheel_vm_known_run.txt, one draw a phase, and its scribe probes):\n"
        "  the winner by excess is mostly a twin one axis away with a freer reading (shape ruler <-> thread, count i state\n"
        "  <-> i turn, piece), rarely the true program; the true program's rank by excess 1-10.\n"
        "  ceiling (true program, drawn settings, scribe 4 % + F 0.1): 0.25-0.55, below 0.3 in about a third of the\n"
        "  draws (markers with e runs lose state under foreign units: wheel_vm_known_scribe, C 0.28 against 0.44 clean).\n"
        "  (b) the winner's letters back: A median ~0.3, B ~0.2, C ~0.1; chance 0.05-0.10.\n"
        "  power (share of draws with (b) >= 0.3 and >= 2x chance): A 0.4-0.6, B 0.2-0.4, C <= 0.2; over the three ~0.3.\n"
        "  so the manuscript's 'nothing' on floor 1 would mean little for B and C (a miss rate >= 0.6)."
    ),
    changes=(
        "27 Oct, before any job of the file: a job ranks one shard of the space and the merge reads back (a draw of C\n"
        "  took ~70 min on one x86 core, over the hour a job may take); the ties with the true program and the winner's\n"
        "  z over the far programs added to the measure. The draw, the space and the success rule are as registered.\n"
        "27 Oct, after the try of seed 0 (one draw a phase, not a seed of the job file; data/wheel_vm_power_try_run.txt):\n"
        "  winner back A 0.069 (twin direction -1 -> 1, 1 bit above the true program), B 0.209 (twin shape thread -> ruler,\n"
        "  371 bits above), C 0.519 (the true program); ceiling 0.36 / 0.54 / 0.50. A shard took 828-4928 s, aarch64 ~5x\n"
        "  x86, so the shards went from A 2, B 2, C 4 to A 4, B 4, C 8 (a job under the hour on aarch64). Nothing else changed."
    ),
)


@dataclass(frozen=True)
class Setting:
    origin: int
    beaks: list[int]
    marks: list[int]

    def lines(self) -> np.ndarray:
        return np.array([[b, 0, 0, 0] for b in self.beaks], dtype=np.int32)


@dataclass(frozen=True)
class Draw:
    """One draw: the plain text, the true program, its settings, the cipher page and the space searched."""

    phase: str
    text: str
    line: int
    plain: list[int]
    axes: dict
    setting: Setting
    written: list[tuple[str, ...]]
    taken: list[tuple[int, ...]]
    programs: list[dict]
    page: readback.Page
    redraws: list[str]

    def fingerprint(self) -> str:
        return hashlib.sha256(json.dumps([self.text, self.line, self.axes, self.setting.origin, self.setting.beaks, self.setting.marks, self.written, self.programs]).encode()).hexdigest()


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "jobs":
        print_jobs()
        return

    args = parse_args()
    started = time.time()
    path = Path(args.checkpoint) if args.checkpoint else None
    base = readback.Page.of_f66r()
    run_box = control.Control("wheel_vm_power", RULE, measure, seed=draw_seed(args.phase, args.seed), script=__file__)
    header = run_box.header(sources.banner(*base.provenance))
    print(header)

    world = readback.World.build()
    draw = draw_one(args.phase, args.programs, base, world, run_box.rng)
    mine = list(range(args.shard, len(draw.programs), args.shards))
    print(describe(draw))
    print(f"shard {args.shard} of {args.shards}: {len(mine)} programs")

    record = resumed(path, run_box.sha, draw.fingerprint())
    if record is None:
        record = {
            "registration": run_box.sha,
            "rule sha256": rule_sha(),
            "script sha256": run_box.registration["script sha256"],
            "measure sha256": run_box.registration["measure sha256"],
            "header": header,
            "phase": args.phase,
            "seed": args.seed,
            "shard": args.shard,
            "shards": args.shards,
            "programs": len(draw.programs),
            "fingerprint": draw.fingerprint(),
            "ranked": {},
            "finished": False,
        }

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    progress = report.Progress(report.job_name(path), total=len(mine), part=f"phase{args.phase}", unit="prog", done=len(record["ranked"]), checkpoint=checkpoint)
    search(world, draw, record["ranked"], progress, mine)
    record |= {"finished": True, "seconds": round(time.time() - started, 1)}
    best = max(mine, key=lambda i: record["ranked"][str(i)][0])
    said = f"best of the shard: program {best} ({'the true one' if best == 0 else differences(draw.axes, draw.programs[best])}), excess {record['ranked'][str(best)][0]:.1f}"
    progress.finish(detail=said)

    print(said + (f"; the true program {record['ranked']['0'][0]:.1f}" if "0" in record["ranked"] else ""))
    print(f"{len(mine)} programs in {record['seconds']:.0f} s")
    print(RECORD + json.dumps({k: v for k, v in record.items() if k != "header"}))


def draw_seed(phase: str, seed: int) -> int:
    return 1000 * seed + PHASE_LIST.index(phase)


def rule_sha() -> str:
    return hashlib.sha256(json.dumps(RULE.as_dict(), sort_keys=True).encode()).hexdigest()


def draw_one(phase: str, n_programs: int, base: readback.Page, world: readback.World, rng: random.Random) -> Draw:
    """
    The text, the true program and its settings, the cipher, the space; in this order from `rng`.

    Raises:
        ValueError: No program of the phase could write the text in MAX_REDRAWS draws.
    """
    text, line, plain = draw_plain(rng)
    pool = live_programs(phase)
    redraws: list[str] = []
    while True:
        axes = rng.choice(pool)
        setting = Setting(rng.randrange(vm.NPLACE), [rng.randrange(vm.NPOS) for _ in base.lines], [rng.randrange(1, 4) for _ in base.words])
        try:
            written, taken = encrypt(world, base, axes, setting, plain, rng)
            break
        except vm.Unwritable as e:
            redraws.append(f"{program_name(axes)}: {e}")
            if len(redraws) >= MAX_REDRAWS:
                raise ValueError(f"phase {phase}: {MAX_REDRAWS} programs in a row cannot write {text} line {line}") from e

    programs = subspace(axes, pool, n_programs, rng)
    page = base.with_lines(readback.laid_out(written, base))
    return Draw(phase, text, line, plain, axes, setting, written, taken, programs, page, redraws)


def draw_plain(rng: random.Random) -> tuple[str, int, list[int]]:
    """A Latin text with PLAIN_LETTERS letters the Latin model never saw, a random unseen line of it, its letters from there."""
    unseen = {t.name: unseen_lines(t.name) for t in sources.corpora.texts("latin")}
    names = sorted(name for name, lines in unseen.items() if sum(map(len, lines)) >= PLAIN_LETTERS)
    name = rng.choice(names)
    lines = unseen[name]
    after = np.cumsum([len(x) for x in lines][::-1])[::-1]
    starts = [k for k in range(len(lines)) if after[k] >= PLAIN_LETTERS and lines[k]]
    line = rng.choice(starts)
    plain = [c for x in lines[line:] for c in x][:PLAIN_LETTERS]
    return name, line, plain


@functools.cache
def unseen_lines(name: str) -> list[list[int]]:
    """
    The folded lines of a Latin text that geo_readback.LatinModel.trained(PLANT_TEXT) never reads: it reads every
    other text line by line and stops after the line that reaches LM_LETTERS / (texts - 1) letters.
    """
    lines = [latin17.fold("".join(words)) for words in sources.corpora.words("latin", tokenizer="model", only=name)]
    if name == latin17.PLANT_TEXT:
        return lines
    return lines_after(lines, latin17.LM_LETTERS // (len(sources.corpora.texts("latin")) - 1))


def lines_after(lines: list[list[int]], per_text: int) -> list[list[int]]:
    taken = 0
    for k, line in enumerate(lines):
        taken += len(line)
        if taken >= per_text:
            return lines[k + 1 :]
    return []


@functools.cache
def live_programs(phase: str) -> list[dict]:
    """The live programs of a phase with the letter unit, ring 3 not on its own disc."""
    return [a for a in vm.human_space(phase) if not vm.dead(a) and a["unit"] == "letter" and a["discs"] != "1|2|3|4"]


def encrypt(world: readback.World, base: readback.Page, axes: dict, setting: Setting, plain: list[int], rng: random.Random, spec: control.PlantSpec = SCRIBE) -> tuple[list[tuple[str, ...]], list[tuple[int, ...]]]:
    """
    The program writing the plain letters in f66r's word lengths at the drawn settings, then the scribe on every
    word (as wheel_vm_known); the cipher words and the letters every word took.

    Raises:
        ValueError: The plain text ran out before the page was written.
    """
    writer = vm.Machine(world, base, world.real, "letter", vm.human_views(axes["piece"], axes["shape"]))
    program = writer.assemble(vm.human_program(axes))
    lengths = [len(readback.Page.canonical(w)) for w in base.words]
    words, taken = writer.forward(program, writer.keys(page_in=[setting.origin, 0, 0, 0]), plain, lengths=lengths, setting=setting.lines(), per_line=True, marks=setting.marks)
    if sum(taken) > len(plain):
        raise ValueError(f"the page took {sum(taken)} letters, the text has {len(plain)}")

    groups, at = [], 0
    for k in taken:
        groups.append(tuple(plain[at : at + k]))
        at += k
    return [control.plant.scribe((), word, world.book, spec, rng) for word in words], groups


def subspace(axes: dict, pool: list[dict], n: int, rng: random.Random) -> list[dict]:
    """
    The true program first, then every program of the pool one axis away, then a random draw of the rest.

    Raises:
        ValueError: n smaller than the true program and its neighbours.
    """
    near = [a for a in pool if distance(a, axes) == 1]
    if n < 1 + len(near):
        raise ValueError(f"{n} programs: the true one and its {len(near)} neighbours do not fit")

    far = [a for a in pool if distance(a, axes) > 1]
    return [axes, *near, *rng.sample(far, n - 1 - len(near))]


def distance(a: dict, b: dict) -> int:
    return sum(a[k] != b[k] for k in a)


def search(world: readback.World, draw: Draw, ranked: dict[str, list], progress: report.Progress, indices: list[int]) -> None:
    """
    Floor 1 (wheel_vm.ReadBack) for the programs `indices` of the space not in `ranked` yet (a resumed job),
    grouped by their views so one ReadBack lives at a time; `ranked` (index -> [excess, raw, null, start, beaks]) is
    the checkpoint.
    """
    order = sorted(indices, key=lambda i: (draw.programs[i]["piece"], draw.programs[i]["shape"], i))
    reader, views = None, None
    for i in order:
        if str(i) in ranked:
            continue
        axes = draw.programs[i]
        if (axes["piece"], axes["shape"]) != views:
            views = (axes["piece"], axes["shape"])
            reader = vm.ReadBack(world, draw.page, world.real, "letter", vm.human_views(*views))
        r = reader.rank(vm.human_program(axes))
        ranked[str(i)] = [r.excess, r.raw, r.null, list(r.start), list(r.beaks)]
        progress.advance(1, f"{i + 1}/{len(draw.programs)} {program_name(axes)}")


def as_ranked(ranked: dict[str, list], n: int) -> list[vm.Ranked]:
    """
    The checkpoints' ranks as wheel_vm.Ranked, in the order of the space.

    Raises:
        ValueError: A program of the space not ranked.
    """
    missing = [i for i in range(n) if str(i) not in ranked]
    if missing:
        raise ValueError(f"{len(missing)} of {n} programs not ranked (first {missing[0]})")
    return [vm.Ranked(x[0], x[1], x[2], tuple(x[3]), tuple(x[4])) for x in (ranked[str(i)] for i in range(n))]


@dataclass(frozen=True)
class Result:
    draw: Draw
    ranked: list[vm.Ranked]
    winner: int
    winner_read: list
    true_read: list
    ceiling_read: list
    beside: list[str]


def read_back(world: readback.World, draw: Draw, ranked: list[vm.Ranked]) -> Result:
    """The winner by excess and the true program read at what the search found; the true program at the drawn settings."""
    winner = vm.by_excess(ranked)[0]
    w, t = ranked[winner], ranked[0]
    true_machine = machine_of(world, draw, draw.axes)
    winner_machine = true_machine if same_views(draw.programs[winner], draw.axes) else machine_of(world, draw, draw.programs[winner])
    winner_read = decode(winner_machine, draw.programs[winner], w.start[0], w.beaks)
    true_read = decode(true_machine, draw.axes, t.start[0], t.beaks)
    ceiling_read = decode(true_machine, draw.axes, draw.setting.origin, draw.setting.beaks)
    beside = beside_lines(draw, ranked, winner, winner_read)
    return Result(draw, ranked, winner, winner_read, true_read, ceiling_read, beside)


def same_views(a: dict, b: dict) -> bool:
    return (a["piece"], a["shape"]) == (b["piece"], b["shape"])


def machine_of(world: readback.World, draw: Draw, axes: dict) -> vm.Machine:
    return vm.Machine(world, draw.page, world.real, "letter", vm.human_views(axes["piece"], axes["shape"]))


def decode(machine: vm.Machine, axes: dict, origin: int, beaks) -> list:
    setting = np.array([[int(b), 0, 0, 0] for b in beaks], dtype=np.int32)
    read, _ = machine.decode(machine.assemble(vm.human_program(axes)), machine.keys(page_in=[origin, 0, 0, 0]), setting, per_line=True)
    return read


def measure(result: Result, rng: random.Random) -> dict[str, float]:
    """
    (a) the true program's rank by excess and raw, its ties; (b) the winner's letters back and chance; (c) twin;
    (d) ceiling; the winner's z over the far programs (nan with fewer than 3).
    """
    draw, ranked = result.draw, result.ranked
    excess = np.array([r.excess for r in ranked])
    raw = np.array([r.raw for r in ranked])
    moved = moved_plain(draw.taken)
    back = latin17.letters_back(result.winner_read, draw.taken)
    chance = latin17.letters_back(result.winner_read, moved)
    d = distance(draw.programs[result.winner], draw.axes)
    far = excess[[i for i, a in enumerate(draw.programs) if distance(a, draw.axes) > 1]]
    z = float((excess[result.winner] - far.mean()) / far.std(ddof=1)) if len(far) >= 3 and far.std() > 0 else float("nan")
    return {
        "true rank": int((excess > excess[0]).sum()) + 1,
        "raw rank": int((raw > raw[0]).sum()) + 1,
        "ties": int((excess == excess[0]).sum()) - 1,
        "programs": len(ranked),
        "winner is true": int(result.winner == 0),
        "twin": int(d == 1),
        "distance": d,
        "winner back": back,
        "chance": chance,
        "reads": int(reads(back, chance)),
        "true back": latin17.letters_back(result.true_read, draw.taken),
        "start right": int(ranked[0].start[0] == draw.setting.origin),
        "ceiling": latin17.letters_back(result.ceiling_read, draw.taken),
        "ceiling chance": latin17.letters_back(result.ceiling_read, moved),
        "winner z far": z,
        "redraws": len(draw.redraws),
    }


def reads(back: float, chance: float) -> bool:
    return back >= READ_SHARE and back >= OVER_CHANCE * chance


def moved_plain(taken: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    return taken[MOVE:] + taken[:MOVE]


def beside_lines(draw: Draw, ranked: list[vm.Ranked], winner: int, read: list) -> list[str]:
    """The winner's reading beside the plain text, the first SHOW_LINES lines."""
    w = draw.programs[winner]
    who = "the true program" if winner == 0 else f"another program ({differences(draw.axes, w)})"
    out = [f"phase {draw.phase}: winner by excess {who}, excess {ranked[winner].excess:.1f} bits (the true program {ranked[0].excess:.1f}); start {ranked[winner].start[0]} (drawn {draw.setting.origin})"]
    at = 0
    for n, line in enumerate(draw.page.lines[:SHOW_LINES]):
        words = range(at, at + len(line))
        at += len(line)
        plain = [letters(draw.taken[t]) for t in words]
        got = ["~" if read[t] is None else letters(read[t]) for t in words]
        width = [max(len(a), len(b)) for a, b in zip(plain, got)]
        out.append(f"  line {n + 1:2d}  B {ranked[winner].beaks[n]} / {draw.setting.beaks[n]}")
        out.append("    plain " + " ".join(x.ljust(k) for x, k in zip(plain, width)))
        out.append("    read  " + " ".join(x.ljust(k) for x, k in zip(got, width)))
    return out


def differences(axes: dict, other: dict) -> str:
    return ", ".join(f"{k} {axes[k]} -> {other[k]}" for k in other if other[k] != axes[k])


def letters(classes) -> str:
    return "".join(latin17.LETTERS17[c] for c in classes)


def program_name(axes: dict) -> str:
    return " ".join(str(v) for k, v in axes.items() if k != "unit")


def describe(draw: Draw) -> str:
    return "\n".join(
        [
            "",
            f"phase {draw.phase}: text {draw.text} from unseen line {draw.line}: " + letters(draw.plain[:120]) + " ...",
            "true program: " + ", ".join(f"{k} {v}" for k, v in draw.axes.items()),
            f"drawn: start {draw.setting.origin}; B per line {' '.join(map(str, draw.setting.beaks))}",
            f"wrote {len(draw.written)} words, {sum(map(len, draw.written))} units from {sum(map(len, draw.taken))} plain letters; scribe {readback.ERR:.0%} local slips, F {readback.FOREIGN}",
            f"redraws (programs that cannot write the text): {len(draw.redraws)}" + "".join(f"\n  {r}" for r in draw.redraws),
            f"space: {len(draw.programs)} programs = the true one + {sum(distance(a, draw.axes) == 1 for a in draw.programs)} one axis away + {sum(distance(a, draw.axes) > 1 for a in draw.programs)} drawn from the {len(live_programs(draw.phase))} of the phase",
        ]
    )


def resumed(path: Path | None, registration: str, fingerprint: str) -> dict | None:
    """
    A checkpoint this job already wrote, under the same registration and the same draw.

    Raises:
        ValueError: The checkpoint's draw differs from this one under the same registration.
    """
    if path is None or not path.exists():
        return None
    record = json.loads(path.read_text())
    if record.get("registration") != registration:
        return None
    if record["fingerprint"] != fingerprint:
        raise ValueError(f"{path}: the same registration drew another text or program")
    return record


def job_lines(seeds=SEEDS) -> list[str]:
    return [f"wheel_vm_power: --phase {phase} --seed {seed} --shard {shard} --shards {SHARDS[phase]} --job {job_name(phase, seed, shard)}" for seed in seeds for phase in PHASE_LIST for shard in range(SHARDS[phase])]


def job_name(phase: str, seed: int, shard: int) -> str:
    return f"wheel_vm_power_{phase}_{seed:02d}_{shard}of{SHARDS[phase]}"


def print_jobs() -> None:
    print("\n".join(job_lines()))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--phase", required=True, choices=PHASE_LIST)
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--programs", type=int, default=None, help="programs in the space (default per phase: PROGRAMS)")
    p.add_argument("--checkpoint", default=None)
    p.add_argument("--job", default=None)
    args = p.parse_args()
    if args.programs is None:
        args.programs = PROGRAMS[args.phase]
    if not 0 <= args.shard < args.shards:
        p.error(f"shard {args.shard} of {args.shards}")
    return args


if __name__ == "__main__":
    try:
        main()
    except (ValueError, vm.VmError) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
