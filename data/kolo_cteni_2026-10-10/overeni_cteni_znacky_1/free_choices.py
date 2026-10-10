"""
The free choices behind 'two signs carry 12 of 14 groups': every choice switched by itself, and what is left.

The count of the reading 'znacky' (r and s one hook; o and the hook carry 12 of the 14 groups of two or more marks
of rings 3 and 1; the same marks dealt anew reach that in 0.27 %) stands on choices of reading, of statistic and
of null. Here each is switched alone and the count is taken again:

1. How the hooks are read: one hook (the reading), r and s apart (the transcription, and my own blind sheet),
   and the blind sheet of the project (FAKTA I79: the s of ring 3 has the foot of r, the s of ring 1 has not).
2. The mark 'ar': two signs a and r (the reading's count), or one sign (the reading's own table: 'a with r').
3. The items the transcription writes as words: yf and vo of ring 3, vs and ar of ring 1.
4. The rings: both, ring 1 alone, ring 3 alone.
5. The statistic: o and the hook named beforehand, the two commonest signs (the reading's rule), the commonest
   alone, the best two signs whichever they are.
6. The null: all places (the reading), only places of groups of two or more, inside each ring, no sign twice in
   a group, and a null that keeps what was known before (the two classes of ring 1 that never share a group:
   o d l m f k and a r s v y; known item 3 of the task): marks dealt inside their class.

Every line gives the groups carried, and the share of deals that carry at least as many.
Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
import wheel_marks
from collections import Counter
from wheel_marks import HOOK
from wheel_marks import Places
from wheel_marks import show
from wheel_marks import share

DEALS = 20000
SEED = 20261011
ONE_HOOK = {"ring3": HOOK, "ring1": HOOK}
APART = {"ring3": {}, "ring1": {}}
PROJECT_BLIND_SHEET = {"ring3": HOOK, "ring1": {"r": "R"}}
CLASS_OF_RING1 = {"o": 0, "d": 0, "l": 0, "m": 0, "f": 0, "k": 0, "a": 1, "r": 1, "s": 1, "v": 1, "y": 1, "R": 1}


def main() -> None:
    rng = numpy.random.default_rng(SEED)
    hooks(rng)
    mark_ar(rng)
    items_written_as_words(rng)
    rings(rng)
    nulls(rng)


def groups_of(names: dict[str, dict[str, str]], spread_ar: bool = True, left_out: tuple[str, ...] = (), rings: tuple[str, ...] = wheel_marks.RINGS_OF_MARKS) -> list[list[str]]:
    groups = []
    for ring in rings:
        for group in wheel_marks.mark_groups(ring, spread_ar):
            if "".join(group) in left_out:
                continue

            groups.append([names[ring].get(sign, sign) for sign in group])

    return groups


def report(name: str, groups: list[list[str]], rng: numpy.random.Generator) -> None:
    places = Places(groups)
    rows = places.dealt(DEALS, rng)
    many = int(places.many.sum())
    print(f"-- {name} --")
    print(f"   {show(groups)}")
    counts = Counter(sign for group in groups for sign in group).most_common()
    print(f"   commonest: {counts[:5]}")
    if "R" in places.code:
        line("o and the hook, named beforehand", places, rows, "o", "R", many)

    top = counts[0][0]
    seconds = [sign for sign, count in counts[1:] if count == counts[1][1]]
    for second in seconds:
        line(f"the two commonest, {top} and {second}" + (" (tied for second)" if len(seconds) > 1 else ""), places, rows, top, second, many)

    alone = places.holds(rows, [top]).sum(axis=1)
    alone_seen = int(places.holds(places.as_written(), [top]).sum())
    print(f"   {'the commonest alone, ' + top:45s} carried {alone_seen:2d} of {many}; dealt anew at least as many in {share(alone >= alone_seen):.4f}")
    best = places.best_pair(rows)
    best_seen = int(places.best_pair(places.as_written())[0])
    print(f"   {'the best two signs, whichever they are':45s} carried {best_seen:2d} of {many}; dealt anew at least as many in {share(best >= best_seen):.4f}")


def line(name: str, places: Places, rows: numpy.ndarray, first: str, second: str, many: int) -> None:
    carried, apart = places.carried(rows, first, second)
    seen, seen_apart = places.carried(places.as_written(), first, second)
    together = "never together" if seen_apart[0] else "together in a group"
    print(f"   {name:45s} carried {seen[0]:2d} of {many}, {together}; dealt anew at least as many in {share(carried >= seen[0]):.4f}")


def hooks(rng: numpy.random.Generator) -> None:
    print("== 1. how the hooks are read ==")
    report("one hook (the reading)", groups_of(ONE_HOOK), rng)
    report("r and s apart (transcription; my blind sheet: 6 of 6 mark hooks sorted as transcribed)", groups_of(APART), rng)
    report("blind sheet of the project, I79: s of ring 3 has the foot of r, s of ring 1 has not", groups_of(PROJECT_BLIND_SHEET), rng)


def mark_ar(rng: numpy.random.Generator) -> None:
    print()
    print("== 2. the mark ar as one sign, as the reading's own table has it ('a with r') ==")
    report("one hook, ar one sign", groups_of(ONE_HOOK, spread_ar=False), rng)
    report("one hook, ar one sign, and the pair a r of ring 1 the same sign (a group of one)", [group for group in groups_of(ONE_HOOK, spread_ar=False) if group != ["a", "R"]] + [["ar"]], rng)


def items_written_as_words(rng: numpy.random.Generator) -> None:
    print()
    print("== 3. the items the transcription writes as words, taken as words ==")
    report("one hook, yf and vo of ring 3 words", groups_of(ONE_HOOK, left_out=("yf", "vo")), rng)
    report("one hook, yf, vo, and vs ar of ring 1 words", groups_of(ONE_HOOK, left_out=("yf", "vo", "vsar")), rng)
    report("r and s apart, yf, vo, vs ar words", groups_of(APART, left_out=("yf", "vo", "vsar")), rng)


def rings(rng: numpy.random.Generator) -> None:
    print()
    print("== 4. one ring at a time ==")
    report("one hook, ring 1 alone", groups_of(ONE_HOOK, rings=("ring1",)), rng)
    report("one hook, ring 3 alone", groups_of(ONE_HOOK, rings=("ring3",)), rng)
    report("r and s apart, ring 1 alone", groups_of(APART, rings=("ring1",)), rng)
    report("r and s apart, ring 3 alone", groups_of(APART, rings=("ring3",)), rng)


def nulls(rng: numpy.random.Generator) -> None:
    print()
    print("== 6. the null: o and the hook, one hook, 12 of 14 against other ways of dealing ==")
    ring3 = groups_of(ONE_HOOK, rings=("ring3",))
    ring1 = groups_of(ONE_HOOK, rings=("ring1",))
    places = Places(ring3 + ring1)
    seen, _ = places.carried(places.as_written(), "o", "R")
    in_ring3 = numpy.arange(len(places.groups)) < len(ring3)
    class_of_group = numpy.array([-1 if not many or ring else CLASS_OF_RING1[group[0]] for group, many, ring in zip(places.groups, places.many, in_ring3)])
    for group, klass in zip(places.groups, class_of_group):
        if klass >= 0 and {CLASS_OF_RING1[sign] for sign in group} != {klass}:
            raise ValueError(f"group {group} of ring 1 mixes the two classes")

    ways = {
        "all places, single marks too (the reading)": None,
        "only the places of groups of two or more": [places.places_of_groups(places.many)],
        "inside each ring, all places": [places.places_of_groups(in_ring3), places.places_of_groups(~in_ring3)],
        "inside each ring, groups of two or more": [places.places_of_groups(in_ring3 & places.many), places.places_of_groups(~in_ring3 & places.many)],
        "known classes of ring 1 kept (ring 3 dealt among its groups of two)": [places.places_of_groups(in_ring3 & places.many), places.places_of_groups(class_of_group == 0), places.places_of_groups(class_of_group == 1)],
    }
    for name, blocks in ways.items():
        rows = places.dealt(DEALS, rng, blocks)
        carried, apart = places.carried(rows, "o", "R")
        print(f"   {name:70s} mean {carried.mean():5.2f}; at least {seen[0]} in {share(carried >= seen[0]):.4f}; and never together in {share((carried >= seen[0]) & apart):.4f}")

    transcribed = Places(groups_of(APART))
    rows = transcribed.without_doubles(transcribed.dealt(DEALS * 3, rng))
    hooked = numpy.where(numpy.isin(rows, [transcribed.code["r"], transcribed.code["s"]]), transcribed.code["r"], rows)
    with_o = transcribed.holds(hooked, ["o"])
    with_hook = transcribed.holds(hooked, ["r"])
    carried = (with_o | with_hook).sum(axis=1)
    print(f"   {'all places, no sign twice in a group (signs as transcribed), ' + str(len(rows)) + ' deals':70s} mean {carried.mean():5.2f}; at least {seen[0]} in {share(carried >= seen[0]):.4f}")
    ring1_classes(rng)


def ring1_classes(rng: numpy.random.Generator) -> None:
    """
    Ring 1 alone, given its two classes: is the commonest sign of each class in more groups than dealing gives?
    """
    print("   ring 1 by itself, marks dealt inside their class:")
    for name, klass, hub in (("class o d l m f k", 0, "o"), ("class a r s v y", 1, "R")):
        groups = [group for group in groups_of(ONE_HOOK, rings=("ring1",)) if len(group) >= 2 and CLASS_OF_RING1[group[0]] == klass]
        places = Places(groups)
        rows = places.dealt(DEALS, rng)
        held = places.holds(rows, [hub]).sum(axis=1)
        seen = int(places.holds(places.as_written(), [hub]).sum())
        print(f"      {name}: {show(groups)}; {hub} in {seen} of {len(groups)} groups; dealt inside the class at least as many in {share(held >= seen):.4f}")


if __name__ == "__main__":
    main()
