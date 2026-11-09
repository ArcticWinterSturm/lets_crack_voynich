"""
A word as units of the canon (canonical_units: benches as their e and sign, BENCHES, BENCH_E_UNIT). Taken verbatim
from sieve_targets.py (archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import canon_alphabet as canon

BENCHES = ("sign", "ee", "e")
BENCH_E_UNIT = (("e", "e"), ("e",))
Word = tuple[str, ...]


def canonical_units(written: str, bench: str = "sign") -> Word:
    """
    The canonical reading of a written word (the first reading of every unit), flattened into the wheel's units;
    bench "sign" the canon (ch, sh and a bench gallows signs as written), "ee" the reading before 7 Nov 2026 (ch e e,
    sh the bench with s, a bench gallows e X e), "e" that reading with the other reading of a bare ch
    (canon_alphabet.unit_readings bench_e).
    """
    if bench not in BENCHES:
        raise ValueError(f"bench reads as one of {BENCHES}, not {bench!r}")
    before = bench != "sign"
    units = canon.unit_readings(written, sh_bench=before, ch_bench=before, bench_e=bench == "e", bench_split=before)
    return tuple(s for unit in units for s in (unit[1] if bench == "e" and unit == BENCH_E_UNIT else unit[0]))
