"""
Three pen forms of one word, or different words? ckhy (a bench), kchy (the sign and a joined ch, in the canon kee)
and keey (the sign and a written-out ee).

Asked by RemoteFox (26 Oct, "tohle by bylo asi dobre otestovat"), the controller's brief after I215 and I218: I215
found that a high sign in a bench behaves like a high sign with e after it, I218 that the choice bench / written out
of the same word goes weakly with the page and strongest with the prefix. Under the canon (a bench = e + sign + e in
the orders kee / eke / eek, ch = ee) and the order kee, ckhy, kchy and keey are the same letters k e e y; under eke
the bench is another word (e k e y). One word in three forms of the pen has the same distribution over the pages
and the same neighbours; different words differ.

Words    box.sources.pages(hands=h) for hands 1, 2, 3 (his reading where he read the page, ZL elsewhere), the text of
         paragraphs, the main written EVA form of every word (his {a|b} beyond the first not read; the forms are
         glyph shapes the canon units do not keep); words with ? left out, and as neighbours they count as none.
High     every high sign (k t p f) of bench_neighbours.occurrences() (the shared definition: c K h a bench, a bare
         sign otherwise). Form: "bench" (c K h), "ch" (a bare sign with ch right after it), "ee" (a bare sign with
         e e right after it). Number of e = the e glyphs and ch (2 each) right after the sign, + 2 for a bench.
         Continuation = what follows that run to the end of the word; prefix = the word before the sign. The word =
         (prefix, sign, number of e, continuation): ckhy, kchy, keey one word; ckhey, kchey, keeey another (3 e);
         qockhy, qokchy, qokeey a third. A bare sign without e after it, one e only (kedy) or a mixed run (kech) is
         not one of the three forms and is left out of the forms (the reference row below uses them).
Plume    the same for sh against the bare s: forms "bench" (sh), "after" (s and e / ch right after it, s+ee),
         "before" (e / ch right before it, ee+s), "both" (e on both sides, the canon's ese). Number of e = the e
         around the sign on both sides (ch 2 each), + 2 for sh; prefix and continuation outside those runs; only
         >= 2 e. A bare s right after a or i belongs to the a family and is not taken.
Measures (per family and hand, only words with >= 2 forms in the hand)
         (a)  I(form; page | word), the machine of T1(b) (bench_shape_page, I202's plug-in conditional MI): over the
              words with >= 2 forms on >= 2 pages; null: the pages permuted among the tokens of every word, 100 draws.
         (a') the cross-word correlation of the page (I202), here over the forms as categories (the products of
              the one-hot shifts summed over the forms): two tokens of one page and different words lean to the
              same form; z against the same null. (a) and (a') are the "distribution over the pages".
         (b)  the neighbours, by the measure of I213 (neighbour_wheel_steps.pair_distance: Levenshtein in the units
              of the wheel's alphabet, the least over every reading of both words): for two tokens of one word on
              different lines (any pages), sim = the share of the sides (previous word with previous word, next with
              next, where both exist) whose words are alike. value = sim over the pairs of the same form minus sim
              over the pairs of different forms, per word, weighted by n_same n_diff / (n_same + n_diff) and
              averaged over the words. Null: the forms permuted among the tokens of every word on the same page (a
              page binding of the forms is kept and cannot enter), 50 draws. The same word has the same neighbours:
              value ~ 0. Two likenesses, registered apart:
              (b near) alike = distance <= 2 (I213's near pairs with its repeats);
              (b same) alike = the same word (distance 0, I213's repeats).
Beside   (no control, manuscript rows) the pairs of forms on their own (bench | ch, bench | ee, ch | ee); a
         reference "e count" (different letters by the canon: the number of e 0 / 1 / 2 / 3+ of every high sign
         over (prefix, sign, continuation), the form ignored; what different words look like on the same text);
         for the plume sh against bare r and against bare d (the canon reads sh with s, r or d; ZL mixes r and s)
         and against r and s pooled (rs_hook).
Control  box.control, free flow, on the hand's own words: the base text = the forms dealt among the tokens of every
         word (nothing of page or neighbours left); plants on it, s = 0.2 and 0.4: "page s" (every page draws a
         preferred form uniformly; a token takes it in share s where it is a form of its word and not the word's
         dominant form; the minority plant of bench_shape_page), "cont s" (in share s the bench before y, the
         first other form of the word elsewhere: the continuation is held in the word, so this is a negative),
         "nbr s" (different words in different company, in share s of the words with >= 2 forms: the word's
         distinct previous words dealt among its forms, the next words likewise, and every token of it gets its
         neighbours drawn from those of its own form; the forms stay); then 4 % scribal slips (a token takes a
         form of its word at random). "0 dealt" = the base with slips. REPLICATES texts per hand. (a), (a') must
         find "page" (0.2 and 0.4) and not "cont"; (b) must find "nbr 0.4" and neither "page" nor "cont".
What is merged   bench orders (a bench is one glyph); the four signs apart (k t p f in the key); numbers of e as they
         stand; r and s apart (pooled only in the rs_hook row).
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription); the forms are the written
          EVA form, so the battery leaves the analysis out under another alphabet profile (the neighbours' distances
          read the units, a side half); every row, its null and the plants of every text from their own stream
          (box.control streams="row"; before, one stream per registration through the rows in their order).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_three_forms.py > bench_three_forms_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import numpy as np
from box.control import page_value
from box.control import information
from analysis.lavice import bench_neighbours as bn

from box import result
from box import control
from box import sources
from collections import Counter
from dataclasses import dataclass, replace
from analysis.lavice.neighbour_wheel_steps import NEAR, pair_distance

COST = "heavy"
ALPHABET_AWARE = False
SEED = 26102620
BATTERY_CHANGES = __doc__.split("Changes   ")[1].split("\n\nRun from")[0]
HANDS = ("1", "2", "3")
REPLICATES = 4
STRENGTHS = (0.2, 0.4)
ERRORS = 0.04
PAGE_DRAWS = 100
NEIGHBOUR_DRAWS = 50
WITHIN_PAGE = False
HIGH_FORMS = ("bench", "ch", "ee")
PLUME_FORMS = ("bench", "after", "before", "both")
PAIRS = (("bench", "ch"), ("bench", "ee"), ("ch", "ee"))
EXAMPLES = 8
RIGHT_AFTER_A = set("ai")
NEIGHBOUR_CHANGES = """\
Tuned on the plants only, before the registration (the dealt base of hands 1 and 3, no manuscript row measured):
  a plant by the exact previous word, then by clusters of previous words, and a plant moving the neighbours of a
  share of the tokens were not found by (b) near even at 0.4 (z about 0 to 2; near pairs are about 0.23 of all
  pairs, so even a full split moves the near share 0.20 against 0.17); pairs on one page only had less power than
  pairs on any pages under the same page-held null. Fixed: the plant by a share of the words, pairs on any pages
  with the null inside the page, and (b same) registered beside (b near): on the plants nbr 0.4 z 3.8 to 7.2 for
  (b same), 0.2 not reliably found (1.3 to 7.3), so K1 stands on 0.4 and the power on 0.5 x its excess."""

REMOTEFOX = (
    "ta lavice tam imho skoro urcite neni jen pro ozdobu, nebo jako zkratka, nebo jako citelnost. rukopis na "
    "nekterych mistech pise tri e za sebou. napsat dve e za sebou je jednodussi nez napsat e spojene, vyzaduje to "
    "jine psani, napises to sice jednim tahem, ale musis zacinat odzdola ... intuice rika, ze kdybych to delal ja, "
    "tak tim neco znacim. nastaveni, skok po kole. prechody."
)
PREDICTION = f"""\
RemoteFox (26 Oct, literally, diacritics dropped): "{REMOTEFOX}"
  His prediction: the three forms are NOT one word (the distribution over the pages or the neighbours differ above
  the null).
Fable (26 Oct, literally): "nevim; po I218 spis jedno slovo, proti tomu ruka 1 na zacatku slova a rozepsane eee".
Seen before the run (descriptive only, EVA substrings of the words of each hand, no measure, no null): kch 457 / 172
  / 280, kee 290 / 610 / 1016, ckh 303 / 296 / 225, cth 544 / 175 / 124; sh 1257 / 1513 / 1218 against s+ee (see,
  sch) 49 / 18 / 4 and ee+s (ees, chs) 106 / 73 / 100; chd 31 / 316 / 331, dch 161 / 62 / 50. I216: ch against ee
  goes with the page beyond the number of e (z 5.3 / 7.1 / 4.1); I218: bench against written-out ee weakly with the
  page (cross z 4.86 / 2.46 / 3.86), not with the continuation.
Mine (the agent's, before the run):
  high (a) / (a'): holds in >= 2 hands (I216 carries it: ch against ee by the page), so by the brief's literal rule
    the forms are not one word on the page half; the pair rows show ch | ee strongest.
  high (b near): its K1 may fail (near pairs are too common, see the changes); (b same): no or weak in every hand
    (under kee the forms are the same letters and keep the company of the word).
  plume: too few words with two forms; undecided or weak.
  The page half cannot tell different words from one word whose pen goes with the scribe or the page (I216); the
  neighbour half is the sharper one.
Rules (fixed before the run; box.control per measure, per hand by "holds"):
  (a)  holds z >= 3; K1 "page 0.2" and K1 0.4 "page 0.4" median z >= 3; K2 "0 dealt", "cont 0.2", "cont 0.4" z >= 3
       in at most 0.1 of their texts; power 0.5 x the median excess of "page 0.2".
  (a') the same on cross_z; power on the z scale (0.5 x the median cross_z of "page 0.2", sd 1).
  (b near), (b same)  holds z >= 3 (same z for (b same)); K1 0.4 "nbr 0.4" median z >= 3; K2 "0 dealt", "page 0.2",
       "page 0.4", "cont 0.2", "cont 0.4" z >= 3 in at most 0.1; power 0.5 x the median excess of "nbr 0.4".
  Per family (high; plume), two halves: page = (a), (a'); neighbours = (b near), (b same). A half differs if one of
  its measures with its checks passed holds in >= 2 hands; it is the same if none differs and one of them with its
  checks passed says "no" (with power) in >= 2 hands. NOT ONE WORD (RemoteFox's prediction) "holds" if either half
  differs; "no" (Fable's, one word) if both halves are the same; "weak" if every half has a measure with passed
  checks but neither differs nor is the same; "undecided" if a half has none. The question's word is the high
  family's; the plume is "the same for sh"."""


@dataclass(frozen=True)
class Token:
    page: str
    line: str
    word: str
    key: tuple
    form: str
    prev: str | None
    next: str | None


@dataclass(frozen=True)
class Shape:
    prefix: str
    sign: str
    n_e: int
    rest: str
    form: str


def e_run(text: str) -> tuple[int, int]:
    """(number of e, glyphs eaten) of the run of e and ch at the start of text."""
    n = eaten = 0
    while True:
        if text[eaten : eaten + 1] == "e":
            n, eaten = n + 1, eaten + 1
        elif text[eaten : eaten + 2] == "ch":
            n, eaten = n + 2, eaten + 2
        else:
            return n, eaten


def e_run_before(text: str) -> tuple[int, int]:
    """(number of e, glyphs eaten) of the run of e and ch at the end of text."""
    n = eaten = 0
    while True:
        end = len(text) - eaten
        if end >= 1 and text[end - 1] == "e":
            n, eaten = n + 1, eaten + 1
        elif end >= 2 and text[end - 2 : end] == "ch" and not (end >= 3 and text[end - 3] == "c"):
            n, eaten = n + 2, eaten + 2
        else:
            return n, eaten


def high_shapes(written: str) -> list[Shape]:
    """Every high sign of the word (bench_neighbours.occurrences) with its form; form None for bare / one e / mixed."""
    out = []
    for o in bn.occurrences([written])[0]:
        prefix = written[: len(written) - len(o.after) - (3 if o.benched else 1)]
        n, eaten = e_run(o.after)
        if o.benched:
            form = "bench"
        elif o.after.startswith("ch"):
            form = "ch"
        elif o.after.startswith("ee"):
            form = "ee"
        else:
            form = None
        out.append(Shape(prefix, o.sign, n + (2 if o.benched else 0), o.after[eaten:], form))
    return out


def plume_shapes(written: str, signs: str = "s") -> list[Shape]:
    """Every sh and every free bare sign of `signs` with the e around it; form None when it has no e."""
    out = []
    i = 0
    while i < len(written):
        c = written[i]
        bench = written[i : i + 2] == "sh"
        if bench or (c in signs and written[i + 1 : i + 2] != "h" and not (i and written[i - 1] in RIGHT_AFTER_A)):
            left, before = e_run_before(written[:i])
            width = 2 if bench else 1
            right, after = e_run(written[i + width :])
            if bench:
                form = "bench"
            elif left and right:
                form = "both"
            elif right:
                form = "after"
            elif left:
                form = "before"
            else:
                form = None
            out.append(Shape(written[: i - before], "s" if bench else c, left + right + (2 if bench else 0), written[i + width + after :], form))
            i += width
        else:
            i += 1
    return out


def hand_text(hand: str, setting: sources.Sources = sources.using()):
    return setting.pages(hands=hand)


def neighbours_of(text) -> tuple[list[tuple[str, str, str, str | None, str | None]], dict[str, tuple]]:
    """(page, line, written, previous, next) of every word without ?, and the readings of every written word."""
    out, readings = [], {}
    for page in text:
        for line in page.lines():
            clean = [None if "?" in w.written else w.written for w in line]
            for k, w in enumerate(line):
                if clean[k] is None:
                    continue
                readings.setdefault(w.written, w.readings())
                prev = clean[k - 1] if k else None
                nxt = clean[k + 1] if k + 1 < len(line) else None
                out.append((page.name, w.locus, w.written, prev, nxt))
    return out, readings


def high_tokens(words) -> list[Token]:
    out = []
    for page, line, written, prev, nxt in words:
        for s in high_shapes(written):
            if s.form is not None and s.n_e >= 2:
                out.append(Token(page, line, written, (s.prefix, s.sign, s.n_e, s.rest), s.form, prev, nxt))
    return out


def e_count_tokens(words) -> list[Token]:
    """The reference: the number of e of every high sign (0 / 1 / 2 / 3+) over (prefix, sign, continuation)."""
    out = []
    for page, line, written, prev, nxt in words:
        for s in high_shapes(written):
            out.append(Token(page, line, written, (s.prefix, s.sign, s.rest), str(min(s.n_e, 3)), prev, nxt))
    return out


def plume_tokens(words, signs: str = "s") -> list[Token]:
    out = []
    for page, line, written, prev, nxt in words:
        for s in plume_shapes(written, signs):
            if s.form is not None and s.n_e >= 2:
                out.append(Token(page, line, written, (s.prefix, s.n_e, s.rest), s.form, prev, nxt))
    return out


def with_two_forms(tokens: list[Token]) -> list[Token]:
    """Only the words with >= 2 forms in the text."""
    forms: dict[tuple, set[str]] = {}
    for t in tokens:
        forms.setdefault(t.key, set()).add(t.form)
    return [t for t in tokens if len(forms[t.key]) >= 2]


def only(tokens: list[Token], pair: tuple[str, str]) -> list[Token]:
    return with_two_forms([t for t in tokens if t.form in pair])


def categorical_cross(groups: list[tuple[list, list]]) -> float:
    """I202's cross-word correlation of the page on one-hot forms: the products and squares summed over the forms."""
    categories = sorted({v for values, _ in groups for v in values})
    products = square = 0.0
    pairs = total = 0.0
    for c in categories:
        page_sum: Counter = Counter()
        within: Counter = Counter()
        for k, (values, pages) in enumerate(groups):
            x = np.array([1.0 if v == c else 0.0 for v in values])
            x = x - x.mean()
            square += float((x**2).sum())
            word_page: Counter = Counter()
            for v, p in zip(x, pages):
                page_sum[p] += v
                word_page[p] += v
            for p, v in word_page.items():
                within[p] += v * v
        products += sum((page_sum[p] ** 2 - within[p]) / 2 for p in page_sum)
    page_n: Counter = Counter()
    within_n: Counter = Counter()
    for values, pages in groups:
        total += len(values)
        counts = Counter(pages)
        for p, n in counts.items():
            page_n[p] += n
            within_n[p] += n * n
    pairs = sum((page_n[p] ** 2 - within_n[p]) / 2 for p in page_n)
    if not pairs or not square:
        return math.nan
    return (products / pairs) / (square / total)


def page_measure(tokens: list[Token], rng: random.Random) -> dict:
    """(a) I(form; page | word) and (a') the categorical cross-word correlation, the pages permuted inside every word."""
    by_key: dict[tuple, list[Token]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t)
    kept = [ts for ts in by_key.values() if len({t.form for t in ts}) >= 2 and len({t.page for t in ts}) >= 2]
    groups = [([t.form for t in ts], [t.page for t in ts]) for ts in kept]
    if not groups:
        return {"tokens": len(tokens), "kept": 0, "excess": math.nan, "sd": math.nan, "z": math.nan, "cross": math.nan, "cross_z": math.nan, "one": 1.0}

    real = information.conditional_mi(groups)
    cross = categorical_cross(groups)
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls, crosses = [], []
    for _ in range(PAGE_DRAWS):
        shuffled = [(values, list(nrng.permutation(pages))) for values, pages in groups]
        nulls.append(information.conditional_mi(shuffled))
        crosses.append(categorical_cross(shuffled))
    mean, sd = float(np.mean(nulls)), float(np.std(nulls, ddof=1))
    cmean, csd = float(np.nanmean(crosses)), float(np.nanstd(crosses, ddof=1))
    h = information.conditional_entropy(groups)
    return {
        "tokens": len(tokens),
        "kept": sum(len(ts) for ts in kept),
        "words": len(kept),
        "excess": real - mean,
        "sd": sd,
        "z": (real - mean) / sd if sd else math.nan,
        "normed": (real - mean) / h if h else math.nan,
        "cross": cross,
        "cross_z": (cross - cmean) / csd if csd else math.nan,
        "one": 1.0,
    }


@dataclass
class Block:
    """
    The tokens of one word with >= 2 forms: their indices, the pairs compared (valid), the two similarities of every
    pair (near: I213's distance <= NEAR; same: the neighbour itself, distance 0), the page strata of the null.
    """

    idx: np.ndarray
    valid: np.ndarray
    near: np.ndarray
    same: np.ndarray
    strata: list[np.ndarray]


@dataclass
class Company:
    """(b)'s data: the blocks of a text (fixed by the positions and neighbours) and the forms of its tokens."""

    blocks: list[Block]
    forms: list[str]
    tokens: int


def similarity(a: str | None, b: str | None, readings: dict[str, tuple]) -> tuple[float, float]:
    """(near, same) of two neighbours; NaN when either is missing."""
    if a is None or b is None:
        return math.nan, math.nan
    if a == b:
        return 1.0, 1.0
    return (1.0 if pair_distance(readings[a], readings[b])[0] <= NEAR else 0.0), 0.0


def blocks_of(tokens: list[Token], readings: dict[str, tuple], within_page: bool = WITHIN_PAGE) -> list[Block]:
    """The neighbour similarities of every two tokens of one word on different lines, for the words with >= 2 forms."""
    by_key: dict[tuple, list[int]] = {}
    for i, t in enumerate(tokens):
        by_key.setdefault(t.key, []).append(i)
    out = []
    for idx in by_key.values():
        if len({tokens[i].form for i in idx}) < 2:
            continue
        n = len(idx)
        near = np.full((n, n), np.nan)
        same = np.full((n, n), np.nan)
        for a in range(n):
            ta = tokens[idx[a]]
            for b in range(a + 1, n):
                tb = tokens[idx[b]]
                if ta.line == tb.line or (within_page and ta.page != tb.page):
                    continue
                sides = [x for x in (similarity(ta.prev, tb.prev, readings), similarity(ta.next, tb.next, readings)) if not math.isnan(x[0])]
                if sides:
                    near[a, b] = sum(x[0] for x in sides) / len(sides)
                    same[a, b] = sum(x[1] for x in sides) / len(sides)
        valid = ~np.isnan(near)
        if not valid.any():
            continue
        pages: dict[str, list[int]] = {}
        for k, i in enumerate(idx):
            pages.setdefault(tokens[i].page, []).append(k)
        strata = [np.array(v) for v in pages.values() if len(v) >= 2]
        out.append(Block(np.array(idx), valid, np.nan_to_num(near), np.nan_to_num(same), strata))
    return out


def contrast(blocks: list[Block], codes: np.ndarray, which: str) -> tuple[float, int]:
    """Weighted mean over the words of (similarity of same-form pairs - of different-form pairs); pairs used."""
    num = den = 0.0
    pairs = 0
    for b in blocks:
        sim = getattr(b, which)
        f = codes[b.idx]
        alike = f[:, None] == f[None, :]
        s, d = b.valid & alike, b.valid & ~alike
        ns, nd = int(s.sum()), int(d.sum())
        if not ns or not nd:
            continue
        w = ns * nd / (ns + nd)
        num += w * (sim[s].mean() - sim[d].mean())
        den += w
        pairs += ns + nd
    return (num / den if den else math.nan), pairs


def neighbour_measure(company: Company, rng: random.Random) -> dict:
    """(b): same-form minus different-form neighbour similarity (near and same), the forms permuted among the tokens of a word on one page."""
    names = sorted(set(company.forms))
    codes = np.array([names.index(f) for f in company.forms])
    real = {which: contrast(company.blocks, codes, which) for which in ("near", "same")}
    nrng = np.random.default_rng(rng.randrange(2**32))
    xs: dict[str, list[float]] = {"near": [], "same": []}
    for _ in range(NEIGHBOUR_DRAWS):
        shuffled = codes.copy()
        for b in company.blocks:
            for stratum in b.strata:
                at = b.idx[stratum]
                shuffled[at] = nrng.permutation(shuffled[at])
        for which in xs:
            xs[which].append(contrast(company.blocks, shuffled, which)[0])
    out = {"tokens": company.tokens, "kept": int(sum(len(b.idx) for b in company.blocks)), "words": len(company.blocks), "pairs": real["near"][1], "one": 1.0}
    for which, label in (("near", ""), ("same", "same ")):
        x = [v for v in xs[which] if not math.isnan(v)]
        mean = float(np.mean(x)) if x else math.nan
        sd = float(np.std(x, ddof=1)) if len(x) > 1 else math.nan
        value = real[which][0]
        out.update({f"{label}value": value, f"{label}excess": value - mean, f"{label}sd": sd, f"{label}z": (value - mean) / sd if sd else math.nan})
    return out


def as_bsp(tokens: list[Token]) -> list[page_value.Token]:
    return [page_value.Token(t.page, t.key, t.form, False) for t in tokens]


def with_forms(tokens: list[Token], forms: list) -> list[Token]:
    return [replace(t, form=f) for t, f in zip(tokens, forms)]


def options(tokens: list[Token]) -> dict[tuple, list[str]]:
    out: dict[tuple, set[str]] = {}
    for t in tokens:
        out.setdefault(t.key, set()).add(t.form)
    return {key: sorted(v) for key, v in out.items()}


def dealt(tokens: list[Token], rng: random.Random) -> list[Token]:
    """The forms permuted among the tokens of every word: nothing of page or neighbours left."""
    return with_forms(tokens, [t.value for t in page_value.deal(as_bsp(tokens), rng)])


def page_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    return with_forms(tokens, [t.value for t in page_value.page_plant(as_bsp(tokens), share, rng, True)])


def cont_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    """In `share`: the bench before y, the word's first other form elsewhere (the continuation is in the word: a negative)."""
    allowed = options(tokens)
    out = []
    for t in tokens:
        forms = allowed[t.key]
        others = [f for f in forms if f != "bench"]
        if len(forms) >= 2 and rng.random() < share:
            want = "bench" if t.key[-1].startswith("y") and "bench" in forms else others[0]
            t = replace(t, form=want)
        out.append(t)
    return out


def neighbour_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    """
    Different words in different company, in `share` of the words with >= 2 forms: the distinct previous words of
    such a word dealt among its forms, and the next words likewise; every token of it gets its previous and next
    word (where there is one) drawn from the tokens of the word whose neighbour belongs to the token's form. The
    forms stay; the other words keep their neighbours.
    """
    allowed = options(tokens)
    chosen = {key for key in sorted(allowed, key=str) if len(allowed[key]) >= 2 and rng.random() < share}
    pools: dict[tuple, list[str]] = {}
    for side in ("prev", "next"):
        seen: dict[tuple, list[str]] = {}
        for t in tokens:
            w = getattr(t, side)
            if w is not None and t.key in chosen:
                seen.setdefault(t.key, []).append(w)
        for key, ws in sorted(seen.items(), key=lambda kv: str(kv[0])):
            owner = {w: rng.choice(allowed[key]) for w in sorted(set(ws))}
            for w in ws:
                pools.setdefault((side, key, owner[w]), []).append(w)
    out = []
    for t in tokens:
        if t.key in chosen:
            new = {}
            for side in ("prev", "next"):
                pool = pools.get((side, t.key, t.form))
                if getattr(t, side) is not None and pool:
                    new[side] = rng.choice(pool)
            t = replace(t, **new)
        out.append(t)
    return out


def slips(tokens: list[Token], rng: random.Random) -> list[Token]:
    allowed = options(tokens)
    return [replace(t, form=rng.choice(allowed[t.key])) if rng.random() < ERRORS else t for t in tokens]


def candidates(tokens: list[Token], rng: random.Random) -> dict[str, list[Token]]:
    base = dealt(tokens, rng)
    out = {"0 dealt": slips(base, rng)}
    for s in STRENGTHS:
        out[f"page {s}"] = slips(page_plant(base, s, rng), rng)
        out[f"cont {s}"] = slips(cont_plant(base, s, rng), rng)
        out[f"nbr {s}"] = slips(neighbour_plant(base, s, rng), rng)
    return out


def page_rule(stat: str, prediction: str) -> control.Rule:
    holds = f"{stat} >= 3"
    z_scale = stat == "cross_z"
    return control.Rule(
        holds=holds,
        checks=(
            control.Check("K1", "page 0.2", holds),
            control.Check("K1 0.4", "page 0.4", holds),
            control.Check("K2", ("0 dealt", "cont 0.2", "cont 0.4"), holds, "at most 0.1"),
        ),
        power=control.Power(effect=stat, sd="one", reference="page 0.2", share=0.5) if z_scale else control.Power(effect="excess", sd="sd", reference="page 0.2", share=0.5),
        show=("tokens", "kept", "words", "excess", "z", "normed", "cross", "cross_z"),
        prediction=prediction,
        changes=BATTERY_CHANGES,
    )


def neighbour_rule(stat: str, prediction: str) -> control.Rule:
    label = "" if stat == "z" else "same "
    holds = f"{stat} >= 3"
    return control.Rule(
        holds=holds,
        checks=(
            control.Check("K1 0.4", "nbr 0.4", holds),
            control.Check("K2", ("0 dealt", "page 0.2", "page 0.4", "cont 0.2", "cont 0.4"), holds, "at most 0.1"),
        ),
        power=control.Power(effect=f"{label}excess", sd=f"{label}sd", reference="nbr 0.4", share=0.5),
        show=("tokens", "kept", "words", "pairs", f"{label}value", f"{label}excess", stat),
        prediction=prediction,
        changes=f"{NEIGHBOUR_CHANGES}\n{BATTERY_CHANGES}",
    )


FAMILIES = ("high", "plume")
NEIGHBOUR_KEYS = ("b near", "b same")


def controls(setting: sources.Sources = sources.using()) -> dict[tuple[str, str], control.Control]:
    made = {"alphabet": setting.alphabet, "streams": "row"}
    out = {}
    for k, family in enumerate(FAMILIES):
        what = "ckhy / kchy / keey (high signs)" if family == "high" else "sh / s+ee / ee+s / ese"
        first = PREDICTION if family == "high" else "see the high family's (a)"
        out[(family, "a")] = control.Control(f"bench_three_forms {family} (a) form | word against the page, MI: {what}", page_rule("z", first), page_measure, SEED + 10 * k, None, __file__, **made)
        out[(family, "a'")] = control.Control(f"bench_three_forms {family} (a') the same, cross-word correlation of the page", page_rule("cross_z", "see the high family's (a)"), page_measure, SEED + 10 * k + 1, None, __file__, **made)
        out[(family, "b near")] = control.Control(f"bench_three_forms {family} (b near) the neighbours of the forms against each other, near = distance <= {NEAR}, page held", neighbour_rule("z", "see the high family's (a)"), neighbour_measure, SEED + 10 * k + 2, None, __file__, **made)
        out[(family, "b same")] = control.Control(f"bench_three_forms {family} (b same) the same with the neighbour itself (distance 0), page held", neighbour_rule("same z", "see the high family's (a)"), neighbour_measure, SEED + 10 * k + 3, None, __file__, **made)
    return out


def company(tokens: list[Token], readings: dict[str, tuple], blocks: list[Block] | None = None) -> Company:
    return Company(blocks if blocks is not None else blocks_of(tokens, readings), [t.form for t in tokens], len(tokens))


@dataclass
class HandData:
    name: str
    words: list
    readings: dict[str, tuple]
    families: dict[str, list[Token]]
    beside: dict[str, dict[str, list[Token]]]


def hand_data(hand: str, setting: sources.Sources = sources.using()) -> HandData:
    words, readings = neighbours_of(hand_text(hand, setting))
    high = with_two_forms(high_tokens(words))
    plume = with_two_forms(plume_tokens(words, "s"))
    beside = {
        "high": {**{f"{a} | {b}": only(high_tokens(words), (a, b)) for a, b in PAIRS}, "e count (reference)": with_two_forms(e_count_tokens(words))},
        "plume": {"sh | r": with_two_forms(plume_tokens(words, "r")), "sh | d": with_two_forms(plume_tokens(words, "d")), "sh | s or r (rs_hook)": with_two_forms(plume_tokens(words, "sr"))},
    }
    return HandData(f"hand {hand}", words, readings, {"high": high, "plume": plume}, beside)


def describe(data: HandData) -> None:
    print(f"\n  {data.name}: {len(data.words)} words without ?")
    for family, forms in (("high", HIGH_FORMS), ("plume", PLUME_FORMS)):
        raw = high_tokens(data.words) if family == "high" else plume_tokens(data.words, "s")
        kept = data.families[family]
        by_key: dict[tuple, list[Token]] = {}
        for t in kept:
            by_key.setdefault(t.key, []).append(t)
        on_pages = [ts for ts in by_key.values() if len({t.page for t in ts}) >= 2]
        print(f"    {family}: {len(raw)} occurrences in the forms ({', '.join(f'{f} {sum(t.form == f for t in raw)}' for f in forms)})")
        print(f"      words with >= 2 forms: {len(by_key)}, occurrences {len(kept)} ({', '.join(f'{f} {sum(t.form == f for t in kept)}' for f in forms)}); of them on >= 2 pages {len(on_pages)} words, {sum(len(ts) for ts in on_pages)} occurrences")
        for key, ts in sorted(by_key.items(), key=lambda kv: -len(kv[1]))[:EXAMPLES]:
            counts = Counter(t.word for t in ts)
            print(f"        {key}: {len(ts)} on {len({t.page for t in ts})} pages: " + "  ".join(f"{w} x{n}" for w, n in counts.most_common(5)))
        for label, tokens in data.beside[family].items():
            print(f"      beside {label}: words with >= 2 values {len({t.key for t in tokens})}, occurrences {len(tokens)}")


def main() -> None:
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: (a') and (a) per hand of both families, the pairs and the e-count reference, the neighbours; the registered reading."""
    runs, verdicts, banner, words = measure_all(setting)
    numbers = []
    rows = [("high", "a'", "", "cross_z", "korelace stránky, vysoké znaky"), ("high", "a", "", "z", "MI podoby se stránkou při slovu"), ("high", "a'", " ch | ee", "cross_z", "`ch` proti `ee`"), ("high", "a'", " bench | ee", "cross_z", "lavice proti `ee`"), ("high", "a'", " e count (reference)", "cross_z", "reference: počet `e`"), ("high", "b same", "", "same z", "týž soused"), ("plume", "a'", "", "cross_z", "korelace stránky, `sh`")]
    for family, key, suffix, stat, label in rows:
        for h in HANDS:
            numbers.append(result.Number(f"{family} {key}{suffix} {stat} {h}", result.row_value(runs[(family, key)], f"hand {h}{suffix}", stat), "", f"z, {label}, ruka {h}"))

    def zs(family: str, key: str, suffix: str, stat: str) -> str:
        return " / ".join(result.czech(result.row_value(runs[(family, key)], f"hand {h}{suffix}", stat)) for h in HANDS)

    failed = [f"{family} {key}" for (family, key), v in verdicts.items() if v.failed]
    return result.Result(
        name="bench_three_forms",
        title="Tři podoby `ckhy` / `kchy` / `keey`",
        question="Jsou podoby lavice, spojeného `ch` a rozepsaného `ee` u téhož jádra různá slova (jiné rozdělení po stránkách, jiní sousedé), nebo jedno slovo?",
        sentence=f"Korelace stránky podob vysokého znaku z {zs('high', "a'", '', 'cross_z')} (ruce 1 / 2 / 3), `ch` proti `ee` {zs('high', "a'", ' ch | ee', 'cross_z')}, lavice proti `ee` {zs('high', "a'", ' bench | ee', 'cross_z')}, reference počet `e` {zs('high', "a'", ' e count (reference)', 'cross_z')}; týž soused z {zs('high', 'b same', '', 'same z')}; `sh` z {zs('plume', "a'", '', 'cross_z')}.",
        numbers=tuple(numbers),
        null=f"stránky zamíchané mezi tokeny téhož slova ({PAGE_DRAWS} losů), sousedé zamíchaní uvnitř stránky ({NEIGHBOUR_DRAWS} losů)",
        check=result.Check(not verdicts[("high", "a'")].failed, f"zasazená stránka 0,2 a 0,4 musí vyjít, pokračování ne; sousedé zasazení 0,4; kontrola neprošla u {', '.join(failed) or 'žádné'} z {len(verdicts)} registrací (rozhoduje registrované čtení: různá slova {words['high']}, `sh` {words['plume']})", (result.Number("failed registrations", len(failed), "", "registrací s neprošlou kontrolou"),), bounds=result.control_bounds(runs[('high', "a'")], "high a'")),
        verdict=result.from_control(words["high"]),
        facts=("I221",),
        reads="zapsané EVA hlavní podoby slova (podoba lavice / `ch` / `ee`; profil abecedy se neuplatní), čtení jednotek jen pro vzdálenost sousedů; text odstavců po rukou",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[dict, dict, str, dict]:
    runs = controls(setting)
    texts = [hand_text(h, setting) for h in HANDS]
    banner = sources.banner(*texts)
    first = True
    for run in runs.values():
        print(run.header(banner) if first else run.header())
        first = False

    hands = [hand_data(h, setting) for h in HANDS]
    print("\n" + "=" * 110 + "\nTHE FORMS IN THE MANUSCRIPT (words = (prefix, sign, number of e, continuation); plume (prefix, number of e, continuation))")
    for data in hands:
        describe(data)

    started = time.time()
    blocks: dict[tuple[str, str], list[Block]] = {}
    for data in hands:
        for family in FAMILIES:
            tokens = data.families[family]
            blocks[(data.name, family)] = blocks_of(tokens, data.readings)
            runs[(family, "a")].manuscript(data.name, tokens)
            runs[(family, "a'")].manuscript(data.name, tokens)
            for b in NEIGHBOUR_KEYS:
                runs[(family, b)].manuscript(data.name, company(tokens, data.readings, blocks[(data.name, family)]))
            for label, side in data.beside[family].items():
                runs[(family, "a")].manuscript(f"{data.name} {label}", side, verdict=False)
                runs[(family, "a'")].manuscript(f"{data.name} {label}", side, verdict=False)
                side_blocks = blocks_of(side, data.readings)
                for b in NEIGHBOUR_KEYS:
                    runs[(family, b)].manuscript(f"{data.name} {label}", company(side, data.readings, side_blocks), verdict=False)
        print(f"  manuscript {data.name} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    for data in hands:
        for family in FAMILIES:
            tokens = data.families[family]
            for k in range(REPLICATES):
                text = f"{data.name} #{k}"
                for label, planted in candidates(tokens, runs[(family, "a")].stream("controls", text)).items():
                    runs[(family, "a")].candidate(label, text, planted)
                    runs[(family, "a'")].candidate(label, text, planted)
                    moved = blocks_of(planted, data.readings) if label.startswith("nbr") else blocks[(data.name, family)]
                    for b in NEIGHBOUR_KEYS:
                        runs[(family, b)].candidate(label, text, company(planted, data.readings, moved))
            print(f"  controls {data.name} {family} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nREADING (the rule of the header)")
    for line in reading(verdicts):
        print("  " + line)
    words = {family: family_reading(verdicts, family)[0] for family in FAMILIES}
    return runs, verdicts, banner, words


def family_reading(verdicts: dict, family: str) -> tuple[str, list[str]]:
    def count(key: str, word: str) -> int:
        return sum(u.word == word for u in verdicts[(family, key)].units)

    def passed(key: str) -> bool:
        return not verdicts[(family, key)].failed

    halves = {"page": ("a", "a'"), "neighbours": NEIGHBOUR_KEYS}
    differs = {h: any(passed(k) and count(k, "holds") >= 2 for k in keys) for h, keys in halves.items()}
    same = {h: not differs[h] and any(passed(k) and count(k, "no") >= 2 for k in keys) for h, keys in halves.items()}
    tested = {h: any(passed(k) for k in keys) for h, keys in halves.items()}
    if any(differs.values()):
        word = "holds"
    elif all(same.values()):
        word = "no"
    elif all(tested.values()):
        word = "weak"
    else:
        word = "undecided"
    keys = [k for ks in halves.values() for k in ks]
    lines = [f"{family} ({k}): {verdicts[(family, k)].word}" + (f" (checks failed: {', '.join(verdicts[(family, k)].failed)})" if verdicts[(family, k)].failed else "") + "; hands " + " / ".join(u.word for u in verdicts[(family, k)].units) for k in keys]
    for h in halves:
        state = "differs" if differs[h] else "the same (no, with power)" if same[h] else "not shown" if tested[h] else "untested (every check failed)"
        lines.append(f"{family}: the {h} half: {state}")
    lines.append(f"{family}: NOT ONE WORD: {word}")
    return word, lines


def reading(verdicts: dict) -> list[str]:
    out = []
    words = {}
    for family in FAMILIES:
        words[family], lines = family_reading(verdicts, family)
        out += lines
    fits = {"holds": "RemoteFox's", "no": "Fable's", "weak": "neither (weak)", "undecided": "neither (undecided)"}[words["high"]]
    out.append(f"THE THREE FORMS ARE DIFFERENT WORDS: {words['high']}; the prediction that fits: {fits}; the same for sh: {words['plume']}")
    return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
