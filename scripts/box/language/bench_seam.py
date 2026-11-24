"""
The bench at the start of a word and the seam before it (I330): a sieve for anything that writes text.

A word whose bare form begins with a gallows is written plain (`ty`) or with the gallows in a bench (`cthy`). In
the manuscript the choice follows the last sign of the word before: after n, r, s the bench nearly always, after
y, o seldom, and the first word of a line does not have it. A procedure with a state has to write the same.

Lines are lists of (written word, page); a word is written in EVA with its benches (ckh, cth, cph, cfh).

    lines = bench_seam.manuscript("A")
    profile = bench_seam.profile_of(lines)      # shares of benched starts after n/r/s, after y/o, first in a line
    bench_seam.passes(profile)                  # the sieve
    bench_seam.planted(lines, rng)              # the same text with its benches rewritten by the rule (control)
    bench_seam.shuffled(lines, rng)             # the words of every page in a new order (the seam is gone)
"""

from __future__ import annotations

import random
import functools
import collections
from dataclasses import dataclass

from box import sources

PAGES = ["f66r", "f58r", "f49v", "f85r1"]
BENCHES = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
BENCH_OF = {gallows: bench for bench, gallows in BENCHES.items()}
GALLOWS = "ktpf"
LINE_START = "^"
LINE_END = "$"
HIGH = ("n", "r", "s")
LOW = ("y", "o")
LEAST = 20
HIGH_OVER_LOW = 2.0
FIRST_UNDER_LOW = 0.4

Lines = list[list[tuple[str, str]]]


def profile_of(lines: Lines) -> Profile:
    """The counts of benched and plain starts after the high signs, after the low signs and first in a line."""
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for one in starts_of(lines):
        kind = "first" if one.before == LINE_START else "high" if one.before in HIGH else "low" if one.before in LOW else "other"
        counts[kind][one.bench] += 1
    return Profile(*(counts[kind][bench] for kind in ("high", "low", "first", "other") for bench in (True, False)))


def passes(profile: Profile, least: int = LEAST) -> bool:
    """
    The sieve: enough starts of both kinds, the bench at least twice as common after n, r, s as after y, o, and
    first in a line under 0.4 of its share after y, o. The manuscript: A 0.83 / 0.30 / 0.02, B 0.29 / 0.09 / 0.01.
    """
    if profile.benched < least or profile.plain < least or min(profile.high, profile.low, profile.first) < least:
        return False
    return profile.high_share >= HIGH_OVER_LOW * profile.low_share and profile.first_share <= FIRST_UNDER_LOW * profile.low_share


def distance(profile: Profile, target: Profile) -> float:
    """How far the three shares stand from the target's (the sum of the absolute differences)."""
    return abs(profile.high_share - target.high_share) + abs(profile.low_share - target.low_share) + abs(profile.first_share - target.first_share)


def starts_of(lines: Lines) -> list[Start]:
    """The words whose bare form begins with a gallows and that have no bench but at the start, with their seams."""
    out = []
    for line in lines:
        for at, (written, page) in enumerate(line):
            form = bare(written)
            bench = written[:3] in BENCHES
            inside = bare(written[3:]) != written[3:] if bench else form != written
            if not form or form[0] not in GALLOWS or inside:
                continue

            before = bare(line[at - 1][0])[-1] if at else LINE_START
            after = bare(line[at + 1][0])[0] if at + 1 < len(line) else LINE_END
            out.append(Start(form, page, bench, before, after))
    return out


def planted(lines: Lines, rng: random.Random, high: float = 0.84, low: float = 0.30, first: float = 0.02, other: float = 0.5) -> Lines:
    """The text with the bench of every start drawn by the rule: the shares after n, r, s, after y, o and first in a line."""
    out = []
    for line in lines:
        row = []
        for at, (written, page) in enumerate(line):
            form = bare(written)
            bench = written[:3] in BENCHES
            inside = bare(written[3:]) != written[3:] if bench else form != written
            if form and form[0] in GALLOWS and not inside:
                before = bare(line[at - 1][0])[-1] if at else LINE_START
                share = first if before == LINE_START else high if before in HIGH else low if before in LOW else other
                written = BENCH_OF[form[0]] + form[1:] if rng.random() < share else form
            row.append((written, page))
        out.append(row)
    return out


def shuffled(lines: Lines, rng: random.Random) -> Lines:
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


@functools.cache
def manuscript(which: str) -> Lines:
    """The lines of `A`, `B` (ZL, Currier's languages; the four pages are among them) or `pages` (RemoteFox's reading of four pages)."""
    return [[(word.written, word.page) for word in line] for line in manuscript_words(which)]


@functools.cache
def manuscript_words(which: str) -> list[list[sources.Word]]:
    """The lines of manuscript() as the words of box.sources, each with every reading it has."""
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
    return [sorted(line, key=lambda word: word.index) for line in lines.values()]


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


@dataclass(frozen=True)
class Profile:
    high_benched: int
    high_plain: int
    low_benched: int
    low_plain: int
    first_benched: int
    first_plain: int
    other_benched: int
    other_plain: int

    @property
    def high(self) -> int:
        return self.high_benched + self.high_plain

    @property
    def low(self) -> int:
        return self.low_benched + self.low_plain

    @property
    def first(self) -> int:
        return self.first_benched + self.first_plain

    @property
    def benched(self) -> int:
        return self.high_benched + self.low_benched + self.first_benched + self.other_benched

    @property
    def plain(self) -> int:
        return self.high_plain + self.low_plain + self.first_plain + self.other_plain

    @property
    def high_share(self) -> float:
        return self.high_benched / self.high if self.high else 0.0

    @property
    def low_share(self) -> float:
        return self.low_benched / self.low if self.low else 0.0

    @property
    def first_share(self) -> float:
        return self.first_benched / self.first if self.first else 0.0

    def __str__(self) -> str:
        return f"after n, r, s {self.high_share:.2f} ({self.high_benched}/{self.high}) | after y, o {self.low_share:.2f} ({self.low_benched}/{self.low}) | first in a line {self.first_share:.2f} ({self.first_benched}/{self.first})"
