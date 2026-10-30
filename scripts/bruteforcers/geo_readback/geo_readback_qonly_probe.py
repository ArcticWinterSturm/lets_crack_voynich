"""
The axis qonly of geo_readback2 / geo_readback3, checked before its power runs. Under the q anchor the scribe drops
the q of every piece (q is an act); a piece that is q alone (the line on the q glyph of qokar) left nothing: an
empty verbose word, a letter that wrote nothing. RemoteFox (28 Oct): "mno, nevím. buď opíše q, nebo opíše kus" ->
qonly "q" (written as q) or "piece" (the piece one glyph further on, its q dropped); nothing is out.

Question  Where does the wheel give a piece that is q alone, what replaces it, which way does the line run over
          ring 1 when the disc turns on; do the power plants of both waves keep any empty word under either value;
          where does the reading of f66r and of Timm change; does a power plant still clear its floor + T + 50 under
          its own machine, and stay below it under a foreign one?
Measure   counts over every power plant (the machine's text, no slips, so the words can be compared with the legacy
          writer one by one; the full plant with slips for the empty words); log2 P differences of the reader per
          machine (bits); the plant's excess over its 10 dealt wheels less its machine's Timm floor (the anchored
          floor of geo_readback2c's Timm checkpoints) against T + 50 of geo_readback2c_run.txt.
Null      the legacy reader and writer (qonly None, as B2 / C2 / A2 ran); a foreign machine for the plant.
Control   a text without q reads bit for bit under every value (tests/test_geo_readback2.py).
Merged    nothing; the canon's readings as box.sources gives them.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback_qonly_probe.py > geo_readback_qonly_probe_run.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import functools
import collections
import numpy as np
from pathlib import Path
from box.wheel import readback
from box.plaintext import latin17
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2
from bruteforcers.geo_readback import geo_readback3 as g3
from bruteforcers.geo_readback import geo_readback2_floor as f2

from box import report
from box.score import floor as box_floor

VALUES = (None, *g2.QONLY)
THRESHOLD_2AQ = 2122.0
SAMPLE_BATCHES = 8
SAMPLE_DRAWS = 3


def wheel_section(real: machine_spaces.Wheel) -> None:
    print("1. Pieces that are q alone on the real wheel (rings 1 and 3, every kind of piece) and what 'piece' writes instead:")
    for ring in (1, 3):
        for piece in machine_spaces.PIECES:
            table = real.pieces(ring, piece)
            for entry, readings in enumerate(table.readings):
                if all(machine_spaces.q_only(r) for r in readings):
                    print(f"   ring {ring} {piece:6} {float(table.lo[entry]):.2f}-{float(table.hi[entry]):.2f} deg: {readings} -> {real.beyond_q(ring, piece, entry)} (the next piece {table.readings[entry + 1]} at {float(table.lo[entry + 1]):.2f}-{float(table.hi[entry + 1]):.2f}, q dropped)")


def direction_section(real: machine_spaces.Wheel) -> None:
    print("\n2. Which way the line runs over ring 1 when the disc turns on by one row item (sigma + sense, the letter's place kept; thread, every cell), and where the line cuts a piece that is q alone (before; cells of 68 x 17 with an output ring 1):")
    for name, geo in machine_spaces.GEOMETRIES.items():
        if name == "NONE":
            continue
        for r1beak in machine_spaces.R1BEAKS if geo.pointer == 1 else (308,):
            psis, _ = real.angles(geo, "thread", 1, r1beak)
            moves = []
            for sigma in range(machine_spaces.NPOS):
                after = (sigma + geo.sense) % machine_spaces.NPOS
                for offset in range(machine_spaces.NPLACE):
                    place = (sigma + offset) % machine_spaces.NPLACE
                    moved = float(psis[0][after, (place - after) % machine_spaces.NPLACE]) - float(psis[0][sigma, offset])
                    moves.append((moved + 180) % 360 - 180)
            moves = np.array(moves)
            cells = {shape: sum(machine_spaces.q_only(real.cut_piece(machine_spaces.Batch("letter", shape, "before", "none", name, "r1", r1beak=r1beak), 1, s, o)) for s in range(machine_spaces.NPOS) for o in range(machine_spaces.NPLACE)) for shape in readback.SHAPES}
            beak = "" if r1beak == 308 else f"/{r1beak}"
            print(f"   {name + beak:9} ring 1 {'turns' if geo.moves(1) else 'stands with the row'}, sense {geo.sense:+d}: the line over ring 1 moves to larger angles in {int((moves > 0.01).sum())} cells, smaller in {int((moves < -0.01).sum())}, not at all in {int((np.abs(moves) <= 0.01).sum())} (median {np.median(moves):+.2f} deg); cells cutting q alone: " + ", ".join(f"{shape} {n}" for shape, n in cells.items()))


def power_machines(wave: int):
    """Every power plant of a wave as its job writes it: (class, replicate, machine, rng)."""
    if wave == 2:
        classes = g2.power_classes("2aq")
        for c in range(len(classes)):
            members = [b for b in machine_spaces.space_batches("2aq") if g2.power_class(b) == classes[c]]
            for r in range(g2.POWER_REPLICATES):
                rng = random.Random(f"{g2.SEED} power 2aq {c} {r}")
                batch = rng.choice(members)
                yield c, r, machine_spaces.Machine(batch, rng.choice(machine_spaces.space_members("2aq", batch.geometry))), rng
        return
    classes = g3.power_classes()
    for c in range(len(classes)):
        members = [b for b in g3.space_batches() if g3.power_class(b) == classes[c]]
        for r in range(g2.POWER_REPLICATES):
            rng = random.Random(f"{g3.SEED} power {c} {r}")
            batch = rng.choice(members)
            yield c, r, machine_spaces.Machine(batch, rng.choice(g3.space_members(batch.geometry))), rng


def census_section(world: readback.World, page: readback.Page, progress: report.Progress) -> None:
    print("\n3. Every power plant of both waves (geo_readback2c_2aq_power / geo_readback3b_3aq_power, their machines, keys and Latin):")
    for wave in (2, 3):
        wheel = machine_spaces.Wheel(world.real) if wave == 2 else g3.Wheel3(world.real)
        writer = machine_spaces.write if wave == 2 else g3.write
        counts = collections.Counter()
        for c, r, machine, rng in power_machines(wave):
            skip = 2000 + 9000 * (r + 1) + 37 * c
            column = page.with_signs([random.Random(f"{c} {r}").choice(page.row_sign) for _ in page.row_sign])
            unit = machine.batch.unit
            if unit == "verbose":
                plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, page.size, skip=skip)]
                kwargs = {}
            else:
                plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size, skip=skip)]
                kwargs = {"lengths": [len(readback.Page.canonical(word)) for word in page.words]}
            texts, logs = {}, {}
            for value in VALUES:
                logs[value] = []
                texts[value] = writer(column, wheel, machine, plain, pieces_log=logs[value], anchor=True, qonly=value, **kwargs)
            counts[unit, "plants"] += 1
            counts[unit, "pieces"] += sum(len(cut) for cut in logs[None])
            counts[unit, "legacy: empty words"] += sum(1 for word in texts[None] if not word)
            counts[unit, "legacy: plants with an empty word"] += any(not word for word in texts[None])
            counts[unit, "legacy: letters that wrote nothing"] += sum(1 for cut in logs[None] for piece in cut if not piece)
            for value in g2.QONLY:
                if first_change(logs[None], logs[value], value) is not None:
                    counts[unit, f"{value}: plants unlike legacy"] += 1
                counts[unit, f"{value}: words unlike legacy"] += sum(1 for a, b in zip(texts[None], texts[value]) if a != b)
                counts[unit, f"{value}: empty words"] += sum(1 for word in texts[value] if not word)
                counts[unit, f"{value}: words with q q"] += sum(1 for word in texts[value] if any(x == y == "q" for x, y in zip(word, word[1:])))
            counts[unit, "q: pieces q alone written"] += sum(1 for cut in logs["q"] for piece in cut if "q" in piece)
            state = rng.getstate()
            for value in g2.QONLY:
                rng.setstate(state)
                text, _ = g2.plant(page, world, machine, rng, skip=skip, anchor=True, qonly=value) if wave == 2 else g3.plant(page, world, machine, rng, skip=skip, wheel=wheel, qonly=value)
                counts[unit, f"{value}: full plants (slips) with an empty word"] += any(not readback.Page.canonical(word) for word in text.words)
            forget(wheel)
            progress.advance(1, f"wave {wave} class {c}")
        print(f"   wave {wave}:")
        for unit in readback.UNITS_IN:
            row = {k[1]: v for k, v in counts.items() if k[0] == unit}
            print(f"     {unit:8} " + ", ".join(f"{k} {v}" for k, v in row.items()))


def first_change(old_log: list, new_log: list, qonly: str) -> int | None:
    """
    Where a text under qonly first differs from the legacy one, piece by piece over the whole text (None: nowhere).
    The first different piece must be a piece that is q alone, legacy's piece + q / + o; after it the texts may part
    (the word steps count what was written, the letter unit cuts the stream at f66r's word lengths).

    Raises:
        ValueError: The first different piece is not one that is q alone.
    """
    tail = ("q",) if qonly == "q" else ("o",)
    old = [piece for cut in old_log for piece in cut]
    new = [piece for cut in new_log for piece in cut]
    for k, (a, b) in enumerate(zip(old, new)):
        if a != b:
            if b != a + tail:
                raise ValueError(f"qonly {qonly}: the first changed piece {a} -> {b} is not one that is q alone")
            return k
    return None


def forget(wheel: machine_spaces.Wheel) -> None:
    """The writer's caches of a wheel (a cell a key; thousands of batches would hold them all)."""
    wheel._written.clear()
    for produced in getattr(wheel, "_produced", {}).values():
        produced._written.clear()


def reading_section(world: readback.World, page: readback.Page, progress: report.Progress) -> None:
    print(f"\n4. The reading of f66r and of Timm's five seeds (timm4 has a bare q, every seed q inside words) under each value against the legacy reader, every key, the real wheel and the batch's first {SAMPLE_DRAWS} dealt wheels: excess = real - mean of the dealt; the floor F = the largest excess over the seeds. {SAMPLE_BATCHES} batches of 2aq with the piece before (the only kind that cuts q alone, on some wheel) and {SAMPLE_BATCHES // 2} with whole / after, evenly over the space:")
    real = machine_spaces.Wheel(world.real)
    dealt = g2.DealtWheels(real)
    texts = {"f66r": page} | {name: page.with_lines(readback.timm_lines(page, random.Random(g2.SEED + seed))) for name, seed in g2.TIMMS.items()}
    readers = {value: g2.Reader(world, anchor=True, qonly=value) for value in VALUES}
    before = [b for b in machine_spaces.space_batches("2aq") if b.piece == "before"]
    other = [b for b in machine_spaces.space_batches("2aq") if b.piece != "before"]
    samples = {"before": before[:: len(before) // SAMPLE_BATCHES][:SAMPLE_BATCHES], "whole / after": other[:: len(other) // (SAMPLE_BATCHES // 2)][: SAMPLE_BATCHES // 2]}
    for label, batches in samples.items():
        found = {value: {"same f66r": 0, "same timm": 0, "f66r": 0.0, "floor": 0.0} for value in g2.QONLY}
        for batch in batches:
            members = list(machine_spaces.space_members("2aq", batch.geometry))
            wheels = [real] + [dealt.draw(batch, k) for k in range(1, SAMPLE_DRAWS + 1)]
            excess = {}
            for value in VALUES:
                for name, text in texts.items():
                    scores = [readers[value].run(text, wheel, batch, members)[0] for wheel in wheels]
                    excess[(value, name)] = (scores[0] - np.mean(scores[1:], 0), scores)
                for wheel in wheels:
                    wheel.spans.clear()
            floor = {value: np.max([excess[(value, name)][0] for name in g2.TIMMS], 0) for value in VALUES}
            for value in g2.QONLY:
                same = lambda name: all(a.tobytes() == b.tobytes() for a, b in zip(excess[(None, name)][1], excess[(value, name)][1]))
                found[value]["same f66r"] += same("f66r")
                found[value]["same timm"] += all(same(name) for name in g2.TIMMS)
                found[value]["f66r"] = max(found[value]["f66r"], float(np.max(np.abs(excess[(value, "f66r")][0] - excess[(None, "f66r")][0]))))
                found[value]["floor"] = max(found[value]["floor"], float(np.max(np.abs(floor[value] - floor[None]))))
            progress.advance(1, f"reading {label}")
        for value, got in found.items():
            print(f"   {label:13} qonly {value:5}: f66r bit for bit in {got['same f66r']} of {len(batches)} batches, Timm (all five) in {got['same timm']}; the largest change of a machine's f66r excess {got['f66r']:.2f} bits, of its Timm floor {got['floor']:.2f} bits")


@functools.cache
def affected() -> list[machine_spaces.Batch]:
    real = machine_spaces.real_wheel()
    return [b for b in machine_spaces.space_batches("2aq") if b.piece == "before" and any(machine_spaces.q_only(real.cut_piece(b, 1, s, o)) for s in range(machine_spaces.NPOS) for o in range(machine_spaces.NPLACE))]


def anchored_floor() -> np.ndarray:
    """The anchored Timm floor of every machine of 2aq (geo_readback2_floor.anchor_floor), from geo_readback2c's Timm checkpoints."""
    paths = sorted(str(p) for p in Path("checkpoints").glob("geo_readback2c_2aq_timm*.json"))
    searches, _, _, _ = f2.index_files(paths)
    floor = None
    for name in g2.TIMMS:
        found = box_floor.assemble(f2.space_of("2aq"), name, searches[("2aq", name)], 0)
        excess = found["real"] - found["wheel"].mean(0)
        floor = excess if floor is None else np.maximum(floor, excess)
    return floor


def strong_picks(floor: np.ndarray, world: readback.World, page: readback.Page, per_unit: int = 2) -> list[tuple[int, int]]:
    """
    Plants of geo_readback2c's power (legacy) that cut a piece that is q alone and cleared T + 50 by the most, per
    unit: the strong classes where the value of qonly can matter.
    """
    rows = []
    for path in sorted(Path("checkpoints").glob("geo_readback2c_2aq_power_*.json")):
        rows += json.loads(path.read_text())["plants"]
    rows.sort(key=lambda p: -(p["excess"] - floor[p["machine"]]))
    machines = {(c, r): machine for c, r, machine, _ in power_machines(2)}
    real = machine_spaces.Wheel(world.real)
    picks: dict[str, list] = {unit: [] for unit in readback.UNITS_IN}
    for p in rows:
        machine = machines[(p["class"], p["replicate"])]
        unit = machine.batch.unit
        if machine.batch.piece != "before" or len(picks[unit]) >= per_unit or p["excess"] - floor[p["machine"]] <= THRESHOLD_2AQ:
            continue
        log: list = []
        plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, (1 if unit == "verbose" else 8) * page.size, skip=2000 + 9000 * (p["replicate"] + 1) + 37 * p["class"])]
        kwargs = {} if unit == "verbose" else {"lengths": [len(readback.Page.canonical(word)) for word in page.words]}
        machine_spaces.write(page, real, machine, plain, pieces_log=log, anchor=True, **kwargs)
        if any(not piece for cut in log for piece in cut):
            picks[unit].append((p["class"], p["replicate"]))
        forget(real)
    return [pick for unit in readback.UNITS_IN for pick in picks[unit]]


def power_section(world: readback.World, page: readback.Page, progress: report.Progress) -> None:
    floor = anchored_floor()
    picks = strong_picks(floor, world, page)
    print(f"\n5. Power plants of 2aq (geo_readback2c's legacy power: the plants with a piece that is q alone that cleared T + 50 by the most, per unit) written and read by their own machine under each value, and each read by the machine of a plant of the other unit (negative); excess over the 10 dealt wheels less the machine's Timm floor against T + 50 = {THRESHOLD_2AQ} (geo_readback2c_run.txt):")
    plants = {(c, r): (machine, rng) for c, r, machine, rng in power_machines(2) if (c, r) in picks}
    real = machine_spaces.Wheel(world.real)
    dealt = g2.DealtWheels(real, keep=20)
    for value in g2.QONLY:
        reader = g2.Reader(world, anchor=True, qonly=value)
        texts = {}
        for c, r in picks:
            machine, _ = plants[(c, r)]
            rng = random.Random(f"{g2.SEED} power 2aq {c} {r}")
            rng.choice([b for b in machine_spaces.space_batches("2aq") if g2.power_class(b) == g2.power_classes("2aq")[c]])
            rng.choice(machine_spaces.space_members("2aq", machine.batch.geometry))
            texts[(c, r)] = g2.plant(page, world, machine, rng, skip=2000 + 9000 * (r + 1) + 37 * c, anchor=True, qonly=value)[0]
        for i, key in enumerate(picks):
            for label, (machine, _) in (("own", plants[key]), ("foreign", plants[picks[(i + len(picks) // 2) % len(picks)]])):
                batch = machine.batch
                own = reader.run(texts[key], real, batch, [machine.member])[0][0]
                null = [reader.run(texts[key], dealt.draw(batch, k), batch, [machine.member])[0][0] for k in range(1, 11)]
                above = own - np.mean(null) - float(floor[g2.machine_index("2aq", machine)])
                print(f"   qonly {value:5} plant class {key[0]} replicate {key[1]} read by its {label:7} machine ({machine.describe()}): excess - floor {above:+.1f} bits, {'above' if above > THRESHOLD_2AQ else 'below'} T + 50")
                real.spans.clear()
                progress.advance(1, f"power {value}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--sections", default="12345", help="which sections to run")
    args = p.parse_args()
    world = readback.World.build()
    page = readback.Page.of_f66r()
    real = machine_spaces.Wheel(world.real)
    total = 10 * (len(g2.power_classes("2aq")) + len(g3.power_classes())) + SAMPLE_BATCHES + SAMPLE_BATCHES // 2 + 2 * 2 * 4
    progress = report.Progress(report.job_name(), total=total, part="qonly", unit="step")
    print(__doc__.split("\n\n")[0] + "\n")
    for key, section in (("1", lambda: wheel_section(real)), ("2", lambda: direction_section(real)), ("3", lambda: census_section(world, page, progress)), ("4", lambda: reading_section(world, page, progress)), ("5", lambda: power_section(world, page, progress))):
        if key in args.sections:
            section()
            sys.stdout.flush()
    progress.finish()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
