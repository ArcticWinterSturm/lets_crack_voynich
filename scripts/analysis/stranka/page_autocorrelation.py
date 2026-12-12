"""
Does the page's number of e at the gallows follow the order of the pages (a drift or sections) or is it free per page?

page_turn_jump (4e0d2a63): the two sides of a leaf are about as alike as a verso and the next recto of another leaf
(beta' about delta' < gamma' in every hand): the likeness goes by the order of the pages. A setting free per page
gives a flat curve of the autocorrelation of the pages' means over their distance in the order; a drift or sections
(an incremented setting or a habit, not told apart without the key) a falling one.

Pages    the pages of a hand in the order of the corpus (folio order; the numbered parts of a foldout, f89r1 f89r2
         ..., at the place and in the order the corpus gives them), only pages with >= MIN_PAGE_TOKENS values.
Features the mean over the page's words with a high sign (core of lamac_ramstav.core_span, as gallows_e_setting):
         e (number of e in the core, capped at 4), bare (share of cores without e), k/t (share of k among cores with
         k or t first).
Measure  r(L) = sum (m_i - mean)(m_i+L - mean) / (n - L) over sum (m_i - mean)^2 / n, for the distances L in LAGS
         (steps in the list of kept pages); n - L pairs at distance L.
Null     the pages' means permuted inside the hand (NULL_DRAWS draws): z(L) = (r(L) - null mean) / null sd, and the
         fall z(1 - 16) = (r(1) - r(16) - null mean of the same) / its null sd.
Checks   Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W:
         seam start by rule phi 0.5, local errors) on the lines and pages of each hand in its order; in a share 0.5
         of the words with a high sign the e of the core set (ii) free per page, drift (page_turn_jump.drifted: a level
         walking along the lines in writing order, step 0.1 a line), (iii) per word.
What is merged   the numbers of e from 4 up.
Reading  box.sources under the battery's transcription and alphabet (his readings where he made them, ZL elsewhere,
         by default), page_turn_jump.whole_hands (MDL reading per type, whole hands). Draws: one random stream per
         unit (a hand and variable, a shape and Latin text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/page_autocorrelation.py [--transcription zl] [--alphabet rs_hook] > page_autocorrelation_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import core_vocabulary as cv
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from box.control import streams
from box.language import word_order
from analysis.stranka import page_turn_jump as ptj
from analysis.stranka import gallows_e_setting as ges
from analysis.stranka import page_colour_core_echo as pce

COST = "heavy"
SEED = 2614
NULL_DRAWS = 20
LAGS = (1, 2, 4, 8, 16)
SHARE = 0.5
MIN_PAGE_TOKENS = ptj.MIN_PAGE_TOKENS
VARIABLES = ("e", "bare", "k/t")
HANDS = ("1", "2", "3")
PERIOD = Path("period")
PREDICTION = """\
Prediction (written before the run; page_turn_jump's numbers known, nothing of this measure):
  voynich-24   falls in every hand.
  mine         e falls in hand 1 (r(1) 0.2 to 0.4); hands 2 and 3 r(1) 0.2 to 0.5 but the rule decides at most one of
               them (few pages); bare as e; k/t weaker. No hand flat.
Power (fixed before the run): the null sd of r(1) is about 1 / sqrt(n - 1): with about 110 / 45 / 31 pages the rule
  sees r(1) above about 0.29 / 0.45 / 0.55 (3 sd); at L = 16 there are about 94 / 29 / 15 pairs. The exact null sd is
  printed per hand and feature; the smallest r(1) the rule sees is 3 times it.
Checks (pass rules, fixed before the run; medians over the Latin texts, variable e, per shape):
  K1 (ii) free per page: |z(1)| < 2 (flat).   K2 drift: z(1) >= 3 and z(1 - 16) >= 2 (falls).
  K3 (iii) per word: |z(1)| < 2.   Done wrong when K1 falls or K2 is flat.
Verdict rules (fixed before the run, only on passed checks of the hand's shape), per hand and feature:
  falls: z(1) >= 3 and z(1 - 16) >= 2 (a drift or sections: an incremented setting or a habit);
  correlated, not falling: z(1) >= 3, z(1 - 16) < 2 (sections longer than 16 pages, or a level of the whole hand);
  flat: |z(1)| < 2 and |z(2)| < 2 (free per page);  else undecided."""
TOOL_CHANGES = """\
Changes of the tool after looking at the manuscript: none."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; r(1), z(1) and the fall of e per hand, the checks per shape."""
    found = analyse(setting)
    rows = found["hands"]
    numbers = []
    for h in HANDS:
        r = rows[f"hand {h}"]
        numbers += [
            result.Number(f"r1 {h}", r["r1"], "", f"autokorelace středů stránek na vzdálenost 1, ruka {h}"),
            result.Number(f"z1 {h}", r["z1"], "", f"z autokorelace na vzdálenost 1, ruka {h}"),
            result.Number(f"zfall {h}", r["zfall"], "", f"z poklesu r(1) − r(16), ruka {h}"),
        ]
    words = {h: verdict(rows[f"hand {h}"]) for h in HANDS}
    follows = {"falls (a drift or sections)", "correlated, not falling within 16 pages"}
    kinds = set(words.values())
    if kinds == {"undecided"}:
        verdict_word_ = result.UNDECIDED
    elif kinds <= follows:
        verdict_word_ = result.HOLDS
    elif kinds == {"flat (free per page)"}:
        verdict_word_ = result.NO
    else:
        verdict_word_ = result.PARTLY
    czech_word = {"falls (a drift or sections)": "klesá (drift nebo oddíly)", "correlated, not falling within 16 pages": "korelovaná, do 16 stránek neklesá", "flat (free per page)": "plochá (volná po stránce)", "undecided": "nerozhodnuto"}
    said = lambda key: " / ".join(result.czech(rows[f"hand {h}"][key]) for h in HANDS)  # noqa: E731
    return result.Result(
        name="page_autocorrelation",
        title="Počet e po stránkách v pořadí knihy",
        question="Jde počet e stránky po pořadí stránek (drift, oddíly), nebo je volný po stránce?",
        sentence=f"Autokorelace středního počtu e stránek na vzdálenost 1 ruce 1 / 2 / 3 {said('r1')} (z {said('z1')}), pokles do 16 stránek z {said('zfall')}: " + "; ".join(f"ruka {h} {czech_word[w]}" for h, w in words.items()) + ".",
        numbers=tuple(numbers),
        null="středy stránek permutované uvnitř ruky (20 losů)",
        check=result.Check(found["passed"], "latina s e volným po stránce plochá, s driftem klesá, po slově plochá (tvar každé ruky): " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=verdict_word_ if found["passed"] else result.CHECK_FAILED,
        facts=(),
        reads="jedno čtení typu slova (MDL), celé ruce; jen slova s vysokým znakem, stránky s ≥ 20 hodnotami",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns the rows of e per hand and the checks per shape."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3 whole\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = ptj.whole_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=("noise",)))
    print(banner)
    print("\n" + "=" * 110 + f"\nMANUSCRIPT: autocorrelation of the pages' means over the distance in the order (pages with >= {MIN_PAGE_TOKENS} values), null {NULL_DRAWS} draws")
    print_header()
    results = {}
    for name, text in hands.items():
        for variable in VARIABLES:
            results[(name, variable)] = measure(text, variable, streams.rng(SEED, name, variable))
            print_row(f"{name}, {variable}", results[(name, variable)])

    paths = sorted(PERIOD.glob("latin_*.txt"))[::stride]
    pooled_lines = [line for h in hands.values() for line in h.lines]
    pooled = cv.Lines("hands 1-3", pooled_lines, [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = word_order.BookWords.of(pooled, streams.rng(SEED, "book"))
    numbers = [ges.count_core_e(w) for line in pooled_lines for w in line if ges.has_high(w)]
    rows: dict[tuple[str, str], list[dict]] = {}
    for shape_name, shape in hands.items():
        for k, path in enumerate(paths, 1):
            rng = streams.rng(SEED, shape_name, path.stem)
            base, _, _ = pce.base_text(path, seam, units, book, shape, rng)
            base = ptj.without_cycle(base)
            texts = {
                "(ii) page": ges.set_core_e(base, "page", SHARE, numbers, rng),
                "drift": ptj.drifted(base, SHARE, float(np.mean(numbers)), ptj.DRIFT_STEP, rng),
                "(iii) word": ges.set_core_e(base, "word", SHARE, numbers, rng),
            }
            for candidate, text in texts.items():
                rows.setdefault((shape_name, candidate), []).append(measure(text, "e", rng))
            print(f"  {shape_name} {k}/{len(paths)} {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
    print("\n" + "=" * 110 + f"\nCHECKS: Latin, {len(paths)} texts per shape, share {SHARE}, variable e; median over the texts")
    print_header()
    for (shape_name, candidate), ms in rows.items():
        print_row(f"{shape_name}, {candidate}", {k: float(np.nanmedian([m[k] for m in ms])) for k in ms[0]})

    print("\n" + "=" * 110 + "\nCHECKS AND VERDICT")
    passed, checks, bounds = {}, {}, []
    for shape_name in hands:
        med = lambda c, key: float(np.nanmedian([m[key] for m in rows[(shape_name, c)]]))  # noqa: E731
        k1 = abs(med("(ii) page", "z1")) < 2
        k2 = med("drift", "z1") >= 3 and med("drift", "zfall") >= 2
        k3 = abs(med("(iii) word", "z1")) < 2
        passed[shape_name] = k1 and k2 and k3
        checks.update({f"K1 {shape_name}": k1, f"K2 {shape_name}": k2, f"K3 {shape_name}": k3})
        texts = lambda c, key: [m[key] for m in rows[(shape_name, c)]]  # noqa: E731
        bounds += [
            result.bound(f"K1 {shape_name}", texts("(ii) page", "z1"), "< 2", label=f"K1 po stránce, |z(1)| (tvar {shape_name})", z=True, absolute=True),
            result.bound(f"K2 z1 {shape_name}", texts("drift", "z1"), ">= 3", label=f"K2 drift, z(1) (tvar {shape_name})", z=True),
            result.bound(f"K2 zfall {shape_name}", texts("drift", "zfall"), ">= 2", label=f"K2 drift, z(1 − 16) (tvar {shape_name})", z=True),
            result.bound(f"K3 {shape_name}", texts("(iii) word", "z1"), "< 2", label=f"K3 po slově, |z(1)| (tvar {shape_name})", z=True, absolute=True),
        ]
        print(f"  shape of {shape_name}: K1 (ii) z(1) {med('(ii) page', 'z1'):+.1f} -> {verdict_word(k1)};  K2 drift z(1) {med('drift', 'z1'):+.1f}, z(1 - 16) {med('drift', 'zfall'):+.1f} -> {verdict_word(k2)};  K3 (iii) z(1) {med('(iii) word', 'z1'):+.1f} -> {verdict_word(k3)}")
    for (name, variable), r in results.items():
        print(f"  {name}, {variable}: {r['pages']} pages, r(1) {r['r1']:+.3f} (z {r['z1']:+.1f}, the rule sees r(1) >= {3 * r['sd1']:.2f}), r(16) {r['r16']:+.3f}, z(1 - 16) {r['zfall']:+.1f}  -> {verdict(r)}{'' if passed[name] else '  (checks failed: no verdict)'}")
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {"hands": {name: results[(name, "e")] for name in hands}, "checks": checks, "passed": all(checks.values()), "bounds": tuple(bounds), "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test)")
    return parser.parse_args()


def verdict_word(ok: bool) -> str:
    return "pass" if ok else "FAIL"


def verdict(r: dict) -> str:
    if r["z1"] >= 3:
        return "falls (a drift or sections)" if r["zfall"] >= 2 else "correlated, not falling within 16 pages"
    if abs(r["z1"]) < 2 and abs(r["z2"]) < 2:
        return "flat (free per page)"
    return "undecided"


def measure(text: word_order.Written, variable: str, rng: random.Random) -> dict[str, float]:
    means_of = ptj.page_values(text, variable)
    m = np.array([means_of[p] for p in dict.fromkeys(text.pages) if p in means_of])
    real = autocorrelation(m)
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = [autocorrelation(nrng.permutation(m)) for _ in range(NULL_DRAWS)]
    out: dict[str, float] = {"pages": len(m)}
    for lag in LAGS:
        v = [n[lag] for n in nulls]
        out[f"r{lag}"] = real[lag]
        out[f"n{lag}"] = max(0, len(m) - lag)
        sd = float(np.std(v, ddof=1))
        out[f"z{lag}"] = (real[lag] - float(np.mean(v))) / sd if sd else math.nan
        if lag == 1:
            out["sd1"] = sd
    fall = [n[1] - n[16] for n in nulls]
    sd = float(np.std(fall, ddof=1))
    out["zfall"] = (real[1] - real[16] - float(np.mean(fall))) / sd if sd else math.nan
    return out


def autocorrelation(m: np.ndarray) -> dict[int, float]:
    d = m - m.mean()
    var = float((d**2).mean())
    return {lag: float((d[:-lag] * d[lag:]).mean()) / var if var and len(m) > lag else math.nan for lag in LAGS}


def print_header() -> None:
    print(f"  {'text':22}{'pages':>6}" + "".join(f"{'r(' + str(lag) + ')':>8}{'z':>6}" for lag in LAGS) + f"{'z(1-16)':>9}{'pairs at 16':>12}")


def print_row(label: str, r: dict[str, float]) -> None:
    print(f"  {label:22}{r['pages']:>6.0f}" + "".join(f"{r['r' + str(lag)]:>+8.3f}{r['z' + str(lag)]:>+6.1f}" for lag in LAGS) + f"{r['zfall']:>+9.1f}{r['n16']:>12.0f}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
