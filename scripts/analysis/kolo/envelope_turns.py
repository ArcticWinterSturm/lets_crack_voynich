"""
What the turn of the wheel is in the envelopes of round_trip_prefix's branch `two`, and what predicts it.

Question  round_trip_prefix's best envelopes of two3one write 0.77 of the words of his four pages with the turn free
          at every letter, its best member with a rule of the turn reads 0.32. (1) Is 0.77 more than a dealt wheel or
          his words with their signs shuffled give the same code? (2) For the best envelope, by which turn was every
          word of his four pages written, in every decomposition, and how many words have one only (the turn
          forced)? (3) On the forced turns: does the turn of word n follow the last sign of word n-1 (the seam's
          -y / -d against -n r l s o), the first sign of word n, the turn of word n-1 (the step), the place of the
          word in the line, the length of word n-1? (4) Which words does the envelope not write, and where do they
          break?
Turn      In a base whose two cuts both lie between the turning discs (two3one's best: the head of ring 3 under a
          mark of disc 4 and the head of ring 4 under a mark of disc 3), what is cut depends on the turn of disc 3
          against disc 4 alone: delta = the place of the letter's sign (the dial, in the base's quarter) minus T (the
          hold's place), mod 68. The plain letter and T are not seen apart; delta is what the scribe sees, which
          item the mark points at. An aim of a piece is a run of neighbouring deltas at which the role's book writes
          it (one item under the mark), shown by its middle delta and that item whole. A role whose book does not
          change with T (a prefix of the standing ring 1) carries no turn; the turn of a word is the aim of its first
          piece of a role that does, the last turn of a word that of its last such piece.
Count     every decomposition of a word: every way of its lattice (round_trip.Book: the canon with alternatives, the
          q prefix of the member cut off) into pieces of the book's roles, every aim of every piece. A word is forced
          when it has exactly one. The share with at least one is printed beside the share the envelope's own reader
          (wheel_rules.free_reader, the same Book) gives; the reader calls a word of eight letters or more at its
          fewest a slip, so it may stand lower.
Measure   (1) the envelope share, best over the q prefixes as sieve 0 ranks it. (3) H(turn of n | feature) in bits
          over the forced words, the feature taken from the word before in the same line (or the word itself, or
          its place), against the null; said also as the commonest aim per value of the feature and its share.
Null      (1) the same code over: the wheel dealt (box.wheel.dealt_items: rings 1, 3 and 4 each its items among its
          places, the items holding a mark kept, counts and lengths per ring kept), the wheel pooled (the items of
          rings 3 and 4 dealt among the places of both), his pages with the units of every word shuffled (the q
          prefix kept in front), DRAWS draws each. (3) the words of every line in another order (TURN_DRAWS draws):
          every word keeps its own decompositions, only who stands before it goes.
Control   (3) texts written by known members into the shape of his pages and taken through the same analysis:
          round_trip_prefix's planted member of `two.one` (prefix of ring 1, the beak aimed at the plain letter),
          the best base with `aim:lastrow.near` (the turn set by the last sign written: a seam), and with
          `turn:word:17` (a quarter on after every word). Prediction before the run (PREDICTION).
Merges    nothing beyond round_trip_prefix's: the canon with alternatives, a bench [X] as the bench or its signs.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py null > results/2026-11-21_envelope_turns/null_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py turns --words results/2026-11-21_envelope_turns/turns_words.txt > results/2026-11-21_envelope_turns/turns_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import itertools
import subprocess
import collections
import dataclasses
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from box import report
from vm2 import lattices
from box.wheel import dealt_items
from bruteforcers.short_programs import round_trip as rt
from bruteforcers.short_programs import bench_sieve as bz
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import round_trip_prefix as rtp

TOP_BASES = (
    "two.near|one|q1|dr4.7|hr3.20|pr4.7.head.3|ar3.20.head.4|b-",
    "two.near|one|q2|dr3.30|hr4.1|pr4.1.head.3|ar3.30.head.4|b-",
    "two.near|one|q3|dr3.25|hr4.14|pr4.14.head.3|ar3.25.head.4|b-",
    "two.near|one|q4|dr4.33|hr3.20|pr4.33.head.3|ar3.20.head.4|b-",
    "two.near|one|q1|dr4.1|hr3.25|pr4.1.head.3|ar4.1.head.3|b-",
)
PAIR_BASE = "two.near|pair|q1|dr4.33|hr3.20|pr4.33.head.3|ar3.20.head.4|br3.20.tail.1"
NULL_BASES = (*TOP_BASES, PAIR_BASE)
BEST = TOP_BASES[0]
Q = "qo"
DRAWS = 10
TURN_DRAWS = 40
SEED = 22110
POOLED_RINGS = (3, 4)
LISTED = 50
SHOWN_SEGMENTATIONS = 6
MISSED_SHOWN = 40
PLAIN_LETTERS = 17
SEAM_ENDS = {"y": "-y/-d", "d": "-y/-d", "n": "-n r l s o", "r": "-n r l s o", "l": "-n r l s o", "s": "-n r l s o", "o": "-n r l s o"}
LENGTHS = ((1, 2), (3, 3), (4, 4), (5, 5), (6, 99))
PLANTS = (
    ("planted two.one (aim:plain.q1)", rtp.PLANTED[f"{rtp.TWO}.{rtp.ONE}"]),
    ("best base, aim:lastrow.near (seam)", f"{BEST}|aim:lastrow.near,q:{Q}|page"),
    ("best base, turn:word:17 (a quarter a word)", f"{BEST}|turn:word:17,q:{Q}|page"),
)
PREDICTION = """\
Prediction (written before the run):
  null     with the turn free at every letter every letter reaches every delta, so the envelope of a base whose
           cuts lie between the turning discs is what the inventory of its rings' heads composes, wherever the
           items stand: the dealt wheel gives about the same share (within 0.02); pooling rings 3 and 4 changes
           what is a head of which ring and may move it either way; his words with their units shuffled fall well
           below (0.4 to 0.6): the order of signs inside his words matters to the inventory.
  forced   a small part of the words: the one-sign pieces o, d, l, s, y, sh stand under many items.
  plants   aim:lastrow.near: the turn of word n follows the last sign of word n-1, H(turn | last sign) well
           under the null (z >= 3). turn:word:17: the step from word to word is not flat (z >= 3 on the step
           and on the turn of n-1). The planted two.one (prefix of the standing ring 1, the beak on the plain
           letter): its words' first piece carries no turn and the plain letter is not seen, so the analysis
           finds nothing over the null there; it is blind to an autokey on the plain letter.
  his      not expected either way.
  turn     (added after the first run, which found 34 words forced whole, 30 of them aiin and s, and neither the
           seam nor the quarter plant on them) the turn of a letter forced where the rest of the word is not: many
           more words; on it the seam plant's turn follows the last sign of n-1 and the quarter plant's the turn
           of n-1 (z >= 3 each), the planted two.one still shows nothing."""


def main() -> None:
    args = parse_args()
    {"null": null, "dealt": dealt, "turns": turns}[args.command](args)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    commands = parser.add_subparsers(dest="command", required=True)
    nuller = commands.add_parser("null", help="(1) the envelope of the bases against the dealt wheel and the shuffled words")
    nuller.add_argument("--draws", type=int, default=DRAWS)
    one = commands.add_parser("dealt", help="one draw of the dealt wheel in this process, a JSON line (the null runs it)")
    one.add_argument("--seed", type=int, required=True)
    one.add_argument("--pooled", action="store_true")
    turner = commands.add_parser("turns", help="(2)-(4) the turns of the best envelope, what predicts them, the controls")
    turner.add_argument("--words", required=True, help="the file every word of his pages is listed into")
    turner.add_argument("--draws", type=int, default=TURN_DRAWS)
    return parser.parse_args()


def null(args: argparse.Namespace) -> None:
    """Command null (module, Question 1)."""
    print(PREDICTION, flush=True)
    trial = rtp.Trial(rtp.DRAW_SEED, rtp.NULL_DRAWS)
    drawn = {base: trial.envelope(base)[0] for base in NULL_BASES}
    seeds = [SEED + k for k in range(args.draws)]
    progress = report.Progress(report.job_name(), total=3 * args.draws, part="null", unit="draw")
    with ThreadPoolExecutor(max_workers=2) as pool:
        dealt_ = list(pool.map(lambda seed: dealt_draw(seed, False, progress), seeds))
        pooled = list(pool.map(lambda seed: dealt_draw(seed, True, progress), seeds))
    shuffled = []
    for seed in seeds:
        shuffled.append(shuffled_draw(trial, random.Random(seed)))
        progress.advance(1, f"shuffled {seed}")
    progress.finish()
    print(f"\nthe envelope (best over q off / q / qo / qok, as sieve 0 ranks it) of his pages, {args.draws} draws a null:")
    for base in NULL_BASES:
        real = max(drawn[base].values())
        print(f"{base}")
        print(f"  drawn wheel   {real:.4f}  ({rtp.envelope_line(drawn[base])})")
        for label, draws in (("dealt wheel", dealt_), ("pooled 3+4", pooled), ("shuffled words", shuffled)):
            values = np.array([max(one[base].values()) for one in draws])
            above = int((values >= real).sum())
            print(f"  {label:13s} mean {values.mean():.4f} sd {values.std():.4f} range {values.min():.4f} to {values.max():.4f}; {above} of {len(values)} draws at or above the drawn wheel")


def dealt_draw(seed: int, pooled: bool, progress: report.Progress) -> dict[str, dict[str, float]]:
    """One draw of the dealt wheel in a process of its own (box.wheel.dealt_items: a process cuts one wheel)."""
    command = [sys.executable, __file__, "dealt", "--seed", str(seed)] + (["--pooled"] if pooled else [])
    done = subprocess.run(command, capture_output=True, text=True, check=True)
    progress.advance(1, f"{'pooled' if pooled else 'dealt'} {seed}")
    return json.loads(done.stdout.strip().splitlines()[-1])


def dealt(args: argparse.Namespace) -> None:
    """Command dealt: the bases' envelopes over one dealt wheel, a JSON line on stdout."""
    if args.pooled:
        dealt_items.install(args.seed, POOLED_RINGS, pooled=True)
    else:
        dealt_items.install(args.seed)
    trial = rtp.Trial(rtp.DRAW_SEED, rtp.NULL_DRAWS)
    print(json.dumps({base: trial.envelope(base)[0] for base in NULL_BASES}))


def shuffled_draw(trial: rtp.Trial, rng: random.Random) -> dict[str, dict[str, float]]:
    """The bases' envelopes over his pages with the units of every word shuffled behind its q prefix."""
    out: dict[str, dict[str, float]] = {}
    pages = [(page, [[word for word in line] for line in lines]) for page, lines in rt.manuscript(rt.BATTERY_TEXT)]
    for prefix in rtp.ENVELOPE_PREFIXES:
        sections = [
            (page, [[([shuffled_units(chain, prefix, rng) for chain in lattices.chains_of(word, bench_units=True)], word.written) for word in line] for line in lines]) for page, lines in pages
        ]
        drawn = rt.Book(trial.world, sections, prefix)
        for base in NULL_BASES:
            bound = trial.bound(base)
            world_ = trial.world_of(bound)
            book = drawn if world_ is trial.world else rt.Book(world_, sections, prefix)
            got = book.read(wr.free_reader(world_.universe, bound, rtp.FAMILY))
            out.setdefault(base, {})[rtp.q_label(prefix, False)] = round(got.share, 4)
    return out


def shuffled_units(chain: tuple, prefix: str | None, rng: random.Random) -> tuple:
    """A chain with its units in a new order, its q prefix (wheel_rules.q_prefix_length) kept in front."""
    n = wr.q_prefix_length(chain, prefix) if prefix else 0
    rest = list(chain[n:])
    rng.shuffle(rest)
    return tuple(chain[:n]) + tuple(rest)


def turns(args: argparse.Namespace) -> None:
    """Command turns (module, Questions 2 to 4)."""
    print(PREDICTION, flush=True)
    trial = rtp.Trial(rtp.DRAW_SEED, rtp.NULL_DRAWS)
    progress = report.Progress(report.job_name(), total=1 + len(PLANTS), part="turns", unit="text")
    book = trial.book(rt.BATTERY_TEXT, rt.STRETCHES[0], Q)
    table = TurnTable.of(trial, BEST)
    words = table.words_of(book)
    progress.advance(1, "his pages")
    print(f"\nthe best envelope {BEST}, q prefix {Q} cut off")
    print(table.describe())
    free = book.read(wr.free_reader(table.world.universe, table.bound, rtp.FAMILY))
    write_listing(Path(args.words), words)
    counted(words, free.share)
    print_missed(words)
    lines = lines_of(words)
    print("\n(3) what the turn follows, his pages:")
    for strict in (True, False):
        print_predictors(lines, args.draws, random.Random(SEED), table, strict)
    for label, member in PLANTS:
        plant_words, plant_table = planted_words(trial, member)
        progress.advance(1, label)
        print(f"\ncontrol: {label}: {member}")
        print(plant_table.describe())
        counted(plant_words, None)
        for strict in (True, False):
            print_predictors(lines_of(plant_words), args.draws, random.Random(SEED), plant_table, strict)
    progress.finish()


def planted_words(trial: rtp.Trial, member: str) -> tuple[list[Word], TurnTable]:
    """A member's Latin written into the shape of his pages (round_trip_prefix.Trial.written), read as his are."""
    base, rules, stretch = rtp.member_named(member)
    table = TurnTable.of(trial, base)
    text, _ = trial.written(table.bound, rules, stretch, rt.BATTERY_TEXT, rtp.SHAPE)
    book = rt.Book(table.world, rt.written_sections(text.lines), rules.q_prefix)
    return table.words_of(book), table


@dataclasses.dataclass(frozen=True)
class Aim:
    """A run of neighbouring deltas at which a role writes a piece: its middle, how many, the item under the mark."""

    delta: int
    width: int
    item: str

    def describe(self) -> str:
        return f"d{self.delta}" + (f"~{self.width}" if self.width > 1 else "") + f":{self.item}"


@dataclasses.dataclass(frozen=True)
class Piece:
    letters: str
    role: int
    aims: tuple[Aim, ...]


@dataclasses.dataclass
class Word:
    """A word of a text with its decompositions (module, Count), at most LISTED of its ways kept."""

    page: str
    line: int
    index: int
    form: str
    ways: int
    decompositions: int
    shown: list[tuple[Piece, ...]]
    reach: int
    end: int

    @property
    def forced(self) -> bool:
        return self.decompositions == 1

    def turn(self, roles_with_turn: tuple[int, ...], last: bool = False, strict: bool = True) -> Aim | None:
        """
        The aim of the first (last) piece of a role with a turn: strict, when the word is forced; else when every
        decomposition has that piece under one aim (the turn of that letter forced, the rest of the word not).
        """
        if strict and not self.forced or not self.ways or self.ways > len(self.shown):
            return None
        found = set()
        for way in self.shown:
            pieces = [piece for piece in way if piece.role in roles_with_turn]
            if not pieces:
                return None
            found.update((pieces[-1] if last else pieces[0]).aims)
        return found.pop() if len(found) == 1 else None


@dataclasses.dataclass
class TurnTable:
    """Per role of a base's book, the aims of every piece it writes (module, Turn)."""

    base: str
    bound: wr.Bound
    world: bz.World
    quarter: int
    aims: list[dict[int, tuple[Aim, ...]]]
    with_turn: tuple[int, ...]
    told: str

    @classmethod
    def of(cls, trial: rtp.Trial, base: str) -> TurnTable:
        """
        Raises:
            ValueError: A base of another branch than `two`, or a prefix of two sources.
        """
        branch, _ = rtp.token_of(base)
        parts = base.split("|")
        if branch != rtp.TWO or "/" in parts[5]:
            raise ValueError(f"the turns are read for a base of {rtp.TWO} with one prefix, not {base!r}")
        bound = trial.bound(base)
        world_ = trial.world_of(bound)
        quarter = int(parts[2][1:])
        dial, hold = rtp.marker_of(parts[3][1:]), rtp.marker_of(parts[4][1:])
        cuts = [rtp.Cut.named(parts[5][1:]), rtp.Cut.named(parts[6][1:])]
        if parts[1] == rtp.NEXT:
            cuts.append(rtp.Cut.named(parts[7][1:]))
        book = bound.books[rtp.FAMILY]
        aims, with_turn = [], []
        for role in range(book.shape[2]):
            whole = rtp.role_cells(dataclasses.replace(cuts[role], kind="whole"), quarter, dial, hold, True)
            aims.append(role_aims(book[:, :, role], whole, quarter, world_.universe.pieces, rtp.world().universe.pieces))
            if (book[:, :, role] != book[:1, :, role]).any():
                with_turn.append(role)
        told = f"the letter's sign in quarter {quarter} sets {dial.describe()}, {hold.describe()} holds the state; " + "; ".join(f"role {role}: {one.describe()}" for role, one in enumerate(cuts))
        return cls(base, bound, world_, quarter, aims, tuple(with_turn), told)

    def describe(self) -> str:
        roles = ", ".join(f"role {role}: {len(self.aims[role])} pieces, {'a turn' if role in self.with_turn else 'no turn (the book does not change with T)'}" for role in range(len(self.aims)))
        return f"  {self.told}\n  the book: {roles}; delta = place of the letter's sign in quarter {self.quarter} minus T, mod 68"

    def words_of(self, book: rt.Book) -> list[Word]:
        """Every word of the book with its decompositions (module, Count)."""
        built = book.context.page.built
        lat = built.lattice
        ids = {tuple(piece): k for k, piece in enumerate(self.world.universe.pieces)}
        roles = len(self.aims)
        out = []
        t = 0
        for label, lines in zip(book.labels, book.lines):
            for k, line in enumerate(lines):
                for index, (_, form) in enumerate(line):
                    ty = int(lat.word_type[t])
                    spans = collections.defaultdict(list)
                    for sp in range(int(lat.span_off[ty]), int(lat.span_off[ty + 1])):
                        piece = ids.get(tuple(built.rows[int(lat.span_row[sp])]))
                        if piece is not None:
                            spans[int(lat.span_a[sp])].append((int(lat.span_b[sp]), piece))
                    end = int(lat.type_len[ty])
                    ways, decompositions, shown, reach = self.walked(spans, end, roles)
                    out.append(Word(label, k, index, form, ways, decompositions, shown, reach, end))
                    t += 1
        return out

    def walked(self, spans: dict[int, list[tuple[int, int]]], end: int, roles: int) -> tuple[int, int, list[tuple[Piece, ...]], int]:
        """The ways through a word's spans (role by the piece's place in the word), the decompositions, the first ways, the farthest node reached."""
        counts: dict[tuple[int, int], tuple[int, int]] = {}

        def count(node: int, role: int) -> tuple[int, int]:
            if node == end:
                return 1, 1
            if (node, role) not in counts:
                ways = decompositions = 0
                for b, piece in spans.get(node, ()):
                    aims = self.aims[role].get(piece)
                    if aims:
                        w, d = count(b, min(role + 1, roles - 1))
                        ways += w
                        decompositions += d * len(aims)
                counts[(node, role)] = (ways, decompositions)
            return counts[(node, role)]

        ways, decompositions = count(0, 0)
        shown: list[tuple[Piece, ...]] = []
        stack = [(0, 0, ())]
        while stack and len(shown) < LISTED:
            node, role, done = stack.pop()
            if node == end:
                shown.append(done)
                continue
            later = min(role + 1, roles - 1)
            for b, piece in sorted(spans.get(node, ()), reverse=True):
                aims = self.aims[role].get(piece)
                if aims and count(b, later)[0]:
                    stack.append((b, later, done + (Piece("".join(self.world.universe.pieces[piece]), role, aims),)))
        return ways, decompositions, shown, self.farthest(spans, roles)

    def farthest(self, spans: dict[int, list[tuple[int, int]]], roles: int) -> int:
        """The farthest node of a word some run of the book's pieces reaches from its start."""
        seen = {(0, 0)}
        stack = [(0, 0)]
        far = 0
        while stack:
            node, role = stack.pop()
            far = max(far, node)
            later = min(role + 1, roles - 1)
            for b, piece in spans.get(node, ()):
                if self.aims[role].get(piece) and (b, later) not in seen:
                    seen.add((b, later))
                    stack.append((b, later))
        return far


def role_aims(book: np.ndarray, whole: np.ndarray, quarter: int, pieces: list, wheel_pieces: list) -> dict[int, tuple[Aim, ...]]:
    """[68, 17] a role's book and the whole items under its mark: per piece its aims (module, Turn)."""
    deltas: dict[int, set[int]] = collections.defaultdict(set)
    items: dict[tuple[int, int], collections.Counter] = collections.defaultdict(collections.Counter)
    for T, L in itertools.product(range(book.shape[0]), range(book.shape[1])):
        piece = int(book[T, L])
        if piece < 0:
            continue
        delta = (L + rtp.st.QUARTER * (quarter - 1) - T) % wr.FAMILY
        deltas[piece].add(delta)
        if whole[T, L] >= 0:
            items[(piece, delta)]["".join(wheel_pieces[int(whole[T, L])])] += 1
    out = {}
    for piece, found in deltas.items():
        aims = []
        for run in circular_runs(found):
            item = sum((items[(piece, delta)] for delta in run), collections.Counter()).most_common(1)
            aims.append(Aim(run[(len(run) - 1) // 2], len(run), item[0][0] if item else "-"))
        out[piece] = tuple(aims)
    return out


def circular_runs(values: set[int], size: int = wr.FAMILY) -> list[list[int]]:
    """The values as runs of neighbours round a circle of `size`, each from its first to its last."""
    if len(values) == size:
        return [list(range(size))]
    starts = [v for v in sorted(values) if (v - 1) % size not in values]
    runs = []
    for start in starts:
        run = [start]
        while (run[-1] + 1) % size in values:
            run.append((run[-1] + 1) % size)
        runs.append(run)
    return runs


def write_listing(path: Path, words: list[Word]) -> None:
    """(2) every word of his pages: page, line, word, form, ways, decompositions, its first ways with their aims."""
    rows = ["# page line word form ways decompositions | the first ways: piece(role) aims (d<middle delta>[~<width>]:<item under the mark>)"]
    for word in words:
        head = f"{word.page} {word.line + 1} {word.index + 1} {word.form} ways {word.ways} decompositions {word.decompositions}{' FORCED' if word.forced else ''}"
        if not word.ways:
            rows.append(f"{head} | none, breaks after {word.reach} of {word.end} nodes")
            continue
        shown = "; ".join(" + ".join(f"{piece.letters}({piece.role}) {'/'.join(aim.describe() for aim in piece.aims)}" for piece in way) for way in word.shown[:SHOWN_SEGMENTATIONS])
        rows.append(f"{head} | {shown}" + (f"; ... {word.ways - SHOWN_SEGMENTATIONS} more ways" if word.ways > SHOWN_SEGMENTATIONS else ""))
    path.write_text("\n".join(rows) + "\n")
    print(f"  every word listed into {path}")


def counted(words: list[Word], free_share: float | None) -> None:
    """(2) how many words have a decomposition, one way, one decomposition."""
    total = len(words)
    written = [word for word in words if word.ways]
    one_way = [word for word in written if word.ways == 1]
    forced = [word for word in written if word.forced]
    told = "" if free_share is None else f" (the envelope's reader: {free_share:.4f})"
    print(f"  {total} words: {len(written)} written ({len(written) / total:.4f}){told}, {len(one_way)} by one way of pieces, {len(forced)} by one decomposition (forced, {len(forced) / total:.4f})")
    spread = collections.Counter(min(word.decompositions, 1000) for word in written)
    bins = ((1, 1), (2, 2), (3, 5), (6, 20), (21, 100), (101, 1000))
    print("  decompositions a word written: " + ", ".join(f"{a}{'' if a == b else f'-{b}'} {sum(n for d, n in spread.items() if a <= d <= b)}" for a, b in bins))
    shown = collections.Counter(word.form for word in forced).most_common(25)
    print("  the commonest forced words: " + ", ".join(f"{form} {n}" for form, n in shown))


def print_missed(words: list[Word]) -> None:
    """(4) the words not written, the commonest first, and the unit after the farthest node any way reaches."""
    missed = [word for word in words if not word.ways]
    forms = collections.Counter(word.form for word in missed)
    print(f"\n(4) {len(missed)} words not written ({len(forms)} forms); the commonest: " + ", ".join(f"{form} {n}" for form, n in forms.most_common(MISSED_SHOWN)))
    kinds = collections.Counter(break_kind(word) for word in missed)
    print("  what they hold (first that applies): " + ", ".join(f"{kind} {n}" for kind, n in kinds.most_common()))
    for form in ("saiin", "dain", "ain", "aiin", "daiin", "chol", "shol", "chedy", "shedy", "qokedy", "qokeedy", "cthy", "otedy"):
        found = [word for word in words if word.form == form]
        if found:
            word = found[0]
            print(
                f"  {form}: {len(found)} in the text, ways {word.ways}, decompositions {word.decompositions}"
                + (f", first way {' + '.join(piece.letters for piece in word.shown[0])}" if word.ways else f", breaks after {word.reach} of {word.end} nodes")
            )


def break_kind(word: Word) -> str:
    form = word.form
    if any(bench in form for bench in ("ckh", "cth", "cph", "cfh")):
        return "a bench with a gallows"
    if "ch" in form[1:] or "sh" in form[1:]:
        return "ch or sh after the first sign"
    if any(letter in form for letter in "ptfkg") and not form.startswith(("k", "t", "p", "f")):
        return "a gallows or g after the first sign"
    if "ee" in form:
        return "ee"
    if any(form.endswith(end) for end in ("ain", "aiin", "aiiin", "air", "am", "al", "ar")):
        return "ends in the a family"
    return "other"


def lines_of(words: list[Word]) -> list[list[Word]]:
    lines: dict[tuple[str, int], list[Word]] = {}
    for word in words:
        lines.setdefault((word.page, word.line), []).append(word)
    return list(lines.values())


def print_predictors(lines: list[list[Word]], draws: int, rng: random.Random, table: TurnTable, strict: bool) -> None:
    """(3) H(turn | feature) over the forced turns (strict: of forced words) against the words of every line in another order."""
    roles = table.with_turn
    features = feature_rows(lines, roles, strict)
    nulls = [feature_rows([rng.sample(line, len(line)) for line in lines], roles, strict) for _ in range(draws)]
    told = "words forced whole" if strict else "words whose turn is forced (one aim of the first piece with a turn in every decomposition; of n-1 its last)"
    print(f"  {told}: {len(features['turn'])}; the turn's entropy {entropy(collections.Counter(features['turn'])):.3f} bits over {len(set(features['turn']))} aims")
    print(f"  H(turn of n | feature) in bits, his order against {draws} draws of the words of every line in another order:")
    for name in FEATURES:
        pairs = features[name]
        if len(pairs) < 2:
            print(f"    {name:26s} {len(pairs)} pairs")
            continue
        real = conditional_entropy(pairs)
        values = np.array([conditional_entropy(one[name]) for one in nulls if len(one[name]) >= 2])
        print(f"    {name:26s} {len(pairs):4d} pairs: {real:.3f} {against(real, values)}; {commonest(pairs, nulls, name)}")
    beyond_first_sign(features["beyond"], draws, rng)
    steps = collections.Counter(features["step"])
    if steps:
        n = sum(steps.values())
        small = sum(c for s, c in steps.items() if min(s, wr.FAMILY - s) <= 2)
        quarters = sum(c for s, c in steps.items() if s in (17, 34, 51))
        null_small = np.mean([sum(1 for s in one["step"] if min(s, wr.FAMILY - s) <= 2) / max(1, len(one["step"])) for one in nulls])
        null_quarters = np.mean([sum(1 for s in one["step"] if s in (17, 34, 51)) / max(1, len(one["step"])) for one in nulls])
        print(
            f"  the step (turn of n minus the last turn of n-1, mod 68) over {n} pairs: within 2 places {small} ({small / n:.3f}; null {null_small:.3f}), a quarter, half, three quarters {quarters} ({quarters / n:.3f}; null {null_quarters:.3f}); the commonest "
            + ", ".join(f"{s} {c}" for s, c in steps.most_common(8))
        )
        values = np.array([entropy(collections.Counter(one["step"])) for one in nulls if one["step"]])
        print(f"    H(step) {entropy(steps):.3f} {against(entropy(steps), values)}")


FEATURES = ("last sign of n-1", "seam class of n-1", "first sign of n", "last turn of n-1", "place in the line", "length of n-1")


def against(real: float, values: np.ndarray) -> str:
    """An entropy against its null: the null's mean and sd, the bits gained, z."""
    gain = values.mean() - real
    z = gain / values.std() if values.std() > 0 else math.inf if gain > 0 else 0.0
    return f"against {values.mean():.3f} sd {values.std():.3f}: {gain:+.3f} bits, z {z:+.1f}"


def beyond_first_sign(rows: list[tuple[str, str, Aim]], draws: int, rng: random.Random) -> None:
    """
    H(turn of n | first sign of n, last sign of n-1) against word n's turn replaced by the turn of another forced
    word of the text with the same first sign: what the word before says of the turn beyond the seam's first sign.
    """
    if len(rows) < 2:
        print(f"    {'beyond the first sign':26s} {len(rows)} pairs")
        return

    pool: dict[str, list[Aim]] = collections.defaultdict(list)
    for _, first, turn in rows:
        pool[first].append(turn)
    real = conditional_entropy([((last, first), turn) for last, first, turn in rows])
    values = np.array([conditional_entropy([((last, first), rng.choice(pool[first])) for last, first, _ in rows]) for _ in range(draws)])
    print(
        f"    {'last sign, beyond first':26s} {len(rows):4d} pairs: H(turn | first sign of n, last sign of n-1) {real:.3f} {against(real, values)} (null: the turn of another word with the same first sign)"
    )


def feature_rows(lines: list[list[Word]], roles: tuple[int, ...], strict: bool) -> dict[str, list]:
    """Per feature the (value, turn of n) pairs over the forced turns, the turns, the steps, the rows beyond the first sign."""
    out: dict[str, list] = {name: [] for name in FEATURES} | {"turn": [], "step": [], "beyond": []}
    for line in lines:
        for k, word in enumerate(line):
            turn = word.turn(roles, strict=strict)
            if turn is None:
                continue
            first = first_sign(word.shown[0][0].letters)
            out["turn"].append(turn)
            out["first sign of n"].append((first, turn))
            out["place in the line"].append(("first" if k == 0 else "last" if k == len(line) - 1 else "middle", turn))
            if k == 0:
                continue
            before = line[k - 1]
            last = before.form[-1:]
            out["last sign of n-1"].append((last, turn))
            out["beyond"].append((last, first, turn))
            out["seam class of n-1"].append((SEAM_ENDS.get(last, "other"), turn))
            length = bz.length_in_units(before.form)
            out["length of n-1"].append((next(f"{a}-{b}" for a, b in LENGTHS if a <= length <= b), turn))
            previous = before.turn(roles, last=True, strict=strict)
            if previous is not None:
                out["last turn of n-1"].append((previous, turn))
                out["step"].append((turn.delta - previous.delta) % wr.FAMILY)
    return out


def first_sign(letters: str) -> str:
    return letters[:2] if letters.startswith(("ch", "sh")) else letters[:1]


def entropy(counts: collections.Counter) -> float:
    n = sum(counts.values())
    return -sum(c / n * math.log2(c / n) for c in counts.values() if c)


def conditional_entropy(pairs: list[tuple]) -> float:
    by: dict = collections.defaultdict(collections.Counter)
    for value, turn in pairs:
        by[value][turn] += 1
    n = len(pairs)
    return sum(sum(c.values()) / n * entropy(c) for c in by.values())


def commonest(pairs: list[tuple], nulls: list[dict], name: str) -> str:
    """The value of the feature seen most, and the turn after it most often, with its share in the null."""
    values = collections.Counter(value for value, _ in pairs)
    value, n = values.most_common(1)[0]
    turns_ = collections.Counter(turn for v, turn in pairs if v == value)
    turn, m = turns_.most_common(1)[0]
    shares = [sum(1 for v, t in one[name] if v == value and t == turn) / max(1, sum(1 for v, _ in one[name] if v == value)) for one in nulls]
    shown = value.describe() if isinstance(value, Aim) else repr(value)
    return f"after {shown} the turn is {turn.describe()} in {m} of {n} (null {np.mean(shares):.2f})"


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
