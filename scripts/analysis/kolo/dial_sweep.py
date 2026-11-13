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
Text      his readings (box.sources), the signs of the wheel (knife_sieve.Text); the dials lie anywhere on the
          letter's sign for the words (dialing.reach), on its middle for the capacity (dialing.table).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py run --part 0 --parts 400 --limit 4 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py jobs --parts 400 > dial_sweep_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py summary checkpoints/dial_sweep_*.json > results/<dir>/dial_sweep_run.txt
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
            print(f"{JOB}: run --anchor {args.anchor} --words {args.words} --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return

    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    if args.command == "run":
        run(args, text)
    if args.command == "summary":
        rngs = [streams.rng(SEED, "dial_sweep", "dealt", args.pages, draw) for draw in range(args.deals)]
        print(describe_runs(text, [Path(name) for name in args.files], args.show, rngs))
    if args.command == "read":
        print(describe_read(text, ds.procedure_of(args.key), args.only))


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
    runner.add_argument("--limit", type=int, default=0, help="only the first triples of the part (a probe of the time)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: words in rows against letters told apart")
    summary.add_argument("files", nargs="+")
    summary.add_argument("--show", type=int, default=SHOWN)
    summary.add_argument(
        "--deals", type=int, default=0, help="per procedure shown, the same count with the words of every page dealt anew over its lines, so many times"
    )
    reader = commands.add_parser("read", help="what one procedure writes, line by line, and the words it does not")
    reader.add_argument("--key", required=True, help="the procedure as `summary` prints it: dials.first.part of 3.part of 4")
    reader.add_argument("--only", default="", help="only the lines whose name begins so, as f66r")
    for command in (runner, jobs, summary, reader):
        command.add_argument("--pages", default=ds.PAGES)
    return parser.parse_args()


def run(args: argparse.Namespace, text: Text) -> None:
    reg = registration()
    if args.anchor not in text.names:
        raise ValueError(f"no line {args.anchor} in the pages read")

    anchor = [text.types[text.type_of[token]] for token in text.lines[text.names.index(args.anchor)][: args.words]]
    mine = triples()[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(
        f"{JOB} {FORMAT} registration {reg[:16]}; anchor {args.anchor}, its first {args.words} words; part {args.part}/{args.parts}: {len(mine)} of {len(triples())} triples",
        flush=True,
    )
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "anchor": args.anchor,
        "words": args.words,
        "part": args.part,
        "parts": args.parts,
        "triples": [],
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

    done = {tuple(one) for one in record["triples"]}
    progress = report.Progress(
        report.job_name(path) if path else report.job_name(), total=len(mine), part="triples", unit="triple", done=len(done), checkpoint=checkpoint
    )
    started = time.time()
    for triple in mine:
        if triple in done:
            continue

        dials, first, part_3 = triple
        found = 0
        for part_4 in range(len(ds.parts_of(4))):
            procedure = ds.Procedure(ds.dial_pairs()[dials], first, ds.parts_of(3)[part_3], ds.parts_of(4)[part_4])
            record["tried"] += 1
            if not writes_in_a_row(procedure, anchor):
                continue

            record["procedures"][f"{dials}.{first}.{part_3}.{part_4}"] = scored(procedure, text).as_record()
            found += 1
        record["triples"].append(list(triple))
        progress.advance(1, f"{dials}.{first}.{part_3}")
        print(f"{dials}.{first}.{part_3}: {found} of {len(ds.parts_of(4))} procedures write the anchor; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(
        f"{len(mine)} triples of the part, {record['tried']} procedures tried, {len(record['procedures'])} scored; {time.time() - started:.0f} s here; peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB",
        flush=True,
    )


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
    written, apart = capacity(procedure)
    return ds.Score(len(text.lines), open_words, in_rows, alone, starts, longest, written, apart)


def from_anywhere(spellings: Word, first: int, pieces: Pieces, known: dict[Word, np.ndarray]) -> np.ndarray:
    if spellings not in known:
        known[spellings] = ends(spellings, first, pieces, ANYWHERE)
    return known[spellings]


def ends(spellings: Word, first: int, pieces: Pieces, standings: np.ndarray) -> np.ndarray:
    """[place of ring 3's dial][place of ring 4's dial] the standings a word (any of its spellings) can end on from `standings`."""
    out = np.zeros((PLACES, PLACES), dtype=bool)
    for word in spellings:
        reach: dict[tuple[int, int], np.ndarray] = {(0, first): standings}
        for at in range(len(word)):
            for ring in ds.DISCS:
                got = reach.get((at, ring))
                if got is None:
                    continue

                came = got.any(axis=0)[None, :] if ring == 3 else got.any(axis=1)[:, None]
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


def capacity(procedure: ds.Procedure) -> tuple[float, float]:
    """
    With the dials on the middles of the signs: of the 17 letters of a disc at each standing of the other disc, the
    share that writes a piece on some copy of its sign, and the share that has there a piece no other letter writes.
    Both discs together.
    """
    pieces = pieces_of(procedure, ds.MIDDLE)
    written = apart = 0.0
    for ring in ds.DISCS:
        if not pieces[ring]:
            continue

        stacked = np.stack([where if ring == 3 else where.T for _, where in pieces[ring]])
        by_sign = stacked.reshape(len(stacked), COPIES, SIGNS, PLACES).any(axis=1)
        alone_there = by_sign & (by_sign.sum(axis=1) == 1)[:, None, :]
        written += float(by_sign.any(axis=0).mean())
        apart += float(alone_there.any(axis=0).mean())
    return round(written / len(ds.DISCS), 4), round(apart / len(ds.DISCS), 4)


def pieces_of(procedure: ds.Procedure, lies_on: str) -> Pieces:
    return {3: matrices(procedure.part_3, procedure.dials, lies_on), 4: matrices(procedure.part_4, procedure.dials, lies_on)}


@functools.lru_cache(maxsize=500)
def matrices(part: ds.Part, dials: tuple[knife.Marker, knife.Marker], lies_on: str) -> list[tuple[knife.Letters, np.ndarray]]:
    """Per piece the part copies somewhere: the standings [place of ring 3's dial][place of ring 4's dial] at which it does."""
    dial = dict(zip(ds.DISCS, dials))
    full = ds.whole_table(part, dial.get(part.blade.marker.ring), dial.get(part.blade.ring), lies_on)
    found: dict[knife.Letters, np.ndarray] = {}
    for at, row in enumerate(full):
        for beside, cell in enumerate(row):
            for piece in cell:
                if piece not in found:
                    found[piece] = np.zeros((len(full), len(row)), dtype=bool)
                found[piece][at, beside] = True
    place = dict(zip(ds.DISCS, np.meshgrid(np.arange(PLACES), np.arange(PLACES), indexing="ij")))
    rows = place.get(part.blade.marker.ring, 0)
    columns = place.get(part.blade.ring, 0)
    return [(piece, np.ascontiguousarray(np.broadcast_to(where[rows, columns], (PLACES, PLACES)))) for piece, where in found.items()]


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
    apart = np.array([got["apart"] for got in found.values()])
    out.append("\nprocedures by the words of the pages written in rows (down) and the letters a reader tells apart (across), at least:")
    out.append("  words \\ apart " + "".join(f"{step:9.1f}" for step in (0.0, *APART_STEPS)))
    for words in ROWS_STEPS:
        out.append(f"  {words:13.1f} " + "".join(f"{int(((rows >= words) & (apart >= step)).sum()):9d}" for step in (0.0, *APART_STEPS)))
    both = np.minimum(rows, apart)
    out.append(
        f"\nthe most of both at once (the smaller of the two shares): {both.max():.3f}; the most words {rows.max():.3f}, the most apart {apart.max():.3f}"
    )
    keys = list(found)
    mixed = [dealt(text, rng) for rng in rngs]
    out.append(f"\nthe {show} procedures with most of both:")
    if mixed:
        out.append(
            f"(dealt: the words in rows with the words of every page dealt anew over its lines, {len(mixed)} deals; what the order of the text adds is the difference)"
        )
    for at in np.argsort(-both)[:show]:
        procedure = ds.procedure_of(keys[at])
        out.append(f"\n  key {keys[at]}: {ds.Score(**found[keys[at]]).describe()}")
        if mixed:
            drawn = [scored(procedure, one).in_rows for one in mixed]
            out.append(
                f"    dealt: mean {sum(drawn) / len(drawn):.1f}, {min(drawn)} to {max(drawn)}; deals with as many words in rows as the text or more: {sum(1 for one in drawn if one >= found[keys[at]]['in_rows'])} of {len(drawn)}"
            )
        out.append(f"  {procedure.describe()}")
    return "\n".join(out)


def describe_read(text: Text, procedure: ds.Procedure, only: str) -> str:
    """The lines as the procedure writes them, marked as dial_sieve.describe_read marks them, and the words it does not write."""
    pieces = pieces_of(procedure, ds.SIGN)
    anew: dict[Word, np.ndarray] = {}
    out = [procedure.describe(), ""]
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
