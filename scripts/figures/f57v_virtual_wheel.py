"""
The wheel of f57v to turn by hand in code (RemoteFox, 8. 10. 2026: "make yourself some virtual version of
the wheel so that you can use it and think and do things on it like 'I line up y and f on ring 4'"; the
chapter "Hra s písmenky" of remotefox_analyza_spojeni_dokumentu.md)

The four rings as we read them (f57v_reading.joined) and the inscriptions of the centre, each of which can
be turned by itself. Of the centre the four inscriptions written as a ray are kept with the direction they
head in (the line from the centre of the wheel through the middle of the ink of the word, from
data/f57v_quarters_run.txt) and the four written along the circle with the angles they span
(f57v_drawing.ALONG). Angles run
clockwise from the top and a turn of +d degrees carries an item d degrees clockwise, the same as the wheel
to turn in the browser (tools/f57v_kolo). Every run starts from the wheel as drawn; the steps are done from
left to right.

Steps
  show            the wheel unrolled: a line is a place of the row (ring 2), with the items of rings 1, 3
                  and 4 whose middle is nearest to it
  find TEXT       every place where TEXT stands as an item, on every ring
  ray PLACE       what stands on the ray of an item on every ring, with its neighbours; ray DEGREES too
  turn RING D     turns a ring by D degrees
  step RING N     turns a ring by N places of the row (a place is 360 / 68 degrees)
  align ONE OTHER turns the ring of ONE so that ONE stands on the ray of OTHER
  same            the rays where two rings carry the same item
  word WORD       a word of the column of f66r: the ray of every place of every sign beside it
  clicks RING     the ring turned the whole way round by half a degree: the turns at which most of its
                  items stand on a ray with the same item of the row
  settings WORD   the signs beside a word of the column taken as a setting of the wheel (a sign of one
                  ring put on the ray of a sign of another, every pair of signs, of rings and of places):
                  after each setting the longest part of the word spelled on one ray by items of two or
                  more rings, in any order of the rings

RING is 1, 2, 3 or 4 (2 is the row of seventeen), or s for the centre in turn and step. PLACE is RING:TEXT or RING:TEXT#N, the N-th such item of
the ring from its start as drawn (from 1). In the row 169 is 169v, and for word the sign 195 is looked for
as 172 and f as f or p (guesses of the chapter, not readings).

A single sign whose reading is doubted (f57v_reading.DOUBTED: the twelfth place of the row and the
sign of ring 4 after ar and o, read r till 2 Nov 2026, now tried as s) is printed with a question mark, s?; it is still found and
lined up as r.

Nothing is counted and nothing is tested: a thing to play with.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/figures/f57v_virtual_wheel.py align 4:y 2:f same show
"""

from __future__ import annotations

import argparse
import itertools
import f57v_drawing as drawing
import f57v_reading as reading
from figures import f66r_signs
from dataclasses import dataclass
from figures import f66r_figure as leaf
from figures import f57v_turntable as turntable

ROW = "prstenec2"
REACH = 3.0
CENTRE = "stred"
RINGS = {"1": "prstenec1", "2": "prstenec2", "3": "prstenec3", "4": "prstenec4", "s": CENTRE}
SAID = {"prstenec1": "1. prstenec", "prstenec2": "řada", "prstenec3": "3. prstenec", "prstenec4": "4. prstenec", CENTRE: "střed"}
SPOKES = {"aralarar": 57.2, "okeely": 134.6, "ocfhor okear": 225.5, "arkaldy": 327.2}
TAKES = {"show": 0, "find": 1, "ray": 1, "turn": 2, "step": 2, "align": 2, "same": 0, "word": 1, "clicks": 1, "settings": 1}
HALF = 0.5
CLICKS = 5
SHOWN = 4
LOOKED_FOR = {"169": ("169v",), "195": ("172",), "f": ("f", "p"), "p": ("f", "p")}


def main() -> None:
    parser = argparse.ArgumentParser(description="The wheel of f57v to turn by hand.")
    parser.add_argument("steps", nargs="+", help="show | find TEXT | ray PLACE | turn RING D | step RING N | align ONE OTHER | same | word WORD | clicks RING | settings WORD")
    steps = parser.parse_args().steps

    wheel = Wheel(reading.joined(turntable.ring_items()))
    while steps:
        step = steps.pop(0)
        given = [steps.pop(0) for _ in range(TAKES[step])]
        print(f"## {step} {' '.join(given)}".rstrip() + "\n")
        print("\n".join(done(wheel, step, given)) + "\n")


def done(wheel: Wheel, step: str, given: list[str]) -> list[str]:
    if step == "show":
        return unrolled(wheel)

    if step == "find":
        return found(wheel, given[0])

    if step == "ray":
        return on_ray(wheel, angle_of(wheel, given[0]))

    if step == "turn":
        wheel.turn(RINGS[given[0]], float(given[1]))
        return [wheel.said()]

    if step == "step":
        wheel.turn(RINGS[given[0]], int(given[1]) * 360 / len(wheel.rings[ROW]))
        return [wheel.said()]

    if step == "align":
        by = wheel.align(wheel.place(given[0]), wheel.place(given[1]))
        return [f"otočeno o {by:+.1f}°", wheel.said()]

    if step == "same":
        return same(wheel)

    if step == "clicks":
        return clicks(wheel, RINGS[given[0]])

    if step == "settings":
        return settings(wheel, given[0])

    return of_word(wheel, given[0])


def unrolled(wheel: Wheel) -> list[str]:
    row = wheel.standing(ROW)
    others = [name for name in wheel.rings if name != ROW]
    cells = [{name: [] for name in others} for _ in row]
    for name in others:
        for item in wheel.standing(name):
            nearest = min(range(len(row)), key=lambda place: apart(row[place].middle, item.middle))
            cells[nearest][name].append(item.shown)

    lines = [wheel.said(), "", f"{'#':>3} {'°':>4}  {'řada':<5} | " + " | ".join(f"{SAID[name]:<18}" for name in others)]
    for place, item in enumerate(row):
        lines.append(f"{place:>3} {item.middle:>4.0f}  {item.shown:<5} | " + " | ".join(f"{' '.join(cells[place][name]):<18}" for name in others))
    return lines


def found(wheel: Wheel, text: str) -> list[str]:
    lines = []
    for name in wheel.rings:
        count = 0
        for item in wheel.standing(name):
            if item.text != text:
                continue

            count += 1
            lines.append(f"{name[-1]}:{text}#{count}  {SAID[name]:<12} {item.start:.0f}° až {item.end:.0f}°")
    return lines or [f"{text} na kole jako položka nestojí"]


def angle_of(wheel: Wheel, given: str) -> float:
    if ":" not in given:
        return float(given) % 360

    name, place = wheel.place(given)
    return wheel.standing(name)[place].middle


def on_ray(wheel: Wheel, angle: float) -> list[str]:
    lines = [f"paprsek {angle:.0f}°"]
    for name in wheel.rings:
        ring = wheel.standing(name)
        here = [place for place, item in enumerate(ring) if item.covers(angle) or apart(item.middle, angle) <= REACH]
        if here:
            before, after = ring[here[0] - 1].shown, ring[(here[-1] + 1) % len(ring)].shown
            middle = " ".join(ring[place].shown for place in here)
        else:
            following = min(range(len(ring)), key=lambda place: (ring[place].start - angle) % 360)
            before, after, middle = ring[following - 1].shown, ring[following].shown, "·"
        lines.append(f"  {SAID[name]:<12} {before:>10}  [{middle}]  {after}")
    return lines + [f"  {SAID[CENTRE]:<12} " + ("; ".join(wheel.centre(angle)) or "·")]


def same(wheel: Wheel) -> list[str]:
    lines = []
    names = list(wheel.rings)
    for one, name in enumerate(names):
        for other in names[one + 1 :]:
            lines += [f"{item.shown:<8} {SAID[name]} {item.middle:.0f}° a {SAID[other]} {facing.middle:.0f}°" for item, facing in facing_same(wheel, name, other)]
    return lines or ["na žádném paprsku nestojí na dvou prstencích totéž"]


def facing_same(wheel: Wheel, name: str, other: str) -> list[tuple[Standing, Standing]]:
    """
    The items of two rings that are the same item on one ray (169v is 169; v, which stands apart, is left out).
    """
    return [
        (item, facing)
        for item in wheel.standing(name)
        for facing in wheel.standing(other)
        if item.text.removesuffix("v") == facing.text.removesuffix("v") and item.text != "v" and on_one_ray(item, facing)
    ]


def on_one_ray(item: Standing, facing: Standing) -> bool:
    return apart(item.middle, facing.middle) <= REACH or item.covers(facing.middle) or facing.covers(item.middle)


def clicks(wheel: Wheel, name: str) -> list[str]:
    tried = []
    for count in range(int(360 / HALF)):
        turned = wheel.copy()
        turned.turn(name, count * HALF)
        pairs = facing_same(turned, name, ROW)
        tried.append((len(pairs), count * HALF, " ".join(f"{facing.text}@{facing.middle:.0f}°" for _, facing in pairs)))

    lines = [f"{SAID[name]} proti řadě, jak teď stojí: {tried[0][0]} ({tried[0][2]})"]
    shown: list[float] = []
    for same_signs, by, pairs in sorted(tried, key=lambda found: (-found[0], found[1])):
        if all(apart(by, other) > REACH for other in shown):
            shown.append(by)
            lines.append(f"  o {by:>5.1f}°: {same_signs}  {pairs}")
        if len(shown) == CLICKS:
            break
    return lines


def settings(wheel: Wheel, word: str) -> list[str]:
    group = signs_beside(word)
    names = list(wheel.rings)
    tried = []
    for one, other in itertools.product(dict.fromkeys(group), repeat=2):
        if one == other and group.count(one) < 2:
            continue

        for moved, onto in itertools.permutations(names, 2):
            first = [place for place, item in enumerate(wheel.standing(moved)) if item.text in LOOKED_FOR.get(one, (one,))]
            second = [place for place, item in enumerate(wheel.standing(onto)) if item.text in LOOKED_FOR.get(other, (other,))]
            for place, facing in itertools.product(first, second):
                set_wheel = wheel.copy()
                at = wheel.standing(onto)[facing].middle
                by = set_wheel.align((moved, place), (onto, facing))
                size, how = spelled(set_wheel, word)
                tried.append((size, f"{moved[-1]}:{one} na {onto[-1]}:{other} ({at:.0f}°, o {by:+.0f}°): {how}"))

    whole = len(f66r_signs.glyphs(word))
    size, how = spelled(wheel, word)
    lines = [f"{word}, znaky {' '.join(group)}; slovo má {whole} glyfů", f"kolo, jak teď stojí: nejdelší kus {size} ({how})", f"nastavení {len(tried)}, celé slovo dá {sum(1 for size, _ in tried if size == whole)}"]
    return lines + [f"  {size}: {said}" for size, said in sorted(tried, key=lambda found: -found[0])[:SHOWN]]


def spelled(wheel: Wheel, word: str) -> tuple[int, str]:
    """
    The longest part of the word (in glyphs) that items of two or more rings standing on one ray spell when
    read one after another, in any order of the rings; how it is spelled.
    """
    glyphs = f66r_signs.glyphs(word)
    standing = {name: wheel.standing(name) for name in wheel.rings}
    best = (0, "nic")
    for item in itertools.chain.from_iterable(standing.values()):
        here = {name: [found.text for found in ring if found.covers(item.middle) or apart(found.middle, item.middle) <= REACH] for name, ring in standing.items()}
        here = {name: found for name, found in here.items() if found}
        for count in range(2, len(here) + 1):
            for chosen in itertools.permutations(here, count):
                for texts in itertools.product(*(here[name] for name in chosen)):
                    read = sum((f66r_signs.glyphs(text) for text in texts), ())
                    if best[0] < len(read) <= len(glyphs) and any(glyphs[start : start + len(read)] == read for start in range(len(glyphs) - len(read) + 1)):
                        best = (len(read), f"{item.middle:.0f}°, " + " + ".join(f"{name[-1]}:{text}" for name, text in zip(chosen, texts)))
    return best


def of_word(wheel: Wheel, word: str) -> list[str]:
    group = signs_beside(word)
    lines = [f"{word}, znaky {' '.join(group)}", wheel.said()]
    for sign in dict.fromkeys(group):
        wanted = LOOKED_FOR.get(sign, (sign,))
        places = [item for item in wheel.standing(ROW) if item.text in wanted]
        if not places:
            lines += ["", f"{sign}: v řadě není; jinde: " + ("; ".join(found(wheel, sign)))]
            continue

        for item in places:
            lines += ["", f"{sign} v řadě jako {item.text}:"] + on_ray(wheel, item.middle)
    return lines


def signs_beside(word: str) -> list[str]:
    rows = leaf.read_rows()
    return {row.text: group for row, group in zip(rows["slovo"], f66r_signs.groups_of_signs(rows))}[word]


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


class Wheel:
    def __init__(self, rings: dict[str, list[tuple[str, float, float]]]) -> None:
        self.rings = rings
        self.turned = {name: 0.0 for name in rings} | {CENTRE: 0.0}

    def copy(self) -> Wheel:
        other = Wheel(self.rings)
        other.turned = dict(self.turned)
        return other

    def standing(self, name: str) -> list[Standing]:
        """
        The items of a ring where they stand now, in the order of the ring as drawn.
        """
        by = self.turned[name]
        return [Standing(f66r_signs.shown(text), (start + by) % 360, (end + by) % 360, reading.doubted(name, (text, start, end))) for text, start, end in self.rings[name]]

    def centre(self, angle: float) -> list[str]:
        """
        The inscriptions of the centre on a ray: those written as a ray that head there and those written
        along the circle that cross it.
        """
        by = self.turned[CENTRE]
        rays = [f"{text} (paprskem, míří na {(heading + by) % 360:.0f}°)" for text, heading in SPOKES.items() if apart((heading + by) % 360, angle) <= REACH]
        arcs = [f"{reading.CENTRE.get(text, text)} (obloukem)" for text, start, end, _ in drawing.ALONG if (angle - start - by) % 360 <= (end - start) % 360]
        return rays + arcs

    def place(self, given: str) -> tuple[str, int]:
        """
        The ring and the place in it of RING:TEXT or RING:TEXT#N.
        """
        ring, _, rest = given.partition(":")
        text, _, which = rest.partition("#")
        name = RINGS[ring]
        wanted = (text, text + "v") if name == ROW else (text,)
        places = [place for place, item in enumerate(self.standing(name)) if item.text in wanted]
        if len(places) < int(which or 1):
            raise ValueError(f"{given}: {SAID[name]} má {text} {len(places)}×")

        return name, places[int(which or 1) - 1]

    def turn(self, name: str, degrees: float) -> None:
        self.turned[name] = (self.turned[name] + degrees) % 360

    def align(self, moved: tuple[str, int], onto: tuple[str, int]) -> float:
        """
        Turns the ring of the first item so that the item stands on the ray of the second; the turn made.
        """
        by = (self.standing(onto[0])[onto[1]].middle - self.standing(moved[0])[moved[1]].middle + 180) % 360 - 180
        self.turn(moved[0], by)
        return by

    def said(self) -> str:
        turns = [f"{SAID[name]} o {(by + 180) % 360 - 180:+.1f}°" for name, by in self.turned.items() if by]
        return "otočeno: " + (", ".join(turns) or "nic, kolo stojí, jak je nakreslené")


@dataclass(frozen=True)
class Standing:
    text: str
    start: float
    end: float
    doubted: bool = False

    @property
    def shown(self) -> str:
        return self.text + "?" if self.doubted else self.text

    @property
    def middle(self) -> float:
        return (self.start + (self.end - self.start) % 360 / 2) % 360

    def covers(self, angle: float) -> bool:
        return (angle - self.start) % 360 <= (self.end - self.start) % 360


if __name__ == "__main__":
    main()
