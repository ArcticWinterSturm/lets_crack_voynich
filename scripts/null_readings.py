"""
A poor cipher of its time: nulls told apart at a glance and a symbol read from part of the word. (RemoteFox, 3 Oct 2026)

Around 1400 a cipher had homophones, nulls and code words. If the manuscript is one, the reader had to tell a
word that counts from a null by something seen at a glance, and read the symbol from part of the word. Every
single feature of the word was measured before and carries no order; pairs of features were not.

A reading is a choice (which words count) and a symbol (what is read from a word that counts):
- choice: all words, the words with one value of one feature, the words without it, or two such conditions on
  two different features at once. Features: beginning, tall glyph or not, ending, first glyph, last glyph,
  count of e, first glyph of the core. Kept when it picks between LEAST and MOST of the words.
- symbol: the core, the ending, or the cell of the table core x ending (a letter read off a diagonal of the
  table shows in the cell and in neither part alone).
For every reading the stream of symbols of the chosen words is taken page by page and measured: how much a
symbol says about the next one, counting only pairs of different symbols (the same core coming back within a
few words is a known habit, not an order). Null: the words permuted inside the page among places whose word
has the same first glyph, the same last glyph and a tall glyph or not, which keeps the seam and its reach to
the tall glyph (FAKTA D18). The score is the distance from the null in its standard deviations; a reading
counts when it stands out in all three hands, so readings are ranked by their least score over the hands.

Planted control: into the permuted text of each hand a Latin text is written by one such reading. The words
with a tall glyph count; a letter is the diagonal of the cell ((rank of the core + rank of the ending) mod
20); at a place that counts the word is replaced by a word of the same page (else of the hand) with the same
first glyph, last glyph and tall glyph whose cell is on the diagonal of the next letter. The search is then
run on that text: the planted reading should come out on top.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/null_readings.py > null_readings_run.txt
"""

from __future__ import annotations

import numpy
import random
import itertools
import statistics
from collections import Counter
from label_pages import read
from word_parts import parts
from lm_gain import read_text
from dataclasses import dataclass
from multiprocessing import Pool
from collections import defaultdict

HANDS = ("1", "2", "3")
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
TALL = {"k", "p", "ckh", "cph"}
FEATURES = ("beginning", "tall", "ending", "first", "last", "e", "core first")
SYMBOLS = ("core", "ending", "cell")
VALUES = 8
CORES = 30
CELL_CORES = 12
CELL_ENDINGS = 10
LETTERS = 20
LEAST = 0.12
MOST = 0.88
SHUFFLES = 24
SHOWN = 20
SOURCE = "latin_herbarium_egerton747"
PLANTED = "tall=1 | cell"

Glyphs = tuple[str, ...]
Condition = tuple[str, str, bool]


@dataclass
class Hand:
    """
    The words of one hand in the order of the transcription with what is read from each.
    """

    glyphs: list[Glyphs]
    page: numpy.ndarray
    features: dict[str, numpy.ndarray]
    symbols: dict[str, numpy.ndarray]
    names: dict[str, list[str]]


def main() -> None:
    with Pool(3) as pool:
        results = pool.map(search, [(hand, planted) for planted in (False, True) for hand in HANDS])

    for planted in (False, True):
        scores = {hand: found for hand, was_planted, found in results if was_planted == planted}
        report("LATIN PLANTED: tall glyph counts, the letter is the diagonal of the cell" if planted else "MANUSCRIPT", scores, planted)


def search(job: tuple[str, bool]) -> tuple[str, bool, dict[str, float]]:
    name, planted = job
    rng = random.Random(f"{name} {planted}")
    glyphs, pages = words_of(name)
    if planted:
        glyphs = with_letters(glyphs, pages, rng)

    written = measured(glyphs, pages)
    nulls = [measured(permuted(glyphs, pages, rng), pages) for _ in range(SHUFFLES)]
    scores = {}
    for reading, selected, symbol in readings(written):
        real = information(written, reading[0], symbol)
        if real is None:
            continue

        null = [information(n, reading[0], symbol) for n in nulls]
        if any(x is None for x in null):
            continue

        scores[label(reading[0], symbol)] = (real - statistics.fmean(null)) / max(statistics.stdev(null), 1e-4)
    return name, planted, scores


def words_of(hand: str) -> tuple[list[Glyphs], list[int]]:
    glyphs, pages = [], []
    for number, page in enumerate(read().values()):
        if page.hand != hand:
            continue

        for line in page.lines:
            if not line.kind.startswith("P"):
                continue

            for word in line.words:
                glyphs.append(tuple(MERGE.get(g, g) for g in word))
                pages.append(number)
    return glyphs, pages


def edges(word: Glyphs) -> tuple[str, str, bool]:
    return word[0], word[-1], any(g in TALL for g in word)


def permuted(glyphs: list[Glyphs], pages: list[int], rng: random.Random) -> list[Glyphs]:
    pools = defaultdict(list)
    for word, page in zip(glyphs, pages):
        pools[page, edges(word)].append(word)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[page, edges(word)].pop() for word, page in zip(glyphs, pages)]


def measured(glyphs: list[Glyphs], pages: list[int]) -> Hand:
    cut = [parts(w) for w in glyphs]
    raw = {
        "beginning": [c[0] for c in cut],
        "tall": [str(int(any(g in TALL for g in w))) for w in glyphs],
        "ending": [c[2] for c in cut],
        "first": [w[0] for w in glyphs],
        "last": [w[-1] for w in glyphs],
        "e": [str(min(w.count("e"), 2)) for w in glyphs],
        "core first": [c[1][:2] if c[1].startswith("c") else c[1][:1] for c in cut],
    }
    features, names = {}, {}
    for feature, values in raw.items():
        features[feature], names[feature] = coded(values, VALUES)
    core, names["core"] = coded([c[1] for c in cut], CORES)
    cell_core, _ = coded([c[1] for c in cut], CELL_CORES)
    cell_ending, _ = coded([c[2] for c in cut], CELL_ENDINGS)
    symbols = {"core": core, "ending": coded([c[2] for c in cut], 16)[0], "cell": cell_core * (CELL_ENDINGS + 1) + cell_ending}
    return Hand(glyphs, numpy.array(pages), features, symbols, names)


def coded(values: list[str], kept: int) -> tuple[numpy.ndarray, list[str]]:
    """
    The commonest values as numbers from 0, every other value as one number more; ranks come from the Latin
    herbal-free count of this text, so a permuted text gets the same numbers.
    """
    names = [v for v, _ in sorted(Counter(values).items(), key=lambda item: (-item[1], item[0]))[:kept]]
    index = {v: i for i, v in enumerate(names)}
    return numpy.array([index.get(v, len(names)) for v in values]), names


def readings(hand: Hand) -> list[tuple[tuple[tuple[Condition, ...]], numpy.ndarray, str]]:
    conditions = []
    for feature in FEATURES:
        for value, name in enumerate(hand.names[feature]):
            share = float(numpy.mean(hand.features[feature] == value))
            if 0.05 <= share <= 0.95:
                conditions += [(feature, name, True), (feature, name, False)]

    choices: list[tuple[Condition, ...]] = [()]
    choices += [(c,) for c in conditions]
    choices += [(a, b) for a, b in itertools.combinations(conditions, 2) if a[0] != b[0]]
    out = []
    for choice in choices:
        selected = chosen(hand, choice)
        if choice and not LEAST <= float(selected.mean()) <= MOST:
            continue

        for symbol in SYMBOLS:
            if symbol in ("ending", "cell") and any(c[0] in ("ending", "last") and c[2] for c in choice):
                continue

            out.append(((choice,), selected, symbol))
    return out


def chosen(hand: Hand, choice: tuple[Condition, ...]) -> numpy.ndarray:
    selected = numpy.ones(len(hand.page), dtype=bool)
    for feature, name, wanted in choice:
        names = hand.names[feature]
        hit = hand.features[feature] == (names.index(name) if name in names else -1)
        selected &= hit if wanted else ~hit
    return selected


def information(hand: Hand, choice: tuple[Condition, ...], symbol: str) -> float | None:
    """
    Bits a symbol says about the next symbol of the stream, over pairs of different symbols inside a page.
    """
    selected = chosen(hand, choice)
    stream = hand.symbols[symbol][selected]
    page = hand.page[selected]
    keep = (page[:-1] == page[1:]) & (stream[:-1] != stream[1:])
    a, b = stream[:-1][keep], stream[1:][keep]
    if len(a) < 300:
        return None

    size = int(max(a.max(), b.max())) + 1
    joint = numpy.bincount(a * size + b, minlength=size * size).reshape(size, size) / len(a)
    outer = joint.sum(axis=1, keepdims=True) * joint.sum(axis=0, keepdims=True)
    filled = joint > 0
    return float((joint[filled] * numpy.log2(joint[filled] / outer[filled])).sum())


def label(choice: tuple[Condition, ...], symbol: str) -> str:
    said = " & ".join(f"{feature}{'=' if wanted else '≠'}{name}" for feature, name, wanted in choice) or "all words"
    return f"{said} | {symbol}"


def with_letters(glyphs: list[Glyphs], pages: list[int], rng: random.Random) -> list[Glyphs]:
    glyphs = permuted(glyphs, pages, rng)
    hand = measured(glyphs, pages)
    cut = [parts(w) for w in glyphs]
    cores, _ = coded([c[1] for c in cut], CELL_CORES)
    endings, _ = coded([c[2] for c in cut], CELL_ENDINGS)
    letter_of = (cores + endings) % LETTERS
    alphabet = [c for c, _ in Counter("".join(read_text(SOURCE))).most_common(LETTERS)]
    feed = iter([alphabet.index(c) for c in "".join(read_text(SOURCE)) if c in alphabet])

    frequency = Counter(glyphs)
    in_hand, on_page = defaultdict(list), defaultdict(list)
    for at, (word, page) in enumerate(zip(glyphs, pages)):
        in_hand[edges(word), int(letter_of[at])].append(word)
        on_page[page, edges(word), int(letter_of[at])].append(word)

    out, wanted, found = [], 0, 0
    tall = hand.features["tall"] == hand.names["tall"].index("1")
    for at, (word, page) in enumerate(zip(glyphs, pages)):
        if not tall[at]:
            out.append(word)
            continue

        wanted += 1
        letter = next(feed)
        options = sorted(set(on_page[page, edges(word), letter])) or sorted(set(in_hand[edges(word), letter]))
        if not options:
            out.append(word)
            continue

        found += 1
        out.append(rng.choices(options, weights=[frequency[o] for o in options])[0])
    print(f"  planted: {found / wanted:.0%} of the {wanted} places with a tall glyph got their letter", flush=True)
    return out


def report(title: str, scores: dict[str, dict[str, float]], planted: bool) -> None:
    common = sorted(set.intersection(*(set(s) for s in scores.values())))
    least = {reading: min(scores[hand][reading] for hand in HANDS) for reading in common}
    ranked = sorted(common, key=lambda reading: -least[reading])
    print(f"\n{title}: {len(common)} readings measured in all three hands; score = standard deviations above the null that keeps the seam")
    for hand in HANDS:
        values = sorted(scores[hand][r] for r in common)
        print(f"  hand {hand}: median {statistics.median(values):+.1f}, 95 % {values[int(0.95 * len(values))]:+.1f}, 99 % {values[int(0.99 * len(values))]:+.1f}, most {values[-1]:+.1f}")
    print("  all words: " + "; ".join(f"{symbol} " + " / ".join(f"{scores[hand][f'all words | {symbol}']:+.1f}" for hand in HANDS) for symbol in SYMBOLS))
    if planted and PLANTED in least:
        print(f"  the planted reading ({PLANTED}): " + " / ".join(f"{scores[hand][PLANTED]:+.1f}" for hand in HANDS) + f", place {ranked.index(PLANTED) + 1} of {len(ranked)}")
    print(f"  the {SHOWN} readings with the highest least score over the hands (hand 1 / 2 / 3):")
    for reading in ranked[:SHOWN]:
        print(f"    {least[reading]:+6.1f}   " + " / ".join(f"{scores[hand][reading]:+5.1f}" for hand in HANDS) + f"   {reading}")


if __name__ == "__main__":
    main()
