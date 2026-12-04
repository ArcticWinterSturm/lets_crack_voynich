"""
The words of the two paragraphs of f57r with the sign (a run of `e`, then `d` or `o` + `d`) on the wheel of f57v: at
which settings does ONE thread write a word as the front of an item of one ring + the rest from an item of another
ring (the shape of I290: f66r line 5, `qok` of ring 1 `qokar` up to the thread + `eeody` of ring 4 `oteeody` from
the thread)? A table, not a count; a look with no verdict.

Path      box.wheel.thread, the module that computed I290 under one thread (scripts/analysis/kolo/thread_extract.py):
          thread.compositions over box.wheel.envelope's decompositions, the interval of the thread of every piece
          from box.wheel.cut.where, discs 12|34 (rings 1 and 2, the row, stand; rings 3 and 4 turn together).
Setting   a composition of exactly two pieces from two different rings of 1, 3, 4: the first cut `left` (from the
          start of its item to the thread) or `whole`, the second `right` (from the thread to the end) or `whole`.
          Its thread is said as the places of the row of seventeen it lies over (quarter + sign of the place), its
          turn as the places of the row the beak of the inner disc (the bare `v` of ring 3) points at. A setting
          whose two pieces both lie on the inner disc is free of the turn: it is counted and marked `free`.
Gate      said before the table: when the median number of settings of a word is above GATE in a paragraph, the
          table says nothing and is not built.
Null      beside the gate only: the same count on the wheel dealt by box.wheel.dealt_items (matched: an item lands
          only on the place of an item with as many signs, in its own ring; the items with a mark stay), DRAWS draws,
          each in a process of its own (a process cuts one wheel), one after another. Read from a draw: the median
          number of settings of a word, and the most words of a paragraph that have a setting at one turn of the
          disc. The number of settings hardly moves by construction: a piece of the standing disc and a piece of
          the turning disc come under one thread at some turn wherever their items stand, so it is a property of
          which items the wheel holds; the most words at one turn is what the places of the items decide.
Control   none: nothing is registered and nothing is concluded from a number.
Merged    nothing beyond the canonical reading of box.sources and the envelope's readings of the items.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o ~/voynich_venv/bin/python3 \
    ../workbench/b0/2026-12-04_odstavec_o/wheel_table.py table
"""

from __future__ import annotations

import sys
import json
import argparse
import statistics
import subprocess
import collections
from dataclasses import dataclass

import paragraph_common as common
from box import sources
from box.wheel import cut
from box.wheel import thread
from box.wheel import envelope
from box.wheel import dealt_items

PAGE = "f57r"
RINGS = (1, 3, 4)
GROUPING = "12|34"
GATE = 2
DRAWS = 100
SEAM = (15, 16, 0, 1, 2)
EOD = ("e", "o", "d")
ED = ("e", "d")


def main() -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("table", help="the gate, the table of settings, the items with eod / ed, the seam of the row")
    commands.add_parser("null", help=f"the median number of settings of a word on {DRAWS} dealt wheels")
    one = commands.add_parser("dealt", help="one dealt wheel in this process: a JSON line (the null runs it)")
    one.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()
    {"table": table, "null": null, "dealt": dealt}[args.command](args)


def table(args: argparse.Namespace) -> None:
    page = sources.page(PAGE)
    print(sources.banner(page))
    paragraphs = common.paragraphs_of(page)
    found = [
        [(word, settings_of(word)) for word, mark in paragraph.words if mark is not None] for paragraph in paragraphs
    ]

    print(f"\n== the gate: settings of a word (two pieces of two rings of {RINGS} under one thread, discs {GROUPING})")
    for paragraph, rows in zip(paragraphs, found):
        print(
            f"  paragraph {paragraph.number + 1} ({paragraph.with_o} with o, {paragraph.without} without): {spread([len(s) for _, s in rows])}"
        )
    everything = [len(s) for rows in found for _, s in rows]
    print(f"  both paragraphs: {spread(everything)}")
    over = [
        paragraph.number + 1
        for paragraph, rows in zip(paragraphs, found)
        if statistics.median(len(s) for _, s in rows) > GATE
    ]
    if over:
        print(f"  THE TABLE SAYS NOTHING: the median is above {GATE} in paragraph {over}; nothing more is built")
        return
    print(f"  the median is at most {GATE} in both paragraphs: the table is built")

    for paragraph, rows in zip(paragraphs, found):
        print(f"\n== paragraph {paragraph.number + 1} of {PAGE}: word -> settings, line by line")
        print(
            "   thread = the places of the row under the thread; beak = the places of the row the v of ring 3 points at"
        )
        for word, settings in rows:
            print(f"  {word.locus:8} {word.written:10} {len(settings)} settings")
            for setting in settings:
                print(f"      {setting.text:58} thread {setting.thread_text():22} beak {setting.beak_text()}")

    for paragraph, rows in zip(paragraphs, found):
        print(
            f"\n== paragraph {paragraph.number + 1}: neighbouring words with the sign (a word without a setting breaks the chain)"
        )
        for (first, a), (second, b) in zip(rows, rows[1:]):
            print(f"  {first.locus:8} {first.written:10} -> {second.locus:8} {second.written:10} {between(a, b)}")

    for paragraph, rows in zip(paragraphs, found):
        print(
            f"\n== paragraph {paragraph.number + 1}: the turns of the inner disc at which the most words have a setting"
        )
        for line in held_turns(rows, [other for other in found if other is not rows]):
            print(f"  {line}")

    print(
        "\n== items of the wheel that hold e o d and items that hold e d (no o), the ring, the places of the row above"
    )
    print("   which the item and those signs lie as drawn (rings 3 and 4 turn against the row; ring 1 stands with it)")
    for name, run in (("e o d", EOD), ("e d", ED)):
        for line in items_with(run):
            print(f"  {name:6} {line}")

    print(
        "\n== what lies on rings 1, 3 and 4 over the seam of the row (places e, 172 of a quarter and o, l, d of the next),"
    )
    print(
        "   as drawn: the item cut by a thread through the middle of the place, the sign under the thread in brackets"
    )
    for quarter in range(4):
        for place in SEAM:
            index = (quarter * 17 + place + (17 if place < 15 else 0)) % 68
            print(f"  {thread.row_place(index):9} " + " | ".join(f"r{ring} {crossed(ring, index)}" for ring in RINGS))
        print()


def null(args: argparse.Namespace) -> None:
    drawn = counts_by_paragraph()
    print(
        f"wheel_table null: the median number of settings of a word of {PAGE} with the sign, the drawn wheel and {DRAWS} dealt"
    )
    print("wheels (box.wheel.dealt_items.install_at_source, matched), one process a draw, one after another")
    rows = []
    for seed in range(1, DRAWS + 1):
        done = subprocess.run(
            [sys.executable, __file__, "dealt", "--seed", str(seed)], capture_output=True, text=True, check=True
        )
        rows.append(json.loads(done.stdout.strip().splitlines()[-1]))

    names = [f"paragraph {k + 1}" for k in range(len(drawn))] + ["both paragraphs"]
    for at, name in enumerate(names):
        mine = drawn[at] if at < len(drawn) else [n for counts in drawn for n in counts]
        medians = [
            statistics.median(row["counts"][at] if at < len(drawn) else [n for counts in row["counts"] for n in counts])
            for row in rows
        ]
        written = [
            sum(
                n > 0
                for n in (row["counts"][at] if at < len(drawn) else [n for counts in row["counts"] for n in counts])
            )
            for row in rows
        ]
        print(
            f"  {name:16} drawn wheel: median {statistics.median(mine):g}, words with a setting {sum(n > 0 for n in mine)} of"
            f" {len(mine)}; dealt wheels: median of the medians {statistics.median(medians):g}, from {min(medians):g} to"
            f" {max(medians):g}, draws with the median above {GATE}: {sum(m > GATE for m in medians)}; words with a setting"
            f" median {statistics.median(written):g}, from {min(written)} to {max(written)}"
        )
    for at, most in enumerate(most_by_paragraph()):
        draws = [row["most"][at] for row in rows]
        print(
            f"  paragraph {at + 1}        the most words with a setting at one turn: drawn wheel {most}; dealt wheels median"
            f" {statistics.median(draws):g}, from {min(draws)} to {max(draws)}, draws with at least {most}: {sum(d >= most for d in draws)}"
        )
    moved = collections.Counter(tuple(row["oteeody"]) for row in rows)
    print(
        "  where oteeody stands on the dealt wheels (ring, place: draws): "
        + ", ".join(f"r{ring}:{place} {n}" for (ring, place), n in sorted(moved.items()))
    )


def dealt(args: argparse.Namespace) -> None:
    """Command dealt: the counts of settings per word over one dealt wheel, a JSON line on stdout."""
    dealt_items.install_at_source(args.seed, matched=True)
    where = [(ring, item.place) for ring in RINGS for item in cut.items(ring) if item.text == "oteeody"]
    print(
        json.dumps(
            {"seed": args.seed, "counts": counts_by_paragraph(), "most": most_by_paragraph(), "oteeody": where[0]}
        )
    )


def counts_by_paragraph() -> list[list[int]]:
    return [
        [len(settings_of(word)) for word, mark in paragraph.words if mark is not None]
        for paragraph in common.paragraphs_of(sources.page(PAGE))
    ]


def most_by_paragraph() -> list[int]:
    """Per paragraph the most words with the sign that have a setting at one turn of the inner disc."""
    out = []
    for paragraph in common.paragraphs_of(sources.page(PAGE)):
        sets = [turn_arcs(settings_of(word)) for word, mark in paragraph.words if mark is not None]
        profile = thread.count_profile([arcs for arcs in sets if arcs])
        out.append(max((count for _, _, count in profile), default=0))
    return out


def settings_of(word: sources.manuscript.Word) -> list[Setting]:
    """Every setting of a word (module, Setting), each pair of spots once, in the order of the turn."""
    out: dict[tuple, Setting] = {}
    for variant in envelope.decompose(word, rings=RINGS).variants:
        for composition in thread.compositions(variant, thread.PROTOTYPE_CUTS, rings=RINGS, groupings=(GROUPING,)):
            if composition.size != 2:
                continue

            front, rest = composition.spots
            if front.ring == rest.ring or front.cut == thread.RIGHT or rest.cut == thread.LEFT:
                continue

            standing, _ = composition.discs(GROUPING)
            out[(front.key, rest.key)] = Setting(
                composition.describe(variant.letters), standing, composition.turns(GROUPING)
            )
    return sorted(
        out.values(), key=lambda setting: (setting.turn is True, setting.turn if setting.turn is not True else (0, 0))
    )


def between(first: list[Setting], second: list[Setting]) -> str:
    """How the thread and the disc get from one word to the next: the closest pair of their settings."""
    if not first or not second:
        return "-- (no setting)"

    best = None
    for a in first:
        for b in second:
            if a.turn is True or b.turn is True:
                continue
            disc = thread.meet(a.turn, b.turn) is not None
            steps = min(abs(thread.signed((p - q) * 360 / 68)) * 68 / 360 for p in a.places() for q in b.places())
            rank = (not disc, steps)
            if best is None or rank < best[0]:
                best = (rank, disc, steps, a, b)
    if best is None:
        return "only settings free of the turn"

    _, disc, steps, a, b = best
    moved = "the thread stands" if steps == 0 else f"the thread moves {steps:g} places of the row"
    held = "the disc stands" if disc else "the disc turns"
    return f"{held}, {moved}: {a.text} [{a.thread_text()}] -> {b.text} [{b.thread_text()}]"


def held_turns(rows: list, others: list[list]) -> list[str]:
    """The turn at which the most words of a paragraph have a setting, the words and their threads there, and the words of the other paragraph at that turn."""
    sets = [turn_arcs(settings) for _, settings in rows]
    profile = thread.count_profile([arcs for arcs in sets if arcs])
    if not profile:
        return ["no word has a setting bound to a turn"]

    most = max(count for _, _, count in profile)
    out = []
    for lo, hi, count in profile:
        if count != most:
            continue
        middle = (lo + hi) / 2
        out.append(f"{count} of {len(rows)} words with the beak on {thread.beak(middle)}:")
        for paragraph_rows, name in ((rows, "this paragraph"), *((other, "the other paragraph") for other in others)):
            for word, settings in paragraph_rows:
                here = [s for s in settings if s.turn is not True and thread.holds_at((s.turn,), middle)]
                if here:
                    out.append(
                        f"    {name}: {word.locus:8} {word.written:10} "
                        + "; ".join(f"{s.text} [{s.thread_text()}]" for s in here)
                    )
    return out


def turn_arcs(settings: list[Setting]) -> tuple:
    return thread.merged([setting.turn for setting in settings if setting.turn is not True])


def items_with(run: tuple[str, ...]) -> list[str]:
    out = []
    for ring in (*RINGS, 0, 5):
        for item in cut.items(ring):
            atoms = cut.atoms_of(item, cut.SIGN)
            texts = tuple(atom.text for atom in atoms)
            for at in range(len(texts) - len(run) + 1):
                if texts[at : at + len(run)] != run:
                    continue
                if ring not in RINGS:
                    out.append(f"ring {ring} (centre or outside) {item.text}")
                    continue
                whole = thread.row_names(thread.arc(item.start, item.end))
                signs = thread.row_names(thread.arc(atoms[at].start, atoms[at + len(run) - 1].end))
                out.append(
                    f"ring {ring} place {item.place:2} {item.text:10} item over {', '.join(whole)}; the signs {' '.join(run)} over {', '.join(signs)}"
                )
    return out


def crossed(ring: int, place: int) -> str:
    """The item of a ring under a thread through the middle of a place of the row, as drawn."""
    item = sources.wheel.row()[place]
    middle = (item.start + ((item.end - item.start) % 360) / 2) % 360
    crossing = cut.cross(ring, middle, cut.SIGN)[0]
    if crossing.item is None:
        left, right = (cut.items(ring)[k].text for k in crossing.neighbours)
        return f"gap {left} / {right}"

    texts = [atom.text for atom in crossing.atoms]
    first, last = crossing.on
    return (
        "".join(texts[:first])
        + ("[" + "".join(texts[first:last]) + "]" if last > first else "|")
        + "".join(texts[last:])
    )


def spread(counts: list[int]) -> str:
    tally = collections.Counter(counts)
    return (
        f"median {statistics.median(counts):g}; words by the number of settings: "
        + ", ".join(f"{n} settings {tally[n]}" for n in sorted(tally))
        + f"; words with no setting {tally[0]} of {len(counts)}"
    )


@dataclass(frozen=True)
class Setting:
    """One setting of a word: its pieces, the interval of the thread on the standing disc, the arc of the turn (True: free)."""

    text: str
    standing: tuple | None
    turn: tuple | bool

    def places(self) -> list[int]:
        return [thread.row_place_named(name.lstrip("~")) for name in thread.row_names(self.standing)]

    def thread_text(self) -> str:
        if self.standing is None:
            return "(no piece on the standing disc)"
        return ", ".join(thread.row_names(self.standing))

    def beak_text(self) -> str:
        if self.turn is True:
            return "free (both pieces on the inner disc)"
        lo, hi = self.turn
        return " to ".join(dict.fromkeys(thread.beak(turn) for turn in (lo, (lo + hi) / 2, hi)))


if __name__ == "__main__":
    main()
