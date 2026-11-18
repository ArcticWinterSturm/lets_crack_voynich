"""
Two discs set by letters: which programs of that shape write a line of the text, and what the same programs write on
the other lines.

RemoteFox 10 Nov 2026: "co když prostě nastavíš něco (budu říkat zobáček, ale třeba to není zobáček ...) na písmeno co
chceš zašifrovat. ala zobáček na 3 nastavíš na "o" ve 2. pak nějaké další zobáčky a rotace dalších disků říkají co máš
uříznout z kterého slova, prostě to jen opíšeš z těch prstenců"; 8 Nov 2026: "kdyz navrhnes algoritmus ze to nejak
otocis ... tak proste to samy musi platit i o radek niz".

Program   the wheel 12|3|4 (box.wheel.dialing): rings 1 and 2 stand, ring 3 and ring 4 turn each by itself.
          setting  a dial for each turning disc (a special sign of its ring, box.wheel.knife.markers) and the quarter
                   of the row its letters are set in: a letter is one of the 17 signs of that quarter.
          letter   the discs take the letters in turn, a word begins with the disc `first` (RemoteFox: a word carries
                   "2-4" settings; that a word begins anew is the agent's axis). The disc is turned until its dial
                   lies on the sign of the letter, and one piece is copied.
          part     what is copied after a letter of a disc: a knife that has that disc on one of its two sides (a mark
                   of the disc on ring 1 or on the other turning ring, or a mark of another disc on its ring), the
                   kind of piece and where the sign under the mark goes (PIECES). One part per disc, the same for
                   every letter: nothing is left to the reader.
          A letter whose line falls into a gap, or cuts no piece of the kind, cannot be written there.
          on       where the dial lies on the letter's sign: anywhere on it (`sign`, the default: every piece the knife
                   cuts while the dials stay on their signs, box.wheel.dialing.reach) or on its middle (`middle`, one
                   piece). The signs of ring 4 are 1.2 to 2.5 degrees wide and a dial sits within a degree or so of
                   the middle of a sign of the row, so `middle` is sharper than a hand or the scan and can lose a true
                   program; `sign` is the wider side and leaves the choice inside a cell open.
Question  line   which programs write the first words of a line one after another, the standing carried from word to
                 word, free at the start of a line; and of those, how many words of the whole pages they write in rows.
Measure   a word is written when its signs are the pieces of some run of letters from a standing the word before
          could end on. No key, no language: a necessary condition without filler (RemoteFox 6 Nov 2026).
          A word with a bench gallows no piece of the wheel can write is counted apart and frees the standing.
Null      none here: this lists what the shape can write. A count over pages needs the wheel dealt before it means
          anything (not in this command).
Text      his readings (box.sources), the signs of the wheel (knife_sieve.Text).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sieve.py line --name f66r.54 --words 4 > results/<dir>/dial_sieve_line_run.txt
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
from typing import Iterator
from pathlib import Path
from dataclasses import dataclass

from box import job
from box import report
from box import sources
from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from analysis.kolo.knife_sieve import Text
from analysis.kolo.knife_sieve import BENCHES

PAGES = "f66r,f58r,f49v,f85r1"
# The wheel of a whole run (lay_out): the two turning discs, each named by its first ring, their rings, and the
# rings that stand with the row. As drawn in the family of 13 Nov 2026: rings 1 and 2 stand, 3 and 4 turn.
LAYOUT = dialing.LAYOUT
DISCS = (3, 4)
DISC_RINGS = {3: (3,), 4: (4,)}
STANDING_RINGS = (1, 2)
PIECES = (
    (cut.WHOLE, cut.SKIP),
    (cut.ON, cut.SKIP),
    (cut.BEFORE, cut.BEFORE),
    (cut.BEFORE, cut.SKIP),
    (cut.BEFORE, cut.NEARER),
    (cut.AFTER, cut.AFTER),
    (cut.AFTER, cut.SKIP),
    (cut.AFTER, cut.NEARER),
)
SIGNS = dialing.QUARTER
EVERYWHERE = frozenset(itertools.product(range(SIGNS), range(SIGNS)))
SHOWN = 30
JOB = "dial_sieve"
FORMAT = "dial_sieve/1"
START_WORDS = 3
LISTED = "dial_sieve_anchor.json"
LISTING = "dial_sieve_list/1"
ANCHOR = "f66r.54"
ANCHOR_WORDS = 4
QUARTERS = tuple(itertools.product(range(4), range(4)))
SIGN = "sign"
MIDDLE = "middle"
# Where a dial lies when a disc is set on a letter: anywhere on the sign (dialing.reach) or on its middle (dialing.table).
# The mode of a whole run, set once in main.
DIAL_LIES_ON = SIGN
# A null of the marks: every special sign moved to a drawn angle (move_marks); None is the wheel as it is.
MOVED_MARKS: dict[knife.Marker, knife.Marker] | None = None
Cells = tuple[tuple[frozenset[knife.Letters], ...], ...]
# A table over 68 by 68 places holds a few hundred different cells: each kept once (a job of the pool stays small).
SAME_PIECES: dict[frozenset[knife.Letters], frozenset[knife.Letters]] = {}
Standings = frozenset[tuple[int, int]]
Run = tuple[tuple[int, int], list[tuple[int, int, knife.Letters]]]


def main() -> None:
    global DIAL_LIES_ON
    args = parse_args()
    DIAL_LIES_ON = args.on
    if args.command == "jobs":
        for part in range(args.parts):
            print(f"{JOB}: run --anchor {args.anchor} --words {args.words} --on {args.on} --part {part} --parts {args.parts} --job {JOB}_{part:04d}")
        return

    pages = [name.strip() for name in args.pages.split(",") if name.strip()]
    text = Text.of(pages, benches=True)
    print(sources.banner(*[sources.page(name) for name in pages]))
    print(f"a disc is set on a letter when its dial lies {'anywhere on the sign' if args.on == SIGN else 'on the middle of the sign'}")
    if args.command == "line":
        print(describe_line(text, args.name, args.words, args.show))
    if args.command == "read":
        print(describe_read(text, program_of(args.key), args.only))
    if args.command == "list":
        listing = {
            "listing": listing_registration(args),
            "anchor": args.anchor,
            "words": args.words,
            "on": args.on,
            "procedures": anchored(text, args.anchor, args.words),
        }
        Path(args.out).write_text(json.dumps(listing, separators=(",", ":")))
        print(f"{len(listing['procedures'])} procedures write the first {args.words} words of {args.anchor}; kept in {args.out}")
    if args.command == "run":
        run_part(args, text)
    if args.command == "summary":
        print(describe_runs(text, [Path(name) for name in args.files], args.show))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    line = commands.add_parser("line", help="the programs that write the first words of a line, and what else they write")
    line.add_argument("--name", required=True, help="the line, as f66r.54")
    line.add_argument("--words", type=int, default=4, help="how many words from the start of the line a program must write")
    line.add_argument("--show", type=int, default=SHOWN)
    reader = commands.add_parser("read", help="what one program writes, line by line, and the words it does not")
    reader.add_argument("--key", required=True, help="the program as `line` prints it: setting.first.part of 3.part of 4")
    reader.add_argument("--only", default="", help="only the lines whose name begins so, as f66r")
    runner = commands.add_parser("run", help="a job of the pool: the procedures that write the anchor line's start, each over all the pages")
    jobs = commands.add_parser("jobs", help="the lines of the job file")
    lister = commands.add_parser("list", help="the procedures the anchor lists, kept as the file the jobs read (scripts/" + LISTED + ")")
    lister.add_argument("--out", required=True)
    for command in (lister,):
        command.add_argument("--anchor", default=ANCHOR)
        command.add_argument("--words", type=int, default=ANCHOR_WORDS)
    for command in (runner, jobs):
        command.add_argument("--anchor", default=ANCHOR, help="the line whose start a procedure must write to be listed")
        command.add_argument("--words", type=int, default=ANCHOR_WORDS, help="how many words from the start of the anchor line")
        command.add_argument("--part", type=int, default=0)
        command.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0, help="only the first procedures of the part (a probe of the time)")
    runner.add_argument("--checkpoint")
    runner.add_argument("--job")
    summary = commands.add_parser("summary", help="over the checkpoints of finished jobs: the procedures by what they write over the pages")
    summary.add_argument("files", nargs="+")
    summary.add_argument("--show", type=int, default=SHOWN)
    for command in (line, reader, runner, jobs, lister, summary):
        command.add_argument("--pages", default=PAGES)
        command.add_argument("--on", choices=(SIGN, MIDDLE), default=SIGN, help="the dial lies anywhere on the letter's sign, or on its middle")
    return parser.parse_args()


def run_part(args: argparse.Namespace, text: Text) -> None:
    reg = registration()
    listed = listed_procedures(text, args)
    mine = listed[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(
        f"{JOB} {FORMAT} registration {reg[:16]}; anchor {args.anchor}, its first {args.words} words: {len(listed)} procedures; part {args.part}/{args.parts}: {len(mine)}",
        flush=True,
    )
    path = Path(args.checkpoint) if args.checkpoint else None
    record = load(path, reg, args.job) or {
        "registration": reg,
        "format": FORMAT,
        "on": args.on,
        "anchor": args.anchor,
        "words": args.words,
        "listed": len(listed),
        "part": args.part,
        "parts": args.parts,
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
        part="procedures",
        unit="procedure",
        done=sum(1 for name in mine if name in record["procedures"]),
        checkpoint=checkpoint,
    )
    started = time.time()
    for name in mine:
        if name in record["procedures"]:
            continue

        record["procedures"][name] = scored(procedure_of(name), text).as_record()
        progress.advance(1, name)
        got = record["procedures"][name]
        print(f"{name}: in rows {got['in_rows']} of {got['open']}, starts {got['starts']} of {got['lines']}; {time.time() - started:.0f} s", flush=True)
    record["finished"] = True
    progress.finish()
    checkpoint()
    print(
        f"{len(mine)} procedures of the part, {time.time() - started:.0f} s here; peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024} MB",
        flush=True,
    )


def listed_procedures(text: Text, args: argparse.Namespace) -> list[str]:
    """The anchor's procedures: out of the file of the code bundle when it was made by this code for this anchor, else searched here (a quarter of an hour)."""
    wanted = {"listing": listing_registration(args), "anchor": args.anchor, "words": args.words, "on": args.on}
    try:
        listing = json.loads(job.bundle_file(LISTED).read_text())
    except FileNotFoundError:
        listing = {}
    if all(listing.get(key) == value for key, value in wanted.items()):
        return listing["procedures"]

    print(f"{LISTED} is not this code's list of {args.anchor}: the list is searched here", file=sys.stderr, flush=True)
    return anchored(text, args.anchor, args.words)


def listing_registration(args: argparse.Namespace) -> str:
    """What a kept list holds for: the readings, the wheel's code, the pages and LISTING (raised by hand when the search or the lists of parts change)."""
    code = b"".join(Path(module.__file__).read_bytes() for module in (cut, knife, dialing))
    return hashlib.sha256(json.dumps(sources.fingerprint(), sort_keys=True).encode() + code + f"{LISTING} {args.pages}".encode()).hexdigest()


def anchored(text: Text, name: str, count: int) -> list[str]:
    """
    The procedures (dials, order of the discs, parts; the quarters left free) of the programs that write the first
    `count` words of the line `name` one after another, as keys, in a fixed order.

    Raises:
        ValueError: A line the pages do not have.
    """
    if name not in text.names:
        raise ValueError(f"no line {name} in the pages read")

    words = [text.types[text.type_of[token]] for token in text.lines[text.names.index(name)][:count]]
    return sorted({procedure_key(program) for program in writers(words)})


def scored(procedure: Procedure, text: Text) -> Score:
    """
    What a procedure writes over the pages when the quarters of the two dials are free per line (a setting may change
    with the line, the procedure may not): per line the quarters under which most of its words are written in a
    row, the words summed; and the lines whose first START_WORDS words it writes in a row under some quarters.
    """
    programs = [Program(Setting(procedure.dials, quarters), procedure.first, procedure.part_3, procedure.part_4) for quarters in QUARTERS]
    in_rows = alone = starts = longest = 0
    open_words = 0
    for line in text.lines:
        words = [text.types[text.type_of[token]] for token in line]
        open_words += sum(1 for spellings in words if spellings and not benched(spellings))
        best = max((line_cover(program, words) for program in programs), key=lambda one: (one[0], one[1]))
        in_rows += best[0]
        alone += best[1]
        longest = max(longest, best[2])
        starts += len(words) >= START_WORDS and any(row_length(program, words[:START_WORDS]) == START_WORDS for program in programs)
    written, apart = max((capacity(program) for program in programs), key=lambda one: (one[1], one[0]))
    return Score(len(text.lines), open_words, in_rows, alone, starts, longest, written, apart)


def capacity(program: Program) -> tuple[float, float]:
    """
    With the dials on the middles of the signs (one piece per standing): of the 17 letters of a disc at each standing
    of the other disc, the share that writes a piece, and the share whose piece no other letter of the disc writes
    there (a reader with the wheel tells those apart). Both discs together.
    """
    of_3 = exact_cells(program.part_3, program.setting)
    of_4 = exact_cells(program.part_4, program.setting)
    rows = [[of_3[sign][other] for sign in range(SIGNS)] for other in range(SIGNS)] + [list(row) for row in of_4]
    written = apart = 0
    for row in rows:
        pieces = [next(iter(cell)) for cell in row if cell]
        written += len(pieces)
        apart += sum(1 for piece in pieces if pieces.count(piece) == 1)
    return round(written / (len(rows) * SIGNS), 4), round(apart / (len(rows) * SIGNS), 4)


def exact_cells(part: Part, setting: Setting) -> Cells:
    """Part.cells with the dials on the middles of the signs, whatever the run's mode."""
    full = whole_table(part, setting.dial(part.blade.marker.ring), setting.dial(part.blade.ring), MIDDLE)
    return sliced(full, part, setting)


def line_cover(program: Program, words: list[tuple[knife.Letters, ...]]) -> tuple[int, int, int]:
    """Of a line: the words written from a standing the word before ended on, those written only from a new one, the longest row."""
    in_rows = alone = longest = run_length = 0
    standings = EVERYWHERE
    for spellings in words:
        if not spellings or benched(spellings):
            standings, run_length = EVERYWHERE, 0
            continue

        ends = program.written(spellings, standings)
        if ends:
            in_rows += 1
            run_length += 1
            longest = max(longest, run_length)
            standings = ends
            continue

        anew = program.written(spellings, EVERYWHERE)
        alone += bool(anew)
        run_length = 1 if anew else 0
        longest = max(longest, run_length)
        standings = anew or EVERYWHERE
    return in_rows, alone, longest


def benched(spellings: tuple[knife.Letters, ...]) -> bool:
    return any(sign in BENCHES for spelling in spellings for sign in spelling)


def registration() -> str:
    code = b"".join(Path(module.__file__).read_bytes() for module in (cut, knife, dialing)) + Path(__file__).read_bytes()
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


def procedure_key(program: Program) -> str:
    """The procedure of a program as places in the lists of this code (the registration holds the code): dials.first.part of 3.part of 4."""
    return f"{dial_pairs().index(program.setting.dials)}.{program.first}.{parts_of(3).index(program.part_3)}.{parts_of(4).index(program.part_4)}"


def procedure_of(key: str) -> Procedure:
    dials, first, part_3, part_4 = (int(one) for one in key.split("."))
    return Procedure(dial_pairs()[dials], first, parts_of(3)[part_3], parts_of(4)[part_4])


def describe_runs(text: Text, files: list[Path], show: int) -> str:
    """Over finished jobs: the procedures listed by the anchor, by the words of the pages they write in rows."""
    records = [json.loads(path.read_bytes()) for path in files]
    found: dict[str, dict] = {}
    for record in records:
        found |= record["procedures"]
    first = records[0]
    out = [
        f"anchor {first['anchor']}, its first {first['words']} words; procedures listed {first['listed']}, read here {len(found)}; programs of the shape {program_count()}"
    ]
    if not found:
        return "\n".join(out)

    shares = sorted(got["in_rows"] / got["open"] for got in found.values())
    middle = shares[len(shares) // 2]
    spread = sorted(abs(share - middle) for share in shares)[len(shares) // 2]
    out.append(
        f"words written in rows, of the words without a bench: least {shares[0]:.3f}, median {middle:.3f}, most {shares[-1]:.3f} (median absolute deviation {spread:.3f})"
    )
    starts = sorted(got["starts"] / got["lines"] for got in found.values())
    out.append(
        f"lines whose first {START_WORDS} words are written in a row: least {starts[0]:.3f}, median {starts[len(starts) // 2]:.3f}, most {starts[-1]:.3f}"
    )
    ranked = sorted(found.items(), key=lambda one: (-one[1]["in_rows"], -one[1]["starts"]))
    out.append(f"\nthe {show} procedures that write most words in rows (the quarters of the dials free per line):")
    for key, got in ranked[:show]:
        procedure = procedure_of(key)
        out.append(f"\n  {Score(**got).describe()}")
        out.append(f"  {procedure.describe()}")
    return "\n".join(out)


def program_key(program: Program) -> str:
    """A program as places in the lists of this code: setting.first.part of 3.part of 4."""
    return f"{settings().index(program.setting)}.{program.first}.{parts_of(3).index(program.part_3)}.{parts_of(4).index(program.part_4)}"


def program_of(key: str) -> Program:
    setting, first, part_3, part_4 = (int(one) for one in key.split("."))
    return Program(settings()[setting], first, parts_of(3)[part_3], parts_of(4)[part_4])


def describe_read(text: Text, program: Program, only: str) -> str:
    """
    The lines as the program writes them: a word as it stands when it is written from a standing the word before
    ended on, `//` in front of a word written only from a new standing, `-` in front of a word not written, a word
    with a bench or with a sign off the wheel in brackets. Then the words not written, the most frequent first.
    """
    out = [program.describe(), ""]
    missed: collections.Counter[str] = collections.Counter()
    for name, line in zip(text.names, text.lines):
        if not name.startswith(only):
            continue

        shown = []
        standings = EVERYWHERE
        for token in line:
            spellings = text.types[text.type_of[token]]
            word = text.words[token]
            if not spellings or benched(spellings):
                shown.append(f"[{word}]")
                standings = EVERYWHERE
                continue

            ends = program.written(spellings, standings)
            if ends:
                shown.append(word)
                standings = ends
                continue

            anew = program.written(spellings, EVERYWHERE)
            shown.append(f"// {word}" if anew else f"-{word}")
            missed[word] += not anew
            standings = anew or EVERYWHERE
        out.append(f"{name:10s} {' '.join(shown)}")
    out.append("")
    out.append(
        f"not written, {sum(missed.values())} words of {len(missed)} kinds: " + ", ".join(f"{word} {count}" for word, count in missed.most_common(80) if count)
    )
    return "\n".join(out)


def describe_line(text: Text, name: str, count: int, show: int) -> str:
    if name not in text.names:
        raise ValueError(f"no line {name} in the pages read")

    line = text.lines[text.names.index(name)]
    whole = [text.types[text.type_of[token]] for token in line]
    words = whole[:count]
    out = [f"line {name}, the first {count} words: {' '.join(text.words[token] for token in line[:count])}"]
    found = list(writers(words))
    out.append(f"programs of the shape {program_count()}; programs that write these words one after another: {len(found)}")
    by_row: dict[int, int] = {}
    longest = []
    for program in found:
        reached = row_length(program, whole)
        by_row[reached] = by_row.get(reached, 0) + 1
        longest.append((reached, program))
    out.append(
        f"how far along the whole line ({len(whole)} words) they go on: "
        + ", ".join(f"{reached} words {programs}" for reached, programs in sorted(by_row.items()))
    )
    longest.sort(key=lambda one: -one[0])
    scored = sorted(((covered(program, text), reached, program) for reached, program in longest[:show]), key=lambda one: (-one[0].in_rows, -one[1]))
    out.append(f"\nthe {show} that go furthest along the line, by the words of the pages they write in rows")
    out.append("(a word is written from a standing the word before ended on; the standing is free at a line's start and after a word not written):")
    for cover, reached, program in scored:
        out.append(f"\n  the line: {reached} of {len(whole)} words in a row; the pages: {cover.describe()}")
        out.append(f"  key {program_key(program)}: {program.describe()}")
        out.append(f"    {name}: " + " | ".join(spelled(program, whole[: max(reached, count)])))
    return "\n".join(out)


def row_length(program: Program, words: list[tuple[knife.Letters, ...]]) -> int:
    """How many words from the first the program writes one after another."""
    standings = EVERYWHERE
    for written, spellings in enumerate(words):
        standings = program.written(spellings, standings) if spellings else frozenset()
        if not standings:
            return written
    return len(words)


def writers(words: list[tuple[knife.Letters, ...]]) -> Iterator[Program]:
    """
    The programs that write `words` one after another from a free standing. Only pairs of parts that can begin the
    first word are walked: the part of the first disc must cut a piece the word begins with, and the part of the
    other disc a piece that follows it (or the first piece is the whole word).
    """
    for setting in settings():
        cut_by = {part: frozenset(piece for row in cells_of(part, setting) for cell in row for piece in cell) for ring in DISCS for part in parts_of(ring)}
        for first in DISCS:
            second = DISCS[1 - DISCS.index(first)]
            for head in parts_of(first):
                starts = {len(piece) for piece in cut_by[head] for word in words[0] if word[: len(piece)] == piece}
                if not starts:
                    continue

                for tail in parts_of(second):
                    if not any(len(word) == at or word[at : at + len(piece)] == piece for word in words[0] for at in starts for piece in cut_by[tail]):
                        continue

                    program = Program(setting, first, head if first == 3 else tail, tail if first == 3 else head)
                    if row_of(program, words, EVERYWHERE):
                        yield program


def program_count() -> int:
    return len(settings()) * len(DISCS) * len(parts_of(3)) * len(parts_of(4))


def marks(rings: tuple[int, ...]) -> tuple[knife.Marker, ...]:
    """The marks of the rings: the special signs of the wheel, or for a null the same marks at drawn angles (MOVED_MARKS)."""
    found = knife.markers(rings=rings)
    if MOVED_MARKS is None:
        return found
    return tuple(MOVED_MARKS[mark] for mark in found)


def move_marks(rng: random.Random) -> None:
    """For a null: every special sign as a mark at an angle drawn evenly on its ring, for the whole run. Before any list of parts or dials is asked for."""
    global MOVED_MARKS
    MOVED_MARKS = {mark: dataclasses.replace(mark, angle=rng.uniform(0, 360)) for mark in knife.markers()}


def lay_out(layout: str) -> None:
    """
    Another wheel for the whole run: the disc of the row stands, the two other discs of the layout turn. Before any
    list of parts or dials is asked for; the kept ones are dropped. Only what goes by DISCS follows it (the dials,
    the parts, dial_sweep.py); the programs of this module with a held quarter are of the layout 12|3|4.

    Raises:
        ValueError: A layout without two turning discs beside the disc of the row.
    """
    global LAYOUT, DISCS, DISC_RINGS, STANDING_RINGS
    of = knife.disc_of(layout)
    turning = sorted({disc for disc in of.values() if disc != of[dialing.ROW]})
    if len(turning) != len(DISCS):
        raise ValueError(f"the layout {layout!r} has {len(turning)} turning discs beside the disc of the row, not {len(DISCS)}")

    rings = [tuple(ring for ring in sorted(of) if of[ring] == disc) for disc in turning]
    LAYOUT = dialing.LAYOUT = layout
    DISCS = tuple(found[0] for found in rings)
    DISC_RINGS = dict(zip(DISCS, rings))
    STANDING_RINGS = tuple(ring for ring in sorted(of) if of[ring] == of[dialing.ROW])
    for kept in (dial_pairs, settings, parts_of, cells_of):
        kept.cache_clear()


@functools.cache
def dial_pairs() -> tuple[tuple[knife.Marker, knife.Marker], ...]:
    """Every pair of a dial of the first turning disc and a dial of the second (the special signs of their rings)."""
    return tuple(itertools.product(marks(DISC_RINGS[DISCS[0]]), marks(DISC_RINGS[DISCS[1]])))


@functools.cache
def settings() -> tuple[Setting, ...]:
    return tuple(Setting(pair, quarters) for pair in dial_pairs() for quarters in QUARTERS)


@functools.cache
def parts_of(ring: int) -> tuple[Part, ...]:
    """The parts a letter of the disc of `ring` can be followed by: knives with that disc on one side."""
    others = DISC_RINGS[DISCS[1 - DISCS.index(ring)]]
    own = DISC_RINGS[ring]
    targets = tuple(standing for standing in STANDING_RINGS if standing != dialing.ROW) + others
    blades = [knife.Knife(mark, target) for mark in marks(own) for target in targets]
    blades += [knife.Knife(mark, target) for mark in marks(STANDING_RINGS + others) for target in own]
    return tuple(Part(blade, kind, under) for blade in blades for kind, under in PIECES)


def row_of(program: Program, words: list[tuple[knife.Letters, ...]], standings: Standings) -> Standings:
    """The standings the last of `words` can end on, written one after another from `standings`; empty when the row breaks."""
    for spellings in words:
        standings = program.written(spellings, standings)
        if not standings:
            break
    return standings


def covered(program: Program, text: Text) -> Cover:
    in_rows = alone = benches = unspelled = 0
    longest = run = 0
    for line in text.lines:
        standings = EVERYWHERE
        run = 0
        for token in line:
            spellings = text.types[text.type_of[token]]
            if not spellings:
                unspelled += 1
                standings, run = EVERYWHERE, 0
                continue
            if any(sign in BENCHES for spelling in spellings for sign in spelling):
                benches += 1
                standings, run = EVERYWHERE, 0
                continue
            ends = program.written(spellings, standings)
            if ends:
                in_rows += 1
                run += 1
                longest = max(longest, run)
                standings = ends
                continue
            anew = program.written(spellings, EVERYWHERE)
            alone += bool(anew)
            run = 1 if anew else 0
            standings = anew or EVERYWHERE
    return Cover(len(text.type_of), in_rows, alone, benches, unspelled, longest)


def spelled(program: Program, words: list[tuple[knife.Letters, ...]]) -> list[str]:
    """One way the program writes the words in a row: per word its pieces, each with the sign its disc was set on."""
    runs = []
    standings = EVERYWHERE
    for spellings in words:
        found = program.runs(spellings, standings)
        if not found:
            break
        runs.append(found)
        standings = frozenset(found)

    out: list[str] = []
    end = min(runs[-1]) if runs else None
    for found in reversed(runs):
        end, steps = found[end]
        out.append(" + ".join(f"{''.join(piece)} (r{ring} on {program.setting.sign(ring, sign)})" for ring, sign, piece in steps))
    return out[::-1] + ["-"] * (len(words) - len(runs))


@dataclass(frozen=True)
class Setting:
    """The dials of rings 3 and 4 and the quarter of the row each one's letters are set in."""

    dials: tuple[knife.Marker, knife.Marker]
    quarters: tuple[int, int]

    def dial(self, ring: int) -> knife.Marker | None:
        return self.dials[DISCS.index(ring)] if ring in DISCS else None

    def place(self, ring: int, sign: int) -> int:
        return self.quarters[DISCS.index(ring)] * SIGNS + sign

    def sign(self, ring: int, sign: int) -> str:
        return f"{row_signs()[self.place(ring, sign)]} q{self.quarters[DISCS.index(ring)] + 1}"

    def describe(self) -> str:
        return ", ".join(f"ring {ring} set by {self.dial(ring).describe()} on quarter {self.quarters[k] + 1}" for k, ring in enumerate(DISCS))


@dataclass(frozen=True)
class Part:
    """What is copied after a letter: the knife, the kind of piece, where the sign under the mark goes."""

    blade: knife.Knife
    kind: str
    under: str

    def describe(self) -> str:
        if self.kind in (cut.WHOLE, cut.ON):
            return f"{self.kind} {self.blade.describe()}"

        sign = {cut.SKIP: "without the sign under it", cut.NEARER: "the sign under it where more of it lies"}.get(self.under, "with the sign under it")
        return f"{self.kind} {self.blade.describe()}, {sign}"

    def cells(self, setting: Setting) -> Cells:
        """[sign of ring 3's letter][sign of ring 4's letter] the pieces that can be copied at that standing (one, with the dials on the middles)."""
        full = whole_table(self, setting.dial(self.blade.marker.ring), setting.dial(self.blade.ring), DIAL_LIES_ON)
        return sliced(full, self, setting)


def sliced(full: Cells, part: Part, setting: Setting) -> Cells:
    """Out of a table over the 68 places of each disc, the 17 by 17 standings of the setting's quarters."""
    rows = []
    for sign_3 in range(SIGNS):
        at = {3: setting.place(3, sign_3)}
        row = []
        for sign_4 in range(SIGNS):
            at[4] = setting.place(4, sign_4)
            row.append(full[at.get(part.blade.marker.ring, 0)][at.get(part.blade.ring, 0)])
        rows.append(tuple(row))
    return tuple(rows)


@dataclass(frozen=True)
class Program:
    setting: Setting
    first: int
    part_3: Part
    part_4: Part

    def describe(self) -> str:
        return f"{self.setting.describe()}; a word begins with ring {self.first}\n    after a letter of ring 3: {self.part_3.describe()}\n    after a letter of ring 4: {self.part_4.describe()}"

    def written(self, spellings: tuple[knife.Letters, ...], standings: Standings) -> Standings:
        """The standings a word (any of its spellings) can end on from `standings`."""
        if standings is EVERYWHERE:
            return written_anew(self, spellings)

        return frozenset(self.runs(spellings, standings))

    def runs(self, spellings: tuple[knife.Letters, ...], standings: Standings) -> dict[tuple[int, int], Run]:
        """Per standing the word (any of its spellings) can end on, one run of letters that writes it from `standings`."""
        cells = {3: cells_of(self.part_3, self.setting), 4: cells_of(self.part_4, self.setting)}
        found: dict[tuple[int, int], Run] = {}
        for word in spellings:
            for end, run in walked(word, self.first, cells, standings).items():
                found.setdefault(end, run)
        return found


def walked(word: knife.Letters, first: int, cells: dict[int, Cells], standings: Standings) -> dict[tuple[int, int], Run]:
    """Per standing the word can end on: the standing it was begun from and one run of (ring, sign, piece) that writes it."""
    reached: dict[tuple[int, int, int, int], Run] = {(0, first, sign_3, sign_4): ((sign_3, sign_4), []) for sign_3, sign_4 in standings}
    frontier = list(reached)
    ends: dict[tuple[int, int], Run] = {}
    while frontier:
        following = []
        for state in frontier:
            at, ring, sign_3, sign_4 = state
            table = cells[ring]
            for sign in range(SIGNS):
                here = (sign, sign_4) if ring == 3 else (sign_3, sign)
                for piece in table[here[0]][here[1]]:
                    if word[at : at + len(piece)] != piece:
                        continue

                    begun, steps = reached[state]
                    run = (begun, steps + [(ring, sign, piece)])
                    if at + len(piece) == len(word):
                        ends.setdefault(here, run)
                        continue

                    after = (at + len(piece), DISCS[1 - DISCS.index(ring)], *here)
                    if after not in reached:
                        reached[after] = run
                        following.append(after)
        frontier = following
    return ends


@functools.lru_cache(maxsize=40_000)
def written_anew(program: Program, spellings: tuple[knife.Letters, ...]) -> Standings:
    """Program.written from a free standing: asked at every start of a line and after every word not written, so kept."""
    return frozenset(program.runs(spellings, EVERYWHERE))


@functools.lru_cache(maxsize=2000)
def cells_of(part: Part, setting: Setting) -> Cells:
    return part.cells(setting)


@functools.lru_cache(maxsize=None)
def whole_table(part: Part, marker_dial: knife.Marker | None, ring_dial: knife.Marker | None, lies_on: str) -> Cells:
    """[places of the marker's disc][places of the ring's disc] the pieces of the part, by where a dial lies on its sign."""
    rule = cut.Rule(cut.SIGN, part.under)
    if lies_on == SIGN:
        return tuple(tuple(SAME_PIECES.setdefault(cell, cell) for cell in row) for row in dialing.reach(part.blade, part.kind, rule, marker_dial, ring_dial))

    exact = dialing.table(part.blade, part.kind, rule, marker_dial, ring_dial)
    return tuple(tuple(SAME_PIECES.setdefault(cell, cell) for cell in (frozenset([piece] if piece else []) for piece in row)) for row in exact)


@functools.cache
def row_signs() -> tuple[str, ...]:
    return tuple(atom.text for atoms in cut.ring_atoms(dialing.ROW, cut.SIGN) for atom in atoms)


@dataclass(frozen=True)
class Procedure:
    """What does not change with the line: the dials, the disc a word begins with, the part copied after a letter of each disc."""

    dials: tuple[knife.Marker, knife.Marker]
    first: int
    part_3: Part
    part_4: Part

    def describe(self) -> str:
        return (
            f"dials {self.dials[0].describe()} and {self.dials[1].describe()}; a word begins with ring {self.first}\n"
            f"    after a letter of ring 3: {self.part_3.describe()}\n    after a letter of ring 4: {self.part_4.describe()}"
        )


@dataclass(frozen=True)
class Score:
    """
    A procedure over the pages, the quarters free per line: lines, words without a bench, words in rows, words only
    from a new standing, lines whose start is written, the longest row; and under its best quarters the share of
    standings at which a letter writes a piece and at which a reader tells it apart (capacity).
    """

    lines: int
    open: int
    in_rows: int
    alone: int
    starts: int
    longest: int
    written: float
    apart: float
    sure: float = 0.0

    def as_record(self) -> dict[str, int | float]:
        return dataclasses.asdict(self)

    def describe(self) -> str:
        return (
            f"written in rows {self.in_rows} of {self.open} words without a bench ({self.in_rows / self.open:.3f}), {self.alone} more only from a new standing; "
            f"the first {START_WORDS} words of {self.starts} of {self.lines} lines; longest row {self.longest}; "
            f"with the dials on the middles a letter writes a piece at {self.written:.2f} of the standings and is told apart at {self.apart:.2f}"
            + (f"; of its pieces {self.sure:.2f} are no other letter's" if self.sure else "")
        )


@dataclass(frozen=True)
class Cover:
    """Over the pages read: words, words written in a row, written only from a new standing, with a bench, with a sign off the wheel, the longest row."""

    words: int
    in_rows: int
    alone: int
    benches: int
    unspelled: int
    longest: int

    def describe(self) -> str:
        open_words = self.words - self.benches - self.unspelled
        return f"written in rows {self.in_rows} of {open_words} words without a bench ({self.in_rows / open_words:.2f}), {self.alone} more only from a new standing; longest row {self.longest}; with a bench {self.benches}, with a sign off the wheel {self.unspelled}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
