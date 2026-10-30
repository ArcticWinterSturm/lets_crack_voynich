"""
The sigma of a page: how far the number of e or i per word on a page lies from the hand (page_sigma, i_item,
MIN_PAGE_ITEMS; f66r_column_e). Taken verbatim from f66r_column_e.py in phase 1b of the refactor.
"""

from __future__ import annotations

import math
import statistics

from box.language import e_state
from box.language import i_tokens

MIN_PAGE_ITEMS = {"e": 20, "i": 8}


def i_item(written: str) -> tuple[object, int] | None:
    """The key and the number of i exactly as i_state_mark.tokens_of."""
    m = i_tokens.FAMILY.search(written)
    if m is None:
        return None
    return f"{written[: m.start() + 1]}·{written[m.end() - 1 :]}", m.end() - m.start() - 2


def page_sigma(tokens: list[e_state.Token], min_items: int) -> tuple[float, int]:
    """The sd of the true page means of the excess per token over the key's mean in the hand, and the number of pages."""
    sums: dict[object, list[int]] = {}
    for t in tokens:
        sums.setdefault(t.key, []).append(t.value)
    means = {k: statistics.fmean(v) for k, v in sums.items()}
    by_page: dict[str, list[float]] = {}
    for t in tokens:
        by_page.setdefault(t.page, []).append(t.value - means[t.key])
    pages = [xs for xs in by_page.values() if len(xs) >= min_items]
    page_means = [statistics.fmean(xs) for xs in pages]
    sampling = statistics.fmean(statistics.variance(xs) / len(xs) for xs in pages)
    return math.sqrt(max(statistics.variance(page_means) - sampling, 0.0)), len(pages)
