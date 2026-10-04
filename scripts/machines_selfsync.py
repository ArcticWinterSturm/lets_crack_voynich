"""
A cipher that sets itself by the last glyph on the page: do the regularities of the manuscript fall out of the
procedure by themselves? (RemoteFox, 5 Oct 2026)

Question. The 68 machines measured against the four forms of the manuscript (scripts/metrics.py) fail on the seam,
on the words written once and on the favour of endings; the scribe's recipe fits best, but it is a rule the scribe
would have to keep in his head. Here the row of the table (the position of the disc) for the next word is taken
from the LAST GLYPH OF THE WORD JUST WRITTEN, which the reader sees on the page; a line starts from a fixed row.
Nothing is watched by the scribe: he looks at the last glyph, goes to that row, finds the unit, copies the word.

The machines (all over real texts of data/period, the ten texts the rest of the cipher family is measured on):
  N0   syllable -> whole word of the stock by rank, no state (what the stock alone gives)
  D1   the same list as a disc turned by the row (unit of rank i -> word of rank i + row); line starts at rest
  P1   syllable -> body (word without its beginning) by rank; the beginning is taken from the ring of beginnings
       that stand before such a body, at the place (row + 1 when the syllable opens a word of the text)
  P1x  P1 without the return to rest at the line start (control: the seam must then cross the line break)
  P2   P1 and the habit of writing a word of one or two glyphs without a space before the next word
  L1   P1 over pairs of letters instead of syllables
  M2   P2 over a nomenclator: the 200 commonest words of the text are units, the rest goes by syllables
  W2   P2 over a book of words: every word of the text is a unit (as many as the stock has bodies; the rest is
       left out)
  P3   P1 with the line written by leaps: a strip of numbers says in which order the units of the line are taken
       (every LEAP-th, then the same from the next one); the reader lays the same strip over the line and reads
       in its order, which he can, because the row of any word is told by the glyph in front of it
  P4   P3 with the habit of P2
  P1s  P1 over the same units shuffled (control: what is left is the table, not the text; it also shows what P1
       would give if something else hid the order of the text)

What a machine takes from the manuscript (B, text of paragraphs as written, free variants merged): the list of
words or of bodies ordered by frequency (its "script"), which beginnings stand before a body starting with a given
glyph (shares above RING_FLOOR, ordered by frequency), and which last glyphs are common enough to have a row of
their own (above ROW_FLOOR). It takes no table of what follows what: the row a word is written in is set by the
text written so far, the unit by the input. The units are matched to the stock by rank of frequency in the text.
The order of the rows (y, n, l, r, any other, line start = turn the ring by 0 to 5 places) is arbitrary and was
not fitted.

Measure: metrics.measured on the text taken through the layers of each of the four corpora (metrics.in_stack),
the number of the 36 measures inside the range of B and the list of those outside, per text and by medians.
Compared with the stored rows of O2, O10, S1, Naibbe, the recipe and the shuffled letters
(metrics/machines_<corpus>.tsv). Reading back: the written text alone is read with the table (the row from the
last glyph of the word before); the share of the letters of the input that return, the share of units whose
"opens a word" mark returns, and the units lost for one damaged glyph (one glyph in every ERRORS-th word replaced).
The edge of the line (docs/FAKTA.md A25): the share of words with a beginning or a tall glyph in front, for the
first word of a line, the second and the words inside, by the same function on the manuscript and on the machines.

Controls: N0 (no state: no seam), P1x (no rest: seam across the break), P1s (shuffled input).
Merged: the stock comes from corpus.paragraphs(... + ("merged",)), so the machines write merged glyphs only.

Trials before the full run (two texts, the seam, the vocabulary and the gain only; one full run of P1 on one
text): a first prediction that any table with rows gives a seam was wrong for the disc (D1 0.01 to 0.03 bits);
P1 gave 0.32 and 15 to 21 measures on the Middle Dutch text, with the word-bigram gain at 1.2 bits.

Predictions for the full run, written after those trials and before it:
- N0: seam under 0.05 bits, 25 to 45 % of different words once, 9 to 13 measures.
- D1: seam under 0.05 bits (the disc moves whole words, the first glyphs of a row stay the same mixture).
- P1: seam 0.28 to 0.40 bits as written (above the range of B, inside it in the cut corpora), last glyph better
  than the word, 13 to 21 measures; seam across the break 10 to 50 mbit although the line starts at rest,
  because the syllables of the text run on over the break (N0 will show the same without any state).
  P1x: across the break above 100 mbit.
- P2: 5 to 10 points more of the different words once than P1 as written; the cut corpora as P1.
- M2, W2: the vocabulary and the words once nearest to the manuscript (W2 55 to 62 % once), seam above P1.
- All over real text: word-bigram gain 0.3 to 1.2 bits and repeated pairs far above the range; P1s inside.
- Nothing gives the favour of endings by sheet, the bursts of frequent words or the word returning after one.
- P3, P4 (added after the first full run, in which P1s had 18 to 24 measures and P1 13 to 19; predicted before
  they were measured): word-bigram gain 0.01 to 0.1 bits, ten times under P1 and still above the range as
  written; repeated pairs inside the range; seam across the break inside the range; 16 to 20 measures as
  written, 19 to 23 in the cut corpora. P4 reads back worse than P2: a glued pair that cannot be cut moves the
  whole line on the strip.
- The edge of the line: the first word of a line of P1 has a beginning or a tall glyph more often than a word
  inside (the row of the line start turns the rings), the second word does not differ from the inside.
- Reading back: 100 % of letters without the gluing habit, 97 to 99 % with it, W2 under 95 % (words outside
  the book); one damaged glyph costs 1.0 to 1.3 units.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_selfsync.py > machines_selfsync_run.txt
"""

from __future__ import annotations

import sys
import corpus
import random
import metrics
import functools
import statistics
import machines_synthesis as ms
from word_parts import split
from lm_gain import read_text
from collections import Counter
from dataclasses import dataclass
from multiprocessing import Pool
from syllable_id import syllabify
from difflib import SequenceMatcher
from collections import defaultdict

WORKERS = 2
OUTPUT = 20000
TAKEN = 40000
VOWELS = "aeiouy"
RING_FLOOR = 0.05
ROW_FLOOR = 0.10
GLUED_LENGTH = 2
ERRORS = 50
LEAP = 4
TALL = ("k", "p", "ckh", "cph")
LONG_LINE = 5
EVERY_WORD = 10**9
COMPARED = ("O2", "O10", "S1", "Naibbe", "recipe", "shuffled")
MAIN = "written"
SHOWN = (
    "seam (bits)",
    "word boundary coupling",
    "coupling inside line (mbit)",
    "last glyph / word as predictor",
    "coupling across line (mbit)",
    "of them once",
    "words written once",
    "different words in 10000",
    "four commonest cores",
    "word-bigram gain (bits)",
    "once: line start / inside",
    "own repeated words",
    "words bound to a paragraph",
)

Word = tuple[str, ...]
Text = list[list[list[Word]]]
Unit = tuple[str, str]
Mark = tuple[Unit, bool]


def main() -> None:
    codes = sys.argv[1:]
    machines = [m for m in MACHINES if not codes or m.code in codes]
    names = texts()
    describe_stock()
    print_stored_failures()
    jobs = [(m.code, name) for name in names for m in machines]
    print(f"\n{len(jobs)} runs: {len(machines)} machines on {len(names)} texts", flush=True)
    rows = []
    with Pool(WORKERS) as pool:
        for row in pool.imap_unordered(run, jobs):
            rows.append(row)
            print_run(row)

    summary(rows, machines)


def texts() -> list[str]:
    """
    Every fifth language group of the cipher family: the ten texts its machines outside the first round use.
    """
    return ms.chosen_texts()[::5]


def describe_stock() -> None:
    found = stock()
    print("stock taken from B as written, free variants merged")
    print(f"  words {len(found.words)}, bodies {len(found.bodies)}; rows by the last glyph: {', '.join(found.rows)}, any other, line start")
    print("  rings of beginnings by the first glyph of the body: " + "; ".join(f"{glyph}: {' '.join(''.join(b) or '-' for b in ring)}" for glyph, ring in list(found.rings.items())[:12]))


def print_stored_failures() -> None:
    """
    Why O2 and O10 fall: their stored medians next to the machines of the same rings without the chain.
    """
    chain, plain = ("O2", "O10"), ("O1", "O3", "O6", "O9")
    stored, bounds = stored_medians(MAIN), metrics.ranges(MAIN)
    table = metrics.stored_table(MAIN)
    print(f"\nO2 and O10 against the machines of the same rings without the chain ({MAIN}; ! = outside the range of B)")
    print(f"  {'measure':<34}{'B':>9}" + "".join(f"{code:>10}" for code in chain + plain))
    for name in bounds:
        cells = "".join(f"{metrics.shown(stored[code][name]) + ('' if within(stored[code][name], bounds[name]) else '!'):>10}" for code in chain + plain)
        print(f"  {name:<34}{metrics.shown(table[name]['B']):>9}{cells}")
    for code in chain:
        print(f"  {code}: inside " + " / ".join(f"{stack} {len(metrics.inside(stored_medians(stack)[code], metrics.ranges(stack)))}" for stack in metrics.STACKS))


def run(job: tuple[str, str]) -> dict:
    code, name = job
    machine = next(m for m in MACHINES if m.code == code)
    written = write(machine, name)
    values = {stack: metrics.measured(metrics.in_stack(written.text, stack), metrics.known_words(stack)) for stack in metrics.STACKS}
    return {"machine": code, "name": name, "values": values, **read_back(machine, written, random.Random(name)), **line_edge(written.text)}


def write(machine: Machine, name: str) -> Written:
    """
    The text of one machine over one text of data/period, as paragraphs of lines of words, with the marks every
    line was written from.
    """
    rng = random.Random(name + machine.code)
    marks = marks_of(name, machine.unit, machine.listed)
    if machine.shuffled:
        rng.shuffle(marks)

    table = Table(machine, [unit for unit, _ in Counter(unit for unit, _ in marks).most_common()])
    text, source, at, total, row = [], [], 0, 0, table.start
    while total < OUTPUT and at + 12 < len(marks):
        text.append([])
        for _ in range(rng.randint(3, 8)):
            size = rng.randint(7, 12)
            if machine.rest:
                row = table.start

            line, row = written_line(machine, table, marks[at : at + size], row, rng)
            source.append(marks[at : at + size])
            text[-1].append(line)
            at, total = at + size, total + len(line)
    return Written(text, source, table)


def written_line(machine: Machine, table: Table, marks: list[Mark], row: int, rng: random.Random) -> tuple[list[Word], int]:
    line, short = [], False
    known = [mark for mark in marks if table.word(row, *mark) is not None]
    if machine.leaps:
        known = [known[at] for at in leaps(len(known))]

    for unit, opens in known:
        word = table.word(row, unit, opens)
        if short and rng.random() < machine.glue:
            line[-1] = line[-1] + word
        else:
            line.append(word)
        short = len(word) <= GLUED_LENGTH
        row = table.row_after(word)
    return line, row


def read_back(machine: Machine, written: Written, rng: random.Random) -> dict:
    """
    The written text read with the table alone, and the same text with one glyph damaged in every ERRORS-th word.
    """
    table = written.table
    lines = [line for paragraph in written.text for line in paragraph]
    letters = sum(len(unit[1]) for marks in written.source for unit, _ in marks)
    clean = [returned(marks, read_line(machine, table, line, before)) for marks, line, before in zip(written.source, lines, rows_before(machine, table, lines))]
    damaged_lines, damaged = with_damage(lines, table, rng)
    after = [returned(marks, read_line(machine, table, line, before)) for marks, line, before in zip(written.source, damaged_lines, rows_before(machine, table, damaged_lines))]
    units = sum(len(marks) for marks in written.source)
    return {
        "letters back": sum(found[0] for found in clean) / letters,
        "units back": sum(found[1] for found in clean) / units,
        "word openings back": sum(found[2] for found in clean) / units,
        "units lost per damaged glyph": (sum(found[1] for found in clean) - sum(found[1] for found in after)) / max(damaged, 1),
        "units outside the table": sum(table.word(table.start, unit, opens) is None for marks in written.source for unit, opens in marks) / units,
        "glyphs per letter": sum(len(w) for line in lines for w in line) / letters,
        "table size": len(table.units),
    }


def rows_before(machine: Machine, table: Table, lines: list[list[Word]]) -> list[int]:
    """
    The row every line starts in, as the reader finds it: rest, or the last glyph of the line above.
    """
    if machine.rest:
        return [table.start] * len(lines)

    return [table.start] + [table.row_after(line[-1]) if line else table.start for line in lines[:-1]]


def read_line(machine: Machine, table: Table, line: list[Word], row: int) -> list[Mark | None]:
    out = []
    for word in line:
        pieces = [word]
        if table.reading(row, word) is None and machine.glue:
            pieces = unglued(table, word, row)

        for piece in pieces:
            out.append(table.reading(row, piece))
            row = table.row_after(piece)
    if not machine.leaps:
        return out

    in_order = [None] * len(out)
    for read, at in zip(out, leaps(len(out))):
        in_order[at] = read
    return in_order


def leaps(size: int) -> list[int]:
    """
    The strip: the order in which the places of a line of the text are taken.
    """
    return [at for first in range(LEAP) for at in range(first, size, LEAP)]


def unglued(table: Table, word: Word, row: int) -> list[Word]:
    """
    A word the row does not know, cut after its first one or two glyphs when both pieces can then be read.
    """
    for size in range(1, GLUED_LENGTH + 1):
        head, rest = word[:size], word[size:]
        if rest and table.reading(row, head) is not None and table.reading(table.row_after(head), rest) is not None:
            return [head, rest]

    return [word]


def returned(marks: list[Mark], read: list[Mark | None]) -> tuple[int, int, int]:
    """
    Letters and units of the line that came back in their order, and units that came back with the mark of
    opening a word.
    """
    units = [unit for unit, _ in marks]
    found = [reading[0] if reading else None for reading in read]
    letters, count, openings = 0, 0, 0
    for block in SequenceMatcher(None, units, found, autojunk=False).get_matching_blocks():
        for k in range(block.size):
            unit, opens = marks[block.a + k]
            letters += len(unit[1])
            count += 1
            openings += read[block.b + k][1] == opens
    return letters, count, openings


def with_damage(lines: list[list[Word]], table: Table, rng: random.Random) -> tuple[list[list[Word]], int]:
    glyphs = sorted({g for word in stock().words for g in word})
    out, damaged, seen = [], 0, 0
    for line in lines:
        out.append([])
        for word in line:
            seen += 1
            if seen % ERRORS == 0:
                at = rng.randrange(len(word))
                word = word[:at] + (rng.choice([g for g in glyphs if g != word[at]]),) + word[at + 1 :]
                damaged += 1
            out[-1].append(word)
    return out, damaged


def line_edge(text: Text) -> dict[str, float]:
    """
    The share of words that open with a beginning or a tall glyph, by the place in the line.
    """
    lines = [line for paragraph in text for line in paragraph if len(line) >= LONG_LINE]
    places = {"first word marked": [line[0] for line in lines], "second word marked": [line[1] for line in lines], "inside marked": [w for line in lines for w in line[2:-1]]}
    return {name: sum(bool(split(w)[0]) or w[0] in TALL for w in words) / len(words) for name, words in places.items()}


def marks_of(name: str, unit: str, listed: int) -> list[Mark]:
    """
    The input as units, each with the mark "opens a word of the text"; the listed commonest words are units of
    their own.
    """
    words = [w for w in read_text(name) if w][:TAKEN]
    if unit == "pair":
        return [(("pair", w[at : at + 2]), at == 0) for w in words for at in range(0, len(w), 2)]

    whole = {w for w, _ in Counter(words).most_common(listed)}
    out = []
    for w in words:
        if w in whole:
            out.append((("word", w), True))
            continue

        out.extend((("syllable", s), k == 0) for k, s in enumerate(syllabify(w, VOWELS)))
    return out


def print_run(row: dict) -> None:
    counts = "  ".join(f"{stack} {len(inside_of(row, stack)):>2}" for stack in metrics.STACKS)
    values = row["values"][MAIN]
    print(
        f"  {row['machine']:<5}{row['name'][:30]:<32}{counts}  seam {values['seam (bits)']:.3f}  across {values['coupling across line (mbit)']:6.1f}  "
        f"once {values['of them once']:.2f}  kinds {values['different words in 10000']:.0f}  back {row['letters back']:.3f}",
        flush=True,
    )


def summary(rows: list[dict], machines: list[Machine]) -> None:
    by_code = {m.code: [row for row in rows if row["machine"] == m.code] for m in machines}
    print("\nmeasures inside the range of B, of 36: by the medians over the texts (and the median of the counts of single texts, lowest to highest)")
    print(f"  {'machine':<10}" + "".join(f"{stack:>24}" for stack in metrics.STACKS))
    for code, mine in by_code.items():
        cells = []
        for stack in metrics.STACKS:
            counts = [len(inside_of(row, stack)) for row in mine]
            cells.append(f"{len(metrics.inside(medians(mine, stack), metrics.ranges(stack)))} ({statistics.median(counts):g}, {min(counts)}-{max(counts)})")
        print(f"  {code:<10}" + "".join(f"{cell:>24}" for cell in cells))
    for code in COMPARED:
        print(f"  {code:<10}" + "".join(f"{len(metrics.inside(stored_medians(stack)[code], metrics.ranges(stack))):>24}" for stack in metrics.STACKS))

    for stack in metrics.STACKS:
        print_values(by_code, stack, SHOWN if stack != MAIN else tuple(metrics.ranges(stack)))

    print("\nin how many texts every measure is inside the range of B (written / clean / careful / loose)")
    print(f"  {'measure':<34}" + "".join(f"{code:>13}" for code in by_code))
    for name in metrics.ranges(MAIN):
        cells = ["/".join(str(sum(name in inside_of(row, stack) for row in mine)) for stack in metrics.STACKS) for mine in by_code.values()]
        print(f"  {name:<34}" + "".join(f"{cell:>13}" for cell in cells))

    print("\noutside the range of B by the medians")
    for code, mine in by_code.items():
        for stack in metrics.STACKS:
            bounds = metrics.ranges(stack)
            held = metrics.inside(medians(mine, stack), bounds)
            print(f"  {code:<5}{stack:<9}" + ", ".join(name for name in bounds if name not in held))

    print(f"\nreading back and the cost (medians over the texts; one glyph damaged in every {ERRORS}th word)")
    keys = ("letters back", "units back", "word openings back", "units lost per damaged glyph", "units outside the table", "glyphs per letter", "table size")
    print(f"  {'machine':<10}" + "".join(f"{key:>30}" for key in keys))
    for code, mine in by_code.items():
        print(f"  {code:<10}" + "".join(f"{statistics.median(row[key] for row in mine):>30.3f}" for key in keys))

    print("\nthe edge of the line: words with a beginning or a tall glyph in front (medians over the texts)")
    manuscript = line_edge(corpus.paragraphs(metrics.STACKS[MAIN] + ("merged",), language="B"))
    print(f"  {'':<14}" + "".join(f"{key:>22}" for key in manuscript))
    print(f"  {'manuscript B':<14}" + "".join(f"{value:>22.3f}" for value in manuscript.values()))
    for code, mine in by_code.items():
        print(f"  {code:<14}" + "".join(f"{statistics.median(row[key] for row in mine):>22.3f}" for key in manuscript))


def print_values(by_code: dict[str, list[dict]], stack: str, names: tuple[str, ...]) -> None:
    bounds, table, stored = metrics.ranges(stack), metrics.stored_table(stack), stored_medians(stack)
    print(f"\n{stack}: medians over the texts (! = outside the range of B)")
    print(f"  {'measure':<34}{'B':>9}{'low':>9}{'high':>9}" + "".join(f"{code:>10}" for code in (*by_code, *COMPARED)))
    for name in names:
        ours = [medians(mine, stack)[name] for mine in by_code.values()]
        theirs = [stored[code][name] for code in COMPARED]
        cells = "".join(f"{metrics.shown(value) + ('' if within(value, bounds[name]) else '!'):>10}" for value in ours + theirs)
        print(f"  {name:<34}{metrics.shown(table[name]['B']):>9}{metrics.shown(bounds[name][0]):>9}{metrics.shown(bounds[name][1]):>9}{cells}")


def inside_of(row: dict, stack: str) -> list[str]:
    return metrics.inside(row["values"][stack], metrics.ranges(stack))


def medians(rows: list[dict], stack: str) -> dict[str, float]:
    return {name: statistics.median(row["values"][stack][name] for row in rows) for name in metrics.ranges(stack)}


def within(value: float, bounds: tuple[float, float]) -> bool:
    return bounds[0] <= value <= bounds[1]


@functools.lru_cache
def stored_medians(stack: str) -> dict[str, dict[str, float]]:
    """
    The medians of the machines measured before, as metrics.py summary stored them.
    """
    lines = [line.split("\t") for line in (metrics.STORE / f"machines_{stack}.tsv").read_text().splitlines()]
    return {cells[0]: {name: float(cell) for name, cell in zip(lines[0][5:], cells[5:])} for cells in lines[1:]}


@functools.lru_cache
def stock() -> Stock:
    """
    What the machines take from the manuscript: words and bodies by frequency, the beginnings seen before a body
    by its first glyph, and the last glyphs that get a row.
    """
    words = [w for paragraph in corpus.paragraphs(metrics.STACKS[MAIN] + ("merged",), language="B") for line in paragraph for w in line]
    bodies, before = Counter(), defaultdict(Counter)
    for word in words:
        beginning, core, ending = split(word)
        bodies[core + ending] += 1
        before[(core + ending)[0]][beginning] += 1

    rings = {}
    for glyph, seen in sorted(before.items(), key=lambda item: -sum(item[1].values())):
        rings[glyph] = [beginning for beginning, n in seen.most_common() if n >= RING_FLOOR * sum(seen.values())]
    lasts = Counter(word[-1] for word in words)
    rows = [glyph for glyph, n in lasts.most_common() if n >= ROW_FLOOR * len(words)]
    return Stock([w for w, _ in Counter(words).most_common()], [b for b, _ in bodies.most_common()], rings, rows)


class Table:
    """
    The aid of one machine for one text: in every row (the last glyph seen, or the line start) the word of every
    unit, and the same read the other way.
    """

    def __init__(self, machine: Machine, units: list[Unit]) -> None:
        found = stock()
        self.rows = found.rows
        self.start = len(self.rows) + 1
        self.units: list[Unit] = []
        self.cells: list[dict[tuple[Unit, bool], Word]] = [{} for _ in range(self.start + 1)]
        self.readings: list[dict[Word, Mark]] = [{} for _ in range(self.start + 1)]
        if machine.form == "ring":
            self.fill_rings(units, found)
        else:
            self.fill_disc(units[: len(found.words)], found.words, turned=machine.form == "disc")

    def fill_disc(self, units: list[Unit], words: list[Word], turned: bool) -> None:
        self.units = units
        for row in range(self.start + 1):
            for rank, unit in enumerate(units):
                word = words[(rank + row * turned) % len(units)]
                self.cells[row][unit, True] = self.cells[row][unit, False] = word
                self.readings[row][word] = (unit, None)

    def fill_rings(self, units: list[Unit], found: Stock) -> None:
        bodies = iter(found.bodies)
        for unit in units:
            for body in bodies:
                ring = found.rings[body[0]]
                made = {(row, opens): ring[(row + opens) % len(ring)] + body for row in range(self.start + 1) for opens in (False, True)}
                if any(self.readings[row].get(word, (unit,))[0] != unit for (row, _), word in made.items()):
                    continue

                for (row, opens), word in made.items():
                    self.cells[row][unit, opens] = word
                    self.readings[row][word] = (unit, opens if len(ring) > 1 else None)
                self.units.append(unit)
                break

    def word(self, row: int, unit: Unit, opens: bool) -> Word | None:
        return self.cells[row].get((unit, opens))

    def reading(self, row: int, word: Word) -> Mark | None:
        return self.readings[row].get(word)

    def row_after(self, word: Word) -> int:
        return self.rows.index(word[-1]) if word[-1] in self.rows else len(self.rows)


@dataclass(frozen=True)
class Machine:
    code: str
    label: str
    unit: str
    form: str
    rest: bool = True
    glue: float = 0.0
    listed: int = 0
    leaps: bool = False
    shuffled: bool = False


@dataclass
class Written:
    text: Text
    source: list[list[Mark]]
    table: Table


@dataclass
class Stock:
    words: list[Word]
    bodies: list[Word]
    rings: dict[str, list[Word]]
    rows: list[str]


MACHINES = (
    Machine("N0", "syllable -> word by rank, no state", "syllable", "list"),
    Machine("D1", "disc of words turned by the last glyph", "syllable", "disc"),
    Machine("P1", "body by the syllable, beginning by the row", "syllable", "ring"),
    Machine("P1x", "control: P1 without the rest at the line start", "syllable", "ring", rest=False),
    Machine("P2", "P1 and short words glued", "syllable", "ring", glue=0.5),
    Machine("L1", "P1 over pairs of letters", "pair", "ring"),
    Machine("M2", "P2 over a nomenclator of 200 words and syllables", "syllable", "ring", glue=0.5, listed=200),
    Machine("W2", "P2 over a book of all words", "syllable", "ring", glue=0.5, listed=EVERY_WORD),
    Machine("P3", "P1 with the line written by leaps", "syllable", "ring", leaps=True),
    Machine("P4", "P3 and short words glued", "syllable", "ring", glue=0.5, leaps=True),
    Machine("P1s", "control: P1 over shuffled units", "syllable", "ring", shuffled=True),
)


if __name__ == "__main__":
    main()
