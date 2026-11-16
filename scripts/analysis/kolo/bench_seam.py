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
          a word with a bench anywhere but at its start is left out of the count. The words, their seams, the
          sieve and its control are box.language.bench_seam.
Sieve     `sieve`: the profile (the share of benched starts after n, r, s, after y, o and first in a line) and
          whether it passes box.language.bench_seam.passes, for the text, for the text with its benches drawn by
          the rule (planted; must pass) and for the words of every page shuffled (must not pass), `--shuffles` times.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_seam.py shares --words A,B,pages
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_seam.py within --words A,B --shuffles 200
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_seam.py sieve --words A,B,pages --shuffles 200
"""

from __future__ import annotations

import random
import argparse
import collections

import numpy as np

from box.language import bench_seam
from box.language.bench_seam import Start

LINE_START = bench_seam.LINE_START
LINE_END = bench_seam.LINE_END
SEED = 16
SHOWN = ("^", "n", "r", "s", "l", "m", "y", "o")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("shares", "within", "sieve"):
        command = commands.add_parser(name)
        command.add_argument("--words", default="A,B,pages")
    for name in ("within", "sieve"):
        commands.choices[name].add_argument("--shuffles", type=int, default=200)
    args = parser.parse_args()
    {"shares": shares, "within": within, "sieve": sieve}[args.command](args)


def shares(args: argparse.Namespace) -> None:
    for which in args.words.split(","):
        starts = bench_seam.starts_of(bench_seam.manuscript(which))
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
        lines = bench_seam.manuscript(which)
        starts = bench_seam.starts_of(lines)
        print(f"{which}: {len(starts)} words that begin with a gallows (bare), {sum(one.bench for one in starts)} with the bench at the start")
        mixed = [bench_seam.starts_of(bench_seam.shuffled(lines, rng)) for _ in range(args.shuffles)]
        for name, stratum in (("the bare form", lambda one: one.form), ("the page", lambda one: one.page), ("the bare form and the page", lambda one: (one.form, one.page))):
            print(f"   within {name}: sign | benched words with it | expected | z || the word AFTER begins with it: z || pages shuffled: z mean (range)")
            for sign in SHOWN:
                seen, expected, z = stratified(starts, stratum, lambda one: one.before == sign)
                after = stratified(starts, stratum, lambda one: one.after == (LINE_END if sign == LINE_START else sign))[2]
                null = [stratified(some, stratum, lambda one: one.before == sign)[2] for some in mixed]
                print(f"      {sign:2s} | {seen:5.0f} | {expected:6.1f} | {z:6.2f} || {after:6.2f} || {np.mean(null):5.2f} ({min(null):.2f} to {max(null):.2f})", flush=True)


def sieve(args: argparse.Namespace) -> None:
    rng = random.Random(SEED)
    for which in args.words.split(","):
        lines = bench_seam.manuscript(which)
        own = bench_seam.profile_of(lines)
        print(f"{which}: {own} | passes: {bench_seam.passes(own)}")
        for name, make in (("benches drawn by the rule", bench_seam.planted), ("words of every page shuffled", bench_seam.shuffled), ("drawn by the rule, then shuffled", lambda some, rng: bench_seam.shuffled(bench_seam.planted(some, rng), rng))):
            made = [bench_seam.profile_of(make(lines, rng)) for _ in range(args.shuffles)]
            print(
                f"   {name:32s} | pass {sum(bench_seam.passes(one) for one in made)}/{args.shuffles}"
                f" | after n, r, s {np.mean([one.high_share for one in made]):.2f} | after y, o {np.mean([one.low_share for one in made]):.2f} | first in a line {np.mean([one.first_share for one in made]):.2f}",
                flush=True,
            )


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


if __name__ == "__main__":
    main()
