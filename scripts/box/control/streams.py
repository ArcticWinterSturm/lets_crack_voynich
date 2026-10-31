"""
Streams of randomness derived from a base seed and named parts, never drawn one from another: the draws of a unit
(a hand, a page, a row of a control) depend on the unit alone, not on what was drawn before it or in which order the
units came. The derivation is sha256 of the parts, so it is the same in every process (no PYTHONHASHSEED) and on
every machine. This is the one mechanism of the battery's draws (box.result.draws of part B was the same idea and
went into it, 31 Oct 2026).

    rng(SEED, "hand 2", "plant", 0.2)    random.Random
    np_rng(SEED, "f85r2", "null")         numpy Generator
    seed_of(SEED, "f85r2", "plant", 3)    the integer itself (for code that takes a seed)

Salt: `with salted(k):` every stream derived inside draws anew (k = 1, 2 ...), salt 0 is the registered draw and
derives exactly as without salt. The battery repeats a control near its threshold in salts 1 to 5 (box.result,
the borderline rule): independent draws of the same analysis, its plant, negatives and nulls included.

The pattern came from page_seed (scripts/page_seed.py, which takes these three from here): one stream through all
pages let a change of one page's text move the nulls and checks of every page after it.
"""

from __future__ import annotations

import random
import hashlib
import contextlib
from collections.abc import Iterator

import numpy as np

SALT = 0


def seed_of(base: int, *parts: object) -> int:
    """A 63-bit seed from the base seed and the parts (and the salt, when there is one); stable across runs and machines."""
    salt = ("salt", SALT) if SALT else ()
    key = "\x1f".join(str(p) for p in (base, *parts, *salt))
    return int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], "big") >> 1


def rng(base: int, *parts: object) -> random.Random:
    return random.Random(seed_of(base, *parts))


def np_rng(base: int, *parts: object) -> np.random.Generator:
    return np.random.default_rng(seed_of(base, *parts))


def salted_seed(seed: int) -> int:
    """The seed itself under salt 0; under a salt one derived from it (for code that seeds a single stream)."""
    return seed_of(seed) if SALT else seed


@contextlib.contextmanager
def salted(salt: int) -> Iterator[None]:
    """
    Every stream derived inside draws under `salt` (0: the registered draw).

    Raises:
        ValueError: A negative salt, or a salt inside another.
    """
    global SALT
    if salt < 0:
        raise ValueError(f"salt {salt} is negative")
    if SALT:
        raise ValueError(f"salt {salt} inside salt {SALT}")

    SALT = salt
    try:
        yield
    finally:
        SALT = 0
