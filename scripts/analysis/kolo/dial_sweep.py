"""
Two discs set by letters, a letter on any of the four copies of its sign: every procedure of the shape of
dial_sieve.py that writes the start of the anchor line, over the pages.

RemoteFox 20 Oct 2026 (the canon, point 5): "jedno písmeno má 4 položky na kruhu 2": the cell of a key is a sign, not an
item; the row is the 17 signs four times round and every copy of a sign carries the same letter. dial_sieve.py sets
the letters of a disc in one quarter of the row for a whole line, which is the agent's narrowing; here the scribe may
set a disc on any of the four copies at every letter, and a reader who finds the piece on the wheel reads the sign
under the dial, whichever copy it is.

Program   as dial_sieve.py (the wheel 12|3|4, a dial per turning disc, the discs in turn, a word begins with the disc
          `first`, one part copied after a letter of each disc), without quarters: a standing is the place of each dial
          among the 68 places of the row.
Measure   a word is written when its signs are the pieces of a run of letters from a standing the word before ended
          on; the standing is free at the start of a line, after a word not written and after a word with a bench.
          Per procedure over the pages: the words written in a row, those written only from a new standing, the lines
          whose first START_WORDS words are written in a row, the longest row (dial_sieve.Score). Beside them the
          capacity, with the dials on the middles of the signs: of the 17 letters of a disc at each standing of the
          other disc, the share that writes a piece on some copy of its sign, and the share that has there a piece no
          other letter writes (a reader tells it apart). No key, no language: necessary conditions without filler
          (RemoteFox 6 Nov 2026), and the two together are the point: one sign a letter writes most words and is told
          apart at few standings.
Anchor    only procedures that write the first words of the anchor line one after another are scored (RemoteFox
          8 Nov 2026: "kdyz navrhnes algoritmus ... tak proste to samy musi platit i o radek niz"; 10 Nov: "ř 5 nebude
          náhoda"): f66r.54, `qokeeody qokeody qokeody qokar`.
Null      none here; the counts are what the shape can write. The order of the procedures needs dealt lines before
          a place in it means anything.
Chained   `run --chained`: the part of the shape the anchor leaves out. `q` stands on ring 1 only and ring 1 does not
          turn, so no procedure that writes f66r.54 cuts the first piece of a word by a knife between the two turning
          discs; only with such a knife does the standing the word before left reach into the next word. Without the
          anchor (the agent's choice, with it nothing is left), every such part of the disc a word begins with, with
          every part of the other disc. Kept: procedures that write at least CHAIN_WORDS of the words at all and have
          a word the standing forbids (written from a free standing, not from where the word before ended); each
          with its words in rows over CHAIN_DEALS texts whose words are dealt anew over the lines of their page.
          The text above its dealt lines is the order of the words seen by the wheel; `chained` reads it out.
Text      his readings (box.sources), the signs of the wheel (knife_sieve.Text); the dials lie anywhere on the
          letter's sign for the words (dialing.reach), on its middle for the capacity (dialing.table).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py run --part 0 --parts 400 --limit 4 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py jobs --parts 400 > dial_sweep_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py summary checkpoints/dial_sweep_*.json > results/<dir>/dial_sweep_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py jobs --chained --parts 120 > dial_sweep_chain_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py chained checkpoints/dial_sweep_chain_*.json --deals 40 > results/<dir>/dial_sweep_chained_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import hashlib
import argparse
import resource
import functools
import itertools
import collections
import dataclasses
from pathlib import Path

import numpy as np

from box import job
from box import report
from box import sources
from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from box.control import streams
from analysis.kolo import dial_sieve as ds
from analysis.kolo.line_ways import SEED
from analysis.kolo.line_ways import dealt
from analysis.kolo.knife_sieve import Text

JOB = "dial_sweep"
SEEDS = "dial_sweep_seeds.json"
WITHOUT = "ch,sh,e,o,d,k,y,l,a,t,q,r,s,i,n"
CHAIN_WORDS = 0.2
CHAIN_DEALS = 5
READINGS_CAP = 5000
KINDS_SHOWN = 4
FORMAT = "dial_sweep/1"
PLACES = dialing.PLACES
SIGNS = dialing.QUARTER
COPIES = PLACES // SIGNS
SHOWN = 30
ROWS_STEPS = (0.3, 0.5, 0.7, 0.8, 0.9)
APART_STEPS = (0.3, 0.5, 0.7, 0.9)
Pieces = dict[int, list[tuple[knife.Letters, np.ndarray]]]
Word = tuple[knife.Letters, ...]


def main() -> None:
    args = parse_args()
    if args.command == "jobs":
        for part in range(args.parts):
            if args.of == "grow":
                print(f"{JOB}: grow --part {part} --parts {args.parts} --job {JOB}_grow_{part:04d}")
            elif args.chained:
                print(f"{JOB}: run --chained --part {part} --parts {args.parts} --job {JOB}_chain_{part:04d}")
            elif args.marks_draw:
                print(
                    f"{JOB}: run --marks-draw {args.marks_draw} --anchor {args.anchor} --words {args.words} --part {part} --parts {args.parts} --job {JOB}_null{args.marks_draw}_{part:04d}"
                )
            else:
                print(f"{JOB}: run --anchor {args.anchor} --words {args.words} --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return
    if args.command == "against":
        print(describe_against([Path(name) for name in args.files]))
        return
    if args.command == "seeds":
        seeds = choose_seeds([Path(name) for name in args.files], args.words, args.apart)
        Path(args.out).write_text(json.dumps({"words": args.words, "apart": args.apart, "seeds": seeds}, separators=(",", ":")))
        print(f"{len(seeds)} seeds with at least {args.words} of the words in rows and {args.apart} of the letters told apart; kept in {args.out}")
        return

    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    if args.command == "run":
        if args.marks_draw:
            ds.move_marks(streams.rng(SEED, "dial_sweep", "marks", args.marks_draw))
        run_part(args, text)
    if args.command == "grow":
        grow(args, text)
    if args.command == "summary":
        rngs = [streams.rng(SEED, "dial_sweep", "dealt", args.pages, draw) for draw in range(args.deals)]
        print(describe_runs(text, [Path(name) for name in args.files], args.show, rngs))
    if args.command == "chained":
        rngs = [streams.rng(SEED, "dial_sweep", "chain", "more", draw) for draw in range(args.deals)]
        print(describe_chained(text, [Path(name) for name in args.files], args.show, rngs, args.forbidden))
    if args.command == "readings":
        print(describe_readings(text, [(key, grown_of(key)) for key in args.keys.split(",")], args.on, args.either))
    if args.command == "without":
        print(describe_without(text, [(key, grown_of(key)) for key in args.keys.split(",")], args.signs.split(",")))
    if args.command == "read":
        print(describe_read(text, grown_of(args.key), args.only))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="a job of the pool: its share of the shape, the anchor's procedures scored")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    for command in (runner, jobs):
        command.add_argument("--anchor", default=ds.ANCHOR, help="the line whose start a procedure must write to be scored")
        command.add_argument("--words", type=int, default=ds.ANCHOR_WORDS, help="how many words from the start of the anchor line")
        command.add_argument("--part", type=int, default=0)
        command.add_argument("--parts", type=int, default=1)
        command.add_argument(
            "--chained",
            action="store_true",
            help="the procedures whose first piece of a word depends on the standing the word before left, without the anchor, each beside dealt lines",
        )
        command.add_argument(
            "--marks-draw", type=int, default=0, help="a null: every mark at an angle drawn evenly on its ring, the draw of this number (0: the wheel as it is)"
        )
    jobs.add_argument("--of", choices=("run", "grow"), default="run")
    grower = commands.add_parser("grow", help="a job of the pool: its seeds, each with one more part on either disc")
    grower.add_argument("--part", type=int, default=0)
    grower.add_argument("--parts", type=int, default=1)
    for command in (runner, grower):
        command.add_argument("--limit", type=int, default=0, help="only the first triples or seeds of the part (a probe of the time)")
        command.add_argument("--checkpoint")
        command.add_argument("--job")
    seeder = commands.add_parser("seeds", help="out of finished jobs the procedures to grow, kept as the file the jobs read (scripts/" + SEEDS + ")")
    seeder.add_argument("files", nargs="+")
    seeder.add_argument("--words", type=float, default=0.5)
    seeder.add_argument("--apart", type=float, default=0.7)
    seeder.add_argument("--out", required=True)
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: words in rows against letters told apart")
    summary.add_argument("files", nargs="+")
    summary.add_argument("--show", type=int, default=SHOWN)
    summary.add_argument(
        "--deals", type=int, default=0, help="per procedure shown, the same count with the words of every page dealt anew over its lines, so many times"
    )
    chain = commands.add_parser("chained", help="over the checkpoints of `run --chained`: the words in rows of the text against its dealt lines")
    chain.add_argument("files", nargs="+")
    chain.add_argument("--show", type=int, default=SHOWN)
    chain.add_argument("--deals", type=int, default=0, help="per procedure shown, so many more deals than the jobs counted")
    chain.add_argument(
        "--forbidden", type=int, default=0, help="over so many procedures with the text most under its deals: the neighbours the standing forbids"
    )
    teller = commands.add_parser("readings", help="in how many ways a reader with the wheel reads a word a procedure writes")
    teller.add_argument("--keys", required=True, help="procedures, comma separated")
    teller.add_argument("--on", default=ds.MIDDLE, choices=(ds.SIGN, ds.MIDDLE), help="where a dial lies on the sign of its letter")
    teller.add_argument("--either", action="store_true", help="a word may begin with either disc, not only with the procedure's first")
    judge = commands.add_parser("against", help="the wheel as it is against the nulls of the marks: procedures per words in rows and letters told apart")
    judge.add_argument("files", nargs="+", help="checkpoints of `run`, with and without --marks-draw")
    taker = commands.add_parser("without", help="what procedures write when one sign is taken out of every word: which sign the pieces cannot supply")
    taker.add_argument("--keys", required=True, help="procedures, comma separated")
    taker.add_argument("--signs", default=WITHOUT, help="the signs taken out one at a time, comma separated")
    reader = commands.add_parser("read", help="what one procedure writes, line by line, and the words it does not")
    reader.add_argument("--key", required=True, help="the procedure as `summary` prints it: dials.first.part of 3.part of 4")
    reader.add_argument("--only", default="", help="only the lines whose name begins so, as f66r")
    for command in (runner, grower, jobs, summary, chain, teller, reader, taker):
        command.add_argument("--pages", default=ds.PAGES)
    return parser.parse_args()


def run_part(args: argparse.Namespace, text: Text) -> None:
    reg = registration()
    if args.anchor not in text.names:
        raise ValueError(f"no line {args.anchor} in the pages read")

    anchor = [text.types[text.type_of[token]] for token in text.lines[text.names.index(args.anchor)][: args.words]]
    shape = chained_triples() if args.chained else triples()
    mine = shape[args.part :: args.parts]
    mixed = [dealt(text, streams.rng(SEED, "dial_sweep", "chain", draw)) for draw in range(CHAIN_DEALS)] if args.chained else []
    if args.limit:
        mine = mine[: args.limit]
    print(
        f"{JOB} {FORMAT} registration {reg[:16]}; {'chained, no anchor' if args.chained else f'anchor {args.anchor}, its first {args.words} words'}; part {args.part}/{args.parts}: {len(mine)} of {len(shape)} triples",
        flush=True,
    )
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "anchor": args.anchor,
        "words": args.words,
        "marks_draw": args.marks_draw,
        "part": args.part,
        "parts": args.parts,
        "triples": [],
        "tried": 0,
        "procedures": {},
        "dealt": {},
        "free": 0,
        "chained": args.chained,
        "finished": False,
    }

    def checkpoint() -> None:
        if path is None:
            return

        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    done = {tuple(one) for one in record["triples"]}
    progress = report.Progress(
        report.job_name(path) if path else report.job_name(), total=len(mine), part="triples", unit="triple", done=len(done), checkpoint=checkpoint
    )
    started = time.time()
    for triple in mine:
        if triple in done:
            continue

        dials, first, own = triple
        found = 0
        for beside in range(len(ds.parts_of(other(first) if args.chained else 4))):
            part_3, part_4 = (beside, own) if args.chained and first == 4 else (own, beside)
            procedure = ds.Procedure(ds.dial_pairs()[dials], first, ds.parts_of(3)[part_3], ds.parts_of(4)[part_4])
            key = f"{dials}.{first}.{part_3}.{part_4}"
            record["tried"] += 1
            if args.chained:
                score = scored(procedure, text)
                if (score.in_rows + score.alone) / score.open < CHAIN_WORDS:
                    continue
                if not score.alone:
                    record["free"] += 1
                    continue

                record["procedures"][key] = score.as_record()
                record["dealt"][key] = [scored(procedure, one).in_rows for one in mixed]
                found += 1
                continue
            if not writes_in_a_row(procedure, anchor):
                continue

            record["procedures"][key] = scored(procedure, text).as_record()
            found += 1
        record["triples"].append(list(triple))
        progress.advance(1, f"{dials}.{first}.{own}")
        print(f"{dials}.{first}.{own}: {found} procedures kept; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(
        f"{len(mine)} triples of the part, {record['tried']} procedures tried, {len(record['procedures'])} scored; {time.time() - started:.0f} s here; peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB",
        flush=True,
    )


@functools.cache
def chained_triples() -> list[tuple[int, int, int]]:
    """
    The procedures whose first piece of a word is cut by a knife between the two turning discs, cut for the jobs: a
    pair of dials, the disc a word begins with, such a part of that disc; a job takes each with every part of the
    other disc. Only there does the standing the word before left reach into the next word.
    """
    between = set(ds.DISCS)
    return [
        (dials, first, own)
        for dials in range(len(ds.dial_pairs()))
        for first in ds.DISCS
        for own, part in enumerate(ds.parts_of(first))
        if {part.blade.marker.ring, part.blade.ring} == between
    ]


@functools.cache
def triples() -> list[tuple[int, int, int]]:
    """The shape cut for the jobs: a pair of dials, the disc a word begins with, a part of ring 3; a job takes each with every part of ring 4."""
    return list(itertools.product(range(len(ds.dial_pairs())), ds.DISCS, range(len(ds.parts_of(3)))))


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (cut, knife, dialing, ds)) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


def load(path: Path | None, reg: str, name: str | None) -> dict | None:
    if path is not None and name is not None:
        job.pull_checkpoint(path)
    if path is None or not path.exists():
        return None

    record = json.loads(path.read_bytes())
    if record.get("registration") != reg:
        print(f"{path}: registration {str(record.get('registration'))[:12]}, not {reg[:12]}: starts afresh", file=sys.stderr, flush=True)
        return None
    return record


def writes_in_a_row(procedure: ds.Procedure, words: list[Word]) -> bool:
    """The procedure writes the words one after another from a free standing. Tried on the bare pieces first: most procedures have no piece the first word begins with."""
    pieces = pieces_of(procedure, ds.SIGN)
    if not all(spelled_by(spellings, procedure.first, pieces) for spellings in words):
        return False

    standings = ANYWHERE
    for spellings in words:
        standings = ends(spellings, procedure.first, pieces, standings)
        if not standings.any():
            return False
    return True


def spelled_by(spellings: Word, first: int, pieces: Pieces) -> bool:
    """A word is some pieces of the two discs in turn, the standings aside (a quick no)."""
    for word in spellings:
        seen = {(0, first)}
        frontier = [(0, first)]
        while frontier:
            at, ring = frontier.pop()
            for piece, _ in pieces[ring]:
                if word[at : at + len(piece)] != piece:
                    continue
                if at + len(piece) == len(word):
                    return True

                after = (at + len(piece), other(ring))
                if after not in seen:
                    seen.add(after)
                    frontier.append(after)
    return False


def scored(procedure: ds.Procedure, text: Text) -> ds.Score:
    """What a procedure writes over the pages (module, Measure) and its capacity."""
    pieces = pieces_of(procedure, ds.SIGN)
    anew: dict[Word, np.ndarray] = {}
    in_rows = alone = starts = longest = open_words = 0
    for line in text.lines:
        words = [text.types[text.type_of[token]] for token in line]
        standings = ANYWHERE
        run_length = 0
        unbroken = True
        for at, spellings in enumerate(words):
            if not spellings or ds.benched(spellings):
                standings, run_length, unbroken = ANYWHERE, 0, False
                continue

            open_words += 1
            got = from_anywhere(spellings, procedure.first, pieces, anew) if standings is ANYWHERE else ends(spellings, procedure.first, pieces, standings)
            if got.any():
                in_rows += 1
                run_length += 1
                standings = got
            else:
                unbroken = False
                got = from_anywhere(spellings, procedure.first, pieces, anew)
                alone += bool(got.any())
                run_length = 1 if got.any() else 0
                standings = got if got.any() else ANYWHERE
            longest = max(longest, run_length)
            starts += at == ds.START_WORDS - 1 and unbroken
    written, apart, sure = capacity(procedure)
    return ds.Score(len(text.lines), open_words, in_rows, alone, starts, longest, written, apart, sure)


def from_anywhere(spellings: Word, first: int, pieces: Pieces, known: dict[Word, np.ndarray]) -> np.ndarray:
    if spellings not in known:
        known[spellings] = ends(spellings, first, pieces, ANYWHERE)
    return known[spellings]


def ends(spellings: Word, first: int, pieces: Pieces, standings: np.ndarray) -> np.ndarray:
    """[place of ring 3's dial][place of ring 4's dial] the standings a word (any of its spellings) can end on from `standings` (of its shape: all the places, or a block of them with the pieces cut to it)."""
    out = np.zeros(standings.shape, dtype=bool)
    for word in spellings:
        reach: dict[tuple[int, int], np.ndarray] = {(0, first): standings}
        for at in range(len(word)):
            for ring in ds.DISCS:
                got = reach.get((at, ring))
                if got is None:
                    continue

                came = got.any(axis=0)[None, :] if ring == ds.DISCS[0] else got.any(axis=1)[:, None]
                for piece, where in pieces[ring]:
                    if word[at : at + len(piece)] != piece:
                        continue

                    here = where & came
                    if not here.any():
                        continue
                    if at + len(piece) == len(word):
                        out |= here
                        continue

                    key = (at + len(piece), other(ring))
                    reach[key] = reach[key] | here if key in reach else here
    return out


def capacity(procedure: ds.Procedure | Grown) -> tuple[float, float, float]:
    """
    With the dials on the middles of the signs: of the 17 letters of a disc at each standing of the other disc, the
    share that writes a piece on some copy of its sign; the share that has there a piece no other letter writes (a
    reader tells it apart); and of all the pieces the letters write there, the share that are one letter's alone (a
    disc with more parts gives a letter more pieces, and one of its own is not enough to read every word). Both
    discs together.
    """
    pieces = pieces_of(procedure, ds.MIDDLE)
    written = apart = 0.0
    pairs = own = 0
    for ring in ds.DISCS:
        if not pieces[ring]:
            continue

        stacked = np.stack([where if ring == ds.DISCS[0] else where.T for _, where in pieces[ring]])
        by_sign = stacked.reshape(len(stacked), COPIES, SIGNS, PLACES).any(axis=1)
        alone_there = by_sign & (by_sign.sum(axis=1) == 1)[:, None, :]
        written += float(by_sign.any(axis=0).mean())
        apart += float(alone_there.any(axis=0).mean())
        pairs += int(by_sign.sum())
        own += int(alone_there.sum())
    return round(written / len(ds.DISCS), 4), round(apart / len(ds.DISCS), 4), round(own / pairs, 4) if pairs else 0.0


def pieces_of(procedure: ds.Procedure | Grown, lies_on: str) -> Pieces:
    """Per disc the pieces copied after its letters; of a disc with more parts, a piece where any of them copies it."""
    out: Pieces = {}
    for ring in ds.DISCS:
        found: dict[knife.Letters, np.ndarray] = {}
        for part in parts(procedure, ring):
            for piece, where in matrices(part, procedure.dials, lies_on):
                found[piece] = found[piece] | where if piece in found else where
        out[ring] = list(found.items())
    return out


def parts(procedure: ds.Procedure | Grown, ring: int) -> tuple[ds.Part, ...]:
    if isinstance(procedure, Grown):
        return procedure.parts_3 if ring == ds.DISCS[0] else procedure.parts_4
    return (procedure.part_3 if ring == ds.DISCS[0] else procedure.part_4,)


@dataclasses.dataclass(frozen=True)
class Grown:
    """A procedure (parts_3 and parts_4 are of the first and the second turning disc, rings 3 and 4 as drawn) whose disc may copy more than one part after a letter (RemoteFox 8 Nov 2026: the steps of copying "bude jich urcite vic"); which of them is taken is left open here, the pieces say it to the reader."""

    dials: tuple[knife.Marker, knife.Marker]
    first: int
    parts_3: tuple[ds.Part, ...]
    parts_4: tuple[ds.Part, ...]

    def describe(self) -> str:
        lines = [f"dials {self.dials[0].describe()} and {self.dials[1].describe()}; a word begins with ring {self.first}"]
        for ring, found in zip(ds.DISCS, (self.parts_3, self.parts_4)):
            lines += [f"    after a letter of ring {ring}: {part.describe()}" for part in found]
        return "\n".join(lines)

    @property
    def key(self) -> str:
        own = ["+".join(str(ds.parts_of(ring).index(part)) for part in found) for ring, found in zip(ds.DISCS, (self.parts_3, self.parts_4))]
        return f"{ds.dial_pairs().index(self.dials)}.{self.first}.{own[0]}.{own[1]}"


def grown_of(key: str) -> Grown:
    """A procedure of a key `dials.first.parts of 3.parts of 4`, the parts of a disc joined by `+`."""
    dials, first, of_3, of_4 = key.split(".")
    return Grown(
        ds.dial_pairs()[int(dials)],
        int(first),
        tuple(ds.parts_of(ds.DISCS[0])[int(one)] for one in of_3.split("+")),
        tuple(ds.parts_of(ds.DISCS[1])[int(one)] for one in of_4.split("+")),
    )


def choose_seeds(files: list[Path], words: float, apart: float) -> list[str]:
    """Out of finished jobs: the procedures with at least so many words in rows and letters told apart, one of every set with the same score."""
    found: dict[str, dict] = {}
    for path in files:
        found |= json.loads(path.read_bytes())["procedures"]
    kept: dict[tuple, str] = {}
    for key in sorted(found):
        got = found[key]
        if got["in_rows"] / got["open"] >= words and got["apart"] >= apart:
            kept.setdefault((got["in_rows"], got["starts"], got["longest"], got["written"], got["apart"], key.split(".")[1]), key)
    return sorted(kept.values())


def grow(args: argparse.Namespace, text: Text) -> None:
    """A job of the pool: each of its seeds with one more part on either disc; kept when it writes more words than the seed."""
    reg = registration()
    listing = json.loads(job.bundle_file(SEEDS).read_text())
    mine = listing["seeds"][args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(f"{JOB} {FORMAT} registration {reg[:16]}; grow: part {args.part}/{args.parts}: {len(mine)} of {len(listing['seeds'])} seeds", flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "anchor": f"grown from {SEEDS}",
        "words": 0,
        "part": args.part,
        "parts": args.parts,
        "seeds": {},
        "tried": 0,
        "procedures": {},
        "finished": False,
    }

    def checkpoint() -> None:
        if path is None:
            return

        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    progress = report.Progress(
        report.job_name(path) if path else report.job_name(),
        total=len(mine),
        part="seeds",
        unit="seed",
        done=sum(1 for key in mine if key in record["seeds"]),
        checkpoint=checkpoint,
    )
    started = time.time()
    for key in mine:
        if key in record["seeds"]:
            continue

        seed = grown_of(key)
        base = scored(seed, text)
        better = 0
        for ring in ds.DISCS:
            for part in ds.parts_of(ring):
                if part in parts(seed, ring):
                    continue

                more = dataclasses.replace(seed, **{f"parts_{ring}": parts(seed, ring) + (part,)})
                record["tried"] += 1
                if not spells_more(more, seed, ring, part):
                    continue

                score = scored(more, text)
                if score.in_rows > base.in_rows:
                    record["procedures"][more.key] = score.as_record()
                    better += 1
        record["seeds"][key] = base.as_record()
        progress.advance(1, key)
        print(f"{key}: {base.in_rows} words in rows, apart {base.apart}; {better} of the grown write more; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(
        f"{len(mine)} seeds of the part, {record['tried']} grown tried, {len(record['procedures'])} write more; {time.time() - started:.0f} s here; peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB",
        flush=True,
    )


def spells_more(more: Grown, seed: Grown, ring: int, part: ds.Part) -> bool:
    """The new part copies a piece the disc did not copy before (else the grown procedure writes what the seed writes)."""
    before = {piece for one in parts(seed, ring) for piece, _ in matrices(one, seed.dials, ds.SIGN)}
    return any(piece not in before for piece, _ in matrices(part, more.dials, ds.SIGN))


@functools.lru_cache(maxsize=500)
def matrices(part: ds.Part, dials: tuple[knife.Marker, knife.Marker], lies_on: str) -> list[tuple[knife.Letters, np.ndarray]]:
    """Per piece the part copies somewhere: the standings [place of ring 3's dial][place of ring 4's dial] at which it does."""
    dial = {ring: mark for disc, mark in zip(ds.DISCS, dials) for ring in ds.DISC_RINGS[disc]}
    full = ds.whole_table(part, dial.get(part.blade.marker.ring), dial.get(part.blade.ring), lies_on)
    found: dict[knife.Letters, np.ndarray] = {}
    for at, row in enumerate(full):
        for beside, cell in enumerate(row):
            for piece in cell:
                if piece not in found:
                    found[piece] = np.zeros((len(full), len(row)), dtype=bool)
                found[piece][at, beside] = True
    grids = np.meshgrid(np.arange(PLACES), np.arange(PLACES), indexing="ij")
    place = {ring: grid for disc, grid in zip(ds.DISCS, grids) for ring in ds.DISC_RINGS[disc]}
    rows = place.get(part.blade.marker.ring, 0)
    columns = place.get(part.blade.ring, 0)
    return [(piece, np.ascontiguousarray(np.broadcast_to(where[rows, columns], (PLACES, PLACES)))) for piece, where in found.items()]


def lay_out(layout: str) -> None:
    """dial_sieve.lay_out, and the kept matrices of the parts dropped with it: a part means another thing on another wheel."""
    ds.lay_out(layout)
    matrices.cache_clear()


def other(ring: int) -> int:
    return ds.DISCS[1 - ds.DISCS.index(ring)]


def describe_runs(text: Text, files: list[Path], show: int, rngs: list[random.Random]) -> str:
    """Over finished jobs: how the procedures lie between writing the words and being told apart, and the best by both."""
    records = [json.loads(path.read_bytes()) for path in files]
    found: dict[str, dict] = {}
    for record in records:
        found |= record["procedures"]
    tried = sum(record["tried"] for record in records)
    out = [
        f"anchor {records[0]['anchor']}, its first {records[0]['words']} words; jobs {len(records)} of {records[0]['parts']}; procedures tried {tried}, written the anchor and scored {len(found)}"
    ]
    if not found:
        return "\n".join(out)

    rows = np.array([got["in_rows"] / got["open"] for got in found.values()])
    sure = np.array([got.get("sure") or got["apart"] for got in found.values()])
    apart = np.minimum(np.array([got["apart"] for got in found.values()]), sure)
    out.append("\nprocedures by the words of the pages written in rows (down) and the letters a reader tells apart (across), at least")
    out.append(
        "(told apart: the smaller of the share of letters with a piece of their own and, where it is counted, the share of all pieces that are one letter's alone):"
    )
    out.append("  words \\ apart " + "".join(f"{step:9.1f}" for step in (0.0, *APART_STEPS)))
    for words in ROWS_STEPS:
        out.append(f"  {words:13.1f} " + "".join(f"{int(((rows >= words) & (apart >= step)).sum()):9d}" for step in (0.0, *APART_STEPS)))
    both = np.minimum(rows, apart)
    out.append(
        f"\nthe most of both at once (the smaller of the two shares): {both.max():.3f}; the most words {rows.max():.3f}, the most apart {apart.max():.3f}"
    )
    if records[0].get("marks_draw"):
        out.append(
            f"\na null: every mark at an angle drawn evenly on its ring (draw {records[0]['marks_draw']}); the procedures are not listed, their keys name the marks of the wheel as it is"
        )
        return "\n".join(out)

    keys = list(found)
    mixed = [dealt(text, rng) for rng in rngs]
    out.append(f"\nthe {show} procedures with most of both:")
    if mixed:
        out.append(
            f"(dealt: the words in rows with the words of every page dealt anew over its lines, {len(mixed)} deals; what the order of the text adds is the difference)"
        )
    for at in np.argsort(-both)[:show]:
        procedure = grown_of(keys[at])
        out.append(f"\n  key {keys[at]}: {ds.Score(**found[keys[at]]).describe()}")
        if mixed:
            drawn = [scored(procedure, one).in_rows for one in mixed]
            out.append(
                f"    dealt: mean {sum(drawn) / len(drawn):.1f}, {min(drawn)} to {max(drawn)}; deals with as many words in rows as the text or more: {sum(1 for one in drawn if one >= found[keys[at]]['in_rows'])} of {len(drawn)}"
            )
        out.append(f"  {procedure.describe()}")
    return "\n".join(out)


def describe_chained(text: Text, files: list[Path], show: int, rngs: list[random.Random], worst: int = 0) -> str:
    """
    Over the jobs of `run --chained`: does the text hold in rows better than its own words dealt anew over the lines.
    Of the deals a job counted, a text that is one more deal stands above all of them at one procedure in
    (deals + 1); the share of procedures where it does, beside that, is the reading. The procedures share pieces, so
    the count is not a test of each; the ones shown are counted again on deals the jobs did not see.
    """
    records = [json.loads(path.read_bytes()) for path in files]
    found: dict[str, dict] = {}
    drawn: dict[str, list[int]] = {}
    for record in records:
        if not record.get("chained"):
            raise ValueError(f"a checkpoint of a run without --chained among {len(files)} files")

        found |= record["procedures"]
        drawn |= record["dealt"]
    tried = sum(record["tried"] for record in records)
    free = sum(record["free"] for record in records)
    out = [
        f"chained procedures, no anchor; jobs {len(records)} of {records[0]['parts']}; procedures tried {tried}",
        f"  write under {CHAIN_WORDS} of the words at all: {tried - free - len(found)}",
        f"  write more, and no word is forbidden by the standing the word before left: {free}",
        f"  write more, and the standing forbids a word (kept, each beside {CHAIN_DEALS} deals): {len(found)}",
    ]
    if not found:
        return "\n".join(out)

    keys = list(found)
    rows = np.array([found[key]["in_rows"] for key in keys])
    alone = np.array([found[key]["alone"] for key in keys])
    deals = np.array([drawn[key] for key in keys])
    over = rows - deals.mean(axis=1)
    out.append("\nwords the standing forbids (written, but not from where the word before ended), per procedure kept:")
    out.append(
        f"  median {int(np.median(alone))}, nine in ten at most {int(np.quantile(alone, 0.9))}, most {int(alone.max())} of {found[keys[0]]['open']} words"
    )
    out.append("\nwords in rows, the text less the mean of its deals:")
    out.append(
        f"  median {np.median(over):+.1f}, one in ten under {np.quantile(over, 0.1):+.1f}, one in ten over {np.quantile(over, 0.9):+.1f}, least {over.min():+.1f}, most {over.max():+.1f}"
    )
    above = int((rows[:, None] > deals).all(axis=1).sum())
    below = int((rows[:, None] < deals).all(axis=1).sum())
    chance = len(keys) / (deals.shape[1] + 1)
    out.append(f"  the text above every deal: {above} procedures; under every deal: {below}; either by chance about {chance:.0f}")
    out.append("\nthe same among the procedures whose standing forbids at least so many words:")
    for least in (5, 10, 20, 50, 100):
        some = alone >= least
        if not some.any():
            break

        out.append(
            f"  {least:4d}: {int(some.sum()):7d} procedures; median {np.median(over[some]):+.1f}, most {over[some].max():+.1f}; above every deal {int((rows[some][:, None] > deals[some]).all(axis=1).sum())}, under every deal {int((rows[some][:, None] < deals[some]).all(axis=1).sum())}, by chance about {some.sum() / (deals.shape[1] + 1):.0f}"
        )

    mixed = [dealt(text, rng) for rng in rngs]
    out.append(f"\nthe {show} procedures with the text most above its deals:")
    if mixed:
        out.append(f"(again: the words in rows over {len(mixed)} deals the jobs did not count)")
    for at in np.argsort(-over, kind="stable")[:show]:
        procedure = grown_of(keys[at])
        out.append(f"\n  key {keys[at]}: {ds.Score(**found[keys[at]]).describe()}")
        out.append(f"    dealt in the job: {drawn[keys[at]]}; the text less their mean {over[at]:+.1f}")
        if mixed:
            again = [scored(procedure, one).in_rows for one in mixed]
            out.append(
                f"    again: mean {sum(again) / len(again):.1f}, {min(again)} to {max(again)}; deals with as many words in rows as the text or more: {sum(1 for one in again if one >= rows[at])} of {len(again)}"
            )
        out.append(f"  {procedure.describe()}")
    if worst:
        out.append("")
        out.append(describe_forbidden(text, [keys[at] for at in np.argsort(over, kind="stable")[:worst]], mixed))
    return "\n".join(out)


def describe_forbidden(text: Text, keys: list[str], mixed: list[Text]) -> str:
    """
    Over the procedures with the text most under its deals: the neighbours the standing forbids (the second word is
    written, but not from where the first ended), and for their commonest kinds (last sign | first sign) how often
    the text has such neighbours beside its deals. A kind the text has more often than its deals is the seam of
    the text; a procedure that forbids it goes against the seam.
    """
    pairs: collections.Counter = collections.Counter()
    for key in keys:
        pairs.update((before, after) for _, before, after in forbidden(grown_of(key), text))
    kinds: collections.Counter = collections.Counter()
    for (before, after), count in pairs.items():
        kinds[before[-1], after[0]] += count
    out = [
        f"over the {len(keys)} procedures with the text most under its deals, the neighbours the standing forbids ({sum(pairs.values())}, of them the same word twice {sum(count for (before, after), count in pairs.items() if before == after)}):"
    ]
    out.append("  " + ", ".join(f"{''.join(before)} | {''.join(after)} ×{count}" for (before, after), count in pairs.most_common(20)))
    out.append("their kinds, and such neighbours in the text beside its deals:")
    for (last, first), count in kinds.most_common(KINDS_SHOWN):
        line = f"  -{last} | {first}-: {count} of the forbidden; in the text {neighbours(text, last, first)}"
        if mixed:
            drawn = [neighbours(one, last, first) for one in mixed]
            line += f"; dealt mean {sum(drawn) / len(drawn):.1f}, {min(drawn)} to {max(drawn)}; deals with as many or more {sum(1 for one in drawn if one >= neighbours(text, last, first))} of {len(drawn)}"
        out.append(line)
    return "\n".join(out)


def forbidden(procedure: ds.Procedure | Grown, text: Text) -> list[tuple[str, knife.Letters, knife.Letters]]:
    """The neighbours (line, word, the word after) where the second word is written from a free standing and not from where the first ended; as many as `scored` counts alone."""
    pieces = pieces_of(procedure, ds.SIGN)
    anew: dict[Word, np.ndarray] = {}
    out = []
    for name, line in zip(text.names, text.lines):
        standings = ANYWHERE
        before: Word | None = None
        for spellings in (text.types[text.type_of[token]] for token in line):
            if not spellings or ds.benched(spellings):
                standings, before = ANYWHERE, None
                continue

            alone = from_anywhere(spellings, procedure.first, pieces, anew)
            got = alone if standings is ANYWHERE else ends(spellings, procedure.first, pieces, standings)
            if not got.any() and alone.any():
                out.append((name, before[0], spellings[0]))
            standings = got if got.any() else alone if alone.any() else ANYWHERE
            before = spellings
    return out


def neighbours(text: Text, last: str, first: str) -> int:
    """The words without a bench that end with one sign and stand before a word without a bench that begins with the other."""
    count = 0
    for line in text.lines:
        words = [text.types[text.type_of[token]] for token in line]
        for before, after in zip(words, words[1:]):
            if before and after and not ds.benched(before) and not ds.benched(after):
                count += before[0][-1] == last and after[0][0] == first
    return count


def describe_readings(text: Text, procedures: list[tuple[str, Grown]], lies_on: str, either: bool) -> str:
    """
    Per procedure, of the words it writes each by itself from a free standing: in how many ways a reader with the
    wheel reads the word (`readings`). One reading a word is what a cipher needs (RemoteFox 22 Oct 2026: five
    scribes wrote and read the book); `capacity` asks less, that a letter has somewhere a piece of its own.
    """
    words = collections.Counter(text.types[kind] for kind in text.type_of if text.types[kind] and not ds.benched(text.types[kind]))
    out = []
    for key, procedure in procedures:
        pieces = pieces_of(procedure, lies_on)
        firsts = ds.DISCS if either else (procedure.first,)
        counts = {word: len(readings(word, firsts, pieces)) for word in words}
        written = [word for word in words if counts[word]]
        spread = np.array([counts[word] for word in written for _ in range(words[word])])
        out.append(f"key {key}; the dials on the {lies_on} of a sign; a word begins with {'either disc' if either else f'ring {procedure.first}'}")
        out.append(procedure.describe())
        out.append(f"  words written: {len(spread)} of {sum(words.values())} without a bench ({len(spread) / sum(words.values()):.3f})")
        if not len(spread):
            out.append("")
            continue

        out.append(
            f"  readings a word: one {int((spread == 1).sum())} ({(spread == 1).mean():.3f}), two to four {int(((spread > 1) & (spread <= 4)).sum())}, five to twenty {int(((spread > 4) & (spread <= 20)).sum())}, more {int((spread > 20).sum())}; median {int(np.median(spread))}, mean of log2 {np.log2(spread).mean():.2f} bits"
        )
        shown = sorted(written, key=lambda word: -words[word])[:14]
        out.append("  the most frequent, with their readings: " + ", ".join(f"{''.join(word[0])} ×{words[word]}: {counts[word]}" for word in shown))
        for word in [one for one in shown if counts[one] == 1][:4]:
            out.append(f"    {''.join(word[0])} = {' '.join(next(iter(readings(word, firsts, pieces))))}")
        out.append("")
    return "\n".join(out)


def readings(spellings: Word, firsts: tuple[int, ...], pieces: Pieces) -> set[tuple[str, ...]]:
    """
    The runs of letters by which a word is written from a free standing, the discs in turn: per piece the disc set
    and the sign of the row under its dial (`3:5`), whichever of the four copies of the sign. Cut off a little
    above READINGS_CAP.
    """
    out: set[tuple[str, ...]] = set()
    for word in spellings:

        @functools.cache
        def rest(at: int, ring: int, left: int) -> frozenset[tuple[str, ...]]:
            """From sign `at` on, the next letter on disc `ring`, the other disc left at place `left` (-1: anywhere)."""
            found: set[tuple[str, ...]] = set()
            for piece, where in pieces[ring]:
                if word[at : at + len(piece)] != piece:
                    continue

                table = where if ring == ds.DISCS[0] else where.T
                for place in np.nonzero(table.any(axis=1) if left < 0 else table[:, left])[0]:
                    letter = f"{ring}:{int(place) % SIGNS}"
                    if at + len(piece) == len(word):
                        found.add((letter,))
                        continue

                    found.update((letter, *tail) for tail in rest(at + len(piece), other(ring), int(place)))
                    if len(found) > READINGS_CAP:
                        return frozenset(found)
            return frozenset(found)

        for first in firsts:
            out |= rest(0, first, -1)
    return out


def describe_without(text: Text, procedures: list[tuple[str, Grown]], signs: list[str]) -> str:
    """
    Per procedure the words it writes as they stand, and with one sign taken out of every word (a word left with no
    sign counts as written). A sign whose removal adds many words is one the procedure's pieces do not supply; the
    other signs are the control, taking a sign out makes a word shorter whatever the sign. Each word by itself, from
    a free standing.
    """
    out = []
    for key, procedure in procedures:
        pieces = pieces_of(procedure, ds.SIGN)
        known: dict[Word, bool] = {}

        def written(spellings: Word) -> bool:
            if spellings not in known:
                known[spellings] = bool(ends(spellings, procedure.first, pieces, ANYWHERE).any())
            return known[spellings]

        words = [text.types[kind] for kind in text.type_of if text.types[kind] and not ds.benched(text.types[kind])]
        base = sum(1 for spellings in words if written(spellings))
        out.append(f"key {key}: {scored(procedure, text).describe()}")
        out.append(f"{procedure.describe()}")
        out.append(f"  as the words stand: {base} of {len(words)} ({base / len(words):.3f})")
        out.append("  without   written   share    gain   words with the sign   of them written without it")
        for sign in signs:
            got = with_it = with_it_got = 0
            for spellings in words:
                left = tuple(dict.fromkeys(tuple(one for one in spelling if one != sign) for spelling in spellings))
                left = tuple(word for word in left if word)
                fine = not left or written(left)
                has = any(sign in spelling for spelling in spellings)
                got += fine
                with_it += has
                with_it_got += has and fine
            out.append(
                f"  {sign:7s}   {got:7d}   {got / len(words):.3f}   {got - base:+5d}   {with_it:19d}   {with_it_got:5d} ({with_it_got / max(1, with_it):.2f})"
            )
        out.append("")
    return "\n".join(out)


def describe_against(files: list[Path]) -> str:
    """
    The procedures that write the anchor, counted by the words in rows and the letters with a piece of their own
    (`apart`, counted alike in every run), for the wheel as it is and for every draw of the marks beside it. A cell
    where the wheel has more than every draw is where the special signs as marks give what marks anywhere do not.
    """
    runs: dict[int, dict[str, dict]] = {}
    tried: dict[int, int] = {}
    for path in files:
        record = json.loads(path.read_bytes())
        draw = record.get("marks_draw", 0)
        runs.setdefault(draw, {}).update(record["procedures"])
        tried[draw] = tried.get(draw, 0) + record["tried"]
    draws = sorted(runs)
    out = ["marks: " + ", ".join("the wheel as it is" if draw == 0 else f"draw {draw}" for draw in draws)]
    out.append("procedures tried:        " + "".join(f"{tried[draw]:10d}" for draw in draws))
    out.append("write the anchor:        " + "".join(f"{len(runs[draw]):10d}" for draw in draws))
    shares = {
        draw: (np.array([got["in_rows"] / got["open"] for got in runs[draw].values()]), np.array([got["apart"] for got in runs[draw].values()]))
        for draw in draws
    }
    out.append("\nwords in rows at least, letters with a piece of their own at least:")
    for words in ROWS_STEPS:
        for apart in APART_STEPS:
            counts = [int(((shares[draw][0] >= words) & (shares[draw][1] >= apart)).sum()) for draw in draws]
            out.append(f"  words {words:.1f} apart {apart:.1f}  " + "".join(f"{count:10d}" for count in counts))
    out.append("\nthe most of both at once: " + "".join(f"{np.minimum(*shares[draw]).max():10.3f}" for draw in draws))
    out.append("the most apart:           " + "".join(f"{shares[draw][1].max():10.3f}" for draw in draws))
    for words in (0.3, 0.5):
        out.append(f"most apart, words >= {words}: " + "".join(f"{shares[draw][1][shares[draw][0] >= words].max(initial=0):10.3f}" for draw in draws))
    return "\n".join(out)


def describe_read(text: Text, procedure: ds.Procedure, only: str) -> str:
    """The lines as the procedure writes them, marked as dial_sieve.describe_read marks them, and the words it does not write."""
    pieces = pieces_of(procedure, ds.SIGN)
    anew: dict[Word, np.ndarray] = {}
    out = [procedure.describe(), scored(procedure, text).describe(), ""]
    missed: dict[str, int] = {}
    for name, line in zip(text.names, text.lines):
        if not name.startswith(only):
            continue

        shown = []
        standings = ANYWHERE
        for token in line:
            spellings = text.types[text.type_of[token]]
            word = text.words[token]
            if not spellings or ds.benched(spellings):
                shown.append(f"[{word}]")
                standings = ANYWHERE
                continue

            got = from_anywhere(spellings, procedure.first, pieces, anew) if standings is ANYWHERE else ends(spellings, procedure.first, pieces, standings)
            if got.any():
                shown.append(word)
                standings = got
                continue

            got = from_anywhere(spellings, procedure.first, pieces, anew)
            shown.append(f"// {word}" if got.any() else f"-{word}")
            if not got.any():
                missed[word] = missed.get(word, 0) + 1
            standings = got if got.any() else ANYWHERE
        out.append(f"{name:10s} {' '.join(shown)}")
    out.append("")
    ranked = sorted(missed.items(), key=lambda one: -one[1])
    out.append(f"not written, {sum(missed.values())} words of {len(missed)} kinds: " + ", ".join(f"{word} {count}" for word, count in ranked[:80]))
    return "\n".join(out)


ANYWHERE = np.ones((PLACES, PLACES), dtype=bool)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
