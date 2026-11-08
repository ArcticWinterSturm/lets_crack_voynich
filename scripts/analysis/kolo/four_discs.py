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
       named). The words no division spells even under 1|2|3|4, with the shape of the fewest turns inside the word
       (box.wheel.moves.inner_shapes: which disc needs a second position) or none with two turns; the words only four
       discs spell. Uncertain spaces are not here: box.sources does not carry the separators of a line. The
       inventory of cracks of the second kind: a word the book has nowhere else that no cut in two makes of book
       words, by skeleton: a glued glyph (one or two letters) in front of or behind a book word, two book words of
       two letters or more, other; every occurrence on the page. f66r: per line the sign of the column (the sign
       nearest the line on the scan) against the words of the line that begin with a glyph glued to a book word.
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

import numpy as np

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
    elif args.command == "data":
        data_pages(args)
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
    data_parser = commands.add_parser("data", help="per word: one position under each grouping, in which division")
    data_parser.add_argument("--page", action="append", help="default f66r, f58r")
    plant_parser = commands.add_parser("plant", help="the check of the tool on lines written by a known step")
    plant_parser.add_argument("--lines", default=",".join(map(str, PLANT_LINES)), help="lines of f66r whose word lengths the plant by the step takes")
    plant_parser.add_argument("--free-lines", default=",".join(map(str, FREE_PLANT_LINES)), help="the same for the plant written freely (fewer: a step solves them slowly)")
    plant_parser.add_argument("--seed", type=int, default=PLANT_SEED)
    return parser.parse_args()


def page_lines(page: str) -> list[list[sources.Word]]:
    if page == "f66r":
        return f66r.lines("paper")
    return sources.page(page)[0].lines()


def slots_of(words: list[sources.Word], grouping: str, line: int) -> list[moves.Slot]:
    return [moves.Slot(w.written, moves.shapes_of(envelope.decompose(w).variants, grouping), line) for w in words]


def walk(args: argparse.Namespace) -> None:
    lines = page_lines(args.page)
    groupings = tuple(args.grouping or GROUPINGS)
    print(f"# {args.page}, text {lines[0][0].source.name} ({lines[0][0].source.reading}); cuts wlr, every variant of the canon; free mode = the fewest moves between words, then pieces")
    page = [w for line in lines for w in line]
    for number in args.line:
        words = lines[number - 1]
        print(f"\n# line {number} ({words[0].locus}): {' '.join(w.written for w in words)}")
        for grouping in groupings:
            walk_line(words, number, grouping, args.holds)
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


def walk_line(words: list[sources.Word], number: int, grouping: str, holds: bool) -> None:
    started = time.time()
    slots = slots_of(words, grouping, number)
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


if __name__ == "__main__":
    main()
