"""
Is the wheel of f57v the table of the seam? (the chapter "Hra s písmenky" of
remotefox_analyza_spojeni_dokumentu.md; RemoteFox, 8. 10. 2026, after the seam was shown to him on three
words: "now look at the circle and see those rules there", "what you describe is that somewhere there is a
table that is not quite deterministic, and I say that the wheel is that table")

Seam      In the text of paragraphs, for every two words side by side on a line: the last glyph of the first
          and the first glyph of the second. How many times more often a pair stands than the counts of the
          two glyphs give (pairs expected fewer than LEAST times are left out).
Wheel     The same pair taken from two items of the wheel that stand side by side: the last glyph of one
          item and the first glyph of the other (an item of one sign is both). Four ways of going from an
          item to the next: along a ring clockwise, along a ring against the clock, along a ray outward
          (two neighbouring rings, items on one ray) and inward. Items that are numbered signs are left out.
Counted   For every way: how many of its pairs are a seam at least STRONG times as common as chance gives,
          and how many at most AGAINST times. For the text of language B and of hand 1 (who wrote the
          wheel), in all six forms of the text (metrics.STACKS).
Table     The wheel read as the table (clockwise, all rings): for the commonest last glyphs, what the next
          item starts with on the wheel and what the next word starts with in the text; and the share of
          the seams of the text whose pair stands on the wheel.

Nothing is tested against a wheel dealt anew: this is a look, and the text written on a ring by a scribe
who writes with a seam would show the seam clockwise by itself. FAKTA I74, I75 and I80 are the measured
side of the same question.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_seam_on_wheel.py > f57v_seam_on_wheel_run.txt
"""

from __future__ import annotations

import corpus
import metrics
import f57v_reading as reading
import f66r_wheel_match as match
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from collections import Counter
from theory_page_figures import code

LEAST = 5
STRONG = 2.0
AGAINST = 0.5
COMMON = 150
ENDS = ("y", "n", "r", "l", "o", "s", "d")
TEXTS = {"podoba B": {"language": "B"}, "ruka 1": {"hands": "1"}}
OUTWARD = ("prstenec4", "prstenec3", "prstenec2", "prstenec1")

Pair = tuple[str, str, str, str]


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    ways = ways_of(wheel)

    seam = Seam(metrics.STACKS["written"], TEXTS["podoba B"])
    print("### Nejsilnější švy textu a kde stojí na kole\n")
    print(f"Text podoby B, jak je psán: {seam.total} dvojic slov vedle sebe na řádku. Švy, které stojí aspoň {COMMON}krát, od nejsilnějšího.\n")
    print("| šev | kolikrát | kolikrát častěji než náhodou | na kole vedle sebe, po směru hodin |")
    print("|---|---|---|---|")
    clockwise = ways["po obvodu po směru hodin"]
    for (last, first), count in sorted(seam.pairs.items(), key=lambda found: -(seam.times(*found[0]) or 0)):
        if count < COMMON or (seam.times(last, first) or 0) < 1.3:
            continue

        places = [f"{code(one)} {code(other)}" for one, other, a, b in clockwise if (a, b) == (last, first)]
        print(f"| {code(last)} → {code(first)} | {count} | {czech(seam.times(last, first))} | {', '.join(dict.fromkeys(places)) or '–'} |")

    print("\n### Čtyři směry čtení kola\n")
    print(f"Kolik dvojic sousedních položek je šev aspoň {czech(STRONG)}krát častější než náhodou a kolik nejvýš {czech(AGAINST)}krát.\n")
    print("| text | podoba | " + " | ".join(ways) + " |")
    print("|---|---|" + "---|" * len(ways))
    for said, chosen in TEXTS.items():
        for form, layers in metrics.STACKS.items():
            measured = Seam(layers, chosen)
            cells = []
            for pairs in ways.values():
                rated = [measured.times(a, b) for _, _, a, b in pairs]
                rated = [times for times in rated if times is not None]
                cells.append(f"{sum(1 for times in rated if times >= STRONG)} silných, {sum(1 for times in rated if times <= AGAINST)} proti, z {len(rated)}")
            print(f"| {said} | {form} | " + " | ".join(cells) + " |")

    print("\n### Kolo čtené jako tabulka: co přijde po čem\n")
    print("| konec | na kole začíná další položka na | v textu začíná další slovo na (podíl, %) | švů textu s tím koncem, jejichž dvojice na kole stojí |")
    print("|---|---|---|---|")
    on_wheel = Counter((a, b) for _, _, a, b in clockwise)
    covered = 0
    for last in ENDS:
        after = Counter({first: count for (end, first), count in seam.pairs.items() if end == last})
        said_wheel = ", ".join(f"{code(first)} {count}×" for (end, first), count in on_wheel.most_common() if end == last)
        said_text = ", ".join(f"{code(first)} {count / seam.lasts[last] * 100:.0f}" for first, count in after.most_common(6))
        held = sum(count for first, count in after.items() if on_wheel[last, first])
        covered += held
        print(f"| {code(last)} | {said_wheel or '–'} | {said_text} | {czech(held / seam.lasts[last] * 100)} % |")
    every = sum(count for pair, count in seam.pairs.items() if on_wheel[pair])
    print(f"\nZe všech {seam.total} švů textu má dvojici na kole {every}, tedy {czech(every / seam.total * 100)} %.")

    starts = Counter(first for (_, first), count in seam.pairs.items() for _ in range(count))
    items = [match.glyphs(item.text) for name in wheel.rings for item in wheel.standing(name) if not item.text[0].isdigit()]
    print("\n| začátek | slov textu jím začíná | položek kola jím začíná |")
    print("|---|---|---|")
    for first in ("q", "ch", "sh", "o", "a", "d", "l", "k"):
        print(f"| {code(first)} | {czech(starts[first] / seam.total * 100)} % | {sum(1 for item in items if item[0] == first)} z {len(items)} |")


def ways_of(wheel: virtual.Wheel) -> dict[str, list[Pair]]:
    """
    The pairs of items of the wheel by the way of going from one to the next: the two items and the last
    glyph of the first and the first glyph of the second.
    """
    along = []
    for name in wheel.rings:
        ring = wheel.standing(name)
        along += [(one.text, other.text) for one, other in zip(ring, ring[1:] + ring[:1])]

    outward = []
    for inner, outer in zip(OUTWARD, OUTWARD[1:]):
        outward += [(one.text, other.text) for one in wheel.standing(inner) for other in wheel.standing(outer) if virtual.on_one_ray(one, other)]

    found = {
        "po obvodu po směru hodin": along,
        "po obvodu proti směru": [(other, one) for one, other in along],
        "po paprsku ven": outward,
        "po paprsku dovnitř": [(other, one) for one, other in outward],
    }
    return {said: [(one, other, match.glyphs(one)[-1], match.glyphs(other)[0]) for one, other in pairs if not one[0].isdigit() and not other[0].isdigit()] for said, pairs in found.items()}


def czech(number: float) -> str:
    return f"{number:.1f}".replace(".", ",")


class Seam:
    def __init__(self, layers: tuple[str, ...], chosen: dict[str, str]) -> None:
        self.pairs: Counter[tuple[str, str]] = Counter()
        self.lasts: Counter[str] = Counter()
        self.firsts: Counter[str] = Counter()
        for line in corpus.lines(layers, kind="P", **chosen):
            for one, other in zip(line, line[1:]):
                self.pairs[one[-1], other[0]] += 1
                self.lasts[one[-1]] += 1
                self.firsts[other[0]] += 1
        self.total = sum(self.pairs.values())

    def times(self, last: str, first: str) -> float | None:
        """
        How many times more often the pair stands than the counts of its two glyphs give; None when fewer
        than LEAST are expected.
        """
        expected = self.lasts[last] * self.firsts[first] / self.total
        return self.pairs[last, first] / expected if expected >= LEAST else None


if __name__ == "__main__":
    main()
