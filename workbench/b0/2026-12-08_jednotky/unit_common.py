"""
Readers of two hypotheses of an outside reader (not theses of RemoteFox): family U, "a word carries two to four
letters of one alphabet of seventeen, one per UNIT of the word, the plain text is the stream of units across the
words"; family K, "the letter is not in the word but in the STEP of its anchor on the row of ring 2 of f57v from the
word before". The texts, the ways to cut a word into units, the keys, the readers, the nulls, the planted texts.
Shared by unit_run.py, unit_show.py and the tests.

Word      the first reading of box.sources (`ch`, `sh` signs of the wheel, a bench with a tall sign one unit).
Text      "hand 2" f75r .. f80v and "hand 3" f103r .. f108v (12 or 6 pages; the 1st, 3rd, ... page learning, the
          2nd, 4th, ... held out), "f57r+f88v>f66r" (learning f57r and f88v, held out f66r) and "f66r>f57r+f88v".
Clean     what is taken out of a stretch before it is read (family K; a plant is written on the cleaned shape):
            ljoint   a word cut after a unit ending in `l` where the next sign does not follow `l` inside an item
                     of the wheel (I374: such a word is two words written without a space; `olchedy` = `ol` `chedy`)
            nofirst  the first line of every paragraph out (I396: a setting, not text)
            nobench  the words with a bench (`cth ckh cph cfh`) out: with a step over two words the two beats
                     change places after every such word
Split     family U, how a word is cut into units; every unit has a POSITION 0 / 1 / 2:
            canon    the units of the canon as they are; first / inner / last (a word of one unit: first)
            slots    prefix | head | run of `e` and ending (box.battery.edit_digits.split_prefix, split_ending);
                     an empty slot carries nothing; the position is the slot
            fewest   the fewest pieces, each a run of signs inside one item of rings 1, 3, 4 of f57v (the rule of
                     box.wheel.windows.fewest; a sign in no item is a piece by itself); first / inner / last
            greedy   the same pieces taken from the left, always the longest
            pairs    the units of the canon two at a time from the left, an odd last one alone
Maps      one       one map unit -> letter for every position
          position  a map of its own per position (three maps into the same alphabet; a group each)
Key       text      one key for the stretch (box.battery.many_to_one_groups.staged_search)
          page      a key of its own per page, searched on its 1st, 3rd, ... line, its 2nd, 4th, ... line read
                    (the outside reader's own probe: a key per page)
          shift     letter = alphabet[(place(unit) + s(section)) mod 17]: an additive key (box.battery.additive_key)
                    over the units with one searched s per section (grain: page or paragraph); two starts, the
                    better by the score of the learning part: annealed from a hot start (direct), and fitted to
                    free letters of the classes (fitted_from_free); s of a held-out section is found from the section itself with the key frozen
                    (box.battery.section_key.settled), as a reader who was not told the setting would
          modes     M maps (2 or 3), a section is written by one: seeded section by section (the largest section
                    left gives a map, the sections that read best under it take it), then the maps and the modes in
                    turns; the mode of a held-out section by section_key.settled
Family K  the anchor of the stem N4 on the row (box.battery.stem_runs: tall / first / last, on the stem without the
          `y` that stands for its ending). L_i = alphabet[(pos(w_i) - pos(w_(i-lag))) mod 17], lag 1 or 2.
            bare    a stem with no sign of the row: `own` = a searched place per first sign of such stems (`ch`,
                    `sh`, a sign of the family of `a`, a bench), `break` = the word carries nothing and breaks
            lines   whether a step runs over the end of a line (never over the end of a page)
            edit    + a searched shift per edit (box.battery.edit_digits.edit) of word i
            text    the stretch cleaned before anything is read (Clean)
            bench   `reset` = a word with a bench carries nothing and breaks the chain (the beat starts anew)
          An additive key over rows [param of word i, sixteen times the param of word i - lag, edit]: sixteen times
          a place is minus that place mod 17, so the place of a bare stem is ONE number on both sides of the step.
          With nothing to search (bare break, no edit) the reader has no key and reads every page.
Battery   the read letters as decrypt.Reading (a section per page, a unit a word of one place, an unread unit a
          slip), decrypt.solve(shifts=False), decrypt.segment (spoj_common.judged): C, E.
Nulls     each through the same reader, searched anew:
            line      the inner words of every line in a new order
            adjust    the words dealt among the places of the words with the same stem N4 within the page
            slots     U: within the page, for every place of a unit in its word apart (the slot, else the index
                      from the start), the units at that place dealt in a new random order among the words that
                      have one there (every place keeps its stock, gone is which units stand in one word)
            sections  U shift / modes: box.control.section_nulls.turned
            items     U fewest / greedy: the signs of the items of rings 1, 3, 4 dealt among the items, every item
                      keeps its length (box.wheel.dealt_items `matched` moves whole items and leaves the pieces of
                      a word as they are, so it is no null here)
            r2_order  K: the seventeen places of the row in a random order
Plant     Latin written by the rule of an axis on the shape of a stretch (its pages, lines, sections) with the
          stretch's OWN words where they can write it, no filler, no slips. U: a key of the axis' kind (letters dealt
          to the units so that every map comes near the language's letter shares and can write every letter); every
          word is written with as many units as it has in the manuscript, its n units carry the next n letters; a
          word of the stretch that spells them is taken, else the word is put together unit by unit (planted_units).
          The plant of a view goes to the gate only when its units per word, its number of word types and the
          entropy of its units are within PROFILE_REACH of the manuscript's (profile_fits).
          (Until 8 Dec 2026 18:40 the writer took only words of the stretch, the longest that spelled the next
          letters: most long words spell no Latin, the plant fell to short words (1.5 units per word against 4.0
          under `canon`) and skipped a tenth of the letters. Those rows are kept beside as plant_own_words.jsonl.)
          K: a random order of the alphabet,
          places of the bare stems and shifts of the edits (the best of KEY_TRIES by the letters a dry run skips);
          a word is drawn among those whose anchor makes the step. A letter no word can write is skipped.
Merged    what the split says; `p` and `f` one place of the row (stem_runs).
"""

from __future__ import annotations

import functools
import collections
from dataclasses import field
from dataclasses import dataclass
from collections.abc import Hashable

import numpy as np

import pair_common as pair
import spoj_text
import anchor_common as anchor
from box import sources
from box.wheel import windows
from box.battery import stem_runs
from box.battery import edit_digits
from box.battery import many_to_one
from box.battery import section_key
from box.battery import additive_key
from box.battery import many_to_one_groups
from box.control import streams
from box.control import line_nulls
from box.control import dealt_values
from box.control import section_nulls
from box.plaintext import folded17

SEED = 20261208
DRAWS = 20
LETTERS = folded17.SIZE
PLACES = stem_runs.PLACES
ZERO_PARAM = PLACES
MINUS = LETTERS - 1
UNITS = {
    "hand 2": spoj_text.UNITS["hand 2"],
    "hand 3": spoj_text.UNITS["hand 3"],
    "f57r+f88v>f66r": ("f57r", "f88v", "f66r"),
    "f66r>f57r+f88v": ("f66r", "f57r", "f88v"),
}
HELD = {"f57r+f88v>f66r": ("f66r",), "f66r>f57r+f88v": ("f57r", "f88v")}
SPLITS = ("canon", "slots", "fewest", "greedy", "pairs")
ITEM_RINGS = (1, 3, 4)
BUDGET = many_to_one.Budget(restarts=8, heats=300, moves=40, hot=300.0, cold=0.1, kicks=4, kick=3, sweeps=30)
STAGED = many_to_one_groups.Staged(top=80, warm=10.0, heats=100, runs=2)
DIRECT = many_to_one.Budget(restarts=4, heats=150, moves=40, hot=300.0, cold=0.1, kicks=4, kick=3, sweeps=30)
DIRECT_EDIT = many_to_one.Budget(restarts=8, heats=300, moves=40, hot=300.0, cold=0.1, kicks=4, kick=3, sweeps=30)
CLEAN = ("ljoint", "nofirst", "nobench")
BENCHES = {"cth": "t", "ckh": "k", "cph": "p", "cfh": "f"}
ROUNDS = 3
FITS = 10000
COMPOSE_TRIES = 40
PROFILE_KEYS = ("units_per_word", "word_classes", "unit_bits")
PROFILE_REACH = 0.1
SHAPE_KEYS = ("units_per_word",)
MOST_SKIPPED = 0.01
MOST_BROKEN = 0.05
KEY_TRIES = 20
DRY_LETTERS = 2000


@dataclass(frozen=True)
class Axis:
    """A reader (module): family U (split, maps, key, grain, modes) or K (rule, lag, lines, bare, edit)."""

    family: str
    split: str = ""
    maps: str = ""
    key: str = ""
    grain: str = ""
    modes: int = 0
    rule: str = ""
    lag: int = 1
    lines: bool = True
    bare: str = ""
    edit: bool = False
    text: str = ""
    bench: str = ""

    def __str__(self) -> str:
        if self.family == "U":
            words = ["U", self.split, f"maps {self.maps}", f"key {self.key}"]
            words += [f"per {self.grain}"] * bool(self.grain) + [f"M {self.modes}"] * bool(self.modes)
            return " ".join(words)
        words = ["K", self.rule, f"lag {self.lag}", "over lines" if self.lines else "within lines", f"bare {self.bare}"]
        words += (
            ["edit"] * self.edit + [f"text {self.text}"] * bool(self.text) + [f"bench {self.bench}"] * bool(self.bench)
        )
        return " ".join(words)

    @property
    def keyless(self) -> bool:
        return self.family == "K" and self.bare == "break" and not self.edit


@dataclass(frozen=True)
class Cut:
    """A text with every word cut into units: per word its units as (position, label)."""

    text: pair.Text
    pieces: tuple[tuple[tuple[int, Hashable], ...], ...]


@dataclass(frozen=True)
class Read:
    """
    What a reader gives: per section of the battery (a page) the read letters in reading order (-1 unread), the
    share unread, the reader's own order, the score of the learning part, and per unit (U) or word (K) of the whole
    text its letter.
    """

    letters: tuple[np.ndarray, ...]
    unread: float
    order: float
    learned: float
    learned_letters: int
    every: np.ndarray
    settings: np.ndarray = field(default_factory=lambda: np.zeros(0, dtype=np.int64))


@dataclass(frozen=True)
class Plant:
    """A planted text, per unit (U) or word (K) the letter written there (-1 none), and how it was written."""

    text: pair.Text
    truth: np.ndarray
    skipped: float
    settings: np.ndarray
    how: dict[str, float] = field(default_factory=dict)


def manuscript(unit: str, pages: int | None = None, clean: str = "") -> pair.Text:
    """
    The first `pages` pages of a unit (UNITS) from box.sources, the first reading of every word; `clean` names what
    is taken out before anything is read (module, Clean): ljoint, nofirst, nobench, in any set.

    Raises:
        ValueError: An unknown word in `clean`.
    """
    wanted = set(clean.split())
    if wanted - set(CLEAN):
        raise ValueError(f"unknown clean {clean!r}: words of {', '.join(CLEAN)}")

    names = UNITS[unit][:pages]
    units, written, loci, page_of, paragraph_of, line_of = [], [], [], [], [], []
    paragraph = line = 0
    for number, name in enumerate(names):
        for lines in sources.page(name)[0].paragraphs:
            for at, words in enumerate(lines):
                for word in words if at or "nofirst" not in wanted else ():
                    found = tuple(word.readings()[0])
                    for piece in cut_after_l(found) if "ljoint" in wanted else [found]:
                        if not piece or ("nobench" in wanted and set(piece) & set(BENCHES)):
                            continue

                        units.append(piece)
                        written.append(word.written if piece == found else "".join(piece))
                        loci.append(word.locus)
                        page_of.append(number)
                        paragraph_of.append(paragraph)
                        line_of.append(line)
                line += 1
            paragraph += 1
    return pair.Text(
        f"{unit} {len(names)} pages{' ' + clean if clean else ''}", names, tuple(units), tuple(written), tuple(loci),
        np.array(page_of), np.array(paragraph_of), np.array(line_of),
    )  # fmt: skip


@functools.cache
def joined_after_l() -> frozenset[str]:
    """The signs that follow `l` inside an item of the wheel (rings 1 to 4)."""
    return frozenset(run[1] for run in windows.inside_runs((1, 2, 3, 4)) if len(run) == 2 and run[0] == "l")


def cut_after_l(word: edit_digits.Units) -> list[edit_digits.Units]:
    """
    A word cut after every unit that ends in `l` (`l`, `al`) when the sign after it does not follow `l` inside an
    item of the wheel: the rule `ljoint` of workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py (I374), written
    over box.wheel.windows so that a pool job can import it; a test holds it to the original.
    """
    pieces, piece = [], []
    for unit, after in zip(word, [*word[1:], None]):
        piece.append(unit)
        if after is None or not unit.endswith("l"):
            continue

        first = BENCHES.get(after, "a" if after in pair.A_FAMILY else after)
        if first not in joined_after_l():
            pieces.append(tuple(piece))
            piece = []
    return [*pieces, tuple(piece)]


def held_pages(text: pair.Text) -> np.ndarray:
    """Per page of a text whether it is held out (module, Text)."""
    unit = next((unit for unit in HELD if unit in text.name), "")
    if unit:
        return np.array([name in HELD[unit] for name in text.pages], dtype=bool)
    return np.arange(len(text.pages)) % 2 == 1


def learning_words(text: pair.Text, by_lines: bool) -> np.ndarray:
    """Per word whether the key is searched on it: its page is a learning page, or (by_lines) its line of the page is the 1st, 3rd, ..."""
    if not by_lines:
        return ~held_pages(text)[text.page]

    first = np.array([text.line[text.page == number].min() for number in range(len(text.pages))])
    return (text.line - first[text.page]) % 2 == 0


@functools.cache
def wheel_runs() -> frozenset[tuple[str, ...]]:
    return windows.inside_runs(ITEM_RINGS)


def item_signs() -> list[tuple[str, ...]]:
    return [item for ring in ITEM_RINGS for item in windows.ring_items(ring)]


def runs_inside(items: list[tuple[str, ...]]) -> frozenset[tuple[str, ...]]:
    return frozenset(
        item[start:end] for item in items for start in range(len(item)) for end in range(start + 1, len(item) + 1)
    )


def dealt_items(rng: np.random.Generator) -> frozenset[tuple[str, ...]]:
    """The runs inside the items of rings 1, 3, 4 after their signs are dealt among the items (the null `items`)."""
    items = item_signs()
    signs = [sign for item in items for sign in item]
    order = rng.permutation(len(signs))
    cuts = np.cumsum([len(item) for item in items])[:-1]
    return runs_inside([tuple(signs[at] for at in piece) for piece in np.split(order, cuts)])


def fewest(word: edit_digits.Units, known: frozenset[tuple[str, ...]]) -> tuple[edit_digits.Units, ...]:
    """The rule of box.wheel.windows.fewest over a given set of runs (a test holds it to the original)."""
    best: list[tuple[int, int, tuple[edit_digits.Units, ...]] | None] = [None] * (len(word) + 1)
    best[0] = (0, 0, ())
    for end in range(1, len(word) + 1):
        for start in range(end):
            before = best[start]
            piece = word[start:end]
            if before is None or (len(piece) > 1 and piece not in known):
                continue

            found = (before[0] + 1, before[1] - len(piece) ** 2, (*before[2], piece))
            if best[end] is None or found[:2] < best[end][:2]:
                best[end] = found
    return best[len(word)][2]


def greedy(word: edit_digits.Units, known: frozenset[tuple[str, ...]]) -> tuple[edit_digits.Units, ...]:
    out, at = [], 0
    while at < len(word):
        size = max((size for size in range(2, len(word) - at + 1) if word[at : at + size] in known), default=1)
        out.append(word[at : at + size])
        at += size
    return tuple(out)


def pieces_of(
    word: edit_digits.Units, split: str, known: frozenset[tuple[str, ...]] | None = None
) -> tuple[tuple[int, Hashable], ...]:
    """
    A word as its units with their positions (module, Split).

    Raises:
        ValueError: An unknown split.
    """
    if split == "slots":
        prefix, rest = edit_digits.split_prefix(word)
        head, tail = edit_digits.split_ending(rest)
        return tuple((slot, piece) for slot, piece in enumerate((prefix, head, tail)) if piece)
    if split == "canon":
        found: tuple[Hashable, ...] = word
    elif split == "pairs":
        found = tuple(word[at : at + 2] for at in range(0, len(word), 2))
    elif split in ("fewest", "greedy"):
        found = (fewest if split == "fewest" else greedy)(word, wheel_runs() if known is None else known)
    else:
        raise ValueError(f"unknown split {split!r}: one of {', '.join(SPLITS)}")

    return positioned(found)


def cut(text: pair.Text, split: str, known: frozenset[tuple[str, ...]] | None = None) -> Cut:
    table = {word: pieces_of(word, split, known) for word in set(text.units)}
    return Cut(text, tuple(table[word] for word in text.units))


@dataclass(frozen=True)
class Flat:
    """The units of a cut text in reading order: per unit its word, its symbol label (group, label) and its group."""

    word: np.ndarray
    label: tuple[Hashable, ...]
    group: np.ndarray

    def of_words(self, values: np.ndarray) -> np.ndarray:
        return values[self.word]


def flat(found: Cut, maps: str) -> Flat:
    word = np.array([at for at, pieces in enumerate(found.pieces) for _ in pieces], dtype=np.int64)
    position = np.array([place for pieces in found.pieces for place, _ in pieces], dtype=np.int64)
    group = position if maps == "position" else np.zeros(len(position), dtype=np.int64)
    label = tuple(
        (int(mine), piece) for mine, (_, piece) in zip(group, (unit for pieces in found.pieces for unit in pieces))
    )
    return Flat(word, label, group)


def stretches(mask: np.ndarray, breaks: np.ndarray) -> list[np.ndarray]:
    """The indices where `mask` holds, in runs of neighbours not parted by a change of `breaks`."""
    at = np.flatnonzero(mask)
    if not len(at):
        return []
    cuts = np.flatnonzero((np.diff(at) != 1) | (np.diff(breaks[at]) != 0)) + 1
    return np.split(at, cuts)


def chains_of(symbols: np.ndarray, mask: np.ndarray, breaks: np.ndarray) -> list[np.ndarray]:
    """The chains of a search: the symbols (or rows) under `mask`, cut at `breaks` and at a symbol not seen (-1)."""
    return [run for at in stretches(mask, breaks) for run in pair.runs_of(symbols[at])]


def sections_of(text: pair.Text, grain: str) -> np.ndarray:
    """Per word the number of its section (a page or a paragraph), from 0 in reading order."""
    return dealt_values.numbered((text.page if grain == "page" else text.paragraph).tolist())


def read(
    found: Cut | pair.Text, axis: Axis, model: folded17.Model, rng: np.random.Generator, order: np.ndarray | None = None
) -> Read:
    """
    The key of an axis searched on the learning part, the held-out part read with it (module).

    Args:
        found: A cut text (family U) or a text (family K).
        order: K: the place every place of the row is taken for (the null r2_order).
    """
    if axis.family == "K":
        return read_step(found, axis, model, rng, order)
    if axis.key in ("text", "page"):
        return read_free(found, axis, model, rng)
    if axis.key == "shift":
        return read_shift(found, axis, model, rng)
    return read_modes(found, axis, model, rng)


def finished(
    text: pair.Text, of_unit: np.ndarray, every: np.ndarray, held: np.ndarray, learned: float, letters: int,
    model: folded17.Model, settings: np.ndarray | None = None,
) -> Read:  # fmt: skip
    """The read letters of the held-out units laid out per page for the battery."""
    pages = tuple(every[held & (text.page[of_unit] == number)] for number in range(len(text.pages)))
    pages = tuple(page for page in pages if len(page))
    count = sum(len(page) for page in pages)
    unread = sum(int((page < 0).sum()) for page in pages) / max(1, count)
    return Read(
        pages, unread, anchor.order_of(list(pages), model), learned / max(1, letters), letters, every,
        np.zeros(0, dtype=np.int64) if settings is None else settings,
    )  # fmt: skip


def read_free(found: Cut, axis: Axis, model: folded17.Model, rng: np.random.Generator) -> Read:
    """Keys `text` and `page`: free many-to-one maps of the units, one search for the stretch or one per page."""
    text, units = found.text, flat(found, axis.maps)
    by_page = axis.key == "page"
    learn = units.of_words(learning_words(text, by_page))
    page, line = units.of_words(text.page), units.of_words(text.line)
    every = np.full(len(units.word), -1, dtype=np.int64)
    learned, letters = 0.0, 0
    for scope in [page == number for number in range(len(text.pages))] if by_page else [np.ones(len(page), dtype=bool)]:
        labels = tuple(label if mine else None for label, mine in zip(units.label, scope))
        symbols, size = pair.numbered_seen(labels, learn & scope)
        if not size:
            continue

        groups = np.zeros(size, dtype=np.int64)
        groups[symbols[symbols >= 0]] = units.group[symbols >= 0]
        chains = chains_of(symbols, learn & scope, line if by_page else page)
        got = many_to_one_groups.staged_search(chains, size, groups, model, BUDGET, rng, STAGED)
        every = np.where(symbols >= 0, got.key[np.where(symbols >= 0, symbols, 0)], every)
        learned, letters = learned + got.score, letters + got.letters
    return finished(text, units.word, every, ~learn, learned, letters, model)


def direct(
    stream: additive_key.Stream, model: folded17.Model, rng: np.random.Generator, budget: many_to_one.Budget = DIRECT
) -> additive_key.Found:
    """
    An additive key annealed from a hot start, no stage of free letters; the best of the restarts of the budget
    (DIRECT; DIRECT_EDIT for a step with a shift per edit, whose planted key the smaller budget does not find).
    """
    if not stream.letters:
        return additive_key.Found(stream.random_key(rng), 0.0, 0)

    heats = np.geomspace(budget.hot, budget.cold, budget.heats)
    none = np.zeros(0)
    best, most = None, -np.inf
    for _ in range(budget.restarts):
        key = stream.climb(stream.random_key(rng), model, rng, heats, budget.moves, budget.sweeps)
        value = stream.score(key, model)
        for _ in range(budget.kicks):
            theta = key.theta.copy()
            where = rng.choice(stream.n_params, size=min(budget.kick, stream.n_params), replace=False)
            theta[where] = stream.random_values(where, rng)
            kicked = stream.climb(additive_key.Key(theta, key.sigma), model, rng, none, 0, budget.sweeps)
            got = stream.score(kicked, model)
            if got > value:
                key, value = kicked, got
        if value > most:
            best, most = key, value
    return additive_key.Found(best, float(most), stream.letters)


def fitted_from_free(
    stream: additive_key.Stream, model: folded17.Model, rng: np.random.Generator
) -> additive_key.Found:
    """
    An additive key by way of free letters: every class of the stream (a distinct row) gets a letter by the staged
    search, the additive key is fitted to those letters (additive_key.fitted) and polished (section_key.polished).
    Finds a planted shift per page where the annealing of direct() does not (a page has text enough for letters of
    its own), and nothing where a section is a paragraph.
    """
    if not stream.letters:
        return additive_key.Found(stream.random_key(rng), 0.0, 0)

    pad = stream.n_classes
    chains = [chain[chain != pad] for chain in np.split(stream.stream, np.flatnonzero(stream.stream == pad)[::2])]
    wanted = many_to_one_groups.staged_search(
        chains, pad, np.zeros(pad, dtype=np.int64), model, BUDGET, rng, STAGED
    ).key
    found = [
        section_key.polished(stream, start, model, DIRECT, rng)
        for start in additive_key.fitted(stream, wanted, rng, FITS, 1)
    ]
    return max(found, key=lambda got: got.score)


def settled_held(
    options: np.ndarray, section: np.ndarray, held: np.ndarray, breaks: np.ndarray, model: folded17.Model
) -> dict[int, int]:
    """
    Per held-out section the setting it reads best under with the key frozen.

    Args:
        options: (settings, units) the letter of every unit under every setting, -1 unread.
        section: Per unit its section.
    """
    runs = stretches(held, breaks)
    names = sorted(set(section[held].tolist()))
    number = {name: at for at, name in enumerate(names)}
    if not names:
        return {}

    chains = [options[:, at] for at in runs]
    groups = [np.array([number[int(name)] for name in section[at]], dtype=np.int64) for at in runs]
    chosen = section_key.settled(chains, groups, len(names), model)
    return {name: int(chosen[number[name]]) for name in names}


def read_shift(found: Cut, axis: Axis, model: folded17.Model, rng: np.random.Generator) -> Read:
    """Key `shift`: an additive key over the units with a searched shift per section (module, Key)."""
    text, units = found.text, flat(found, axis.maps)
    learn = units.of_words(learning_words(text, False))
    page = units.of_words(text.page)
    section = units.of_words(sections_of(text, axis.grain))
    symbols, size = pair.numbered_seen(units.label, learn)
    names = sorted(set(section[learn].tolist()))
    number = {name: at for at, name in enumerate(names)}
    shift_param = np.array([size + number.get(int(name), 0) for name in section], dtype=np.int64)
    rows = np.column_stack([symbols, np.where(symbols >= 0, shift_param, -1)])
    fixed = np.full(size + len(names), -1, dtype=np.int64)
    fixed[size] = 0
    spans = np.full(len(fixed), additive_key.FREE, dtype=np.int64)
    stream = additive_key.Stream(chains_of(rows, learn, page), spans, fixed)
    got = max(direct(stream, model, rng), fitted_from_free(stream, model, rng), key=lambda found: found.score)
    theta, sigma = got.key.theta, got.key.sigma

    place = np.where(symbols >= 0, theta[np.where(symbols >= 0, symbols, 0)], -1)
    options = np.stack([np.where(place >= 0, sigma[(place + turn) % LETTERS], -1) for turn in range(LETTERS)])
    setting = {name: int(theta[size + at]) for name, at in number.items()}
    setting |= settled_held(options, section, ~learn, page, model)
    turns = np.array([setting[int(name)] for name in section], dtype=np.int64)
    every = options[turns, np.arange(len(turns))]
    count = int(section.max()) + 1 if len(section) else 0
    return finished(
        text, units.word, every, ~learn, got.score, got.letters, model,
        np.array([setting.get(name, -1) for name in range(count)], dtype=np.int64),
    )  # fmt: skip


def read_modes(found: Cut, axis: Axis, model: folded17.Model, rng: np.random.Generator) -> Read:
    """Key `modes`: M free maps, a section written by one (module, Key)."""
    text, units = found.text, flat(found, axis.maps)
    learn = units.of_words(learning_words(text, False))
    page = units.of_words(text.page)
    section = units.of_words(sections_of(text, axis.grain))
    symbols, size = pair.numbered_seen(units.label, learn)
    group_of = np.zeros(size, dtype=np.int64)
    group_of[symbols[symbols >= 0]] = units.group[symbols >= 0]
    per_mode = int(group_of.max(initial=0)) + 1
    groups = np.concatenate([group_of + mode * per_mode for mode in range(axis.modes)])
    names = sorted(set(section[learn].tolist()))
    sizes = {name: int((learn & (section == name) & (symbols >= 0)).sum()) for name in names}

    def options_of(key: np.ndarray) -> np.ndarray:
        safe = np.where(symbols >= 0, symbols, 0)
        return np.stack([np.where(symbols >= 0, key[mode * size + safe], -1) for mode in range(axis.modes)])

    def bits_of(letters: np.ndarray, at: np.ndarray) -> float:
        return sum(section_key.language_bits(letters[run], model) for run in stretches(at, page)) / max(
            1, int(at.sum())
        )

    mode_of: dict[int, int] = {}
    key = rng.integers(0, LETTERS, axis.modes * size)
    left = list(names)
    for mode in range(axis.modes):
        if not left:
            break
        seed = max(left, key=lambda name: sizes[name])
        mine = learn & (section == seed)
        got = many_to_one_groups.staged_search(
            chains_of(symbols, mine, page), size, group_of, model, BUDGET, rng, STAGED
        )
        key[mode * size : (mode + 1) * size] = got.key
        if mode == axis.modes - 1:
            mode_of |= {name: mode for name in left}
            break

        letters = options_of(key)[mode]
        ranked = sorted(left, key=lambda name: -bits_of(letters, learn & (section == name)))
        wanted = sum(sizes[name] for name in left) / (axis.modes - mode)
        taken, total = [], 0
        for name in ranked:
            if taken and total >= wanted:
                break
            taken.append(name)
            total += sizes[name]
        mode_of |= {name: mode for name in taken}
        left = [name for name in left if name not in taken]

    number = {name: at for at, name in enumerate(names)}
    heats = np.geomspace(STAGED.warm, BUDGET.cold, STAGED.heats)
    stream, score = None, 0.0
    for _ in range(ROUNDS):
        modes = np.array([mode_of.get(int(name), 0) for name in section], dtype=np.int64)
        moded = np.where(symbols >= 0, modes * size + symbols, -1)
        stream = many_to_one_groups.Stream(chains_of(moded, learn, page), axis.modes * size, groups)
        key = stream.climb(key, model, rng, heats, BUDGET.moves, BUDGET.sweeps)
        score = stream.score(key, model)
        runs = stretches(learn, page)
        chosen = section_key.settled(
            [options_of(key)[:, at] for at in runs],
            [np.array([number[int(name)] for name in section[at]], dtype=np.int64) for at in runs],
            len(names), model, start=np.array([mode_of[name] for name in names], dtype=np.int64),
        )  # fmt: skip
        again = {name: int(chosen[number[name]]) for name in names}
        if again == mode_of:
            break
        mode_of = again

    options = options_of(key)
    setting = mode_of | settled_held(options, section, ~learn, page, model)
    modes = np.array([setting[int(name)] for name in section], dtype=np.int64)
    every = options[modes, np.arange(len(modes))]
    count = int(section.max()) + 1 if len(section) else 0
    return finished(
        text, units.word, every, ~learn, score, 0 if stream is None else int(stream.letters), model,
        np.array([setting.get(name, -1) for name in range(count)], dtype=np.int64),
    )  # fmt: skip


@dataclass(frozen=True)
class Steps:
    """
    Family K, a text as rows of an additive key: per word the row of its step (all -1: no step is read there), the
    number of parameters, per parameter its given value (-1 searched), and per word the parameter of its own place.
    """

    rows: np.ndarray
    fixed: np.ndarray
    own: np.ndarray
    edit: np.ndarray


def bare_sign(stem: edit_digits.Units) -> str:
    return pair.anchor_head(stem)[0]


def steps_of(text: pair.Text, axis: Axis, seen: np.ndarray, order: np.ndarray | None = None) -> Steps:
    """The rows of the steps of a text (module, Family K); bare signs and edits are numbered among the `seen` words."""
    stems = [edit_digits.stem(word) for word in text.units]
    place = np.array([stem_runs.anchor(pair.anchor_head(stem), axis.rule) for stem in stems], dtype=np.int64)
    is_bare = place == stem_runs.BARE
    benched = np.array([axis.bench == "reset" and bool(set(word) & set(BENCHES)) for word in text.units], dtype=bool)
    first_bare = PLACES + 1
    bare, bares = np.full(len(text), -1, dtype=np.int64), 0
    if axis.bare == "own":
        bare, bares = pair.numbered_seen(
            tuple(bare_sign(stem) if mine else None for stem, mine in zip(stems, is_bare)), seen & is_bare
        )
    own = np.where(is_bare, np.where(bare >= 0, first_bare + bare, -1), place)
    own = np.where(benched, -1, own)
    edit, edits = np.full(len(text), ZERO_PARAM, dtype=np.int64), 0
    if axis.edit:
        found, edits = pair.numbered_seen(tuple(edit_digits.edit(word) for word in text.units), seen)
        edit = np.where(found >= 0, first_bare + bares + found, -1)

    before = np.full(len(text), -1, dtype=np.int64)
    at = np.arange(axis.lag, len(text))
    same = text.page[at] == text.page[at - axis.lag]
    if not axis.lines:
        same &= text.line[at] == text.line[at - axis.lag]
    before[at[same]] = own[at[same] - axis.lag]
    rows = np.column_stack([own, *([before] * MINUS), edit])
    rows[(rows < 0).any(1)] = -1
    given = np.arange(PLACES) if order is None else np.asarray(order, dtype=np.int64)
    fixed = np.concatenate([given, [0], np.full(bares + edits, -1)]).astype(np.int64)
    return Steps(rows, fixed, own, edit)


def read_step(
    text: pair.Text, axis: Axis, model: folded17.Model, rng: np.random.Generator, order: np.ndarray | None
) -> Read:
    """Family K: the step of the anchor from the word `lag` before, through an additive key (module)."""
    learn = learning_words(text, False)
    steps = steps_of(text, axis, learn, order)
    words = np.arange(len(text))
    spans = np.full(len(steps.fixed), additive_key.FREE, dtype=np.int64)
    if axis.keyless:
        key = additive_key.Key(np.where(steps.fixed >= 0, steps.fixed, 0), np.arange(LETTERS))
        every = key.letters(steps.rows)
        return finished(text, words, every, np.ones(len(text), dtype=bool), 0.0, 0, model)

    masked = np.where(learn[:, None], steps.rows, -1)
    chains = [run for at in stretches(learn, text.page) for run in pair.runs_of(masked[at])]
    got = direct(additive_key.Stream(chains, spans, steps.fixed), model, rng, DIRECT_EDIT if axis.edit else DIRECT)
    return finished(text, words, got.key.letters(steps.rows), ~learn, got.score, got.letters, model)


def null_source(text: pair.Text, kind: str, rng: np.random.Generator, grain: str = "") -> np.ndarray:
    """
    Per word the word that stands at its place under a null that moves words (line, adjust, sections).

    Raises:
        ValueError: Another kind.
    """
    every = np.arange(len(text))
    if kind == "line":
        lines = [piece.tolist() for piece in np.split(every, np.flatnonzero(np.diff(text.line)) + 1)]
        return np.array([at for line in line_nulls.inner_order(lines, rng) for at in line], dtype=np.int64)
    if kind == "adjust":
        stems = [edit_digits.stem(word) for word in text.units]
        words = dealt_values.Words.of(stems, text.page.tolist(), text.line.tolist())
        return dealt_values.dealt(dealt_values.groups(words, within="page"), rng).source
    if kind == "sections":
        section = sections_of(text, grain)
        parent = np.zeros(len(text), dtype=np.int64) if grain == "page" else text.page
        parents = [
            [int((section[parent == mine] == name).sum()) for name in dict.fromkeys(section[parent == mine].tolist())]
            for mine in dict.fromkeys(parent.tolist())
        ]
        return section_nulls.turned(parents, rng)
    raise ValueError(f"the null {kind!r} does not move words")


def positioned(pieces: tuple[Hashable, ...]) -> tuple[tuple[int, Hashable], ...]:
    """Units in a row with the positions first / inner / last (a word of one unit: first)."""
    last = len(pieces) - 1
    return tuple((0 if at == 0 else 2 if at == last else 1, piece) for at, piece in enumerate(pieces))


def moved_slots(found: Cut, split: str, rng: np.random.Generator) -> Cut:
    """
    The null `slots`: within every page, for every place of a unit in its word apart (the slot under `slots`, else
    the index of the unit from the start of the word), the units at that place are dealt in a new random order among
    the words that have a unit there. Every word keeps its number of units and every place its stock of units; gone
    is which units stand in one word. The positions first / inner / last are set anew from the new row.
    """
    text = found.text
    by_slot = split == "slots"
    rows = [[list(unit) for unit in pieces] for pieces in found.pieces]
    for number in range(len(text.pages)):
        where: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
        for word in np.flatnonzero(text.page == number):
            for at, unit in enumerate(rows[word]):
                where[unit[0] if by_slot else at].append((int(word), at))
        for spots in where.values():
            labels = [rows[word][at][1] for word, at in spots]
            for (word, at), source in zip(spots, rng.permutation(len(spots))):
                rows[word][at][1] = labels[source]
    if by_slot:
        return Cut(text, tuple(tuple((place, label) for place, label in row) for row in rows))
    return Cut(text, tuple(positioned(tuple(label for _, label in row)) for row in rows))


def null_read(
    text: pair.Text,
    axis: Axis,
    kind: str,
    model: folded17.Model,
    drawn: np.random.Generator,
    search: np.random.Generator,
) -> Read:
    """One draw of a null read (module, Nulls)."""
    if kind == "r2_order":
        return read(text, axis, model, search, order=drawn.permutation(PLACES))
    if kind == "items":
        return read(cut(text, axis.split, dealt_items(drawn)), axis, model, search)
    if kind == "slots":
        return read(moved_slots(cut(text, axis.split), axis.split, drawn), axis, model, search)

    moved = text.with_words(f"{text.name} null {kind}", null_source(text, kind, drawn, axis.grain))
    return read(moved if axis.family == "K" else cut(moved, axis.split), axis, model, search)


def nulls_of(axis: Axis) -> tuple[str, ...]:
    if axis.family == "K":
        return ("line", "r2_order", *(("adjust",) if axis.edit else ()))
    return (
        "line", "adjust", "slots",
        *(("sections",) if axis.key in ("shift", "modes") else ()),
        *(("items",) if axis.split in ("fewest", "greedy") else ()),
    )  # fmt: skip


def dealt_letters(counts: np.ndarray, group: np.ndarray, shares: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """
    A letter per symbol so that in every group the tokens of each letter come near the language's share: the symbols
    from the most frequent, each to a letter drawn by how many tokens the letter still lacks; then, in a group of
    seventeen symbols or more, a letter no symbol got takes the rarest symbol of a letter that has two (so that the
    group can write every letter).
    """
    letters = np.zeros(len(counts), dtype=np.int64)
    for mine in np.unique(group):
        symbols = np.flatnonzero(group == mine)
        lacking = shares / shares.sum() * counts[symbols].sum()
        for symbol in symbols[np.argsort(-counts[symbols], kind="stable")]:
            weights = np.maximum(lacking, 1e-9)
            letters[symbol] = rng.choice(LETTERS, p=weights / weights.sum())
            lacking[letters[symbol]] -= counts[symbol]
        rarest = symbols[np.argsort(counts[symbols], kind="stable")]
        for letter in range(LETTERS):
            if (letters[symbols] == letter).any():
                continue
            spare = [symbol for symbol in rarest if (letters[symbols] == letters[symbol]).sum() > 1]
            if spare:
                letters[spare[0]] = letter
    return letters


def section_settings(sections: np.ndarray, axis: Axis, rng: np.random.Generator) -> np.ndarray:
    """Per section the setting a plant writes it under: a shift, a mode (every mode at least once), or the page."""
    count = int(sections.max()) + 1
    if axis.key == "shift":
        return rng.integers(0, LETTERS, count)
    if axis.key == "modes":
        return rng.permutation(np.arange(count) % axis.modes)
    return np.arange(count) if axis.key == "page" else np.zeros(count, dtype=np.int64)


def planted(shape: pair.Text, writer: Axis, language: str, seed: int) -> Plant:
    """A text of a language written by the rule of `writer` on a manuscript text with its own words (module, Plant)."""
    rng = streams.np_rng(SEED, "plant", shape.name, str(writer), language, seed)
    model = folded17.trained(language, folded17.held_out_text(language))
    plain = anchor.plain_stock(language, 2 * len(shape) + DRY_LETTERS, 500 + (seed * 1511) % 6000)
    if writer.family == "K":
        return planted_step(shape, writer, plain, rng)
    return planted_units(shape, writer, plain, np.exp2(model.uni), rng)


def planted_units(
    shape: pair.Text, writer: Axis, plain: np.ndarray, shares: np.ndarray, rng: np.random.Generator
) -> Plant:
    """
    Family U (module, Plant): every word of the stretch is written again with as many units, at the same places
    (slots, or positions), as it has in the manuscript, and its n units carry the next n letters. A word of the
    stretch that spells those letters with that row of places is taken when there is one (drawn by count); else the
    word is put together unit by unit, each unit drawn among the units of its map that carry the letter, by how
    often it follows the unit before in the words of the stretch, and tried again until the split cuts the new word
    into those very units. A unit is put only at a place (slot, position) it stands at in the stretch. When the
    word's own row of places cannot write the next letters (the prefix slot has a handful of units), another row
    of places of the stretch that can is drawn by count (`reshaped`); a letter no row can write is skipped. A word
    no try gives (`broken`) is written as the last try and carries what its units say.
    """
    found = cut(shape, writer.split)
    units = flat(found, writer.maps)
    symbol = dealt_values.numbered(list(units.label))
    label_of = dict(zip(symbol.tolist(), units.label))
    counts = np.bincount(symbol).astype(float)
    group = np.zeros(len(counts), dtype=np.int64)
    group[symbol] = units.group
    grain = "page" if writer.key == "page" else writer.grain or "page"
    section = sections_of(shape, grain)
    setting = section_settings(section, writer, rng)
    tables = int(setting.max()) + 1 if writer.key in ("modes", "page") else 1
    keys = [dealt_letters(counts, group, shares, rng) for _ in range(tables)]
    sigma = rng.permutation(LETTERS)
    place = np.argsort(sigma)[keys[0]]

    starts = np.concatenate([[0], np.cumsum([len(pieces) for pieces in found.pieces])])
    rows = [tuple(symbol[starts[word] : starts[word + 1]].tolist()) for word in range(len(shape))]
    spots = [tuple(spot for spot, _ in pieces) for pieces in found.pieces]
    forms = collections.Counter(zip(spots, rows))
    follows: collections.Counter = collections.Counter()
    for row in rows:
        follows.update(zip((-1, *row), row))
    number = {label: mine for mine, label in label_of.items()}

    @functools.cache
    def table_of(mine: int) -> np.ndarray:
        return sigma[(place + mine) % LETTERS] if writer.key == "shift" else keys[mine if tables > 1 else 0]

    @functools.cache
    def spelled(mine: int) -> dict[tuple, tuple[list[tuple[int, ...]], np.ndarray]]:
        out: dict[tuple, list] = collections.defaultdict(list)
        for (spot, row), count in forms.items():
            out[spot, tuple(table_of(mine)[list(row)].tolist())].append((row, count))
        return {
            key: ([row for row, _ in rows], np.array([count for _, count in rows], dtype=float))
            for key, rows in out.items()
        }

    stands = np.zeros((len(counts), 3), dtype=bool)
    stands[symbol, [spot_of for row in spots for spot_of in row]] = True
    patterns = collections.Counter(spots)
    shapes = list(patterns)
    shape_counts = np.array([patterns[spot] for spot in shapes], dtype=float)

    @functools.cache
    def carriers(mine: int, spot_of: int, letter: int) -> np.ndarray:
        of_group = spot_of if writer.maps == "position" else 0
        return np.flatnonzero((group == of_group) & stands[:, spot_of] & (table_of(mine) == letter))

    def writes(mine: int, spot: tuple[int, ...], start: int) -> bool:
        letters = plain[start : start + len(spot)]
        return len(letters) == len(spot) and all(
            len(carriers(mine, spot_of, int(letter))) for spot_of, letter in zip(spot, letters)
        )

    def recut(row: tuple[int, ...]) -> tuple[edit_digits.Units, tuple[tuple[int, Hashable], ...]]:
        word = tuple(
            sign
            for mine in row
            for sign in (label_of[mine][1] if isinstance(label_of[mine][1], tuple) else (label_of[mine][1],))
        )
        return word, pieces_of(word, writer.split)

    words, truth = [], []
    at = skipped = composed = broken = reshaped = 0
    for word in range(len(shape)):
        mine = int(setting[section[word]])
        spot, table = spots[word], table_of(mine)
        while not writes(mine, spot, at):
            able = np.array([writes(mine, other, at) for other in shapes])
            if able.any():
                spot = shapes[int(rng.choice(len(shapes), p=shape_counts * able / (shape_counts * able).sum()))]
                reshaped += 1
                break
            at, skipped = at + 1, skipped + 1
            if at >= len(plain):
                raise ValueError("the plain text ran out")
        groups = [spot_of if writer.maps == "position" else 0 for spot_of in spot]
        letters = tuple(plain[at : at + len(spot)].tolist())
        at += len(spot)
        known = spelled(mine).get((spot, letters))
        if known is not None:
            row = known[0][int(rng.choice(len(known[0]), p=known[1] / known[1].sum()))]
            words.append(recut(row)[0])
            truth.append(np.array(letters))
            continue

        composed += 1
        for _ in range(COMPOSE_TRIES):
            row, before = [], -1
            for spot_of, letter in zip(spot, letters):
                among = carriers(mine, spot_of, letter)
                weights = np.array([follows[before, int(unit)] + 0.01 * counts[unit] for unit in among])
                before = int(rng.choice(among, p=weights / weights.sum()))
                row.append(before)
            made, pieces = recut(tuple(row))
            if tuple(spot_of for spot_of, _ in pieces) == spot and all(
                number.get((of_group, label)) == unit for of_group, (_, label), unit in zip(groups, pieces, row)
            ):
                break
        else:
            broken += 1
            groups = [spot_of if writer.maps == "position" else 0 for spot_of, _ in pieces]
            letters = tuple(
                int(table[number[of_group, label]]) if (of_group, label) in number else -1
                for of_group, (_, label) in zip(groups, pieces)
            )
        words.append(made)
        truth.append(np.array(letters))
    text = pair.Text(
        f"plant on {shape.name}", shape.pages, tuple(words), tuple("".join(word) for word in words), shape.loci,
        shape.page, shape.paragraph, shape.line,
    )  # fmt: skip
    words_written = max(1, len(shape))
    how = {
        "skipped": skipped / max(1, at),
        "composed": composed / words_written,
        "broken": broken / words_written,
        "reshaped": reshaped / words_written,
    }
    return Plant(text, np.concatenate(truth), how["skipped"], setting, how)


def planted_step(shape: pair.Text, writer: Axis, plain: np.ndarray, rng: np.random.Generator) -> Plant:
    """Family K (module, Plant)."""
    steps = steps_of(shape, writer, np.ones(len(shape), dtype=bool))
    label = dealt_values.numbered_rows(np.column_stack([steps.own, steps.edit]))
    _, shown, counts = np.unique(label, return_index=True, return_counts=True)
    own, edit = steps.own[shown], steps.edit[shown]
    weight = counts.astype(float)
    ok = own >= 0
    members = [np.flatnonzero(label == number) for number in range(len(shown))]
    opens = np.ones(len(shape), dtype=bool)
    opens[writer.lag :] = shape.page[writer.lag :] != shape.page[: -writer.lag]
    if not writer.lines:
        opens[writer.lag :] |= shape.line[writer.lag :] != shape.line[: -writer.lag]

    def written(
        theta: np.ndarray, sigma: np.ndarray, count: int, draw: np.random.Generator
    ) -> tuple[np.ndarray, np.ndarray, float]:
        mine = np.where(ok, theta[np.where(ok, own, 0)], 0)
        reach = (mine + theta[edit]) % LETTERS
        turn = np.argsort(sigma)
        by_reach = [np.flatnonzero(ok & (reach == value)) for value in range(LETTERS)]
        every = np.flatnonzero(ok)
        classes = np.zeros(count, dtype=np.int64)
        letters = np.full(count, -1, dtype=np.int64)
        at = skipped = 0
        for word in range(count):
            if opens[word % len(opens)]:
                classes[word] = draw.choice(every, p=weight[every] / weight[every].sum())
                continue

            before = mine[classes[word - writer.lag]]
            while True:
                among = by_reach[(before + turn[plain[at]]) % LETTERS]
                at += 1
                if len(among):
                    break
                skipped += 1
            classes[word] = draw.choice(among, p=weight[among] / weight[among].sum())
            letters[word] = plain[at - 1]
        return classes, letters, skipped / max(1, at)

    best = None
    for attempt in range(KEY_TRIES):
        theta = np.where(steps.fixed >= 0, steps.fixed, rng.integers(0, LETTERS, len(steps.fixed)))
        sigma = rng.permutation(LETTERS)
        dry = streams.np_rng(SEED, "plant dry", shape.name, str(writer), attempt)
        missed = written(theta, sigma, min(DRY_LETTERS, len(shape)), dry)[2]
        if best is None or missed < best[0]:
            best = (missed, theta, sigma)
    classes, letters, skipped = written(best[1], best[2], len(shape), rng)
    source = np.array([members[number][int(rng.integers(len(members[number])))] for number in classes], dtype=np.int64)
    return Plant(shape.with_words(f"plant on {shape.name}", source), letters, skipped, np.zeros(0, dtype=np.int64))


def letters_back(found: Read, truth: np.ndarray) -> float:
    """
    Of the letters that were read where the plant wrote one, the share read as that letter, up to the names of the
    letters: every read letter is taken for the planted letter it stands for most often (a free map and the
    battery's solver name the seventeen classes as they like). nan when the reader and the writer do not give as
    many letters.
    """
    if len(found.every) != len(truth):
        return float("nan")

    both = (found.every >= 0) & (truth >= 0)
    if not both.any():
        return 0.0
    table = np.zeros((LETTERS, LETTERS), dtype=np.int64)
    np.add.at(table, (found.every[both], truth[both]), 1)
    return float(table.max(1).sum() / both.sum())


def key_fit(text: pair.Text, axis: Axis, letters: np.ndarray, settings: np.ndarray, model: folded17.Model) -> float:
    """
    The score of a key on the learning part from what it reads there, in bits per letter: the padded trigram of the
    read letters + the channel of homophones, sum n_c log2(n_c / N(group, letter)) over the classes c (the reader's
    symbol with the setting of its section, under `shift` with the section itself as the search counts them, or the
    row of a step). The same number for a found key (Read.every,
    Read.settings) and for the planted one (Plant.truth, Plant.settings): found under planted = the search did not
    find the key, found above planted = the text does not fix the planted key.
    """
    if axis.family == "K":
        steps = steps_of(text, axis, np.ones(len(text), dtype=bool))
        classes, group = dealt_values.numbered_rows(steps.rows), np.zeros(len(text), dtype=np.int64)
        learn, breaks = learning_words(text, False) | axis.keyless, text.page
    else:
        units = flat(cut(text, axis.split), axis.maps)
        by_page = axis.key == "page"
        learn = units.of_words(learning_words(text, by_page))
        breaks = units.of_words(text.line if by_page else text.page)
        section = units.of_words(sections_of(text, "page" if by_page else axis.grain or "page"))
        mine = section if by_page else settings[section] if len(settings) else np.zeros(len(section), dtype=np.int64)
        apart = section if axis.key == "shift" else mine
        classes = dealt_values.numbered(list(zip(apart.tolist(), units.label)))
        group = units.group + 3 * (mine if axis.key != "shift" else 0)

    read = learn & (letters >= 0)
    if not read.any():
        return float("nan")
    bits = sum(float(model.bits(run)) for at in stretches(learn, breaks) for run in pair.runs_of(letters[at]))
    total = collections.Counter(zip(group[read].tolist(), letters[read].tolist()))
    for (_, mine_group, letter), count in collections.Counter(
        zip(classes[read].tolist(), group[read].tolist(), letters[read].tolist())
    ).items():
        bits += count * float(np.log2(count / total[mine_group, letter]))
    return bits / int(read.sum())


def profile_fits(plant: dict[str, float], manuscript: dict[str, float]) -> bool:
    """Whether a plant of family U keeps the shape of the manuscript: every PROFILE_KEYS within PROFILE_REACH of it."""
    return all(abs(plant[key] / manuscript[key] - 1) <= PROFILE_REACH for key in PROFILE_KEYS if key in manuscript)


def shape_fits(plant: dict[str, float], manuscript: dict[str, float], how: dict[str, float]) -> bool:
    """
    The weaker rule of the shape of a plant of family U: its units per word within PROFILE_REACH of the manuscript's,
    next to no letter skipped and few words broken. The number of word types and the entropy of the units cannot
    be held with it: Latin written unit by unit needs words the stretch does not have.
    """
    near = all(abs(plant[key] / manuscript[key] - 1) <= PROFILE_REACH for key in SHAPE_KEYS)
    return near and how.get("skipped", 0.0) <= MOST_SKIPPED and how.get("broken", 0.0) <= MOST_BROKEN


def profile(text: pair.Text, axis: Axis) -> dict[str, float]:
    """What a plant is held against the manuscript by: words, units per word, classes of units, entropy of the units, neighbours of a line with the same word, and for K the share of the commonest anchor and of bare stems."""
    inside = text.line[1:] == text.line[:-1]
    same = float((np.array([a == b for a, b in zip(text.units[1:], text.units[:-1])]) & inside).sum()) / max(
        1, int(inside.sum())
    )
    out: dict[str, float] = {"words": len(text), "word_classes": len(set(text.units)), "same_word": round(same, 4)}
    if axis.family == "K":
        own = steps_of(text, axis, np.ones(len(text), dtype=bool)).own
        counts = np.bincount(own[own >= 0], minlength=1)
        return out | {
            "bare": round(float((own > PLACES).mean() + (own < 0).mean()), 4),
            "top_anchor": round(float(counts.max() / max(1, counts.sum())), 4),
            "anchor_bits": round(pair.entropy(own[own >= 0]), 3),
            "places_used": int((counts > 0).sum()),
        }

    found = cut(text, axis.split)
    sizes = np.array([len(pieces) for pieces in found.pieces])
    labels = dealt_values.numbered([unit for pieces in found.pieces for unit in pieces])
    return out | {
        "units_per_word": round(float(sizes.mean()), 3),
        "two_to_four": round(float(((sizes >= 2) & (sizes <= 4)).mean()), 3),
        "unit_classes": len(np.unique(labels)),
        "unit_bits": round(pair.entropy(labels), 3),
    }
