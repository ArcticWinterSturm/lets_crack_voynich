"""
A word as units of the canon (canonical_units: benches as their e and sign, BENCHES, BENCH_E_UNIT). Taken verbatim
from sieve_targets.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import canon_alphabet as canon

BENCHES = ("ee", "e")
BENCH_E_UNIT = (("e", "e"), ("e",))
Word = tuple[str, ...]


def canonical_units(written: str, bench: str = "ee") -> Word:
    """
    The canonical reading of a written word (the first reading of every unit), flattened into the wheel's units;
    bench "e" takes the other reading of a bare ch (canon_alphabet.unit_readings bench_e), every other unit as before.
    """
    if bench not in BENCHES:
        raise ValueError(f"bench reads as one of {BENCHES}, not {bench!r}")
    units = canon.unit_readings(written, bench_e=bench == "e")
    return tuple(s for unit in units for s in (unit[1] if bench == "e" and unit == BENCH_E_UNIT else unit[0]))
