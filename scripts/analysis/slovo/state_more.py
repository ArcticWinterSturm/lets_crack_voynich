"""
The states of a wheel the first sweep left out, by brute force (the second family of state_sweep.py for the pool).

RemoteFox, 19 Nov 2026: "nevim proc proste neudelame bruteforce pres vsechny stavy. jakoze jeden krok, dva kroky,
n kroku. pak bruteforce po autoklicich na X ruznych variant, posledni pismeno, jen nektery znaky skacou a tak";
10 Nov: "po každém slově otočím tenhle disk o písmeno a tenhle o dva"; to the agent's list of what the first sweep
did not hold: "super, pak s tím do poolu teda". The reader, its table and its turns are those of state_sweep.py;
here a rule is a sum of terms and four kinds of rules are enumerated.

A term     feature.mode.stretch.times, as in state_sweep.py, with `@a` or `@b` when it turns only the first or only
           the second symbol of a unit of a word (a scheme of two symbols: two discs, each with its own step).
           Stretches beside `line` and `page`: `paragraph`; `q` and `bench`: the count starts anew at every word
           that begins with q, or has a bench (and at every page).
Kinds      two   two symbols a word (`front,ending`, `core,ending`), a number of times for each symbol (0 to 16,
                 not both 0), for a fixed step a word, the row place of the last sign of the word before, and
                 whether the word before ends in y or d (last, or summed);
           with  a fixed step a word and a second feature at once, each with its own number of times;
           anew  every feature of state_sweep.py counted by the paragraph, from a q-word, from a word with a bench;
           some  an autokey on the plain letter before that only some letters make: one letter, the vowels, the
                 consonants, the first or the second half of the alphabet (SOME), with every multiplier.
           marks the word cut as `start`, `start,end`, `high`, `high,end` (move_reader.py: a leading q and a
                 final dy are marks, not part of a symbol, for `high` the o or y before the high place as well;
                 the agent's reading of 19 Nov 2026, the joints of the text against the items of the wheel): one
                 symbol a unit under every rule of state_sweep.py, two symbols as `two`, with the count of
                 q-words beside its heads (a mark as a step of the wheel).
           piece the word cut into the fewest pieces, each a run of signs inside one item of the wheel
                 (box.wheel.windows.fewest), a piece a symbol: RemoteFox's "a letter is a piece copied from the
                 wheel", read with the cut the wheel itself gives; under every rule of state_sweep.py.
           Hidden multipliers 0 and 16 (no autokey, one disc) but for `some`.
A piece    as in state_sweep.py: the table fitted to the text, and held-out Latin written by the same rule (the
           letters given back); a rule whose Latin does not come back is not judged.
Read       `summary`: the pieces of one rule that differ only in their numbers of times (for `some`: in the
           multiplier) are a group; a rule that turns a wheel has ONE member that reads and the others do not.
           Per group the best member against the others, and the best pieces above no rule.
Assumed    by the agent: what state_sweep.py assumes; that the two symbols of a unit are two discs; the sets of
           letters of `some`.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/state_more.py run --part 0 --parts 12000 --limit 3 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/state_more.py jobs --parts 1319 > state_more_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/state_more.py summary checkpoints/state_more_*.json > results/<dir>/state_more_run.txt
"""

from __future__ import annotations

import re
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
from box.control import streams
from box.plaintext import latin17
from analysis.kolo.line_ways import SEED
from analysis.slovo import disc_reader
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc

JOB = "state_more"
FORMAT = "state_more/1"
PLACES = sweep.PLACES
NO_RULE = sweep.NO_RULE
SINGLE = ("core", "front")
DOUBLE = ("front,ending", "core,ending")
MARKED_SINGLE = ("start", "high")
MARKED_DOUBLE = ("start,end", "high,end")
MARKED = MARKED_SINGLE + MARKED_DOUBLE
STRETCHES = ("line", "page", "paragraph", "q", "bench")
TWO_HEADS = ("one.sum", "last_place.last", "ends_y.last", "ends_y.sum")
MARK_HEADS = TWO_HEADS + ("q.sum", "q.last")
SUMMED_TOO = ("e", "i", "bench")
ANEW = ("paragraph", "q", "bench")
HIDDEN = (0, 16)
ONLY = {"@a": 0, "@b": 1}
VOWELS = "aeiou"
SOME = {
    **{letter: (at,) for at, letter in enumerate(latin17.LETTERS17)},
    "vowels": tuple(at for at, letter in enumerate(latin17.LETTERS17) if letter in VOWELS),
    "consonants": tuple(at for at, letter in enumerate(latin17.LETTERS17) if letter not in VOWELS),
    "low": tuple(range(8)),
    "high": tuple(range(8, PLACES)),
}
TIMES = re.compile(r"\.\d+(?=@|\+|$)")
BACK = sweep.BACK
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
    run_part(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    runner = commands.add_parser("run", help="the pieces of a part: a scheme under a rule, the text and planted Latin")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first pieces of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    jobs.add_argument("--parts", type=int, required=True)
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: the groups whose one member stands out, and the best pieces")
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

        record["pieces"][piece.key] = judged(piece)
        progress.advance(1, piece.key)
        print(f"{piece.key}: {json.dumps(record['pieces'][piece.key])}", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


def judged(piece: Piece) -> dict:
    """One scheme under one rule: the text, and Latin planted by the rule (module, A piece)."""
    started = time.time()
    words = sweep.written(piece.scheme)
    uni, transition = one_disc.language_chain("latin")
    rng = streams.np_rng(SEED, JOB, piece.key)
    lines, kinds = sweep.numbered(words)
    symbols, there = one_disc.padded(lines)
    turns = turns_of(words, piece.rule)
    pair = sweep.pair_of(piece.hidden, SOME[piece.some] if piece.some else None)
    value, _ = sweep.fitted(symbols, there, turns, kinds, uni, transition, pair, rng)
    plant, letters = sweep.planted(lines, kinds, turns, pair, streams.np_rng(SEED, JOB, "plant", piece.key))
    planted_symbols, _ = one_disc.padded(plant)
    planted_value, table = sweep.fitted(planted_symbols, there, turns, kinds, uni, transition, pair, rng)
    back = sweep.given_back(plant, turns, table, uni, transition, pair, letters)
    return {
        "text": round(value, 4),
        "planted": round(planted_value, 4),
        "back": round(back, 4),
        "symbols": int(there.sum()),
        "seconds": round(time.time() - started),
    }


@functools.cache
def pieces() -> list[Piece]:
    """The six kinds of rules (module, Kinds), and no rule for every scheme; `marks` and `piece` come last."""
    out = [Piece(scheme, hidden, "", NO_RULE) for scheme in SINGLE + DOUBLE for hidden in HIDDEN]
    numbers = range(PLACES)
    for scheme in DOUBLE:
        for head in TWO_HEADS:
            for stretch in ("line", "page"):
                for first in numbers:
                    for second in numbers:
                        terms = [f"{head}.{stretch}.{times}{only}" for times, only in ((first, "@a"), (second, "@b")) if times]
                        out += [Piece(scheme, hidden, "", "+".join(terms)) for hidden in HIDDEN if terms]
    seconds = [f"{feature}.{mode}" for feature in sweep.FEATURES if feature != "one" for mode in sweep.MODES if mode == "last" or feature in SUMMED_TOO]
    for scheme in SINGLE:
        for stretch in ("line", "page"):
            for head in seconds:
                for first in numbers[1:]:
                    for second in numbers[1:]:
                        out += [Piece(scheme, hidden, "", f"one.sum.{stretch}.{first}+{head}.{stretch}.{second}") for hidden in HIDDEN]
        for stretch in ANEW:
            for feature in sweep.FEATURES:
                for mode in sweep.MODES:
                    out += [Piece(scheme, hidden, "", f"{feature}.{mode}.{stretch}.{times}") for times in numbers[1:] for hidden in HIDDEN]
        out += [Piece(scheme, hidden, some, NO_RULE) for some in SOME for hidden in numbers[1:]]
    out += [Piece(scheme, hidden, "", NO_RULE) for scheme in MARKED for hidden in HIDDEN]
    for feature in sweep.FEATURES:
        for mode in sweep.MODES:
            for stretch in ("line", "page"):
                for scheme in MARKED_SINGLE:
                    out += [Piece(scheme, hidden, "", f"{feature}.{mode}.{stretch}.{times}") for times in numbers[1:] for hidden in HIDDEN]
    for head in MARK_HEADS:
        for stretch in ("line", "page"):
            for first in numbers:
                for second in numbers:
                    terms = [f"{head}.{stretch}.{times}{only}" for times, only in ((first, "@a"), (second, "@b")) if times]
                    out += [Piece(scheme, hidden, "", "+".join(terms)) for scheme in MARKED_DOUBLE for hidden in HIDDEN if terms]
    out += [Piece(sweep.PIECE, hidden, "", NO_RULE) for hidden in HIDDEN]
    for feature in sweep.FEATURES:
        for mode in sweep.MODES:
            for stretch in ("line", "page"):
                out += [Piece(sweep.PIECE, hidden, "", f"{feature}.{mode}.{stretch}.{times}") for times in numbers[1:] for hidden in HIDDEN]
    return out


def turns_of(words: list[list[sweep.Word]], rule: str) -> np.ndarray:
    """
    [line][place in the line] by how many places the table is turned for the symbol there: the sum of the terms of
    the rule (module, A term).

    Raises:
        ValueError: A term that is not feature.mode.stretch.times with an optional @a or @b.
    """
    longest = max(sum(len(word.symbols) for word in line) for line in words)
    out = np.zeros((len(words), longest), dtype=np.int64)
    if rule == NO_RULE:
        return out

    for term in rule.split("+"):
        body, _, only = term.partition("@")
        parts = body.split(".")
        if len(parts) != 4 or parts[0] not in sweep.FEATURES or parts[1] not in sweep.MODES or parts[2] not in STRETCHES or (only and "@" + only not in ONLY):
            raise ValueError(f"a term is feature.mode.stretch.times with an optional @a or @b, not {term!r}")

        feature, mode, stretch, times = parts
        said = sweep.FEATURES[feature]
        mine = ONLY.get("@" + only)
        total, before, earlier, held = 0, None, None, None
        for at, line in enumerate(words):
            place = 0
            for word in line:
                if starts_anew(word, stretch, at, held):
                    total, before, earlier = 0, None, None
                held = (at, word.page, word.paragraph)
                value = 0 if before is None else (total if mode == "sum" else said(before, earlier))
                for number in range(len(word.symbols)):
                    if mine is None or number % 2 == mine:
                        out[at, place + number] += int(times) * value
                place += len(word.symbols)
                total += said(word, before)
                before, earlier = word, before
    return out % PLACES


def starts_anew(word: sweep.Word, stretch: str, line: int, held: tuple[int, str, int] | None) -> bool:
    """Whether the count of a stretch starts anew at this word; `held` is the line, page and paragraph of the word before."""
    if held is None or word.page != held[1]:
        return True
    if stretch == "line":
        return line != held[0]
    if stretch == "paragraph":
        return word.paragraph != held[2]
    if stretch == "q":
        return word.signs[0] == "q"
    if stretch == "bench":
        return any(unit[1] or unit[3] for unit in word.units)
    return False


def group_of(key: str) -> str:
    """The pieces that differ only in their numbers of times (for `some`: in the multiplier) are one group."""
    scheme, hidden, rule = key.split(" ")
    if ":" in hidden:
        return f"{scheme} *:{hidden.split(':')[1]} {rule}"
    return f"{scheme} {hidden} {TIMES.sub('.*', rule)}"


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

    came_back = {name: piece for name, piece in found.items() if piece["back"] >= BACK}
    out = [
        f"{JOB} {FORMAT}: {len(found)} pieces of {len(pieces())} in {len(files)} checkpoints, {unfinished} unfinished; the planted Latin came back (>= {BACK}) in {len(came_back)}"
    ]
    plain = {name.rsplit(" ", 1)[0]: piece["text"] for name, piece in came_back.items() if name.endswith(" " + NO_RULE) and ":" not in name}
    groups: dict[str, dict[str, float]] = collections.defaultdict(dict)
    for name, piece in came_back.items():
        if group_of(name) != name:
            groups[group_of(name)][name] = piece["text"]

    peaks = []
    for group, values in groups.items():
        if len(values) < 4:
            continue

        best = max(values, key=values.get)
        others = np.array([value for name, value in values.items() if name != best])
        centre = float(np.median(others))
        spread = float(np.median(np.abs(others - centre))) * 1.4826 + 1e-4
        peaks.append((values[best] - centre, (values[best] - centre) / spread, best, len(values)))
    out.append("\none member of a group against the others (a turned wheel: a sharp peak; sorting: none)")
    out.append("  piece                                                        peak    in spreads   of")
    for peak, spreads, name, count in sorted(peaks, reverse=True)[:SHOWN]:
        out.append(f"  {name:58s} {peak:+.4f}   {spreads:+7.1f}     {count}")

    out.append("\nthe pieces by their likelihood above no rule of the same scheme and hidden multiplier")
    gains = []
    for name, piece in came_back.items():
        scheme, hidden, rule = name.split(" ")
        base = plain.get(f"{scheme} {0 if ':' in hidden else hidden}")
        if (rule != NO_RULE or ":" in hidden) and base is not None:
            gains.append((piece["text"] - base, name, piece["back"]))
    for gain, name, back in sorted(gains, reverse=True)[:SHOWN]:
        out.append(f"  {name:58s} {gain:+.4f}   back {back:.3f}")
    return "\n".join(out)


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (one_disc, disc_reader, sweep)) + Path(__file__).read_bytes()
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + FORMAT.encode()).hexdigest()


@dataclass(frozen=True)
class Piece:
    """A scheme of symbols, the hidden multiplier on the letter before, the letters that make it (none: all), the rule."""

    scheme: str
    hidden: int
    some: str
    rule: str

    @property
    def key(self) -> str:
        return f"{self.scheme} {self.hidden}{':' + self.some if self.some else ''} {self.rule}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
