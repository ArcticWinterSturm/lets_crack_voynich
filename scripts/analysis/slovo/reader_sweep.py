"""
Which places of a word carry a letter, and how is the state kept? Every cut of a word into symbols under every
reader, for the pool.

RemoteFox, 18 Nov 2026: "mame nejakou hypotezu co jde hledat bruteforcem?"; to the agent's answer (the readers are
confirmed on planted Latin, but the cut of a word into symbols was the agents' choice of four schemes): "no ok".
The readers of move_reader.py, disc_reader.py and setting_reader.py read a text of symbols; here the symbols are
searched: a unit of a word has ten places (prefix, bench, gallows, second bench, count of e, a / o, strokes of i,
d, closing sign, y; FAKTA A13), and a scheme takes the places in their order, leaves out at most LEFT_OUT of them
and cuts the rest into one symbol or two.

Schemes   every such cut whose symbols of a kind number SYMBOLS_LEAST to SYMBOLS_MOST on the pages (fewer cannot
          write 17 letters apart, more the readers do not learn from this much text), two schemes with the same
          text of symbols counted once.
Readers   `letters` (a symbol is a letter), `one disc` (the move from the letter before), `two discs` (the move
          from the letter two back), and `letters` with a hidden turn of the wheel for the lines that begin with
          the same sign (`first:letters`) or stand on the same page (`page:letters`).
A piece   one scheme under one reader: the planted Latin of that reader in the lines of the scheme (the letters
          given back), the text, the text with the words of its lines in another order, a text drawn from the
          chain of the text's own symbols and that one shuffled. For a reader with turns the labels dealt anew
          stand for the shuffled words.
Read      `summary`: the pieces whose planted Latin came back, by what the text has above its shuffled lines
          beyond what the text of its own chain has. A piece stands out only against all the pieces of its
          reader (the commonest gain is the seam seen through the reader).
Assumed   by the agent, not said by RemoteFox: the cut of a word into units of ten places; the places of a
          symbol are neighbours; the alphabet lies on the row in the order of box.plaintext.latin17 (every
          shifted, mirrored or stepped order is the same to these readers; a mixed one is not searched); Latin.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py schemes
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py run --part 0 --parts 700 --limit 1 --checkpoint results/<dir>/probe.json
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py jobs --parts 700 > reader_sweep_jobs.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py summary checkpoints/reader_sweep_*.json > results/<dir>/reader_sweep_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import hashlib
import argparse
import functools
import itertools
import collections
from pathlib import Path
from dataclasses import dataclass

import numpy as np

from box import job
from box import report
from box import sources
from box.control import streams
from analysis.kolo.line_ways import SEED
from analysis.kolo.knife_sieve import Text
from analysis.slovo import disc_reader
from analysis.slovo import setting_reader
from analysis.slovo import move_reader as one_disc
from analysis.kolo import dial_quarters as quarters

JOB = "reader_sweep"
FORMAT = "reader_sweep/1"
PAGES = one_disc.PAGES.split(",")
PLACES_OF_A_UNIT = "PbtBeaidcy"
READERS = ("letters", "one disc", "two discs", "first:letters", "page:letters")
LEFT_OUT = 2
SYMBOLS_LEAST = 17
SYMBOLS_MOST = 60
SHORTEST = disc_reader.SHORTEST
RESTARTS = 6
RESTARTS_TURNED = 4
BACK = 0.9
SHOWN = 40
Rows = list[list[tuple[one_disc.Symbol, ...]]]


def main() -> None:
    args = parse_args()
    if args.command == "jobs":
        for part in range(args.parts):
            print(f"{JOB}: run --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return
    if args.command == "summary":
        print(describe_summary([Path(name) for name in args.files]))
        return
    if args.command == "schemes":
        found = schemes()
        print(f"{len(found)} schemes of {len(every_scheme())}, {len(pieces())} pieces")
        for scheme in found:
            rows, _ = written(scheme)
            _, count, number = one_disc.numbered(rows)
            kinds = np.bincount(disc_reader.kinds_of(number, count)).tolist()
            print(f"  {scheme.key:24s} symbols a kind {kinds}")
        return
    run_part(args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("schemes", help="the schemes that are tried, with their numbers of symbols")
    runner = commands.add_parser("run", help="the pieces of a part: a scheme under a reader, planted Latin, the text and its nulls")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first pieces of the part (a probe)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    jobs.add_argument("--parts", type=int, required=True)
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: the pieces by what the text has beyond its own chain")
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
    record = load(path, reg, args.job) or {"registration": reg, "format": FORMAT, "part": args.part, "parts": args.parts, "pieces": {}, "finished": False}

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
    by_key = {scheme.key: scheme for scheme in schemes()}
    for key, reader in mine:
        name = f"{key} {reader}"
        if name in record["pieces"]:
            continue

        record["pieces"][name] = judged(by_key[key], reader)
        progress.advance(1, name)
        print(f"{name}: {json.dumps(record['pieces'][name])}", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()


def judged(scheme: Scheme, reader: str) -> dict:
    """One scheme under one reader (module, A piece)."""
    started = time.time()
    labelling, _, kind = reader.rpartition(":")
    rows, names = written(scheme)
    lines, count, number = one_disc.numbered(rows)
    kinds = disc_reader.kinds_of(number, count)
    labels = setting_reader.as_numbers([name[labelling] for name in names])[0] if labelling else np.zeros(len(lines), dtype=np.int64)
    uni, transition = one_disc.language_chain("latin")
    rng = streams.np_rng(SEED, JOB, scheme.key, reader)
    dice = streams.rng(SEED, JOB, "nulls", scheme.key, reader)
    plant_rng = streams.np_rng(SEED, JOB, "plant", scheme.key, reader)

    def fitted(text: one_disc.Lines, of: np.ndarray) -> tuple[float, np.ndarray, np.ndarray]:
        if kind == "two discs":
            value, table = disc_reader.fitted(text, kinds, uni, transition, kind, rng, RESTARTS)
            return value, table, np.zeros((1, one_disc.PLACES))
        return setting_reader.fitted(text, kinds, of, uni, transition, kind, rng, RESTARTS_TURNED if labelling else RESTARTS, turned=bool(labelling))

    if kind == "two discs":
        plant, letters = disc_reader.planted(lines, kinds, plant_rng, discs=2)
    else:
        plant, letters, _ = setting_reader.planted(lines, kinds, labels, plant_rng, kind)
    planted_value, table, turns = fitted(plant, labels)
    if kind == "two discs":
        back = disc_reader.given_back(plant, table, uni, transition, kind, letters)
    else:
        back = setting_reader.given_back(plant, table, turns, labels, uni, transition, kind, letters)

    shuffled = [dice.sample(line, len(line)) for line in lines]
    drawn = one_disc.drawn_from_chain(lines, dice)
    out = {
        "symbols": one_disc.symbols_in(lines),
        "kinds": np.bincount(kinds).tolist(),
        "lines": len(lines),
        "planted": round(planted_value, 4),
        "back": round(back, 4),
        "text": round(fitted(lines, labels)[0], 4),
        "chain": round(fitted(drawn, labels)[0], 4),
    }
    if labelling:
        dealt = np.array(dice.sample(list(labels), len(labels)))
        out["text_null"] = round(fitted(lines, dealt)[0], 4)
        out["chain_null"] = round(fitted(drawn, dealt)[0], 4)
    else:
        out["text_null"] = round(fitted(shuffled, labels)[0], 4)
        out["chain_null"] = round(fitted([dice.sample(line, len(line)) for line in drawn], labels)[0], 4)
    out["seconds"] = round(time.time() - started)
    return out


@functools.cache
def pieces() -> list[tuple[str, str]]:
    """Every scheme under every reader, in an order that deals the readers evenly to the parts."""
    return [(scheme.key, reader) for scheme in schemes() for reader in READERS]


@functools.cache
def schemes() -> list[Scheme]:
    """The schemes that are tried (module, Schemes)."""
    seen: set[str] = set()
    out = []
    for scheme in every_scheme():
        rows, _ = written(scheme)
        lines, count, number = one_disc.numbered(rows)
        kinds = np.bincount(disc_reader.kinds_of(number, count))
        if kinds.min() < SYMBOLS_LEAST or kinds.max() > SYMBOLS_MOST:
            continue

        text = hashlib.sha256(json.dumps(lines).encode()).hexdigest()
        if text not in seen:
            seen.add(text)
            out.append(scheme)
    return out


@functools.cache
def every_scheme() -> list[Scheme]:
    places = range(len(PLACES_OF_A_UNIT))
    out = []
    for left_out in range(LEFT_OUT + 1):
        for gone in itertools.combinations(places, left_out):
            kept = tuple(place for place in places if place not in gone)
            out.append(Scheme(kept, ()))
            out += [Scheme(kept[:cut], kept[cut:]) for cut in range(1, len(kept))]
    return out


def written(scheme: Scheme) -> tuple[Rows, list[dict[str, str]]]:
    """The rows of the pages as words of the symbols of a scheme, rows of fewer than SHORTEST symbols left out, and the labels of every row."""
    rows, names = [], []
    for units, name in parsed():
        row = [tuple(symbol for unit in word for symbol in scheme.symbols_of(unit)) for word in units]
        if sum(len(word) for word in row) >= SHORTEST:
            rows.append(row)
            names.append(name)
    return rows, names


@functools.cache
def parsed() -> list[tuple[list[list[one_disc.Unit]], dict[str, str]]]:
    """
    The rows of the pages as words of units (move_reader.manuscript: a word that is not cut into units ends the row
    there), each with its labels: the sign its line begins with and its page.
    """
    text = Text.of(PAGES, benches=True)
    out = []
    for name, line in zip(text.names, text.lines):
        spellings = [text.types[text.type_of[token]] for token in line]
        labels = {"first": spellings[0][0][0] if spellings and spellings[0] else "?", "page": name.split(".")[0]}
        row: list[list[one_disc.Unit]] = []
        for found in spellings:
            units = [one_disc.units_of(word) for word in quarters.unbenched(found, one_disc.BENCH)]
            units = [one for one in units if one]
            if not units:
                if row:
                    out.append((row, labels))
                row = []
                continue

            row.append(min(units, key=len))
        if row:
            out.append((row, labels))
    return out


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (one_disc, disc_reader, setting_reader)) + Path(__file__).read_bytes()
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

    out = [f"{JOB} {FORMAT}: {len(found)} pieces of {len(pieces())} in {len(files)} checkpoints, {unfinished} of them unfinished"]
    by_reader: dict[str, list[tuple[float, str, dict]]] = collections.defaultdict(list)
    for name, piece in found.items():
        key, reader = name.split(" ", 1)
        beyond = (piece["text"] - piece["text_null"]) - (piece["chain"] - piece["chain_null"])
        by_reader[reader].append((beyond, key, piece))
    for reader in READERS:
        rows = by_reader.get(reader, [])
        came_back = sorted((row for row in rows if row[2]["back"] >= BACK), key=lambda row: -row[0])
        out.append(f"\n{reader}: {len(rows)} pieces, the planted Latin came back (>= {BACK}) in {len(came_back)}")
        if not came_back:
            continue

        gains = np.array([row[0] for row in came_back])
        centre = float(np.median(gains))
        spread = float(np.median(np.abs(gains - centre))) * 1.4826 or 1e-9
        out.append(
            f"  the text above its null beyond its chain: median {centre:+.4f}, spread {spread:.4f}, the most {gains.max():+.4f} ({(gains.max() - centre) / spread:+.1f} spreads)"
        )
        out.append("  scheme                   symbols  kinds      back   text above   chain above   beyond")
        for beyond, key, piece in came_back[:SHOWN]:
            out.append(
                f"  {key:24s} {piece['symbols']:6d}  {str(piece['kinds']):9s} {piece['back']:.3f}  {piece['text'] - piece['text_null']:+.4f}      {piece['chain'] - piece['chain_null']:+.4f}       {beyond:+.4f}"
            )
    return "\n".join(out)


@dataclass(frozen=True)
class Scheme:
    """The places of a unit that make its first symbol and its second one (none: one symbol a unit)."""

    first: tuple[int, ...]
    second: tuple[int, ...]

    @property
    def key(self) -> str:
        return "".join(PLACES_OF_A_UNIT[place] for place in self.first) + (
            "|" + "".join(PLACES_OF_A_UNIT[place] for place in self.second) if self.second else ""
        )

    def symbols_of(self, unit: one_disc.Unit) -> list[one_disc.Symbol]:
        out = [("first", ".".join(unit[place] for place in self.first))]
        if self.second:
            out.append(("second", ".".join(unit[place] for place in self.second)))
        return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
