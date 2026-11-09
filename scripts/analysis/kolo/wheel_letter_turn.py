"""
The wheel of f57v turned after every letter (RemoteFox's theory otoceni_po_pismenu; I188: the wheel's unit inventory
covers 98 to 99 % of the manuscript's units while the programs of I140 that turn once a page or word write only 0.11
to 0.18, so if the wheel writes the text it writes it by units, one unit a letter, the wheel turned between letters).
Two machines, generators only (no breaking): does a text written by them hold the manuscript's blocks at all?

Letter    (a scribe with the wheel, three operations a letter) the letter's cell is a SIGN (canon rule 5): a unit
machine   that stands on the input ring(s), every occurrence of it a position carrying the same letter (homophones
          built into the wheel and tied); the scribe finds one occurrence (choice: random, or always the first), reads
          across the cut 2/3 the unit of the output ring nearest that angle with the inner rings (3, 4) turned by t
          clicks of 360/68 degrees (one place of the row), writes that unit, then turns:
            step   t <- t + k                  ("o k": k clicks after every letter, k = 0 a fixed alphabet)
            beak+  t <- clicks(position) + k   (the beak aligned with the letter just entered, then k on)
            beak-  t <- k - clicks(position)   (the same, the inner disc read the other way round)
          The setting is reset to s at every page, line or word (scope). Devices (input set -> output ring): r1, r2,
          r12 (rings 1 and 2, any occurrence on the fixed part) -> 3 or 4; r3, r4, r34 -> 1 or 2; 12 devices. The
          units of an item share its arc evenly (sieve_grammar.unit_stream), so a letter -> one unit. Output only
          into the book's inventory: an occurrence whose output at this turn is a unit the read text never has
          (v, x and the odd signs 169 to 172 of the row; INVENTORY) is not used, the scribe takes another occurrence
          of the cell (random, or the first usable); a cell with none usable at this turn writes the unit anyway and
          is counted (off-inventory units per 1000 letters, before and after the exclusion, are printed). On ring 2
          f and p are one cell (place 9); written f and p stay apart, k and t apart; the a family one unit, its
          variants the wheel lacks written as the wheel's variant with the same ending (ai+n -> aiin, ai+r -> aiir;
          I188: 52 of the 65 units the wheel cannot write are such variants); benches with all their readings.
Frame     (axis, controller 25 Oct 2026 from RemoteFox's blocks: qok first in 96 to 99 %, ody last in 91 %, daiin a
          whole word in 81 %, a word one or two pieces in 91 %; turning over the whole word would wipe them as
          Vigenere does) none: every unit of a word is a letter (words: stream = the plain text run on, cut to the
          manuscript's lengths in units; plain = the language's own words); core: only the core is letters, the
          front and back frames are not letters and do not move the wheel. The cut of the core (axis): span =
          lamac_ramstav's (first to last gallows or lettered bench with the runs of e beside them; a word without
          either its first run of e), as many letters as units; one = one letter in place of the first gallows or
          bench (the gallows is core); oneafter = one letter on the unit right after the first gallows or bench (the
          gallows is frame: the k of qok stays); a word without gallows or bench: one letter on its first e, none
          without e. Who chooses the frame (chooser): copy (the manuscript word in that slot, the ceiling), seam (a
          manuscript word that followed a word with the same last unit), place (a manuscript word at the same place
          in its line), ring3 (cut span only: the frame of the ring-3 item under the beak at the current turn).
Counter   (controller 25 Oct, axis G of the catalog: "the count of e as a counter", ring 3's six words count 3 3 2 2
machine   1 0 with a bench as two e) a word with a gallows in its core carries ONE letter: the letter's cell (as above)
          picks the gallows, the gallows of the output ring nearest the occurrence's angle at the turn; the turn or
          state gives the run of e (emode): quarter = 3 - the quarter of the turn, mod4 = t mod 4, cycle = 3 3 2 2 1
          0 along the letters since the reset, ring3e = the e of the ring-3 item under the beak (a bench two); the
          run after or before the gallows (eplace); then the turn as above. Frame none: every word is the core alone;
          copy / seam / place: the chooser's manuscript word, its core (span cut) replaced when it holds a gallows,
          else the word written as it is (no letter, the wheel stands). Capacity: four gallows, so at most 2 bits of
          the letter a word.
Scribe    4 % of the letters a LOCAL error: letter machine half a copy error (a unit of the manuscript instead,
          the wheel goes on from the right position), half a wrong piece (another occurrence's unit at the same
          turn; under beak the next turn follows it and heals after one letter); counter machine half a wrong
          gallows, half a run of e one too long or short. Never a slipped turn or a lost step.
Writer    a machine's units go back through the same reader as the manuscript: the inverse of the reader's first
          reading (X e e with X a gallows -> cXh, s e e -> sh, every other unit as it is), then
          canon_alphabet.unit_readings with all readings of a bench. The reader is the one of its runs, a bench
          gallows split into e X e (bench_split, the reading before 9 Nov 2026): the experiment stands on it.

What RemoteFox said vs what the agent added: RemoteFox said (theory otoceni_po_pismenu) the wheel turns after every
letter written, not after a word; the key cell is a sign with its occurrences tied (20 Oct); the scribe is a human
with few operations a letter and only local errors (20 and 22 Oct); qok is a block (25 Oct, through the controller).
The controller (25 Oct) set the frame axis, its choosers, the one-sign core with the gallows as frame or core, the
counter machine and the exclusion of units the book never writes. The agent added, as axes: the input sets and
output rings, the click of 360/68, the unit nearest the angle with an item's arc split evenly, the rules step /
beak+ / beak- and their k, the scope, the choice of occurrence, the a-family endings rule, the inventory as the units
of the read text, where the one letter of the cuts one / oneafter sits, the counter's gallows as the nearest gallows
of the output ring, its emodes quarter / mod4 / cycle / ring3e and eplace.

Test      every machine x axis of the grid writes Latin (data/period, folded; the plain text from the second half)
          in the shape of hand 2 (first BLOCK_WORDS words, its pages and lines); the same statistics for the machine's
          text and for hands 1, 2, 3 and the five pages: per 1000 words and the share at the place of qok (first),
          dy and ody (last), daiin (whole word); the share of tokens among the 50 commonest types of the book;
          I(unit; place in the word); H(unit | unit before) inside the word; core types per 1000 cores. Held, the
          hands taken as their first BLOCK_WORDS words like the machines' texts (core types grow slower than the
          text): a block's rate >= half the lowest hand's and its share >= the lowest hand's - 0.1; the shape
          inside the word under the fixed rule ShapeBands (H +- 0.15, I +- 0.1, core types half to twice, closed
          from below: a text more regular than the book is degenerate, not a hit). The bands were made two-sided
          after the first numbers of the counter were seen; the one-sided count is printed beside ("1-sided").
Check     of the path (controller 25 Oct: without it "0 of n" cannot be told from thresholds the reading path never
          reaches): (a) hand 2 written back through the writer and the reader (frame copy, core copied: the
          ceiling), (b) hand 2 with its words shuffled over the text, through the same path; both must hold
          everything.
Limits    one language (Latin) and one key a machine: the frame none verdict does not hang on them (a unit a letter
          at a turning setting loses the place in the word whatever the key), the core and counter verdicts do.
Run from data/ (two parts per machine, then the report):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_letter_turn.py blocks --kind letter --part 1/2 --out wheel_letter_turn_letter_1of2.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_letter_turn.py blocks --kind letter --part 2/2 --out wheel_letter_turn_letter_2of2.jsonl
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_letter_turn.py report --kind letter wheel_letter_turn_letter_*of2.jsonl > wheel_letter_turn_blocks_run.txt
  (the same with --kind counter, wheel_letter_turn_counter_*of2.jsonl > wheel_letter_turn_counter_run.txt)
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

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import corpus  # noqa: E402
from box.language import reading_units  # noqa: E402
from box.language import unit_stream  # noqa: E402
import canon_alphabet as canon  # noqa: E402

CLICKS = 68
CLICK = 360 / CLICKS
INPUTS = {"r1": (1,), "r2": (2,), "r12": (1, 2), "r3": (3,), "r4": (4,), "r34": (3, 4)}
OUTPUT_RINGS = {"r1": (3, 4), "r2": (3, 4), "r12": (3, 4), "r3": (1, 2), "r4": (1, 2), "r34": (1, 2)}
DEVICES = tuple(f"{i}o{o}" for i in INPUTS for o in OUTPUT_RINGS[i])
RULES = ("step", "beak+", "beak-")
SCOPES = ("page", "line", "word")
CHOICES = ("random", "first")
CHOOSERS = ("copy", "seam", "place", "ring3")
CUTS = ("span", "one", "oneafter")
WORD_MODES = ("stream", "plain")
EMODES = ("quarter", "mod4", "cycle", "ring3e")
EPLACES = ("after", "before")
COUNTER_CYCLE = (3, 3, 2, 2, 1, 0)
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
SEP = "\x00"
TOP_TYPES = 50
BLOCK_WORDS = 2000
BLOCK_LANGUAGE = "latin"
LETTER_RULES = tuple(("step", k) for k in (0, 1, 3, 5, 11, 17, 23, 34)) + tuple((rule, k) for rule in ("beak+", "beak-") for k in (0, 7, 17, 34))
LETTER_SCOPES = tuple(itertools.product(SCOPES, CHOICES))
LETTER_FRAMES = (("none", "stream", "span"), ("none", "plain", "span")) + tuple(("core", c, "span") for c in CHOOSERS) + tuple(("core", c, cut) for cut in ("one", "oneafter") for c in CHOOSERS[:3])
COUNTER_RULES = LETTER_RULES
COUNTER_SCOPES = LETTER_SCOPES
COUNTER_FRAMES = ("none", "copy", "seam", "place")
RATE_SHARE = 0.5
PLACE_SLACK = 0.1
SHAPE_KEYS = ("H", "I", "cores")
BLOCK_SHAPE = tuple(BLOCKS) + ("H", "I")
WORD_CACHE = 50_000

Units = tuple[str, ...]


@dataclass(frozen=True)
class ShapeBands:
    """
    The rule for the shape inside the word, fixed before any run and the same for every machine and every batch
    (controller 25 Oct 2026, review round 2): H(unit | before) inside the hands' band (lowest to highest hand, the
    hands as long as the machine's text) widened by h_margin on both sides, I(unit; place) likewise by i_margin,
    core types per 1000 cores from core_low x the lowest hand's to core_high x the highest. Closed from below on
    purpose: a text under the band of variety is degenerate, not a hit (skill voynich-dev, word_link). The bands
    were one-sided in the first run of 25 Oct and made two-sided after the counter machine's first numbers were
    seen (H 1.9, 9 to 25 core types); the reports print the one-sided count beside ("1-sided") for that reason.
    Not a parameter of a batch: held() takes no switch, tests/test_wheel_letter_turn.py pins the values.
    """

    h_margin: float = 0.15
    i_margin: float = 0.1
    core_low: float = 0.5
    core_high: float = 2.0

    def of(self, floor: dict[str, float], ceiling: dict[str, float]) -> dict[str, tuple[float, float]]:
        """The closed band (low, high) of H, I and core types from the hands' lowest and highest values."""
        return {
            "H": (floor["H(unit|before)"] - self.h_margin, ceiling["H(unit|before)"] + self.h_margin),
            "I": (floor["I(unit;place)"] - self.i_margin, ceiling["I(unit;place)"] + self.i_margin),
            "cores": (self.core_low * floor["core types/k"], self.core_high * ceiling["core types/k"]),
        }


SHAPE_BANDS = ShapeBands()
SHAPE_STAT = {"H": "H(unit|before)", "I": "I(unit;place)", "cores": "core types/k"}


def main() -> None:
    args = parse_args()
    corpus.reading_from_argv(["--reading", "remotefox"])
    if args.command == "blocks":
        blocks(args)
    elif args.command == "report":
        report(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("blocks", help="write the block numbers of the machines' texts, one JSON line a text")
    b.add_argument("--kind", choices=("letter", "counter"), required=True)
    b.add_argument("--words", type=int, default=BLOCK_WORDS)
    b.add_argument("--language", default=BLOCK_LANGUAGE)
    b.add_argument("--part", default="1/1", help="i/n: every n-th device from the i-th")
    b.add_argument("--out", required=True)
    r = sub.add_parser("report", help="the report over the parts")
    r.add_argument("--kind", choices=("letter", "counter"), required=True)
    r.add_argument("parts", nargs="+")
    r.add_argument("--words", type=int, default=BLOCK_WORDS)
    r.add_argument("--language", default=BLOCK_LANGUAGE)
    return parser.parse_args()


def blocks(args: argparse.Namespace) -> None:
    i, n = (int(x) for x in args.part.split("/"))
    book = Book.read()
    shape = first_words(book.hands["2"], args.words)
    plain = unit_stream.alphabet_words(args.language, "fold")
    with open(args.out, "w") as out:
        for device_name in DEVICES[i - 1::n]:
            device = build_device(device_name, book.inventory)
            for machine in machines(args.kind, device_name):
                tally: Counter = Counter()
                rng = random.Random(f"{SEED}:{machine}")
                if args.kind == "letter":
                    text = encipher(device, machine, shape, plain, book.sources, rng, tally=tally)
                else:
                    text = encipher_counter(device, machine, shape, plain, book.sources, rng)
                stats = block_stats(words_of(text), book.top)
                stats.update(off_inventory(tally))
                out.write(json.dumps({"machine": dataclasses.asdict(machine), "stats": stats}) + "\n")
            print(f"   {device_name} done", file=sys.stderr, flush=True)


def machines(kind: str, device: str) -> list:
    if kind == "letter":
        return [Machine(device, rule, k, scope, choice, frame, mode, cut) for rule, k in LETTER_RULES for scope, choice in LETTER_SCOPES for frame, mode, cut in LETTER_FRAMES]
    return [CounterMachine(device, rule, k, scope, choice, emode, eplace, frame)
            for rule, k in COUNTER_RULES for scope, choice in COUNTER_SCOPES for emode in EMODES for eplace in EPLACES for frame in COUNTER_FRAMES]


def off_inventory(tally: Counter) -> dict[str, float]:
    letters = tally["letters"]
    return {"off raw/k": 1000 * tally["off raw"] / letters if letters else 0.0, "off left/k": 1000 * tally["off left"] / letters if letters else 0.0}


def report(args: argparse.Namespace) -> None:
    print(__doc__.strip())
    print()
    book = Book.read()
    print("=" * 110)
    print(f"A  the manuscript (the same statistics for every text; the thresholds from the hands' first {args.words} words, as long as the machines' texts)")
    ref_stats = {}
    references = dict(book.references)
    for h in HANDS:
        references[f"hand {h}, first {args.words} words"] = first_words(book.hands[h], args.words)
    for name, text in references.items():
        ref_stats[name] = block_stats(words_of(text), book.top)
        print(f"   {name:<34} {format_stats(ref_stats[name])}")
    sized = [f"hand {h}, first {args.words} words" for h in HANDS]
    floor = {key: min(ref_stats[name][key] for name in sized) for key in ref_stats[sized[0]]}
    ceiling = {key: max(ref_stats[name][key] for name in sized) for key in ref_stats[sized[0]]}
    print(f"   inventory (units of the read text): {len(book.inventory)} units; the rings' units outside it: " + ", ".join(show(u) for u in sorted(book.off_wheel)))

    print()
    print("A2 check of the path: texts that must hold everything, through the writer and the reader")
    shape = first_words(book.hands["2"], args.words)
    every = tuple(BLOCKS) + SHAPE_KEYS
    for name, text in path_checks(shape, random.Random(SEED)).items():
        stats = block_stats(words_of(text), book.top)
        flags = held(stats, floor, ceiling)
        verdict = "holds everything" if all(flags.values()) else "FAILS " + " ".join(k for k in every if not flags[k])
        print(f"   {name:<34} {format_stats(stats)}  -> {verdict}")

    print()
    if args.kind == "letter":
        print("Prediction (written before the machines' numbers, 25 Oct, kept): frame none wipes the blocks under every rule that")
        print("turns: a unit a letter at a turning setting is Vigenere and the place of a unit in the word is lost. Frame core")
        print("keeps what sits in the frame by construction under copy, less under the other choosers, and the core's own shape")
        print("is lost. New for cut one / oneafter (written before their numbers): one letter a word leaves most of the word")
        print("to the frame, so under copy the blocks and H come close to the manuscript; oneafter keeps qok, one loses its k;")
        print("H stays above the manuscript's by the one random unit a word.")
    else:
        print("Prediction (written before the counter's numbers): the cores are gallows and runs of e as in the book, so under")
        print("copy / seam / place the blocks and the shape inside the word hold for most rules; which gallows (k against t)")
        print("and how long the runs depend on the output ring and the emode, so qok's rate (k) and the core types decide;")
        print("frame none fails the blocks (no q, no d, no aiin). Holding the blocks says nothing about the content: at most")
        print("2 bits of a letter a word.")
    print()

    rows = []
    for path in args.parts:
        with open(path) as f:
            for line in f:
                record = json.loads(line)
                machine = (Machine if args.kind == "letter" else CounterMachine)(**record["machine"])
                rows.append((machine, record["stats"], held(record["stats"], floor, ceiling)))
    print("=" * 110)
    print(f"B  texts of the machines ({len(rows)} machines, one text each), {args.language} in the shape of hand 2, first {args.words} words")
    print("   held: a block's rate >= half the lowest hand's and its share at its place >= the lowest hand's - 0.1;")
    bands = SHAPE_BANDS.of(floor, ceiling)
    print(f"   H inside the hands' band +- {SHAPE_BANDS.h_margin}; I inside it +- {SHAPE_BANDS.i_margin}; cores = core types per 1000 cores from {SHAPE_BANDS.core_low} x the lowest hand's to {SHAPE_BANDS.core_high} x the highest")
    print(f"   bands: H {bands['H'][0]:.3f} to {bands['H'][1]:.3f}, I {bands['I'][0]:.3f} to {bands['I'][1]:.3f}, core types {bands['cores'][0]:.1f} to {bands['cores'][1]:.1f}")
    print(f"   {'group':<24} {'rule':<10} {'texts':>6}  " + "  ".join(f"{b:>6}" for b in every) + f"  {'blocks':>6}  {'bl+H+I':>6}  {'all':>6}  {'1-sided':>7}  {'top50':>6}")
    for group, members in grouped(rows):
        line = [sum(1 for _, _, h in members if h[b]) / len(members) for b in every]
        blocks_ok = sum(1 for _, _, h in members if all(h[b] for b in BLOCKS)) / len(members)
        all_ok = sum(1 for _, _, h in members if all(h[b] for b in every)) / len(members)
        shape_ok = sum(1 for _, _, h in members if all(h[b] for b in BLOCK_SHAPE)) / len(members)
        one_sided = sum(1 for _, s, _ in members if held_one_sided(s, floor, ceiling)) / len(members)
        top_ok = sum(1 for _, s, _ in members if s["top"] >= RATE_SHARE * floor["top"]) / len(members)
        print(f"   {group[0]:<24} {group[1]:<10} {len(members):>6}  " + "  ".join(f"{v:6.1%}" for v in line) + f"  {blocks_ok:6.1%}  {shape_ok:6.1%}  {all_ok:6.1%}  {one_sided:7.1%}  {top_ok:6.1%}")
    print("   cell: share of the group's texts that hold it; blocks: all four blocks; bl+H+I: blocks, H and I (two-sided), core types left out; all: blocks and H, I, cores (two-sided); 1-sided: the same under the first run's one-sided bands; top50: the commonest types' share >= half the lowest hand's")
    total_all = sum(1 for _, _, h in rows if all(h[b] for b in every))
    total_one = sum(1 for _, s, _ in rows if held_one_sided(s, floor, ceiling))
    total_shape = sum(1 for _, _, h in rows if all(h[b] for b in BLOCK_SHAPE))
    print(f"   over every machine: all (two-sided) {total_all} of {len(rows)}; blocks + H + I {total_shape} of {len(rows)}; one-sided {total_one} of {len(rows)}")
    print()
    print("   the range over the group's texts (H, I, core types per 1000 cores; qok rate highest), texts holding everything:")
    for group, members in grouped(rows):
        passing = sum(1 for _, _, h in members if all(h[b] for b in every))
        hs = [s["H(unit|before)"] for _, s, _ in members]
        i_s = [s["I(unit;place)"] for _, s, _ in members]
        cs = [s["core types/k"] for _, s, _ in members]
        print(f"   {group[0]:<24} {group[1]:<10} H {min(hs):.3f}-{max(hs):.3f}  I {min(i_s):.3f}-{max(i_s):.3f}"
              f"  core types/k {min(cs):6.1f}-{max(cs):6.1f}  qok {max(s['qok rate'] for _, s, _ in members):5.1f}/k  all {passing} of {len(members)}")

    if args.kind == "letter":
        print()
        print("=" * 110)
        print("E  units the machine would write outside the book's inventory, per 1000 letters (frame none, mean over its texts):")
        print("   raw = the occurrence the choice takes writes such a unit; left = no occurrence of the cell is usable at the turn")
        by_device: dict[str, list] = {}
        for m, s, _ in rows:
            if m.frame == "none":
                by_device.setdefault(m.device, []).append(s)
        for device_name in DEVICES:
            if device_name in by_device:
                values = by_device[device_name]
                print(f"   {device_name:<6} raw {sum(v['off raw/k'] for v in values) / len(values):6.1f}  left {sum(v['off left/k'] for v in values) / len(values):6.1f}")

    print()
    print("=" * 110)
    print("C  the closest texts of every group (distance = sum over the eight block numbers of |text - hand 2| / hand 2)")
    target = ref_stats[sized[1]]
    for group in sorted({group_of(m)[0] for m, _, _ in rows}):
        members = sorted(((m, s) for m, s, _ in rows if group_of(m)[0] == group), key=lambda ms: distance(ms[1], target))
        print(f"   {group}:")
        for machine, stats in members[:3]:
            print(f"      {machine}  d {distance(stats, target):5.2f}  {format_stats(stats)}")

    print()
    print("=" * 110)
    print("D  the first 3 lines of the closest machine of every group")
    plain = unit_stream.alphabet_words(args.language, "fold")
    for group in sorted({group_of(m)[0] for m, _, _ in rows}):
        best = min(((m, s) for m, s, _ in rows if group_of(m)[0] == group), key=lambda ms: distance(ms[1], target))[0]
        device = build_device(best.device, book.inventory)
        rng = random.Random(f"{SEED}:{best}")
        text = encipher(device, best, shape, plain, book.sources, rng) if args.kind == "letter" else encipher_counter(device, best, shape, plain, book.sources, rng)
        print(f"   {best}")
        for line in text[0].lines[:3]:
            print("      " + " ".join(w.spelled for w in line))


def path_checks(shape: list[Page], rng: random.Random) -> dict[str, list[Page]]:
    """Hand 2 through the writer and the reader, as it is and with its words shuffled over the text."""
    copied = [Page(p.name, [[read_word(spell(w.units)) for w in line] for line in p.lines]) for p in shape]
    words = [w for p in copied for line in p.lines for w in line]
    rng.shuffle(words)
    shuffled = []
    taken = 0
    for p in copied:
        lines = []
        for line in p.lines:
            lines.append(words[taken:taken + len(line)])
            taken += len(line)
        shuffled.append(Page(p.name, lines))
    return {"hand 2 through writer and reader": copied, "hand 2, words shuffled, same path": shuffled}


def group_of(machine) -> tuple[str, str]:
    kind = "static k=0" if machine.rule == "step" and machine.k == 0 else machine.rule
    if isinstance(machine, CounterMachine):
        return f"{machine.frame}/{machine.emode}/{machine.eplace}", kind
    if machine.frame == "none":
        return f"none/{machine.mode}", kind
    return f"core/{machine.cut}/{machine.mode}", kind


def grouped(rows: list) -> list[tuple[tuple[str, str], list]]:
    groups: dict[tuple[str, str], list] = {}
    for row in rows:
        groups.setdefault(group_of(row[0]), []).append(row)
    return sorted(groups.items())


def held(stats: dict[str, float], floor: dict[str, float], ceiling: dict[str, float]) -> dict[str, bool]:
    """Which blocks the text holds, and its shape inside the word under SHAPE_BANDS (no switch: the rule holds for every run)."""
    out = {b: stats[f"{b} rate"] >= RATE_SHARE * floor[f"{b} rate"] and stats[f"{b} at place"] >= floor[f"{b} at place"] - PLACE_SLACK for b in BLOCKS}
    for name, (lo, hi) in SHAPE_BANDS.of(floor, ceiling).items():
        out[name] = lo <= stats[SHAPE_STAT[name]] <= hi
    return out


def held_one_sided(stats: dict[str, float], floor: dict[str, float], ceiling: dict[str, float]) -> bool:
    """Everything under the first, one-sided bands of H, I and core types (a text more regular than the book passed them)."""
    blocks_ok = all(held(stats, floor, ceiling)[b] for b in BLOCKS)
    bands = SHAPE_BANDS.of(floor, ceiling)
    return blocks_ok and stats["H(unit|before)"] <= bands["H"][1] and stats["I(unit;place)"] >= bands["I"][0] and stats["core types/k"] <= bands["cores"][1]


DISTANCE_KEYS = tuple(f"{b} {what}" for b in BLOCKS for what in ("rate", "at place"))


def distance(stats: dict[str, float], target: dict[str, float]) -> float:
    return sum(abs(stats[key] - target[key]) / target[key] for key in DISTANCE_KEYS)


def build_device(name: str, inventory: frozenset[str] | None = None) -> Device:
    """
    The positions of the input set (every unit of its rings, at its angle), the output unit of every position at
    every turn, whether that unit is in the book's inventory, and the nearest gallows of the output ring.
    """
    inputs, out_ring = name.split("o")
    wheel = unit_stream.wheel()
    cells: list[str] = []
    cell_of: list[int] = []
    angle: list[float] = []
    for ring in INPUTS[inputs]:
        stream = unit_stream.unit_stream(wheel, ring)
        for unit, a in zip(stream.units, stream.angle):
            label = a_merged(ROW_SAME_CELL.get(unit, unit) if ring == 2 else unit)
            if label not in cells:
                cells.append(label)
            cell_of.append(cells.index(label))
            angle.append(a)
    out_stream = unit_stream.unit_stream(wheel, int(out_ring))
    out_units = [a_merged(u) for u in out_stream.units]
    gallows_at = [i for i, u in enumerate(out_units) if u in GALLOWS]
    out = []
    gallows = []
    for a in angle:
        row = []
        grow = []
        for t in range(CLICKS):
            target = (a + t * CLICK) % 360
            row.append(out_units[out_stream.nearest(target)])
            grow.append(out_units[min(gallows_at, key=lambda i: arc(target, out_stream.angle[i]))])
        out.append(tuple(row))
        gallows.append(tuple(grow))
    usable = [tuple(inventory is None or u in inventory for u in row) for row in out]
    positions_of = [[p for p, c in enumerate(cell_of) if c == cell] for cell in range(len(cells))]
    clicks = [round(a / CLICK) % CLICKS for a in angle]
    return Device(name, cells, cell_of, angle, clicks, out, usable, gallows, positions_of)


def arc(a: float, b: float) -> float:
    return min((a - b) % 360, (b - a) % 360)


def a_merged(unit: str) -> str:
    """A variant of the a family the wheel lacks, as the wheel's variant with the same ending (ai+n -> aiin, ai+r -> aiir)."""
    if canon.A_FAMILY.fullmatch(unit) and unit not in ("ar", "al", "am"):
        return "aiin" if unit.endswith("n") else "aiir"
    return unit


def encipher(device: Device, machine: Machine, shape: list[Page], plain: list[str], sources: FrameSources, rng: random.Random, errors: float = ERRORS, tally: Counter | None = None) -> list[Page]:
    """A text written by the letter machine in the shape of `shape`: its pages, lines and words (see Frame)."""
    tally = Counter() if tally is None else tally
    key = random_key(device, plain, rng)
    letters = letter_stream(plain, rng)
    words = word_stream(plain, rng)
    start = rng.randrange(CLICKS)
    out_pages = []
    for page in shape:
        turn = start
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
                    word_letters = next(words) if machine.mode == "plain" else [next(letters) for _ in range(len(word.units))]
                    front, back = (), ()
                elif machine.mode == "ring3":
                    front, back = sources.ring3_frame(turn)
                    word_letters = [next(letters) for _ in range(cut_of(word, "span")[2])]
                else:
                    front, back, n = cut_of(sources.pick(machine.mode, word, previous, place, rng), machine.cut)
                    word_letters = [next(letters) for _ in range(n)]
                core = []
                for letter in word_letters:
                    unit, turn = write_letter(device, machine, key[letter], turn, rng, errors, sources.units, tally)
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


def write_letter(device: Device, machine: Machine, cell: int, turn: int, rng: random.Random, errors: float, unit_pool: list[str], tally: Counter) -> tuple[str, int]:
    """The unit the scribe writes for a letter on `cell` at `turn` (only into the inventory when he can), and the turn after it."""
    positions = device.positions_of[cell]
    position = positions[0] if machine.choice == "first" else rng.choice(positions)
    tally["letters"] += 1
    if not device.usable[position][turn]:
        tally["off raw"] += 1
        usable = [p for p in positions if device.usable[p][turn]]
        if usable:
            position = usable[0] if machine.choice == "first" else rng.choice(usable)
        else:
            tally["off left"] += 1
    roll = rng.random()
    if roll < errors / 2:
        position = rng.randrange(len(device.cell_of))
    unit = device.out[position][turn]
    if errors / 2 <= roll < errors:
        unit = rng.choice(unit_pool)
    return unit, next_turn(device, machine, position, turn)


def next_turn(device: Device, machine, position: int, turn: int) -> int:
    if machine.rule == "step":
        return (turn + machine.k) % CLICKS
    if machine.rule == "beak+":
        return (device.clicks[position] + machine.k) % CLICKS
    if machine.rule == "beak-":
        return (machine.k - device.clicks[position]) % CLICKS
    raise ValueError(machine.rule)


def cut_of(word: Word, cut: str) -> tuple[Units, Units, int]:
    """The front frame, the back frame and the number of letters of a word under a cut of the core (see Frame)."""
    units = word.units
    if cut == "span":
        return units[:word.core_start], units[word.core_end:], word.core_end - word.core_start
    if cut == "counter":
        core = units[word.core_start:word.core_end]
        if not any(u in GALLOWS for u in core):
            return units, (), 0
        return units[:word.core_start], units[word.core_end:], 1
    if word.bearer is not None:
        lo, hi = word.bearer
        if cut == "one":
            return units[:lo], units[hi:], 1
        if cut == "oneafter":
            return (units[:hi], units[hi + 1:], 1) if hi < len(units) else (units, (), 0)
        raise ValueError(cut)
    if word.first_e is not None:
        return units[:word.first_e], units[word.first_e + 1:], 1
    return units, (), 0


def encipher_counter(device: Device, machine: CounterMachine, shape: list[Page], plain: list[str], sources: FrameSources, rng: random.Random, errors: float = ERRORS) -> list[Page]:
    """A text written by the counter machine: per word with a gallows in its core one letter as gallows + a run of e (see Counter)."""
    key = random_key(device, plain, rng)
    letters = letter_stream(plain, rng)
    start = rng.randrange(CLICKS)
    out_pages = []
    for page in shape:
        turn = start
        count = 0
        out_lines = []
        for line in page.lines:
            if machine.scope == "line":
                turn = start
                count = 0
            previous = LINE
            written_line = []
            for place, word in enumerate(line):
                if machine.scope == "word":
                    turn = start
                    count = 0
                if machine.frame == "none":
                    front, back, n = (), (), 1
                else:
                    front, back, n = cut_of(sources.pick(machine.frame, word, previous, place, rng), "counter")
                core: Units = ()
                if n:
                    cell = key[next(letters)]
                    positions = device.positions_of[cell]
                    position = positions[0] if machine.choice == "first" else rng.choice(positions)
                    gallows = device.gallows[position][turn]
                    run = e_run(machine, turn, count, sources)
                    roll = rng.random()
                    if roll < errors / 2:
                        gallows = rng.choice(sorted(GALLOWS))
                    elif roll < errors:
                        run = max(0, run + rng.choice((-1, 1)))
                    core = (gallows,) + ("e",) * run if machine.eplace == "after" else ("e",) * run + (gallows,)
                    turn = next_turn(device, machine, position, turn)
                    count += 1
                written = read_word(spell(front + core + back))
                if not written.units:
                    continue

                written_line.append(written)
                previous = written.units[-1]
            if written_line:
                out_lines.append(written_line)
        out_pages.append(Page(page.name, out_lines))
    return out_pages


def e_run(machine: CounterMachine, turn: int, count: int, sources: FrameSources) -> int:
    if machine.emode == "quarter":
        return 3 - turn * 4 // CLICKS
    if machine.emode == "mod4":
        return turn % 4
    if machine.emode == "cycle":
        return COUNTER_CYCLE[count % len(COUNTER_CYCLE)]
    if machine.emode == "ring3e":
        return sources.ring3_es(turn)
    raise ValueError(machine.emode)


def random_key(device: Device, plain: list[str], rng: random.Random) -> dict[str, int]:
    """Letters to cells at random, one letter a cell while there are cells, the rarest letters then share cells."""
    counts = Counter("".join(plain[:20000]))
    letters = [c for c, _ in counts.most_common()]
    cells = list(range(len(device.cells)))
    rng.shuffle(cells)
    return {letter: cells[i] if i < len(cells) else rng.choice(cells) for i, letter in enumerate(letters)}


def letter_stream(plain: list[str], rng: random.Random):
    """The letters of the language's second half from a random word on, run on without spaces (the first half trains a reader's model)."""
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
    """
    Units written as the manuscript writes them, the inverse of the reader's first reading (X e e with X a gallows
    -> cXh, every other unit as it is: ch and sh are signs of the wheel since T139, so s e e stays s e e), so that
    the same reader reads the machine and the book alike.
    """
    out = []
    i = 0
    while i < len(units):
        if i + 2 < len(units) and units[i + 1] == "e" and units[i + 2] == "e" and units[i] in GALLOWS:
            out.append(f"c{units[i]}h")
            i += 3
            continue

        unit = units[i]
        out.append(f"@{ord(unit) - canon.PRIVATE_USE};" if len(unit) == 1 and ord(unit) >= canon.PRIVATE_USE else unit)
        i += 1
    return "".join(out)


_WORDS: dict[str, Word] = {}


def read_word(written: str) -> Word:
    """
    A written word through the canon's reader: its first reading as units, every slot with the units its readings
    put there, the cut front / core / back of lamac_ramstav, the first gallows or bench and the first e (in slots).
    """
    if written not in _WORDS:
        if len(_WORDS) > WORD_CACHE:
            _WORDS.clear()
        blocks = canon.unit_readings(written, bench_split=True)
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
        kinds = [reading_units.unit_kind(r) for r in blocks]
        span = reading_units.core_span(kinds, "he", True, "erun")
        lo, hi = (block_start[span[0]], block_start[span[1]]) if span else (len(slots), len(slots))
        bearer = next(((block_start[b], block_start[b + 1]) for b, kind in enumerate(kinds) if kind in ("high", "bench")), None)
        first_e = next((i for i, u in enumerate(units) if u == "e"), None)
        _WORDS[written] = Word(written, tuple(units), tuple(slots), lo, hi, bearer, first_e)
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


BLOCK_TEXT = {name: SEP + SEP.join(block) + SEP for name, block in BLOCKS.items()}


def block_stats(read: list[Word], top: frozenset[Units]) -> dict[str, float]:
    """The block numbers of a text: rate per 1000 words and share at the block's place, top-type share, I(unit; place), H(unit | before), core types."""
    words = [w.units for w in read]
    texts = [SEP + SEP.join(w) + SEP for w in words]
    n = len(words)
    out: dict[str, float] = {}
    for name, block in BLOCK_TEXT.items():
        found = 0
        at_place = 0
        place = BLOCK_PLACE[name]
        for t in texts:
            c = t.count(block)
            if not c:
                continue

            found += c
            if (place == "first" and t.startswith(block)) or (place == "last" and t.endswith(block)) or (place == "whole" and t == block):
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
        last = len(w) - 1
        for i, u in enumerate(w):
            place = "single" if last == 0 else "first" if i == 0 else "last" if i == last else "inner"
            joint[place, u] += 1
    return mutual_information(joint)


def conditional_entropy(words: list[Units]) -> float:
    joint: Counter = Counter()
    for w in words:
        joint.update(zip(("<w>",) + w[:-1], w))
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


def show(unit: str) -> str:
    return f"({ord(unit) - canon.PRIVATE_USE})" if len(unit) == 1 and ord(unit) >= canon.PRIVATE_USE else unit


@dataclass
class Book:
    """The manuscript as the test needs it: hands, reference texts, the 50 commonest types, the inventory, the frame sources."""

    hands: dict[str, list[Page]]
    references: dict[str, list[Page]]
    top: frozenset[Units]
    inventory: frozenset[str]
    off_wheel: frozenset[str]
    sources: FrameSources

    @classmethod
    def read(cls) -> Book:
        hands = {h: manuscript(hands=h) for h in HANDS}
        references = {f"hand {h}": hands[h] for h in HANDS}
        references["five pages"] = manuscript(pages=frozenset(PAGES))
        top = top_types([w.units for h in HANDS for w in words_of(hands[h])])
        inventory = frozenset(u for text in references.values() for w in words_of(text) for slot in w.slots for u in slot)
        wheel_units = {a_merged(u) for ring in (1, 2, 3, 4) for u in unit_stream.unit_stream(unit_stream.wheel(), ring).units}
        sources = FrameSources.of([line for h in HANDS for line in words_of_lines(hands[h])])
        return cls(hands, references, top, inventory, frozenset(wheel_units - inventory), sources)


@dataclass
class FrameSources:
    """The manuscript's words by the chooser's key (the last unit of the word before; the place in the line) and ring 3's items."""

    by_seam: dict[str, list[Word]]
    by_place: dict[int, list[Word]]
    ring3: list[tuple[Word, float]]
    units: list[str]

    @classmethod
    def of(cls, lines: list[list[Word]]) -> FrameSources:
        by_seam: dict[str, list] = {}
        by_place: dict[int, list] = {}
        units = []
        for line in lines:
            previous = LINE
            for place, w in enumerate(line):
                by_seam.setdefault(previous, []).append(w)
                by_place.setdefault(min(place, PLACE_CAP), []).append(w)
                previous = w.units[-1]
                units.extend(w.units)
        ring3 = [(read_word(text), (s + (e - s) % 360 / 2) % 360) for text, s, e in unit_stream.wheel().rings[3]]
        return cls(by_seam, by_place, ring3, units)

    def pick(self, chooser: str, word: Word, previous: str, place: int, rng: random.Random) -> Word:
        """The manuscript word whose frame the scribe writes."""
        if chooser == "copy":
            return word
        if chooser == "seam":
            return rng.choice(self.by_seam.get(previous) or self.by_seam[LINE])
        if chooser == "place":
            return rng.choice(self.by_place[min(place, PLACE_CAP)])
        raise ValueError(chooser)

    def under_beak(self, turn: int) -> Word:
        beak = (turn * CLICK) % 360
        return min(self.ring3, key=lambda item: arc(beak, item[1]))[0]

    def ring3_frame(self, turn: int) -> tuple[Units, Units]:
        w = self.under_beak(turn)
        return w.units[:w.core_start], w.units[w.core_end:]

    def ring3_es(self, turn: int) -> int:
        """The e of the ring-3 item under the beak, a bench two (its first reading holds them as units)."""
        return self.under_beak(turn).units.count("e")


@dataclass(frozen=True)
class Machine:
    device: str
    rule: str
    k: int
    scope: str
    choice: str
    frame: str = "none"
    mode: str = "stream"
    cut: str = "span"

    def __str__(self) -> str:
        return f"{self.device} {self.rule} k{self.k} {self.scope} {self.choice} {self.frame}/{self.cut}/{self.mode}"


@dataclass(frozen=True)
class CounterMachine:
    device: str
    rule: str
    k: int
    scope: str
    choice: str
    emode: str
    eplace: str
    frame: str

    def __str__(self) -> str:
        return f"{self.device} {self.rule} k{self.k} {self.scope} {self.choice} e:{self.emode}/{self.eplace} frame {self.frame}"


@dataclass
class Device:
    name: str
    cells: list[str]
    cell_of: list[int]
    angle: list[float]
    clicks: list[int]
    out: list[tuple[str, ...]]
    usable: list[tuple[bool, ...]]
    gallows: list[tuple[str, ...]]
    positions_of: list[list[int]]


@dataclass(frozen=True)
class Word:
    written: str
    units: Units
    slots: tuple[frozenset[str], ...]
    core_start: int
    core_end: int
    bearer: tuple[int, int] | None = None
    first_e: int | None = None

    @property
    def spelled(self) -> str:
        return "".join(show(u) for u in self.units)


@dataclass
class Page:
    name: str
    lines: list[list[Word]] = field(default_factory=list)


if __name__ == "__main__":
    main()
