"""
Geometric search with reading back, wave 1 on f66r (RemoteFox's theory, remotefox/remotefox_teorie.md, "Jak se to
má vyzkoušet", 26 Oct 2026; where the controller's or Fable's messages differ, the page holds): does a machine of
the wheel f57v, worked by hand, read f66r back into Latin, its key read off the signs his reading of f66r writes
before its lines?

Machine   discs 12|34 or 1|2|34. The beak of ring 4 points at a row item (the state sigma, 68; 0 = the drawn
          position, beak 4 on beak 1 at ~308). A plain letter stands on the row of seventeen (ring 2) in the order
          of the alphabet from place 1 (o, the start line), clockwise or counter-clockwise (direction): 17 classes
          A B C D E F/P G H I L M N O R S T U (the page: f/p one place, i/j, u/v, k/q/c merged; and y -> i, w -> u,
          x z -> s); its place is taken in the 17 places clockwise from the beak. Output V1 ("o" + "daiin"): the
          glyph of ring 4 under the place (o l d r k m f p t y e s only) and a piece of ring 3; the reading takes
          the piece with the glyph or without it. Shape of the line, all equal: thread = the ray of the place;
          ruler = the ray or the other side; no line = the item the beak of ring 1 points at once the disc is
          turned so that the beak of ring 4 points at the place. Piece: the whole item, the half before the line,
          the half after it (cut at the nearest glyph boundary; an empty half is the whole item), the glyph on it.
Unit      letter (his model, main): a Latin word -> one cipher word, a piece for every letter. verbose (agent, the
          controller's first brief): a letter -> a whole cipher word. Not built: syllable, word -> word (nothing
          says where on the wheel a syllable or a word stands).
Step      the page's axis, after every letter: none = the sign's setting holds the line; one = one place; quarter =
          17 places; running = the units of the ring 1 item the beak points at. Driven by the text (RemoteFox 26 Oct:
          "the autokey seemed very likely to me ... these are examples, test more variants"; the agent's addition, a
          chosen subset):
          letter = after every letter by its order 1-17; after every word: length = by the units written,
          wordlast = by the place of the plain word's last letter, cipherlast = by the row place of the cipher
          word's last unit (0 off the row), cipherclass = one place when that unit is o l r k t. Not built: the
          first plain letter as the source (one more state dimension), the output ring turning instead of the
          inner disc (three discs), a quarter jump by class. The sense of the discs: 12|34 the inner disc turns and
          the beak goes clockwise on the row, 1|2|34 the row turns under the beak.
Key       one global rule sign -> setting: place = the beak on the sign's place 1-17 (o = place 1 = the drawn
          position, r its first place); ring4 = the inner disc turned so that the sign's item on ring 4 (the first
          clockwise from the beak) stands on the start line; order = the beak turned on by the sign's order 1-17.
          A sign the rule does not know (place, order: s sh air @195; ring4: sh air @169 @172 @195) leaves the
          state as it is. Setting: line (main) = every sign sets its own line, his pairing on paper
          (box.sources.f66r.blocks(by="paper"), f66r.paper_rows()); block = a block's first sign sets the beak, its
          second the origin of the alphabet, a third beside a line sets that line. The lone o of fary and doly:
          next (they belong to the next block / close the paragraph) or reset (the beak back to 0).
Reading   a share F = 0.1 of foreign units (box.control's with_foreign: a geometric run of book units before every
          unit of a piece; his theory has no filler, F small) and 4 % local slips. A word is read by a dynamic
          program over its units: every span is one piece with its foreign units (at most FOREIGN_SPAN x the piece
          + 2 units), P(span | piece) / P(span | book units); the pieces of a cell (beak, place) are those within
          TOL places of the line and the one the scribe takes there; the cell's best. A word may be a slip (ERR,
          its letters unknown). Manuscript words in their first canonical reading (letter unit) or every reading
          (verbose). The plain text runs across the cipher words (no space class).
Measure   log2 P(page | machine) / P(page | book units): the forward algorithm over (beak, class before) under a
          bigram model of Latin over the 17 classes of the row (box.sources.corpora, the plants' text held out).
          10368 machines (unit 2 x shape 3 x piece 4 x step 9 x setting 2 x rule 3 x lone o 2 x discs 2 x
          direction 2), each one setting: the page's. read = share of words its pieces explain better than a slip.
Languages beside, not the verdict (RemoteFox: "langdetect and look"; a general langdetect does not work on classes):
          the LANG_TOP machines with the best Latin score of every search, again under every period language of
          box.sources.corpora with Latin letters (75; same fold into the 17 classes, LANG_LETTERS letters each);
          the largest gain of a language over Latin on the same machine (the raw score favours permissive
          machines, the gain does not), the page's against every null draw's.
Nulls     NULL_PLAN, each draw the whole search (maximum over machines): signs = the signs dealt among blocks of
          the same size; wheel = the items of rings 1, 3, 4 dealt among the slots of their ring (geometry, row and
          beaks stay); lines = the lines dealt among the line slots. f66r: all three x 20; the plants and Timm:
          the wheel x 10 (Fable). Per family the excess of every machine over the mean of its draws (bits; not z,
          see statistic()), G = max excess, the null G of every draw against the others (leave one out, needs 3
          draws); a plant passes when the best machine has its key (true rank beside: a twin with a freer unit
          may stand before it). The page
          holds when G is above the largest null G in all three families (excess = the smallest margin); below
          half of its words read it is below resolution ('undecided'). The plants' rank must be in before the
          manuscript is read (two job files).
Control   box.control, rule and prediction registered first. Plants in the manuscript's shape (Fable; voynich-dev,
          the control): Latin held out of the model runs across the words, every cipher word is cut where it
          reaches the length in units of f66r's word in its place; f66r's lines under the plant's own column of
          signs (drawn from f66r's); 4 % local slips (box.control.scribe). plant = letter unit, half after, no step,
          rule place, F 0.1 (his main reading); plantF5 = the same at F 0.5 (where resolution ends, no check);
          plant2 = verbose, half after, autokey, rule ring4, 1|2|34 ccw, F 0.1. Negative: Timm's self-citation
          (self_citation.py) on f66r's lines.
Sieve     never the verdict, for the machines furthest above the dealt wheels: near neighbours, s-e (frame as a
          pair), lengths, the junction inside words against the seam table between words (I145; null: cuts one
          unit on), the seam between words against I145, edge = I(last unit; first unit of the next word) (Fable:
          under 0.15 bit no machine writes hands 2 and 3), outputs per letter (step none), the sign against the
          first unit of the k-th word (A23), f76r.3 written exactly. Mode `beside`: the machines that write f76r.3
          exactly from some Latin, start free, real wheel against dealt wheels.
Eyes      merge (and check) print f66r line by line for the READ_TOP machines furthest above the dealt wheels and
          for the best machine of every null family's best draw, in its best language: sign | word = classes.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback.py jobs   (geo_readback_jobs.txt first, then geo_readback_manuscript_jobs.txt)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback.py run --texts plant --searches real wheel:1 wheel:2 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback.py merge lamac_results/geo_readback_f66r_*.json > geo_readback_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/geo_readback.py check --texts plant --nulls 3   (all in one process)
"""

from __future__ import annotations

import sys
import json
import math
import base64
import time
import random
import argparse
import functools
import itertools
import numpy as np
import self_citation
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

from box import control
from box import sources
from box.sources import f66r
from box.sources import wheel as wheel_data

PAGE = "f66r"
NPOS = 68
NPLACE = 17
CLICK = 360 / NPOS
TOL = 1.0
ERR = 0.04
FOREIGN = 0.1
FOREIGN_SECOND = 0.5
SEED = 2610
MAX_LETTERS = 10
SLIP_LETTERS = 6
FOREIGN_SPAN = 3
LETTERS17 = "abcdefghilmnorstu"
FOLD17 = {
    "j": "i",
    "y": "i",
    "v": "u",
    "w": "u",
    "k": "c",
    "q": "c",
    "x": "s",
    "z": "s",
    "p": "f",
}
WRITABLE = frozenset("oldrkmfptyes")
LM_LETTERS = 3_000_000
PLANT_TEXT = "latin_bacon_secretum_secretorum"
UNIT_FLOOR = 1e-4
F76R3 = ("qokeey", "qokey", "qokeed", "okedy")
STATUS_DIR = Path("lamac_status")
LANG_LETTERS = 300_000
LANG_MIN_LETTERS = 20_000
LANG_CHARACTERS = 3_000_000
LANG_TOP = 10
READ_TOP = 20

UNITS_IN = ("letter", "verbose")
SHAPES = ("thread", "ruler", "beak")
PIECES = ("whole", "before", "after", "glyph")
STEPS = (
    "none",
    "one",
    "quarter",
    "running",
    "letter",
    "length",
    "wordlast",
    "cipherlast",
    "cipherclass",
)
WORD_STEPS = ("length", "wordlast", "cipherlast", "cipherclass")
AGENT_STEPS = ("letter", "length", "wordlast", "cipherlast", "cipherclass")
STEP_CLASS = frozenset("olrkt")
SETTINGS = ("line", "block")
RULES = ("place", "ring4", "order")
LONE = ("next", "reset")
DISCS = {"12|34": 1, "1|2|34": -1}
DIRECTIONS = (1, -1)
FAMILIES = ("signs", "wheel", "lines")
TEXTS = ("plant", "plantF5", "plant2", "timm", "manuscript")
NULL_PLAN = {
    "manuscript": (("signs", 20), ("wheel", 20), ("lines", 20)),
    "plant": (("wheel", 10),),
    "plantF5": (("wheel", 10),),
    "plant2": (("wheel", 10),),
    "timm": (("wheel", 10),),
}

RULE = control.Rule(
    holds="excess > 0",
    checks=(
        control.Check(
            "plants above the dealt wheels", ("plant", "plant2"), "excess > 0", "every"
        ),
        control.Check(
            "plant's best machine is its machine but the unit",
            ("plant", "plant2"),
            "same but unit >= 1",
            "every",
        ),
        control.Check(
            "plant's machine first in its unit",
            ("plant", "plant2"),
            "first in unit >= 1",
            "every",
        ),
        control.Check(
            "plants read back above chance",
            ("plant", "plant2"),
            "read back >= 0.15",
            "every",
        ),
        control.Check("timm not found", "timm", "excess <= 0", "every"),
    ),
    power=None,
    show=(
        "G",
        "excess",
        "rank",
        "same but unit",
        "first in unit",
        "true gap",
        "read back",
        "read",
    ),
    prediction=(
        "plant (letter unit, no step, the manuscript's shape) and plant2 (verbose, autokey), F 0.1, 4 % slips: their\n"
        "  key first by the excess over 10 dealt wheels, G above them, read back 0.2-0.5 of the letters (the machines are\n"
        "  lossy: one output stands for 1.1-2.6 letters at one beak position, more within the tolerance);\n"
        "plantF5 (as plant, F 0.5, read with F 0.1; no check, where resolution ends): its machine not first;\n"
        "timm: G inside the nulls of at least one family;\n"
        "the letter unit with a step per letter at F 0.1: one place and the running key resolvable; the autokey by\n"
        "  the letter on the edge (margin 0.6 bits among 48 keys): 'undecided', not 'no'; a quarter third; at F 0.5\n"
        "  below resolution (17th / 36th for one place / running key): nothing above the nulls says nothing there;\n"
        "the unit, letter against letter -> word, is not decided by the likelihood (nested models: the piece per letter\n"
        "  holds the word per letter, the freer one always scores higher on a text of the nested one); G against the\n"
        "  nulls stays over all machines, the best machine is reported without its unit, the unit as 'undecided';\n"
        "f66r: A23 (26 Oct): in the book the sign before a line pulls only the 2nd word (weakly the 3rd), so a\n"
        "  setting for the whole line has no support in the book; on f66r it is open (below the measure). Fable\n"
        "  13:02: the signs null will not tell f66r apart (few values, the column repeats): a limit of the page.\n"
        "  Fable on combinations: no step gives a word link like the manuscript only with tens of outputs a letter.\n"
        "  A23 (corrected): under the page x seam null only the first unit of the 2nd word is pulled (+3.2 sd); a\n"
        "  deterministic step keeps the sign's setting flat over the line, only a step driven by the text blurs it\n"
        "  after 2-3 words (RemoteFox: 'then something turns it, or you go on by some rules'); low weight, listed.\n"
        "  Below half of the words read: 'undecided', not 'no'. Mine: f66r inside the nulls."
    ),
    changes=(
        "probes before this run, on the true machine's batch only (48 keys), the letter unit with half after,\n"
        "  plants in the manuscript's shape (6.2 units a word): F 0.1: its own key first with a step per letter\n"
        "  (one place: margin 3.7 bits; running key: 1.5; autokey by the letter: 0.6) and with no step (5.1),\n"
        "  third with one quarter; F 0.5: first with no step, 2nd / 3rd with quarter / autokey, 17th and 36th\n"
        "  with one place / running key. Glyph pieces read back at chance even clean (2.5 letters an output at one\n"
        "  position, ~3x more within the tolerance). Plants were 36.6 units a word before the manuscript's shape.\n"
        "change after a look (smoke test, plant2, real wheel + 2 dealt wheels): the statistic is the excess in bits\n"
        "  over the mean of the draws, not z (the plant's machine was 1898th by z, 3rd by excess); the plant check\n"
        "  is: the best machine has the plant's key AND the plant's machine is within 1 bit of the best (machines\n"
        "  that read one-letter words alike score alike); true gap = best excess - the plant machine's excess.\n"
        "change after a look (Fable, the smoke test's true gap 16.9 bits): a plant passes when the best machine is its\n"
        "  machine in everything but the unit (key, step, shape, piece), its machine is first among the machines of\n"
        "  its unit, and it reads back at least 0.15; true gap printed beside, without a threshold."
    ),
)


def main() -> None:
    args = parse_args()
    if args.mode == "check":
        check(args)
    elif args.mode == "run":
        run(args)
    elif args.mode == "merge":
        merge(args)
    elif args.mode == "beside":
        beside(args)
    elif args.mode == "jobs":
        jobs(args)


def check(args: argparse.Namespace) -> None:
    """The texts against the three null families, every search over every machine, in one process."""
    page = Page.of_f66r()
    run_box = control.Control("geo_readback", RULE, measure, seed=SEED, script=__file__)
    print(run_box.header(sources.banner(*page.provenance)))
    world = World.build()
    print(describe(page, world, args), flush=True)

    texts = {name: make_text(name, page, world) for name in args.texts}
    plans = {
        name: [(family, args.nulls or draws) for family, draws in NULL_PLAN[name]]
        for name in texts
    }
    progress = Progress(
        status_name(args),
        sum(1 + sum(draws for _, draws in plan) for plan in plans.values())
        * len(BATCHES),
    )
    reader = Reader(world, args.tol, progress)
    for name, (text, truth) in texts.items():
        found = {"real": reader.search(text, world.real, name)}
        for family, draws in plans[name]:
            found[family] = [
                reader.search(
                    *null_draw(family, text, world.real, k), f"{name} {family} {k}"
                )
                for k in range(1, draws + 1)
            ]
        data = (found, text, truth, reader)
        row = (
            run_box.manuscript(name, data)
            if name == "manuscript"
            else run_box.candidate(name, name, data)
        )
        if truth is not None:
            row.values.update(plant_values(found, truth))
        if name == "manuscript":
            print(
                "best machine of f66r, unit undecided (nested models): "
                + without_unit(
                    MACHINES[
                        int(
                            excesses(
                                found["real"].scores,
                                np.array([r.scores for r in found["wheel"]]),
                            ).argmax()
                        )
                    ]
                )
            )
        print(
            f"\n{name}"
            + (f" (true machine: {truth.machine.describe()})" if truth else "")
            + ": "
            + ", ".join(f"{k} {fmt(v)}" for k, v in row.values.items())
        )
        print(top_table(found, text, truth, reader), flush=True)
        print(languages_report(found), flush=True)
        if name == "manuscript":
            print(sieve_report(found, text, world), flush=True)
            print(reading_report(found, text, reader, name), flush=True)
    progress.finish()
    print(run_box.report())


def run(args: argparse.Namespace) -> None:
    """
    A pool piece: some searches of one text (real, family:draw ...), every one's scores and read shares into the
    checkpoint (the runner's --checkpoint; too big for the output of a job).
    """
    page = Page.of_f66r()
    run_box = control.Control("geo_readback", RULE, measure, seed=SEED, script=__file__)
    print(run_box.header(sources.banner(*page.provenance)))
    world = World.build()
    text, _ = make_text(args.texts[0], page, world)
    progress = Progress(status_name(args), len(args.searches) * len(BATCHES))
    reader = Reader(world, args.tol, progress)
    record = {"text": args.texts[0], "registration": run_box.sha, "searches": {}}
    for search in args.searches:
        family, _, draw = search.partition(":")
        unit, table = (
            (text, world.real)
            if family == "real"
            else null_draw(family, text, world.real, int(draw))
        )
        result = reader.search(unit, table, f"{args.texts[0]} {search}")
        record["searches"][search] = {
            "scores": encode(result.scores),
            "read": encode(result.read),
            "seconds": round(result.seconds, 1),
            "languages": result.languages,
        }
        print(
            f"{search}: best {result.scores.max():.1f} ({MACHINES[int(result.scores.argmax())].describe()}), {result.seconds:.0f} s",
            flush=True,
        )
    progress.finish()
    record["finished"] = True
    if args.checkpoint:
        save(Path(args.checkpoint), record, push=args.job is not None)


def merge(args: argparse.Namespace) -> None:
    """The verdict from the pieces' checkpoints: every text's real search against its three null families."""
    page = Page.of_f66r()
    run_box = control.Control("geo_readback", RULE, measure, seed=SEED, script=__file__)
    print(run_box.header(sources.banner(*page.provenance)))
    world = World.build()
    collected: dict[str, dict[str, SearchResult]] = {}
    for path in args.files:
        record = json.loads(Path(path).read_text())
        if record.get("registration") != run_box.sha:
            raise ValueError(
                f"{path}: registered under another rule ({str(record.get('registration'))[:12]})"
            )
        for search, found in record["searches"].items():
            collected.setdefault(record["text"], {})[search] = SearchResult(
                search,
                decode_array(found["scores"]),
                decode_array(found["read"]),
                found["seconds"],
                found.get("languages", []),
            )
    reader = Reader(world, args.tol, Progress(None, 0))
    for name in TEXTS:
        if name not in collected or "real" not in collected[name]:
            continue
        text, truth = make_text(name, page, world)
        searches = collected[name]
        found = {"real": searches["real"]} | {
            family: [
                searches[key]
                for key in sorted(searches, key=lambda k: int(k.partition(":")[2] or 0))
                if key.startswith(family + ":")
            ]
            for family, _ in NULL_PLAN[name]
        }
        data = (found, text, truth, reader)
        row = (
            run_box.manuscript(name, data)
            if name == "manuscript"
            else run_box.candidate(name, name, data)
        )
        if truth is not None:
            row.values.update(plant_values(found, truth))
        if name == "manuscript":
            print(
                "best machine of f66r, unit undecided (nested models): "
                + without_unit(
                    MACHINES[
                        int(
                            excesses(
                                found["real"].scores,
                                np.array([r.scores for r in found["wheel"]]),
                            ).argmax()
                        )
                    ]
                )
            )
        print(f"\n{name}: " + ", ".join(f"{k} {fmt(v)}" for k, v in row.values.items()))
        print(top_table(found, text, truth, reader), flush=True)
        print(languages_report(found), flush=True)
        if name == "manuscript":
            print(sieve_report(found, text, world), flush=True)
            print(reading_report(found, text, reader, name), flush=True)
    print(run_box.report())


def plant_values(found: dict, truth: Truth) -> dict[str, float]:
    """
    The plant check beside measure() (whose source label_readback registers), by the excess over the dealt wheels:
    same but unit = the best machine is the plant's in everything but the unit; first in unit = the plant's
    machine is the best of its unit; true gap = best excess - the plant machine's, bits (printed, no threshold).
    """
    wheel = excesses(found["real"].scores, np.array([r.scores for r in found["wheel"]]))
    k = MACHINES.index(truth.machine)
    best = MACHINES[int(wheel.argmax())]
    unit = np.array(
        [machine.batch.unit == truth.machine.batch.unit for machine in MACHINES]
    )
    same = (
        best.member == truth.machine.member
        and best.batch.shape == truth.machine.batch.shape
        and best.batch.piece == truth.machine.batch.piece
        and best.batch.step == truth.machine.batch.step
    )
    return {
        "same but unit": int(same),
        "first in unit": int(wheel[k] >= wheel[unit].max()),
        "true gap": float(wheel.max() - wheel[k]),
    }


def without_unit(machine: Machine) -> str:
    """The best machine of the manuscript as reported: the unit is not decided by the likelihood (nested models)."""
    return machine.describe().replace(f"{machine.batch.unit} ", "unit undecided, ", 1)


def save(path: Path, record: dict, push: bool) -> None:
    """The finished record onto the disk, and into the store when it runs as a pool job (as solver_kolo.save)."""
    data = json.dumps(record).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    if push:
        from box.job import push_checkpoint_bytes

        push_checkpoint_bytes(path.stem, data, force=True)


def encode(values: np.ndarray) -> str:
    return base64.b64encode(values.astype(np.float32).tobytes()).decode()


def decode_array(text: str) -> np.ndarray:
    return np.frombuffer(base64.b64decode(text), dtype=np.float32).astype(np.float64)


def beside(args: argparse.Namespace) -> None:
    """The s-e of every machine's Latin against the hands', and the machines that write f76r.3."""
    page = Page.of_f66r()
    print(sources.banner(*page.provenance))
    world = World.build()
    print(f76r_report(world, args), flush=True)


def jobs(args: argparse.Namespace) -> None:
    """
    Two job files (not queued): first the controls (the plants and Timm with their dealt wheels: the plant's rank
    must be in before the manuscript is read), then f66r with its three null families and `beside`.
    """
    sets = {
        args.out: [name for name in TEXTS if name != "manuscript"],
        args.out_manuscript: ["manuscript"],
    }
    for path, names in sets.items():
        out = []
        for name in names:
            searches = ["real"] + [
                f"{family}:{k}"
                for family, draws in NULL_PLAN[name]
                for k in range(1, (args.nulls or draws) + 1)
            ]
            for part, k in enumerate(range(0, len(searches), args.per_job)):
                chunk = searches[k : k + args.per_job]
                out.append(
                    f"geo_readback: run --texts {name} --searches {' '.join(chunk)} --job geo_readback_f66r_{name}_{part:02d}"
                )
        if "manuscript" in names:
            out.append("geo_readback: beside --job geo_readback_f66r_beside")
        Path(path).write_text("\n".join(out) + "\n")
        print(f"{len(out)} jobs -> {path}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("mode", choices=("check", "run", "merge", "beside", "jobs"))
    p.add_argument("files", nargs="*", help="merge: the checkpoints of the pieces")
    p.add_argument(
        "--searches",
        nargs="+",
        default=["real"],
        help="run: real, signs:K, wheel:K, lines:K",
    )
    p.add_argument("--per-job", type=int, default=2, help="jobs: searches a job")
    p.add_argument("--out-manuscript", default="geo_readback_manuscript_jobs.txt")
    p.add_argument("--checkpoint", default=None)
    p.add_argument("--texts", nargs="+", default=list(TEXTS), choices=TEXTS)
    p.add_argument(
        "--nulls",
        type=int,
        default=0,
        help="draws of every null family (0: NULL_PLAN, the manuscript 3 x 20, the plants and Timm the wheel x 10)",
    )
    p.add_argument(
        "--tol", type=float, default=TOL, help="tolerance in places of the row"
    )
    p.add_argument("--out", default="geo_readback_jobs.txt")
    p.add_argument("--job", default=None)
    return p.parse_args()


def status_name(args: argparse.Namespace) -> str | None:
    """--job in the pool; a try runs its script as <try name>.py, so there the script's own name is the job."""
    if args.job:
        return args.job
    stem = Path(sys.argv[0]).stem
    return stem if stem.startswith("try_") else None


@dataclass(frozen=True)
class Batch:
    """What decides the reading tables and the dynamic program: the machines of a batch differ in the key only."""

    unit: str
    shape: str
    piece: str
    step: str


@dataclass(frozen=True)
class Member:
    discs: str
    setting: str
    rule: str
    lone: str
    direction: int

    @property
    def sense(self) -> int:
        return DISCS[self.discs]


@dataclass(frozen=True)
class Machine:
    batch: Batch
    member: Member

    def describe(self) -> str:
        b, m = self.batch, self.member
        step = f"{b.step} (agent)" if b.step in AGENT_STEPS else b.step
        return f"{b.unit} {b.shape} {b.piece} step {step} | {m.setting} {m.rule} lone {m.lone} {m.discs} {'cw' if m.direction == 1 else 'ccw'}"


BATCHES = tuple(
    Batch(*values) for values in itertools.product(UNITS_IN, SHAPES, PIECES, STEPS)
)
MEMBERS = tuple(
    Member(*values)
    for values in itertools.product(DISCS, SETTINGS, RULES, LONE, DIRECTIONS)
)
HALF = len(MEMBERS) // 2
MACHINES = tuple(Machine(b, m) for b in BATCHES for m in MEMBERS)


@dataclass
class World:
    """What every search shares: the Latin model, the book's units, the real wheel, the book."""

    lm: LatinModel
    units: UnitModel
    real: WheelTable
    book: control.Book

    @classmethod
    def build(cls) -> World:
        rng = random.Random(SEED)
        book = control.Book.of(control.hands(which=("1", "2", "3")), rng)
        return cls(
            LatinModel.trained(PLANT_TEXT), UnitModel.of(book), WheelTable.real(), book
        )


@dataclass(frozen=True)
class Truth:
    machine: Machine
    plain: list[tuple[int, ...]]


def make_text(name: str, page: Page, world: World) -> tuple[Page, Truth | None]:
    """
    f66r, Timm on its lines and signs, or a plant in the manuscript's shape on its lines under its own column of
    signs: the plain text runs across the words, every cipher word is cut where it reaches the length in units
    of f66r's word in its place (the letter unit; verbose writes a word a letter anyway).

    Raises:
        ValueError: An unknown text.
    """
    if name == "manuscript":
        return page, None
    if name == "timm":
        return page.with_lines(timm_lines(page, random.Random(SEED + 101))), None
    if name not in ("plant", "plantF5", "plant2"):
        raise ValueError(f"unknown text {name!r}")

    rng = random.Random(SEED + TEXTS.index(name))
    if name == "plant2":
        machine = Machine(
            Batch("verbose", "thread", "after", "letter"),
            Member("1|2|34", "line", "ring4", "reset", -1),
        )
        plain = [(letter,) for letter in world.lm.letters_of(PLANT_TEXT, page.size)]
        lengths = None
    else:
        machine = Machine(
            Batch("letter", "thread", "after", "none"),
            Member("12|34", "line", "place", "next", 1),
        )
        plain = [(letter,) for letter in world.lm.letters_of(PLANT_TEXT, 8 * page.size)]
        lengths = [len(Page.canonical(word)) for word in page.words]
    column = page.with_signs([rng.choice(page.row_sign) for _ in page.row_sign])
    spec = control.PlantSpec(
        phi=0.0, errors=ERR, foreign=FOREIGN_SECOND if name == "plantF5" else FOREIGN
    )
    grouped: list[tuple[int, ...]] = []
    written = forward(
        column,
        world.real,
        machine,
        plain,
        lambda word: control.plant.scribe((), word, world.book, spec, rng),
        lengths=lengths,
        grouped=grouped,
    )
    return column.with_lines(laid_out(written, column)), Truth(machine, grouped)


def null_draw(
    family: str, page: Page, real: WheelTable, k: int
) -> tuple[Page, WheelTable]:
    """One draw of a null family (the same draws for every text)."""
    rng = random.Random(SEED + 1000 * (FAMILIES.index(family) + 1) + k)
    if family == "signs":
        return page.with_block_signs_dealt(rng), real
    if family == "wheel":
        return page, real.shuffled(rng, f"null{k}")
    lines = list(page.lines)
    rng.shuffle(lines)
    return page.with_lines(lines), real


def forward(
    page: Page,
    table: WheelTable,
    machine: Machine,
    plain: list[tuple[int, ...]],
    write=lambda word: word,
    pieces_log: list | None = None,
    lengths: list[int] | None = None,
    grouped: list | None = None,
) -> list[tuple[str, ...]]:
    """
    The machine writing plain words (tuples of letters): one cipher word per plain word, a piece per letter (the
    letter unit; verbose: the plain words are single letters). With `lengths` the plain text is one stream (the
    words of `plain` joined) and a cipher word takes letters while the next piece brings it nearer to lengths[t]
    units (the manuscript's shape); `grouped` gets the letters every cipher word took. The piece at the line's
    exact angle; the glyph of ring 4 in front only in verbose.
    """
    b, m = machine.batch, machine.member
    reset, turn, origin = page.events(table, m)
    stream = (
        [letter for word in plain for letter in word] if lengths is not None else []
    )
    at = 0
    out = []
    sigma = 0
    for t in range(len(lengths) if lengths is not None else len(plain)):
        if reset[t] >= 0:
            sigma = int(reset[t])
        sigma = (sigma + int(turn[t])) % NPOS
        word: tuple[int, ...] = ()
        written: tuple[str, ...] = ()
        cut: list[tuple[str, ...]] = []
        letters = iter(plain[t]) if lengths is None else None
        while True:
            letter = next(letters, None) if lengths is None else stream[at]
            if letter is None:
                break
            piece = letter_output(table, b, int(origin[t]), m.direction, letter, sigma)
            if (
                lengths is not None
                and written
                and len(written) + len(piece) - lengths[t] > lengths[t] - len(written)
            ):
                break
            if lengths is not None:
                at += 1
            word += (letter,)
            written += piece
            cut.append(piece)
            sigma = (
                table.run_move(sigma, m.sense)
                if b.step == "running"
                else (sigma + m.sense * step_size(b.step, letter)) % NPOS
            )
            if lengths is not None and len(written) >= lengths[t]:
                break
        out.append(write(written))
        if pieces_log is not None:
            pieces_log.append(cut)
        if grouped is not None:
            grouped.append(word)
        sigma = (
            sigma
            + m.sense
            * word_move(
                b.step,
                out[-1],
                (int(origin[t]) + m.direction * word[-1]) % NPLACE,
                table,
            )
        ) % NPOS
    return out


def letter_output(
    table: WheelTable,
    batch: Batch,
    origin: int,
    direction: int,
    letter: int,
    sigma: int,
) -> tuple[str, ...]:
    """What the scribe writes for one letter with the beak at sigma: the piece on the line (and the ring 4 glyph in verbose)."""
    offset = (origin + direction * letter - sigma) % NPLACE
    psi = float(table.lines(batch.shape)[0][sigma, offset])
    glyph = table.ring4_glyph(psi) if batch.unit == "verbose" else None
    return ((glyph,) if glyph else ()) + table.pieces(batch.piece).pick(psi)


def step_size(step: str, letter: int) -> int:
    """The beak's move after a letter (running: table.run_move); the steps of WORD_STEPS move after the word (word_move)."""
    return {
        "none": 0,
        "one": 1,
        "quarter": NPLACE,
        "running": 0,
        "letter": letter + 1,
    }.get(step, 0)


def word_move(
    step: str, written: tuple[str, ...], last_place: int, table: WheelTable
) -> int:
    """
    The beak's move after a word, driven by the text: length = the units written; wordlast = the place on the row
    of the plain word's last letter; cipherlast = the row place of the cipher word's last unit (0 off the row);
    cipherclass = one place when that unit is one of o l r k t (places 0 1 3 6 10).
    """
    if step == "length":
        return len(written)
    if step == "wordlast":
        return last_place
    if step == "cipherlast":
        return table.place_of(written[-1]) or 0 if written else 0
    if step == "cipherclass":
        return int(bool(written) and written[-1] in STEP_CLASS)
    return 0


@dataclass
class LanguageModels:
    """
    A bigram model over the 17 classes of the row for every period language of box.sources.corpora that keeps at
    least LANG_MIN_LETTERS letters after the fold (scripts without Latin letters fall out); Latin without the
    plants' text. Rows of unigram / bigram are the languages.
    """

    names: list[str]
    unigram: np.ndarray
    bigram: np.ndarray
    _powers: dict = field(default_factory=dict, repr=False)

    @classmethod
    def trained(cls) -> LanguageModels:
        names, unigrams, bigrams = [], [], []
        for language in sources.corpora.languages():
            counts = np.full((NPLACE, NPLACE), 0.5)
            single = np.full(NPLACE, 0.5)
            previous, taken, read = None, 0, 0
            for line in sources.corpora.words(
                language,
                tokenizer="model",
                held_out=PLANT_TEXT if language == "latin" else None,
            ):
                text = "".join(line)
                read += len(text)
                for letter in fold(text):
                    single[letter] += 1
                    if previous is not None:
                        counts[previous, letter] += 1
                    previous = letter
                    taken += 1
                if taken >= LANG_LETTERS or read >= LANG_CHARACTERS:
                    break
            if taken < LANG_MIN_LETTERS:
                continue
            names.append(language)
            unigrams.append(single / single.sum())
            bigrams.append(counts / counts.sum(1, keepdims=True))
        return cls(
            names,
            np.array(unigrams, dtype=np.float32),
            np.array(bigrams, dtype=np.float32),
        )

    def power(self, k: int) -> np.ndarray:
        if k not in self._powers:
            self._powers[k] = np.array(
                [np.linalg.matrix_power(b.astype(np.float64), k) for b in self.bigram],
                dtype=np.float32,
            )
        return self._powers[k]

    def one(self, name: str) -> SimpleModel:
        k = self.names.index(name)
        return SimpleModel(np.log2(self.unigram[k]), np.log2(self.bigram[k]))


@dataclass
class SimpleModel:
    """One language for decode(): log2 unigram and bigram over the 17 classes."""

    unigram: np.ndarray
    bigram: np.ndarray


def language_pass(
    page: Page,
    table: WheelTable,
    machine: Machine,
    models: LanguageModels,
    reader: Reader,
) -> np.ndarray:
    """log2 P(page | machine) / P(page | book units) of one machine under every language at once (rows = languages)."""
    b, m = machine.batch, machine.member
    spans = reader.span_table(page, table, b)
    reset, turn, origin = page.events(table, m)
    rows = len(models.names)
    alpha = np.zeros((rows, NPOS, NPLACE), dtype=np.float32)
    alpha[:, 0, :] = models.unigram
    total = np.zeros(rows)
    beaks = np.arange(NPOS)[:, None]
    lengths = ((1, 1.0),) if b.unit == "verbose" else reader.world.lm.slip_lengths
    for t in range(page.size):
        if reset[t] >= 0:
            mass = alpha.sum(1)
            alpha = np.zeros_like(alpha)
            alpha[:, reset[t]] = mass
        if turn[t]:
            alpha = np.roll(alpha, int(turn[t]), 1)
        places = (int(origin[t]) + m.direction * np.arange(NPLACE)) % NPLACE
        cells = (beaks * NPLACE + (places[None, :] - beaks) % NPLACE).reshape(-1)
        word = spans[page.type_of[t]]
        layers: list[np.ndarray | None] = [alpha] + [None] * word.length
        for a in range(word.length):
            if layers[a] is None or a not in word.starts:
                continue
            before = layers[a] @ models.bigram
            for end, weights in word.starts[a]:
                moved = moved_rows(
                    before * weights.reshape(-1)[cells].reshape(NPOS, NPLACE),
                    b.step,
                    m.sense,
                    1,
                    table,
                )
                layers[end] = moved if layers[end] is None else layers[end] + moved
        found = (
            layers[word.length]
            if layers[word.length] is not None
            else np.zeros_like(alpha)
        )
        slip = np.zeros_like(alpha)
        for k, share in lengths:
            letters = alpha @ models.power(k)
            if b.step == "letter" and k > 1:
                slip += share * np.broadcast_to(
                    letters.sum(1, keepdims=True) / NPOS, letters.shape
                )
            else:
                slip += share * moved_rows(letters, b.step, m.sense, k, table)
        mass = found + ERR * slip
        scale = mass.sum((1, 2), dtype=np.float64)
        total += np.log2(scale)
        alpha = (mass / scale[:, None, None]).astype(np.float32)
        if b.step in WORD_STEPS:
            written = Page.canonical(page.words[t])
            if b.step == "wordlast":
                alpha = np.take_along_axis(
                    alpha,
                    np.broadcast_to(
                        ((beaks - m.sense * places[None, :]) % NPOS)[None], alpha.shape
                    ),
                    1,
                )
            else:
                alpha = np.roll(
                    alpha, m.sense * word_move(b.step, written, 0, table), 1
                )
    return total


def moved_rows(
    mass: np.ndarray, step: str, sense: int, repeat: int, table: WheelTable
) -> np.ndarray:
    """language_pass(): the rows' mass after the beak moves by `repeat` letters of the step, one sense for all rows."""
    if step == "running":
        return (
            mass.transpose(0, 2, 1) @ table.running_matrix(sense, repeat).T
        ).transpose(0, 2, 1)
    move = (
        "letter"
        if step == "letter"
        else {"one": repeat, "quarter": NPLACE * repeat}.get(step, 0)
    )
    if move == 0:
        return mass
    flat = mass.reshape(len(mass), -1)
    return flat.take(source_index(move, sense), axis=1).reshape(mass.shape)


def language_top(
    page: Page,
    table: WheelTable,
    scores: np.ndarray,
    models: LanguageModels,
    reader: Reader,
) -> list[list]:
    """For the LANG_TOP machines with the highest score under Latin: [machine, best language, its score, Latin score]."""
    out = []
    for k in np.argsort(-scores)[:LANG_TOP]:
        values = language_pass(page, table, MACHINES[int(k)], models, reader)
        best = int(values.argmax())
        out.append(
            [
                int(k),
                models.names[best],
                round(float(values[best]), 2),
                round(float(scores[k]), 2),
            ]
        )
    return out


class Reader:
    """Reads pages back with every machine: the span tables per (wheel, shape, piece) and the batched forward pass."""

    def __init__(
        self, world: World, tol: float, progress: Progress, foreign: float = FOREIGN
    ) -> None:
        self.world = world
        self.tol = tol
        self.foreign = foreign
        self.progress = progress
        self._languages: LanguageModels | None = None
        self.ratio: dict[tuple, float] = {}

    @property
    def languages(self) -> LanguageModels:
        if self._languages is None:
            self._languages = LanguageModels.trained()
        return self._languages

    def search(self, page: Page, table: WheelTable, label: str) -> SearchResult:
        scores = np.empty(len(MACHINES))
        read = np.empty(len(MACHINES))
        started = time.time()
        for k, batch in enumerate(BATCHES):
            total, explained = self.run_batch(page, table, batch)
            scores[k * len(MEMBERS) : (k + 1) * len(MEMBERS)] = total
            read[k * len(MEMBERS) : (k + 1) * len(MEMBERS)] = explained.mean(1)
            self.progress.advance(1, label)
        languages = language_top(page, table, scores, self.languages, self)
        return SearchResult(table.name, scores, read, time.time() - started, languages)

    def run_batch(
        self, page: Page, table: WheelTable, batch: Batch
    ) -> tuple[np.ndarray, np.ndarray]:
        """The forward pass of the 48 machines of a batch: log2 likelihood ratio and the words explained."""
        lm = self.world.lm
        spans = self.span_table(page, table, batch)
        keys = KeyArrays.of(page, table)
        size = len(MEMBERS)
        alpha = np.zeros((size, NPOS, NPLACE), dtype=np.float32)
        alpha[:, 0, :] = lm.p_unigram
        total = np.zeros(size)
        explained = np.zeros((size, page.size), dtype=bool)
        for t in range(page.size):
            alpha = keys.apply(alpha, t)
            cells = keys.cells(t)
            word = spans[page.type_of[t]]
            n = word.length
            layers: list[np.ndarray | None] = [alpha] + [None] * n
            for a in range(n):
                if layers[a] is None or a not in word.starts:
                    continue
                before = layers[a] @ lm.p_bigram
                for b, weights in word.starts[a]:
                    moved = shifted(
                        before * weights.reshape(-1).take(cells),
                        batch.step,
                        keys.sense,
                        0,
                        table=table,
                    )
                    layers[b] = moved if layers[b] is None else layers[b] + moved
            found = layers[n] if layers[n] is not None else np.zeros_like(alpha)
            slip = ERR * self.slip(alpha, batch, keys.sense, n, table)
            mass = found + slip
            scale = mass.sum((1, 2), dtype=np.float64)
            total += np.log2(scale)
            explained[:, t] = found.sum((1, 2)) > slip.sum((1, 2))
            alpha = word_shifted(
                (mass / scale[:, None, None]).astype(np.float32),
                batch.step,
                keys,
                t,
                page.canonical(page.words[t]),
                table,
            )
        return total, explained

    def slip(
        self,
        alpha: np.ndarray,
        batch: Batch,
        sense: np.ndarray,
        units: int,
        table: WheelTable,
    ) -> np.ndarray:
        """A word the scribe slipped on: its letters unknown (1 in verbose, by Latin word lengths else), the beak moved accordingly."""
        lm = self.world.lm
        lengths = ((1, 1.0),) if batch.unit == "verbose" else lm.slip_lengths
        out = np.zeros_like(alpha)
        for k, share in lengths:
            letters = alpha @ lm.power(k)
            if batch.step == "letter" and k > 1:
                out += share * np.broadcast_to(
                    letters.sum(1, keepdims=True) / NPOS, letters.shape
                )
                continue
            out += share * shifted(letters, batch.step, sense, 0, repeat=k, table=table)
        return out

    def span_table(
        self, page: Page, table: WheelTable, batch: Batch
    ) -> list[WordSpans]:
        """For every word type of the page: the spans of its units and, for each, the weight of every cell (beak, offset)."""
        key = (batch.unit, batch.shape, batch.piece, self.tol, self.foreign)
        if key not in table.spans:
            table.spans.clear()
            self.ratio.clear()
        known = table.spans.setdefault(key, {})
        cells = table.cells(batch.shape, batch.piece, self.tol)
        for readings in page.types:
            if readings not in known:
                known[readings] = self.word_spans(readings, cells, batch.unit)
        return [known[readings] for readings in page.types]

    def word_spans(self, readings: frozenset, cells: Cells, unit: str) -> WordSpans:
        units = Page.canonical(readings)
        if unit == "verbose":
            vector = np.max(
                [cells.weights(reading, self.span_ratio) for reading in readings], 0
            )
            return WordSpans(
                len(units), {0: [(len(units), vector)]} if vector.any() else {}
            )
        starts: dict[int, list] = {}
        for a in range(len(units)):
            for b in range(a + 1, min(len(units), a + cells.longest_span) + 1):
                vector = cells.weights(units[a:b], self.span_ratio)
                if vector.any():
                    starts.setdefault(a, []).append((b, vector))
        return WordSpans(len(units), starts)

    def span_ratio(self, span: tuple[str, ...], core: tuple[str, ...]) -> float:
        """P(span | the scribe wrote core with foreign units) / P(span | book units), cached."""
        key = (span, core)
        if key not in self.ratio:
            self.ratio[key] = with_foreign(span, core, self.foreign, self.world.units)
        return self.ratio[key]


def shifted(
    mass: np.ndarray,
    step: str,
    sense: np.ndarray,
    length: int,
    repeat: int = 1,
    table: WheelTable | None = None,
) -> np.ndarray:
    """
    The mass (members, beak, letter) after the beak moves: by the step of every letter in the sense of its discs.
    The members run 12|34 (sense +1) first, 1|2|34 (sense -1) second, half and half. The running key moves the
    beak by the units of the ring 1 item it points at (table.running), `repeat` times.
    """
    if step == "running":
        out = np.empty_like(mass)
        out[:HALF] = (
            mass[:HALF].transpose(0, 2, 1) @ table.running_matrix(1, repeat).T
        ).transpose(0, 2, 1)
        out[HALF:] = (
            mass[HALF:].transpose(0, 2, 1) @ table.running_matrix(-1, repeat).T
        ).transpose(0, 2, 1)
        return out
    move = (
        "letter"
        if step == "letter"
        else {"one": repeat, "quarter": NPLACE * repeat}.get(step, length * repeat)
    )
    if move == 0:
        return mass
    flat = mass.reshape(len(mass), -1)
    out = np.empty_like(flat)
    out[:HALF] = flat[:HALF].take(source_index(move, 1), axis=1)
    out[HALF:] = flat[HALF:].take(source_index(move, -1), axis=1)
    return out.reshape(mass.shape)


def word_shifted(
    mass: np.ndarray,
    step: str,
    keys: KeyArrays,
    t: int,
    written: tuple[str, ...],
    table: WheelTable,
) -> np.ndarray:
    """The mass after the move a word makes (WORD_STEPS); wordlast moves every column by the place of its letter."""
    if step not in WORD_STEPS:
        return mass
    if step != "wordlast":
        return shifted(mass, "uniform", keys.sense, word_move(step, written, 0, table))
    places = (
        keys.origin[:, t, None] + keys.direction[:, None] * np.arange(NPLACE)[None, :]
    ) % NPLACE
    source = (
        np.arange(NPOS)[None, :, None] - keys.sense[:, None, None] * places[:, None, :]
    ) % NPOS
    return np.take_along_axis(mass, source, 1)


@functools.cache
def source_index(move, sense: int) -> np.ndarray:
    """For a move of the beak (places, or "letter": by the order of the letter), where every (beak, letter) cell comes from, flat."""
    beaks = np.arange(NPOS)[:, None]
    letters = np.arange(NPLACE)[None, :]
    step = letters + 1 if move == "letter" else move
    return (((beaks - sense * step) % NPOS) * NPLACE + letters).reshape(-1)


def with_foreign(
    span: tuple[str, ...], core: tuple[str, ...], share: float, units: UnitModel
) -> float:
    """
    P(span | core written with a geometric run of foreign book units before every unit) / P(span | book units):
    a foreign unit costs share, a unit of the core (1 - share) / q(unit); nothing foreign after the last unit.
    """
    n, m = len(span), len(core)
    if m > n or span[-1] != core[-1]:
        return 0.0
    row = [1.0] + [0.0] * m
    for i in range(n):
        new = [0.0] * (m + 1)
        for k in range(m):
            x = row[k]
            if not x:
                continue
            new[k] += x * share
            if span[i] == core[k]:
                new[k + 1] += x * (1 - share) / units.p(span[i])
        row = new
    return row[m]


@dataclass
class WordSpans:
    length: int
    starts: dict[int, list[tuple[int, np.ndarray]]]


class KeyArrays:
    """The key of the 48 members of a batch as arrays over (member, word): reset, turn, origin; sense, direction."""

    def __init__(self, page: Page, table: WheelTable) -> None:
        events = [page.events(table, member) for member in MEMBERS]
        self.reset = np.array([e[0] for e in events])
        self.turn = np.array([e[1] for e in events])
        self.origin = np.array([e[2] for e in events])
        self.sense = np.array([member.sense for member in MEMBERS])
        if not (self.sense[:HALF] == 1).all() or not (self.sense[HALF:] == -1).all():
            raise ValueError("the members must run sense +1 first, -1 second")
        self.direction = np.array([member.direction for member in MEMBERS])
        self.rows = np.arange(len(MEMBERS))

    @classmethod
    def of(cls, page: Page, table: WheelTable) -> KeyArrays:
        key = (id(page), table.name)
        if key not in table.keys:
            table.keys.clear()
            table.keys[key] = cls(page, table)
        return table.keys[key]

    def apply(self, alpha: np.ndarray, t: int) -> np.ndarray:
        reset = self.reset[:, t] >= 0
        if reset.any():
            alpha = alpha.copy()
            rows = self.rows[reset]
            mass = alpha[rows].sum(1)
            alpha[rows] = 0
            alpha[rows, self.reset[rows, t]] = mass
        turned = self.turn[:, t] != 0
        if turned.any():
            alpha = alpha.copy()
            rows = self.rows[turned]
            source = (np.arange(NPOS)[None, :] - self.turn[rows, t][:, None]) % NPOS
            alpha[rows] = alpha[rows[:, None], source]
        return alpha

    def cells(self, t: int) -> np.ndarray:
        """The flat cell (beak x 17 + offset) of letter l with the beak at sigma: (member, beak, letter)."""
        return np.arange(NPOS)[None, :, None] * NPLACE + self.offsets(t)

    def offsets(self, t: int) -> np.ndarray:
        """The offset of letter l's place from the beak sigma: (member, beak, letter)."""
        places = (
            self.origin[:, t, None]
            + self.direction[:, None] * np.arange(NPLACE)[None, :]
        ) % NPLACE
        return (places[:, None, :] - np.arange(NPOS)[None, :, None]) % NPLACE


@dataclass
class SearchResult:
    wheel: str
    scores: np.ndarray
    read: np.ndarray
    seconds: float
    languages: list = field(default_factory=list)


@dataclass
class Page:
    """
    f66r as the search sees it: lines of words (each word the set of its readings), the paper row of every line,
    the sign of every row, the blocks (their rows), what the banner names.
    """

    lines: list[list[frozenset]]
    line_row: list[int]
    row_sign: list[str]
    blocks: list[list[int]]
    provenance: tuple = ()
    cache: dict = field(default_factory=dict, repr=False)

    @classmethod
    def of_f66r(cls) -> Page:
        """
        His reading of f66r and his pairing on paper of signs, words of the column and lines.

        Raises:
            ValueError: When the paper rows, the signs and the lines of his reading do not pair up.
        """
        words = f66r.lines()
        rows = f66r.paper_rows()
        line_row = [k for k, row in enumerate(rows) if row.text]
        if len(line_row) != len(words):
            raise ValueError(
                f"{len(line_row)} paper rows with text, {len(words)} lines in his reading"
            )
        signs = [s for s in f66r.column() if s.kind == "sign"]
        if len(signs) != len(rows):
            raise ValueError(f"{len(signs)} signs, {len(rows)} paper rows")
        blocks = f66r.blocks(by="paper")
        block_rows = [[sign.order - 1 for sign in block.signs] for block in blocks]
        lines = [[frozenset(word.readings()) for word in line] for line in words]
        return cls(
            lines,
            line_row,
            [mark_key(s.word.written) for s in signs],
            block_rows,
            (words[0][0], blocks[0], wheel_data.glyphs(1)),
        )

    def with_lines(self, lines: list[list[frozenset]]) -> Page:
        return Page(lines, self.line_row, self.row_sign, self.blocks, self.provenance)

    def with_signs(self, signs: list[str]) -> Page:
        return Page(
            self.lines, self.line_row, list(signs), self.blocks, self.provenance
        )

    def with_block_signs_dealt(self, rng: random.Random) -> Page:
        """The signs of every block dealt to another block with as many signs (null 1)."""
        signs = list(self.row_sign)
        for size in {len(rows) for rows in self.blocks}:
            same = [rows for rows in self.blocks if len(rows) == size]
            order = list(same)
            rng.shuffle(order)
            for target, source in zip(same, order):
                for r_target, r_source in zip(target, source):
                    signs[r_target] = self.row_sign[r_source]
        return self.with_signs(signs)

    @functools.cached_property
    def words(self) -> list[frozenset]:
        return [w for line in self.lines for w in line]

    @property
    def size(self) -> int:
        return len(self.words)

    @functools.cached_property
    def types(self) -> list[frozenset]:
        return list(dict.fromkeys(self.words))

    @functools.cached_property
    def type_of(self) -> np.ndarray:
        index = {w: k for k, w in enumerate(self.types)}
        return np.array([index[w] for w in self.words])

    @functools.cached_property
    def line_start(self) -> list[int]:
        return [
            int(x) for x in np.cumsum([0] + [len(line) for line in self.lines[:-1]])
        ]

    @staticmethod
    def canonical(readings: frozenset) -> tuple[str, ...]:
        """The first canonical reading: the shortest, then the first in order."""
        return min(readings, key=lambda r: (len(r), r))

    def events(
        self, table: WheelTable, member: Member
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """(reset, turn, origin) per word: where the signs set the beak, turn it on, and where the alphabet starts."""
        key = (table.name, member.setting, member.rule, member.lone, member.sense)
        if key in self.cache:
            return self.cache[key]
        steps: dict[int, list[tuple[str, int]]] = {}
        origin = np.zeros(self.size, dtype=np.int64)

        def at_row(row: int) -> int | None:
            later = [line for line, r in enumerate(self.line_row) if r >= row]
            return self.line_start[later[0]] if later else None

        def rule(row: int) -> None:
            found = table.key_event(self.row_sign[row], member.rule, member.sense)
            where = at_row(row)
            if found is not None and where is not None:
                steps.setdefault(where, []).append(found)

        for rows in self.blocks:
            texted = [r for r in rows if r in self.line_row]
            lone = [r for r in rows if r not in self.line_row]
            for row in lone:
                where = at_row(row)
                if member.lone == "reset" and where is not None:
                    steps.setdefault(where, []).append(("reset", 0))
            if member.setting == "line":
                for row in texted:
                    rule(row)
                continue
            rule(rows[0])
            if len(rows) > 2 and rows[2] in self.line_row:
                rule(rows[2])
            place = table.place_of(self.row_sign[rows[1]])
            first = self.line_start[self.line_row.index(texted[0])]
            if place is not None:
                origin[first:] = place
        reset = np.full(self.size, -1)
        turn = np.zeros(self.size, dtype=np.int64)
        for where, events in steps.items():
            for kind, value in events:
                if kind == "reset":
                    reset[where], turn[where] = value, 0
                else:
                    turn[where] += value
        self.cache[key] = (reset, turn, origin)
        return self.cache[key]


def mark_key(text: str) -> str:
    """The glyph of a mark or sign as the signs and the row compare: @NNN; for a numbered sign, f for f and p."""
    text = text.replace("'", "")
    if text.startswith("@"):
        return text[: text.index(";") + 1]
    return "f" if text == "p" else text


@dataclass(frozen=True)
class Unit3:
    readings: tuple[tuple[str, ...], ...]
    start: float
    end: float


@dataclass(frozen=True)
class RingItem:
    """An item of a ring: its text, its arc, its glyph key when it is a mark or sign, its units with their arcs."""

    text: str
    start: float
    end: float
    key: str | None
    units: tuple[Unit3, ...]

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360


def item_of(glyph_item) -> RingItem:
    units = tuple(
        Unit3(tuple(unit.readings), unit.start, unit.end) for unit in glyph_item.units
    )
    key = mark_key(glyph_item.text) if glyph_item.kind in ("mark", "sign") else None
    return RingItem(glyph_item.text, glyph_item.start, glyph_item.end, key, units)


def readings_of(units: tuple[Unit3, ...]) -> tuple[tuple[str, ...], ...]:
    return tuple(
        dict.fromkeys(
            tuple(itertools.chain.from_iterable(choice))
            for choice in itertools.product(*(unit.readings for unit in units))
        )
    )


class WheelTable:
    """
    The wheel as the search reads it: rings 1, 3, 4 as items with arcs (dealt anew in a null wheel), the row of
    ring 2 (never dealt), the beaks of rings 4, 3 and 1 (fixed, from the real wheel).
    """

    def __init__(
        self,
        name: str,
        rings: dict[int, list[RingItem]],
        row: list[RingItem],
        beaks: tuple[float, float, float],
    ) -> None:
        self.name = name
        self.rings = rings
        self.row = row
        self.beak4, self.beak3, self.beak1 = beaks
        self.rowmid = np.array([item.middle for item in row])
        self.rowkey = [item.key for item in row]
        self.spans: dict = {}
        self.keys: dict = {}
        self._cells: dict = {}
        self._pieces: dict = {}
        self._lines: dict = {}
        self._running: dict = {}

    @classmethod
    def real(cls) -> WheelTable:
        rings = {
            ring: [item_of(item) for item in wheel_data.glyphs(ring)]
            for ring in (1, 2, 3, 4)
        }
        beak4 = next(item.middle for item in rings[4] if item.text == "v")
        beak3 = next(item.middle for item in rings[3] if item.text == "v")
        beak1 = min(
            (item for item in rings[1] if item.text == "v"),
            key=lambda item: abs(item.start - 308.25),
        ).middle
        return cls(
            "real",
            {ring: rings[ring] for ring in (1, 3, 4)},
            rings[2],
            (beak4, beak3, beak1),
        )

    def shuffled(self, rng: random.Random, name: str) -> WheelTable:
        """The items of rings 1, 3 and 4 dealt anew among the slots of their ring, their units scaled into the slot."""
        rings = {}
        for ring, items in self.rings.items():
            order = list(items)
            rng.shuffle(order)
            rings[ring] = [moved(source, slot) for source, slot in zip(order, items)]
        return WheelTable(name, rings, self.row, (self.beak4, self.beak3, self.beak1))

    @functools.cached_property
    def running(self) -> np.ndarray:
        """The running key: for every beak position, the units of the ring 1 item it points at (covering, else nearest)."""
        out = np.zeros(NPOS, dtype=np.int64)
        for s in range(NPOS):
            here = self.rowmid[s]
            covering = [
                item
                for item in self.rings[1]
                if within(np.array(here), item.start, item.end)
            ]
            item = (
                covering[0]
                if covering
                else min(
                    self.rings[1],
                    key=lambda it: float(circular(np.array(it.middle - here))),
                )
            )
            out[s] = len(item.units)
        return out

    def running_matrix(self, sense: int, repeat: int) -> np.ndarray:
        """T[to, from] = 1 when the running key takes the beak from `from` to `to`, `repeat` times."""
        key = (sense, repeat)
        if key not in self._running:
            one = np.zeros((NPOS, NPOS), dtype=np.float32)
            one[(np.arange(NPOS) + sense * self.running) % NPOS, np.arange(NPOS)] = 1
            self._running[key] = np.linalg.matrix_power(one, repeat)
        return self._running[key]

    def run_move(self, sigma: int, sense: int) -> int:
        return (sigma + sense * int(self.running[sigma])) % NPOS

    def place_of(self, sign: str) -> int | None:
        return next((k for k in range(NPLACE) if self.rowkey[k] == sign), None)

    def key_event(self, sign: str, rule: str, sense: int) -> tuple[str, int] | None:
        """What a sign does to the beak under a rule, None when the rule does not know the sign."""
        if rule == "ring4":
            copies = sorted(
                (item for item in self.rings[4] if item.key == sign),
                key=lambda item: (item.middle - self.beak4) % 360,
            )
            if not copies:
                return None
            target = (self.beak4 + self.rowmid[0] - copies[0].middle) % 360
            return ("reset", int(np.argmin(circular(self.rowmid - target))))
        place = self.place_of(sign)
        if place is None:
            return None
        return ("reset", place) if rule == "place" else ("turn", sense * (place + 1))

    def pieces(self, piece: str) -> PieceTable:
        if piece not in self._pieces:
            self._pieces[piece] = PieceTable.of(self.rings[3], piece)
        return self._pieces[piece]

    def lines(self, shape: str) -> list[np.ndarray]:
        """Where the line meets ring 3 (inner frame) for every (beak sigma, offset of the place): one or two angles."""
        if shape not in self._lines:
            sigma = np.arange(NPOS)[:, None]
            place = (sigma + np.arange(NPLACE)[None, :]) % NPOS
            ray = (self.rowmid[place] - self.rowmid[sigma] + self.beak4) % 360
            if shape == "thread":
                self._lines[shape] = [ray]
            elif shape == "ruler":
                self._lines[shape] = [ray, (ray + 180) % 360]
            else:
                self._lines[shape] = [
                    (self.beak1 - (self.rowmid[place] - self.beak4) + 0 * sigma) % 360
                ]
        return self._lines[shape]

    def ring4_glyph(self, psi: float) -> str | None:
        for item in self.rings[4]:
            if item.key in WRITABLE and within(np.array(psi), item.start, item.end):
                return item.key
        return None

    def cells(self, shape: str, piece: str, tol: float) -> Cells:
        key = (shape, piece, tol)
        if key not in self._cells:
            self._cells[key] = Cells.of(self, shape, piece, tol)
        return self._cells[key]


def moved(source: RingItem, slot: RingItem) -> RingItem:
    """An item's text put into another item's slot, its units scaled into the slot's arc."""
    width = (source.end - source.start) % 360 or 360
    target = (slot.end - slot.start) % 360 or 360
    units = tuple(
        Unit3(
            unit.readings,
            (slot.start + (unit.start - source.start) % 360 / width * target) % 360,
            (slot.start + ((unit.end - source.start) % 360 or width) / width * target)
            % 360,
        )
        for unit in source.units
    )
    return RingItem(source.text, slot.start, slot.end, source.key, units)


def within(angles: np.ndarray, start: float, end: float) -> np.ndarray:
    return (angles - start) % 360 < (end - start) % 360


def circular(difference: np.ndarray) -> np.ndarray:
    d = np.asarray(difference) % 360
    return np.minimum(d, 360 - d)


@dataclass
class Cells:
    """For every cell (beak, offset of the place): the cores the machine may write there (index into `cores`)."""

    cores: list[tuple[str, ...]]
    index: np.ndarray
    by_last: dict[str, list[int]]

    @classmethod
    def of(cls, table: WheelTable, shape: str, piece: str, tol: float) -> Cells:
        pieces = table.pieces(piece)
        tolerance = tol * CLICK
        found: list[set[tuple[str, ...]]] = [set() for _ in range(NPOS * NPLACE)]
        for psi in table.lines(shape):
            near = (
                ((psi[..., None] - pieces.lo + tolerance) % 360)
                < ((pieces.hi - pieces.lo) % 360 + 2 * tolerance)
            ).reshape(NPOS * NPLACE, -1)
            for cell, angle in enumerate(psi.reshape(-1)):
                glyph = table.ring4_glyph(float(angle))
                for entry in {
                    *np.nonzero(near[cell])[0].tolist(),
                    pieces.pick_index(float(angle)),
                }:
                    for reading in pieces.readings[entry]:
                        found[cell].add(reading)
                        if glyph:
                            found[cell].add((glyph, *reading))
        cores = sorted(set().union(*found))
        position = {core: k for k, core in enumerate(cores)}
        width = max(len(cell) for cell in found)
        index = np.full((NPOS * NPLACE, width), len(cores))
        for cell, cell_cores in enumerate(found):
            index[cell, : len(cell_cores)] = [position[core] for core in cell_cores]
        by_last: dict[str, list[int]] = {}
        for k, core in enumerate(cores):
            by_last.setdefault(core[-1], []).append(k)
        return cls(cores, index, by_last)

    @property
    def longest_span(self) -> int:
        """A span holds a core and at most (FOREIGN_SPAN - 1) x its length + 2 foreign units (the rest is ~3 % at F 0.5)."""
        return FOREIGN_SPAN * max(len(core) for core in self.cores) + 2

    def weights(self, span: tuple[str, ...], ratio) -> np.ndarray:
        """The best P(span | a core of the cell) / P(span | book units) of every cell: (beak 68, offset 17)."""
        values = np.zeros(len(self.cores) + 1)
        for k in self.by_last.get(span[-1], ()):
            if len(self.cores[k]) <= len(span) <= FOREIGN_SPAN * len(self.cores[k]) + 2:
                values[k] = ratio(span, self.cores[k])
        return values[self.index].max(1).reshape(NPOS, NPLACE).astype(np.float32)


@dataclass
class PieceTable:
    """What a line cuts out of ring 3 for one kind of piece: arcs [lo, hi) with the piece's readings."""

    lo: np.ndarray
    hi: np.ndarray
    readings: list[tuple[tuple[str, ...], ...]]

    @classmethod
    def of(cls, items: list[RingItem], piece: str) -> PieceTable:
        entries = []
        for item in items:
            units = item.units
            if piece == "whole" or len(units) == 1:
                entries.append((item.start, item.end, readings_of(units)))
                continue
            if piece == "glyph":
                entries += [(unit.start, unit.end, unit.readings) for unit in units]
                continue
            middles = [
                (unit.start + (unit.end - unit.start) % 360 / 2) % 360 for unit in units
            ]
            bounds = [item.start, *middles, item.end]
            for b in range(len(units) + 1):
                part = units[:b] if piece == "before" else units[b:]
                entries.append((bounds[b], bounds[b + 1], readings_of(part or units)))
        return cls(
            np.array([e[0] for e in entries]),
            np.array([e[1] for e in entries]),
            [e[2] for e in entries],
        )

    def pick(self, psi: float) -> tuple[str, ...]:
        """The piece the line at psi cuts (the nearest one when it falls into a gap), in its first reading."""
        return self.readings[self.pick_index(psi)][0]

    def pick_index(self, psi: float) -> int:
        inside = within(np.array(psi), self.lo, self.hi)
        if inside.any():
            return int(np.argmax(inside))
        return int(
            np.minimum(circular(self.lo - psi), circular(self.hi - psi)).argmin()
        )


@dataclass
class UnitModel:
    """The book's units (box.control.Book, the hands pooled): the background a foreign unit is drawn from."""

    probability: dict[str, float]

    @classmethod
    def of(cls, book: control.Book) -> UnitModel:
        total = sum(book.weights)
        return cls(
            {unit: weight / total for unit, weight in zip(book.units, book.weights)}
        )

    def p(self, unit: str) -> float:
        return self.probability.get(unit, UNIT_FLOOR)


@dataclass
class LatinModel:
    """A bigram model of Latin over the 17 letters of the row, and its word lengths (box.sources.corpora)."""

    unigram: np.ndarray
    bigram: np.ndarray
    word_lengths: tuple[tuple[int, float], ...]
    letters: int
    texts: int
    trigram: np.ndarray | None = field(default=None, repr=False)
    _powers: dict = field(default_factory=dict, repr=False)

    @classmethod
    def trained(cls, held_out: str) -> LatinModel:
        counts = np.full((NPLACE, NPLACE), 0.5)
        counts3 = np.full((NPLACE, NPLACE, NPLACE), 0.5)
        single = np.full(NPLACE, 0.5)
        lengths: Counter = Counter()
        seen = 0
        names = [
            text.name
            for text in sources.corpora.texts("latin")
            if text.name != held_out
        ]
        per_text = LM_LETTERS // len(names)
        for name in names:
            previous, before, taken = None, None, 0
            for line in sources.corpora.words("latin", tokenizer="model", only=name):
                for word in line:
                    letters = fold(word)
                    if letters:
                        lengths[min(len(letters), MAX_LETTERS)] += 1
                    for letter in letters:
                        single[letter] += 1
                        if previous is not None:
                            counts[previous, letter] += 1
                        if before is not None:
                            counts3[before, previous, letter] += 1
                        before, previous = previous, letter
                        taken += 1
                if taken >= per_text:
                    break
            seen += taken
        total = sum(lengths.values())
        return cls(
            np.log2(single / single.sum()),
            np.log2(counts / counts.sum(1, keepdims=True)),
            tuple((k, n / total) for k, n in sorted(lengths.items())),
            seen,
            len(names),
            trigram=np.log2(counts3 / counts3.sum(2, keepdims=True)),
        )

    def log2_trigram(self, stream) -> float:
        """
        log2 P of a stream of the 17 classes under the trigram (the first class by the unigram, the second by the bigram).

        Raises:
            ValueError: A model without a trigram (one built by hand).
        """
        if self.trigram is None:
            raise ValueError("this LatinModel has no trigram")
        xs = np.asarray(list(stream), dtype=np.int64)
        if len(xs) == 0:
            return 0.0
        total = float(self.unigram[xs[0]])
        if len(xs) > 1:
            total += float(self.bigram[xs[0], xs[1]])
        if len(xs) > 2:
            total += float(self.trigram[xs[:-2], xs[1:-1], xs[2:]].sum())
        return total

    @functools.cached_property
    def p_unigram(self) -> np.ndarray:
        return np.exp2(self.unigram)

    @functools.cached_property
    def slip_lengths(self) -> tuple[tuple[int, float], ...]:
        """The word lengths a slipped word may hide, those over SLIP_LETTERS lumped into it."""
        lumped = Counter()
        for k, share in self.word_lengths:
            lumped[min(k, SLIP_LETTERS)] += share
        return tuple(sorted(lumped.items()))

    @functools.cached_property
    def p_bigram(self) -> np.ndarray:
        return np.exp2(self.bigram).astype(np.float32)

    def power(self, k: int) -> np.ndarray:
        if k not in self._powers:
            self._powers[k] = np.linalg.matrix_power(
                self.p_bigram.astype(np.float64), k
            ).astype(np.float32)
        return self._powers[k]

    @staticmethod
    def words_of(name: str, n: int, skip: int = 300) -> list[tuple[int, ...]]:
        """n Latin words of a text, folded to the 17 letters, after its first `skip` words (titles, headings)."""
        out: list[tuple[int, ...]] = []
        for line in sources.corpora.words("latin", tokenizer="model", only=name):
            out += [tuple(fold(word)) for word in line if fold(word)]
            if len(out) >= skip + n:
                break
        return out[skip : skip + n]

    @staticmethod
    def letters_of(name: str, n: int, skip: int = 2000) -> list[int]:
        out: list[int] = []
        for line in sources.corpora.words("latin", tokenizer="model", only=name):
            out += fold("".join(line))
            if len(out) >= skip + n:
                break
        return out[skip : skip + n]


def fold(text: str) -> list[int]:
    return [
        LETTERS17.index(c)
        for c in "".join(FOLD17.get(c, c) for c in text)
        if c in LETTERS17
    ]


def laid_out(words: list[tuple[str, ...]], page: Page) -> list[list[frozenset]]:
    out, at = [], 0
    for line in page.lines:
        out.append([frozenset({w}) for w in words[at : at + len(line)]])
        at += len(line)
    return out


def timm_lines(page: Page, rng: random.Random) -> list[list[frozenset]]:
    """Timm's self-citation (self_citation.py) from f66r's first five words and its units, on f66r's lines."""
    canonical = [Page.canonical(w) for w in page.words]
    inventory = Counter(u for w in canonical for u in w)
    return laid_out(
        self_citation.self_citation_text(canonical[:5], inventory, page.size, rng)[
            : page.size
        ],
        page,
    )


def statistic(real: np.ndarray, nulls: np.ndarray) -> dict[str, float]:
    """
    Excess per machine over the mean of the draws (bits), G = max excess, the null G of every draw against the
    others (leave one out). Not z: a machine whose dealt wheels hardly move (sd ~ 0) would win any z, and the
    true machine of a plant, whose nulls move most, would lose it (smoke test, plant2: excess rank 3, z rank 1898).
    """
    excess = excesses(real, nulls)
    out = {"G": float(excess.max()), "best": int(excess.argmax())}
    if len(nulls) < 3:
        return out | {"null G max": math.nan, "margin": math.nan, "rank": math.nan}
    null_g = np.array(
        [excesses(nulls[i], np.delete(nulls, i, 0)).max() for i in range(len(nulls))]
    )
    return out | {
        "null G max": float(null_g.max()),
        "margin": float(out["G"] - null_g.max()),
        "rank": int((null_g >= out["G"]).sum()) + 1,
    }


def excesses(real: np.ndarray, nulls: np.ndarray) -> np.ndarray:
    return real - nulls.mean(0)


def measure(data, rng: random.Random) -> dict[str, object]:
    """
    Per null family the statistic; excess = the smallest margin over the families, rank the worst; the best
    machine (by its excess over the dealt wheels) and its read share; for a plant whether the best machine has
    its key, the rank of its machine and how much reads back.
    """
    found, page, truth, reader = data
    real = found["real"]
    out: dict[str, object] = {}
    margins, ranks = [], []
    for family in [f for f in FAMILIES if found.get(f)]:
        stats = statistic(real.scores, np.array([r.scores for r in found[family]]))
        out[f"G {family}"] = stats["G"]
        out[f"null G max {family}"] = stats["null G max"]
        margins.append(stats["margin"])
        ranks.append(stats["rank"])
    wheel = excesses(real.scores, np.array([r.scores for r in found["wheel"]]))
    best = int(wheel.argmax())
    out |= {
        "G": float(wheel.max()),
        "excess": float(min(margins)),
        "rank": max(ranks),
        "best": MACHINES[best].describe(),
        "read": float(real.read[best]),
    }
    if truth is not None:
        k = MACHINES.index(truth.machine)
        out["key first"] = int(MACHINES[best].member == truth.machine.member)
        out["true rank"] = int((wheel > wheel[k]).sum()) + 1
        out["true raw rank"] = int((real.scores > real.scores[k]).sum()) + 1
        out["true read"] = float(real.read[k])
        out["read back"] = letters_back(
            decode(page, reader, truth.machine), truth.plain
        )
    out["seconds"] = round(real.seconds, 1)
    return out


def letters_back(decoded: list, plain: list[tuple[int, ...]]) -> float:
    """The share of plain letters read back: per word its length minus the edit distance to what was read."""
    good = 0
    for read, word in zip(decoded, plain):
        if read is None:
            continue
        read = (read,) if isinstance(read, int) else read
        good += max(0, len(word) - edit_distance(read, word))
    return good / sum(len(word) for word in plain)


def edit_distance(a: tuple, b: tuple) -> int:
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for k, y in enumerate(b, 1):
            current.append(
                min(previous[k] + 1, current[k - 1] + 1, previous[k - 1] + (x != y))
            )
        previous = current
    return previous[-1]


def decode(
    page: Page,
    reader: Reader,
    machine: Machine,
    table: WheelTable | None = None,
    lm=None,
) -> list:
    """
    The best path of one machine (max instead of sum in the forward pass): for every word its letters (verbose:
    one letter); a word read as a slip gives None (the beak moves on as for the most likely number of letters).
    """
    lm = lm or reader.world.lm
    table = table or reader.world.real
    b, m = machine.batch, machine.member
    spans = reader.span_table(page, table, b)
    reset, turn, origin = page.events(table, m)
    beaks = np.arange(NPOS)[:, None]
    score = np.full((NPOS, NPLACE), -np.inf)
    score[0] = lm.unigram
    out = []
    for t in range(page.size):
        if reset[t] >= 0:
            score = np.where(beaks == reset[t], score.max(0)[None, :], -np.inf)
        if turn[t]:
            score = np.roll(score, int(turn[t]), 0)
        places = (int(origin[t]) + m.direction * np.arange(NPLACE)) % NPLACE
        offsets = (places[None, :] - beaks) % NPLACE
        word = spans[page.type_of[t]]
        n = word.length
        best = [score] + [np.full((NPOS, NPLACE), -np.inf) for _ in range(n)]
        trail = [None] + [np.zeros((3, NPOS, NPLACE), dtype=np.int64) for _ in range(n)]
        for a in range(n):
            if a not in word.starts or not np.isfinite(best[a]).any():
                continue
            options = best[a][:, :, None] + lm.bigram[None]
            came, gain = options.argmax(1), options.max(1)
            for end, weights in word.starts[a]:
                with np.errstate(divide="ignore"):
                    value = gain + np.log2(weights[beaks, offsets])
                moved, source = moved_best(value, b.step, m.sense, table)
                better = moved > best[end]
                best[end] = np.where(better, moved, best[end])
                trail[end] = np.where(
                    better[None],
                    np.stack(
                        [
                            np.full_like(source, a),
                            source,
                            np.take_along_axis(came, source, 0),
                        ]
                    ),
                    trail[end],
                )
        gain = (score[:, :, None] + lm.bigram[None]).max(1)
        letters_lost = 1 if b.unit == "verbose" else max(1, round(n * (1 - FOREIGN)))
        if b.step == "letter" and b.unit == "verbose":
            moves = np.array(
                [m.sense * step_size(b.step, letter) for letter in range(NPLACE)]
            )
            slip = np.take_along_axis(gain, (beaks - moves[None, :]) % NPOS, 0)
        else:
            slip = np.roll(
                gain,
                m.sense
                * {"one": letters_lost, "quarter": NPLACE * letters_lost}.get(
                    b.step, 0
                ),
                0,
            )
        slip = slip + np.log2(ERR)
        if best[n].max() < slip.max():
            out.append(None)
            score = decoded_shift(
                slip, b.step, m, int(origin[t]), page.canonical(page.words[t]), table
            )
            continue
        final = decoded_shift(
            best[n], b.step, m, int(origin[t]), page.canonical(page.words[t]), table
        )
        sigma, letter = np.unravel_index(int(best[n].argmax()), best[n].shape)
        letters, position = [], n
        while position > 0:
            letters.append(int(letter))
            a, source, previous = trail[position][:, sigma, letter]
            sigma, letter, position = int(source), int(previous), int(a)
        out.append(letters[0] if b.unit == "verbose" else tuple(reversed(letters)))
        score = final
    return out


def decoded_shift(
    score: np.ndarray,
    step: str,
    m: Member,
    origin: int,
    written: tuple[str, ...],
    table: WheelTable,
) -> np.ndarray:
    """decode(): the (beak, letter) scores after the move a word makes (WORD_STEPS)."""
    if step not in WORD_STEPS:
        return score
    if step != "wordlast":
        return np.roll(score, m.sense * word_move(step, written, 0, table), 0)
    places = (origin + m.direction * np.arange(NPLACE)) % NPLACE
    return np.take_along_axis(
        score, (np.arange(NPOS)[:, None] - m.sense * places[None, :]) % NPOS, 0
    )


def moved_best(
    value: np.ndarray, step: str, sense: int, table: WheelTable
) -> tuple[np.ndarray, np.ndarray]:
    """The best value at every (beak, letter) after the move of one letter, and the beak it came from."""
    if step != "running":
        moves = np.array([sense * step_size(step, letter) for letter in range(NPLACE)])
        source = (np.arange(NPOS)[:, None] - moves[None, :]) % NPOS
        return np.take_along_axis(value, source, 0), source
    moved = np.full_like(value, -np.inf)
    source = np.zeros(value.shape, dtype=np.int64)
    for sigma in range(NPOS):
        target = table.run_move(sigma, sense)
        better = value[sigma] > moved[target]
        moved[target] = np.where(better, value[sigma], moved[target])
        source[target] = np.where(better, sigma, source[target])
    return moved, source


def languages_report(found: dict) -> str:
    """
    Every language of box.sources.corpora: per search, among the LANG_TOP machines with the best Latin score, the
    largest gain of the best language over Latin on the same machine (the raw score favours permissive machines,
    the gain does not); the real search's against every null family's (a listing, not the verdict).
    """

    def best(result: SearchResult) -> list:
        return (
            max(result.languages, key=lambda row: row[2] - row[3])
            if result.languages
            else [0, "-", float("nan"), float("nan")]
        )

    real = best(found["real"])
    lines = [
        f"  languages (gain of the best language over Latin, best of {LANG_TOP} machines): real {real[1]} {real[2] - real[3]:+.1f} bits on {MACHINES[real[0]].describe()}"
    ]
    for family in [f for f in FAMILIES if found.get(f)]:
        values = [best(r)[2] - best(r)[3] for r in found[family]]
        lines.append(
            f"    {family}: real above {sum(v < real[2] - real[3] for v in values)} of {len(values)} draws; their largest gain {max(values):+.1f} ({best(found[family][int(np.argmax(values))])[1]})"
        )
    return "\n".join(lines)


def reading_report(found: dict, page: Page, reader: Reader, name: str) -> str:
    """
    For the eyes: the READ_TOP machines furthest above the dealt wheels, and the best machine of every null
    family's best draw, decoded line by line in their best language: sign | word in the wheel's letters = classes.
    """
    wheel = excesses(found["real"].scores, np.array([r.scores for r in found["wheel"]]))
    blocks = []
    for rank, k in enumerate(np.argsort(-wheel)[:READ_TOP], 1):
        blocks.append(
            read_out(
                page,
                reader.world.real,
                MACHINES[int(k)],
                reader,
                f"#{rank} excess {wheel[k]:.1f} bits",
            )
        )
    for family in [f for f in FAMILIES if found.get(f)]:
        draws = np.array([r.scores for r in found[family]])
        g_values = [
            (
                excesses(draws[i], np.delete(draws, i, 0)).max()
                if len(draws) > 1
                else draws[i].max()
            )
            for i in range(len(draws))
        ]
        i = int(np.argmax(g_values))
        k = int(
            np.argmax(
                excesses(draws[i], np.delete(draws, i, 0))
                if len(draws) > 1
                else draws[i]
            )
        )
        null_page, null_table = null_draw(family, page, reader.world.real, i + 1)
        blocks.append(
            read_out(
                null_page,
                null_table,
                MACHINES[k],
                reader,
                f"null {family} draw {i + 1} (its G {g_values[i]:.2f})",
            )
        )
    return (
        f"reading of {name} for the eyes (sign | word = classes read; ? a slip):\n"
        + "\n".join(blocks)
    )


def read_out(
    page: Page, table: WheelTable, machine: Machine, reader: Reader, label: str
) -> str:
    values = language_pass(page, table, machine, reader.languages, reader)
    language = reader.languages.names[int(values.argmax())]
    decoded = decode(page, reader, machine, table, reader.languages.one(language))
    out = [
        f"  {label}: {machine.describe()}; best language {language} ({values.max():.1f}, Latin {values[reader.languages.names.index('latin')]:.1f})"
    ]
    at = 0
    for line, row in zip(page.lines, page.line_row):
        words = []
        for word in line:
            read = decoded[at]
            shown = (
                "?"
                if read is None
                else "".join(
                    LETTERS17[x] for x in ((read,) if isinstance(read, int) else read)
                )
            )
            words.append(f"{''.join(Page.canonical(word))}={shown}")
            at += 1
        out.append(f"    {page.row_sign[row]:>5} | " + " ".join(words))
    return "\n".join(out)


def top_table(found: dict, page: Page, truth: Truth | None, reader: Reader) -> str:
    """The ten machines furthest above the dealt wheels, their z in every family, read share; the best one's reading."""
    real = found["real"]
    families = [f for f in FAMILIES if len(found.get(f, ())) >= 2]
    z = {
        family: excesses(real.scores, np.array([r.scores for r in found[family]]))
        for family in families
    }
    lines = [
        "  excess over the mean of the draws, bits:",
        "  "
        + " ".join(f"{family:>8}" for family in families)
        + f" {'read':>5} {'log2 LR':>9}  machine",
    ]
    order = list(np.argsort(-z["wheel"])[:10])
    if truth is not None and MACHINES.index(truth.machine) not in order:
        order.append(MACHINES.index(truth.machine))
    for k in order:
        mark = "  <- true" if truth is not None and MACHINES[k] == truth.machine else ""
        lines.append(
            "  "
            + " ".join(f"{z[family][k]:8.1f}" for family in families)
            + f" {real.read[k]:5.2f} {real.scores[k]:9.1f}  {MACHINES[k].describe()}{mark}"
        )
    best = MACHINES[int(z["wheel"].argmax())]
    decoded = decode(page, reader, best)
    shown = " ".join(
        (
            "?"
            if d is None
            else (
                LETTERS17[d] if isinstance(d, int) else "".join(LETTERS17[x] for x in d)
            )
        )
        for d in decoded[:40]
    )
    lines.append(f"  best reads: {shown}")
    return "\n".join(lines)


def sieve_report(found: dict, page: Page, world: World, top: int = 10) -> str:
    """
    The sieve (RemoteFox's page: what the output must hit; a listing, never the verdict) for the machines furthest
    above the dealt wheels on f66r: what each writes from Latin under f66r's signs (PROFILE_PAGES copies of the
    page) against f66r and the hands.
    """
    wheel = excesses(found["real"].scores, np.array([r.scores for r in found["wheel"]]))
    hands = Hands.of()
    own = f66r_profile(page, hands)
    lines = [
        "sieve, beside (never the verdict): near = neighbours in a line at unit edit distance 1-2; s-e = I(first; last unit) of a word;",
        "  lengths = mean / sd of units a word; seam r = correlation of the junction table inside words with the seam table between words (I145), beside it cuts moved one unit on; f76r.3 = writes it exactly",
        f"  f66r: near {own['near']:.3f}, s-e {own['s-e']:.3f} (hands at {own['words']} words: {own['hands s-e']}), lengths {own['lengths']}, sign k=2/3/4+ {own['sign']}",
        f"  edge = I(last unit; first unit of the next word in the line), plug-in; the hands at as many pairs: {own['hands edge']} (Fable: under 0.15 bit a machine cannot write hands 2 and 3)",
        "  between = correlation of the seam table of the output between words with I145 (the hands); sign k=2/3/4+ = z of I(the line's sign; first unit of its k-th word)",
        "  over signs dealt among lines (A23 corrected: the 1st unit of the 2nd word +3.2 sd, the rest <= +1.6; low weight); outputs = outputs a letter has at one beak position (step none)",
        f"  {'z':>6} {'near':>5} {'s-e':>5} {'lengths':>11} {'seam r':>13} {'between':>7} {'edge':>5} {'outputs':>7} {'sign k=2/3/4+':>17} {'f76r.3':>6}  machine",
    ]
    for k in np.argsort(-wheel)[:top]:
        machine = MACHINES[int(k)]
        profile = output_profile(machine, page, world, hands)
        f76 = "yes" if writes_f76r3(machine, world.real, world) else "no"
        lines.append(
            f"  {wheel[k]:6.2f} {profile['near']:5.3f} {profile['s-e']:5.3f} {profile['lengths']:>11} {profile['seam']:>13} {profile['between']:+7.2f} {profile['edge']:5.3f} {profile['outputs']:7.1f} {profile['sign']:>17} {f76:>6}  {machine.describe()}"
        )
    return "\n".join(lines)


PROFILE_PAGES = 10


@dataclass
class Hands:
    """The hands' words (box.control.hands, MDL reading) and the seam table between their words in a line."""

    words: dict[str, list[tuple[str, ...]]]
    lines: dict[str, list[list[tuple[str, ...]]]]
    seam: Counter

    @classmethod
    def of(cls) -> Hands:
        hands = control.hands(which=("1", "2", "3"))
        seam: Counter = Counter()
        for text in hands.values():
            for line in text.lines:
                seam.update((a[-1], b[0]) for a, b in zip(line, line[1:]))
        return cls(
            {
                name: [w for line in text.lines for w in line]
                for name, text in hands.items()
            },
            {name: text.lines for name, text in hands.items()},
            seam,
        )


def f66r_profile(page: Page, hands: Hands) -> dict:
    words = [Page.canonical(w) for w in page.words]
    size = PROFILE_PAGES * page.size
    lines = [[Page.canonical(w) for w in line] for line in page.lines]
    return {
        "near": near_share(lines),
        "s-e": frame_link(words),
        "words": size,
        "hands s-e": ", ".join(
            f"{name} {frame_link(w[:size]):.3f}" for name, w in hands.words.items()
        ),
        "hands edge": ", ".join(
            f"{name} {pair_information([(a[-1], b[0]) for line in hands.lines[name] for a, b in zip(line, line[1:])][:size]):.3f}"
            for name in hands.words
        ),
        "lengths": lengths_of(words),
        "sign": sign_profile(lines, [page.row_sign[row] for row in page.line_row]),
    }


def output_profile(machine: Machine, page: Page, world: World, hands: Hands) -> dict:
    """What one machine writes from Latin under f66r's signs, PROFILE_PAGES pages of it, clean (no slips, no foreign units)."""
    written, junctions, moved = [], Counter(), Counter()
    lines_out = []
    for copy in range(PROFILE_PAGES):
        plain = world.lm.words_of(PLANT_TEXT, page.size, skip=5000 + copy * page.size)
        if machine.batch.unit == "verbose":
            plain = [
                (x,)
                for x in world.lm.letters_of(
                    PLANT_TEXT, page.size, skip=20000 + copy * page.size
                )
            ]
        words, cuts = forward_with_cuts(page, world.real, machine, plain)
        written += words
        for word, word_cuts in zip(words, cuts):
            for c in word_cuts:
                junctions[(word[c - 1], word[c])] += 1
                if c + 1 < len(word):
                    moved[(word[c], word[c + 1])] += 1
        at = 0
        for line in page.lines:
            lines_out.append(words[at : at + len(line)])
            at += len(line)
    seam = (
        "-"
        if not junctions
        else f"{table_correlation(junctions, hands.seam):+.2f} / {table_correlation(moved, hands.seam):+.2f}"
    )
    between = Counter(
        (a[-1], b[0]) for line in lines_out for a, b in zip(line, line[1:]) if a and b
    )
    outputs = (
        homophones(machine, world.real)
        if machine.batch.step == "none"
        else float("nan")
    )
    signs = [page.row_sign[row] for _ in range(PROFILE_PAGES) for row in page.line_row]
    return {
        "near": near_share(lines_out),
        "s-e": frame_link(written),
        "lengths": lengths_of(written),
        "seam": seam,
        "between": table_correlation(between, hands.seam),
        "edge": pair_information(list(between.elements())),
        "outputs": outputs,
        "sign": sign_profile(lines_out, signs),
    }


def forward_with_cuts(
    page: Page, table: WheelTable, machine: Machine, plain: list[tuple[int, ...]]
) -> tuple[list[tuple[str, ...]], list[list[int]]]:
    """forward(), and for every word the unit positions where one letter's piece ends and the next one's begins."""
    log: list[list[tuple[str, ...]]] = []
    words = forward(page, table, machine, plain, pieces_log=log)
    return words, [
        list(itertools.accumulate(len(piece) for piece in pieces))[:-1]
        for pieces in log
    ]


def sign_profile(
    lines: list[list[tuple[str, ...]]], signs: list[str], draws: int = 20
) -> str:
    """
    z of I(the line's sign; first unit of its k-th word) over signs permuted among the lines, k = 2, 3, >= 4 (A23
    in the book: +3.5, +1.2, -0.3 sd).
    """
    rng = random.Random(SEED)
    out = []
    for low, high in ((1, 2), (2, 3), (3, 99)):
        pairs = [
            (line_index, line[k][0])
            for line_index, line in enumerate(lines)
            for k in range(low, min(high, len(line)))
            if line[k]
        ]
        if len(pairs) < 10:
            out.append("  nan")
            continue
        real = pair_information([(signs[i], u) for i, u in pairs])
        nulls = []
        for _ in range(draws):
            dealt = list(signs)
            rng.shuffle(dealt)
            nulls.append(pair_information([(dealt[i], u) for i, u in pairs]))
        out.append(
            f"{(real - np.mean(nulls)) / max(np.std(nulls, ddof=1), 1e-9):+5.1f}"
        )
    return " ".join(out)


def pair_information(pairs: list[tuple]) -> float:
    joint = Counter(pairs)
    first = Counter(a for a, _ in pairs)
    second = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(
        c / n * math.log2(c * n / (first[a] * second[b])) for (a, b), c in joint.items()
    )


def table_correlation(pairs: Counter, seam: Counter) -> float:
    """Pearson correlation of P(first | last) of two pair tables over the pairs both have rows for."""
    lasts = {a for a, _ in pairs} & {a for a, _ in seam}
    firsts = sorted({b for _, b in pairs} | {b for _, b in seam})
    xs, ys = [], []
    for a in sorted(lasts):
        row_p = sum(n for (x, _), n in pairs.items() if x == a)
        row_s = sum(n for (x, _), n in seam.items() if x == a)
        for b in firsts:
            xs.append(pairs.get((a, b), 0) / row_p)
            ys.append(seam.get((a, b), 0) / row_s)
    if len(xs) < 3 or np.std(xs) == 0 or np.std(ys) == 0:
        return float("nan")
    return float(np.corrcoef(xs, ys)[0, 1])


def homophones(machine: Machine, table: WheelTable) -> float:
    """Distinct outputs one letter has at one beak position (mean over cells): the pieces within TOL and the prefix variants."""
    cells = table.cells(machine.batch.shape, machine.batch.piece, TOL)
    return float(np.mean([(row < len(cells.cores)).sum() for row in cells.index]))


def near_share(lines: list[list[tuple[str, ...]]]) -> float:
    pairs = near = 0
    for line in lines:
        for a, b in zip(line, line[1:]):
            pairs += 1
            near += 1 <= edit_distance(a, b) <= 2
    return near / max(pairs, 1)


def lengths_of(words: list[tuple[str, ...]]) -> str:
    sizes = [len(w) for w in words]
    return f"{np.mean(sizes):.1f} / {np.std(sizes):.1f}"


def frame_link(words: list[tuple[str, ...]]) -> float:
    pairs = Counter((w[0], w[-1]) for w in words if w)
    first = Counter(a for a, _ in pairs.elements())
    last = Counter(b for _, b in pairs.elements())
    n = sum(pairs.values())
    return sum(
        c / n * math.log2(c * n / (first[a] * last[b])) for (a, b), c in pairs.items()
    )


def writes_f76r3(machine: Machine, table: WheelTable, world: World) -> bool:
    page = f76r3_page()
    return any(
        line.startswith(
            f"{machine.batch.unit} {machine.batch.shape} {machine.batch.piece} step {machine.batch.step}, {machine.member.discs}, alphabet {'cw' if machine.member.direction == 1 else 'ccw'}"
        )
        for line in exact_machines(page, table, world, (machine.batch,))
    )


def f76r3_page() -> Page:
    """
    Raises:
        ValueError: When f76r.3 does not read qokeey qokey qokeed okedy.
    """
    words = [w for w in sources.page("f76r").lines()[2] if w.written in F76R3]
    if [w.written for w in words] != list(F76R3):
        raise ValueError(f"f76r.3 reads {[w.written for w in words]}")
    return Page([[frozenset(w.readings()) for w in words]], [0], ["o"], [[0]], ())


def f76r_report(world: World, args: argparse.Namespace) -> str:
    """The machines that write f76r.3 qokeey qokey qokeed okedy exactly (no foreign units, no slips), start free."""
    page = f76r3_page()
    counts = []
    found_real = []
    for k in range(args.nulls + 1):
        table = (
            world.real
            if k == 0
            else world.real.shuffled(random.Random(SEED + 7000 + k), f"null{k}")
        )
        hits = exact_machines(page, table, world)
        counts.append(len(hits))
        if k == 0:
            found_real = hits
    lines = [
        f"f76r.3 {' '.join(F76R3)} (ZL): batches x start x direction x sense writing all four exactly: real wheel {counts[0]}, dealt wheels {sorted(counts[1:])}"
    ]
    lines += [f"  {name}" for name in found_real[:20]]
    return "\n".join(lines)


def exact_machines(
    page: Page, table: WheelTable, world: World, batches: tuple[Batch, ...] = BATCHES
) -> list[str]:
    """Every (batch, direction, discs) that writes the page's words exactly from some letters, with the starts of the beak that do."""
    exact = lambda span, core: 1.0 if span == core else 0.0
    out = []
    for batch in batches:
        cells = table.cells(batch.shape, batch.piece, 0.0)
        tables = []
        for readings in page.types:
            units = Page.canonical(readings)
            if batch.unit == "verbose":
                tables.append(
                    {
                        0: [
                            (
                                len(units),
                                np.max([cells.weights(r, exact) for r in readings], 0),
                            )
                        ]
                    }
                )
                continue
            starts: dict[int, list] = {}
            for a in range(len(units)):
                for b in range(a + 1, len(units) + 1):
                    vector = cells.weights(units[a:b], exact)
                    if vector.any():
                        starts.setdefault(a, []).append((b, vector))
            tables.append(starts)
        for direction, (discs, sense) in itertools.product(DIRECTIONS, DISCS.items()):
            state = np.eye(NPOS, dtype=bool)
            for t, word in enumerate(page.words):
                n = len(Page.canonical(word))
                layers = [state] + [np.zeros_like(state) for _ in range(n)]
                for a in range(n):
                    for b, weights in tables[page.type_of[t]].get(a, ()):
                        for letter in range(NPLACE):
                            place = (direction * letter) % NPLACE
                            here = (
                                weights[
                                    np.arange(NPOS), (place - np.arange(NPOS)) % NPLACE
                                ]
                                > 0
                            )
                            reached = layers[a] & here[None, :]
                            if batch.step == "running":
                                layers[b] |= (
                                    reached.astype(np.float32)
                                    @ table.running_matrix(sense, 1).T
                                ) > 0
                            else:
                                layers[b] |= np.roll(
                                    reached, sense * step_size(batch.step, letter), 1
                                )
                written = Page.canonical(word)
                if batch.step == "wordlast":
                    state = np.logical_or.reduce(
                        [
                            np.roll(layers[n], sense * place, 1)
                            for place in range(NPLACE)
                        ]
                    )
                else:
                    state = np.roll(
                        layers[n], sense * word_move(batch.step, written, 0, table), 1
                    )
            starts_ok = np.nonzero(state.any(1))[0]
            if len(starts_ok):
                out.append(
                    f"{batch.unit} {batch.shape} {batch.piece} step {batch.step}, {discs}, alphabet {'cw' if direction == 1 else 'ccw'}: {len(starts_ok)} starts of the beak (first {starts_ok[:5].tolist()})"
                )
    return out


def describe(page: Page, world: World, args: argparse.Namespace) -> str:
    signs = " ".join(
        f"{page.row_sign[r]}{'' if r in page.line_row else '(lone)'}"
        for r in range(len(page.row_sign))
    )
    return "\n".join(
        [
            f"page {PAGE} (his reading, his pairing on paper): {len(page.lines)} lines, {page.size} words, {len(page.types)} types, {len(page.blocks)} blocks; signs by row: {signs}",
            f"machines {len(MACHINES)} = batches {len(BATCHES)} (unit x shape x piece x step) x keys {len(MEMBERS)} (setting x rule x lone o x discs x direction); one setting each, the page's",
            f"beaks ring 4 {world.real.beak4:.2f}, ring 3 {world.real.beak3:.2f}, ring 1 {world.real.beak1:.2f}; tolerance {args.tol} place = {args.tol * CLICK:.2f} degrees; F read {FOREIGN}, slips {ERR}",
            f"latin model: {world.lm.letters:,} letters of {world.lm.texts} texts (held out {PLANT_TEXT}); null draws {args.nulls} a family",
        ]
    )


def fmt(value) -> str:
    return f"{value:.3f}" if isinstance(value, float) else str(value)


class Progress:
    """The status of a pool job (lamac_view.PROGRESS form), at most every 20 s, the last one forced."""

    def __init__(self, name: str | None, total: int) -> None:
        self.name = name
        self.total = total
        self.done = 0
        self.started = time.time()

    def advance(self, work: int, what: str) -> None:
        self.done += work
        self.put(what)

    def finish(self) -> None:
        self.done = self.total
        self.put("done", force=True)

    def put(self, what: str, force: bool = False) -> None:
        elapsed = time.time() - self.started
        if self.name is None:
            if force or self.done % 96 == 0:
                print(
                    f"[{elapsed / 60:.1f} min] {self.done}/{self.total} {what}",
                    file=sys.stderr,
                    flush=True,
                )
            return
        from box.job import put_status
        from box.job import machine_name

        left = (self.total - self.done) * elapsed / self.done / 60 if self.done else 0
        pct = 100 * self.done / self.total if self.total else 100
        head = f"{self.name} @{machine_name()}  part {self.done}/{self.total} {what}  {pct:.0f}%  … left {left:.0f} min  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        put_status(self.name, head + "\n", STATUS_DIR, force=force)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
