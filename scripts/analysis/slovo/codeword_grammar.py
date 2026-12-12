"""
Can a coding of Latin built from a grammar that does NOT come out of the manuscript write text with the build of
the manuscript? The words of the manuscript carry about 10 bits as types (I119, as Latin) but are spelled almost
without rest by a positional grammar (spelling / H type 1.22 to 1.25, the ceiling of words drawn from the unit
bigram; about 0.4 bits over H type a transition), and no letter-by-letter substitution gives that (1.2 to 1.8 bits a
transition, low_entropy_substitution). Two candidates, one run, the whole profile, a pass rule fixed before the run.

RemoteFox (remotefox_analyza_kola.md, lines 305 to 345): frames round a core; the front frame goes along the row
(`o`, `l`, `d`, `r` = the first four places of the row of seventeen), the core is a tall sign and a run of `e`,
between the steps the number of `e` changes (3 3 2 2 1 0), the back frame ends `d l r m`; twins `okeey lkeey`;
the row is a store of frames. Prescribed by the controller: (i) a code word: a Latin type -> a code word of a
positional grammar; grammar A the frames of the wheel as he reads them (front `o l d r` + empty, core a tall sign
`k t p f` + 0 to 4 `e`, back `d l r m` / `y` / `dy` / `aiin` + empty), grammar B a random positional grammar of the
same size (an axis and the null); assignment by Zipf; the size of the vocabulary as an axis (all types / lemmata /
the top 2 000 + the rest onto the nearest); the words shuffled in the line (step 2: free). (ii) a syllable -> a
structured unit: onset -> a sign, vowel -> a number of `e`, coda -> a closing sign, lossless, mapped from the
alphabet of the wheel. The seam as a start written in front by rule (plant W) with PHI 0.25. Added by the agent
(axes or stated choices, not his): a second core (front + core + core + back) so that every type of a Latin text
gets a code word of its own; the tie order of the code words of one length (a fixed random order per text); the
nearest top type (the longest common prefix of letters, ties to the commoner); the axis point top 800 (the size of
the grammar with one core); B's options (the lengths of A's options, units drawn uniformly from the wheel
alphabet, a new B for every text); the seam axis "own" (the start drawn from the grammar's own front options, no
part of the manuscript); the miswritten unit of the errors drawn from the wheel alphabet; the whole mapping of (ii)
below. Lemmata: left out (no Latin lemmatiser in the repository; the nearest-prefix mapping of top 2 000 / 800 is
the cheap stand-in for "the rest onto the nearest").

Grammar A (exactly)  FRONT  -  o  l  d  r                       (5)
                     CORE   (k | t | p | f) + e x (0..4)       (20)
                     BACK   -  d  l  r  m  y  dy  aiin           (8)
                     a code word = FRONT + CORE + BACK (800) or FRONT + CORE + CORE + BACK (16 000); the strings
                     are unique (the front is what stands before the first tall sign).
Grammar B            the same slots with the same option lengths (front 0 1 1 1 1, core 1..5 four times each,
                     back 0 1 1 1 1 1 2 1), every option a string of units drawn uniformly from the wheel alphabet
                     (options distinct inside a slot; code words that coincide as strings kept once).
Wheel alphabet       the units of the items of rings 1 to 4 of f57v (box.sources.wheel.rings, canon units), numbered
                     signs left out: e o d s y k r l t v ar al f aiin x m p am a aiir q (21).
Zipf (the rule)      the types of the first SIZE words of the text ranked by count (ties: first seen first); the
                     code words sorted by length in units, ties in a fixed random order drawn per text; the k-th
                     type gets the k-th code word. top N: only the N commonest types get code words; every other
                     type takes the code word of the top type sharing its longest prefix of letters (ties: the
                     commoner; no shared letter: the commonest type).
(ii) syllable        core_vocabulary.syllabify; a syllable = onset (the letters before the first vowel; u after
                     q / g and an initial i / j before a vowel are consonants) + nucleus (the run of vowels after it)
                     + coda (the rest). Each part ranked by count over the text. Onset of rank r ->
                     x * (r div 8) + ONSET[r mod 8], ONSET = o k t p f s v q (the empty onset is ranked too);
                     nucleus of rank r -> e * r; a coda of rank r (empty coda = nothing) -> a * (r div 7) +
                     CODA[r mod 7], CODA = y m d l r aiin ar. Onset, nucleus and coda signs are disjoint, so the
                     units parse back into the syllables: lossless.
Writing              the first SIZE words of the text laid on the lines, paragraphs and pages of hand 2
                     (word_order_operations.lay_out), the plain words permuted inside each line
                     (word_order_operations.reorder "line"), then written in that order: the code word, a start in
                     front in a share PHI of the words, fixed per last unit of the word before (the rule of plant W
                     of core_vocabulary), local scribal errors in ERRORS of the words (one unit miswritten, one left
                     out, the start drawn wrong; never a slipped state). Seam "table": the start drawn from the
                     manuscript's seam table P(start | last unit) (hands 1 to 3, the plant's last units take the
                     book's rows by rank; the only part of the manuscript in the plant, and the same as every earlier
                     plant W); seam "own": the start one of the grammar's own non-empty front options (A and (ii):
                     o l d r; B: B's).
Reading  manuscript: one loader, box.sources under the battery's transcription and alphabet (his readings of the
         scan where he made them, ZL elsewhere, by default), the units of the main spelling of every word, a word
         type takes the reading the MDL
         inventory of cipher_units codes cheapest; hands 1, 2, 3, first SIZE tokens each (word_order_operations.
         manuscript_hands); beside them rs_hook=True (bare r and s both readings).
Measures (the same code on hands and plants; the first SIZE tokens as written)
         H inside   H(next unit | unit) inside the word, start and end marked (core_vocabulary.measure);
         length     mean units a word;  types M1  types after core_vocabulary's merge M1 of the starts the seam
                    chooses (core_vocabulary.derive on the same text);
         H type     bits of the word type, every fifth token held out, Witten-Bell (information_budget.stream_bits,
                    as I119);  ratio  spelling / H type with spelling = (length + 1) x H inside;
         bits/tr    bits over H type a transition = (spelling - H type) / (length + 1);
         s-e, c-e   cipher_units_slots' excess MI of the units2 slots start-end and core-end
                    (word_order_operations.slot_links);
         seam       I(last unit before; first unit) in the line minus the words shuffled in their lines;
         colour     word_order_operations.page_colour (R squared of the page over the mean count per inner word of
                    the text's 3 commonest units, minus the page labels permuted);
         F1         word_order_operations.f1_gain after the shuffle in the line (beside it, as information, F1 of
                    the same plant written without the shuffle).
What is merged  only in types M1 (the starts the seam chooses).
Null     grammar B (the same code-word machine with the wheel's geometry taken out); the hands are not compared with
         a null, only with the candidates.
Checks   N0 (letter -> unit, low_entropy_substitution) through this writer and these measures must NOT fit; the
         words drawn from the hands' unit bigram (low_entropy_substitution.bigram_words, the check of the ratio)
         must give bits/tr inside the hands' range widened by NEAR (0.1). The letter codes N0, P+, K1 to K5 of
         low_entropy_substitution (imported, its encoders and unit classes) go through this writer (seam table,
         PHI 0.25, the manuscript's units for the errors, as there) into the same table.
Fit      a measure fits when the range of the texts (min to max) overlaps the range of hands 1 to 3; a candidate
         fits only when every column of COLUMNS fits at one point of the grid (Latin, 25 texts); italianmed beside.

Draws    one random stream per unit (a hand, a period text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/codeword_grammar.py [--transcription zl] [--alphabet rs_hook] > codeword_grammar_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import canon_alphabet
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from itertools import product
from collections import Counter
from dataclasses import dataclass
from box.control import streams
from box.language import word_order
from box.language import stream_bits
from collections.abc import Callable
from analysis.slovo import low_entropy_substitution as les

COST = "heavy"
SEED = 28
SIZE = 10000
DRAWS = 20
PHI = 0.25
ERRORS = cv.ERRORS
NEAR = 0.1
PERIOD = Path("period")
GROUPS = {"latin": "latin_", "italianmed": "italianmed_"}
FRONT_A = ((), ("o",), ("l",), ("d",), ("r",))
SIGNS_A = ("k", "t", "p", "f")
E_RUN = 5
BACK_A = ((), ("d",), ("l",), ("r",), ("m",), ("y",), ("d", "y"), ("aiin",))
ONSET = ("o", "k", "t", "p", "f", "s", "v", "q")
ONSET_ESCAPE = "x"
CODA = ("y", "m", "d", "l", "r", "aiin", "ar")
CODA_ESCAPE = "a"
VOWELS = frozenset("aeiouyæœ")
VOCABULARIES = {"all": None, "top 2000": 2000, "top 800": 800}
SEAMS = ("table", "own")
REFERENCES = les.CANDIDATES
COLUMNS = ("H inside", "length", "types M1", "H type", "ratio", "bits/tr", "s-e", "c-e", "seam", "colour", "F1")
INFO = ("types M0", "spelling", "F1 plain")
MEASURES = COLUMNS + INFO
SAMPLE = 10
PREDICTION = """\
Pass rule (fixed before the run): a candidate fits only when, at one point of the grid below, the range of its 25
  Latin texts overlaps the range of hands 1 to 3 in EVERY column of COLUMNS (H inside, length, types M1, H type,
  ratio, bits/tr, s-e, c-e, seam, colour, F1 after the shuffle in the line); a partial hit does not count; nothing
  is added after a look. italianmed is printed beside, not in the verdict.
Grid of the axes (declared before the run; 14 points)
  (i)  grammar {A wheel frames, B random} x vocabulary {all types, top 2000 + rest nearest, top 800 + rest nearest}
       x seam start {table (plant W, manuscript seam table), own (the grammar's front options)}      12 points
  (ii) syllable -> structured unit x seam start {table, own}                                           2 points
  fixed on every point: PHI 0.25, errors 0.04, the shuffle in the line, Zipf by length. Lemmata left out.
Prediction of voynich-24 (as given by the controller): (ii) gives types as Latin (3 000 to 4 000) and H type 11 to
  12.5 -> fails on the types; (i) reaches types and H type by construction, s-e / c-e, the seam and bits/tr decide;
  the grammar of the wheel's frames gives s-e below the hands (the frame independent of the core), unless the core
  is chosen by the frame - that would be a result about how to build code words.
Prediction of the agent (written before the run; the hands' numbers known from earlier runs, no candidate run):
  hands        H inside 2.06 to 2.22, length 4.3 to 4.5, types M1 1 680 to 2 300, H type 9.05 to 9.96, ratio 1.22 to
               1.25, bits/tr about 0.40, s-e 0.18 to 0.23, c-e 0.22 to 0.23, seam 0.11 to 0.24, colour 0.13 to 0.19,
               F1 about 0.
  colour       no candidate has anything that works by the page; Latin under every code earlier <= 0.05 -> colour
               fails on every point of the grid, so by the rule no candidate fits; the verdict is then which
               columns BESIDE colour a candidate reaches.
  (i) A all    types M1 3 500 to 5 500 (hi), H type 10.1 to 12.5 (hi, lossless); length 3.5 to 5; H inside 1.6 to
               2.1; ratio 1.0 to 1.2; bits/tr 0.1 to 0.4 (a product grammar is what the unit bigram models); s-e
               0.05 to 0.15 (lo), c-e 0.05 to 0.2 (lo); seam 0.05 to 0.2; F1 0.
  (i) A top 2000 / 800   types M1 and H type fall into or below the hands (top 800: below), the rest as A all.
  (i) B        H inside 2.6 to 3.3 (hi), bits/tr 0.5 to 1.0 (random option strings the bigram cannot model), types and
               H type as A; B differs from A in H inside and bits/tr -> the wheel's geometry (tall sign + run of e)
               carries the low H inside.
  (ii)         length 7 to 9 (hi: a lossless vowel as a run of e costs 1.3 or more units a syllable alone, so ~1.6
               units a syllable cannot be reached losslessly), types M1 3 500 to 5 500 (hi), H type 10.1 to 12.5
               (hi), H inside 1.8 to 2.5, bits/tr 0.5 to 1.0.
  fit          no point fits all columns (colour); beside colour the nearest is A top 2000 with seam table.
Checks (pass rules, fixed before the run)
  N0     N0 through this writer must fail at least one column besides colour (else the profile does not see a
         letter substitution).
  RATIO  the words of the hands' unit bigram give bits/tr inside the hands' range widened by NEAR (0.1).
  GEOM   (not a check of the tool, a reading of the result) grammar B giving the same as A in every column means the
         geometry of the wheel carries nothing in this measure; a legitimate result, not an error."""
TOOL_CHANGES = """\
Changes of the tool after a look at the manuscript: none. A test run on every 9th text (3 Latin, 2 italianmed texts; it
printed the hands and every point of the grid) was made before the full run and changed nothing."""

Units = tuple[str, ...]
Encoder = Callable[[str], Units]


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the hands' profile, the point of the grid nearest to them and its columns, the checks."""
    found = analyse(setting)
    rows = found["hands"]
    numbers = []
    for h in cu.HANDS:
        r = rows[f"hand {h}"]
        numbers += [
            result.Number(f"H inside {h}", r["H inside"], "bitu", f"entropie jednotky uvnitř slova, ruka {h}"),
            result.Number(f"length {h}", r["length"], "", f"jednotek na slovo, ruka {h}"),
            result.Number(f"bits/tr {h}", r["bits/tr"], "bitu", f"bity nad H typu na přechod, ruka {h}"),
            result.Number(f"s-e {h}", r["s-e"], "", f"vazba začátek–konec slova, ruka {h}"),
        ]
    best, hits = found["best"], found["hits"]
    numbers.append(result.Number("best hits", hits, "", f"sloupců (z {len(COLUMNS)}) trefených nejbližším bodem mřížky (latina)"))
    said = lambda key: " / ".join(result.czech(rows[f"hand {h}"][key]) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="codeword_grammar",
        title="Gramatika kódových slov",
        question="Vysvětlí rukopis kódová slova z poziční gramatiky (rámy kola), přiřazená latinským slovům Zipfem?",
        sentence=f"Ruce 1 / 2 / 3: H uvnitř {said('H inside')} bitu, délka {said('length')}, bity nad H typu na přechod {said('bits/tr')}, s-e {said('s-e')}; nejbližší bod mřížky {best} trefí {hits} z {len(COLUMNS)} sloupců.",
        numbers=tuple(numbers),
        null="gramatika B (tytéž sloty, náhodné řetězce abecedy kola); ruce se srovnávají s body mřížky",
        check=result.Check(found["passed"], "N0 (písmeno → jednotka) nesmí sedět, slova z bigramu jednotek rukou musí mít bity na přechod u rukou: " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=(result.HOLDS if hits == len(COLUMNS) else result.NO) if found["passed"] else result.CHECK_FAILED,
        facts=("I206",),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky; vedle háček r/s; abeceda kola z box.sources.wheel",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns the hands' rows, the nearest Latin point and its hits, the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each; plants on the lines of hand 2\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    wheel = wheel_alphabet(setting.alphabet)
    print(f"\nwheel alphabet ({len(wheel)}): {' '.join(cu.show((u,)) for u in wheel)}")
    print(f"grammar A: front {' '.join(cu.show(f) or '-' for f in FRONT_A)}; core ({' | '.join(SIGNS_A)}) + e x 0..{E_RUN - 1}; back {' '.join(cu.show(b) or '-' for b in BACK_A)}")

    hands = word_order.manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    pooled = cv.Lines("hands 1-3", [line for h in hands.values() for line in h.lines], [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    classes = les.UnitClasses.of(pooled)
    shape = hands["hand 2"]

    print("\n" + "=" * 120 + "\nMANUSCRIPT (same code)")
    manuscript = {name: profile(text, None, streams.rng(SEED, name)) for name, text in hands.items()}
    for name, text in les.manuscript_hands_rs_hook(setting).items():
        manuscript[f"{name}, rs_hook"] = profile(text, None, streams.rng(SEED, name, "rs_hook"))
    rng = streams.rng(SEED, "bigram words")
    manuscript["check: hands' unit bigram"] = profile(les.bigram_words(pooled, shape, rng), None, rng)
    print_rows(manuscript)
    hand_rows = [manuscript[f"hand {h}"] for h in cu.HANDS]
    print(f"  [{time.time() - started:.0f} s]")

    points = grid_points()
    results: dict[str, dict[str, list[dict[str, float]]]] = {}
    samples: dict[str, tuple[list[tuple[str, Units]], list[Units]]] = {}
    for group, prefix in GROUPS.items():
        paths = sorted(PERIOD.glob(f"{prefix}*.txt"))[::stride]
        results[group] = {p: [] for p in [*points, *REFERENCES]}
        print("\n" + "=" * 120 + f"\n{group.upper()}: {len(paths)} texts")
        for k, path in enumerate(paths, 1):
            rng = streams.rng(SEED, path.stem)
            words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)][:SIZE]
            grammars = {"A": Grammar.wheel(), "B": Grammar.random_like(Grammar.wheel(), wheel, rng)}
            for point in points:
                encode = point_encoder(point, words, grammars, rng)
                starts = Starts.own(own_starts(point, grammars)) if point.endswith("own") else Starts.table(seam, encode, words)
                shuffled, plain = write(words, encode, shape, starts, wheel, rng)
                row = profile(shuffled, plain, rng)
                results[group][point].append(row)
                if group == "latin" and k == 1:
                    samples[point] = ([(w, encode(w)) for w, _ in Counter(words).most_common(SAMPLE)], [w for w, _ in Counter(t for line in shuffled.lines for t in line).most_common(SAMPLE)])
            for reference in REFERENCES:
                encode, _ = les.make_encoder(reference, words, classes, rng)
                shuffled, plain = write(words, encode, shape, Starts.table(seam, encode, words), classes.units, rng)
                results[group][reference].append(profile(shuffled, plain, rng))
            print(f"  {k}/{len(paths)} {path.stem}: {len(words)} words  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
            print(f"  {k}/{len(paths)} {path.stem}: {len(words)} words, {len(set(words))} types")
        print_summary(group, results[group], hand_rows)
        print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 120 + "\nCHECKS")
    checks, bounds = report_checks(results["latin"], manuscript, hand_rows)
    print("\n" + "=" * 120 + "\nFIT: the range of the texts (min - max) overlaps the range of hands 1 to 3 (Y), or lies below (lo) / above (hi)")
    fitted = {group: report_fit(group, results[group], hand_rows) for group in results}
    best = {group: point for group, (point, _) in fitted.items()}
    print("\n" + "=" * 120 + "\nBITS OVER H TYPE A TRANSITION (one table): median [min max] over the Latin texts; hands and checks as measured")
    report_bits(results, manuscript)
    print("\n" + "=" * 120 + f"\nSAMPLES: the {SAMPLE} commonest types of the first Latin text and their code words (no start, no errors), and the {SAMPLE} commonest written words")
    for point, (pairs, written) in samples.items():
        print(f"  {point:24}" + "  ".join(f"{w}={cu.show(c)}" for w, c in pairs))
        print(f"  {'':24}written: " + " ".join(cu.show(w) for w in written))
    print(f"  {'hands 1-3':24}written: " + " ".join(cu.show(w) for w, _ in Counter(pooled.tokens()).most_common(SAMPLE)))
    print(f"\nnearest to the hands (most columns fitting, then the distance of the medians): latin {best['latin']}, italianmed {best['italianmed']}")
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {"hands": manuscript, "best": best["latin"], "hits": fitted["latin"][1], "checks": checks, "passed": all(checks.values()), "bounds": bounds, "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th text of a group only (a quick test)")
    return parser.parse_args()


def grid_points() -> list[str]:
    points = [f"i {g} {v} {s}" for g in ("A", "B") for v in VOCABULARIES for s in SEAMS]
    return points + [f"ii syllable {s}" for s in SEAMS]


def wheel_alphabet(alphabet: sources.Alphabet) -> list[str]:
    """The canon units of the items of rings 1 to 4 (RemoteFox's reading, box.sources.wheel), the numbered signs left out, by count."""
    counts = Counter()
    for items in sources.wheel.rings(alphabet=alphabet).values():
        for item in items:
            for options in item.units:
                counts.update(options[0])
    return [u for u, _ in counts.most_common() if not (len(u) == 1 and ord(u) >= canon_alphabet.PRIVATE_USE)]


def point_encoder(point: str, words: list[str], grammars: dict[str, Grammar], rng: random.Random) -> Encoder:
    """The encoder of a grid point for one text."""
    if point.startswith("ii "):
        table = syllable_table(words)
    else:
        _, grammar, *vocabulary, _ = point.split()
        table = zipf_codebook(words, grammars[grammar], VOCABULARIES[" ".join(vocabulary)], rng)
    return lambda w: table[w]


def own_starts(point: str, grammars: dict[str, Grammar]) -> list[Units]:
    if point.startswith("i B"):
        return [f for f in grammars["B"].front if f]

    return [f for f in FRONT_A if f]


def zipf_codebook(words: list[str], grammar: Grammar, top: int | None, rng: random.Random) -> dict[str, Units]:
    """Zipf: the k-th commonest type -> the k-th shortest code word; beyond top, the code word of the nearest top type."""
    ranked = [w for w, _ in Counter(words).most_common()]
    keep = ranked if top is None else ranked[:top]
    code = grammar.ordered(rng)
    if len(code) < len(keep):
        raise ValueError(f"the grammar has {len(code)} code words for {len(keep)} types")

    table = dict(zip(keep, code))
    if top is None or len(ranked) <= top:
        return table

    best: dict[str, str] = {}
    for w in keep:
        for k in range(len(w) + 1):
            best.setdefault(w[:k], w)
    for w in ranked[top:]:
        k = len(w)
        while w[:k] not in best:
            k -= 1
        table[w] = table[best[w[:k]]]
    return table


def syllable_table(words: list[str]) -> dict[str, Units]:
    """(ii): every type -> its syllables, each onset / nucleus / coda by its rank over the text (lossless)."""
    parts = {w: [split_syllable(s) for s in cv.syllabify(w)] for w in set(words)}
    counts = [Counter(), Counter(), Counter()]
    for w in words:
        for syllable in parts[w]:
            for k, part in enumerate(syllable):
                counts[k][part] += 1
    onset = {p: r for r, (p, _) in enumerate(counts[0].most_common())}
    nucleus = {p: r for r, (p, _) in enumerate(counts[1].most_common())}
    coda = {p: r for r, (p, _) in enumerate((p, c) for p, c in counts[2].most_common() if p)}
    out = {}
    for w, syllables in parts.items():
        units: list[str] = []
        for o, n, c in syllables:
            q, r = divmod(onset[o], len(ONSET))
            units += [ONSET_ESCAPE] * q + [ONSET[r]]
            units += ["e"] * nucleus[n]
            if c:
                q, r = divmod(coda[c], len(CODA))
                units += [CODA_ESCAPE] * q + [CODA[r]]
        out[w] = tuple(units)
    if len(set(out.values())) != len(out):
        raise ValueError("the syllable code is not lossless")

    return out


def split_syllable(syllable: str) -> tuple[str, str, str]:
    """Onset, nucleus, coda of one orthographic syllable (u after q / g and an initial i / j before a vowel are consonants)."""
    n = len(syllable)
    k = 0
    while k < n:
        c = syllable[k]
        consonant_u = c == "u" and k > 0 and syllable[k - 1] in "qg" and k + 1 < n and syllable[k + 1] in VOWELS
        initial_i = c in "ij" and k == 0 and n > 1 and syllable[1] in VOWELS
        if c in VOWELS and not consonant_u and not initial_i:
            break

        k += 1
    m = k
    while m < n and syllable[m] in VOWELS:
        m += 1
    return syllable[:k], syllable[k:m], syllable[m:]


def write(words: list[str], encode: Encoder, shape: word_order.Written, starts: Starts, units: list[str], rng: random.Random) -> tuple[word_order.Written, word_order.Written]:
    """The words on the lines of the shape, written in the line-shuffled order and, as information, in the plain order."""
    layout = word_order.lay_out(len(words), shape)
    shuffled = word_order.reorder(len(words), layout, "line", rng)
    cores = [encode(w) for w in words]
    return written(cores, shuffled, layout, starts, units, rng), written(cores, list(range(len(words))), layout, starts, units, rng)


def written(cores: list[Units], order: list[int], layout: list[word_order.Slot], starts: Starts, units: list[str], rng: random.Random) -> word_order.Written:
    lines, pages, paragraphs = [], [], []
    for slot in layout:
        previous = cv.START
        line = []
        for i in order[slot.at : slot.at + slot.length]:
            start = starts.rule(previous, rng) if rng.random() < PHI else ()
            word = with_errors(start, cores[i], starts, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return word_order.Written("plant", lines, pages, paragraphs)


def with_errors(start: Units, core: Units, starts: Starts, units: list[str], rng: random.Random) -> Units:
    """word_order_operations.with_errors with the miswritten unit from `units` and the wrong start from the start set in use."""
    roll = rng.random()
    if roll < ERRORS / 3 and core:
        k = rng.randrange(len(core))
        core = core[:k] + (rng.choice(units),) + core[k + 1 :]
    elif roll < 2 * ERRORS / 3 and len(core) > 1:
        k = rng.randrange(len(core))
        core = core[:k] + core[k + 1 :]
    elif roll < ERRORS:
        start = starts.wrong(rng)
    word = start + core
    return word if word else (rng.choice(units),)


def profile(text: word_order.Written, plain: word_order.Written | None, rng: random.Random) -> dict[str, float]:
    tokens = [w for line in text.lines for w in line]
    m0 = cv.measure(tokens, SIZE)
    if m0 is None:
        return {m: math.nan for m in MEASURES}

    lines = cv.Lines(text.name, text.lines, text.pages)
    passed = cv.derive(lines, rng, DRAWS).passed
    m1 = cv.measure(cv.merge(lines, passed, "M1")[0].tokens(), SIZE)
    s_e, c_e = word_order.slot_links(tokens, rng)
    spelling = (m0["length mean"] + 1) * m0["H inside"]
    h_type = stream_bits.stream_bits(tokens[:SIZE], 0)[0]
    return {
        "H inside": m0["H inside"],
        "length": m0["length mean"],
        "types M1": m1["types"],
        "H type": h_type,
        "ratio": spelling / h_type,
        "bits/tr": (spelling - h_type) / (m0["length mean"] + 1),
        "s-e": s_e,
        "c-e": c_e,
        "seam": word_order.seam_bits(text, rng),
        "colour": word_order.page_colour(text, rng),
        "F1": word_order.f1_gain(text.lines),
        "types M0": m0["types"],
        "spelling": spelling,
        "F1 plain": word_order.f1_gain(plain.lines) if plain is not None else math.nan,
    }


def print_rows(rows: dict[str, dict[str, float]]) -> None:
    print(f"  {'text':28}" + "".join(f"{m:>10}" for m in MEASURES))
    for name, values in rows.items():
        print(f"  {name[:27]:28}" + "".join(f"{word_order.fmt(values[m]):>10}" for m in MEASURES))


def print_summary(group: str, rows: dict[str, list[dict[str, float]]], hands: list[dict[str, float]]) -> None:
    print(f"\n  {group}: median [min max] over the texts")
    print(f"  {'point':24}" + "".join(f"{m:>22}" for m in MEASURES))
    for point, values in rows.items():
        print(f"  {point:24}" + "".join(f"{word_order.cell([r[m] for r in values]):>22}" for m in MEASURES))
    print(f"  {'hands 1/2/3':24}" + "".join(f"{' / '.join(word_order.fmt(h[m]) for h in hands):>22}" for m in MEASURES))


def marks(rows: list[dict[str, float]], hands: list[dict[str, float]]) -> list[str]:
    out = []
    for m in COLUMNS:
        xs = [r[m] for r in rows if math.isfinite(r[m])]
        low, high = min(h[m] for h in hands), max(h[m] for h in hands)
        out.append("-" if not xs else "hi" if min(xs) > high else "lo" if max(xs) < low else "Y")
    return out


def report_checks(latin: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]], hands: list[dict[str, float]]) -> tuple[dict[str, bool], tuple[result.Bound, ...]]:
    n0 = marks(latin["N0 letter"], hands)
    failing = [m for m, x in zip(COLUMNS, n0) if x != "Y" and m != "colour"]
    print(f"  N0     columns N0 fails besides colour: {', '.join(failing) or 'none'}  -> {'pass' if failing else 'FAIL'}")
    check = manuscript["check: hands' unit bigram"]["bits/tr"]
    low, high = min(h["bits/tr"] for h in hands), max(h["bits/tr"] for h in hands)
    near = low - NEAR <= check <= high + NEAR
    print(f"  RATIO  bits/tr of the words of the hands' unit bigram {check:.3f} against the hands {low:.3f} to {high:.3f} (within {NEAR})  -> {'pass' if near else 'FAIL'}")
    a = [p for p in latin if p.startswith("i A")]
    for p in a:
        b = p.replace("i A", "i B")
        same = [m for m, x, y in zip(COLUMNS, marks(latin[p], hands), marks(latin[b], hands)) if x == y]
        medians = "  ".join(f"{m} {np.nanmedian([r[m] for r in latin[p]]):.3f}/{np.nanmedian([r[m] for r in latin[b]]):.3f}" for m in ("H inside", "bits/tr", "s-e", "c-e"))
        print(f"  GEOM   {p[4:]:18} A against B: same mark in {len(same)}/{len(COLUMNS)} columns; medians A/B  {medians}")
    bounds = (
        result.bound("N0", len(failing), "> 0", label="N0 sloupců, ve kterých N0 nesedí (mimo barvu)", sigma=1.0),
        result.bound("RATIO low", check, f">= {low - NEAR}", label="RATIO bitů na přechod slov z bigramu jednotek rukou nad rozsahem rukou"),
        result.bound("RATIO high", check, f"<= {high + NEAR}", label="RATIO bitů na přechod slov z bigramu jednotek rukou pod rozsahem rukou"),
    )
    return {"N0": bool(failing), "RATIO": near}, bounds


def report_fit(group: str, rows: dict[str, list[dict[str, float]]], hands: list[dict[str, float]]) -> tuple[str, int]:
    """The fit table; returns the point with most columns fitting (ties: the nearer medians) and its columns."""
    print(f"\n  {group}")
    print(f"  {'point':24}" + "".join(f"{m:>9}" for m in COLUMNS) + "   all   besides colour")
    ranked = []
    for point, values in rows.items():
        mk = marks(values, hands)
        distance = 0.0
        for m in COLUMNS:
            xs = [r[m] for r in values if math.isfinite(r[m])]
            low, high = min(h[m] for h in hands), max(h[m] for h in hands)
            mid = float(np.median(xs))
            distance += max(0.0, low - mid, mid - high) / max(abs(low + high) / 2, 0.05)
        hits = mk.count("Y")
        besides = sum(1 for m, x in zip(COLUMNS, mk) if x == "Y" and m != "colour")
        if point not in REFERENCES:
            ranked.append((-hits, distance, point))
        print(f"  {point:24}" + "".join(f"{x:>9}" for x in mk) + f"   {hits}/{len(COLUMNS)}  {besides}/{len(COLUMNS) - 1}" + ("   FITS" if hits == len(COLUMNS) else ""))
    ranked.sort()
    return ranked[0][2], -ranked[0][0]


def report_bits(results: dict[str, dict[str, list[dict[str, float]]]], manuscript: dict[str, dict[str, float]]) -> None:
    print(f"  {'row':28}{'bits/tr':>22}{'ratio':>22}{'length':>22}{'H type':>22}{'italianmed bits/tr':>22}")
    for name, values in manuscript.items():
        print(f"  {name[:27]:28}" + "".join(f"{word_order.fmt(values[m]):>22}" for m in ("bits/tr", "ratio", "length", "H type")))
    for point in results["latin"]:
        latin = results["latin"][point]
        print(f"  {point:28}" + "".join(f"{word_order.cell([r[m] for r in latin]):>22}" for m in ("bits/tr", "ratio", "length", "H type")) + f"{word_order.cell([r['bits/tr'] for r in results['italianmed'][point]]):>22}")


@dataclass
class Grammar:
    front: list[Units]
    cores: list[Units]
    back: list[Units]

    @classmethod
    def wheel(cls) -> Grammar:
        return cls(list(FRONT_A), [(s,) + ("e",) * n for s in SIGNS_A for n in range(E_RUN)], list(BACK_A))

    @classmethod
    def random_like(cls, model: Grammar, alphabet: list[str], rng: random.Random) -> Grammar:
        """B: every slot with the option lengths of the model, the options random strings of the alphabet, distinct inside a slot."""

        def slot(options: list[Units]) -> list[Units]:
            made: list[Units] = []
            for option in options:
                while True:
                    drawn = tuple(rng.choice(alphabet) for _ in option)
                    if drawn not in made:
                        made.append(drawn)
                        break
            return made

        return cls(slot(model.front), slot(model.cores), slot(model.back))

    def ordered(self, rng: random.Random) -> list[Units]:
        """Every code word (one core or two), unique as strings, sorted by length, ties in a random order."""
        words = {f + c + b for f, c, b in product(self.front, self.cores, self.back)}
        words |= {f + c + d + b for f, c, d, b in product(self.front, self.cores, self.cores, self.back)}
        words.discard(())
        keyed = sorted(words)
        rng.shuffle(keyed)
        return sorted(keyed, key=len)


class Starts:
    """The start written in front by rule: fixed per last unit of the word before, drawn once from a source."""

    def __init__(self, draw: Callable[[str, random.Random], Units], wrong: Callable[[random.Random], Units]):
        self.draw = draw
        self.wrong = wrong
        self.fixed: dict[str, Units] = {}

    def rule(self, previous: str, rng: random.Random) -> Units:
        if previous not in self.fixed:
            self.fixed[previous] = self.draw(previous, rng)
        return self.fixed[previous]

    @classmethod
    def table(cls, seam: cv.SeamTable, encode: Encoder, words: list[str]) -> Starts:
        """Plant W: the manuscript's seam row, the plant's last units mapped to the book's rows by rank."""
        ends = Counter(encode(w)[-1] for w in words if encode(w))
        row_of = {u: last for (u, _), last in zip(ends.most_common(), seam.ranked())}
        row_of[cv.START] = cv.START
        return cls(lambda previous, rng: seam.draw(row_of.get(previous), rng), seam.draw_overall)

    @classmethod
    def own(cls, options: list[Units]) -> Starts:
        return cls(lambda previous, rng: rng.choice(options), lambda rng: rng.choice(options))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
