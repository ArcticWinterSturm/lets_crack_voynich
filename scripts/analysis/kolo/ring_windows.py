"""
Is the order of the items along a ring of f57v seen in the text?

RemoteFox's piece between two threads: a window, a run of neighbouring signs along a ring between two lines that
does not mind where an item ends (box.wheel.windows). Every other look at the wheel cut a piece out of one item, and
the wheel with its items dealt anew then wrote as much as the drawn one. A window over a border reads the end of
one item and the start of its neighbour, so it writes other words when the items stand in another order.

Measure   the types of words a ring writes as one or two windows only when a window crosses a border between two
          neighbouring items (windows.OVER); words that one or two windows inside single items write do not count.
Null      the same ring with its items in a new order (`--orders` of them): the runs inside items stay, the runs
          over borders change. z and the number of orders with at least as many types.
Words     `pages`: f66r, f58r, f49v, f85r1 in RemoteFox's reading; `A`, `B`: the pages of the ZL transcription in
          Currier's language A or B outside those four; `all`: the three together. A word is its spellings in the
          signs of the wheel; a bench with a gallows is read as the bare gallows (what is merged); a word with a sign
          the wheel does not have is left out.
Control   `plant`: words written by windows over the borders of a secret order of the ring's items are added to the
          words; the secret order must stand out by as many types as were added and the drawn one must not move.
          `text`: stretches of the running text laid into a circle as a ring (their words as items) and measured the
          same way: how far above its own new orders an ordinary text stands.
Looks     `looks`: the same count for the ring read the other way round (the items in the other direction, or
          every sign in the other direction), without its items of one sign, and for those items alone.
Spaces    `spaces`: does a window run over the space between two words? The text as a stream of signs without
          spaces; the places where a run of 3 to 6 signs of the text stands on the ring only over a border, apart
          for runs inside a word and runs that span a space, each against the new orders.
Seams     `seams`: the border of two items as a pair of signs (the last sign of an item, the first sign of the item
          `step` items further): how many times the text writes such pairs as a seam (the last sign of a word, the
          first of the next) and how many times as two neighbouring signs inside a word, against the new orders.
          Beside it what the counts of the single signs alone give: for a seam (x, y) the words that end in x times
          the words that begin with y over the number of words, for a pair inside a word the same with the left and
          the right signs of all the pairs inside words. Written over expected says whether the text binds the two
          signs of a border; the expected alone against the new orders says whether the ring only sets signs that
          end words in front of signs that begin them.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py count --words pages,A,B,all --rings 1,3,4 --orders 200
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py borders --words all --ring 1
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py looks --words all --rings 1,3,4 --orders 200
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py text --words all --stretches 40 --orders 40
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py plant --words all --ring 1 --orders 100
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py spaces --words all --rings 1,3,4 --orders 200
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring_windows.py seams --words all,pages,A,B --rings 1,3,4 --orders 1000
"""

from __future__ import annotations

import sys
import random
import argparse
import functools
import collections
from dataclasses import dataclass

import numpy as np

from box import sources
from vm2 import lattices
from box.wheel import cut
from box.wheel import windows
from analysis.kolo import line_ways
from analysis.kolo import knife_sieve
from analysis.kolo.knife_sieve import Text

PAGES = ["f66r", "f58r", "f49v", "f85r1"]
SEED = 4
SHOWN = 8
RUN_LENGTHS = (3, 4, 5, 6)
STEPS = (1, 2, -1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("count", "looks", "borders", "text", "plant", "spaces", "seams"):
        command = commands.add_parser(name)
        command.add_argument("--words", default="all")
        command.add_argument("--orders", type=int, default=100)
        command.add_argument("--windows", type=int, default=2)
        command.add_argument("--longest", type=int, default=windows.LONGEST)
    for name in ("count", "looks", "spaces", "seams"):
        commands.choices[name].add_argument("--rings", default="1,3,4")
    for name in ("borders", "plant"):
        commands.choices[name].add_argument("--ring", type=int, default=1)
    commands.choices["text"].add_argument("--stretches", type=int, default=40)
    commands.choices["text"].add_argument("--ring", type=int, default=1)
    commands.choices["plant"].add_argument("--added", default="0,50,100,150")
    args = parser.parse_args()
    {"count": count, "looks": looks, "borders": show_borders, "text": text_as_ring, "plant": plant, "spaces": spaces, "seams": seams}[args.command](args)


def count(args: argparse.Namespace) -> None:
    print("words | ring | types the drawn order writes only over a border (their words) | new orders: mean (range) | z | orders with at least as many")
    for which in args.words.split(","):
        types = vocabulary(which)
        print(f"{which}: {sum(one.count for one in types)} words, {len(types)} types")
        for ring in [int(ring) for ring in args.rings.split(",")]:
            items = windows.ring_items(ring)
            own, null = against_orders(items, types, args)
            print(f"   {which:5s} | ring {ring} | {len(own):4d} ({sum(one.count for one in own)}) | {describe(len(own), null, args.orders)}")
            print(f"         {' '.join(one.written for one in sorted(own, key=lambda one: -one.count)[:40])}")


def looks(args: argparse.Namespace) -> None:
    """The ring read another way: is it the drawn direction and are the items of one sign needed?"""
    types = vocabulary(args.words)
    print("ring | look | types only over a border | new orders: mean (range) | z | orders with at least as many")
    for ring in [int(ring) for ring in args.rings.split(",")]:
        items = windows.ring_items(ring)
        ways = {
            "as drawn": items,
            "items in the other direction": list(reversed(items)),
            "signs in the other direction": [tuple(reversed(item)) for item in reversed(items)],
            "without items of one sign": [item for item in items if len(item) > 1],
            "items of one sign alone": [item for item in items if len(item) == 1],
        }
        for name, order in ways.items():
            own, null = against_orders(order, types, args)
            print(f"ring {ring} | {name:28s} | {len(own):4d} | {describe(len(own), null, args.orders)}", flush=True)


def show_borders(args: argparse.Namespace) -> None:
    types = vocabulary(args.words)
    items = windows.ring_items(args.ring)
    found = [windows.runs(items, args.longest)]
    by_border: dict[tuple[int, ...], list[Type]] = collections.defaultdict(list)
    for one in over(found, types, args.windows):
        for spelling in one.spellings:
            if windows.kind(spelling, found, args.windows) != windows.OVER:
                continue

            for _, row in windows.borders(spelling, found, args.windows):
                if one not in by_border[row]:
                    by_border[row].append(one)

    print(f"ring {args.ring} in the drawn order: {' | '.join(''.join(item) for item in items)}")
    print("neighbouring items | types that need the border (their words) | the most written")
    for row, needing in sorted(by_border.items(), key=lambda pair: -len(pair[1])):
        names = " | ".join("".join(items[index % len(items)]) for index in row)
        needing.sort(key=lambda one: -one.count)
        print(f"{names:28s} | {len(needing):3d} ({sum(one.count for one in needing):4d}) | {' '.join(f'{one.written}:{one.count}' for one in needing[:SHOWN])}")


def text_as_ring(args: argparse.Namespace) -> None:
    """Stretches of the running text as rings: their words as items, as many signs as the ring has."""
    rng = random.Random(SEED)
    row = running(args.words)
    size = sum(len(item) for item in windows.ring_items(args.ring))
    scores = []
    print("stretch | types only over a border | new orders: mean (range) | z | orders with at least as many")
    for number in range(args.stretches):
        start = rng.randrange(len(row))
        items: list[windows.Signs] = []
        while sum(len(item) for item in items) < size:
            items.append(row[(start + len(items)) % len(row)].spellings[0])
        types = [one for one in vocabulary(args.words) if one.spellings[0] not in set(items)]
        own, null = against_orders(items, types, args)
        scores.append((len(own) - np.mean(null)) / (np.std(null) + 1e-9))
        print(f"{number:3d} {' '.join(''.join(item) for item in items[:4])} ... | {len(own):4d} | {describe(len(own), null, args.orders)}", flush=True)
    print(f"z of {len(scores)} stretches: mean {np.mean(scores):.2f}, median {np.median(scores):.2f}, highest {max(scores):.2f}, above 2: {sum(score > 2 for score in scores)}, above 3: {sum(score > 3 for score in scores)}")
    items = windows.ring_items(args.ring)
    own, null = against_orders(items, vocabulary(args.words), args)
    print(f"ring {args.ring} beside them: {len(own)} | {describe(len(own), null, args.orders)}")


def plant(args: argparse.Namespace) -> None:
    """Words of windows over the borders of a secret order added to the words: the secret order must be found."""
    rng = random.Random(SEED)
    types = vocabulary(args.words)
    drawn = windows.ring_items(args.ring)
    secret = rng.sample(drawn, len(drawn))
    crossing = sorted(run for run, places in windows.runs(secret, 6).items() if len(run) > 2 and not windows.stays_inside(places))
    known = {spelling for one in types for spelling in one.spellings}
    fresh = [run for run in crossing if run not in known and windows.kind(run, [windows.runs(drawn, args.longest)], args.windows) != windows.INSIDE]
    rng.shuffle(fresh)
    print(f"{len(crossing)} windows of 3 to 6 signs over a border of the secret order, {len(fresh)} of them no word of the text and not written inside items")
    print("added | secret order: types only over a border, new orders, z | drawn order: the same")
    for added in [int(one) for one in args.added.split(",")]:
        planted = types + [Type("".join(run), (run,), 1) for run in fresh[:added]]
        out = []
        for items in (secret, drawn):
            own, null = against_orders(items, planted, args)
            out.append(f"{len(own):4d} | {describe(len(own), null, args.orders)}")
        print(f"{added:4d} | {out[0]} || {out[1]}", flush=True)


def spaces(args: argparse.Namespace) -> None:
    """Runs of the text that stand on the ring only over a border: inside a word against over a space of the text."""
    inside, spanning = stream_runs([one.spellings[0] for one in running(args.words)])
    print("ring | signs | runs of the text | places on the ring only over a border | new orders: mean (range) | z | orders with at least as many")
    for ring in [int(ring) for ring in args.rings.split(",")]:
        items = windows.ring_items(ring)
        rng = random.Random(SEED)
        orders = [rng.sample(items, len(items)) for _ in range(args.orders)]
        for length in RUN_LENGTHS:
            for name, runs in (("inside a word", inside[length]), ("over a space", spanning[length])):
                own = over_places(runs, items, length)
                null = [over_places(runs, order, length) for order in orders]
                print(f"ring {ring} | {length} | {name:13s} | {own:5d} | {describe(own, null, args.orders)}", flush=True)


def seams(args: argparse.Namespace) -> None:
    """The borders of the items as pairs of signs: written by the text as seams of two words, or inside a word?"""
    for which in args.words.split(","):
        seams_of(which, args)


def seams_of(which: str, args: argparse.Namespace) -> None:
    words = [one.spellings[0] for one in running(which)]
    kinds = {
        "seam of two words": collections.Counter((first[-1], second[0]) for first, second in zip(words, words[1:])),
        "inside a word": collections.Counter(pair for word in words for pair in zip(word, word[1:])),
    }
    inner = [pair for word in words for pair in zip(word, word[1:])]
    signs = {
        "seam of two words": (collections.Counter(word[-1] for word in words), collections.Counter(word[0] for word in words), len(words)),
        "inside a word": (collections.Counter(left for left, _ in inner), collections.Counter(right for _, right in inner), len(inner)),
    }
    print(f"{which}: {len(words)} words")
    print(
        "ring | items | step | pairs of the text | times the text writes the borders of the ring | new orders: mean (range) | z | orders with at least as many"
        " || expected from the counts of the single signs | written / expected | new orders: mean (range) | orders with at least that ratio"
        " || the expected alone: new orders, mean | orders with at least as much"
    )
    for ring in [int(ring) for ring in args.rings.split(",")]:
        items = windows.ring_items(ring)
        kept = {
            "all": items,
            "without items of one sign": [item for item in items if len(item) > 1],
            "items of one sign alone": [item for item in items if len(item) == 1],
            "items under four signs": [item for item in items if len(item) < 4],
        }
        for look, some in kept.items():
            rng = random.Random(SEED)
            orders = [rng.sample(some, len(some)) for _ in range(args.orders)]
            for step in STEPS if look == "all" else STEPS[:1]:
                for name, pairs in kinds.items():
                    own = border_pairs(pairs, some, step)
                    null = [border_pairs(pairs, order, step) for order in orders]
                    by_signs = expected_pairs(*signs[name], some, step)
                    null_by_signs = [expected_pairs(*signs[name], order, step) for order in orders]
                    ratios = [written / expected for written, expected in zip(null, null_by_signs)]
                    print(
                        f"ring {ring} | {look:25s} | {step:2d} | {name:17s} | {own:6d} | {describe(own, null, args.orders)}"
                        f" || {by_signs:7.0f} | {own / by_signs:.2f} | {np.mean(ratios):.2f} ({min(ratios):.2f}-{max(ratios):.2f}) | {sum(one >= own / by_signs for one in ratios)}/{args.orders}"
                        f" || {np.mean(null_by_signs):7.0f} | {sum(one >= by_signs for one in null_by_signs)}/{args.orders}",
                        flush=True,
                    )
        written = sorted(((kinds["seam of two words"][pair], kinds["inside a word"][pair], pair) for pair in border_set(items, 1)), reverse=True)
        print(f"   ring {ring}, the borders as pairs, seam:inside | {' '.join(f'{first}|{second} {seam}:{inside}' for seam, inside, (first, second) in written)}")


def border_set(items: list[windows.Signs], step: int) -> set[tuple[str, str]]:
    return {(item[-1], items[(at + step) % len(items)][0]) for at, item in enumerate(items)}


def expected_pairs(left: collections.Counter, right: collections.Counter, total: int, items: list[windows.Signs], step: int) -> float:
    """How many times the borders of the ring would be written if the two signs of a pair met as often as their own counts give."""
    return sum(left[first] * right[second] / total for first, second in border_set(items, step))


def border_pairs(pairs: collections.Counter, items: list[windows.Signs], step: int) -> int:
    """How many times the text writes a pair of signs that the ring has at a border, a pair counted once."""
    return sum(pairs[pair] for pair in border_set(items, step))


def stream_runs(words: list[windows.Signs]) -> tuple[dict[int, collections.Counter], dict[int, collections.Counter]]:
    """The runs of every length in the text read without spaces: those inside one word and those that span a space."""
    stream = [sign for word in words for sign in word]
    word_of = [number for number, word in enumerate(words) for _ in word]
    inside = {length: collections.Counter() for length in RUN_LENGTHS}
    spanning = {length: collections.Counter() for length in RUN_LENGTHS}
    for length in RUN_LENGTHS:
        for at in range(len(stream) - length + 1):
            one_word = word_of[at] == word_of[at + length - 1]
            (inside if one_word else spanning)[length][tuple(stream[at : at + length])] += 1
    return inside, spanning


def over_places(runs: collections.Counter, items: list[windows.Signs], length: int) -> int:
    """How many times the text has a run that the ring has only over a border of its items."""
    return sum(runs[run] for run, places in windows.runs(items, length).items() if len(run) == length and all(crossed for _, crossed in places))


def against_orders(items: list[windows.Signs], types: list[Type], args: argparse.Namespace) -> tuple[list[Type], list[int]]:
    """The types the order writes only over a border, and their number for `--orders` new orders of the same items."""
    rng = random.Random(SEED)
    own = over([windows.runs(items, args.longest)], types, args.windows)
    null = [len(over([windows.runs(rng.sample(items, len(items)), args.longest)], types, args.windows)) for _ in range(args.orders)]
    return own, null


def over(found: list[windows.Places], types: list[Type], most: int) -> list[Type]:
    """The types written only with a window over a border: no spelling of them is written inside items."""
    out = []
    for one in types:
        kinds = {windows.kind(spelling, found, most) for spelling in one.spellings}
        if windows.OVER in kinds and windows.INSIDE not in kinds:
            out.append(one)
    return out


def describe(own: int, null: list[int], orders: int) -> str:
    return f"{np.mean(null):6.1f} ({min(null)}-{max(null)}) | z {(own - np.mean(null)) / (np.std(null) + 1e-9):5.2f} | {sum(one >= own for one in null)}/{orders}"


@functools.cache
def vocabulary(which: str) -> list[Type]:
    """The types of the words of `pages`, `A`, `B` or `all`, each with its spellings in the signs of the wheel and its count."""
    counts: collections.Counter = collections.Counter(one.spellings for one in running(which))
    return [Type("".join(spellings[0]), spellings, number) for spellings, number in counts.items()]


@functools.cache
def running(which: str) -> list[Type]:
    """The words of the text in the order they stand, those with a sign the wheel does not have left out."""
    if which == "all":
        return running("pages") + running("A") + running("B")
    if which == "pages":
        text = line_ways.read_through(Text.of(PAGES, benches=True), "bare")
        return [Type(text.words[token], text.types[text.type_of[token]], 1) for line in text.lines for token in line if text.types[text.type_of[token]]]
    if which not in ("A", "B"):
        raise ValueError(f"words are pages, A, B or all, not {which!r}")

    out = []
    for word in sources.words(reading="zl", language=which):
        spellings = spelled(word.variants)
        if word.page not in PAGES and spellings:
            out.append(Type(word.written, spellings, 1))
    return out


@functools.cache
def spelled(variants: tuple[str, ...]) -> tuple[windows.Signs, ...]:
    """The spellings of a word in the signs of the wheel, a bench with a gallows as the bare gallows."""
    on_wheel = wheel_signs()
    out = []
    for spelling in knife_sieve.spellings_of(lattices.chains_of_spellings(variants)):
        bare = tuple(line_ways.GALLOWS.get(sign, sign) for sign in spelling)
        if set(bare) <= on_wheel and bare not in out:
            out.append(bare)
    return tuple(out)


@functools.cache
def wheel_signs() -> frozenset[str]:
    return frozenset(atom.text for ring in cut.ROUND_RINGS for atoms in cut.ring_atoms(ring, cut.SIGN) for atom in atoms)


@dataclass(frozen=True)
class Type:
    written: str
    spellings: tuple[windows.Signs, ...]
    count: int


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
