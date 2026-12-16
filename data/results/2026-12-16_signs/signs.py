"""Read the A21 sample through BOX and score conditional sign tables."""

from __future__ import annotations

import csv
import dataclasses
from pathlib import Path
from collections import Counter
from collections import defaultdict

import numpy as np
from box import sources
from box.language import attached
from box.language.bench_seam import BENCHES
from box.language.bench_seam import GALLOWS

HERE = Path(__file__).resolve().parent
SCOPES = ("paragraph", "line")
MATCHES = ("base", "page_end", "page_edges", "page_base")
TARGETS = ("second", "third", "gallows", "folded", "delay")
MISSING = "-"
FOLD = {"p": "k", "f": "t"}
FORMS = {**{g: g for g in GALLOWS}, **BENCHES, **{"c" + g: g for g in GALLOWS}}


@dataclasses.dataclass(frozen=True)
class Site:
    location: str
    scope: str
    page: str
    hand: str
    language: str
    sign: str
    base: str
    left: str
    right: str
    length: int
    second: str
    third: str
    gallows: str
    folded: str
    delay: str
    continuation: str

    def key(self, match: str) -> tuple[str, ...]:
        return {
            "base": (self.hand, self.language, self.base),
            "page_end": (self.page, self.right),
            "page_edges": (self.page, self.left, self.right),
            "page_base": (self.page, self.base),
        }[match]


def targets(words: list[sources.Word]) -> tuple[str, ...]:
    """Take words after the complete opening. Delay counts written words, including unreadable ones."""
    readings = [w.readings(1)[0] for w in words]
    heads = [(r[0] if r else "?") for r in readings[:2]]
    heads += [MISSING] * (2 - len(heads))
    for place, reading in enumerate(readings, 2):
        for unit in reading:
            if unit in FORMS:
                g = FORMS[unit]
                return *heads, g, FOLD.get(g, g), str(place) if place < 4 else "4+"

    return *heads, MISSING, MISSING, MISSING


def sites() -> list[Site]:
    """Join original line and attached sign on location and verify spelling."""
    lines = {line[0].locus: line for line in sources.lines("zl", kind="P")}
    hits = attached.candidates()
    print(sources.banner(hits))
    rows = []
    for h in hits:
        word = h.word
        line = lines[word.locus]
        assert line[0] == word and word.written == h.letter + h.base
        units = [symbol for slot in sources.CANON.units(h.base) for symbol in slot[0]]
        rows.append(
            Site(
                h.location,
                h.scope,
                word.page,
                word.hand,
                word.language,
                h.letter,
                h.base,
                units[0],
                units[-1],
                len(line),
                *targets(line[1:]),
                " ".join(w.written for w in line[1:]),
            )
        )

    assert len(rows) == len({row.location for row in rows}) == 1125
    return rows


def save(name: str, rows: list[dict]) -> None:
    with (HERE / name).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


class Design:
    """One scope and matching rule. Constant-sign strata cancel exactly."""

    def __init__(self, rows: list[Site], scope: str, match: str) -> None:
        groups = defaultdict(list)
        for row in rows:
            if row.scope == scope:
                groups[row.key(match)].append(row)

        self.cells = [g for g in groups.values() if len({r.sign for r in g}) > 1]
        self.rows = [row for cell in self.cells for row in cell]
        self.sizes = np.array([len(g) for g in self.cells])
        self.starts = self.sizes.cumsum() - self.sizes
        self.labels, self.signs = np.unique([r.sign for r in self.rows], return_inverse=True)
        self.classes = np.isin(self.labels, list("pf" if scope == "paragraph" else "yd"))
        self.codes = [np.unique([getattr(r, t) for r in self.rows], return_inverse=True)[1] for t in TARGETS]
        self.columns = [self.centered(c) for c in self.codes]

    def centered(self, codes: np.ndarray) -> np.ndarray:
        """Subtract each cell's outcome frequencies before pooling by sign."""
        indicators = np.eye(codes.max() + 1)[codes]
        means = np.add.reduceat(indicators, self.starts, axis=0) / self.sizes[:, None]
        return indicators - np.repeat(means, self.sizes, axis=0)

    def shuffles(self, rng: np.random.Generator, count: int, real: bool) -> np.ndarray:
        codes = np.tile(self.signs, (count + 1, 1))
        for start, n in zip(self.starts, self.sizes):
            block = codes[int(real) :, start : start + n]
            rng.permuted(block, axis=1, out=block)

        return codes

    def energy(self, codes: np.ndarray, columns: np.ndarray) -> np.ndarray:
        total = np.zeros(len(codes))
        for sign in range(len(self.labels)):
            deviations = (codes == sign) @ columns
            total += np.square(deviations).sum(axis=1)
        return total

    def plant(self, rng: np.random.Generator, signs: np.ndarray, target: int, strength: float) -> np.ndarray:
        """Overwrite only the synthetic target. Condition on the new margins in every shuffle."""
        codes = self.codes[target].copy()
        top = Counter(codes.tolist()).most_common(2)
        if len(top) < 2:
            return self.columns[target]

        choice = np.where(self.classes[signs], top[0][0], top[1][0])
        overwrite = rng.random(len(codes)) < strength
        codes[overwrite] = choice[overwrite]
        return self.centered(codes)


def tails(scores: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Symmetric maximum over targets. Ties count against the observation."""
    sd = scores.std(axis=0)
    z = (scores - scores.mean(axis=0)) / np.where(sd < 1e-10, 1, sd)
    z[:, sd < 1e-10] = 0
    p = (z.max(axis=1)[:, None] >= z[0] - 1e-10).mean(axis=0)
    return z[0], np.minimum(1, len(SCOPES) * p)
