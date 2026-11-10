"""
Arcs of the wheel in degrees, clockwise from the top of the scan: the one place that meets, shifts and joins them.

An arc is (lo, hi) with lo in [0, 360) and lo < hi <= lo + 360; it holds the angles from lo clockwise up to hi, hi not
included. None stands for the whole circle where a function says so. Arcs (a tuple of them, as merged() gives it) is a
set of angles; common(), added() and mirrored() work on such sets, WHOLE is the whole circle.
"""

from __future__ import annotations

Arc = tuple[float, float]
Arcs = tuple[Arc, ...]
EPSILON = 1e-9
JOIN = 1e-6
WHOLE: Arcs = ((0.0, 360.0),)


def arc(lo: float, hi: float) -> Arc:
    """An arc from lo clockwise to hi, lo brought to [0, 360); a width of a whole turn stays a whole turn."""
    width = (hi - lo) % 360
    if width < EPSILON and hi - lo > EPSILON:
        width = 360.0

    start = lo % 360
    return (start, start + width)


def holds(a: Arc, angle: float) -> bool:
    return (angle - a[0]) % 360 < a[1] - a[0]


def middle(a: Arc) -> float:
    return ((a[0] + a[1]) / 2) % 360


def shifted(a: Arc, delta: float) -> Arc:
    return arc(a[0] + delta, a[1] + delta)


def meet(a: Arc | None, b: Arc | None) -> Arc | None:
    """
    The common part of two arcs (None = the whole circle); None when they do not meet. Two arcs shorter than a half
    turn meet in one arc at most; of two longer ones the first common part is given.
    """
    if a is None:
        return b
    if b is None:
        return a

    for shift in (-360.0, 0.0, 360.0):
        lo, hi = max(a[0], b[0] + shift), min(a[1], b[1] + shift)
        if hi - lo > EPSILON:
            return arc(lo, hi)
    return None


def gap(a: Arc, b: Arc) -> float:
    """The shorter way round between two arcs in degrees, 0 when they meet or touch."""
    if meet(a, b) is not None:
        return 0.0
    return min((b[0] - a[1]) % 360, (a[0] - b[1]) % 360)


def common(a: Arcs, b: Arcs) -> Arcs:
    """The angles that lie in both sets (every common part, also of arcs longer than a half turn)."""
    found = []
    for one in a:
        for other in b:
            for shift in (-360.0, 0.0, 360.0):
                lo, hi = max(one[0], other[0] + shift), min(one[1], other[1] + shift)
                if hi - lo > EPSILON:
                    found.append((lo, hi))
    return merged(found)


def added(a: Arcs, b: Arcs) -> Arcs:
    """Every sum of an angle of the first set and an angle of the second."""
    found = []
    for one in a:
        for other in b:
            width = (one[1] - one[0]) + (other[1] - other[0])
            if width >= 360 - EPSILON:
                return WHOLE
            found.append((one[0] + other[0], one[0] + other[0] + width))
    return merged(found)


def mirrored(a: Arcs) -> Arcs:
    """The set of the opposite angles (-x for every x; the open end changes sides, a point of no width)."""
    return merged([(-hi, -lo) for lo, hi in a])


def merged(found: list[Arc]) -> tuple[Arc, ...]:
    """Arcs joined where they touch or overlap, across 360 too, in clockwise order."""
    if not found:
        return ()

    out: list[list[float]] = []
    for lo, hi in sorted(arc(lo, hi) for lo, hi in found):
        if out and lo <= out[-1][1] + JOIN:
            out[-1][1] = max(out[-1][1], hi)
            continue
        out.append([lo, hi])

    while len(out) > 1 and out[-1][1] - 360 >= out[0][0] - JOIN:
        out[-1][1] = max(out[-1][1], out[0][1] + 360)
        out.pop(0)
    if len(out) == 1 and out[0][1] - out[0][0] >= 360 - JOIN:
        return WHOLE
    return tuple(sorted(arc(lo, hi) for lo, hi in out))
