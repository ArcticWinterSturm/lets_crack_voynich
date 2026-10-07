"""
Are rings 1 and 3 of the wheel of f57v one text, read ring 3 first and ring 1 after it, because it did not fit
into ring 3? (RemoteFox, hypothesis 1 of remotefox_analyza_kola.md)

The hypothesis says three things, and each can be looked at on the leaf by itself:

Room      A text that did not fit fills its ring to the very end. Measured: the gap at the join of a ring (after
          its last item, before its first) against the other gaps of the ring, and the width of a letter (the
          ink of a word over the letters of its transliteration, in points of the scan) along the ring, in
          PARTS parts from its start, and whether it grows toward the end (rank correlation of the width
          with the place of the word, against the same words dealt anew among the places TRIALS times).
          Control: ring 2, where the row of seventeen had to go in four times; its four repetitions show
          what this scribe does when room runs short.
Join      What stands on both sides of the start in rings 1 and 3. Null: every place both rings could start at
          (each ring turned item by item, the order of the items kept): how often the last item of one is the
          first of the other, and how often two words at a join differ by one letter at most. And the sign
          v: how many items from the join the nearest item v stands in rings 1, 3 and 4, and at how many
          starts of the ring one stands as near.
Side by   If ring 1 goes on where ring 3 stops, the things the two share have no reason to stand on one ray.
side      Shared is a word or a whole group of neighbouring marks that stands in both rings. Measured: how far
          apart in angle the two places of each are. Null: ring 1 turned against ring 3 by every angle in
          steps of STEP degrees: how often as many shared things come as near to their twin, for every
          distance of NEARS (no single distance is chosen). The same null for the groups of marks of ring 3
          that have a mark of ring 1 on their ray, and for the marks of one ring set against the word on the
          same ray in the other (the word starts with the first mark or ends with the last).

The wheel is read as RemoteFox reads it (f57v_reading.py). The text of the book is not used, so the forms of
the corpus do not enter. Nothing is merged. The picture f57v_kolo_prstence_1_3.jpg shows the shared things
joined by lines, the two words at the join and the free room at the end of ring 3.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_ring_order.py > f57v_ring_order_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import f57v_turntable as wheel
import theory_page_figures as figures
from PIL import Image
from f57v_reading import RED
from f57v_reading import joined
from theory_page_figures import code
from theory_page_figures import apart
from theory_page_figures import middle
from theory_page_figures import single

Item = tuple[str, float, float]

OUTER_TEXT = "prstenec1"
INNER_TEXT = "prstenec3"
ROW_RING = "prstenec2"
NAMES = {"prstenec1": "1", "prstenec2": "2 (řada)", "prstenec3": "3", "prstenec4": "4"}
ROW = 17
PARTS = 4
NEARS = (5.0, 10.0, 15.0, 20.0)
TRIALS = 10000
POINTER = "v"
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
STEP = 0.5
COLOURS = ("#e6007e", "#00a651", "#ff8c00", "#00a0c6", "#111111", "#8d4b00")
JOIN_COLOUR = "#6a1b9a"
FREE_COLOUR = "#ffd400"


def main() -> None:
    items = joined(wheel.ring_items())
    room_at_the_join(items)
    letter_along_the_ring(items)
    row_as_control(items[ROW_RING])
    join(items)
    shared = side_by_side(items)
    marks_over_marks(items)
    marks_across(items)
    picture(items, shared)


def room_at_the_join(items: dict[str, list[Item]]) -> None:
    print("### Mezera na spoji prstence\n")
    print("| prstenec | položek | mezera na spoji | střední mezera jinde | největší mezera jinde | místa navíc | to je znaků |")
    print("|---|---|---|---|---|---|---|")
    for name, shown in NAMES.items():
        ring = items[name]
        gaps = [(ring[(place + 1) % len(ring)][1] - ring[place][2]) % 360 for place in range(len(ring))]
        usual = sum(gaps[:-1]) / (len(gaps) - 1)
        spare = gaps[-1] - usual
        print(f"| {shown} | {len(ring)} | {czech(gaps[-1], 1)}° | {czech(usual, 1)}° | {czech(max(gaps[:-1]), 1)}° | {czech(spare, 1)}° | {czech(spare / sign_pitch(ring), 1)} |")
    print()


def sign_pitch(ring: list[Item]) -> float:
    """
    The degrees one sign of the ring takes with its share of the gaps: the ring without the gap at its join
    over the letters written in it.
    """
    written = (ring[-1][2] - ring[0][1]) % 360
    return written / sum(letters(text) for text, _, _ in ring)


def letter_along_the_ring(items: dict[str, list[Item]]) -> None:
    print("### Šířka písmene podél prstence\n")
    print("Slova o třech písmenech a víc; šířka inkoustu slova na písmeno přepisu, v bodech skenu.\n")
    print("| prstenec | " + " | ".join(f"{part + 1}. čtvrtina od začátku" for part in range(PARTS)) + " | první 4 slova | poslední 4 slova |")
    print("|---|" + "---|" * (PARTS + 2))
    for name in (OUTER_TEXT, INNER_TEXT):
        ring = items[name]
        radius = sum(figures.RING_INK[name]) / 2
        words = [item for item in ring if is_word(name, item) and letters(item[0]) >= 3]
        cells = []
        for part in range(PARTS):
            inside = [item for item in words if int((middle(item) - ring[0][1]) % 360 * PARTS / 360) == part]
            cells.append(f"{czech(letter_width(inside, radius), 1)} ({len(inside)} slov)")
        print(f"| {NAMES[name]} | " + " | ".join(cells) + f" | {czech(letter_width(words[:4], radius), 1)} | {czech(letter_width(words[-4:], radius), 1)} |")
    print()

    dealer = random.Random(0)
    print("| prstenec | slov | roste šířka písmene s místem slova? (pořadová korelace) | stejně nebo víc při novém rozdání slov |")
    print("|---|---|---|---|")
    for name in (OUTER_TEXT, INNER_TEXT):
        words = [item for item in items[name] if is_word(name, item) and letters(item[0]) >= 3]
        widths = [letter_width([word], 1.0) for word in words]
        seen = rank_correlation(widths)
        dealt = 0
        for _ in range(TRIALS):
            dealer.shuffle(widths)
            dealt += rank_correlation(widths) >= seen
        print(f"| {NAMES[name]} | {len(words)} | {czech(seen, 2)} | {czech(dealt / TRIALS * 100, 1)} % |")
    print()


def rank_correlation(values: list[float]) -> float:
    """
    The rank correlation of the values with their order in the list.
    """
    order = sorted(range(len(values)), key=lambda place: values[place])
    ranks = [0] * len(values)
    for rank, place in enumerate(order):
        ranks[place] = rank

    mean = (len(values) - 1) / 2
    spread = sum((place - mean) ** 2 for place in range(len(values)))
    return sum((place - mean) * (rank - mean) for place, rank in enumerate(ranks)) / spread


def letter_width(words: list[Item], radius: float) -> float:
    ink = sum((end - start) % 360 for _, start, end in words)
    return ink / 360 * 2 * math.pi * radius / sum(letters(text) for text, _, _ in words)


def row_as_control(row: list[Item]) -> None:
    print("### Řada sedmnácti jako kontrola: co písař dělá, když má málo místa\n")
    print("| opakování | od začátku prvního znaku po konec posledního | mezera před ním |")
    print("|---|---|---|")
    for turn in range(len(row) // ROW):
        signs = row[turn * ROW : (turn + 1) * ROW]
        before = (signs[0][1] - row[turn * ROW - 1][2]) % 360
        print(f"| {turn + 1}. | {czech((signs[-1][2] - signs[0][1]) % 360, 1)}° | {czech(before, 1)}° |")
    print()


def join(items: dict[str, list[Item]]) -> None:
    outer = [text for text, _, _ in items[OUTER_TEXT]]
    inner = [text for text, _, _ in items[INNER_TEXT]]
    print("### Co stojí na spoji\n")
    print("| prstenec | poslední dvě položky | první dvě položky |")
    print("|---|---|---|")
    for name in (OUTER_TEXT, INNER_TEXT):
        ring = [text for text, _, _ in items[name]]
        print(f"| {NAMES[name]} | {code(ring[-2])} {code(ring[-1])} | {code(ring[0])} {code(ring[1])} |")
    print()

    starts = [(turned(outer, first), turned(inner, second)) for first in range(len(outer)) for second in range(len(inner))]
    same_out = sum(1 for one, three in starts if three[-1] == one[0])
    same_in = sum(1 for one, three in starts if one[-1] == three[0])
    alike_in = sum(1 for one, three in starts if alike(one[-1], three[0]))
    alike_out = sum(1 for one, three in starts if alike(three[-1], one[0]))
    both = sum(1 for one, three in starts if three[-1] == one[0] and alike(one[-1], three[0]))
    either = sum(1 for one, three in starts if three[-1] == one[0] or one[-1] == three[0])
    print(f"Všech začátků obou prstenců naráz: {len(starts)}.\n")
    print("| co | na listu | při kolika začátcích |")
    print("|---|---|---|")
    print(f"| konec 3. = začátek 1. | {yes(inner[-1] == outer[0])} ({code(inner[-1])}, {code(outer[0])}) | {share(same_out, len(starts))} |")
    print(f"| konec 1. = začátek 3. | {yes(outer[-1] == inner[0])} ({code(outer[-1])}, {code(inner[0])}) | {share(same_in, len(starts))} |")
    print(f"| aspoň jeden z obou spojů stejný | {yes(inner[-1] == outer[0] or outer[-1] == inner[0])} | {share(either, len(starts))} |")
    print(f"| konec 1. a začátek 3. jsou slova lišící se nejvýš jedním písmenem | {yes(alike(outer[-1], inner[0]))} | {share(alike_in, len(starts))} |")
    print(f"| konec 3. a začátek 1. jsou slova lišící se nejvýš jedním písmenem | {yes(alike(inner[-1], outer[0]))} | {share(alike_out, len(starts))} |")
    print(f"| konec 3. = začátek 1. a zároveň konec 1. skoro jako začátek 3. | {yes(inner[-1] == outer[0] and alike(outer[-1], inner[0]))} | {share(both, len(starts))} |")
    print()

    print(f"### Znak {POINTER} u spoje\n")
    print(f"| prstenec | položek {code(POINTER)} | nejbližší ke spoji | tak blízko nebo blíž při kolika začátcích |")
    print("|---|---|---|---|")
    chance = 1.0
    for name in TEXT_RINGS:
        ring = [text for text, _, _ in items[name]]
        steps = [steps_to_join(turned(ring, first)) for first in range(len(ring))]
        as_near = sum(1 for step in steps if step <= steps[0])
        chance *= as_near / len(ring)
        print(f"| {NAMES[name]} | {ring.count(POINTER)} | {where(ring)} | {share(as_near, len(ring))} |")
    print(f"\nVe všech třech prstencích naráz: {czech(chance * 100, 2)} % začátků.\n")

    print(f"| prstenec | mezera mezi {code(POINTER)} a sousedem na téže straně čáry | mezera mezi {code(POINTER)} a sousedem přes čáru |")
    print("|---|---|---|")
    for name in (OUTER_TEXT, INNER_TEXT):
        ring = items[name]
        place = 0 if ring[0][0] == POINTER else len(ring) - 1
        before = (ring[place][1] - ring[place - 1][2]) % 360
        after = (ring[(place + 1) % len(ring)][1] - ring[place][2]) % 360
        same, across = (after, before) if place == 0 else (before, after)
        beside = ring[1][0] if place == 0 else ring[place - 1][0]
        over = ring[-1][0] if place == 0 else ring[0][0]
        print(f"| {NAMES[name]} | {czech(same, 1)}° ({code(beside)}) | {czech(across, 1)}° ({code(over)}) |")
    print()


def steps_to_join(ring: list[str]) -> int:
    """
    How many items stand between the join of the ring and its nearest item that is the pointer sign alone.
    """
    return min(min(place, len(ring) - 1 - place) for place, text in enumerate(ring) if text == POINTER)


def where(ring: list[str]) -> str:
    steps = steps_to_join(ring)
    if ring[steps] == POINTER:
        return f"{steps + 1}. položka od začátku"

    return f"{steps + 1}. položka od konce"


def turned(ring: list[str], first: int) -> list[str]:
    return ring[first:] + ring[:first]


def alike(first: str, second: str) -> bool:
    """
    Two words (not single signs) that are one word or differ by one letter put in, left out or changed.
    """
    if single(first) or single(second):
        return False

    if len(first) < len(second):
        first, second = second, first

    if len(first) - len(second) > 1:
        return False

    if len(first) == len(second):
        return sum(1 for one, other in zip(first, second) if one != other) <= 1

    return any(first[:place] + first[place + 1 :] == second for place in range(len(first)))


def side_by_side(items: dict[str, list[Item]]) -> list[tuple[str, Item, Item]]:
    """
    The things rings 1 and 3 share, each with its place in ring 1 and in ring 3 (the two nearest in angle),
    from the nearest pair to the farthest.
    """
    outer = things(OUTER_TEXT, items[OUTER_TEXT])
    inner = things(INNER_TEXT, items[INNER_TEXT])
    shared = []
    for text in dict.fromkeys(text for text, *_ in outer):
        pairs = [(one, three) for one in outer for three in inner if one[0] == text and three[0] == text]
        if pairs:
            one, three = min(pairs, key=lambda pair: apart(middle(pair[0]), middle(pair[1])))
            shared.append((text, one, three))
    shared.sort(key=lambda thing: apart(middle(thing[1]), middle(thing[2])))

    print("### Co mají prstence 1 a 3 společného a kde to stojí\n")
    print("| co | v 1. prstenci | ve 3. prstenci | o kolik stupňů vedle |")
    print("|---|---|---|---|")
    for text, one, three in shared:
        print(f"| {code(text)} | {middle(one):.0f}° | {middle(three):.0f}° | {czech(apart(middle(one), middle(three)), 1)}° |")
    print()

    print(f"První prstenec pootočený proti třetímu po {czech(STEP, 1)}°, {len(turns())} poloh:\n")
    print("| jak blízko protějšku | společných věcí tak blízko | tolik nebo víc při pootočení | nejvíc při pootočení |")
    print("|---|---|---|---|")
    for near in NEARS:
        counts = [sum(1 for _, one, three in shared if apart(middle(one) + turn, middle(three)) <= near) for turn in turns()]
        print(f"| do {czech(near, 0)}° | {counts[0]} z {len(shared)} | {share(sum(1 for count in counts if count >= counts[0]), len(counts))} | {max(counts)} |")
    print()
    return shared


def things(name: str, ring: list[Item]) -> list[Item]:
    """
    The words of a ring and its groups of neighbouring marks, a group as one item from the start of its first
    mark to the end of its last, its marks joined by a space.
    """
    out: list[Item] = []
    group: list[Item] = []
    for item in ring + [("", 0.0, 0.0)]:
        if item[0] and not is_word(name, item):
            group.append(item)
            continue

        if group:
            out.append((" ".join(text for text, _, _ in group), group[0][1], group[-1][2]))
            group = []

        if item[0]:
            out.append(item)

    return out


def mark_groups(name: str, ring: list[Item]) -> list[Item]:
    return [thing for thing in things(name, ring) if thing not in ring or not is_word(name, thing)]


def marks_over_marks(items: dict[str, list[Item]]) -> None:
    groups = mark_groups(INNER_TEXT, items[INNER_TEXT])
    marks = [item for item in items[OUTER_TEXT] if not is_word(OUTER_TEXT, item)]
    counts = [sum(1 for group in groups if any(overlap(group, mark, turn) for mark in marks)) for turn in turns()]
    print("### Značky třetího prstence, které mají na svém paprsku značku prvního\n")
    print(f"Skupin značek ve 3. prstenci {len(groups)}, značek v 1. prstenci {len(marks)}. Značku prvního prstence má nad sebou {counts[0]} skupin: {', '.join(code(group[0]) for group in groups if any(overlap(group, mark, 0.0) for mark in marks))}. Při pootočení v průměru {czech(sum(counts) / len(counts), 1)}; tolik nebo víc v {share(sum(1 for count in counts if count >= counts[0]), len(counts))} poloh.\n")


def marks_across(items: dict[str, list[Item]]) -> None:
    print("### Značky jednoho prstence proti slovu na témže paprsku ve druhém\n")
    print("Sedí, když slovo začíná první značkou skupiny nebo končí její poslední značkou.\n")
    print("| značky z | slovo z | skupin se slovem na paprsku | sedí | které | při pootočení v průměru | tolik nebo víc |")
    print("|---|---|---|---|---|---|---|")
    for marked, worded in ((OUTER_TEXT, INNER_TEXT), (INNER_TEXT, OUTER_TEXT)):
        groups = mark_groups(marked, items[marked])
        words = [item for item in items[worded] if is_word(worded, item)]
        fits = [fitting(groups, words, turn if marked == OUTER_TEXT else -turn) for turn in turns()]
        counts = [len(found) for found, _ in fits]
        found, met = fits[0]
        print(f"| {NAMES[marked]} | {NAMES[worded]} | {met} z {len(groups)} | {len(found)} | {', '.join(found) or '–'} | {czech(sum(counts) / len(counts), 1)} | {share(sum(1 for count in counts if count >= len(found)), len(counts))} |")
    print()


def fitting(groups: list[Item], words: list[Item], turn: float) -> tuple[list[str], int]:
    """
    The groups of marks whose word on the same ray in the other ring starts with their first mark or ends with
    their last, the groups turned by `turn` degrees; and how many groups have a word on their ray at all.
    """
    found, met = [], 0
    for group in groups:
        ray = middle(group) + turn
        under = next((word for word in words if (ray - word[1]) % 360 <= (word[2] - word[1]) % 360), None)
        if under is None:
            continue

        met += 1
        marks = [glyph for mark in group[0].split() for glyph in glyphs(mark)]
        if glyphs(under[0])[0] == marks[0] or glyphs(under[0])[-1] == marks[-1]:
            found.append(f"{code(group[0])} a {code(under[0])}")

    return found, met


def picture(items: dict[str, list[Item]], shared: list[tuple[str, Item, Item]]) -> None:
    """
    The wheel with the reading over every item; what rings 1 and 3 share marked over and joined by a line, a
    colour a thing; the two words at the join in a colour of their own; the free room at the end of ring 3.
    """
    if len(shared) > len(COLOURS):
        raise ValueError(f"{len(shared)} shared things, {len(COLOURS)} colours")

    shapes = []
    for colour, (_, one, three) in zip(COLOURS, shared):
        shapes += [figures.marked_over(OUTER_TEXT, one, colour), figures.marked_over(INNER_TEXT, three, colour)]
        shapes += figures.link((OUTER_TEXT, one), (INNER_TEXT, three), colour)

    last, first = items[OUTER_TEXT][-1], items[INNER_TEXT][0]
    shapes += [figures.marked_over(OUTER_TEXT, last, JOIN_COLOUR), figures.marked_over(INNER_TEXT, first, JOIN_COLOUR)]
    shapes += figures.link((OUTER_TEXT, last), (INNER_TEXT, first), JOIN_COLOUR)
    shapes.append(figures.marked_over(INNER_TEXT, ("", items[INNER_TEXT][-1][2], first[1]), FREE_COLOUR))

    scan = Image.open(wheel.SCAN).convert("RGB")
    cx, cy = wheel.CENTRE
    square = scan.crop((cx - wheel.OUTER, cy - wheel.OUTER, cx + wheel.OUTER, cy + wheel.OUTER))
    figures.overlaid(square, items, shapes).save(figures.FOLDER / "f57v_kolo_prstence_1_3.jpg", quality=88)


def overlap(group: Item, mark: Item, turn: float) -> bool:
    """
    Whether the ink of a mark, turned by `turn` degrees, shares an angle with the ink of a group.
    """
    start, wide = group[1], (group[2] - group[1]) % 360
    other, other_wide = mark[1] + turn, (mark[2] - mark[1]) % 360
    return (other - start) % 360 <= wide or (start - other) % 360 <= other_wide


def turns() -> list[float]:
    return [step * STEP for step in range(round(360 / STEP))]


def is_word(name: str, item: Item) -> bool:
    return not single(item[0]) and (name, item[0]) not in RED


def glyphs(text: str) -> tuple[str, ...]:
    return corpus.glyphs_of(text.replace("'", ""), False) if "@" not in text else (text,)


def letters(text: str) -> int:
    return 1 if "@" in text else len(text.replace("'", ""))


def share(count: int, of: int) -> str:
    return f"{count} z {of} ({czech(count / of * 100, 1)} %)"


def yes(holds: bool) -> str:
    return "ano" if holds else "ne"


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
