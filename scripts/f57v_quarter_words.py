"""
Do the four quarters of the wheel of f57v differ in what stands in them, and do the inscriptions of the centre
go with the quarters they join? (RemoteFox, hypothesis 8 of remotefox_analyza_kola.md: "try to crush with some
statistics the words of the transition graph in the middle, or ideally the quarters as a whole")

Quarters  A quarter is one repetition of the row of seventeen (the bounds of f57v_quarters). Every item of rings
          1, 3 and 4 goes to the quarter its middle lies in. For the words: the first glyph, the last glyph,
          the beginning and the ending of word_parts, the length; for the marks: which sign; for all items:
          word or mark. A feature goes with the quarters when its table quarter by value is more uneven than
          tables with the items of every ring dealt anew among the places of that ring (DEALS times; the
          unevenness is the likelihood ratio of the table against its margins). Seven features are tried.
Centre    The eight inscriptions of the centre as RemoteFox reads them in the transition graph: four written
          along the circle, each on a bound between two quarters, and four written along a ray, each leading
          from its quarter to the one opposite. How alike two inscriptions are (one minus the edit distance
          in glyphs over the longer length), and whether the two that lie opposite each other are the most
          alike of the three ways to pair four inscriptions. And every inscription against the words of the
          quarters it joins and of the other two (the mean of its likeness to the word most like it).
Control   None with a known answer: there are sixty words on four quarters and eight inscriptions. What a
          count of this size can show is said in the output (the spread of the dealt tables).

The wheel is read as RemoteFox reads it (f57v_reading.py). Nothing of the text of the book is used.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/f57v_quarter_words.py > f57v_quarter_words_run.txt
"""

from __future__ import annotations

import math
import random
import word_parts
import f57v_quarters
import f57v_turntable as wheel
import f66r_wheel_match as match
from collections import Counter
from f57v_reading import joined
from f57v_ring_order import is_word
from theory_page_figures import code

RINGS = ("prstenec1", "prstenec3", "prstenec4")
DEALS = 5000
ARCS = (("otodaram", (1, 2)), ("oparairdly", (2, 3)), ("olkeedal", (3, 4)), ("otardaly", (4, 1)))
RAYS = (("arkaldy", (1, 3)), ("aralarar", (2, 4)), ("okeely", (3, 1)), ("ocfhorokear", (4, 2)))
OPPOSITE = ((0, 2), (1, 3))
PAIRINGS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))

Item = tuple[str, float, float]


def main() -> None:
    items = joined(wheel.ring_items())
    bounds = [(end + ((start - end) % 360) / 2) % 360 for end, start in f57v_quarters.gaps_between_repetitions(items["prstenec2"])]
    placed = {name: [(item, f57v_quarters.quarter_at(match.middle(item), bounds)) for item in items[name]] for name in RINGS}

    print("### Co stojí ve které čtvrtině\n")
    print("| prstenec | čtvrtina | slova | značky |")
    print("|---|---|---|---|")
    for name in RINGS:
        for quarter in range(4):
            here = [item for item, where in placed[name] if where == quarter]
            words = [code(item[0]) for item in here if is_word(name, item)]
            marks = [code(item[0]) for item in here if not is_word(name, item)]
            print(f"| {name[-1]} | {quarter + 1} | {' '.join(words)} | {' '.join(marks)} |")
    print()

    features = {
        "slovo, nebo značka": lambda name, item: "slovo" if is_word(name, item) else "značka",
        "první glyf slova": lambda name, item: match.glyphs(item[0])[0] if is_word(name, item) else None,
        "poslední glyf slova": lambda name, item: match.glyphs(item[0])[-1] if is_word(name, item) else None,
        "začátek slova": lambda name, item: word_parts.parts(match.glyphs(item[0]))[0] if is_word(name, item) else None,
        "koncovka slova": lambda name, item: word_parts.parts(match.glyphs(item[0]))[2] if is_word(name, item) else None,
        "délka slova": lambda name, item: ("do 3", "4 až 5", "6 a víc")[min(max(len(match.glyphs(item[0])) - 2, 0) // 2, 2)] if is_word(name, item) else None,
        "který znak je značka": lambda name, item: match.shown(item[0]) if not is_word(name, item) else None,
    }
    dealer = random.Random(0)
    print("### Jde některý rys položek se čtvrtinami?\n")
    print("| rys | položek | nerovnost tabulky | při novém rozdání v průměru | stejně nebo víc | nejvíc vybočuje |")
    print("|---|---|---|---|---|---|")
    for said, feature in features.items():
        valued = {name: [(feature(name, item), quarter) for item, quarter in placed[name]] for name in RINGS}
        seen, cell = unevenness([pair for name in RINGS for pair in valued[name] if pair[0] is not None])
        dealt = []
        for _ in range(DEALS):
            pairs = []
            for name in RINGS:
                quarters = [quarter for _, quarter in valued[name]]
                dealer.shuffle(quarters)
                pairs += [(value, quarter) for (value, _), quarter in zip(valued[name], quarters) if value is not None]
            dealt.append(unevenness(pairs)[0])
        count = sum(1 for name in RINGS for value, _ in valued[name] if value is not None)
        print(f"| {said} | {count} | {czech(seen, 1)} | {czech(sum(dealt) / len(dealt), 1)} | {czech(sum(1 for value in dealt if value >= seen) / len(dealt) * 100, 1)} % | {cell} |")
    print()

    words = {quarter: [match.glyphs(item[0]) for name in RINGS for item, where in placed[name] if where == quarter and is_word(name, item)] for quarter in range(4)}
    for said, group in (("Nápisy psané po kruhu", ARCS), ("Nápisy psané po paprsku", RAYS)):
        print(f"### {said}\n")
        print("| | " + " | ".join(code(text) + f" ({first}–{second})" for text, (first, second) in group) + " |")
        print("|---|" + "---|" * len(group))
        for text, _ in group:
            print(f"| {code(text)} | " + " | ".join("–" if text == other else czech(alike(text, other), 2) for other, _ in group) + " |")
        print()
        totals = [sum(alike(group[one][0], group[other][0]) for one, other in pairing) for pairing in PAIRINGS]
        print("Tři způsoby, jak čtyři nápisy spárovat, a součet podob obou párů: " + "; ".join(f"{' + '.join(code(group[one][0]) + ' s ' + code(group[other][0]) for one, other in pairing)}: {czech(total, 2)}" for pairing, total in zip(PAIRINGS, totals)) + f". Protější páry jsou druhý způsob; je {'nejpodobnější' if totals[1] == max(totals) else 'nejméně podobný' if totals[1] == min(totals) else 'prostřední'} ze tří.\n")

    print("### Nápis proti slovům čtvrtin, které spojuje\n")
    print("| nápis | spojuje čtvrtiny | podoba se slovy těch dvou čtvrtin | podoba se slovy zbylých dvou |")
    print("|---|---|---|---|")
    nearer = 0
    for text, (first, second) in ARCS + RAYS:
        own = sum(best(text, words[quarter - 1]) for quarter in (first, second)) / 2
        other = sum(best(text, words[quarter]) for quarter in range(4) if quarter + 1 not in (first, second)) / 2
        nearer += own > other
        print(f"| {code(text)} | {first} a {second} | {czech(own, 2)} | {czech(other, 2)} |")
    print(f"\nSvým čtvrtinám je podobnější {nearer} nápisů z {len(ARCS + RAYS)}; při rovných šancích by to vyšlo tolik nebo víc v {czech(sum(math.comb(8, count) for count in range(nearer, 9)) / 256 * 100, 0)} %.")


def unevenness(pairs: list[tuple[str, int]]) -> tuple[float, str]:
    """
    The likelihood ratio of the table quarter by value against its margins, and the cell that adds most to
    it, as text.
    """
    table = Counter(pairs)
    values = Counter(value for value, _ in pairs)
    quarters = Counter(quarter for _, quarter in pairs)
    total, worst, said = 0.0, 0.0, "–"
    for (value, quarter), seen in table.items():
        expected = values[value] * quarters[quarter] / len(pairs)
        part = 2 * seen * math.log(seen / expected)
        total += part
        if part > worst:
            worst, said = part, f"{code(value)} ve {quarter + 1}. čtvrtině: {seen} z {values[value]} (čekáno {czech(expected, 1)})"
    return total, said


def alike(first: str, second: str) -> float:
    one, other = match.glyphs(first), match.glyphs(second)
    return 1 - match.apart(one, other) / max(len(one), len(other))


def best(text: str, words: list[tuple[str, ...]]) -> float:
    piece = match.glyphs(text)
    return max(1 - match.apart(piece, word) / max(len(piece), len(word)) for word in words)


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
