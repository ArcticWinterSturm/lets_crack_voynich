"""
Is the number of e at the gallows a setting (held between words for a line or a page, the same word another core) or
part of the page's vocabulary? A setting changes per line or per page and holds between words; content does not.

RemoteFox, TODO.md ("Starší"): "Pokus 28, e as a setting (the number of e as a step; a further turn both ways); the
check came out only at 5 %, he wants a stronger measure". RemoteFox, 6 Oct 2026 (remotefox_teorie.md): the wheel set
on the first letter of the line (I159 line_start_state, weak). Analysis of the wheel, line 313: "what changes between
the steps is the number of e, not the core". page_colour_core_echo (1932c1b1): the page colours the core beyond the
front frame, above all the bare gallows against the gallows with e and the number of e.

Words    only words with a high sign: the core of lamac_ramstav.core_span (as page_colour_core_echo.split_of: from
         the first to the last high unit k t p f with the e runs next to it) holds a high unit; k, t, p, f apart.
Features (per word with a high sign)
         e in core   the number of e units in the core, 4 and more one value. A bench with k t p f is e + X + e in
                     any of its three orders; all three put both e next to the high sign, so the bench always gives
                     2 e to the core, whatever order the MDL reading picked. A bench with s r d (sh) next to the core
                     gives its e to the core only when they touch the e run, and that depends on the order the MDL
                     reading of the type picked (see e in word).
         e in word   the number of e units in the whole word, 6 and more one value: independent of the order inside
                     every bench (each bench 2 e, ch 2, bare h and c 1).
         bare/e      the core without e against with e.
         gallows     the first high unit of the core (k t p f; I96: k/t goes with the place in the line).
         back frame  what stands after the core (comparison: a frame, not the core).
         front frame what stands before the core (reference: it carries the seam, so it must show the adjacency).
Measure  P(the same value) over pairs of words with a high sign: (a) next to each other in a line, (a2) the same line
         two or more words apart, (b) the same page, different lines, (c) the same hand, different pages (exact pair
         counts). Line excess = (a)/(b), at a distance (a2)/(b); page excess = (b)/(c). Added after the test run
         (see the changes of the tool): (b1) neighbouring lines of the page, (bp) the same paragraph in other lines;
         the line against its neighbour line (a2)/(b1), the drift of the page (b1)/(b), the paragraph (bp)/(b).
         Every ratio also over pairs of different words only (P(same feature, another word)).
Nulls    line: the words dealt anew inside their page (NULL_DRAWS draws): the line goes, the page stays; the line
         excess is reported as real / null mean and z. page: the words dealt across the hand (NULL_DRAWS draws).
         Inner: the same with the first and the last word of every line left out (the place in the line).
Checks   Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (as plant W
         of core_vocabulary: the seam start by rule phi 0.5, local errors) on the lines and pages of hand 2; in a
         share of the words with a high sign the e of the core replaced by a number drawn from the hands' pooled
         numbers of e in the core, set (i) per line, (ii) per page, (iii) per word; the e stand after the first high
         unit (the cut gives back exactly the number set). Shares SHARES; the pass rules on the first. Added after
         the test run: (iv) per paragraph (it must give (bp)/(b) and leave (a2)/(b1) at 1); (v) content: the
         number fixed per word type (the word without the e of its core), in every word with a high sign, so that
         the page colour comes only from the page's vocabulary (it must give a page excess over all pairs and none
         over pairs of different words). The random substitution gives e to a rare Latin letter in most texts, so
         the cores of the base have almost no e: the whole variation of the number of e in the checks is planted.
What is merged   nothing; the numbers of e at the top are capped (4 in the core, 6 in the word).
Reading  box.sources under the battery's transcription and alphabet (his readings where he made them, ZL elsewhere,
         by default), box.language.word_order.manuscript_hands (MDL reading per type, first 10 000 tokens a hand).
         Draws: one random stream per unit (a hand, a Latin text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/gallows_e_setting.py [--transcription zl] [--alphabet rs_hook] > gallows_e_setting_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import cipher_units as cu
import core_vocabulary as cv
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from box.control import streams
from box.language import word_order
from analysis.stranka import page_colour_core_echo as pce

COST = "heavy"
SEED = 2610
NULL_DRAWS = 20
CONTROL_DRAWS = 20
SHARES = (0.5, 0.2)
SCOPES = ("line", "page", "word", "paragraph")
CORE_CAP = 4
WORD_CAP = 6
LINE_BAR = 1.2
Z_BAR = 3.0
PAGE_LIFT = 1.1
EXAMPLE_LINES = 3
MIN_EXAMPLE_HIGH = 4
HIGH = pce.HIGH
ROMAN = {"line": "i", "page": "ii", "word": "iii", "paragraph": "iv"}
CONTENT = "(v) content 1.0"
FEATURES = ("e in core", "e in word", "bare/e", "gallows", "back frame", "front frame")
CONTROL_FEATURES = FEATURES[:5]
PERIOD = Path("period")
PREDICTION = """\
Prediction (written before the run; page_colour_core_echo's numbers known, nothing of the pair measure):
  voynich-24   a setting per line does not come out (line excess under 1.2 times the null); the page excess does.
  mine         e in core: line excess / null 0.95 to 1.15 in every hand, at a distance the same; page excess
               (b)/(c) 1.03 to 1.25 with z >= 3 against the hand null in every hand. e in word and bare/e the same
               direction, bare/e weaker. gallows: line excess up to 1.1 (I96, the place in the line), smaller when
               the first and last word go; page excess > 1. back frame: page excess at least the core's in hand 3.
               front frame: line excess above 1 next to each other (the seam), not at a distance.
               Checks pass; (i) at share 0.2 gives a line excess under 1.2 (the bar misses a weak line setting).
Checks (pass rules, fixed before the run; medians over the Latin texts, share 0.5, feature e in core):
  K0 base: line excess / null < 1.2.
  K1 (i) per line: line excess / null >= 1.2 and its z >= 3.
  K2 (ii) per page: line excess / null < 1.2; page excess / base's page excess >= 1.1 and the page z >= 3.
  K3 (iii) per word (negative): line excess / null < 1.2 and page excess / base's < 1.05.
  Done wrong when K3 gives an excess or K1 none.
Verdict rules (fixed before the run, only on passed checks), per hand, feature e in core:
  line setting: line excess / null >= 1.2 with z >= 3; a trace when z >= 3 under 1.2; else none.
  page: page excess z >= 3 against the hand null."""
TOOL_CHANGES = """\
Changes of the tool after looking at the manuscript (one test run, every 8th Latin text):
  1. The test run gave no line excess next to each other in hands 2 and 3 but (a2)/(b) 1.07 to 1.13 times the null
     (z 5 to 7): words of the same line two or more apart are more alike than words of other lines of the page. That
     a line setting would give, but so would a drift of the page (neighbouring lines alike) or a paragraph setting.
     Added: the pairs (b1) of neighbouring lines and (bp) of the same paragraph, the ratios (a2)/(b1), (b1)/(b),
     (bp)/(b) with the same nulls, and the check (iv) per paragraph. The verdict rules of the header stay as fixed
     before; the new ratios are printed beside them as a diagnosis, without a rule fixed before the run.
  2. In hand 1 the neighbours are alike ((a)/(b) 1.12 times the null) but not at a distance, and the examples show
     repeated words ([tee]ol [tee]ol). Added: every ratio also over pairs of different words only (the same feature,
     another word: P = (same feature - same word) / (all - same word)), the page excess too (a setting changes the
     core of another word as well; a vocabulary of repeated types does not).
  3. The base's cores have almost no e (e falls to j, g, x, c in the test texts: 0 e in 91 to 100 % of the cores), so
     nothing in the checks stood for a page vocabulary. Added the check (v) content (see Checks)."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; per hand the line and page excess of e in the core, the checks K0 to K3."""
    found = analyse(setting)
    rows = found["hands"]
    passed = found["passed"]
    numbers = []
    for h in cu.HANDS:
        r = rows[f"hand {h}"]
        numbers += [
            result.Number(f"line x {h}", r["line x"], "", f"přebytek sousedů v řádku / nula, ruka {h}"),
            result.Number(f"line z {h}", r["line z"], "", f"z přebytku sousedů v řádku, ruka {h}"),
            result.Number(f"page {h}", r["page"], "", f"přebytek stránky (b)/(c), ruka {h}"),
            result.Number(f"page z {h}", r["page z"], "", f"z přebytku stránky, ruka {h}"),
        ]
    page = all(rows[f"hand {h}"]["page z"] >= Z_BAR for h in cu.HANDS)
    line = any(rows[f"hand {h}"]["line x"] >= LINE_BAR and rows[f"hand {h}"]["line z"] >= Z_BAR for h in cu.HANDS)
    verdict = result.HOLDS if page and not line else result.PARTLY if page or line else result.NO
    said = lambda key: " / ".join(result.czech(rows[f"hand {h}"][key]) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="gallows_e_setting",
        title="Počet e u šibenice: nastavení řádku, nebo stránky",
        question="Je počet e u šibenice nastavení (drží mezi slovy řádku nebo stránky), nebo slovník stránky?",
        sentence=f"Počet e v jádru: přebytek sousedů v řádku nad nulou ruce 1 / 2 / 3 ×{said('line x')} (z {said('line z')}), přebytek stránky {said('page')} (z {said('page z')}); {'vlastnost stránky, ne řádku' if page and not line else 'řádek nese nastavení' if line else 'stránka nic nenese'}.",
        numbers=tuple(numbers),
        null="slova přeházená uvnitř stránky (řádek) a přes ruku (stránka), 20 losů",
        check=result.Check(passed, "latina s počtem e nastaveným po řádku / stránce / slově musí ukázat svůj rozsah, základ a nastavení po slově nic: " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=verdict if passed else result.CHECK_FAILED,
        facts=(),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky; jen slova s vysokým znakem",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns e in core of every hand (all words) and the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", word_order.SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = word_order.manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    print("\n" + "=" * 110 + f"\nMANUSCRIPT: P(same value) over pairs of words with a high sign; nulls {NULL_DRAWS} draws")
    results = {}
    for inner in (False, True):
        print(f"\n  {'inner words only (first and last word of the line left out)' if inner else 'all words'}")
        for name, text in hands.items():
            text = inner_only(text) if inner else text
            values = feature_values(text, FEATURES)
            results[(inner, name)] = measure(values, text, FEATURES, NULL_DRAWS, streams.rng(SEED, "manuscript", inner, name))
            print_measure(name, results[(inner, name)])
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nEXAMPLES in the wheel alphabet (core in brackets, its number of e after the line)")
    for name, text in hands.items():
        print_examples(name, text, streams.rng(SEED, "examples", name))

    paths = sorted(PERIOD.glob("latin_*.txt"))[::stride]
    pooled_lines = [line for h in hands.values() for line in h.lines]
    pooled = cv.Lines("hands 1-3", pooled_lines, [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = word_order.BookWords.of(pooled, streams.rng(SEED, "book"))
    shape = hands["hand 2"]
    numbers = [count_core_e(w) for line in pooled_lines for w in line if has_high(w)]
    print("\n" + "=" * 110 + f"\nCHECKS: Latin, {len(paths)} texts, shape of hand 2, e in the core set per line / page / word in a share {SHARES} of the words with a high sign")
    print("  the numbers of e set, drawn from the hands' cores: " + "  ".join(f"{k}: {v / len(numbers):.3f}" for k, v in sorted(Counter(numbers).items())))
    rows: dict[str, list[dict]] = {}
    for k, path in enumerate(paths, 1):
        rng = streams.rng(SEED, path.stem)
        base, _, _ = pce.base_text(path, seam, units, book, shape, rng)
        texts = {"0 base": base}
        for share in SHARES:
            for scope in SCOPES:
                texts[f"({ROMAN[scope]}) {scope} {share}"] = set_core_e(base, scope, share, numbers, rng)
        texts[CONTENT] = set_core_e(base, "content", 1.0, numbers, rng)
        base_page = None
        for candidate, text in texts.items():
            m = measure(feature_values(text, CONTROL_FEATURES), text, CONTROL_FEATURES, CONTROL_DRAWS, rng)
            if candidate == "0 base":
                base_page = {f: m[f]["page"] for f in CONTROL_FEATURES}
            for f in CONTROL_FEATURES:
                m[f]["page lift"] = m[f]["page"] / base_page[f] if base_page[f] else math.nan
            rows.setdefault(candidate, []).append(m)
        print(f"  {k}/{len(paths)} {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
    print_controls(rows)
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS AND VERDICT")
    med = lambda c, key, f="e in core": float(np.median([r[f][key] for r in rows[c]]))  # noqa: E731
    top = SHARES[0]
    k0 = med("0 base", "line x") < LINE_BAR
    k1 = med(f"(i) line {top}", "line x") >= LINE_BAR and med(f"(i) line {top}", "line z") >= Z_BAR
    k2 = med(f"(ii) page {top}", "line x") < LINE_BAR and med(f"(ii) page {top}", "page lift") >= PAGE_LIFT and med(f"(ii) page {top}", "page z") >= Z_BAR
    k3 = med(f"(iii) word {top}", "line x") < LINE_BAR and med(f"(iii) word {top}", "page lift") < 1.05
    print(f"  K0 base: line excess / null {med('0 base', 'line x'):.3f}  -> {verdict_word(k0)}")
    print(f"  K1 (i) per line: line excess / null {med(f'(i) line {top}', 'line x'):.3f}, z {med(f'(i) line {top}', 'line z'):+.1f}  -> {verdict_word(k1)}")
    print(f"  K2 (ii) per page: line excess / null {med(f'(ii) page {top}', 'line x'):.3f}; page lift {med(f'(ii) page {top}', 'page lift'):.3f}, page z {med(f'(ii) page {top}', 'page z'):+.1f}  -> {verdict_word(k2)}")
    print(f"  K3 (iii) per word: line excess / null {med(f'(iii) word {top}', 'line x'):.3f}; page lift {med(f'(iii) word {top}', 'page lift'):.3f}  -> {verdict_word(k3)}")
    checks = k0 and k1 and k2 and k3
    texts = lambda c, key: [r["e in core"][key] for r in rows[c]]  # noqa: E731
    bounds = (
        result.bound("K0 line x", texts("0 base", "line x"), f"< {LINE_BAR}", label="K0 základ, přebytek řádku / nula"),
        result.bound("K1 line x", texts(f"(i) line {top}", "line x"), f">= {LINE_BAR}", label="K1 po řádku, přebytek řádku / nula"),
        result.bound("K1 line z", texts(f"(i) line {top}", "line z"), f">= {Z_BAR}", label="K1 po řádku, z řádku", z=True),
        result.bound("K2 line x", texts(f"(ii) page {top}", "line x"), f"< {LINE_BAR}", label="K2 po stránce, přebytek řádku / nula"),
        result.bound("K2 page lift", texts(f"(ii) page {top}", "page lift"), f">= {PAGE_LIFT}", label="K2 po stránce, zdvih stránky"),
        result.bound("K2 page z", texts(f"(ii) page {top}", "page z"), f">= {Z_BAR}", label="K2 po stránce, z stránky", z=True),
        result.bound("K3 line x", texts(f"(iii) word {top}", "line x"), f"< {LINE_BAR}", label="K3 po slově, přebytek řádku / nula"),
        result.bound("K3 page lift", texts(f"(iii) word {top}", "page lift"), "< 1.05", label="K3 po slově, zdvih stránky"),
    )
    for inner in (False, True):
        for name in hands:
            r = results[(inner, name)]["e in core"]
            line = "setting per line" if r["line x"] >= LINE_BAR and r["line z"] >= Z_BAR else "a trace of the line" if r["line z"] >= Z_BAR else "no line setting"
            page = "page excess" if r["page z"] >= Z_BAR else "no page excess"
            print(f"  {'inner ' if inner else ''}{name}: line excess / null {r['line x']:.3f} (z {r['line z']:+.1f}), at a distance {r['dist x']:.3f} (z {r['dist z']:+.1f}); page excess {r['page']:.3f} (z {r['page z']:+.1f})  -> {line}, {page}{'' if checks else '  (checks failed: no verdict)'}")
            print(f"      diagnosis (no rule fixed before the run): line against its neighbour line (a2)/(b1) x{r['near x']:.3f} (z {r['near z']:+.1f}); drift (b1)/(b) x{r['drift x']:.3f} (z {r['drift z']:+.1f}); paragraph (bp)/(b) x{r['para x']:.3f} (z {r['para z']:+.1f})")
            print(f"      different words only: (a)/(b) x{r['line ne x']:.3f} (z {r['line ne z']:+.1f}), (a2)/(b1) x{r['near ne x']:.3f} (z {r['near ne z']:+.1f}), page (b)/(c) {r['page ne']:.3f} (z {r['page ne z']:+.1f})")
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {
        "hands": {name: results[(False, name)]["e in core"] for name in hands},
        "checks": {"K0": k0, "K1": k1, "K2": k2, "K3": k3},
        "passed": checks,
        "bounds": bounds,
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


def has_high(w: cu.Units) -> bool:
    return any(u in HIGH for u in pce.split_of(w, "ramstav")[1])


def count_core_e(w: cu.Units) -> int:
    return pce.split_of(w, "ramstav")[1].count("e")


def feature_of(w: cu.Units, feature: str) -> object:
    front, core, back = pce.split_of(w, "ramstav")
    if feature == "e in core":
        return min(core.count("e"), CORE_CAP)
    if feature == "e in word":
        return min(w.count("e"), WORD_CAP)
    if feature == "bare/e":
        return "e" in core
    if feature == "gallows":
        return next(u for u in core if u in HIGH)
    if feature == "back frame":
        return back
    if feature == "front frame":
        return front
    raise ValueError(f"unknown feature {feature}")


def feature_values(text: word_order.Written, features: tuple[str, ...]) -> list[list[tuple | None]]:
    """Per line, per word: the tuple of feature values and the word itself, None for a word without a high sign."""
    cache: dict[cu.Units, tuple | None] = {}
    out = []
    for line in text.lines:
        row = []
        for w in line:
            if w not in cache:
                cache[w] = (*(feature_of(w, f) for f in features), w) if has_high(w) else None
            row.append(cache[w])
        out.append(row)
    return out


def inner_only(text: word_order.Written) -> word_order.Written:
    return word_order.Written(f"{text.name}, inner", [line[1:-1] for line in text.lines], text.pages, text.paragraphs)


def measure(values: list[list[tuple | None]], text: word_order.Written, features: tuple[str, ...], draws: int, rng: random.Random) -> dict[str, dict[str, float]]:
    """Real pair probabilities and ratios per feature, with the line null (inside the page) and the page null (across the hand)."""
    real = pair_ratios(values, text.pages, text.paragraphs, len(features))
    line_null = [pair_ratios(dealt(values, text.pages, "page", rng), text.pages, text.paragraphs, len(features)) for _ in range(draws)]
    page_null = [pair_ratios(dealt(values, text.pages, "hand", rng), text.pages, text.paragraphs, len(features)) for _ in range(draws)]
    out = {}
    for k, f in enumerate(features):
        r = dict(real[k])
        for key, null in [(f"{k}{ne}", line_null) for ne in ("", " ne") for k in ("line", "dist", "near", "drift", "para")] + [("page", page_null), ("page ne", page_null)]:
            ratio = key
            v = [n[k][ratio] for n in null]
            mean, sd = float(np.mean(v)), float(np.std(v, ddof=1))
            r[f"{key} null"] = mean
            r[f"{key} sd"] = sd
            r[f"{key} x"] = r[ratio] / mean if mean else math.nan
            r[f"{key} z"] = (r[ratio] - mean) / sd if sd else math.nan
        out[f] = r
    return out


def dealt(values: list[list[tuple | None]], pages: list[str], scope: str, rng: random.Random) -> list[list[tuple | None]]:
    """The words dealt anew inside their page or across the hand; line lengths stay."""
    groups: dict[str, list[tuple[int, int]]] = {}
    for i, (row, page) in enumerate(zip(values, pages)):
        groups.setdefault(page if scope == "page" else "", []).extend((i, j) for j in range(len(row)))
    out = [list(row) for row in values]
    for places in groups.values():
        drawn = rng.sample(places, len(places))
        for (i, j), (a, b) in zip(places, drawn):
            out[i][j] = values[a][b]
    return out


def pair_ratios(values: list[list[tuple | None]], pages: list[str], paragraphs: list[str], n_features: int) -> list[dict[str, float]]:
    """
    Per feature: P(same) for (a) neighbours, (a2) the same line at a distance, (b) the same page in other lines,
    (b1) neighbouring lines of a page, (bp) the same paragraph in other lines, (c) other pages; the ratios, and the
    ratios over pairs of different words only (the word is the last element of every value tuple).
    """
    raw = [pair_counts(values, pages, paragraphs, k) for k in range(n_features + 1)]
    word = raw[-1]
    out = []
    for k in range(n_features):
        r = probabilities(raw[k], lambda key, pair: pair)
        ne = probabilities(raw[k], lambda key, pair: [pair[0] - word[key][0], pair[1] - word[key][0]])
        row = {"n": raw[k]["n"], **r, **ratios(r)}
        row.update({f"{key} ne": v for key, v in ratios(ne).items()})
        out.append(row)
    return out


def pair_counts(values: list[list[tuple | None]], pages: list[str], paragraphs: list[str], k: int) -> dict:
    """[same, total] pairs of each class for element k of the value tuples."""
    adjacent = [0, 0]
    line = [0, 0]
    near = [0, 0]
    page_counts: dict[str, Counter] = {}
    paragraph_counts: dict[str, Counter] = {}
    before, before_page = Counter(), None
    for row, page, paragraph in zip(values, pages, paragraphs):
        vals = [v[k] if v is not None else None for v in row]
        for x, y in zip(vals, vals[1:]):
            if x is not None and y is not None:
                adjacent[0] += x == y
                adjacent[1] += 1
        c = Counter(v for v in vals if v is not None)
        add_pairs(line, c)
        if page == before_page:
            near[0] += sum(n * before[v] for v, n in c.items())
            near[1] += sum(c.values()) * sum(before.values())
        before, before_page = c, page
        page_counts.setdefault(page, Counter()).update(c)
        paragraph_counts.setdefault(paragraph, Counter()).update(c)
    paragraph = [0, 0]
    for c in paragraph_counts.values():
        add_pairs(paragraph, c)
    page = [0, 0]
    hand_counts: Counter = Counter()
    for c in page_counts.values():
        add_pairs(page, c)
        hand_counts.update(c)
    hand = [0, 0]
    add_pairs(hand, hand_counts)
    return {
        "n": sum(hand_counts.values()),
        "a": adjacent,
        "a2": [line[0] - adjacent[0], line[1] - adjacent[1]],
        "b": [page[0] - line[0], page[1] - line[1]],
        "b1": near,
        "bp": [paragraph[0] - line[0], paragraph[1] - line[1]],
        "c": [hand[0] - page[0], hand[1] - page[1]],
    }


def probabilities(raw: dict, adjust) -> dict[str, float]:
    return {key: ratio(adjust(key, raw[key])) for key in ("a", "a2", "b", "b1", "bp", "c")}


def ratios(p: dict[str, float]) -> dict[str, float]:
    return {"line": p["a"] / p["b"], "dist": p["a2"] / p["b"], "near": p["a2"] / p["b1"], "drift": p["b1"] / p["b"], "para": p["bp"] / p["b"], "page": p["b"] / p["c"]}


def add_pairs(acc: list[int], counts: Counter) -> None:
    n = sum(counts.values())
    acc[0] += sum(v * (v - 1) // 2 for v in counts.values())
    acc[1] += n * (n - 1) // 2


def ratio(pair: list[int]) -> float:
    return pair[0] / pair[1] if pair[1] else math.nan


def set_core_e(base: word_order.Written, scope: str, share: float, numbers: list[int], rng: random.Random) -> word_order.Written:
    """In share of the words with a high sign the e of the core replaced by a number set per line, page, paragraph, word, or fixed per word type (content)."""
    per_page: dict[str, int] = {}
    per_paragraph: dict[str, int] = {}
    per_type: dict[cu.Units, int] = {}
    lines = []
    for line, page, paragraph in zip(base.lines, base.pages, base.paragraphs):
        value = rng.choice(numbers)
        if page not in per_page:
            per_page[page] = rng.choice(numbers)
        if paragraph not in per_paragraph:
            per_paragraph[paragraph] = rng.choice(numbers)
        out = []
        for w in line:
            if has_high(w) and rng.random() < share:
                if scope == "content":
                    n = per_type.setdefault(without_core_e(w), rng.choice(numbers))
                else:
                    n = {"line": value, "page": per_page[page], "word": rng.choice(numbers), "paragraph": per_paragraph[paragraph]}[scope]
                w = with_core_e(w, n)
            out.append(w)
        lines.append(out)
    return word_order.Written(f"{scope} setting", lines, base.pages, base.paragraphs)


def without_core_e(w: cu.Units) -> cu.Units:
    front, core, back = pce.split_of(w, "ramstav")
    return front + tuple(u for u in core if u != "e") + back


def with_core_e(w: cu.Units, n: int) -> cu.Units:
    front, core, back = pce.split_of(w, "ramstav")
    rest = [u for u in core if u != "e"]
    new = front + (rest[0],) + ("e",) * n + tuple(rest[1:]) + back
    if count_core_e(new) != n:
        raise ValueError(f"set {n} e in {cu.show(w)}, the cut gives {count_core_e(new)} in {cu.show(new)}")
    return new


def print_measure(name: str, rows: dict[str, dict[str, float]]) -> None:
    print(f"  {name}")
    print(f"    {'feature':12}{'n':>6}" + "".join(f"{k:>7}" for k in ("(a)", "(a2)", "(b1)", "(bp)", "(b)", "(c)")) + "   ratio: real / line null (x) and z; page: real, hand null, z")
    for f, r in rows.items():
        cells = "".join(f"{r[k]:>7.3f}" for k in ("a", "a2", "b1", "bp", "b", "c"))
        ratios = "".join(f"  {label} {r[k]:.3f} x{r[k + ' x']:.3f} {r[k + ' z']:+.1f}" for label, k in (("(a)/(b)", "line"), ("(a2)/(b)", "dist"), ("(a2)/(b1)", "near"), ("(b1)/(b)", "drift"), ("(bp)/(b)", "para")))
        print(f"    {f:12}{r['n']:>6}{cells}{ratios}  (b)/(c) {r['page']:.3f} null {r['page null']:.3f} sd {r['page sd']:.3f} z {r['page z']:+.1f}")
        ne = "".join(f"  {label} {r[k + ' ne']:.3f} x{r[k + ' ne x']:.3f} {r[k + ' ne z']:+.1f}" for label, k in (("(a)/(b)", "line"), ("(a2)/(b)", "dist"), ("(a2)/(b1)", "near"), ("(b1)/(b)", "drift"), ("(bp)/(b)", "para")))
        print(f"    {'':12}{'':>6}{'different words only':>42}{ne}  (b)/(c) {r['page ne']:.3f} null {r['page ne null']:.3f} sd {r['page ne sd']:.3f} z {r['page ne z']:+.1f}")


def print_examples(name: str, text: word_order.Written, rng: random.Random) -> None:
    """Lines with at least MIN_EXAMPLE_HIGH words with a high sign: the share whose cores hold one number of e, and examples."""
    on_page: Counter = Counter()
    labelled = []
    for line, page in zip(text.lines, text.pages):
        on_page[page] += 1
        numbers = [min(count_core_e(w), CORE_CAP) for w in line if has_high(w)]
        if len(numbers) >= MIN_EXAMPLE_HIGH:
            labelled.append((f"{page} line {on_page[page]}", line, numbers))
    held = [x for x in labelled if len(set(x[2])) == 1]
    expected = []
    for _ in range(NULL_DRAWS):
        values = dealt([[(min(count_core_e(w), CORE_CAP),) if has_high(w) else None for w in line] for line in text.lines], text.pages, "page", rng)
        rows = [[v[0] for v in row if v is not None] for row in values]
        rows = [r for r in rows if len(r) >= MIN_EXAMPLE_HIGH]
        expected.append(sum(len(set(r)) == 1 for r in rows) / len(rows))
    print(f"\n  {name}: {len(labelled)} lines with >= {MIN_EXAMPLE_HIGH} words with a high sign; one number of e in all their cores: {len(held) / len(labelled):.3f} (words dealt inside the page: {np.mean(expected):.3f} sd {np.std(expected, ddof=1):.3f})")
    spread = sorted(labelled, key=lambda x: (-len(set(x[2])), -len(x[2]), x[0]))
    print("    held:")
    for label, line, numbers in sorted(held, key=lambda x: (-len(x[2]), x[0]))[:EXAMPLE_LINES]:
        print(f"      {label:18} {shown(line)}   e: {' '.join(map(str, numbers))}")
    print("    not held:")
    for label, line, numbers in spread[:EXAMPLE_LINES]:
        print(f"      {label:18} {shown(line)}   e: {' '.join(map(str, numbers))}")


def shown(line: list[cu.Units]) -> str:
    out = []
    for w in line:
        front, core, back = pce.split_of(w, "ramstav")
        out.append(f"{cu.show(front)}[{cu.show(core)}]{cu.show(back)}" if has_high(w) else cu.show(w))
    return " ".join(out)


def print_controls(rows: dict[str, list[dict]]) -> None:
    print("\n  median [min max] over the texts; line x = line excess / its null; page lift = page excess / the base's")
    keys = ("line x", "line z", "dist x", "near x", "drift x", "para x", "page", "page z", "page lift", "line ne x", "page ne")
    for f in CONTROL_FEATURES:
        print(f"\n  {f}")
        print(f"    {'candidate':16}" + "".join(f"{k:>24}" for k in keys))
        for candidate, ms in rows.items():
            print(f"    {candidate:16}" + "".join(f"{word_order.cell([m[f][k] for m in ms]):>24}" for k in keys))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
