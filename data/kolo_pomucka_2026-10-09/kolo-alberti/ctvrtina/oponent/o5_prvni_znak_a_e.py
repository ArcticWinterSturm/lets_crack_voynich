"""
Opponent's own recount of candidates 3 and 4 on the wheel of f57v.

Candidate 3: the first sign of a word names the quarter it stands in (s the first, r the second, a tall sign
in front the third, q or sh the fourth; o and d say nothing). Candidate 4: the number of e names the quarter.

Part 1  every word of rings 1, 3 and 4 with its first sign, its number of e and the quarter of the sign of
        the row nearest to its middle; the words that lie across a boundary of quarters are marked.
Part 2  candidate 3 as given: fits k of n; where the tall-sign-first words stand (angles).
Part 3  the control. The texts of each ring are dealt again among its places, 300 times. Counted twice:
        with the searcher's assignment kept, and with the assignment looked for anew on every dealt wheel
        (each of the five classes given the quarter where most of its words stand), which is what choosing
        the assignment after looking at the wheel does.
Part 4  candidate 3 on the fifteen words of the column of f66r: the quarter the first sign names, and
        whether the rest of the word (all after the first sign) stands there, as a whole item or inside one
        or across two neighbours; and in which other quarters it stands.
Part 5  candidate 4: the best of the 24 ways to give 0, 1, 2 and 3 e a quarter each, on the real wheel and
        on the dealt ones.

Nothing is merged. Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import itertools
import statistics
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from collections import Counter

ROW = "prstenec2"
RINGS = ("prstenec1", "prstenec3", "prstenec4")
TALL = ("k", "t", "p", "f")
GIVEN = {"s": 1, "r": 2, "tall": 3, "q": 4, "sh": 4}
COLUMN = "rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral".split()
TRIES = 300

Word = tuple[str, str, int, bool]


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def kind(word: str) -> str:
    first = glyphs(word)[0]
    return "tall" if first in TALL else first


def is_word(name: str, text: str) -> bool:
    return len(glyphs(text)) > 1 and (name, text) not in reading.RED and not text.rstrip("v").isdigit()


def quarter_of(row: list[virtual.Standing], angle: float) -> int:
    nearest = min(range(len(row)), key=lambda place: virtual.apart(row[place].middle, angle))
    return nearest // 17 + 1


def words_of(row: list[virtual.Standing], rings: dict[str, list[virtual.Standing]]) -> list[Word]:
    out = []
    for name in RINGS:
        for item in rings[name]:
            if is_word(name, item.text):
                across = len({place // 17 for place, sign in enumerate(row) if item.covers(sign.middle)}) > 1
                out.append((name, item.text, quarter_of(row, item.middle), across))
    return out


def given_fit(words: list[Word]) -> tuple[int, int]:
    marked = [(text, quarter) for _, text, quarter, _ in words if kind(text) in GIVEN]
    return sum(1 for text, quarter in marked if GIVEN[kind(text)] == quarter), len(marked)


def best_fit(words: list[Word]) -> int:
    """
    Every class of GIVEN given the quarter where most of its words stand: how many words then fit.
    """
    by_kind: dict[str, Counter] = {name: Counter() for name in GIVEN}
    for _, text, quarter, _ in words:
        if kind(text) in GIVEN:
            by_kind[kind(text)][quarter] += 1
    return sum(max(counts.values()) for counts in by_kind.values() if counts)


def e_fit(words: list[Word]) -> int:
    counts = [(min(sum(glyph == "e" for glyph in glyphs(text)), 3), quarter) for _, text, quarter, _ in words]
    return max(sum(1 for number, quarter in counts if order[number] == quarter) for order in itertools.permutations((1, 2, 3, 4)))


def dealt(rings: dict[str, list[virtual.Standing]], rng: random.Random) -> dict[str, list[virtual.Standing]]:
    out = {}
    for name in RINGS:
        texts = [item.text for item in rings[name]]
        rng.shuffle(texts)
        out[name] = [virtual.Standing(text, item.start, item.end) for text, item in zip(texts, rings[name])]
    return out


def said(counts: list[int], real: int) -> str:
    spread = Counter(counts)
    return f"usually {statistics.median(counts):.0f} (from {min(counts)} to {max(counts)}); {real} or more came {sum(1 for count in counts if count >= real)} times of {len(counts)}  [" + " ".join(f"{count}:{spread[count]}" for count in sorted(spread)) + "]"


def in_quarter(rest: str, rings: dict[str, list[virtual.Standing]], row: list[virtual.Standing]) -> dict[int, list[str]]:
    """
    By quarter: where the rest of a word stands as a whole item, inside an item, or across two neighbours.
    """
    out: dict[int, list[str]] = {1: [], 2: [], 3: [], 4: []}
    for name in RINGS:
        ring = rings[name]
        for place, item in enumerate(ring):
            quarter = quarter_of(row, item.middle)
            after = ring[(place + 1) % len(ring)]
            if rest == item.text:
                out[quarter].append(f"{item.text} (ring {name[-1]}, whole item)")
            elif rest in item.text:
                out[quarter].append(f"in {item.text} (ring {name[-1]})")
            elif rest in item.text + after.text and rest not in after.text:
                out[quarter].append(f"across {item.text} {after.text} (ring {name[-1]})")
    return out


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(ROW)
    rings = {name: wheel.standing(name) for name in RINGS}
    words = words_of(row, rings)

    print(f"## part 1: the {len(words)} words of rings 1, 3 and 4")
    for name in RINGS:
        print(f"  ring {name[-1]}: " + " ".join(f"{text}[{kind(text)},e{sum(glyph == 'e' for glyph in glyphs(text))},Q{quarter}{'*' if across else ''}]" for ring, text, quarter, across in words if ring == name))
    print("  (* lies across a boundary of quarters)\n")

    print("## part 2: candidate 3 as given (s 1, r 2, tall sign in front 3, q and sh 4)")
    for name in GIVEN:
        found = [(text, quarter) for _, text, quarter, _ in words if kind(text) == name]
        print(f"  {name:<5} -> Q{GIVEN[name]}: fits {sum(1 for _, quarter in found if quarter == GIVEN[name])} of {len(found)}   " + " ".join(f"{text}:Q{quarter}" for text, quarter in found))
    fits, total = given_fit(words)
    others = Counter(kind(text) for _, text, _, _ in words if kind(text) not in GIVEN)
    print(f"  -> fits {fits} of {total}; the other {len(words) - total} words have a first sign that says nothing: " + " ".join(f"{name} {count}" for name, count in others.most_common()))
    print("  words with a tall sign in front, where they stand: " + "; ".join(f"{item.text} ring {name[-1]} {item.start:.0f}-{item.end:.0f}" for name in RINGS for item in rings[name] if is_word(name, item.text) and kind(item.text) == "tall"))
    print()

    rng = random.Random(3)
    kept, anew, by_e = [], [], []
    for _ in range(TRIES):
        again = words_of(row, dealt(rings, rng))
        kept.append(given_fit(again)[0])
        anew.append(best_fit(again))
        by_e.append(e_fit(again))
    print("## part 3: the texts of each ring dealt again among its places")
    print(f"  the searcher's assignment kept: real wheel {fits} of {total}; {said(kept, fits)}")
    print(f"  the assignment looked for anew on every wheel: real wheel {best_fit(words)} of {total}; {said(anew, best_fit(words))}\n")

    print("## part 4: candidate 3 on the column of f66r")
    hits = named = 0
    for word in COLUMN:
        name = kind(word)
        rest = "".join(glyphs(word)[1:])
        where = in_quarter(rest, rings, row)
        if name not in GIVEN:
            print(f"  {word:<7} first sign {name}: says nothing")
            continue

        named += 1
        quarter = GIVEN[name]
        hits += bool(where[quarter])
        elsewhere = [f"Q{other}" for other in (1, 2, 3, 4) if other != quarter and where[other]]
        print(f"  {word:<7} {name} -> Q{quarter}; rest {rest:<5} there: {'; '.join(where[quarter]) or 'NO'}   elsewhere: {' '.join(elsewhere) or '-'}")
    print(f"  -> the rest stands in the named quarter at {hits} of {named} words whose first sign names one ({len(COLUMN)} words in all)\n")

    print("## part 5: candidate 4, the number of e as the quarter (best of 24 assignments)")
    print(f"  real wheel {e_fit(words)} of {len(words)}; {said(by_e, e_fit(words))}")
    print("  number of e by quarter: " + "  ".join(f"e{number}: " + " ".join(str(sum(1 for _, text, quarter, _ in words if min(sum(glyph == 'e' for glyph in glyphs(text)), 3) == number and quarter == wanted)) for wanted in (1, 2, 3, 4)) for number in (0, 1, 2, 3)))


if __name__ == "__main__":
    main()
