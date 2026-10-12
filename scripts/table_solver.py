"""
Solver of a table cipher: is the manuscript "one letter per word, read from a table", written in the order of speech?

RemoteFox, 6 Oct 2026: take the text as a cipher and try to decode it. The plainest cipher that hides the order
of speech from the measures of the project is a table: every word type is always the same letter, or always a
null, and the scribe chooses freely among the many types of a letter. The reader reads it with the table, so the
table can be searched for.

Search    A key gives every type that stands at least FLOOR times a letter or makes it a null. Its score:
          log P(letters read | trigrams of other texts of the language)
          + sum over types n * log(n / tokens of its letter) + what the share of nulls costs.
          Annealed Gibbs sampling, one type at a time, the temperature falling from HOT to COLD. A search
          starts with every type undecided: an undecided type stays in the row as a letter nobody knows. For
          the first UNDECIDED of the time a type is a letter or undecided and none is a null; then the
          undecided types become nulls and a type is a letter or a null. In a senseless row of letters it pays
          to strike out anything, and a search that may do so from the start ends with two thirds of the text
          struck out. STARTS searches from scratch; the key with the best score is kept, and with it stands
          for every start the share of tokens it reads as the best one does. The gain is the score of the best
          key above the key that reads nothing (every type a null), in nats.
Unit      What a type is. word: the whole word. tail: the word without its beginning (core and ending of
          word_parts), the beginning taken as a sign before the word that reads nothing. state: the word
          together with the class of the last glyph of the word before it in the line (state_from_seam), a
          table that is another after every kind of word: the seam as the wheel being turned. Such units
          make a chain by themselves (the unit holds the state, the word before made it), and a key that
          reads nothing but that chain gains about 0.15 nat per word; in one hand the true key of a planted
          table gains no more, so this unit is run on hands 2 and 3 together (--hands 23).
Order     With --order the words of every line are put into another order before the units are made: twos
          (2 1 4 3 ...), fours (3 4 1 2 ...) or backwards. Each is its own inverse, so on the manuscript it
          undoes a transposition of that kind, one reading of the centre of f57v ("swap the strings",
          remotefox_analyza_kola_pokusy.md); on the bench it transposes the planted text and shows how much the solver still finds
          when a transposition is not undone.
Planted   A Latin text written by a table dealt over the units of the manuscript into the lines of hands 2 and
          3, of hand 1 and of hand 3, with 0 to 60 % of null words (table_cipher_bench.planted and
          planted_over, state_from_seam.planted_with_state). The share of the key found (right) and the gain
          found against the gain of the true key.
Null      The solver fits whatever a text has (the seam too), so the manuscript is compared with itself with
          the words permuted inside the page among places with the same first and last glyph ("edges"), and
          with the same frame ("frame", table_cipher_bench.seam_shuffled). Whole words are permuted and the
          units made after. Only what the true order adds counts.
Text      Free variants merged; hands 1, 2 and 3 apart, or together with --hands. The form of the text is
          chosen with --form: written (the default), cleaned, careful and loose (glued words cut), standing
          (cut into words that stand alone). The spaces of the manuscript are not word boundaries to rely on,
          so a table over the written words may be a table over the wrong units; the planted table of a
          form is dealt over the words of that form. Language models from data/period: a solver never learns
          from the text it reads.
First     Two earlier versions are gone. A soft one (EM over a hidden Markov model with a null channel, built
          by an agent): with annealing every start fell into the same colourless point, without it the
          likelihood rose above the likelihood of the true key with a quarter of the key right. And this
          search with one start of 300 s from the temperature 1.5 (table_solver_bench_first.txt,
          table_solver_run_first.txt): the common types were frozen from the first sweep, a third to two
          thirds of the starts ended in a senseless key, and tables with 30 % of nulls looked out of reach.
          From the temperature HOT they are found.

Run from data/ (the unit is the word unless --unit tail or --unit state is given; outputs
table_solver_bench.txt and table_solver_run.txt, table_solver_tail_*.txt, table_solver_state_*.txt):
PYTHONPATH=../scripts uv run --project .. python ../scripts/table_solver.py bench > table_solver_bench.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/table_solver.py manuscript > table_solver_run.txt
"""

from __future__ import annotations

import math
import time
import argparse
import functools
import numpy as np
import table_cipher_bench as bench
from lines import GLYPHS
from word_parts import parts
from collections import Counter
from multiprocessing import Pool
from dataclasses import dataclass
from tie_by_distance import in_twos
from tie_by_distance import ordered
from collections.abc import Callable
from tie_by_distance import in_fours
from tie_by_distance import in_order
from state_from_seam import with_state
from state_from_seam import planted_with_state

LETTERS = 26
UNKNOWN = LETTERS
NULL = LETTERS + 1
HOT = 40.0
COLD = 0.2
UNDECIDED = 0.4
SECONDS = 60.0
STARTS = 5
PROCESSES = 3
BENCH_HANDS = ("23", "1", "3")
BENCH_NULLS = (0.0, 0.15, 0.3, 0.45, 0.6)
HANDS = ("1", "2", "3")
LANGUAGES = ("latin", "italian", "german")
CONTROLS = (("none", 1), ("edges", 1), ("edges", 2), ("frame", 1))
SHOWN = 6
FORMS = {
    "written": bench.WRITTEN,
    "cleaned": ("noise", "letters", "merged"),
    "careful": ("noise", "letters", "careful", "merged"),
    "loose": ("noise", "letters", "loose", "merged"),
    "standing": ("noise", "letters", "standing", "merged"),
}

Planted = tuple[list[bench.Line], bench.Key]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("bench", "manuscript"))
    parser.add_argument("--unit", choices=tuple(UNITS), default="word")
    parser.add_argument("--seconds", type=float, default=SECONDS)
    parser.add_argument("--starts", type=int, default=STARTS)
    parser.add_argument("--processes", type=int, default=PROCESSES)
    parser.add_argument("--hands", nargs="+")
    parser.add_argument("--nulls", nargs="+", type=float, default=BENCH_NULLS)
    parser.add_argument("--languages", nargs="+", default=LANGUAGES)
    parser.add_argument("--controls", type=int, default=len(CONTROLS))
    parser.add_argument("--order", choices=tuple(ORDERS), default="written")
    parser.add_argument("--form", choices=tuple(FORMS), default="written")
    args = parser.parse_args()
    search = Search(args.unit, args.order, args.form, args.seconds, args.starts)
    how = f"the form of the text is {args.form}, the unit is the {args.unit}, the words of a line {args.order}, {args.starts} starts of {args.seconds:.0f} s"
    if args.command == "bench":
        jobs = [(hands, nulls, search) for hands in args.hands or BENCH_HANDS for nulls in args.nulls]
        print(f"planted table in the lines of the manuscript, {how}: share of the key found, gain found and gain of the true key (nats), share of nulls found, and for every start the share of tokens it reads as the best start does")
        work = planted_run
    else:
        jobs = [(hands, language, null, seed, search) for hands in args.hands or HANDS for language in args.languages for null, seed in CONTROLS[: args.controls]]
        print(f"the manuscript, {how}: gain of the best key found (nats, bits per word), share of nulls in it, the starts as in the bench; null none = the true text, edges and frame = words permuted inside the page")
        work = manuscript_run

    with Pool(args.processes) as pool:
        for line in pool.imap(work, jobs):
            print(line, flush=True)


def planted_run(job: tuple[str, float, Search]) -> str:
    hands, nulls, search = job
    unit = UNITS[search.unit]
    made, key = unit.planted(bench.text(FORMS[search.form], hands), bench.letters_of(bench.plain_of("latin")), nulls, np.random.default_rng(7))
    made = unit.seen(ordered(made, ORDERS[search.order], np.random.default_rng(0)))
    found = solve(made, "latin", np.random.default_rng(1007), search.seconds, search.starts)
    true = gain_of(key, made, "latin")
    return f"hands {hands:<2} nulls {nulls:<4}: right {bench.right_share(found.key, key, made):.3f}  gain {found.gain:6.0f}  true {true:6.0f}  nulls found {found.nulls:.2f}  starts {shown(found.same)} | {bench.read_with(made[:SHOWN], found.key)[:70]}"


def manuscript_run(job: tuple[str, str, str, int, Search]) -> str:
    hands, language, null, seed, search = job
    lines = bench.text(FORMS[search.form], hands)
    if null != "none":
        lines = bench.seam_shuffled(lines, np.random.default_rng(seed), "page", null)

    lines = UNITS[search.unit].seen(ordered(lines, ORDERS[search.order], np.random.default_rng(0)))
    found = solve(lines, language, np.random.default_rng(seed), search.seconds, search.starts)
    words = sum(len(line.words) for line in lines)
    return f"hand {hands} {language:<8} null {null:<5} seed {seed}: gain {found.gain:6.0f} ({found.gain / math.log(2) / words:.4f} bit/word)  nulls {found.nulls:.2f}  starts {shown(found.same)} | {bench.read_with(lines[:SHOWN], found.key)[:70]}"


def shown(same: list[float]) -> str:
    return " ".join(f"{share:.2f}" for share in same)


def backwards(words: list[str], rng: np.random.Generator) -> list[str]:
    return words[::-1]


def whole(lines: list[bench.Line]) -> list[bench.Line]:
    return lines


def planted_whole(lines: list[bench.Line], plain: str, nulls: float, rng: np.random.Generator) -> Planted:
    return bench.planted(lines, plain, nulls, 0.0, rng)


def tails(lines: list[bench.Line]) -> list[bench.Line]:
    return [bench.Line(line.page, line.paragraph, [tail(word) for word in line.words]) for line in lines]


def planted_tails(lines: list[bench.Line], plain: str, nulls: float, rng: np.random.Generator) -> Planted:
    return bench.planted_over(lines, tail, plain, nulls, rng)


def tail(word: str) -> str:
    """
    The word without its beginning: its core and its ending, "-" for an empty one.
    """
    _, core, ending = parts(tuple(GLYPHS.findall(word)))
    return f"{core}+{ending}"


def solve(lines: list[bench.Line], language: str, rng: np.random.Generator, seconds: float, starts: int) -> Solution:
    """
    The best key of several annealings from scratch.

    Args:
        lines: The text, its words already the units the key is over.
        language: The group of data/period whose texts give the trigrams.
        rng: The source of chance.
        seconds: The time of one annealing.
        starts: The number of annealings.

    Returns:
        The key with the best score, its gain above the key that reads nothing, the share of tokens it makes
        nulls, and for every start the share of tokens it reads as the best start does, the largest first.
    """
    trigram, _ = language_model(language)
    stream = Stream.of(lines)
    found = [annealed(stream, trigram, rng, seconds) for _ in range(starts)]
    best, score = max(found, key=lambda one: one[1])
    weights = stream.count[stream.solved]
    same = sorted((float(weights[labels[stream.solved] == best[stream.solved]].sum() / stream.covered) for labels, _ in found), reverse=True)
    key = {stream.names[i]: bench.NULL if best[i] == NULL else chr(97 + best[i]) for i in stream.solved}
    nulls = weights[best[stream.solved] == NULL].sum() / stream.covered
    return Solution(key, score - objective(nothing_read(best, stream), stream, trigram), float(nulls), same)


def annealed(stream: Stream, trigram: np.ndarray, rng: np.random.Generator, seconds: float) -> tuple[np.ndarray, float]:
    """
    One annealing: the best key it came to once nulls were allowed, and the score of that key. The temperature
    falls from HOT to COLD over the seconds; types are letters or undecided for the first UNDECIDED of the time,
    letters or nulls after.
    """
    labels = np.full(len(stream.names) + 1, UNKNOWN, dtype=np.int32)
    places = {i: np.flatnonzero(stream.tokens == i) for i in stream.solved}
    symbols = np.arange(LETTERS + 1)
    mass = np.zeros(NULL + 1)
    mass[UNKNOWN] = stream.covered
    before, far_before, after, far_after = neighbours(labels, stream.tokens)
    best, best_score = None, -math.inf
    nulls_open = False
    started = time.monotonic()
    while time.monotonic() - started < seconds:
        spent = min((time.monotonic() - started) / seconds, 1.0)
        heat = HOT * (COLD / HOT) ** spent
        nulls_open = spent >= UNDECIDED

        for i in rng.permutation(stream.solved):
            where = places[i]
            seen = labels[stream.tokens]
            a2, a1, b1, b2 = seen[far_before[where]], seen[before[where]], seen[after[where]], seen[far_after[where]]
            score = np.empty(NULL + 1)
            score[: LETTERS + 1] = (trigram[a2, a1, :] + trigram[a1[:, None], symbols[None, :], b1[:, None]] + trigram[symbols[None, :], b1[:, None], b2[:, None]]).sum(0)
            score[NULL] = (trigram[a2, a1, b1] + trigram[a1, b1, b2]).sum()

            size, now = stream.count[i], labels[i]
            mass[now] -= size
            score += table_cost(mass, size, stream.covered)
            if not nulls_open:
                score[NULL] = -np.inf

            score = (score - score.max()) / heat
            chance = np.exp(score)
            new = rng.choice(NULL + 1, p=chance / chance.sum())
            mass[new] += size
            if new != now:
                labels[i] = new
                if NULL in (new, now):
                    before, far_before, after, far_after = neighbours(labels, stream.tokens)

        if nulls_open:
            decided = decided_of(labels, stream)
            value = objective(decided, stream, trigram)
            if value > best_score:
                best, best_score = decided, value

    if best is None:
        best = decided_of(labels, stream)
        best_score = objective(best, stream, trigram)

    return best, best_score


def decided_of(labels: np.ndarray, stream: Stream) -> np.ndarray:
    """
    The key the labels stand for: a type still undecided is read as a null.
    """
    out = labels.copy()
    out[stream.solved[out[stream.solved] == UNKNOWN]] = NULL
    return out


def table_cost(mass: np.ndarray, size: float, covered: float) -> np.ndarray:
    """
    What the table and the share of nulls gain when a type of the size joins each letter, the undecided, or
    the nulls.
    """
    out = np.empty(NULL + 1)
    for label in range(NULL + 1):
        joined = mass[label] + size
        cost = -joined * math.log(joined)
        if mass[label] > 0:
            cost += mass[label] * math.log(mass[label])

        nulls = mass[NULL] + (size if label == NULL else 0)
        if nulls > 0:
            cost += nulls * math.log(nulls / covered)

        if covered - nulls > 0:
            cost += (covered - nulls) * math.log((covered - nulls) / covered)

        out[label] = cost

    return out


def neighbours(labels: np.ndarray, tokens: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    For every token the place of the nearest token before it that is not a null, of the one before that, and
    the same after it.
    """
    size = len(tokens)
    read = labels[tokens] != NULL
    at = np.arange(size)
    last = np.maximum.accumulate(np.where(read, at, 0))
    following = np.minimum.accumulate(np.where(read, at, size - 1)[::-1])[::-1]
    before = last[np.maximum(at - 1, 0)]
    far_before = last[np.maximum(before - 1, 0)]
    after = following[np.minimum(at + 1, size - 1)]
    far_after = following[np.minimum(after + 1, size - 1)]
    return before, far_before, after, far_after


def objective(labels: np.ndarray, stream: Stream, trigram: np.ndarray) -> float:
    seen = labels[stream.tokens]
    letters = seen[seen != NULL]
    language = float(trigram[letters[:-2], letters[1:-1], letters[2:]].sum()) if len(letters) >= 3 else 0.0
    own, counts = labels[stream.solved], stream.count[stream.solved]
    table = float((counts * np.log(counts)).sum())
    for label in np.unique(own):
        joined = float(counts[own == label].sum())
        table -= joined * math.log(joined)

    nulls = float(counts[own == NULL].sum())
    if nulls > 0:
        table += nulls * math.log(nulls / stream.covered)

    if stream.covered - nulls > 0:
        table += (stream.covered - nulls) * math.log((stream.covered - nulls) / stream.covered)

    return language + table


def nothing_read(labels: np.ndarray, stream: Stream) -> np.ndarray:
    out = labels.copy()
    out[stream.solved] = NULL
    return out


def gain_of(key: bench.Key, lines: list[bench.Line], language: str) -> float:
    """
    The gain of a given key (the true key of a planted text) by the same score.
    """
    trigram, _ = language_model(language)
    stream = Stream.of(lines)
    labels = np.full(len(stream.names) + 1, UNKNOWN, dtype=np.int32)
    for i in stream.solved:
        unit = key[stream.names[i]]
        labels[i] = NULL if unit == bench.NULL else ord(unit) - 97

    return objective(labels, stream, trigram) - objective(nothing_read(labels, stream), stream, trigram)


@functools.lru_cache
def language_model(language: str) -> tuple[np.ndarray, np.ndarray]:
    """
    Trigrams of the letters a to z from the texts of the language the solver may learn from, smoothed by
    bigrams and unigrams: log P(c | a, b) with UNKNOWN as a letter nobody knows, and P(a).
    """
    letters = "".join(bench.letters_of(name) for name in bench.model_texts(language))
    codes = np.frombuffer(letters.encode(), dtype=np.uint8).astype(int) - 97
    one = np.bincount(codes, minlength=LETTERS).astype(float)
    two = np.zeros((LETTERS, LETTERS))
    np.add.at(two, (codes[:-1], codes[1:]), 1)
    three = np.zeros((LETTERS, LETTERS, LETTERS))
    np.add.at(three, (codes[:-2], codes[1:-1], codes[2:]), 1)

    unigram = (one + 0.5) / (one.sum() + 0.5 * LETTERS)
    bigram = (two + 2 * unigram[None, :]) / (two.sum(1, keepdims=True) + 2)
    full = (three + 3 * bigram[None, :, :]) / (three.sum(2, keepdims=True) + 3)

    trigram = np.full((LETTERS + 1, LETTERS + 1, LETTERS + 1), np.log(unigram).mean())
    trigram[:LETTERS, :LETTERS, :LETTERS] = np.log(full)
    trigram[LETTERS, :LETTERS, :LETTERS] = np.log(bigram)
    trigram[:LETTERS, LETTERS, :LETTERS] = np.log(unigram)[None, :]
    trigram[LETTERS, LETTERS, :LETTERS] = np.log(unigram)
    return trigram, unigram


@dataclass
class Stream:
    """
    A text as the solver sees it: the tokens of the paragraphs as numbers of types, two boundary tokens around
    every paragraph (the number after the last type), how often every type stands, and the types that stand
    at least FLOOR times, which are the ones a key decides.
    """

    names: list[str]
    tokens: np.ndarray
    count: np.ndarray
    solved: np.ndarray
    covered: float

    @classmethod
    def of(cls, lines: list[bench.Line]) -> Stream:
        counts = Counter(word for line in lines for word in line.words)
        names = sorted(counts, key=lambda word: -counts[word])
        index = {word: i for i, word in enumerate(names)}
        boundary = len(names)
        paragraphs: dict[int, list[int]] = {}
        for line in lines:
            paragraphs.setdefault(line.paragraph, []).extend(index[word] for word in line.words)

        tokens = [boundary, boundary]
        for number in sorted(paragraphs):
            tokens.extend(paragraphs[number])
            tokens.extend((boundary, boundary))

        count = np.array([counts[word] for word in names] + [2 * len(paragraphs) + 2], dtype=float)
        solved = np.array([i for i, word in enumerate(names) if counts[word] >= bench.FLOOR])
        return cls(names, np.array(tokens, dtype=np.int32), count, solved, float(count[solved].sum()))


@dataclass
class Solution:
    key: bench.Key
    gain: float
    nulls: float
    same: list[float]


@dataclass
class Search:
    unit: str
    order: str
    form: str
    seconds: float
    starts: int


@dataclass
class Unit:
    """
    What the solver takes for the type of a word, and how a table over such types is planted.
    """

    seen: Callable[[list[bench.Line]], list[bench.Line]]
    planted: Callable[[list[bench.Line], str, float, np.random.Generator], Planted]


UNITS = {"word": Unit(whole, planted_whole), "tail": Unit(tails, planted_tails), "state": Unit(with_state, planted_with_state)}
ORDERS = {"written": in_order, "twos": in_twos, "fours": in_fours, "backwards": backwards}


if __name__ == "__main__":
    main()
