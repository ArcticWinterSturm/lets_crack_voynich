"""
A ring read through a window: a run of neighbouring signs along the ring between two lines, the borders of the
items not minded (RemoteFox's piece between two threads). A piece of the other modules of box.wheel is always cut
out of one item; a window may begin in one item and end in the next one, so what it reads depends on the order the
items are drawn in.

A word is written by a ring when it is one window or a few windows in a row. Such a word is INSIDE when some way
keeps every window inside one item (the order of the items is not needed), and OVER when every way crosses a
border between two neighbouring items.
"""

import collections

from box.wheel import cut

Signs = tuple[str, ...]
Places = dict[Signs, set[tuple[int, int]]]

LONGEST = 10
INSIDE = "inside"
OVER = "over"
NOT_WRITTEN = ""


def ring_items(ring: int) -> list[Signs]:
    """The items of a ring in the drawn order, each as its signs."""
    return [tuple(atom.text for atom in atoms) for atoms in cut.ring_atoms(ring, cut.SIGN)]


def runs(items: list[Signs], longest: int = LONGEST) -> Places:
    """
    Every run of up to `longest` neighbouring signs around a ring of items, with where it lies: the item it starts
    in and the number of borders it crosses (0 for a run inside one item).
    """
    signs = [sign for item in items for sign in item]
    owner = [number for number, item in enumerate(items) for _ in item]
    count = len(signs)
    out: Places = collections.defaultdict(set)
    for start in range(count):
        crossed = 0
        run: list[str] = []
        for length in range(1, min(longest, count) + 1):
            at = (start + length - 1) % count
            if length > 1 and owner[at] != owner[at - 1]:
                crossed += 1

            run.append(signs[at])
            out[tuple(run)].add((owner[start], crossed))
    return dict(out)


def joined(rings: list[list[Signs]], longest: int = LONGEST) -> list[Places]:
    """The runs of several rings, ring by ring."""
    return [runs(items, longest) for items in rings]


def ways(word: Signs, found: list[Places], windows: int = 2) -> list[tuple[tuple[int, Signs], ...]]:
    """Every way to write a word as one to `windows` windows in a row, each window with the ring it is read on."""
    out = [((ring, word),) for ring, places in enumerate(found) if word in places]
    if windows < 2:
        return out

    for at in range(1, len(word)):
        heads = [ring for ring, places in enumerate(found) if word[:at] in places]
        if not heads:
            continue

        rests = ways(word[at:], found, windows - 1)
        out += [((ring, word[:at]), *rest) for ring in heads for rest in rests]
    return out


def kind(word: Signs, found: list[Places], windows: int = 2) -> str:
    """INSIDE, OVER or NOT_WRITTEN: whether the windows that write a word can all stay inside one item."""
    written = ways(word, found, windows)
    if not written:
        return NOT_WRITTEN
    if any(all(stays_inside(found[ring][run]) for ring, run in way) for way in written):
        return INSIDE
    return OVER


def stays_inside(places: set[tuple[int, int]]) -> bool:
    return any(crossed == 0 for _, crossed in places)


def borders(word: Signs, found: list[Places], windows: int = 2) -> set[tuple[int, tuple[int, ...]]]:
    """For a word that is OVER: the ring and the row of neighbouring items of every window of it that crosses a border."""
    out = set()
    for way in ways(word, found, windows):
        for ring, run in way:
            if stays_inside(found[ring][run]):
                continue

            out |= {(ring, tuple(range(first, first + crossed + 1))) for first, crossed in found[ring][run]}
    return out
