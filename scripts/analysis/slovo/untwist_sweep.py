"""
Every rule of the turning wheel whose turns are seen in what is written, and every cut of a word with no rule,
untwisted without an order of the alphabet and judged by the battery of tests (a family for the pool).

RemoteFox, 20 Nov 2026: "jak doprdele poznate ze jste neco nasly nebo ne?"; "jakoze k cemu je teda cely beh toho co
ted resi pool?"; "tohle zapis do skillu jakoze se ma pouzivat pokazdy kdyz zkousime neco bruteforcovat ... at se ty
veci ze vcera a dneska daj do poolu znova s timhle". The families reader_sweep, state_sweep and state_more scored a
rule by the likelihood of a fitted table with the alphabet lying on the row in its order: a row in a mixed order
they could not see, and they gave no text. Here a rule is read by untwist.py and the battery.

Pieces    a cut of a word into symbols (move_reader.symbols_of, state_sweep.written, the 106 schemes of
          reader_sweep) under: no rule (the cut alone: a homophonic substitution); every rule of state_sweep and
          of state_more with no autokey on the plain letter (hidden 0): a fixed step a word, what the word before
          or the words before say, two symbols a word each with its own number of times, a step and a second
          feature, the counts by the paragraph, from a q-word, from a word with a bench.
A piece   untwist.searched on the text; on the text with the words of every line in another order (the turns read
          off the shuffled words), NULLS times; on held-out Latin laid on the row in a secret random order and
          written by the rule (the letters given back). Where the text stands MARGIN bits a symbol above the
          better of its nulls, and for the first piece of a job always, the untwisted places go through the battery of tests
          (untwist.judged_by_battery: A, C, d1, d2, E against the words of a line in another order) and the Latin
          the solver reads is kept; so is the planted Latin of the first piece, the whole way through.
          Every piece keeps the rows of its symbols, so the battery can be run on any piece later (`battery`).
Margin    the text stands about 0.07 bits a symbol above its nulls with no rule at all (`core none`: the seam,
          which every search sees); planted Latin stands 0.3 to 0.4 above. MARGIN lies between them.
Read      `summary`: the pieces whose planted Latin came back, by what the text has above the better of its nulls; for those
          the battery saw, its tests and the text it read. A find is Latin one can read, with the tests of the
          battery far above their nulls (the planted text: about 0.4 bits a symbol above, 0.66 of the letters
          inside words of the dictionary).
Assumed   by the agent: a state is a turn of the whole table by places of the row of 17; the features and cuts of
          state_sweep and state_more; one rule for the whole text; Latin (the battery's solver and dictionary
          are Latin; its test A looks at 27 languages but takes the alphabet in its order).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py run --part 0 --parts 20000 --limit 2 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py jobs --parts 1201 > untwist_sweep_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py summary checkpoints/untwist_sweep_*.json > results/<dir>/untwist_sweep_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py battery checkpoints/untwist_sweep_*.json --piece "core one.sum.line.5"
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import functools
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import reader_sweep
from analysis.slovo import state_more as more
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc

JOB = "untwist_sweep"
FORMAT = "untwist_sweep/1"
NO_RULE = sweep.NO_RULE
CUTS = ("core", "front", "unit", "core,ending", "front,ending", "start", "start,end", "high", "high,end", "piece")
SCHEME_OF_THE_SWEEP = "cut:"
NULLS = 2
MARGIN = 0.15
BACK = 0.9
SHOWN = 40


def main() -> None:
    args = parse_args()
    if args.command == "jobs":
        for part in range(args.parts):
            print(f"{JOB}: run --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return
    if args.command == "summary":
        print(describe_summary([Path(name) for name in args.files]))
        return
    if args.command == "battery":
        print(describe_battery([Path(name) for name in args.files], args.piece))
        return
    run_part(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="the pieces of a part: a cut under a rule untwisted, its nulls, planted Latin, the battery")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first pieces of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    jobs.add_argument("--parts", type=int, required=True)
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: the pieces above their nulls and what the battery read")
    summary.add_argument("files", nargs="+")
    battery = commands.add_parser("battery", help="the battery of tests on a piece of the checkpoints, from the rows it kept")
    battery.add_argument("files", nargs="+")
    battery.add_argument("--piece", required=True)
    return parser.parse_args()


def run_part(args: argparse.Namespace) -> None:
    reg = registration()
    everything = pieces()
    mine = everything[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(f"{JOB} {FORMAT} registration {reg[:16]}; part {args.part}/{args.parts}: {len(mine)} of {len(everything)} pieces", flush=True)
    path = Path(args.checkpoint) if args.checkpoint else None
    record = sweep.load(path, reg, args.job) or {"registration": reg, "format": FORMAT, "part": args.part, "parts": args.parts, "pieces": {}, "finished": False}

    def checkpoint() -> None:
        if path is None:
            return

        data = json.dumps(record, separators=(",", ":")).encode()
        path.write_bytes(data)
        if args.job is not None:
            job.push_checkpoint_bytes(report.job_name(path), data, force=True)

    progress = report.Progress(
        report.job_name(path) if path else report.job_name(), total=len(mine), part="pieces", unit="piece", done=len(record["pieces"]), checkpoint=checkpoint
    )
    for piece in mine:
        if piece.key in record["pieces"]:
            continue

        record["pieces"][piece.key] = judged(piece, whole_way=not record["pieces"])
        progress.advance(1, piece.key)
        print(f"{piece.key}: {json.dumps(record['pieces'][piece.key])}", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


def judged(piece: Piece, whole_way: bool = False) -> dict:
    """One cut under one rule (module, A piece); whole_way: the battery on the text and on its planted Latin whatever the margin."""
    started = time.time()
    words = written(piece.scheme)
    lines, kinds = sweep.numbered(words)
    text = untwist.Text.of(lines, more.turns_of(words, piece.rule))
    rng = streams.np_rng(SEED, JOB, piece.key)
    dice = streams.rng(SEED, JOB, "nulls", piece.key)
    found = untwist.searched(text, len(kinds), rng)
    nulls = []
    for _ in range(NULLS):
        mixed = [dice.sample(line, len(line)) for line in words]
        mixed_lines, mixed_kinds = sweep.numbered(mixed)
        nulls.append(untwist.searched(untwist.Text.of(mixed_lines, more.turns_of(mixed, piece.rule)), len(mixed_kinds), rng).score / len(text.symbols))
    plant, letters, _ = untwist.planted(text, kinds, streams.np_rng(SEED, JOB, "plant", piece.key))
    planted = untwist.searched(plant, len(kinds), rng)
    out = {
        "score": round(found.score / len(text.symbols), 4),
        "null": [round(value, 4) for value in nulls],
        "planted": {"score": round(planted.score / len(text.symbols), 4), "back": round(float((planted.letters[planted.places(plant)] == letters).mean()), 4)},
        "symbols": len(text.symbols),
        "rows": found.rows.tolist(),
        "letters": found.letters.tolist(),
        "battery": None,
        "latin": None,
    }
    if whole_way or out["score"] - max(nulls) >= MARGIN:
        out.update(untwist.judged_by_battery(untwist.sections_of(text, found.rows, lines), seed=0))
    if whole_way:
        out["planted"].update(untwist.judged_by_battery(untwist.sections_of(plant, planted.rows, lines), seed=1))
    out["seconds"] = round(time.time() - started)
    return out


@functools.cache
def pieces() -> list[Piece]:
    """Every cut with no rule, then every rule of state_sweep and state_more that has no autokey on the plain letter (module, Pieces)."""
    out = [Piece(scheme, NO_RULE) for scheme in CUTS]
    out += [Piece(SCHEME_OF_THE_SWEEP + scheme.key, NO_RULE) for scheme in reader_sweep.schemes()]
    seen = {piece.key for piece in out}
    for piece in [*sweep.pieces(), *more.pieces()]:
        own = Piece(piece.scheme, piece.rule)
        if piece.hidden == 0 and not getattr(piece, "some", "") and own.key not in seen:
            seen.add(own.key)
            out.append(own)
    return out


@functools.cache
def written(scheme: str) -> list[list[sweep.Word]]:
    """The rows of the pages as words under a cut: one of state_sweep.written, or `cut:` and a scheme of reader_sweep (no rule reads those words)."""
    if not scheme.startswith(SCHEME_OF_THE_SWEEP):
        return sweep.written(scheme)

    by_key = {one.key: one for one in reader_sweep.schemes()}
    rows, names = reader_sweep.written(by_key[scheme[len(SCHEME_OF_THE_SWEEP) :]])
    return [[sweep.Word(tuple(word), (), "", name["page"]) for word in row] for row, name in zip(rows, names)]


def describe_battery(files: list[Path], name: str) -> str:
    """
    The battery of tests on a piece of finished jobs, from the rows of the symbols it kept.

    Raises:
        ValueError: No such piece in the checkpoints.
    """
    for path in files:
        found = json.loads(path.read_bytes())["pieces"].get(name)
        if found is None:
            continue

        scheme, rule = name.split(" ", 1)
        words = written(scheme)
        lines, _ = sweep.numbered(words)
        text = untwist.Text.of(lines, more.turns_of(words, rule))
        judged = untwist.judged_by_battery(untwist.sections_of(text, np.array(found["rows"]), lines), seed=0)
        return f"{name}: score {found['score']}, nulls {found['null']}\n  the battery: {judged['battery']}\n  the key: {judged['key']}\n  it reads: {judged['latin']}"
    raise ValueError(f"no piece {name!r} in {len(files)} checkpoints")


def describe_summary(files: list[Path]) -> str:
    """
    The pieces of finished jobs (module, Read).

    Raises:
        ValueError: The checkpoints are of more than one registration.
    """
    found: dict[str, dict] = {}
    registrations = set()
    unfinished = 0
    for path in files:
        record = json.loads(path.read_bytes())
        registrations.add(record["registration"])
        unfinished += not record["finished"]
        found.update(record["pieces"])
    if len(registrations) > 1:
        raise ValueError(f"checkpoints of {len(registrations)} registrations")

    came_back = {name: piece for name, piece in found.items() if piece["planted"]["back"] >= BACK}
    seen = {name: piece for name, piece in found.items() if piece["battery"]}
    out = [
        f"{JOB} {FORMAT}: {len(found)} pieces of {len(pieces())} in {len(files)} checkpoints, {unfinished} unfinished; "
        f"the planted Latin came back (>= {BACK}) in {len(came_back)}; the battery saw {len(seen)}"
    ]
    above = sorted(((piece["score"] - max(piece["null"]), name) for name, piece in came_back.items()), reverse=True)
    if above:
        gains = np.array([gain for gain, _ in above])
        out.append(
            f"the text above the better of its nulls, bits a symbol: median {np.median(gains):+.4f}, the most {gains.max():+.4f}; {int((gains >= MARGIN).sum())} pieces at {MARGIN} and more"
        )
    planted = [piece["planted"] for piece in found.values() if "battery" in piece["planted"]]
    if planted:
        covered = [one["battery"]["E_covered"][0] for one in planted]
        out.append(f"the planted Latin through the battery ({len(planted)} jobs): letters inside Latin words {min(covered):.2f} to {max(covered):.2f}")
    out.append("\nthe pieces by the text above its nulls (planted Latin came back)")
    out.append("  piece                                                        above    back    the battery: C z, letters inside Latin words (z)")
    for gain, name in above[:SHOWN]:
        piece = found[name]
        tests = piece["battery"]
        told = f"{tests['C_latin'][1]:+.1f}, {tests['E_covered'][0]:.2f} ({tests['E_covered'][1]:+.1f})" if tests else "not run"
        out.append(f"  {name:58s} {gain:+.4f}  {piece['planted']['back']:.3f}   {told}")
    out.append("\nwhat the battery read in the pieces it saw and whose planted Latin came back, by the letters inside Latin words")
    judged_pieces = {name: piece for name, piece in seen.items() if name in came_back}
    for name, piece in sorted(judged_pieces.items(), key=lambda one: -one[1]["battery"]["E_covered"][0])[:SHOWN]:
        out.append(f"  {name}: {piece['battery']}\n    {piece['latin']}")
    return "\n".join(out)


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (one_disc, disc_reader, reader_sweep, sweep, more, untwist)) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


@dataclass(frozen=True)
class Piece:
    """A cut of a word into symbols and the rule of the turns (state_more.turns_of)."""

    scheme: str
    rule: str

    @property
    def key(self) -> str:
        return f"{self.scheme} {self.rule}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
