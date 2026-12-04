"""
Does the SEQUENCE of adjustments have the structure of a text? Every word is cut into stem and adjustment (prefix,
runs of `e`, ending; stem_common and edit_common, imported), the stem is thrown away as a symbol and kept only as a
condition, and the chain of adjustments along a line is asked whether a symbol knows the symbols before it. Shared by
chain_sequence.py, chain_show.py and test_chain_common.py.

Chains    S1 = (runs of e, ending), S2 = (prefix, runs of e, ending), S3 = runs of e, S4 = ending, S5 = prefix.
          A symbol the unit has fewer than RARE times is the symbol `other`. Symbols are numbered by frequency.
Layout    the words of a line in order; a line break ends the chain. `keep`: only these words make the chain (the
          words between are skipped). `runs`: only a word whose stem is the stem of the word before, and back only
          as far as the stem stays. `across`: the first word of a line after the last words of the line before on
          the page (seam = line break).
Base      what is known without the adjustments before: held-out probability of the symbol from counts backed off
          along nested contexts, each a Dirichlet prior of weight PRIOR for the next: stem -> stem and place in the
          line (first / last / inside / only, third) -> and the seam (the last unit of the word written before) ->
          and the stem of the word one back in the chain; and on top of it, fitted like the tables of the measure,
          one table [place and seam][symbol] shared by all stems (a rule of place or seam that holds across stems
          is not learned by counts kept per stem). The seam and the place are so taken off only in part: a text
          whose adjustment is a function of place or seam still stands over nulls a and b (most stems are rare),
          which is what null s is for.
Measure   bits per symbol that the adjustments 1, 2 and 3 words back take off the held-out cross-entropy of the
          base: on top of the base a table [symbol k back][symbol] per k, fitted on the other folds by iterative
          scaling (SWEEPS sweeps, a block per table, counts smoothed by SMOOTH) with the base as offset, where the
          base of a training word leaves that word out. `window w` = the gain of the tables 1..w together.
          `same 3` = the gain when a table may only say "the same symbol as k back" (one weight per symbol);
          `beyond 3` = window 3 - same 3: order that is not repetition. Folds: pages in turn (lines in turn where a
          unit has fewer pages than FOLDS).
Nulls     by the same code: a  the adjustments dealt among the words of the same stem within the page; b  within
          the line; s  as a, but only among words of the same place in the line, the same kind of line (first of a
          paragraph or not) and the same seam before (the last
          unit of the word before, as written): what place and seam decide stays where it is; c  the lines of a
          page in a new order (for `across` only). They keep every stem where it is.
Plants    on the words and stems of a unit, only the adjustments rewritten (planted()):
            message     Latin as ternary digits, in order, without state: a letter = its rank by frequency in the
                        text (0..22) as three digits base 3, first digit first; every carrying word writes the next
                        digit. The S1 values of the unit are numbered by frequency and value number r is of digit r
                        mod 3; a word writes the most frequent value of ITS stem among the values of the digit (so a
                        digit has several values, by what the stem takes); a stem that has no value of the digit
                        writes its most frequent value. A stem carries when it has values of two digits or more;
                        the other words, and the prefix of every word, are drawn from the stem (memoryless).
            reduced     the same writer, one word per letter: the letters in three classes of about equal mass by
                        frequency, the class is the digit.
            memoryless  every word takes the whole adjustment of a random word of the unit with the same stem.
            environment, previous   edit_common.planted: the adjustment is a function of place and first line / of
                        the last unit of the word before and the place.
          `share` < 1: only that share of the carrying words writes the message. ERRORS of the carrying words write
          a value drawn from the stem instead (a local slip; the digit is spent, nothing shifts).
Merged    what N4 merges (stem_common); the first reading of a word; rare symbols as `other`.
"""

from __future__ import annotations

import math
import itertools
import collections
import dataclasses
from dataclasses import dataclass

import numpy as np
from scipy import sparse

import edit_common as edit

CHAINS = {"S1": (1, 2), "S2": (0, 1, 2), "S3": (1,), "S4": (2,), "S5": (0,)}
MAIN_CHAIN = "S1"
WINDOW = 3
RARE = 5
FOLDS = 5
PRIOR = 2.0
SWEEPS = 2
SMOOTH = 20.0
ERRORS = 0.05
SHARED = 1
DIGITS = 3
DIGIT_BASE = 3
PLACE_CLASSES = ("only", "first", "inside", "last")
ENDING_TAILS = {"y": "y", "dy": "y", "aiin": "aiin", "ain": "ain"}
BREAK = "|"
OTHER = "other"
MODELS = {"window 1": (1, False), "window 2": (2, False), "window 3": (3, False), "same 3": (3, True)}
PLANT_KINDS = ("message", "reduced", "memoryless", "environment", "previous")
LATIN = "abcdefghiklmnopqrstuxyz"
LATIN_FOLD = {"j": "i", "v": "u", "w": "u"}


@dataclass(frozen=True)
class Words:
    """
    The words of a unit as arrays, one row per word in the order of the text.

    parts = [word][prefix, e, ending] as numbers into `labels`; before = the word written before in the line, -1 at
    its start; stem_tail = the last unit of the stem and end_tail[ending] = the last unit an ending gives (-1: none),
    both as numbers into `tails`; shape = the shape of the stem (edit_common.shape_of) as a number; fold = the fold of the page of the word.
    """

    name: str
    tokens: tuple[edit.Token, ...]
    labels: tuple[tuple[str, ...], ...]
    tails: tuple[str, ...]
    parts: np.ndarray
    stem: np.ndarray
    stem_tail: np.ndarray
    end_tail: np.ndarray
    page: np.ndarray
    line: np.ndarray
    place: np.ndarray
    shape: np.ndarray
    before: np.ndarray
    first_line: np.ndarray
    wheel: np.ndarray
    fold: np.ndarray

    def with_parts(self, name: str, parts: np.ndarray) -> Words:
        return dataclasses.replace(self, name=name, parts=parts)


@dataclass(frozen=True)
class Chain:
    """The symbol of every word of a unit under a chain, numbered by frequency; `labels` = the parts of a symbol."""

    name: str
    sym: np.ndarray
    labels: tuple[tuple[str, ...] | str, ...]

    @property
    def size(self) -> int:
        return len(self.labels)

    def text(self, number: int) -> str:
        found = self.labels[number]
        return found if isinstance(found, str) else "/".join(found)


@dataclass(frozen=True)
class Layout:
    """Per symbol measured its word, the words 1..WINDOW back in the chain (-1: none) and the word written before."""

    cur: np.ndarray
    back: np.ndarray
    seam: np.ndarray


def words_of(corpus: edit.Corpus) -> Words:
    """A corpus of edit_common as arrays."""
    tokens = corpus.tokens
    labels = tuple(tuple(sorted({token.parts[c] for token in tokens})) for c in range(3))
    stems: dict[tuple, int] = {}
    shapes: dict[tuple, int] = {}
    tails: dict[str, int] = {BREAK: 0}
    for found in ENDING_TAILS.values():
        tails.setdefault(found, len(tails))
    pages: dict[str, int] = {}
    lines: dict[int, int] = {}
    stem_tail = np.array([tails.setdefault(token.stem[-1], len(tails)) for token in tokens])
    page = np.array([pages.setdefault(token.page, len(pages)) for token in tokens])
    line = np.array([lines.setdefault(token.line, len(lines)) for token in tokens])
    return Words(
        name=corpus.name,
        tokens=tokens,
        labels=labels,
        tails=tuple(tails),
        parts=np.array([[labels[c].index(token.parts[c]) for c in range(3)] for token in tokens]),
        stem=np.array([stems.setdefault(token.stem, len(stems)) for token in tokens]),
        stem_tail=stem_tail,
        end_tail=np.array([tails[ENDING_TAILS[label]] if label in ENDING_TAILS else -1 for label in labels[2]]),
        page=page,
        line=line,
        place=np.array([PLACE_CLASSES.index(edit.place_class(token)) * 3 + edit.third(token) for token in tokens]),
        shape=np.array([shapes.setdefault(edit.shape_of(token), len(shapes)) for token in tokens]),
        before=np.array([at - 1 if token.place else -1 for at, token in enumerate(tokens)]),
        first_line=np.array([token.first_line for token in tokens], dtype=bool),
        wheel=edit.wheel_mask(corpus),
        fold=(page if len(pages) >= FOLDS else line) % FOLDS,
    )


def chain_of(words: Words, name: str) -> Chain:
    """
    The symbols of a chain (module, Chains).

    Raises:
        KeyError: A chain that is none of CHAINS.
    """
    columns = CHAINS[name]
    keys = [tuple(int(x) for x in row) for row in words.parts[:, columns]]
    counts = collections.Counter(keys)
    kept = [key for key, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])) if count >= RARE]
    number = {key: k for k, key in enumerate(kept)}
    labels: list = [tuple(words.labels[c][x] for c, x in zip(columns, key)) for key in kept]
    if len(kept) < len(counts):
        labels.append(OTHER)
    return Chain(name, np.array([number.get(key, len(kept)) for key in keys]), tuple(labels))


def layout(words: Words, keep: np.ndarray | None = None, runs: bool = False) -> Layout:
    """The chain inside the lines (module, Layout)."""
    cur, back = [], []
    chosen = np.arange(len(words.line)) if keep is None else np.flatnonzero(keep)
    for _, found in itertools.groupby(chosen, key=lambda at: words.line[at]):
        line = list(found)
        for j in range(1, len(line)):
            row = [line[j - k] if j - k >= 0 else -1 for k in range(1, WINDOW + 1)]
            if runs:
                row = same_stem_back(words, line[j], row)
                if row[0] < 0:
                    continue
            cur.append(line[j])
            back.append(row)
    return laid(words, cur, back, across=False)


def same_stem_back(words: Words, at: int, row: list[int]) -> list[int]:
    out, alive = [], True
    for other in row:
        alive = alive and other >= 0 and words.stem[other] == words.stem[at]
        out.append(other if alive else -1)
    return out


def across_layout(words: Words, rng: np.random.Generator | None = None) -> Layout:
    """The first word of a line after the last words of the line before on the page; rng: the lines dealt (null c)."""
    cur, back = [], []
    lines = [list(found) for _, found in itertools.groupby(range(len(words.line)), key=lambda at: words.line[at])]
    for _, found in itertools.groupby(lines, key=lambda line: words.page[line[0]]):
        page = list(found)
        if rng is not None:
            page = [page[k] for k in rng.permutation(len(page))]
        for above, below in itertools.pairwise(page):
            cur.append(below[0])
            back.append([above[-k] if k <= len(above) else -1 for k in range(1, WINDOW + 1)])
    return laid(words, cur, back, across=True)


def laid(words: Words, cur: list[int], back: list[list[int]], across: bool) -> Layout:
    cur_array = np.array(cur, dtype=np.int64)
    seam = np.full(len(cur), -1) if across else words.before[cur_array]
    return Layout(cur_array, np.array(back, dtype=np.int64).reshape(len(cur), WINDOW), seam)


def compact(keys: np.ndarray) -> np.ndarray:
    return np.unique(keys, return_inverse=True)[1]


def contexts(words: Words, found: Layout, tail: np.ndarray) -> list[np.ndarray]:
    """The nested contexts of the base, each numbered from 0 (module, Base)."""
    stem = compact(words.stem[found.cur])
    placed = compact(stem * 12 + words.place[found.cur])
    seamed = compact(placed * len(words.tails) + np.where(found.seam >= 0, tail[found.seam], 0))
    one_back = found.back[:, 0]
    stems = int(words.stem.max()) + 2
    return [stem, placed, seamed, compact(seamed * stems + np.where(one_back >= 0, words.stem[one_back], stems - 1))]


class Backoff:
    """The counts of the symbols under the nested contexts, per fold, and the probabilities backed off along them."""

    def __init__(self, levels: list[np.ndarray], y: np.ndarray, fold: np.ndarray, size: int) -> None:
        self.levels = levels
        self.y = y
        self.fold = fold
        self.size = size
        self.unigram = np.bincount(fold * size + y, minlength=FOLDS * size).reshape(FOLDS, size).astype(float)
        self.tables = []
        for level in levels:
            width = int(level.max()) + 1
            found = np.bincount((fold * width + level) * size + y, minlength=FOLDS * width * size)
            self.tables.append(found.reshape(FOLDS, width, size).astype(np.float32))
        self.totals = [table.sum(0) for table in self.tables]

    def probabilities(self, rows: np.ndarray, without: int, own: bool) -> np.ndarray:
        """
        [row][symbol] the probability of every symbol for the words `rows`, from the counts outside fold `without`.

        Args:
            rows: The numbers of the words.
            without: The fold whose counts are left out.
            own: The words are counted themselves (they are outside `without`): leave each out of its own counts.
        """
        at = np.arange(len(rows))
        counts = np.tile(self.unigram.sum(0) - self.unigram[without], (len(rows), 1))
        if own:
            counts[at, self.y[rows]] -= 1
        out = (counts + 0.5) / (counts.sum(1, keepdims=True) + 0.5 * self.size)
        for level, table, total in zip(self.levels, self.tables, self.totals):
            counts = (total[level[rows]] - table[without][level[rows]]).astype(float)
            if own:
                counts[at, self.y[rows]] -= 1
            out = (counts + PRIOR * out) / (counts.sum(1, keepdims=True) + PRIOR)
        return out


def scaled(base: np.ndarray, y: np.ndarray, keys: list[np.ndarray], size: int, same_only: bool) -> list[np.ndarray]:
    """
    Tables [key][symbol] fitted on top of the base by iterative scaling (module, Measure).

    Args:
        base: [word][symbol] the probability of the base.
        y: The symbol of every word.
        keys: Per table the key of every word; the first SHARED are those of the base, the others the symbol k
            back (`size` = none).
        size: The number of symbols.
        same_only: A table of a symbol k back may only weigh "the same symbol as k back".

    Returns:
        Per table the log weights, [keys][size].
    """
    words = np.arange(len(y))
    diagonal = np.arange(size)
    widths = [int(key.max()) + 1 if j < SHARED else size + 1 for j, key in enumerate(keys)]
    heads = [
        sparse.csr_matrix((np.ones(len(y)), (key, words)), shape=(width, len(y))) for key, width in zip(keys, widths)
    ]
    seen = [
        np.bincount(key * size + y, minlength=width * size).reshape(width, size) for key, width in zip(keys, widths)
    ]
    out = [np.zeros((width, size)) for width in widths]
    weight = base.copy()
    for _ in range(SWEEPS):
        for j, key in enumerate(keys):
            expected = heads[j] @ (weight / weight.sum(1, keepdims=True))
            step = np.log((seen[j] + SMOOTH) / (expected + SMOOTH))
            if same_only and j >= SHARED:
                kept = np.zeros_like(step)
                kept[diagonal, diagonal] = step[diagonal, diagonal]
                step = kept
            out[j] += step
            weight *= np.exp(step)[key]
    return out


def window_gains(words: Words, chain: Chain, found: Layout, source: np.ndarray | None = None) -> dict[str, float]:
    """
    The held-out bits the adjustments before take off the base (module, Measure).

    Args:
        words: The unit.
        chain: The chain measured.
        found: Which symbols are measured and what stands before each.
        source: A dealing: word i carries the adjustment of word source[i]. None: the text as written.

    Returns:
        `symbols` (how many were measured), `base` (bits per symbol of the base), per model of MODELS its gain in
        bits per symbol, and `beyond 3`.
    """
    sym = chain.sym if source is None else chain.sym[source]
    ending = words.parts[:, 2] if source is None else words.parts[source, 2]
    tail = np.where(words.end_tail[ending] >= 0, words.end_tail[ending], words.stem_tail)
    size = chain.size
    y = sym[found.cur]
    keys = np.where(found.back >= 0, sym[found.back], size)
    fold = words.fold[found.cur]
    seam = np.where(found.seam >= 0, tail[found.seam], 0)
    shared = [words.place[found.cur] * len(words.tails) + seam]
    backoff = Backoff(contexts(words, found, tail), y, fold, size)
    loss = {name: np.zeros(len(y)) for name in ("base", *MODELS)}
    for k in range(FOLDS):
        test, train = np.flatnonzero(fold == k), np.flatnonzero(fold != k)
        if not len(test):
            continue
        base_test = backoff.probabilities(test, k, own=False)
        base_train = backoff.probabilities(train, k, own=True)
        for name, (window, same_only) in {"base": (0, False), **MODELS}.items():
            of_train = [*(key[train] for key in shared), *(keys[train, j] for j in range(window))]
            of_test = [*(key[test] for key in shared), *(keys[test, j] for j in range(window))]
            tables = scaled(base_train, y[train], of_train, size, same_only)
            weight = base_test.copy()
            for key, table in zip(of_test, tables):
                weight *= np.exp(np.vstack([table, np.zeros((1, size))]))[np.minimum(key, len(table))]
            weight /= weight.sum(1, keepdims=True)
            loss[name][test] = -np.log2(weight[np.arange(len(test)), y[test]])
    out = {"symbols": float(len(y)), "base": float(loss["base"].mean()) if len(y) else math.nan}
    for name in MODELS:
        out[name] = float((loss["base"] - loss[name]).mean()) if len(y) else math.nan
    out["beyond 3"] = out["window 3"] - out["same 3"]
    return out


def dealt_source(words: Words, within: str, rng: np.random.Generator, held: bool = False) -> np.ndarray:
    """
    Nulls a, b and s: per word the word whose adjustment it takes, dealt among the words of the same stem within
    the page (`page`) or the line (`line`); held: only among words of the same place and the same seam before.

    Raises:
        ValueError: `within` is neither.
    """
    if within not in ("page", "line"):
        raise ValueError(f"dealt within {within!r}: page or line")

    where = words.page if within == "page" else words.line
    group = where * (int(words.stem.max()) + 1) + words.stem
    if held:
        ending = words.parts[:, 2]
        tail = np.where(words.end_tail[ending] >= 0, words.end_tail[ending], words.stem_tail)
        group = (group * 12 + words.place) * len(words.tails) + np.where(words.before >= 0, tail[words.before], 0)
        group = group * 2 + words.first_line
    out = np.empty(len(group), dtype=np.int64)
    out[np.argsort(group, kind="stable")] = np.lexsort((rng.random(len(group)), group))
    return out


def drawn_source(words: Words, rng: np.random.Generator) -> np.ndarray:
    """Per word a random word of the unit with the same stem (with replacement)."""
    order = np.argsort(words.stem, kind="stable")
    counts = np.bincount(words.stem)
    starts = np.concatenate([[0], np.cumsum(counts)[:-1]])
    return order[starts[words.stem] + (rng.random(len(order)) * counts[words.stem]).astype(np.int64)]


def p_value(value: float, nulls: list[float]) -> float:
    return (1 + sum(found >= value for found in nulls)) / (1 + len(nulls))


def conditional_entropy(given: np.ndarray, sym: np.ndarray) -> float:
    """The plug-in entropy of the symbol given the stem, bits per word."""
    pairs = collections.Counter(zip(given.tolist(), sym.tolist()))
    of_given = collections.Counter(given.tolist())
    return -sum(count * math.log2(count / of_given[key]) for (key, _), count in pairs.items()) / len(sym)


def latin_letters(words: list[str]) -> list[int]:
    """A Latin text as the numbers of its letters in LATIN, spaces dropped (j = i, v w = u)."""
    return [
        LATIN.index(LATIN_FOLD.get(letter, letter))
        for word in words
        for letter in word
        if LATIN_FOLD.get(letter, letter) in LATIN
    ]


def by_frequency(letters: list[int]) -> dict[int, int]:
    """Per letter its rank by frequency in the text, 0 the most frequent."""
    counts = collections.Counter(letters)
    return {
        letter: rank for rank, (letter, _) in enumerate(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])))
    }


def message_digits(letters: list[int]) -> list[int]:
    """A letter = its rank by frequency as DIGITS digits base DIGIT_BASE, first digit first."""
    rank = by_frequency(letters)
    return [rank[letter] // DIGIT_BASE**k % DIGIT_BASE for letter in letters for k in reversed(range(DIGITS))]


def reduced_digits(letters: list[int]) -> list[int]:
    """A letter = its class: the letters by frequency cut into DIGIT_BASE classes of about equal mass."""
    counts = collections.Counter(letters)
    below, group = 0, {}
    for letter, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
        group[letter] = min(DIGIT_BASE - 1, below * DIGIT_BASE // len(letters))
        below += count
    return [group[letter] for letter in letters]


def digit_values(words: Words) -> tuple[np.ndarray, np.ndarray]:
    """
    What a stem writes for a digit (module, Plants, message).

    Returns:
        [stem][digit] the (e, ending) written as e * endings + ending, and [stem] whether the stem carries.
    """
    endings = len(words.labels[2])
    values = words.parts[:, 1] * endings + words.parts[:, 2]
    overall = collections.Counter(values.tolist())
    digit = {
        value: rank % DIGIT_BASE
        for rank, (value, _) in enumerate(sorted(overall.items(), key=lambda pair: (-pair[1], pair[0])))
    }
    of_stem: dict[int, collections.Counter] = {}
    for stem, value in zip(words.stem.tolist(), values.tolist()):
        of_stem.setdefault(stem, collections.Counter())[value] += 1
    table = np.zeros((int(words.stem.max()) + 1, DIGIT_BASE), dtype=np.int64)
    carries = np.zeros(len(table), dtype=bool)
    for stem, counts in of_stem.items():
        ordered = [value for value, _ in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))]
        table[stem] = ordered[0]
        for value in reversed(ordered):
            table[stem, digit[value]] = value
        carries[stem] = len({digit[value] for value in ordered}) >= 2
    return table, carries


def planted(
    words: Words, digits: list[int], rng: np.random.Generator, share: float = 1.0, errors: float = ERRORS
) -> Words:
    """
    The unit with its adjustments rewritten to carry `digits` (module, Plants). No digits: memoryless.

    Raises:
        ValueError: Fewer digits than carrying words.
    """
    parts = words.parts[drawn_source(words, rng)].copy()
    if not digits:
        return words.with_parts(f"memoryless on {words.name}", parts)

    table, carries = digit_values(words)
    endings = len(words.labels[2])
    writes = carries[words.stem] & (rng.random(len(parts)) < share)
    slips = rng.random(len(parts)) < errors
    if writes.sum() > len(digits):
        raise ValueError(f"{int(writes.sum())} carrying words, {len(digits)} digits")

    stream = iter(digits)
    for at in np.flatnonzero(writes):
        digit = next(stream)
        if slips[at]:
            continue
        parts[at, 1], parts[at, 2] = divmod(int(table[words.stem[at], digit]), endings)
    return words.with_parts(f"message on {words.name}", parts)
