"""
Streams of randomness derived from a base seed and named parts, never drawn one from another: the draws of a unit
(a hand, a page, a row of a control) depend on the unit alone, not on what was drawn before it or in which order the
units came. The derivation is sha256 of the parts, so it is the same in every process (no PYTHONHASHSEED) and on
every machine.

    rng(SEED, "hand 2", "plant", 0.2)    random.Random
    np_rng(SEED, "f85r2", "null")         numpy Generator
    seed_of(SEED, "f85r2", "plant", 3)    the integer itself (for code that takes a seed)

The pattern came from page_seed (scripts/page_seed.py, which takes these three from here): one stream through all
pages let a change of one page's text move the nulls and checks of every page after it.
"""

from __future__ import annotations

import random
import hashlib

import numpy as np


def seed_of(base: int, *parts: object) -> int:
    """A 63-bit seed from the base seed and the parts; stable across runs and machines."""
    key = "\x1f".join(str(p) for p in (base, *parts))
    return int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], "big") >> 1


def rng(base: int, *parts: object) -> random.Random:
    return random.Random(seed_of(base, *parts))


def np_rng(base: int, *parts: object) -> np.random.Generator:
    return np.random.default_rng(seed_of(base, *parts))
