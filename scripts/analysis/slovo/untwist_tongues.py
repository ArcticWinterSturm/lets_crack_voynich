"""
The rules of the turning wheel and the cuts of a word read again with a stronger search and in every language of
the battery (the second family of untwist_sweep.py for the pool).

RemoteFox, 22 Nov 2026: "ok, pokud mas nejaky napady, tak se zkoordinuj s ostantima a do poolu s tim". Two things
untwist_sweep.py did not have:

Triples   it scored a reading by the pairs of letters of Latin; a third of its pieces were not judged because
          their planted Latin did not come back, and for a cut of two symbols a word with no rule the pairs are the
          wrong measure (the search finds a score above the truth's). Here the triples of letters score, every
          other start climbs by the pairs first (untwist.searched): the cuts of two symbols come back whole. The
          rules whose turns take few places (the word just before: its gallows, its last sign, its end in y) still
          do not come back; those pieces stay unjudged.
Tongues   the last step was Latin everywhere. Here a piece has a language of box.battery.models.MEDIEVAL: its
          triples score the search and a text of that language is planted (the text the models leave out for
          Latin and Early New High German, else texts the models have seen).

Pieces    Latin: every piece of untwist_sweep (a cut with no rule; a rule of state_sweep or state_more with no
          autokey on the plain letter). Every other language: the cuts with no rule, the rules of state_sweep on
          the cut `core`, and two discs with a step each on the cut `front,ending`.
A piece   untwist.searched on the text; on the text with the words of every line in another order, NULLS times;
          on a planted text of the language on a row in a secret random order (the letters given back). Where the
          text stands MARGIN bits a symbol above the better of its nulls, and for the first piece of a job always,
          the letters it reads go through the battery of tests (untwist.judged_by_battery; the letters stand for
          places in the order of the alphabet, so test A can name the language) and the first READ letters are
          kept as the search reads them. The solver and the dictionary of the battery are Latin: for another
          language the verdict is the score against the nulls beside the planted text, test A, and the text.
Read      `summary`: per language the pieces whose planted text came back, the best by what the text has above
          the better of its nulls, and what was read where the battery ran.
Assumed   by the agent: what untwist_sweep.py assumes; the 17 classes of box.plaintext.latin17 for every language;
          the choice of rules for the other languages.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_tongues.py run --part 0 --parts 80000 --limit 1 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_tongues.py jobs --parts 1451 > untwist_tongues_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_tongues.py summary checkpoints/untwist_tongues_*.json > results/<dir>/untwist_tongues_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import functools
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from box.battery import models
from box.control import streams
from box.plaintext import latin17
from analysis.kolo.line_ways import SEED
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import reader_sweep
from analysis.slovo import state_more as more
from analysis.slovo import state_sweep as sweep
from analysis.slovo import untwist_sweep as first
from analysis.slovo import move_reader as one_disc

JOB = "untwist_tongues"
FORMAT = "untwist_tongues/1"
LATIN = "latin"
OTHER_RULES_ON = "core"
OTHER_DISCS_ON = "front,ending"
NULLS = 2
MARGIN = 0.15
BACK = 0.9
READ = 300
SHOWN = 12


def main() -> None:
    args = parse_args()
    if args.command == "jobs":
        for part in range(args.parts):
            print(f"{JOB}: run --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return
    if args.command == "summary":
        print(describe_summary([Path(name) for name in args.files]))
        return
    run_part(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="the pieces of a part: a cut under a rule in a language, its nulls, its planted text, the battery")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first pieces of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    jobs.add_argument("--parts", type=int, required=True)
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: per language the pieces above their nulls and what was read")
    summary.add_argument("files", nargs="+")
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
    """One cut under one rule in one language (module, A piece); whole_way: the battery on the text and on its planted text whatever the margin."""
    started = time.time()
    language = untwist.language_of(piece.language, triples=True)
    words = first.written(piece.scheme)
    lines, kinds = sweep.numbered(words)
    text = untwist.Text.of(lines, more.turns_of(words, piece.rule))
    rng = streams.np_rng(SEED, JOB, piece.key)
    dice = streams.rng(SEED, JOB, "nulls", piece.key)
    found = untwist.searched(text, len(kinds), rng, language=language)
    nulls = []
    for _ in range(NULLS):
        mixed = [dice.sample(line, len(line)) for line in words]
        mixed_lines, mixed_kinds = sweep.numbered(mixed)
        nulls.append(
            untwist.searched(untwist.Text.of(mixed_lines, more.turns_of(mixed, piece.rule)), len(mixed_kinds), rng, language=language).score / len(text.symbols)
        )
    plant, letters, _ = untwist.planted(text, kinds, streams.np_rng(SEED, JOB, "plant", piece.key), untwist.letters_of(piece.language, len(text.symbols)))
    planted = untwist.searched(plant, len(kinds), rng, language=language)
    out = {
        "score": round(found.score / len(text.symbols), 4),
        "null": [round(value, 4) for value in nulls],
        "planted": {"score": round(planted.score / len(text.symbols), 4), "back": round(float((planted.letters[planted.places(plant)] == letters).mean()), 4)},
        "symbols": len(text.symbols),
        "rows": found.rows.tolist(),
        "letters": found.letters.tolist(),
        "battery": None,
        "read": None,
    }
    if whole_way or out["score"] - max(nulls) >= MARGIN:
        out.update(read_out(text, found, lines))
    if whole_way:
        out["planted"].update(read_out(plant, planted, lines))
    out["seconds"] = round(time.time() - started)
    return out


def read_out(text: untwist.Text, found: untwist.Found, lines: one_disc.Lines) -> dict:
    """What a search reads: its first letters, word by word, and the battery of tests on them (the letters as places of the row in the order of the alphabet)."""
    read = iter(found.letters[found.places(text)].tolist())
    sections = [[tuple(next(read) for _ in word) for word in line] for line in lines]
    spelled = " ".join("".join(latin17.LETTERS17[letter] for letter in word) for line in sections for word in line)
    return {**untwist.judged_by_battery(sections, seed=0), "read": spelled[:READ]}


@functools.cache
def pieces() -> list[Piece]:
    """The pieces of untwist_sweep in Latin, then for every other language the cuts with no rule, the rules on `core` and the two discs on `front,ending` (module, Pieces)."""
    out = [Piece(piece.scheme, piece.rule, LATIN) for piece in first.pieces()]
    narrow = [piece for piece in first.pieces() if piece.rule == sweep.NO_RULE]
    narrow += [
        Piece(piece.scheme, piece.rule) for piece in sweep.pieces() if piece.hidden == 0 and piece.scheme == OTHER_RULES_ON and piece.rule != sweep.NO_RULE
    ]
    narrow += [
        piece
        for piece in first.pieces()
        if piece.scheme == OTHER_DISCS_ON and "@" in piece.rule and set(term.split(".")[0] for term in piece.rule.split("+")) == {"one"}
    ]
    for language in models.MEDIEVAL:
        if language != LATIN:
            out += [Piece(piece.scheme, piece.rule, language) for piece in narrow]
    return out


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

    out = [f"{JOB} {FORMAT}: {len(found)} pieces of {len(pieces())} in {len(files)} checkpoints, {unfinished} unfinished"]
    by_language: dict[str, dict[str, dict]] = collections.defaultdict(dict)
    for name, piece in found.items():
        by_language[name.rsplit(" ", 1)[1]][name] = piece
    out.append("\nlanguage        pieces   planted back   above the better null: median, most   at the margin   planted above its text's score")
    for language, own in by_language.items():
        came_back = {name: piece for name, piece in own.items() if piece["planted"]["back"] >= BACK}
        gains = np.array([piece["score"] - max(piece["null"]) for piece in came_back.values()] or [0.0])
        out.append(
            f"{language:14s} {len(own):7d} {len(came_back):9d}        {np.median(gains):+.4f}, {gains.max():+.4f}            {int((gains >= MARGIN).sum()):5d}"
        )
    for language, own in by_language.items():
        came_back = {name: piece for name, piece in own.items() if piece["planted"]["back"] >= BACK}
        above = sorted(((piece["score"] - max(piece["null"]), name) for name, piece in came_back.items()), reverse=True)
        out.append(f"\n{language}: the pieces by the text above the better of its nulls (planted text came back)")
        for gain, name in above[:SHOWN]:
            piece = found[name]
            told = (
                f"test A {piece['language']} z {piece['A_best'][1]:+.1f}, C z {piece['battery']['C_latin'][1]:+.1f}, E {piece['battery']['E_covered'][0]:.2f}"
                if piece["battery"]
                else "battery not run"
            )
            out.append(f"  {name:66s} {gain:+.4f}  back {piece['planted']['back']:.3f}  {told}")
            if piece["read"]:
                out.append(f"      {piece['read'][:160]}")
    planted = [(name, piece["planted"]) for name, piece in found.items() if "read" in piece["planted"]]
    out.append(f"\nthe planted texts that went the whole way ({len(planted)}), a few:")
    for name, one in planted[:SHOWN]:
        out.append(f"  {name}: back {one['back']:.3f}, test A {one['language']} z {one['A_best'][1]:+.1f}\n      {one['read'][:160]}")
    return "\n".join(out)


def registration() -> str:
    code = (
        b"".join(Path(module.__file__).read_bytes() for module in (one_disc, disc_reader, reader_sweep, sweep, more, untwist, first))
        + Path(__file__).read_bytes()
    )
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


@dataclass(frozen=True)
class Piece:
    """A cut of a word into symbols, the rule of the turns, and the language the reading is scored in."""

    scheme: str
    rule: str
    language: str = LATIN

    @property
    def key(self) -> str:
        return f"{self.scheme} {self.rule} {self.language}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
