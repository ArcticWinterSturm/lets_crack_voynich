"""
Are the words the wheel of f57v has for itself built like the words the book writes once, which kind of text
are they nearest to, and how much of the finder's ladder is her thresholds? (Opponent's check of the finder's
claims 1, 2, 4 and 5; RemoteFox, 9 Oct 2026: are the words of the cipher aid enciphered.)

Question  (1) The finder: by the order of their glyphs the 24 words that stand only on the wheel are no
              farther from the book than the words the book writes once, "nearest to the labels". Is the
              number right when the model is written anew, does a second model agree, and can 24 words tell
              one kind of text from another at all?
          (2) Her control is a word of the book with its glyphs in random order. Would the test also see
              open text written with the glyphs of the book letter for letter?
          (3) Rung D ("neither one word of the pattern nor a chain of units of the book") has three choices
              of hers: a unit counts when the book writes it KNOWN = 2 times, a chain has CHAIN = 3 links at
              most, a single glyph is a link only when it is one of d l o r s y. Does "7 of 17" stay rare
              among the words the book writes once under other choices?
          (4) "The inscriptions of the centre are chains of common pieces written without a space": how
              often is a word of the book of that length such a chain, how often is a word with its glyphs
              shuffled, do the readings of the transliteration give the same, and does the book write the
              neighbouring pieces of those chains as neighbouring words?
          (5) Share of the glyphs of the row of seventeen in the words: where does the wheel lie among as
              many words of each kind of text (the finder gives the count without a null)?
Measure   bits     the surprise of a model of following glyphs, per step (start and end of the unit count),
                   ALPHA added to every count; a unit of the book is scored without itself. ORDERS: one
                   glyph back (the finder's model, written here anew) and two glyphs back.
          rung D   the finder's Scale (structure.py) with other thresholds.
          chain    fit or a chain of words standing alone (the cut into standing words of corpus.py).
          row      glyphs of the row of seventeen (o l d r k m f p t y; v x c and the numbered signs the
                   words do not have) among the glyphs of the different words of a sample.
Null      Units the book (f57v left out, as written) writes once, by kind: P paragraphs, L labels, K circles
          and rays, P1 paragraphs of hand 1; drawn in the number and with the lengths in glyphs of the words
          of the wheel, DRAWS times.
Controls  known answer A  draws of one kind against the null of another: how often 24 words of labels are
                          flagged as "not paragraphs" and so on. If seldom, "nearest to the labels" cannot
                          be said from 24 words.
          known answer B  open text: words a Latin herbal writes once, written with the glyphs of the book
                          letter for letter (the commonest letter as the commonest glyph, and MAPPINGS random
                          assignments), put in place of a share of the drawn words; how often flagged.
          shuffled        fresh draws of the same kind must be flagged in about one case in twenty.

Nothing is merged; the wheel is read by our reading (material.wheel_words of the finder, checked against the
known 24 / 11 / 25).

Prediction (poznamky.txt, P7 and P8, written before the first run): draws of 24 labels are flagged against
the null of paragraphs in 20 to 40 % of the cases; rung D of the rings rises over 5 % against at least two of
the four pools with KNOWN = 1 or freer links.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<the finder's folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/build_check.py > <this folder>/build_check_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import lm_gain
import material
import structure
import statistics
from collections import Counter
from collections import defaultdict

DRAWS = 3000
PLANTED = 600
MAPPINGS = 5
ALPHA = 0.1
ORDERS = (1, 2)
TOP = 0.05
SHARES = (0.1, 0.25, 0.5)
START, END = "^", "$"
POOLS = {"P": "paragraphs", "L": "labels", "K": "circles and rays", "P1": "paragraphs of hand 1"}
KINDS = {"P": "P", "L": "L", "C": "K", "R": "K"}
LATIN = "latin_herbarium_egerton747"
ROW = frozenset("oldrkmfpty")
KNOWN_SWEEP = (1, 2, 3, 5)
CHAIN_SWEEP = (2, 3, 4)
RING_PLACES = ("1", "3", "4")
TRANSLITERATED = {"otodaram": "otodarag", "arkaldy": "arkoldy"}
LONG = 7

Glyphs = tuple[str, ...]


def main() -> None:
    words = material.wheel_words()
    types = list(dict.fromkeys(word.text for word in words))
    place_of = {word.text: word.ring for word in reversed(words)}
    book = [(corpus.glyphs_of(token.written, False), kinds_of(token), token.noise) for token in corpus.tokens() if token.page != material.WHEEL and token.noise != "unreadable"]
    counts = Counter(unit for unit, _, _ in book)
    own = [corpus.glyphs_of(text, False) for text in types if counts[corpus.glyphs_of(text, False)] == 0]
    sets = {"all": own, "rings": [unit for unit in own if place_of["".join(unit)] in RING_PLACES], "centre": [unit for unit in own if place_of["".join(unit)] == material.CENTRE]}
    print(f"words of the wheel {len(words)}, different {len(types)}, the book as written does not have {len(own)}: rings {len(sets['rings'])}, centre {len(sets['centre'])}\n")

    order_of_glyphs(book, counts, sets)
    ladder(types, place_of)
    chains_of_the_centre(types, place_of, counts)
    row_share(book, types)


def order_of_glyphs(book: list[tuple[Glyphs, tuple[str, ...], str]], counts: Counter, sets: dict[str, list[Glyphs]]) -> None:
    print("# 1. The order of the glyphs: the model written anew, a second model, and what 24 words tell apart\n")
    dealer = random.Random("order of glyphs")
    latin = latin_words()
    for order in ORDERS:
        model = Following([unit for unit, _, _ in book], order)
        pools: dict[str, dict[int, list[float]]] = {name: defaultdict(list) for name in POOLS}
        for unit, kinds, noise in book:
            if noise != "-" or counts[unit] != 1:
                continue

            for kind in kinds:
                pools[kind][len(unit)].append(model.bits(unit, unit))
        print(f"## {order} glyph{'s' if order > 1 else ''} back\n")
        for said, chosen in sets.items():
            wheel = statistics.fmean(model.bits(unit, None) for unit in chosen)
            lengths = [len(unit) for unit in chosen]
            nulls = {name: sorted(statistics.fmean(drawn(pool, lengths, dealer)) for _ in range(DRAWS)) for name, pool in pools.items()}
            print(f"  set {said} ({len(chosen)} words): wheel {wheel:.3f} bits a step")
            for name, null in nulls.items():
                print(f"    {POOLS[name]:<22} draws {null[len(null) // 40]:.3f} / {statistics.median(null):.3f} / {null[-len(null) // 40]:.3f} (2.5 %, median, 97.5 %); as high as the wheel or higher {as_much(wheel, null):.1%}; the wheel lies {abs(wheel - statistics.median(null)):.3f} from the median")
            if said != "all":
                continue

            print("    known answer A: draws of one kind against the null of another, flagged above its top twentieth / below its bottom twentieth")
            for one in POOLS:
                cells = []
                for other in POOLS:
                    values = [statistics.fmean(drawn(pools[one], lengths, dealer)) for _ in range(PLANTED)]
                    high, low = nulls[other][int(len(nulls[other]) * (1 - TOP))], nulls[other][int(len(nulls[other]) * TOP)]
                    cells.append(f"{other} {sum(value > high for value in values) / len(values):>4.0%} / {sum(value < low for value in values) / len(values):>4.0%}")
                print(f"      draws of {one:<3} against: " + "   ".join(cells))
            open_text(model, pools, nulls, lengths, latin, dealer)
        print()


def open_text(model: Following, pools: dict[str, dict[int, list[float]]], nulls: dict[str, list[float]], lengths: list[int], latin: list[str], dealer: random.Random) -> None:
    """
    Known answer B: words a Latin text writes once, written with the glyphs of the book letter for letter.
    """
    glyphs = [glyph for glyph, _ in Counter(glyph for context, glyph in model.pairs.elements() if glyph != END).most_common()]
    letters = [letter for letter, _ in Counter("".join(latin)).most_common()]
    once = [word for word, count in Counter(latin).items() if count == 1]
    orders = {"commonest letter as commonest glyph": glyphs[: len(letters)]}
    for at in range(MAPPINGS):
        orders[f"random assignment {at + 1}"] = dealer.sample(glyphs[: len(letters)], len(letters))
    print(f"    known answer B: open text ({LATIN}, {len(once)} words written once, {len(letters)} letters on the {len(letters)} commonest glyphs); a share of the drawn words replaced, flagged above the top twentieth of the null of the same kind")
    for said, order in orders.items():
        written = dict(zip(letters, order))
        by_length: dict[int, list[float]] = defaultdict(list)
        for word in once:
            unit = tuple(written[letter] for letter in word)
            by_length[len(unit)].append(model.bits(unit, None))
        mean = statistics.fmean(value for found in by_length.values() for value in found)
        cells = []
        for name, pool in pools.items():
            high = nulls[name][int(len(nulls[name]) * (1 - TOP))]
            found = []
            for share in SHARES:
                values = [statistics.fmean(dealer.choice(by_length[nearest(length, by_length)]) if dealer.random() < share else dealer.choice(pool[nearest(length, pool)]) for length in lengths) for _ in range(PLANTED)]
                found.append(f"{sum(value > high for value in values) / len(values):.0%}")
            cells.append(f"{name} " + " / ".join(found))
        print(f"      {said:<38} mean {mean:.2f} bits a step; flagged at shares {' / '.join(format(share, '.0%') for share in SHARES)}: " + "   ".join(cells))
    fresh = {name: sum(statistics.fmean(drawn(pool, lengths, dealer)) > nulls[name][int(len(nulls[name]) * (1 - TOP))] for _ in range(PLANTED)) / PLANTED for name, pool in pools.items()}
    print("      fresh draws flagged: " + ", ".join(f"{name} {found:.1%}" for name, found in fresh.items()))


def ladder(types: list[str], place_of: dict[str, str]) -> None:
    """
    Rung D of the words of the rings the book does not have, under other thresholds of the finder's ladder.
    """
    print("# 2. Rung D under other thresholds (the book as written, variants as they are)\n")
    print("known: a unit is a link when the book writes it that many times and more; chain: links at most; singles: which single glyphs may be links")
    print("every cell: the words of the rings on rung D, then the share of the draws of words written once (same number, same lengths) with as many or more, pools P / L / K / P1\n")
    print(f"  {'known':<7}{'chain':<7}{'singles':<26}{'rings on D':<12}{'draws with as many or more':<34}{'median of the draws':<26}words of the rings on D")
    dealer = random.Random("ladder")
    for known in KNOWN_SWEEP:
        for chain in CHAIN_SWEEP:
            for singles in ("d l o r s y", "any glyph standing alone"):
                structure.KNOWN, structure.CHAIN = known, chain
                scale = structure.Scale("written", False)
                if singles != "d l o r s y":
                    scale.singles = frozenset(unit for unit in scale.known if len(unit) == 1)
                rings = [text for text in types if scale.count(text) == 0 and place_of[text] in RING_PLACES]
                on_d = [text for text in rings if scale.measured(text).rung == "D"]
                lengths = [len(corpus.glyphs_of(text, False)) for text in rings]
                pools: dict[str, dict[int, list[float]]] = {name: defaultdict(list) for name in POOLS}
                for unit in material.book_units("written"):
                    if unit.noise != "-" or scale.count(unit.text) != 1:
                        continue

                    raw = corpus.glyphs_of(unit.text, False)
                    value = float(scale.measured_glyphs(raw, raw).rung == "D")
                    pools[unit.kind][len(raw)].append(value)
                    if unit.kind == "P" and unit.hand == "1":
                        pools["P1"][len(raw)].append(value)
                nulls = {name: sorted(sum(drawn(pool, lengths, dealer)) for _ in range(DRAWS)) for name, pool in pools.items()}
                tails = " / ".join(f"{as_much(len(on_d), null):>5.1%}" for null in nulls.values())
                medians = " / ".join(f"{statistics.median(null):.0f}" for null in nulls.values())
                print(f"  {known:<7}{chain:<7}{singles:<26}{f'{len(on_d)} of {len(rings)}':<12}{tails:<34}{medians:<26}{' '.join(on_d)}")
    structure.KNOWN, structure.CHAIN = 2, 3
    print()


def chains_of_the_centre(types: list[str], place_of: dict[str, str], counts: Counter) -> None:
    print("# 3. The inscriptions of the centre as chains\n")
    scale = structure.Scale("written", False)
    pools = scale.pools()
    print("  how often a unit the book writes once is one word of the pattern or a chain of words standing alone, by its length in glyphs; and the same unit with its glyphs in random order")
    print(f"  {'length':<8}" + "".join(f"{POOLS[name] + ': as written / shuffled (units)':<52}" for name in pools))
    for length in range(4, 11):
        cells = []
        for members in pools.values():
            mine = [member for member in members if member.plain.length == length]
            cells.append(f"{share(member.plain.rung in 'AB' for member in mine):.0%} / {share(member.shuffled.rung in 'AB' for member in mine):.0%} ({len(mine)})" if mine else "-")
        print(f"  {length:<8}" + "".join(f"{cell:<52}" for cell in cells))

    centre = [text for text in types if place_of[text] == material.CENTRE]
    print("\n  the words of the centre, our reading and the first reading of the transliteration (ara?arar is unreadable there and has no row)")
    for text in centre:
        other = TRANSLITERATED.get(text)
        found = scale.measured(text)
        line = f"    {text:<12} book has it {scale.count(text)} times, rung {found.rung}, standing words: {' '.join(material.cut_in('standing', text))}"
        if other:
            line += f"; transliteration {other}: book has it {scale.count(other)} times, rung {scale.measured(other).rung}, standing words: {' '.join(material.cut_in('standing', other))}"
        print(line)

    lines = lines_without_wheel()
    neighbours = Counter(pair for line in lines for pair in zip(line, line[1:]))
    standing = Counter(word for line in lines for word in line)
    print("\n  the joints of the chains: does the book write the two neighbouring pieces as two neighbouring words (free variants merged on both sides)?")
    joints = []
    for text in centre:
        parts = [corpus.glyphs_of(part, True) for part in material.cut_in("standing", text)]
        joints += [(text, first, second) for first, second in zip(parts, parts[1:])]
    for text, first, second in joints:
        expected = standing[first] * standing[second] / max(sum(standing.values()), 1)
        print(f"    {text:<12} {''.join(first):<6}{''.join(second):<6} as neighbours {neighbours[first, second]:>3} times (the two stand alone {standing[first]} and {standing[second]} times; by their counts alone {expected:.2f})")
    print(f"    joints the book writes as neighbouring words: {sum(neighbours[first, second] > 0 for _, first, second in joints)} of {len(joints)}")

    found, tried = 0, 0
    for unit in material.book_units("written"):
        if unit.noise != "-" or scale.count(unit.text) != 1 or len(corpus.glyphs_of(unit.text, False)) < LONG:
            continue

        parts = [corpus.glyphs_of(part, True) for part in material.cut_in("standing", unit.text)]
        for first, second in zip(parts, parts[1:]):
            tried += 1
            found += neighbours[first, second] > 0
    print(f"    the same for the units of {LONG} glyphs and more the book writes once: {found} of {tried} joints ({found / max(tried, 1):.0%})\n")


def lines_without_wheel() -> list[list[Glyphs]]:
    """
    The loci of the book without f57v as lines of words, without noise, the free variants merged.
    """
    out: dict[tuple[str, str], list[Glyphs]] = {}
    for token in corpus.tokens():
        if token.page != material.WHEEL and token.noise == "-":
            out.setdefault((token.page, token.locus), []).append(corpus.glyphs_of(token.written, True))
    return list(out.values())


def row_share(book: list[tuple[Glyphs, tuple[str, ...], str]], types: list[str]) -> None:
    print("# 4. Glyphs of the row of seventeen in the words: the wheel among as many words of each kind\n")
    wheel = [corpus.glyphs_of(text, False) for text in types]
    seen = of_row(wheel)
    dealer = random.Random("row")
    print(f"  wheel: {len(wheel)} different words, {seen:.1%} of their glyphs are of the row")
    by_kind: dict[str, list[Glyphs]] = defaultdict(list)
    for unit, kinds, noise in book:
        if noise == "-" and len(unit) > 1:
            for kind in kinds:
                by_kind[kind].append(unit)
    for name, units in by_kind.items():
        null = sorted(of_row(list(set(dealer.sample(units, 65)))) for _ in range(DRAWS))
        print(f"  {POOLS[name]:<22} 65 units of two glyphs and more drawn, their different words: {null[len(null) // 40]:.1%} / {statistics.median(null):.1%} / {null[-len(null) // 40]:.1%} (2.5 %, median, 97.5 %); as high as the wheel or higher {as_much(seen, null):.1%}")
    rows = [token for token in corpus.tokens() if token.page == material.WHEEL and token.locus != "3" and len(corpus.glyphs_of(token.written, False)) > 1]
    strange = sorted({token.written for token in rows if token.noise != "-"})
    print(f"  the wheel as the transliteration splits it (every locus but the row, units of two glyphs and more): {len(rows)} units, with a sign the book does not write or an unreadable one: {' '.join(strange)}")
    print()


def of_row(units: list[Glyphs]) -> float:
    glyphs = [glyph for unit in units for glyph in unit]
    return sum(glyph in ROW for glyph in glyphs) / len(glyphs)


def latin_words() -> list[str]:
    return [word for word in lm_gain.read_text(LATIN) if word.isascii()]


def kinds_of(token: corpus.Token) -> tuple[str, ...]:
    kind = KINDS[token.kind]
    return (kind, "P1") if kind == "P" and token.hand == "1" else (kind,)


def drawn(pool: dict[int, list[float]], lengths: list[int], dealer: random.Random) -> list[float]:
    return [dealer.choice(pool[nearest(length, pool)]) for length in lengths]


def nearest(length: int, pool: dict[int, list]) -> int:
    return length if length in pool else min(pool, key=lambda other: (abs(other - length), other))


def as_much(seen: float, null: list[float]) -> float:
    return sum(value >= seen for value in null) / len(null)


def share(flags) -> float:
    flags = list(flags)
    return sum(flags) / max(len(flags), 1)


class Following:
    """
    Which glyph follows which run of glyphs in the units of a text; the start of a unit is padded, its end
    is a glyph of its own.
    """

    def __init__(self, units: list[Glyphs], order: int) -> None:
        self.order = order
        self.pairs: Counter = Counter()
        self.before: Counter = Counter()
        for unit in units:
            for context, glyph in self.steps(unit):
                self.pairs[context, glyph] += 1
                self.before[context] += 1
        self.size = len({glyph for _, glyph in self.pairs})

    def steps(self, unit: Glyphs) -> list[tuple[Glyphs, str]]:
        row = (START,) * self.order + unit + (END,)
        return [(row[at - self.order : at], row[at]) for at in range(self.order, len(row))]

    def bits(self, unit: Glyphs, left_out: Glyphs | None) -> float:
        own = Counter(self.steps(left_out)) if left_out else Counter()
        own_before: Counter = Counter()
        for (context, _), count in own.items():
            own_before[context] += count
        surprise = 0.0
        for context, glyph in self.steps(unit):
            seen = self.pairs[context, glyph] - own[context, glyph]
            surprise -= math.log2((seen + ALPHA) / (self.before[context] - own_before[context] + ALPHA * self.size))
        return surprise / (len(unit) + 1)


if __name__ == "__main__":
    main()
