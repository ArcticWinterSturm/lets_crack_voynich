"""
Can the wheel of the page be found without guessing it: is there any grouping of the sheets inside which the
seam changes what follows, and does a grouping found in one half of the lines hold in the other half?

The groupings a scribe could keep without a note (page by two and four, side, sheet by two and four, quire,
kind of page) do not stand out of random groupings (state_groups.py, FAKTA I50). That leaves a wheel set by
something not on that list. Here the grouping is not guessed but searched for.

Measure   That of state_kinds.py: G of the table (last glyph of the word before) x (next word) inside the
          strata made of the group of the sheet and the word, minus the mean of the same with the states
          dealt anew inside the strata (PERMS times, by the same random draws for every grouping, so that the
          search climbs a fixed surface), in thousandths of a bit per pair. The difference from scrambled
          lines is left out: in state_groups.py the scrambled lines stand at zero for every grouping.
Search    The sheets dealt into GROUPS groups at random, then one sheet at a time moved to the group that
          raises the measure most, until no move helps; RESTARTS starts, the best kept.
Test      The lines of the text split into two halves (every other line). The search runs on each half apart.
          A grouping that is a wheel holds in the half it was not found in: its measure there, against the
          same groups dealt anew among the sheets (DEALS times), as z. And the two halves find the same
          grouping: the adjusted Rand index of the two (1 the same, 0 as alike as chance).
Planted   A Latin text one letter per word, the table another for every pair of group and last glyph, the
          group a random grouping of the sheets into four; 0 and 25 % of null words. The search must find it
          (adjusted Rand index against the truth) and both numbers of the test must show it; the measure of
          the true grouping itself, in the whole text and in each half, is printed next to it. And the same
          text with the table by the last glyph alone (no wheel), where the test must show nothing.
Text      Five forms; hands 2 and 3 together, and hand 1. Free variants merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_groups_search.py > state_groups_search_run.txt
"""

from __future__ import annotations

import numpy as np
import state_kinds
import state_groups
from collections import Counter
from dataclasses import dataclass
from table_cipher_bench import letters_of

GROUPS = (2, 4)
PERMS = 12
RESTARTS = 3
DEALS = 200
HANDS = ("23", "1")


def main() -> None:
    rng = np.random.default_rng(23)
    latin = letters_of(state_kinds.PLAIN)
    print("a grouping of the sheets searched for in each half of the lines: its measure in its own half and in the other half (thousandths of a bit per pair), z of the other half against the groups dealt anew, and the likeness of the groupings of the two halves (adjusted Rand index)")
    for hands in HANDS:
        lines = state_groups.text(state_kinds.FORMS[0][1], hands)
        sheets = [line.sheet for line in lines]
        truth = state_groups.random_groups(lines, rng)
        print(f"\n##### planted in the lines of hands {hands}: {len(lines)} lines, {len(set(sheets))} sheets")
        for nulls in state_kinds.NULL_SHARES:
            planted = state_kinds.planted(state_groups.labelled(lines, truth), latin, nulls, "sheet and seam", rng)
            report(f"hidden wheel of four, nulls {nulls}", state_groups.relabelled(planted, sheets), dict(zip(sheets, truth)), rng)
        report("no wheel, the table by the last glyph alone", state_kinds.planted(state_groups.labelled(lines, sheets), latin, 0.0, "seam", rng), None, rng)

    for form, layers in state_kinds.FORMS:
        for hands in HANDS:
            lines = state_groups.text(layers, hands)
            print(f"\n##### {form}, hands {hands}: {len(lines)} lines")
            report("manuscript", state_groups.labelled(lines, [line.sheet for line in lines]), None, rng)


def report(name: str, lines: list[state_kinds.Line], truth: dict[str, str] | None, rng: np.random.Generator) -> None:
    pairs = state_kinds.Pairs.of(lines)
    sheets = sorted({line.sheet for line in lines if len(line.words) >= state_kinds.INNER + 2})
    halves = [View.of(pairs, half, rng) for half in (0, 1)]
    whole = View.of(pairs, None, rng)
    print(f"\n  {name}")
    for groups in GROUPS:
        found = [search(half, groups, len(sheets), rng) for half in halves]
        line = f"    {groups} groups"
        for own, other in ((0, 1), (1, 0)):
            held = halves[other].gain(found[own])
            dealt = np.array([halves[other].gain(rng.permutation(found[own])) for _ in range(DEALS)])
            line += f" | half {own + 1}: own {halves[own].gain(found[own]):6.1f}, other {held:6.1f}, z {(held - dealt.mean()) / dealt.std():+5.1f}"
        line += f" | halves alike {likeness(found[0], found[1]):+.2f}"
        best = search(whole, groups, len(sheets), rng)
        if truth is not None:
            known = np.array([int(truth[sheet]) for sheet in sheets])
            line += f" | found in the whole text against the truth {likeness(best, known):+.2f}, in the halves {likeness(found[0], known):+.2f} {likeness(found[1], known):+.2f}"
        print(line, flush=True)
        print(f"      the whole text, measure {whole.gain(best):6.1f}: " + " / ".join(" ".join(sheet for sheet, group in zip(sheets, best) if group == number) for number in range(groups)), flush=True)

    if truth is not None:
        aside = np.random.default_rng(41)
        known = np.array([int(truth[sheet]) for sheet in sheets])
        parts = []
        for part, sample in (("the whole text", whole), ("half 1", halves[0]), ("half 2", halves[1])):
            dealt = np.array([sample.gain(aside.permutation(known)) for _ in range(DEALS)])
            parts.append(f"{part} {sample.gain(known):6.1f} against {dealt.mean():6.1f} ± {dealt.std():4.1f} (z {(sample.gain(known) - dealt.mean()) / dealt.std():+5.1f})")
        print("    the true grouping against the same groups dealt anew: " + " | ".join(parts), flush=True)


def search(sample: View, groups: int, sheets: int, rng: np.random.Generator) -> np.ndarray:
    """
    The grouping of the sheets with the highest measure a search by single moves reaches.
    """
    best, best_gain = None, -np.inf
    for _ in range(RESTARTS):
        dealt = rng.integers(groups, size=sheets)
        gain = sample.gain(dealt)
        moved = True
        while moved:
            moved = False
            for sheet in rng.permutation(sheets):
                tried = []
                for group in range(groups):
                    if group != dealt[sheet]:
                        other = dealt.copy()
                        other[sheet] = group
                        tried.append((sample.gain(other), group))

                top, group = max(tried)
                if top > gain:
                    dealt[sheet], gain, moved = group, top, True

        if gain > best_gain:
            best, best_gain = dealt, gain

    return best


def likeness(first: np.ndarray, second: np.ndarray) -> float:
    """
    The adjusted Rand index of two groupings of the same sheets.
    """
    both = Counter(zip(first.tolist(), second.tolist()))
    pairs = sum(n * (n - 1) / 2 for n in both.values())
    rows = sum(n * (n - 1) / 2 for n in Counter(first.tolist()).values())
    columns = sum(n * (n - 1) / 2 for n in Counter(second.tolist()).values())
    awaited = rows * columns / (len(first) * (len(first) - 1) / 2)
    top = (rows + columns) / 2
    return (pairs - awaited) / (top - awaited) if top != awaited else 0.0


@dataclass
class View:
    """
    The pairs of neighbouring inner words: the class of the last glyph before, the word, the next word, the
    sheet; and the random draws by which the states are dealt anew inside the strata.
    """

    state: np.ndarray
    word: np.ndarray
    after: np.ndarray
    sheet: np.ndarray
    draws: np.ndarray

    @classmethod
    def of(cls, pairs: state_kinds.Pairs, half: int | None, rng: np.random.Generator) -> View:
        at = np.flatnonzero((pairs.line[:-2] == pairs.line[2:]) & (pairs.types[1:-1] < state_kinds.TOP)) + 1
        if half is not None:
            at = at[pairs.line[at] % 2 == half]
        return cls(pairs.last[at - 1], pairs.types[at], pairs.types[at + 1], pairs.sheet[at], rng.random((PERMS, len(at))))

    def gain(self, groups: np.ndarray) -> float:
        stratum = self.word + state_kinds.TOP * groups[self.sheet]
        places = np.argsort(stratum, kind="stable")
        dealt = []
        for draw in self.draws:
            state = np.empty_like(self.state)
            state[places] = self.state[np.lexsort((draw, stratum))]
            dealt.append(state_kinds.g_inside(state, stratum, self.after))

        over = state_kinds.g_inside(self.state, stratum, self.after) - float(np.mean(dealt))
        return over / (2 * np.log(2) * len(self.word)) * 1000


if __name__ == "__main__":
    main()
