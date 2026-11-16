"""
Does a bench at the start of a word depend on how the word before it ended?

A word whose bare form begins with a gallows (k, t, p, f) is written either plain (`ty`, `tol`) or with the gallows
in a bench (`cthy`, `cthol`). RemoteFox: the benches are not there for nothing, they say something about the state.
The question here: is the choice made by the seam, the last sign of the word before in the line?

Measure   `shares`: the words that begin with a gallows (bare), by the last sign of the word before (`^` for the
          first word of a line): how many have the bench at the start and how many are plain.
          `within`: the same inside strata, so that neither the word itself nor the page explains it: for a sign,
          the benched words after it against what the stratum gives when the bench does not mind the seam
          (Mantel-Haenszel: expected count, z). Strata: the bare form, the page, the bare form and the page.
Null      inside the measure (the stratum's own share). Negative controls in `within`: the same by the first sign
          of the word AFTER (the bench must not mind it as much), and by the last sign of the word before when the
          words of every page are shuffled (`--shuffles`, the seam is gone, the page stays).
Words     `A`, `B`: the pages of the ZL transcription in Currier's language A or B; `pages`: f66r, f58r, f49v,
          f85r1 in RemoteFox's reading. The bare form reads ckh, cth, cph, cfh as k, t, p, f (what is merged);
          a word with a bench anywhere but at its start is left out of the count.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_seam.py shares --words A,B,pages
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_seam.py within --words A,B --shuffles 200
"""

from __future__ import annotations

import random
import argparse
import collections
from dataclasses import dataclass

import numpy as np

from box import sources

PAGES = ["f66r", "f58r", "f49v", "f85r1"]
BENCHES = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
GALLOWS = "ktpf"
LINE_START = "^"
LINE_END = "$"
SEED = 16
SHOWN = ("^", "n", "r", "s", "l", "m", "y", "o")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("shares", "within"):
        command = commands.add_parser(name)
        command.add_argument("--words", default="A,B,pages")
    commands.choices["within"].add_argument("--shuffles", type=int, default=200)
    args = parser.parse_args()
    {"shares": shares, "within": within}[args.command](args)


def shares(args: argparse.Namespace) -> None:
    for which in args.words.split(","):
        starts = gallows_starts(lines_of(which))
        print(f"{which}: {len(starts)} words that begin with a gallows (bare), {sum(one.bench for one in starts)} with the bench at the start")
        print("   the word before ends in | with the bench | plain | share with the bench")
        by_end: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for one in starts:
            by_end[one.before][one.bench] += 1
        for end, count in sorted(by_end.items(), key=lambda pair: -sum(pair[1].values())):
            if sum(count.values()) >= 5:
                print(f"   {end:3s} | {count[True]:4d} | {count[False]:4d} | {count[True] / sum(count.values()):.2f}")
        forms: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for one in starts:
            forms[one.form][one.bench] += 1
        both = sorted(((count[True], count[False], form) for form, count in forms.items() if min(count[True], count[False]) >= 5), reverse=True)
        print(f"   bare forms written both ways, bench/plain: {' '.join(f'{form} {benched}/{plain}' for benched, plain, form in both)}")


def within(args: argparse.Namespace) -> None:
    rng = random.Random(SEED)
    for which in args.words.split(","):
        lines = lines_of(which)
        starts = gallows_starts(lines)
        print(f"{which}: {len(starts)} words that begin with a gallows (bare), {sum(one.bench for one in starts)} with the bench at the start")
        mixed = [gallows_starts(shuffled(lines, rng)) for _ in range(args.shuffles)]
        for name, stratum in (("the bare form", lambda one: one.form), ("the page", lambda one: one.page), ("the bare form and the page", lambda one: (one.form, one.page))):
            print(f"   within {name}: sign | benched words with it | expected | z || the word AFTER begins with it: z || pages shuffled: z mean (range)")
            for sign in SHOWN:
                seen, expected, z = stratified(starts, stratum, lambda one: one.before == sign)
                after = stratified(starts, stratum, lambda one: one.after == (LINE_END if sign == LINE_START else sign))[2]
                null = [stratified(some, stratum, lambda one: one.before == sign)[2] for some in mixed]
                print(f"      {sign:2s} | {seen:5.0f} | {expected:6.1f} | {z:6.2f} || {after:6.2f} || {np.mean(null):5.2f} ({min(null):.2f} to {max(null):.2f})", flush=True)


def stratified(starts: list[Start], stratum, has) -> tuple[float, float, float]:
    """The benched words with the feature, the count the strata expect, and z (Mantel-Haenszel over the strata)."""
    groups: dict = collections.defaultdict(list)
    for one in starts:
        groups[stratum(one)].append(one)
    seen = expected = variance = 0.0
    for group in groups.values():
        total, benched, with_it = len(group), sum(one.bench for one in group), sum(has(one) for one in group)
        if benched in (0, total) or with_it in (0, total):
            continue

        seen += sum(one.bench and has(one) for one in group)
        expected += with_it * benched / total
        variance += with_it * (total - with_it) * benched * (total - benched) / (total * total * (total - 1))
    return seen, expected, (seen - expected) / np.sqrt(variance) if variance else 0.0


def gallows_starts(lines: list[list[tuple[str, str]]]) -> list[Start]:
    """The words whose bare form begins with a gallows and that have no bench but at the start, with their seams."""
    out = []
    for line in lines:
        for at, (written, page) in enumerate(line):
            form = bare(written)
            bench = written[:3] in BENCHES
            if not form or form[0] not in GALLOWS or (form != written and bare(written[3:]) != written[3:]) or (form != written and not bench):
                continue

            before = bare(line[at - 1][0])[-1] if at else LINE_START
            after = bare(line[at + 1][0])[0] if at + 1 < len(line) else LINE_END
            out.append(Start(form, page, bench, before, after))
    return out


def shuffled(lines: list[list[tuple[str, str]]], rng: random.Random) -> list[list[tuple[str, str]]]:
    """The words of every page in a new order, the lengths of the lines kept."""
    by_page: dict[str, list] = collections.defaultdict(list)
    for line in lines:
        by_page[line[0][1]].extend(line)
    for words in by_page.values():
        rng.shuffle(words)
    taken: collections.Counter = collections.Counter()
    out = []
    for line in lines:
        page = line[0][1]
        out.append(by_page[page][taken[page] : taken[page] + len(line)])
        taken[page] += len(line)
    return out


def lines_of(which: str) -> list[list[tuple[str, str]]]:
    """The lines of the text, every word as it is written and its page."""
    if which == "pages":
        words = [word for page in PAGES for word in sources.words(page=page)]
    elif which in ("A", "B"):
        words = sources.words(reading="zl", language=which)
    else:
        raise ValueError(f"words are A, B or pages, not {which!r}")

    lines: dict[tuple[str, int], list] = collections.defaultdict(list)
    for word in words:
        if word.written:
            lines[(word.page, word.line)].append(word)
    return [[(word.written, word.page) for word in sorted(line, key=lambda word: word.index)] for line in lines.values()]


def bare(written: str) -> str:
    for bench, gallows in BENCHES.items():
        written = written.replace(bench, gallows)
    return written


@dataclass(frozen=True)
class Start:
    form: str
    page: str
    bench: bool
    before: str
    after: str


if __name__ == "__main__":
    main()
