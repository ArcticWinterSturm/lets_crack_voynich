"""
A word read as units of the wheel's alphabet: the kind of a unit (unit_kind: frame, core, bench, high sign), the
span of the core of a word (core_span) and the reading of one word (Reading). Taken verbatim from lamac_ramstav.py
(the frame-state breaker of 21 Oct 2026, archived) in phase 1b of the refactor.
"""

from __future__ import annotations

from dataclasses import dataclass

HIGH = frozenset("ktpf")
BENCH_SIGNS = frozenset("srd")


def unit_kind(readings: tuple[tuple[str, ...], ...]) -> str:
    """
    high (a gallows in some reading, or a unit written with one: cth, ct), bench (a bench with s, r or d written into
    it), e (only e), other.
    """
    if any(g in HIGH or (len(g) > 1 and g[0] == "c" and g[1] in HIGH) for r in readings for g in r):
        return "high"
    if all(set(r) == {"e"} for r in readings):
        return "e"
    if len(readings) > 1 and all(len(r) == 3 and r.count("e") == 2 and set(r) - {"e"} <= BENCH_SIGNS for r in readings):
        return "bench"
    return "other"


def core_span(kinds: list[str], core: str, sh_core: bool, no_high: str) -> tuple[int, int] | None:
    """The units [lo, hi) of the core (see Word in the module), None for an empty core."""
    bearers = [i for i, k in enumerate(kinds) if k == "high" or (sh_core and k == "bench")]
    if bearers:
        lo, hi = bearers[0], bearers[-1] + 1
        if core == "he":
            while lo > 0 and kinds[lo - 1] == "e":
                lo -= 1
            while hi < len(kinds) and kinds[hi] == "e":
                hi += 1
        return lo, hi

    if no_high == "erun" and "e" in kinds:
        lo = kinds.index("e")
        hi = lo + 1
        while hi < len(kinds) and kinds[hi] == "e":
            hi += 1
        return lo, hi
    return None


@dataclass(frozen=True)
class Reading:
    """How a word is cut (the command line's --core, --sh-core, --no-high, --merge-pf, --strip-q)."""

    core: str = "he"
    sh_core: bool = True
    no_high: str = "erun"
    merge_pf: bool = False
    strip_q: bool = False
