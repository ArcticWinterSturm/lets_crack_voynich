"""
Is the shape of a high sign (bare, written into a bench, beside a ch, beside an sh) a property of the page, and does it
tell the page beyond the number of e around the sign?

Asked by RemoteFox (26 Oct): what in his procedure with the wheel makes the scribe write a high sign INTO a bench (cth,
ckh, cph, cfh; canon e + sign + e) instead of the bare sign or ee + sign. Fable's T1 (vlna 2, Lavice, readings 1-9)
splits the readings into three families: "state" (5, 7, 8, 9: the shape records a position or setting, so it goes with
the page), "event" (1-4: a crossing, turn or jump; not bound to the page), "spelling" (6: a ligature without meaning;
nothing beyond the number of e). I202 (page_e_given_skeleton) found the number of e at the high sign to be a property
of the page; the canon reads a bench as e + sign + e in the orders tee / ete / eet, so in the canon units a bench and
ee + sign are the same letters. The shape therefore comes from the written EVA glyphs of every word, not from units.

Words    box.sources.pages(hands=h) for hands 1, 2, 3: his reading where he read the page (f49v in hand 1), ZL
         elsewhere; paragraph text; the main written form of every word (his {a|b} alternatives beyond the first are
         not read); words with ? left out. The first high sign of every word with one (k t p f, bare or in a bench).
Shape    of that sign, by its immediate neighbours in the glyphs, first that applies: "bench" (c K h), "sh" (an sh right
         before or after a bare sign), "ee+K" (a ch right before), "K+ee" (a ch right after; the commonest written-out
         form, kchy, otchy; in the canon one of the bench orders), "bare".
Run      the sign with the e glyphs touching it on both sides (e, ch; an sh only right next to a bare sign). Number of
         e = e 1, ch 2, sh 2, the bench's own 2, capped at 4 (I202's cap).
Core     ("jadro") the word with the run replaced by the bare sign: qockhy, qokchy, qochky, qokeey -> qoky.
Measure  plug-in I(shape; page | core) in bits over the tokens (page_e_given_skeleton.conditional_mi), only cores with
         >= 2 shapes and >= 2 pages in the hand; normed = excess / H(shape | core). Cross-word correlation (I202) on
         the 0/1 variables.
         (a) I(shape; page | core): beside, it carries I202 (the bench brings 2 e, and the number of e goes with the
             page), so above the null by I202 alone.
         (b) I(shape; page | core, number of e): the verdict. Spelling says nothing beyond the number of e, state says
             more. Beside: bench / not, ch next to the sign (ee+K or K+ee) / not, sh / not, as 0/1; and I202 in this
             parse, I(number of e; page | core).
         (c) only the benches: I(k or t against p or f; page | the bench word with its sign blanked, number of e).
             Beside: without the first lines of paragraphs (p and f gather there).
         (c2) over the pages with >= MIN_BENCH benches and >= MIN_GALLOWS other words with a high sign: Pearson r of
             the page's share of cph + cfh among its benches against the page's mean shift of the number of e (the
             number of e minus its core's mean in the hand) over the words with a high sign not in a bench (so the
             two sides share no token). Reading 9 predicts a correlation (the null position gives ckh / cth, a shift
             of about 3 places cph / cfh).
Null     the hand's words dealt (I202): pages permuted among the tokens of every core (every core and number of e in
         (b), (c)), NULL_DRAWS draws; excess = real - null mean, z. (c2): the 0/1 dealt among the benches of every
         blanked core and number of e, the page means of e fixed.
Control  box.control, free flow; on the manuscript itself: in each hand the shape dealt among the tokens of every core
         and number of e (no page left beyond the number of e), then a page binding planted: every page draws a
         preferred shape from the hand's shapes, in a share SHARES of the tokens whose core has that shape the token
         takes it; then 4 % scribal slips (a token takes another shape of its core at random). Negatives: the dealt
         text, and "word 0.2" (in a share 0.2 a random shape of the core, no page). The same for (c) with k-t / p-f,
         and for (c2) "corr" (in a share a bench takes p-f when its page's mean e shift is above the hand's median,
         k-t below). REPLICATES draws per hand, so a candidate's row is a median over 3 x REPLICATES texts. The plant
         keeps the number of e of every token, so it tests (b) and not I202.
What is merged   the five shapes as they stand (bench orders are not told apart: a bench is one glyph); an sh next to
         a sign merges its s / r / d into the shape (sh+K and ch+K share a core); numbers of e from 4 up; k with t,
         p with f in (c); every reading of r / s alike (rs_hook changes no shape).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bench_shape_page.py > bench_shape_page_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import numpy as np
import page_e_given_skeleton as pe

from box import control
from box import sources
from collections import Counter
from dataclasses import dataclass, replace

SEED = 2610
HANDS = ("1", "2", "3")
HIGH = frozenset("ktpf")
PF = frozenset("pf")
SHAPES = ("bare", "bench", "ee+K", "K+ee", "sh")
E_OF = {"E": 1, "C": 2, "S": 2}
CORE_CAP = 4
NULL_DRAWS = 100
REPLICATES = 4
SHARES = (0.1, 0.2, 0.4)
ERRORS = 0.04
NOISE_SHARE = 0.2
MIN_BENCH = 5
MIN_GALLOWS = 10
EXAMPLE_GROUPS = 5
SHOW = ("tokens", "kept", "h", "excess", "z", "normed", "cross", "cross_z")
SHOW_CORR = ("pages", "r", "null mean", "null sd", "excess", "z")
PREDICTION = """\
Fable (from the brief, before the run): bound to the page, yes; beyond the number of e, yes for sh / ee + sign,
  for the k / t bench "I do not know".
Mine (the agent's, before the run; nothing of these measures seen, the shape counts per hand seen):
  (a) z >= 3 in hands 2 and 3 (carried by I202 through the number of e), hand 1 likely as well.
  (b) the five shapes given the core and the number of e: z < 3 in at least two hands (a bench is how e K e is
      drawn); bench / not the same; ch next to the sign / not z < 3; sh / not too few tokens to say.
  (c) k-t against p-f in benches: z >= 3 in hand 1 at most, and under 3 without the first lines of paragraphs.
  (c2) |r| < 0.3, |z| < 2 in every hand.
Rules (fixed before the run; box.control per measure, verdict per hand by "holds"):
  T1b shape beyond e: holds z >= 3; checks K1 "page 0.2" median z >= 3, K2 "0 dealt" and "word 0.2" z >= 3 in at
      most 0.1 of their texts; power 0.5 x the median excess of "page 0.2" at 0.8.
  T1c k-t / p-f in benches: the same rule and checks on the bench tokens.
  T1c2 correlation: holds |z| >= 3; checks K1 "corr 0.2" median z >= 3, K2 "0 dealt" |z| >= 3 in at most 0.1;
      power 0.5 x the median excess of "corr 0.2".
  A failed check: "under resolution" for that measure, no verdict.
Families (fixed before the run): T1b holds in >= 2 hands -> state (5, 7, 8, 9), spelling (6) out; T1b "no" in every
  hand -> spelling or event, state out; otherwise undecided. T1c / T1c2 hold -> reading 9 gains, else it gains
  nothing."""


def main() -> None:
    texts = {f"hand {h}": sources.pages(hands=h) for h in HANDS}
    runs = {
        "b": control.Control("bench_shape_page T1b", rule("shape"), measure, SEED, None, __file__),
        "c": control.Control("bench_shape_page T1c", rule("k-t / p-f"), measure, SEED + 1, None, __file__),
        "c2": control.Control("bench_shape_page T1c2", corr_rule(), correlation, SEED + 2, None, __file__),
    }
    print(runs["b"].header(sources.banner(*texts.values())))
    print(runs["c"].header())
    print(runs["c2"].header())

    hands = {name: gallows_of(text) for name, text in texts.items()}
    print("\n" + "=" * 110 + "\nTHE SHAPES IN THE MANUSCRIPT (first high sign of every word)")
    for name, (found, skipped) in hands.items():
        describe(name, found, skipped)

    b, c, c2 = runs["b"], runs["c"], runs["c2"]
    for name, (found, _) in hands.items():
        b.manuscript(name, tokens_b(found))
        b.manuscript(f"{name} (a)", [Token(g.page, g.core, g.shape, g.first_line) for g in found], verdict=False)
        b.manuscript(f"{name} e", [Token(g.page, g.core, g.n_e, g.first_line) for g in found], verdict=False)
        for label, test in (("bench", lambda s: s == "bench"), ("ch", lambda s: s in ("ee+K", "K+ee")), ("sh", lambda s: s == "sh")):
            b.manuscript(f"{name} {label}", [replace(t, value=int(test(t.value))) for t in tokens_b(found)], verdict=False)
        c.manuscript(name, tokens_c(found))
        c.manuscript(f"{name} no 1st", [t for t in tokens_c(found) if not t.first_line], verdict=False)
        c2.manuscript(name, (tokens_c(found), page_shift(found)))
        print(f"  manuscript {name} [{time_of(b)}]", file=sys.stderr, flush=True)

    for name, (found, _) in hands.items():
        shifts = page_shift(found)
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            base = deal(tokens_b(found), b.rng)
            b.candidate("0 dealt", text, slips(base, b.rng))
            for share in SHARES:
                b.candidate(f"page {share}", text, slips(page_plant(base, share, b.rng), b.rng))
            b.candidate(f"word {NOISE_SHARE}", text, slips(word_plant(base, NOISE_SHARE, b.rng), b.rng))

            base = deal(tokens_c(found), c.rng)
            c.candidate("0 dealt", text, slips(base, c.rng))
            for share in SHARES:
                c.candidate(f"page {share}", text, slips(page_plant(base, share, c.rng), c.rng))
            c.candidate(f"word {NOISE_SHARE}", text, slips(word_plant(base, NOISE_SHARE, c.rng), c.rng))

            base = deal(tokens_c(found), c2.rng)
            c2.candidate("0 dealt", text, (slips(base, c2.rng), shifts))
            for share in SHARES:
                c2.candidate(f"corr {share}", text, (slips(corr_plant(base, shifts, share, c2.rng), c2.rng), shifts))
            print(f"  controls {text} [{time_of(b)}]", file=sys.stderr, flush=True)

    words = {}
    for key, run in runs.items():
        verdict = run.verdict()
        print(run.report(verdict))
        words[key] = verdict
    print("\n" + "=" * 110 + "\nEXAMPLES of (b): cores with several shapes at one number of e, the page with the most benches against the page with the fewest")
    for name, (found, _) in hands.items():
        examples(name, found)
    print("\n" + "=" * 110 + "\nFAMILIES (the rule of the header)")
    print("  " + families(words["b"]))
    print(f"  T1c: {words['c'].word}; T1c2: {words['c2'].word}  -> reading 9 {'gains' if 'holds' in (words['c'].word, words['c2'].word) else 'gains nothing'}")


def rule(variable: str) -> control.Rule:
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "page 0.2", "z >= 3"),
            control.Check("K2", ("0 dealt", f"word {NOISE_SHARE}"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="page 0.2", share=0.5),
        show=SHOW,
        prediction=PREDICTION if variable == "shape" else f"see T1b; variable {variable}",
    )


def corr_rule() -> control.Rule:
    return control.Rule(
        holds="|z| >= 3",
        checks=(
            control.Check("K1", "corr 0.2", "z >= 3"),
            control.Check("K2", "0 dealt", "|z| >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference="corr 0.2", share=0.5),
        show=SHOW_CORR,
        prediction="see T1b; Pearson r of the page's p-f share of benches against its mean e shift",
    )


@dataclass(frozen=True)
class Gallows:
    page: str
    first_line: bool
    word: str
    shape: str
    letter: str
    n_e: int
    core: str
    blank: str


@dataclass(frozen=True)
class Token:
    page: str
    key: object
    value: object
    first_line: bool


def glyphs(written: str) -> list[tuple[str, str]]:
    """The word as (kind, glyph): B bench (glyph = its sign), C ch, S sh, K bare high sign, E e, x anything else."""
    out, i = [], 0
    while i < len(written):
        if written[i] == "c" and written[i + 1 : i + 2] in HIGH and written[i + 2 : i + 3] == "h":
            out.append(("B", written[i + 1]))
            i += 3
        elif written[i : i + 2] in ("ch", "sh"):
            out.append(("C" if written[i] == "c" else "S", written[i : i + 2]))
            i += 2
        else:
            ch = written[i]
            out.append(("K" if ch in HIGH else "E" if ch == "e" else "x", ch))
            i += 1
    return out


def parse(written: str) -> tuple[str, str, int, str, str] | None:
    """(shape, sign, number of e, core, core with the sign blanked) of the first high sign, None without one."""
    gs = glyphs(written)
    at = next((i for i, (kind, _) in enumerate(gs) if kind in "BK"), None)
    if at is None:
        return None

    kind, letter = gs[at]
    left = gs[at - 1][0] if at > 0 else ""
    right = gs[at + 1][0] if at + 1 < len(gs) else ""
    if kind == "B":
        shape = "bench"
    elif "S" in (left, right):
        shape = "sh"
    elif left == "C":
        shape = "ee+K"
    elif right == "C":
        shape = "K+ee"
    else:
        shape = "bare"
    lo, hi = at, at
    if shape == "sh" and left == "S":
        lo -= 1
    while lo > 0 and gs[lo - 1][0] in "EC":
        lo -= 1
    if shape == "sh" and left != "S":
        hi += 1
    while hi + 1 < len(gs) and gs[hi + 1][0] in "EC":
        hi += 1
    n_e = sum(E_OF.get(k, 0) for k, _ in gs[lo : hi + 1]) + (2 if kind == "B" else 0)
    shown = lambda part: "".join(f"c{g}h" if k == "B" else g for k, g in part)  # noqa: E731
    head, tail = shown(gs[:lo]), shown(gs[hi + 1 :])
    return shape, letter, min(n_e, CORE_CAP), f"{head}{letter}{tail}", f"{head}·{tail}"


def gallows_of(text) -> tuple[list[Gallows], int]:
    found, skipped = [], 0
    for page in text:
        for paragraph in page.paragraphs:
            for k, line in enumerate(paragraph):
                for w in line:
                    if "?" in w.written:
                        skipped += 1
                        continue

                    parsed = parse(w.written)
                    if parsed is not None:
                        shape, letter, n_e, core, blank = parsed
                        found.append(Gallows(page.name, k == 0, w.written, shape, letter, n_e, core, blank))
    return found, skipped


def tokens_b(found: list[Gallows]) -> list[Token]:
    return [Token(g.page, (g.core, g.n_e), g.shape, g.first_line) for g in found]


def tokens_c(found: list[Gallows]) -> list[Token]:
    return [Token(g.page, (g.blank, g.n_e), int(g.letter in PF), g.first_line) for g in found if g.shape == "bench"]


def page_shift(found: list[Gallows]) -> dict[str, float]:
    """Per page with >= MIN_GALLOWS words with a high sign not in a bench: mean of (number of e - its core's mean in the hand)."""
    rest = [g for g in found if g.shape != "bench"]
    by_core: dict[str, list[int]] = {}
    for g in rest:
        by_core.setdefault(g.core, []).append(g.n_e)
    mean = {k: float(np.mean(v)) for k, v in by_core.items()}
    per_page: dict[str, list[float]] = {}
    for g in rest:
        per_page.setdefault(g.page, []).append(g.n_e - mean[g.core])
    return {p: float(np.mean(v)) for p, v in per_page.items() if len(v) >= MIN_GALLOWS}


def groups_of(tokens: list[Token]) -> dict[object, list[int]]:
    out: dict[object, list[int]] = {}
    for i, t in enumerate(tokens):
        out.setdefault(t.key, []).append(i)
    return out


def measure(tokens: list[Token], rng: random.Random) -> dict:
    """I(value; page | key) against the pages permuted inside every key (I202's measure and null)."""
    by_key: dict[object, list[Token]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t)
    kept = [ts for ts in by_key.values() if len({t.value for t in ts}) >= 2 and len({t.page for t in ts}) >= 2]
    groups = [([t.value for t in ts], [t.page for t in ts]) for ts in kept]
    numeric = bool(groups) and not isinstance(groups[0][0][0], str)
    real = pe.conditional_mi(groups) if groups else math.nan
    cross = pe.cross_word_correlation(groups, None) if numeric else math.nan
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls, crosses = [], []
    for _ in range(NULL_DRAWS if groups else 0):
        shuffled = [(values, list(nrng.permutation(pages))) for values, pages in groups]
        nulls.append(pe.conditional_mi(shuffled))
        if numeric:
            crosses.append(pe.cross_word_correlation(shuffled, None))
    mean = float(np.mean(nulls)) if nulls else math.nan
    sd = float(np.std(nulls, ddof=1)) if len(nulls) > 1 else math.nan
    h = pe.conditional_entropy(groups) if groups else math.nan
    excess = real - mean
    cmean = float(np.nanmean(crosses)) if crosses else math.nan
    csd = float(np.nanstd(crosses, ddof=1)) if len(crosses) > 1 else math.nan
    return {
        "tokens": len(tokens),
        "kept": sum(len(ts) for ts in kept),
        "h": h,
        "real": real,
        "null": mean,
        "sd": sd,
        "excess": excess,
        "z": excess / sd if sd else math.nan,
        "normed": excess / h if h else math.nan,
        "cross": cross,
        "cross_z": (cross - cmean) / csd if csd else math.nan,
    }


def pearson(tokens: list[Token], shifts: dict[str, float]) -> tuple[float, int]:
    count: Counter = Counter()
    pf: Counter = Counter()
    for t in tokens:
        count[t.page] += 1
        pf[t.page] += t.value
    pages = [p for p in count if count[p] >= MIN_BENCH and p in shifts]
    if len(pages) < 3:
        return math.nan, len(pages)

    a = [pf[p] / count[p] for p in pages]
    b = [shifts[p] for p in pages]
    if np.std(a) == 0 or np.std(b) == 0:
        return math.nan, len(pages)
    return float(np.corrcoef(a, b)[0, 1]), len(pages)


def correlation(data: tuple[list[Token], dict[str, float]], rng: random.Random) -> dict:
    """(c2): r of the page's p-f share of benches against its mean e shift, the 0/1 dealt inside every key as the null."""
    tokens, shifts = data
    r, pages = pearson(tokens, shifts)
    xs = [pearson(deal(tokens, rng), shifts)[0] for _ in range(NULL_DRAWS)]
    xs = [x for x in xs if not math.isnan(x)]
    mean = float(np.mean(xs)) if xs else math.nan
    sd = float(np.std(xs, ddof=1)) if len(xs) > 1 else math.nan
    return {"pages": pages, "r": r, "null mean": mean, "null sd": sd, "excess": r - mean, "z": (r - mean) / sd if sd else math.nan}


def deal(tokens: list[Token], rng: random.Random) -> list[Token]:
    """The values permuted among the tokens of every key (pages stay): nothing of the page left beyond the key."""
    out = list(tokens)
    for idx in groups_of(tokens).values():
        values = [tokens[i].value for i in idx]
        rng.shuffle(values)
        for i, v in zip(idx, values):
            out[i] = replace(tokens[i], value=v)
    return out


def options(tokens: list[Token]) -> dict[object, list]:
    return {key: sorted({tokens[i].value for i in idx}, key=str) for key, idx in groups_of(tokens).items()}


def page_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    """Every page prefers a value drawn from the hand's values; in `share` of the tokens whose key has it, the token takes it."""
    pool = [t.value for t in tokens]
    prefer: dict[str, object] = {}
    allowed = options(tokens)
    out = []
    for t in tokens:
        want = prefer.setdefault(t.page, rng.choice(pool))
        out.append(replace(t, value=want) if want in allowed[t.key] and rng.random() < share else t)
    return out


def word_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    allowed = options(tokens)
    return [replace(t, value=rng.choice(allowed[t.key])) if rng.random() < share else t for t in tokens]


def corr_plant(tokens: list[Token], shifts: dict[str, float], share: float, rng: random.Random) -> list[Token]:
    """In `share` of the benches whose key has both, p-f when the page's mean e shift is above the hand's median, k-t below."""
    middle = float(np.median(list(shifts.values()))) if shifts else 0.0
    allowed = options(tokens)
    out = []
    for t in tokens:
        if t.page in shifts and len(allowed[t.key]) > 1 and rng.random() < share:
            t = replace(t, value=int(shifts[t.page] > middle))
        out.append(t)
    return out


def slips(tokens: list[Token], rng: random.Random) -> list[Token]:
    """Local scribal slips: ERRORS of the tokens take another value of their key at random."""
    allowed = options(tokens)
    return [replace(t, value=rng.choice(allowed[t.key])) if rng.random() < ERRORS else t for t in tokens]


def describe(name: str, found: list[Gallows], skipped: int) -> None:
    shapes = Counter(g.shape for g in found)
    print(f"\n  {name}: {len(found)} words with a high sign, {len({g.page for g in found})} pages; {skipped} words with ? left out")
    print("    shape   " + "".join(f"{s:>9}" for s in SHAPES))
    print("    tokens  " + "".join(f"{shapes[s]:>9}" for s in SHAPES))
    for n in range(CORE_CAP + 1):
        print(f"    e = {n}   " + "".join(f"{sum(1 for g in found if g.shape == s and g.n_e == n):>9}" for s in SHAPES))
    letters = Counter(g.letter for g in found if g.shape == "bench")
    print("    benches by sign: " + "  ".join(f"c{k}h {letters[k]}" for k in "ktpf"))
    groups: dict[tuple, Counter] = {}
    for g in found:
        groups.setdefault((g.core, g.n_e), Counter())[g.word] += 1
    shape_of = {g.word: g.shape for g in found}
    multi = [(key, c) for key, c in groups.items() if len({shape_of[w] for w in c}) >= 2]
    print(f"    cores x number of e with >= 2 shapes: {len(multi)} of {len(groups)}, tokens {sum(sum(c.values()) for _, c in multi)} of {len(found)}; the largest:")
    for (core, n_e), c in sorted(multi, key=lambda x: -sum(x[1].values()))[:EXAMPLE_GROUPS]:
        print(f"      {core:10} e {n_e}: " + "  ".join(f"{w} ({shape_of[w]}) x{k}" for w, k in c.most_common(6)))


def examples(name: str, found: list[Gallows]) -> None:
    by_key: dict[tuple, list[Gallows]] = {}
    for g in found:
        by_key.setdefault((g.core, g.n_e), []).append(g)
    print(f"\n  {name}")
    shown = 0
    for (core, n_e), gs in sorted(by_key.items(), key=lambda x: -len(x[1])):
        pages: dict[str, list[Gallows]] = {}
        for g in gs:
            pages.setdefault(g.page, []).append(g)
        pages = {p: v for p, v in pages.items() if len(v) >= 3}
        if len(pages) < 2 or len({g.shape for g in gs}) < 2:
            continue

        share = {p: sum(g.shape == "bench" for g in v) / len(v) for p, v in pages.items()}
        hi, lo = max(share, key=share.get), min(share, key=share.get)
        if share[hi] == share[lo]:
            continue

        print(f"    {core:10} e {n_e}: {len(gs)} tokens on {len(pages)} pages with >= 3")
        for p in (hi, lo):
            print(f"      {p:7} bench {share[p]:.2f}: " + "  ".join(f"{w} x{k}" for w, k in Counter(g.word for g in pages[p]).most_common()))
        shown += 1
        if shown >= EXAMPLE_GROUPS:
            break


def families(verdict) -> str:
    if verdict.failed:
        return f"T1b under resolution (checks failed: {', '.join(verdict.failed)}): no family"
    words = [u.word for u in verdict.units]
    if words.count("holds") >= 2:
        return f"T1b holds in {words.count('holds')} hands ({', '.join(words)}): state (5, 7, 8, 9); spelling (6) out"
    if all(w == "no" for w in words):
        return "T1b no in every hand: spelling (6) or event (1-4); state out"
    return f"T1b {', '.join(words)}: undecided between the families"


def time_of(run: control.Control) -> str:
    return f"{time.time() - run.started:.0f} s"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
