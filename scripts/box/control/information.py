"""
Information of a value beyond the word it sits in: the plug-in I(value; page | word) and the conditional entropy
over groups of tokens by word (conditional_mi, conditional_entropy; as_numbers) and the cross-word correlation of
the shifts within a page (cross_word_correlation). Taken verbatim from page_e_given_skeleton.py in phase 1b of the
refactor.
"""

from __future__ import annotations

import math
import numpy as np
from collections import Counter


def conditional_mi(groups: list[tuple[list, list]]) -> float:
    """Plug-in I(value; page | word) in bits, weighted by the tokens of each word."""
    total = sum(len(v) for v, _ in groups)
    if not total:
        return math.nan
    out = 0.0
    for values, pages in groups:
        n = len(values)
        joint = Counter(zip(values, pages))
        pv, pp = Counter(values), Counter(pages)
        out += sum(c * math.log2(c * n / (pv[v] * pp[p])) for (v, p), c in joint.items()) / total
    return out


def conditional_entropy(groups: list[tuple[list, list]]) -> float:
    total = sum(len(v) for v, _ in groups)
    if not total:
        return math.nan
    out = 0.0
    for values, _ in groups:
        n = len(values)
        out -= sum(c * math.log2(c / n) for c in Counter(values).values()) / total
    return out


def cross_word_correlation(groups: list[tuple[list, list]], _pages: list[str] | None) -> float:
    """Mean product of the shifts of two tokens of one page with different words, over the mean square shift."""
    page_sum: Counter = Counter()
    page_n: Counter = Counter()
    word_page_sum: Counter = Counter()
    word_page_n: Counter = Counter()
    square, total = 0.0, 0
    for k, (values, pages) in enumerate(groups):
        x = as_numbers(values)
        x = x - x.mean()
        square += float((x**2).sum())
        total += len(x)
        for v, p in zip(x, pages):
            page_sum[p] += v
            page_n[p] += 1
            word_page_sum[(k, p)] += v
            word_page_n[(k, p)] += 1
    if not total or not square:
        return math.nan
    within_sum = Counter()
    within_n = Counter()
    for (k, p), v in word_page_sum.items():
        within_sum[p] += v * v
        within_n[p] += word_page_n[(k, p)] ** 2
    products = sum((page_sum[p] ** 2 - within_sum[p]) / 2 for p in page_sum)
    pairs = sum((page_n[p] ** 2 - within_n[p]) / 2 for p in page_n)
    return (products / pairs) / (square / total) if pairs else math.nan


def as_numbers(values: list) -> np.ndarray:
    return np.array([1.0 if v == "k" else 0.0 for v in values]) if isinstance(values[0], str) else np.array([float(v) for v in values])
