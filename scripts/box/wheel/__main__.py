"""
The command line of box.wheel (scripts/ on sys.path, as for any script of the project):

    PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel ruler 202.3
    PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel thread 202.3 --discs "1|2|34" --turn 2=5.3 --stacked
    PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel word qokeey [--most 2] [--thread]

    ruler THETA    what a ruler crosses at THETA and THETA + 180 on every ring: item, units before | on | after the line
    thread THETA   the same for a thread from the centre out (THETA only)
    word EVA       where one line spells the word (its readings in the canon) of at most --most pieces
    --discs        layout of the discs (default 12|34); --stacked: turning a disc turns the discs inside it too
    --turn D=DEG   the own turn of disc D (repeatable), clockwise positive; disc 0 is the reference
"""

from __future__ import annotations

import sys
import argparse
import itertools

from box import sources
from box.wheel import BACK
from box.wheel import FRONT
from box.wheel import Wheel
from box.wheel import LAYOUTS
from box.wheel import pieces
from box.wheel import placements
from box.wheel import DEFAULT_LAYOUT
from box.sources.wheel import glyph_rings


def main() -> None:
    args = parse_args()
    state = Wheel(args.discs, args.stacked)
    for disc, degrees in args.turn:
        state = state.rotate(disc, degrees)
    print(sources.banner([item for found in glyph_rings().values() for item in found]))
    print(state.describe())
    args.run(state, args)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="python -m box.wheel", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(required=True)
    for name, run in (("ruler", show_ruler), ("thread", show_thread)):
        command = commands.add_parser(name)
        command.add_argument("theta", type=float)
        add_wheel_options(command)
        command.set_defaults(run=run)
    word = commands.add_parser("word")
    word.add_argument("eva")
    word.add_argument("--most", type=int, default=2)
    word.add_argument("--thread", action="store_true", help="a thread: only the side at theta")
    add_wheel_options(word)
    word.set_defaults(run=show_word)
    return parser.parse_args(argv)


def add_wheel_options(command: argparse.ArgumentParser) -> None:
    command.add_argument("--discs", choices=LAYOUTS, default=DEFAULT_LAYOUT)
    command.add_argument("--stacked", action="store_true")
    command.add_argument("--turn", type=turn_of, action="append", default=[], metavar="D=DEG")


def turn_of(text: str) -> tuple[int, float]:
    disc, degrees = text.split("=")
    return int(disc), float(degrees)


def show_ruler(state: Wheel, args: argparse.Namespace) -> None:
    print(state.ruler(args.theta).describe())


def show_thread(state: Wheel, args: argparse.Namespace) -> None:
    print(state.thread(args.theta).describe())


def show_word(state: Wheel, args: argparse.Namespace) -> None:
    found = placements(word_readings(args.eva), pieces(state, (FRONT,) if args.thread else (FRONT, BACK)), args.most)
    print(f"{args.eva}: {len(found)} placements of at most {args.most} pieces" + (", thread" if args.thread else ", ruler"))
    for placement in found:
        print("  " + " ".join(placement.reading) + "  =  " + placement.describe())


def word_readings(eva: str) -> tuple[tuple[str, ...], ...]:
    """Every reading of a word in the letters of the wheel (the canon, all alternatives)."""
    return tuple(tuple(itertools.chain.from_iterable(choice)) for choice in itertools.product(*sources.CANON.units(eva)))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
