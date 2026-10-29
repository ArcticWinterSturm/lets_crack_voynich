"""
Does the wheel machine's interpreter (wheel_vm) find a program nobody told it, from that program's own cipher of a
known Latin text? (RemoteFox 26 Oct 2026: "can we test the C interpreter on something we know, just whether it
finds it somehow".)

Text      the Latin of the Cathar ritual of Lyon (box.sources.corpora, occitan_cathar_ritual): the Pater noster,
          "Quoniam tuum est regnum ...", John 1:1-17 of the Vulgate (data/period has no Latin Genesis and no Latin
          Pater noster of its own); folded into the 17 classes of the row (geo_readback.fold: p = f, q k c = c,
          j y = i, v w = u, x z = s); held out of the Latin model by construction (trained on latin_* texts only).
Programs  one live program of wheel_vm.HUMAN_AXES of every phase (A no step, B a step, C align), letter unit (his
          model: a piece a letter; verbose writes a whole cipher word a letter), not 1|2|3|4 (the brief), not
          `input ring4` (wheel_vm.dead since 26 Oct: ring 4 has no counter-sign for row places 9 and 16, so `find
          ring4` cannot write the letter there at any start; this text uses all 17 classes; the input is the ray
          under the row place, `find` on the row, in every program here), drawn
          with the seed; its settings drawn and printed: the alphabet's start ORIGIN (page), the beak B of every
          line, the marker count of every word (used where the program's marker is the scribe's choice).
Writing   the manuscript's mode: f66r's lines and word lengths (the plain letters run across the words, a cipher
          word ends where it reaches the length of f66r's word in its place, as geo_readback's plants), then
          box.control's scribe on every word: 4 % local slips, F 0.1 foreign units.
Search    a bounded space around the true program: every live program one axis away from it (same phase, letter
          unit, not 1|2|3|4) and a random draw of the rest of its phase, N programs in all; a machine = a program x
          17 starts of the alphabet; B searched per line over the 68 positions; a line scores the max over B of
          its log2 likelihood ratio alone (vm_score mode 2), a machine the sum over the lines. Two floors (a full
          search of every machine would take hours on two cores): every machine on the first FLOOR1_LINES lines,
          the best FLOOR2 machines on the whole page; the rest ranked behind them by the first floor.
Measure   (a) rank of the true program (its best start; 1 + programs strictly better), (b) lines whose found B is
          the drawn one (exact) and lines that write the same letters (B - B drawn = start - start drawn mod 17:
          the views turn with the beak, so start + k and B + k read alike up to the row's unevenness), (c) the
          decoded text beside the original, (d) share of letters read back (geo_readback.letters_back: per cipher
          word its letters minus the edit distance), and the same against the original moved by 7 words (chance).
          (b)-(d) with the true program at the settings the search found for it. Beside (a), registered after the
          smoke test: the rank by excess = the program's floor-1 score on the cipher minus its floor-1 score on
          the random words of the same text (the raw score is no likelihood across programs: a freer program, a
          ruler against its thread, a free marker against a fixed one, scores more on any text; the smoke test
          had such twins hundreds of bits above the true program, one of them reading at chance; wave 1 met the
          same and ranks by the excess over dealt wheels).
Nulls     the same search on the same cipher read through a shuffled wheel (WheelTable.shuffled: the items of
          rings 1, 3 and 4 dealt among their slots) and on random words of the same lengths (the cipher's units
          dealt across the text). The true program must not come first there.
Control   box.control, registered before the run: the three phases are the units (holds: the true program
          first), the nulls are the checks.
Merges    the plain text into the 17 classes of the row; nothing on the cipher side.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_known.py > wheel_vm_known_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import argparse
import numpy as np
import wheel_vm as vm
import multiprocessing
from box.plaintext import latin17
from box.wheel import readback
from box import report
from box import control
from box import sources
from dataclasses import field
from dataclasses import dataclass
from concurrent.futures import wait
from concurrent.futures import ProcessPoolExecutor

SEED = 2610
TEXT = "occitan_cathar_ritual"
PASSAGES = ("pater noster", "quoniam tuum", "in principio erat verbum")
PROGRAMS = {"A": 120, "B": 80, "C": 80}
COST = {"A": 1.0, "B": 1.6, "C": 2.7}
ORIGINS = vm.NPLACE
FLOOR1_LINES = 8
FLOOR2 = 60
SHOW_LINES = 10
WORKERS = 2
KINDS = ("known", "shuffled wheel", "random words")
SETTINGS = np.array([[b, 0, 0, 0] for b in range(vm.NPOS)], dtype=np.int32)

RULE = control.Rule(
    holds="excess rank <= 1",
    checks=(
        control.Check("shuffled wheel: true program not first", "shuffled wheel", "true rank >= 2", "every"),
        control.Check("random words: true program not first", "random words", "true rank >= 2", "every"),
        control.Check("shuffled wheel: true program not first by excess", "shuffled wheel", "excess rank >= 2", "every"),
    ),
    power=None,
    show=("true rank", "excess rank", "programs", "ties", "margin", "excess margin", "true on floor 2", "start right", "lines exact", "lines same letters", "letters back", "chance"),
    prediction=(
        "26 Oct evening, before this run (input ring4 dead, vm_forward refuses what the reading cannot read): the true\n"
        "  programs are row programs now; B first by excess as before; C (align) first by excess or a twin one axis away\n"
        "  within a few bits, the start right, letters back 0.3-0.45 under the scribe against chance ~0.07; A rank by\n"
        "  excess 1-5, start right; the nulls: the true program not first.\n"
        "earlier, for the run of 26 Oct afternoon: the controller's brief, from the interpreter's agent: phases B and C find the true program (6/6 of her\n"
        "  probes), phase A perhaps not (1/6); the shuffled wheel and the random words: the true program not first.\n"
        "mine: B and C first with most lines on the same letters and well over half the letters read back; A: a twin\n"
        "  one axis away (place 16, counter) within a few bits, rank 1 to 5.\n"
        "after the smoke test: by the raw score the true program not first in any phase (freer twins above it), by the\n"
        "  excess first in B and C, A open; the start of the alphabet right in all three, letters back 0.3-0.4."
    ),
    changes=(
        "smoke test before this run (seed 7, 30 programs a phase; its texts and programs are not this run's): raw rank of\n"
        "  the true program 3 / 5 / 5 (A / B / C), the winners its twins one axis away with a freer reading (shape\n"
        "  thread -> ruler, piece whole -> before, count i state -> i turn) 640 / 440 / 910 bits above it, the C winner\n"
        "  reading at chance (0.06 letters back); the true program's start right in all three, letters back 0.41 /\n"
        "  0.40 / 0.33 against chance 0.07 / 0.06 / 0.04; nulls: true rank 3-11 (shuffled wheel), 19-24 (random\n"
        "  words) of 30. Hence the units' rule became the rank by excess over the random words (raw rank beside),\n"
        "  checked on the shuffled wheel too; programs a phase 120 / 80 / 80 to stay near 30 min on two cores.\n"
        "26 Oct evening (this run): the run of the afternoon wrote its plants for A and C with `input ring4`; ring 4 has no\n"
        "  glyph for row places 9 and 16, and vm_forward wrote such a letter (A at start 15: n b; C at start 5: e n, 20 %\n"
        "  of C's letters) silently as the piece at the previous letter's ray while the reading back forbids it; C read\n"
        "  0.44 at its drawn settings and lost its start to 13 (holes d r). Now vm_forward refuses such a letter\n"
        "  (wheel_vm.Unwritable) and `input ring4` is dead (RemoteFox: the family is out); same seed, so new draws."
    ),
)

WORLD: readback.World | None = None


def main() -> None:
    global WORLD
    args = parse_args()
    page = readback.Page.of_f66r()
    text = next(t for t in sources.corpora.texts("occitan") if t.name == TEXT)
    run_box = control.Control("wheel_vm_known", RULE, measure, seed=args.seed, script=__file__)
    print(run_box.header(sources.banner(*page.provenance, text.source)))

    WORLD = readback.World.build()
    plain = known_plain()
    spec = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=readback.FOREIGN)
    sizes = dict(zip(vm.PHASES, args.programs))
    print(f"\nplain text: {TEXT}, passages starting {' / '.join(PASSAGES)}: {len(plain)} letters in the 17 classes {latin17.LETTERS17}")
    print("  " + letters(plain[:240]) + " ...")
    print(f"page: f66r's lines and word lengths (his reading), {page.size} words in {len(page.lines)} lines; scribe {spec.errors:.0%} local slips, F {spec.foreign}")
    print(f"search: a program x {ORIGINS} starts, B x {vm.NPOS} per line; floor 1 = the first {args.floor1_lines} lines, floor 2 = the best {FLOOR2} machines on the whole page; {args.workers} processes")

    knowns = {phase: draw_known(phase, page, plain, spec, run_box.rng, sizes[phase]) for phase in vm.PHASES}
    for known in knowns.values():
        print(describe_known(known))

    tasks = [Task(known.phase, kind, known.texts[kind], known.wheel_seed if kind == "shuffled wheel" else None, known.programs) for known in knowns.values() for kind in KINDS]
    found = run_searches(tasks, args.workers, args.floor1_lines)

    for phase, known in knowns.items():
        by_kind = {kind: found[(phase, kind)] for kind in KINDS}
        run_box.manuscript(f"phase {phase}", (by_kind, known, "known"))
        for kind in KINDS[1:]:
            run_box.candidate(kind, f"phase {phase}", (by_kind, known, kind))
    for phase, known in knowns.items():
        print(read_beside(known, found))
    print(run_box.report())


def known_plain() -> list[int]:
    """
    The plain letters: the lines of the text that start with PASSAGES, in order, folded into the 17 classes.

    Raises:
        ValueError: A passage not found.
    """
    chosen: dict[str, list[str]] = {}
    for line in sources.corpora.words("occitan", tokenizer="model", only=TEXT):
        start = next((p for p in PASSAGES if " ".join(line).startswith(p)), None)
        if start is not None and start not in chosen:
            chosen[start] = line
    missing = [p for p in PASSAGES if p not in chosen]
    if missing:
        raise ValueError(f"{TEXT}: no line starts with {missing}")
    return latin17.fold("".join(word for p in PASSAGES for word in chosen[p]))


def draw_known(phase: str, page: readback.Page, plain: list[int], spec: control.PlantSpec, rng: random.Random, n: int) -> Known:
    """The true program of a phase, its settings, its cipher of the plain text, the space searched and the null texts."""
    pool = live_programs(phase)
    axes = rng.choice(pool)
    setting = Setting(rng.randrange(ORIGINS), [rng.randrange(vm.NPOS) for _ in page.lines], [rng.randrange(1, 4) for _ in page.words])
    written, taken = encrypt(WORLD, page, axes, setting, plain, WORLD.book, spec, rng)
    programs = subspace(axes, pool, n, rng)
    texts = {
        "known": page.with_lines(readback.laid_out(written, page)),
        "random words": page.with_lines(readback.laid_out(vm.random_words(written, rng), page)),
    }
    texts["shuffled wheel"] = texts["known"]
    return Known(phase, axes, setting, written, taken, programs, texts, rng.randrange(1 << 30))


def live_programs(phase: str) -> list[dict]:
    """The live programs of a phase with the letter unit, ring 3 not on its own disc."""
    return [a for a in vm.human_space(phase) if not vm.dead(a) and a["unit"] == "letter" and a["discs"] != "1|2|3|4"]


def encrypt(world: readback.World, page: readback.Page, axes: dict, setting: Setting, plain: list[int], book: control.Book | None, spec: control.PlantSpec, rng: random.Random, text: str | None = None) -> tuple[list[tuple[str, ...]], list[tuple[int, ...]]]:
    """
    The program writing the plain letters in the manuscript's shape (f66r's word lengths), then the scribe on
    every word; the cipher words and the letters every word took. text: the program's text form when it is not
    vm.human_program(axes) (axes still name its views).

    Raises:
        ValueError: The plain text ran out before the page was written.
    """
    writer = vm.Machine(world, page, world.real, "letter", vm.human_views(axes["piece"], axes["shape"]))
    program = writer.assemble(text or vm.human_program(axes))
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    words, taken = writer.forward(program, writer.keys(page_in=[setting.origin, 0, 0, 0]), plain, lengths=lengths, setting=setting.lines(), per_line=True, marks=setting.marks)
    if sum(taken) > len(plain):
        raise ValueError(f"the page took {sum(taken)} letters, the text has {len(plain)}")

    groups, at = [], 0
    for k in taken:
        groups.append(tuple(plain[at : at + k]))
        at += k
    return [control.plant.scribe((), word, book, spec, rng) for word in words], groups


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


def run_searches(tasks: list[Task], workers: int, floor1_lines: int) -> dict[tuple[str, str], Found]:
    """Every task in a pool of `workers` processes, the largest first; progress per program through box.report."""
    total = sum(len(task.programs) for task in tasks)
    progress = report.Progress(report.job_name(), total=total, part="search", unit="prog")
    found = {}
    with multiprocessing.Manager() as manager, ProcessPoolExecutor(workers, initializer=start_worker) as pool:
        done_queue = manager.Queue()
        pending = {pool.submit(search, task, floor1_lines, done_queue) for task in sorted(tasks, key=lambda t: COST[t.phase] * len(t.programs), reverse=True)}
        while pending:
            finished, pending = wait(pending, timeout=10)
            while not done_queue.empty():
                phase, kind, n = done_queue.get()
                progress.advance(n, f"phase {phase} {kind}")
            for future in finished:
                result = future.result()
                found[(result.phase, result.kind)] = result
                print(f"  searched phase {result.phase} {result.kind}: {result.seconds:.0f} s", file=sys.stderr, flush=True)
    progress.finish()
    return found


def start_worker() -> None:
    global WORLD
    if WORLD is None:
        WORLD = readback.World.build()


def search(task: Task, floor1_lines: int, done_queue) -> Found:
    """
    One text through every machine of the space: floor 1 on the first lines, floor 2 on the whole page; the
    winner's reading, and for the known text the true program's best start, its B per line and its reading.
    """
    started = time.time()
    table = WORLD.real if task.wheel_seed is None else WORLD.real.shuffled(random.Random(task.wheel_seed), "shuffled")
    shelf = MachineShelf(WORLD, table)
    short = task.page.with_lines(task.page.lines[:floor1_lines])
    floor1 = np.empty((len(task.programs), ORIGINS))
    for i, axes in enumerate(task.programs):
        machine = shelf.machine(short, axes)
        program = machine.assemble(vm.human_program(axes))
        for origin in range(ORIGINS):
            floor1[i, origin] = line_table(machine, program, origin).max(1).sum()
        done_queue.put((task.phase, task.kind, 1))

    score = floor1.max(1)
    floor1_best = score.copy()
    survived = np.zeros(len(task.programs), dtype=bool)
    best_pair: dict[int, tuple[float, int, np.ndarray]] = {}
    for flat in np.argsort(floor1, axis=None)[::-1][:FLOOR2]:
        i, origin = divmod(int(flat), ORIGINS)
        machine = shelf.machine(task.page, task.programs[i])
        lines = line_table(machine, machine.assemble(vm.human_program(task.programs[i])), origin)
        total = float(lines.max(1).sum())
        if not survived[i] or total > score[i]:
            score[i] = total
            best_pair[i] = (total, origin, lines.argmax(1))
        survived[i] = True

    winner = max(range(len(task.programs)), key=lambda i: (survived[i], score[i]))
    _, w_origin, w_beaks = best_pair[winner]
    out = Found(task.phase, task.kind, score, floor1_best, survived, winner, w_origin, w_beaks.tolist(), shelf.read(task.page, task.programs[winner], w_origin, w_beaks))
    if task.kind == "known":
        true_machine = shelf.machine(task.page, task.programs[0])
        program = true_machine.assemble(vm.human_program(task.programs[0]))
        tables = [line_table(true_machine, program, origin) for origin in range(ORIGINS)]
        origin = int(np.argmax([t.max(1).sum() for t in tables]))
        out.true_origin = origin
        out.true_beaks = tables[origin].argmax(1).tolist()
        out.true_read = shelf.read(task.page, task.programs[0], origin, tables[origin].argmax(1))
    out.seconds = time.time() - started
    return out


def line_table(machine: vm.Machine, program: np.ndarray, origin: int) -> np.ndarray:
    """log2 likelihood ratio of every line alone under every B (lines x 68), the alphabet starting at `origin`."""
    return machine.score(program, machine.keys(page_in=[origin, 0, 0, 0]), SETTINGS, mode=2)


def measure(data, rng: random.Random) -> dict[str, float]:
    """
    The rank of the true program (programs on floor 2 before the rest; 1 + programs strictly better), the
    programs tied with it, its margin over the best other on floor 2 (bits); the rank and margin by excess (floor
    1 on this text minus floor 1 on the random words); for the known text the start and the B per line found
    against the drawn ones and the share of letters read back, with chance beside.
    """
    by_kind, known, kind = data
    found = by_kind[kind]
    key = np.where(found.survived, found.score, -np.inf)
    rest = np.where(found.survived, -np.inf, found.score)
    if found.survived[0]:
        better = (key > key[0]).sum()
        ties = (key == key[0]).sum() - 1
    else:
        better = found.survived.sum() + (rest > rest[0]).sum()
        ties = (rest == rest[0]).sum() - 1
    others = np.delete(key, 0)
    margin = float(key[0] - others.max()) if found.survived[0] and np.isfinite(others.max()) else float("nan")
    out = {"true rank": int(better) + 1, "programs": len(found.score), "ties": int(ties), "margin": margin, "true on floor 2": int(found.survived[0])}
    if kind != "random words":
        excess = found.floor1 - by_kind["random words"].floor1
        out |= {"excess rank": int((excess > excess[0]).sum()) + 1, "excess margin": float(excess[0] - np.delete(excess, 0).max())}
    if kind != "known":
        return out

    shift = found.true_origin - known.setting.origin
    pairs = list(zip(found.true_beaks, known.setting.beaks))
    moved = known.taken[7:] + known.taken[:7]
    return out | {
        "start right": int(found.true_origin == known.setting.origin),
        "lines exact": sum(b == t for b, t in pairs),
        "lines same letters": sum((b - t - shift) % vm.NPLACE == 0 for b, t in pairs),
        "letters back": latin17.letters_back(found.true_read, known.taken),
        "chance": latin17.letters_back(found.true_read, moved),
    }


def describe_known(known: Known) -> str:
    axes = known.axes
    s = known.setting
    out = [
        "",
        f"phase {known.phase}: true program " + ", ".join(f"{k} {v}" for k, v in axes.items()),
        *("    " + line for line in vm.human_program(axes).splitlines()),
        f"  drawn: start of the alphabet {s.origin}; B per line {' '.join(map(str, s.beaks))}",
        f"  marker count per word (where the scribe chooses it): {''.join(map(str, s.marks))}",
        f"  wrote {len(known.written)} words, {sum(map(len, known.written))} units from {sum(map(len, known.taken))} plain letters",
        f"  space: {len(known.programs)} programs = the true one + {sum(distance(a, axes) == 1 for a in known.programs)} one axis away + {sum(distance(a, axes) > 1 for a in known.programs)} drawn from the {len(live_programs(known.phase))} of the phase",
    ]
    return "\n".join(out)


def read_beside(known: Known, found: dict[tuple[str, str], Found]) -> str:
    """(c): the first SHOW_LINES lines: the cipher, the original letters every word took and what was read."""
    mine = found[(known.phase, "known")]
    shift = mine.true_origin - known.setting.origin
    out = ["", f"phase {known.phase}, the true program read back at the settings the search found: start {mine.true_origin} (drawn {known.setting.origin}); per line B found / drawn, = same letters, x not", "  ~ = a word read as a slip, letters in the classes " + latin17.LETTERS17]
    out += beside_lines(known, mine.true_read, mine.true_beaks, shift)
    excess = mine.floor1 - found[(known.phase, "random words")].floor1
    first = int(excess.argmax())
    out.append(f"  first by excess: {'the true program' if first == 0 else 'another program (' + differences(known.axes, known.programs[first]) + ')'}, {excess[first]:.1f} bits; the true program {excess[0]:.1f}")
    if mine.winner != 0:
        diff = differences(known.axes, known.programs[mine.winner])
        out += ["", f"phase {known.phase}: the raw score's winner is another program ({diff}), start {mine.winner_origin}; its reading:"]
        out += beside_lines(known, mine.winner_read, mine.winner_beaks, mine.winner_origin - known.setting.origin)
        out.append(f"  winner's letters back {latin17.letters_back(mine.winner_read, known.taken):.3f}")
    return "\n".join(out)


def differences(axes: dict, other: dict) -> str:
    return ", ".join(f"{k} {axes[k]} -> {other[k]}" for k in other if other[k] != axes[k])


def beside_lines(known: Known, read: list, beaks: list[int], shift: int) -> list[str]:
    out, at = [], 0
    page = known.texts["known"]
    for n, line in enumerate(page.lines[:SHOW_LINES]):
        words = range(at, at + len(line))
        at += len(line)
        cipher = ["".join(known.written[t]) for t in words]
        plain = [letters(known.taken[t]) for t in words]
        got = ["~" if read[t] is None else letters(read[t]) for t in words]
        width = [max(map(len, column)) for column in zip(cipher, plain, got)]
        b, t = beaks[n], known.setting.beaks[n]
        out.append(f"  line {n + 1:2d}  B {b} / {t} {'=' if (b - t - shift) % vm.NPLACE == 0 else 'x'}")
        for label, row in (("cipher", cipher), ("plain", plain), ("read", got)):
            out.append(f"    {label:7s}" + " ".join(x.ljust(w) for x, w in zip(row, width)))
    return out


def letters(classes) -> str:
    return "".join(latin17.LETTERS17[c] for c in classes)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--programs", type=int, nargs=3, default=list(PROGRAMS.values()), metavar=("A", "B", "C"), help="programs in the space of every phase")
    p.add_argument("--seed", type=int, default=SEED)
    p.add_argument("--workers", type=int, default=WORKERS)
    p.add_argument("--floor1-lines", type=int, default=FLOOR1_LINES)
    return p.parse_args()


class MachineShelf:
    """The machines of one search, one for every page and piece x shape (building one costs seconds: its views)."""

    def __init__(self, world: readback.World, table: readback.WheelTable) -> None:
        self.world = world
        self.table = table
        self.machines: dict[tuple, vm.Machine] = {}

    def machine(self, page: readback.Page, axes: dict) -> vm.Machine:
        key = (id(page), axes["piece"], axes["shape"])
        if key not in self.machines:
            self.machines[key] = vm.Machine(self.world, page, self.table, "letter", vm.human_views(axes["piece"], axes["shape"]))
        return self.machines[key]

    def read(self, page: readback.Page, axes: dict, origin: int, beaks, text: str | None = None) -> list:
        machine = self.machine(page, axes)
        setting = np.array([[int(b), 0, 0, 0] for b in beaks], dtype=np.int32)
        read, _ = machine.decode(machine.assemble(text or vm.human_program(axes)), machine.keys(page_in=[origin, 0, 0, 0]), setting, per_line=True)
        return read


@dataclass(frozen=True)
class Setting:
    origin: int
    beaks: list[int]
    marks: list[int]

    def lines(self) -> np.ndarray:
        return np.array([[b, 0, 0, 0] for b in self.beaks], dtype=np.int32)


@dataclass(frozen=True)
class Known:
    phase: str
    axes: dict
    setting: Setting
    written: list[tuple[str, ...]]
    taken: list[tuple[int, ...]]
    programs: list[dict]
    texts: dict[str, readback.Page]
    wheel_seed: int


@dataclass(frozen=True)
class Task:
    phase: str
    kind: str
    page: readback.Page
    wheel_seed: int | None
    programs: list[dict]


@dataclass
class Found:
    phase: str
    kind: str
    score: np.ndarray
    floor1: np.ndarray
    survived: np.ndarray
    winner: int
    winner_origin: int
    winner_beaks: list[int]
    winner_read: list
    true_origin: int = -1
    true_beaks: list[int] = field(default_factory=list)
    true_read: list = field(default_factory=list)
    seconds: float = 0.0


if __name__ == "__main__":
    try:
        main()
    except (ValueError, vm.VmError) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
