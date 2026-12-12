"""
The reader of a hypothesis of an outside reader (9 Dec 2026; not a thesis of RemoteFox): "a word of the manuscript
(the glued `l`-words cut) is ONE SYLLABLE of the plain text, chosen from a fixed list of output forms". The views,
the reader, what it is judged by, the nulls and the planted texts. Shared by syll_run.py, syll_show.py and the tests.

Form      K   catalogue: word -> syllable, a free many-to-one map (homophones), no structure
          S   structured: stem N4 of the word -> onset of the syllable (the empty onset is one of them), edit of the
              word (prefix, number of `e`, ending; box.battery.edit_digits) -> rhyme (a vowel, or a vowel and
              consonants); the lists of onsets and rhymes are those of the syllables of the language that cover
              `share` of it
View      form, language (latin, italian), across (syllables cut over the spaces of the language, or word by word),
          model (what the search scores by: `pairs` the learned bigram of syllables, `letters` the letter trigram
          of the language across the border of two syllables, normalised over the syllables; module of
          box.battery.syllable_key), share (0.9 / 0.99 of the language's syllables are values of the key), top
          (K: only the `top` commonest words of the learning part have a value, every other word is not read and
          breaks the chain; 0 = every word), clean (`ljoint nofirst`, or the text as it is).
Text      syll_text: 12 pages of hand 2 and of hand 3, every page of the hand, the stretch with f66r; the 1st, 3rd,
          ... page learning, the others held out and read with the key frozen.
Search    box.battery.syllable_key.search with RESTARTS starts, the best by its score kept: one start finds a
          planted catalogue about every other time (3 of 6 on the whole hand 2, the failed ones half a bit a word
          lower). The first probe (plant.jsonl) ran with PROBE_RESTARTS; the gate and the manuscript run with
          RESTARTS, text and nulls alike. S: through a catalogue of the 128 commonest pairs (BUDGET_S).
Judged    the held-out pages read by the key, a read word the letters of its syllable:
            C     bits per letter of Latin of the battery's solver (decrypt.solve, shifts=False) on the letters
            E3 E5 the share of the letters in Latin forms of 3 and more / 5 and more letters (decrypt.segment)
            G     bits per read word the bigram of syllables gives over their unigram on the held-out reading:
                  what stands on the ORDER of the syllables, across their borders. C and E alone do not see it:
                  two thirds of the letter trigrams of a text of syllables lie inside a syllable and stay when
                  the words are shuffled.
          A text is READ when C, E3, E5 and G all stand above every draw of every null of its form.
Nulls     each through the same reader, the key searched anew:
            line    the inner words of every line in a new order
            seam    the words of a page dealt among the places of the words with the same first and last unit
                    (every pair end / start between neighbours stays, the neighbours change)
            adjust  S: the words dealt among the places of the words with the same stem N4 within the page
            band    K: the words dealt among the places of the words whose kind is as common (the same power of
                    two of the count in the stretch)
Plant     a language written by the rule of a view on the shape of a stretch (its pages and lines) with the words
          of the stretch, one word per syllable, no filler, no slips.
            K   every kind of word of the stretch is given to a syllable so that the words of a syllable are
                together about as common as the syllable is in the plain text (the commonest word first, to the
                syllable that lacks most); a syllable is written by one of its words drawn by their counts
            S   the stems are given to the onsets and the edits to the rhymes the same way; a syllable is written
                by a word of the stretch that has a stem of its onset and an edit of its rhyme (drawn by their
                counts), else by a word put together from such a stem and such an edit that comes apart into
                them again (`new`: the share of such words)
          A syllable no word can write (more kinds of syllable than kinds of word; a rhyme without an edit; no stem
          and edit that go together) is
          left out of the plain text (`skipped`).
Merged    the first reading of box.sources; stem and edit as box.battery.edit_digits merges (`f` = `p`, runs of
          `e`, `aiin` = `ain`).
"""

from __future__ import annotations

import functools
import collections
from dataclasses import dataclass
from collections.abc import Hashable
from collections.abc import Sequence

import numpy as np

import syll_text
import pair_common as pair
import unit_common as unit
import state_common as state
from box.battery import decrypt
from box.battery import edit_digits
from box.battery import syllable_key
from box.control import streams
from box.control import dealt_values
from box.plaintext import folded17

SEED = 20261209
DRAWS = 20
NULLS = {"K": ("line", "seam", "band"), "S": ("line", "seam", "adjust")}
MEASURES = ("c", "e3", "e5", "gain")
PROBE_RESTARTS = 2
RESTARTS = 8
BUDGET = syllable_key.Budget(restarts=RESTARTS)
BUDGET_S = syllable_key.Budget(restarts=RESTARTS, top=128)
LONG_FORM = 5
COMPOSE_TRIES = 20
SKIP = 1000


@dataclass(frozen=True)
class View:
    """A reader (module, View)."""

    form: str
    language: str = "latin"
    across: bool = True
    model: str = "pairs"
    share: float = 0.99
    top: int = 0
    clean: str = syll_text.CLEAN

    def __str__(self) -> str:
        words = [self.form, self.language, "across" if self.across else "words", self.model, f"share {self.share}"]
        words += [f"top {self.top}"] * bool(self.top) + [self.clean or "raw"]
        return " ".join(words)


@dataclass(frozen=True)
class Columns:
    """A text as the symbols of a view: per word a symbol of every map, and the label of every symbol."""

    text: pair.Text
    tokens: np.ndarray
    labels: tuple[tuple[Hashable, ...], ...]

    @property
    def sizes(self) -> tuple[int, ...]:
        return tuple(len(labels) for labels in self.labels)


@dataclass(frozen=True)
class Read:
    """What the reader gives: per word of the text its syllable id (-1 not read), and the search's own numbers."""

    every: np.ndarray
    held: np.ndarray
    page: np.ndarray
    learned: int
    score: float
    symbols: int
    key: tuple[np.ndarray, ...] = ()

    @property
    def unread(self) -> float:
        return float((self.every[self.held] < 0).mean()) if self.held.any() else float("nan")


@dataclass(frozen=True)
class Judged:
    """A reading by the measures of the module (Judged) and the Latin the battery's solver makes of it."""

    c: float
    e3: float
    e5: float
    gain: float
    letters: int
    latin: str


@dataclass(frozen=True)
class Plant:
    """A planted text, per word the syllable written there, and how it was written (module, Plant)."""

    text: pair.Text
    truth: tuple[str, ...]
    skipped: float
    new: float
    kinds: int


@functools.cache
def models(view: View) -> tuple[syllable_key.Model, syllable_key.Model, syllable_key.Layout]:
    """The model the search of a view scores by, the learned model G is measured by, and the layout of its key."""
    learned = syllable_key.trained(view.language, view.across, view.share)
    searched = learned
    if view.model == "letters":
        letters = folded17.trained(view.language, folded17.held_out_text(view.language))
        searched = syllable_key.lettered(learned, letters)
    layout = syllable_key.catalogue(searched) if view.form == "K" else syllable_key.structured(searched)
    return searched, learned, layout


def columns(text: pair.Text, view: View) -> Columns:
    """The symbols of a text under a view: the kind of word (K), or its stem and its edit (S)."""
    if view.form == "K":
        parts: list[list[Hashable]] = [list(text.units)]
    else:
        parts = [[edit_digits.stem(word) for word in text.units], [edit_digits.edit(word) for word in text.units]]
    labels = [tuple(dict.fromkeys(part)) for part in parts]
    numbers = [{label: at for at, label in enumerate(kinds)} for kinds in labels]
    tokens = np.array([[number[label] for label in part] for part, number in zip(parts, numbers)], dtype=np.int64).T
    return Columns(text, tokens.reshape(len(text), len(parts)), tuple(labels))


def read(found: Columns, view: View, rng: np.random.Generator, budget: syllable_key.Budget | None = None) -> Read:
    """The key of a view searched on the learning pages of a text, every page read by it (module, Text)."""
    searched, _, layout = models(view)
    text = found.text
    learning = syll_text.learning(text)
    stream = learning_stream(found, view)
    budget = budget or (BUDGET if view.form == "K" else BUDGET_S)
    key = syllable_key.search(stream, searched, layout, budget, rng)
    every = syllable_key.apply(key.key, found.tokens, searched, layout)
    symbols = int(sum((counts > 0).sum() for counts in stream.counts))
    return Read(every, ~learning, text.page, len(stream.tokens), key.score, symbols, key.key)


def read_elsewhere(found: Columns, key: Sequence[np.ndarray], other: pair.Text, view: View) -> np.ndarray:
    """
    The words of another text read by a key found on `found`: per word its syllable id, -1 where the key has no
    value for its symbol (the word, or its stem or edit, is not among the learned ones).
    """
    searched, _, layout = models(view)
    theirs = columns(other, view)
    tokens = np.zeros_like(theirs.tokens)
    known = np.ones(len(other), dtype=bool)
    for g, (mine, labels) in enumerate(zip(found.labels, theirs.labels)):
        number = {label: at for at, label in enumerate(mine)}
        of_label = np.array([number.get(label, -1) for label in labels], dtype=np.int64)
        tokens[:, g] = of_label[theirs.tokens[:, g]]
        known &= tokens[:, g] >= 0
    out = np.full(len(other), -1, dtype=np.int64)
    out[known] = syllable_key.apply(key, tokens[known], searched, layout)
    return out


def learning_stream(found: Columns, view: View) -> syllable_key.Stream:
    """The stream the key of a view is searched on: the learning pages, a chain a page (K with `top`: cut to them)."""
    text = found.text
    learning = syll_text.learning(text)
    chains = tuple(found.tokens[learning & (text.page == number)] for number in np.unique(text.page[learning]))
    stream = syllable_key.Stream(chains, found.sizes)
    if view.form == "K" and view.top:
        stream = stream.only([syllable_key.commonest(stream.counts[0], view.top)])
    return stream


def planted_score(found: Columns, truth: Sequence[str], view: View) -> float:
    """
    The score of the planted key on the learning stream of a plant, in bits: a symbol reads the value it was
    written with (a syllable, or its onset and its rhyme); a value the key cannot name is given the commonest one,
    so the number is a floor of what the planted key scores.
    """
    searched, _, layout = models(view)
    stream = learning_stream(found, view)
    wanted = [truth] if view.form == "K" else list(zip(*[syllable_key.parts(syllable) for syllable in truth]))
    key = []
    for g, names in enumerate(layout.names):
        number = {name: at for at, name in enumerate(names)}
        chosen = np.zeros(found.sizes[g], dtype=np.int64)
        chosen[found.tokens[:, g]] = [number.get(value, 0) for value in wanted[g]]
        key.append(chosen)
    return syllable_key.score(stream, key, searched, layout)


def judged(found: Read, learned: syllable_key.Model) -> Judged:
    """
    The held-out part of a reading by the measures of the module (Judged), the syllables and G by the learned
    model of the view (models(view)[1]); nan with fewer than three letters.
    """
    sections, gain, read_words = [], 0.0, 0
    for number in np.unique(found.page[found.held]):
        ids = found.every[found.held & (found.page == number)]
        if not (ids >= 0).any():
            continue

        sections.append([tuple(map(int, letters)) or None for letters in syllable_key.letters_of(ids, learned)])
        for run in np.split(ids, np.flatnonzero(ids < 0)):
            run = run[run >= 0]
            gain += learned.bits(run) - learned.unigram_bits(run)
            read_words += len(run)

    reading = decrypt.Reading(sections)
    count = reading.letters() if sections else 0
    if count < 3:
        return Judged(float("nan"), float("nan"), float("nan"), float("nan"), count, "")

    solution = decrypt.solve(reading, shifts=False)
    split = decrypt.segment(solution, reading)
    forms = decrypt.form_bits()
    long_forms = sum(len(w) for section in split.words for w in section if w in forms and len(w) >= LONG_FORM)
    latin = " / ".join(" ".join(word or "?" for word in section) for section in solution.text(reading))
    return Judged(solution.per_letter, split.covered, long_forms / count, gain / max(1, read_words), count, latin)


def null_text(text: pair.Text, kind: str, rng: np.random.Generator) -> pair.Text:
    """
    A text under a null (module, Nulls).

    Raises:
        ValueError: An unknown null.
    """
    if kind in ("line", "adjust"):
        return text.with_words(text.name, unit.null_source(text, kind, rng))
    if kind == "seam":
        keys = [(int(page), word[0], word[-1]) for page, word in zip(text.page, text.units)]
        return text.with_words(text.name, dealt_values.dealt(dealt_values.numbered(keys), rng).source)
    if kind == "band":
        counts = collections.Counter(text.units)
        bands = np.array([counts[word].bit_length() for word in text.units], dtype=np.int64)
        return text.with_words(text.name, dealt_values.dealt(bands, rng).source)
    raise ValueError(f"unknown null {kind!r}")


def planted(shape: pair.Text, view: View, seed: int) -> Plant:
    """A language written by the rule of a view on the shape of a stretch with its words (module, Plant)."""
    rng = streams.np_rng(SEED, "plant", shape.name, str(view), seed)
    plain = syllable_key.plain(view.language, view.across, 2 * len(shape), SKIP + 977 * seed)
    if view.form == "K":
        return planted_catalogue(shape, plain, rng)
    return planted_structured(shape, plain, rng)


def planted_catalogue(shape: pair.Text, plain: Sequence[str], rng: np.random.Generator) -> Plant:
    words = collections.Counter(shape.units)
    of_word = given(words, collections.Counter(plain[: len(shape)]))
    writers = collections.defaultdict(list)
    for word, syllable in of_word.items():
        writers[syllable].append(word)

    units, truth, tried = [], [], 0
    for syllable in plain:
        if len(units) == len(shape):
            break
        tried += 1
        if syllable in writers:
            units.append(drawn(writers[syllable], words, rng))
            truth.append(syllable)
    return Plant(with_units(shape, units), tuple(truth), 1.0 - len(units) / max(1, tried), 0.0, len(set(truth)))


def planted_structured(shape: pair.Text, plain: Sequence[str], rng: np.random.Generator) -> Plant:
    words = collections.Counter(shape.units)
    stems = collections.Counter(edit_digits.stem(word) for word in shape.units)
    edits = collections.Counter(edit_digits.edit(word) for word in shape.units)
    split = [syllable_key.parts(syllable) for syllable in plain[: len(shape)]]
    of_stem = given(stems, collections.Counter(onset for onset, _ in split))
    of_edit = given(edits, collections.Counter(rhyme for _, rhyme in split))
    stems_of, edits_of, words_of = (collections.defaultdict(list) for _ in range(3))
    for stem, onset in of_stem.items():
        stems_of[onset].append(stem)
    for edit, rhyme in of_edit.items():
        edits_of[rhyme].append(edit)
    for word in words:
        stem, edit = edit_digits.stem(word), edit_digits.edit(word)
        if stem in of_stem and edit in of_edit:
            words_of[of_stem[stem], of_edit[edit]].append(word)

    units, truth, tried, new = [], [], 0, 0
    for syllable in plain:
        if len(units) == len(shape):
            break
        tried += 1
        onset, rhyme = syllable_key.parts(syllable)
        if onset not in stems_of or rhyme not in edits_of:
            continue

        if (onset, rhyme) in words_of:
            units.append(drawn(words_of[onset, rhyme], words, rng))
        else:
            made = made_anew(stems_of[onset], edits_of[rhyme], stems, edits, rng)
            if made is None:
                continue

            units.append(made)
            new += 1
        truth.append(syllable)
    written = max(1, len(units))
    return Plant(
        with_units(shape, units), tuple(truth), 1.0 - len(units) / max(1, tried), new / written, len(set(truth))
    )


def given(symbols: collections.Counter, values: collections.Counter) -> dict[Hashable, Hashable]:
    """
    Every symbol given to a value so that the symbols of a value are together about as common as the value: the
    commonest symbol first, to the value that lacks most (a value still without a symbol before any other).
    """
    lacking = {value: float(count) for value, count in values.items()}
    bare = set(lacking)
    out = {}
    for symbol, count in symbols.most_common():
        pool = bare or lacking
        value = max(pool, key=lambda v: (lacking[v], str(v)))
        out[symbol] = value
        lacking[value] -= count
        bare.discard(value)
    return out


def made_anew(
    stems: Sequence[edit_digits.Units],
    edits: Sequence[edit_digits.Edit],
    stem_counts: collections.Counter,
    edit_counts: collections.Counter,
    rng: np.random.Generator,
) -> edit_digits.Units | None:
    """A word put together from one of the stems and one of the edits, drawn by their counts; None after COMPOSE_TRIES draws that do not go together."""
    for _ in range(COMPOSE_TRIES):
        made = put_together(drawn(stems, stem_counts, rng), drawn(edits, edit_counts, rng))
        if made is not None:
            return made
    return None


def drawn(pool: Sequence[Hashable], counts: collections.Counter, rng: np.random.Generator) -> Hashable:
    weights = np.array([counts[item] for item in pool], dtype=float)
    return pool[int(rng.choice(len(pool), p=weights / weights.sum()))]


def put_together(stem: edit_digits.Units, edit: edit_digits.Edit) -> edit_digits.Units | None:
    """
    A word with a stem and an edit the stretch does not have together (module, Plant: S, `new`): the prefix, the
    stem with its `e`s made as many as the edit says (the run before the ending when the stem shows none) and the
    ending in place of the stem's last `y` / `ain`. None when the word made does not come apart into that stem
    and that edit again (box.battery.edit_digits).
    """
    prefix = {"qo": ("q", "o"), "o": ("o",), "y": ("y",)}.get(edit.prefix, ())
    ending = {"dy": ("d", "y"), "y": ("y",), "aiin": ("aiin",), "ain": ("ain",)}.get(edit.ending, ())
    body = list(stem[:-1] if ending and stem[-1] in ("y", "ain") else stem)
    more = edit.e - body.count("e")
    if more < 0:
        return None
    where = body.index("e") if "e" in body else len(body)
    made = (*prefix, *body[:where], *(("e",) * more), *body[where:], *ending)
    if not made or edit_digits.stem(made) != stem or edit_digits.edit(made) != edit:
        return None
    return made


def with_units(shape: pair.Text, units: Sequence[edit_digits.Units]) -> pair.Text:
    """The shape with other words at its places (their written form the units run together)."""
    kept = len(units)
    return pair.Text(
        f"{shape.name} plant",
        shape.pages,
        tuple(units),
        tuple("".join(word) for word in units),
        shape.loci[:kept],
        shape.page[:kept],
        shape.paragraph[:kept],
        shape.line[:kept],
    )


def syllables_back(found: Read, truth: Sequence[str], view: View) -> float:
    """The share of the held-out words of a plant read as the syllable written there."""
    searched, _, _ = models(view)
    names = [*searched.syllables, ""]
    held = np.flatnonzero(found.held)
    return float(np.mean([names[found.every[at]] == truth[at] for at in held])) if len(held) else float("nan")


def profile(text: pair.Text, against: pair.Text | None = None) -> dict[str, float]:
    """
    What a plant is held against the manuscript by: state_common.profile (kinds of word, the same word and the same
    stem next to each other, the seam), the entropy of the word, the kinds of stem and of edit, and the share of
    the pairs of words two apart in a line with the same class of stem (I444: a tall sign / `ch` `sh` / other).
    """
    out = state.profile(text, against)
    counts = np.array(list(collections.Counter(text.units).values()), dtype=float)
    stems = [edit_digits.stem(word) for word in text.units]
    classes = np.array([0 if s[0] in edit_digits.TALL else 1 if s[0] in ("ch", "sh") else 2 for s in stems])
    two_apart = text.line[2:] == text.line[:-2]
    out["word_bits"] = round(float(-(counts / counts.sum() * np.log2(counts / counts.sum())).sum()), 3)
    out["stems"] = len(set(stems))
    out["edits"] = len({edit_digits.edit(word) for word in text.units})
    out["class_two_apart"] = round(
        float(((classes[2:] == classes[:-2]) & two_apart).sum() / max(1, two_apart.sum())), 4
    )
    return out
