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

Rerun (--minority, a new registration after the first run's K1 failed; appended to the same printout): every page
         draws its preferred value uniformly from the hand's values (not weighted by the tokens), and a token takes
         it only when it is not the dominant value of its core (the first run drew it by the tokens, so mostly the
         bare sign, which already dominates its cores: at 0.2 almost nothing moved). K1 at 0.2 and at 0.4. Nothing
         else changes.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_shape_page.py > bench_shape_page_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_shape_page.py --minority >> bench_shape_page_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lavice/bench_shape_page.py --after >> bench_shape_page_run.txt

--after (Fable's objection to T1, vlna 2 "Lavice: oponentura T1"; a new registration, the rerun's plant and checks):
Classes  of what stands after the sign (the glyphs after it to the end of the word) and before it (from the start of
         the word): "none" (nothing), "row" (only glyphs of the row of seventeen as box.sources.wheel.row() reads it,
         plus p beside f (canon 5) and g = m; at most one e in a row), "piece" (anything else: the a family, i, n, q,
         ch, sh, a bench, ee, signs off the row). Fable's "jen znaky radu / kus" with the end of the word kept apart.
(d)      I(bench yes / no; page | class after the sign) over every word with a high sign (all five shapes), the
         machine of (b). Transition piece -> row letters predicts ~0 (the bench is given by the build of the word);
         state predicts that hand 1's z 4.3 of "bench" in (b) stays. Beside: | class after and before; | core, number
         of e and class after (the (b) bench row with the class).
(e)      the same for sh: the first sh or free s / r / d of every word (an r, s or d right after a or i belongs to
         the a family and is not free); sh (a bench with s / r / d) yes / no; | class after, beside | after and before.
Descriptive first: the classes after and before for every shape, per hand and pooled (Fable: after a bench row
         letters 86 %, after a bare sign 42 %, on the canon units of the whole text).

--transition (the controller's brief after RemoteFox: "tohle prostě potřebujeme ověřit"; T1b' only, a new registration):
T1b'     I(bench yes / no; page | core, number of e, class after) over every word with a high sign; the page null of
         (b) (pages permuted inside every key) as the verdict, beside it the class null (the bench dealt among the
         tokens of the hand with the same class after, the core ignored). Plants on the dealt text: "position" (the
         rerun's page plant, the page's value taken where it is not the key's dominant one) and "transition" (the
         token takes bench when its class after is row letters, no bench otherwise); the test must find the first
         and not the second.
--first  T1b' with one more condition (Fable, from her T3 probe: after a bench mostly y, after a bare sign mostly e;
         the bench may "absorb" the e, ckhy against key / kedy): the first glyph after the sign, y / e / other (a ch
         counts as e, canon ch = ee). I(bench; page | core, number of e, class after, first glyph after); a new
         registration, run after T1b'.
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
from box.control import information

from box import result
from box import control
from box import sources
from collections import Counter
from dataclasses import dataclass, replace
from box.control.page_value import deal
from box.control.page_value import Token
from box.control.page_value import slips
from box.control.page_value import options
from box.control.page_value import page_plant

COST = "light"
ALPHABET_AWARE = False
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
CHANGES = """\
Tool change after a look (controller, 26 Oct: "plant losuje preferovaný tvar mezi tvary, které v jádru nepřevládají"):
  the plant draws the preferred shape among the shapes that do not dominate in the core. Every page draws its
  preferred value uniformly from the hand's values; a token in the planted share takes it only when its core has
  it and it is not the core's dominant value. The first run (same file, above) drew it by the tokens, mostly the
  bare sign, so at 0.2 almost nothing moved and K1 failed (median z 1.0 / 0.1 / 2.86 for T1b / T1c / T1c2).
  K1 now at 0.2 and 0.4. Seeds, measure, null, negatives and the other checks unchanged; the manuscript rows are
  the first run's numbers again (the same seeds, measured before any plant).
30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription; the written EVA form, so the
  alphabet profile does not reach it); every row, its null and the plants of every text from their own stream
  (box.control streams="row"; before, one stream per registration through the rows in their order). The battery
  runs this rerun (the plant on the non-dominant shapes); --after, --transition and --first stay on the command line."""


def main() -> None:
    args = parse_args()
    if args.after:
        after_main()
        return
    if args.transition or args.first:
        transition_main(args.first)
        return

    measure_shapes(sources.using(), args.minority)


def run(setting: sources.Sources) -> result.Result:
    """The battery: the rerun (--minority); z per hand of T1b (shape over the number of e), its beside rows, T1c, T1c2."""
    runs, words, banner = measure_shapes(setting, True)
    b = runs["b"]
    labels = {"": "tvar nad počet `e`", " ch": "`ch` u znaku", " bench": "lavice ano / ne", " sh": "`sh`"}
    numbers = []
    for suffix, label in labels.items():
        for h in HANDS:
            numbers.append(result.Number(f"T1b{suffix} z {h}", result.row_value(b, f"hand {h}{suffix}", "z"), "", f"z, {label}, ruka {h}"))
    for key, label in (("c", "T1c k–t / p–f"), ("c2", "T1c2 r podílu p–f a posunu `e`")):
        for h in HANDS:
            numbers.append(result.Number(f"{key} z {h}", result.row_value(runs[key], f"hand {h}", "z"), "", f"z, {label}, ruka {h}"))

    def zs(run_of: control.Control, suffix: str = "") -> str:
        return " / ".join(result.czech(result.row_value(run_of, f"hand {h}{suffix}", "z")) for h in HANDS)

    failed = [key for key, verdict in words.items() if verdict.failed]
    page_z = {share: result.row_value(b, f"page {share}", "z") for share in (0.2, 0.4)}
    return result.Result(
        name="bench_shape_page",
        title="Tvar vysokého znaku po stránkách",
        question="Mění se tvar vysokého znaku (holý, lavice, `ee` spojené či rozepsané, `sh`) se stránkou (konfigurace kola) nad počet `e` a jádro slova?",
        sentence=f"I(tvar; stránka | jádro, počet `e`) z {zs(b)} (ruce 1 / 2 / 3); `ch` u znaku z {zs(b, ' ch')}; lavice ano / ne z {zs(b, ' bench')}; `sh` z {zs(b, ' sh')}; k–t / p–f z {zs(runs['c'])}; podíl p–f proti posunu `e` z {zs(runs['c2'])}.",
        numbers=tuple(numbers),
        null=f"stránky zamíchané mezi tokeny téhož jádra ({NULL_DRAWS} losů)",
        check=result.Check(not failed, f"zasazený preferovaný tvar stránky 0,2 a 0,4 má vyjít z ≥ 3 (T1b medián z {result.czech(page_z[0.2])} a {result.czech(page_z[0.4])}), rozdané hodnoty a vazba na slovo ne" + (f"; neprošla v {', '.join(failed)}." if failed else "; prošla."), tuple(result.Number(f"T1b page {share} z", z, "", f"z zasazené stránky {result.czech(share)} (T1b)") for share, z in page_z.items()), bounds=tuple(found for key, registered in runs.items() if key in words for found in result.control_bounds(registered, key))),
        verdict=result.from_control("control failed" if words["b"].failed else words["b"].word),
        facts=("I216",),
        reads="zapsané EVA hlavní podoby slova, první vysoký znak slova (profil abecedy se neuplatní), text odstavců po rukou",
        banner=banner,
    )


def measure_shapes(setting: sources.Sources, minority: bool) -> tuple[dict, dict, str]:
    texts = {f"hand {h}": setting.pages(hands=h) for h in HANDS}
    tag = " rerun" if minority else ""
    made = {"alphabet": setting.alphabet, "streams": "row"}
    runs = {
        "b": control.Control(f"bench_shape_page T1b{tag}", rule("shape", minority), measure, SEED, None, __file__, **made),
        "c": control.Control(f"bench_shape_page T1c{tag}", rule("k-t / p-f", minority), measure, SEED + 1, None, __file__, **made),
        "c2": control.Control(f"bench_shape_page T1c2{tag}", corr_rule(minority), correlation, SEED + 2, None, __file__, **made),
    }
    if minority:
        print("\n\n" + "#" * 110 + "\nRERUN with the plant on the non-dominant shapes (--minority): a new registration; the first run above stays as it was\n" + "#" * 110)
    banner = sources.banner(*texts.values())
    print(runs["b"].header(banner))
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
            rng = b.stream("controls", text)
            base = deal(tokens_b(found), rng)
            b.candidate("0 dealt", text, slips(base, rng))
            for share in SHARES:
                b.candidate(f"page {share}", text, slips(page_plant(base, share, rng, minority), rng))
            b.candidate(f"word {NOISE_SHARE}", text, slips(word_plant(base, NOISE_SHARE, rng), rng))

            rng = c.stream("controls", text)
            base = deal(tokens_c(found), rng)
            c.candidate("0 dealt", text, slips(base, rng))
            for share in SHARES:
                c.candidate(f"page {share}", text, slips(page_plant(base, share, rng, minority), rng))
            c.candidate(f"word {NOISE_SHARE}", text, slips(word_plant(base, NOISE_SHARE, rng), rng))

            rng = c2.stream("controls", text)
            base = deal(tokens_c(found), rng)
            c2.candidate("0 dealt", text, (slips(base, rng), shifts))
            for share in SHARES:
                c2.candidate(f"corr {share}", text, (slips(corr_plant(base, shifts, share, rng), rng), shifts))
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
    return runs, words, banner


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--minority", action="store_true", help="the rerun: the plant on the non-dominant shapes of every core, K1 at 0.2 and 0.4")
    parser.add_argument("--after", action="store_true", help="Fable's objection: bench and sh against the class of what follows (d, e)")
    parser.add_argument("--transition", action="store_true", help="the controller's brief: T1b' (core, e and class after, two plants)")
    parser.add_argument("--first", action="store_true", help="T1b' with the first glyph after the sign (y / e / other) in the condition")
    return parser.parse_args()


def rule(variable: str, minority: bool = False) -> control.Rule:
    k1 = (control.Check("K1", "page 0.2", "z >= 3"), control.Check("K1 0.4", "page 0.4", "z >= 3")) if minority else (control.Check("K1", "page 0.2", "z >= 3"),)
    return control.Rule(
        holds="z >= 3",
        checks=(
            *k1,
            control.Check("K2", ("0 dealt", f"word {NOISE_SHARE}"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="page 0.2", share=0.5),
        show=SHOW,
        prediction=PREDICTION if variable == "shape" else f"see T1b; variable {variable}",
        changes=CHANGES if minority else "none",
    )


def corr_rule(minority: bool = False) -> control.Rule:
    k1 = (control.Check("K1", "corr 0.2", "z >= 3"), control.Check("K1 0.4", "corr 0.4", "z >= 3")) if minority else (control.Check("K1", "corr 0.2", "z >= 3"),)
    return control.Rule(
        holds="|z| >= 3",
        checks=(
            *k1,
            control.Check("K2", "0 dealt", "|z| >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference="corr 0.2", share=0.5),
        show=SHOW_CORR,
        prediction="see T1b; Pearson r of the page's p-f share of benches against its mean e shift",
        changes=CHANGES if minority else "none",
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


def measure(tokens: list[Token], rng: random.Random) -> dict:
    """I(value; page | key) against the pages permuted inside every key (I202's measure and null)."""
    by_key: dict[object, list[Token]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t)
    kept = [ts for ts in by_key.values() if len({t.value for t in ts}) >= 2 and len({t.page for t in ts}) >= 2]
    groups = [([t.value for t in ts], [t.page for t in ts]) for ts in kept]
    numeric = bool(groups) and not isinstance(groups[0][0][0], str)
    real = information.conditional_mi(groups) if groups else math.nan
    cross = information.cross_word_correlation(groups, None) if numeric else math.nan
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls, crosses = [], []
    for _ in range(NULL_DRAWS if groups else 0):
        shuffled = [(values, list(nrng.permutation(pages))) for values, pages in groups]
        nulls.append(information.conditional_mi(shuffled))
        if numeric:
            crosses.append(information.cross_word_correlation(shuffled, None))
    mean = float(np.mean(nulls)) if nulls else math.nan
    sd = float(np.std(nulls, ddof=1)) if len(nulls) > 1 else math.nan
    h = information.conditional_entropy(groups) if groups else math.nan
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


AFTER_PREDICTION = """\
Fable (vlna 2, "Lavice: oponentura T1", before the run): (d) transition piece -> row letters: ~0; state: hand 1's
  z 4.3 stays. Descriptive: after a bench row letters 86 %, after a bare sign 42 %; before a bench nothing 40 %,
  a piece 54 %, row letters 6 %; before a bare sign row letters 42 %. (e) measured for the first time.
Mine (the agent's, before the run; nothing of (d) or (e) seen): (d) z >= 3 in hand 1 and hand 2, the class after
  is too coarse to take the words' vocabulary of the page; the (core, e, after) row like (b)'s bench row. The
  descriptive near Fable's (after a bench row letters 70 to 90 %, after a bare sign 30 to 50 %). (e) z >= 3 in
  every hand (sh against s / r / d goes with the page's words).
Rules (fixed before the run): as T1b rerun (holds z >= 3; K1 "page 0.2" and "page 0.4" median z >= 3; K2 "0 dealt"
  and "word 0.2" z >= 3 in at most 0.1; power 0.5 x the median excess of "page 0.2"); the plant of the rerun.
  (d) hand 1 holds -> state stays; hand 1 "no" -> transition; otherwise undecided."""
CLASSES = ("none", "row", "piece")
FREE_AFTER = frozenset("ai")


def row_letters() -> frozenset[str]:
    """The single-glyph marks of the row of seventeen, plus p beside f (canon 5) and g = m."""
    letters = {item.text for item in sources.wheel.row() if len(item.text) == 1 and item.text.isalpha()}
    if "f" in letters:
        letters.add("p")
    if "m" in letters:
        letters.add("g")
    return frozenset(letters)


def glyph_class(gs: list[tuple[str, str]], row: frozenset[str]) -> str:
    if not gs:
        return "none"
    previous_e = False
    for kind, g in gs:
        if kind == "E":
            if previous_e:
                return "piece"
            previous_e = True
            continue

        previous_e = False
        if kind in "BCS" or g not in row:
            return "piece"
    return "row"


def gallows_context(written: str, row: frozenset[str]) -> tuple[str, str] | None:
    """(class after, class before) of the first high sign."""
    gs = glyphs(written)
    at = next((i for i, (kind, _) in enumerate(gs) if kind in "BK"), None)
    if at is None:
        return None
    return glyph_class(gs[at + 1 :], row), glyph_class(gs[:at], row)


def srd_context(written: str, row: frozenset[str]) -> tuple[str, str, str] | None:
    """(sh or the bare letter, class after, class before) of the first sh or free s / r / d."""
    gs = glyphs(written)
    for i, (kind, g) in enumerate(gs):
        free = kind == "x" and g in "srd" and not (i > 0 and gs[i - 1][1] in FREE_AFTER)
        if kind == "S" or free:
            return g, glyph_class(gs[i + 1 :], row), glyph_class(gs[:i], row)
    return None


@dataclass(frozen=True)
class Context:
    page: str
    first_line: bool
    written: str
    kind: str
    after: str
    before: str
    key: object


def contexts_of(text, row: frozenset[str]) -> tuple[list[Context], list[Context]]:
    """Per word: the context of its first high sign (kind = shape) and of its first sh or free s / r / d (kind = sh / s / r / d)."""
    gallows, srd = [], []
    for page in text:
        for paragraph in page.paragraphs:
            for k, line in enumerate(paragraph):
                for w in line:
                    if "?" in w.written:
                        continue

                    parsed = parse(w.written)
                    if parsed is not None:
                        after, before = gallows_context(w.written, row)
                        gallows.append(Context(page.name, k == 0, w.written, parsed[0], after, before, (parsed[3], parsed[2])))
                    found = srd_context(w.written, row)
                    if found is not None:
                        srd.append(Context(page.name, k == 0, w.written, found[0], found[1], found[2], None))
    return gallows, srd


def describe_classes(label: str, contexts: list[Context], kinds: tuple[str, ...]) -> None:
    print(f"    {label}")
    print(f"      {'kind':8}{'tokens':>8}  after: " + "".join(f"{c:>8}" for c in CLASSES) + "   before: " + "".join(f"{c:>8}" for c in CLASSES))
    for kind in kinds:
        cs = [c for c in contexts if c.kind == kind]
        if not cs:
            continue
        after, before = Counter(c.after for c in cs), Counter(c.before for c in cs)
        print(f"      {kind:8}{len(cs):>8}         " + "".join(f"{after[x] / len(cs):>8.2f}" for x in CLASSES) + "           " + "".join(f"{before[x] / len(cs):>8.2f}" for x in CLASSES))


def after_rule(variable: str) -> control.Rule:
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "page 0.2", "z >= 3"),
            control.Check("K1 0.4", "page 0.4", "z >= 3"),
            control.Check("K2", ("0 dealt", f"word {NOISE_SHARE}"), "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="page 0.2", share=0.5),
        show=SHOW,
        prediction=AFTER_PREDICTION if variable == "bench" else f"see T1d; variable {variable}",
        changes=CHANGES,
    )


def after_main() -> None:
    texts = {f"hand {h}": sources.pages(hands=h) for h in HANDS}
    runs = {
        "d": control.Control("bench_shape_page T1d", after_rule("bench"), measure, SEED + 3, None, __file__),
        "e": control.Control("bench_shape_page T1e", after_rule("sh"), measure, SEED + 4, None, __file__),
    }
    print("\n\n" + "#" * 110 + "\nFABLE'S OBJECTION (--after): bench and sh against the class of what follows; a new registration, the rerun's plant\n" + "#" * 110)
    print(runs["d"].header(sources.banner(*texts.values())))
    print(runs["e"].header())

    row = row_letters()
    print(f"\n  row letters (box.sources.wheel.row() single marks, + p beside f, g = m): {' '.join(sorted(row))}")
    found = {name: contexts_of(text, row) for name, text in texts.items()}
    print("\n" + "=" * 110 + "\nWHAT STANDS AFTER AND BEFORE (shares of the tokens; none = the end or start of the word)")
    for name, (gallows, srd) in [*found.items(), ("hands 1-3", ([c for g, _ in found.values() for c in g], [c for _, s in found.values() for c in s]))]:
        print(f"\n  {name}")
        describe_classes("the first high sign, by shape", gallows, SHAPES)
        describe_classes("the first sh or free s / r / d", srd, ("sh", "s", "r", "d"))

    d, e = runs["d"], runs["e"]
    variables = {}
    for name, (gallows, srd) in found.items():
        bench = [Token(c.page, c.after, int(c.kind == "bench"), c.first_line) for c in gallows]
        sh = [Token(c.page, c.after, int(c.kind == "sh"), c.first_line) for c in srd]
        variables[name] = (bench, sh)
        d.manuscript(name, bench)
        d.manuscript(f"{name} after+before", [Token(c.page, (c.after, c.before), int(c.kind == "bench"), c.first_line) for c in gallows], verdict=False)
        d.manuscript(f"{name} core+e+after", [Token(c.page, (c.key, c.after), int(c.kind == "bench"), c.first_line) for c in gallows], verdict=False)
        e.manuscript(name, sh)
        e.manuscript(f"{name} after+before", [Token(c.page, (c.after, c.before), int(c.kind == "sh"), c.first_line) for c in srd], verdict=False)
        print(f"  manuscript {name} [{time_of(d)}]", file=sys.stderr, flush=True)

    for name, (bench, sh) in variables.items():
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            for run, tokens in ((d, bench), (e, sh)):
                base = deal(tokens, run.rng)
                run.candidate("0 dealt", text, slips(base, run.rng))
                for share in SHARES:
                    run.candidate(f"page {share}", text, slips(page_plant(base, share, run.rng, True), run.rng))
                run.candidate(f"word {NOISE_SHARE}", text, slips(word_plant(base, NOISE_SHARE, run.rng), run.rng))
            print(f"  controls {text} [{time_of(d)}]", file=sys.stderr, flush=True)

    verdicts = {}
    for key, run in runs.items():
        verdicts[key] = run.verdict()
        print(run.report(verdicts[key]))
    print("\n" + "=" * 110 + "\nTRANSITION OR STATE (the rule of the header)")
    v = verdicts["d"]
    if v.failed:
        print(f"  T1d under resolution (checks failed: {', '.join(v.failed)}): no word")
    else:
        hand1 = next(u.word for u in v.units if u.unit == "hand 1")
        print("  T1d hand 1: " + {"holds": "holds -> state stays", "no": "no -> transition"}.get(hand1, f"{hand1} -> undecided"))
    print(f"  T1e: {verdicts['e'].word}")


TRANSITION_PREDICTION = """\
RemoteFox ("transition"): T1b' z < 2 in every hand, hand 1 too. Fable ("position"): T1b' hand 1 z >= 3.
Mine (the agent's, before the run; --after seen in full, its beside row "core+e+after" is T1b' without the two
  plants and the class null: z +0.97 / +1.4 / +3.4, kept tokens 703 / 490 / 318 of 4791 / 5447 / 6388):
  T1b' about those numbers: hand 1 and hand 2 z < 2, hand 3 near 3. A caution known before the run: the class
  right after the sign repeats much of the shape (the e of a bare or ch sign stand after it, kchy and keey ->
  piece; a bench holds its e, ckhy -> row), so given the core and the number of e few keys keep both values.
Rules (fixed before the run):
  T1b' holds z >= 3 (page null); checks K1 "position 0.2" and K1 0.4 "position 0.4" median z >= 3, K2 "0 dealt",
      "word 0.2" and "transition 0.2" z >= 3 in at most 0.1 of their texts; power 0.5 x the median excess of
      "position 0.2". Every hand z < 2 -> transition; hand 1 holds -> position; otherwise undecided.
"""

FIRST_PREDICTION = """\
Fable (from her T3 probe, before the run): the bench may absorb the e (ckhy against key / kedy); the first glyph
  after the sign as a further condition. No direction of z given.
Mine (the agent's, before the run; T1b' seen: control failed, position plant 0.2 median z 0.34, 0.4 z 1.78; hands
  z +1.0 / +1.5 / +2.6 on 703 / 490 / 318 kept tokens): a finer key keeps still fewer tokens, so the control fails
  again and every hand z < 3; the first glyph after the sign is mostly fixed by the shape (a bench -> y or o / l /
  r, a bare sign or ch -> e), so few keys keep both values.
Rules (fixed before the run): as T1b' (holds z >= 3; K1 "position 0.2" and "position 0.4" median z >= 3; K2 "0 dealt",
  "word 0.2", "transition 0.2" z >= 3 in at most 0.1; power 0.5 x "position 0.2"). Every hand z < 2 -> transition;
  hand 1 holds -> position; otherwise undecided."""


def class_measure(tokens: list[Token], rng: random.Random) -> dict:
    """measure() with the class null beside: the value dealt among the hand's tokens of the same class after (key[2])."""
    out = measure(tokens, rng)
    by_class: dict[str, list[int]] = {}
    for i, t in enumerate(tokens):
        by_class.setdefault(t.key[2], []).append(i)
    xs = []
    for _ in range(NULL_DRAWS):
        dealt = list(tokens)
        for idx in by_class.values():
            values = [tokens[i].value for i in idx]
            rng.shuffle(values)
            for i, v in zip(idx, values):
                dealt[i] = replace(tokens[i], value=v)
        xs.append(kept_mi(dealt))
    xs = [x for x in xs if not math.isnan(x)]
    mean = float(np.mean(xs)) if xs else math.nan
    sd = float(np.std(xs, ddof=1)) if len(xs) > 1 else math.nan
    out.update({"class null": mean, "class_z": (out["real"] - mean) / sd if sd else math.nan})
    return out


def kept_mi(tokens: list[Token]) -> float:
    by_key: dict[object, list[Token]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t)
    groups = [([t.value for t in ts], [t.page for t in ts]) for ts in by_key.values() if len({t.value for t in ts}) >= 2 and len({t.page for t in ts}) >= 2]
    return information.conditional_mi(groups) if groups else math.nan


def transition_plant(tokens: list[Token], share: float, rng: random.Random) -> list[Token]:
    """In `share` of the tokens: bench when the class after is row letters, no bench otherwise (where the key allows it)."""
    allowed = options(tokens)
    out = []
    for t in tokens:
        want = int(t.key[2] == "row")
        out.append(replace(t, value=want) if want in allowed[t.key] and rng.random() < share else t)
    return out


def transition_tokens(gallows: list[Context], first: bool) -> list[Token]:
    """Bench yes / no keyed by (core, number of e, class after[, first glyph after])."""
    return [Token(c.page, (c.key[0], c.key[1], c.after) + ((first_after(c.written),) if first else ()), int(c.kind == "bench"), c.first_line) for c in gallows]


def first_after(written: str) -> str:
    """The first glyph after the first high sign: y, e (an e or a ch) or other (also the end of the word)."""
    gs = glyphs(written)
    at = next(i for i, (kind, _) in enumerate(gs) if kind in "BK")
    if at + 1 == len(gs):
        return "other"
    kind, g = gs[at + 1]
    return "e" if kind in "EC" else "y" if g == "y" else "other"


def transition_main(first: bool = False) -> None:
    texts = {f"hand {h}": sources.pages(hands=h) for h in HANDS}
    t1 = control.Control(
        "bench_shape_page T1b' (core, e, class after, first glyph after)" if first else "bench_shape_page T1b' (core, e, class after)",
        control.Rule(
            holds="z >= 3",
            checks=(
                control.Check("K1", "position 0.2", "z >= 3"),
                control.Check("K1 0.4", "position 0.4", "z >= 3"),
                control.Check("K2", ("0 dealt", f"word {NOISE_SHARE}", "transition 0.2"), "z >= 3", "at most 0.1"),
            ),
            power=control.Power(effect="excess", sd="sd", reference="position 0.2", share=0.5),
            show=("tokens", "kept", "excess", "z", "normed", "cross_z", "class null", "class_z"),
            prediction=FIRST_PREDICTION if first else TRANSITION_PREDICTION,
            changes=CHANGES,
        ),
        class_measure,
        SEED + 8 if first else SEED + 5,
        None,
        __file__,
    )
    title = "T1b' WITH THE FIRST GLYPH AFTER THE SIGN (--first)" if first else "TRANSITION OR POSITION (--transition): T1b'"
    print("\n\n" + "#" * 110 + f"\n{title}; a new registration, the rerun's plant\n" + "#" * 110)
    print(t1.header(sources.banner(*texts.values())))

    row = row_letters()
    found = {name: contexts_of(text, row) for name, text in texts.items()}
    for name, (gallows, _) in found.items():
        tokens = transition_tokens(gallows, first)
        t1.manuscript(name, tokens)
        print(f"  manuscript {name} [{time_of(t1)}]", file=sys.stderr, flush=True)

    for name, (gallows, _) in found.items():
        tokens = transition_tokens(gallows, first)
        for k in range(REPLICATES):
            text = f"{name} #{k}"
            base = deal(tokens, t1.rng)
            t1.candidate("0 dealt", text, slips(base, t1.rng))
            for share in SHARES:
                t1.candidate(f"position {share}", text, slips(page_plant(base, share, t1.rng, True), t1.rng))
            for share in SHARES[1:]:
                t1.candidate(f"transition {share}", text, slips(transition_plant(base, share, t1.rng), t1.rng))
            t1.candidate(f"word {NOISE_SHARE}", text, slips(word_plant(base, NOISE_SHARE, t1.rng), t1.rng))
            print(f"  controls {text} [{time_of(t1)}]", file=sys.stderr, flush=True)

    v = t1.verdict()
    print(t1.report(v))
    print("\n" + "=" * 110 + "\nVERDICT BY THE RULE OF THE HEADER")
    rows = {r.name: r.values for r in t1.rows if r.kind == "manuscript"}
    if v.failed:
        print(f"  T1b' under resolution (checks failed: {', '.join(v.failed)}); hands z " + " / ".join(f"{rows[n]['z']:+.1f}" for n in found))
    elif all(rows[n]["z"] < 2 for n in found):
        print("  T1b' every hand z < 2 -> transition (RemoteFox)")
    elif next(u.word for u in v.units if u.unit == "hand 1") == "holds":
        print("  T1b' hand 1 holds -> position (Fable)")
    else:
        print("  T1b' undecided")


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
