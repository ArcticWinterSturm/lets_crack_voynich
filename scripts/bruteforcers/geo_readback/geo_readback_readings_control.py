"""
Control of T135 (every reading of a word in the geometric read-back, geo_readback2 / geo_readback3 --readings):
when the true machine writes benches (e + X + e, X in k t p f s r d y) in another order than the first canonical
reading takes them (a bench eet, sh d e e), does the fixed reading (legacy, waves 1-3 as they ran) lose the plant,
and does reading every reading of a word (all) find it?

Texts    the full plants of waves 2 (2aq: plantA1-A3) and 3 (3aq: plantC1-C4) as the waves wrote them (the
         manuscript's shape, F 0.1, 4 % local slips, q a jump), in four forms of one written text:
           written   every word one reading, as the waves' plants were (legacy and all must read it alike);
           drawn     as the manuscript shows it: e + X + e together drawn as a bench with probability 0.5 and
                     read in every order (readback.drawn; the plants of a rerun under all);
           benches   every such run drawn as a bench (share 1): the hardest case for the fixed reading;
           shuffled  benches with its words dealt across the page (the negative: the order of the text gone).
Measure  per reader (legacy, all), the true machine only: its excess over its batch's 10 dealt wheels on which
         it picks qokar (the null by the same code, as the waves' power plants), z = excess / sd of the dealt
         wheels, its rank by score among the keys of its batch on the real wheel, the letters it reads back
         (decode, latin17.letters_back); gain = excess under all - excess under legacy; misread = words whose
         written reading is not the first canonical reading of what the page shows (legacy reads them wrong).
Null     the dealt wheels, read by the same reader.
Merges   nothing (a word step or a count moves the beak per end class of the readings under all).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback_readings_control.py --checkpoint checkpoints/geo_readback_readings_control.json > results/2026-10-30_geo_readback_readings_control/geo_readback_readings_control_run.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import numpy as np
from pathlib import Path
from box.wheel import readback
from box.plaintext import latin17
from box.score import search_result
from box.wheel import machine_spaces
from bruteforcers.geo_readback import geo_readback2 as g2
from bruteforcers.geo_readback import geo_readback3 as g3

from box import report
from box import control
from box import sources

SEED = 1350
DRAWS = 10
FORMS = ("written", "drawn", "benches", "shuffled")
PLANTS = (*(("2", name) for name in g2.PLANTS["2a"]), *(("3", name) for name in g3.PLANTS))
RULE = control.Rule(
    holds="gain > 0",
    checks=(
        control.Check("words of one reading read alike", ("written", "written verbose"), "|gain| <= 0.001", "every"),
        control.Check("drawn plants above their dealt wheels under all", ("drawn", "benches", "drawn verbose", "benches verbose"), "z all >= 3", "every"),
        control.Check("all reads the drawn plants back", ("drawn", "benches", "drawn verbose", "benches verbose"), "read back all >= 0.15", "every"),
        control.Check("all reads a letter plant of benches better than legacy", ("benches",), "gain > 0", "every"),
        control.Check("the shuffled text is not read back", ("shuffled", "shuffled verbose"), "read back all <= 0.1", "every"),
    ),
    power=None,
    show=("misread", "excess legacy", "excess all", "gain", "z legacy", "z all", "rank legacy", "rank all", "read back legacy", "read back all"),
    prediction="""\
written: legacy and all read it alike (gain 0, the same words); drawn and benches: under legacy the true machine
  loses excess on the words it misreads (a bench in another order than eet, sh with another sign or order than
  d e e) and reads less back; under all its excess stays near the written text's: gain > 0 on every plant of
  benches, about half of that on the drawn ones; all reads every drawn plant above its dealt wheels (z >= 3) and
  back (>= 0.15); the verbose plant (plantA3: a word a letter, no order inside it) gains least; shuffled: read back
  at chance (<= 0.1) under both, its excess far below the plant's (the wheel's vocabulary keeps some: Timm's floor).""",
    changes="""\
after a smoke run of plantA3 alone (verbose), before any letter plant was read: verbose reads every reading under
  legacy already (the best of them in every cell, as wave 1 built it), so there legacy against all is the best
  reading against their weighted mean, not one reading against all (plantA3 benches: gain -75.6 bits, z 12.8 ->
  14.3): the gain check covers the letter plants only, verbose rows are named apart and checked for the rest. The
  gain in bits under all carries the mean's dilution on words read right (at most log2 of their readings, on the
  dealt wheels alike); z beside.""",
)


def main() -> None:
    args = parse_args()
    page = readback.Page.of_f66r()
    box = control.Control("geo_readback_readings_control", RULE, measure, seed=SEED, script=__file__)
    print(box.header(sources.banner(*page.provenance)))
    world = readback.World.build()
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, box.sha)
    todo = [(wave, name, form) for wave, name in PLANTS if not args.plants or name in args.plants for form in FORMS]

    def checkpoint() -> None:
        if path is not None:
            search_result.save(path, record, push=args.job is not None)

    progress = report.Progress(report.job_name(path), total=len(todo), part="T135", unit="text", done=sum(f"{w} {n} {f}" in record["rows"] for w, n, f in todo), checkpoint=checkpoint)
    for wave, name, form in todo:
        key = f"{wave} {name} {form}"
        if key not in record["rows"]:
            record["rows"][key] = measure(texts(wave, name, form, page, world), random.Random(f"{SEED} {key}"))
            progress.advance(1, key)
        verbose = (g2.PLANTS["2a"][name] if wave == "2" else g3.PLANTS[name]).batch.unit == "verbose"
        box.candidate(f"{form} verbose" if verbose else form, f"{name} (wave {wave})", record["rows"][key], lambda values, rng: values)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(box.report())


def load(path: Path | None, registration: str) -> dict:
    """The rows this run already measured (a resumed job), only under the same registration."""
    if path is not None and path.exists():
        record = json.loads(path.read_text())
        if record.get("registration") == registration:
            return record
    return {"registration": registration, "rows": {}}


def texts(wave: str, name: str, form: str, page: readback.Page, world: readback.World) -> tuple:
    """(text, truth, machine, wave, misread, world): the plant written as its wave writes it, in the given form."""
    written, truth = g2.make_text(name, "2aq", page, world) if wave == "2" else g3.make_text(name, page, world)
    machine = g2.PLANTS["2a"][name] if wave == "2" else g3.PLANTS[name]
    words = [next(iter(word)) for word in written.words]
    rng = random.Random(f"{SEED} {name} {form}")
    if form == "written":
        text = written
    elif form == "drawn":
        text = written.with_lines(readback.drawn_lines(words, written))
    else:
        drawn = [readback.drawn(word, rng, share=1.0) for word in words]
        if form == "shuffled":
            rng.shuffle(drawn)
        lines, at = [], 0
        for line in written.lines:
            lines.append(drawn[at : at + len(line)])
            at += len(line)
        text = written.with_lines(lines)
    misread = sum(readback.Page.canonical(shown) != word for shown, word in zip(text.words, words))
    return text, truth, machine, wave, misread, world


def measure(data, rng: random.Random) -> dict[str, float]:
    text, truth, machine, wave, misread, world = data
    out: dict[str, float] = {"misread": misread}
    batch, member = machine.batch, machine.member
    for readings in readback.READINGS:
        if wave == "2":
            reader = g2.Reader(world, anchor=True, readings=readings)
            real = machine_spaces.Wheel(world.real)
            dealt = g2.DealtWheels(real)
            members = list(machine_spaces.space_members("2aq", batch.geometry))
        else:
            reader = g3.Reader3(world, anchor=True, readings=readings)
            real = g3.Wheel3(world.real)
            dealt = g3.DealtWheels(real)
            members = list(g3.space_members(batch.geometry))
        scores = reader.run(text, real, batch, members)[0]
        own = float(scores[members.index(member)])
        null = [float(reader.run(text, dealt.draw(batch, k), batch, [member])[0][0]) for k in range(1, DRAWS + 1)]
        decode = g2.decode if wave == "2" else g3.decode
        out |= {
            f"excess {readings}": own - float(np.mean(null)),
            f"z {readings}": (own - float(np.mean(null))) / float(np.std(null, ddof=1)),
            f"rank {readings}": int((scores > own).sum()) + 1,
            f"read back {readings}": latin17.letters_back(decode(text, reader, real, machine), truth.plain),
        }
    out["gain"] = out["excess all"] - out["excess legacy"]
    return out


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--plants", nargs="*", default=[], help="only these plants (plantA1 ... plantC4; none: all seven)")
    p.add_argument("--checkpoint", default=None)
    p.add_argument("--job", default=None)
    return p.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
