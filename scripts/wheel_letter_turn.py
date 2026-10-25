"""
The wheel of f57v turned after every letter (RemoteFox's theory otoceni_po_pismenu; I188: the wheel's unit inventory
covers 98 to 99 % of the manuscript's units while the programs of I140 that turn once a page or word write only 0.11
to 0.18, so if the wheel writes the text it writes it by units, one unit a letter, the wheel turned between letters).

Machine   (a scribe with the wheel, three operations a letter) the letter's cell is a SIGN (canon rule 5): a unit
          that stands on the input ring(s), every occurrence of it a position carrying the same letter (homophones
          built into the wheel and tied); the scribe finds one occurrence (choice: random, or always the first), reads
          across the cut 2/3 the unit of the output ring nearest that angle with the inner rings (3, 4) turned by t
          clicks of 360/68 degrees (one place of the row), writes that unit, then turns:
            step   t <- t + k                  ("o k": k clicks after every letter, k = 0 a fixed alphabet)
            beak+  t <- clicks(position) + k   (the beak aligned with the letter just entered, then k on)
            beak-  t <- k - clicks(position)   (the same, the inner disc read the other way round)
          The setting is reset to s at every page, line or word (scope). Devices (input set -> output ring): r1, r2,
          r12 (rings 1 and 2, any occurrence on the fixed part) -> 3 or 4; r3, r4, r34 -> 1 or 2; 12 devices. The
          units of an item share its arc evenly (sieve_grammar.unit_stream), so a letter -> one unit. On ring 2 f and
          p are one cell (place 9); written f and p stay apart, k and t apart; the a family one unit, its variants the
          wheel lacks written as the wheel's variant with the same ending (ai+n -> aiin, ai+r -> aiir; I188: 52 of the
          65 units the wheel cannot write are such variants); benches read with all their readings at every
          occurrence.
Frame     (axis, controller 25 Oct 2026 from RemoteFox's blocks: qok first in 96 to 99 %, ody last in 91 %, daiin a
          whole word in 81 %, a word one or two pieces in 91 %; turning over the whole word would wipe them as
          Vigenere does) none: every unit of a word is a letter; core: only the core of the word (lamac_ramstav's
          cut: first to last gallows or lettered bench with the runs of e beside them, a word without either its
          first run of e) is letters, the front and back frames are not letters and do not move the wheel. Who
          chooses the frame (chooser): copy (the frame of the manuscript word in that slot, the ceiling), seam (the
          frame of a manuscript word that followed a word with the same last unit), place (a manuscript word at the
          same place in its line), ring3 (the frame of the ring-3 item under the beak at the current turn).
Words     (axis of frame none) stream: the plain text runs on, the words cut to the manuscript's lengths in units;
          plain: the plain text's own words are the cipher's words.
Scribe    4 % of the letters a LOCAL error, half a copy error (the unit written replaced by a unit drawn from the
          manuscript's units, the wheel goes on from the right position) and half a wrong piece (the unit of another
          cell's occurrence at the same turn; under beak the next turn follows that position, so it heals after one
          letter). Never a slipped turn or a lost step (skill voynich, the scribe).
Writer    a machine's units go back through the same reader as the manuscript: e X e with X a gallows -> cXh, with X
          one of s r d -> sh, everything else as the unit; then canon_alphabet.unit_readings (every reading of a bench
          at the occurrence).

What RemoteFox said vs what the agent added: RemoteFox said (theory otoceni_po_pismenu) the wheel turns after every
letter written, not after a word; the key cell is a sign with its occurrences tied (20 Oct); the scribe is a human
with few operations a letter and only local errors (20 and 22 Oct). The agent added, as axes: the input sets and
output rings, the click of 360/68, reading the unit nearest the angle with an item's arc split evenly, the rules
step / beak+ / beak- and their k, the scope of the reset, the choice of occurrence, the a-family endings rule; the
frame axis and its choosers are the controller's (25 Oct).

Blocks    (this subcommand: does a text written by such a machine hold the manuscript's blocks at all?) every device
          x rule x k x scope x choice x frame (none: stream, plain; core: copy, seam, place, ring3), Latin through it
          in the shape of hand 2 (first BLOCK_WORDS = 2000 words), the same statistics for the generated text and for hands
          1, 2, 3 and the five pages: per 1000 words and the share at the place of qok (first), dy and ody (last),
          daiin (whole word); the share of tokens among the manuscript's 50 commonest word types; I(unit; place in
          the word); H(unit | unit before) inside the word. A block is held when its rate is at least half the
          lowest hand's and its share at most 0.1 under the lowest hand's.
Run from data/ (two parts, then the report):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_letter_turn.py blocks --part 1/2 --out wheel_letter_turn_blocks_1of2.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_letter_turn.py blocks --part 2/2 --out wheel_letter_turn_blocks_2of2.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_letter_turn.py blocks-report wheel_letter_turn_blocks_*of2.jsonl > wheel_letter_turn_blocks_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import itertools
import dataclasses
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import lamac_ramstav as ramstav  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import canon_alphabet as canon  # noqa: E402

CLICKS = 68
CLICK = 360 / CLICKS
INPUTS = {"r1": (1,), "r2": (2,), "r12": (1, 2), "r3": (3,), "r4": (4,), "r34": (3, 4)}
OUTPUT_RINGS = {"r1": (3, 4), "r2": (3, 4), "r12": (3, 4), "r3": (1, 2), "r4": (1, 2), "r34": (1, 2)}
DEVICES = tuple(f"{i}o{o}" for i in INPUTS for o in OUTPUT_RINGS[i])
RULES = ("step", "beak+", "beak-")
SCOPES = ("page", "line", "word")
CHOICES = ("random", "first")
FRAMES = ("none", "core")
CHOOSERS = ("copy", "seam", "place", "ring3")
WORD_MODES = ("stream", "plain")
GALLOWS = frozenset("ktpf")
BENCH_SIGNS = frozenset("srd")
ROW_SAME_CELL = {"p": "f"}
ERRORS = 0.04
STACK = ("noise",)
HANDS = ("1", "2", "3")
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
LINE = "<line>"
PLACE_CAP = 8
SEED = 25

BLOCKS = {"qok": ("q", "o", "k"), "dy": ("d", "y"), "ody": ("o", "d", "y"), "daiin": ("d", "aiin")}
BLOCK_PLACE = {"qok": "first", "dy": "last", "ody": "last", "daiin": "whole"}
TOP_TYPES = 50
BLOCK_WORDS = 2000
BLOCK_LANGUAGE = "latin"
BLOCK_STEPS = (0, 1, 3, 5, 11, 17, 23, 34)
BLOCK_BEAKS = (0, 7, 17, 34)
RATE_SHARE = 0.5
PLACE_SLACK = 0.1
H_SLACK = 0.15
I_SLACK = 0.1
SHAPE_KEYS = ("H", "I", "cores")

Units = tuple[str, ...]


def main() -> None:
    args = parse_args()
    corpus.reading_from_argv(["--reading", "remotefox"])
    if args.command == "blocks":
        blocks(args)
    elif args.command == "blocks-report":
        blocks_report(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("blocks", help="write the block numbers of the machines' texts, one JSON line a text")
    b.add_argument("--words", type=int, default=BLOCK_WORDS)
    b.add_argument("--language", default=BLOCK_LANGUAGE)
    b.add_argument("--part", default="1/1", help="i/n: every n-th device from the i-th")
    b.add_argument("--out", required=True)
    r = sub.add_parser("blocks-report", help="the report over the parts")
    r.add_argument("parts", nargs="+")
    r.add_argument("--words", type=int, default=BLOCK_WORDS)
    r.add_argument("--language", default=BLOCK_LANGUAGE)
    return parser.parse_args()


def blocks(args: argparse.Namespace) -> None:
    i, n = (int(x) for x in args.part.split("/"))
    hands, _, top = references_and_top()
    shape = first_words(hands["2"], args.words)
    sources = FrameSources.of([w for h in HANDS for w in words_of_lines(hands[h])])
    plain = sg.alphabet_words(args.language, "fold")
    with open(args.out, "w") as out:
        for device_name in DEVICES[i - 1::n]:
            device = build_device(device_name)
            for rule, k in rules_for_blocks():
                for scope, choice in itertools.product(SCOPES, CHOICES):
                    for frame, mode in frame_modes():
                        machine = Machine(device_name, rule, k, scope, choice, frame, mode)
                        text = encipher(device, machine, shape, plain, sources, random.Random(f"{SEED}:{machine}"))
                        out.write(json.dumps({"machine": dataclasses.asdict(machine), "stats": block_stats(words_of(text), top)}) + "\n")
            print(f"   {device_name} done", file=sys.stderr, flush=True)


def references_and_top() -> tuple[dict[str, list[Page]], dict[str, list[Page]], frozenset[Units]]:
    hands = {h: manuscript(hands=h) for h in HANDS}
    references = {f"hand {h}": hands[h] for h in HANDS}
    references["five pages"] = manuscript(pages=frozenset(PAGES))
    top = top_types([w.units for h in HANDS for w in words_of(hands[h])])
    return hands, references, top


def blocks_report(args: argparse.Namespace) -> None:
    print(__doc__.strip())
    print()
    hands, references, top = references_and_top()
    print("=" * 110)
    print("A  the manuscript (the same statistics for every text)")
    ref_stats = {}
    for name, text in references.items():
        ref_stats[name] = block_stats(words_of(text), top)
        print(f"   {name:<12} {format_stats(ref_stats[name])}")
    floor = {key: min(ref_stats[f"hand {h}"][key] for h in HANDS) for key in ref_stats["hand 1"]}
    ceiling = {key: max(ref_stats[f"hand {h}"][key] for h in HANDS) for key in ref_stats["hand 1"]}

    print()
    print("Prediction (written before the machines' numbers): frame none wipes the blocks under every rule that turns")
    print("(k > 0, beak): a unit a letter at a turning setting is Vigenere, the place of a unit in the word is lost,")
    print("qok and daiin fall below half the manuscript's rate; only k = 0 (a fixed alphabet, not a turning machine) can")
    print("keep repeated blocks. Frame core keeps what sits in the frame (daiin, dy, ody, the qo of qok) by construction")
    print("under copy and less under the other choosers, and loses qok's k and the cores' own shape (gallows and runs")
    print("of e), so the commonest word types fall far under the manuscript's share.")
    print()

    rows = []
    for path in args.parts:
        with open(path) as f:
            for line in f:
                record = json.loads(line)
                machine = Machine(**record["machine"])
                rows.append((machine, record["stats"], held(record["stats"], floor, ceiling)))

    print("=" * 110)
    print(f"B  texts of the machines ({len(rows)}: devices x rules x k x scope x choice x frame), {args.language} in the shape of hand 2, first {args.words} words")
    print("   held = the block's rate >= half the lowest hand's and its share at its place >= the lowest hand's - 0.1;")
    print(f"   H = H(unit|before) <= the highest hand's + {H_SLACK}; I = I(unit;place) >= the lowest hand's - {I_SLACK}; cores = core types per 1000 cores <= twice the highest hand's")
    keys = tuple(BLOCKS) + SHAPE_KEYS
    print(f"   {'frame':<14} {'rule':<10} {'texts':>6}  " + "  ".join(f"{b:>6}" for b in keys) + f"  {'blocks':>6}  {'all':>6}  {'top50':>6}")
    for group, members in grouped(rows):
        line = [sum(1 for _, _, h in members if h[b]) / len(members) for b in keys]
        blocks_ok = sum(1 for _, _, h in members if all(h[b] for b in BLOCKS)) / len(members)
        every = sum(1 for _, _, h in members if all(h[b] for b in keys)) / len(members)
        top_ok = sum(1 for _, s, _ in members if s["top"] >= RATE_SHARE * floor["top"]) / len(members)
        print(f"   {group[0]:<14} {group[1]:<10} {len(members):>6}  " + "  ".join(f"{v:6.1%}" for v in line) + f"  {blocks_ok:6.1%}  {every:6.1%}  {top_ok:6.1%}")
    print("   cell: share of the group's texts that hold it; blocks: all four blocks; all: blocks and H, I, cores; top50: the commonest types' share >= half the lowest hand's")
    print()
    print("   the best value any text of the group reaches (H lowest, I highest, core types lowest; qok rate highest):")
    for group, members in grouped(rows):
        print(f"   {group[0]:<14} {group[1]:<10} H {min(s['H(unit|before)'] for _, s, _ in members):.3f}  I {max(s['I(unit;place)'] for _, s, _ in members):.3f}"
              f"  core types/k {min(s['core types/k'] for _, s, _ in members):6.1f}  qok {max(s['qok rate'] for _, s, _ in members):5.1f}/k")

    print()
    print("=" * 110)
    print("C  the closest texts of every frame (distance = sum over the eight block numbers of |text - hand 2| / hand 2)")
    target = ref_stats["hand 2"]
    for frame_mode in sorted({(m.frame, m.mode) for m, _, _ in rows}):
        members = [(m, s) for m, s, _ in rows if (m.frame, m.mode) == frame_mode]
        members.sort(key=lambda ms: distance(ms[1], target))
        print(f"   frame {frame_mode[0]} / {frame_mode[1]}:")
        for machine, stats in members[:3]:
            print(f"      {machine}  d {distance(stats, target):5.2f}  {format_stats(stats)}")

    print()
    print("=" * 110)
    print("D  a sample of a text of the closest machine of every frame (first 3 lines)")
    shape = first_words(hands["2"], args.words)
    sources = FrameSources.of([w for h in HANDS for w in words_of_lines(hands[h])])
    plain = sg.alphabet_words(args.language, "fold")
    for frame_mode in sorted({(m.frame, m.mode) for m, _, _ in rows}):
        members = [(m, s) for m, s, _ in rows if (m.frame, m.mode) == frame_mode]
        best = min(members, key=lambda ms: distance(ms[1], target))[0]
        text = encipher(build_device(best.device), best, shape, plain, sources, random.Random(f"{SEED}:{best}"))
        print(f"   {best}")
        for line in text[0].lines[:3]:
            print("      " + " ".join(w.spelled for w in line))


def rules_for_blocks() -> list[tuple[str, int]]:
    return [("step", k) for k in BLOCK_STEPS] + [(rule, k) for rule in ("beak+", "beak-") for k in BLOCK_BEAKS]


def frame_modes() -> list[tuple[str, str]]:
    return [("none", mode) for mode in WORD_MODES] + [("core", chooser) for chooser in CHOOSERS]


def grouped(rows: list) -> list[tuple[tuple[str, str], list]]:
    groups: dict[tuple[str, str], list] = {}
    for row in rows:
        machine = row[0]
        kind = "static k=0" if machine.rule == "step" and machine.k == 0 else machine.rule
        groups.setdefault((f"{machine.frame}/{machine.mode}", kind), []).append(row)
    return sorted(groups.items())


def held(stats: dict[str, float], floor: dict[str, float], ceiling: dict[str, float]) -> dict[str, bool]:
    """Which blocks the text holds, and its shape inside the word: H at most the highest hand's + H_SLACK, I at least the lowest hand's - I_SLACK, core types per 1000 cores at most twice the highest hand's."""
    out = {b: stats[f"{b} rate"] >= RATE_SHARE * floor[f"{b} rate"] and stats[f"{b} at place"] >= floor[f"{b} at place"] - PLACE_SLACK for b in BLOCKS}
    out["H"] = stats["H(unit|before)"] <= ceiling["H(unit|before)"] + H_SLACK
    out["I"] = stats["I(unit;place)"] >= floor["I(unit;place)"] - I_SLACK
    out["cores"] = stats["core types/k"] <= 2 * ceiling["core types/k"]
    return out


DISTANCE_KEYS = tuple(f"{b} {what}" for b in BLOCKS for what in ("rate", "at place"))


def distance(stats: dict[str, float], target: dict[str, float]) -> float:
    return sum(abs(stats[key] - target[key]) / target[key] for key in DISTANCE_KEYS)


def build_device(name: str) -> Device:
    """The positions of the input set (every unit of its rings, at its angle) and the output unit of every position at every turn."""
    inputs, out_ring = name.split("o")
    wheel = sg.wheel()
    cells: list[str] = []
    cell_of: list[int] = []
    angle: list[float] = []
    for ring in INPUTS[inputs]:
        stream = sg.unit_stream(wheel, ring)
        for unit, a in zip(stream.units, stream.angle):
            label = a_merged(ROW_SAME_CELL.get(unit, unit) if ring == 2 else unit)
            if label not in cells:
                cells.append(label)
            cell_of.append(cells.index(label))
            angle.append(a)
    out_stream = sg.unit_stream(wheel, int(out_ring))
    out_units = [a_merged(u) for u in out_stream.units]
    out = []
    for a in angle:
        row = []
        for t in range(CLICKS):
            row.append(out_units[out_stream.nearest((a + t * CLICK) % 360)])
        out.append(tuple(row))
    positions_of = [[p for p, c in enumerate(cell_of) if c == cell] for cell in range(len(cells))]
    clicks = [round(a / CLICK) % CLICKS for a in angle]
    return Device(name, cells, cell_of, angle, clicks, out, positions_of, sorted(set(out_units)))


def a_merged(unit: str) -> str:
    """A variant of the a family the wheel lacks, as the wheel's variant with the same ending (ai+n -> aiin, ai+r -> aiir)."""
    if canon.A_FAMILY.fullmatch(unit) and unit not in ("ar", "al", "am"):
        return "aiin" if unit.endswith("n") else "aiir"
    return unit


def encipher(device: Device, machine: Machine, shape: list[Page], plain: list[str], sources: FrameSources, rng: random.Random, errors: float = ERRORS) -> list[Page]:
    """
    A text written by the machine in the shape of `shape`: its pages, lines and words (frame none, stream: the
    manuscript word's length in units; plain: the language's words; core: the frame of the chooser, the core as
    long as the manuscript word's core).
    """
    key = random_key(device, plain, rng)
    letters = letter_stream(plain, rng)
    words = word_stream(plain, rng)
    start = rng.randrange(CLICKS)
    unit_pool = sources.units
    out_pages = []
    for page in shape:
        turn = start
        previous = LINE
        out_lines = []
        for line in page.lines:
            if machine.scope in ("line", "word"):
                turn = start
            previous = LINE
            written_line = []
            for place, word in enumerate(line):
                if machine.scope == "word":
                    turn = start
                if machine.frame == "none":
                    if machine.mode == "plain":
                        word_letters = next(words)
                    else:
                        word_letters = [next(letters) for _ in range(len(word.units))]
                    front, back = (), ()
                else:
                    front, back, core_length = sources.frame(machine.mode, word, previous, place, turn, rng)
                    word_letters = [next(letters) for _ in range(core_length)]
                core = []
                for letter in word_letters:
                    unit, turn = write_letter(device, machine, key[letter], turn, rng, errors, unit_pool)
                    core.append(unit)
                written = read_word(spell(front + tuple(core) + back))
                if not written.units:
                    continue

                written_line.append(written)
                previous = written.units[-1]
            if written_line:
                out_lines.append(written_line)
        out_pages.append(Page(page.name, out_lines))
    return out_pages


def write_letter(device: Device, machine: Machine, cell: int, turn: int, rng: random.Random, errors: float, unit_pool: list[str]) -> tuple[str, int]:
    """The unit the scribe writes for a letter on `cell` at `turn`, and the turn after it."""
    positions = device.positions_of[cell]
    position = positions[0] if machine.choice == "first" else rng.choice(positions)
    roll = rng.random()
    if roll < errors / 2:
        position = rng.randrange(len(device.cell_of))
    unit = device.out[position][turn]
    if errors / 2 <= roll < errors:
        unit = rng.choice(unit_pool)
    return unit, next_turn(device, machine, position, turn)


def next_turn(device: Device, machine: Machine, position: int, turn: int) -> int:
    if machine.rule == "step":
        return (turn + machine.k) % CLICKS
    if machine.rule == "beak+":
        return (device.clicks[position] + machine.k) % CLICKS
    if machine.rule == "beak-":
        return (machine.k - device.clicks[position]) % CLICKS
    raise ValueError(machine.rule)


def random_key(device: Device, plain: list[str], rng: random.Random) -> dict[str, int]:
    """Letters to cells at random, one letter a cell while there are cells, the rarest letters then share cells."""
    counts = Counter("".join(plain[:20000]))
    letters = [c for c, _ in counts.most_common()]
    cells = list(range(len(device.cells)))
    rng.shuffle(cells)
    return {letter: cells[i] if i < len(cells) else rng.choice(cells) for i, letter in enumerate(letters)}


def letter_stream(plain: list[str], rng: random.Random):
    """The letters of the language's second half from a random word on, run on without spaces (the first half trains the reader's model)."""
    half = len(plain) // 2
    i = half + rng.randrange(half)
    while True:
        yield from plain[i]
        i = half + (i + 1 - half) % (len(plain) - half)


def word_stream(plain: list[str], rng: random.Random):
    half = len(plain) // 2
    i = half + rng.randrange(half)
    while True:
        yield list(plain[i])
        i = half + (i + 1 - half) % (len(plain) - half)


def spell(units: Units) -> str:
    """The machine's units written as the manuscript writes them, so that the same reader reads both."""
    out = []
    i = 0
    while i < len(units):
        if i + 2 < len(units) and units[i] == "e" and units[i + 2] == "e" and units[i + 1] in GALLOWS:
            out.append(f"c{units[i + 1]}h")
            i += 3
            continue

        if i + 2 < len(units) and units[i] == "e" and units[i + 2] == "e" and units[i + 1] in BENCH_SIGNS:
            out.append("sh")
            i += 3
            continue

        unit = units[i]
        out.append(f"@{ord(unit) - canon.PRIVATE_USE};" if len(unit) == 1 and ord(unit) >= canon.PRIVATE_USE else unit)
        i += 1
    return "".join(out)


_WORDS: dict[str, Word] = {}
WORD_CACHE = 50_000


def read_word(written: str) -> Word:
    """
    A written word through the canon's reader: its first reading as units, every slot with the units its readings
    put there, and the cut front / core / back of lamac_ramstav (in slots).
    """
    if written not in _WORDS:
        if len(_WORDS) > WORD_CACHE:
            _WORDS.clear()
        blocks = canon.unit_readings(written)
        slots: list[frozenset[str]] = []
        units: list[str] = []
        block_start = []
        for readings in blocks:
            length = len(readings[0])
            if any(len(r) != length for r in readings):
                raise ValueError(f"readings of unequal length in {written!r}: {readings}")
            block_start.append(len(slots))
            for j in range(length):
                slots.append(frozenset(a_merged(r[j]) for r in readings))
            units.extend(a_merged(u) for u in readings[0])
        block_start.append(len(slots))
        span = ramstav.core_span([ramstav.unit_kind(r) for r in blocks], "he", True, "erun")
        lo, hi = (block_start[span[0]], block_start[span[1]]) if span else (len(slots), len(slots))
        _WORDS[written] = Word(written, tuple(units), tuple(slots), lo, hi)
    return _WORDS[written]


def manuscript(hands: str | None = None, pages: frozenset[str] | None = None) -> list[Page]:
    """The paragraph text of the hands or pages as pages of lines of read words, in the order of the book."""
    out: list[Page] = []
    for paragraph in corpus.paragraph_tokens(hands=hands, pages=pages):
        for line in paragraph:
            words = [read_word("".join(w)) for token in line for w in corpus.words_of(token, STACK)]
            words = [w for w in words if w.units]
            if not words:
                continue

            page = line[0].page
            if not out or out[-1].name != page:
                out.append(Page(page, []))
            out[-1].lines.append(words)
    return out


def first_words(text: list[Page], n: int) -> list[Page]:
    out = []
    taken = 0
    for page in text:
        lines = []
        for line in page.lines:
            if taken >= n:
                break

            lines.append(line)
            taken += len(line)
        if lines:
            out.append(Page(page.name, lines))
        if taken >= n:
            break
    return out


def words_of(text: list[Page]) -> list[Word]:
    return [w for page in text for line in page.lines for w in line]


def words_of_lines(text: list[Page]) -> list[list[Word]]:
    return [line for page in text for line in page.lines]


def top_types(words: list[Units]) -> frozenset[Units]:
    return frozenset(w for w, _ in Counter(words).most_common(TOP_TYPES))


def block_stats(read: list[Word], top: frozenset[Units]) -> dict[str, float]:
    """The block numbers of a text: rate per 1000 words and share at the block's place, top-type share, I(unit; place), H(unit | before), core types."""
    words = [w.units for w in read]
    n = len(words)
    out: dict[str, float] = {}
    for name, block in BLOCKS.items():
        found = 0
        at_place = 0
        for w in words:
            for i in range(len(w) - len(block) + 1):
                if w[i:i + len(block)] != block:
                    continue

                found += 1
                place = BLOCK_PLACE[name]
                if (place == "first" and i == 0) or (place == "last" and i + len(block) == len(w)) or (place == "whole" and len(w) == len(block)):
                    at_place += 1
        out[f"{name} rate"] = 1000 * found / n if n else 0.0
        out[f"{name} at place"] = at_place / found if found else 0.0
    out["top"] = sum(1 for w in words if w in top) / n if n else 0.0
    out["I(unit;place)"] = place_information(words)
    out["H(unit|before)"] = conditional_entropy(words)
    cores = [w.units[w.core_start:w.core_end] for w in read if w.core_end > w.core_start]
    out["core types/k"] = 1000 * len(set(cores)) / len(cores) if cores else 0.0
    return out


def place_information(words: list[Units]) -> float:
    joint: Counter = Counter()
    for w in words:
        for i, u in enumerate(w):
            place = "single" if len(w) == 1 else "first" if i == 0 else "last" if i == len(w) - 1 else "inner"
            joint[place, u] += 1
    return mutual_information(joint)


def conditional_entropy(words: list[Units]) -> float:
    joint: Counter = Counter()
    for w in words:
        before = "<w>"
        for u in w:
            joint[before, u] += 1
            before = u
    total = sum(joint.values())
    left: Counter = Counter()
    for (a, _), c in joint.items():
        left[a] += c
    return -sum(c / total * math.log2(c / left[a]) for (a, _), c in joint.items())


def mutual_information(joint: Counter) -> float:
    total = sum(joint.values())
    left: Counter = Counter()
    right: Counter = Counter()
    for (a, b), c in joint.items():
        left[a] += c
        right[b] += c
    return sum(c / total * math.log2(c * total / (left[a] * right[b])) for (a, b), c in joint.items())


def format_stats(stats: dict[str, float]) -> str:
    parts = [f"{b} {stats[f'{b} rate']:5.1f}/k {stats[f'{b} at place']:4.0%}" for b in BLOCKS]
    return "  ".join(parts) + f"  top50 {stats['top']:5.1%}  I {stats['I(unit;place)']:.3f}  H {stats['H(unit|before)']:.3f}  core types/k {stats['core types/k']:5.1f}"


@dataclass
class FrameSources:
    """Frames of the manuscript's words (front units, back units, core length in letters) by the chooser's key."""

    by_seam: dict[str, list[tuple[Units, Units, int]]]
    by_place: dict[int, list[tuple[Units, Units, int]]]
    ring3: list[tuple[Units, Units, float]]
    units: list[str]

    @classmethod
    def of(cls, lines: list[list[Word]]) -> FrameSources:
        by_seam: dict[str, list] = {}
        by_place: dict[int, list] = {}
        units = []
        for line in lines:
            previous = LINE
            for place, w in enumerate(line):
                frame = (w.units[:w.core_start], w.units[w.core_end:], w.core_end - w.core_start)
                by_seam.setdefault(previous, []).append(frame)
                by_place.setdefault(min(place, PLACE_CAP), []).append(frame)
                previous = w.units[-1]
                units.extend(w.units)
        wheel = sg.wheel()
        ring3 = []
        for text, s, e in wheel.rings[3]:
            w = read_word(text)
            ring3.append((w.units[:w.core_start], w.units[w.core_end:], (s + (e - s) % 360 / 2) % 360))
        return cls(by_seam, by_place, ring3, units)

    def frame(self, chooser: str, word: Word, previous: str, place: int, turn: int, rng: random.Random) -> tuple[Units, Units, int]:
        if chooser == "copy":
            return word.units[:word.core_start], word.units[word.core_end:], word.core_end - word.core_start
        if chooser == "seam":
            return rng.choice(self.by_seam.get(previous) or self.by_seam[LINE])
        if chooser == "place":
            return rng.choice(self.by_place[min(place, PLACE_CAP)])
        if chooser == "ring3":
            beak = (turn * CLICK) % 360
            front, back, _ = min(self.ring3, key=lambda item: min((beak - item[2]) % 360, (item[2] - beak) % 360))
            return front, back, word.core_end - word.core_start
        raise ValueError(chooser)


@dataclass(frozen=True)
class Machine:
    device: str
    rule: str
    k: int
    scope: str
    choice: str
    frame: str = "none"
    mode: str = "stream"

    def __str__(self) -> str:
        return f"{self.device} {self.rule} k{self.k} {self.scope} {self.choice} {self.frame}/{self.mode}"


@dataclass
class Device:
    name: str
    cells: list[str]
    cell_of: list[int]
    angle: list[float]
    clicks: list[int]
    out: list[tuple[str, ...]]
    positions_of: list[list[int]]
    out_units: list[str]


@dataclass(frozen=True)
class Word:
    written: str
    units: Units
    slots: tuple[frozenset[str], ...]
    core_start: int
    core_end: int

    @property
    def spelled(self) -> str:
        return "".join(u if len(u) > 1 or ord(u) < canon.PRIVATE_USE else f"({ord(u) - canon.PRIVATE_USE})" for u in self.units)


@dataclass
class Page:
    name: str
    lines: list[list[Word]] = field(default_factory=list)


if __name__ == "__main__":
    main()
