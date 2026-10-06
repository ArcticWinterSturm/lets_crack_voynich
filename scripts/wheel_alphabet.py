"""
Is the wheel on f57v the alphabet of settings? (RemoteFox, 6 Oct 2026)

The reading: the rings of single glyphs on f57v carry a limited set of glyphs, and it is the set of glyphs that
serve as "settings" in the book, glyphs standing at an edge (before a line, before a paragraph, at the start of
a label, at the end of a word). Glyphs that are not on the wheel (q, ch, sh, e, i, n) are settings nowhere. The
observation was made after looking at the data, so the test has to say how much of the match chance carries and
how much the choice of thresholds does. All definitions below were fixed before the count.

  G  the stock: kinds of glyphs written at least 100 times in the paragraph text (words without noise)
  W  on the wheel: kinds standing as a single glyph in ring 2 or 4 of f57v (f57v_prstence.tsv; a single glyph
     is a piece one character long or one starting with @), f and p as two kinds
  S  settings, the union of four sets:
       before line        the column letter is L:<glyph> at least 10 times
       before paragraph   the column letter is P:<glyph> at least 10 times
       label start        first glyph of at least 5 % of label words and at least 1.5 times as often as among
                          the words inside paragraph lines (neither first nor last), words of two glyphs and more
       word end           last glyph of at least 1 % of the paragraph words of two glyphs and more

Measure T: how many kinds of G are sorted alike (in W and in S, or in neither).

Null: a random subset of G of the size of W instead of W. T depends only on how many kinds W and S share, so
the share of subsets with T as large or larger is the tail of the hypergeometric distribution, counted exactly.
Second null: the subset is drawn glyph by glyph without putting back, each time with the chance proportional to
how often the glyph is written (DRAWS draws); a frequent glyph is then likelier both "on the wheel" and "at an
edge". Beside it, T of the wheel that would hold simply the most frequent glyphs.

Checks:
  thresholds    the grid of STOCKS x ENDS x MARGINS x LABEL_SHARES x LABEL_RATIOS, T and both nulls for each
  sets          S without one of the four sets, and each set alone
  fifth set     a glyph standing alone as a word (at least 20 times, or in 1 % of its occurrences); nearly a
                tautology (what can be drawn alone on a wheel can be written alone), so only beside the measure
  other wheels  ring 2 only, ring 4 only, with the single marks of rings 1 and 3, with the glyphs of the
                pieces standing among the singles of ring 4, and only kinds standing there twice and more
  other stocks  G without the kinds that are runs or ligatures (ii, iii, benched gallows), and G of the single
                characters of the transcription only (also without ch, sh); these kinds are sorted alike
                ("in neither") nearly by the way glyphs are counted
  other lists   the same T with other lists of single glyphs of the manuscript put in place of W: the column
                on f49v, the column on f66r, the single glyphs of all other circular texts, of all labels
  other reason  the wheel lists "whole letters" and the glyphs off it are strokes and ligatures that stand
                inside words by the nature of the script. T of that split against the wheel, the glyphs the
                two splits sort differently, and for each split whether it still says something about the wheel
                among glyphs the other split sorts alike (the hypergeometric tail counted inside both halves)

Nothing is merged: glyphs are corpus.glyphs_of(word, False), so ch, sh, ckh, i, ii, iii are kinds of their own.
The text is the paragraph text as written; the glyph taken off before a line is counted from the column letter.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_alphabet.py > wheel_alphabet_run.txt
"""

from __future__ import annotations

import csv
import math
import numpy
import corpus
import functools
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections.abc import Callable

RINGS_TABLE = Path("f57v_prstence.tsv")
WHEEL_RINGS = (2, 4)
TEXT_RINGS = (1, 3)
CLEAN = ("-", "")
STOCK = 100
STOCKS = (50, 100, 200, 500)
ENDS = (0.0025, 0.005, 0.01, 0.02)
MARGINS = (5, 10, 30)
LABEL_SHARES = (0.03, 0.05, 0.10)
LABEL_RATIOS = (1.25, 1.5, 2.0)
ALONE_TIMES = 20
ALONE_SHARE = 0.01
DRAWS = 200000
BATCH = 50000
RARE_P = 0.01
COMPOUND = frozenset(("ii", "iii", "iiii", "ckh", "cth", "cph", "cfh"))
STROKES = frozenset(("e", "i", "ii", "iii", "ch", "sh", "n", "ckh", "cth", "cph", "cfh"))
COLUMN_PAGES = ("f49v", "f66r")
WHEEL_PAGE = "f57v"


def main() -> None:
    text = read_text()
    rings = read_rings()
    stock = stock_of(text, STOCK)
    wheel = on_wheel(rings, WHEEL_RINGS)
    sets = setting_sets(text, Thresholds())
    settings = frozenset().union(*sets.values())

    print(f"G, {len(stock)} kinds written {STOCK} times and more in the paragraph text: {spelled(stock, stock)}")
    print(f"W, single glyphs of rings {WHEEL_RINGS}: {spelled(wheel & set(stock), stock)}; off the stock: {' '.join(sorted(wheel - set(stock)))}")
    for name, members in sets.items():
        print(f"  {name:17} {spelled(members, stock)}")
    print(f"S, the union: {spelled(settings, stock)}")
    print(f"p by frequency is counted from {DRAWS} draws, its smallest value is {1 / (DRAWS + 1):.5%}")

    print("\n=== the main measure")
    print(told("wheel against settings", text, stock, wheel, settings))
    print(told("the most frequent glyphs as the wheel", text, stock, frozenset(stock[: len(wheel & set(stock))]), settings))

    print("\n=== glyph by glyph")
    glyph_table(text, rings, stock, wheel, sets)
    off_the_stock(text, rings)

    print("\n=== S without one set, and each set alone")
    for name in sets:
        rest = frozenset().union(*(members for other, members in sets.items() if other != name))
        print(told(f"without {name}", text, stock, wheel, rest))
    for name, members in sets.items():
        print(told(f"only {name}", text, stock, wheel, members))

    print("\n=== the fifth set: a glyph standing alone as a word (beside the measure)")
    alone = standing_alone(text)
    print(f"  standing alone: {spelled(alone, stock)}")
    print(told("only standing alone", text, stock, wheel, alone))
    print(told("the four sets and standing alone", text, stock, wheel, settings | alone))

    print("\n=== other wheels")
    for name, other in other_wheels(rings).items():
        print(told(name, text, stock, other, settings))

    print("\n=== narrower stocks")
    print(told("G without ii iii and the benched gallows", text, tuple(glyph for glyph in stock if glyph not in COMPOUND), wheel, settings))
    print(told("G of single characters (also without ch sh)", text, tuple(glyph for glyph in stock if len(glyph) == 1), wheel, settings))

    print("\n=== other lists of single glyphs in place of the wheel")
    for name, seen in other_lists().items():
        print(f"  {name}: " + ", ".join(f"{glyph} {times}" for glyph, times in seen.most_common()))
        print(told(f"{name}, once and more", text, stock, frozenset(seen), settings))
        print(told(f"{name}, twice and more", text, stock, frozenset(glyph for glyph, times in seen.items() if times > 1), settings))

    print("\n=== the other reason: whole letters against strokes and ligatures")
    other_reason(text, stock, wheel, settings)

    print("\n=== thresholds")
    grid(text, rings)


def read_text() -> Text:
    clean = [token for token in corpus.tokens() if token.noise in CLEAN]
    paragraph = [(token, glyphs(token.written)) for token in clean if token.kind == "P"]
    letters = Counter(token.letter for token in corpus.tokens())
    long_words = [word for _, word in paragraph if len(word) > 1]
    return Text(
        glyphs=Counter(glyph for _, word in paragraph for glyph in word),
        before_line=Counter({letter[2:]: times for letter, times in letters.items() if letter.startswith("L:")}),
        before_paragraph=Counter({letter[2:]: times for letter, times in letters.items() if letter.startswith("P:")}),
        label_starts=Counter(word[0] for word in (glyphs(token.written) for token in clean if token.kind == "L") if len(word) > 1),
        inside_starts=Counter(word[0] for token, word in paragraph if 1 < token.place < token.length and len(word) > 1),
        ends=Counter(word[-1] for word in long_words),
        alone=Counter(word[0] for _, word in paragraph if len(word) == 1),
    )


def glyphs(word: str) -> tuple[str, ...]:
    return corpus.glyphs_of(word, False)


def read_rings() -> list[Piece]:
    with RINGS_TABLE.open() as table:
        return [Piece(int(row["prstenec"]), row["text"]) for row in csv.DictReader(table, delimiter="\t")]


def stock_of(text: Text, least: int) -> tuple[str, ...]:
    return tuple(glyph for glyph, times in text.glyphs.most_common() if times >= least)


def on_wheel(rings: list[Piece], which: tuple[int, ...], least: int = 1) -> frozenset[str]:
    seen = Counter(piece.text for piece in rings if piece.ring in which and single(piece.text))
    return frozenset(glyph for glyph, times in seen.items() if times >= least)


def single(text: str) -> bool:
    return len(text) == 1 or text.startswith("@")


def setting_sets(text: Text, at: Thresholds) -> dict[str, frozenset[str]]:
    labels, inside, words = text.label_starts.total(), text.inside_starts.total(), text.ends.total()
    return {
        "before line": frozenset(glyph for glyph, times in text.before_line.items() if times >= at.margin),
        "before paragraph": frozenset(glyph for glyph, times in text.before_paragraph.items() if times >= at.margin),
        "label start": frozenset(glyph for glyph, times in text.label_starts.items() if times / labels >= at.label_share and times / labels >= at.label_ratio * text.inside_starts[glyph] / inside),
        "word end": frozenset(glyph for glyph, times in text.ends.items() if times / words >= at.end),
    }


def spelled(members: frozenset[str] | tuple[str, ...], stock: tuple[str, ...]) -> str:
    return " ".join(glyph for glyph in stock if glyph in members) or "-"


def told(name: str, text: Text, stock: tuple[str, ...], wheel: frozenset[str], settings: frozenset[str]) -> str:
    match = compared(stock, wheel, settings)
    weights = tuple(text.glyphs[glyph] for glyph in stock)
    marked = tuple(glyph in settings for glyph in stock)
    weighted = by_frequency(weights, marked, match.wheel, match.shared)
    only_wheel = spelled(wheel - settings, stock)
    only_settings = spelled(settings - wheel, stock)
    return (
        f"  {name:52} T {match.alike:2} of {match.stock:2}  list {match.wheel:2}  settings {match.settings:2}  shared {match.shared:2}"
        f"  p exact {match.exact:9.5%}  p by frequency {weighted:9.5%}  only on the list: {only_wheel}; only settings: {only_settings}"
    )


def compared(stock: tuple[str, ...], wheel: frozenset[str], settings: frozenset[str]) -> Match:
    known = frozenset(stock)
    return Match(len(stock), len(wheel & known), len(settings & known), len(wheel & settings & known))


@functools.lru_cache(maxsize=None)
def by_frequency(weights: tuple[int, ...], marked: tuple[bool, ...], size: int, shared: int) -> float:
    """
    The share of subsets of the given size, drawn without putting back with the chance proportional to the
    weights, that hold at least `shared` of the marked glyphs. A glyph is drawn the sooner the smaller its
    exponential waiting time divided by its weight is, which is the same as drawing one by one by weight.
    """
    if size == 0 or size == len(weights):
        return 1.0

    rng = numpy.random.default_rng(1)
    rates = numpy.array(weights, dtype=float)
    member = numpy.array(marked, dtype=int)
    as_many = 0
    for _ in range(DRAWS // BATCH):
        waits = rng.exponential(size=(BATCH, len(weights))) / rates
        drawn = numpy.argpartition(waits, size - 1, axis=1)[:, :size]
        as_many += int((member[drawn].sum(axis=1) >= shared).sum())

    return (as_many + 1) / (DRAWS + 1)


def glyph_table(text: Text, rings: list[Piece], stock: tuple[str, ...], wheel: frozenset[str], sets: dict[str, frozenset[str]]) -> None:
    at = Thresholds()
    settings = frozenset().union(*sets.values())
    labels, inside, words = text.label_starts.total(), text.inside_starts.total(), text.ends.total()
    in_ring = {ring: Counter(piece.text for piece in rings if piece.ring == ring and single(piece.text)) for ring in WHEEL_RINGS}
    print(f"  thresholds: before line and paragraph {at.margin} times, label start {at.label_share:.0%} and {at.label_ratio} times the inside of lines, word end {at.end:.0%}; * = in the set")
    print(f"  {'glyph':5} {'written':>7}  {'ring 2':>6} {'ring 4':>6} {'wheel':>5}  {'line':>5} {'paragraph':>9}  {'label start':>17}  {'word end':>9}  {'alone':>12}  {'setting':>7}  alike")
    for glyph in stock:
        share = text.label_starts[glyph] / labels
        usual = text.inside_starts[glyph] / inside
        ratio = f"x{share / usual:.2f}" if usual else "x inf"
        cells = (
            f"{text.before_line[glyph]:4}{star(glyph, sets['before line'])}",
            f"{text.before_paragraph[glyph]:8}{star(glyph, sets['before paragraph'])}",
            f"{share:7.1%} {ratio:>7}{star(glyph, sets['label start'])}",
            f"{text.ends[glyph] / words:8.2%}{star(glyph, sets['word end'])}",
            f"{text.alone[glyph]:4} {text.alone[glyph] / text.glyphs[glyph]:6.2%}",
        )
        alike = (glyph in wheel) == (glyph in settings)
        print(
            f"  {glyph:5} {text.glyphs[glyph]:7}  {in_ring[2][glyph]:6} {in_ring[4][glyph]:6} {'yes' if glyph in wheel else '-':>5}  "
            + "  ".join(cells)
            + f"  {'yes' if glyph in settings else '-':>7}  {'yes' if alike else 'NO'}"
        )


def star(glyph: str, members: frozenset[str]) -> str:
    return "*" if glyph in members else " "


def off_the_stock(text: Text, rings: list[Piece]) -> None:
    stock = set(stock_of(text, STOCK))
    written = Counter(glyph for token in corpus.tokens() if token.kind == "P" for glyph in glyphs(token.written))
    for ring in WHEEL_RINGS:
        singles = [piece.text for piece in rings if piece.ring == ring and single(piece.text)]
        strange = Counter(glyph for glyph in singles if glyph not in stock)
        print(f"  ring {ring}: {len(singles)} single glyphs, {sum(strange.values())} of them of kinds off the stock: " + ", ".join(f"{glyph} {times} (in the paragraph text {written[glyph]})" for glyph, times in strange.most_common()))
    print("  (kinds written @nnn; are rare glyphs the corpus reads as unreadable; the test over G does not see any of these)")


def standing_alone(text: Text) -> frozenset[str]:
    return frozenset(glyph for glyph, times in text.alone.items() if times >= ALONE_TIMES or times >= ALONE_SHARE * text.glyphs[glyph])


def other_wheels(rings: list[Piece]) -> dict[str, frozenset[str]]:
    wheel = on_wheel(rings, WHEEL_RINGS)
    marks = on_wheel(rings, TEXT_RINGS)
    one_glyph = frozenset(piece.text.replace("'", "") for piece in rings if piece.ring in TEXT_RINGS and len(glyphs(piece.text.replace("'", ""))) == 1)
    among = among_singles(rings, 4)
    return {
        "ring 2 only (the row of seventeen)": on_wheel(rings, (2,)),
        "ring 4 only": on_wheel(rings, (4,)),
        "with the single marks of rings 1 and 3": wheel | marks,
        "the same, a mark being one glyph (adds sh, ch')": wheel | marks | one_glyph,
        f"with the glyphs of {' '.join(among)} in ring 4": wheel | frozenset(glyph for piece in among for glyph in glyphs(piece)),
        "only kinds standing in rings 2 and 4 twice and more": on_wheel(rings, WHEEL_RINGS, least=2),
    }


def among_singles(rings: list[Piece], ring: int) -> list[str]:
    texts = [piece.text for piece in rings if piece.ring == ring]
    return [text for before, text, after in zip(texts, texts[1:], texts[2:]) if not single(text) and single(before) and single(after)]


def other_lists() -> dict[str, Counter]:
    return {
        "column on f49v": lone_glyphs(lambda token: token.page == "f49v" and token.kind == "L"),
        "column on f66r": lone_glyphs(lambda token: token.page == "f66r" and token.kind == "L"),
        "circular texts but f57v": lone_glyphs(lambda token: token.kind == "C" and token.page != WHEEL_PAGE),
        "all labels": lone_glyphs(lambda token: token.kind == "L"),
        "labels but f49v, f66r, f57v": lone_glyphs(lambda token: token.kind == "L" and token.page not in COLUMN_PAGES + (WHEEL_PAGE,)),
        "paragraph text (words of one glyph)": lone_glyphs(lambda token: token.kind == "P"),
    }


def lone_glyphs(wanted: Callable[[corpus.Token], bool]) -> Counter:
    words = [glyphs(token.written) for token in corpus.tokens() if wanted(token)]
    return Counter(word[0] for word in words if len(word) == 1 and word[0] != "?")


def other_reason(text: Text, stock: tuple[str, ...], wheel: frozenset[str], settings: frozenset[str]) -> None:
    splits = {
        "strokes e i ii iii ch sh n and the benched gallows": STROKES,
        "the same and a (a curve with a stroke)": STROKES | {"a"},
    }
    for name, strokes in splits.items():
        letters = frozenset(stock) - strokes
        print(f"  split: {name}; whole letters: {spelled(letters, stock)}")
        print(told("wheel against whole letters", text, stock, wheel, letters))
        print(told("settings against whole letters", text, stock, settings, letters))
        apart = [glyph for glyph in stock if (glyph in letters) != (glyph in settings)]
        with_letters = [glyph for glyph in apart if (glyph in wheel) == (glyph in letters)]
        with_settings = [glyph for glyph in apart if (glyph in wheel) == (glyph in settings)]
        print(f"    the two splits sort differently: {' '.join(apart)}; the wheel goes with the letters at {' '.join(with_letters) or '-'}, with the settings at {' '.join(with_settings) or '-'}")
        print(f"    do settings say anything about the wheel that letters do not? p {beyond(stock, wheel, settings, letters):.4f}")
        print(f"    do letters say anything about the wheel that settings do not? p {beyond(stock, wheel, letters, settings):.4f}")


def beyond(stock: tuple[str, ...], wheel: frozenset[str], asked: frozenset[str], known: frozenset[str]) -> float:
    """
    The chance that the wheel shares as many glyphs with `asked` as it does, when inside both halves of the stock
    made by `known` the wheel keeps its size and is otherwise drawn at random.
    """
    halves = [[glyph for glyph in stock if glyph in known], [glyph for glyph in stock if glyph not in known]]
    seen = 0
    chances = {0: 1.0}
    for half in halves:
        on, marked = len(wheel & set(half)), len(asked & set(half))
        seen += len(wheel & asked & set(half))
        chances = sum_of(chances, {shared: hypergeometric(len(half), marked, on, shared) for shared in range(min(on, marked) + 1)})

    return sum(chance for shared, chance in chances.items() if shared >= seen)


def sum_of(first: dict[int, float], second: dict[int, float]) -> dict[int, float]:
    out: dict[int, float] = {}
    for (a, chance_a), (b, chance_b) in itertools.product(first.items(), second.items()):
        out[a + b] = out.get(a + b, 0.0) + chance_a * chance_b
    return out


def hypergeometric(stock: int, marked: int, drawn: int, shared: int) -> float:
    return math.comb(marked, shared) * math.comb(stock - marked, drawn - shared) / math.comb(stock, drawn)


def grid(text: Text, rings: list[Piece]) -> None:
    whole_wheel = on_wheel(rings, WHEEL_RINGS)
    print(f"  {'stock':>5} {'end':>6} {'margin':>6} {'label':>5} {'ratio':>5}   T  of  list settings shared   p exact  p by frequency  sorted differently")
    rows: list[tuple[Thresholds, Match, float]] = []
    for least, end, margin, share, ratio in itertools.product(STOCKS, ENDS, MARGINS, LABEL_SHARES, LABEL_RATIOS):
        at = Thresholds(least, margin, share, ratio, end)
        stock = stock_of(text, least)
        settings = frozenset().union(*setting_sets(text, at).values())
        match = compared(stock, whole_wheel, settings)
        weighted = by_frequency(tuple(text.glyphs[glyph] for glyph in stock), tuple(glyph in settings for glyph in stock), match.wheel, match.shared)
        rows.append((at, match, weighted))
        apart = " ".join(glyph for glyph in stock if (glyph in whole_wheel) != (glyph in settings))
        print(f"  {least:5} {end:6.2%} {margin:6} {share:5.0%} {ratio:5}  {match.alike:2}  {match.stock:2}  {match.wheel:4} {match.settings:8} {match.shared:6}  {match.exact:8.4%}  {weighted:14.4%}  {apart}")

    print(f"\n  {len(rows)} combinations")
    print(f"  T: {' '.join(f'{alike} of {size}: {times}x' for (alike, size), times in sorted(Counter((match.alike, match.stock) for _, match, _ in rows).items()))}")
    for name, value in (("p exact", lambda row: row[1].exact), ("p by frequency", lambda row: row[2])):
        worst = max(rows, key=value)
        at = worst[0]
        print(
            f"  {name}: under {RARE_P:.0%} in {sum(value(row) < RARE_P for row in rows)} of {len(rows)}, under 5% in {sum(value(row) < 0.05 for row in rows)}; "
            f"the worst {value(worst):.4%} (T {worst[1].alike} of {worst[1].stock}; stock {at.stock}, end {at.end:.2%}, margin {at.margin}, label {at.label_share:.0%} x{at.label_ratio})"
        )
    for least in STOCKS:
        mine = [row for row in rows if row[0].stock == least]
        print(f"  stock {least:3} ({mine[0][1].stock} kinds): p exact {min(row[1].exact for row in mine):.4%} to {max(row[1].exact for row in mine):.4%}, p by frequency {min(row[2] for row in mine):.4%} to {max(row[2] for row in mine):.4%}")


@dataclass(frozen=True)
class Thresholds:
    stock: int = STOCK
    margin: int = 10
    label_share: float = 0.05
    label_ratio: float = 1.5
    end: float = 0.01


@dataclass(frozen=True)
class Match:
    stock: int
    wheel: int
    settings: int
    shared: int

    @property
    def alike(self) -> int:
        return self.stock - self.wheel - self.settings + 2 * self.shared

    @property
    def exact(self) -> float:
        return sum(hypergeometric(self.stock, self.settings, self.wheel, shared) for shared in range(self.shared, min(self.wheel, self.settings) + 1))


@dataclass(frozen=True)
class Piece:
    ring: int
    text: str


@dataclass(frozen=True)
class Text:
    glyphs: Counter
    before_line: Counter
    before_paragraph: Counter
    label_starts: Counter
    inside_starts: Counter
    ends: Counter
    alone: Counter


if __name__ == "__main__":
    main()
