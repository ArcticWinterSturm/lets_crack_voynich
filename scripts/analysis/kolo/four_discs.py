"""
Four turning discs on the wheel of f57v, word by word (RemoteFox 8 Nov 2026: "no, tak holt budeme muset predpokladat
ze se toci vsechny 4. nebo tri."; 10:42:51 "ze treba pokud je tady v tomhle kruhu u zobacku neco, tak beres
jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak"). The last layer only: how the discs
turn between the words of a line and what is copied off them; no letter, no key, no copy of the row. The work is in
box.wheel.moves; this script reads his pages through box.sources (f66r: his paper transcription) and prints. Every
variant of the canon, cuts wlr (whole, left, right; one piece of an item at a position), rings 1-4, the centre with
ring 4's disc, dairal with ring 1's.

walk   one line word by word in the free mode (the fewest moves between words, then the fewest pieces) under
       1|2|3|4 and the three groupings of three discs: per word the pieces (ring, item, cut, glyphs), the order of
       the rings, the reading position of every disc (what lies under the thread on its rings) and the beaks; between
       words the turn (disc, degrees, places of the row, quarters). --holds: what is the same in every solution with
       the fewest moves (per disc turns / stands / either, the composition forced or not). Then the plain step
       "pieces under the thread, nothing between words" (box.wheel.moves.solve_step with every turn 0): the words it
       writes at its best setting, and for every other word where it breaks (the disc that would have to turn and by
       how much). Beside it per word which orders of rings its shapes allow at the free solution's positions
       (candidate A: outside in, one piece a disc). Beside the moves of the free mode and the words the plain step
       writes, the same two numbers on two nulls (--draws draws each, the same code): the words of the line dealt from
       all words of the page (a random line of the page's words), and the line itself with the arcs of every word type
       turned by a random angle per disc (a type repeated in the line turned alike). With four discs a word nearly
       always has some shape, so these say what the line gives beyond the freedom of the discs. A draw the exact
       solvers do not finish in NULL_SECONDS (lines where nothing holds together take many moves) is counted apart.
data   section 1 of the brief on his pages (f66r his paper transcription, f58r his reading): per word whether it is
       spelled from one position (every disc one reading position; 12|34 one turning disc, its turn free per word)
       under 1|2|3|4, the three groupings of three discs and 12|34, as written and cut in two words that stand alone
       elsewhere in the book (the idea of A17, here over box.sources and the canon; the division it came out in is
       named). The words no division spells even under 1|2|3|4 (with every cut into two or three book words and the
       shape of the fewest pieces of every part), with the shape of the fewest turns inside the word
       (box.wheel.moves.inner_shapes: which disc needs a second position) or none with two turns; the words only four
       discs spell. Uncertain spaces are not here: box.sources does not carry the separators of a line. The
       inventory of cracks of the second kind: a word the book has nowhere else that no cut in two makes of book
       words, by skeleton: a glued glyph (one or two letters) in front of or behind a book word, two book words of
       two letters or more, other; every occurrence on the page. f66r: per line the sign of the column (the sign
       nearest the line on the scan) against the words of the line that begin with a glyph glued to a book word.
       Under every grouping a summary: per disc the moves and the places of the row they turn (the middle of the turn's
       arc; ring 2, the row, apart), and for every word beginning ch which r3 item gives its ch and with which cut
       (--cuts wlri adds the inner cut, so cho can come whole from t|cho|r; Fable 13:22).
breaks the line break against the space (addendum 13:18, Fable b): per pair of neighbouring lines of a paragraph the
       fewest moves of the two lines walked as one (the state carried over the break) minus their fewest moves walked
       apart (each line set afresh) = what the break costs, and which discs turn at it (the first use of a disc in the
       second line); the null pairs the first line with a line drawn from the rest of the page (--draws). Beside it
       the moves inside a line against the same words shuffled in the line. A break that costs as much as a random
       pair: the line is set afresh; less: the state carries, and the discs it carries on are named.
       Beside the free mode the step mode (the plain step, nothing between words): the words written by the two lines
       with the state carried over the break against the same with every disc set afresh at it (the drop).
probe  the power of breaks on plants (Opus 13:4x): pairs of lines in the layout of f66r written by the round robin
       step, once carried over the break (the break is one more space) and once set afresh at it; on both the free
       mode's cost of the break and the step mode's drop (the round robin carried against the round robin set afresh
       at the break). A measure that does not tell the two plants apart has no power for the break.
gate   the gate of ch| (Fable 14:0x, Opus 14:11), on plants only: a word with ch takes ch| (the left cut ch) from
       chedaiin or chety on ring 3, everything else free. Plants in the layout of f66r, a word a ch-word with
       probability CH_SHARE (ch| + a plant word from the other discs): P1 every disc holds the line, chedaiin or
       chety fixed for the line; P2 r3 turns at random between words (always so that ch| of chedaiin or chety lies
       under the thread), the other discs hold; P3 every disc anew before every word. The measure, the free mode with
       ch-words held to ch| of chedaiin / chety ("hold, turn only when you must, the fewest discs first"): r3 turns
       per line, of them forced (no solution with as few moves keeps r3 there), the share of pairs of successive
       ch-words with no r3 turn between them, and the share whose chedaiin / chety choice changes. P1 against P2 is
       the power; if they do not part, the r3 measure of ch-words has none and does not go onto the manuscript.
plant  the check of the tool (section 2 of the brief, a unit check, nothing about the manuscript): lines in the
       layout of f66r (word lengths, pieces per word as on f66r, about 4 % slips, no filler) written by a known step,
       round robin: before word k disc k mod 4 turns a quarter (+90), the others stand. Against them the right step,
       a wrong disc (round robin shifted by one) and a wrong angle (+45); the free mode (do its turns match the
       planted ones: the disc and +90 inside the turn's arc). The same on lines written freely (every disc a new
       position before every word): the right step must not write them better than the wrong ones, the free mode
       must show no rule. Prediction printed before the numbers.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/four_discs.py walk --page f66r --line 5 > results/2026-11-08_four_discs/f66r_paper_walk_run.txt
"""

from __future__ import annotations

import time
import signal
import argparse
import resource
import collections
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from box.sources import f66r
from box.wheel import disc
from box.wheel import moves
from box.wheel import thread
from box.wheel import envelope
from box.sources import wheel as data

GROUPINGS = (thread.BASIC, *thread.TWO_TURN_GROUPINGS)
NULL_DRAWS = 10
NULL_SEED = 813
NULL_SECONDS = 30.0
PLANT_LINES = (5, 10, 15, 20, 25, 30)
FREE_PLANT_LINES = (5, 15, 25)
PLANT_SEED = 811


def main() -> None:
    args = parse_args()
    started = time.time()
    if args.command == "walk":
        walk(args)
    elif args.command == "gate":
        gate(args)
    elif args.command == "probe":
        probe(args)
    elif args.command == "breaks":
        breaks(args)
    elif args.command == "data":
        data_pages(args)
    elif args.command == "lazy":
        lazy(args)
    else:
        plant(args)
    print(f"\n# time {time.time() - started:.0f} s (one process), peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024:.0f} MB")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    walk_parser = commands.add_parser("walk", help="one line word by word in the free mode")
    walk_parser.add_argument("--page", default="f66r")
    walk_parser.add_argument("--line", type=int, action="append", required=True, help="line of the page from 1 (repeatable)")
    walk_parser.add_argument("--grouping", action="append", help=f"default {', '.join(GROUPINGS)}")
    walk_parser.add_argument("--holds", action="store_true", help="what holds in every solution with the fewest moves (slow)")
    walk_parser.add_argument("--draws", type=int, default=NULL_DRAWS, help="draws of each null (0: none)")
    walk_parser.add_argument("--cuts", default="wlr", choices=("wlr", "wlri"))
    breaks_parser = commands.add_parser("breaks", help="the line break against the space")
    breaks_parser.add_argument("--page", action="append", help="default f66r, f58r")
    breaks_parser.add_argument("--draws", type=int, default=3)
    gate_parser = commands.add_parser("gate", help="the gate of ch| on three plants")
    gate_parser.add_argument("--lines", default="2,5,8,11,14,17,20,23", help="lines of f66r whose word lengths the plants take")
    gate_parser.add_argument("--seed", type=int, default=PLANT_SEED)
    probe_parser = commands.add_parser("probe", help="the power of the break measures on plants")
    probe_parser.add_argument("--pairs", type=int, default=8)
    probe_parser.add_argument("--seed", type=int, default=PLANT_SEED)
    data_parser = commands.add_parser("data", help="per word: one position under each grouping, in which division")
    data_parser.add_argument("--page", action="append", help="default f66r, f58r")
    plant_parser = commands.add_parser("plant", help="the check of the tool on lines written by a known step")
    plant_parser.add_argument("--lines", default=",".join(map(str, PLANT_LINES)), help="lines of f66r whose word lengths the plant by the step takes")
    plant_parser.add_argument("--free-lines", default=",".join(map(str, FREE_PLANT_LINES)), help="the same for the plant written freely (fewer: a step solves them slowly)")
    plant_parser.add_argument("--seed", type=int, default=PLANT_SEED)
    lazy_parser = commands.add_parser("lazy", help="the lazy reader under fewer turning discs: can the state be read from the text")
    lazy_parser.add_argument("--page", action="append", help="default f66r, f58r")
    lazy_parser.add_argument("--plant", choices=("step", "free", "both"), help="the plants instead of pages")
    lazy_parser.add_argument("--rule", default=thread.LAZY, choices=thread.TIE_RULES, help="rule of ties of the greedy reader")
    lazy_parser.add_argument("--draws", type=int, default=LAZY_DRAWS)
    lazy_parser.add_argument("--line", type=int, action="append", help=f"lines read word by word, default {LAZY_LINES}")
    lazy_parser.add_argument("--seed", type=int, default=LAZY_SEED)
    return parser.parse_args()


def page_lines(page: str) -> list[list[sources.Word]]:
    if page == "f66r":
        return f66r.lines("paper")
    return sources.page(page)[0].lines()


def slots_of(words: list[sources.Word], grouping: str, line: int, cuts: frozenset[str] = thread.PROTOTYPE_CUTS) -> list[moves.Slot]:
    return [moves.Slot(w.written, moves.shapes_of(envelope.decompose(w).variants, grouping, cuts), line) for w in words]


def walk(args: argparse.Namespace) -> None:
    lines = page_lines(args.page)
    groupings = tuple(args.grouping or GROUPINGS)
    print(f"# {args.page}, text {lines[0][0].source.name} ({lines[0][0].source.reading}); cuts {args.cuts}, every variant of the canon; free mode = the fewest moves between words, then pieces")
    page = [w for line in lines for w in line]
    for number in args.line:
        words = lines[number - 1]
        print(f"\n# line {number} ({words[0].locus}): {' '.join(w.written for w in words)}")
        for grouping in groupings:
            walk_line(words, number, grouping, args.holds, thread.VARIANTS[args.cuts])
            if args.draws:
                print_nulls(page, words, grouping, args.draws)


def print_nulls(page: list[sources.Word], words: list[sources.Word], grouping: str, draws: int) -> None:
    started = time.time()
    rng = np.random.default_rng(NULL_SEED)
    cache: dict[tuple[str, ...], list[moves.Shape]] = {}
    real = line_numbers([moves.Slot(w.written, cached_shapes(w, grouping, cache)) for w in words], grouping)
    dealt, turned = [], []
    for _ in range(draws):
        chosen = [page[i] for i in rng.choice(len(page), len(words), replace=False)]
        dealt.append(numbers_within([moves.Slot(w.written, cached_shapes(w, grouping, cache)) for w in chosen], grouping))
        turns: dict[str, tuple[float, ...]] = {}
        slots = []
        for w in words:
            turn = turns.setdefault(w.written, tuple(rng.uniform(0, 360, moves.disc_count(grouping))))
            slots.append(moves.Slot(w.written, moves.turned_shapes(cached_shapes(w, grouping, cache), turn)))
        turned.append(numbers_within(slots, grouping))
    print(f"   NULLS ({grouping}, {draws} draws each, {time.time() - started:.0f} s): the line: {real[0]} moves, plain step writes {real[1]} of {len(words)}")
    for name, drawn in (("words dealt from the page", dealt), ("arcs turned by word type", turned)):
        found = [x for x in drawn if x is not None]
        slow = len(drawn) - len(found)
        if not found:
            print(f"      {name:26s} every draw slower than {NULL_SECONDS:.0f} s")
            continue
        moves_, written = zip(*found)
        draws = len(found)
        print(f"      {name:26s} {slow} draws slower than {NULL_SECONDS:.0f} s apart; moves median {np.median(moves_):.1f} ({min(moves_)}..{max(moves_)}), as few as the line {sum(m <= real[0] for m in moves_)} of {draws}; plain step writes median {np.median(written):.1f} ({min(written)}..{max(written)}), as many as the line {sum(w >= real[1] for w in written)} of {draws}")


class TooSlow(Exception):
    pass


def too_slow(signum, frame) -> None:
    raise TooSlow


def numbers_within(slots: list[moves.Slot], grouping: str) -> tuple[int, int] | None:
    """line_numbers, or None when the solvers take more than NULL_SECONDS."""
    signal.signal(signal.SIGALRM, too_slow)
    signal.setitimer(signal.ITIMER_REAL, NULL_SECONDS)
    try:
        found = line_numbers(slots, grouping)
        signal.setitimer(signal.ITIMER_REAL, 0)
        return found
    except TooSlow:
        return None


def cached_shapes(word: sources.Word, grouping: str, cache: dict) -> list[moves.Shape]:
    key = tuple(word.variants)
    if key not in cache:
        cache[key] = moves.shapes_of(envelope.decompose(word).variants, grouping)
    return cache[key]


def line_numbers(slots: list[moves.Slot], grouping: str) -> tuple[int, int]:
    """The moves of the free mode and the words the plain step writes."""
    plain = moves.solve_step(slots, grouping, moves.Step("nothing between words", lambda k: (0.0,) * moves.disc_count(grouping)))
    return moves.solve_free(slots, grouping).moves, len(plain.written)


def walk_line(words: list[sources.Word], number: int, grouping: str, holds: bool, cuts: frozenset[str] = thread.PROTOTYPE_CUTS) -> None:
    started = time.time()
    slots = slots_of(words, grouping, number, cuts)
    solution = moves.solve_free(slots, grouping)
    segments = solution.segments()
    rings = disc.disc_rings(grouping)
    print(f"\n## {grouping} (discs {', '.join('+'.join(ring_name(r) for r in d) for d in rings)}): {solution.moves} moves between words, {solution.pieces} pieces, {solution.inner} turns inside words; {time.time() - started:.1f} s")
    for k, slot in enumerate(slots):
        shape = solution.shape(k)
        if k:
            for d in solution.turned_before(k):
                print(f"   -- disc {d + 1} turns {moves.turn_text(solution.turn_of(k, d))}")
        if shape is None:
            print(f"{k + 1:2d} {slot.written:14s} NOT SPELLED from one position (no shape)")
            continue
        print(f"{k + 1:2d} {slot.written:14s} {shape.describe()}  [{shape.order(grouping)}]")
        state = moves.wheel_state(tuple(moves.middle(part) for part in segments[k]), grouping)
        widths = ", ".join(f"disc {d + 1} {part[1] - part[0]:.1f}" for d, part in enumerate(segments[k]) if part is not None)
        print(f"     under the thread: {state.describe()}")
        print(f"     position widths (deg): {widths}; orders its shapes allow here: {orders_here(slot, segments[k], grouping)}")
        if holds:
            held = moves.holds(solution, k)
            print(f"     in every solution with {solution.moves} moves: discs {', '.join(held.discs)}; composition {'forced' if held.composition else 'free'}, split {'forced' if held.split else 'free'}, rings {'forced' if held.rings else 'free'}")
    print_turns(solution, grouping)
    print_ch(solution, grouping)
    plain = moves.solve_step(slots, grouping, moves.Step("nothing between words", lambda k: (0.0,) * moves.disc_count(grouping)))
    print(f"   plain step (pieces under the thread, nothing between words): writes {len(plain.written)} of {len(slots)}: {' '.join(slots[k].written for k in sorted(plain.written))}")
    for k in range(len(slots)):
        if k in plain.written:
            continue
        discs, need, shape = plain.breaks(k)
        if shape is None:
            print(f"     {slots[k].written}: no shape at all")
            continue
        mend = "; ".join(f"disc {d + 1} {moves.turn_text(part)}" for d, part in need) or "a second position on a disc inside the word"
        print(f"     {slots[k].written}: breaks, mended by turning {discs} disc(s): {mend}; e.g. {shape.describe()}")


def breaks(args: argparse.Namespace) -> None:
    for page in args.page or ("f66r", "f58r"):
        breaks_page(page, args.draws)


def breaks_page(page: str, draws: int) -> None:
    started = time.time()
    lines = page_lines(page)
    paragraphs = paragraph_of(page, lines)
    grouping = thread.BASIC
    cache: dict[tuple[str, ...], list[moves.Shape]] = {}
    rng = np.random.default_rng(NULL_SEED)

    def slots(words: list[sources.Word]) -> list[moves.Slot]:
        return [moves.Slot(w.written, cached_shapes(w, grouping, cache)) for w in words]

    alone = [moves_within(slots(line)) for line in lines]
    print(f"\n## {page}: {len(lines)} lines in {len(set(paragraphs))} paragraphs; text {lines[0][0].source.name}; 1|2|3|4, cuts wlr; free mode; a solve capped at {NULL_SECONDS:.0f} s (None)")
    print("   line pair: moves of the two walked apart -> as one = the break's cost; discs turning at the break (first use in the second line, places); null: the first line with lines drawn from the page")
    real, null, drops, drops_null = [], [], [], []
    for i in range(len(lines) - 1):
        if paragraphs[i] != paragraphs[i + 1] or alone[i] is None or alone[i + 1] is None:
            continue
        joined = solve_within(slots(lines[i]) + slots(lines[i + 1]))
        cost = None if joined is None else joined.moves - alone[i] - alone[i + 1]
        drop = break_drop(slots(lines[i]), slots(lines[i + 1]), PLAIN)
        others = [j for j in range(len(lines)) if j not in (i, i + 1) and alone[j] is not None]
        drawn = []
        for j in rng.choice(others, min(draws, len(others)), replace=False):
            pair = solve_within(slots(lines[i]) + slots(lines[int(j)]))
            drawn.append(None if pair is None else pair.moves - alone[i] - alone[int(j)])
            drops_null.append(break_drop(slots(lines[i]), slots(lines[int(j)]), PLAIN))
        real.append(cost)
        null.extend(drawn)
        drops.append(drop)
        turns = "" if joined is None else break_turns(joined, len(lines[i]))
        print(f"      {i + 1:2d}|{i + 2:2d}: {alone[i]} + {alone[i + 1]} -> {None if joined is None else joined.moves}, break {cost}; {turns}; null {drawn}; plain step drop {drop}")
    done = [c for c in real if c is not None]
    drawn = [c for c in null if c is not None]
    print(f"   step mode (plain step): words lost by carrying the state over the break, mean {np.mean(drops):.2f} over {len(drops)} pairs; null (drawn second lines) {np.mean(drops_null):.2f} over {len(drops_null)}")
    print(f"   break: mean {np.mean(done):.2f} over {len(done)} pairs ({len(real) - len(done)} slow); null mean {np.mean(drawn):.2f} over {len(drawn)} ({len(null) - len(drawn)} slow); the real break costs no more than a drawn pair in {sum(c <= d for c in done for d in drawn)} of {len(done) * len(drawn)} comparisons")
    inside, shuffled = [], []
    for k, line in enumerate(lines):
        if alone[k] is None or len(line) < 3:
            continue
        inside.append(alone[k] / (len(line) - 1))
        for _ in range(draws):
            order = [line[i] for i in rng.permutation(len(line))]
            found = moves_within(slots(order))
            if found is not None:
                shuffled.append(found / (len(line) - 1))
    print(f"   spaces inside a line: moves per space mean {np.mean(inside):.3f} over {len(inside)} lines; words shuffled in the line {np.mean(shuffled):.3f} over {len(shuffled)} draws")
    print(f"   {time.time() - started:.0f} s")


def PLAIN(k: int) -> tuple[float, ...]:
    return (0.0,) * 4


def break_drop(first: list[moves.Slot], second: list[moves.Slot], turns) -> int:
    """
    Words the step writes on the two lines set afresh at the break, minus with the state carried over it (turns(k)
    numbered over both lines; at the break the carried step turns as turns(len(first)), the fresh one draws every disc anew).
    """
    size = len(first)
    carried = moves.Step("carried", turns)
    fresh = moves.Step("set afresh", lambda k: (None,) * 4 if k == size else turns(k))
    both = first + second
    return len(moves.solve_step(both, thread.BASIC, fresh).written) - len(moves.solve_step(both, thread.BASIC, carried).written)


def probe(args: argparse.Namespace) -> None:
    started = time.time()
    layout = page_lines("f66r")
    rng = np.random.default_rng(args.seed)
    print(f"# power of the break measures: {args.pairs} pairs of lines in the layout of f66r ({layout[0][0].source.name}), 1|2|3|4, cuts wlr, written by {RIGHT.name}, seed {args.seed}")
    print("# prediction: the step mode's drop is about 0 on the carried plant and clearly above 0 on the plant set afresh; the free mode's cost of the break tells them apart less, if at all")
    turns = round_robin(90.0)
    for name, carried in (("carried over the break", True), ("set afresh at the break", False)):
        costs, drops = [], []
        for pair in range(args.pairs):
            i = 1 + 2 * pair
            lengths = [len(w.written) for w in layout[i - 1]], [len(w.written) for w in layout[i]]
            if carried:
                words, _ = moves.plant_line(rng, lengths[0] + lengths[1], thread.BASIC, RIGHT)
            else:
                shift = len(lengths[0])
                second = moves.Step("round robin, continued", lambda k: turns(k + shift))
                words = moves.plant_line(rng, lengths[0], thread.BASIC, RIGHT)[0] + moves.plant_line(rng, lengths[1], thread.BASIC, second)[0]
            slots = [moves.Slot(w, moves.shapes_of(envelope.decompose_spellings((w,), rings=thread.RINGS), thread.BASIC)) for w in words]
            first, second_slots = slots[: len(lengths[0])], slots[len(lengths[0]) :]
            apart = [moves_within(first), moves_within(second_slots)]
            joined = moves_within(slots)
            cost = None if joined is None or None in apart else joined - sum(apart)
            drop = break_drop(first, second_slots, turns)
            costs.append(cost)
            drops.append(drop)
            print(f"   {name}, pair {pair + 1}: free mode break cost {cost}; step mode drop {drop}")
        done = [c for c in costs if c is not None]
        print(f"## {name}: free mode break cost mean {np.mean(done):.2f} over {len(done)} pairs ({len(costs) - len(done)} slow); step mode drop mean {np.mean(drops):.2f}, zero in {sum(d == 0 for d in drops)} of {len(drops)}")
    print(f"\n# time {time.time() - started:.0f} s")


CH_SHARE = 0.4
CH_ITEMS = ("chedaiin", "chety")


def gate(args: argparse.Namespace) -> None:
    started = time.time()
    layout = page_lines("f66r")
    chosen = [int(x) for x in args.lines.split(",")]
    rng = np.random.default_rng(args.seed)
    ch = {spot.item: spot for spot in thread.spots(("ch",), thread.PROTOTYPE_CUTS) if spot.ring == 3 and spot.item in CH_ITEMS and spot.cut == thread.LEFT}
    print(f"# gate of ch|: plants in the layout of f66r ({layout[0][0].source.name}) lines {chosen}, 1|2|3|4, cuts wlr, ch-word share {CH_SHARE}, seed {args.seed}")
    print(f"# ch| on r3: {', '.join(f'{item} {spot.arc[0]:.1f}..{spot.arc[1]:.1f}' for item, spot in ch.items())}")
    print("# predictions (written before the run): Opus, the state of r3 alone does not part the plants, the chedaiin / chety choice does;")
    print("#   Fable, P1 and P2 part only on lines where a ch|-word pins a second disc too; weak parting, not none")
    for name in ("P1 every disc holds the line", "P2 r3 turns at random, the rest holds", "P3 every disc anew before every word"):
        totals = {"turns": 0, "forced": 0, "pairs": 0, "held": 0, "changed": 0, "planted_changed": 0, "ch": 0, "lost": 0}
        for number in chosen:
            lengths = [len(w.written) for w in layout[number - 1]]
            words, items = ch_plant_line(rng, lengths, name[:2], ch)
            slots = [ch_slot(w, item is not None) for w, item in zip(words, items)]
            solution = solve_within(slots)
            if solution is None:
                print(f"   {name[:2]} line {number}: slower than {NULL_SECONDS:.0f} s")
                continue
            found = ch_measure(solution, items)
            for key, value in found.items():
                totals[key] += value
            print(f"   {name[:2]} line {number}: {' '.join(f'{w}{'*' if i else ''}' for w, i in zip(words, items))}")
            print(f"      moves {solution.moves}; r3 turns {found['turns']} (forced {found['forced']}); ch pairs {found['pairs']}: no r3 turn {found['held']}, choice changed {found['changed']} (planted {found['planted_changed']}); chosen {', '.join(ch_choices(solution))}")
        pairs = max(1, totals["pairs"])
        print(f"## {name}: per line r3 turns {totals['turns'] / len(chosen):.2f}, forced {totals['forced'] / len(chosen):.2f}; ch pairs {totals['pairs']}: without an r3 turn {totals['held'] / pairs:.2f}, choice changed {totals['changed'] / pairs:.2f} (planted {totals['planted_changed'] / pairs:.2f}); ch-words {totals['ch']}, not spelled under the rule {totals['lost']}")
    print(f"\n# time {time.time() - started:.0f} s")


def ch_plant_line(rng: np.random.Generator, lengths: list[int], plant: str, ch: dict) -> tuple[list[str], list[str | None]]:
    """A line of a gate plant: the words, and per word the item its ch| was taken from (None: not a ch-word)."""
    positions = list(rng.uniform(0, 360, 4))
    item = CH_ITEMS[int(rng.integers(2))]
    positions[2] = rng.uniform(*ch[item].arc)
    words, items = [], []
    for k, length in enumerate(lengths):
        if k and plant in ("P2", "P3"):
            item = CH_ITEMS[int(rng.integers(2))]
            positions[2] = rng.uniform(*ch[item].arc)
        if k and plant == "P3":
            positions[0], positions[1], positions[3] = rng.uniform(0, 360, 3)
        if rng.random() < CH_SHARE and (word := ch_word(rng, positions, length, ch[item])) is not None:
            words.append(word)
            items.append(item)
            continue
        written = None
        while written is None:
            written = moves.plant_word(rng, tuple(positions), thread.BASIC, length)
            if written is None:
                positions[0], positions[1], positions[3] = rng.uniform(0, 360, 3)
        words.append(written[0])
        items.append(None)
    return words, items


def ch_word(rng: np.random.Generator, positions: list[float], length: int, spot: thread.Spot) -> str | None:
    """ch| and a plant word from the other discs after it, read back whole; None when none comes in 20 draws."""
    for _ in range(20):
        found = moves.plant_word(rng, tuple(positions), thread.BASIC, max(1, length - 2), slip=0.0)
        if found is None or any(thread.BASIC_DISC[piece.ring] == 2 for piece in found[1]):
            continue
        if moves.reads_back((spot, *found[1])):
            return "ch" + found[0]
    return None


def ch_slot(word: str, ch_word_: bool) -> moves.Slot:
    """A slot whose shapes, for a ch-word, are only those taking ch| from chedaiin or chety first."""
    shapes = moves.shapes_of(envelope.decompose_spellings((word,), rings=thread.RINGS), thread.BASIC)
    if ch_word_:
        shapes = [shape for shape in shapes if is_ch_gate(shape)]
    return moves.Slot(word, shapes)


def is_ch_gate(shape: moves.Shape) -> bool:
    spot = shape.spots[0]
    return shape.split[0] == "ch" and spot.ring == 3 and spot.item in CH_ITEMS and spot.cut == thread.LEFT


def ch_measure(solution: moves.FreeSolution, items: list[str | None]) -> dict[str, int]:
    r3 = 2
    turned = [k for k in range(1, len(solution.slots)) if r3 in solution.turned_before(k)]
    forced = sum(1 for k in turned if (other := moves.least_moves(solution, k, force=(r3, False))) is None or other > solution.moves)
    ch_words = [k for k, item in enumerate(items) if item is not None and solution.shape(k) is not None]
    pairs = list(zip(ch_words, ch_words[1:]))
    held = sum(1 for a, b in pairs if not any(r3 in solution.turned_before(k) for k in range(a + 1, b + 1)))
    changed = sum(1 for a, b in pairs if solution.shape(a).spots[0].item != solution.shape(b).spots[0].item)
    planted = sum(1 for a, b in pairs if items[a] != items[b])
    return {"turns": len(turned), "forced": forced, "pairs": len(pairs), "held": held, "changed": changed, "planted_changed": planted, "ch": sum(item is not None for item in items), "lost": sum(1 for k, item in enumerate(items) if item is not None and solution.shape(k) is None)}


def ch_choices(solution: moves.FreeSolution) -> list[str]:
    return [f"{slot.written}:{shape.spots[0].item}" for k, slot in enumerate(solution.slots) if (shape := solution.shape(k)) is not None and is_ch_gate(shape)]


def paragraph_of(page: str, lines: list[list[sources.Word]]) -> list[int]:
    his = sources.page(page)[0]
    by_locus = {line[0].locus: k for k, paragraph in enumerate(his.paragraphs) for line in paragraph if line}
    out, paragraph = [], 0
    for line in lines:
        paragraph = by_locus.get(line[0].locus, paragraph)
        out.append(paragraph)
    return out


def break_turns(solution: moves.FreeSolution, first: int) -> str:
    """The turns at the break: a disc's first use in the second line that turns, with the places of the row."""
    used: set[int] = set()
    out = []
    for k in range(first, len(solution.slots)):
        shape = solution.shape(k)
        if shape is None:
            continue
        for d in solution.turned_before(k):
            if d not in used and (part := solution.turn_of(k, d)) is not None:
                out.append(f"disc {d + 1} {places(part):+.1f} at word {k - first + 1}")
        used |= {d for d, entry in enumerate(shape.entry) if entry is not None}
    return ", ".join(out) or "no turn"


def moves_within(slots: list[moves.Slot]) -> int | None:
    found = solve_within(slots)
    return None if found is None else found.moves


def solve_within(slots: list[moves.Slot]) -> moves.FreeSolution | None:
    """solve_free under 1|2|3|4, or None when it takes more than NULL_SECONDS."""
    signal.signal(signal.SIGALRM, too_slow)
    signal.setitimer(signal.ITIMER_REAL, NULL_SECONDS)
    try:
        found = moves.solve_free(slots, thread.BASIC)
        signal.setitimer(signal.ITIMER_REAL, 0)
        return found
    except TooSlow:
        return None


def data_pages(args: argparse.Namespace) -> None:
    book = collections.Counter(w.written for w in sources.words())
    standing = set(book)
    print(f"# section 1: one reading position per disc; cuts wlr, every variant of the canon; book words for the cuts: {len(standing)} distinct words of the whole manuscript (box.sources, his reading where he read the page, ZL elsewhere)")
    for page in args.page or ("f66r", "f58r"):
        data_page(page, standing)
        cracks_of_the_text(page, book)
        if page == "f66r":
            glued_against_column(book)


def data_page(page: str, standing: set[str]) -> None:
    lines = page_lines(page)
    words = [w for line in lines for w in line]
    print(f"\n## {page}: {len(lines)} lines, {len(words)} words; text {words[0].source.name} ({words[0].source.reading})")
    every = ("12|34", *thread.TWO_TURN_GROUPINGS, thread.BASIC)
    written = {g: 0 for g in every}
    divided = {g: 0 for g in every}
    only_basic, cracks = [], []
    for w in words:
        found = spelled_by(envelope.decompose(w).variants, every)
        for g in every:
            written[g] += g in found
        cuts = {} if thread.BASIC in found else book_cuts(w.written, standing, every)
        for g in every:
            divided[g] += g in found or any(g in both for both in cuts.values())
        if thread.BASIC in found and not found & set(every[:-1]):
            only_basic.append(w)
        if thread.BASIC not in found:
            cracks.append((w, found, cuts))
    print("   spelled from one position, as written / as written or cut in two book words:")
    for g in every:
        print(f"      {g:8s} {written[g]:3d} / {divided[g]:3d} of {len(words)}")
    print(f"   only under 1|2|3|4 ({len(only_basic)}): {' '.join(f'{w.written}({w.locus})' for w in only_basic)}")
    print(f"   not from one position under 1|2|3|4 as written ({len(cracks)}):")
    for w, found, cuts in cracks:
        inner = moves.inner_shapes(envelope.decompose(w).variants, thread.BASIC)
        missing = f"needs a second position inside the word, e.g. {min(inner, key=lambda x: (x.inner, x.pieces)).describe()} (^ = after the turn)" if inner else "no spelling with two turns inside the word (a piece not on the wheel, or more turns)"
        division = "; ".join(f"cut {a}|{b}: {'both 1|2|3|4' if thread.BASIC in both else 'not both'}" for (a, b), both in cuts.items()) or "no cut into two book words"
        print(f"      {w.written:14s} {w.locus:9s} {missing}; {division}")
        for parts in book_divisions(w.written, standing):
            print(f"         as book words {' | '.join(parts)}: {'; '.join(fewest_text(part) for part in parts)}")


def cracks_of_the_text(page: str, book: collections.Counter) -> None:
    words = [w for line in page_lines(page) for w in line]
    found: dict[str, list[str]] = {}
    for w in words:
        if book[w.written] > words_here(words, w.written) or any(book[a] > 0 and book[b] > 0 for a, b in halves(w.written)):
            continue
        found.setdefault(skeleton(w.written, book), []).append(f"{w.written}({w.locus})")
    print(f"   cracks of the text (a word the book has nowhere else, no cut in two book words; {sum(len(x) for x in found.values())}):")
    for kind, where in sorted(found.items()):
        print(f"      {kind}: {' '.join(where)}")


def words_here(words: list[sources.Word], written: str) -> int:
    return sum(1 for w in words if w.written == written)


def halves(word: str) -> list[tuple[str, str]]:
    return [(word[:at], word[at:]) for at in range(1, len(word))]


def skeleton(word: str, book: collections.Counter) -> str:
    """The skeleton of a crack: glued glyph + book word, book word + glued glyph, or other (two book words never reach here)."""
    for glued in (1, 2):
        if len(word) > glued + 1 and book[word[glued:]] > 0:
            return f"glued {glued} in front + book word"
        if len(word) > glued + 1 and book[word[:-glued]] > 0:
            return f"book word + glued {glued} behind"
    return "other"


def glued_against_column(book: collections.Counter) -> None:
    signs: dict[int, list[str]] = {}
    for sign in f66r.column():
        if sign.kind == "sign":
            signs.setdefault(sign.line, []).append(sign.word.written)
    print("   f66r: the signs of the column nearest a line against words of the line made of one or two glyphs + a book word (the word itself rarer in the book than the rest):")
    for number, line in enumerate(page_lines("f66r"), start=1):
        glued = [g for w in line if (g := glued_front(w.written, book))]
        print(f"      line {number:2d} signs {' '.join(signs.get(number, ['-'])):10s} {' '.join(glued)}")


def glued_front(word: str, book: collections.Counter) -> str:
    for glued in (1, 2):
        if len(word) > glued + 1 and book[word[glued:]] > book[word]:
            return f"{word[:glued]}+{word[glued:]}"
    return ""


def book_divisions(word: str, standing: set[str], most: int = 3) -> list[tuple[str, ...]]:
    """Every cut of the word into two or three words that stand alone in the book."""
    out: list[tuple[str, ...]] = []

    def cut(rest: str, parts: tuple[str, ...]) -> None:
        if not rest:
            if len(parts) > 1:
                out.append(parts)
            return
        if len(parts) == most:
            return
        for at in range(1, len(rest) + 1):
            if rest[:at] in standing:
                cut(rest[at:], (*parts, rest[:at]))

    cut(word, ())
    return out


def fewest_text(word: str) -> str:
    """The word's shape of the fewest pieces from one position under 1|2|3|4, or that there is none."""
    shapes = moves.shapes_of(envelope.decompose_spellings((word,), rings=thread.RINGS), thread.BASIC)
    if not shapes:
        return f"{word} not from one position"
    return f"{word} = {min(shapes, key=lambda x: x.pieces).describe()}"


def spelled_by(variants: tuple, groupings: tuple[str, ...]) -> set[str]:
    """The groupings under which some composition of the word lies under one position."""
    found = set()
    for variant in variants:
        for composition in thread.compositions(variant, thread.PROTOTYPE_CUTS, groupings=groupings):
            found |= {g for g in groupings if composition.discs(g) is not None}
            if len(found) == len(groupings):
                return found
    return found


def book_cuts(word: str, standing: set[str], groupings: tuple[str, ...]) -> dict[tuple[str, str], set[str]]:
    """Every cut of the word into two words that stand alone in the book, with the groupings that spell both halves."""
    out = {}
    for at in range(1, len(word)):
        a, b = word[:at], word[at:]
        if a in standing and b in standing:
            out[(a, b)] = spelled_by(envelope.decompose_spellings((a,), rings=thread.RINGS), groupings) & spelled_by(envelope.decompose_spellings((b,), rings=thread.RINGS), groupings)
    return out


def print_turns(solution: moves.FreeSolution, grouping: str) -> None:
    """Per disc the moves between words and the places of the row each turns (the middle of its arc); the disc of ring 2 apart."""
    row_disc = thread.ring_disc(grouping)[2]
    per: dict[int, list[str]] = {}
    for k in range(1, len(solution.slots)):
        for d in solution.turned_before(k):
            part = solution.turn_of(k, d)
            if part is not None:
                per.setdefault(d, []).append(f"{k}|{k + 1} {places(part):+.1f}")
    rest = [f"disc {d + 1}: {len(per[d])} ({', '.join(per[d])})" for d in sorted(per) if d != row_disc]
    row = f"{len(per.get(row_disc, []))}" + (f" ({', '.join(per[row_disc])})" if row_disc in per else "")
    print(f"   turns by disc (space k|k+1, places of the row): {'; '.join(rest) or 'none'}; disc {row_disc + 1} with ring 2 (the row) apart: {row}")


def places(part: tuple[float, float]) -> float:
    lo = thread.signed(part[0])
    return (lo + (part[1] - part[0]) / 2) / thread.CLICK


def print_ch(solution: moves.FreeSolution, grouping: str) -> None:
    """For every word beginning ch: the r3 item (or other ring) its ch comes from, and the cut."""
    found = []
    for k, slot in enumerate(solution.slots):
        shape = solution.shape(k)
        if shape is None or not slot.written.startswith("ch"):
            continue
        text, spot = shape.split[0], shape.spots[0]
        found.append(f"{slot.written}: {text}({spot.label()})")
    if found:
        print(f"   ch- words, the first piece: {'; '.join(found)}")


def orders_here(slot: moves.Slot, positions: list, grouping: str) -> str:
    counts: dict[str, int] = {}
    for shape in slot.shapes:
        if shape.inner or any(part is not None and here is not None and thread.meet(part, here) is None for part, here in zip(shape.entry, positions)):
            continue
        order = shape.order(grouping)
        counts[order] = counts.get(order, 0) + 1
    return ", ".join(f"{order} {count}" for order, count in sorted(counts.items(), key=lambda x: -x[1])) or "none"


def ring_name(ring: int) -> str:
    return {data.OUTSIDE_RING: "dairal", data.CENTRE_RING: "centre"}.get(ring, f"r{ring}")


def round_robin(angle: float, shift: int = 0):
    def turns(k: int) -> tuple[float, ...]:
        out = [0.0] * 4
        out[(k + shift) % 4] = angle
        return tuple(out)

    return turns


RIGHT = moves.Step("round robin +90 (the plant's own)", round_robin(90.0))
WRONG_DISC = moves.Step("round robin +90, shifted a disc", round_robin(90.0, 1))
WRONG_ANGLE = moves.Step("round robin +45", round_robin(45.0))
FREELY = moves.Step("free (every disc a new position before every word)", lambda k: (None,) * 4)


def plant(args: argparse.Namespace) -> None:
    layout = page_lines("f66r")
    chosen = {RIGHT.name: [int(x) for x in args.lines.split(",")], FREELY.name: [int(x) for x in args.free_lines.split(",")]}
    rng = np.random.default_rng(args.seed)
    print(f"# plant in the layout of f66r ({layout[0][0].source.name}), lines {chosen[RIGHT.name]} by the step, {chosen[FREELY.name]} freely, seed {args.seed}; 1|2|3|4, cuts wlr; pieces per word drawn as on f66r {moves.PLANT_PIECES}, slips {moves.SLIP}")
    print("# prediction (before the run): on lines written by the right step it writes every word but slips (>= 90 %), a wrong disc or angle clearly fewer;")
    print("#   on lines written freely the right step writes no more than the wrong ones; the free mode's turns match the planted ones mostly")
    print("#   (disc and +90) on the step's lines and not on the free lines. Four discs are loose, so the wrong steps will still write a good part.")
    for writer in (RIGHT, FREELY):
        steps = (RIGHT, WRONG_DISC, WRONG_ANGLE)
        totals = {step.name: 0 for step in steps}
        words_total, found_total, matched_total, boundaries = 0, 0, 0, 0
        print(f"\n## lines written by: {writer.name}")
        for number in chosen[writer.name]:
            started = time.time()
            lengths = [len(w.written) for w in layout[number - 1]]
            words, _ = moves.plant_line(rng, lengths, thread.BASIC, writer)
            slots = [moves.Slot(w, moves.shapes_of(envelope.decompose_spellings((w,), rings=thread.RINGS), thread.BASIC), number) for w in words]
            written = {step.name: len(moves.solve_step(slots, thread.BASIC, step).written) for step in steps}
            free = moves.solve_free(slots, thread.BASIC)
            found, matched = planted_turns(free)
            print(f"line {number:2d}: {' '.join(words)}")
            print(f"   written: {', '.join(f'{name} {count}/{len(words)}' for name, count in written.items())}; {time.time() - started:.0f} s; free mode {free.moves} moves, turns matching the planted step {matched} of {len(found)}: {', '.join(found)}")
            for name, count in written.items():
                totals[name] += count
            words_total += len(words)
            found_total += len(found)
            matched_total += matched
            boundaries += len(words) - 1
        print(f"   total: {', '.join(f'{name} {count}/{words_total} ({count / words_total:.2f})' for name, count in totals.items())}")
        print(f"   free mode: {found_total} turns at {boundaries} word boundaries, {matched_total} match the planted step (disc and +90 in the arc)")


def planted_turns(solution: moves.FreeSolution) -> tuple[list[str], int]:
    """The free solution's turns, and how many are a turn of the right step: the disc turned since its last use by the step, +90 (or a sum of quarters) in the arc."""
    found, matched = [], 0
    last_use = {}
    for k in range(len(solution.slots)):
        shape = solution.shape(k)
        if shape is None:
            continue
        for d in solution.turned_before(k):
            part = solution.turn_of(k, d)
            if part is None:
                continue
            since = last_use.get(d, 0)
            quarters = sum(1 for j in range(since + 1, k + 1) if j % 4 == d)
            ok = quarters > 0 and inside_turn(part, 90.0 * quarters)
            matched += ok
            found.append(f"{k + 1}:d{d + 1} {thread.signed(part[0]):+.0f}..{thread.signed(part[0]) + part[1] - part[0]:+.0f}{' ok' if ok else ''}")
        for d, entry in enumerate(shape.entry):
            if entry is not None:
                last_use[d] = k
    return found, matched


def inside_turn(part: tuple[float, float], angle: float) -> bool:
    return (angle - part[0]) % 360 <= part[1] - part[0]


LAZY_GROUPINGS = (*thread.TWO_TURN_GROUPINGS, thread.BASIC, "12|34")
REFERENCES = (thread.BASIC, "12|34")
PLANTED = "12|3|4"
LAZY_DRAWS = 200
LAZY_SEED = 909
LAZY_LINES = (5, 13)
GAP_KINDS = ("space", "line", "paragraph")
STRENGTH = {"start": 3, "space": 0, "line": 1, "paragraph": 2}
NULLS = ("within", "lines", "dealt", "turned")
NULL_NAMES = {"within": "words shuffled in the line", "lines": "lines shuffled on the page", "dealt": "words dealt over the page", "turned": "arcs turned by word type"}
FREE_SECONDS = 30.0


@dataclass
class Text:
    """A page (or a plant) for the lazy reader: per line its words as (written, spellings), and which lines open a paragraph."""

    lines: list[list[tuple[str, tuple[str, ...]]]]
    opens: list[bool]

    def boundaries(self) -> list[str]:
        out = []
        for k, (line, opens) in enumerate(zip(self.lines, self.opens)):
            for i, _ in enumerate(line):
                out.append("space" if i else "start" if k == 0 else "paragraph" if opens else "line")
        return out

    def words(self) -> list[tuple[str, tuple[str, ...]]]:
        return [w for line in self.lines for w in line]


class TieBook:
    """The ties of every word type under a grouping, a side and a rule of ties, computed once (thread.greedy, then moves.readings)."""

    def __init__(self, rule: str) -> None:
        self.rule = rule
        self.raw: dict[tuple, list[thread.Composition]] = {}
        self.ties: dict[tuple, moves.Ties] = {}

    def variants(self, spellings: tuple[str, ...]) -> tuple[envelope.Variant, ...]:
        return envelope.decompose_spellings(spellings, rings=thread.RINGS)

    def found(self, spellings: tuple[str, ...], grouping: str, side: str, rule: str | None = None) -> list[thread.Composition]:
        key = (spellings, grouping, side, rule or self.rule)
        if key not in self.raw:
            self.raw[key] = thread.greedy(self.variants(spellings), side, grouping=grouping, ties=rule or self.rule)
        return self.raw[key]

    def of(self, spellings: tuple[str, ...], grouping: str, side: str) -> moves.Ties:
        key = (spellings, grouping, side)
        if key not in self.ties:
            self.ties[key] = moves.ties_of(moves.readings(self.found(spellings, grouping, side), grouping), moves.disc_count(grouping))
        return self.ties[key]


def lazy(args: argparse.Namespace) -> None:
    book = TieBook(args.rule)
    if args.plant:
        lazy_plants(args, book)
        return
    for page in args.page or ("f66r", "f58r"):
        lazy_page(page, args, book)


def page_text(page: str) -> tuple[Text, list[list[sources.Word]]]:
    his = sources.page(page)[0]
    lines = his.lines()
    starts = {paragraph[0][0].locus for paragraph in his.paragraphs if paragraph and paragraph[0]}
    text = Text([[(w.written, tuple(w.variants)) for w in line] for line in lines], [line[0].locus in starts for line in lines])
    return text, lines


def lazy_header(args: argparse.Namespace) -> None:
    print(f"# lazy reader (zadani_mene_disku 9 Nov 2026): ties of the greedy reader (box.wheel.thread.greedy, cuts wlr, one piece of an item, the decomposition under the grouping read), rule of ties {args.rule!r}")
    print("#   (lazy: every tie, the state breaks it; row: only ties whose one-letter pieces are signs of the row, after the greedy key, A3);")
    print("#   the state carried over the whole page: per disc the interval of its position since its last turn; a word is HELD when a tie fits the state,")
    print("#   else the fewest discs turn, then the least turn; readable = held and every fitting tie within one place of the row of each other on every disc it uses.")
    print("#   Per gap (the strongest boundary since the last word read: space, line break, paragraph break) without the reader's choice: whether no turn reads the next word")
    print("#   ('need' = it does not), and per disc whether a turn of that disc alone reads it by: none (0), neighbour (1 +- 0.5 places), quarter (17 +- 1), half (34 +- 1).")
    print(f"#   Nulls ({args.draws} draws each, the same code): {'; '.join(f'{k} = {v}' for k, v in NULL_NAMES.items())}. p>= = (1 + draws >= real) / (1 + draws).")
    print(f"#   Compared among the three groupings of three discs {', '.join(thread.TWO_TURN_GROUPINGS)}; {', '.join(REFERENCES)} are references (more and fewer degrees of freedom).")


def lazy_page(page: str, args: argparse.Namespace, book: TieBook) -> None:
    text, lines = page_text(page)
    started = time.time()
    lazy_header(args)
    print(f"\n# {page}: text {lines[0][0].source.name} ({lines[0][0].source.reading}), {len(lines)} lines, {len(text.words())} words, {sum(text.opens)} paragraphs")
    rng = np.random.default_rng(args.seed)
    sides = thread.GREEDY_SIDES
    results = {}
    progress = report.Progress(report.job_name(), total=len(LAZY_GROUPINGS) * len(sides), unit="grouping")
    for grouping in LAZY_GROUPINGS:
        for side in sides:
            results[grouping, side] = measured(text, book, grouping, side, rng, args.draws)
            progress.advance(1, f"{page} {grouping} {side}")
    progress.finish()
    print_summary(results)
    for (grouping, side), (real, nulls, _) in results.items():
        print_detail(grouping, side, real, nulls)
    print_free_bound(text, book, results)
    for number in args.line or LAZY_LINES:
        print_line(text, book, number, PLANTED, thread.LEFT)
    print_cracks(text, book)
    print(f"\n# {page}: {time.time() - started:.0f} s")


def measured(text: Text, book: TieBook, grouping: str, side: str, rng: np.random.Generator, draws: int, kinds: list[str] | None = None) -> tuple[dict, dict, list[moves.LazyWord]]:
    """The measures on the text and on every null, and the reading of the text."""
    n = moves.disc_count(grouping)
    words = text.words()
    bounds = text.boundaries()
    ties = [book.of(s, grouping, side) for _, s in words]
    read = moves.lazy_read(ties, n)
    real = lazy_measures(read, bounds, n)
    nulls = {name: [] for name in NULLS}
    lengths = [len(line) for line in text.lines]
    starts = np.cumsum([0] + lengths)
    types = sorted({s for _, s in words})
    for _ in range(draws):
        within = np.concatenate([starts[k] + rng.permutation(lengths[k]) for k in range(len(lengths))]).astype(int)
        order = rng.permutation(len(lengths))
        lined = np.concatenate([np.arange(starts[k], starts[k + 1]) for k in order]).astype(int)
        lined_bounds = Text([text.lines[k] for k in order], text.opens).boundaries()
        dealt = rng.permutation(len(words))
        turns = {s: rng.uniform(0, 360, n) for s in types}
        for name, seq, b in (("within", within, bounds), ("lines", lined, lined_bounds), ("dealt", dealt, bounds)):
            nulls[name].append(lazy_measures(moves.lazy_read([ties[i] for i in seq], n), b, n))
        nulls["turned"].append(lazy_measures(moves.lazy_read([t.turned(turns[s]) for t, (_, s) in zip(ties, words)], n), bounds, n))
    return real, nulls, read


def lazy_measures(read: list[moves.LazyWord], bounds: list[str], n: int) -> dict[str, float]:
    total = len(read)
    out = {
        "readable": sum(w.kind == moves.HELD and not w.ambiguous for w in read) / total,
        "held": sum(w.kind == moves.HELD for w in read) / total,
        "crack": sum(w.kind == moves.CRACK for w in read) / total,
    }
    gaps = {kind: [] for kind in GAP_KINDS}
    strongest = None
    for word, bound in zip(read, bounds):
        strongest = bound if strongest is None or STRENGTH[bound] > STRENGTH[strongest] else strongest
        if word.kind == moves.CRACK:
            continue
        if strongest != "start":
            gaps[strongest].append(word)
        strongest = None
    for kind, found in gaps.items():
        size = max(1, len(found))
        out[f"gaps {kind}"] = len(found)
        out[f"need {kind}"] = sum(not w.held for w in found) / size
        for d in range(n):
            out[f"turns {kind} d{d + 1}"] = sum(d in w.turned() for w in found) / size
            for i, (window, _, _) in enumerate(moves.TURN_WINDOWS):
                out[f"{kind} d{d + 1} {window}"] = sum(w.alone[d][i] for w in found) / size
    return out


def p_at_least(real: float, drawn: list[float]) -> float:
    return (1 + sum(x >= real - 1e-12 for x in drawn)) / (1 + len(drawn))


def p_at_most(real: float, drawn: list[float]) -> float:
    return (1 + sum(x <= real + 1e-12 for x in drawn)) / (1 + len(drawn))


def against(key: str, real: dict, nulls: dict) -> str:
    parts = []
    for name in NULLS:
        drawn = [x[key] for x in nulls[name]]
        if drawn:
            parts.append(f"{name} {np.median(drawn):.3f} p>={p_at_least(real[key], drawn):.3f} p<={p_at_most(real[key], drawn):.3f}")
    return f"{real[key]:.3f}" + (" | " + "; ".join(parts) if parts else "")


def print_summary(results: dict) -> None:
    print("\n## summary (left = the greedy reader from the left, right = its mirror); value | null median and p per null")
    for key in ("readable", "held", "crack", *(f"need {kind}" for kind in GAP_KINDS)):
        print(f"\n### {key}")
        for (grouping, side), (real, nulls, _) in results.items():
            mark = " (reference)" if grouping in REFERENCES else ""
            print(f"   {grouping:8s} {side:5s} {against(key, real, nulls)}{mark}")
    print("\n### gaps per kind (left): " + "; ".join(f"{g} " + ", ".join(f"{k} {int(real[f'gaps {k}'])}" for k in GAP_KINDS) for (g, s), (real, _, _) in results.items() if s == thread.LEFT))


def print_detail(grouping: str, side: str, real: dict, nulls: dict) -> None:
    n = moves.disc_count(grouping)
    print(f"\n## {grouping} {side}: per gap kind and disc (discs {', '.join('+'.join(ring_name(r) for r in d) for d in disc.disc_rings(grouping))})")
    for kind in GAP_KINDS:
        print(f"   {kind} ({int(real[f'gaps {kind}'])} gaps): need {against(f'need {kind}', real, nulls)}")
        for d in range(n):
            print(f"      d{d + 1} the reader turns it: {against(f'turns {kind} d{d + 1}', real, nulls)}")
            for window, _, _ in moves.TURN_WINDOWS:
                print(f"      d{d + 1} alone, {window:9s} possible: {against(f'{kind} d{d + 1} {window}', real, nulls)}")


def shapes_from(book: TieBook, spellings: tuple[str, ...], grouping: str, side: str) -> list[moves.Shape]:
    variants = {v.number: v for v in book.variants(spellings)}
    found = []
    for c in book.found(spellings, grouping, side):
        box = c.discs(grouping)
        if box is not None:
            found.append(moves.Shape(variants[c.variant], c.bounds, c.spots, box, box))
    return moves.prune(found, moves.disc_count(grouping))


def free_within(slots: list[moves.Slot], grouping: str) -> int | None:
    """The fewest moves of a line (solve_free), None when it takes more than FREE_SECONDS."""
    signal.signal(signal.SIGALRM, too_slow)
    signal.setitimer(signal.ITIMER_REAL, FREE_SECONDS)
    try:
        found = moves.solve_free(slots, grouping).moves
        signal.setitimer(signal.ITIMER_REAL, 0)
        return found
    except TooSlow:
        return None


def print_free_bound(text: Text, book: TieBook, results: dict) -> None:
    print(f"\n## per line (left): the lazy reader's turns at the spaces of the line against the lower bound, the fewest moves of the line (solve_free over the same ties, the setting at the line's start free; None = over {FREE_SECONDS:.0f} s)")
    for grouping in LAZY_GROUPINGS:
        read = results[grouping, thread.LEFT][2]
        at, rows, lazy_total, bound_total = 0, [], 0, 0
        for number, line in enumerate(text.lines, 1):
            here = read[at : at + len(line)]
            at += len(line)
            turns = sum(len(w.turns) for w in here[1:])
            slots = [moves.Slot(written, shapes_from(book, s, grouping, thread.LEFT), number) for written, s in line]
            bound = free_within(slots, grouping)
            rows.append(f"{number}:{turns}/{'-' if bound is None else bound}")
            if bound is not None:
                lazy_total += turns
                bound_total += bound
        print(f"   {grouping:8s} lazy/bound per line: {' '.join(rows)}; total over lines with a bound {lazy_total} / {bound_total}")


def print_line(text: Text, book: TieBook, number: int, grouping: str, side: str) -> None:
    n = moves.disc_count(grouping)
    words = text.words()
    first = sum(len(line) for line in text.lines[: number - 1])
    read = moves.lazy_read([book.of(s, grouping, side) for _, s in words[: first + len(text.lines[number - 1])]], n, detail=True)
    print(f"\n## line {number} word by word under {grouping} ({side}), the state carried from the start of the page; positions as what lies under the thread")
    for k in range(first, first + len(text.lines[number - 1])):
        written, _ = words[k]
        word = read[k]
        if word.kind == moves.CRACK:
            print(f"{k - first + 1:2d} {written:14s} CRACK: {crack_reason(book, words[k][1], grouping, side)}")
            continue
        for d, arcs in word.turns:
            print(f"   -- disc {d + 1} turns {', '.join(moves.turn_text(a) for a in arcs)}")
        label = "held" if word.kind == moves.HELD else "turned"
        label += ", AMBIGUOUS" if word.ambiguous else ""
        print(f"{k - first + 1:2d} {written:14s} {label} ({word.candidates} candidates): {described(book, words[k][1], word.reading.composition)}")
        alone = "; ".join(f"d{d + 1} " + (", ".join(f"{thread.signed(a[0]) / thread.CLICK:+.1f}..{(thread.signed(a[0]) + a[1] - a[0]) / thread.CLICK:+.1f}" for a in arcs) or "-") for d, arcs in enumerate(word.arcs))
        print(f"     one disc alone reads it by (places of the row): {alone}")
        middles = tuple(moves.middle(part) for part in word.states[0])
        print(f"     under the thread: {moves.wheel_state(middles, grouping).describe()}")


def crack_reason(book: TieBook, spellings: tuple[str, ...], grouping: str, side: str) -> str:
    if not book.variants(spellings):
        return "no variant of the canon is made of pieces of the wheel"
    lazy_ties = book.found(spellings, grouping, side, thread.LAZY)
    if not lazy_ties:
        return f"no composition from one position under {grouping}"
    singles = sorted({f"{sp.letters[0]} r{sp.ring}" for c in lazy_ties for sp in c.spots if len(sp.letters) == 1 and sp.ring != 2})
    return f"A3: every greedy tie takes a single letter off a ring other than the row ({', '.join(singles)}); e.g. {described(book, spellings, lazy_ties[0])}"


def print_cracks(text: Text, book: TieBook) -> None:
    print(f"\n## cracks (left; no tie under the grouping), word: reason")
    for grouping in LAZY_GROUPINGS:
        found = collections.Counter(w for w, s in text.words() if not book.found(s, grouping, thread.LEFT))
        print(f"   {grouping:8s} {sum(found.values())} words: {', '.join(f'{w}' + (f' x{c}' if c > 1 else '') for w, c in found.most_common())}")
    print(f"   reasons under {PLANTED}:")
    seen = set()
    for written, s in text.words():
        if s in seen or book.found(s, PLANTED, thread.LEFT):
            continue
        seen.add(s)
        print(f"      {written}: {crack_reason(book, s, PLANTED, thread.LEFT)}")


def described(book: TieBook, spellings: tuple[str, ...], composition: thread.Composition) -> str:
    variant = next(v for v in book.variants(spellings) if v.number == composition.variant)
    return composition.describe(variant.letters)


def round_robin_three(k: int) -> tuple[float, ...]:
    return tuple(90.0 if d == k % 3 else 0.0 for d in range(3))


P_STEP = moves.Step("P-step: before word k disc k mod 3 turns a quarter (+90), the others stand", round_robin_three)
P_FREE = moves.Step("P-free: every disc a new position before every word", lambda k: (None,) * 3)
RECOVERY_GATE = 0.8
FREE_P = 0.01


def lazy_plants(args: argparse.Namespace, book: TieBook) -> None:
    layout, _ = page_text("f66r")
    lazy_header(args)
    plants = {"step": P_STEP, "free": P_FREE}
    chosen = [args.plant] if args.plant != "both" else list(plants)
    print(f"\n# plants in the layout of f66r (his reading: word lengths of its {len(layout.lines)} lines, its paragraphs), written under {PLANTED}, every line from a drawn start;")
    print(f"#   pieces per word as on f66r {moves.PLANT_PIECES}, slips {moves.SLIP}, no filler; the scribe writes for the reader: a word is taken only when the greedy reader")
    print(f"#   from the left under {PLANTED} with the rule {args.rule!r} returns its planted pieces among its ties (rejection, before the slip); seed {args.seed}")
    print("# criteria (before the run):")
    print(f"#   gate, P-step under {PLANTED} left: on every word that uses disc d (not its first use in a line) the reader's turn of d holds the sum of the planted turns of d")
    print(f"#     since its last use (no turn of d when that sum is 0) on >= {RECOVERY_GATE} of these uses; apart: the disc turned and the reader moved nothing, the reader moved another disc;")
    print(f"#   tool check (not a gate): {PLANTED} reads more words held than 1|23|4 and 1|2|34 on P-step;")
    print(f"#   P-free: readable below P-step, and no 'alone' window (neighbour, quarter, half; any disc, spaces) above the nulls dealt and turned at p>= < {FREE_P}.")
    print("# prediction Opus 18:24: recovery about 0.6, the loss mostly 'the disc turned, the reader moved nothing'. Fable: below 0.5 of the gaps.")
    readable = {}
    for name in chosen:
        step = plants[name]
        rng = np.random.default_rng(args.seed + (0 if name == "step" else 1))
        tally = collections.Counter()

        def accept(text: str, pieces: tuple) -> bool:
            ok = any(c.spots == pieces for c in book.found((text,), PLANTED, thread.LEFT))
            tally[ok] += 1
            return ok

        started = time.time()
        lines, at, pieces = [], [], []
        for line in layout.lines:
            w, a, p = moves.planted_line(rng, [len(x) for x, _ in line], PLANTED, step, accept=accept)
            lines.append(w)
            at += a
            pieces += p
        text = Text([[(x, (x,)) for x in line] for line in lines], layout.opens)
        print(f"\n# {step.name}: written in {time.time() - started:.0f} s; the reader accepted {tally[True]} of {tally[True] + tally[False]} drawn words ({tally[True] / max(1, tally[True] + tally[False]):.2f})")
        for number, line in enumerate(lines, 1):
            print(f"   {number:2d} {' '.join(line)}")
        results = {}
        progress = report.Progress(report.job_name(), total=len(LAZY_GROUPINGS), unit="grouping")
        for grouping in LAZY_GROUPINGS:
            results[grouping, thread.LEFT] = measured(text, book, grouping, thread.LEFT, np.random.default_rng(args.seed + 7), args.draws)
            progress.advance(1, f"{name} {grouping}")
        progress.finish()
        print_summary(results)
        for (grouping, side), (real, nulls, _) in results.items():
            print_detail(grouping, side, real, nulls)
        held = {g: results[g, thread.LEFT][0]["held"] for g in LAZY_GROUPINGS}
        readable[name] = results[PLANTED, thread.LEFT][0]["readable"]
        print(f"\n## tool check: held {', '.join(f'{g} {held[g]:.3f}' for g in LAZY_GROUPINGS)}; {PLANTED} above 1|23|4 and 1|2|34: {held[PLANTED] > held['1|23|4'] and held[PLANTED] > held['1|2|34']}")
        detail = moves.lazy_read([book.of(sp, PLANTED, thread.LEFT) for _, sp in text.words()], moves.disc_count(PLANTED), detail=True)
        print_recovery(detail, pieces, at, [len(line) for line in lines])
        if name == "free":
            real, nulls, _ = results[PLANTED, thread.LEFT]
            sticking = [f"{key} {null} p>={p_at_least(real[key], [x[key] for x in nulls[null]]):.3f}" for key in real if key.startswith("space d") and not key.endswith("none") for null in ("dealt", "turned") if p_at_least(real[key], [x[key] for x in nulls[null]]) < FREE_P]
            print(f"## P-free: windows above the nulls at p>= < {FREE_P}: {', '.join(sticking) or 'none'}")
        for number in LAZY_LINES:
            print_line(text, book, number, PLANTED, thread.LEFT)
    if len(readable) == 2:
        print(f"\n## P-free readable {readable['free']:.3f} against P-step {readable['step']:.3f}: falls {readable['free'] < readable['step']}")


def print_recovery(read: list[moves.LazyWord], pieces: list[tuple], at: list[tuple[float, ...]], lengths: list[int]) -> None:
    """The gate: per use of a disc (not its first in a line), does the reader's turn hold the planted sum since the last use."""
    of = thread.ring_disc(PLANTED)
    tally = collections.Counter()
    k = 0
    for length in lengths:
        last: dict[int, int] = {}
        for _ in range(length):
            word = read[k]
            turned = dict(word.turns)
            for d in sorted({of[spot.ring] for spot in pieces[k]}):
                if d in last:
                    planted = (at[last[d]][d] - at[k][d]) % 360
                    moved = 1e-6 < planted < 360 - 1e-6
                    if d in turned:
                        hit = any(moves.window_hits(np.array([a[0]]), np.array([a[1] - a[0]]), planted, planted)[0] for a in turned[d])
                        tally["recovered" if moved and hit else "turned d, wrong size" if moved else "stood, the reader turned d"] += 1
                    elif not moved:
                        tally["recovered"] += 1
                    else:
                        tally["turned, the reader moved nothing" if not word.turns else "turned, the reader moved another disc"] += 1
                    tally["uses"] += 1
                    tally["turned uses"] += moved
                    if moved:
                        inside = any(moves.window_hits(np.array([a[0]]), np.array([a[1] - a[0]]), planted, planted)[0] for a in word.arcs[d]) if word.arcs else False
                        tally["free: " + ("the planted turn in the set, no turn does not read" if inside and not word.held else "the planted turn in the set, no turn reads too" if inside else "the planted turn not in the set")] += 1
                last[d] = k
            k += 1
    uses = max(1, tally["uses"])
    parts = ", ".join(f"{key} {tally[key]} ({tally[key] / uses:.2f})" for key in ("recovered", "turned, the reader moved nothing", "turned, the reader moved another disc", "turned d, wrong size", "stood, the reader turned d"))
    print(f"\n## gate (recovery by uses of a disc, {PLANTED} left): {tally['uses']} uses ({tally['turned uses']} after a planted turn): {parts}; passes (>= {RECOVERY_GATE}): {tally['recovered'] / uses >= RECOVERY_GATE}")
    free = ", ".join(f"{key[6:]} {value} ({value / max(1, tally['turned uses']):.2f})" for key, value in sorted(tally.items()) if key.startswith("free: "))
    print(f"   without the reader's choice (diagnostic, the reader's state before the word): of the {tally['turned uses']} uses after a planted turn, the turns of that disc alone that read the word: {free}")


if __name__ == "__main__":
    main()
