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
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback.py jobs   (geo_readback_jobs.txt first, then geo_readback_manuscript_jobs.txt)
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback.py run --texts plant --searches real wheel:1 wheel:2 --checkpoint x.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback.py merge lamac_results/geo_readback_f66r_*.json > geo_readback_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/geo_readback/geo_readback.py check --texts plant --nulls 3   (all in one process)
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import itertools
import numpy as np
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

from box import control
from box import sources
from box.plaintext.latin17 import NPLACE
from box.plaintext.latin17 import PLANT_TEXT
from box.plaintext.latin17 import edit_distance
from box.score.search_result import TOL
from box.score.search_result import fmt
from box.score.search_result import save
from box.score.search_result import SearchResult
from box.report.legacy import Progress
from box.wheel.readback import ERR
from box.wheel.readback import NPOS
from box.wheel.readback import Page
from box.wheel.readback import SEED
from box.wheel.readback import Batch
from box.wheel.readback import CLICK
from box.wheel.readback import DISCS
from box.wheel.readback import TEXTS
from box.wheel.readback import Truth
from box.wheel.readback import World
from box.wheel.readback import moved
from box.wheel.readback import Reader
from box.wheel.readback import encode
from box.wheel.readback import BATCHES
from box.wheel.readback import FOREIGN
from box.wheel.readback import MEMBERS
from box.wheel.readback import Machine
from box.wheel.readback import forward
from box.wheel.readback import measure
from box.wheel.readback import FAMILIES
from box.wheel.readback import LANG_TOP
from box.wheel.readback import MACHINES
from box.wheel.readback import excesses
from box.wheel.readback import make_text
from box.wheel.readback import null_draw
from box.wheel.readback import step_size
from box.wheel.readback import top_table
from box.wheel.readback import word_move
from box.wheel.readback import DIRECTIONS
from box.wheel.readback import WheelTable
from box.wheel.readback import decode_array
from box.wheel.readback import reading_report

PAGE = "f66r"
F76R3 = ("qokeey", "qokey", "qokeed", "okedy")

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


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
