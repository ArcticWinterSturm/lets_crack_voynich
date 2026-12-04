"""
When the same run of consecutive STEMS stands at two places on DIFFERENT pages, do the ADJUSTMENTS agree there too?
The runs of stems, the pairs of places, the agreement, the two nulls and the planted texts. Shared by
phrase_runs.py, phrase_show.py and test_phrase_common.py.

Readings  H1  the stem is a carrier, the message sits in the adjustment independently of it: two places of the same
              run of stems agree in their adjustments as often as chance gives.
          H2  a letter is carried by stem and adjustment together (a repeated phrase is a repeated text): the
              adjustments come back with the stems, over the null.
Word      (stem, prefix, e, ending) by stem_common and edit_common (imported, not written again), the first reading
          of a word of box.sources. The stem at level N3 or N4; the adjustment is the same three parts at both.
Run       `length` consecutive words of one line; its key is the stems in order. A run all of whose stems have a
          single adjustment in the unit agrees by definition and is left out (counted beside).
Scopes    of a pair of places of the same run of stems:
            other pages             different pages (the main scope)
            same page other line    shown beside (drift and babble live here)
            same quire other page   different pages of one quire (pages of a quire are not independent)
            other quires            different quires; a page without a quire in the binding is a quire of its own
          Two places in the same line are never a pair.
Measure   over all pairs of places of a scope: `positions` = the share of the positions of the run at which the
          adjustment is the same at both places; `phrases` = the share of the pairs at which it is the same at
          EVERY position. Per component: `whole` (prefix, e, ending together), `prefix`, `e`, `ending`.
Nulls     by the same code, the stems stay where they are:
            a  the adjustments dealt among the words of the same stem within the page (keeps the stems, the mix of
               the page and the counts)
            s  as a, but only among words whose word before in the line has the same stem too (keeps the seam of
               stems); a word alone in its group stays, `movable` says what share of the positions can move
          beside, not in the verdict:
            n  as a, but only among words whose word after in the line has the same stem (the seam on the other side)
            p  as a, but only among words of the same place in the line (first / last / inside / only)
          p = (1 + nulls >= value) / (1 + draws). `positions` is a mean of single positions, so a state held along
          a line (I413) does not lift it over null a; `phrases` it does lift (the null breaks the line), so the
          verdict stands on `positions`.
Plants    on the words, stems and shape of a unit:
            H1 uniform   edit_common.planted `message`: the stems stay, every word draws its adjustment uniformly
                         from what its stem takes
            H1 drawn     the stems stay, every word takes the adjustment of a random word of the unit with its stem
            H1 line state  as H1 drawn, but every line has a wanted word per stem that a word takes with HOLD: a
                         state held along the line (I413) and no repeated text
            H2           a plain text cut into pieces (`chunk`: three letters of the running text, spaces dropped;
                         `word`: a word), a table piece -> word of the unit by rank of frequency (a piece beyond
                         the vocabulary falls on the words the unit has once, in a circle), laid on the lines and
                         pages of the unit: the same piece gives the same stem and the same adjustment
            mix          H2 with half of the words redrawn as in H1 drawn
          ERRORS of the words of H2 and of the mix are redrawn too (a local slip, nothing shifts).
            copied       H1 drawn on the stems of the unit, then a share of the places of the repeated runs of a
                         length takes the words of another place of the same run on another page: a known share
                         of repeated text on the very runs of the unit (the power at its size)
Thinning  a text has more repeated runs than the manuscript: whole runs are dropped at random until the pairs of
          the main scope are at most a budget, so the power is read at the size of the manuscript.
Merged    what the level merges (stem_common); the first reading of a word; `f` / `p` is in the stem.
"""

from __future__ import annotations

import random
import collections
import dataclasses
from dataclasses import dataclass

import numpy as np

import edit_common as edit
import stem_common as stems

LEVELS = ("N4", "N3")
LENGTHS = (2, 3, 4)
COMPONENTS = ("whole", "prefix", "e", "ending")
SCOPES = ("other pages", "same page other line", "same quire other page", "other quires")
MAIN_SCOPE = "other pages"
MEASURES = ("positions", "phrases")
NULLS = ("a", "s")
BESIDE_NULLS = ("n", "p")
ERRORS = 0.05
MIX = 0.5
HOLD = 0.3
CHUNK = 3
PIECES = ("chunk", "word")
LATIN = "abcdefghiklmnopqrstuxyz"
LATIN_FOLD = {"j": "i", "v": "u", "w": "u"}


@dataclass(frozen=True)
class Unit:
    """
    The words of a unit as arrays, one row per word in the order of the text.

    stem = the number of the stem; before / after = the stem of the word before / after in the line (-1 at its
    start / end); place = first / last / inside / only word of the line as a number; adj = [word][component of the
    text] the number of the value; free = the stem has two adjustments or more in the unit.
    """

    name: str
    tokens: tuple[edit.Token, ...]
    stem: np.ndarray
    before: np.ndarray
    after: np.ndarray
    place: np.ndarray
    adj: np.ndarray
    page: np.ndarray
    quire: np.ndarray
    line: np.ndarray
    free: np.ndarray


@dataclass(frozen=True)
class Runs:
    """
    The runs of `length` stems that stand at two places or more: per place its first word, the number of its run,
    and the numbers of (run, quire), (run, page), (run, line). `fixed` = the runs left out because every stem has
    a single adjustment, as (different runs on two pages or more, pairs of places on different pages).
    """

    length: int
    start: np.ndarray
    run: np.ndarray
    in_quire: np.ndarray
    in_page: np.ndarray
    in_line: np.ndarray
    fixed: tuple[int, int]

    def chosen(self, keep: np.ndarray) -> Runs:
        return Runs(
            self.length,
            self.start[keep],
            self.run[keep],
            self.in_quire[keep],
            self.in_page[keep],
            self.in_line[keep],
            self.fixed,
        )


def unit_of(corpus: edit.Corpus, level: str | None, quire_of: dict[str, str]) -> Unit:
    """
    A corpus of edit_common as arrays.

    Args:
        corpus: The text.
        level: The level of the stem (stem_common.LEVELS); None: the stem the token carries (a natural language).
        quire_of: Page -> quire; a page that is not there is a quire of its own.
    """
    tokens = corpus.tokens
    found = [token.stem if level is None else stems.stem(token.units, level) for token in tokens]
    stem = numbered(found)
    width = len(tokens[0].parts)
    adj = np.stack([numbered([token.parts[c] for token in tokens]) for c in range(width)], axis=1)
    line = numbered([token.line for token in tokens])
    whole = compact_columns(adj)
    values = collections.defaultdict(set)
    for s, a in zip(stem.tolist(), whole.tolist()):
        values[s].add(a)
    return Unit(
        name=corpus.name,
        tokens=tokens,
        stem=stem,
        before=np.array([stem[at - 1] if token.place else -1 for at, token in enumerate(tokens)]),
        after=np.array([stem[at + 1] if token.place + 1 < token.length else -1 for at, token in enumerate(tokens)]),
        place=numbered([edit.place_class(token) for token in tokens]),
        adj=adj,
        page=numbered([token.page for token in tokens]),
        quire=numbered([quire_of.get(token.page, f"page {token.page}") for token in tokens]),
        line=line,
        free=np.array([len(values[s]) > 1 for s in stem.tolist()], dtype=bool),
    )


def numbered(found: list) -> np.ndarray:
    number: dict = {}
    return np.array([number.setdefault(key, len(number)) for key in found], dtype=np.int64)


def compact(keys: np.ndarray) -> np.ndarray:
    return np.unique(keys, return_inverse=True)[1].reshape(-1)


def compact_columns(columns: np.ndarray) -> np.ndarray:
    """One number per different row of [row][column]."""
    out = np.zeros(len(columns), dtype=np.int64)
    for c in range(columns.shape[1]):
        column = columns[:, c]
        out = compact(out * (int(column.max()) + 1 if len(column) else 1) + column)
    return out


def pair_count(keys: np.ndarray) -> int:
    """The number of unordered pairs of rows with the same key."""
    counts = np.unique(keys, return_counts=True)[1].astype(np.int64)
    return int((counts * (counts - 1) // 2).sum())


def runs_of(unit: Unit, length: int) -> Runs:
    """The runs of `length` stems of the unit that stand at two places or more and are not fixed (module, Run)."""
    last = len(unit.line) - length + 1
    start = np.flatnonzero(unit.line[: max(last, 0)] == unit.line[length - 1 :])
    span = start[:, None] + np.arange(length)
    run = compact_columns(unit.stem[span])
    free = unit.free[span].any(axis=1)
    all_runs = scoped(length, start, run, unit, (0, 0))
    fixed = all_runs.chosen(~free)
    counted = (repeated_runs(fixed), scope_pairs(fixed)[MAIN_SCOPE])
    twice = np.bincount(run)[run] > 1
    return scoped(length, start[free & twice], run[free & twice], unit, counted)


def scoped(length: int, start: np.ndarray, run: np.ndarray, unit: Unit, fixed: tuple[int, int]) -> Runs:
    return Runs(
        length,
        start,
        run,
        compact_columns(np.stack([run, unit.quire[start]], axis=1)),
        compact_columns(np.stack([run, unit.page[start]], axis=1)),
        compact_columns(np.stack([run, unit.line[start]], axis=1)),
        fixed,
    )


def repeated_runs(runs: Runs) -> int:
    """How many different runs stand on two different pages or more."""
    pairs = np.unique(np.stack([runs.run, runs.in_page], axis=1), axis=0)
    return int((np.bincount(pairs[:, 0]) > 1).sum()) if len(pairs) else 0


def scope_pairs(runs: Runs, same: np.ndarray | None = None) -> dict[str, int]:
    """
    Per scope the number of pairs of places of the same run (module, Scopes).

    Args:
        runs: The places.
        same: A key per place that has to be the same at both places too (an adjustment); None: nothing more.
    """
    extra = np.zeros(len(runs.run), dtype=np.int64) if same is None else same
    width = int(extra.max()) + 1 if len(extra) else 1
    run, quire, page, line = (
        pair_count(key * width + extra) for key in (runs.run, runs.in_quire, runs.in_page, runs.in_line)
    )
    return {
        "other pages": run - page,
        "same page other line": page - line,
        "same quire other page": quire - page,
        "other quires": run - quire,
    }


def agreement(unit: Unit, runs: Runs, source: np.ndarray | None = None) -> np.ndarray:
    """
    The agreement of the adjustments at the pairs of places (module, Measure).

    Args:
        unit: The unit.
        runs: Its runs.
        source: A dealing: word i carries the adjustment of word source[i]. None: the text as written.

    Returns:
        [scope][component][positions, phrases] the shares; nan for a scope with no pair.
    """
    adj = unit.adj if source is None else unit.adj[source]
    span = runs.start[:, None] + np.arange(runs.length)
    pairs = scope_pairs(runs)
    out = np.full((len(SCOPES), len(COMPONENTS), len(MEASURES)), np.nan)
    for c in range(len(COMPONENTS) if adj.shape[1] > 1 else 1):
        value = compact_columns(adj) if c == 0 else adj[:, c - 1]
        at_places = value[span]
        positions = collections.Counter()
        for k in range(runs.length):
            positions.update(scope_pairs(runs, at_places[:, k]))
        phrases = scope_pairs(runs, compact_columns(at_places))
        for s, scope in enumerate(SCOPES):
            if pairs[scope]:
                out[s, c] = (positions[scope] / (runs.length * pairs[scope]), phrases[scope] / pairs[scope])
    return out


def null_groups(unit: Unit, null: str) -> np.ndarray:
    """
    Per word the number of the group a null deals it in (module, Nulls).

    Raises:
        ValueError: A null that is none of a, s, n, p.
    """
    if null not in (*NULLS, *BESIDE_NULLS):
        raise ValueError(f"unknown null {null!r}: one of {', '.join((*NULLS, *BESIDE_NULLS))}")

    held = {"a": None, "s": unit.before, "n": unit.after, "p": unit.place}[null]
    columns = [unit.page, unit.stem] if held is None else [unit.page, unit.stem, held + 1]
    return compact_columns(np.stack(columns, axis=1))


def dealt(group: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Per word the word of its group whose adjustment it takes."""
    out = np.empty(len(group), dtype=np.int64)
    out[np.argsort(group, kind="stable")] = np.lexsort((rng.random(len(group)), group))
    return out


def movable(group: np.ndarray, runs: Runs) -> float:
    """The share of the positions of the places whose word has another word of its group to change with."""
    span = runs.start[:, None] + np.arange(runs.length)
    return float((np.bincount(group)[group][span] > 1).mean()) if len(span) else float("nan")


def thinned(runs: Runs, budget: int, rng: np.random.Generator) -> Runs:
    """Whole runs dropped at random until the pairs of the main scope are at most `budget` (module, Thinning)."""
    numbers = np.unique(runs.run)
    of_run = main_pairs_per_run(runs)[numbers]
    kept, total = [], 0
    for at in rng.permutation(len(numbers)):
        if of_run[at] and total + of_run[at] <= budget:
            kept.append(numbers[at])
            total += int(of_run[at])
    return runs.chosen(np.isin(runs.run, kept))


def main_pairs_per_run(runs: Runs) -> np.ndarray:
    """[number of the run] its pairs of places on different pages."""
    of_run = np.bincount(runs.run).astype(np.int64)
    of_page = np.bincount(runs.in_page).astype(np.int64)
    owner = np.zeros(len(of_page), dtype=np.int64)
    owner[runs.in_page] = runs.run
    inside = np.bincount(owner, weights=of_page * (of_page - 1) // 2, minlength=len(of_run)).astype(np.int64)
    return of_run * (of_run - 1) // 2 - inside


def p_value(value: float, nulls: np.ndarray) -> float:
    return float((1 + (nulls >= value).sum()) / (1 + len(nulls)))


def vocabulary(corpus: edit.Corpus) -> tuple[list[edit.Units], int]:
    """The words of a unit by frequency, the most frequent first, and how many of them it has once."""
    counts = collections.Counter(token.units for token in corpus.tokens)
    ordered = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return [units for units, _ in ordered], sum(count == 1 for count in counts.values())


def pieces_of(words: list[str], kind: str) -> list[str]:
    """
    A plain text as pieces (module, Plants, H2).

    Raises:
        ValueError: A kind that is none of PIECES.
    """
    if kind == "word":
        return list(words)
    if kind != "chunk":
        raise ValueError(f"unknown pieces {kind!r}: one of {', '.join(PIECES)}")

    letters = "".join(
        LATIN_FOLD.get(letter, letter) for word in words for letter in word if LATIN_FOLD.get(letter, letter) in LATIN
    )
    return [letters[at : at + CHUNK] for at in range(0, len(letters) - CHUNK + 1, CHUNK)]


def encoded(name: str, pieces: list[str], shape: edit.Corpus) -> edit.Corpus:
    """
    The pieces written by the table piece -> word of `shape` on its lines and pages (module, Plants, H2).

    Raises:
        ValueError: Fewer pieces than the shape has words.
    """
    if len(pieces) < len(shape.tokens):
        raise ValueError(f"{name}: {len(pieces)} pieces, the shape needs {len(shape.tokens)}")

    used = pieces[: len(shape.tokens)]
    counts = collections.Counter(used)
    rank = {piece: r for r, (piece, _) in enumerate(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])))}
    words, once = vocabulary(shape)
    tail = max(once, 1)
    table = {
        piece: words[r] if r < len(words) else words[len(words) - 1 - (r - len(words)) % tail]
        for piece, r in rank.items()
    }
    return rewritten(name, shape, [table[piece] for piece in used])


def rewritten(name: str, shape: edit.Corpus, words: list[edit.Units]) -> edit.Corpus:
    tokens = [
        edit.token_of(
            units,
            "".join(units),
            slot.page,
            slot.paragraph,
            slot.line,
            slot.place,
            slot.length,
            slot.first_line,
            slot.locus,
        )
        for units, slot in zip(words, shape.tokens)
    ]
    return edit.Corpus(name, edit.COMPONENTS, tuple(tokens))


def redrawn(name: str, corpus: edit.Corpus, pool: edit.Corpus, share: float, rng: random.Random) -> edit.Corpus:
    """`share` of the words written anew as a random word of `pool` with the same stem N4 (the stem stays)."""
    of_stem: dict[edit.Units, list[edit.Units]] = collections.defaultdict(list)
    for token in pool.tokens:
        of_stem[token.stem].append(token.units)
    words = [rng.choice(of_stem[token.stem]) if rng.random() < share else token.units for token in corpus.tokens]
    return rewritten(name, corpus, words)


def line_state(
    name: str, corpus: edit.Corpus, pool: edit.Corpus, rng: random.Random, hold: float = HOLD
) -> edit.Corpus:
    """Every line wants one word of `pool` per stem N4; a word is that word with `hold`, else a random one of its stem."""
    of_stem: dict[edit.Units, list[edit.Units]] = collections.defaultdict(list)
    for token in pool.tokens:
        of_stem[token.stem].append(token.units)
    words: list[edit.Units] = []
    wanted: dict[edit.Units, edit.Units] = {}
    line = None
    for token in corpus.tokens:
        if token.line != line:
            wanted, line = {}, token.line
        wish = wanted.setdefault(token.stem, rng.choice(of_stem[token.stem]))
        words.append(wish if rng.random() < hold else rng.choice(of_stem[token.stem]))
    return rewritten(name, corpus, words)


def copied(name: str, corpus: edit.Corpus, unit: Unit, runs: Runs, share: float, rng: random.Random) -> edit.Corpus:
    """`share` of the places of `runs` written as another place of the same run on another page (module, copied)."""
    words = [token.units for token in corpus.tokens]
    places = collections.defaultdict(list)
    for start, run in zip(runs.start.tolist(), runs.run.tolist()):
        places[run].append(start)
    for start, run in zip(runs.start.tolist(), runs.run.tolist()):
        others = [other for other in places[run] if unit.page[other] != unit.page[start]]
        if not others or rng.random() >= share:
            continue
        other = rng.choice(others)
        words[start : start + runs.length] = words[other : other + runs.length]
    return rewritten(name, corpus, words)


def repeat_counts(unit: Unit, length: int) -> dict[str, int]:
    """How much a unit repeats its runs of stems: the counts of phrase_runs.py, part counts (fixed runs apart)."""
    runs = runs_of(unit, length)
    pairs = scope_pairs(runs)
    last = len(unit.line) - length + 1
    return {
        "places": int((unit.line[: max(last, 0)] == unit.line[length - 1 :]).sum()),
        "runs on two pages": repeated_runs(runs),
        **{f"pairs {scope}": pairs[scope] for scope in SCOPES},
        "fixed runs on two pages": runs.fixed[0],
        "fixed pairs other pages": runs.fixed[1],
    }


def longest_repeats(unit: Unit, top: int) -> list[tuple[int, list[int]]]:
    """
    The longest runs of stems that stand in two different lines or more, the longest first; a run inside a place
    of a longer one already taken is left out.

    Returns:
        Per run its length and the first word of each of its places.
    """
    longest = int(np.bincount(unit.line).max())
    taken: set[int] = set()
    out: list[tuple[int, list[int]]] = []
    for length in range(longest, 1, -1):
        last = len(unit.line) - length + 1
        start = np.flatnonzero(unit.line[: max(last, 0)] == unit.line[length - 1 :])
        if not len(start):
            continue
        run = compact_columns(unit.stem[start[:, None] + np.arange(length)])
        for number in np.flatnonzero(np.bincount(run) > 1):
            places = [int(at) for at in start[run == number]]
            if len({int(unit.line[at]) for at in places}) < 2 or all(at in taken for at in places):
                continue
            out.append((length, places))
            taken.update(word for at in places for word in range(at, at + length))
            if len(out) == top:
                return out
    return out


def dealt_stems(unit: Unit, rng: np.random.Generator) -> Unit:
    """The unit with its words dealt over the whole text (the lines keep their lengths): chance repeats of runs."""
    order = rng.permutation(len(unit.stem))
    line_start = np.concatenate([[True], unit.line[1:] != unit.line[:-1]])
    line_end = np.concatenate([line_start[1:], [True]])
    stem = unit.stem[order]
    before = np.where(line_start, -1, np.concatenate([[-1], stem[:-1]]))
    after = np.where(line_end, -1, np.concatenate([stem[1:], [-1]]))
    return dataclasses.replace(unit, stem=stem, before=before, after=after, adj=unit.adj[order], free=unit.free[order])
