"""
Is the frame of a word (the blocks qok-, -dy, -aiin, daiin, o...od, l...ol that repeat bound to a place in the word)
made by a rule of the mechanism, with the wheel writing only the core (branch A), or is it content, one setting of
the wheel per word and a fixed alphabet inside the word (branch B)?

RemoteFox, 25 Oct 2026: the blocks repeat and are bound to their place (I182: qok 96 to 99 % at the start of a word,
dy / ody 61 to 91 % at the end, daiin 81 % a whole word, a word one or two pieces in 91 %); a turn per letter across
the whole word would wipe them out. Two branches remain: (A) the blocks are a frame made by a rule (the seam, the
place in the line, ring 3) and the wheel writes only the core (his procedure of 6 Oct; I140: the programs write 11
to 18 % of the pieces, the rest "foreign" = maybe the frame); (B) the blocks are content, one setting per word.

Said by RemoteFox: the two branches; frame by rule from the seam, the place in the line or ring 3. Prescribed by the
controller (axes, not fixed choices): the measures (1) mutual information between the slots of a word and (2) how
well the mechanism predicts the frame; the extra drivers (the last and first piece of the word before, the whole
word before, the length of the word, the start of a paragraph); thresholds taken from the checks, not set ahead.
Added by the agent: the slot definitions in units, the held-out measure of (2), the shape of the check machines
(frame inventories, rule tables, the frame from the core as a table lookup standing for ring 3).

Reading  one loader: corpus with --reading remotefox (his readings of the scan where he made them, ZL elsewhere),
         paragraph text, stack "without noise", every word through canon_alphabet.unit_readings (the a family one
         unit, ch = e e, a sign in a bench e + X + e in three orders, sh the bench with s, r or d, k and t apart,
         f and p apart; with --rs-hook a bare r or s read as either). Each text is cut by cipher_units.segment (the
         MDL inventory of I182, imported unchanged); a word type takes the reading the inventory codes cheapest.
         Period texts: letters (lower case, NFKD without diacritics, any script), no folding.

Slots    three definitions, every one on every text:
         pieces  from the MDL cut p1..pn: start p1, end pn, core p2..p(n-1) (empty for n = 2). Words of one piece
                 (whole words, daiin) stay out of the MI; for the prediction their start and end are "whole:p1".
         units1, units2   the first k units are the start, the last k the end, the rest the core (may be empty);
                 every word, a word shorter than 2k units gives the start first. qokeedy = qo | kee | dy (k = 2).

(1) MI    I(start; end), I(start; core), I(core; end): plug-in in bits with the Miller-Madow correction, minus the
         mean of the null "pieces shuffled in the slot" (the second slot dealt anew among the same words), and
         normed by min(H(first), H(second)): the excess MI. Pieces: start-core and core-end only on words of 3+
         pieces. z against the null draws.
(2) Frame from the mechanism   targets: start and end of the word (each definition). Drivers: the seam (last unit
         of the word before in the line), the last piece and the first piece of the word before, the word before
         (its 30 commonest types, the rest one class), the index of the word in the line (0..4, 5+, and last), the
         index of the line on the page (0..4, 5+), the start of a paragraph (first word / first line / other), the
         length of the word in units, seam x index. Measure: the bits per word a driver saves on held-out lines
         (alternate lines of the text train and test): add-1/2 unconditional model against the conditional one
         pulled to it with weight BETA, divided by the held-out bits of the unconditional model = the share of the
         frame the driver explains; minus the mean of its null, z against the null draws.
Nulls    words shuffled inside their line (breaks the seam, the word before and the index: for those drivers);
         lines shuffled inside their page (breaks the line index and the paragraph start); the driver dealt anew
         among the words (length, which belongs to the word itself); pieces shuffled in the slot (MI). All with
         the same code on every text, references and machines included.

Checks   machines of f57v (plain text Latin, Platearius; letters across word borders; the lines, pages and
         paragraphs of hand 2 or of the five pages; local scribal errors ERRORS per piece: a piece left out, a
         wrong piece, one unit miswritten; never a slipped state):
         A-ext <driver> phi   core = 1 to 2 letters of the walk machine of cipher_units (a turn per line) with
                 foreign pieces F = FOREIGN inside it; start and end = pieces of the inventory of starts / ends of
                 hand 2's cut (FRAME_KINDS commonest each), picked by a fixed random table from the driver's value
                 in a share phi of the words (the rest drawn by count): must come out A for its driver. A driver
                 of the word before picks the start (the first piece before picks the end), the other slot drawn
                 by count, so that a frame does not chain the line into a cycle; a driver of the line picks both.
         A-int   the same core, start and end looked up from the core's first / last unit (a fixed table, standing
                 for the ring 3 item at the core's place): frame from the core, nothing from the line.
         B       a turn per word (one setting, a fixed alphabet inside the word), 2 to 5 letters a word, no frame,
                 no foreign pieces: must come out B (no driver above its null).
         Extra checks after the review of c37da991 (voynich-24, 26 Oct; a section at the end of the run):
         B-seam  B with the state from the seam: the turn of a word read off a fixed table of the last unit of the
                 word before (the line's turn for its first word).
         hybrid  A-ext seam unit phi 0.5 with the core turned per word (B's setting) instead of per line.
         hybrid-int   the hybrid at phi 0.5 and 0.25 with A-int's end (looked up from the core's last unit).
         Thresholds are what the checks give: the manuscript is placed against B, A-int, A-ext at phi 1 / 0.5 /
         0.25 and the band of languages, size for size.
Band     every text of data/period with at least FIVE_WORDS words, cut by the same code at three sizes: a hand
         (HAND_WORDS words, texts long enough), the five pages (FIVE_WORDS, median of up to three windows), a page
         (PAGE_WORDS words out of each five-page window). Lines of LINE_WORDS words, pages of PAGE_LINES lines, a
         paragraph per page (their drivers are blind there by construction). Latin is shown on its own: the
         Platearius point and the band of the latin_* texts. Computed in parts (band --part k --parts n, one
         line BAND per text; locally two parts take ~25 min, or on the pool), merged here with --band.
Texts    the five pages read by RemoteFox (f66r, f49v, f58r, f85r1, f85r2) pooled (the main line) and one by one
         (cut of the five pages), hands 1, 2, 3 as whole texts each; halves by alternate pages for every pooled
         text ("significant" only when both halves agree).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/cipher_units_slots.py band --part 0 --parts 2 > band_0.txt (and --part 1)
cat band_0.txt band_1.txt > cipher_units_slots_band_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/cipher_units_slots.py --band cipher_units_slots_band_run.txt > cipher_units_slots_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import math
import time
import random
import argparse
import unicodedata
import corpus
import numpy as np
import cipher_units as cu
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

DRAWS = 50
BAND_DRAWS = 20
SEED = 25
ALPHA = 0.5
BETA = 2.0
TOP_WORDS = 30
INDEX_CAP = 5
LINE_CAP = 5
LENGTH_CAP = 9
FRAME_KINDS = 12
FOREIGN = 0.3
ERRORS = 0.04
PHIS = (1.0, 0.5, 0.25)
HAND_WORDS = 11000
FIVE_WORDS = 1237
PAGE_WORDS = 300
WINDOW_STARTS = (0, 4000, 8000)
LINE_WORDS = 8
PAGE_LINES = 25
PERIOD = Path("period")
LATIN_POINT = "latin_platearius_practica"
STATUS_DIR = Path("lamac_status")
SIZES = ("hand", "five", "page")
DEFINITIONS = ("pieces", "units1", "units2")
PAIRS = (("start", "end"), ("start", "core"), ("core", "end"))
TARGETS = ("start", "end")
DRIVERS = ("seam unit", "seam piece", "prev first", "prev word", "word index", "line index", "paragraph", "length", "seam x index")
NULL_OF = {"seam unit": "inline", "seam piece": "inline", "prev first": "inline", "prev word": "inline", "word index": "inline", "seam x index": "inline", "line index": "lines", "paragraph": "lines", "length": "labels"}
RULE_DRIVERS = ("seam unit", "seam piece", "prev first", "prev word", "word index", "line index", "paragraph")
LINE_RULES = ("word index", "line index", "paragraph")
WITHOUT_FRAME = ("B", "B-seam")
RULE_SLOTS = {driver: ("end",) if driver == "prev first" else TARGETS if driver in LINE_RULES else ("start",) for driver in RULE_DRIVERS}
CORE_LETTERS = {1: 0.7, 2: 0.3}
B_LETTERS = {2: 0.39, 3: 0.54, 4: 0.06, 5: 0.01}
WORD = re.compile(r"[^\W\d_]+")
PREDICTION = """\
Prediction (written before the run on the manuscript; orderings, the thresholds are what the checks give):
  (2) frame from the mechanism, five pages and each hand: for every driver of the line (seam, piece and word
      before, index of the word, index of the line, paragraph start) the manuscript lies between B and A-ext at
      phi 0.25 of the same driver, above its null for the seam drivers (the seam is known, I90, I119: 0.17 bit of
      5.85 for the frame) and nowhere near A-ext at phi 1. Seam drivers explain the most (a few % of the start),
      the index of the word less, the index of the line nearly nothing. Length explains a lot in every text,
      languages included (it is not the mechanism). So: A no for the drivers measured, at a frame by rule in 25 %
      of the words or more.
  (1) MI start <-> end: the manuscript above B, in or above the band of languages (I118: 2.29 bits against 0.97
      in its null) and above the Latin point; below A-int (the end is not fixed by the core). The pieces
      definition and the units definitions give the same order.
  Pages one by one are under the resolution (104 to 373 words); the checks at the size of the pages say so."""

EXTRA_PREDICTION = """\
Prediction for the extra checks (written before they ran; the review of c37da991 read the seam as on top of the band
and A with the seam as open, the end bound to the start and the core):
  voynich-24: (a) B-seam: MI start <-> end stays at B (units2 0.11 to 0.13), the start predicted from the seam
      between A-ext phi 0.5 and phi 1.
  agent: (a) as voynich-24 on both axes, so B-seam overshoots the manuscript's seam (0.07 to 0.10) and undershoots
      its MI (0.18 to 0.23). (b) hybrid (A-ext seam phi 0.5, core with a turn per word): the seam at A-ext phi 0.5
      (0.13 to 0.17), MI start <-> end below B (its end is drawn by count): it misses the manuscript's MI. Neither
      control hits both axes; the manuscript lies between B-seam and the hybrid on the seam and above both on
      the MI."""

CORE_END_PREDICTION = """\
Prediction for the hybrid with the end from the core (written before it ran):
  the seam as the hybrid of the same phi (phi 0.5: 0.09 to 0.15 of the start, above the manuscript; phi 0.25: 0.02 to
  0.05, below it), so the manuscript's seam falls between phi 0.25 and 0.5. MI core <-> end at A-int's level
  (units2 0.15 to 0.30), at or above the manuscript (0.15 to 0.23). MI start <-> end near zero (start from the seam,
  end from the core's last unit, which share nothing): it misses the manuscript's 0.12 to 0.23 like the hybrid.
  So it hits the seam and the core-end axis, not the start-end axis.
  voynich-24: the seam ~0.13 (phi 0.5) or ~0.02 (phi 0.25), the manuscript between them; MI start <-> end above the
  hybrid (0.01) and below A-int (0.26); MI start <-> core near A-int (units1 0.49, units2 0.36; the manuscript 0.43,
  0.21). Three axes hit (seam, start-end, start-core) at a phi between 0.25 and 0.5 = the shape of the machine."""

Units = tuple[str, ...]
Key = tuple[tuple[Units, ...], ...]


def main() -> None:
    args = parse_args()
    if args.command == "band":
        run_band_part(args.part, args.parts, args.slice, args.status)
        return

    rng = random.Random(SEED)
    corpus.reading_from_argv(["--reading", "remotefox"])
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: corpus remotefox (his pages from the scan, ZL elsewhere), stack {cu.STACK}, rs_hook {args.rs_hook}, draws {args.draws} (band {BAND_DRAWS})\n")
    print(PREDICTION)

    docs = manuscript_docs(args.rs_hook)
    if sum(len(line) for line in docs["five pages"].lines) != FIVE_WORDS:
        raise ValueError(f"the five pages have {sum(len(line) for line in docs['five pages'].lines)} words, FIVE_WORDS says {FIVE_WORDS}")

    cuts = {name: cu.segment(cu.Text(name, doc.lines)) for name, doc in docs.items()}
    controls = check_machines(docs, cuts, rng, args.draws)
    band = read_band(args.band) if args.band else {}

    print("\n" + "=" * 110 + "\nMANUSCRIPT")
    results = {}
    for name in ("five pages", "hand 1", "hand 2", "hand 3"):
        results[name] = measure(docs[name], cuts[name], args.draws, rng)
        report_full(name, docs[name], results[name])
        for half, sub in halves(docs[name]).items():
            results[f"{name}, {half}"] = measure(sub, cuts[name], args.draws, rng)
            report_full(f"{name}, {half}", sub, results[f"{name}, {half}"])
    for page in cu.PAGES:
        sub = docs["five pages"].restricted({page}, f"page {page}")
        results[f"page {page}"] = measure(sub, cuts["five pages"], args.draws, rng)
        report_full(f"page {page}", sub, results[f"page {page}"])

    print("\n" + "=" * 110 + "\nBAND OF LANGUAGES")
    report_band(band)

    print("\n" + "=" * 110 + "\nPLACING THE MANUSCRIPT")
    place_manuscript(results, controls, band)

    print("\n" + "=" * 110 + "\nEXTRA CHECKS AFTER THE REVIEW (B with the state from the seam, hybrid of A-ext seam and a B core)")
    print(EXTRA_PREDICTION)
    made = extra_checks(docs, cuts, results, controls, band, rng, args.draws)

    print("\n" + "=" * 110 + "\nHYBRID WITH THE END FROM THE CORE (A-ext seam phi 0.5 / 0.25 for the start, A-int's end, core turned per word)")
    print(CORE_END_PREDICTION)
    core_end_checks(docs, cuts, results, controls, made, rng, args.draws)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", nargs="?", default="run", choices=("run", "band"))
    parser.add_argument("--rs-hook", action="store_true", help="read a bare r or s as either (canon rule 6)")
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--band", nargs="*", default=[], help="outputs of the band parts to merge")
    parser.add_argument("--part", type=int, default=0)
    parser.add_argument("--parts", type=int, default=1)
    parser.add_argument("--slice", default=":", help="a:b, only these texts of the part (for splitting a part further)")
    parser.add_argument("--status", action="store_true", help="report the progress of a pool job to the store")
    return parser.parse_args()


def manuscript_docs(rs_hook: bool) -> dict[str, Doc]:
    out = {"five pages": doc_of_tokens("five pages", corpus.paragraph_tokens(pages=frozenset(cu.PAGES)), rs_hook)}
    for hand in cu.HANDS:
        out[f"hand {hand}"] = doc_of_tokens(f"hand {hand}", corpus.paragraph_tokens(hands=hand), rs_hook)
    return out


def doc_of_tokens(name: str, paragraphs: list[list[list[corpus.Token]]], rs_hook: bool) -> Doc:
    lines, meta = [], []
    on_page = Counter()
    for paragraph in paragraphs:
        first = True
        for line in paragraph:
            words = [cu.word_key(w, rs_hook) for token in line for w in corpus.words_of(token, cu.STACK)]
            if not words:
                continue

            page = line[0].page
            lines.append(words)
            meta.append(LineMeta(page, on_page[page], first))
            on_page[page] += 1
            first = False
    return Doc(name, lines, meta)


def halves(doc: Doc) -> dict[str, Doc]:
    pages = list(dict.fromkeys(m.page for m in doc.meta))
    return {"half 1": doc.restricted(set(pages[0::2]), f"{doc.name}, half 1"), "half 2": doc.restricted(set(pages[1::2]), f"{doc.name}, half 2")}


def check_machines(docs: dict[str, Doc], cuts: dict[str, cu.Segmentation], rng: random.Random, draws: int) -> dict[str, dict]:
    """The check machines in the shape of hand 2 and of the five pages, measured with the same code."""
    print("\n" + "=" * 110 + "\nCHECKS: machines of f57v with a known frame (shape of hand 2 / of the five pages)")
    wheel = cu.f57v_wheel()
    plaintext = cu.latin_letters()
    hand2 = docs["hand 2"]
    frames = frame_inventories(hand2, cuts["hand 2"])
    print("  frame inventory of the machines (hand 2's cut, n >= 2): starts " + " ".join(f"{cu.show(p)}" for p in frames["start"][0]) + ";  ends " + " ".join(f"{cu.show(p)}" for p in frames["end"][0]))
    foreign = [cu.readings_of(word)[0] for line in hand2.lines for word in line]
    out: dict[str, dict] = {}
    for shape_name, shape in (("hand 2", hand2), ("five pages", docs["five pages"])):
        machines: list[tuple[str, str | None, float | None]] = [("B", None, None), ("A-int", None, 1.0)]
        machines += [("A-ext", driver, phi) for driver in RULE_DRIVERS for phi in PHIS]
        for kind, driver, phi in machines:
            name = f"{kind}{' ' + driver if driver else ''}{f' phi {phi:g}' if kind == 'A-ext' else ''} [{shape_name}]"
            doc = machine_doc(name, kind, driver, phi, shape, frames, plaintext, wheel, foreign, rng)
            cut = cu.segment(cu.Text(name, doc.lines))
            result = measure(doc, cut, draws, rng)
            out[name] = result
            report_machine(name, driver, result)
            if shape_name == "five pages" and kind in ("B", "A-int") or (shape_name == "five pages" and phi == 1.0 and driver == "seam unit"):
                for page in cu.PAGES:
                    sub = doc.restricted({page}, f"{name}, page {page}")
                    out[f"{name}, page {page}"] = measure(sub, cut, draws, rng)
                report_pages_compact(name, {page: out[f"{name}, page {page}"] for page in cu.PAGES}, driver or "seam unit")
    report_checks(out)
    return out


def report_checks(out: dict[str, dict[str, Stat]]) -> None:
    """
    Did the checks come out as they must: A-ext at phi 1 explains its own slot over its null (z > 5) in some
    definition, B has no driver of the line over its null (z < 3 everywhere), A-int has more MI between the core
    and a frame slot than B (units definitions).
    """
    print("\n##### did the checks pass?")
    for shape in ("hand 2", "five pages"):
        cells = []
        for driver in RULE_DRIVERS:
            best = max(out[f"A-ext {driver} phi 1 [{shape}]"][f"pred|{d}|{t}|{driver}"].z for d in DEFINITIONS for t in RULE_SLOTS[driver])
            cells.append(f"{driver} {'pass' if best > 5 else 'FAIL'} (z {best:+.1f})")
        print(f"  A-ext phi 1 [{shape}]: " + ";  ".join(cells))
        worst = max((out[f"B [{shape}]"][f"pred|{d}|{t}|{driver}"].z, f"{d} {t} {driver}") for d in DEFINITIONS for t in TARGETS for driver in RULE_DRIVERS)
        print(f"  B [{shape}]: {'pass' if worst[0] < 3 else 'FAIL'} (highest driver z {worst[0]:+.1f}, {worst[1]})")
        a_int = {f"{d} {pair}": (out[f"A-int [{shape}]"][f"mi|{d}|{pair}"].value, out[f"B [{shape}]"][f"mi|{d}|{pair}"].value) for d in ("units1", "units2") for pair in ("start-core", "core-end")}
        print(f"  A-int [{shape}]: {'pass' if all(a > b for a, b in a_int.values()) else 'FAIL'} (" + ";  ".join(f"{k} {a:.3f} vs B {b:.3f}" for k, (a, b) in a_int.items()) + ")")


def frame_inventories(doc: Doc, cut: cu.Segmentation) -> dict[str, tuple[list[Units], list[float]]]:
    starts, ends = Counter(), Counter()
    for line in doc.lines:
        for key in line:
            pieces = cut.best[key][1]
            if len(pieces) >= 2:
                starts[pieces[0]] += 1
                ends[pieces[-1]] += 1
    return {slot: tuple(map(list, zip(*counts.most_common(FRAME_KINDS)))) for slot, counts in (("start", starts), ("end", ends))}


def machine_doc(name: str, kind: str, driver: str | None, phi: float | None, shape: Doc, frames: dict, plaintext: list[str], wheel: cu.Wheel, foreign: list[Units], rng: random.Random) -> Doc:
    """
    A text of a check machine in the lines, pages and paragraphs of the shape: B (a turn per word, no frame),
    A-int (frame looked up from the core) or A-ext (frame from the driver's value in a share phi of the words).
    """
    letters = [c for word in plaintext for c in word]
    alphabet = sorted(set(letters))
    write = cu.machine_writer("walk", wheel, alphabet, rng)
    unit_pool = [u for units, _, _ in wheel.items() for u in units]
    tables: dict[str, dict] = {"start": {}, "end": {}}
    seam_turns: dict[str, int] = {}
    at = rng.randrange(len(letters) // 2)

    def frame_piece(slot: str, value) -> Units:
        pieces, weights = frames[slot]
        if value is None:
            return rng.choices(pieces, weights)[0]
        if value not in tables[slot]:
            tables[slot][value] = rng.choices(pieces, weights)[0]
        return tables[slot][value]

    def scribe(piece: Units, wrong) -> Units:
        roll = rng.random()
        if roll < ERRORS / 3:
            return ()
        if roll < 2 * ERRORS / 3:
            return wrong()
        if roll < ERRORS:
            k = rng.randrange(len(piece))
            return piece[:k] + (rng.choice(unit_pool),) + piece[k + 1 :]
        return piece

    lines, metas = [], []
    for line_words, meta in zip(shape.lines, shape.meta):
        turn = rng.randrange(17)
        line: list[Key] = []
        previous: Written | None = None
        for i in range(len(line_words)):
            if kind in ("B", "hybrid", "hybrid-int"):
                turn = rng.randrange(17)
            elif kind == "B-seam" and previous is not None:
                if previous.units[-1] not in seam_turns:
                    seam_turns[previous.units[-1]] = rng.randrange(17)
                turn = seam_turns[previous.units[-1]]
            count = draw(B_LETTERS if kind in WITHOUT_FRAME else CORE_LETTERS, rng)
            core: list[Units] = []
            clean: list[Units] = []
            for _ in range(count):
                letter = letters[at % len(letters)]
                at += 1
                piece = write(letter, turn)
                clean.append(piece)
                core.append(scribe(piece, lambda: write(rng.choice(alphabet), turn)))
                if kind not in WITHOUT_FRAME and rng.random() < FOREIGN:
                    source = rng.choice(foreign)
                    k = rng.randrange(max(1, len(source) - len(piece) + 1))
                    core.append(source[k : k + len(piece)])
            start = end = ()
            if kind == "A-int":
                start = frame_piece("start", clean[0][0])
                end = frame_piece("end", clean[-1][-1])
            elif kind in ("A-ext", "hybrid", "hybrid-int"):
                value = rule_value(driver, previous, i, len(line_words), meta) if rng.random() < phi else None
                start = frame_piece("start", None if driver == "prev first" else value)
                end = frame_piece("end", clean[-1][-1] if kind == "hybrid-int" else value if driver in ("prev first",) + LINE_RULES else None)
            pieces = [start] if start else []
            pieces += core
            pieces += [end] if end else []
            if kind not in WITHOUT_FRAME:
                pieces = [scribe(pieces[0], lambda: frame_piece("start", None))] + pieces[1:-1] + [scribe(pieces[-1], lambda: frame_piece("end", None))]
            units = tuple(u for p in pieces for u in p)
            if not units:
                continue

            line.append(tuple(((u,),) for u in units))
            previous = Written(units, start or units[:1], end or units[-1:])
        if line:
            lines.append(line)
            metas.append(meta)
    return Doc(name, lines, metas)


def draw(distribution: dict[int, float], rng: random.Random) -> int:
    return rng.choices(list(distribution), list(distribution.values()))[0]


def rule_value(driver: str, previous: Written | None, i: int, length: int, meta: LineMeta):
    """The value of the driver a rule of A-ext picks the frame by, as the scribe knows it while writing."""
    if driver == "seam unit":
        return previous.units[-1] if previous else "<"
    if driver == "seam piece":
        return previous.end if previous else "<"
    if driver == "prev first":
        return previous.start if previous else "<"
    if driver == "prev word":
        return previous.units if previous else "<"
    if driver == "word index":
        return (min(i, INDEX_CAP), i == length - 1)
    if driver == "line index":
        return min(meta.line, LINE_CAP)
    if driver == "paragraph":
        return "P0" if meta.paragraph_first and i == 0 else "P" if meta.paragraph_first else "-"
    raise ValueError(f"no rule for the driver {driver}")


def measure(doc: Doc, cut: cu.Segmentation, draws: int, rng: random.Random) -> dict[str, Stat]:
    """(1) the excess MI between the slots and (2) the share of the frame each driver explains, against nulls."""
    words = [[word_of(cut, key) for key in line] for line in doc.lines]
    top = {w.units for w, _ in Counter(w for line in words for w in line).most_common(TOP_WORDS)}
    out: dict[str, Stat] = {"words": Stat(sum(len(line) for line in words), 0.0, 0.0)}
    nrng = np.random.default_rng(rng.randrange(2**32))

    flat = [w for line in words for w in line]
    for definition in DEFINITIONS:
        labels = [slots(w, definition)[0] for w in flat]
        for a, b in PAIRS:
            ia, ib = ("start", "core", "end").index(a), ("start", "core", "end").index(b)
            kept = [(lab[ia], lab[ib]) for lab in labels if lab[ia] is not None and lab[ib] is not None]
            out[f"mi|{definition}|{a}-{b}"] = excess_mi(kept, draws, nrng)

    table = TokenTable.of(words, doc.meta, top)
    test = table.line % 2 == 1
    order = np.arange(len(table.line))
    real = gains(table, order, table.line_on_page, table.paragraph_first, test, DRIVERS)
    by_null = {kind: tuple(d for d in DRIVERS if NULL_OF[d] == kind) for kind in ("inline", "lines", "labels")}
    nulls: dict[str, list[dict[str, tuple[float, float]]]] = {"inline": [], "lines": [], "labels": []}
    for _ in range(draws):
        nulls["inline"].append(gains(table, table.shuffled_in_lines(nrng), table.line_on_page, table.paragraph_first, test, by_null["inline"]))
        on_page, first = table.shuffled_lines(nrng)
        nulls["lines"].append(gains(table, order, on_page, first, test, by_null["lines"]))
        nulls["labels"].append(gains(table, order, table.line_on_page, table.paragraph_first, test, by_null["labels"], permute=nrng))
    for key, (bits, gain) in real.items():
        driver = key.split("|")[2]
        values = np.array([null[key][1] for null in nulls[NULL_OF[driver]]])
        excess = gain - values.mean()
        out[f"pred|{key}"] = Stat(excess / bits, excess / (values.std() or 1e-9), gain)
    return out


def word_of(cut: cu.Segmentation, key: Key) -> Word:
    units, pieces, _ = cut.best[key]
    return Word(units, tuple(pieces))


def slots(word: Word, definition: str) -> tuple[tuple, tuple]:
    """
    The (start, core, end) of a word for the MI (None where the slot is not measured) and the (start, end)
    targets of the prediction.
    """
    if definition == "pieces":
        pieces = word.pieces
        if len(pieces) == 1:
            whole = ("whole",) + pieces[0]
            return (None, None, None), (whole, whole)
        core = tuple(u for p in pieces[1:-1] for u in p) if len(pieces) >= 3 else None
        return (pieces[0], core, pieces[-1]), (pieces[0], pieces[-1])

    k = int(definition[-1])
    units = word.units
    a = min(k, len(units))
    b = max(a, len(units) - k)
    return (units[:a], units[a:b], units[b:]), (units[:a], units[b:])


def excess_mi(pairs: list[tuple], draws: int, nrng: np.random.Generator) -> Stat:
    if len(pairs) < 20:
        return Stat(math.nan, math.nan, math.nan)

    x = encode([p[0] for p in pairs])
    y = encode([p[1] for p in pairs])
    observed, hx, hy = mi_bits(x, y)
    values = np.array([mi_bits(x, nrng.permutation(y))[0] for _ in range(draws)])
    excess = observed - values.mean()
    return Stat(excess / max(min(hx, hy), 1e-9), excess / (values.std() or 1e-9), excess)


def encode(labels: list) -> np.ndarray:
    index: dict = {}
    return np.array([index.setdefault(label, len(index)) for label in labels], dtype=np.int64)


def mi_bits(x: np.ndarray, y: np.ndarray) -> tuple[float, float, float]:
    """Plug-in MI with the Miller-Madow correction, and the plug-in entropies of both sides, in bits."""
    n = len(x)
    cx = np.bincount(x)
    cy = np.bincount(y)
    cxy = np.unique(x * (int(y.max()) + 1) + y, return_counts=True)[1]
    cx, cy = cx[cx > 0], cy[cy > 0]
    hx, hy, hxy = entropy(cx, n), entropy(cy, n), entropy(cxy, n)
    correction = ((len(cx) - 1) + (len(cy) - 1) - (len(cxy) - 1)) / (2 * n * math.log(2))
    return hx + hy - hxy + correction, hx, hy


def entropy(counts: np.ndarray, n: int) -> float:
    p = counts / n
    return float(-(p * np.log2(p)).sum())


def gains(table: TokenTable, order: np.ndarray, on_page: np.ndarray, first: np.ndarray, test: np.ndarray, only: tuple[str, ...], permute: np.random.Generator | None = None) -> dict[str, tuple[float, float]]:
    """
    Held-out bits of every target and the bits per word each driver saves, key definition|target|driver, with
    the words of the text in the given order (slot s of the text holds the word order[s]) and the given places
    of the lines.
    """
    drivers = table.drivers(order, on_page, first, only)
    if permute is not None:
        drivers = {driver: permute.permutation(values) for driver, values in drivers.items()}
    out = {}
    for key, codes in table.targets.items():
        t = codes[order]
        for driver, d in drivers.items():
            out[f"{key}|{driver}"] = heldout_gain(t, d, test)
    return out


def heldout_gain(t: np.ndarray, d: np.ndarray, test: np.ndarray) -> tuple[float, float]:
    """
    The held-out bits per word of the unconditional add-ALPHA model of the target and how many of them the driver
    saves (conditional counts pulled to the unconditional model with weight BETA).
    """
    train = ~test
    v = int(t.max()) + 1
    ct = np.bincount(t[train], minlength=v).astype(float)
    p_plain = (ct + ALPHA) / (ct.sum() + ALPHA * v)
    keys, counts = np.unique(d[train] * v + t[train], return_counts=True)
    cd = np.bincount(d[train], minlength=int(d.max()) + 1).astype(float)
    tt, dt = t[test], d[test]
    probe = dt * v + tt
    at = np.searchsorted(keys, probe).clip(0, max(len(keys) - 1, 0))
    joint = np.where(keys[at] == probe, counts[at], 0) if len(keys) else np.zeros(len(probe))
    p_cond = (joint + BETA * p_plain[tt]) / (cd[dt] + BETA)
    plain = float(-np.log2(p_plain[tt]).mean())
    return plain, plain - float(-np.log2(p_cond).mean())


def report_full(name: str, doc: Doc, result: dict[str, Stat]) -> None:
    print(f"\n##### {name}: {result['words'].value:.0f} words, {len(doc.lines)} lines, {len(set(m.page for m in doc.meta))} pages")
    for definition in DEFINITIONS:
        print(f"  MI {definition:<7} " + ";  ".join(f"{a}-{b} {cell(result[f'mi|{definition}|{a}-{b}'])}" for a, b in PAIRS))
    print("  share of the frame explained over its null, value (z):")
    print(f"  {'driver':<14}" + "".join(f"{d + ' ' + t:>16}" for d in DEFINITIONS for t in TARGETS))
    for driver in DRIVERS:
        print(f"  {driver:<14}" + "".join(f"{cell(result[f'pred|{d}|{t}|{driver}']):>16}" for d in DEFINITIONS for t in TARGETS))


def report_machine(name: str, driver: str | None, result: dict[str, Stat]) -> None:
    mi = "  ".join(f"{d} {cell(result[f'mi|{d}|start-end'])}" for d in DEFINITIONS)
    shown = driver or "seam unit"
    pred = "  ".join(f"{d} {t} {cell(result[f'pred|{d}|{t}|{shown}'])}" for d in DEFINITIONS for t in TARGETS)
    print(f"  {name:<44} MI s-e {mi}\n  {'':<44} by {shown}: {pred}")


def report_pages_compact(name: str, pages: dict[str, dict[str, Stat]], driver: str) -> None:
    for page, result in pages.items():
        print(f"    {page:<6} {result['words'].value:>4.0f} words  MI s-e units2 {cell(result['mi|units2|start-end'])}  by {driver}: units1 start {cell(result[f'pred|units1|start|{driver}'])}  units2 end {cell(result[f'pred|units2|end|{driver}'])}")


def cell(stat: Stat) -> str:
    if math.isnan(stat.value):
        return "-"
    return f"{stat.value:.3f}({stat.z:+.1f})"


def run_band_part(part: int, parts: int, cut: str, status: bool) -> None:
    """One part of the band: every parts-th text of data/period (the slice a:b of them), one line BAND per text."""
    first, last = (int(x) if x else None for x in cut.split(":"))
    files = sorted(PERIOD.glob("*.txt"))[part::parts][first:last]
    rng = random.Random(SEED + part)
    name = Path(__file__).stem
    started = time.time()
    print(f"band part {part} of {parts}, slice {cut}: {len(files)} texts; fields: {json.dumps(band_fields())}")
    for n, path in enumerate(files):
        words = read_words(path, HAND_WORDS)
        if len(words) < FIVE_WORDS:
            print(f"SKIP\t{path.stem}\t{len(words)}")
            continue

        row = {size: [round(1000 * v) if not math.isnan(v) else None for v in values] for size, values in band_text(words, rng).items()}
        print(f"BAND\t{path.stem}\t{len(words)}\t{json.dumps(row, separators=(',', ':'))}", flush=True)
        if status:
            put_status(name, n + 1, len(files), path.stem, started)
    if status:
        put_status(name, len(files), len(files), "done", started, force=True)


def read_words(path: Path, limit: int) -> list[str]:
    out = []
    with open(path, errors="ignore") as handle:
        for line in handle:
            text = unicodedata.normalize("NFKD", line.lower())
            text = "".join(c for c in text if not unicodedata.combining(c))
            out += WORD.findall(text)
            if len(out) >= limit:
                return out[:limit]
    return out


def band_text(words: list[str], rng: random.Random) -> dict[str, list[float]]:
    """The measures of one period text at the three sizes (five and page: medians over the windows)."""
    out = {}
    if len(words) >= HAND_WORDS:
        doc = letters_doc(words)
        out["hand"] = flatten(measure(doc, cu.segment(cu.Text("band", doc.lines)), BAND_DRAWS, rng))
    fives, pages = [], []
    for start in WINDOW_STARTS:
        if start + FIVE_WORDS > len(words):
            continue

        doc = letters_doc(words[start : start + FIVE_WORDS])
        cut = cu.segment(cu.Text("band", doc.lines))
        fives.append(flatten(measure(doc, cut, BAND_DRAWS, rng)))
        page = letters_doc(words[start : start + PAGE_WORDS])
        pages.append(flatten(measure(page, cut, BAND_DRAWS, rng)))
    out["five"] = list(np.nanmedian(np.array(fives, dtype=float), axis=0))
    out["page"] = list(np.nanmedian(np.array(pages, dtype=float), axis=0))
    return out


def letters_doc(words: list[str]) -> Doc:
    keys = [tuple(((c,),) for c in word) for word in words]
    lines = [keys[i : i + LINE_WORDS] for i in range(0, len(keys), LINE_WORDS)]
    meta = [LineMeta(f"p{n // PAGE_LINES}", n % PAGE_LINES, n % PAGE_LINES == 0) for n in range(len(lines))]
    return Doc("band", lines, meta)


def band_fields() -> list[str]:
    return [f"mi|{d}|{a}-{b}" for d in DEFINITIONS for a, b in PAIRS] + [f"pred|{d}|{t}|{driver}" for d in DEFINITIONS for t in TARGETS for driver in DRIVERS]


def flatten(result: dict[str, Stat]) -> list[float]:
    return [result[key].value for key in band_fields()]


def put_status(name: str, done: int, total: int, what: str, started: float, force: bool = False) -> None:
    import lamac

    elapsed = time.time() - started
    left = f"{(total - done) * elapsed / done / 60:.0f} min" if done else "?"
    head = f"{name} @{lamac.machine_name()}  part {done}/{total} {what}  {100 * done / max(total, 1):.0f}%  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    lamac.put_status(name, head + "\n", STATUS_DIR, force=force)


def read_band(paths: list[str]) -> dict[str, dict[str, list[float | None]]]:
    """The BAND lines of the parts: text -> size -> values in the order of band_fields (thousandths back to units)."""
    out = {}
    for path in paths:
        for line in Path(path).read_text().splitlines():
            if not line.startswith("BAND\t"):
                continue

            _, stem, _, row = line.split("\t")
            out[stem] = {size: [None if v is None else v / 1000 for v in values] for size, values in json.loads(row).items()}
    return out


def report_band(band: dict[str, dict]) -> None:
    if not band:
        print("  no band given (run the band parts and pass them with --band)")
        return

    fields = band_fields()
    latin = [stem for stem in band if stem.startswith("latin")]
    print(f"  {len(band)} texts, {len(latin)} of them latin_*; cells: median [min, max] of all texts / band of latin_* [min, max] / Platearius")
    for size in SIZES:
        have = [stem for stem in band if size in band[stem]]
        print(f"\n  ##### size {size}: {len(have)} texts")
        for k, key in enumerate(fields):
            if key.startswith("pred") and key.split("|")[3] not in ("seam unit", "seam piece", "word index", "line index", "length"):
                continue

            values = band_column(band, have, size, k)
            lat = band_column(band, [s for s in have if s.startswith("latin")], size, k)
            point = band[LATIN_POINT][size][k] if LATIN_POINT in band and size in band[LATIN_POINT] else None
            print(f"    {key:<34} {span(values)}   latin {span(lat)}   Platearius {'-' if point is None else f'{point:.3f}'}")


def band_column(band: dict, stems: list[str], size: str, k: int) -> np.ndarray:
    return np.array([band[s][size][k] for s in stems if band[s][size][k] is not None], dtype=float)


def span(values: np.ndarray) -> str:
    if not len(values):
        return "-"
    return f"{np.median(values):.3f} [{values.min():.3f}, {values.max():.3f}]"


def place_manuscript(results: dict[str, dict[str, Stat]], controls: dict[str, dict[str, Stat]], band: dict) -> None:
    """
    Every measure of the manuscript placed against the checks of its size and the band: the order of the values,
    and for each driver of the line whether the manuscript reaches A-ext at phi 0.25 of that driver.
    """
    fields = band_fields()
    for name, shape, size in (("five pages", "five pages", "five"), ("hand 1", "hand 2", "hand"), ("hand 2", "hand 2", "hand"), ("hand 3", "hand 2", "hand")):
        result = results[name]
        print(f"\n##### {name} (checks in the shape of {shape}, band at size {size})")
        for definition, (a, b) in ((d, pair) for d in DEFINITIONS for pair in PAIRS):
            key = f"mi|{definition}|{a}-{b}"
            row = {"manuscript": result[key].value, "B": controls[f"B [{shape}]"][key].value, "A-int": controls[f"A-int [{shape}]"][key].value, "A-ext seam unit phi 1": controls[f"A-ext seam unit phi 1 [{shape}]"][key].value}
            row.update(band_points(band, size, fields.index(key)))
            print(f"  MI {a + '-' + b:<10} {definition:<7}: " + " < ".join(f"{label} {value:.3f}" for label, value in sorted(row.items(), key=lambda kv: kv[1]) if not math.isnan(value)))
        excluded, above, inside = [], [], []
        for driver in RULE_DRIVERS:
            cells = []
            reached = beyond = False
            for definition in DEFINITIONS:
                for target in RULE_SLOTS[driver]:
                    key = f"pred|{definition}|{target}|{driver}"
                    value = result[key].value
                    doses = {phi: controls[f"A-ext {driver} phi {phi:g} [{shape}]"][key].value for phi in PHIS}
                    halves_z = [results[f"{name}, half {h}"][key].z for h in (1, 2)]
                    level = next((f">= phi {phi:g}" for phi in PHIS if value >= doses[phi]), "< phi 0.25")
                    top = band_points(band, size, fields.index(key)).get("band max", math.nan)
                    if level != "< phi 0.25" and min(halves_z) > 2:
                        reached = True
                        beyond = beyond or not value <= top
                    cells.append(f"{definition} {target} {value:.3f} [{level}, phi.25 {doses[0.25]:.3f}{'' if math.isnan(top) else f', band max {top:.3f}'}, halves z {halves_z[0]:+.1f}/{halves_z[1]:+.1f}]")
            (above if reached and beyond else inside if reached else excluded).append(driver)
            print(f"  {driver:<12} " + ";  ".join(cells))
        print(f"  => A no for the drivers: {', '.join(excluded) or 'none'} (a frame by rule in 25 % of the words or more would show, both halves);  reaches A-ext phi 0.25 and above the band of languages: {', '.join(above) or 'none'};  reaches it but inside the band: {', '.join(inside) or 'none'};  not measured as a rule: every other driver")
        for driver in ("length", "seam x index"):
            key = f"pred|units2|start|{driver}"
            print(f"  {driver:<12} units2 start {result[key].value:.3f} (z {result[key].z:+.1f}); B {controls[f'B [{shape}]'][key].value:.3f}; band {band_points(band, size, fields.index(key))}")


def extra_checks(docs: dict[str, Doc], cuts: dict[str, cu.Segmentation], results: dict[str, dict[str, Stat]], controls: dict[str, dict[str, Stat]], band: dict, rng: random.Random, draws: int) -> dict[str, dict[str, Stat]]:
    """
    (a) B-seam: a turn per word read off a fixed table of the last unit of the word before (the line's turn for
    its first word), 2 to 5 letters, no frame. (b) hybrid: A-ext seam unit phi 0.5 with the core turned per word.
    Both against the manuscript on the two axes, the seam and the MI, next to B and A-ext seam, size for size; and
    the share of the band's texts whose seam reaches the manuscript's.
    """
    wheel = cu.f57v_wheel()
    plaintext = cu.latin_letters()
    hand2 = docs["hand 2"]
    frames = frame_inventories(hand2, cuts["hand 2"])
    foreign = [cu.readings_of(word)[0] for line in hand2.lines for word in line]
    made = {}
    for shape_name, shape in (("hand 2", hand2), ("five pages", docs["five pages"])):
        for kind, driver, phi in (("B-seam", None, None), ("hybrid", "seam unit", 0.5)):
            name = f"{kind} [{shape_name}]"
            doc = machine_doc(name, kind, driver, phi, shape, frames, plaintext, wheel, foreign, rng)
            made[name] = measure(doc, cu.segment(cu.Text(name, doc.lines)), draws, rng)
            report_machine(name, "seam unit", made[name])

    keys = [f"pred|{d}|start|seam unit" for d in DEFINITIONS] + [f"mi|{d}|start-end" for d in DEFINITIONS] + ["mi|units2|core-end"]
    for name, shape in (("five pages", "five pages"), ("hand 1", "hand 2"), ("hand 2", "hand 2"), ("hand 3", "hand 2")):
        print(f"\n##### {name} on the two axes (checks in the shape of {shape}); seam = share of the start explained by the seam unit")
        rows = {"manuscript": results[name], "B": controls[f"B [{shape}]"], "B-seam": made[f"B-seam [{shape}]"], "hybrid": made[f"hybrid [{shape}]"]}
        rows.update({f"A-ext seam phi {phi:g}": controls[f"A-ext seam unit phi {phi:g} [{shape}]"] for phi in PHIS})
        labels = [k.replace("pred|", "seam ").replace("|start|seam unit", "").replace("mi|", "MI ").replace("start-end", "s-e").replace("core-end", "c-e").replace("|", " ") for k in keys]
        print(f"  {'':<20}" + "".join(f"{label:>16}" for label in labels))
        for label, result in rows.items():
            print(f"  {label:<20}" + "".join(f"{result[k].value:>16.3f}" for k in keys))

    if not band:
        return made
    fields = band_fields()
    print("\n##### the band's texts whose seam reaches the manuscript's (start explained by the seam unit, size hand / five)")
    for name, size in (("five pages", "five"), ("hand 1", "hand"), ("hand 2", "hand"), ("hand 3", "hand")):
        for definition in DEFINITIONS:
            k = fields.index(f"pred|{definition}|start|seam unit")
            value = results[name][f"pred|{definition}|start|seam unit"].value
            have = [(band[s][size][k], s) for s in band if size in band[s] and band[s][size][k] is not None]
            reach = sorted((v, s) for v, s in have if v >= value)
            latin = [v for v, s in have if s.startswith("latin")]
            print(f"  {name:<10} {definition:<7} {value:.3f}: {len(reach)} of {len(have)} texts ({len(reach) / len(have):.1%}) reach it, Latin max {max(latin):.3f};  " + ", ".join(f"{s} {v:.3f}" for v, s in reach[::-1][:8]))
    return made


def core_end_checks(docs: dict[str, Doc], cuts: dict[str, cu.Segmentation], results: dict[str, dict[str, Stat]], controls: dict[str, dict[str, Stat]], made: dict[str, dict[str, Stat]], rng: random.Random, draws: int) -> None:
    """
    The hybrid with the end from the core: the start from the seam unit by A-ext's table in a share phi of the
    words, the end looked up from the core's last unit as in A-int, the core turned per word; against the
    manuscript on the seam and the MI, next to the earlier controls, size for size.
    """
    b_seam, b = made["B-seam [hand 2]"]["mi|units2|start-end"].value, controls["B [hand 2]"]["mi|units2|start-end"].value
    met = 0.11 <= b_seam <= 0.13
    print(f"  outcome of voynich-24's prediction (a) for the MI: B-seam units2 start-end {b_seam:.3f} against B {b:.3f}, predicted 0.11 to 0.13: {'met' if met else 'NOT met'}")
    wheel = cu.f57v_wheel()
    plaintext = cu.latin_letters()
    hand2 = docs["hand 2"]
    frames = frame_inventories(hand2, cuts["hand 2"])
    foreign = [cu.readings_of(word)[0] for line in hand2.lines for word in line]
    for shape_name, shape in (("hand 2", hand2), ("five pages", docs["five pages"])):
        for phi in (0.5, 0.25):
            name = f"hybrid-int phi {phi:g} [{shape_name}]"
            doc = machine_doc(name, "hybrid-int", "seam unit", phi, shape, frames, plaintext, wheel, foreign, rng)
            made[name] = measure(doc, cu.segment(cu.Text(name, doc.lines)), draws, rng)
            report_machine(name, "seam unit", made[name])

    keys = [f"pred|{d}|start|seam unit" for d in DEFINITIONS] + [f"mi|{d}|start-end" for d in DEFINITIONS] + [f"mi|{d}|start-core" for d in ("units1", "units2")] + [f"mi|{d}|core-end" for d in ("units1", "units2")]
    for name, shape in (("five pages", "five pages"), ("hand 1", "hand 2"), ("hand 2", "hand 2"), ("hand 3", "hand 2")):
        print(f"\n##### {name} on the axes (checks in the shape of {shape}); seam = share of the start explained by the seam unit")
        rows = {"manuscript": results[name], "B": controls[f"B [{shape}]"], "A-int": controls[f"A-int [{shape}]"], "B-seam": made[f"B-seam [{shape}]"], "hybrid": made[f"hybrid [{shape}]"]}
        rows.update({f"hybrid-int phi {phi:g}": made[f"hybrid-int phi {phi:g} [{shape}]"] for phi in (0.5, 0.25)})
        labels = [k.replace("pred|", "seam ").replace("|start|seam unit", "").replace("mi|", "MI ").replace("start-end", "s-e").replace("start-core", "s-c").replace("core-end", "c-e").replace("|", " ") for k in keys]
        print(f"  {'':<20}" + "".join(f"{label:>16}" for label in labels))
        for label, result in rows.items():
            print(f"  {label:<20}" + "".join(f"{result[k].value:>16.3f}" for k in keys))


def band_points(band: dict, size: str, k: int) -> dict[str, float]:
    if not band:
        return {}
    stems = [s for s in band if size in band[s]]
    values = band_column(band, stems, size, k)
    lat = band_column(band, [s for s in stems if s.startswith("latin")], size, k)
    out = {"band median": float(np.median(values)), "band max": float(values.max()), "band min": float(values.min())}
    if len(lat):
        out["latin max"] = float(lat.max())
    if LATIN_POINT in band and size in band[LATIN_POINT] and band[LATIN_POINT][size][k] is not None:
        out["Platearius"] = band[LATIN_POINT][size][k]
    return out


class TokenTable:
    """
    The words of a text in reading order as codes: the targets, what the next word's drivers read off a word,
    and the places of the lines; drivers of any order of the words inside their lines come out vectorised.
    """

    def __init__(self, line: np.ndarray, pos: np.ndarray, last: np.ndarray, targets: dict[str, np.ndarray], parts: dict[str, np.ndarray], line_on_page: np.ndarray, paragraph_first: np.ndarray, page: np.ndarray):
        self.line, self.pos, self.last = line, pos, last
        self.targets, self.parts = targets, parts
        self.line_on_page, self.paragraph_first, self.page = line_on_page, paragraph_first, page

    @classmethod
    def of(cls, words: list[list[Word]], meta: list[LineMeta], top: set) -> TokenTable:
        flat = [w for line in words for w in line]
        line = np.array([n for n, ws in enumerate(words) for _ in ws], dtype=np.int64)
        pos = np.array([i for ws in words for i in range(len(ws))], dtype=np.int64)
        last = np.array([i == len(ws) - 1 for ws in words for i in range(len(ws))])
        targets = {}
        for definition in DEFINITIONS:
            pairs = [slots(w, definition)[1] for w in flat]
            targets[f"{definition}|start"] = encode([p[0] for p in pairs])
            targets[f"{definition}|end"] = encode([p[1] for p in pairs])
        parts = {
            "last unit": encode([w.units[-1] for w in flat]),
            "last piece": encode([w.pieces[-1] for w in flat]),
            "first piece": encode([w.pieces[0] for w in flat]),
            "word": encode([w.units if w.units in top else "rare" for w in flat]),
            "length": np.array([min(len(w.units), LENGTH_CAP) for w in flat], dtype=np.int64),
        }
        on_page = np.array([min(m.line, LINE_CAP) for m in meta], dtype=np.int64)
        first = np.array([m.paragraph_first for m in meta])
        page = encode([m.page for m in meta])
        return cls(line, pos, last, targets, parts, on_page, first, page)

    def drivers(self, order: np.ndarray, on_page: np.ndarray, first: np.ndarray, only: tuple[str, ...]) -> dict[str, np.ndarray]:
        starts = self.pos == 0
        prev = np.roll(order, 1)

        def before(part: str) -> np.ndarray:
            codes = self.parts[part]
            return np.where(starts, codes.max() + 1, codes[prev])

        index = np.minimum(self.pos, INDEX_CAP)
        out = {}
        for driver in only:
            if driver == "seam unit":
                out[driver] = before("last unit")
            elif driver == "seam piece":
                out[driver] = before("last piece")
            elif driver == "prev first":
                out[driver] = before("first piece")
            elif driver == "prev word":
                out[driver] = before("word")
            elif driver == "word index":
                out[driver] = index * 2 + self.last
            elif driver == "line index":
                out[driver] = on_page[self.line]
            elif driver == "paragraph":
                out[driver] = np.where(first[self.line], np.where(starts, 2, 1), 0)
            elif driver == "length":
                out[driver] = self.parts["length"][order]
            elif driver == "seam x index":
                out[driver] = before("last unit") * (INDEX_CAP + 1) + index
            else:
                raise ValueError(f"no driver {driver}")
        return out

    def shuffled_in_lines(self, nrng: np.random.Generator) -> np.ndarray:
        """The words dealt anew inside every line."""
        return np.lexsort((nrng.random(len(self.line)), self.line))

    def shuffled_lines(self, nrng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
        """The places of the lines (index on the page, paragraph start) dealt anew among the lines of a page."""
        dealt = np.lexsort((nrng.random(len(self.page)), self.page))
        kept = np.argsort(self.page, kind="stable")
        on_page, first = self.line_on_page.copy(), self.paragraph_first.copy()
        on_page[kept], first[kept] = self.line_on_page[dealt], self.paragraph_first[dealt]
        return on_page, first


@dataclass(frozen=True)
class LineMeta:
    page: str
    line: int
    paragraph_first: bool


@dataclass
class Doc:
    name: str
    lines: list[list[Key]]
    meta: list[LineMeta] = field(default_factory=list)

    def restricted(self, pages: set[str], name: str) -> Doc:
        kept = [(line, m) for line, m in zip(self.lines, self.meta) if m.page in pages]
        return Doc(name, [line for line, _ in kept], [m for _, m in kept])


@dataclass(frozen=True)
class Word:
    units: Units
    pieces: tuple[Units, ...]


@dataclass(frozen=True)
class Written:
    units: Units
    start: Units
    end: Units


@dataclass(frozen=True)
class Stat:
    value: float
    z: float
    raw: float


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
