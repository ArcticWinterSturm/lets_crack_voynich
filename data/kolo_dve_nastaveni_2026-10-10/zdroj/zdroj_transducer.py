"""
A transformation fixed by a sign, learned from pairs (cell of the ring, word of the line).

Model     A cell is rewritten glyph by glyph: a glyph is kept or changed, dropped, or a glyph is added.
          Before any pair is seen the model is the prior: a glyph stays itself (SAME), turns into its free
          variant (VARIANT: k/t, p/f, ch/sh, i runs), is dropped (DROPPED) or turns into another glyph by the
          frequency of glyphs; a glyph is added with ADDED. Glyphs added before the first or after the last
          glyph of the cell cost only END each (the leaf adds starts and endings freely).
Learning  The pairs are aligned with the current model and the counts of kept, changed, dropped and added
          glyphs are laid over the prior with PRIOR_WEIGHT pseudo-counts, twice.
Score     Log odds of the best alignment of a cell and a word against glyphs drawn by frequency: above zero
          when the word looks like the cell rewritten by this transformation.
"""

from __future__ import annotations

import math
import zdroj_common as common
from collections import Counter

PRIOR_WEIGHT = 2.0
SAME = 0.6
VARIANT = 0.15
DROPPED = 0.1
ADDED = 0.25
ADDED_WEIGHT = 4.0
END = -0.3
FLOOR = 0.002
PARTNERS = {"k": ("t",), "t": ("k",), "p": ("f",), "f": ("p",), "ch": ("sh",), "sh": ("ch",), "ckh": ("cth",), "cth": ("ckh",), "cph": ("cfh",), "cfh": ("cph",), "i": ("ii",), "ii": ("i", "iii"), "iii": ("ii",)}


def background_of(words: list[str]) -> dict[str, float]:
    counts = Counter(glyph for word in words for glyph in common.glyphs(word))
    total = sum(counts.values())
    return {glyph: count / total for glyph, count in counts.items()}


class Transformation:
    def __init__(self, background: dict[str, float]) -> None:
        self.background = background
        self.changed: Counter = Counter()
        self.dropped: Counter = Counter()
        self.added: Counter = Counter()
        self.seen: Counter = Counter()
        self.words = 0
        self.scores: dict[tuple[str, str], float] = {}

    def learn(self, pairs: list[tuple[str, str]], rounds: int = 2) -> Transformation:
        for _ in range(rounds):
            aligned = [self.steps(cell, word) for cell, word in pairs]
            self.changed, self.dropped, self.added, self.seen = Counter(), Counter(), Counter(), Counter()
            self.words = len(pairs)
            self.scores = {}
            for steps in aligned:
                for before, after in steps:
                    if before is None:
                        self.added[after] += 1
                        continue

                    self.seen[before] += 1
                    if after is None:
                        self.dropped[before] += 1
                        continue

                    self.changed[before, after] += 1
        return self

    def score(self, cell: str, word: str) -> float:
        if (cell, word) not in self.scores:
            self.scores[cell, word] = self.aligned(common.glyphs(cell), common.glyphs(word))[0]
        return self.scores[cell, word]

    def steps(self, cell: str, word: str) -> list[tuple[str | None, str | None]]:
        return [(before, after) for before, after, counted in self.aligned(common.glyphs(cell), common.glyphs(word))[1] if counted]

    def aligned(self, cell: tuple[str, ...], word: tuple[str, ...]) -> tuple[float, list[tuple[str | None, str | None, bool]]]:
        """
        The best alignment: its log odds and its steps (glyph before, glyph after, counted in learning);
        glyphs added at the two ends of the cell are steps that learning does not count.
        """
        rows, columns = len(cell), len(word)
        best = [[0.0] * (columns + 1) for _ in range(rows + 1)]
        back = [[0] * (columns + 1) for _ in range(rows + 1)]
        for column in range(1, columns + 1):
            best[0][column] = column * END
            back[0][column] = 2
        for row in range(1, rows + 1):
            best[row][0] = best[row - 1][0] + self.odds_dropped(cell[row - 1])
            back[row][0] = 1
            for column in range(1, columns + 1):
                options = (
                    best[row - 1][column - 1] + self.odds_changed(cell[row - 1], word[column - 1]),
                    best[row - 1][column] + self.odds_dropped(cell[row - 1]),
                    best[row][column - 1] + (self.odds_added(word[column - 1]) if row < rows else END),
                )
                back[row][column] = max(range(3), key=options.__getitem__)
                best[row][column] = options[back[row][column]]

        steps: list[tuple[str | None, str | None, bool]] = []
        row, column = rows, columns
        while row or column:
            move = back[row][column]
            if move == 0:
                steps.append((cell[row - 1], word[column - 1], True))
                row, column = row - 1, column - 1
            elif move == 1:
                steps.append((cell[row - 1], None, True))
                row -= 1
            else:
                steps.append((None, word[column - 1], 0 < row < rows))
                column -= 1
        return best[rows][columns], steps[::-1]

    def odds_changed(self, before: str, after: str) -> float:
        chance = (self.changed[before, after] + PRIOR_WEIGHT * self.prior(before, after)) / (self.seen[before] + PRIOR_WEIGHT)
        return math.log(chance / self.background.get(after, FLOOR))

    def odds_dropped(self, before: str) -> float:
        return math.log((self.dropped[before] + PRIOR_WEIGHT * DROPPED) / (self.seen[before] + PRIOR_WEIGHT))

    def odds_added(self, after: str) -> float:
        return math.log(min(0.9, (self.added[after] + ADDED * ADDED_WEIGHT) / (self.words + ADDED_WEIGHT)))

    def prior(self, before: str, after: str) -> float:
        partners = PARTNERS.get(before, ())
        if after == before:
            return SAME

        if after in partners:
            return VARIANT / len(partners)

        return (1.0 - SAME - DROPPED - (VARIANT if partners else 0.0)) * self.background.get(after, FLOOR)

    def rules(self, least: int = 2) -> str:
        """
        What the learned pairs changed: glyph changes, drops and additions seen at least `least` times.
        """
        changes = [f"{before}>{after} x{count}" for (before, after), count in self.changed.most_common() if before != after and count >= least]
        drops = [f"{before}>- x{count}" for before, count in self.dropped.most_common() if count >= least]
        adds = [f"+{after} x{count}" for after, count in self.added.most_common() if count >= least]
        kept = sum(count for (before, after), count in self.changed.items() if before == after)
        return f"kept {kept} of {sum(self.seen.values())} glyphs; " + ", ".join(changes + drops + adds)
