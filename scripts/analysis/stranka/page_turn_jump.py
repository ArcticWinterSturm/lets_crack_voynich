"""
Cipher setting against the scribe's habit or sitting: does the number of e at the gallows jump at the turn of a page?

page_e_given_skeleton (88b7b6b5): the page sets the core as a whole (the number of e and k/t, given the word without
it; different words of a page shift alike). A setting of the cipher changes at the page: the last lines of a recto and
the first lines of its verso differ as much as two random pages. A habit or a sitting of the scribe flows along the
writing: across the turn of the leaf the profile goes on as between two neighbouring blocks of one page. The recto
and the verso of one folio are written one after the other almost surely; quires and bifolia are not guessed.

Blocks   every page cut into blocks of BLOCK lines of paragraph text: the first block (lines 1-3), the second (4-6),
         the penultimate and the last (the last 3 lines and the 3 before); pages of >= 2 * BLOCK lines.
Profile  per block the mean over its words with a high sign (core of lamac_ramstav.core_span, as gallows_e_setting):
         e      the number of e in the core (capped at 4);
         k/t    the share of k among the cores whose first high unit is k or t;
         bare   the share of cores without e.
Measure  D = the squared difference of two block means; (alpha) neighbouring blocks inside a page (first-second and
         penultimate-last, so that a top block and a bottom block take part as in beta), (beta) the last block of a
         recto against the first block of the verso of the same folio (fNr -> fNv, both pages of the hand; the
         folios of foldouts with numbered parts left out), (gamma) the last block of a page against the first block of
         another page of the hand (every ordered pair, not the verso of the same folio). Jump ratio J = (beta - alpha)
         / (gamma - alpha): 0 continuity, 1 a jump.
Spread   gamma: NULL_DRAWS draws of as many random pairs as beta (the sd of beta under a jump) and as many as alpha
         (the sd of alpha under no page structure); beta: BOOTSTRAP resamples of the folios (its sd under continuity).
         z continuity = (gamma - beta) / sd gamma(n beta), z jump = (beta - alpha) / sd beta, z page = (gamma - alpha)
         / sd gamma(n alpha).
Leaf     added after the test run (see the changes of the tool): the page means instead of blocks (pages with >=
         MIN_PAGE_TOKENS values): (beta') D of the recto and the verso of one folio, (gamma') D of two pages of the
         hand not of one folio (every pair), (delta', descriptive) D of a verso and the recto that follows it in the
         order of the hand (another leaf, the writing order not guessed). z leaf = (gamma' - beta') / sd, the sd from
         NULL_DRAWS draws of as many random pairs as beta'. A setting per page makes the two sides of a leaf two
         random pages (beta' = gamma'); a drift, a habit or a sitting that goes on across the turn makes them alike.
Side     (descriptive, no test) the discreteness of the page profiles: the histogram of the pages' mean e (pages with
         >= MIN_PAGE_TOKENS words with a high sign) against the words dealt across the hand.
Checks   Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W:
         seam start by rule phi 0.5, local errors) on the lines and pages of hand 1 and of hand 2 (their recto -> verso pairs); in a
         share 0.5 of the words with a high sign the e of the core set (ii) per page (gallows_e_setting.set_core_e),
         drift: a level walking along the lines in writing order across the pages (step DRIFT_STEP a line, reflected
         in 0..4, the number the level plus a normal of sd DRIFT_NOISE, rounded, 0..6), (iii) per word; the base.
         The base's cores have almost no e, so the variation is planted.
Hands    1, 2, 3, whole (the loader of word_order_operations.manuscript_hands without its cut at SIZE tokens: the cut
         would leave 50 / 20 / 11 pairs, whole hands 50 / 20 / 12).
What is merged   the numbers of e from 4 up.
Reading  box.sources under the battery's transcription and alphabet (his readings where he made them, ZL elsewhere,
         by default), cipher_units_slots.manuscript_docs (MDL reading per type). Draws: one random stream per unit
         (a hand and variable, a Latin text and shape; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/page_turn_jump.py [--transcription zl] [--alphabet rs_hook] > page_turn_jump_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import re
import sys
import math
import time
import random
import argparse
import numpy as np
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from box.control import streams
from box.language import word_order
from analysis.stranka import gallows_e_setting as ges
from analysis.stranka import page_colour_core_echo as pce

COST = "heavy"
SEED = 2613
BLOCK = 3
NULL_DRAWS = 20
BOOTSTRAP = 200
SHARE = 0.5
DRIFT_STEP = 0.1
DRIFT_NOISE = 0.7
MIN_PAGE_TOKENS = 20
EXAMPLE_FOLIOS = 3
CORE_CAP = ges.CORE_CAP
HIGH = pce.HIGH
VARIABLES = ("e", "k/t", "bare")
SHAPES = ("hand 1", "hand 2")
PERIOD = Path("period")
PREDICTION = """\
Prediction (written before the run; page_e_given_skeleton's numbers known, nothing of this measure):
  voynich-24   hands 2 and 3 nearer continuity, hand 1 a jump.
  mine         hand 1 J 0.6 to 1 (a jump, 50 pairs); hands 2 and 3 J 0.3 to 0.8 and no rule decides (20 and 12
               pairs: too few); k/t and bare the same direction as e, noisier. Pages' mean e a band, not clusters.
Checks (pass rules, fixed before the run; medians over the Latin texts, variable e):
  K0 base: z page < 2 (no structure of e).
  K1 (ii) per page: J >= 0.7 and z jump >= 3.
  K2 drift: J <= 0.3 and z continuity >= 3.
  K3 (iii) per word (negative): z page < 2.
  Done wrong when K3 gives a page structure or K1 / K2 swap.
Leaf (rules fixed after the test run of the blocks, before any number of the leaf measure was seen):
  K4 (ii) per page: z leaf < 2.   K5 drift: z leaf >= 3.   K3 as above.
  mine: hand 1 z leaf >= 3, hands 2 and 3 between 1 and 3.
  Verdict per hand and variable: z leaf >= 3: the leaf goes on across the turn (a habit, a sitting, a drift, or a
  setting per folio, not per page); z leaf < 2 with z page' >= 3 (gamma' over the hand null of the page means): the
  two sides of a leaf are two random pages (a setting per page); else undecided.
Verdict rules (fixed before the run, only on passed checks), per hand and variable:
  z page < 3: no page structure in blocks, undecided. Else: jump when z jump >= 3 and z continuity < 3; continuity
  when z continuity >= 3 and z jump < 3; both >= 3: partly (J); neither: undecided (J)."""
TOOL_CHANGES = """\
Changes of the tool after looking at the manuscript (one test run, every 12th Latin text):
  1. The blocks of 3 lines carry about 10 values each; with 20 folios (the pairs of hand 2's shape) the planted
     page setting reaches only z jump 2.4 and the drift z continuity 1.4: K1 and K2 failed. The block test is kept
     unchanged as fixed before the run; added the leaf measure on the page means (see Leaf), with its rules fixed
     before any of its numbers was seen.
  2. The leaf measure's drift check at 20 folios reached z leaf 2.3 on the test texts (before any leaf number of the
     manuscript was seen). The power is set by the number of folios, so the checks run in two shapes: hand 1 (50
     folios; its checks decide for hand 1) and hand 2 (20 folios; for hands 2 and 3, hand 3 has 12); a drift of
     twice the step beside it as a sensitivity, without a rule. K5 stays on the step fixed before."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the leaf measure of e per hand (z leaf, z page') and the blocks' J, the checks."""
    found = analyse(setting)
    leaves, blocks = found["leaves"], found["blocks"]
    numbers = []
    for h in cu.HANDS:
        r = leaves[f"hand {h}"]
        numbers += [
            result.Number(f"z leaf {h}", r["z leaf"], "", f"z listu (líc a rub si blíž než dvě stránky), ruka {h}"),
            result.Number(f"z page' {h}", r["z page'"], "", f"z struktury stránek proti přeházení, ruka {h}"),
            result.Number(f"J {h}", blocks[f"hand {h}"]["J"], "", f"poměr skoku v blocích (0 spojitost, 1 skok), ruka {h}"),
        ]
    jump = "the two sides of a leaf are two random pages (a setting per page)"
    words = {h: leaf_verdict(leaves[f"hand {h}"]) for h in cu.HANDS}
    kinds = set(words.values())
    passed = found["passed"]
    if kinds == {"undecided"}:
        verdict = result.UNDECIDED
    elif kinds == {jump}:
        verdict = result.HOLDS
    elif jump not in kinds and "undecided" not in kinds:
        verdict = result.NO
    else:
        verdict = result.PARTLY
    czech_word = {"undecided": "nerozhodnuto", jump: "skok (nastavení po stránce)"}
    said = "; ".join(f"ruka {h} {czech_word.get(w, 'spojitost přes obrátku')}" for h, w in words.items())
    zs = " / ".join(result.czech(leaves[f"hand {h}"]["z leaf"]) for h in cu.HANDS)
    return result.Result(
        name="page_turn_jump",
        title="Skok počtu e na obrátce listu",
        question="Skočí počet e u šibenice na obrátce listu (nastavení šifry), nebo jde dál jako zvyk písaře?",
        sentence=f"Líc a rub jednoho listu proti dvěma stránkám ruky: z listu ruce 1 / 2 / 3 {zs}; {said}.",
        numbers=tuple(numbers),
        null="dvojice náhodných stránek ruky (20 losů) a slova přeházená přes ruku",
        check=result.Check(passed, "latina s e nastaveným po stránce musí dát skok, se driftem spojitost, po slově nic (list, tvary rukou 1 a 2): " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=verdict if passed else result.CHECK_FAILED,
        facts=(),
        reads="jedno čtení typu slova (MDL), celé ruce; jen slova s vysokým znakem",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns the leaf and block rows of e per hand and the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3 whole\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = whole_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    print("\n" + "=" * 110 + f"\nMANUSCRIPT: blocks of {BLOCK} lines; D = squared difference of block means")
    print_header()
    results = {}
    for name, text in hands.items():
        for variable in VARIABLES:
            results[(name, variable)] = measure(text, variable, streams.rng(SEED, "blocks", name, variable))
            print_row(f"{name}, {variable}", results[(name, variable)])
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + f"\nMANUSCRIPT, LEAF: page means (pages with >= {MIN_PAGE_TOKENS} values)")
    print_leaf_header()
    leaves = {}
    for name, text in hands.items():
        for variable in VARIABLES:
            leaves[(name, variable)] = leaf(text, variable, streams.rng(SEED, "leaf", name, variable))
            print_leaf_row(f"{name}, {variable}", leaves[(name, variable)])

    print("\n" + "=" * 110 + "\nEXAMPLES in the wheel alphabet: the last line of a recto and the first line of its verso, e (block means)")
    for name, text in hands.items():
        print_examples(name, text)

    print("\n" + "=" * 110 + f"\nSIDE (descriptive): the pages' mean e (pages with >= {MIN_PAGE_TOKENS} words with a high sign), bins of 0.25")
    for name, text in hands.items():
        print_discreteness(name, text, streams.rng(SEED, "side", name))

    paths = sorted(PERIOD.glob("latin_*.txt"))[::stride]
    pooled_lines = [line for h in hands.values() for line in h.lines]
    pooled = cv.Lines("hands 1-3", pooled_lines, [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = word_order.BookWords.of(pooled, streams.rng(SEED, "book"))
    numbers = [ges.count_core_e(w) for line in pooled_lines for w in line if ges.has_high(w)]
    rows: dict[tuple[str, str], list[dict]] = {}
    for shape_name in SHAPES:
        shape = hands[shape_name]
        print("\n" + "=" * 110 + f"\nCHECKS: Latin, {len(paths)} texts, shape of {shape_name}, share {SHARE}; variable e")
        for k, path in enumerate(paths, 1):
            rng = streams.rng(SEED, shape_name, path.stem)
            base, _, _ = pce.base_text(path, seam, units, book, shape, rng)
            base = without_cycle(base)
            texts = {
                "0 base": base,
                "(ii) page": ges.set_core_e(base, "page", SHARE, numbers, rng),
                "drift": drifted(base, SHARE, float(np.mean(numbers)), DRIFT_STEP, rng),
                "drift x2": drifted(base, SHARE, float(np.mean(numbers)), 2 * DRIFT_STEP, rng),
                "(iii) word": ges.set_core_e(base, "word", SHARE, numbers, rng),
            }
            for candidate, text in texts.items():
                rows.setdefault((shape_name, candidate), []).append({**measure(text, "e", rng), **leaf(text, "e", rng)})
            print(f"  {shape_name} {k}/{len(paths)} {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
        keys = ("n alpha", "n beta", "alpha", "beta", "gamma", "J", "z cont", "z jump", "z page", "n leaf", "beta'", "gamma'", "z leaf", "z page'")
        print("  median [min max] over the texts")
        print(f"  {'candidate':12}" + "".join(f"{k:>24}" for k in keys))
        for (s_name, candidate), ms in rows.items():
            if s_name == shape_name:
                print(f"  {candidate:12}" + "".join(f"{word_order.cell([m[k] for m in ms]):>24}" for k in keys))
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS AND VERDICT (hand 1 by the checks in its shape, hands 2 and 3 by the checks in the shape of hand 2)")
    passed, checks, bounds = {}, {}, []
    for shape_name in SHAPES:
        med = lambda c, key: float(np.nanmedian([m[key] for m in rows[(shape_name, c)]]))  # noqa: E731
        k0 = med("0 base", "z page") < 2
        k1 = med("(ii) page", "J") >= 0.7 and med("(ii) page", "z jump") >= 3
        k2 = med("drift", "J") <= 0.3 and med("drift", "z cont") >= 3
        k3 = med("(iii) word", "z page") < 2
        k4 = med("(ii) page", "z leaf") < 2
        k5 = med("drift", "z leaf") >= 3
        print(f"  shape of {shape_name}:")
        print(f"    K0 base: z page {med('0 base', 'z page'):+.1f}  -> {verdict_word(k0)}")
        print(f"    K1 (ii) per page: J {med('(ii) page', 'J'):.2f}, z jump {med('(ii) page', 'z jump'):+.1f}  -> {verdict_word(k1)}")
        print(f"    K2 drift: J {med('drift', 'J'):.2f}, z continuity {med('drift', 'z cont'):+.1f}  -> {verdict_word(k2)}   (drift x2, no rule: J {med('drift x2', 'J'):.2f}, z continuity {med('drift x2', 'z cont'):+.1f})")
        print(f"    K3 (iii) per word: z page {med('(iii) word', 'z page'):+.1f}  -> {verdict_word(k3)}")
        print(f"    K4 (ii) per page, leaf: z leaf {med('(ii) page', 'z leaf'):+.1f}  -> {verdict_word(k4)}")
        print(f"    K5 drift, leaf: z leaf {med('drift', 'z leaf'):+.1f}  -> {verdict_word(k5)}   (drift x2, no rule: z leaf {med('drift x2', 'z leaf'):+.1f})")
        passed[shape_name] = {"blocks": k0 and k1 and k2 and k3, "leaf": k3 and k4 and k5}
        checks.update({f"{key} {shape_name}": value for key, value in (("K3", k3), ("K4", k4), ("K5", k5))})
        texts = lambda c, key: [m[key] for m in rows[(shape_name, c)]]  # noqa: E731
        bounds += [
            result.bound(f"K3 {shape_name}", texts("(iii) word", "z page"), "< 2", label=f"K3 po slově, z stránky (tvar {shape_name})", z=True),
            result.bound(f"K4 {shape_name}", texts("(ii) page", "z leaf"), "< 2", label=f"K4 po stránce, z listu (tvar {shape_name})", z=True),
            result.bound(f"K5 {shape_name}", texts("drift", "z leaf"), ">= 3", label=f"K5 drift, z listu (tvar {shape_name})", z=True),
        ]
    for (name, variable), r in leaves.items():
        ok = passed[name if name in passed else "hand 2"]["leaf"]
        print(f"  leaf {name}, {variable}: {r['n leaf']} folios, beta' {r["beta'"]:.4f}, gamma' {r["gamma'"]:.4f}, delta' {r["delta'"]:.4f} ({r['n delta']}), z leaf {r['z leaf']:+.1f}, z page' {r["z page'"]:+.1f}  -> {leaf_verdict(r)}{'' if ok else '  (checks failed: no verdict)'}")
    for (name, variable), r in results.items():
        ok = passed[name if name in passed else "hand 2"]["blocks"]
        print(f"  blocks {name}, {variable}: {r['n beta']} folios, J {r['J']:.2f}, z continuity {r['z cont']:+.1f}, z jump {r['z jump']:+.1f}, z page {r['z page']:+.1f}  -> {verdict(r)}{'' if ok else '  (checks failed: no verdict)'}")
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {
        "leaves": {name: leaves[(name, "e")] for name in hands},
        "blocks": {name: results[(name, "e")] for name in hands},
        "checks": checks,
        "passed": all(checks.values()),
        "bounds": tuple(bounds),
        "banner": banner,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test)")
    return parser.parse_args()


def verdict_word(ok: bool) -> str:
    return "pass" if ok else "FAIL"


def verdict(r: dict) -> str:
    if not r["z page"] >= 3:
        return "no page structure in blocks, undecided"
    jump, cont = r["z jump"] >= 3, r["z cont"] >= 3
    if jump and not cont:
        return "a jump at the turn (setting)"
    if cont and not jump:
        return "continuity across the turn (habit or sitting)"
    return f"{'partly' if jump else 'undecided'} (J {r['J']:.2f})"


def leaf_verdict(r: dict) -> str:
    if r["z leaf"] >= 3:
        return "the leaf goes on across the turn (habit, sitting, drift, or a setting per folio)"
    if r["z leaf"] < 2 and r["z page'"] >= 3:
        return "the two sides of a leaf are two random pages (a setting per page)"
    return "undecided"


def leaf(text: word_order.Written, variable: str, rng: random.Random) -> dict[str, float]:
    """The leaf measure on the page means: the two sides of a folio, two random pages, a verso and the next recto."""
    means = page_values(text, variable)
    order = [p for p in dict.fromkeys(text.pages) if p in means]
    pairs = [(r, v) for r, v in folio_pairs(order)]
    same = {frozenset(rv) for rv in pairs}
    beta = [(means[r] - means[v]) ** 2 for r, v in pairs]
    gamma = [(means[x] - means[y]) ** 2 for i, x in enumerate(order) for y in order[i + 1 :] if frozenset((x, y)) not in same]
    delta = [(means[x] - means[y]) ** 2 for x, y in zip(order, order[1:]) if re.fullmatch(r"f\d+v", x) and re.fullmatch(r"f\d+r", y)]
    out = {"n leaf": len(beta), "beta'": mean_or_nan(beta), "gamma'": mean_or_nan(gamma), "delta'": mean_or_nan(delta), "n delta": len(delta)}
    if not beta or len(gamma) < 2:
        return {**out, "z leaf": math.nan, "z page'": math.nan}

    nrng = np.random.default_rng(rng.randrange(2**32))
    gamma_arr = np.array(gamma)
    sd = float(np.std([gamma_arr[nrng.integers(len(gamma_arr), size=len(beta))].mean() for _ in range(NULL_DRAWS)], ddof=1))
    nulls = []
    for _ in range(NULL_DRAWS):
        m = page_values(word_order.shuffled_across(text, rng), variable)
        ps = list(m)
        nulls.append(float(np.mean([(m[x] - m[y]) ** 2 for i, x in enumerate(ps) for y in ps[i + 1 :]])))
    out["z leaf"] = (out["gamma'"] - out["beta'"]) / sd if sd else math.nan
    null_sd = float(np.std(nulls, ddof=1))
    out["z page'"] = (out["gamma'"] - float(np.mean(nulls))) / null_sd if null_sd else math.nan
    return out


def page_values(text: word_order.Written, variable: str) -> dict[str, float]:
    by_page: dict[str, list[float]] = {}
    for line, page in zip(text.lines, text.pages):
        by_page.setdefault(page, []).extend(v for w in line if (v := value_of(w, variable)) is not None)
    return {p: float(np.mean(v)) for p, v in by_page.items() if len(v) >= MIN_PAGE_TOKENS}


def print_leaf_header() -> None:
    print(f"  {'text':14}{'n leaf':>7}{'beta_':>9}{'gamma_':>9}{'delta_':>9}{'n delta':>8}{'z leaf':>8}{'z page_':>8}".replace("_", "'"))


def print_leaf_row(label: str, r: dict[str, float]) -> None:
    print(f"  {label:14}{r['n leaf']:>7}{r["beta'"]:>9.4f}{r["gamma'"]:>9.4f}{r["delta'"]:>9.4f}{r['n delta']:>8}{r['z leaf']:>+8.1f}{r["z page'"]:>+8.1f}")


def whole_hands(setting: sources.Sources) -> dict[str, word_order.Written]:
    """Hands 1, 2, 3 as word_order.manuscript_hands, without the cut at SIZE tokens."""
    docs = cus.manuscript_docs(setting)
    out = {}
    for hand in cu.HANDS:
        doc = docs[f"hand {hand}"]
        cut = cu.segment(cu.Text(doc.name, doc.lines))
        paragraphs, k = [], -1
        for meta in doc.meta:
            k += meta.paragraph_first
            paragraphs.append(f"{meta.page}:{k}")
        lines = [[cut.best[key][0] for key in line] for line in doc.lines]
        out[doc.name] = word_order.Written(doc.name, lines, [m.page for m in doc.meta], paragraphs)
    return out


def without_cycle(text: word_order.Written) -> word_order.Written:
    """The plant's lines of its first pass through the shape only, the page names without the pass number."""
    keep = [i for i, p in enumerate(text.pages) if p.startswith("0:")]
    return word_order.Written(text.name, [text.lines[i] for i in keep], [text.pages[i][2:] for i in keep], [text.paragraphs[i] for i in keep])


def drifted(base: word_order.Written, share: float, start: float, step: float, rng: random.Random) -> word_order.Written:
    """The number of e of a share of the cores from a level walking along the lines in writing order."""
    level = start
    lines = []
    for line in base.lines:
        level += rng.gauss(0, step)
        level = -level if level < 0 else 2 * CORE_CAP - level if level > CORE_CAP else level
        out = []
        for w in line:
            if ges.has_high(w) and rng.random() < share:
                w = ges.with_core_e(w, min(6, max(0, round(level + rng.gauss(0, DRIFT_NOISE)))))
            out.append(w)
        lines.append(out)
    return word_order.Written("drift", lines, base.pages, base.paragraphs)


def value_of(w: cu.Units, variable: str) -> float | None:
    if not ges.has_high(w):
        return None
    core = pce.split_of(w, "ramstav")[1]
    if variable == "e":
        return float(min(core.count("e"), CORE_CAP))
    if variable == "bare":
        return float("e" not in core)
    first = next(u for u in core if u in HIGH)
    return {"k": 1.0, "t": 0.0}.get(first)


def page_blocks(text: word_order.Written, variable: str) -> dict[str, dict[str, float]]:
    """Per page with >= 2 * BLOCK lines: the means of its first, second, penultimate and last block (missing when empty)."""
    lines_of: dict[str, list[list[cu.Units]]] = {}
    for line, page in zip(text.lines, text.pages):
        lines_of.setdefault(page, []).append(line)
    out = {}
    for page, lines in lines_of.items():
        if len(lines) < 2 * BLOCK:
            continue

        spans = {"first": lines[:BLOCK], "second": lines[BLOCK : 2 * BLOCK], "penultimate": lines[-2 * BLOCK : -BLOCK], "last": lines[-BLOCK:]}
        means = {}
        for key, block in spans.items():
            values = [v for line in block for w in line if (v := value_of(w, variable)) is not None]
            if values:
                means[key] = float(np.mean(values))
        out[page] = means
    return out


def folio_pairs(pages: list[str]) -> list[tuple[str, str]]:
    have = set(pages)
    return [(p, p[:-1] + "v") for p in pages if re.fullmatch(r"f\d+r", p) and p[:-1] + "v" in have]


def measure(text: word_order.Written, variable: str, rng: random.Random) -> dict[str, float]:
    blocks = page_blocks(text, variable)
    d = lambda a, b: (a - b) ** 2  # noqa: E731
    alpha = [d(m["first"], m["second"]) for m in blocks.values() if "first" in m and "second" in m]
    alpha += [d(m["penultimate"], m["last"]) for m in blocks.values() if "penultimate" in m and "last" in m]
    pairs = [(r, v) for r, v in folio_pairs(list(blocks)) if "last" in blocks[r] and "first" in blocks[v]]
    beta = [d(blocks[r]["last"], blocks[v]["first"]) for r, v in pairs]
    verso_of = dict(pairs)
    ends = [p for p in blocks if "last" in blocks[p]]
    starts = [p for p in blocks if "first" in blocks[p]]
    others = [(x, y) for x in ends for y in starts if x != y and verso_of.get(x) != y]
    gamma_all = [d(blocks[x]["last"], blocks[y]["first"]) for x, y in others]
    out = {"n alpha": len(alpha), "n beta": len(beta), "alpha": mean_or_nan(alpha), "beta": mean_or_nan(beta), "gamma": mean_or_nan(gamma_all)}
    if not alpha or not beta or len(gamma_all) < 2:
        return {**out, "J": math.nan, "z cont": math.nan, "z jump": math.nan, "z page": math.nan}

    nrng = np.random.default_rng(rng.randrange(2**32))
    gamma_arr = np.array(gamma_all)
    sd_gamma_beta = float(np.std([gamma_arr[nrng.integers(len(gamma_arr), size=len(beta))].mean() for _ in range(NULL_DRAWS)], ddof=1))
    sd_gamma_alpha = float(np.std([gamma_arr[nrng.integers(len(gamma_arr), size=len(alpha))].mean() for _ in range(NULL_DRAWS)], ddof=1))
    beta_arr = np.array(beta)
    sd_beta = float(np.std([beta_arr[nrng.integers(len(beta_arr), size=len(beta_arr))].mean() for _ in range(BOOTSTRAP)], ddof=1))
    a, b, g = out["alpha"], out["beta"], out["gamma"]
    out["J"] = (b - a) / (g - a) if g != a else math.nan
    out["z cont"] = (g - b) / sd_gamma_beta if sd_gamma_beta else math.nan
    out["z jump"] = (b - a) / sd_beta if sd_beta else math.nan
    out["z page"] = (g - a) / sd_gamma_alpha if sd_gamma_alpha else math.nan
    return out


def mean_or_nan(values: list[float]) -> float:
    return float(np.mean(values)) if values else math.nan


def print_header() -> None:
    print(f"  {'text':14}{'n alpha':>8}{'n beta':>7}{'alpha':>8}{'beta':>8}{'gamma':>8}{'J':>7}{'z cont':>8}{'z jump':>8}{'z page':>8}")


def print_row(label: str, r: dict[str, float]) -> None:
    print(f"  {label:14}{r['n alpha']:>8}{r['n beta']:>7}{r['alpha']:>8.4f}{r['beta']:>8.4f}{r['gamma']:>8.4f}{r['J']:>7.2f}{r['z cont']:>+8.1f}{r['z jump']:>+8.1f}{r['z page']:>+8.1f}")


def print_examples(name: str, text: word_order.Written) -> None:
    blocks = page_blocks(text, "e")
    pairs = [(r, v) for r, v in folio_pairs(list(blocks)) if "last" in blocks[r] and "first" in blocks[v]]
    lines_of: dict[str, list[list[cu.Units]]] = {}
    for line, page in zip(text.lines, text.pages):
        lines_of.setdefault(page, []).append(line)
    step = sorted(pairs, key=lambda rv: abs(blocks[rv[0]]["last"] - blocks[rv[1]]["first"]))
    print(f"\n  {name}: {len(pairs)} folios")
    for label, chosen in (("breaks", step[::-1][:EXAMPLE_FOLIOS]), ("goes on", step[:EXAMPLE_FOLIOS])):
        print(f"    {label}:")
        for r, v in chosen:
            print(f"      {r} last block {blocks[r]['last']:.2f} -> {v} first block {blocks[v]['first']:.2f}  (pages {page_mean(lines_of[r]):.2f} / {page_mean(lines_of[v]):.2f})")
            print(f"        {r} last line   {ges.shown(lines_of[r][-1])}")
            print(f"        {v} first line  {ges.shown(lines_of[v][0])}")


def page_mean(lines: list[list[cu.Units]]) -> float:
    values = [v for line in lines for w in line if (v := value_of(w, "e")) is not None]
    return float(np.mean(values)) if values else math.nan


def print_discreteness(name: str, text: word_order.Written, rng: random.Random) -> None:
    real = page_means(text)
    null = Counter()
    for _ in range(NULL_DRAWS):
        null.update(binned(page_means(word_order.shuffled_across(text, rng))))
    counts = binned(real)
    print(f"\n  {name}: {len(real)} pages, sd of the page means {np.std(real, ddof=1):.3f} (words dealt across the hand: sd {np.mean([np.std(page_means(word_order.shuffled_across(text, rng)), ddof=1) for _ in range(5)]):.3f})")
    for b in sorted(set(counts) | set(null)):
        print(f"    {b:4.2f}-{b + 0.25:4.2f} {counts[b]:>3} {'#' * counts[b]:<30} dealt {null[b] / NULL_DRAWS:5.1f}")


def page_means(text: word_order.Written) -> list[float]:
    by_page: dict[str, list[float]] = {}
    for line, page in zip(text.lines, text.pages):
        by_page.setdefault(page, []).extend(v for w in line if (v := value_of(w, "e")) is not None)
    return [float(np.mean(v)) for v in by_page.values() if len(v) >= MIN_PAGE_TOKENS]


def binned(values: list[float]) -> Counter:
    return Counter(math.floor(v * 4) / 4 for v in values)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
