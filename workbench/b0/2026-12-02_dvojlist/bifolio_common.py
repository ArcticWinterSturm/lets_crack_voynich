"""
Shared parts of the bifolium mirror probe: the quantities of a page, the binding, the statistic and its null, the plants.

Reading   box.sources, the canonical reading (his reading where it exists, ZL elsewhere): `ch` and `sh` are signs of the
          wheel (one unit each), a bench with a gallows is its own unit, the `a` family one unit (`ain`, `aiin` ...).
Binding   analysis.stranka.bifolio_page_memory.bind(): ZL's page variables $Q (quire), $B (bifolium in the quire) and
          $F (leaf); the same map I209 stands on. Quire N (the rosettes foldout) is left out there.
Quantity  of a page, a ratio num / den over its words (NaN under MIN_DEN):
            i_mean    mean number of `i` over the units `ain`, `aiin`, `aiiin` (every such unit of every word);
            i_any     the same over every `a` unit with an `i` (`air`, `aiir` ... too; the second reading's definition);
            ch_share  words with a unit `ch` / (words with `ch` + words with `sh`); a word with both counts on both sides;
            k_share   words with a unit `k` / (words with `k` + words with `t`), benches not counted;
            e_mean    mean number of units `e` a word;
            n_words   the number of words.
          A pair quantity ("pair:chedy/shedy") is the share of the first type among the two, pooled over the leaf.
          Adjusted quantities (adjusted_columns): the page's excess over what its own skeletons give in the quire, and
          that expectation itself (the vocabulary part).
Statistic mirror(): inside a quire the leaves of its complete bifolia are standardised (mean 0, sd 1 over those
          leaves), r = the mean over all bifolia of all quires of z(leaf) * z(conjugate leaf): a pooled intraclass
          correlation of conjugate leaves. With two columns a leaf (recto, verso) the products pair the same side
          (recto with recto) or the same face of the flat sheet (recto with verso).
Null      the leaves dealt anew inside their quire (recto and verso of a leaf stay together), DRAWS times; p is one
          sided, (1 + draws with r >= observed) / (1 + draws).
"""

from __future__ import annotations

import re
import math
import random
import collections
from dataclasses import replace
from dataclasses import dataclass
from collections.abc import Callable
from collections.abc import Iterable

import numpy as np

from box import sources

MIN_DEN = 5
DRAWS = 10000
MIN_BIFOLIA = 3
I_UNIT = re.compile(r"^ai+n$")
I_ANY_UNIT = re.compile(r"^ai+[nrlm]$")
VARIABLES = ("i_mean", "ch_share", "e_mean", "k_share", "n_words")
CH_PAIRS = (("chedy", "shedy"), ("chey", "shey"), ("chol", "shol"), ("cheey", "sheey"), ("chdy", "shdy"))
I_PAIRS = (("daiin", "dain"), ("qokaiin", "qokain"), ("okaiin", "okain"), ("aiin", "ain"), ("otaiin", "otain"))
SLOT = "*"

Column = dict[str, float]
Counts = dict[str, tuple[float, float]]


@dataclass(frozen=True)
class Token:
    units: tuple[str, ...]
    first_line: bool

    @property
    def word(self) -> str:
        return "".join(self.units)


@dataclass(frozen=True)
class PageText:
    name: str
    hand: str
    language: str
    tokens: tuple[Token, ...]


@dataclass(frozen=True)
class Leaf:
    quire: str
    sheet: str
    leaf: str
    pages: tuple[str, ...]
    sides: tuple[str, ...]


@dataclass(frozen=True)
class Mirror:
    r: float
    p: float
    null_sd: float
    bifolia: int
    quires: int


def load_pages(language: str | None = None, hands: str | None = None) -> tuple[list[PageText], sources.manuscript.Text]:
    """The paragraph text of the pages, every word as its canonical units with the mark of a paragraph's first line."""
    text = sources.pages(language=language, hands=hands)
    out = []
    for page in text:
        tokens = [
            Token(tuple(word.readings()[0]), at == 0)
            for paragraph in page.paragraphs
            for at, line in enumerate(paragraph)
            for word in line
        ]
        out.append(PageText(page.name, page.hand, page.language, tuple(tokens)))

    return out, text


def leaves_of(binding: dict, names: Iterable[str]) -> dict[str, list[tuple[Leaf, Leaf]]]:
    """
    Quire -> its bifolia as pairs of leaves, from the pages in `names` only.

    A bifolium enters when both of its leaves have at least one of the pages; a leaf lost from the book (f109, f110:
    the innermost bifolium of quire T, not in ZL) simply is not there, so f108 and f111 are the two leaves of the
    bifolium ZL numbers 6.
    """
    wanted = set(names)
    found: dict[tuple[str, str], dict[str, list]] = collections.defaultdict(lambda: collections.defaultdict(list))
    for name, place in sorted(binding.items(), key=lambda item: item[1].index):
        if name in wanted:
            found[place.bifolium][place.leaf[2]].append((name, place.side))

    out: dict[str, list[tuple[Leaf, Leaf]]] = collections.defaultdict(list)
    for (quire, sheet), by_leaf in sorted(found.items()):
        if len(by_leaf) != 2:
            continue

        first, second = (
            Leaf(quire, sheet, leaf, tuple(n for n, _ in pages), tuple(s for _, s in pages))
            for leaf, pages in sorted(by_leaf.items())
        )
        out[quire].append((first, second))

    return dict(out)


def counts_of(tokens: Iterable[Token], variable: str, drop_first: bool) -> tuple[float, float]:
    """
    The numerator and denominator of a page quantity.

    Raises:
        ValueError: An unknown variable.
    """
    words = [t for t in tokens if not (drop_first and t.first_line)]
    if variable == "n_words":
        return float(len(words)), 1.0
    if variable == "e_mean":
        return float(sum(t.units.count("e") for t in words)), float(len(words))
    if variable in ("i_mean", "i_any"):
        unit = I_UNIT if variable == "i_mean" else I_ANY_UNIT
        found = [u.count("i") for t in words for u in t.units if unit.match(u)]
        return float(sum(found)), float(len(found))
    if variable in ("ch_share", "k_share"):
        one, other = ("ch", "sh") if variable == "ch_share" else ("k", "t")
        up = sum(one in t.units for t in words)
        return float(up), float(up + sum(other in t.units for t in words))
    if variable.startswith("pair:"):
        one, other = variable[5:].split("/")
        up = sum(t.word == one for t in words)
        return float(up), float(up + sum(t.word == other for t in words))
    if variable.startswith("rest:"):
        return rest_counts(words, variable[5:])

    raise ValueError(f"unknown variable {variable!r}")


def rest_counts(words: list[Token], family: str) -> tuple[float, float]:
    """ch_share or i_mean over the words outside the registered pairs of the family."""
    pairs = CH_PAIRS if family == "ch" else I_PAIRS
    listed = {w for pair in pairs for w in pair}
    left = [t for t in words if t.word not in listed]
    return counts_of(left, "ch_share" if family == "ch" else "i_mean", False)


def ratio(num: float, den: float, variable: str = "") -> float:
    if variable == "n_words":
        return num
    return num / den if den >= MIN_DEN else math.nan


def page_counts(pages: Iterable[PageText], variable: str, drop_first: bool) -> Counts:
    return {page.name: counts_of(page.tokens, variable, drop_first) for page in pages}


def column(pages: Iterable[PageText], variable: str, drop_first: bool) -> Column:
    """Page -> the quantity."""
    return {name: ratio(num, den, variable) for name, (num, den) in page_counts(pages, variable, drop_first).items()}


def leaf_value(leaf: Leaf, values: Column) -> float:
    """The mean of the leaf's pages that have a value."""
    found = [values[p] for p in leaf.pages if p in values and math.isfinite(values[p])]
    return sum(found) / len(found) if found else math.nan


def leaf_pooled(leaf: Leaf, counts: Counts) -> float:
    num = sum(counts[p][0] for p in leaf.pages if p in counts)
    den = sum(counts[p][1] for p in leaf.pages if p in counts)
    return ratio(num, den)


def leaf_sides(leaf: Leaf, values: Column) -> tuple[float, float]:
    """(recto, verso) of a leaf with exactly one page a side, else NaN."""
    out = []
    for side in "rv":
        pages = [p for p, s in zip(leaf.pages, leaf.sides) if s == side]
        out.append(values.get(pages[0], math.nan) if len(pages) == 1 and leaf.sides.count(side) == 1 else math.nan)

    return out[0], out[1]


def quire_arrays(
    bifolia: dict[str, list[tuple[Leaf, Leaf]]],
    value: Callable[[Leaf], float | tuple[float, ...]],
    min_bifolia: int = MIN_BIFOLIA,
) -> dict[str, np.ndarray]:
    """
    Quire -> array (bifolia, 2 leaves, columns) of the bifolia whose two leaves both have a value, for the quires
    that keep at least `min_bifolia` of them. A leaf has a value when any of its columns is finite.
    """
    out = {}
    for quire, pairs in bifolia.items():
        rows = [[np.atleast_1d(np.array(value(leaf), dtype=float)) for leaf in pair] for pair in pairs]
        kept = [row for row in rows if all(np.isfinite(cell).any() for cell in row)]
        if len(kept) >= min_bifolia:
            out[quire] = np.array(kept)

    return out


def standardised(block: np.ndarray) -> np.ndarray:
    """Mean 0 and sd 1 over the finite cells of the quire (NaN cells stay NaN; a flat quire becomes all zero)."""
    mean = np.nanmean(block)
    sd = np.nanstd(block)
    return (block - mean) / sd if sd > 0 else np.zeros_like(block) * block


def residuals(blocks: dict[str, np.ndarray], covariate: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Per quire the residuals of a straight line of the leaves' value on the covariate (single column blocks)."""
    out = {}
    for quire, block in blocks.items():
        y = block.reshape(-1)
        x = covariate[quire].reshape(-1)
        slope, intercept = np.polyfit(x, y, 1)
        out[quire] = (y - (slope * x + intercept)).reshape(block.shape)

    return out


def mirror(blocks: dict[str, np.ndarray], rng: np.random.Generator, face: bool = False, draws: int = DRAWS) -> Mirror:
    """
    The pooled correlation of conjugate leaves and its one sided p against the leaves dealt anew inside the quire.

    Args:
        blocks: quire_arrays(); with two columns (recto, verso) the product pairs equal columns, with face=True
            crossed ones (the same face of the flat sheet).
        rng: The stream of the null.
        face: Pair recto with verso.
        draws: The number of deals.
    """
    if not blocks:
        return Mirror(math.nan, math.nan, math.nan, 0, 0)

    total = 0.0
    count = 0.0
    null_total = np.zeros(draws)
    null_count = np.zeros(draws)
    for block in blocks.values():
        z = standardised(block)
        m, _, k = z.shape
        flat = z.reshape(2 * m, k)
        s, n = products(flat.reshape(1, m, 2, k), face)
        total += float(s[0])
        count += float(n[0])
        order = np.argsort(rng.random((draws, 2 * m)), axis=1)
        s, n = products(flat[order].reshape(draws, m, 2, k), face)
        null_total += s
        null_count += n

    observed = total / count if count else math.nan
    null = np.divide(null_total, null_count, out=np.full(draws, np.nan), where=null_count > 0)
    p = (1 + int(np.sum(null >= observed - 1e-12))) / (1 + draws)
    return Mirror(observed, p, float(np.nanstd(null)), sum(len(b) for b in blocks.values()), len(blocks))


def products(z: np.ndarray, face: bool) -> tuple[np.ndarray, np.ndarray]:
    """Per deal the sum of the finite products leaf * conjugate leaf and their number."""
    first = z[:, :, 0, :]
    second = z[:, :, 1, ::-1] if face else z[:, :, 1, :]
    product = first * second
    finite = np.isfinite(product)
    return np.where(finite, product, 0.0).sum(axis=(1, 2)), finite.sum(axis=(1, 2)).astype(float)


def within_correlation(
    groups: list[tuple[np.ndarray, np.ndarray]], rng: np.random.Generator, draws: int = DRAWS
) -> tuple[float, float, int]:
    """
    The correlation of two page quantities inside the groups (each group's mean taken off both), its two sided p
    against one of them dealt anew among the pages of its group, and the number of pages.
    """
    centred = [(x - x.mean(), y - y.mean()) for x, y in groups if len(x) >= 3]
    if not centred:
        return math.nan, math.nan, 0

    sxx = sum(float((x * x).sum()) for x, _ in centred)
    syy = sum(float((y * y).sum()) for _, y in centred)
    if sxx == 0 or syy == 0:
        return math.nan, math.nan, sum(len(x) for x, _ in centred)

    observed = sum(float((x * y).sum()) for x, y in centred) / math.sqrt(sxx * syy)
    null = np.zeros(draws)
    for x, y in centred:
        order = np.argsort(rng.random((draws, len(y))), axis=1)
        null += (x[None, :] * y[order]).sum(axis=1)
    null /= math.sqrt(sxx * syy)
    p = (1 + int(np.sum(np.abs(null) >= abs(observed) - 1e-12))) / (1 + draws)
    return observed, p, sum(len(x) for x, _ in centred)


def line_residual(y: np.ndarray, x: np.ndarray) -> np.ndarray:
    slope, intercept = np.polyfit(x, y, 1)
    return y - (slope * x + intercept)


def adjusted_columns(
    pages: list[PageText], quire_of: dict[str, str], family: str, drop_first: bool
) -> tuple[Column, Column]:
    """
    The setting part and the vocabulary part of ch_share ("ch") or i_mean ("i").

    A skeleton is a word with its `ch` / `sh` units (its `ain` / `aiin` / `aiiin` units) replaced by a slot. Over the
    quire every skeleton has its mean value (the share of `ch` among its units, the mean number of `i`). The
    vocabulary part of a page is the mean of its units' skeleton means; the setting part is the page's own mean minus
    that. The page itself is in its quire's means (a pull towards zero).
    """
    slots = [(page, slot_values(page.tokens, family, drop_first)) for page in pages if page.name in quire_of]
    sums: dict[tuple[str, str], list[float]] = collections.defaultdict(lambda: [0.0, 0.0])
    for page, found in slots:
        for skeleton, value in found:
            cell = sums[quire_of[page.name], skeleton]
            cell[0] += value
            cell[1] += 1

    setting, vocabulary = {}, {}
    for page, found in slots:
        expected = [sums[quire_of[page.name], s][0] / sums[quire_of[page.name], s][1] for s, _ in found]
        own = [v for _, v in found]
        vocabulary[page.name] = ratio(sum(expected), len(expected))
        setting[page.name] = ratio(sum(own) - sum(expected), len(own))

    return setting, vocabulary


def slot_values(tokens: Iterable[Token], family: str, drop_first: bool) -> list[tuple[str, float]]:
    """(skeleton, value) of every unit of the family: 1 for `ch` and 0 for `sh`, or the number of `i`."""
    out = []
    for token in tokens:
        if drop_first and token.first_line:
            continue

        if family == "ch":
            mine = [1.0 if u == "ch" else 0.0 for u in token.units if u in ("ch", "sh")]
            skeleton = "".join(SLOT if u in ("ch", "sh") else u for u in token.units)
        else:
            mine = [float(u.count("i")) for u in token.units if I_UNIT.match(u)]
            skeleton = "".join(SLOT if I_UNIT.match(u) else u for u in token.units)
        out += [(skeleton, v) for v in mine]

    return out


def leaf_sd(bifolia: dict[str, list[tuple[Leaf, Leaf]]], values: Column) -> dict[str, float]:
    """Quire -> the sd of its leaves' values over the leaves of the bifolia given."""
    out = {}
    for quire, pairs in bifolia.items():
        found = [leaf_value(leaf, values) for pair in pairs for leaf in pair]
        out[quire] = float(np.nanstd(found))

    return out


def dealt_words(pages: list[PageText], quire_of: dict[str, str], rng: random.Random) -> list[PageText]:
    """The words dealt anew among the pages of their quire (page sizes and first line places kept): no page effect."""
    by_quire: dict[str, list[tuple[str, ...]]] = collections.defaultdict(list)
    for page in pages:
        by_quire[quire_of[page.name]] += [t.units for t in page.tokens]
    for words in by_quire.values():
        rng.shuffle(words)

    out = []
    for page in pages:
        pool = by_quire[quire_of[page.name]]
        taken = [pool.pop() for _ in page.tokens]
        out.append(replace(page, tokens=tuple(Token(u, t.first_line) for u, t in zip(taken, page.tokens))))

    return out


def dealt_leaves(
    pages: list[PageText], bifolia: dict[str, list[tuple[Leaf, Leaf]]], rng: random.Random
) -> list[PageText]:
    """
    The real pages with the leaves dealt anew inside the quire (a leaf's pages move together, side by side): the page
    and leaf effects of the manuscript stay, the bifolium is gone. Only leaves with the same number of pages swap.
    """
    text = {page.name: page for page in pages}
    out = dict(text)
    for pairs in bifolia.values():
        leaves = [leaf for pair in pairs for leaf in pair]
        by_size: dict[int, list[Leaf]] = collections.defaultdict(list)
        for leaf in leaves:
            by_size[len(leaf.pages)].append(leaf)
        for group in by_size.values():
            sources_of = group[:]
            rng.shuffle(sources_of)
            for target, source in zip(group, sources_of):
                for to, frm in zip(target.pages, source.pages):
                    out[to] = replace(text[frm], name=to)

    return [out[page.name] for page in pages]


def planted(
    pages: list[PageText],
    group_of: dict[str, object],
    quire_of: dict[str, str],
    family: str,
    shift: float | dict[str, float],
    rng: random.Random,
) -> list[PageText]:
    """
    A setting planted on the pages: every group (a bifolium, a leaf, a page; group_of) draws +shift or -shift, and its
    pages are rewritten so that ch_share ("ch": `sh` -> `ch` or back) or i_mean ("i": `ain` -> `aiin` or back) moves by
    about that much: each unit that can move does so with the chance shift / (the quire's share of such units), at
    most 1. The shift is one number or a number for every quire.
    """
    up_from, up_to = ("sh", "ch") if family == "ch" else ("ain", "aiin")
    family_units = ("ch", "sh") if family == "ch" else ("ain", "aiin", "aiiin")
    share: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for page in pages:
        share[quire_of[page.name]].update(u for t in page.tokens for u in t.units if u in family_units)

    sign = {group: rng.choice((-1, 1)) for group in sorted(set(group_of.values()), key=repr)}
    out = []
    for page in pages:
        seen = share[quire_of[page.name]]
        up = sign[group_of[page.name]] > 0
        source, target = (up_from, up_to) if up else (up_to, up_from)
        size = shift[quire_of[page.name]] if isinstance(shift, dict) else shift
        chance = min(1.0, size * sum(seen.values()) / max(seen[source], 1))
        tokens = tuple(
            Token(tuple(target if u == source and rng.random() < chance else u for u in t.units), t.first_line)
            for t in page.tokens
        )
        out.append(replace(page, tokens=tokens))

    return out
