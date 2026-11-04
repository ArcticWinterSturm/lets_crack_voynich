"""
The round trip's text: a period text written by a short program under a known setting per paragraph, in the shape of
the page's paragraphs. Only here does a plain letter meet a sign of the row: a permutation of the 17 classes onto the
17 places, which the straightener must find.

A letter whose sign falls into a gap under the paragraph's setting is left out of the text (the controller's choice for
the gate, 2 Nov 2026), and counted: what it costs is a text without those letters, so the amount decides whether a draw
tests the machinery or only destroys the text. Draws:
  `favourable`  three settings of really different turns, the rarest Latin classes laid on the places they lose or merge:
                the best draw the wheel allows for the machinery, not a claim about any cipher.
  `valid`       the test's draw: any three settings apart, any permutation, duplicates wherever they fall (also on the
                frequent letters), but no paragraph loses more than LEFT_OUT_MAX of its letters to gaps. Set before the
                solver was run on it, from the exact characters: above ~0.2 lost a false key outscores the true one even
                when every character is known (found minus true up to +317 bits, 0.09 letters back at 0.31), which
                is the text gone, not the solver. That bound is on the plant only; the aim stays the same.
  `random`      no bound: 17 to 36 % of the letters lost; reported, not tested.
His strict rule ("pokud je pod tím mezera, můžeme to celé zahodit") has no draw to bend here: a setting that keeps it loses
nothing and always passes the bound; the gate program has no such setting at all, which is why the bound exists.
The plain letters run across the words; a cipher word closes where it reaches the
length in units of the page's word in its place, never inside a piece. Scribe's slips by box.control.plant.scribe (a
wrong unit, a unit left out, a start drawn, foreign units), drawn from the units of the page in the wheel's profile.
"""

from __future__ import annotations

import random
import difflib
import itertools
from collections import Counter
from dataclasses import dataclass

import numpy as np

from box import control
from box import sources
from vm2 import lattices
from box.battery import models
from box.battery import decrypt
from box.plaintext import latin17
from box.control import plant as control_plant
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

SKIP = 2000
ALPHABET = 17
MIN_TABLE_DISTANCE = 8
FAVOURABLE_POOL = 60
LEFT_OUT_MAX = 0.2
PAGE_LETTERS = 1800
DRAW_TRIES = 4000
PERMUTATION_TRIES = 300


@dataclass
class UnitsOfPage:
    """The part of box.control.plant.Book the scribe needs, in the wheel's units: the page's units by frequency."""

    units: list[str]
    weights: list[int]

    @classmethod
    def of(cls, sections: list[list[list[lattices.Chain]]]) -> UnitsOfPage:
        counts: Counter = Counter()
        for section in sections:
            for word in section:
                for unit in word[0]:
                    counts.update(unit[0][0])
        names = sorted(counts)
        return cls(names, [counts[u] for u in names])

    @property
    def seam(self) -> UnitsOfPage:
        return self

    def draw_overall(self, rng: random.Random) -> tuple[str, ...]:
        return (rng.choices(self.units, self.weights)[0],)


@dataclass
class Plant:
    """The words as written, the plain places per section and word, the settings, what was left out."""

    sections: list[list[list[lattices.Chain]]]
    truth: list[list[tuple[int, ...]]]
    settings: list[int]
    permutation: np.ndarray
    left_out: int
    written: int
    letters_out: list[list[int]]
    allowed: list[list[list[frozenset[int]]]] | None = None
    phases: list[int] | None = None

    def truth_reading(self) -> decrypt.Reading:
        return decrypt.Reading([list(s) for s in self.truth])


def latin_letters(n: int) -> list[int]:
    """n plain letters (17 classes) of the Latin text held out of the battery's models, after the first SKIP."""
    out: list[int] = []
    for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        out += latin17.fold("".join(line))
        if len(out) >= SKIP + n:
            return out[SKIP : SKIP + n]
    raise ValueError(f"{latin17.PLANT_TEXT}: {len(out)} letters, {SKIP + n} needed")


def lengths_of(sections: list[list[list[lattices.Chain]]], foreign: float = 0.0) -> list[list[int]]:
    """The length in units of every word of the page (its first spelling), less what foreign units will add."""
    return [[max(1, round(len(word[0]) * (1 - foreign))) for word in section] for section in sections]


def write(
    universe: rd.Universe,
    book: np.ndarray,
    settings: list[int],
    shape: list[list[int]],
    plain: list[int],
    seed: int,
    errors: float = 0.0,
    foreign: float = 0.0,
    units: UnitsOfPage | None = None,
    permutation: np.ndarray | None = None,
    walk: st.Walk | None = None,
    lines: list[list[int]] | None = None,
) -> Plant:
    """
    The plain letters written through the code book under one setting per paragraph; the permutation class -> place
    drawn from the seed unless given. walk: the book has four quarters, the phase moves as the scribe writes (a slip is
    local: it changes the word on the page, not the state). `allowed` per letter written: the plain classes that write
    the same piece under that setting and quarter, so the measure asks nothing of how the text is read.

    Raises:
        ValueError: The plain text ran out, or a setting of the book that writes nothing.
    """
    rng = random.Random(seed)
    permutation = np.random.default_rng(seed).permutation(ALPHABET) if permutation is None else permutation
    inverse = np.argsort(permutation)
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=foreign)
    source = iter(plain)
    sections, truth, letters_out, allowed, phases = [], [], [], [], []
    left_out = written = 0
    lines = lines or [[0] * len(lengths) for lengths in shape]
    for setting, lengths, word_lines in zip(settings, shape, lines):
        table = book[setting]
        if not (table >= 0).any():
            raise ValueError(f"setting {setting} writes nothing")
        words, plains, allowed_here = [], [], []
        letters_out.append([int(x) for x in np.flatnonzero(~(table >= 0).any(1))])
        phase = rng.randrange(walk.phases) if walk is not None and walk.free_start else 0
        phases.append(phase)
        line_before = word_lines[0] if word_lines else 0
        for length, line in zip(lengths, word_lines):
            if walk is not None and line != line_before:
                phase = 0 if walk.reset == "line" else phase
                phase = (phase + walk.step) % walk.phases if walk.clock == "line" and not walk.reset else phase
            line_before = line
            phase = 0 if walk is not None and walk.reset == "word" else phase
            pieces: list[str] = []
            places: list[int] = []
            may: list[frozenset[int]] = []
            while len(pieces) < length:
                place = int(permutation[next_letter(source, written + left_out)])
                column = column_of(table, walk, phase)
                choices = np.flatnonzero(column[place] >= 0)
                if not len(choices):
                    left_out += 1
                    continue
                piece_id = int(column[place, rng.choice(choices.tolist())])
                piece = universe.pieces[piece_id]
                pieces += piece
                places.append(place)
                may.append(frozenset(int(inverse[p]) for p in np.flatnonzero((column == piece_id).any(1))))
                written += 1
                phase = walk.moved(phase, place, piece) if walk is not None else phase
            if walk is not None and walk.clock == "word":
                phase = (phase + walk.step) % walk.phases
            units_out = tuple(pieces)
            if errors or foreign:
                units_out = control_plant.scribe((), units_out, units, spec, rng)
            words.append([lattices.chain_of_units(units_out)])
            plains.append(tuple(places))
            allowed_here.append(may)
        sections.append(words)
        truth.append(plains)
        allowed.append(allowed_here)
    return Plant(sections, truth, list(settings), permutation, left_out, written, letters_out, allowed, phases)


def next_letter(source, used: int) -> int:
    """
    The next plain letter. Raises ValueError when the text ran out: a StopIteration out of a pool's worker ends
    multiprocessing's imap silently, the run then exits 0 with rows missing.
    """
    try:
        return next(source)
    except StopIteration:
        raise ValueError(f"the plain text ran out after {used} letters: too many fall into the gaps") from None


def column_of(table: np.ndarray, walk: st.Walk | None, phase: int) -> np.ndarray:
    """What the scribe can write now: [17, cuts] of the quarter the walk stands on."""
    if walk is None:
        return table
    return table.reshape(ALPHABET, st.QUARTERS, -1)[:, walk.path[phase]]


def damaged_places(book: np.ndarray, setting: int, walk: st.Walk | None = None) -> frozenset[int]:
    """The places a setting cannot write or writes with the same piece as another place; a walk: in a quarter it uses."""
    if walk is not None:
        shaped = book.reshape(*book.shape[:2], st.QUARTERS, -1)
        return frozenset().union(*(damaged_places(shaped[:, :, q], setting) for q in set(walk.path)))
    table = book[setting]
    lost = ~(table >= 0).any(1)
    label = collisions(book, setting)
    share = Counter(label[~lost].tolist())
    return frozenset(int(p) for p in range(ALPHABET) if lost[p] or share[label[p]] > 1)


def damage_text(book: np.ndarray, setting: int) -> str:
    """What a setting does to the row, for people."""
    table = book[setting]
    lost = int((~(table >= 0).any(1)).sum())
    return f"{lost} places fall into a gap, {len(damaged_places(book, setting)) - lost} share a piece"


def table_distance(book: np.ndarray, a: int, b: int) -> int:
    """The places two settings write with a different piece: settings of one turn have 0 and tell no paragraph apart."""
    return int((book[a] != book[b]).any(1).sum())


def favourable_draw(
    book: np.ndarray, plain: list[int], seed: int, walk: st.Walk | None = None
) -> tuple[list[int], np.ndarray]:
    """
    Three settings of different turns (tables at least MIN_TABLE_DISTANCE places apart) that damage the fewest places
    together, the rarest Latin classes laid on those places, the others at random.

    Raises:
        ValueError: The book has no three settings that far apart.
    """
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    damaged = {t: damaged_places(book, t, walk) for t in alive}
    distinct: list[int] = []
    for t in sorted(alive, key=lambda t: len(damaged[t])):
        if all(table_distance(book, t, other) for other in distinct):
            distinct.append(t)
    best: tuple[int, tuple[int, int, int]] | None = None
    for trio in itertools.combinations(distinct[:FAVOURABLE_POOL], 3):
        if min(table_distance(book, a, b) for a, b in itertools.combinations(trio, 2)) < MIN_TABLE_DISTANCE:
            continue
        size = len(damaged[trio[0]] | damaged[trio[1]] | damaged[trio[2]])
        if best is None or size < best[0]:
            best = (size, trio)
    if best is None:
        raise ValueError(f"no three settings at least {MIN_TABLE_DISTANCE} places apart")

    trio = best[1]
    bad = sorted(damaged[trio[0]] | damaged[trio[1]] | damaged[trio[2]])
    rest = [p for p in range(ALPHABET) if p not in bad]
    random.Random(seed).shuffle(rest)
    classes = np.argsort(np.bincount(plain, minlength=ALPHABET), kind="stable")
    permutation = np.zeros(ALPHABET, dtype=np.int64)
    permutation[classes] = bad + rest
    return list(trio), permutation


def lost_share(book: np.ndarray, setting: int, shares: np.ndarray, walk: st.Walk | None) -> float:
    """The share of the text a paragraph under the setting loses to gaps; under a walk over the quarters it stands on."""
    if walk is None:
        return float(shares[~(book[setting] >= 0).any(1)].sum())
    shaped = book[setting].reshape(ALPHABET, st.QUARTERS, -1)
    return float(np.mean([shares[~(shaped[:, q] >= 0).any(1)].sum() for q in walk.path]))


def valid_draw(
    book: np.ndarray, plain: list[int], seed: int, walk: st.Walk | None = None
) -> tuple[list[int], np.ndarray]:
    """
    Three settings apart (MIN_TABLE_DISTANCE) and a permutation, both at random, no paragraph losing more than
    LEFT_OUT_MAX of the letters of the text to its gaps.

    Raises:
        ValueError: No such draw in DRAW_TRIES settings.
    """
    rng = random.Random(seed)
    permutations = np.random.default_rng(seed)
    shares = np.bincount(plain[:PAGE_LETTERS], minlength=ALPHABET) / PAGE_LETTERS
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    if len(alive) < 3:
        raise ValueError(f"{len(alive)} settings write anything, 3 needed")
    for _ in range(DRAW_TRIES):
        trio = rng.sample(alive, 3)
        if min(table_distance(book, a, b) for a, b in itertools.combinations(trio, 2)) < MIN_TABLE_DISTANCE:
            continue
        for _ in range(PERMUTATION_TRIES):
            permutation = permutations.permutation(ALPHABET)
            by_place = shares[np.argsort(permutation)]
            if all(lost_share(book, t, by_place, walk) <= LEFT_OUT_MAX for t in trio):
                return trio, permutation
    raise ValueError(f"no valid draw in {DRAW_TRIES} settings")


def random_draw(book: np.ndarray, seed: int) -> list[int]:
    """Three settings of the book at random, tables apart as favourable_draw asks when the book has them."""
    rng = random.Random(seed)
    alive = np.flatnonzero((book >= 0).any((1, 2))).tolist()
    for _ in range(200):
        trio = rng.sample(alive, 3)
        if min(table_distance(book, a, b) for a, b in itertools.combinations(trio, 2)) >= MIN_TABLE_DISTANCE:
            return trio
    return rng.sample(alive, 3)


def collisions(book: np.ndarray, setting: int) -> np.ndarray:
    """Per place the smallest place it shares a written piece with under the setting (homophones of the code book)."""
    label = np.arange(ALPHABET)
    table = book[setting]
    changed = True
    while changed:
        changed = False
        for a in range(ALPHABET):
            for b in range(a + 1, ALPHABET):
                shared = np.intersect1d(table[a][table[a] >= 0], table[b][table[b] >= 0])
                if len(shared) and label[a] != label[b]:
                    label[a] = label[b] = min(label[a], label[b])
                    changed = True
    return label


def matched(a: list[int], b: list[int]) -> int:
    """The elements of b found in a, in order (the sum of the longest matching blocks)."""
    return sum(block.size for block in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())


def round_trip(read: rd.Read, made: Plant, book: np.ndarray) -> dict:
    """
    The reading against the plain places, paragraph by paragraph: letters exactly back, and back up to the signs that
    write the same piece under the true setting (the flat model cannot tell those apart), the words read.
    """
    exact = same = total = 0
    for k, (section, truth, setting) in enumerate(zip(read.reading.sections, made.truth, made.settings)):
        got = [x for w in section if w is not None for x in w]
        true = [x for w in truth for x in w]
        label = collisions(book, setting)
        exact += matched(got, true)
        same += matched([int(label[x]) for x in got], [int(label[x]) for x in true])
        total += len(true)
    return {
        "letters": total,
        "exact": exact / max(1, total),
        "up_to_homophones": same / max(1, total),
        "words_read": read.words_read,
    }


def up_to_duplicates(key: np.ndarray, read: rd.Read, made: Plant, book: np.ndarray | None = None) -> dict:
    """
    The plain letters given back by the key and the reading, word by word of the plant, in order (longest common
    subsequence, words of the plant cannot run across: they close on a whole piece). `exact`: the letter is the plain
    letter. `up_to_duplicates`: the letter is one of the letters that write the SAME PIECE under the TRUE setting of the
    paragraph, so the piece on the page cannot tell them apart; this asks nothing of the setting found, only of the text.
    Denominator: the letters written (those in a gap are not on the page). A letter not read counts as wrong.
    """
    inverse = np.argsort(made.permutation)
    fold = [latin17.fold(letter)[0] for letter in models.LATIN]
    exact = same = total = letters_read = 0
    for section, truth, allowed in zip(read.reading.sections, made.truth, made.allowed):
        for word, true_places, may in zip(section, truth, allowed):
            total += len(true_places)
            if word is None:
                continue
            letters_read += len(true_places)
            got = [fold[int(key[x])] for x in word]
            true = [int(inverse[x]) for x in true_places]
            exact += common_subsequence(got, [{t} for t in true])
            same += common_subsequence(got, list(may))
    return {
        "letters": total,
        "exact": exact / max(1, total),
        "up_to_duplicates": same / max(1, total),
        "up_to_duplicates_of_read": same / max(1, letters_read),
        "share_read": letters_read / max(1, total),
    }


def common_subsequence(got: list[int], allowed: list[set[int]]) -> int:
    """The longest common subsequence where an element of `got` matches when it is in the set at that place."""
    before = [0] * (len(allowed) + 1)
    for x in got:
        now = [0] * (len(allowed) + 1)
        for j, options in enumerate(allowed):
            now[j + 1] = before[j] + 1 if x in options else max(before[j + 1], now[j])
        before = now
    return before[-1]


def true_key(made: Plant) -> np.ndarray:
    """The substitution the plant was written with: per place the commonest Latin letter of its class."""
    inverse = np.argsort(made.permutation)
    uni = models.latin().uni
    key = np.zeros(ALPHABET, dtype=np.int64)
    for place in range(ALPHABET):
        letters = [k for k, letter in enumerate(models.LATIN) if latin17.fold(letter) == [int(inverse[place])]]
        key[place] = max(letters, key=lambda k: uni[k])
    return key


def letters_back(solution: decrypt.Solution, read: rd.Read, made: Plant) -> float:
    """The share of plain letters (17 classes) in the straightener's Latin, in order, paragraph by paragraph."""
    inverse = np.argsort(made.permutation)
    good = total = 0
    for section, truth in zip(solution.text(read.reading), made.truth):
        got = [x for w in section if w for x in latin17.fold(w)]
        true = [int(inverse[x]) for w in truth for x in w]
        good += matched(got, true)
        total += len(true)
    return good / max(1, total)
