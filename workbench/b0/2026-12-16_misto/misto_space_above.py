"""
Does the room left by the line above explain the p / f of a paragraph's first line (I395, I396)?

Question  (alxbouchard/voynich-research, study 146, quire 20, hand 3, measured in pixels: the single-stem gallows
          stand in 30.9 % of the measured shapes past the end of the previous paragraph's last line against 13.7 %
          under its text.) I396 says the first line writes p / f where the rest writes k / t, and is other content;
          I395 says the paragraph border of the gallows lies wholly in the first line. If p / f follow the room
          above, part of both is the scribe's use of space, not content. Nobody here measured it.
Measure   ZL, prose (kind P). Width in EVA characters: a word is the sum of its units' lengths, a space is 1. For
          every gallows unit (k t p f and the benches) not in the line's first word, its centre x on its line and
          the length L of the line above on the same page; "under" when x <= L - MARGIN, "free" when x >= L + MARGIN,
          the rest not counted. The value: the share of p / f among gallows, free minus under.
          (1) paragraph first lines with a paragraph above on the same page; (2) by hands and languages;
          (3) beside: the other lines of a paragraph (their line above is normally full, a short one stands beside
          a drawing), a page's first lines (no line above), the ordinary lines' p / f share;
          (4) I396 split by the zone: the first line's p / f share under the text against the ordinary lines', and
          the share of its words with p / f that are words of the rest of their page after p>k f>t, under and free.
Null      the lengths L dealt among the first lines of the same page (the x of every gallows and its line kept),
          NULL_DRAWS draws; z and the share of draws at or above.
Controls  on the manuscript's own first lines and positions, the p / f status of every gallows redrawn:
          (i) plant: p / f with the manuscript's share under the text, PLANT_RATIO times it free (study 146's ratio
              2.25), PLANT_DRAWS draws, must give z >= 3 in at least 0.8 of them;
          (ii) the same share in both zones, must give z < 3 in at least 0.8 of them.
Registered with box.control before any measurement.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze uv run --project .. python ../workbench/b0/2026-12-16_misto/misto_space_above.py > results/2026-12-16_space_above/space_above_run.txt
"""

from __future__ import annotations

import random
import collections
from dataclasses import dataclass, replace

import numpy as np

from box import control
from box import sources

import meze_line_centre as centre_probe

SEED = 20261216
MARGIN = 3
NULL_DRAWS = 2000
PLANT_DRAWS = 20
PLANT_NULL_DRAWS = 500
PLANT_RATIO = 2.25
GALLOWS = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}
PF = {"p", "f", "cph", "cfh"}
TO_KT = {"p": "k", "f": "t", "cph": "ckh", "cfh": "cth"}
PREDICTION = """\
(1) if study 146 holds in ZL as a whole: free minus under clearly positive in the paragraph first lines, z >= 3.
(2) strongest in hand 3 (where 146 measured), present in B.
(3) the page's first lines (all free) near the free share; the ordinary lines' p / f share low in both zones.
(4) I396 stands if, under the text alone, the first line still writes p / f far above the ordinary lines and its
    mapped words stay foreign to the page; it falls if the p / f surplus lives in the free zone only."""
RULE = control.Rule(
    holds="z >= 3",
    checks=(
        control.Check("plant, room raises p / f", ("plant room",), "z >= 3", "at least 0.8"),
        control.Check("no room effect, nothing seen", ("plant flat",), "z < 3", "at least 0.8"),
    ),
    power=None,
    show=("value", "z"),
    prediction=PREDICTION,
)
Line = centre_probe.Line


@dataclass(frozen=True)
class Site:
    """A gallows outside its line's first word: its line's index and page, its centre x, the length of the line above
    (None on a page's first line), whether it is p / f, its word."""

    line: int
    page: str
    x: float
    above: int | None
    pf: bool
    word: tuple[str, ...]

    def zone(self, above: int | None = None) -> str | None:
        """under / free against the line above (or a dealt length), None between or with no line above."""
        limit = self.above if above is None else above
        if limit is None:
            return None
        if self.x <= limit - MARGIN:
            return "under"
        if self.x >= limit + MARGIN:
            return "free"
        return None


def main() -> None:
    run = control.Control("space_above", RULE, free_minus_under, SEED, None, __file__)
    print(run.header(sources.banner(sources.pages("zl"))), flush=True)
    print(f"margin {MARGIN} characters, null draws {NULL_DRAWS}, plant draws {PLANT_DRAWS}, plant ratio {PLANT_RATIO}")
    rng = random.Random(SEED)
    lines = centre_probe.lines_of("zl", None, None)
    pages = list(sources.pages("zl"))
    language = {page.name: page.language for page in pages}
    hand = {page.name: page.hand for page in pages}
    sites = sites_of(lines)
    first = [s for s in sites if lines[s.line].first_of_paragraph and s.above is not None]
    middle = [s for s in sites if not lines[s.line].first_of_paragraph]
    page_first = [s for s in sites if lines[s.line].first_of_paragraph and s.above is None]

    print("\n(0) controls first, on the first lines of ZL")
    base = share([s for s in first if s.zone() == "under"])
    for name, ratio in (("plant room", PLANT_RATIO), ("plant flat", 1.0)):
        zs = []
        for _ in range(PLANT_DRAWS):
            planted = [
                replace(s, pf=rng.random() < base * (ratio if s.zone() == "free" else 1.0)) for s in first
            ]
            zs.append(tested(planted, rng, PLANT_NULL_DRAWS)[2])
        seen = sum(z >= 3 for z in zs)
        print(
            f"  {name}: p / f under {base:.3f}, free {base * ratio:.3f};"
            f" z >= 3 in {seen} of {PLANT_DRAWS} (median z {np.median(zs):+.1f})"
        )

    print("\n(1) and (2) paragraph first lines with a paragraph above on the same page: share of p / f among gallows")
    groups = {"ZL all": first}
    for lang in ("A", "B"):
        groups[f"ZL {lang}"] = [s for s in first if language.get(s.page) == lang]
    for h in ("1", "2", "3"):
        groups[f"ZL hand {h}"] = [s for s in first if hand.get(s.page) == h]
    groups["ZL quire 20 (f103r to f116r), hand 3"] = [s for s in groups["ZL hand 3"] if in_quire20(s.page)]
    for name, group in groups.items():
        print(describe(name, group, rng), flush=True)

    print("\n(3) beside")
    print(describe("other lines of a paragraph (line above in the same paragraph)", middle, rng), flush=True)
    print(f"  page's first lines (no line above): p / f {share(page_first):.3f} of {len(page_first)} gallows")
    print(f"  ordinary lines, all positions: p / f {share(middle):.3f} of {len(middle)} gallows")

    print("\n(4) I396 by the zone (first lines with a paragraph above), mapping p>k f>t")
    rest = page_vocabulary(lines)
    for name in ("ZL all", "ZL A", "ZL B", "ZL hand 3"):
        print(describe_content(name, groups[name], rest, share(middle)), flush=True)


def width(word: tuple[str, ...]) -> int:
    return sum(len(u) for u in word)


def line_length(line: Line) -> int:
    return sum(width(w) for w in line.words) + len(line.words) - 1


def sites_of(lines: list[Line]) -> list[Site]:
    """Every gallows of every line outside the line's first word, measured against the line above on its page."""
    out = []
    for k, line in enumerate(lines):
        above = line_length(lines[k - 1]) if k and lines[k - 1].page == line.page else None
        x = 0
        for i, word in enumerate(line.words):
            at = x
            for unit in word:
                if unit in GALLOWS and i:
                    out.append(Site(k, line.page, at + len(unit) / 2, above, unit in PF, word))
                at += len(unit)
            x += width(word) + 1
    return out


def share(sites: list[Site]) -> float:
    return float(np.mean([s.pf for s in sites])) if sites else float("nan")


def free_minus_under(sites: list[Site], dealt: dict[int, int] | None = None) -> tuple[float, float, float, int, int]:
    """p / f free minus under; dealt: a length of the line above for every line, instead of its own."""
    zones = collections.defaultdict(list)
    for s in sites:
        zones[s.zone(dealt[s.line] if dealt else None)].append(s.pf)
    f = float(np.mean(zones["free"])) if zones["free"] else float("nan")
    u = float(np.mean(zones["under"])) if zones["under"] else float("nan")
    return f - u, f, u, len(zones["free"]), len(zones["under"])


def tested(sites: list[Site], rng: random.Random, draws: int) -> tuple[float, np.ndarray, float, float]:
    """Value, the null's draws, z and the share of draws at or above: the lengths above dealt within the page."""
    own = {s.line: s.above for s in sites}
    by_page = collections.defaultdict(list)
    for s in sites:
        if s.line not in by_page[s.page]:
            by_page[s.page].append(s.line)
    value = free_minus_under(sites)[0]
    null = []
    for _ in range(draws):
        dealt = {}
        for keys in by_page.values():
            values = [own[k] for k in keys]
            rng.shuffle(values)
            dealt.update(zip(keys, values))
        d = free_minus_under(sites, dealt)[0]
        if not np.isnan(d):
            null.append(d)
    null = np.array(null)
    z = (value - null.mean()) / null.std() if null.std() > 0 else float("nan")
    return value, null, z, float(np.mean(null >= value))


def describe(name: str, sites: list[Site], rng: random.Random) -> str:
    diff, f, u, nf, nu = free_minus_under(sites)
    _, null, z, p = tested(sites, rng, NULL_DRAWS)
    return (
        f"  {name}: {len({s.line for s in sites})} lines with a gallows; p / f free {f:.3f} ({nf} gallows), under {u:.3f} ({nu});"
        f" free minus under {diff:+.3f}; null {null.mean():+.3f} ± {null.std():.3f}, z {z:+.1f},"
        f" draws at or above {p:.4f}"
    )


def mapped(word: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(TO_KT.get(u, u) for u in word)


def page_vocabulary(lines: list[Line]) -> dict[str, collections.Counter]:
    """The words of the ordinary lines of every page."""
    out = collections.defaultdict(collections.Counter)
    for line in lines:
        if not line.first_of_paragraph:
            out[line.page].update(line.words)
    return out


def describe_content(name: str, sites: list[Site], rest: dict[str, collections.Counter], ordinary: float) -> str:
    rows = [f"  {name}: ordinary lines p / f {ordinary:.3f}"]
    for zone in ("under", "free"):
        here = [s for s in sites if s.zone() == zone]
        words = {(s.line, s.page, s.word) for s in here if s.pf}
        before = sum(rest[page][w] > 0 for _, page, w in words) / max(1, len(words))
        after = sum(rest[page][mapped(w)] > 0 for _, page, w in words) / max(1, len(words))
        rows.append(
            f"    {zone:5s}: p / f {share(here):.3f} of {len(here)} gallows; of its {len(words)} words with p / f,"
            f" words of the rest of the page {before:.3f} before, {after:.3f} after p>k f>t"
        )
    return "\n".join(rows)


def in_quire20(page: str) -> bool:
    number = int("".join(ch for ch in page[1:] if ch.isdigit()) or 0)
    return 103 <= number <= 116


if __name__ == "__main__":
    main()
