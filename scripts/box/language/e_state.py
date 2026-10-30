"""
The number of e in a word as a property of the page (e_state_mark): the tokens of the manuscript (Token), the
measure (measure), its controls (controls; the skeleton and line plants) and what the printout shows (SHOW,
SKELETON_SHARE). Taken verbatim from e_state_mark.py in phase 1b of the refactor.
"""

from __future__ import annotations

import math
import random
import numpy as np
from box.control import page_value
from box.control import information
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass

from box import control

NULL_DRAWS = 100
SHARES = (0.2, 0.4)
LINE_SHARES = (0.4, 0.8)
SKELETON_SHARE = 0.4
SHOW = ("tokens", "kept", "h", "excess", "z", "normed", "cross", "cross_z")


@dataclass(frozen=True)
class Token:
    page: str
    key: object
    value: int
    first_line: bool
    line: tuple
    pos: int
    inner: bool


def measure(tokens: list[Token], rng: random.Random) -> dict:
    """I(value; page | key) and the cross-word correlation, both against the pages permuted inside every key."""
    by_key: dict[object, list[Token]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t)
    kept = [ts for ts in by_key.values() if len({t.value for t in ts}) >= 2 and len({t.page for t in ts}) >= 2]
    groups = [([t.value for t in ts], [t.page for t in ts]) for ts in kept]
    if not groups:
        return {"tokens": len(tokens), "kept": 0, "h": math.nan, "real": math.nan, "null": math.nan, "sd": math.nan, "excess": math.nan, "z": math.nan, "normed": math.nan, "cross": math.nan, "cross_null": math.nan, "cross_sd": math.nan, "cross_excess": math.nan, "cross_z": math.nan}

    real = information.conditional_mi(groups)
    cross = information.cross_word_correlation(groups, None)
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls, crosses = [], []
    for _ in range(NULL_DRAWS):
        shuffled = [(values, list(nrng.permutation(pages))) for values, pages in groups]
        nulls.append(information.conditional_mi(shuffled))
        crosses.append(information.cross_word_correlation(shuffled, None))
    mean, sd = float(np.mean(nulls)), float(np.std(nulls, ddof=1))
    cmean, csd = float(np.nanmean(crosses)), float(np.nanstd(crosses, ddof=1))
    h = information.conditional_entropy(groups)
    excess = real - mean
    return {
        "tokens": len(tokens),
        "kept": sum(len(ts) for ts in kept),
        "h": h,
        "real": real,
        "null": mean,
        "sd": sd,
        "excess": excess,
        "z": excess / sd if sd else math.nan,
        "normed": excess / h if h else math.nan,
        "cross": cross,
        "cross_null": cmean,
        "cross_sd": csd,
        "cross_excess": cross - cmean,
        "cross_z": (cross - cmean) / csd if csd else math.nan,
    }


def skeleton_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    """Every key draws a preferred value among its non-dominant ones and takes it in `share` of its tokens: no page."""
    prefer = {}
    for key, idx in page_value.groups_of(tokens).items():
        counts = Counter(tokens[i].value for i in idx)
        top = counts.most_common(1)[0][0]
        rest = sorted(v for v in counts if v != top)
        prefer[key] = rng.choice(rest) if rest else None
    return [replace(t, value=prefer[t.key]) if prefer[t.key] is not None and rng.random() < share else t for t in tokens]


def line_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    """The minority page plant of bench_shape_page with the line in place of the page."""
    as_lines = [replace(t, page=t.line) for t in tokens]
    planted = page_value.page_plant(as_lines, share, rng, minority=True)
    return [replace(t, value=p.value) for t, p in zip(tokens, planted)]


def controls(run: control.Control, tokens: list[Token], text: str, line: bool = False) -> None:
    """
    The plants and the dealt text of one text (a hand and its replicate). Under streams="row" they draw from their
    own stream of the text (run.stream("controls", text)), so a replicate does not hang on the ones before it;
    under "run" from run.rng as they always did.
    """
    rng = run.stream("controls", text) if run.streams == "row" else run.rng
    base = page_value.deal(tokens, rng)
    run.candidate("0 dealt", text, page_value.slips(base, rng))
    for share in LINE_SHARES if line else SHARES:
        if line:
            run.candidate(f"line {share}", text, page_value.slips(line_plant(base, share, rng), rng))
        else:
            run.candidate(f"page {share}", text, page_value.slips(page_value.page_plant(base, share, rng, minority=True), rng))
    run.candidate(f"skeleton {SKELETON_SHARE}", text, page_value.slips(skeleton_plant(base, SKELETON_SHARE, rng), rng))
    if line:
        run.candidate("page 0.4", text, page_value.slips(page_value.page_plant(base, 0.4, rng, minority=True), rng))
