"""
Is the number of e (and of i) in a line of f66r bound to the sign of the column beside that line, the written
setting of the wheel?

Asked by the controller after RemoteFox (26 Oct): "tohle je datapoint, říká ti to, že v nějakých nastaveních leze z
ciphertextu víc e, než je normální. to dává vhled do nastavení a algoritmu." His axiom: the scribe adds nothing; e and
i come from the wheel by the algorithm, the wheel set for the page (I219, I220). On f66r the setting is written: a
sign of the column beside every line. If the number of e follows the setting, lines with the same sign carry the
same excess of e.

Lines    f66r: his reading from paper (the truth for f66r) through box.sources.f66r: the rows of
         paper_rows() that hold text, paired in order with f66r.lines("paper") (32 lines, each with its sign;
         cross-checked against blocks(by="paper")). f49v (descriptive, the second path): his reading
         (the default reading of box.sources), the sign of locus 2k-1 beside the line of locus 2k
         (26 lines). The column of f49v holds signs (the six p o r y e @140 three times); the Arabic 1 to 5 stand
         beside five of them only (docs/pozorovani/cisla.md) and are no column of their own, so the signs are used.
         Words with ? left out.
e count  e_state_mark.parse (e 1, ch 2, a bench 2 around its sign, bare c / h 1, sh 2), capped at 4 (e_state_mark.cap).
Skeleton e_state_mark.parse(...).skeleton: the word without its e material.
i count  the a family as i_state_mark (ai+n, the number of i; key the word with the run of i blanked).
Excess   of a word: its number minus the mean number of its key over every page of the language of the page
         (box.sources.pages(language=...); f66r is B, f49v is A); of a line: the mean over its words (for i over its
         words of the a family; lines without one left out).
Measure  one-way F of the excess of the line between the signs of the column, over the lines whose sign stands
         beside >= 2 lines (f66r: 8 signs, 24 lines). z = (F - null mean) / null sd, p one-sided.
Null     the signs permuted among those lines, PERMUTATIONS draws.
Control  box.control, free flow, on f66r itself: every word's number dealt from its key's numbers over the language
         (nothing of the column left: "0 dealt"), then every sign of the column draws a shift from N(0, k sigma) and
         every word of its lines moves by it (integer: floor + a coin for the fraction, clipped to the key's range),
         then 4 % scribal slips (a word takes another number of its key). sigma = the size of the page effect of
         I219 (I220 for i): the sd of the true page means of the excess per word, sqrt(var of the page means - mean
         sampling variance), in hands 1, 2, 3 against the hand's key means, pages with >= MIN_PAGE_ITEMS; the
         median of the three hands. "plant 1.0" is a column binding as strong as the page effect; 0.5 to 8.0 give
         the strength from which the measure finds it. f49v gets the same plants as rows beside (no check).
What is merged   bench orders, s / r / d inside sh (e_state_mark); beside: r and s merged in the skeleton (rule 6).
         Signs of the column as written on paper (169, 172, 195 and air are signs of their own).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/f66r_column_e.py > f66r_column_e_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import statistics
import numpy as np
from box.language import e_words
from box.language import i_tokens
from box.control import page_value

from box import result
from box import control
from box import sources
from box.sources import f66r
from functools import partial
from dataclasses import dataclass
from collections import Counter
from collections.abc import Callable
from box.score.page_sigma import i_item
from box.score.page_sigma import page_sigma
from box.score.page_sigma import MIN_PAGE_ITEMS

COST = "light"
ALPHABET_AWARE = False
SEED = 2630
PERMUTATIONS = 2000
REPLICATES = 40
STRENGTHS = (0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 8.0)
MIN_LINES = 2
REFERENCE_HANDS = ("1", "2", "3")
FOUND = 0.8
SHOW = ("lines", "signs", "F", "null mean", "sd", "excess", "z", "p", "eta2")
PREDICTION = """\
RemoteFox (the column is the setting of the wheel): the binding is there: holds for e, holds for i.
Mine (the agent's, before the run; seen: the signs and the number of lines beside each, 287 words and 18 words of the
  a family on f66r, nothing of e or i by line or by sign, no sigma): e on f66r under resolution: "plant 1.0" median
  z under 3 (24 lines in 8 signs, a line's mean of ~9 words is noisy against a page effect of a fraction of an e per
  word), found from about 3 x sigma; f66r z under 3 too. i on f66r under resolution (18 words of the family in ~14
  lines). f49v (beside, more lines per sign): e found from about 2 x sigma, its z under 3.
Rules (fixed before the run; one box.control per variable, the verdict on f66r):
  holds z >= 3; K1 "plant 1.0" median z >= 3; K2 "0 dealt" z >= 3 in at most 0.1 of its replicates; power 1.0 x the
  median excess of "plant 1.0".
  A failed check: "under resolution" (not "no"); the strength from which the measure finds the plant = the smallest
  k whose plant has z >= 3 in >= 0.8 of its replicates (descriptive)."""

CHANGES = """\
After the first run (26 Oct, 15:55 UTC; same rule, same seeds): no plant up to 4 x sigma was found in >= 0.8 of its
  replicates (f66r e: 4 x sigma median z 3.1, 0.50 found; K1 failed, f66r z -0.41), so the strengths 6 and 8 x sigma
  were added to say from which strength it finds the column. Nothing else changed; the verdict rule is the same.
30 Oct 2026 (battery, phase 3a): f49v, the language baseline and the hands of sigma from the battery's setting
  (transcription; f66r stays his reading from paper, the truth for f66r; the written EVA form, so the alphabet profile
  does not reach it); every row, its null and every plant from their own stream (box.control streams="row"; before,
  one stream through the rows in their order); the languages in sorted order."""


@dataclass(frozen=True)
class Line:
    sign: str
    locus: str
    items: tuple[tuple[object, int], ...]


@dataclass(frozen=True)
class Variable:
    name: str
    item: Callable[[str], tuple[object, int] | None]


@dataclass(frozen=True)
class Baseline:
    means: dict
    values: dict


def e_item(written: str) -> tuple[object, int]:
    p = e_words.parse(written)
    return p.skeleton, e_words.cap(p.total)


def e_rs_item(written: str) -> tuple[object, int]:
    p = e_words.parse(written)
    return e_words.rs_merged(p), e_words.cap(p.total)


VARIABLES = {"e": Variable("e", e_item), "e rs": Variable("e rs", e_rs_item), "i": Variable("i", i_item)}


def items_of(words, variable: Variable) -> tuple[tuple[object, int], ...]:
    out = []
    for w in words:
        if "?" in w.written:
            continue
        item = variable.item(w.written)
        if item is not None:
            out.append(item)
    return tuple(out)


def f66r_signed_lines() -> list[tuple[str, str, list]]:
    """
    (sign, locus, words) of the 32 lines of text of f66r on paper.

    Raises:
        ValueError: When a line of text has no sign, or the pairing disagrees with blocks(by="paper").
    """
    rows = [row for row in f66r.paper_rows() if row.text]
    lines = f66r.lines("paper")
    out = []
    for row, line in zip(rows, lines, strict=True):
        if not row.sign:
            raise ValueError(f"{line[0].locus}: a line of text without a sign on paper")
        out.append((row.sign, line[0].locus, line))
    in_blocks = [locus for block in f66r.blocks(by="paper") for locus in block.lines]
    if in_blocks != [locus for _, locus, _ in out]:
        raise ValueError("f66r: the lines of paper_rows() and of blocks(by='paper') disagree")
    return out


def f49v_signed_lines(setting: sources.Sources = sources.using()) -> list[tuple[str, str, list]]:
    """
    (sign, locus, words) of f49v: the sign of locus 2k-1 beside the line of locus 2k.

    Raises:
        ValueError: When a line has no sign before it.
    """
    signs = {}
    for line in setting.page("f49v", kind="L").lines():
        if len(line) != 1:
            raise ValueError(f"{line[0].locus}: a sign of the column with {len(line)} words")
        signs[int(line[0].locus.split(".")[1])] = line[0].written
    out = []
    for line in setting.page("f49v").lines():
        number = int(line[0].locus.split(".")[1])
        if number - 1 not in signs:
            raise ValueError(f"{line[0].locus}: no sign of the column before it")
        out.append((signs[number - 1], line[0].locus, line))
    return out


def language_of(name: str, setting: sources.Sources) -> str:
    return next(iter(setting.page(name))).language


def baseline(pages, variable: Variable) -> Baseline:
    values: dict[object, list[int]] = {}
    for page in pages:
        for paragraph in page.paragraphs:
            for line in paragraph:
                for key, value in items_of(line, variable):
                    values.setdefault(key, []).append(value)
    return Baseline({k: statistics.fmean(v) for k, v in values.items()}, values)


def lines_of(signed, variable: Variable) -> list[Line]:
    return [Line(sign, locus, items_of(words, variable)) for sign, locus, words in signed]


def excess(line: Line, base: Baseline) -> float:
    xs = [v - base.means[k] for k, v in line.items if k in base.means]
    return statistics.fmean(xs) if xs else math.nan


def f_of(y: np.ndarray, codes: np.ndarray, k: int) -> float:
    n = len(y)
    counts = np.bincount(codes, minlength=k)
    means = np.bincount(codes, weights=y, minlength=k) / counts
    grand = y.mean()
    between = float((counts * (means - grand) ** 2).sum())
    within = float(((y - means[codes]) ** 2).sum())
    if within == 0 or n == k:
        return math.nan
    return (between / (k - 1)) / (within / (n - k))


def measure(data: tuple[list[Line], Baseline], rng: random.Random, min_lines: int = MIN_LINES) -> dict:
    """One-way F of the line excess between the signs with >= min_lines lines, against the signs permuted among them."""
    lines, base = data
    scored = [(line.sign, excess(line, base)) for line in lines]
    scored = [(s, x) for s, x in scored if not math.isnan(x)]
    count = Counter(s for s, _ in scored)
    kept = [(s, x) for s, x in scored if count[s] >= min_lines]
    signs = sorted({s for s, _ in kept})
    if len(signs) < 2:
        return {"lines": len(kept), "signs": len(signs), **dict.fromkeys(("F", "null mean", "sd", "excess", "z", "p", "eta2"), math.nan)}

    codes = np.array([signs.index(s) for s, _ in kept])
    y = np.array([x for _, x in kept])
    real = f_of(y, codes, len(signs))
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = np.array([f_of(y, nrng.permutation(codes), len(signs)) for _ in range(PERMUTATIONS)])
    mean, sd = float(np.nanmean(nulls)), float(np.nanstd(nulls, ddof=1))
    total = float(((y - y.mean()) ** 2).sum())
    k, n = len(signs), len(y)
    eta2 = real * (k - 1) / (real * (k - 1) + (n - k)) if total else math.nan
    return {
        "lines": n,
        "signs": k,
        "F": real,
        "null mean": mean,
        "sd": sd,
        "excess": real - mean,
        "z": (real - mean) / sd if sd else math.nan,
        "p": float((1 + np.sum(nulls >= real)) / (1 + len(nulls))),
        "eta2": eta2,
    }


def shift(value: int, by: float, low: int, high: int, rng: random.Random) -> int:
    whole = math.floor(by)
    moved = value + whole + (1 if rng.random() < by - whole else 0)
    return min(max(moved, low), high)


def plant(lines: list[Line], base: Baseline, strength: float, sigma: float, rng: random.Random) -> list[Line]:
    """
    Dealt from the language (nothing of the column left), every sign's lines shifted by N(0, strength x sigma),
    then ERRORS scribal slips; a word stays inside the range of its key's numbers.
    """
    signs = sorted({line.sign for line in lines})
    shifts = {s: rng.gauss(0.0, strength * sigma) for s in signs}
    out = []
    for line in lines:
        items = []
        for key, value in line.items:
            options = base.values.get(key, [value])
            value = rng.choice(options)
            value = shift(value, shifts[line.sign], min(options), max(options), rng)
            if rng.random() < page_value.ERRORS:
                value = rng.choice(sorted(set(options)))
            items.append((key, value))
        out.append(Line(line.sign, line.locus, tuple(items)))
    return out


def rule(variable: str) -> control.Rule:
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "plant 1.0", "z >= 3"),
            control.Check("K2", "0 dealt", "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="plant 1.0", share=1.0),
        show=SHOW,
        prediction=f"number of {variable} in the line by the sign of the column\n{PREDICTION}",
        changes=CHANGES,
    )


def describe(name: str, signed, base_e: Baseline, base_i: Baseline) -> None:
    e_lines = {line.locus: line for line in lines_of(signed, VARIABLES["e"])}
    i_lines = {line.locus: line for line in lines_of(signed, VARIABLES["i"])}
    by_sign: dict[str, list[str]] = {}
    for sign, locus, _ in signed:
        by_sign.setdefault(sign, []).append(locus)
    print(f"\n  {name}: {len(signed)} lines, {len(by_sign)} signs, {sum(len(v) >= MIN_LINES for v in by_sign.values())} of them beside >= {MIN_LINES} lines")
    print(f"    {'sign':8}{'lines':>6}{'words':>7}{'mean e':>8}{'e excess':>10}{'a fam.':>8}{'mean i':>8}{'i excess':>10}  loci")
    for sign, loci in sorted(by_sign.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        es = [v for locus in loci for _, v in e_lines[locus].items]
        ex = [x for locus in loci if not math.isnan(x := excess(e_lines[locus], base_e))]
        iv = [v for locus in loci for _, v in i_lines[locus].items]
        ix = [x for locus in loci if not math.isnan(x := excess(i_lines[locus], base_i))]
        mean_i = f"{statistics.fmean(iv):8.2f}" if iv else f"{'-':>8}"
        exc_i = f"{statistics.fmean(ix):+10.2f}" if ix else f"{'-':>10}"
        print(f"    {sign:8}{len(loci):>6}{len(es):>7}{statistics.fmean(es):8.2f}{statistics.fmean(ex):+10.2f}{len(iv):>8}{mean_i}{exc_i}  {' '.join(l.split('.')[1] for l in loci)}")
    print("    e excess / i excess: the mean over the sign's lines of the line's mean excess over the key's mean in the language")


def strength_table(run: control.Control) -> list[str]:
    out = [f"  {'candidate':22}{'replicates':>11}{'median z':>10}{'z >= 3':>9}"]
    found = {}
    for name in dict.fromkeys(r.name for r in run.rows if r.kind == "candidate"):
        zs = [float(r.values["z"]) for r in run.rows if r.kind == "candidate" and r.name == name]
        share = sum(z >= 3 for z in zs) / len(zs)
        out.append(f"  {name:22}{len(zs):>11}{statistics.median(zs):>10.2f}{share:>9.2f}")
        found[name] = share
    for prefix in ("plant", "f49v plant"):
        ks = [k for k in STRENGTHS if found.get(f"{prefix} {k}", 0.0) >= FOUND]
        out.append(f"  {prefix}: found (z >= 3 in >= {FOUND} of the replicates) from {f'{ks[0]} x sigma' if ks else f'none up to {STRENGTHS[-1]} x sigma'}")
    return out


def main() -> None:
    parse_args()
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: F and z of e and i on f66r (the verdict on e), f49v beside, the strength from which the plant is found."""
    runs, verdicts, banner = measure_all(setting)
    numbers = []
    for v, run_v in runs.items():
        for row, label in (("f66r", "f66r"), ("f49v", "f49v (vedle)")):
            numbers += [
                result.Number(f"{v} F {row}", result.row_value(run_v, row, "F"), "", f"F počtu `{v}` mezi znaky sloupce, {label}"),
                result.Number(f"{v} z {row}", result.row_value(run_v, row, "z"), "", f"z, `{v}`, {label}"),
            ]
        numbers.append(result.Number(f"{v} found from", found_from(run_v, "plant"), "× σ", f"zasazený sloupec `{v}` nalezen od síly (NaN = do {STRENGTHS[-1]} × σ ne)"))
    failed = [v for v, verdict in verdicts.items() if verdict.failed]
    plant_z = result.row_value(runs["e"], "plant 1.0", "z")

    def said(v: str, row: str) -> str:
        return result.czech(result.row_value(runs[v], row, "z"))

    found = found_from(runs["e"], "plant")
    return result.Result(
        name="f66r_column_e",
        title="Počet `e` a `i` v řádku f66r podle znaku sloupce",
        question="Váže se počet `e` (a `i`) v řádku f66r ke znaku sloupce vedle řádku, zapsanému nastavení kola?",
        sentence=f"F přebytku `e` v řádku mezi znaky sloupce f66r z {said('e', 'f66r')}, `i` z {said('i', 'f66r')}; na f49v (vedle) `e` z {said('e', 'f49v')}; zasazený sloupec v síle stránkového efektu měřidlo najde " + (f"od {result.czech(found)} × σ." if not math.isnan(found) else f"až nad {result.czech(STRENGTHS[-1])} × σ."),
        numbers=tuple(numbers),
        null=f"znaky sloupce zamíchané mezi řádky ({PERMUTATIONS} losů)",
        check=result.Check(not failed, f"zasazený sloupec v síle stránkového efektu (1 × σ) má vyjít z ≥ 3 (medián z `e` {result.czech(plant_z)}), rozdané hodnoty ne" + (f"; neprošla u {', '.join(failed)}: pod rozlišením." if failed else "; prošla."), (result.Number("e plant 1.0 z", plant_z, "", "z zasazeného sloupce 1 × σ (`e`)"),), bounds=tuple(found for v, registered in runs.items() if v in verdicts for found in result.control_bounds(registered, v))),
        verdict=result.from_control("control failed" if verdicts["e"].failed else verdicts["e"].word),
        reads="f66r jeho čtení z papíru (pravda pro f66r, přepis baterie se ho netýká); f49v, srovnávací jazyk a ruce pro σ z přepisu baterie; zapsané EVA hlavní podoby slova (profil abecedy se neuplatní)",
        banner=banner,
    )


def found_from(run: control.Control, prefix: str) -> float:
    """The smallest strength whose plant has z >= 3 in >= FOUND of its replicates; NaN when none."""
    for k in STRENGTHS:
        zs = [float(r.values["z"]) for r in run.rows if r.kind == "candidate" and r.name == f"{prefix} {k}"]
        if zs and sum(z >= 3 for z in zs) / len(zs) >= FOUND:
            return k
    return math.nan


def measure_all(setting: sources.Sources) -> tuple[dict, dict, str]:
    signed = {"f66r": f66r_signed_lines(), "f49v": f49v_signed_lines(setting)}
    languages = {name: language_of(name, setting) for name in signed}
    pages = {lang: setting.pages(language=lang) for lang in sorted(set(languages.values()))}
    runs = {v: control.Control(f"f66r_column_e {v}", rule(v), measure, SEED + k, None, __file__, alphabet=setting.alphabet, streams="row") for k, v in enumerate(("e", "i"))}
    banner = sources.banner(signed["f66r"][0][2][0], setting.page("f49v"), *pages.values())
    print(runs["e"].header(banner))
    print(f"f66r: his reading from paper through box.sources.f66r (paper_rows + lines('paper')), language {languages['f66r']}; f49v: his reading, language {languages['f49v']}")
    print("\n" + runs["i"].header())

    bases = {(name, v): baseline(pages[languages[name]], VARIABLES[v]) for name in signed for v in VARIABLES}
    print("\n" + "=" * 110 + "\nTHE COLUMNS (descriptive, no null)")
    for name in signed:
        describe(name, signed[name], bases[(name, "e")], bases[(name, "i")])

    print("\n" + "=" * 110 + "\nTHE SIZE OF THE PAGE EFFECT (sigma: sd of the true page means of the excess per word, hands 1 2 3 and beside)")
    hand_tokens = {h: setting.pages(hands=h) for h in (*REFERENCE_HANDS, "5")}
    sigmas = {}
    for v, tokens_of in (("e", lambda t: e_words.tokens_all(e_words.words_of(t))), ("i", i_tokens.tokens_of)):
        per = {h: page_sigma(tokens_of(text), MIN_PAGE_ITEMS[v]) for h, text in hand_tokens.items()}
        sigmas[v] = statistics.median(per[h][0] for h in REFERENCE_HANDS)
        print(f"  {v}: " + "  ".join(f"hand {h} {s:.3f} ({n} pages)" for h, (s, n) in per.items()) + f"  -> sigma {sigmas[v]:.3f} per word (median of hands {', '.join(REFERENCE_HANDS)})")

    for v, run in runs.items():
        for name in signed:
            data = (lines_of(signed[name], VARIABLES[v]), bases[(name, v)])
            if name == "f66r":
                run.manuscript("f66r", data)
            else:
                run.manuscript(name, data, verdict=False)
            run.manuscript(f"{name} all signs", data, measure=partial(measure, min_lines=1), verdict=False)
            if v == "e":
                run.manuscript(f"{name} rs", (lines_of(signed[name], VARIABLES["e rs"]), bases[(name, "e rs")]), verdict=False)
        for name, prefix in (("f66r", ""), ("f49v", "f49v ")):
            lines, base = lines_of(signed[name], VARIABLES[v]), bases[(name, v)]
            for k in range(REPLICATES):
                text = f"{name} #{k}"
                run.candidate(f"{prefix}0 dealt", text, (plant(lines, base, 0.0, sigmas[v], run.stream("plant", v, text, 0.0)), base))
                for strength in STRENGTHS:
                    run.candidate(f"{prefix}plant {strength}", text, (plant(lines, base, strength, sigmas[v], run.stream("plant", v, text, strength)), base))
            print(f"  controls {v} {name} done", file=sys.stderr, flush=True)

    verdicts = {}
    for v, run in runs.items():
        verdict = verdicts[v] = run.verdict()
        print(run.report(verdict))
        print("\nSTRENGTH (descriptive: from which shift the measure finds the column, sigma = the page effect)")
        print("\n".join(strength_table(run)))
        word = "under resolution" if verdict.failed else verdict.word
        print(f"\nDECISION {v}: {word}" + (f" (checks failed: {', '.join(verdict.failed)})" if verdict.failed else ""))
    return runs, verdicts, banner


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    return parser.parse_args()


if __name__ == "__main__":
    main()
