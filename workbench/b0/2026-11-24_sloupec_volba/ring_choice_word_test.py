"""
Does the word on the margin of a block of f66r name the place of ring 1 of the wheel of f57v from which the lines of
the block are written? (The hypothesis formed from the break of ring_choice.py; ring_choice_word.py was the look.)

Members   the 32 members of ring_choice_common with pair word_first | word_last: the row is turned so that its copy
          of the first / last sign of the block stands under the item of ring 1 that holds the word of the block or
          its longest piece there (occ first | nearest), the state carried or not, to hand the ray or the ray and one
          place of the row to each side, the row an output ring or not.
Measure   what the PLACE adds beyond the letters the word shares with its lines. A word goes when it decomposes
          wholly into pieces of a set of items. Per line: the words that go from the set to hand at the place, minus
          the words that go from the item of ring 1 at the ray alone (the item that holds the word: the match of
          letters). Own minus others of that difference (the line's own state minus the mean over the states of the
          other lines), summed over the lines; the best member.
Nulls     the best member searched in each draw by the same code:
          (1) the words dealt among the 15 blocks (the signs stay);
          (2) the wheel with rings 3 and 4 dealt matched (box.wheel.dealt_items) and ring 1 and the row as drawn:
              the item of the word stays where it is and gives the same letters, its neighbours on rings 3 and 4 go.
          p = share of draws >= the true best; p max = the larger of the two.
Control   planted texts in the shape of f66r (words per line and their lengths, no filler, no slips), a share SHARE
          of the words planted, the rest from pieces anywhere on rings 1, 3, 4:
          position  planted words from the pieces to hand at the place under a planted member (two members);
          letters   planted words from the pieces of the items of ring 1 that hold the word of the block, and from
                    nothing beside them: a match of letters with no place;
          dealt     the position plant made with the words dealt among the blocks, measured with the true words.
          Registered: position: the planted member among the three best of 32 and p max <= 0.05, each in at least
          0.8 of the texts; letters and dealt: p max <= 0.05 in at most 0.2. If a check fails the manuscript row is
          not a verdict.
Show      --show: f66r.50 to .55 under the best member, a line per block, and the two blocks that write least.
Merged    nothing beyond the canon of box.sources; 195 is read as 172.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec_volba/ring_choice_word_test.py [--plants N] [--null-draws N] [--dealt N] [--only-plants] [--show]
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
import dataclasses
from pathlib import Path

import ring_choice as test
import column_state as state
import column_common as common
import ring_choice_common as choice
from box import report
from box import control
from box.wheel import envelope

SHARE = 0.3
HOLDS = "p max <= 0.05"
PLANTED = (
    (
        "position line",
        choice.Member("block", "word_first", "all", "free", "rowsign", "nearest", False, "1", False, True),
    ),
    ("position carried", choice.Member("block", "word_last", "all", "free", "rowsign", "first", True, "1", True, True)),
)
PROGRESS: report.Progress | None = None
DEALT: tuple[choice.Wheel, ...] = ()
FAMILY: tuple[choice.Member, ...] = ()


def main() -> None:
    global PROGRESS, DEALT, FAMILY
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=10, help="planted texts per kind of plant")
    parser.add_argument("--null-draws", type=int, default=300, help="dealings of the words per row")
    parser.add_argument(
        "--dealt", type=int, default=100, help="wheels with rings 3 and 4 dealt (the same for every row)"
    )
    parser.add_argument("--only-plants", action="store_true", help="the probe of power: no manuscript row")
    parser.add_argument("--show", action="store_true", help="the lines under the best member")
    args = parser.parse_args()

    page = test.load("f66r")
    FAMILY = tuple(m for m in choice.family(choice.UNITS, choice.GEO_HANDS) if m.pair in ("word_first", "word_last"))
    DEALT = tuple(choice.dealt(seed, rings=(3, 4)) for seed in range(args.dealt))
    text = state.register(page.name, page.text)
    if args.show:
        show(page, text)
        return

    positions = tuple(name for name, _ in PLANTED)
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("found", positions, "rank <= 3", "at least 0.8"),
            control.Check("position", positions, "p max <= 0.05", "at least 0.8"),
            control.Check("letters", "letters", "p max <= 0.05", "at most 0.2"),
            control.Check("dealt", "position from dealt words", "p max <= 0.05", "at most 0.2"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference=positions[0], share=1.0),
        show=("value", "null mean", "null sd", "p", "dealt mean", "p dealt", "p max", "rank"),
        prediction=(
            "the position plants stand above both nulls and their member is among the three best; the letters plant"
            " and the plant from dealt words do not. Manuscript: after the look (ring_choice_word.py: the count of"
            " words that go, p 0.051 against dealt words, 0.19 against the dealt wheel) the part beyond the item of"
            " the word is expected NOT to hold: the excess seen there looked like the letters of the word."
        ),
        changes="the hypothesis, the 32 members and both nulls come from a look at the best member of ring_choice.py on f66r (24 Nov 2026); the measure beyond the item of the word and the plants were fixed before any number of this script",
    )
    run = control.Control("column_ring_choice block word", rule, measure, seed=1125, script=__file__, streams="row")
    print(
        f"f66r: {len(page.text)} lines, {len(page.layout.blocks)} blocks; {len(FAMILY)} members; dealings of the words per row {args.null_draws}; wheels with rings 3 and 4 dealt {args.dealt}"
    )
    print(f"items of ring 1 that hold the word of each block: {page.layout.words}")
    modules = " ".join(
        f"{name} sha256 {hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()[:16]}"
        for name, module in (("ring_choice.py", test), ("ring_choice_common.py", choice))
    )
    print(run.header(*page.sources, f"modules: {modules}"))

    rows = (len(PLANTED) + 1) * args.plants + max(2, args.plants // 2) + (0 if args.only_plants else 1)
    PROGRESS = report.Progress(
        report.job_name(), total=rows * (1 + args.null_draws + args.dealt), part="row", unit="draw"
    )
    for name, member in PLANTED:
        print(f"{name}: {member.name()}")
        for k in range(args.plants):
            made = state.register(f"{name} {k}", plant_position(page, member, page.layout, run.stream(name, k)))
            row = run.candidate(name, f"{name} {k}", (made, page, args.null_draws, member))
            print(f"  {name} {k}: {test.brief(row.values)}", flush=True)
    for k in range(args.plants):
        made = state.register(f"letters {k}", plant_letters(page, run.stream("letters", k)))
        row = run.candidate("letters", f"letters {k}", (made, page, args.null_draws, None))
        print(f"  letters {k}: {test.brief(row.values)}", flush=True)
    for k in range(max(2, args.plants // 2)):
        made = state.register(
            f"dealt words {k}",
            plant_position(
                page,
                PLANTED[0][1],
                dealt_words(page.layout, run.stream("dealt words", k)),
                run.stream("dealt plant", k),
            ),
        )
        row = run.candidate("position from dealt words", f"dealt words {k}", (made, page, args.null_draws, None))
        print(f"  position from dealt words {k}: {test.brief(row.values)}", flush=True)
    if not args.only_plants:
        row = run.manuscript(page.name, (text, page, args.null_draws, None))
        print(f"  {page.name}: {test.brief(row.values)}")
        best, top = search(text, choice.drawn(), page.column, page.layout)
        print(f"best on {page.name}: {best:+.2f}, {len(top)} members at the top, e.g. {top[0].name()}")
    print(run.report())
    PROGRESS.finish()


def measure(data, rng: random.Random) -> dict:
    """The best member with the true words and the drawn wheel against the best with dealt words and on dealt wheels."""
    text, page, draws, planted = data
    best, _ = search(text, choice.drawn(), page.column, page.layout)
    PROGRESS.advance(1, text)
    null = []
    for _ in range(draws):
        null.append(search(text, choice.drawn(), page.column, dealt_words(page.layout, rng))[0])
        PROGRESS.advance(1, f"{text}, dealt words")
    wheels = []
    for wheel in DEALT:
        wheels.append(search(text, wheel, page.column, page.layout)[0])
        PROGRESS.advance(1, f"{text}, dealt wheel")
    rank = float("nan")
    if planted is not None:
        mine = beyond(text, choice.drawn(), planted, page.column, page.layout)
        rank = 1 + sum(beyond(text, choice.drawn(), member, page.column, page.layout) > mine for member in FAMILY)
    if text != page.name:
        test.forget(text)
    mean, sd = statistics.fmean(null), statistics.stdev(null)
    p = (1 + sum(x >= best for x in null)) / (1 + len(null))
    p_dealt = (1 + sum(x >= best for x in wheels)) / (1 + len(wheels))
    return {
        "value": best,
        "null mean": mean,
        "null sd": sd,
        "excess": best - mean,
        "p": p,
        "dealt mean": statistics.fmean(wheels),
        "p dealt": p_dealt,
        "p max": max(p, p_dealt),
        "rank": rank,
    }


def search(
    text: str, wheel: choice.Wheel, column: tuple[str, ...], layout: choice.Layout
) -> tuple[float, list[choice.Member]]:
    scored = [(beyond(text, wheel, member, column, layout), member) for member in FAMILY]
    best = max(value for value, _ in scored)
    return best, [member for value, member in scored if value == best]


def beyond(
    text: str, wheel: choice.Wheel, member: choice.Member, column: tuple[str, ...], layout: choice.Layout
) -> float:
    """Own minus others of the set to hand at the place, minus own minus others of the item of the word alone (module)."""
    at_place = test.hands(wheel, member, column, layout)
    alone = word_items(wheel, member, column, layout)
    return test.specific(text, at_place) - test.specific(text, alone)


def word_items(
    wheel: choice.Wheel, member: choice.Member, column: tuple[str, ...], layout: choice.Layout
) -> tuple[frozenset, ...]:
    """Per line: the item of ring 1 at the ray of its state (both items around a gap), as drawn keys."""
    out = []
    for found in choice.states(wheel, test.core_of(member), column, layout):
        keys = {key for ray in found.rays for key in wheel.at(1, round((ray - found.turns[0]) % 360, 3))}
        out.append(frozenset(choice.row_key(wheel, key) for key in keys))
    return tuple(out)


def dealt_words(layout: choice.Layout, rng: random.Random) -> choice.Layout:
    return dataclasses.replace(layout, words=tuple(rng.sample(layout.words, len(layout.words))))


def plant_position(page: test.Page, member: choice.Member, layout: choice.Layout, rng: random.Random) -> tuple:
    """A share of the words of every line from the pieces to hand at the place of its block's word under `layout`."""
    pieces = common.item_pieces()
    hands = test.hands(choice.drawn(), member, page.column, layout)
    return spelled(page, [sorted({piece for item in key for piece in pieces.get(item, ())}) for key in hands], rng)


def plant_letters(page: test.Page, rng: random.Random) -> tuple:
    """A share of the words of every line from the pieces of the items of ring 1 that hold its block's word, no place."""
    pieces = common.item_pieces()
    wheel = choice.drawn()
    sources: list[list] = [[] for _ in page.text]
    for (_, lines), where in zip(page.layout.blocks, page.layout.words, strict=True):
        items = [(1, place) for place, (item, _, _) in enumerate(wheel.items(1)) if item in where]
        found = sorted({piece for item in items for piece in pieces.get(item, ())})
        for line in lines:
            sources[line - 1] = found
    return spelled(page, sources, rng)


def spelled(page: test.Page, sources: list[list], rng: random.Random) -> tuple:
    index = envelope.index()
    pieces = common.item_pieces()
    anywhere = sorted({piece for key, found in pieces.items() if key[0] in common.OUTPUT_RINGS for piece in found})
    out = []
    for variants_of_line, source in zip(page.text, sources, strict=True):
        words = []
        for variants in variants_of_line:
            letters = state.spell(source if source and rng.random() < SHARE else anywhere, len(variants[0][0]), rng)
            words.append(((letters, envelope.lattice(letters, index)),))
        out.append(tuple(words))
    return tuple(out)


def show(page: test.Page, text: str) -> None:
    wheel = choice.drawn()
    best, top = search(text, wheel, page.column, page.layout)
    member = top[0]
    print(f"f66r: best beyond the item of the word {best:+.2f}, {len(top)} members at the top; shown: {member.name()}")
    found = choice.states(wheel, test.core_of(member), page.column, page.layout)
    at_place = test.hands(wheel, member, page.column, page.layout)
    alone = word_items(wheel, member, page.column, page.layout)
    words = [block.word.word.written for block in common.f66r.blocks("paper")]
    totals = []
    for word, (positions, lines) in zip(words, page.layout.blocks, strict=True):
        with_place = sum(sum(test.goes(text, line - 1, at_place[line - 1])) for line in lines)
        with_item = sum(sum(test.goes(text, line - 1, alone[line - 1])) for line in lines)
        size = sum(len(page.text[line - 1]) for line in lines)
        totals.append((with_place / size, word, positions, lines, with_place, with_item, size))
    print("\nblocks: word, signs, lines, words that go at the place / from the item of the word alone / words")
    for _, word, positions, lines, with_place, with_item, size in totals:
        signs = " ".join(page.column[k] for k in positions)
        print(
            f"  {word:<8}{signs:<14}f66r.{49 + lines[0]}-.{49 + lines[-1]}  {with_place:>3} / {with_item:>3} / {size:>3}   item {choice.show(wheel, alone[lines[0] - 1])}"
        )

    worst = sorted(totals)[:2]
    shown_lines = list(range(6)) + [line - 1 for _, _, _, lines, _, _, _ in worst for line in lines]
    print(f"\nlines f66r.50 to .55, then the two blocks that write least ({worst[0][1]}, {worst[1][1]})")
    for line in dict.fromkeys(shown_lines):
        flags = test.goes(text, line, at_place[line])
        base = test.goes(text, line, alone[line])
        names = [envelope.render(variants[0][0]) for variants in page.text[line]]
        turn = choice.thread.signed(found[line].turns[1])
        print(
            f"\nf66r.{50 + line}: the row turned {turn:+.1f}, ray at {found[line].rays[0]:.1f}; item of the word: {choice.show(wheel, alone[line])}"
        )
        print(f"   to hand: {choice.show(wheel, at_place[line])}")
        print(f"   goes from the item of the word alone: {' '.join(n for n, b in zip(names, base) if b) or '-'}")
        print(
            f"   goes only with its neighbours: {' '.join(n for n, f, b in zip(names, flags, base) if f and not b) or '-'}"
        )
        print(f"   does not: {' '.join(n for n, f in zip(names, flags) if not f) or '-'}")


if __name__ == "__main__":
    main()
