"""
Opponent's control of the registration: rings 1, 3 and 4 of f57v turned TOGETHER against the row, by half a
degree the whole way round (719 other registrations). Neighbours, the order of every ring and what stands on
one ray across rings 1, 3 and 4 all stay; only where the quarters and the places of the row fall changes.

A candidate that says "the quarter (or half, or place) of the ROW" should fit better as the wheel is drawn
than at the other registrations. A candidate that only catches like words standing near each other fits at
many registrations.

Counted for each registration:
  candidate 1  items with f in the half where the row has f, with p where it has p (of 9)
  candidate 2  words with a tall sign whose rest begins with an item under the place the sign and its e name
               (the searcher's "strong", by ray), with the steps and with e ignored (no steps)
  candidate 3  words whose first sign names their quarter: the searcher's assignment, and the assignment
               looked for anew at every registration

Printed: the real wheel, what the other registrations usually give, and at how many of them the count is as
high as on the real wheel; for each, the registrations where that happens.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import statistics
import o1_f_p_kolo as first
import o4_kroky_e as second
import o5_prvni_znak_a_e as third
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

RINGS = ("prstenec1", "prstenec3", "prstenec4")
HALF = 0.5


def together(rings: dict[str, list[virtual.Standing]], by: float) -> dict[str, list[virtual.Standing]]:
    return {name: [virtual.Standing(item.text, (item.start + by) % 360, (item.end + by) % 360) for item in rings[name]] for name in RINGS}


def runs(angles: list[float]) -> str:
    """
    The registrations given as stretches of turn (from-to, degrees).
    """
    if not angles:
        return "none"

    out, start, last = [], angles[0], angles[0]
    for angle in angles[1:]:
        if angle - last > HALF + 1e-9:
            out.append((start, last))
            start = angle
        last = angle
    out.append((start, last))
    return ", ".join(f"{one:.1f}" if one == other else f"{one:.1f} to {other:.1f}" for one, other in out)


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing("prstenec2")
    rings = {name: wheel.standing(name) for name in RINGS}
    words = second.wheel_words(rings)

    def no_steps() -> None:
        second.TOWARDS = {"k": 0, "t": 0, "p": 0, "f": 0}

    def with_steps() -> None:
        second.TOWARDS = {"k": 1, "t": -1, "p": 0, "f": 0}

    measures = {
        "candidate 1: f and p in the half of the row (of 9)": lambda turned: first.fitting(row, turned),
        "candidate 2: rest begins with an item under the place, with steps (of 31)": lambda turned: second.counted(row, turned, words, "ray")[1],
        "candidate 3: the searcher's assignment (of 17)": lambda turned: third.given_fit(third.words_of(row, turned))[0],
        "candidate 3: assignment looked for anew (of 17)": lambda turned: third.best_fit(third.words_of(row, turned)),
    }
    turns = [count * HALF for count in range(1, int(360 / HALF))]
    for said, measure in measures.items():
        real = measure(rings)
        counts = [measure(together(rings, by)) for by in turns]
        as_high = [by for by, count in zip(turns, counts) if count >= real]
        print(f"## {said}")
        print(f"  real wheel {real}; the other {len(turns)} registrations usually {statistics.median(counts):.0f} (from {min(counts)} to {max(counts)}); as high as the real wheel at {len(as_high)} of {len(turns)}")
        print(f"  those registrations (turn in degrees): {runs(as_high)}\n")

    no_steps()
    real = second.counted(row, rings, words, "ray")[1]
    counts = [second.counted(row, together(rings, by), words, "ray")[1] for by in turns]
    as_high = [by for by, count in zip(turns, counts) if count >= real]
    print("## candidate 2 with e ignored (the tall sign alone names the place; of 31)")
    print(f"  real wheel {real}; the other {len(turns)} registrations usually {statistics.median(counts):.0f} (from {min(counts)} to {max(counts)}); as high as the real wheel at {len(as_high)} of {len(turns)}")
    print(f"  those registrations: {runs(as_high)}")
    print("  the words that fit with e ignored: " + ", ".join(word for word in words if second.fit(row, rings, word, second.address(word)[2], second.address(word)[3], "ray")[1]))
    with_steps()
    print("  the words that fit with the steps: " + ", ".join(word for word in words if second.fit(row, rings, word, second.address(word)[2], second.address(word)[3], "ray")[1]))
    after_e = [word for word in words if second.address(word)[1] > 0]
    print(f"  words of the wheel where an e follows the tall sign (where the step matters): {len(after_e)}: " + " ".join(after_e))


if __name__ == "__main__":
    main()
