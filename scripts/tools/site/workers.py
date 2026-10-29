"""
Forked workers that see the site as it is when they start.
"""

from __future__ import annotations

import multiprocessing
from typing import TypeVar
from typing import TYPE_CHECKING
from collections.abc import Callable

if TYPE_CHECKING:
    from tools.site.site import Site

Item = TypeVar("Item")
Result = TypeVar("Result")
WORKER_SITE: Site | None = None


def map_in_workers(site: Site, function: Callable[[Item], Result], items: list[Item]) -> list[Result]:
    """
    `function` over the items in `site.jobs` forked workers, which see the site as it is now through
    `WORKER_SITE`; in this process when there is one job or one item. The results keep the order of items.
    """
    global WORKER_SITE
    WORKER_SITE = site
    if site.jobs <= 1 or len(items) < 2:
        return [function(item) for item in items]

    with multiprocessing.get_context("fork").Pool(site.jobs) as pool:
        return pool.map(function, items, chunksize=max(1, len(items) // (8 * site.jobs)))
