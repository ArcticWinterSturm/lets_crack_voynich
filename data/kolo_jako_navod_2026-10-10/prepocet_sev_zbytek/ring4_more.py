"""
Ring 4 as a chain of seams, second count: neighbouring single signs (and every item) as last glyph -> first
glyph of the text, under both pairs of thresholds the project uses (2 and 0.5 of f57v_seam_on_wheel; 1.5 and
0.67 of f57v_mark_readings), with and without a floor of expected pairs, for several forms of the text. And
the ring dealt anew: its items in a new order (single signs among the places of single signs).
"""

from __future__ import annotations

import lib
import corpus
import random
import metrics
from collections import Counter

DEALS = 5000


def main() -> None:
    items = lib.wheel()["prstenec4"]
    rng = random.Random(4)
    texts = {
        "hands 123 bucket merged": lib.paragraph_lines("bucket", "123"),
        "hands 123 written merged": lib.paragraph_lines("written", "123"),
        "hand 1 bucket merged": lib.paragraph_lines("bucket", "1"),
        "hand 1 written merged": lib.paragraph_lines("written", "1"),
        "language B written merged": [line for paragraph in corpus.paragraphs(metrics.LAYERS["written"] + ("merged",), language="B") for line in paragraph],
        "circles written merged": list(lib.locus_lines("CR", metrics.LAYERS["written"] + ("merged",)).values()),
    }
    for name, lines in texts.items():
        for both_long in (False, True):
            seam = Seam(lines, both_long)
            for strong, against in ((2.0, 0.5), (1.5, 0.67)):
                for least in (5, 0):
                    for step, said in ((1, "one by one"), (2, "every other"), (-1, "backwards"), (9, "nine on")):
                        for singles in (True, False):
                            found = rated(items, seam, step, singles, least)
                            s, a = sum(v >= strong for _, v in found), sum(v <= against for _, v in found)
                            line = f"{name:26} long={both_long!s:5} {strong}/{against} least {least} {said:11} {'singles' if singles else 'all    '}: {s} strong, {a} against of {len(found)}"
                            if step in (1, 2) and singles:
                                better = 0
                                for _ in range(DEALS if (strong, least, both_long) == (2.0, 5, False) or (strong, least) == (1.5, 5) else 0):
                                    dealt = rated(deal(items, rng), seam, step, singles, least)
                                    ds, da = sum(v >= strong for _, v in dealt), sum(v <= against for _, v in dealt)
                                    better += ds - da >= s - a
                                line += f" | dealt at least as good (strong minus against) {better}" + "   " + " ".join(f"{pair} {value:.1f}" for pair, value in found if value >= strong or value <= against)
                            print(line)
        print()


def rated(items: list[lib.Item], seam: Seam, step: int, singles: bool, least: int) -> list[tuple[str, float]]:
    out = []
    for place, item in enumerate(items):
        other = items[(place + step) % len(items)]
        one, two = lib.glyphs(item.text), lib.glyphs(other.text)
        if singles and (len(one) > 1 or len(two) > 1 or not item.mark or not other.mark):
            continue

        value = seam.times(one[-1], two[0], least)
        if value is not None:
            out.append((f"{item.text}>{other.text}", value))
    return out


def deal(items: list[lib.Item], rng: random.Random) -> list[lib.Item]:
    """
    The single signs of the ring dealt anew among the places of single signs; words and ar stay.
    """
    single = [place for place, item in enumerate(items) if item.mark and len(lib.glyphs(item.text)) == 1]
    texts = [items[place].text for place in single]
    rng.shuffle(texts)
    out = list(items)
    for place, text in zip(single, texts):
        out[place] = lib.Item(items[place].ring, place, text, True, items[place].start, items[place].end)
    return out


class Seam:
    def __init__(self, lines: list[list[lib.Word]], both_long: bool) -> None:
        self.pairs = Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]) if not both_long or (len(a) > 1 and len(b) > 1))
        self.total = sum(self.pairs.values())
        self.lasts, self.firsts = Counter(), Counter()
        for (last, first), times in self.pairs.items():
            self.lasts[last] += times
            self.firsts[first] += times

    def times(self, last: str, first: str, least: int) -> float | None:
        expected = self.lasts[last] * self.firsts[first] / self.total
        if expected <= 0 or expected < least:
            return None
        return self.pairs[last, first] / expected


if __name__ == "__main__":
    main()
