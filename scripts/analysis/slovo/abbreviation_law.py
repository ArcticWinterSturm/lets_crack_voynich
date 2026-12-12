"""
Does frequency buy shortness in the manuscript (the law of abbreviation)? A code book with code words of a fixed
shape gives the common words no shorter spelling; a language and every letter or syllable substitution of it does.
codeword_grammar (7d74e12f): code words assigned by Zipf to the shortest come out short (2.8 to 3.4 units) with an
independent frame; the hands write 4.3 to 4.5 units and choose the front and the back frame together.

Prescribed by the controller after the review of voynich-24: no plant; on the manuscript, Spearman between the log
count of a type and its length in units, per hand 1 / 2 / 3, against Latin in letters and in syllables (every Latin
text of data/period) and italianmed; the null the lengths permuted among the types; beside it the sd of the length
and the share of tokens with a front and a back frame (the cut of lamac_ramstav) by deciles of the type's count.
Added by the agent (stated choices): the first SIZE tokens of every text, texts shorter than SIZE left out; Spearman
over all types (beside it over the types seen twice or more); deciles of TOKENS (the tokens ordered by the count of
their type, commonest first, cut into ten equal parts), not of types (nine tenths of the types are hapaxes or seen
twice); the coefficient of variation (sd / mean) beside the sd, since letters, syllables and units differ in scale.

Reading  manuscript: one loader, cipher_units_slots.manuscript_docs on box.sources under the battery's
         transcription and alphabet (his readings of the scan where he made them, ZL elsewhere, by default),
         paragraph text, the units of the main spelling of every word, a word type takes the reading
         the MDL inventory of cipher_units codes cheapest (as in core_vocabulary, word_order_operations and
         low_entropy_substitution); hands 1, 2, 3, first SIZE tokens each; beside them rs_hook=True (bare r and s
         both readings; Spearman and length only).
Length   manuscript: units of the MDL reading; Latin and italianmed: letters (NFKD, lower case) and orthographic
         syllables (core_vocabulary.syllabify).
Frame    lamac_ramstav's cut on the canon readings of the word (Reading(): the core from the first to the last tall
         sign or bench with the runs of e next to it; a word with neither: its first run of e; no e either: the
         core empty and the whole word its front); front frame = units before the core, back frame = units after
         it; "full" = both not empty.
Measures per text: rho = Spearman(log count of the type, length of the type) over the types; rho2 the same over the
         types seen twice or more; the null: the lengths permuted among the types (NULL_DRAWS draws), z = (rho -
         mean) / sd; mean, sd and sd / mean of the token length; per token decile: the median count of the types,
         mean and sd of the length, and (manuscript) the shares of tokens with a front, a back and a full frame.
What is merged  nothing.
Checks   POS  every Latin text in letters has rho below its null (z < -3): the measure sees a law of abbreviation.
         NEG  the null's mean rho is within 0.01 of 0 on every text: a length independent of the count gives 0.

Option   --a-glyphs (a check of robustness asked by the review of voynich-24 after the first run): the length of a
         manuscript word counts a unit of the a family by its glyphs, as EVA writes it (aiin = a i i n, daiin 5,
         ar 2); every other unit counts one. In the canon the a family is one unit, and 5 of the 10 commonest words
         are short by it: rho staying near -0.25 says the law is the text's, falling towards 0 says half of it is
         the canon's. Latin and italianmed are the same either way.

Draws    one random stream per unit (a hand, a period text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/abbreviation_law.py [--transcription zl] [--alphabet rs_hook] > abbreviation_law_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/abbreviation_law.py --a-glyphs > abbreviation_law_a_glyphs_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py), units as the canon counts them.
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
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from scipy.stats import spearmanr
from box.control import streams
from box.language import reading_units

COST = "light"
SEED = 29
SIZE = 10000
NULL_DRAWS = 200
DECILES = 10
SHOWN = 10
PERIOD = Path("period")
GROUPS = {"latin": "latin_", "italianmed": "italianmed_"}
PREDICTION = """\
Prediction of voynich-24 (written before the run, as given by the controller): Latin clearly negative (rho -0.3 to
  -0.5); the hands near 0 or weakly negative; the sd of the length narrower; the full frame alike in every decile ->
  "frequency buys no shortness in the manuscript" (the signature of a code with a fixed shape). The opposite result
  speaks against the code model.
Prediction of the agent (written before the run; known beforehand: the hands' commonest words in units are short -
  daiin = d aiin 2 units, aiin 1, ol 2, or 2, ar 1, s 1, y 1 - beside longer ones eeedy 5, qokeey 6, qokeedy 7):
  Latin letters rho -0.25 to -0.45 (all types; hapaxes tie), syllables -0.2 to -0.4; italianmed alike.
  hands rho -0.15 to -0.35, clearly below the null (z < -10): the manuscript does show a law of abbreviation,
  weaker than Latin or as strong; against voynich-24.
  sd / mean of the length: hands 0.35 to 0.45, Latin letters 0.5 to 0.6 (narrower in the hands).
  full frame: rises from the commonest decile (0.2 to 0.4) to the rarest (0.5 to 0.7); not alike.
Checks (pass rules, fixed before the run): POS and NEG in the docstring."""
TOOL_CHANGES = "Changes of the tool after a look at the manuscript: none."

Token = tuple[object, int]


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run in units; per hand rho, z and sd / mean of the length, Latin's band, POS and NEG."""
    found = analyse(setting)
    rows, latin = found["hands"], found["latin"]
    numbers = []
    for h in cu.HANDS:
        r = rows[f"hand {h}"]
        numbers += [
            result.Number(f"rho {h}", r["rho"], "", f"Spearman log četnosti typu × délka, ruka {h}"),
            result.Number(f"z {h}", r["z"], "", f"z proti délkám permutovaným mezi typy, ruka {h}"),
            result.Number(f"cv {h}", r["cv"], "", f"sd / průměr délky tokenu, ruka {h}"),
        ]
    numbers += [result.Number("latin rho", float(np.median([r["rho"] for r in latin])), "", "latina v písmenech, medián rho"), result.Number("latin cv", float(np.median([r["cv"] for r in latin])), "", "latina v písmenech, medián sd / průměr délky")]
    said = lambda key: " / ".join(result.czech(rows[f"hand {h}"][key]) for h in cu.HANDS)  # noqa: E731
    law = all(rows[f"hand {h}"]["z"] < -3 for h in cu.HANDS)
    return result.Result(
        name="abbreviation_law",
        title="Zákon zkratky",
        question="Kupuje četnost slova krátkost (zákon zkratky), jako v jazyce, nebo ne, jako u kódu s pevným tvarem slov?",
        sentence=f"Spearman log četnosti typu × délka v jednotkách ruce 1 / 2 / 3 {said('rho')} (z {said('z')}), latina v písmenech {band([r['rho'] for r in latin])}; sd / průměr délky ruce {said('cv')}, latina {band([r['cv'] for r in latin])}.",
        numbers=tuple(numbers),
        null="délky permutované mezi typy (200 losů)",
        check=result.Check(found["passed"], f"POS: každý latinský text v písmenech pod nulou (nejvyšší z {result.czech(found['pos'])}); NEG: průměr nuly do 0,01 od nuly (nejvíc {result.czech(found['neg'])})" + (": prošla." if found["passed"] else ": neprošla."), bounds=found["bounds"]),
        verdict=(result.HOLDS if law else result.NO) if found["passed"] else result.CHECK_FAILED,
        facts=("I207",),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky, délka v jednotkách kanonu; vedle háček r/s",
        banner=found["banner"],
    )


def band(values: list[float]) -> str:
    """Median and range in the words of the documents: −0,277 (−0,366 až −0,175)."""
    return f"{result.czech(float(np.median(values)))} ({result.czech(min(values))} až {result.czech(max(values))})"


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.a_glyphs)


def analyse(setting: sources.Sources, a_glyphs: bool = False) -> dict:
    """The whole run as the printout shows it; returns the hands' rows, the Latin rows in letters, POS and NEG."""
    started = time.time()
    size = glyph_length if a_glyphs else len
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)

    print("\n" + "=" * 110 + "\nMANUSCRIPT")
    hands = manuscript(setting)
    rows = {name: measure([(units, size(units)) for units, _ in tokens], streams.rng(SEED, name)) for name, tokens in hands.items()}
    for name, tokens in manuscript(setting.hooked()).items():
        rows[f"{name}, rs_hook"] = measure([(units, size(units)) for units, _ in tokens], streams.rng(SEED, name, "rs_hook"))
    print_rows(rows)
    for name, tokens in hands.items():
        print_deciles(name, [(units, size(units)) for units, _ in tokens], frames=[frame for _, frame in tokens])
    print(f"  [{time.time() - started:.0f} s]")

    results: dict[str, dict[str, list[dict[str, float]]]] = {}
    commonest: dict[str, list[tuple[str, int, int, int]]] = {}
    for group, prefix in GROUPS.items():
        paths = sorted(PERIOD.glob(f"{prefix}*.txt"))
        results[group] = {"letters": [], "syllables": []}
        print("\n" + "=" * 110 + f"\n{group.upper()}: {len(paths)} texts")
        for path in paths:
            rng = streams.rng(SEED, path.stem)
            words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)][:SIZE]
            if len(words) < SIZE:
                print(f"  {path.stem}: {len(words)} words, left out (under {SIZE})")
                continue

            syllables = {w: len(cv.syllabify(w)) for w in set(words)}
            letters = measure([(w, len(w)) for w in words], rng)
            sylls = measure([(w, syllables[w]) for w in words], rng)
            results[group]["letters"].append(letters)
            results[group]["syllables"].append(sylls)
            print(f"  {path.stem:58} letters rho {letters['rho']:+.3f} (z {letters['z']:+.1f})  syllables rho {sylls['rho']:+.3f} (z {sylls['z']:+.1f})")
            if group == "latin" and path == paths[0]:
                commonest[path.stem] = [(w, c, len(w), syllables[w]) for w, c in Counter(words).most_common(SHOWN)]
                print_deciles(f"{path.stem}, letters", [(w, len(w)) for w in words])
            print(f"  {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
        for unit, values in results[group].items():
            print(f"\n  {group}, {unit}: median [min max] over {len(values)} texts")
            print_summary(values)

    print("\n" + "=" * 110 + "\nCHECKS")
    latin = results["latin"]["letters"]
    worst = max(r["z"] for r in latin)
    print(f"  POS  highest z of the Latin texts in letters {worst:+.1f} (needs < -3 on every text)  -> {'pass' if worst < -3 else 'FAIL'}")
    every = [r for g in results.values() for v in g.values() for r in v] + list(rows.values())
    drift = max(abs(r["null mean"]) for r in every)
    print(f"  NEG  largest |mean rho of the null| over every text {drift:.4f} (needs <= 0.01)  -> {'pass' if drift <= 0.01 else 'FAIL'}")

    print("\n" + "=" * 110 + "\nSUMMARY: rho (all types) and sd / mean of the token length")
    for name in [f"hand {h}" for h in cu.HANDS]:
        r = rows[name]
        print(f"  {name:28} rho {r['rho']:+.3f} (z {r['z']:+.1f})  rho2 {r['rho2']:+.3f}  sd/mean {r['cv']:.3f}")
    for group, units in results.items():
        for unit, values in units.items():
            print(f"  {group + ', ' + unit:28} rho {cell([r['rho'] for r in values])}  rho2 {cell([r['rho2'] for r in values])}  sd/mean {cell([r['cv'] for r in values])}")

    print("\n" + "=" * 110 + f"\nEXAMPLES: the {SHOWN} commonest words with their length")
    pooled = Counter(units for tokens in hands.values() for units, _ in tokens)
    frame_of = {units: frame for tokens in hands.values() for units, frame in tokens}
    print("  hands 1-3 (units; frame front+back, '+' = not empty):")
    print("    " + "  ".join(f"{cu.show(w)} {c}x {size(w)}{'g' if a_glyphs else 'u'} [{'+' if frame_of[w][0] else '-'}{'+' if frame_of[w][1] else '-'}]" for w, c in pooled.most_common(SHOWN)))
    for stem, words in commonest.items():
        print(f"  {stem} (letters / syllables):")
        print("    " + "  ".join(f"{w} {c}x {n}l {s}s" for w, c, n, s in words))
    print(f"\n[done in {time.time() - started:.0f} s]")
    bounds = (
        result.bound("POS", [r["z"] for r in latin], "< -3", label="nejvyšší z latinského textu v písmenech", summary="every", z=True),
        result.bound("NEG", [abs(r["null mean"]) for r in every], "<= 0.01", label="největší |průměr rho nuly| přes texty", summary="every"),
    )
    return {"hands": rows, "latin": latin, "pos": worst, "neg": drift, "passed": worst < -3 and drift <= 0.01, "bounds": bounds, "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--a-glyphs", action="store_true", help="count a unit of the a family by its glyphs (aiin = 4)")
    return parser.parse_args()


def glyph_length(units: tuple[str, ...]) -> int:
    """The length with every unit of the a family (ar, aiin, ...) counted by its glyphs, the other units one each."""
    return sum(len(u) if u.startswith("a") else 1 for u in units)


def manuscript(setting: sources.Sources) -> dict[str, list[tuple[tuple[str, ...], tuple[bool, bool]]]]:
    """Per hand the first SIZE tokens: the MDL reading in units and (front frame, back frame) not empty."""
    docs = cus.manuscript_docs(setting)
    out = {}
    for hand in cu.HANDS:
        doc = docs[f"hand {hand}"]
        cut = cu.segment(cu.Text(doc.name, doc.lines))
        tokens = [(cut.best[key][0], frame(key)) for line in doc.lines for key in line]
        out[doc.name] = tokens[:SIZE]
    return out


def frame(key: tuple) -> tuple[bool, bool]:
    """lamac_ramstav's cut (Reading()) on a word's canon readings: is the front frame, is the back frame not empty."""
    reading = reading_units.Reading()
    span = reading_units.core_span([reading_units.unit_kind(u) for u in key], reading.core, reading.sh_core, reading.no_high)
    if span is None:
        return True, False

    lo, hi = span
    return lo > 0, hi < len(key)


def measure(tokens: list[Token], rng: random.Random) -> dict[str, float]:
    counts = Counter(t for t, _ in tokens)
    length = {t: n for t, n in tokens}
    types = list(counts)
    logs = np.log([counts[t] for t in types])
    lengths = np.array([length[t] for t in types], dtype=float)
    rho = spearmanr(logs, lengths).statistic
    twice = np.array([counts[t] >= 2 for t in types])
    rho2 = spearmanr(logs[twice], lengths[twice]).statistic
    nrng = np.random.default_rng(rng.randrange(2**32))
    null = np.array([spearmanr(logs, nrng.permutation(lengths)).statistic for _ in range(NULL_DRAWS)])
    token_lengths = np.array([n for _, n in tokens], dtype=float)
    return {
        "rho": float(rho),
        "z": float((rho - null.mean()) / null.std()),
        "null mean": float(null.mean()),
        "rho2": float(rho2),
        "types": float(len(types)),
        "mean": float(token_lengths.mean()),
        "sd": float(token_lengths.std()),
        "cv": float(token_lengths.std() / token_lengths.mean()),
    }


def deciles(tokens: list[Token]) -> list[list[int]]:
    """Token indices ordered by the count of their type (commonest first, ties by first sight), cut into DECILES parts."""
    counts = Counter(t for t, _ in tokens)
    first = {}
    for i, (t, _) in enumerate(tokens):
        first.setdefault(t, i)
    order = sorted(range(len(tokens)), key=lambda i: (-counts[tokens[i][0]], first[tokens[i][0]]))
    size = math.ceil(len(order) / DECILES)
    return [order[k : k + size] for k in range(0, len(order), size)]


def print_deciles(name: str, tokens: list[Token], frames: list[tuple[bool, bool]] | None = None) -> None:
    counts = Counter(t for t, _ in tokens)
    print(f"\n  {name}: token deciles by the count of the type (1 = commonest)")
    head = f"    {'decile':>6}{'types':>7}{'median count':>14}{'length':>8}{'sd':>7}"
    print(head + (f"{'front':>8}{'back':>7}{'full':>7}" if frames else ""))
    for k, part in enumerate(deciles(tokens), 1):
        lengths = np.array([tokens[i][1] for i in part], dtype=float)
        line = f"    {k:>6}{len({tokens[i][0] for i in part}):>7}{np.median([counts[tokens[i][0]] for i in part]):>14.0f}{lengths.mean():>8.2f}{lengths.std():>7.2f}"
        if frames:
            front = np.mean([frames[i][0] for i in part])
            back = np.mean([frames[i][1] for i in part])
            full = np.mean([frames[i][0] and frames[i][1] for i in part])
            line += f"{front:>8.3f}{back:>7.3f}{full:>7.3f}"
        print(line)


def print_rows(rows: dict[str, dict[str, float]]) -> None:
    keys = ("rho", "z", "null mean", "rho2", "types", "mean", "sd", "cv")
    print(f"  {'text':28}" + "".join(f"{k:>11}" for k in keys))
    for name, values in rows.items():
        print(f"  {name:28}" + "".join(f"{values[k]:>11.3f}" for k in keys))


def print_summary(values: list[dict[str, float]]) -> None:
    keys = ("rho", "z", "null mean", "rho2", "types", "mean", "sd", "cv")
    print("    " + "".join(f"{k:>24}" for k in keys))
    print("    " + "".join(f"{cell([v[k] for v in values]):>24}" for k in keys))


def cell(xs: list[float]) -> str:
    return f"{np.median(xs):+.3f} [{min(xs):+.3f} {max(xs):+.3f}]"


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
