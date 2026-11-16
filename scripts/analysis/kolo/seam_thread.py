"""
Does one thread give the seam of two words on ring 4 and the start of the next word on ring 3, and at which turn
of the two rings against each other?

The rule: the thread stands at a border X|Y of two neighbouring items of the seam ring (X the last sign of an item,
Y the first sign of the next one). The word before ends in X, and the next word begins with the `length` signs the
word ring has from the same thread on (the first of them Y; the run along the word ring does not mind where an item
ends, box.wheel.blocks). The turn of the word ring against the seam ring is not known, so every turn (1 degree) is
tried, and the turn that writes the most is looked for.

Measure   for every turn: the kinds of seam of the text (X and the first `length` signs of the next word) the rule
          writes at some place of the thread, and the seams of the text of those kinds (tokens). The peak over the
          turns, and how far it stands above the mean over the turns (peak - mean).
Null      the items of the rings, each with the gap in front of it, dealt in a new order (`--deals` wheels, the same
          code). `nulls`: both rings dealt, or one of them kept as drawn.
Angles    a ring is counted from its own start, the end of its last item, so a turn is LOCAL: at the local turn t
          the thread at the angle a on the seam ring stands on the word ring at a + t + (start of the word ring -
          start of the seam ring). Every line gives both: the local turn and that shift on the wheel as drawn.
Words     `pages`: f66r, f58r, f49v, f85r1 in RemoteFox's reading; `A`, `B`: the pages of the ZL transcription in
          Currier's language A or B outside those four; `all`: the three together (analysis.kolo.ring_windows). A
          word is its first spelling in the signs of the wheel; a bench with a gallows is read as the bare gallows
          (what is merged); a word with a sign the wheel does not have is left out. `lines` tries every spelling.
Control   the other pair of rings (`--word-ring 1`) and `--mirror` (the end of the word before as the run of the
          word ring that ENDS at the thread) measured by the same code; `index`: the same turn looked for without
          any text. tests/analysis/test_seam_thread.py, tests/box/wheel/test_blocks.py. No planted text: the
          measure is a look for a candidate turn, not a verdict on the rule.

Commands
  turns   the measure for every turn, with the deals.
  kinds   the kinds of seam written at one turn and what lies against what on the two rings.
  nulls   which ring carries the peak: both rings dealt, the seam ring alone, the word ring alone.
  lines   one turn, not changed, along the lines of the four pages: `=n` the thread reads n signs of the next word
          (2 or more), `.` the seam stands at a border of the seam ring but the word ring reads less than two signs
          there, no mark: the seam stands at no border of the seam ring.
  index   no text: the items of ring A whose first sign starts within `--reach` degrees of the start of the same
          sign on ring B, for every turn (half a degree), against the deals.
  offer   what the drawing alone offers and what the single signs alone give. For every turn the kinds of seam the
          two rings offer with no text (a border X|Y of the seam ring over a run of `length` signs of the word ring
          that begins with Y), against the deals; the seams of the text of the offered kinds; and the seams the
          counts of the ends and the starts of words alone would give (the words that end in X times the words
          that begin with the run over the number of words). A peak of the measure is a find about the text only
          when the text writes the offered kinds more than those counts give.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py turns --words all,pages,A,B --lengths 2,3 --deals 200
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py turns --words all --word-ring 1 --lengths 2,3 --deals 100
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py turns --words all --lengths 2,3 --deals 200 --mirror --turn 59
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py kinds --words all --length 2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py nulls --words all --length 2 --deals 1000
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py lines --turn 59
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py index --reach 3 --deals 1000
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/seam_thread.py offer --words all --length 2 --deals 500
"""

from __future__ import annotations

import sys
import random
import argparse
import collections

import numpy as np

from box.wheel import blocks
from analysis.kolo import line_ways
from analysis.kolo import ring_windows
from analysis.kolo.knife_sieve import Text

SEAM_RING = 4
WORD_RING = 3
HALF_STEPS = 720
SHOWN_TURNS = 8

Seams = collections.Counter


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("turns", "kinds", "nulls", "lines", "index", "offer"):
        command = commands.add_parser(name)
        command.add_argument("--seam-ring", type=int, default=SEAM_RING)
        command.add_argument("--word-ring", type=int, default=WORD_RING)
    for name in ("turns", "kinds", "nulls"):
        commands.choices[name].add_argument("--words", default="all")
        commands.choices[name].add_argument("--mirror", action="store_true")
    for name in ("turns", "nulls", "index", "offer"):
        commands.choices[name].add_argument("--deals", type=int, default=200)
    for name in ("kinds", "nulls", "offer"):
        commands.choices[name].add_argument("--length", type=int, default=2)
    commands.choices["offer"].add_argument("--words", default="all")
    commands.choices["offer"].add_argument("--turn", type=int, default=None)
    commands.choices["turns"].add_argument("--lengths", default="2,3")
    commands.choices["turns"].add_argument("--turn", type=int, default=None)
    commands.choices["kinds"].add_argument("--turn", type=int, default=None)
    commands.choices["lines"].add_argument("--turn", type=int, required=True)
    commands.choices["lines"].add_argument("--pages", default=",".join(ring_windows.PAGES))
    commands.choices["index"].add_argument("--reach", type=float, default=3.0)
    args = parser.parse_args()
    print(angles_note(args.seam_ring, args.word_ring))
    {"turns": turns, "kinds": kinds, "nulls": nulls, "lines": lines, "index": index, "offer": offer}[args.command](args)


def turns(args: argparse.Namespace) -> None:
    """The measure for every turn of the word ring against the seam ring, the drawn wheel and the deals."""
    drawn = {ring: blocks.blocks_of(ring) for ring in (args.seam_ring, args.word_ring)}
    wheels = [drawn] + [blocks.dealt(drawn, random.Random(seed)) for seed in range(args.deals)]
    shift = shift_of(args.seam_ring, args.word_ring)
    for which in args.words.split(","):
        for length in [int(one) for one in args.lengths.split(",")]:
            seams = seams_of(which, length, args.mirror)
            found = np.array([written_by_turn(seams, wheel[args.seam_ring], wheel[args.word_ring], args.mirror) for wheel in wheels])
            for number, name in enumerate(("kinds", "tokens")):
                rows = found[:, number]
                peak, mean = rows.max(1), rows.mean(1)
                sharp = peak - mean
                at = int(rows[0].argmax())
                print(
                    f"{which} seam ring {args.seam_ring}, word ring {args.word_ring}, {length} signs{', mirror' if args.mirror else ''}, {name}"
                    f" | peak {peak[0]:.0f} at local turn {at} (shift {(at + shift) % 360:.2f}), at {(at + 1) % blocks.GRID}: {rows[0][(at + 1) % blocks.GRID]:.0f}, at turn 0: {rows[0][0]:.0f}, mean {mean[0]:.1f}"
                    f" | deals: peak {peak[1:].mean():.1f} ({peak[1:].min():.0f}-{peak[1:].max():.0f}), mean {mean[1:].mean():.1f}, at least as high {int((peak[1:] >= peak[0]).sum())}/{args.deals}"
                    f" | peak - mean {sharp[0]:.1f} against {sharp[1:].mean():.1f} ({sharp[1:].min():.1f}-{sharp[1:].max():.1f}), at least as sharp {int((sharp[1:] >= sharp[0]).sum())}/{args.deals}",
                    flush=True,
                )
                if args.turn is not None:
                    value = rows[0][args.turn]
                    print(f"   at local turn {args.turn}: {value:.0f}, turns with more {int((rows[0] > value).sum())}, turns with as much or more {int((rows[0] >= value).sum())} of {blocks.GRID}")


def kinds(args: argparse.Namespace) -> None:
    """The kinds of seam written at one turn (the peak of the kinds when not given), with the places on both rings."""
    seam_blocks, word_blocks = blocks.blocks_of(args.seam_ring), blocks.blocks_of(args.word_ring)
    seams = seams_of(args.words, args.length, args.mirror)
    turn = args.turn if args.turn is not None else int(written_by_turn(seams, seam_blocks, word_blocks, args.mirror)[0].argmax())
    shift = shift_of(args.seam_ring, args.word_ring)
    borders = blocks.borders_of(seam_blocks)
    word_ring = blocks.laid(word_blocks)
    runs = blocks.runs_of(word_ring, args.mirror)
    origins = blocks.origin_of(args.seam_ring), blocks.origin_of(args.word_ring)
    print(f"{args.words}, {args.length} signs{', mirror' if args.mirror else ''}, local turn {turn} (shift {(turn + shift) % 360:.2f})")
    print(
        f"seam | times in the text | border of ring {args.seam_ring} (item · item, the arc of the thread on the wheel) | over ring {args.word_ring} (the item the run stands in, the arc of the thread on the wheel)"
    )
    rows = []
    for (pair, run), count in seams.items():
        met = [(border, place) for border in borders.get(pair, ()) for place in runs.get(run, ()) if blocks.turns_of([border], [place])[turn]]
        if met:
            rows.append((count, pair, run, met))
    for count, pair, run, met in sorted(rows, key=lambda row: -row[0]):
        seam = f"{''.join(run)}|{pair[1]}" if args.mirror else f"{pair[0]}|{''.join(run)}"
        places = "; ".join(f"{border_name(seam_blocks, border, origins[0])} | {run_name(word_blocks, word_ring, place, len(run), args.mirror, origins[1])}" for border, place in met)
        print(f"{seam:10s} | {count:5d} | {places}")
    print(f"{len(rows)} kinds, {sum(row[0] for row in rows)} seams of the text")


def nulls(args: argparse.Namespace) -> None:
    """Which ring carries the peak: the deals with both rings dealt, and with one of them kept as drawn."""
    seams = seams_of(args.words, args.length, args.mirror)
    drawn = {ring: blocks.blocks_of(ring) for ring in (args.seam_ring, args.word_ring)}
    own = written_by_turn(seams, drawn[args.seam_ring], drawn[args.word_ring], args.mirror)
    shift = shift_of(args.seam_ring, args.word_ring)
    found = collections.defaultdict(list)
    for seed in range(args.deals):
        for name, keep in (("both dealt", None), ("seam ring dealt", args.word_ring), ("word ring dealt", args.seam_ring)):
            wheel = blocks.dealt(drawn, random.Random(seed))
            if keep is not None:
                wheel[keep] = drawn[keep]
            found[name].append(written_by_turn(seams, wheel[args.seam_ring], wheel[args.word_ring], args.mirror))
    for number, weight in enumerate(("kinds", "tokens")):
        row = own[number]
        print(
            f"{args.words} seam ring {args.seam_ring}, word ring {args.word_ring}, {args.length} signs{', mirror' if args.mirror else ''}, {weight}"
            f" | drawn peak {row.max():.0f} at local turn {row.argmax()} (shift {(row.argmax() + shift) % 360:.2f}), mean {row.mean():.1f}"
        )
        for name, wheels in found.items():
            rows = np.array(wheels)[:, number]
            peaks, sharp = rows.max(1), rows.max(1) - rows.mean(1)
            print(
                f"   {name:15s} | peak {peaks.mean():.1f} ({peaks.min():.0f}-{peaks.max():.0f}), at least as high {int((peaks >= row.max()).sum())}/{args.deals}"
                f" | peak - mean at least as sharp {int((sharp >= row.max() - row.mean()).sum())}/{args.deals}",
                flush=True,
            )


def lines(args: argparse.Namespace) -> None:
    """One turn along the lines: every seam with the signs of the next word the thread reads there."""
    borders = blocks.borders_of(blocks.blocks_of(args.seam_ring))
    begins = blocks.runs_of(blocks.laid(blocks.blocks_of(args.word_ring)), False)
    shift = shift_of(args.seam_ring, args.word_ring)
    known: dict[tuple, np.ndarray] = {}
    at_turn, any_turn = collections.Counter(), collections.Counter()
    every = np.zeros(blocks.GRID, dtype=int)
    for page in args.pages.split(","):
        text = line_ways.read_through(Text.of([page], benches=True), "bare")
        print(f"--- {page}")
        for number, line in enumerate(text.lines, start=1):
            words = [(text.words[token], text.types[text.type_of[token]]) for token in line]
            shown = [words[0][0]] if words else []
            for (_, before), (written, spellings) in zip(words, words[1:]):
                at_turn["seams"] += 1
                any_turn["seams"] += 1
                if not before or not spellings:
                    shown.append(written)
                    continue

                read = np.max([signs_read(first[-1], second, borders, begins, known) for first in before for second in spellings], axis=0)
                for totals, best in ((at_turn, read[args.turn]), (any_turn, read.max())):
                    totals[f"at a border of ring {args.seam_ring}"] += int(best >= 0)
                    totals["two signs or more"] += int(best >= 2)
                    totals["three signs or more"] += int(best >= 3)
                every += read >= 2
                best = read[args.turn]
                shown.append(written + (f"={best}" if best >= 2 else "." if best >= 0 else ""))
            print(f"{number:3d}  {' '.join(shown)}")
        print()
    print(f"local turn {args.turn} (shift {(args.turn + shift) % 360:.2f})", dict(at_turn))
    print("any turn (the most a seam can read)", dict(any_turn))
    best_turns = [(int(turn), int(every[turn])) for turn in np.argsort(-every, kind="stable")[:SHOWN_TURNS]]
    print(f"seams read with two signs or more by local turn: at {args.turn}: {every[args.turn]}, mean {every.mean():.1f}, the best turns {best_turns}")


def index(args: argparse.Namespace) -> None:
    """No text: is the seam ring an index of the word ring at some turn?"""
    first, second = args.seam_ring, args.word_ring
    drawn = {ring: blocks.blocks_of(ring) for ring in (first, second)}
    wheels = [drawn] + [blocks.dealt(drawn, random.Random(seed)) for seed in range(args.deals)]
    shift = shift_of(first, second)
    for name, only_items in (("any sign of B", False), ("item starts of B", True)):
        found = np.array([matched(starts(wheel[first], True), starts(wheel[second], only_items), args.reach) for wheel in wheels])
        peak = found.max(1)
        at = found[0].argmax() / 2
        print(
            f"ring {first} over ring {second}, within {args.reach} degrees, {name} | {len(drawn[first])} items | peak {peak[0]} at local turn {at:.1f} (shift {(at + shift) % 360:.2f})"
            f" | deals: peak {peak[1:].mean():.2f} ({peak[1:].min()}-{peak[1:].max()}) | deals with a peak at least as high {int((peak[1:] >= peak[0]).sum())}/{args.deals}"
        )
        print("   local turns with the peak or one less:", [turn / 2 for turn in range(HALF_STEPS) if found[0][turn] >= peak[0] - 1][:40])


def offer(args: argparse.Namespace) -> None:
    """The kinds of seam the drawing offers at every turn, what the text writes of them and what the single signs alone give."""
    words = [one.spellings[0] for one in ring_windows.running(args.words)]
    seams = seams_of(args.words, args.length)
    last = collections.Counter(word[-1] for word in words)
    begin = collections.Counter(word[: args.length] for word in words if len(word) >= args.length)
    drawn = {ring: blocks.blocks_of(ring) for ring in (args.seam_ring, args.word_ring)}
    own = offered(drawn[args.seam_ring], drawn[args.word_ring], args.length)
    shift = shift_of(args.seam_ring, args.word_ring)
    kinds = sum(own.values())
    written = sum(met * seams[kind] for kind, met in own.items())
    expected = sum(met * last[pair[0]] * begin[run] / len(words) for (pair, run), met in own.items())
    peaks = np.array([sum(offered(wheel[args.seam_ring], wheel[args.word_ring], args.length).values()).max() for wheel in (blocks.dealt(drawn, random.Random(seed)) for seed in range(args.deals))])
    turn = args.turn if args.turn is not None else int(kinds.argmax())
    print(
        f"{args.words} seam ring {args.seam_ring}, word ring {args.word_ring}, {args.length} signs, kinds offered with no text"
        f" | peak {kinds.max()} at local turn {int(kinds.argmax())} (shift {(int(kinds.argmax()) + shift) % 360:.2f}), mean {kinds.mean():.1f}"
        f" | deals: peak {peaks.mean():.2f} ({peaks.min()}-{peaks.max()}), at least as high {int((peaks >= kinds.max()).sum())}/{args.deals}"
    )
    print(f"all turns: seams written {written.sum():.0f}, expected from the ends and the starts of words {expected.sum():.0f}, written / expected {written.sum() / expected.sum():.3f}")
    print(f"local turn {turn} (shift {(turn + shift) % 360:.2f}): {kinds[turn]} kinds offered, {sum(1 for kind, met in own.items() if met[turn] and seams[kind])} of them written by the text")
    print("seam | written | expected")
    for (pair, run), met in sorted(own.items(), key=lambda one: -seams[one[0]]):
        if met[turn]:
            print(f"{pair[0]}|{''.join(run):8s} | {seams[(pair, run)]:5d} | {last[pair[0]] * begin[run] / len(words):7.1f}")
    print(f"seams written {written[turn]:.0f}, expected {expected[turn]:.0f}, written / expected {written[turn] / expected[turn]:.3f}")


def offered(seam_blocks: list[blocks.Block], word_blocks: list[blocks.Block], length: int) -> dict[tuple, np.ndarray]:
    """
    Every kind of seam the two rings can write with no text looked at: a border X|Y of the seam ring and a run of
    `length` signs of the word ring that begins with Y, with the turns at which one thread stands at both.
    """
    runs = blocks.runs_of(blocks.laid(word_blocks), False, length)
    out = {}
    for pair, on_seam in blocks.borders_of(seam_blocks).items():
        for run, on_word in runs.items():
            if len(run) == length and run[0] == pair[1]:
                out[(pair, run)] = blocks.turns_of(on_seam, on_word)
    return out


def seams_of(which: str, length: int, mirror: bool = False) -> Seams:
    """
    The seams of the running text by kind: the border they need (the last sign of a word, the first sign of the
    next) and the run the word ring must have at the thread, the first `length` signs of the next word (`mirror`:
    the last `length` signs of the word before).
    """
    words = [one.spellings[0] for one in ring_windows.running(which)]
    if mirror:
        return collections.Counter(((first[-1], second[0]), first[-length:]) for first, second in zip(words, words[1:]) if len(first) >= length)
    return collections.Counter(((first[-1], second[0]), second[:length]) for first, second in zip(words, words[1:]) if len(second) >= length)


def written_by_turn(seams: Seams, seam_blocks: list[blocks.Block], word_blocks: list[blocks.Block], mirror: bool = False) -> np.ndarray:
    """For every turn of the word ring against the seam ring: the kinds of seam the rule writes, and the seams of the text."""
    borders = blocks.borders_of(seam_blocks)
    runs = blocks.runs_of(blocks.laid(word_blocks), mirror)
    out = np.zeros((2, blocks.GRID))
    for (pair, run), count in seams.items():
        on_seam, on_word = borders.get(pair), runs.get(run)
        if not on_seam or not on_word:
            continue

        met = blocks.turns_of(on_seam, on_word)
        out[0] += met
        out[1] += met * count
    return out


def signs_read(last: str, word: tuple[str, ...], borders: dict, begins: dict, known: dict[tuple, np.ndarray]) -> np.ndarray:
    """For every turn: -1 when the seam ring has no border for the seam, else the most signs of the word the word ring has from the thread."""
    if (last, word) in known:
        return known[(last, word)]

    on_seam = borders.get((last, word[0]))
    read = np.full(blocks.GRID, -1 if not on_seam else 0)
    for length in range(1, min(len(word), blocks.LONGEST) + 1) if on_seam else ():
        on_word = begins.get(word[:length])
        if on_word:
            read[blocks.turns_of(on_seam, on_word)] = length
    known[(last, word)] = read
    return read


def starts(ring: list[blocks.Block], only_items: bool) -> list[tuple[str, float]]:
    """Every sign of a ring (or only the first sign of every item) with the angle it starts at."""
    out, at = [], 0.0
    total = sum(gap + item[-1][2] for gap, item in ring)
    for gap, item in ring:
        at += gap
        for number, (text, start, _) in enumerate(item):
            if number == 0 or not only_items:
                out.append((text, (at + start) * 360.0 / total))
        at += item[-1][2]
    return out


def matched(first: list[tuple[str, float]], second: list[tuple[str, float]], reach: float) -> np.ndarray:
    """For every turn (half a degree): the signs of the first list that lie within `reach` degrees of the same sign of the second."""
    out = np.zeros(HALF_STEPS, dtype=int)
    for text, angle in first:
        hit = np.zeros(HALF_STEPS, dtype=bool)
        for other, there in second:
            if other != text:
                continue

            low, high = there - angle - reach, there - angle + reach
            hit[np.arange(int(np.ceil(low * 2)), int(np.floor(high * 2)) + 1) % HALF_STEPS] = True
        out += hit
    return out


def shift_of(seam_ring: int, word_ring: int) -> float:
    """What a local turn lacks to the shift on the wheel as drawn: the start of the word ring less the start of the seam ring."""
    return (blocks.origin_of(word_ring) - blocks.origin_of(seam_ring)) % 360


def angles_note(seam_ring: int, word_ring: int) -> str:
    return (
        f"angles: ring {seam_ring} is counted from {blocks.origin_of(seam_ring):.2f}, ring {word_ring} from {blocks.origin_of(word_ring):.2f} (the end of the last item)."
        f" local turn t: the thread at the angle a of ring {seam_ring} stands at a + shift on ring {word_ring}, shift = t + {shift_of(seam_ring, word_ring):.2f}"
    )


def border_name(ring: list[blocks.Block], border: blocks.Stand, origin: float) -> str:
    return f"{blocks.written(ring[border.at - 1])} · {blocks.written(ring[border.at])} at {arc_name(border, origin)}"


def run_name(ring: list[blocks.Block], laid: blocks.Laid, place: blocks.Stand, length: int, ending: bool, origin: float) -> str:
    """The items a run of the word ring stands in, with the number of its first sign in the first of them."""
    first = (place.at - length + 1) % len(laid.signs) if ending else place.at
    owners = [laid.owner[(first + step) % len(laid.signs)] for step in range(length)]
    items = " · ".join(blocks.written(ring[owner]) for owner in dict.fromkeys(owners))
    return f"{items} from sign {first - laid.owner.index(owners[0]) + 1} at {arc_name(place, origin)}"


def arc_name(stand: blocks.Stand, origin: float) -> str:
    return f"{(origin + stand.low) % 360:.2f}-{(origin + stand.high) % 360:.2f}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
