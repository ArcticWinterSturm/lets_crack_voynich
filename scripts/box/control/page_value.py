"""
A value of a token as a property of the page (bench_shape_page): the tokens grouped by key and the values a key
takes (groups_of, options, Token), the null that permutes the values among the tokens of a key (deal), the plant
where every page prefers a value (page_plant) and local scribal slips (slips, ERRORS). Taken verbatim from
bench_shape_page.py in phase 1b of the refactor.
"""

from __future__ import annotations

import random
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass

ERRORS = 0.04


@dataclass(frozen=True)
class Token:
    page: str
    key: object
    value: object
    first_line: bool


def groups_of(tokens: list[Token]) -> dict[object, list[int]]:
    out: dict[object, list[int]] = {}
    for i, t in enumerate(tokens):
        out.setdefault(t.key, []).append(i)
    return out


def deal(tokens: list[Token], rng: random.Random) -> list[Token]:
    """The values permuted among the tokens of every key (pages stay): nothing of the page left beyond the key."""
    out = list(tokens)
    for idx in groups_of(tokens).values():
        values = [tokens[i].value for i in idx]
        rng.shuffle(values)
        for i, v in zip(idx, values):
            out[i] = replace(tokens[i], value=v)
    return out


def options(tokens: list[Token]) -> dict[object, list]:
    return {key: sorted({tokens[i].value for i in idx}, key=str) for key, idx in groups_of(tokens).items()}


def page_plant(tokens: list[Token], share: float, rng: random.Random, minority: bool = False) -> list[Token]:
    """
    Every page prefers a value drawn from the hand's values; in `share` of the tokens whose key has it, the token
    takes it. minority (the rerun): the value drawn uniformly from the distinct values, and taken only where it is
    not the dominant value of the token's key.
    """
    pool = sorted({t.value for t in tokens}, key=str) if minority else [t.value for t in tokens]
    prefer: dict[str, object] = {}
    allowed = options(tokens)
    dominant = {}
    if minority:
        for key, idx in groups_of(tokens).items():
            dominant[key] = Counter(tokens[i].value for i in idx).most_common(1)[0][0]
    out = []
    for t in tokens:
        want = prefer.setdefault(t.page, rng.choice(pool))
        take = want in allowed[t.key] and (not minority or want != dominant[t.key])
        out.append(replace(t, value=want) if take and rng.random() < share else t)
    return out


def slips(tokens: list[Token], rng: random.Random) -> list[Token]:
    """Local scribal slips: ERRORS of the tokens take another value of their key at random."""
    allowed = options(tokens)
    return [replace(t, value=rng.choice(allowed[t.key])) if rng.random() < ERRORS else t for t in tokens]
