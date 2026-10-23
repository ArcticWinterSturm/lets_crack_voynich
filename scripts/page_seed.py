"""
Fixed randomness per page: one place where the analyses that run page by page take their random generators.

Question: none; this is a helper. An analysis over the five pages (f66r, f49v, f58r, f85r1, f85r2, each alone and
together) used to draw everything from one stream, so a change in the text of one page (RemoteFox's reading in
place of ZL) moved the draws of every page after it: nulls and checks of pages whose text did not change moved
(the check of marker_position on f85r2: 47 -> 64 % with the same text). Here every stream is derived from (base seed,
scope, purpose, ...): scope is the page or the group of pages ("f66r", "five"), purpose what the draws are for
("null", "check", "plant", ...), more parts where a loop needs its own stream (a stack, a rep). The derivation is a
hash of the parts, never a draw from another stream, so the draws of a page depend on its own text alone.

    rng(SEED, "f85r2", "check")          random.Random
    np_rng(SEED, "f85r2", "null", stack) numpy Generator
    seed_of(SEED, "f85r2", "plant", rep) the integer itself (for code that takes a seed)

Scope names: scope(pages) gives the page for one page and "five" for the five pages together (any other group:
its pages joined by "+"), so every script names its scopes alike.

Run: imported only.
"""

from __future__ import annotations

import random
import hashlib

import numpy as np

FIVE = ("f66r", "f49v", "f58r", "f85r1", "f85r2")


def seed_of(base: int, *parts: object) -> int:
    """A 63-bit seed from the base seed and the parts (page or group, purpose, ...); stable across runs and machines."""
    key = "\x1f".join(str(p) for p in (base, *parts))
    return int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], "big") >> 1


def rng(base: int, *parts: object) -> random.Random:
    return random.Random(seed_of(base, *parts))


def np_rng(base: int, *parts: object) -> np.random.Generator:
    return np.random.default_rng(seed_of(base, *parts))


def scope(pages: str | tuple[str, ...] | list[str]) -> str:
    """The scope name of a page or a group of pages: the page itself, "five" for the five pages, else pages joined by +."""
    if isinstance(pages, str):
        return pages
    pages = tuple(pages)
    if len(pages) == 1:
        return pages[0]
    if sorted(pages) == sorted(FIVE):
        return "five"
    return "+".join(pages)
