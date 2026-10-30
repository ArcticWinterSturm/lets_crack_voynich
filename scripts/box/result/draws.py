"""
The random draws of an analysis, one stream per unit (a hand, a text of data/period, a check machine ...): the draws
of one unit do not move when another unit is added, left out or measured in another order, and they are the same
from process to process (a str seed is hashed by random.Random with sha512, not with the salted hash of str).

    from box.result.draws import stream
    rng = stream(SEED, "hand 2", "inner")        # the same stream in every run, whatever ran before it
    nrng = generator(SEED, "hand 2")             # the same for numpy
"""

from __future__ import annotations

import random
import numpy as np


def stream(seed: int | str, *unit: object) -> random.Random:
    """The random stream of one unit of an analysis: the seed and the unit's names joined by "/"."""
    return random.Random("/".join(str(part) for part in (seed, *unit)))


def generator(seed: int | str, *unit: object) -> np.random.Generator:
    """The numpy generator of one unit, seeded from its stream."""
    return np.random.default_rng(stream(seed, *unit).getrandbits(128))
