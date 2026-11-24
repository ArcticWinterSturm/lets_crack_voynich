"""
The column of f66r as a record of CHANGES with a carried state of the wheel of f57v: a special sign picks a disc,
the ordinary signs after it set the beak of that disc on that sign of the row, the other discs keep their beaks
from earlier lines (across lines and, on one axis, paragraphs).

Family    every member is a choice on each axis; none is decided here:
            assignment  order | height (column_common)
            layout      12|3|4 (discs 3, 4 turn) | 1|2|34 (discs 1, 34) | 1|2|3|4 (discs 1, 3, 4); the row stands
            selectors   x | x 169 172 195
            semantics   next (a selector moves to the next disc) | fixed (each selector names one disc; every map)
            start       the disc active at the start
            copy        absolute, the beak onto a copy of the sign: first (the first copy in the row) | nearest
                        (smallest turn) | clockwise (next copy clockwise) | half (nearest copy in the half the last f
                        or p named: f q1-2, p q3-4); or RELATIVE (H2): rel_cw | rel_ccw, the beak moves from its
                        place by k places of the row, k the place of the sign in the row (o 1 ... 172 17, f/p 9),
                        clockwise or back (from the drawn position: from place 0)
            o rule      an o without text: reset_all | none | reset_active | ordinary (an o like any other)
            paragraph   carry | reset (all beaks back to the drawn position at a new paragraph)
            row         the row (ring 2) is an output ring too | not (his "vstupni abeceda ... nikdy se nebere")
          A sign off the row (sh, air, 195 when not a selector) changes nothing.
To hand   for a line, the items on the rays of the beaks of every turning disc (column_common.ray_items: on every
          output ring the item a glyph at the ray belongs to, both items around a gap), and every piece of the
          envelope index inside them; --window: also at the middles of the places of the row +-1, +-2, +-4 around
          the place the beak points at, or its whole quarter (one window per run).
Subsets   the measure over all 32 lines, over the lines that do not open a paragraph, and over the five first lines
          only (H3: the first line of a paragraph as a class of its own); each against its own null.
Measure   a word "goes" when it decomposes wholly into pieces to hand, any variant. First version (the words that
          go, summed over the lines) failed the control: it rewards a large set to hand, not its match to the line
          (a text planted from a shuffled column scored near the planted one). The measure is therefore own minus
          others: the words of each line that go from its own state, minus the mean over the 31 other lines' states
          of the same member (column_sum); summed over lines. (The share of letters covered, a second measure of the
          first run, is left out: it decided nothing and cost half the time.)
Nulls     (1) the same family with the 34 signs of the column shuffled over its positions (the best member of the
          family on each shuffle against the best on the true column: the family is searched in both); (2) the
          state not carried: every line starts from the drawn position and only its own signs act.
Control   a planted text: the lines keep the number and length (letters) of his words; a word is made of pieces
          to hand under one member with the true column (share f), or of pieces from anywhere on rings 1, 3, 4.
          The search must find the member (or one with the same states) on top, above the shuffled column; a
          text planted with a shuffled column must not beat the null.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/column_state.py [--window ray|1|2|4|quarter] [--plant-copies nearest,rel_cw] [--shuffles N] [--plant-shuffles N] [--plant-shares 1.0,0.5,0.3]
"""

from __future__ import annotations

import time
import random
import argparse
import dataclasses
import functools
import itertools
import statistics
from dataclasses import dataclass

import column_common as common
from box import report
from box.wheel import envelope
from box.wheel.thread import signed
from box.wheel.thread import row_place

COPIES = ("first", "nearest", "clockwise", "half", "rel_cw", "rel_ccw")
O_RULES = ("reset_all", "none", "reset_active", "ordinary")
PARAGRAPHS = ("carry", "reset")
SELECTORS = {"x": ("x",), "x169172195": common.SPECIAL}
NO_TEXT = tuple(order - 1 for order in common.NO_TEXT_O)
TEXTS: dict[str, tuple] = {}
LINE_MASKS: dict[str, tuple] = {}
LINE_SLOTS: dict[str, tuple] = {}
SPAN = 32
SLOT = 1024
SLOT_MASK = (1 << SLOT) - 1
PROGRESS: report.Progress | None = None
WINDOW = "ray"
STONE = 4
FIRST_LINES = frozenset(
    line for line in range(common.LINES) if line == 0 or common.paragraph_of()[line] != common.paragraph_of()[line - 1]
)
SUBSET_LINES = {
    "all": tuple(range(common.LINES)),
    "not first": tuple(line for line in range(common.LINES) if line not in FIRST_LINES),
    "first only": tuple(sorted(FIRST_LINES)),
}
SUBSETS = tuple(SUBSET_LINES)
PLANTED = {
    "assignment": "order",
    "layout": "12|3|4",
    "selectors": "x169172195",
    "semantics": "next",
    "mapping": (),
    "start": 0,
    "copy": "nearest",
    "o_rule": "none",
    "paragraph": "carry",
    "row": False,
}


@dataclass(frozen=True, slots=True)
class Member:
    assignment: str
    layout: str
    selectors: str
    semantics: str
    mapping: tuple[int, ...]
    start: int
    copy: str
    o_rule: str
    paragraph: str
    row: bool

    def name(self) -> str:
        mapping = "" if self.semantics == "next" else "=" + "".join(str(d) for d in self.mapping)
        return f"{self.assignment} {self.layout} sel={self.selectors}/{self.semantics}{mapping} start={self.start} copy={self.copy} o={self.o_rule} par={self.paragraph} row={'out' if self.row else 'in-only'}"


@dataclass(frozen=True, slots=True)
class LineState:
    places: tuple[int | None, ...]
    set_at: tuple[int, ...]
    active: int


def main() -> None:
    global WINDOW, PROGRESS
    parser = argparse.ArgumentParser()
    parser.add_argument("--shuffles", type=int, default=20, help="shuffled columns for the manuscript")
    parser.add_argument("--plant-shuffles", type=int, default=5, help="shuffled columns for each planted text")
    parser.add_argument("--plant-shares", default="1.0,0.5,0.3", help="shares of planted words from pieces to hand")
    parser.add_argument("--plant-copies", default="nearest", help="copy rules of the planted members, comma separated")
    parser.add_argument("--window", default="ray", choices=common.WINDOWS, help="what is to hand around a beak")
    args = parser.parse_args()
    WINDOW = args.window
    shares = [float(x) for x in args.plant_shares.split(",")]
    plant_copies = args.plant_copies.split(",")
    columns = (
        len(shares) * len(plant_copies) * (1 + args.plant_shuffles)
        + (1 + args.plant_shuffles)
        + (1 + args.shuffles)
        + 1
    )
    PROGRESS = report.Progress(report.job_name(), total=columns, part="column", unit="column")
    print(
        f"his reading of f66r: {common.lines()[0][0].source.name} sha256 {common.lines()[0][0].source.sha256[:12]}; beak tips r1 r3 r4: {[round(common.thread.beak_tip(r), 2) for r in (1, 3, 4)]}; ray of 12|3|4 at (63, 16): {common.show_items(common.ray_items('12|3|4', (63, 16)))}"
    )

    started = time.time()
    members = family()
    print(
        f"family: {len(members)} members; to hand: {WINDOW}; subsets of lines: {', '.join(SUBSETS)} (first lines of paragraphs: {sorted(FIRST_LINES)})"
    )
    text = register("manuscript", manuscript_text())
    rng = random.Random(1124)
    true_column = tuple(sign.text for sign in common.column_signs())
    shuffles = [tuple(rng.sample(true_column, len(true_column))) for _ in range(args.shuffles)]

    print(
        "\n######## CONTROL: planted text (prediction before the run: the planted member, or one with the same states, on top; true column above every shuffle; the text planted from a shuffled column under the null)"
    )
    planted_member = Member(**{**PLANTED, "copy": plant_copies[0]})
    for copy in plant_copies:
        member = Member(**{**PLANTED, "copy": copy})
        print(f"planted member: {member.name()}")
        for share in shares:
            planted = register(
                f"plant {copy} {share}", plant(member, true_column, text, share, random.Random(int(share * 100)))
            )
            report_search(
                f"plant {copy} f={share}", planted, members, true_column, shuffles[: args.plant_shuffles], member
            )
    planted = register("plant shuffled", plant(planted_member, shuffles[0], text, 1.0, random.Random(7)))
    report_search(
        "plant f=1.0 from a SHUFFLED column, searched with the true column",
        planted,
        members,
        true_column,
        shuffles[1 : args.plant_shuffles + 1],
        None,
    )
    print(f"[{time.time() - started:.0f} s]")

    print("\n######## MANUSCRIPT (his reading of f66r)")
    best = report_search("manuscript", text, members, true_column, shuffles, None)
    print(f"[{time.time() - started:.0f} s]")

    print("\n######## NOT CARRIED (every line from the drawn position, its own signs only), true column, all lines")
    PROGRESS.advance(1, "not carried")
    flat = sorted(
        ((score(m, true_column, text, carried=False)[0], m) for m in members),
        key=lambda pair: (-pair[0][0], -pair[0][1]),
    )
    print(f"best: {flat[0][0][0]:+.1f} words ({flat[0][0][1]} from own states)  {flat[0][1].name()}")
    print(f"median member: {statistics.median(s[0] for s, _ in flat):+.1f} words")

    print(
        f"\n######## TOUCHSTONE f66r.54 ({len(TEXTS[text][STONE])} words; needs qokar of ring 1 and oteeody of ring 4 over the fourth quarter)"
    )
    stone = sorted(
        ((line_score(text, STONE, line_keys(m, true_column)[STONE]), m) for m in members), key=lambda pair: -pair[0]
    )
    print(
        f"most words of f66r.54 from its own state over the family: {stone[0][0]}; members at that: {sum(s == stone[0][0] for s, _ in stone)}; e.g. {stone[0][1].name()}"
    )
    for member in best[:1]:
        print(
            f"best member (all lines) writes {line_score(text, STONE, line_keys(member, true_column)[STONE])} words of f66r.54"
        )

    print("\n######## STATES on his lines, best member and the planted one")
    for member in best[:1]:
        show_states(member, true_column, text)
    show_states(planted_member, true_column, text)
    print(f"[{time.time() - started:.0f} s]")
    PROGRESS.finish()


def register(name: str, text: tuple) -> str:
    """
    Keep a text under a name with its spans as bits: every span (start, end) of a variant of a word is bit
    start * SPAN + end of that variant's slot (SLOT bits each, variants of a line one after another), and per line
    each item of the wheel has one integer, the OR of the bits of the spans whose piece stands in that item.
    """
    index = envelope.index()
    line_masks, line_slots = [], []
    for line in text:
        by_item: dict[tuple[int, int], int] = {}
        words, slot = [], 0
        for variants in line:
            found = []
            for letters, edges in variants:
                if len(letters) * SPAN + len(letters) >= SLOT:
                    raise ValueError(f"{envelope.render(letters)}: too long for a slot of {SLOT} bits")
                bits = []
                for start, ends in enumerate(edges):
                    row = []
                    for end in ends:
                        bit = start * SPAN + end
                        row.append((end, bit))
                        for location in index.locations(letters[start:end]):
                            key = (location.ring, location.place)
                            by_item[key] = by_item.get(key, 0) | 1 << (slot * SLOT + bit)
                    bits.append(tuple(row))
                found.append((slot, len(letters), tuple(bits)))
                slot += 1
            words.append(tuple(found))
        line_masks.append(by_item)
        line_slots.append(tuple(words))
    TEXTS[name] = text
    LINE_MASKS[name] = tuple(line_masks)
    LINE_SLOTS[name] = tuple(line_slots)
    return name


def family() -> list[Member]:
    out = []
    for assignment, (layout, discs), selectors, copy, o_rule, paragraph, row in itertools.product(
        ("order", "height"), common.LAYOUTS.items(), SELECTORS, COPIES, O_RULES, PARAGRAPHS, (False, True)
    ):
        count = len(discs)
        maps = [("next", ())] + [
            ("fixed", m) for m in itertools.product(range(count), repeat=len(SELECTORS[selectors]))
        ]
        for (semantics, mapping), start in itertools.product(maps, range(count)):
            out.append(Member(assignment, layout, selectors, semantics, mapping, start, copy, o_rule, paragraph, row))
    return out


def report_search(
    title: str,
    text: str,
    members: list[Member],
    column: tuple[str, ...],
    shuffles: list[tuple[str, ...]],
    planted: Member | None,
) -> list[Member]:
    """The best members on the true column per subset of lines against the best of the family on each shuffle."""
    found = [(score(m, column, text), m) for m in members]
    PROGRESS.advance(1, title)
    nulls = []
    for shuffled in shuffles:
        nulls.append([score(m, shuffled, text) for m in members])
        PROGRESS.advance(1, f"{title}, shuffle")
    print(f"\n-- {title}")
    tied_all: list[Member] = []
    for k, subset in enumerate(SUBSETS):
        scored = sorted(((s[k], m) for s, m in found), key=lambda pair: (-pair[0][0], -pair[0][1]))
        top = scored[0][0]
        tied = [m for s, m in scored if s == top]
        null_best = [max(s[k] for s in null) for null in nulls]
        beaten = sum(n >= top for n in null_best)
        print(
            f"   [{subset}] best own-minus-others {top[0]:+.1f} words ({top[1]} words from own states); tied at the top: {len(tied)}; median member {statistics.median(s[0] for s, _ in scored):+.1f}"
        )
        for s, m in scored[:2]:
            print(f"      {s[0]:+6.1f} {s[1]:>4}  {m.name()}")
        print(
            f"      best of family on {len(shuffles)} shuffled columns: median {statistics.median(n[0] for n in null_best):+.1f}, range {min(null_best)[0]:+.1f} to {max(null_best)[0]:+.1f}; shuffles >= true best: {beaten} (p {(1 + beaten) / (1 + len(shuffles)):.3f})"
        )
        if k == 0:
            tied_all = tied
            if planted is not None:
                mine = score(planted, column, text)[0]
                rank = 1 + sum(s > mine for s, _ in scored)
                same = [
                    m
                    for s, m in scored
                    if s == top and m.row == planted.row and states(core(m), column) == states(core(planted), column)
                ]
                print(
                    f"      planted member scores {mine[0]:+.1f}, rank {rank}; top members with the planted states: {len(same)} of {len(tied)}"
                )
    return tied_all


def core(member: Member) -> Member:
    """The member without the axis of the row as output: its states are the same for both."""
    return dataclasses.replace(member, row=False)


@functools.lru_cache(maxsize=1024)
def states(member: Member, column: tuple[str, ...], carried: bool = True) -> tuple[LineState, ...]:
    """The state of the wheel for each line 1..32 (see the module)."""
    discs = common.LAYOUTS[member.layout]
    count = len(discs)
    selectors = SELECTORS[member.selectors]
    paragraphs = common.paragraph_of()
    events = common.events(member.assignment)
    targets = target_lines(member.assignment)

    places: list[int | None] = [None] * count
    set_at = [0] * count
    active, half = member.start, None
    current_paragraph, current_target = None, None
    out: dict[int, LineState] = {}
    for (kind, value), target in zip(events, targets, strict=True):
        if (
            member.paragraph == "reset"
            and paragraphs[target - 1] != current_paragraph
            and current_paragraph is not None
        ):
            places, set_at, active, half = [None] * count, [target] * count, member.start, None
        if not carried and target != current_target:
            places, set_at, active, half = [None] * count, [target] * count, member.start, None
        current_paragraph, current_target = paragraphs[target - 1], target

        if kind == "line":
            out[value] = LineState(tuple(places), tuple(set_at), active)
            continue

        sign = column[value]
        if value in NO_TEXT and sign == "o" and member.o_rule != "ordinary":
            if member.o_rule == "reset_all":
                places, set_at, active, half = [None] * count, [target] * count, member.start, None
            elif member.o_rule == "reset_active":
                places[active], set_at[active] = None, target
            continue
        if sign in selectors:
            active = (active + 1) % count if member.semantics == "next" else member.mapping[selectors.index(sign)]
            continue
        candidates = common.copies(sign)
        if not candidates:
            continue
        if member.copy.startswith("rel"):
            step = candidates[0] % 17 + 1
            now = 0 if places[active] is None else places[active]
            places[active] = (now + (step if member.copy == "rel_cw" else -step)) % 68
            set_at[active] = target
            continue
        if member.copy == "half" and half is not None:
            candidates = tuple(c for c in candidates if (c < 34) == (half == "f")) or candidates
        if sign in ("f", "p"):
            half = sign
        places[active] = choose(member.copy, candidates, places[active], discs[active])
        set_at[active] = target
    return tuple(out[line] for line in range(1, common.LINES + 1))


@functools.cache
def target_lines(assignment: str) -> tuple[int, ...]:
    """For every event, the line it leads to (a line event: itself)."""
    events = common.events(assignment)
    out, upcoming = [0] * len(events), None
    for at in range(len(events) - 1, -1, -1):
        kind, value = events[at]
        if kind == "line":
            upcoming = value
        out[at] = upcoming if upcoming is not None else common.LINES
    return tuple(out)


@functools.cache
def choose(rule: str, candidates: tuple[int, ...], current: int | None, disc: tuple[int, ...]) -> int:
    if rule == "first":
        return min(candidates)
    now = 0.0 if current is None else common.turn(current, disc)
    if rule == "clockwise":
        return min(candidates, key=lambda c: ((common.turn(c, disc) - now) % 360, c))
    return min(candidates, key=lambda c: (abs(signed(common.turn(c, disc) - now)), c))


def score(
    member: Member, column: tuple[str, ...], text: str, carried: bool = True
) -> tuple[tuple[float, float, int], ...]:
    """
    Per subset of lines (SUBSETS): (own minus others in words, words from own state):
    how many more words the lines of the subset compose from their own pieces to hand than, on average, from the
    pieces to hand of the other 31 lines of the same member. The sizes of the sets to hand cancel.
    """
    return specific(text, line_keys(member, column, carried))


def line_keys(member: Member, column: tuple[str, ...], carried: bool = True) -> tuple[frozenset, ...]:
    rings = (1, 2, 3, 4) if member.row else common.OUTPUT_RINGS
    return tuple(items(member.layout, state.places, rings) for state in states(core(member), column, carried))


@functools.lru_cache(maxsize=200000)
def specific(text: str, keys: tuple[frozenset, ...]) -> tuple[tuple[float, int], ...]:
    own = [line_score(text, line, key) for line, key in enumerate(keys)]
    out = []
    for subset in SUBSETS:
        lines = SUBSET_LINES[subset]
        own_words = sum(own[line] for line in lines)
        other_words = sum(column_sum(text, key, subset) for key in keys) - own_words
        out.append((own_words - other_words / (len(keys) - 1), own_words))
    return tuple(out)


@functools.cache
def column_sum(text: str, key: frozenset, subset: str) -> int:
    """One set to hand applied to every line of a subset: the words that go, summed over those lines."""
    return sum(line_score(text, line, key) for line in SUBSET_LINES[subset])


@functools.cache
def items(layout: str, places: tuple[int | None, ...], rings: tuple[int, ...]) -> frozenset[tuple[int, int]]:
    return common.ray_items(layout, places, rings, WINDOW)


@functools.cache
def available(keys: frozenset[tuple[int, int]]) -> frozenset[tuple[str, ...]]:
    pieces = common.item_pieces()
    return frozenset(piece for key in keys for piece in pieces.get(key, ()))


@functools.cache
def line_score(text: str, line: int, keys: frozenset[tuple[int, int]]) -> int:
    """The words of a line that decompose wholly into pieces of the items to hand (bit masks of spans, see register)."""
    by_item = LINE_MASKS[text][line]
    mask = 0
    for key in keys:
        mask |= by_item.get(key, 0)
    if not mask:
        return 0
    count = 0
    for word in LINE_SLOTS[text][line]:
        for slot, size, edges in word:
            part = mask >> (slot * SLOT) & SLOT_MASK
            if part and reaches(size, edges, part):
                count += 1
                break
    return count


def reaches(size: int, edges: tuple[tuple[tuple[int, int], ...], ...], mask: int) -> bool:
    reach = 1
    for start in range(size):
        if reach >> start & 1:
            for end, bit in edges[start]:
                if mask >> bit & 1:
                    reach |= 1 << end
    return bool(reach >> size & 1)


def composable(letters: tuple[str, ...], edges: tuple[tuple[int, ...], ...], pieces: frozenset) -> bool:
    reach = [False] * (len(letters) + 1)
    reach[0] = True
    for start in range(len(letters)):
        if reach[start]:
            for end in edges[start]:
                if letters[start:end] in pieces:
                    reach[end] = True
    return reach[-1]


@functools.cache
def manuscript_text() -> tuple:
    """His 32 lines: per word its variants as (letters, lattice) from the envelope."""
    return tuple(
        tuple(tuple((variant.letters, variant.edges) for variant in env.variants) for env in line)
        for line in common.envelopes()
    )


def plant(member: Member, column: tuple[str, ...], text: str, share: float, rng: random.Random) -> tuple:
    """A text with his line and word lengths, a share of the words from pieces to hand under the member (see the module)."""
    index = envelope.index()
    anywhere = sorted(
        {piece for key, found in common.item_pieces().items() if key[0] in common.OUTPUT_RINGS for piece in found}
    )
    rings = (1, 2, 3, 4) if member.row else common.OUTPUT_RINGS
    out = []
    for line, state in enumerate(states(member, column)):
        hand = sorted(available(items(member.layout, state.places, rings)))
        words = []
        for variants in TEXTS[text][line]:
            size = len(variants[0][0])
            letters = spell(hand if rng.random() < share else anywhere, size, rng)
            words.append(((letters, envelope.lattice(letters, index)),))
        out.append(tuple(words))
    return tuple(out)


def spell(pieces: list[tuple[str, ...]], size: int, rng: random.Random) -> tuple[str, ...]:
    letters: tuple[str, ...] = ()
    while len(letters) < size:
        fitting = [p for p in pieces if len(p) <= size - len(letters)]
        letters += rng.choice(fitting)
    return letters


def show_states(member: Member, column: tuple[str, ...], text: str) -> None:
    print(f"\n-- {member.name()}")
    discs = common.LAYOUTS[member.layout]
    rings = (1, 2, 3, 4) if member.row else common.OUTPUT_RINGS
    signs = common.signs_of_line(member.assignment)
    for line, state in enumerate(states(member, column), start=1):
        keys = items(member.layout, state.places, rings)
        pieces = available(keys)
        written = [
            envelope.render(v[0][0]) for v in TEXTS[text][line - 1] if any(composable(l, e, pieces) for l, e in v)
        ]
        beaks = ", ".join(
            f"disc {'+'.join(map(str, disc))}{'*' if k == state.active else ''} on {'drawn' if place is None else row_place(place)}"
            + (f" (since line {state.set_at[k]})" if state.set_at[k] and state.set_at[k] != line else "")
            for k, (disc, place) in enumerate(zip(discs, state.places))
        )
        sign = ",".join(s.text for s in signs[line]) or "-"
        print(f"{line:>3} [{sign:<8}] {beaks} | to hand: {common.show_items(keys)} | words: {' '.join(written) or '-'}")


if __name__ == "__main__":
    main()
