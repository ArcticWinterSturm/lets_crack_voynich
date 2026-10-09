"""
Play 6, nothing measured: the table for the notes. Rules of a step on ring 4 and on the row of f57v against
the seam of the task:

  target   y -> q, o;  n -> o, ch;  r -> o, a;  s -> a, o;  o -> l, r, d;  l -> o, ch, k, d   (15 pairs;
           q and ch do not stand on the rings of signs, so 12 can be given at all), and for hand 1, who
           wrote the wheel, y -> k, t
  avoided  the pairs the text avoids (at most 0.7 times chance in hand 1 or language B and liked in
           neither), among the glyphs that stand on the rings of signs

For every rule: what stands there after every end (all its places together), how many of the targets it
gives and how many of the avoided pairs. Every rule is also run against the clock, as the wrong rule.
The doubted sign of ring 4 (104 to 108.5 degrees) is taken once as r and once as the mark 170.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import sevlib

TARGET = {"y": ("q", "o"), "n": ("o", "ch"), "r": ("o", "a"), "s": ("a", "o"), "o": ("l", "r", "d"), "l": ("o", "ch", "k", "d")}
HAND_1 = {"y": ("k", "t")}
ENDS = ("y", "n", "r", "s", "o", "l", "d", "m")
STARTS = ("o", "a", "d", "y", "s", "l", "r", "k", "t", "f", "m", "sh")
ROW_LETTERS = {"o": 0, "l": 1, "d": 2, "r": 3, "k": 6, "m": 7, "f": 8, "t": 10, "y": 14}


def ends_of(item: sevlib.Laid, doubted_is_mark: bool) -> str | None:
    if not item.written or item.text == "r" and doubted_is_mark and item.shown.endswith("?"):
        return None
    last = item.last
    return "n" if last == "n" else last


def starts_of(item: sevlib.Laid, doubted_is_mark: bool) -> str | None:
    if not item.written or item.text == "r" and doubted_is_mark and item.shown.endswith("?"):
        return None
    return item.first


def avoided_pairs(tables) -> set[tuple[str, str]]:
    found = set()
    for last in ENDS:
        for first in STARTS:
            marks = [sevlib.mark(table, last, first) for table in tables]
            if any(mark.startswith("-") for mark in marks) and not any(mark.startswith("+") for mark in marks):
                found.add((last, first))
    return found


def judged(said: str, given: dict[str, set[str]], avoided: set[tuple[str, str]]) -> None:
    hits = [(last, first) for last, firsts in TARGET.items() for first in firsts if first in given.get(last, set())]
    hand = [(last, first) for last, firsts in HAND_1.items() for first in firsts if first in given.get(last, set())]
    wrong = sorted((last, first) for last, first in avoided if first in given.get(last, set()))
    print(f"  {said}")
    for last in ENDS:
        print(f"      -{last}: " + (" ".join(sorted(given.get(last, set()))) or "."))
    print(f"      targets {len(hits)} of 15: " + " ".join(f"{last}>{first}" for last, first in hits))
    print(f"      hand 1  {len(hand)} of 2: " + " ".join(f"{last}>{first}" for last, first in hand))
    print(f"      avoided {len(wrong)} of {len(avoided)}: " + " ".join(f"{last}>{first}" for last, first in wrong))


def by_items(ring: list[sevlib.Laid], steps: tuple[int, ...], direction: int, doubted_is_mark: bool) -> dict[str, set[str]]:
    kept = [item for item in ring if starts_of(item, doubted_is_mark)]
    given: dict[str, set[str]] = {}
    for at, item in enumerate(kept):
        last = ends_of(item, doubted_is_mark)
        for step in steps:
            given.setdefault(last, set()).add(starts_of(kept[(at + direction * step) % len(kept)], doubted_is_mark))
    return given


def by_places(ring: list[sevlib.Laid], steps: tuple[int, ...], direction: int, doubted_is_mark: bool) -> dict[str, set[str]]:
    given: dict[str, set[str]] = {}
    for item in ring:
        last = ends_of(item, doubted_is_mark)
        if not last or len(item.text) > 2 and item.text != "aiin":
            continue
        for step in steps:
            for there in sevlib.under(ring, item.middle + direction * step):
                if there is not item and starts_of(there, doubted_is_mark):
                    given.setdefault(last, set()).add(starts_of(there, doubted_is_mark))
    return given


def on_row(ring: list[sevlib.Laid], steps: tuple[int, ...], direction: int, doubted_is_mark: bool, below: bool) -> dict[str, set[str]]:
    given: dict[str, set[str]] = {}
    names = ("o", "l", "d", "r", None, None, "k", "m", "f", None, "t", None, None, None, "y", None, None)
    for last, column in ROW_LETTERS.items():
        if last in ("k", "f", "t"):
            continue
        for step in steps:
            place = (column + direction * step) % 17
            if below:
                for quarter in range(4):
                    for there in sevlib.under(ring, quarter * 17 + place):
                        if starts_of(there, doubted_is_mark):
                            given.setdefault(last, set()).add(starts_of(there, doubted_is_mark))
            elif names[place]:
                given.setdefault(last, set()).add(names[place])
    return given


def main() -> None:
    made = sevlib.wheel()
    ring = sevlib.laid(made, sevlib.INNER)
    tables = (sevlib.seam("ruka 1"), sevlib.seam("podoba B"))
    avoided = avoided_pairs(tables)
    print("avoided pairs: " + " ".join(f"{last}>{first}" for last, first in sorted(avoided)))
    print()
    for doubted_is_mark in (False, True):
        print(f"# the doubted sign of ring 4 taken as {'the mark 170' if doubted_is_mark else 'r'}")
        for said, steps in (("the next written sign", (1,)), ("the second written sign (every other)", (2,)), ("the next two written signs", (1, 2)), ("the next four written signs", (1, 2, 3, 4))):
            judged(f"ring 4, {said}, clockwise", by_items(ring, steps, 1, doubted_is_mark), avoided)
            judged(f"ring 4, {said}, AGAINST the clock", by_items(ring, steps, -1, doubted_is_mark), avoided)
        for said, steps in (("1 to 2 places of the row further", (1, 2)), ("3 to 4 places further", (3, 4)), ("1 to 4 places further", (1, 2, 3, 4))):
            judged(f"ring 4, single signs and aiin, ar: {said}, clockwise", by_places(ring, steps, 1, doubted_is_mark), avoided)
            judged(f"ring 4, single signs and aiin, ar: {said}, AGAINST the clock", by_places(ring, steps, -1, doubted_is_mark), avoided)
        print()
    print("# the end found on the row")
    for said, steps in (("the next 3 places", (1, 2, 3)), ("the next 6 places", (1, 2, 3, 4, 5, 6))):
        judged(f"row, letters on {said}, clockwise", on_row(ring, steps, 1, False, False), avoided)
        judged(f"row, letters on {said}, AGAINST the clock", on_row(ring, steps, -1, False, False), avoided)
    for said, steps in (("straight under it", (0,)), ("under the next 3 places", (1, 2, 3)), ("under it and the next 3 places", (0, 1, 2, 3))):
        judged(f"ring 4 {said}, clockwise", on_row(ring, steps, 1, False, True), avoided)
        if steps != (0,):
            judged(f"ring 4 {said}, AGAINST the clock", on_row(ring, steps, -1, False, True), avoided)


if __name__ == "__main__":
    main()
