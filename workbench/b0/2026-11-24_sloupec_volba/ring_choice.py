"""
Does the sign of the column of f66r (the label of f49v) say WHICH ring of the wheel of f57v is set for its line, by
membership: the ring that is set is a ring that holds the sign as an item? (The family: ring_choice_common.)

Families  geo: the chosen ring is turned so that its sign stands at a reference (zero line, a beak, the same sign of
          the row), and the line is written from the items at that ray (ray, or one place of the row to each side).
          ring: the sign only says where the line takes: every item of the chosen rings is to hand.
          Each family is searched, controlled and judged on its own (--family).
Measure   a word goes when it decomposes wholly into pieces of the items to hand (the envelope, any variant). Own
          minus others: the words of each line that go from its own state, minus the mean over the states of the
          other lines of the same member, summed over the lines; the best member of the family. The sizes of the
          sets to hand cancel (the plain count of words that go rewards a large set: column_state, 24 Nov 2026).
Nulls     both with the freedom of the family, the best member searched in each draw by the same code:
          (1) the signs of the column permuted over its positions; (2) the wheel dealt matched
          (box.wheel.dealt_items; family ring: matched across rings 1, 3, 4, because dealt within a ring every ring
          keeps its items and the family ring cannot tell the wheels apart). p = share of draws >= the true best;
          p max = the larger of the two.
Control   planted texts in the shape of the page (the number of words of each line and their lengths in letters,
          no filler, no slips): a share SHARE of the words spelled from pieces to hand under a planted member with
          the true column and the drawn wheel, the rest from pieces anywhere on rings 1, 3, 4. Two planted members
          per family. Registered: the planted member among the five best values of the family (rank <= 5) in at least 0.8 of
          the texts, p max <= 0.05 in at least 0.8; a text planted from a permuted column p <= 0.05 in at most 0.2.
          If a check fails the manuscript row is not a verdict.
Show      --show: f66r.50 to .55 (or the first six lines of f49v) under two members named before any run (PLAIN)
          and under the best member: the turn of every ring, what is to hand, the words that go and that do not.
Merged    nothing beyond the canon of box.sources; 169 is the row's 169v; 195 is read as 172 (the conversion of
          column_beak; 195 as no sign of the wheel is not run).

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec_volba/ring_choice.py --page f66r|f49v --family geo|ring [--plants N] [--null-draws N] [--dealt N] [--only-plants] [--show]
"""

from __future__ import annotations

import random
import hashlib
import argparse
import functools
import statistics
import dataclasses
import numpy as np
from pathlib import Path
from dataclasses import dataclass

import column_state as state
import column_common as common
import ring_choice_common as choice
from box import report
from box import control
from box.wheel import envelope

SHARE = 0.3
HOLDS = "p max <= 0.05"
PLAIN = {
    "geo": choice.Member("order", "each", "spare_row", "free", "beak3", "nearest", False, "1", False, True),
    "ring": choice.Member("order", "each", "spare_row", "free", "zero", "first", False, "ring", True, True),
}
PLANTED = {
    ("geo", "f66r"): (
        ("plant line", PLAIN["geo"]),
        ("plant block", choice.Member("block", "which_where", "all", "34", "rowsign", "first", True, "1", False, True)),
    ),
    ("geo", "f49v"): (
        ("plant line", PLAIN["geo"]),
        ("plant carried", choice.Member("order", "each", "all", "34", "zero", "first", True, "ray", True, True)),
    ),
    ("ring", "f66r"): (
        ("plant line", PLAIN["ring"]),
        (
            "plant block",
            choice.Member("block", "each", "row_stands", "free", "zero", "first", False, "ring", False, True),
        ),
    ),
    ("ring", "f49v"): (
        ("plant line", PLAIN["ring"]),
        (
            "plant carried",
            choice.Member("order", "each", "row_stands", "free", "zero", "first", True, "ring", False, True),
        ),
    ),
}
PROGRESS: report.Progress | None = None
DEALT: tuple[choice.Wheel, ...] = ()
FAMILY: tuple[choice.Member, ...] = ()
SCORES: dict[str, dict[frozenset, tuple[tuple[int, ...], int]]] = {}
LINES: dict[str, Lines] = {}


@dataclass(frozen=True)
class Page:
    name: str
    text: tuple
    column: tuple[str, ...]
    layout: choice.Layout
    sources: tuple[str, ...]


def main() -> None:
    global PROGRESS, DEALT, FAMILY
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", required=True, choices=("f66r", "f49v"))
    parser.add_argument("--family", required=True, choices=("geo", "ring"))
    parser.add_argument("--plants", type=int, default=10, help="planted texts per planted member")
    parser.add_argument("--null-draws", type=int, default=100, help="permuted columns per row")
    parser.add_argument("--dealt", type=int, default=20, help="dealt wheels (the same for every row)")
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: no manuscript row")
    parser.add_argument("--show", action="store_true", help="the first six lines under the plain and the best member")
    args = parser.parse_args()

    page = load(args.page)
    units = choice.UNITS if page.layout.blocks else ("order",)
    FAMILY = choice.family(units, ("ring",) if args.family == "ring" else choice.GEO_HANDS)
    DEALT = tuple(choice.dealt(seed, pooled=args.family == "ring") for seed in range(args.dealt))
    text = state.register(page.name, page.text)
    if args.show:
        show(page, text, args.family)
        return

    planted = PLANTED[(args.family, page.name)]
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("found", tuple(name for name, _ in planted), "rank <= 5", "at least 0.8"),
            control.Check("over nulls", tuple(name for name, _ in planted), "p max <= 0.05", "at least 0.8"),
            control.Check("permuted", "plant from a permuted column", "p <= 0.05", "at most 0.2"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference=planted[0][0], share=1.0),
        show=("value", "null mean", "null sd", "p", "dealt mean", "p dealt", "p max", "found", "rank"),
        prediction=(
            f"family {args.family} on {page.name}: the planted members are found on top and stand above both nulls in"
            " at least 0.8 of the planted texts, the text planted from a permuted column does not. Manuscript: not"
            " expected to hold; membership names one ring for 169 and p only and narrows for sh, x, e, t, 172, f, r,"
            " while y, o, s, d, l stand on all four rings, so about half of the lines carry no choice at all. For the"
            " family ring the sets to hand are whole rings and the control is expected to be at the edge of its power."
        ),
        changes=(
            "the family, the measure and the planted members fixed after column_state and column_beak (9 and 24 Nov 2026);"
            " after a probe on planted texts only (no manuscript row): the check 'found' loosened from the best value to"
            " rank <= 5 (the planted member came 1st to 3rd of 1408, its neighbours share most of its sets to hand), 195"
            " fixed as 172, and the numbers of draws set from the time of a column"
        ),
    )
    run = control.Control(
        f"column_ring_choice {page.name} {args.family}", rule, measure, seed=1124, script=__file__, streams="row"
    )
    print(f"{page.name}: {len(page.text)} lines, column {' '.join(page.column)}")
    print(
        f"family {args.family}: {len(FAMILY)} members; permuted columns per row {args.null_draws}; dealt wheels {args.dealt} ({'matched across rings 1, 3, 4' if args.family == 'ring' else 'matched within each ring'})"
    )
    print(
        run.header(
            *page.sources,
            f"family module: ring_choice_common.py sha256 {hashlib.sha256(Path(choice.__file__).read_bytes()).hexdigest()}",
        )
    )

    rows = len(planted) * args.plants + max(2, args.plants // 2) + (0 if args.only_plants else 1)
    PROGRESS = report.Progress(
        report.job_name(), total=rows * (1 + args.null_draws + args.dealt), part="row", unit="column"
    )
    for name, member in planted:
        print(f"{name}: {member.name()}")
        target = hands(choice.drawn(), member, page.column, page.layout)
        for k in range(args.plants):
            made = state.register(f"{name} {k}", plant(page, member, page.column, run.stream(name, k)))
            row = run.candidate(name, f"{name} {k}", (made, page, args.null_draws, target))
            print(f"  {name} {k}: {brief(row.values)}", flush=True)
    for k in range(max(2, args.plants // 2)):
        permuted = tuple(run.stream("permuted column", k).sample(page.column, len(page.column)))
        made = state.register(
            f"permuted plant {k}", plant(page, planted[0][1], permuted, run.stream("permuted plant", k))
        )
        row = run.candidate("plant from a permuted column", f"permuted {k}", (made, page, args.null_draws, None))
        print(f"  plant from a permuted column {k}: {brief(row.values)}", flush=True)
    if not args.only_plants:
        row = run.manuscript(page.name, (text, page, args.null_draws, None))
        print(f"  {page.name}: {brief(row.values)}")
        best, top = search(text, choice.drawn(), page.column, page.layout)
        print(f"best on {page.name}: {best:+.2f}, {len(top)} members at the top")
        for member in top[:5]:
            print(f"    {member.name()}")
    print(run.report())
    PROGRESS.finish()


def measure(data, rng: random.Random) -> dict:
    """The best member on the true column and the drawn wheel against the best on permuted columns and on dealt wheels."""
    text, page, draws, target = data
    best, _ = search(text, choice.drawn(), page.column, page.layout)
    PROGRESS.advance(1, text)
    null = []
    for _ in range(draws):
        null.append(search(text, choice.drawn(), tuple(rng.sample(page.column, len(page.column))), page.layout)[0])
        PROGRESS.advance(1, f"{text}, permuted")
    dealt = []
    for wheel in DEALT:
        dealt.append(search(text, wheel, page.column, page.layout)[0])
        PROGRESS.advance(1, f"{text}, dealt")
    found, rank = float("nan"), float("nan")
    if target is not None:
        mine = specific(text, target)
        found = float(mine == best)
        rank = 1 + sum(
            specific(text, hands(choice.drawn(), member, page.column, page.layout)) > mine for member in FAMILY
        )
    if target is not None or text.startswith("permuted plant"):
        forget(text)
    mean, sd = statistics.fmean(null), statistics.stdev(null)
    p = (1 + sum(x >= best for x in null)) / (1 + len(null))
    p_dealt = (1 + sum(x >= best for x in dealt)) / (1 + len(dealt))
    return {
        "value": best,
        "null mean": mean,
        "null sd": sd,
        "excess": best - mean,
        "p": p,
        "dealt mean": statistics.fmean(dealt),
        "p dealt": p_dealt,
        "p max": max(p, p_dealt),
        "found": found,
        "rank": rank,
    }


def search(
    text: str, wheel: choice.Wheel, column: tuple[str, ...], layout: choice.Layout
) -> tuple[float, list[choice.Member]]:
    found = [hands(wheel, member, column, layout) for member in FAMILY]
    learn(text, {key for keys in found for key in keys})
    scored = [(specific(text, keys), member) for keys, member in zip(found, FAMILY)]
    best = max(value for value, _ in scored)
    return best, [member for value, member in scored if value == best]


def hands(
    wheel: choice.Wheel, member: choice.Member, column: tuple[str, ...], layout: choice.Layout
) -> tuple[frozenset, ...]:
    """The set to hand of every line; the states are shared by the members that differ in hand and row only."""
    if member.carry:
        return tuple(choice.hand(wheel, member, found) for found in line_states(wheel, core_of(member), column, layout))

    out: list[frozenset] = [frozenset()] * layout.lines
    for signs, lines, where in choice.unit_stream(member, column, layout):
        found = unit_hand(wheel, member, signs, where)
        for line in lines:
            out[line - 1] = found
    return tuple(out)


@functools.cache
def core_of(member: choice.Member) -> choice.Member:
    return dataclasses.replace(member, hand="ray", row=False)


@functools.lru_cache(maxsize=1 << 20)
def unit_hand(wheel: choice.Wheel, member: choice.Member, signs: tuple[str, ...], where: tuple[str, ...]) -> frozenset:
    return choice.hand(wheel, member, choice.fresh_state(wheel, core_of(member), signs, where))


@functools.lru_cache(maxsize=2048)
def line_states(
    wheel: choice.Wheel, core: choice.Member, column: tuple[str, ...], layout: choice.Layout
) -> tuple[choice.State, ...]:
    return choice.states(wheel, core, column, layout)


def specific(text: str, keys: tuple[frozenset, ...]) -> float:
    """Own minus others (module), summed over the lines."""
    learn(text, set(keys))
    table = SCORES[text]
    own = total = 0
    for line, key in enumerate(keys):
        by_line, whole = table[key]
        own += by_line[line]
        total += whole
    return own - (total - own) / (len(keys) - 1)


def learn(text: str, keys: set[frozenset]) -> None:
    """Score the sets to hand not met yet against every line of the text, all of them at once (Lines)."""
    table = SCORES.setdefault(text, {})
    new = [key for key in keys if key not in table]
    if not new:
        return
    if text not in LINES:
        LINES[text] = Lines(text)
    counts = LINES[text].words_that_go(new)
    totals = counts.sum(axis=1)
    for key, by_line, whole in zip(new, counts.tolist(), totals.tolist()):
        table[key] = (by_line, whole)


def forget(text: str) -> None:
    """Drop the tables of a text that will not be scored again (a planted text after its row)."""
    SCORES.pop(text, None)
    LINES.pop(text, None)


class Lines:
    """
    A text prepared for scoring many sets to hand at once. Per line every span of every variant of every word is
    an edge (start, end); an item of the wheel gives the edges whose piece stands in it (the bit masks of
    column_state.register, unpacked into one row of bits per item). A word goes from a set when some variant has a
    path of edges, all given by items of the set, from its first letter to its last: the same walk as
    column_state.reaches, done for all sets together.
    """

    def __init__(self, text: str) -> None:
        self.index: dict[tuple[int, int], int] = {}
        self.lines = []
        for by_item, slots in zip(state.LINE_MASKS[text], state.LINE_SLOTS[text], strict=True):
            for item in by_item:
                self.index.setdefault(item, len(self.index))
            words, bits = [], []
            for word in slots:
                variants = []
                for slot, size, edges in word:
                    steps = []
                    for start, ends in enumerate(edges):
                        for end, bit in ends:
                            steps.append((start, end, len(bits)))
                            bits.append(slot * state.SLOT + bit)
                    variants.append((size, steps))
                words.append(variants)
            self.lines.append((by_item, words, bits))
        self.empty = len(self.index)
        self.packed = [self.pack(by_item, bits) for by_item, _, bits in self.lines]

    def pack(self, by_item: dict, bits: list[int]) -> np.ndarray:
        """One row of packed bits per item of the wheel (and an empty last row): the edges of the line it gives."""
        given = np.zeros((self.empty + 1, len(bits)), dtype=bool)
        for item, mask in by_item.items():
            given[self.index[item]] = [mask >> bit & 1 for bit in bits]
        return np.packbits(given, axis=1)

    def words_that_go(self, keys: list[frozenset]) -> np.ndarray:
        """Sets x lines: the number of words of the line that go from the set."""
        width = max(len(key) for key in keys)
        rows = np.full((len(keys), max(width, 1)), self.empty, dtype=np.int64)
        for k, key in enumerate(keys):
            found = [self.index[item] for item in key if item in self.index]
            rows[k, : len(found)] = found
        out = np.zeros((len(keys), len(self.lines)), dtype=np.int64)
        for line, ((_, words, bits), packed) in enumerate(zip(self.lines, self.packed, strict=True)):
            given = np.unpackbits(np.bitwise_or.reduce(packed[rows], axis=1), axis=1, count=len(bits)).astype(bool)
            for variants in words:
                goes_now = np.zeros(len(keys), dtype=bool)
                for size, steps in variants:
                    reach = np.zeros((size + 1, len(keys)), dtype=bool)
                    reach[0] = True
                    for start, end, edge in steps:
                        reach[end] |= reach[start] & given[:, edge]
                    goes_now |= reach[size]
                out[:, line] += goes_now
        return out


def goes(text: str, line: int, key: frozenset) -> list[bool]:
    """Per word of a line: does it decompose wholly into pieces of the items to hand (the bit masks of column_state.register)."""
    by_item = state.LINE_MASKS[text][line]
    mask = 0
    for item in key:
        mask |= by_item.get(item, 0)
    out = []
    for word in state.LINE_SLOTS[text][line]:
        out.append(
            any(state.reaches(size, edges, mask >> (slot * state.SLOT) & state.SLOT_MASK) for slot, size, edges in word)
        )
    return out


def plant(page: Page, member: choice.Member, column: tuple[str, ...], rng: random.Random) -> tuple:
    """The shape of the page, a share of the words from pieces to hand of the member under `column` (module)."""
    index = envelope.index()
    pieces = common.item_pieces()
    anywhere = sorted({piece for key, found in pieces.items() if key[0] in common.OUTPUT_RINGS for piece in found})
    out = []
    for line, key in enumerate(hands(choice.drawn(), member, column, page.layout)):
        hand = sorted({piece for item in key for piece in pieces.get(item, ())})
        words = []
        for variants in page.text[line]:
            source = hand if hand and rng.random() < SHARE else anywhere
            letters = state.spell(source, len(variants[0][0]), rng)
            words.append(((letters, envelope.lattice(letters, index)),))
        out.append(tuple(words))
    return tuple(out)


def show(page: Page, text: str, family: str) -> None:
    """The first six lines under the member named before any run and under the best members of the family."""
    wheel = choice.drawn()
    best, top = search(text, wheel, page.column, page.layout)
    print(
        f"{page.name}, family {family}: best own-minus-others {best:+.2f}, {len(top)} members at the top; the plain member scores {specific(text, hands(wheel, PLAIN[family], page.column, page.layout)):+.2f}"
    )
    for title, member in (("PLAIN (named before any run)", PLAIN[family]), ("BEST of the family", top[0])):
        print(f"\n######## {title}: {member.name()}")
        found = choice.states(wheel, core_of(member), page.column, page.layout)
        keys = hands(wheel, member, page.column, page.layout)
        signs = line_signs(member, page)
        total = 0
        for line in range(len(page.text)):
            flags = goes(text, line, keys[line])
            total += sum(flags)
            if line >= 6:
                continue
            words = [envelope.render(variants[0][0]) for variants in page.text[line]]
            turns = " ".join(
                f"r{ring} {choice.thread.signed(turn):+.1f}"
                for ring, turn in zip(choice.RINGS, found[line].turns)
                if turn
            )
            print(
                f"\n{locus(page, line)} sign {signs[line]}: rings chosen {''.join(map(str, found[line].chosen)) or '-'}; turned: {turns or 'nothing (drawn)'}; rays at {', '.join(f'{ray:.1f}' for ray in found[line].rays)}"
            )
            print(f"   to hand ({len(keys[line])} items): {shown(keys[line])}")
            print(
                f"   goes ({sum(flags)} of {len(flags)}): {' '.join(word for word, flag in zip(words, flags) if flag) or '-'}"
            )
            print(f"   does not: {' '.join(word for word, flag in zip(words, flags) if not flag) or '-'}")
        print(
            f"\nall {len(page.text)} lines: {total} words go from their own state; own minus others {specific(text, keys):+.2f}"
        )


def shown(keys: frozenset) -> str:
    if len(keys) > 40:
        rings = sorted({ring for ring, _ in keys})
        return "every item of ring " + ", ".join(map(str, rings))
    return choice.show(choice.drawn(), keys)


def line_signs(member: choice.Member, page: Page) -> dict[int, str]:
    out = {}
    for signs, lines, _ in choice.unit_stream(member, page.column, page.layout):
        for line in lines:
            out[line - 1] = ",".join(signs) or "-"
    return out


def locus(page: Page, line: int) -> str:
    return f"f66r.{50 + line}" if page.name == "f66r" else f"f49v.{2 * line + 2}"


def load(name: str) -> Page:
    if name == "f66r":
        first = common.lines()[0][0].source
        column = tuple(sign.text for sign in common.column_signs())
        return Page(
            name,
            state.manuscript_text(),
            column,
            choice.f66r_layout(),
            (f"source: {first.name} sha256 {first.sha256[:12]}",),
        )

    import column_f49v

    page = column_f49v.f49v()
    sources = tuple(f"source: {source.name} sha256 {source.sha256[:12]}" for source in page.sources)
    return Page(name, page.text, page.column, choice.f49v_layout(len(page.text)), sources)


def brief(values: dict) -> str:
    return " ".join(
        f"{key}={value:.3g}" if isinstance(value, float) else f"{key}={value}" for key, value in values.items()
    )


if __name__ == "__main__":
    main()
