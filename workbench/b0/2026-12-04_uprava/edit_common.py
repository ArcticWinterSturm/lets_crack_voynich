"""
How many bits of choice are left in the ADJUSTMENT of a word (prefix, runs of `e`, ending) among words of the same
stem, once everything around the word that predicts it is taken off? The word as stem and adjustment, the conditions,
the held-out estimate, the planted texts and the cut of a natural language. Shared by edit_capacity.py, edit_show.py
and test_edit_common.py.

Word        (stem N4, prefix, e, ending) by stem_common (imported, not written again), on the first reading of a
            word of box.sources: prefix = what N1 cuts (`-` none, `o`, `qo`, `y`); e = the lengths of all runs of
            `e` of the word after the prefix, in order (`-` none, `1`, `2`, `1,2` ...); ending = the ending N4 joins
            without its `e` (`-` none, `y`, `dy`, `aiin`, `ain`). The `e` before a last `y` counts in e, not in the
            ending, so the three do not overlap.
Conditions  six groups, taken in this fixed order and each alone on top of the stem:
              SURROUNDINGS
              stem        the stem N4 and its shape: its first unit (the head), its last unit, whether it has an
                          `e`, its length. The shape says which adjustments a stem takes also where the stem itself
                          was not seen on the other pages. Every later group also carries its values together with
                          the stem and with the shape.
              place       first / last / inside / only word of the line, the third of the line, both together
              first line  the line is the first of its paragraph
              page        ADAPTIVE: only what the EARLIER LINES of the same page say. Per component the share of
                          each of its six most frequent values among (a) all words of the earlier lines of the page,
                          (b) all words of the earlier lines of the paragraph, (c) the words of the earlier lines of
                          the page with the same head, (d) with the same stem; a mark where there is none. The model
                          learns on other pages how to use these shares; on a held-out page it sees only its own
                          earlier lines. Nothing of the line of the word itself.
              EARLIER CIPHERTEXT (a state, not surroundings, for a cipher whose state is the sign just written)
              seam        the last unit of the word before and the first unit of the word after in the line
              previous    the adjustment of the word before in the line (marked when it has the same stem) and of the
                          nearest earlier word of the line with the same head
Measure     bits per word left of a component: the cross-entropy of a multinomial logistic model (L2, sklearn,
            one thread) on HELD-OUT PAGES, pages dealt into five folds in turn. Not a plug-in entropy. A value of
            a condition (a stem, a stem at a place ...) the text has fewer than five times is dropped: it cannot
            be learned. A condition cannot make the estimate worse: for every set the model taken is the best on
            the validation fold among the set and the sets before it in the order (for a set `alone`: the stem
            alone), so a group without information leaves the bits where they were instead of adding noise. The strength
            of L2 is chosen among four on one fold and kept. The whole adjustment by the chain rule: prefix,
            e given the prefix, ending given both; so the three sum exactly and the information the components
            share after conditioning is (sum of the three alone) - (chain).
Upper bound the same with the stem alone.
Plants      texts of the words and shape of a hand: every word keeps its stem and gets one of the adjustments its
            stem takes (a grid of 4 prefixes, runs of 1 or 2 `e`, 6 endings on `y` or 2 on `aiin`, kept where the
            stem and the parts come back). `environment`: the adjustment is a function of place and first line;
            `previous`: of the last unit of the word before and the place; `message`: drawn uniformly, a known
            entropy; `half`: a coin between `environment` and `message`; `page`: every page has a wanted adjustment
            followed at 0.7. The planted entropy is computed exactly from the options of every word.
Language    a text of a natural language laid on the lines, paragraphs and pages of a hand; stem = the word without
            its ending, adjustment = the ending alone. `suffix`: the longest of a list of inflectional endings with
            at least two letters left; `cut`: the last two letters of a word of four or more, the last one of a word
            of three. The same conditions and the same code.
Merged      what N4 merges for the stem (prefix, runs of `e`, `f` = `p`, `aiin` = `ain`, the endings on `y`); the
            first reading of a word; `f` / `p` is in neither the stem nor the adjustment.
"""

from __future__ import annotations

import math
import random
import warnings
import functools
import itertools
import collections
from dataclasses import dataclass
from collections.abc import Callable

import numpy as np
from scipy import sparse
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression

import stem_common as stems
from box import sources

Units = tuple[str, ...]
LEVEL = "N4"
COMPONENTS = ("prefix", "e", "ending")
GROUPS = ("stem", "place", "first line", "page", "seam", "previous")
SURROUNDINGS = ("stem", "place", "first line", "page")
UPPER = "stem"
AFTER_SURROUNDINGS = "+page"
AFTER_ALL = "+previous"
IN_ORDER = {
    "none": (),
    "stem": ("stem",),
    "+place": ("stem", "place"),
    "+first line": ("stem", "place", "first line"),
    "+page": ("stem", "place", "first line", "page"),
    "+seam": ("stem", "place", "first line", "page", "seam"),
    "+previous": ("stem", "place", "first line", "page", "seam", "previous"),
}
ALONE = {f"stem & {group}": ("stem", group) for group in GROUPS[2:]}
SETS = {**IN_ORDER, **ALONE}
CHAIN_SETS = (UPPER, AFTER_SURROUNDINGS, AFTER_ALL)
FOLDS = 5
STRENGTHS = (0.01, 0.05, 0.3, 2.0)
ITERATIONS = 150
RARE = 5
TOP_VALUES = 6
WHEEL_RINGS = (1, 3, 4)
PREFIXES: tuple[Units, ...] = ((), ("o",), ("q", "o"), ("y",))
CORE_RUNS = (1, 2)
Y_ENDINGS: tuple[Units, ...] = (
    ("y",),
    ("d", "y"),
    ("e", "y"),
    ("e", "d", "y"),
    ("e", "e", "y"),
    ("e", "e", "d", "y"),
)
A_ENDINGS: tuple[Units, ...] = (("aiin",), ("ain",))
PLANT_KINDS = ("environment", "previous", "message", "half", "page")
PAGE_FOLLOWS = 0.7
LATIN_SUFFIXES = (
    "ibus orum arum erunt untur antur entur atur etur itur ntur mus tis tur unt ant ent int ium us um is as os es ae"
    " am em it at et ur re ri nt or a e i o u s m t"
).split()
ITALIAN_SUFFIXES = "mente zione zioni ando endo ato ata ati ate uto uta ito ita are ere ire ano ono a e i o".split()
SUFFIXES = {"latin": LATIN_SUFFIXES, "italian": ITALIAN_SUFFIXES}


@dataclass(frozen=True)
class Token:
    page: str
    paragraph: int
    line: int
    place: int
    length: int
    first_line: bool
    locus: str
    written: str
    units: Units
    stem: Units
    parts: tuple[str, ...]


@dataclass(frozen=True)
class Corpus:
    name: str
    components: tuple[str, ...]
    tokens: tuple[Token, ...]

    def lines(self) -> list[list[Token]]:
        return [list(found) for _, found in itertools.groupby(self.tokens, key=lambda token: token.line)]


@dataclass
class Cascade:
    """
    Per (target, set of conditions) the held-out bits of every word; the fold of every word; `used` = the set whose
    model was taken (the set itself, or a smaller one that predicted the validation fold better).
    """

    corpus: Corpus
    fold: np.ndarray
    loss: dict[tuple[str, str], np.ndarray]
    guess: dict[tuple[str, str], list[tuple[str, float, float]]]
    used: dict[tuple[str, str], str]

    def whole(self, name: str) -> np.ndarray:
        """The bits of the whole adjustment under a set of conditions, by the chain rule."""
        return sum(self.loss[target, name] for target in chain_targets(self.corpus.components))

    def bits(self, target: str, name: str, mask: np.ndarray | None = None) -> float:
        found = self.whole(name) if target == "whole" else self.loss[target, name]
        return float(found.mean() if mask is None else found[mask].mean()) if len(found) else math.nan

    def fold_shares(self, target: str, name: str, mask: np.ndarray | None = None) -> list[float]:
        """Per fold the bits left under `name` over the bits left under the stem alone."""
        out = []
        for k in range(FOLDS):
            chosen = self.fold == k if mask is None else (self.fold == k) & mask
            if not chosen.any():
                continue
            out.append(self.bits(target, name, chosen) / self.bits(target, UPPER, chosen))
        return out


def parts_of(units: Units) -> tuple[str, str, str]:
    """A word as (prefix, e, ending) of the module docstring, from stem_common.adjustment."""
    found = stems.adjustment(units)
    return (found.prefix or "-", ",".join(str(run) for run in found.e_runs) or "-", found.ending.lstrip("e") or "-")


def token_of(
    units: Units, written: str, page: str, paragraph: int, line: int, place: int, length: int, first: bool, locus: str
) -> Token:
    return Token(
        page, paragraph, line, place, length, first, locus, written, units, stems.stem(units, LEVEL), parts_of(units)
    )


def manuscript_corpus(name: str, text: sources.manuscript.Text) -> Corpus:
    """The pages of box.sources as tokens; empty lines are dropped, the first reading of every word."""
    tokens = []
    paragraph = line = 0
    for page in text:
        for lines in page.paragraphs:
            kept = [found for found in lines if found]
            for number, words in enumerate(kept):
                for place, word in enumerate(words):
                    units = tuple(word.readings()[0])
                    tokens.append(
                        token_of(
                            units, word.written, page.name, paragraph, line, place, len(words), number == 0, word.locus
                        )
                    )
                line += 1
            paragraph += 1
    return Corpus(name, COMPONENTS, tuple(tokens))


@functools.cache
def wheel_stems() -> frozenset[Units]:
    return frozenset(found for ring in WHEEL_RINGS for found in stems.ring_stems(ring, LEVEL))


def wheel_mask(corpus: Corpus) -> np.ndarray:
    return np.array([token.stem in wheel_stems() for token in corpus.tokens], dtype=bool)


def babble_mask(corpus: Corpus) -> np.ndarray:
    """The second word of two consecutive words of a line with the same stem."""
    out = np.zeros(len(corpus.tokens), dtype=bool)
    for at, (before, token) in enumerate(itertools.pairwise(corpus.tokens), start=1):
        out[at] = before.line == token.line and before.stem == token.stem
    return out


def place_class(token: Token) -> str:
    if token.length == 1:
        return "only"
    if token.place == 0:
        return "first"
    return "last" if token.place == token.length - 1 else "inside"


def third(token: Token) -> int:
    return min(2, 3 * token.place // token.length)


def one_hot(keys: list[tuple]) -> sparse.csr_matrix:
    """Rows = words, columns = the keys the text has RARE times or more; a word may carry several keys."""
    counts = collections.Counter(key for found in keys for key in found)
    number: dict[object, int] = {}
    rows, columns = [], []
    for row, found in enumerate(keys):
        for key in found:
            if counts[key] < RARE:
                continue
            rows.append(row)
            columns.append(number.setdefault(key, len(number)))
    data = np.ones(len(rows))
    return sparse.csr_matrix((data, (rows, columns)), shape=(len(keys), max(1, len(number))))


def stem_group(corpus: Corpus) -> sparse.csr_matrix:
    return one_hot([(("stem", token.stem), ("head", token.stem[0]), *shape_keys(token)) for token in corpus.tokens])


def shape_of(token: Token) -> tuple:
    """What of a stem says which adjustments it takes: its head, its last unit and whether it has an `e`."""
    return (token.stem[0], token.stem[-1], "e" in token.stem)


def shape_keys(token: Token) -> tuple[tuple, ...]:
    return (
        ("tail", token.stem[-1]),
        ("has e", "e" in token.stem),
        ("shape", shape_of(token)),
        ("size", min(len(token.stem), 5)),
    )


def place_group(corpus: Corpus) -> sparse.csr_matrix:
    keys = []
    for token in corpus.tokens:
        where = place_class(token)
        both = (where, third(token))
        keys.append(
            (
                ("class", where),
                ("third", both[1]),
                ("both", both),
                ("shape", shape_of(token), both),
                ("stem", token.stem, both),
            )
        )
    return one_hot(keys)


def first_line_group(corpus: Corpus) -> sparse.csr_matrix:
    keys = []
    for token in corpus.tokens:
        flag = token.first_line
        both = (flag, place_class(token), third(token))
        keys.append((("flag", flag), ("place", both), ("shape", shape_of(token), both), ("stem", token.stem, both)))
    return one_hot(keys)


def top_values(corpus: Corpus) -> list[tuple[str, ...]]:
    return [
        tuple(
            value for value, _ in collections.Counter(token.parts[c] for token in corpus.tokens).most_common(TOP_VALUES)
        )
        for c in range(len(corpus.components))
    ]


def page_group(corpus: Corpus) -> sparse.csr_matrix:
    """The adaptive page (module, Conditions): the shares of values in the earlier lines of the page and paragraph."""
    values = top_values(corpus)
    width = sum(len(found) for found in values) + 1
    out = np.zeros((len(corpus.tokens), 4 * width))
    seen: dict[tuple, collections.Counter] = {}
    at = 0
    page = paragraph = None
    for line in corpus.lines():
        if line[0].page != page:
            seen = {}
            page = line[0].page
        if line[0].paragraph != paragraph:
            seen = {key: found for key, found in seen.items() if key[0] != "paragraph"}
            paragraph = line[0].paragraph
        for token in line:
            histories = (("page",), ("paragraph",), ("head", token.stem[0]), ("stem", token.stem))
            for h, key in enumerate(histories):
                out[at, h * width : (h + 1) * width] = shares_row(seen.get(key), values)
            at += 1
        for token in line:
            for key in (("page",), ("paragraph",), ("head", token.stem[0]), ("stem", token.stem)):
                seen.setdefault(key, collections.Counter()).update(enumerate(token.parts))
    return sparse.csr_matrix(out)


def shares_row(seen: collections.Counter | None, values: list[tuple[str, ...]]) -> list[float]:
    """Per component and top value its share among the words seen, then 1 when none was seen."""
    if not seen:
        return [0.0] * sum(len(found) for found in values) + [1.0]

    out = []
    for c, found in enumerate(values):
        total = sum(count for (component, _), count in seen.items() if component == c)
        out.extend(seen[c, value] / total for value in found)
    return [*out, 0.0]


def seam_group(corpus: Corpus) -> sparse.csr_matrix:
    keys = []
    for line in corpus.lines():
        for at, token in enumerate(line):
            before = line[at - 1].units[-1] if at else "|"
            after = line[at + 1].units[0] if at + 1 < len(line) else "|"
            keys.append(
                (
                    ("before", before),
                    ("after", after),
                    ("before place", before, place_class(token)),
                    ("before shape", before, place_class(token), shape_of(token)),
                    ("before stem", before, token.stem),
                    ("after tail", after, token.stem[-1]),
                )
            )
    return one_hot(keys)


def previous_group(corpus: Corpus) -> sparse.csr_matrix:
    keys = []
    for line in corpus.lines():
        of_head: dict[str, Token] = {}
        for at, token in enumerate(line):
            found: list[tuple] = []
            if at:
                before = line[at - 1]
                found += [("before", c, value) for c, value in enumerate(before.parts)]
                if before.stem == token.stem:
                    found += [("same stem", c, value) for c, value in enumerate(before.parts)]
            if token.stem[0] in of_head:
                found += [("same head", c, value) for c, value in enumerate(of_head[token.stem[0]].parts)]
            keys.append(tuple(found))
            of_head[token.stem[0]] = token
    return one_hot(keys)


BUILDERS: dict[str, Callable[[Corpus], sparse.csr_matrix]] = {
    "stem": stem_group,
    "place": place_group,
    "first line": first_line_group,
    "page": page_group,
    "seam": seam_group,
    "previous": previous_group,
}


def given_group(corpus: Corpus, given: tuple[int, ...]) -> sparse.csr_matrix:
    """The components of the word itself that a chain target is conditioned on."""
    keys = []
    for token in corpus.tokens:
        found: list[tuple] = [("all", tuple(token.parts[c] for c in given))]
        for c in given:
            found += [("part", c, token.parts[c]), ("shape", shape_of(token), c, token.parts[c])]
        keys.append(tuple(found))
    return one_hot(keys)


def chain_targets(components: tuple[str, ...]) -> tuple[str, ...]:
    """`prefix`, `e | prefix`, `ending | prefix, e`: the targets whose bits sum to the whole adjustment."""
    return tuple(name if not c else f"{name} | {', '.join(components[:c])}" for c, name in enumerate(components))


def page_folds(corpus: Corpus) -> np.ndarray:
    """Pages in the order of the text, dealt into FOLDS folds in turn."""
    number: dict[str, int] = {}
    return np.array([number.setdefault(token.page, len(number)) % FOLDS for token in corpus.tokens])


def fitted(x: sparse.csr_matrix, y: np.ndarray, classes: int, strength: float) -> LogisticRegression:
    """A multinomial logistic model; one empty row per class is added so that every class is known."""
    padded = sparse.vstack([x, sparse.csr_matrix((classes, x.shape[1]))], format="csr")
    model = LogisticRegression(C=strength, max_iter=ITERATIONS, tol=1e-3)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        model.fit(padded, np.concatenate([y, np.arange(classes)]))
    return model


def held_out(x: sparse.csr_matrix, y: np.ndarray, fold: np.ndarray, classes: int) -> tuple[np.ndarray, float]:
    """
    The probability of every class for every word, from a model that did not see the fold of the word.

    Args:
        x: The conditions, one row per word.
        y: The class of every word, 0 .. classes - 1.
        fold: The fold of every word.
        classes: The number of classes.

    Returns:
        [word][class] the probability, and the bits per word on the validation fold. The strength of L2 is the
        best of STRENGTHS on fold 1 from a model of folds 2 and above, then kept for all folds; the validation
        bits are those of that strength.
    """
    if classes == 1:
        return np.ones((len(y), 1)), 0.0

    inner, valid = fold >= 2, fold == 1
    scores = []
    for strength in STRENGTHS:
        found = fitted(x[inner], y[inner], classes, strength).predict_proba(x[valid])
        scores.append(-np.log2(found[np.arange(valid.sum()), y[valid]]).mean())
    strength = STRENGTHS[int(np.argmin(scores))]

    out = np.zeros((len(y), classes))
    for k in range(FOLDS):
        test = fold == k
        if test.any():
            out[test] = fitted(x[~test], y[~test], classes, strength).predict_proba(x[test])
    return out, float(min(scores))


def cascade(
    corpus: Corpus, sets: tuple[str, ...] = tuple(SETS), chain: tuple[str, ...] = CHAIN_SETS, guesses: bool = False
) -> Cascade:
    """
    The held-out bits of every component under every set of conditions named, and of the chain targets under `chain`.

    Args:
        corpus: The text.
        sets: Names of SETS.
        chain: The sets (among `sets`) under which the whole adjustment is measured by the chain rule.
        guesses: Keep per word the most probable value, its probability and the probability of the written one.
    """
    fold = page_folds(corpus)
    groups = {name: BUILDERS[name](corpus) for name in GROUPS if any(name in SETS[found] for found in sets)}
    empty = sparse.csr_matrix((len(corpus.tokens), 1))
    out = Cascade(corpus, fold, {}, {}, {})
    targets = chain_targets(corpus.components)
    for c, component in enumerate(corpus.components):
        labels = sorted({token.parts[c] for token in corpus.tokens})
        y = np.array([labels.index(token.parts[c]) for token in corpus.tokens])
        measured: dict[tuple[str, str], tuple[np.ndarray, float]] = {}
        for name in sets:
            base = sparse.hstack([empty, *(groups[group] for group in SETS[name])], format="csr")
            measured[component, name] = held_out(base, y, fold, len(labels))
            if c and name in chain:
                x = sparse.hstack([base, given_group(corpus, tuple(range(c)))], format="csr")
                measured[targets[c], name] = held_out(x, y, fold, len(labels))

        for target, name in measured:
            best = min(
                (smaller for smaller in smaller_sets(name) if (target, smaller) in measured),
                key=lambda smaller: measured[target, smaller][1],
            )
            found = measured[target, best][0]
            out.used[target, name] = best
            out.loss[target, name] = -np.log2(found[np.arange(len(y)), y])
            if guesses:
                top = found.argmax(axis=1)
                out.guess[target, name] = [
                    (labels[b], float(row[b]), float(row[own])) for row, b, own in zip(found, top, y)
                ]
    return out


def smaller_sets(name: str) -> tuple[str, ...]:
    """A set of conditions and the sets it contains in the fixed order (for a set `alone`: the stem alone)."""
    if name in ALONE:
        return (name, UPPER)
    ordered = tuple(IN_ORDER)
    return ordered[: ordered.index(name) + 1][::-1]


def with_e(core: Units, run: int) -> Units:
    out: list[str] = []
    for unit, found in itertools.groupby(core):
        out.extend([unit] * (run if unit == "e" else len(list(found))))
    return tuple(out)


@functools.cache
def options(units: Units) -> dict[tuple[int, int, int], tuple[Units, tuple[str, str, str]]]:
    """
    The adjustments the stem of a word takes: per place of the grid (prefix, run, ending) the word and its parts.

    Only the places where the word built has the stem of the word given and parts no other place has. A word with
    no free place has the one option (0, 0, 0): itself.
    """
    _, rest = stems.split_prefix(units)
    core, ending = stems.split_ending(rest)
    prefixes = PREFIXES if rest[0] in stems.OPENERS else ((),)
    runs = CORE_RUNS if "e" in core else (0,)
    endings = Y_ENDINGS if ending and ending[-1] == "y" else A_ENDINGS if ending else ((),)
    stem = stems.stem(units, LEVEL)
    out: dict[tuple[int, int, int], tuple[Units, tuple[str, str, str]]] = {}
    taken = set()
    for (p, prefix), (r, run), (g, end) in itertools.product(enumerate(prefixes), enumerate(runs), enumerate(endings)):
        word = (*prefix, *with_e(core, run), *end)
        parts = parts_of(word)
        if stems.stem(word, LEVEL) == stem and parts not in taken:
            taken.add(parts)
            out[p, r, g] = (word, parts)
    return out or {(0, 0, 0): (units, parts_of(units))}


def wanted_option(found: dict, wish: tuple[int, int, int]) -> tuple[int, int, int]:
    """The option a wish (a place of the full grid) picks for a word: the wish folded onto the grid of the word."""
    sizes = [max(key[d] for key in found) + 1 for d in range(3)]
    folded = tuple(wish[d] % sizes[d] for d in range(3))
    return folded if folded in found else min(found)


def entropy(weights: collections.Counter) -> float:
    total = sum(weights.values())
    return -sum(w / total * math.log2(w / total) for w in weights.values() if w)


def option_entropies(found: dict, wished: tuple[int, int, int], free: float) -> dict[str, float]:
    """The entropy of the parts and of the whole when the wished option has 1 - free and the rest is uniform."""
    weight = {key: free / len(found) + (1 - free) * (key == wished) for key in found}
    out = {"whole": entropy(collections.Counter(weight))}
    for c, name in enumerate(COMPONENTS):
        of_part: collections.Counter = collections.Counter()
        for key, w in weight.items():
            of_part[found[key][1][c]] += w
        out[name] = entropy(of_part)
    return out


def planted(kind: str, shape: Corpus, rng: random.Random) -> tuple[Corpus, dict[str, float]]:
    """
    A text of the words and shape of `shape` with the adjustment of every word set anew (module, Plants).

    Returns:
        The text, and the planted entropy in bits per word of every component and of the whole adjustment, given
        everything the adjustment was made of. For `previous` it is given the earlier ciphertext (0) and nothing is
        known given the surroundings alone; for `page` it is given the wish of the page, which no model sees.

    Raises:
        ValueError: An unknown kind.
    """
    if kind not in PLANT_KINDS:
        raise ValueError(f"unknown plant {kind!r}: one of {', '.join(PLANT_KINDS)}")

    free = {"environment": 0.0, "previous": 0.0, "message": 1.0, "half": 0.5, "page": 1 - PAGE_FOLLOWS}[kind]
    wishes: dict[tuple, tuple[int, int, int]] = {}
    sums: collections.Counter = collections.Counter()
    tokens: list[Token] = []
    for token in shape.tokens:
        found = options(token.units)
        before = tokens[-1].units[-1] if token.place else "|"
        key = {
            "previous": (before, place_class(token)),
            "page": (token.page,),
        }.get(kind, (place_class(token), third(token), token.first_line))
        if key not in wishes:
            wishes[key] = (rng.randrange(len(PREFIXES)), rng.randrange(len(CORE_RUNS)), rng.randrange(len(Y_ENDINGS)))
        wished = wanted_option(found, wishes[key])
        chosen = rng.choice(sorted(found)) if rng.random() < free else wished
        sums.update(option_entropies(found, wished, free))
        units = found[chosen][0]
        tokens.append(
            token_of(
                units,
                "".join(units),
                token.page,
                token.paragraph,
                token.line,
                token.place,
                token.length,
                token.first_line,
                token.locus,
            )
        )
    truth = {name: total / len(tokens) for name, total in sums.items()}
    return Corpus(f"{kind} on {shape.name}", COMPONENTS, tuple(tokens)), truth


def suffix_split(word: str, suffixes: list[str]) -> tuple[str, str]:
    """The stem and the longest listed ending that leaves at least two letters; no ending otherwise."""
    for suffix in sorted(suffixes, key=len, reverse=True):
        if word.endswith(suffix) and len(word) - len(suffix) >= 2:
            return word[: -len(suffix)], suffix
    return word, ""


def cut_split(word: str) -> tuple[str, str]:
    """The last two letters of a word of four or more, the last one of a word of three, none of a shorter one."""
    size = 2 if len(word) >= 4 else 1 if len(word) == 3 else 0
    return (word[:-size], word[-size:]) if size else (word, "")


def language_corpus(name: str, words: list[str], shape: Corpus, split: Callable[[str], tuple[str, str]]) -> Corpus:
    """
    A running text laid on the lines, paragraphs and pages of `shape`, every word as stem and ending.

    Raises:
        ValueError: A text shorter than the shape.
    """
    if len(words) < len(shape.tokens):
        raise ValueError(f"{name}: {len(words)} words, the shape needs {len(shape.tokens)}")

    tokens = []
    for word, slot in zip(words, shape.tokens):
        stem, ending = split(word)
        tokens.append(
            Token(
                slot.page,
                slot.paragraph,
                slot.line,
                slot.place,
                slot.length,
                slot.first_line,
                slot.locus,
                word,
                tuple(word),
                tuple(stem),
                (ending or "-",),
            )
        )
    return Corpus(name, ("ending",), tuple(tokens))
