"""
The word link with the line edges out (word_link_bound, 26 Oct 2026): a text coded word -> plain letter (Coded,
deal), its lines (on_lines), the words without the first and last of a line (trimmed) and the 17 letters of the row
(LETTERS17, FOLD17, ROW_PLACES). Taken verbatim from word_link_bound.py in phase 1b of the refactor.
"""

from __future__ import annotations

import math
import numpy
import random
import itertools
import statistics
from collections import Counter

LETTERS17 = "abcdefgilmnoprstu"
FOLD17 = {"j": "i", "y": "i", "v": "u", "w": "u", "k": "c", "q": "c", "x": "s", "z": "s", "h": ""}
ROW_PLACES = 17
H5 = 5


class Coded:
    """Lines of tokens as integer codes with their line and page, for the plug-in MI of neighbours and its nulls in numpy."""

    def __init__(self, lines: list[list], pages: list[str], edges: bool = False) -> None:
        codes: dict = {}
        page_codes: dict = {}
        tokens, line_of, page_of = [], [], []
        for k, (line, page) in enumerate(zip(lines, pages)):
            for w in line:
                tokens.append(codes.setdefault(w, len(codes)))
                line_of.append(k)
                page_of.append(page_codes.setdefault(page, len(page_codes)))
        self.words = list(codes)
        self.tokens = numpy.array(tokens, dtype=numpy.int64)
        self.line = numpy.array(line_of, dtype=numpy.int64)
        self.page = numpy.array(page_of, dtype=numpy.int64)
        self.same_line = self.line[1:] == self.line[:-1]
        self.size = len(codes)
        if edges:
            units: dict = {}
            self.last = numpy.array([units.setdefault(("last", w[-1]), len(units)) for w in self.words], dtype=numpy.int64)
            self.first = numpy.array([units.setdefault(("first", w[0]), len(units)) for w in self.words], dtype=numpy.int64)
            self.edge_size = len(units)
            classes: dict = {}
            self.edge_class = numpy.array([classes.setdefault((w[0], w[-1]), len(classes)) for w in self.words], dtype=numpy.int64)

    def permuted(self, rng: numpy.random.Generator) -> numpy.ndarray:
        """The tokens with the words of every line permuted (lines are contiguous runs)."""
        return self.tokens[numpy.lexsort((rng.random(len(self.tokens)), self.line))]

    def seam_swapped(self, rng: numpy.random.Generator) -> numpy.ndarray:
        """Every token replaced by a token of the text with the same first and last unit, drawn without replacement."""
        cls = self.edge_class[self.tokens]
        order = numpy.argsort(cls, kind="stable")
        shuffled = order[numpy.lexsort((rng.random(len(order)), cls[order]))]
        out = numpy.empty_like(self.tokens)
        out[order] = self.tokens[shuffled]
        return out

    def mi(self, tokens: numpy.ndarray | None = None, left_map=None, right_map=None, size: int | None = None, by_page: bool = False) -> float:
        """Plug-in MI (bits) of neighbours in a line; left/right maps recode the members (edges, top); by_page: given the page."""
        t = self.tokens if tokens is None else tokens
        a, b = t[:-1][self.same_line], t[1:][self.same_line]
        if left_map is not None:
            a, b = left_map[a], right_map[b]
        n = len(a)
        if not n:
            return math.nan
        v = size or self.size
        if by_page:
            p = self.page[:-1][self.same_line]
            pairs = numpy.unique((p * v + a) * v + b, return_counts=True)
            left = numpy.unique(p * v + a, return_counts=True)
            right = numpy.unique(p * v + b, return_counts=True)
            per_page = numpy.bincount(p)
            key, c = pairs
            pa, pb, pp = (key // v), (key // (v * v)) * v + key % v, key // (v * v)
            lc = left[1][numpy.searchsorted(left[0], pa)]
            rc = right[1][numpy.searchsorted(right[0], pb)]
            return float(numpy.sum(c / n * numpy.log2(c * per_page[pp] / (lc * rc))))
        key, c = numpy.unique(a * v + b, return_counts=True)
        lc = numpy.bincount(a, minlength=v)[key // v]
        rc = numpy.bincount(b, minlength=v)[key % v]
        return float(numpy.sum(c / n * numpy.log2(c * n / (lc * rc))))

    def link(self, rng: numpy.random.Generator, draws: int, null: str = "line", **kwargs) -> tuple[float, float, float]:
        """(excess, null sd, z) of mi(**kwargs) against `draws` draws of the null (line: in-line permutation; seam; global: all tokens permuted)."""
        observed = self.mi(**kwargs)
        drawn = {"line": self.permuted, "seam": self.seam_swapped, "global": lambda r: r.permutation(self.tokens)}[null]
        nulls = [self.mi(drawn(rng), **kwargs) for _ in range(draws)]
        mean, sd = statistics.fmean(nulls), statistics.stdev(nulls)
        return observed - mean, sd, (observed - mean) / sd if sd else math.nan


def trimmed(lines: list[list], pages: list[str]) -> tuple[list[list], list[str]]:
    """The lines without their first and last word (lines of fewer than four words keep no pair and go)."""
    kept = [(line[1:-1], page) for line, page in zip(lines, pages) if len(line) >= 4]
    return [line for line, _ in kept], [page for _, page in kept]


def deal(vocabulary: Counter, places: int, homophones: str, rng: random.Random) -> list[tuple[list, list[float]]]:
    """
    The cipher words of every output place with their cumulative weights: the hand's types dealt round the places
    and drawn by their counts ("hand"), H5 or 1 distinct types per place drawn uniformly ("h5", "h1").
    """
    types = sorted(vocabulary)
    rng.shuffle(types)
    if homophones == "hand":
        groups = [types[k::places] for k in range(places)]
        return [(g, list(itertools.accumulate(vocabulary[w] for w in g))) for g in groups]
    h = H5 if homophones == "h5" else 1
    groups = [types[k * h : (k + 1) * h] for k in range(places)]
    return [(g, list(itertools.accumulate(1.0 for _ in g))) for g in groups]


def on_lines(tokens: list, layout: list) -> list[list]:
    return [list(tokens[s.at : s.at + s.length]) for s in layout]
