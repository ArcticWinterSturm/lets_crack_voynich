"""
Opponent's own run of candidate 2 on the wheel of f57v: the tall sign of a word is a place of the row (k the
seventh, t the eleventh, p and f the ninth), every e right after it is a step towards the ninth place, and
the rest of the word is said to be one of the items standing under that place in one of the four quarters on
rings 1, 3 and 4.

The rule is run over every word of rings 1, 3 and 4 that has a tall sign (found by the script, not listed by
hand), over the fifteen words of the column of f66r, over the first line of f66r and over the commonest words
of the book that have a tall sign.

Two ways an item stands under a place are kept apart:
  ray   the item covers the middle of the sign of the row, or their middles are within 3 degrees
  ink   the ink of the item and of the sign overlap, or their middles are within 3 degrees (the searcher's)
Two ways the rest fits:
  is      the rest is one item, or single signs standing there one after another (what the steps say)
  begins  the rest begins with an item of two glyphs or more, or with two or more single signs standing there
          one after another (what the searcher counted as "strong")
The word itself standing there is not counted.

Controls, "the real wheel k of n, dealt again usually so many":
  moved   the place moved by 1 to 16 places (all the other places of the row)
  turned  rings 1, 3 and 4 each turned by an angle of its own, 300 times
  dealt   the texts of each ring dealt again among its places, 300 times

Nothing is merged. Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import statistics
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from pathlib import Path
from q_marker import read_lines
from collections import Counter

ROW = "prstenec2"
RINGS = ("prstenec1", "prstenec3", "prstenec4")
BASE = {"k": 7, "t": 11, "p": 9, "f": 9}
TOWARDS = {"k": 1, "t": -1, "p": 0, "f": 0}
REACH = 3.0
TRIES = 300
COLUMN = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()
COMMON = 40

Rings = dict[str, list[virtual.Standing]]


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def address(word: str) -> tuple[str, int, int, tuple[str, ...]] | None:
    """
    The first tall sign of the word, the number of e right after it, the place of the row and the rest.
    """
    found = glyphs(word)
    for index, glyph in enumerate(found):
        if glyph in BASE:
            steps = 0
            while index + 1 + steps < len(found) and found[index + 1 + steps] == "e":
                steps += 1
            return glyph, steps, (BASE[glyph] + TOWARDS[glyph] * steps - 1) % 17 + 1, found[index + 1 + steps :]
    return None


def under(row: list[virtual.Standing], ring: list[virtual.Standing], place: int, quarter: int, how: str) -> list[virtual.Standing]:
    sign = row[(quarter - 1) * 17 + place - 1]
    out = []
    for item in ring:
        near = virtual.apart(item.middle, sign.middle) <= REACH
        on_ray = item.covers(sign.middle)
        inked = (item.start - sign.start) % 360 <= (sign.end - sign.start) % 360 or (sign.start - item.start) % 360 <= (item.end - item.start) % 360
        if near or (on_ray if how == "ray" else inked):
            out.append(item)
    return out


def fit(row: list[virtual.Standing], rings: Rings, word: str, place: int, rest: tuple[str, ...], how: str) -> tuple[list[str], list[str]]:
    """
    Where the rest of the word stands under the place: (is, begins), each a list of "Qn ring r: items".
    """
    whole, begins = [], []
    if not rest:
        return whole, begins

    for quarter in (1, 2, 3, 4):
        for name in RINGS:
            here = [item for item in under(row, rings[name], place, quarter, how) if item.text != word]
            for first, item in enumerate(here):
                read = glyphs(item.text)
                names = [item.text]
                if rest[: len(read)] != read:
                    continue

                if len(read) == 1:
                    for later in here[first + 1 :]:
                        more = glyphs(later.text)
                        if len(more) == 1 and rest[len(read) : len(read) + 1] == more:
                            read, names = read + more, names + [later.text]
                        else:
                            break
                said = f"Q{quarter} ring {name[-1]}: {' '.join(names)}"
                if read == rest:
                    whole.append(said)
                if len(read) >= 2:
                    begins.append(said)
    return whole, begins


def wheel_words(rings: Rings) -> list[str]:
    out = []
    for name in RINGS:
        for item in rings[name]:
            found = glyphs(item.text)
            if len(found) > 1 and (name, item.text) not in reading.RED and not item.text.rstrip("v").isdigit() and any(glyph in BASE for glyph in found):
                out.append(item.text)
    return out


def counted(row: list[virtual.Standing], rings: Rings, words: list[str], how: str, shift: int = 0) -> tuple[int, int]:
    whole = begins = 0
    for word in words:
        gallows, steps, place, rest = address(word)
        found = fit(row, rings, word, (place + shift - 1) % 17 + 1, rest, how)
        whole += bool(found[0])
        begins += bool(found[1])
    return whole, begins


def told(row: list[virtual.Standing], rings: Rings, words: list[str], said: str) -> None:
    print(f"## {said}")
    with_sign = [word for word in words if address(word)]
    for word in words:
        found = address(word)
        if not found:
            print(f"  {word:<10} no tall sign, no address")
            continue

        gallows, steps, place, rest = found
        line = f"  {word:<10} {gallows + 'e' * steps:<4} place {place:>2}  rest {''.join(rest) or '(none)':<7}"
        for how in ("ray", "ink"):
            whole, begins = fit(row, rings, word, place, rest, how)
            line += f" | {how}: is [{'; '.join(whole) or '-'}] begins [{'; '.join(begins) or '-'}]"
        print(line)
    for how in ("ray", "ink"):
        whole, begins = counted(row, rings, with_sign, how)
        print(f"  -> {how}: the rest IS an item at {whole} of {len(with_sign)} words with a tall sign ({len(words)} words in all); BEGINS with one at {begins} of {len(with_sign)}")
    print()


def turned(rings: Rings, rng: random.Random) -> Rings:
    out = {}
    for name in RINGS:
        by = rng.uniform(0, 360)
        out[name] = [virtual.Standing(item.text, (item.start + by) % 360, (item.end + by) % 360) for item in rings[name]]
    return out


def dealt(rings: Rings, rng: random.Random) -> Rings:
    out = {}
    for name in RINGS:
        texts = [item.text for item in rings[name]]
        rng.shuffle(texts)
        out[name] = [virtual.Standing(text, item.start, item.end) for text, item in zip(texts, rings[name])]
    return out


def controls(row: list[virtual.Standing], rings: Rings, words: list[str]) -> None:
    print("## controls on the words of the wheel")
    for how in ("ray", "ink"):
        real = counted(row, rings, words, how)
        moved = [counted(row, rings, words, how, shift) for shift in range(1, 17)]
        print(f"  {how}: real wheel is {real[0]}, begins {real[1]} of {len(words)}")
        print(f"    moved by 1 to 16 places: is " + " ".join(str(whole) for whole, _ in moved) + " | begins " + " ".join(str(begins) for _, begins in moved))
        rng = random.Random(4)
        for said, deal in (("turned", turned), ("dealt", dealt)):
            counts = [counted(row, deal(rings, rng), words, how) for _ in range(TRIES)]
            for index, name in ((0, "is"), (1, "begins")):
                got = [count[index] for count in counts]
                spread = Counter(got)
                print(f"    {said}, {name}: usually {statistics.median(got):.0f} (from {min(got)} to {max(got)}); {real[index]} or more came {sum(1 for count in got if count >= real[index])} times of {TRIES}  [" + " ".join(f"{count}:{spread[count]}" for count in sorted(spread)) + "]")
    print()


def common_words() -> list[str]:
    counts = Counter()
    for line in read_lines(Path("ZL3b-n.txt")):
        if line.locus_type.startswith("P"):
            for word in line.words:
                word = word.replace(",", "")
                if word and "?" not in word and any(glyph in BASE for glyph in glyphs(word)):
                    counts[word] += 1
    return [word for word, _ in counts.most_common(COMMON)]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(ROW)
    rings = {name: wheel.standing(name) for name in RINGS}

    print("## what stands under places 7 to 11 (ray | ink)")
    for quarter in (1, 2, 3, 4):
        for place in range(7, 12):
            sign = row[(quarter - 1) * 17 + place - 1]
            cells = [f"{name[-1]}: {' '.join(item.text for item in under(row, rings[name], place, quarter, 'ray')) or '-':<14}/ {' '.join(item.text for item in under(row, rings[name], place, quarter, 'ink')) or '-':<16}" for name in RINGS]
            print(f"  Q{quarter} place {place:>2} {sign.shown:<5} " + " | ".join(cells))
    print()

    words = wheel_words(rings)
    told(row, rings, words, f"words of rings 1, 3 and 4 with a tall sign ({len(words)})")
    controls(row, rings, words)
    told(row, rings, COLUMN, "the fifteen words of the column of f66r")
    first = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")][0]
    told(row, rings, [word.replace(",", "") for word in first.words], "the first line of f66r")
    told(row, rings, common_words(), f"the {COMMON} commonest words of the book with a tall sign (paragraph text, as transliterated)")


if __name__ == "__main__":
    main()
