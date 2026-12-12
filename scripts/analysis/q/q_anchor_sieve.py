"""
Q anchors (theory q_jen_z_qokar, catalogue P-C; RemoteFox 26 Oct 2026: "q is on the wheel once, so it can hardly come
from anywhere else", and the axiom "the scribe adds nothing"): the wheel f57v carries q once, the item qokar of ring 1
(222.3-231.45 deg, the glyph q 222.3-224.15, right after the beak v at 195.5). Every q of the book is then copied
from qokar, so at every word with q the line stood on qokar: an anchor of the machine's state.

Step 1, `writers`: which machines can write a piece with q at all? A piece with q needs a line that crosses qokar's q
on ring 1 (or the half of qokar the piece keeps). For every class of the machines of wave 1 (geo_readback), wave 2
(geo_readback2, spaces 2a and 2b, the merged batches) and the human space of the interpreter (wheel_vm.HUMAN_AXES,
the dead programs left out) the cells (beak or pointer on the row, 68, x offset of the letter's place, 17) where the
scribe's piece (the exact line, as the writers write) holds q, and how many machines of the class that leaves. A
class that never writes q cannot write the q words (15.3 % of the words of paragraphs, box.sources) and has to read
every one of them as foreign units. Known answer: the writers themselves (geo_readback2.write, wheel_vm's forward)
run on held-out Latin under random settings; a class the table says never writes q must write no q (fail loud).
What merges: wave 2's geometrically identical batches (geo_readback2.equivalents); the human space counts every
live combination of the axes.

Step 2, `kinematic`: the q writers whose pointer per word does not depend on the plain text: a setting per line (the
pointer at the line's start, 68) and a step per word that is none, a fixed shift (human +-1 / +-17 per word; wave 2
verbose one / quarter / running, a letter being a word) or driven by the cipher word as written (wave 2 length /
cipherlast / cipherclass); no step per plain letter. Measure, per line and class: the line starts under which every
q word of the line has a q piece on the ring its parity gives (L0) that also lies in the word with its q on the
word's q (L1; a piece of qokar is q / qo / qok / qokar, so `qokeey` cannot come from the whole item). A word
without q constrains nothing: the plain text can avoid the letter whose place stands on qokar (that is the plain
text constraint of step 3). Per text (hands, the five long pages) the classes that keep a start on every q line
(strictly, within 5 %), machines so, starts kept and bits per q line. Null: the words of every line shuffled
(NULL_DRAWS); a class without a step per word is blind to it by construction. Control (before the manuscript, the
run stops when it fails): plants of hand 2's first 400 lines written by the writers themselves (wheel_vm's forward
for human programs with step +1 and +17 per word, geo_readback2.write for wave 2 with the step cipherlast), B
drawn per line, box.control's 4 % local slips; the true class keeps its B on >= 95 % of the q lines whose q it
wrote and dies on <= 5 % of all q lines; +17 per word also sees order (null z >= 3). box.control's slips put a
seam start or a book unit in front or inside, q among them: lines with such a q are counted apart (P-C would
forbid them). A stress plant with F 0.1 foreign book units is printed, not checked.

Step 3 (not built, see the run's last lines): where the pointer depends on the plain text (a step per letter by
one, a quarter, the letter's order or the running key; the marker counts that move P or R; align on the last
letter) a q word pins the pointer to the window of row items 36-54 (thread / ruler, ring 1 standing; other
geometries their own window) at that word: the plain text between two q words must move the pointer by an amount
that lands in the window again. For a step per letter by c that is c x (letters between) mod 68 within -18..+18
of 68, for the letter's order the sum of (order + 1) of the letters between mod 68 within that band (a checksum of
the plain text, ~1 bit per pair of q words); the reading back (the forward pass over pointer x class in
geo_readback.Reader / wheel_vm's decode) takes it as a mask on the hidden state at every q word: zero extra cost per
machine, the state at q words cut from 68 to 17-19.

Changes (30 Oct 2026, battery, phase 3a): run(sources) for the battery is step 2 (kinematic) on the battery's setting
(transcription and alphabet); the null of every text and level draws from its own stream (box.control.streams;
before, one stream through the plants and the texts in order); a failed control returns its verdict instead of
exiting (main still exits 1). Step 1 (writers) stays with main.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/q/q_anchor_sieve.py writers > q_anchor_sieve_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/q/q_anchor_sieve.py kinematic >> q_anchor_sieve_run.txt   (--probe: the plants only)
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
from dataclasses import dataclass
from collections import Counter
from collections import defaultdict

import numpy as np
import wheel_vm as vm
from box.plaintext import latin17
from box.score import search_result
from box.wheel import readback
from box.wheel import machine_spaces

from box import report
from box import result
from box import control
from box import sources
from box.control import streams

COST = "heavy"
NPOS = readback.NPOS
NPLACE = latin17.NPLACE
QOKAR = "qokar"
SEED = 2627
FORWARD_SAMPLE = 40
FORWARD_SETTINGS = 3


@dataclass(frozen=True)
class Klass:
    """A class of machines as step 1 groups them: family, the axes that decide where the line meets ring 1, the count."""

    family: str
    key: tuple
    machines: int
    q_cells: int
    note: str = ""

    @property
    def writes_q(self) -> bool:
        return self.q_cells > 0


def q_share() -> tuple[int, int, dict[str, tuple[int, int]], Counter]:
    """Words of paragraphs with q (his reading where he read the page), per hand, and the position of the first q."""
    text = sources.pages()
    words = with_q = 0
    hands: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    first = Counter()
    for word in text.words():
        units = word.readings()[0]
        words += 1
        hands[word.hand][0] += 1
        if "q" in units:
            with_q += 1
            hands[word.hand][1] += 1
            first[min(units.index("q"), 3)] += 1
    return words, with_q, {h: (v[1], v[0]) for h, v in sorted(hands.items())}, first


def qokar_geometry(table: readback.WheelTable) -> str:
    item = next(it for it in table.rings[1] if it.text == QOKAR)
    units = " ".join(f"{''.join(u.readings[0])} {u.start:.2f}-{u.end:.2f}" for u in item.units)
    rows = [k for k in range(NPOS) if (table.rowmid[k] - item.start) % 360 < (item.end - item.start) % 360]
    return (
        f"qokar on ring 1: {item.start:.2f}-{item.end:.2f} deg ({units}); the only q of rings 0-5\n"
        f"row items (ring 2) whose middle stands on qokar: {', '.join(f'{k} ({table.rowmid[k]:.2f})' for k in rows)}\n"
        f"beaks: ring 4 {table.beak4:.2f}, ring 3 {table.beak3:.2f}, ring 1 {', '.join(f'{v:.2f}' for v in machine_spaces.r1beak_angles().values())}"
    )


def wave1_classes() -> list[Klass]:
    """Wave 1 writes a piece of ring 3, in verbose with ring 4's glyph in front (gr.WRITABLE): never ring 1."""
    table = readback.WheelTable.real()
    ring3_q = any("q" in "".join(r) for item in table.rings[3] for u in item.units for r in u.readings)
    if ring3_q or "q" in readback.WRITABLE:
        raise ValueError("wave 1 can write q: the table of rings changed")
    out = Counter((m.batch.shape, m.batch.piece) for m in readback.MACHINES)
    return [Klass("wave 1", ("ring 3 (+ ring 4 glyph)", shape, piece), n, 0) for (shape, piece), n in sorted(out.items())]


def wave2_q_cells(wheel: machine_spaces.Wheel, batch: machine_spaces.Batch) -> int:
    if 1 not in {batch.ring(0), batch.ring(1)}:
        return 0
    return sum("q" in wheel.written(batch, 1, s, o)[0] for s in range(NPOS) for o in range(NPLACE))


def wave2_classes(wheel: machine_spaces.Wheel, progress: report.Progress) -> list[Klass]:
    grouped: dict[tuple, list[int]] = defaultdict(lambda: [0, 0])
    for space in machine_spaces.SPACES:
        for batch in machine_spaces.space_batches(space):
            members = len(machine_spaces.space_members(space, batch.geometry))
            beak = f" r1beak {batch.r1beak}" if batch.geo.pointer == 1 else ""
            key = (space, batch.output, batch.geometry + beak, batch.shape, batch.piece)
            cells = wave2_q_cells(wheel, batch)
            grouped[key][0] += members
            grouped[key][1] = max(grouped[key][1], cells)
            progress.advance(1, f"wave 2 {space}")
    return [Klass("wave 2", key, n, cells) for key, (n, cells) in sorted(grouped.items())]


def human_cells(view: vm.View, axes: dict) -> np.ndarray:
    """
    The piece the scribe writes on ring 1 for every (pointer P, offset of the letter's place) under a human
    program's find and emit (wheel_vm.c: Q = P + (place - P) mod 17, place 16 under `beak` Q = P, +34 the other
    side, ring 1's view is fixed with the row, rho = 0), ring 4's glyph in front for the counter `glyph`.
    """
    out = np.empty((NPOS, NPLACE), dtype=object)
    shift = 34 if axes["counter"] == "opposite" else 0
    for p, o in itertools.product(range(NPOS), range(NPLACE)):
        place = (p + o) % NPLACE
        q = p if axes["place16"] == "beak" and place == machine_spaces.PLACE16 else p + o
        d = (q + shift) % NPOS
        glyph = view.pick_glyph[d] if axes["counter"] == "glyph" else None
        out[p, o] = ((glyph,) if glyph else ()) + tuple(view.pick[d])
    return out


def human_rings(axes: dict) -> frozenset[str]:
    """
    The views a program can emit from (static): ring1 / ring3 outputs fixed; graph: R starts on ring 3 (the line
    block sets R 1) and the hands' graph (next 1,3,3,2, ring 0,1,2,1) never comes back to node 0, so R stays on
    rings 3 and 4; `i ring` sets R = ring[c] for the marker c = 1..3, which reaches ring 1.
    """
    if axes["output"] == "ring1":
        return frozenset({"r1"})
    rings = {"r3"}
    if axes["output"] == "graph":
        rings.add("r4")
    if axes["count"] == "i ring":
        rings |= {"r1", "r3", "r4"}
    return frozenset(rings)


def human_classes(table: readback.WheelTable, progress: report.Progress) -> tuple[list[Klass], dict]:
    views = {(piece, shape): vm.View(vm.ViewSpec.parse(f"r1.{piece}.{shape}"), table, search_result.TOL) for piece in vm.HUMAN_AXES["piece"] for shape in vm.HUMAN_AXES["shape"]}
    grouped: dict[tuple, list[int]] = defaultdict(lambda: [0, 0])
    cells_of: dict[tuple, np.ndarray] = {}
    for axes in vm.human_space():
        progress.advance(1, "human space")
        if vm.dead(axes):
            continue
        rings = human_rings(axes)
        cell_key = (axes["piece"], axes["shape"], axes["counter"], axes["place16"])
        if cell_key not in cells_of:
            cells_of[cell_key] = human_cells(views[(axes["piece"], axes["shape"])], axes)
        cells = int(sum("q" in c for c in cells_of[cell_key].reshape(-1))) if "r1" in rings else 0
        route = axes["output"] + (" + i ring" if axes["count"] == "i ring" else "")
        key = (route, axes["discs"], axes["shape"], axes["piece"], axes["counter"])
        grouped[key][0] += 1
        grouped[key][1] = max(grouped[key][1], cells)
    out = []
    for key, (n, cells) in sorted(grouped.items()):
        note = "as coded; ring 1 turning with rings 3-4 against the row (wave 2 T2) writes no q" if key[1] == "1|2|34" and cells else ""
        out.append(Klass("human", key, n, cells, note))
    return out, cells_of


def latin_letters(n: int, rng: random.Random) -> list[int]:
    letters = latin17.fold("".join(w for line in sources.corpora.words("latin", only=latin17.PLANT_TEXT) for w in line))
    start = rng.randrange(len(letters) - n)
    return letters[start : start + n]


def forward_wave2(wheel: machine_spaces.Wheel, page: readback.Page, rng: random.Random, progress: report.Progress) -> dict[str, list[int]]:
    """Known answer for wave 2: sampled machines written on f66r's words from Latin; [machines, with q, q words, words]."""
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    out: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0])
    for space in machine_spaces.SPACES:
        batches = list(machine_spaces.space_batches(space))
        by_status: dict[bool, list[machine_spaces.Batch]] = defaultdict(list)
        for batch in batches:
            by_status[wave2_q_cells(wheel, batch) > 0].append(batch)
        for status, pool in by_status.items():
            for batch in rng.sample(pool, min(FORWARD_SAMPLE, len(pool))):
                member = rng.choice(machine_spaces.space_members(space, batch.geometry))
                plain = [(x,) for x in latin_letters(4 * sum(lengths), rng)]
                words = machine_spaces.write(page, wheel, machine_spaces.Machine(batch, member), plain, lengths=lengths)
                q = sum("q" in w for w in words)
                row = out[f"wave 2 {space} {'q' if status else 'never'}"]
                row[0] += 1
                row[1] += q > 0
                row[2] += q
                row[3] += len(words)
                progress.advance(1, "forward wave 2")
    return out


def forward_human(world: readback.World, page: readback.Page, rng: random.Random, progress: report.Progress) -> dict[str, list[int]]:
    """Known answer for the human space: sampled live programs on f66r's words, B random per line, markers random."""
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    live = [a for a in vm.human_space() if not vm.dead(a)]
    machines: dict[tuple, vm.Machine] = {}
    by_status: dict[str, list[dict]] = defaultdict(list)
    for axes in live:
        status = "q" if "r1" in human_rings(axes) and not (axes["piece"] == "after" and axes["shape"] == "beak") else "never"
        by_status[status].append(axes)
    out: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0])
    for status, pool in sorted(by_status.items()):
        for axes in rng.sample(pool, min(FORWARD_SAMPLE * 4, len(pool))):
            key = (axes["unit"], axes["piece"], axes["shape"])
            if key not in machines:
                machines[key] = vm.Machine(world, page, world.real, axes["unit"], vm.human_views(axes["piece"], axes["shape"]))
            machine = machines[key]
            program = machine.assemble(vm.human_program(axes))
            q = total = 0
            for _ in range(FORWARD_SETTINGS):
                n = len(lengths) if axes["unit"] == "verbose" else 4 * sum(lengths)
                plain = latin_letters(n, rng)
                setting = np.array([[rng.randrange(NPOS), 0, 0, 0] for _ in page.lines], dtype=np.int32)
                marks = [rng.randrange(1, 4) for _ in page.words]
                try:
                    words, _ = machine.forward(program, machine.keys(page_in=[rng.randrange(NPLACE), 0, 0, 0]), plain, lengths=lengths if axes["unit"] == "letter" else None, word_end=list(range(1, len(lengths) + 1)) if axes["unit"] == "verbose" else None, setting=setting, per_line=True, marks=marks)
                except vm.Unwritable:
                    continue
                q += sum("q" in w for w in words)
                total += len(words)
            row = out[f"human {status}"]
            row[0] += 1
            row[1] += q > 0
            row[2] += q
            row[3] += total
            progress.advance(1, "forward human")
    return out


def klass_table(classes: list[Klass], columns: tuple[str, ...]) -> list[str]:
    lines = ["  " + " | ".join(columns) + " | machines | q cells of 1156 | writes q"]
    for k in classes:
        lines.append("  " + " | ".join(str(x) for x in k.key) + f" | {k.machines} | {k.q_cells} | {'yes' if k.writes_q else 'NEVER'}" + (f"  ({k.note})" if k.note else ""))
    return lines


def summary(name: str, classes: list[Klass]) -> str:
    total = sum(k.machines for k in classes)
    never = sum(k.machines for k in classes if not k.writes_q)
    return f"{name}: {never} of {total} machines never write q ({never / total:.1%}); {total - never} can ({(total - never) / total:.1%})"


def writers(args: argparse.Namespace) -> None:
    rng = random.Random(streams.salted_seed(SEED))
    table = readback.WheelTable.real()
    wheel = machine_spaces.Wheel(table)
    words, with_q, hands, first = q_share()
    text = sources.pages()
    print(sources.banner(text))
    print("q_anchor_sieve writers: which machines can write a piece with q at all (step 1)")
    print()
    print(qokar_geometry(table))
    print(f"words of paragraphs with q: {with_q} of {words} ({with_q / words:.1%}); first q at unit 0 / 1 / 2 / 3+: {first[0]} / {first[1]} / {first[2]} / {first[3]}")
    print("per hand (q words / words): " + ", ".join(f"{h} {q}/{n} ({q / n:.1%})" for h, (q, n) in hands.items()))
    print()
    batches = sum(len(machine_spaces.space_batches(s)) for s in machine_spaces.SPACES)
    live = sum(1 for _ in vm.human_space())
    progress = report.Progress(report.job_name(), total=batches + live + 2 * 2 * FORWARD_SAMPLE * 2 + 2 * 4 * FORWARD_SAMPLE, part="writers")
    w1 = wave1_classes()
    w2 = wave2_classes(wheel, progress)
    human, _ = human_classes(table, progress)
    print("Wave 1 (geo_readback): the piece is always ring 3's, the glyph in front ring 4's (o l d r k m f p t y e s)")
    print(summary("wave 1", w1))
    print()
    print("Wave 2 (geo_readback2): output ring per letter (letter unit: its order in the word; verbose: the word's order in the line)")
    print(summary("wave 2, both spaces", w2))
    for space in machine_spaces.SPACES:
        print(summary(f"wave 2 space {space}", [k for k in w2 if k.key[0] == space]))
    by_route: dict[tuple, list[int]] = defaultdict(lambda: [0, 0])
    for k in w2:
        by_route[(k.key[0], k.key[1], k.key[2])][0] += k.machines
        by_route[(k.key[0], k.key[1], k.key[2])][1] += k.machines * k.writes_q
    print("  space | output | geometry | machines | of them can write q")
    for key, (n, q) in sorted(by_route.items()):
        print(f"  {' | '.join(key)} | {n} | {q}")
    print("  classes writing q (space | output | geometry | shape | piece):")
    print("\n".join(line for line in klass_table([k for k in w2 if k.writes_q], ("space", "output", "geometry", "shape", "piece"))))
    print()
    print("Human space (wheel_vm.HUMAN_AXES, live combinations; route = output and whether `i ring` moves R)")
    print(summary("human", human))
    by_route = defaultdict(lambda: [0, 0])
    for k in human:
        by_route[(k.key[0], k.key[1])][0] += k.machines
        by_route[(k.key[0], k.key[1])][1] += k.machines * k.writes_q
    print("  route | discs | programs | of them can write q")
    for key, (n, q) in sorted(by_route.items()):
        print(f"  {' | '.join(key)} | {n} | {q}")
    print("  classes writing q (route | discs | shape | piece | counter):")
    print("\n".join(klass_table([k for k in human if k.writes_q], ("route", "discs", "shape", "piece", "counter"))))
    corrected = [Klass(k.family, k.key, k.machines, 0 if k.note else k.q_cells) for k in human]
    print(summary("human with ring 1 under 1|2|34 turning with rings 3-4 (wave 2's T2 geometry)", corrected))
    print()
    world = readback.World.build()
    page = readback.Page.of_f66r()
    checks = {**forward_wave2(wheel, page, rng, progress), **forward_human(world, page, rng, progress)}
    print("Known answer (the writers on held-out Latin, f66r's word lengths, random members / beaks per line / markers):")
    print("  sample | machines run | machines that wrote q | q words | words")
    failed = []
    for name, (n, with_any, q, total) in sorted(checks.items()):
        print(f"  {name} | {n} | {with_any} | {q} | {total}")
        if name.endswith("never") and q:
            failed.append(name)
    progress.finish()
    if failed:
        print(f"FAIL: {', '.join(failed)} wrote q although the table says never")
        sys.exit(1)
    print("check: every machine the table says never writes q wrote none: pass")


@dataclass(frozen=True)
class Kin:
    """
    A kinematic class: machines whose pointer per word does not depend on the plain text. `pieces[s]` = the pieces
    with q the scribe can write on ring 1 with the pointer on row item s (any offset of the letter's place);
    `move[s]` = the pointer after a word; parity = the ring of a letter (r1; alt13 / alt31 by the letter's order in
    the word, letter unit, or the word's order in the line, verbose); `cipher` = a word step driven by the cipher
    word as written (wave 2's length / cipherlast / cipherclass, `sense` its sign), then `move` is not used.
    """

    family: str
    label: str
    machines: int
    unit: str
    parity: str
    move: tuple[int, ...]
    pieces: tuple[frozenset, ...]
    cipher: str = ""
    sense: int = 0

    @property
    def signature(self) -> tuple:
        return (self.unit, self.parity, self.move, self.pieces, self.cipher, self.sense)


WAVE2_WORD_STEPS = {"letter": ("none", "length", "cipherlast", "cipherclass"), "verbose": ("none", "one", "quarter", "running", "length", "cipherlast", "cipherclass")}
CIPHER_STEPS = ("length", "cipherlast", "cipherclass")
HUMAN_WORD_STEPS = {"letter": ("none", "+1 word", "-1 word", "+17 word", "-17 word"), "verbose": ("none", "+1 letter", "-1 letter", "+17 letter", "-17 letter")}
STILL_COUNTS = ("none", "i state", "e state")
TOLERANCE = 0.05
NULL_DRAWS = 20
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
PLANT_LINES = 400


def shift_move(c: int) -> tuple[int, ...]:
    return tuple((s + c) % NPOS for s in range(NPOS))


def wave2_kin(wheel: machine_spaces.Wheel, batch: machine_spaces.Batch, members: int) -> Kin:
    pieces = tuple(frozenset(p for o in range(NPLACE) if "q" in (p := wheel.written(batch, 1, s, o)[0])) for s in range(NPOS))
    sense = batch.sense
    if batch.step == "running":
        move = tuple(wheel.table.run_move(s, sense) for s in range(NPOS))
    else:
        move = shift_move(sense * {"one": 1, "quarter": NPLACE}.get(batch.step, 0))
    cipher = batch.step if batch.step in CIPHER_STEPS else ""
    label = f"{batch.unit} {batch.shape} {batch.piece} step {batch.step} {batch.geometry}" + (f" r1beak {batch.r1beak}" if batch.geo.pointer == 1 else "") + f" out {batch.output}"
    return Kin("wave 2", label, members, batch.unit, batch.output, move, pieces, cipher, sense if cipher else 0)


def wave2_kins(wheel: machine_spaces.Wheel) -> tuple[list[Kin], Counter]:
    """Wave 2's machines with a pointer per word free of the plain text, and how the q writers of 2a split by coverage."""
    out, coverage = [], Counter()
    for batch in machine_spaces.space_batches("2a"):
        members = len(machine_spaces.space_members("2a", batch.geometry))
        if not wave2_q_cells(wheel, batch):
            continue
        if batch.step not in WAVE2_WORD_STEPS[batch.unit]:
            coverage["wave 2 plain-text-dependent step"] += members
            continue
        coverage["wave 2 kinematic"] += members
        out.append(wave2_kin(wheel, batch, members))
    return out, coverage


def human_kins(table: readback.WheelTable) -> tuple[list[Kin], Counter]:
    views = {(piece, shape): vm.View(vm.ViewSpec.parse(f"r1.{piece}.{shape}"), table, search_result.TOL) for piece in vm.HUMAN_AXES["piece"] for shape in vm.HUMAN_AXES["shape"]}
    out, coverage, cells_of = [], Counter(), {}
    for axes in vm.human_space():
        if vm.dead(axes) or "r1" not in human_rings(axes):
            continue
        key = (axes["piece"], axes["shape"], axes["counter"], axes["place16"])
        if key not in cells_of:
            cells_of[key] = human_cells(views[(axes["piece"], axes["shape"])], axes)
        cells = cells_of[key]
        if not any("q" in c for c in cells.reshape(-1)):
            continue
        if axes["output"] != "ring1" or axes["count"] not in STILL_COUNTS:
            coverage["human: the marker moves P or R (read from the cipher word's end)"] += 1
            continue
        if axes["quarters"] != "none":
            coverage["human: quarters per letter"] += 1
            continue
        if axes["step"] not in HUMAN_WORD_STEPS[axes["unit"]]:
            coverage["human plain-text-dependent step"] += 1
            continue
        coverage["human kinematic"] += 1
        sense = -1 if axes["discs"] == "1|2|34" else 1
        k = 0 if axes["step"] == "none" else int(axes["step"].split()[0])
        pieces = tuple(frozenset(c for c in cells[s] if "q" in c) for s in range(NPOS))
        label = f"{axes['unit']} {axes['shape']} {axes['piece']} step {axes['step']} {axes['discs']} counter {axes['counter']} p16 {axes['place16']}"
        out.append(Kin("human", label, 1, axes["unit"], "r1", shift_move(sense * k), pieces))
    return out, coverage


def merged(kins: list[Kin]) -> list[Kin]:
    """Kins that sieve alike (same pieces, moves, unit, parity) merged; machines summed, the first label kept."""
    groups: dict[tuple, list[Kin]] = {}
    for k in kins:
        groups.setdefault((k.family, k.signature), []).append(k)
    return [Kin(g[0].family, g[0].label + (f" (+{len(g) - 1} alike)" if len(g) > 1 else ""), sum(k.machines for k in g), g[0].unit, g[0].parity, g[0].move, g[0].pieces, g[0].cipher, g[0].sense) for g in groups.values()]


def fits(piece: tuple[str, ...], readings: tuple[tuple[str, ...], ...]) -> tuple[bool, bool]:
    """(the piece lies in the word with its q on the word's first q, starting at unit 0; ... starting later)."""
    i = piece.index("q")
    at_start = later = False
    for r in readings:
        if "q" not in r:
            continue
        j = r.index("q")
        a = j - i
        if a >= 0 and tuple(r[a : a + len(piece)]) == piece:
            at_start |= a == 0
            later |= a > 0
    return at_start, later


@dataclass
class Sieve:
    """
    Every kin against lines of words (each word the tuple of its readings): per line the pointer settings at the
    line's start (68) under which every q word has a q piece (L0) that fits the word (L1) on the ring its parity
    gives; a word without q constrains nothing (the plain text can avoid the letter on qokar).
    """

    kins: list[Kin]

    def __post_init__(self) -> None:
        self.move = np.array([k.move for k in self.kins], dtype=np.int64)
        self.all_pieces = sorted({p for k in self.kins for ps in k.pieces for p in ps})
        self.has = np.zeros((len(self.kins), NPOS, len(self.all_pieces)), dtype=bool)
        index = {p: n for n, p in enumerate(self.all_pieces)}
        for a, k in enumerate(self.kins):
            for s, ps in enumerate(k.pieces):
                for p in ps:
                    self.has[a, s, index[p]] = True
        self.unit_verbose = np.array([k.unit == "verbose" for k in self.kins])
        self.by_cipher = {step: np.array([k.sense if k.cipher == step else 0 for k in self.kins], dtype=np.int64) for step in CIPHER_STEPS}
        self.cipher_kin = np.array([bool(k.cipher) for k in self.kins])
        self.table = readback.WheelTable.real()
        self.parity = [k.parity for k in self.kins]
        self.types: dict[tuple, int] = {}
        self.feasible: list[np.ndarray] = []
        self._roles: dict[int, np.ndarray] = {}

    def type_of(self, readings: tuple) -> int:
        if readings not in self.types:
            self.types[readings] = len(self.types)
            fit = np.array([fits(p, readings) for p in self.all_pieces], dtype=bool).reshape(-1, 2)
            out = np.zeros((2, 3, len(self.kins), NPOS), dtype=bool)
            for level in (0, 1):
                for role in range(3):
                    if level == 0:
                        ok = np.ones(len(self.all_pieces), dtype=bool)
                    elif role == 0:
                        ok = fit[:, 0] | fit[:, 1]
                    elif role == 1:
                        ok = fit[:, 0]
                    else:
                        ok = fit[:, 1]
                    out[level, role] = (self.has & ok[None, None, :]).any(2)
            self.feasible.append(out)
        return self.types[readings]

    def roles(self, t: int) -> np.ndarray:
        if t % 2 not in self._roles:
            self._roles[t % 2] = self.roles_of(t % 2)
        return self._roles[t % 2]

    def roles_of(self, t: int) -> np.ndarray:
        """
        Per kin the role of a q word at order t in its line: 0 any start, 1 only a start at unit 0, 2 only a later
        start, 3 impossible (its letter or word is on ring 3).
        """
        out = np.zeros(len(self.kins), dtype=np.int64)
        for a, parity in enumerate(self.parity):
            if parity == "r1":
                continue
            first_on_1 = parity == "alt13"
            if self.unit_verbose[a]:
                out[a] = 0 if (t % 2 == 0) == first_on_1 else 3
            else:
                out[a] = 0 if first_on_1 else 2
        return out

    def line(self, words: list[tuple], level: int) -> np.ndarray:
        """ok[kin, sigma0] for one line."""
        n = len(self.kins)
        state = np.tile(np.arange(NPOS), (n, 1))
        ok = np.ones((n, NPOS), dtype=bool)
        rows = np.arange(n)[:, None]
        for t, readings in enumerate(words):
            if any("q" in r for r in readings):
                f = self.feasible[self.type_of(readings)][level]
                role = self.roles(t)
                got = np.zeros((n, NPOS), dtype=bool)
                for r in (0, 1, 2):
                    pick = role == r
                    if pick.any():
                        got[pick] = f[r][rows[pick], state[pick]]
                ok &= got
            state = self.move[rows, state]
            if self.cipher_kin.any():
                state = (state + self.cipher_delta(readings)[:, None]) % NPOS
        return ok

    def cipher_delta(self, readings: tuple) -> np.ndarray:
        """The pointer's move after a word for the cipher-driven kins (gr.word_move on the word's first canonical reading)."""
        written = min(readings, key=lambda r: (len(r), r))
        out = np.zeros(len(self.kins), dtype=np.int64)
        for step, sense in self.by_cipher.items():
            out += sense * readback.word_move(step, written, 0, self.table)
        return out


@dataclass
class Tally:
    q_lines: int = 0
    dead: np.ndarray | None = None
    bits: np.ndarray | None = None
    share: np.ndarray | None = None

    def add(self, ok: np.ndarray) -> None:
        size = ok.sum(1)
        if self.dead is None:
            self.dead = np.zeros(len(ok))
            self.bits = np.zeros(len(ok))
            self.share = np.zeros(len(ok))
        self.q_lines += 1
        self.dead += size == 0
        self.bits += np.where(size > 0, np.log2(NPOS / np.maximum(size, 1)), 0.0)
        self.share += size / NPOS


def sieve_lines(sieve: Sieve, lines: list[list[tuple]], level: int, progress: report.Progress | None = None, what: str = "") -> Tally:
    tally = Tally()
    for words in lines:
        if any("q" in r for w in words for r in w):
            tally.add(sieve.line(words, level))
        if progress is not None:
            progress.advance(1, what)
    if tally.dead is None:
        tally.dead = tally.bits = tally.share = np.zeros(len(sieve.kins))
    return tally


def manuscript_lines(setting: sources.Sources) -> tuple[dict[str, list[list[tuple]]], str]:
    text = setting.pages()
    by: dict[str, list[list[tuple]]] = defaultdict(list)
    for page in text:
        for line in page.lines():
            words = [tuple(w.readings()) for w in line]
            by[f"hand {page.hand}"].append(words)
            if page.name in PAGES:
                by[page.name].append(words)
    return dict(by), sources.banner(text)


def shuffled(lines: list[list[tuple]], rng: random.Random) -> list[list[tuple]]:
    out = []
    for words in lines:
        words = list(words)
        rng.shuffle(words)
        out.append(words)
    return out


def human_plant(world: readback.World, shape: list[list[tuple]], axes: dict, rng: random.Random, foreign: float) -> tuple[list[list[tuple]], list[int]]:
    """A plant written by wheel_vm's forward with a human program, B per line drawn, then box.control's scribe."""
    lines = [[frozenset({w[0]}) for w in line] for line in shape]
    page = readback.Page(lines, list(range(len(lines))), ["o"] * len(lines), [[k] for k in range(len(lines))])
    machine = vm.Machine(world, page, world.real, axes["unit"], vm.human_views(axes["piece"], axes["shape"]))
    program = machine.assemble(vm.human_program(axes))
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    beaks = [rng.randrange(NPOS) for _ in lines]
    setting = np.array([[b, 0, 0, 0] for b in beaks], dtype=np.int32)
    plain = latin_letters(4 * sum(lengths), rng)
    words, _ = machine.forward(program, machine.keys(page_in=[rng.randrange(NPLACE), 0, 0, 0]), plain, lengths=lengths, setting=setting, per_line=True, marks=[1] * len(lengths))
    spec = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=foreign)
    written = [control.plant.scribe((), w, world.book, spec, rng) if w else w for w in words]
    out, at, made = [], 0, set()
    for n, line in enumerate(lines):
        out.append([(tuple(w),) for w in written[at : at + len(line)]])
        if any(w.count("q") > c.count("q") for c, w in zip(words[at : at + len(line)], written[at : at + len(line)])):
            made.add(n)
        at += len(line)
    return out, beaks, made


def wave2_plant(world: readback.World, wheel: machine_spaces.Wheel, shape: list[list[tuple]], batch: machine_spaces.Batch, rng: random.Random, foreign: float) -> tuple[list[list[tuple]], list[int]]:
    """
    A plant written by geo_readback2.write (the scribe inside, so the cipher-driven step sees the word as written):
    every line's sign drawn from the row's first quarter, rule place, line setting, so the pointer at a line's start
    is the sign's place (start_of is 0 for the pointer of rings 3-4).
    """
    lines = [[frozenset({w[0]}) for w in line] for line in shape]
    signs = [rng.choice([k for k in wheel.table.rowkey[:NPLACE] if k and wheel.table.place_of(k) is not None]) for _ in lines]
    page = readback.Page(lines, list(range(len(lines))), signs, [[k] for k in range(len(lines))])
    member = machine_spaces.Member("line", "place", "next", 1, rng.randrange(NPLACE))
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    spec = control.PlantSpec(phi=0.0, errors=readback.ERR, foreign=foreign)
    plain = [(x,) for x in latin_letters(4 * sum(lengths), rng)]
    clean: list[tuple[str, ...]] = []

    def scribe(word: tuple[str, ...]) -> tuple[str, ...]:
        clean.append(word)
        return control.plant.scribe((), word, world.book, spec, rng) if word else word

    written = machine_spaces.write(page, wheel, machine_spaces.Machine(batch, member), plain, scribe=scribe, lengths=lengths)
    reset, _, _ = machine_spaces.events(page, wheel.table, batch, member)
    out, at, starts, made = [], 0, [], set()
    for n, line in enumerate(lines):
        starts.append(int(reset[at]))
        out.append([(tuple(w),) for w in written[at : at + len(line)]])
        if any(w.count("q") > c.count("q") for c, w in zip(clean[at : at + len(line)], written[at : at + len(line)])):
            made.add(n)
        at += len(line)
    return out, starts, made


PLANT_W2 = machine_spaces.Batch("letter", "thread", "before", "cipherlast", "T34", "r1")
PLANT_AXES = {"discs": "12|34", "input": "row", "quarters": "none", "direction": 1, "counter": "same", "output": "ring1", "piece": "before", "shape": "thread", "step": "+1 word", "place16": "copy", "count": "none", "unit": "letter"}
PLANTS = (("plant1", "+1 word", 0.0), ("plant17", "+17 word", 0.0), ("plant17F", "+17 word", readback.FOREIGN))


def kin_of_axes(kins: list[Kin], axes: dict) -> int:
    label = f"{axes['unit']} {axes['shape']} {axes['piece']} step {axes['step']} {axes['discs']} counter {axes['counter']} p16 {axes['place16']}"
    return next(a for a, k in enumerate(kins) if k.family == "human" and k.label.split(" (+")[0] == label)


def true_setting_kept(sieve: Sieve, kin: int, lines: list[list[tuple]], beaks: list[int], made: set[int], level: int) -> tuple[int, int, int, int]:
    """(kept, q lines) on the lines whose every q the machine wrote, and on the lines with a q a slip made."""
    out = [0, 0, 0, 0]
    for n, (words, b) in enumerate(zip(lines, beaks)):
        if any("q" in r for w in words for r in w):
            k = 2 if n in made else 0
            out[k + 1] += 1
            out[k] += bool(sieve.line(words, level)[kin, b])
    return tuple(out)


def kinematic(args: argparse.Namespace) -> None:
    passed, _, _, _, _ = measure_kinematic(sources.using(), args.probe)
    if not passed:
        sys.exit(1)


def run(setting: sources.Sources) -> result.Result:
    """The battery: step 2; per text at L1 the classes that keep a line start on every q line, the largest z."""
    passed, rows, classes, banner, bounds = measure_kinematic(setting, False)
    passed = bool(passed)
    numbers = []
    if passed:
        for (name, level), (real, null_dead, z, strict, tolerant) in rows.items():
            if level != 1:
                continue
            numbers += [
                result.Number(f"strict {name}", strict, "", f"tříd, které přežijí každý q-řádek, {name}"),
                result.Number(f"tolerant {name}", tolerant, "", f"tříd do 5 % mrtvých q-řádků, {name}"),
                result.Number(f"z max {name}", float(z.max()), "", f"největší z proti zamíchaným slovům, {name}"),
            ]
    hands = " / ".join(str(int(n.value)) for n in numbers if n.name in ("strict hand 1", "strict hand 2", "strict hand 3"))
    return result.Result(
        name="q_anchor_sieve",
        title="Slova s `q` jako kotvy stavu stroje",
        question="Kterým třídám strojů, jejichž ukazatel na slovo nezávisí na otevřeném textu, zůstane na každém q-řádku nějaký začátek řádku, když každé `q` musí být opsané z `qokar`?",
        sentence=(f"Z {classes} tříd přežije každý q-řádek ruky 1 / 2 / 3 (úroveň L1: kus s `q` leží ve slově na jeho `q`) {hands}; ostatní texty v číslech." if passed else "Kontrola neprošla, rukopis se neměřil."),
        numbers=tuple(numbers),
        null=f"slova každého řádku zamíchaná ({NULL_DRAWS} losů)",
        check=result.Check(passed, "zasazené texty (lidský program s krokem +1 a +17 na slovo, stroj vlny 2) musí na L1 udržet pravé B na ≥ 95 % q-řádků a pravá třída umřít nejvýš na 5 %; +17 navíc z ≥ 3 proti nule" + (", prošla." if passed else ", neprošla."), bounds=bounds),
        verdict=result.DESCRIPTION if passed else result.CHECK_FAILED,
        reads="všechna čtení slov v abecedě běhu, řádky textu po rukou a pět dlouhých stránek; kolo přes geo_readback a wheel_vm",
        banner=banner,
    )


def measure_kinematic(setting: sources.Sources, probe: bool) -> tuple[bool, dict, int, str, tuple[result.Bound, ...]]:
    """Step 2: the plants (the control), then the manuscript; whether the control passed, the rows per (text, level), the classes, the banner."""
    table = readback.WheelTable.real()
    wheel = machine_spaces.Wheel(table)
    texts, banner = manuscript_lines(setting)
    print(banner)
    print("q_anchor_sieve kinematic: q words as anchors of the pointer, machines whose pointer per word is free of the plain text (step 2)")
    w2, cov2 = wave2_kins(wheel)
    hu, covh = human_kins(table)
    kins = merged(w2) + merged(hu)
    print(f"kinematic classes: wave 2 {len(w2)} batches -> {len(merged(w2))} distinct, human {len(hu)} programs -> {len(merged(hu))} distinct")
    print("coverage of the q writers (machines / programs): " + ", ".join(f"{k} {v}" for k, v in sorted({**cov2, **covh}.items())))
    sieve = Sieve(kins)
    shape = texts["hand 2"][:PLANT_LINES]
    world = readback.World.build()
    plants = {}
    for k, (name, step, foreign) in enumerate(PLANTS):
        axes = {**PLANT_AXES, "step": step}
        plants[name] = (*human_plant(world, shape, axes, random.Random(streams.salted_seed(SEED + k)), foreign), kin_of_axes(kins, axes))
    w2_kin = next(a for a, k in enumerate(kins) if k.family == "wave 2" and k.signature == wave2_kin(wheel, PLANT_W2, 0).signature)
    plants["plantW2"] = (*wave2_plant(world, wheel, shape, PLANT_W2, random.Random(streams.salted_seed(SEED + 7)), 0.0), w2_kin)
    draws = 5 if probe else NULL_DRAWS
    units = (0 if probe else sum(len(v) for v in texts.values()) * 2 * (1 + draws)) + len(plants) * 2 * PLANT_LINES * (1 + draws)
    progress = report.Progress(report.job_name(), total=units, part="sieve", unit="line")
    print()
    print(f"Prediction (before the manuscript): plants written by wheel_vm's forward with the human program 'letter thread before")
    print(f"  12|34 counter same', step +1 word (plant1) or +17 word (plant17), on hand 2's first {PLANT_LINES} lines, B drawn per line, 4 %")
    print("  local slips, no foreign units. Each true class keeps its B on >= 95 % of the q lines whose q it wrote at L1 and dies on")
    print("  <= 5 % of all q lines (box.control's slips add a seam start or a book unit, q among them: those lines apart).")
    print("  plant17: the null (words shuffled inside the line) kills the true class on more lines, z >= 3 (the quarter per word")
    print("  lets q words stand only every fourth word). plant1: no such power expected (the 17-place window is wider than a line):")
    print("  printed, not a check. Classes with step none: null = real by construction. plant17F (F 0.1 foreign book units, q among")
    print("  them, which P-C forbids): a stress line, not a check. plantW2: geo_readback2.write, '" + PLANT_W2.describe() + "', the")
    print("  pointer driven by the cipher word's last unit; its true class keeps its line start on >= 95 % of q lines at L1.")
    print()
    passed = True
    bounds: list[result.Bound] = []
    for name, (lines, beaks, made, kin) in plants.items():
        for level in (0, 1):
            real = sieve_lines(sieve, lines, level, progress, name)
            rng = streams.rng(SEED, "null", name, level)
            nulls = [sieve_lines(sieve, shuffled(lines, rng), level, progress, name + " null") for _ in range(draws)]
            kept, total, kept_made, total_made = true_setting_kept(sieve, kin, lines, beaks, made, level)
            null_dead = np.array([n.dead for n in nulls])[:, kin]
            z = (null_dead.mean() - real.dead[kin]) / max(null_dead.std(), 0.5)
            survive = real.dead == 0
            tolerant = real.dead <= TOLERANCE * max(real.q_lines, 1)
            print(f"{name} L{level}: q lines {real.q_lines}; true class dead {int(real.dead[kin])} (null {null_dead.mean():.1f} [{null_dead.min():.0f} {null_dead.max():.0f}], z {z:.1f}); "
                  f"true B kept {kept}/{total} (+ {kept_made}/{total_made} on lines with a q a slip made); classes surviving strictly {int(survive.sum())} / within {TOLERANCE:.0%} {int(tolerant.sum())} of {len(kins)}; "
                  f"true class rank by dead lines {int((real.dead < real.dead[kin]).sum()) + 1}")
            if level == 1 and not name.endswith("F"):
                ok = kept >= 0.95 * total and real.dead[kin] <= TOLERANCE * real.q_lines and (name != "plant17" or z >= 3)
                passed &= ok
                bounds += control_bounds(name, kept, total, int(real.dead[kin]), real.q_lines, z)
    print(f"check (plant1, plant17, plantW2 at L1): {'pass' if passed else 'FAIL'}")
    if probe or not passed:
        progress.finish()
        return passed, {}, len(kins), banner, tuple(bounds)
    print()
    print("Manuscript (box.sources; his readings where he read the page, ZL elsewhere; every reading of a word):")
    print("  per text and level: q lines; classes surviving every q line strictly / within 5 %; machines (programs) so; among the")
    print("  strict survivors the line starts kept per q line (of 68) and the bits per q line (log2 68 / kept); the largest z")
    print("  over classes, z = (null dead - real dead) / null sd, null = the words of every line shuffled, NULL_DRAWS draws")
    weights = np.array([k.machines for k in kins], dtype=float)
    rows = {}
    for name in sorted(texts):
        lines = texts[name]
        for level in (0, 1):
            real = sieve_lines(sieve, lines, level, progress, name)
            rng = streams.rng(SEED, "null", name, level)
            nulls = [sieve_lines(sieve, shuffled(lines, rng), level, progress, name + " null") for _ in range(NULL_DRAWS)]
            q = max(real.q_lines, 1)
            strict = real.dead == 0
            tolerant = real.dead <= TOLERANCE * q
            null_dead = np.array([n.dead for n in nulls])
            z = (null_dead.mean(0) - real.dead) / np.maximum(null_dead.std(0), 0.5)
            rows[(name, level)] = (real, null_dead, z, int(strict.sum()), int(tolerant.sum()))
            kept = f"{NPOS * (real.share[strict] / q).mean():.1f}" if strict.any() else "-"
            bits = f"{(real.bits[strict] / q).mean():.2f}" if strict.any() else "-"
            print(f"  {name} L{level}: q lines {real.q_lines}; classes {int(strict.sum())} / {int(tolerant.sum())} of {len(kins)}; machines {int(weights[strict].sum())} / {int(weights[tolerant].sum())} of {int(weights.sum())}; "
                  f"survivors keep {kept} of 68, {bits} bits per q line; largest z {z.max():.1f}")
    print()
    print("Where the q words stand in their line (data for the z column: a null that shuffles words also moves q words off")
    print("the positions the manuscript prefers, so z > 0 for a step that sees order does not by itself say the step is right):")
    for name in ("hand 1", "hand 2", "hand 3"):
        at = Counter()
        for words in texts[name]:
            n = len(words)
            for t, w in enumerate(words):
                where = "first" if t == 0 else "last" if t == n - 1 else "inside"
                at[(where, "all")] += 1
                if any("q" in r for r in w):
                    at[(where, "q")] += 1
        q_all = sum(v for (w, k), v in at.items() if k == "q")
        n_all = sum(v for (w, k), v in at.items() if k == "all")
        print("  " + name + ": " + ", ".join(f"{w} {at[(w, 'q')] / max(at[(w, 'all')], 1):.1%} of words have q" for w in ("first", "inside", "last")) + f" (all {q_all / n_all:.1%})")
    print()
    for hand in ("hand 2", "hand 3"):
        real, null_dead, z, _, _ = rows[(hand, 1)]
        print(f"{hand} at L1, the strict survivors (dead q lines real | null mean | z), then the 10 largest z:")
        strict = np.flatnonzero(real.dead == 0)
        top = [a for a in np.argsort(-z, kind="stable")[:10]]
        for a in [*strict, *top]:
            print(f"  {'survives' if real.dead[a] == 0 else 'top z  '} | {kins[a].family} | {kins[a].label} | machines {kins[a].machines} | dead {int(real.dead[a])}/{real.q_lines} | null {null_dead[:, a].mean():.1f} | z {z[a]:.1f}")
        pieces = Counter()
        for a in strict:
            for ps in kins[a].pieces:
                for piece in ps:
                    pieces[" ".join(piece)] += 1
        print("  q pieces the strict survivors can write (class x pointer settings): " + ", ".join(f"{k} {v}" for k, v in pieces.most_common()))
    progress.finish()
    return passed, rows, len(kins), banner, tuple(bounds)


def control_bounds(name: str, kept: int, total: int, dead: int, q_lines: int, z: float) -> list[result.Bound]:
    """The deciding numbers of one plant at L1: true B kept on >= 95 % of q lines, the true class dead on <= 5 %, plant17 z >= 3."""
    out = [
        result.bound(f"{name} kept", kept / max(total, 1), ">= 0.95", label=f"{name}: podíl q-řádků s pravým B", sigma=result.share_sigma(kept / max(total, 1), max(total, 1))),
        result.bound(f"{name} dead", dead / max(q_lines, 1), f"<= {TOLERANCE}", label=f"{name}: podíl q-řádků, kde pravá třída umřela", sigma=result.share_sigma(dead / max(q_lines, 1), max(q_lines, 1))),
    ]
    if name == "plant17":
        out.append(result.bound(f"{name} z", z, ">= 3", label=f"{name}: z proti nule", z=True))
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("writers")
    kin = sub.add_parser("kinematic")
    kin.add_argument("--probe", action="store_true", help="the plants only, 5 null draws (the power probe before the manuscript)")
    args = parser.parse_args()
    {"writers": writers, "kinematic": kinematic}[args.command](args)


if __name__ == "__main__":
    main()
