"""
Are rings 1 and 3 of f57v rewrite rules? Four tests of RemoteFox's guesses of 1 Nov 2026, each registered before the
manuscript is measured, with a null by the same code and a planted control, under one family-wise correction.

Question  RemoteFox (chat, 1 Nov 2026): "moje teorie původně byla že kolo 1 a 3 jsou přepisovací pravidla. a text na
          nich je možná jen návod jak je použít. jenže to že je tam jen jedno q a text přitom qo- dělá každou chvíli
          tohle krapet rozbíjí"; "možná je to dané geometrií. například 172 v tomhle kvadrantu tou jednou nožičkou
          míří na qokar. možná vždycky míří na slovo co se používá nějak častěji nebo tak něco"; "teď fakt hledám
          random korelace, nevím." Hence four tests at once, as one family:
          1 q as a rule of the item qokar (r1:39, the only q of the wheel): is a word-initial q set by the unit after
            its o completely (a rule), in part, or not at all?
          2 the pairs of single marks next to each other on ring 1 (vs ar, o d, l m, f o, s y, a r, v r, d o l, o k)
            as rewrite rules X <-> Y: do words that differ by exactly that swap stand near each other more often than
            words that differ by a swap of other letters of the same frequency?
          3 (descriptive, no verdict) where the leg of sign 172 (place 17 of every quarter of the row) points, and
            how much the text uses the item it points at, against the other items of its ring;
          4 p and f (bare and in a bench) in the first line of a paragraph against the other lines.
Measures  1 word tokens that start o or qo (the population): Q = the q, U = the unit after the o ('#' at the end of
            the word), E = the last letter of the word before in its line ('^' at the start of the line), L = the
            place in the line (first, middle, last, alone). I(Q;U), H(Q|U), I(Q;E|U), I(Q;L|U), plug-in, in bits.
          2 a letter pair P = {X, Y}: the minimal pairs of word types (same length, one position, X in one, Y in the
            other); O = token pairs of a minimal pair of P on one line (adjacent lines: within one line or on two
            lines next to each other; one page); E = their expectation with the words shuffled inside every page (for
            the page: across the pages of the hand); rho = log((O + 1/2) / (E + 1/2)). A pair's z = (rho - mean) / sd
            over the K comparison pairs nearest to it in log M, M = the token pairs of its minimal pairs in the whole
            text (a frequency, no place): the comparison pairs are every other letter pair with M >= M_MIN, the ring
            pairs left out. T = the mean z of the testable ring pairs. Main: the line, the first and the last word of
            every line left out (A21; skill: edge words out of any measure of word links).
          3 the leg as a straight line fitted to the ink of the scan (PCA of the dark pixels, weighted by darkness,
            in a band of +-LEG_BAND px along a stroke picked by eye on the scan, LEGS), produced outward to ring 1
            and inward to ring 3 (the radii of box.sources.wheel.INK_BANDS: inner edge, middle, outer edge); a tilt
            of +-LEG_TILT degrees beside. For the item hit: tokens equal to it, tokens holding it as a run of
            letters, and its share of the pieces of the cheapest decompositions of the words (box.wheel.envelope,
            wheel mode, rings 1, 3, 4, ring 2 the input; a piece's weight split over the places it stands at), each
            with the rank among the items of its ring.
          4 R = (p/f per unit in the first line of a paragraph) / (p/f per unit in its other lines), the first word
            of every line left out (E5 measured the first word of the paragraph; A21 the sign before a line); log R.
Nulls     1 Q shuffled among the o-words of the same page (I(Q;U)), of the same page and U (I(Q;E|U), I(Q;L|U));
            H(Q|U) against texts written by the rule (rule plants, a fresh set), so "seen" = q is not the rule.
          2 the comparison distribution: T of fake rings, the testable ring pairs carried over by a permutation of the
            letters inside bands of BAND letters of like frequency (same shape: four pairs share o; each image a pair
            of the comparison pool, each z against its own frequency neighbours; the same code). Beside it the words
            shuffled inside every page (must not be seen).
          4 the first line of every paragraph of two lines or more dealt to a random line of that paragraph.
          z rank = the normal quantile of the rank p = (1 + draws at or above) / (1 + draws); seen = z rank >= Z_SEEN.
Control   in the shape of the manuscript (its words, lines, pages, lengths), ~SLIPS local slips.
          1 the o-words of the manuscript with their own U, E, L and pages, Q written anew: "rule" (q exactly before
            ok / ot, RemoteFox's qokar; SLIPS of the q flipped), "partial" (q likelier before ok / ot and after -y,
            PARTIAL, about the strength of I160), "random" (q at the rate of its page).
          2 on the manuscript shuffled inside every page: "twins": in PLANT_LINES of the lines a word with a letter of
            a ring pair is copied over another word of the same line with that letter swapped (SLIPS of the copies get one more wrong letter); "blind": the same for
            as many comparison pairs, each a frequency neighbour of a ring pair (the ring pairs must not come out);
            "shuffled": the words shuffled inside every page.
          4 "spread": every p/f (beyond the first words) dealt to a random unit place of its page; "first lines":
            the spread text with p/f pulled into the first lines to a ratio PLANT_RATIO.
          Checks: the planted mechanism seen in >= 90 % of its texts, the others not seen in >= 90 %.
Merged    the wheel alphabet (envelope.unit_options in wheel_before_9nov, the wheel mode of its runs, the decompositions
          too): sh and ch one letter each, a bench gallows a unit of
          its own (^k ^t ^p ^f), the a family spelled into its glyphs (aiin = a i i n), k t p f apart, r s apart; the
          first reading of every unit (his {a|b} and the ZL alternatives not taken).
Text      the text of paragraphs as box.sources reads it (his reading where he read the page: f49v, f58r, f66r,
          f85r1; ZL elsewhere). Test 4 also his four pages alone (own control), the same pages in ZL, ZL everywhere,
          the sections ($I of the page). Paragraphs are ZL's (corpus.paragraph_tokens) on his pages too; the blank
          lines of his files fall on the same lines (checked by hand, 1 Nov 2026; his blocks add label columns).
Verdict   per test z rank >= Z_SEEN, one-sided p <= 0.05 / 4: Bonferroni over the four tests (test 3 counted though
          it has no p). Holm-adjusted p printed beside. Test 1's rule: rule rejected = "seen" against rule plants.
Post hoc  test 2 (after the first look, outside the checks and the verdict): without the commonest minimal pair of
          every ring pair, without the page richest in ring co-locations, without one-letter words, the two halves
          of the book (pages alternately).

Run from data/:
mkdir -p results/2026-11-01_wheel_rules && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/wheel_rules.py > results/2026-11-01_wheel_rules/wheel_rules_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import itertools
import statistics
import numpy as np
from PIL import Image
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Sequence

from box import control
from box import sources
from box.sources import paths
from box.wheel import envelope
from box.control import streams
from box.sources import wheel as wheel_data

SEED = 20261101
TESTS = 4
FAMILY_ALPHA = 0.05
ALPHA = FAMILY_ALPHA / TESTS
Z_SEEN = statistics.NormalDist().inv_cdf(1 - ALPHA)
HOLDS = f"z rank >= {Z_SEEN:.4f}"
NOT_SEEN = f"z rank < {Z_SEEN:.4f}"
SHOW = ("value", "null mean", "null sd", "excess", "z", "p", "z rank")
SLIPS = 0.04
BENCH = "^"
BENCH_EVA = {"^k": "ckh", "^t": "cth", "^p": "cph", "^f": "cfh"}
HIGH = frozenset({"k", "t", "p", "f", "^k", "^t", "^p", "^f"})
RULE_UNITS = frozenset({"k", "t"})
PARTIAL = {(True, True): 0.85, (True, False): 0.65, (False, True): 0.25, (False, False): 0.10}
PF = frozenset({"p", "f", "^p", "^f"})
LETTER_MIN = 100
M_MIN = 200
NEIGHBOURS = 15
PLANT_LINES = 0.03
BAND = 6
PLANT_RATIO = 1.5
SCALES = ("line", "adjacent", "page")
OUTPUT_RINGS = (1, 3, 4)
LEG_BAND = 4
LEG_TILT = 5.0
LEGS = {
    1: (("leg", (2322, 778), (2353, 793)),),
    2: (
        ("leg", (2410, 2062), (2419, 2101)),
        ("upper part", (2411, 2062), (2405, 2082)),
        ("lower part", (2405, 2082), (2419, 2101)),
    ),
    3: (("leg", (1197, 2191), (1153, 2190)),),
    4: (("leg", (919, 1022), (918, 990)),),
}
HIS_TARGETS = {1: "sh or ofol", 2: "dkals (drawn, then bent away from oty)", 3: "qokar", 4: "(not named)"}
DRAWS = 1999
PLANT_DRAWS = 199
PLANT_TEXTS = 20

PREDICTION_1 = """dependence I(Q;U): rule and partial plants seen in >= 90 %, random not seen in >= 90 %; the book seen (I160
    found 0.214 bits on 5 pages). Not a rule (H(Q|U) above the rule plants): partial and random plants seen, rule plants
    (a fresh set) not seen; the book seen, so q is NOT a rule of the unit after o (qok 79 and ok 62 words on I160's 5
    pages already say so). Previous word end I(Q;E|U): partial seen, rule and random not; the book seen (I160 0.111 bits)."""
PREDICTION_2 = """twins planted for the ring pairs seen in >= 90 %, blind twins (frequency neighbours) and the shuffled text not
    seen in >= 90 %. The book: agentka expects not seen (I37, I76, I213: swaps of ring marks are no commoner than others
    among similar words); similar words cluster on a line for every pair, the frequency-matched comparison removes that."""
PREDICTION_4 = """first lines planted seen in >= 90 %, spread not seen in >= 90 %. The book seen (P1, E13: p and f gather in the first
    line of a paragraph beyond its first word); his four pages (20 paragraphs) probably without power."""
CHANGES = """1 Nov 2026, two probes of the plants only (no manuscript row), before this registration. Test 2: (a) the null of
    random sets of comparison pairs let 1 of 5 page-shuffled texts through (the ring pairs share letters, four of them o,
    and their z's move together): now fake rings (letters permuted inside frequency bands, the same shape); (b) twins in
    10 % of the lines gave T about 4 against a null sd 0.4: now 3 %; (c) the plants stood on the manuscript and so
    carried its own line signal (blind twins T 0.64, not seen): now on the manuscript shuffled inside every page. Test 1:
    the rule null had draws/4 rule plants, too few for a rank p under 0.0125: now as many as the draws."""


def main() -> None:
    args = parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    setting = sources.using()
    book_text = setting.pages()
    zl_text = sources.pages(reading="zl")
    his = set(sources.read_pages())
    book = load(book_text)
    zl = load(zl_text)
    texts = {
        "book": book,
        "his pages": [page for page in book if page.name in his],
        "his pages in ZL": [page for page in zl if page.name in his],
        "ZL": zl,
    }
    print(sources.banner(book_text, zl_text))
    describe(texts)
    pairs = PairSetup.of(book)
    print(pairs.describe())
    runs = register(pairs, args.probe)
    summary = {"tests": {}}
    summary["tests"]["1 q rule"] = test_q(runs, book, args)
    summary["tests"]["2 ring 1 pairs"] = test_pairs(runs, book, pairs, args)
    summary["tests"]["4 p/f first line"] = test_first_line(runs, texts, args)
    if args.probe:
        return

    summary["tests"]["3 leg of 172"] = test_leg(book_text)
    summary["family"] = family(summary["tests"])
    (out / "wheel_rules_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", "utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", default="results/2026-11-01_wheel_rules")
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--plant-draws", type=int, default=PLANT_DRAWS)
    parser.add_argument("--plants", type=int, default=PLANT_TEXTS)
    parser.add_argument("--probe", action="store_true", help="plants and nulls only, no manuscript row")
    return parser.parse_args()


def load(text: sources.manuscript.Text) -> list[Page]:
    """The pages of box.sources as lines of words in the wheel alphabet, every line with its paragraph."""
    out = []
    for page in text:
        lines = []
        for number, paragraph in enumerate(page.paragraphs):
            for at, line in enumerate(paragraph):
                lines.append(Line(line[0].locus, number, at == 0, tuple(word_letters(word.written) for word in line)))
        out.append(Page(page.name, page.hand, page.picture, tuple(lines)))
    return out


def word_letters(written: str) -> tuple[str, ...]:
    """A word in the wheel alphabet: a bench gallows one unit ^X, every other unit its first reading spelled (sh, ch one letter)."""
    out: list[str] = []
    for options in envelope.unit_options(written, envelope.SPLIT_MODE):
        if any(option.reading == envelope.LIGATURE_FIRST for option in options):
            out.append(BENCH + options[-1].signs[1])
            continue
        out += envelope.spell(options[0].signs)[0]
    return tuple(out)


def describe(texts: dict[str, list[Page]]) -> None:
    print("\nTEXTS (wheel alphabet; text of paragraphs)")
    for name, pages in texts.items():
        lines = [line for page in pages for line in page.lines]
        words = sum(len(line.words) for line in lines)
        units = sum(len(word) for line in lines for word in line.words)
        paragraphs = sum(line.first for line in lines)
        print(
            f"  {name:16} {len(pages):4} pages {paragraphs:4} paragraphs {len(lines):5} lines {words:6} words {units:7} units"
        )


def register(pairs: PairSetup, probe: bool) -> dict[str, control.Control]:
    """Every Control with its header, printed before anything is measured."""
    rules = {
        "1 q dependence": rule(
            "I(Q;U) against Q shuffled in the page", ("rule", "partial"), ("random",), "partial", PREDICTION_1
        ),
        "1 q not a rule": rule("H(Q|U) against rule plants", ("partial", "random"), ("rule",), "partial", PREDICTION_1),
        "1 q previous end": rule(
            "I(Q;E|U) against Q shuffled in page and U", ("partial",), ("rule", "random"), "partial", PREDICTION_1
        ),
        "2 pairs": rule(
            "T against random comparison pair sets", ("twins",), ("blind", "shuffled"), "twins", PREDICTION_2
        ),
        "4 first line book": rule(
            "log R against the first line dealt", ("first lines",), ("spread",), "first lines", PREDICTION_4
        ),
        "4 first line his pages": rule(
            "log R against the first line dealt", ("first lines",), ("spread",), "first lines", PREDICTION_4
        ),
    }
    runs = {}
    for name, found in rules.items():
        run = control.Control(f"wheel_rules {name}", found, given, SEED, None, __file__, streams="row")
        extra = (
            f"; ring pairs {pairs.testable_names()}, comparison pool {len(pairs.pool)}" if name.startswith("2") else ""
        )
        print("\n" + run.header(f"test {name}{extra}"))
        runs[name] = run
    if probe:
        print("PROBE: plants and nulls only, no manuscript row")
    return runs


def rule(what: str, seen: tuple[str, ...], unseen: tuple[str, ...], reference: str, prediction: str) -> control.Rule:
    checks = [control.Check(f"plant {name}", f"plant {name}", HOLDS, "at least 0.9") for name in seen]
    checks += [control.Check(f"plant {name}", f"plant {name}", NOT_SEEN, "at least 0.9") for name in unseen]
    return control.Rule(
        holds=HOLDS,
        checks=tuple(checks),
        power=control.Power(effect="excess", sd="null sd", reference=f"plant {reference}", share=0.5),
        show=SHOW,
        prediction=f"{what}. {prediction}",
        changes=CHANGES,
    )


def given(values: dict, rng: random.Random) -> dict:
    """The values computed outside the box (the same code for every row): a row takes them as they are."""
    return values


def against(value: float, nulls: Sequence[float]) -> dict[str, float]:
    """A value against its null draws: mean, sd, excess, z, the rank p (upper tail) and its normal quantile."""
    xs = np.asarray(nulls, dtype=float)
    mean = float(xs.mean())
    sd = float(xs.std(ddof=1))
    p = (1 + int((xs >= value - 1e-12).sum())) / (1 + len(xs))
    return {
        "value": value,
        "null mean": mean,
        "null sd": sd,
        "excess": value - mean,
        "z": (value - mean) / sd if sd > 0 else math.nan,
        "p": p,
        "z rank": statistics.NormalDist().inv_cdf(1 - p),
        "draws": len(xs),
    }


def report(run: control.Control) -> dict:
    verdict = run.verdict()
    print(run.report(verdict))
    rows = {
        f"{row.kind} {row.name} {row.text}": {k: row.values.get(k) for k in (*SHOW, "draws")}
        for row in run.rows
        if row.kind != "candidate"
    }
    plants = defaultdict(list)
    for row in run.rows:
        if row.kind == "candidate":
            plants[row.name].append(row.values["z rank"])
    seen = {name: f"{sum(z >= Z_SEEN for z in zs)} of {len(zs)} seen" for name, zs in plants.items()}
    units = {
        u.unit: {"word": u.word, "power": u.power, "seen at power": u.seen, "share of plant": u.seen_share}
        for u in verdict.units
    }
    return {"verdict": verdict.word, "failed checks": verdict.failed, "plants": seen, "rows": rows, "units": units}


def test_q(runs: dict[str, control.Control], pages: list[Page], args: argparse.Namespace) -> dict:
    print(f"\n{'#' * 110}\nTEST 1: q as a rule of qokar (r1:39)")
    words = OWords.of(pages)
    print(q_table(pages))
    dependence, not_rule, previous = runs["1 q dependence"], runs["1 q not a rule"], runs["1 q previous end"]
    rule_null = [
        conditional_entropy(plant_q(words, "rule", streams.np_rng(SEED, "rule null", k)), words.unit)
        for k in range(args.draws)
    ]
    for kind in ("rule", "partial", "random"):
        for k in range(args.plants):
            q = plant_q(words, kind, streams.np_rng(SEED, "q plant", kind, k))
            found = q_measures(words, q, args.plant_draws, ("plant", kind, k))
            dependence.candidate(f"plant {kind}", f"{kind} {k}", found["dependence"], given)
            not_rule.candidate(
                f"plant {kind}", f"{kind} {k}", against(conditional_entropy(q, words.unit), rule_null), given
            )
            previous.candidate(f"plant {kind}", f"{kind} {k}", found["previous"], given)
    if args.probe:
        return {
            name: report(run)
            for name, run in (("dependence", dependence), ("not a rule", not_rule), ("previous", previous))
        }

    found = q_measures(words, words.q, args.draws, ("manuscript",))
    dependence.manuscript("book", found["dependence"], given)
    not_rule.manuscript("book", against(conditional_entropy(words.q, words.unit), rule_null), given)
    previous.manuscript("book", found["previous"], given)
    dependence.manuscript("place in line I(Q;L|U)", found["place"], given, verdict=False)
    for hand in sorted(set(words.hand)):
        keep = words.hand == hand
        if keep.sum() < 200:
            continue
        part = words.subset(keep)
        dependence.manuscript(
            f"hand {hand}",
            q_measures(part, part.q, args.plant_draws, ("hand", hand))["dependence"],
            given,
            verdict=False,
        )
    print(q_information(words))
    return {
        name: report(run)
        for name, run in (("dependence", dependence), ("not a rule", not_rule), ("previous", previous))
    }


def q_table(pages: list[Page]) -> str:
    """What q stands before, in the book and by hand; the share of q among the o-words by the unit after o."""
    rows = []
    for hand in ("all", *sorted({page.hand for page in pages})):
        tally = Counter()
        units = defaultdict(Counter)
        for page in pages:
            if hand != "all" and page.hand != hand:
                continue
            for line in page.lines:
                for word in line.words:
                    if not word or word[0] not in ("q", "o"):
                        continue
                    if word[0] == "q" and (len(word) < 2 or word[1] != "o"):
                        tally["q + not o"] += 1
                        continue
                    rest = word[1:] if word[0] == "q" else word
                    unit = rest[1] if len(rest) > 1 else "#"
                    q = word[0] == "q"
                    kind = "high" if unit in HIGH else "other"
                    tally[("q" if q else "") + "o + " + kind] += 1
                    units[unit][q] += 1
        qo = tally["qo + high"] + tally["qo + other"]
        if qo + tally["q + not o"] < 30:
            continue
        q_all = qo + tally["q + not o"]
        high = tally["qo + high"] / max(1, tally["qo + high"] + tally["o + high"])
        other = tally["qo + other"] / max(1, tally["qo + other"] + tally["o + other"])
        rows.append(
            f"  {hand:4} q words {q_all:5}: before o + high {tally['qo + high'] / q_all:6.1%}, o + other {tally['qo + other'] / q_all:6.1%}, "
            f"not before o {tally['q + not o'] / q_all:5.1%} | q among o-words: o + high {high:6.1%} ({tally['qo + high']}/{tally['qo + high'] + tally['o + high']}), "
            f"o + other {other:6.1%} ({tally['qo + other']}/{tally['qo + other'] + tally['o + other']})"
        )
        if hand == "all":
            common = sorted(units, key=lambda u: -sum(units[u].values()))[:16]
            detail = ", ".join(f"{BENCH_EVA.get(u, u)} {units[u][True]}/{sum(units[u].values())}" for u in common)
    return (
        "\n(a) WHAT q STANDS BEFORE (high = k t p f and the benches)\n"
        + "\n".join(rows)
        + f"\n  book, q-words / o-words by the unit after o: {detail}"
    )


def q_measures(words: OWords, q: np.ndarray, draws: int, stream: tuple) -> dict[str, dict]:
    """I(Q;U) against Q shuffled in the page; I(Q;E|U), I(Q;L|U) against Q shuffled in page and U."""
    rng = streams.np_rng(SEED, "q null", *stream)
    by_page = Strata(words.page)
    by_page_unit = Strata(words.page * 1000 + words.unit)
    dependence, previous, place = [], [], []
    for _ in range(draws):
        dependence.append(mutual_information(by_page.shuffle(q, rng), words.unit))
        shuffled = by_page_unit.shuffle(q, rng)
        previous.append(conditional_mi(shuffled, words.before, words.unit))
        place.append(conditional_mi(shuffled, words.place, words.unit))
    return {
        "dependence": against(mutual_information(q, words.unit), dependence),
        "previous": against(conditional_mi(q, words.before, words.unit), previous),
        "place": against(conditional_mi(q, words.place, words.unit), place),
    }


def plant_q(words: OWords, kind: str, rng: np.random.Generator) -> np.ndarray:
    """Q written anew on the manuscript's o-words: by the rule (with slips), partly, or at random at the page's rate."""
    if kind == "rule":
        q = np.isin(words.unit, words.codes(RULE_UNITS))
        return q ^ (rng.random(len(q)) < SLIPS)
    if kind == "partial":
        rule = np.isin(words.unit, words.codes(RULE_UNITS))
        after_y = words.before == words.end_code("y")
        p = np.array([PARTIAL[bool(a), bool(b)] for a, b in zip(rule, after_y)])
        return rng.random(len(p)) < p
    if kind == "random":
        rates = np.bincount(words.page, weights=words.q) / np.bincount(words.page)
        return rng.random(len(words.q)) < rates[words.page]
    raise ValueError(f"unknown q plant {kind!r}")


def q_information(words: OWords) -> str:
    h = entropy(Counter(words.q.tolist()))
    i = mutual_information(words.q, words.unit)
    return (
        f"\n(b) INFORMATION (book, {len(words.q)} o-words, q in {words.q.mean():.1%}): H(Q) {h:.3f} bits, I(Q;U) {i:.3f}, "
        f"H(Q|U) {h - i:.3f} ({(h - i) / h:.0%} of the uncertainty left), I(Q;E|U) {conditional_mi(words.q, words.before, words.unit):.3f}, "
        f"I(Q;L|U) {conditional_mi(words.q, words.place, words.unit):.3f}; a rule with {SLIPS:.0%} slips leaves about {binary_entropy(SLIPS):.3f}"
    )


def entropy(counts: Counter | np.ndarray) -> float:
    xs = np.asarray(list(counts.values()) if isinstance(counts, Counter) else counts, dtype=float)
    xs = xs[xs > 0]
    p = xs / xs.sum()
    return float(-(p * np.log2(p)).sum())


def binary_entropy(p: float) -> float:
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def joint_entropy(*columns: np.ndarray) -> float:
    key = np.zeros(len(columns[0]), dtype=np.int64)
    for column in columns:
        key = key * (int(column.max()) + 1) + column.astype(np.int64)
    return entropy(np.unique(key, return_counts=True)[1])


def mutual_information(q: np.ndarray, x: np.ndarray) -> float:
    return joint_entropy(q) + joint_entropy(x) - joint_entropy(q, x)


def conditional_entropy(q: np.ndarray, x: np.ndarray) -> float:
    return joint_entropy(q, x) - joint_entropy(x)


def conditional_mi(q: np.ndarray, x: np.ndarray, given_column: np.ndarray) -> float:
    return (
        joint_entropy(q, given_column)
        + joint_entropy(x, given_column)
        - joint_entropy(q, x, given_column)
        - joint_entropy(given_column)
    )


def test_pairs(runs: dict[str, control.Control], pages: list[Page], pairs: PairSetup, args: argparse.Namespace) -> dict:
    print(f"\n{'#' * 110}\nTEST 2: the pairs of marks of ring 1 as rewrite rules")
    run = runs["2 pairs"]
    blind = pairs.blind(streams.rng(SEED, "blind pairs"))
    print(f"  blind pairs (a frequency neighbour of each ring pair): {', '.join(pairs.name(p) for p in blind)}")
    for kind in ("twins", "blind", "shuffled"):
        for k in range(args.plants):
            rng = streams.rng(SEED, "pair plant", kind, k)
            planted = shuffle_pages(pages, rng)
            if kind != "shuffled":
                planted = plant_twins(planted, pairs, pairs.testable if kind == "twins" else blind, rng)
            found = pairs.measure(planted, ("line",), interior=True)["line"]
            run.candidate(
                f"plant {kind}",
                f"{kind} {k}",
                pairs.against(found, streams.rng(SEED, "pair null", kind, k), args.draws),
                given,
            )
    if args.probe:
        return report(run)

    main = pairs.measure(pages, SCALES, interior=True)
    edges = pairs.measure(pages, SCALES, interior=False)
    run.manuscript("book, line", pairs.against(main["line"], streams.rng(SEED, "pair null", "book"), args.draws), given)
    for scale in ("adjacent", "page"):
        run.manuscript(
            f"book, {scale}",
            pairs.against(main[scale], streams.rng(SEED, "pair null", scale), args.draws),
            given,
            verdict=False,
        )
    run.manuscript(
        "book, line, edge words in",
        pairs.against(edges["line"], streams.rng(SEED, "pair null", "edges"), args.draws),
        given,
        verdict=False,
    )
    print(pairs.table(main))
    robust = pairs.robustness(pages, main["line"], args.draws)
    for name, values in robust.items():
        run.post_hoc(name, name, values, given)
    print(pairs.examples(pages))
    found = report(run)
    found["pairs"] = pairs.per_pair(main)
    return found


def shuffle_pages(pages: list[Page], rng: random.Random) -> list[Page]:
    """The words of every page dealt again over its word places (lines keep their lengths)."""
    out = []
    for page in pages:
        words = [word for line in page.lines for word in line.words]
        rng.shuffle(words)
        lines, at = [], 0
        for line in page.lines:
            lines.append(Line(line.locus, line.paragraph, line.first, tuple(words[at : at + len(line.words)])))
            at += len(line.words)
        out.append(Page(page.name, page.hand, page.section, tuple(lines)))
    return out


def plant_twins(pages: list[Page], pairs: PairSetup, planted: Sequence[int], rng: random.Random) -> list[Page]:
    """
    In PLANT_LINES of the lines a word with a letter of a planted pair is copied with that letter swapped over another
    interior word of the line; SLIPS of the copies get one more wrong letter.
    """
    swaps = defaultdict(list)
    for index in planted:
        x, y = pairs.letters[index]
        swaps[x].append(y)
        swaps[y].append(x)
    alphabet = list(pairs.letter_counts)
    weights = list(pairs.letter_counts.values())
    out = []
    for page in pages:
        lines = []
        for line in page.lines:
            words = list(line.words)
            inner = list(range(1, len(words) - 1))
            if len(inner) >= 2 and rng.random() < PLANT_LINES:
                sources_at = [(at, i) for at in inner for i, letter in enumerate(words[at]) if letter in swaps]
                if sources_at:
                    at, i = rng.choice(sources_at)
                    twin = list(words[at])
                    twin[i] = rng.choice(swaps[twin[i]])
                    if rng.random() < SLIPS:
                        j = rng.randrange(len(twin))
                        twin[j] = rng.choices(alphabet, weights)[0]
                    words[rng.choice([x for x in inner if x != at])] = tuple(twin)
            lines.append(Line(line.locus, line.paragraph, line.first, tuple(words)))
        out.append(Page(page.name, page.hand, page.section, tuple(lines)))
    return out


def test_first_line(runs: dict[str, control.Control], texts: dict[str, list[Page]], args: argparse.Namespace) -> dict:
    print(f"\n{'#' * 110}\nTEST 4: p and f in the first line of a paragraph")
    out = {}
    for name, text in (("4 first line book", "book"), ("4 first line his pages", "his pages")):
        run = runs[name]
        table = LineTable.of(texts[text])
        for kind in ("first lines", "spread"):
            for k in range(args.plants):
                planted = table.plant(kind, streams.np_rng(SEED, "pf plant", text, kind, k))
                run.candidate(
                    f"plant {kind}",
                    f"{kind} {k}",
                    planted.against(args.plant_draws, streams.np_rng(SEED, "pf null", text, kind, k)),
                    given,
                )
        if not args.probe:
            run.manuscript(text, table.against(args.draws, streams.np_rng(SEED, "pf null", text)), given)
            beside = {"his pages": ("his pages in ZL",), "book": ("ZL",)}[text]
            for other in beside:
                run.manuscript(
                    other,
                    LineTable.of(texts[other]).against(args.draws, streams.np_rng(SEED, "pf null", other)),
                    given,
                    verdict=False,
                )
            run.manuscript(
                f"{text}, first words in",
                LineTable.of(texts[text], first_word=True).against(
                    args.draws, streams.np_rng(SEED, "pf null", text, "first")
                ),
                given,
                verdict=False,
            )
            if text == "book":
                for section in sorted({page.section for page in texts[text]}):
                    part = LineTable.of([page for page in texts[text] if page.section == section])
                    if part.paragraphs_of_two() >= 5:
                        run.manuscript(
                            f"section {section}",
                            part.against(args.draws, streams.np_rng(SEED, "pf null", section)),
                            given,
                            verdict=False,
                        )
                print(rates(texts))
        out[text] = report(run)
    return out


def rates(texts: dict[str, list[Page]]) -> str:
    rows = ["\nRATES (p/f per 1000 units, first word of every line left out): first line / other lines"]
    for name, pages in texts.items():
        table = LineTable.of(pages)
        first, other = table.rates(table.first)
        rows.append(
            f"  {name:16} {1000 * first:6.1f} / {1000 * other:6.1f}  (pf {int(table.pf.sum())}, units {int(table.units.sum())})"
        )
    for section in sorted({page.section for page in texts["book"]}):
        table = LineTable.of([page for page in texts["book"] if page.section == section])
        first, other = table.rates(table.first)
        rows.append(
            f"  section {section:8} {1000 * first:6.1f} / {1000 * other:6.1f}  ({len({line for line in table.paragraph})} paragraphs)"
        )
    return "\n".join(rows)


def test_leg(text: sources.manuscript.Text) -> dict:
    """Where the leg of 172 points in every quarter, and how much the text uses what it points at (description)."""
    print(f"\n{'#' * 110}\nTEST 3: where the leg of 172 points (description, no verdict)")
    scan = np.asarray(Image.open(paths.F57V_SCAN).convert("L"), dtype=float)
    row = wheel_data.row()
    usage = ItemUsage.of(text)
    targets = {}
    for quarter, strokes in LEGS.items():
        sign = row[17 * quarter - 1]
        print(
            f"\n  quarter {quarter}: 172 = row place {17 * quarter - 1} (from 0) at {sign.start:.2f} to {sign.end:.2f} degrees; RemoteFox: {HIS_TARGETS[quarter]}"
        )
        for name, start, end in strokes:
            leg = Leg.fit(scan, start, end)
            hits = leg.hits()
            print(
                f"    {name:10} centre ({leg.centre[0]:.0f}, {leg.centre[1]:.0f}) r {leg.radius():.0f} at {leg.angle():.2f} deg; tilt {leg.tilt():+.1f} deg from the ray (+ clockwise), spread +-{leg.spread:.1f} deg"
            )
            for ring, edge, angle, item in hits:
                print(f"      ring {ring} {edge:6} at {angle:7.2f} deg: {item}")
            for tilt in (-LEG_TILT, LEG_TILT):
                moved = leg.turned(tilt).hits()
                print(
                    f"      tilt {tilt:+.0f}: ring 1 middle {[f'{a:.1f} {i}' for r, e, a, i in moved if r == 1 and e == 'middle']}"
                )
            if name == "leg":
                targets[quarter] = next(item for ring, edge, _, item in hits if ring == 1 and edge == "middle")
    print(usage.table(targets))
    return {"targets": targets, "usage": usage.of_targets(targets), "needed": needed_pointers()}


def needed_pointers() -> dict[str, float]:
    """Pointers needed to see a mean percentile of the targets at z = Z_SEEN (uniform percentiles: sd 0.2887 / sqrt n)."""
    out = {
        f"mean percentile {m}": math.ceil((Z_SEEN * math.sqrt(1 / 12) / (m - 0.5)) ** 2) for m in (0.6, 0.65, 0.75, 0.9)
    }
    print(
        "\n  pointers needed, target and measure fixed in advance, z rank >= {:.2f}: {}".format(
            Z_SEEN, ", ".join(f"{k}: {v}" for k, v in out.items())
        )
    )
    return out


def family(tests: dict) -> dict:
    """Bonferroni (the verdicts already stand on p <= 0.05/4) and Holm over the main p of tests 1, 2, 4; test 3 has none."""
    main = {
        "1 q dependence (book)": tests["1 q rule"]["dependence"]["rows"]["manuscript book book"]["p"],
        "2 ring pairs (book, line)": tests["2 ring 1 pairs"]["rows"]["manuscript book, line book, line"]["p"],
        "4 p/f first line (book)": tests["4 p/f first line"]["book"]["rows"]["manuscript book book"]["p"],
        "3 leg of 172": 1.0,
    }
    order = sorted(main, key=main.get)
    holm, running = {}, 0.0
    for rank, name in enumerate(order):
        running = max(running, min(1.0, (TESTS - rank) * main[name]))
        holm[name] = running
    print(
        f"\nFAMILY: {TESTS} tests, alpha {FAMILY_ALPHA} -> per test {ALPHA} (z rank >= {Z_SEEN:.4f}); Holm-adjusted p:"
    )
    for name in order:
        print(
            f"  {name:30} p {main[name]:.4f}  Holm {holm[name]:.4f}  {'seen' if holm[name] <= FAMILY_ALPHA else 'not seen'}"
        )
    return {"p": main, "holm": holm}


@dataclass(frozen=True, slots=True)
class Line:
    locus: str
    paragraph: int
    first: bool
    words: tuple[tuple[str, ...], ...]


@dataclass(frozen=True, slots=True)
class Page:
    name: str
    hand: str
    section: str
    lines: tuple[Line, ...]


class Strata:
    """Positions grouped by a key; shuffle() deals the values again inside every group."""

    def __init__(self, key: np.ndarray) -> None:
        self.key = key
        self.base = np.argsort(key, kind="stable")

    def shuffle(self, values: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        order = np.lexsort((rng.random(len(values)), self.key))
        out = np.empty_like(values)
        out[self.base] = values[order]
        return out


@dataclass(frozen=True)
class OWords:
    """The o-words (o or qo at the start) with their q, unit after o, end of the word before, place in the line, page and hand as codes."""

    q: np.ndarray
    unit: np.ndarray
    before: np.ndarray
    place: np.ndarray
    page: np.ndarray
    hand: np.ndarray
    units: tuple[str, ...]
    ends: tuple[str, ...]

    @classmethod
    def of(cls, pages: list[Page]) -> OWords:
        rows = []
        for number, page in enumerate(pages):
            for line in page.lines:
                for at, word in enumerate(line.words):
                    if not word or word[0] not in ("q", "o") or (word[0] == "q" and (len(word) < 2 or word[1] != "o")):
                        continue
                    rest = word[1:] if word[0] == "q" else word
                    before = line.words[at - 1][-1] if at and line.words[at - 1] else "^"
                    place = (
                        "alone"
                        if len(line.words) == 1
                        else "first" if at == 0 else "last" if at == len(line.words) - 1 else "middle"
                    )
                    rows.append((word[0] == "q", rest[1] if len(rest) > 1 else "#", before, place, number, page.hand))
        units = tuple(sorted({r[1] for r in rows}))
        ends = tuple(sorted({r[2] for r in rows}))
        places = ("alone", "first", "middle", "last")
        return cls(
            np.array([r[0] for r in rows], dtype=np.int64),
            np.array([units.index(r[1]) for r in rows]),
            np.array([ends.index(r[2]) for r in rows]),
            np.array([places.index(r[3]) for r in rows]),
            np.array([r[4] for r in rows]),
            np.array([r[5] for r in rows]),
            units,
            ends,
        )

    def codes(self, units: frozenset[str]) -> list[int]:
        return [self.units.index(u) for u in units if u in self.units]

    def end_code(self, letter: str) -> int:
        return self.ends.index(letter) if letter in self.ends else -1

    def subset(self, keep: np.ndarray) -> OWords:
        return OWords(
            self.q[keep],
            self.unit[keep],
            self.before[keep],
            self.place[keep],
            self.page[keep],
            self.hand[keep],
            self.units,
            self.ends,
        )


class PairSetup:
    """
    The letters, the letter pairs, the ring pairs (adjacent marks of ring 1, read from box.sources.wheel), the
    testable ones and the comparison pool, by frequency only (M), fixed before anything is measured.
    """

    def __init__(self, pages: list[Page]) -> None:
        counts = Counter(letter for page in pages for line in page.lines for word in line.words for letter in word)
        self.letter_counts = {letter: n for letter, n in counts.most_common() if n >= LETTER_MIN}
        self.letters = [tuple(sorted(pair)) for pair in itertools.combinations(sorted(self.letter_counts), 2)]
        self.index = {pair: i for i, pair in enumerate(self.letters)}
        self.marks = ring_mark_pairs()
        self.ring = sorted({self.index[pair] for pair in self.marks if pair in self.index})
        self.untestable = [pair for pair in self.marks if pair not in self.index]
        interior = interior_pages(pages)
        types = Counter(word for page in interior for line in page for word in line)
        self.near = neighbours(types, self.index)
        mass = np.zeros(len(self.letters))
        add_pairs(mass, types, types, self.near)
        self.mass = mass / 2
        self.log_mass = np.log(self.mass + 1)
        self.testable = [i for i in self.ring if self.mass[i] >= M_MIN]
        self.pool = [i for i in range(len(self.letters)) if i not in self.ring and self.mass[i] >= M_MIN]
        self.reference = {i: self.nearest(i, self.pool) for i in (*self.ring, *self.pool)}

    @classmethod
    def of(cls, pages: list[Page]) -> PairSetup:
        return cls(pages)

    def name(self, index: int) -> str:
        return "/".join(BENCH_EVA.get(x, x) for x in self.letters[index])

    def testable_names(self) -> str:
        return ", ".join(self.name(i) for i in self.testable)

    def describe(self) -> str:
        ring = ", ".join(f"{self.name(i)} (M {self.mass[i]:.0f})" for i in self.ring)
        return (
            f"\nTEST 2 SETUP: {len(self.letter_counts)} letters with >= {LETTER_MIN} occurrences, {len(self.letters)} pairs; "
            f"ring 1 mark pairs {', '.join('/'.join(p) for p in self.marks)}; untestable (a letter under {LETTER_MIN} or a mark of two letters): "
            f"{', '.join('/'.join(p) for p in self.untestable) or 'none'}\n  ring pairs with M: {ring}; testable (M >= {M_MIN}): {self.testable_names()}; "
            f"comparison pool {len(self.pool)} pairs with M >= {M_MIN}"
        )

    def blind(self, rng: random.Random) -> list[int]:
        chosen: list[int] = []
        for i in self.testable:
            nearest = self.nearest(i, [j for j in self.pool if j not in chosen])
            chosen.append(rng.choice(nearest))
        return chosen

    def nearest(self, i: int, pool: Sequence[int]) -> list[int]:
        others = [j for j in pool if j != i]
        return sorted(others, key=lambda j: (abs(self.log_mass[j] - self.log_mass[i]), j))[:NEIGHBOURS]

    def measure(self, pages: list[Page], scales: Sequence[str], interior: bool) -> dict[str, np.ndarray]:
        """rho per letter pair at every scale."""
        lines = interior_pages(pages) if interior else [[list(line.words) for line in page.lines] for page in pages]
        found = colocation(lines, [page.hand for page in pages], self.index, len(self.letters))
        return {scale: np.log((found[scale][0] + 0.5) / (found[scale][1] + 0.5)) for scale in scales} | {"raw": found}

    def z(self, rho: np.ndarray, targets: Sequence[int]) -> np.ndarray:
        out = []
        for i in targets:
            ref = rho[self.reference[i]]
            out.append((rho[i] - ref.mean()) / ref.std(ddof=1))
        return np.array(out)

    def against(self, rho: np.ndarray, rng: random.Random, draws: int) -> dict[str, float]:
        value = float(self.z(rho, self.testable).mean())
        nulls = [float(self.z(rho, self.fake_ring(rng)).mean()) for _ in range(draws)]
        return against(value, nulls)

    def fake_ring(self, rng: random.Random) -> list[int]:
        """
        The testable ring pairs carried over by a permutation of the letters inside bands of BAND letters of like
        frequency: the same shape (four pairs share o) and like frequencies, every image a pair of the comparison pool.
        """
        ranked = list(self.letter_counts)
        bands = [ranked[at : at + BAND] for at in range(0, len(ranked), BAND)]
        pool = set(self.pool)
        while True:
            image = {}
            for band in bands:
                image |= dict(zip(band, rng.sample(band, len(band))))
            fake = [
                self.index[tuple(sorted((image[x], image[y])))] for x, y in (self.letters[i] for i in self.testable)
            ]
            if all(f in pool for f in fake) and len(set(fake)) == len(fake):
                return fake

    def table(self, found: dict) -> str:
        rows = ["\nRING PAIRS (book, interior words): O / E / rho / frequency-matched z per scale"]
        for i in self.ring:
            cells = []
            for scale in SCALES:
                o, e = found["raw"][scale][0][i], found["raw"][scale][1][i]
                cells.append(
                    f"{scale} {o:7.0f} / {e:7.1f} / {found[scale][i]:+.3f} / z {self.z(found[scale], [i])[0]:+.2f}"
                )
            rows.append(f"  {self.name(i):6} M {self.mass[i]:8.0f}  " + " | ".join(cells))
        pool_rho = found["line"][self.pool]
        rows.append(
            f"  comparison pool, line: rho median {np.median(pool_rho):+.3f} [{pool_rho.min():+.3f} {pool_rho.max():+.3f}], corr(rho, log M) {np.corrcoef(pool_rho, self.log_mass[self.pool])[0, 1]:+.2f}"
        )
        return "\n".join(rows)

    def per_pair(self, found: dict) -> dict:
        return {
            self.name(i): {
                scale: {
                    "O": float(found["raw"][scale][0][i]),
                    "E": float(found["raw"][scale][1][i]),
                    "rho": float(found[scale][i]),
                    "z": float(self.z(found[scale], [i])[0]),
                }
                for scale in SCALES
            }
            for i in self.ring
        }

    def robustness(self, pages: list[Page], rho: np.ndarray, draws: int) -> dict[str, dict]:
        """T without the commonest minimal pair of every ring pair, without the page richest in ring co-locations, by halves."""
        lines = interior_pages(pages)
        hands = [page.hand for page in pages]
        contributions = minimal_pair_contributions(lines, self.near, set(self.ring))
        trimmed = rho.copy()
        found = colocation(lines, hands, self.index, len(self.letters))
        for i in self.ring:
            top = max((c for c in contributions if c[2] == i), key=lambda c: contributions[c][0], default=None)
            if top is None:
                continue
            o, e = contributions[top]
            trimmed[i] = math.log((found["line"][0][i] - o + 0.5) / (found["line"][1][i] - e + 0.5))
        out = {
            "without the commonest minimal pair of each": self.against(
                trimmed, streams.rng(SEED, "robust", "pair"), draws
            )
        }
        richest = max(contributions.by_page, key=contributions.by_page.get)
        rest = [page for at, page in enumerate(pages) if at != richest]
        out[f"without page {pages[richest].name}"] = self.against(
            self.measure(rest, ("line",), True)["line"], streams.rng(SEED, "robust", "page"), draws
        )
        longer = [
            Page(
                p.name,
                p.hand,
                p.section,
                tuple(Line(x.locus, x.paragraph, x.first, tuple(w for w in x.words if len(w) > 1)) for x in p.lines),
            )
            for p in pages
        ]
        out["without one-letter words"] = self.against(
            self.measure(longer, ("line",), True)["line"], streams.rng(SEED, "robust", "one letter"), draws
        )
        for half in (0, 1):
            part = pages[half::2]
            out[f"half {half + 1} (pages alternately)"] = self.against(
                self.measure(part, ("line",), True)["line"], streams.rng(SEED, "robust", half), draws
            )
        return out

    def examples(self, pages: list[Page]) -> str:
        """The commonest minimal pairs of every ring pair on one line, with a line where both stand."""
        rows = ["\nEXAMPLES (interior words on one line): minimal pair, O on a line, E, a line"]
        lines = interior_pages(pages)
        contributions = minimal_pair_contributions(lines, self.near, set(self.ring))
        for i in self.ring:
            mine = sorted((c for c in contributions if c[2] == i), key=lambda c: -contributions[c][0])[:3]
            for u, v, _ in mine:
                o, e = contributions[(u, v, i)]
                where = next(
                    (line for page in pages for line in page.lines if u in line.words[1:-1] and v in line.words[1:-1]),
                    None,
                )
                shown = f"{where.locus}: {' '.join(render(w) for w in where.words)}" if where else ""
                rows.append(f"  {self.name(i):6} {render(u):>10} ~ {render(v):10} O {o:4.0f} E {e:5.1f}  {shown}")
        return "\n".join(rows)


class Contributions(dict):
    """(u, v, pair) -> (O on a line, E on a line); by_page: O of the ring pairs on a line per page."""

    def __init__(self) -> None:
        super().__init__()
        self.by_page: Counter = Counter()


def minimal_pair_contributions(lines: list[list[list]], near: dict, ring: set[int]) -> Contributions:
    out = Contributions()
    for number, page in enumerate(lines):
        sizes = [len(line) for line in page]
        total = sum(sizes)
        if total < 2:
            continue
        share = sum(m * (m - 1) / 2 for m in sizes) / (total * (total - 1) / 2)
        page_count = Counter(word for line in page for word in line)
        for u, cu in page_count.items():
            for v, pair in near.get(u, ()):
                if pair in ring and u < v and v in page_count:
                    o, e = out.get((u, v, pair), (0.0, 0.0))
                    out[(u, v, pair)] = (o, e + cu * page_count[v] * share)
        for line in page:
            count = Counter(line)
            for u, cu in count.items():
                for v, pair in near.get(u, ()):
                    if pair in ring and u < v and v in count:
                        o, e = out[(u, v, pair)]
                        out[(u, v, pair)] = (o + cu * count[v], e)
                        out.by_page[number] += cu * count[v]
    return out


def ring_mark_pairs() -> list[tuple[str, str]]:
    """Adjacent items of a run of marks on ring 1, as sorted letter pairs, each once (vs ar is a pair of two-letter marks)."""
    items = wheel_data.items(1)
    out: list[tuple[str, str]] = []
    for a, b in itertools.pairwise(items):
        if a.kind == "mark" and b.kind == "mark":
            pair = tuple(sorted((a.text, b.text)))
            if pair not in out:
                out.append(pair)
    return out


def interior_pages(pages: list[Page]) -> list[list[list]]:
    """Every page as lines of their interior words (the first and the last word of the line left out)."""
    return [[list(line.words[1:-1]) for line in page.lines] for page in pages]


def neighbours(types: Counter, index: dict) -> dict:
    """For every type the types that differ from it in exactly one position, with the index of the letter pair."""
    by_key = defaultdict(list)
    for word in types:
        for i in range(len(word)):
            by_key[(i, word[:i], word[i + 1 :])].append(word)
    out = defaultdict(list)
    for (i, _, _), group in by_key.items():
        for a, b in itertools.combinations(group, 2):
            pair = index.get(tuple(sorted((a[i], b[i]))))
            if pair is not None:
                out[a].append((b, pair))
                out[b].append((a, pair))
    return out


def add_pairs(out: np.ndarray, a: Counter, b: Counter, near: dict) -> None:
    """Add, per letter pair, the token pairs (one from a, one from b) of its minimal pairs (ordered: a to b)."""
    for u, cu in a.items():
        for v, pair in near.get(u, ()):
            cv = b.get(v)
            if cv:
                out[pair] += cu * cv


def colocation(
    lines: list[list[list]], hands: list[str], index: dict, size: int
) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """O and E per letter pair: on one line, on adjacent lines (one line or two next to each other), on one page."""
    near = neighbours(Counter(word for page in lines for line in page for word in line), index)
    o_line, o_cross, o_page = np.zeros(size), np.zeros(size), np.zeros(size)
    e_line, e_adjacent, e_page = np.zeros(size), np.zeros(size), np.zeros(size)
    by_hand: dict[str, Counter] = defaultdict(Counter)
    within_hand: dict[str, float] = defaultdict(float)
    for page, hand in zip(lines, hands):
        counts = [Counter(line) for line in page]
        sizes = [len(line) for line in page]
        total = sum(sizes)
        if total < 2:
            continue
        all_pairs = total * (total - 1) / 2
        within = sum(m * (m - 1) / 2 for m in sizes)
        across = sum(a * b for a, b in itertools.pairwise(sizes))
        page_count = Counter()
        for count in counts:
            page_count.update(count)
            add_pairs(o_line, count, count, near)
        for a, b in itertools.pairwise(counts):
            add_pairs(o_cross, a, b, near)
            add_pairs(o_cross, b, a, near)
        w = np.zeros(size)
        add_pairs(w, page_count, page_count, near)
        o_page += w / 2
        e_line += w / 2 * within / all_pairs
        e_adjacent += w / 2 * (within + across) / all_pairs
        by_hand[hand].update(page_count)
        within_hand[hand] += all_pairs
    for hand, count in by_hand.items():
        total = sum(count.values())
        w = np.zeros(size)
        add_pairs(w, count, count, near)
        e_page += w / 2 * within_hand[hand] / (total * (total - 1) / 2)
    o_line /= 2
    return {"line": (o_line, e_line), "adjacent": (o_line + o_cross / 2, e_adjacent), "page": (o_page, e_page)}


def render(word: Sequence[str]) -> str:
    return "".join(BENCH_EVA.get(letter, letter) for letter in word)


@dataclass(frozen=True)
class LineTable:
    """Per line: its paragraph, whether it is the first, p/f units and all units (the first word of the line left out)."""

    paragraph: np.ndarray
    first: np.ndarray
    pf: np.ndarray
    units: np.ndarray
    page: np.ndarray
    flags: tuple

    @classmethod
    def of(cls, pages: list[Page], first_word: bool = False) -> LineTable:
        rows, flags, paragraph = [], [], -1
        for number, page in enumerate(pages):
            for line in page.lines:
                paragraph += line.first
                words = line.words if first_word else line.words[1:]
                units = [unit for word in words for unit in word]
                rows.append((paragraph, line.first, sum(u in PF for u in units), len(units), number))
                flags.append(np.array([u in PF for u in units], dtype=bool))
        columns = list(zip(*rows))
        return cls(*(np.array(c) for c in columns), tuple(flags))

    def paragraphs_of_two(self) -> int:
        return int(sum(n >= 2 for n in np.bincount(self.paragraph)))

    def rates(self, first: np.ndarray) -> tuple[float, float]:
        return self.pf[first].sum() / max(1, self.units[first].sum()), self.pf[~first].sum() / max(
            1, self.units[~first].sum()
        )

    def log_ratio(self, first: np.ndarray) -> float:
        a, b = self.rates(first)
        return math.log((a + 1e-9) / (b + 1e-9))

    def dealt_first(self, rng: np.random.Generator) -> np.ndarray:
        starts = np.flatnonzero(np.r_[True, self.paragraph[1:] != self.paragraph[:-1]])
        lengths = np.diff(np.r_[starts, len(self.paragraph)])
        out = np.zeros(len(self.paragraph), dtype=bool)
        out[starts + (rng.random(len(starts)) * lengths).astype(int)] = True
        return out

    def against(self, draws: int, rng: np.random.Generator) -> dict[str, float]:
        return against(
            self.log_ratio(self.first.astype(bool)), [self.log_ratio(self.dealt_first(rng)) for _ in range(draws)]
        )

    def plant(self, kind: str, rng: np.random.Generator) -> LineTable:
        """spread: every p/f dealt over the unit places of its page; first lines: then pulled into the first lines to PLANT_RATIO."""
        flags = [f.copy() for f in self.flags]
        for page in np.unique(self.page):
            at = np.flatnonzero(self.page == page)
            joined = np.concatenate([flags[i] for i in at]) if len(at) else np.zeros(0, dtype=bool)
            if not len(joined):
                continue
            joined = rng.permutation(joined)
            owner = np.concatenate([np.full(len(flags[i]), i) for i in at])
            if kind == "first lines":
                in_first = self.first[owner].astype(bool)
                share = in_first.mean()
                pull = share * (PLANT_RATIO - 1) / (1 + share * (PLANT_RATIO - 1)) if 0 < share < 1 else 0.0
                for unit in np.flatnonzero(joined & ~in_first):
                    targets = np.flatnonzero(in_first & ~joined)
                    if len(targets) and rng.random() < pull:
                        joined[unit] = False
                        joined[rng.choice(targets)] = True
            for i in at:
                flags[i] = joined[owner == i]
        pf = np.array([f.sum() for f in flags])
        return LineTable(self.paragraph, self.first, pf, self.units, self.page, tuple(flags))


@dataclass
class Leg:
    """A stroke fitted to the ink of the scan: weighted centre, direction (from the junction to the tip), spread in degrees."""

    centre: np.ndarray
    direction: np.ndarray
    spread: float

    @classmethod
    def fit(cls, scan: np.ndarray, start: tuple[int, int], end: tuple[int, int]) -> Leg:
        a, b = np.array(start, dtype=float), np.array(end, dtype=float)
        length = float(np.linalg.norm(b - a))
        along = (b - a) / length
        normal = np.array([-along[1], along[0]])
        x0, x1 = int(min(a[0], b[0])) - 10, int(max(a[0], b[0])) + 10
        y0, y1 = int(min(a[1], b[1])) - 10, int(max(a[1], b[1])) + 10
        ys, xs = np.mgrid[y0:y1, x0:x1]
        offset = np.stack([xs, ys], -1).astype(float) - a
        window = scan[y0:y1, x0:x1]
        inside = (offset @ along >= 0) & (offset @ along <= length) & (np.abs(offset @ normal) <= LEG_BAND)
        weight = np.clip(np.percentile(window, 80) - window, 0, None)[inside]
        points = np.stack([xs[inside], ys[inside]], -1).astype(float)
        centre = (points * weight[:, None]).sum(0) / weight.sum()
        spread_matrix = ((points - centre).T * weight) @ (points - centre) / weight.sum()
        values, vectors = np.linalg.eigh(spread_matrix)
        direction = vectors[:, 1] if vectors[:, 1] @ along > 0 else -vectors[:, 1]
        return cls(centre, direction, math.degrees(math.atan(math.sqrt(values[0] / values[1]))))

    def angle(self, point: np.ndarray | None = None) -> float:
        x, y = self.centre if point is None else point
        cx, cy = wheel_data.SCAN_CENTRE
        return math.degrees(math.atan2(x - cx, -(y - cy))) % 360

    def radius(self) -> float:
        return float(np.linalg.norm(self.centre - np.array(wheel_data.SCAN_CENTRE, dtype=float)))

    def tilt(self) -> float:
        theta = math.radians(self.angle())
        outward = np.array([math.sin(theta), -math.cos(theta)])
        clockwise = np.array([math.cos(theta), math.sin(theta)])
        return math.degrees(math.atan2(self.direction @ clockwise, self.direction @ outward))

    def turned(self, degrees: float) -> Leg:
        """The leg turned clockwise on the page by `degrees` (a steeper or flatter stroke)."""
        a = math.radians(degrees)
        d = self.direction
        return Leg(
            self.centre,
            np.array([d[0] * math.cos(a) - d[1] * math.sin(a), d[0] * math.sin(a) + d[1] * math.cos(a)]),
            self.spread,
        )

    def crossing(self, radius: float, forward: bool) -> float | None:
        """The angle where the line (forward or backward from the centre) crosses the circle of `radius`, the nearest crossing."""
        d = self.direction if forward else -self.direction
        p = self.centre - np.array(wheel_data.SCAN_CENTRE, dtype=float)
        b, c = 2 * p @ d, p @ p - radius * radius
        disc = b * b - 4 * c
        if disc < 0:
            return None
        ts = [t for t in ((-b + math.sqrt(disc)) / 2, (-b - math.sqrt(disc)) / 2) if t > 0]
        return self.angle(self.centre + min(ts) * d) if ts else None

    def hits(self) -> list[tuple[int, str, float, str]]:
        """Ring 1 outward and ring 3 inward: (ring, edge, angle, item there or the gap between two items)."""
        out = []
        for ring, forward in ((1, True), (3, False)):
            inner, outer = wheel_data.INK_BANDS[ring]
            for edge, radius in (("inner", inner), ("middle", (inner + outer) / 2), ("outer", outer)):
                angle = self.crossing(radius, forward)
                if angle is not None:
                    out.append((ring, edge, angle, item_at(ring, angle)))
        return out


def item_at(ring: int, angle: float) -> str:
    items = wheel_data.items(ring)
    for item in items:
        if (angle - item.start) % 360 <= (item.end - item.start) % 360:
            return item.text
    after = min(items, key=lambda item: (item.start - angle) % 360)
    before = min(items, key=lambda item: (angle - item.end) % 360)
    return f"gap {before.text} | {after.text}"


class ItemUsage:
    """How much the text uses every item of rings 1 and 3: whole words, runs, pieces of the cheapest decompositions."""

    def __init__(self, text: sources.manuscript.Text) -> None:
        written = Counter(
            word.written for page in text for paragraph in page.paragraphs for line in paragraph for word in line
        )
        letters = Counter()
        for form, n in written.items():
            letters[word_letters(form)] += n
        self.tokens = sum(written.values())
        self.items = [(ring, item) for ring in (1, 3) for item in wheel_data.items(ring)]
        self.whole, self.runs, self.pieces = Counter(), Counter(), Counter()
        for ring, item in self.items:
            if "@" in item.text:
                continue
            spelled = word_letters(item.text)
            self.whole[ring, item.place] = letters.get(spelled, 0)
            self.runs[ring, item.place] = sum(n for word, n in letters.items() if holds_run(word, spelled))
        for form, n in written.items():
            for (ring, place), share in cheapest_pieces(form).items():
                self.pieces[ring, place] += n * share

    @classmethod
    def of(cls, text: sources.manuscript.Text) -> ItemUsage:
        return cls(text)

    def rank(self, measure: Counter, ring: int, place: int, words_only: bool) -> tuple[float, int]:
        pool = [
            (r, item.place)
            for r, item in self.items
            if r == ring and "@" not in item.text and (item.kind == "word" or not words_only)
        ]
        mine = measure[ring, place]
        higher = sum(measure[key] > mine for key in pool)
        same = sum(measure[key] == mine for key in pool)
        return higher + (same + 1) / 2, len(pool)

    def table(self, targets: dict[int, str]) -> str:
        rows = [
            (
                f"\nUSAGE OF THE ITEMS HIT ON RING 1 ({self.tokens} tokens): whole words, words holding it as a run, "
                "pieces of the cheapest decompositions (rank among all items of the ring / among its word items; 1 = most used)"
            )
        ]
        for quarter, text in targets.items():
            found = [(ring, item) for ring, item in self.items if ring == 1 and item.text == text]
            if not found:
                rows.append(f"  quarter {quarter}: {text} (no item)")
                continue
            ring, item = found[0]
            cells = []
            for name, measure in (("whole", self.whole), ("runs", self.runs), ("pieces", self.pieces)):
                rank_all, size_all = self.rank(measure, ring, item.place, False)
                rank_words, size_words = self.rank(measure, ring, item.place, True)
                cells.append(
                    f"{name} {measure[ring, item.place]:7.0f} rank {rank_all:4.1f}/{size_all} {rank_words:4.1f}/{size_words}"
                )
            rows.append(f"  quarter {quarter}: r1:{item.place} {text:8} " + " | ".join(cells))
        rows.append("  every item of ring 1 and ring 3: ring:place text whole runs pieces")
        for ring in (1, 3):
            listed = [
                f"{ring}:{item.place} {item.text} {self.whole[ring, item.place]} {self.runs[ring, item.place]} {self.pieces[ring, item.place]:.0f}"
                for r, item in self.items
                if r == ring
            ]
            rows.append("    " + "; ".join(listed))
        return "\n".join(rows)

    def of_targets(self, targets: dict[int, str]) -> dict:
        out = {}
        for quarter, text in targets.items():
            for ring, item in self.items:
                if ring == 1 and item.text == text:
                    out[quarter] = {
                        "item": f"r1:{item.place} {text}",
                        **{
                            name: {
                                "count": float(m[ring, item.place]),
                                "rank": self.rank(m, ring, item.place, False),
                                "rank among words": self.rank(m, ring, item.place, True),
                            }
                            for name, m in (("whole", self.whole), ("runs", self.runs), ("pieces", self.pieces))
                        },
                    }
        return out


def holds_run(word: tuple[str, ...], run: tuple[str, ...]) -> bool:
    size = len(run)
    return any(word[i : i + size] == run for i in range(len(word) - size + 1))


def cheapest_pieces(written: str) -> dict[tuple[int, int], float]:
    """
    The places of rings 1 and 3 the cheapest decompositions of a word take pieces from: every optimal path of every
    optimal variant counts the same, a piece's weight split over the places it stands at (rings 1, 3, 4).
    """
    best, paths_of = None, []
    for variant in envelope.decompose_spellings((written,), envelope.SPLIT_MODE, OUTPUT_RINGS):
        found = optimal_edges(variant)
        if found is None:
            continue
        cost, ways, edges = found
        if best is None or cost < best:
            best, paths_of = cost, [(variant, ways, edges)]
        elif cost == best:
            paths_of.append((variant, ways, edges))
    total = sum(ways for _, ways, _ in paths_of)
    out: Counter = Counter()
    for variant, _, edges in paths_of:
        for start, end, ways in edges:
            locations = variant.piece(start, end).locations
            for location in locations:
                if location.ring in (1, 3):
                    out[location.ring, location.place] += ways / total / len(locations)
    return out


def optimal_edges(variant: envelope.Variant) -> tuple[tuple, int, list[tuple[int, int, int]]] | None:
    """The cheapest cost (pieces, cuts, a-family cuts, -whole items), the number of cheapest paths and the edges on them with their path counts."""
    size = len(variant.letters)

    def cost(start: int, end: int) -> tuple[int, int, int, int]:
        piece = variant.piece(start, end)
        return (1, int(not piece.whole), int(piece.a_cut) + int(end < size and end in variant.inner), -int(piece.whole))

    def plus(a: tuple, b: tuple) -> tuple:
        return tuple(x + y for x, y in zip(a, b))

    back: list = [None] * (size + 1)
    back_ways = [0] * (size + 1)
    back[size], back_ways[size] = (0, 0, 0, 0), 1
    for start in range(size - 1, -1, -1):
        for end in variant.edges[start]:
            if back[end] is None:
                continue
            c = plus(cost(start, end), back[end])
            if back[start] is None or c < back[start]:
                back[start], back_ways[start] = c, back_ways[end]
            elif c == back[start]:
                back_ways[start] += back_ways[end]
    if back[0] is None:
        return None

    front: list = [None] * (size + 1)
    front_ways = [0] * (size + 1)
    front[0], front_ways[0] = (0, 0, 0, 0), 1
    edges = []
    for start in range(size):
        if front[start] is None:
            continue
        for end in variant.edges[start]:
            if back[end] is None:
                continue
            c = plus(front[start], cost(start, end))
            if plus(c, back[end]) == back[0]:
                edges.append((start, end, front_ways[start] * back_ways[end]))
            if front[end] is None or c < front[end]:
                front[end], front_ways[end] = c, front_ways[start]
            elif c == front[end]:
                front_ways[end] += front_ways[start]
    return back[0], back_ways[0], edges


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        sys.exit(1)
