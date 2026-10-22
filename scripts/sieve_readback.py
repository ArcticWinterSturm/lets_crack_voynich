"""
Readback: can the owner of the book read a machine's text back, unambiguously, with the wheel in his hand?
(RemoteFox, 22 Oct 2026: the book was expensive and ordered, five scribes wrote it and so five read it, the owner had
it read to him; the cipher MUST decode reliably with the wheel, errors only local, never a scrambled state.) A
property of the MACHINE, not of the manuscript: a condition of the sieve of machines (sieve_grammar.py).

Question  a reader who knows the wheel, the program, the key and the setting (the turn at the start of a line, the
          page's turn, the indicator) gets a text of the machine; does he cut every word into the pieces of the
          wheel and get the plain letters (the cells of the key) back in one way, deciding each piece with a short
          look ahead?
Reader    for a word he knows its turn (driver none, page, line, word, indicator: one turn a word, known from the
          setting and the place of the word; prevword: from the last unit of the word before, which he reads; letter:
          line turn + k * the letters he has read in the line). The codebook at turn t is every piece any position of
          a cell of the key writes at t (homophones: a cell writes from any of its items, as the generator does). At
          the true cut of the word, before every piece he lists the candidates (cell, length) whose piece matches
          the word there; a candidate survives the look ahead L when some cut of the next L units after it into
          pieces of the codebook exists (a piece reaching beyond the window is checked on its visible part; at the
          word's end the cut must end with the word). The place is AMBIGUOUS when more than one candidate survives.
          L = 2 units is the condition (a piece is 1 to 3 units, so 2 units past the piece is the start of the next
          piece, about one glyph group: what a reader sees at a glance without parsing the rest; L = 1 is printed
          as the strict end and the whole word, L = inf, as the lenient end, since a word of 4 to 6 units is seen
          at once). A word is ambiguous when its full cuts give more than one sequence of cells.
Measure   amb2 = the share of written letters ambiguous at L = 2, pooled over a text; lost = the share of letters the
          machine cannot write at their turn (the reader never sees them; floor 1's F1w only asks for >= 50 %).
          Cells, not letters: when the language has more letters than the input ring cells, the rarest letters
          share a cell (key_of) and the reader resolves them from the language, as with u/v; that is printed as
          information (letters sharing), not counted.
Condition a machine fails when amb2 > TAU in every one of KEYS texts (a key and language each): the true machine
          has one key, and the brute force picks it, so SOME key must read back. TAU = 0.10 (a letter in ten in
          doubt is every second or third word; the scribe's own local errors are ~4 % of the letters).
Text      as sieve_grammar.generate but without the scribe: F = 0 (no nulls), no errors, q none; the shape of hand 2's
          even pages, first PAGES pages. The scribe's axes (null, q, state) do not touch this condition; nulls are
          a separate question (the reader must also skip them), not measured here. The letter driver counts only
          the letters the machine writes (the reader cannot count a letter he does not see); the sieve's generator
          counts all, a difference only for machines that lose letters. A setting marker (sieve_grammar, Marker;
          the turns by sieve_grammar.Setting) is read as the setting: the reader cuts it off by its place (first
          unit of the line or word, last of the word) and, for a pseudorandom marker, sets the wheel by it; it is
          never part of the cut into pieces. A state marker leaves the reading as without it.
Check     (check) planted machines: a machine that writes the sign of the row itself (in2sign . out2spoke, every cell
          one unit, a prefix code) must read back with amb2 = 0 and pass; an artificially ambiguous machine (every
          cell writes, at every turn, a fixed random string of 1 or 2 units over o, l, d: twelve strings for ~17
          cells, collisions and cuts both) must fail. The plants of sieve_grammar.plants() are printed beside.
Pilot     (pilot) the 200 machines of the last pilot (pilotseam, rebuilt from its seed; its 15 survivors of floors
          1-3 are matched by name) and PILOT_EXTRA more random machines of the grammar (40 % length 2, 60 % length
          3) for the rate among floor-1 survivors; the share the condition cuts on top of floors 1-3, and the
          remaining days of the pool by the arithmetic of the last pilot.

What RemoteFox said vs what the agent added (axes, not fixed choices): RemoteFox said the book must decode reliably
with the wheel and errors are local. The agent chose: cells not letters, L = 2 and TAU = 0.10, the reader knows the
setting at the start of every line (whether he can learn it from the text is the second condition,
line_start_state.py), homophones from every position of a cell.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback.py check > sieve_readback_check_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback.py pilot > sieve_readback_pilot_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_readback.py pilotmarker > sieve_readback_marker_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import statistics
import dataclasses
from pathlib import Path
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_grammar as sg  # noqa: E402

HERE = sg.HERE

Word = tuple[str, ...]

LOOKS = (1, 2, None)
LOOK = 2
TAU = 0.10
KEYS = 3
PAGES = 40
PILOT_EXTRA = 400
SEED = 11


@dataclasses.dataclass
class Written:
    """A word as the reader gets it: its units, the turn of its first letter and the step a letter, the true cut."""

    units: Word
    base: int
    step: int
    cut: list[tuple[int, int]]


def write(device: sg.Device, machine: sg.Machine, group: str, rng: random.Random, pages: int = PAGES, homophones: str = "any") -> tuple[list[Written], float, float]:
    """The machine's text without the scribe; the words, the share of letters lost, the share of letters sharing a cell."""
    key = sg.key_of(device, group, rng)
    sharing = Counter(key.values())
    counts = Counter("".join(sg.language_words(group)[:20000]))
    shared = sum(n for c, n in counts.items() if sharing[key.get(c)] > 1) / max(1, sum(counts.values()))
    chunks = sg.plain_chunks(group, machine.unit, rng)
    step = machine.step if machine.driver == "letter" else 0
    words: list[Written] = []
    lost = done = 0
    for page_shape in sg.shape()[:pages]:
        page_turn = rng.randrange(sg.STEPS)
        for line_no, n_words in enumerate(page_shape):
            setting = sg.Setting(device, machine, rng, page_turn, line_no)
            for _ in range(n_words):
                setting.start_word()
                base = setting.current()
                units: list[str] = []
                cut: list[tuple[int, int]] = []
                for _ in range(8):
                    for c in next(chunks):
                        done += 1
                        t = setting.current()
                        cell = key.get(c)
                        piece = None
                        if cell is not None:
                            positions = device.cells[cell]
                            for pos in rng.sample(positions, len(positions)) if homophones == "any" else positions:
                                piece = device.piece(pos, t)
                                if piece:
                                    break
                        if not piece:
                            lost += 1
                            continue
                        units.extend(piece)
                        cut.append((cell, len(piece)))
                        setting.advance()
                    if units:
                        break
                if not units:
                    continue
                setting.end_word(units[-1])
                words.append(Written(tuple(units), base, step, cut))
    return words, lost / max(1, done), shared


class Reader:
    """The codebook of a device for the cells of a key, by turn, indexed by the first unit of the piece."""

    def __init__(self, device: sg.Device, cells: set[int], homophones: str = "any") -> None:
        self.device, self.cells, self.homophones = device, sorted(cells), homophones
        self.books: dict[int, dict[str, list[tuple[Word, frozenset[int]]]]] = {}

    def book(self, t: int) -> dict[str, list[tuple[Word, frozenset[int]]]]:
        if t not in self.books:
            pieces: dict[Word, set[int]] = {}
            for c in self.cells:
                for pos in self.device.cells[c]:
                    p = self.device.piece(pos, t)
                    if p:
                        pieces.setdefault(tuple(p), set()).add(c)
                        if self.homophones == "one":
                            break
            first: dict[str, list[tuple[Word, frozenset[int]]]] = {}
            for p, cs in pieces.items():
                first.setdefault(p[0], []).append((p, frozenset(cs)))
            self.books[t] = first
        return self.books[t]

    def read(self, w: Written, looks=LOOKS) -> tuple[dict, bool]:
        """
        For every look ahead the number of ambiguous places on the true cut, the bits of doubt at LOOK (log2 of the
        candidates left, summed), and whether the word has more than one full reading.
        """
        u, n_units = w.units, len(w.units)
        memo: dict[tuple[int, int, int], bool] = {}

        def turn(n: int) -> int:
            return (w.base + w.step * n) % sg.STEPS

        def ok(i: int, n: int, target: int) -> bool:
            if i >= target:
                return True
            key = (i, n, target)
            if key not in memo:
                found = False
                for p, _ in self.book(turn(n)).get(u[i], ()):
                    e = i + len(p)
                    if e > target:
                        if target < n_units and p[: target - i] == u[i:target]:
                            found = True
                            break
                        continue
                    if p == u[i:e] and ok(e, n + 1, target):
                        found = True
                        break
                memo[key] = found
            return memo[key]

        ambiguous = {look: 0 for look in looks}
        bits = 0.0
        i = 0
        for n, (_, length) in enumerate(w.cut):
            cands = []
            for p, cells in self.book(turn(n)).get(u[i], ()):
                e = i + len(p)
                if e <= n_units and p == u[i:e]:
                    cands.extend((c, e) for c in cells)
            for look in looks:
                target = n_units if look is None else None
                alive = {(c, e) for c, e in cands if ok(e, n + 1, target if target is not None else min(n_units, e + look))}
                ambiguous[look] += len(alive) > 1
                if look == LOOK:
                    bits += math.log2(max(1, len(alive)))
            i += length

        readings: dict[tuple[int, int], set] = {}

        def full(i: int, n: int) -> set:
            if i == n_units:
                return {()}
            key = (i, n)
            if key not in readings:
                out: set = set()
                for p, cells in self.book(turn(n)).get(u[i], ()):
                    e = i + len(p)
                    if e <= n_units and p == u[i:e]:
                        for rest in full(e, n + 1):
                            for c in cells:
                                out.add((c,) + rest)
                                if len(out) > 1:
                                    break
                            if len(out) > 1:
                                break
                    if len(out) > 1:
                        break
                readings[key] = out
            return readings[key]

        return ambiguous, bits, len(full(0, 0)) > 1


def readback(device: sg.Device, machine: sg.Machine, group: str, seed: int, pages: int = PAGES, homophones: str = "any") -> dict:
    rng = random.Random(seed)
    words, lost, shared = write(device, machine, group, rng, pages, homophones)
    cells = {c for w in words for c, _ in w.cut}
    reader = Reader(device, cells, homophones)
    amb = Counter()
    letters = word_amb = 0
    bits = 0.0
    for w in words:
        a, b, many = reader.read(w)
        amb.update(a)
        bits += b
        letters += len(w.cut)
        word_amb += many
    out = {f"amb{'inf' if look is None else look}": amb[look] / max(1, letters) for look in LOOKS}
    out.update({"bits2": bits / max(1, letters), "words": word_amb / max(1, len(words)), "lost": lost, "shared": shared, "letters": letters, "cells": len(cells)})
    return out


def judge(device: sg.Device, machine: sg.Machine, seed: int, keys: int = KEYS, pages: int = PAGES, homophones: str = "any") -> dict:
    """KEYS texts (a language and key each); the machine passes when some text has amb2 <= TAU."""
    rng = random.Random(seed)
    langs = rng.sample(sg.LANGUAGES, keys)
    runs = [readback(device, machine, g, rng.randrange(2**31), pages, homophones) for g in langs]
    best = min(runs, key=lambda r: r["amb2"])
    return {**best, "passed": best["amb2"] <= TAU, "amb2_all": [r["amb2"] for r in runs]}


class Garbled(sg.Device):
    """The artificially ambiguous machine: every cell writes a fixed random string of 1 or 2 units over o, l, d."""

    def compute(self, pos: tuple[int, int], turn: int) -> Word | None:
        cell = next(i for i, ps in enumerate(self.cells) if pos in ps)
        r = random.Random(cell * 1000 + turn)
        return tuple(r.choice("old") for _ in range(r.choice((1, 2))))


def fmt(r: dict) -> str:
    return f"amb1 {r['amb1']:.3f}  amb2 {r['amb2']:.3f}  bits2 {r['bits2']:.2f}  ambinf {r['ambinf']:.3f}  words {r['words']:.3f}  lost {r['lost']:.3f}  sharing {r['shared']:.3f}  cells {r['cells']}"


HOMOPHONES = ("any", "one")


def judge_modes(device: sg.Device, machine: sg.Machine, seed: int) -> dict:
    """Both homophone modes; the machine passes when it passes in either (the mode is an axis of the scribe)."""
    out = {h: judge(device, machine, seed, homophones=h) for h in HOMOPHONES}
    out["passed"] = any(out[h]["passed"] for h in HOMOPHONES)
    return out


def check() -> None:
    print(f"CHECK of the readback condition (amb2 > TAU = {TAU:.2f} in every one of {KEYS} keys -> fails; homophones {HOMOPHONES}:")
    print("  any = the scribe writes a cell from any of its items, as sieve_grammar.generate; one = always from the first item")
    print("  of the cell, in the ring's order, that writes at the turn; a machine passes when it passes in either mode)")
    print("PREDICTION (written before the numbers): the prefix machine reads back with amb2 = 0 and passes; the garbled")
    print("  machine fails with amb2 > 0.3. (The plants of sieve_grammar below were looked at while the reader was built:")
    print("  most collide, no prediction for them.)")
    wh = sg.wheel()
    prefix = sg.Machine(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "group", "the row writes its own sign")
    garbled = sg.Machine(sg.Program((2, "sign"), (), (2, "spoke")), "line", 1, "group", "garbled: a random o/l/d string a cell")
    rows = [(prefix, sg.Device(wh, prefix.program), "must pass"), (garbled, Garbled(wh, garbled.program), "must fail")]
    ok = True
    for m, d, want in rows:
        t0 = time.time()
        r = judge_modes(d, m, SEED)
        good = r["passed"] == (want == "must pass")
        ok &= good
        print(f"  {want:9} {'OK  ' if good else 'FAIL'} {m.name}  ({time.time() - t0:.1f} s)")
        for h in HOMOPHONES:
            print(f"      {h:3} {fmt(r[h])}  passed {r[h]['passed']}")
    print(f"  CHECK {'PASSED' if ok else 'FAILED'}")
    print("\n  sieve_grammar.plants() (information; the planted machines of the sieve's own check, RemoteFox's examples first):")
    passed = 0
    for m in sg.plants():
        r = judge_modes(sg.Device(wh, m.program), m, SEED)
        passed += r["passed"]
        print(f"    {'pass' if r['passed'] else 'FAIL'}  {str(m):58} " + "  ".join(f"{h} amb2 {r[h]['amb2']:.3f} bits2 {r[h]['bits2']:.2f}" for h in HOMOPHONES) + f"  sharing {r['any']['shared']:.2f}  {m.name}")
    print(f"  plants passing: {passed} of {len(sg.plants())}")


def seam_pilot_machines() -> list[tuple[sg.Machine, int]]:
    """The 200 machines of sieve_grammar.py pilotseam, rebuilt from its seed in its order."""
    rng = random.Random(sg.SEED + 2)
    l2, l3 = list(sg.programs(2)), list(sg.programs(3))
    out = []
    for _ in range(sg.SEAM_PILOT):
        p = rng.choice(l2) if rng.random() < 0.4 else rng.choice(l3)
        m = sg.random_machine(p, rng)
        m = dataclasses.replace(m, null=rng.choice(sg.SEAM_NULLS), q=rng.choice(sg.QS), nullstate=rng.choice(sg.NULLSTATES))
        out.append((m, rng.randrange(2**31)))
    return out


def pilot_job(job: tuple[str, sg.Machine, int]) -> dict:
    source, m, seed = job
    tg = sg.load_targets()["targets"]
    d = sg.Device(sg.wheel(), m.program)
    f1 = sg.floor1(d.static(), tg["M19"]["hi"], tg["M22"]["hi"])
    out = {"source": source, "machine": str(m), "floor1": bool(f1), "driver": m.driver, "unit": m.unit, "length": m.program.length}
    if f1 and source == "extra":
        return out
    t0 = time.time()
    out.update(judge_modes(d, m, seed))
    out["seconds"] = time.time() - t0
    return out


def pilot(workers: int, extra: int) -> None:
    seam = seam_pilot_machines()
    survivors = {line.rsplit(" | ", 1)[0] for line in (HERE / "sieve_seam_survivors.txt").read_text().splitlines() if line.strip()}
    names = {str(m) for m, _ in seam}
    matched = survivors & names
    rng = random.Random(SEED)
    l2, l3 = list(sg.programs(2)), list(sg.programs(3))
    jobs = [("seam", m, rng.randrange(2**31)) for m, _ in seam]
    for _ in range(extra):
        p = rng.choice(l2) if rng.random() < 0.4 else rng.choice(l3)
        jobs.append(("extra", sg.random_machine(p, rng), rng.randrange(2**31)))
    print(f"PILOT of the readback condition (L = {LOOK}, TAU = {TAU}, {KEYS} keys, the first {PAGES} pages of the shape,")
    print(f"  homophones {HOMOPHONES}: a machine passes when it passes in either mode).")
    print(f"  the {len(seam)} machines of pilotseam rebuilt from its seed; its survivors of floors 1-3 found by name: {len(matched)} of {len(survivors)}")
    print(f"  plus {extra} random machines (floor 1 first; only floor-1 survivors are read back)")
    print("PREDICTION (written before the numbers, after seeing the plants of the check collide): mode any cuts 70-95 % of")
    print("  floor-1 survivors (several cells write the same piece: the output ring has fewer items than the input cells")
    print("  have places, and rings repeat their signs); mode one cuts 40-80 %; both together 40-80 %; the survivors of")
    print("  floors 1-3 at about the same rate; the machines that pass are mostly spoke outputs of ring 1 (51 items).")
    t0 = time.time()
    results = []
    with Pool(workers) as pool:
        for i, r in enumerate(pool.imap_unordered(pilot_job, jobs, chunksize=2)):
            results.append(r)
            if (i + 1) % 100 == 0:
                print(f"  ... {i + 1}/{len(jobs)} in {time.time() - t0:.0f} s", flush=True)
    seconds = time.time() - t0
    read = [r for r in results if "passed" in r]
    print(f"\n  {len(results)} machines, {len(read)} read back, {seconds:.0f} s on {workers} workers ({statistics.fmean(r['seconds'] for r in read):.1f} core-s a machine, both modes)")

    def rate(rs: list[dict], ok=lambda r: r["passed"]) -> str:
        if not rs:
            return "n 0"
        cut = sum(not ok(r) for r in rs)
        return f"cuts {cut} of {len(rs)} = {cut / len(rs):.1%}"

    f1 = [r for r in read if not r["floor1"]]
    seam_f1 = [r for r in f1 if r["source"] == "seam"]
    surv = [r for r in read if r["source"] == "seam" and r["machine"] in matched]
    for label, rs in (("floor-1 survivors, all", f1), ("floor-1 survivors of pilotseam", seam_f1), ("pilotseam machines cut by floors 2+3", [r for r in seam_f1 if r["machine"] not in matched]), ("SURVIVORS of floors 1-3 (pilotseam)", surv)):
        print(f"\n  {label}: either mode {rate(rs)}; " + "; ".join(f"mode {h} {rate(rs, lambda r, h=h: r[h]['passed'])}" for h in HOMOPHONES))
    print()
    for r in sorted(surv, key=lambda r: min(r[h]["amb2"] for h in HOMOPHONES)):
        print(f"    {'pass' if r['passed'] else 'FAIL'}  {r['machine']:75} " + "  ".join(f"{h} amb2 {r[h]['amb2']:.3f} bits2 {r[h]['bits2']:.2f}" for h in HOMOPHONES) + f"  lost {r['any']['lost']:.3f}")
    for h in HOMOPHONES:
        print(f"\n  mode {h}: amb2 (best key) of floor-1 survivors, quantiles 10/25/50/75/90 %: " + " ".join(f"{q:.3f}" for q in quantiles([r[h]["amb2"] for r in f1])))
        print(f"    bits2 quantiles: " + " ".join(f"{q:.2f}" for q in quantiles([r[h]["bits2"] for r in f1])))
        for tau in (0.02, 0.05, 0.10, 0.20, 0.30):
            print(f"    TAU {tau:.2f}: cuts {sum(r[h]['amb2'] > tau for r in f1) / len(f1):.1%} of floor-1 survivors, {sum(r[h]['amb2'] > tau for r in surv)} of {len(surv)} survivors of floors 1-3")
        print(f"    amb1 > TAU: {sum(r[h]['amb1'] > TAU for r in f1) / len(f1):.1%}; ambinf > TAU: {sum(r[h]['ambinf'] > TAU for r in f1) / len(f1):.1%}; words with >1 full reading, median {statistics.median(r[h]['words'] for r in f1):.3f}")
        print(f"    lost letters (best key), median {statistics.median(r[h]['lost'] for r in f1):.3f}; > 0.10 in {sum(r[h]['lost'] > 0.10 for r in f1) / len(f1):.1%} (information, not cut)")
    print("\n  cut (either mode) among floor-1 survivors, by axis:")
    for name, key in (("rule", "driver"), ("unit C", "unit"), ("length", "length")):
        g: dict = {}
        for r in f1:
            g.setdefault(r[key], []).append(not r["passed"])
        print(f"   by {name}: " + ", ".join(f"{k} {statistics.fmean(v):.0%} (n {len(v)})" for k, v in sorted(g.items())))
    for name, part in (("input", lambda prog: [prog[0][2:]]), ("output", lambda prog: [prog[-1][3:]]), ("middle", lambda prog: [("move" if x in sg.wp.MOVES else "none" if x == "." else x.rstrip("0123456789").split("<")[0].split(">")[0]) for x in prog[1:-1]])):
        g = {}
        for r in f1:
            for k in part(r["machine"].split(" | ")[0].split()):
                g.setdefault(k, []).append(not r["passed"])
        print(f"   by {name}: " + ", ".join(f"{k} {statistics.fmean(v):.0%} (n {len(v)})" for k, v in sorted(g.items())))

    cut_surv = sum(not r["passed"] for r in surv) / max(1, len(surv))
    cut_f1 = sum(not r["passed"] for r in f1) / len(f1)
    print("\n  ESTIMATE (arithmetic on the last pilot: this grammar 3.32e7 machines x 0.075 = 2.49e6 left, 188 days of a 60-slot pool")
    print("  at 392 core-s a machine; the readback itself costs the core-s above, only for survivors of floors 1-3):")
    for label, c in (("cut among survivors of floors 1-3", cut_surv), ("cut among floor-1 survivors (if independent of floors 2+3)", cut_f1)):
        left = 2.49e6 * (1 - c)
        print(f"    {label} {c:.1%}: {left:.3g} machines, {left * 392 / 86400 / 60:.3g} days")
    Path("sieve_readback_survivors.txt").write_text("\n".join(r["machine"] for r in surv if r["passed"]) + "\n")


def pilot_marker(workers: int) -> None:
    """
    The readback of the 200 machines of pilotseam (floor-1 survivors) without a marker and with each pseudorandom
    marker (the reader takes the turn from the marker; a state marker reads as no marker), the same seed per machine
    as pilot; and the machines that passed floors 1-3 with a marker (sieve_marker_survivors.txt).
    """
    seam = seam_pilot_machines()
    rng = random.Random(SEED)
    seeds = [rng.randrange(2**31) for _ in seam]
    tg = sg.load_targets()["targets"]
    alive = [(m, seed) for (m, _), seed in zip(seam, seeds) if not sg.floor1(sg.Device(sg.wheel(), m.program).static(), tg["M19"]["hi"], tg["M22"]["hi"])]
    passed13 = [line.rsplit(" | ", 1)[0] for line in (HERE / "sieve_marker_survivors.txt").read_text().splitlines() if line.strip()]
    combos = [("none", "state")] + [c for c in sg.MARKER_COMBOS if c[1] == "pseudorandom"]
    jobs = [("extra", dataclasses.replace(m, marker=mk, marker_mode=mode), seed) for m, seed in alive for mk, mode in combos]
    print(f"READBACK WITH THE MARKER AXIS (L = {LOOK}, TAU = {TAU}, {KEYS} keys, {PAGES} pages, homophones any/one): the {len(alive)} floor-1")
    print(f"  survivors of pilotseam's {len(seam)} machines, without a marker and with every pseudorandom marker; a state marker reads as")
    print(f"  none (cut off by its place). Then the {len(passed13)} machine x marker combinations that passed floors 1-3 (sieve_marker_survivors.txt).")
    print("PREDICTION (written before the numbers): a pseudorandom marker resets the turn but not the codebook, so the cut")
    print("  rate stays within +-5 points of none (~86 %); of the marker survivors of floors 1-3 about 1 in 10 reads back.")
    t0 = time.time()
    with Pool(workers) as pool:
        results = pool.map(pilot_job, jobs, chunksize=2)
    by_combo: dict = {}
    for (_, m, _), r in zip(jobs, results):
        r["base"] = str(dataclasses.replace(m, marker="none", marker_mode="state"))
        by_combo.setdefault((m.marker, m.marker_mode), []).append(r)
    print(f"\n  {len(results)} readbacks in {time.time() - t0:.0f} s on {workers} workers")
    for combo, rs in by_combo.items():
        cut = sum(not r["passed"] for r in rs)
        print(f"    {combo[0]:10} {combo[1] if combo[0] != 'none' else '':12} cuts {cut} of {len(rs)} = {cut / len(rs):.1%}; amb2 median {statistics.median(min(r[h]['amb2'] for h in HOMOPHONES) for r in rs):.3f}")
    none_pass = {r["machine"] for r in by_combo[("none", "state")] if r["passed"]}
    for combo, rs in by_combo.items():
        if combo[0] != "none":
            same = sum(r["passed"] == (r["base"] in none_pass) for r in rs)
            print(f"    {combo[0]:10} paired with none: the same verdict in {same} of {len(rs)}")
    names = set(passed13)
    final = []
    for (m, _), seed in zip(seam, seeds):
        for mk, mode in sg.MARKER_COMBOS:
            mm = dataclasses.replace(m, marker=mk, marker_mode=mode)
            if str(mm) in names:
                final.append((mm, pilot_job(("seam", mm, seed))))
    print(f"  found by name: {len(final)} of {len(names)}")
    print(f"\n  survivors of floors 1-3 with a marker, read back:")
    for m, r in final:
        print(f"    {'pass' if r['passed'] else 'FAIL'}  {str(m):110} " + "  ".join(f"{h} amb2 {r[h]['amb2']:.3f}" for h in HOMOPHONES))
    n_pass = sum(r["passed"] for _, r in final)
    print(f"  pass floors 1-3 AND readback: {n_pass} of {len(final)} combinations; distinct machines {len({str(dataclasses.replace(m, marker='none', marker_mode='state')) for m, r in final if r['passed']})}")
    print(f"  (without a marker: {sum(1 for l in Path('sieve_readback_survivors.txt').read_text().splitlines() if l.strip())} of {len(seam)} machines pass floors 1-3 and readback, sieve_readback_pilot_run.txt)")


def quantiles(xs: list[float]) -> list[float]:
    xs = sorted(xs)
    return [xs[min(len(xs) - 1, int(q * len(xs)))] for q in (0.1, 0.25, 0.5, 0.75, 0.9)]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("check", "pilot", "pilotmarker"))
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--extra", type=int, default=PILOT_EXTRA)
    a = p.parse_args()
    if a.what == "check":
        check()
    elif a.what == "pilotmarker":
        pilot_marker(a.workers)
    else:
        pilot(a.workers, a.extra)


if __name__ == "__main__":
    main()
