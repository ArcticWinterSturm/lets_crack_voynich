"""
The null of a dealt wheel at the level of box.wheel.cut, so that everything cut from it (dialing, knife, compose, disc)
cuts the dealt wheel: on the rings dealt, the items are dealt among the places of their own ring at random, every
item's glyphs and units laid over the arc of the place it lands on, stretched or shrunk in proportion. The items
holding a mark (`kept`, box.wheel.knife.SPECIAL: the knives of a base) stay where they are drawn, so a base named by
its marks names the same marks on the dealt wheel. Kept per ring: the number of items, their texts and so their
lengths in signs, the arcs of the places and the gaps between them; only which item stands where goes.

Pooled  the items of all the rings dealt are dealt together among the places of all of them: the number of items of
        every ring and the arcs stay, which ring holds which item goes too (what a ring holds, not only where).
Matched an item lands only on the place of an item with as many signs (box.wheel.cut.SIGN), so its signs keep about
        their drawn width: dealt freely, a sign of a short item laid over a long place spans several signs of the row
        and a line stands on it at several turns in a row (pair_readable, 22 Nov 2026).

angle_rings.dealt is the same null for the wheel by angle (steps.Wheel); this one is for what is cut by cut.items.

Use   install(seed) once in a process, before anything is cut: it replaces cut.items for the process. A process that
      has already cut the drawn wheel holds it in caches all over box.wheel, so install refuses then.
      install_at_source(seed) is the same for what reads the wheel past cut.items (box.wheel.envelope and
      box.wheel.thread take box.sources.wheel.glyphs themselves): it replaces that function, so cut.items gives the
      dealt wheel too. One of the two in a process, never both.
"""

from __future__ import annotations

import random
import dataclasses

from box.wheel import cut
from box.wheel import knife
from box.sources import wheel as data

DEALT_RINGS = (1, 3, 4)


def dealt_rings(
    rings: dict[int, tuple[data.GlyphItem, ...]], rng: random.Random, kept: tuple[str, ...] = knife.SPECIAL, pooled: bool = False, matched: bool = False
) -> dict[int, tuple[data.GlyphItem, ...]]:
    """
    The rings' items dealt among their places (module): an item with a sign of `kept` stays, every other item lands
    on the place of another such item, of its own ring or (pooled) of any ring given, and (matched) of as many signs,
    its angles mapped linearly from its own arc onto that place's arc and its ring and place those of the place.

    Raises:
        ValueError: An item laid along a ray (the centre's): it has no arc along the ring.
    """
    if any(item.layout == "ray" for items in rings.values() for item in items):
        raise ValueError("an item along a ray has no arc of the ring to be dealt onto")

    groups = [list(rings)] if pooled else [[ring] for ring in rings]
    out = {ring: list(items) for ring, items in rings.items()}
    for group in groups:
        moving = [(ring, k) for ring in group for k, item in enumerate(rings[ring]) if not holds_mark(item, kept)]
        for same in of_one_length(moving, rings) if matched else [moving]:
            landing = rng.sample(same, len(same))
            for (ring, slot), (source, k) in zip(same, landing):
                out[ring][slot] = laid_onto(rings[source][k], rings[ring][slot])
    return {ring: tuple(items) for ring, items in out.items()}


def of_one_length(moving: list[tuple[int, int]], rings: dict[int, tuple[data.GlyphItem, ...]]) -> list[list[tuple[int, int]]]:
    """The (ring, index) of the moving items grouped by their number of signs, the groups by that number."""
    groups: dict[int, list[tuple[int, int]]] = {}
    for ring, k in moving:
        groups.setdefault(len(cut.atoms_of(rings[ring][k], cut.SIGN)), []).append((ring, k))
    return [groups[n] for n in sorted(groups)]


def holds_mark(item: data.GlyphItem, kept: tuple[str, ...]) -> bool:
    return any(atom.text in kept for atom in cut.atoms_of(item, cut.SIGN))


def laid_onto(item: data.GlyphItem, place: data.GlyphItem) -> data.GlyphItem:
    """The item with its glyphs and units over the arc of `place`, at its ring and place number."""
    own = (item.end - item.start) % 360
    room = (place.end - place.start) % 360

    def moved(angle: float) -> float:
        return (place.start + ((angle - item.start) % 360) * room / own) % 360

    glyphs = tuple(dataclasses.replace(glyph, start=moved(glyph.start), end=moved(glyph.end)) for glyph in item.glyphs)
    units = tuple(dataclasses.replace(unit, start=moved(unit.start), end=moved(unit.end)) for unit in item.units)
    return dataclasses.replace(item, ring=place.ring, place=place.place, glyphs=glyphs, units=units)


def install(seed: int, rings: tuple[int, ...] = DEALT_RINGS, kept: tuple[str, ...] = knife.SPECIAL, pooled: bool = False, matched: bool = False) -> None:
    """
    cut.items of this process gives the rings dealt by the seed (module, Use); the other rings as drawn.

    Raises:
        ValueError: The process has cut the wheel already (cut's caches hold it).
    """
    if cut.items.cache_info().currsize or cut.ring_atoms.cache_info().currsize:
        raise ValueError("the wheel has been cut in this process already: install the dealt wheel before anything is cut")

    drawn = cut.items
    dealt: dict = {}

    def items(ring: int, alphabet=cut.CANON) -> tuple[data.GlyphItem, ...]:
        if ring not in rings:
            return drawn(ring, alphabet)
        if alphabet not in dealt:
            dealt[alphabet] = dealt_rings({one: drawn(one, alphabet) for one in rings}, random.Random(seed), kept, pooled, matched)
        return dealt[alphabet][ring]

    cut.items = items


def install_at_source(seed: int, rings: tuple[int, ...] = DEALT_RINGS, kept: tuple[str, ...] = knife.SPECIAL, pooled: bool = False, matched: bool = False) -> None:
    """
    box.sources.wheel.glyphs of this process gives the rings dealt by the seed (module, Use); the other rings as drawn.

    Raises:
        ValueError: The process has cut the wheel already (cut's caches hold it).
    """
    if cut.items.cache_info().currsize or cut.ring_atoms.cache_info().currsize:
        raise ValueError("the wheel has been cut in this process already: install the dealt wheel before anything is cut")

    drawn = data.glyphs
    dealt: dict = {}

    def glyphs(ring: int, alphabet=cut.CANON) -> list[data.GlyphItem]:
        if ring not in rings:
            return drawn(ring, alphabet)
        if alphabet not in dealt:
            dealt[alphabet] = dealt_rings({one: tuple(drawn(one, alphabet)) for one in rings}, random.Random(seed), kept, pooled, matched)
        return list(dealt[alphabet][ring])

    data.glyphs = glyphs
