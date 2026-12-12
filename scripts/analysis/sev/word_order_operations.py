"""
Which operation of a cipher wipes out the link word -> word (the manuscript has none: F1, F16, I171; Latin about
0.25 bits) and keeps what the manuscript has: a fixed spelling of the words, the seam (I145), the colour of the
page (I112), the build of the word (slots start-end and core-end, entropy inside the word, I119) and a vocabulary
of 1 650 to 2 200 types on 10 000 tokens after the start merge (core_vocabulary, M1)?

RemoteFox, 6 Oct 2026: "maybe before you write it down you put it through some transposition"
(remotefox_teorie.md, line ~201; by transposition he means an edit of the word, remotefox_analyza_kola.md line
1887; question 9, line 1953: "is the centre a guide to rearranging the words?"). Order of the steps from the map
of theses of 26 Oct and the review of voynich-24: base -> shuffling in a line / paragraph / page -> the I140 mode
-> no text.

Said by RemoteFox: a fixed substitution with the seam as a print of the order of writing; a transposition before
writing (an edit of the word, perhaps of the order). Prescribed by the controller: the candidates (0) base, (a)
words shuffled in a line / paragraph / page, (b) a lossy rewrite of letters of the plain word by a state, (e) the
I140 mode (one letter of plain text a word, 85 % filler), (d) no text (a Latin dictionary in random order, a list
of names); Latin from every text of data/period plus one more language; the measures named below. Added by the
agent (axes, not fixed choices): the seam mode (rule phi 0.5 of core_vocabulary's plant W), the state of (b) (the
last unit of the cipher word before, through a fixed random table), a second (b) that turns the whole word (a
shift of the letter alphabet by the state, lossless, one setting a word), the content words of (e) (a letter ->
one fixed word type of the book's 100 commonest), its two fillers (words of the book drawn by the seam row of the
word before, or units of the book dealt anew in the book's word lengths with the plant's start rule), the
dictionary (the types of the same Latin text in random order, a new order each pass), the names (every name of
data/names drawn uniformly), the reference language (italianmed, all its texts), the colour features and the fit
rule.

Reading  one loader: box.sources under the battery's transcription and alphabet (his readings of the scan where he
         made them, ZL elsewhere, by default), paragraph text, stack "without noise", every word the units of its
         main spelling (the a family one unit, ch = e e, a sign in a bench e + X + e in three orders, sh the bench
         with s, r, d or y, k and t apart, f and p apart); a word type takes the reading the MDL inventory of cipher_units codes cheapest (as in
         core_vocabulary and cipher_units_slots); hands 1, 2, 3, each cut to its first SIZE tokens.
Plants   (every candidate, every text of the group: all latin_* texts of data/period, and all italianmed_* texts
         as the reference language) the first SIZE words of the text (NFKD, lower case, letters) laid on the lines,
         paragraphs and pages of hand 2 (in reading order, cycling when the text is longer); then, in this order:
         (a) the plain words permuted inside their line / paragraph / page (the null: inside the whole text);
         the cipher written in the new order: (b first) the first letter of the plain word replaced by a letter
         read off a fixed random table from the last unit of the cipher word before (the line start a value of
         its own; lossy), (b word) every letter of the plain word shifted along the text's letter alphabet by
         0..16 read off a fixed table from the same state (lossless, one setting a word); every letter -> one of
         the 30 commonest units of hands 1 to 3 (a random bijection per text); a start of the seam table in front
         in a share PHI of the words, fixed per last unit of the word before (core_vocabulary.plant, mode "rule",
         the plant's last units mapped to the book's rows by rank); local scribal errors ERRORS of the words (one
         unit miswritten, one left out, the start drawn wrong; never a slipped state).
         (e) SIZE words on the same lines: a word carries the next plain letter in a share CONTENT_SHARE (the
         letter's fixed word type), the rest is filler: "e book words" the book's words drawn from the row of
         the last unit of the word before (hands 1 to 3, rows of at least SEAM_FLOOR tokens, else all words),
         "e units" a word of the book's units dealt anew in the book's word lengths with the start rule in front;
         the same errors. (d dictionary) the types of the text in random order (each pass a new order) enciphered
         as the base; (d names) every name of data/names written in a to z only, drawn uniformly, enciphered as the base. One
         cipher per period text serves all its candidates; nothing else differs between them.
Measures (the same code on every text, plants and hands; values per text)
         F1     held-out bits per word the identity of the word before adds over its class (first and last unit):
                lm_gain.evaluate on blocks of F1_BLOCK lines, even blocks train, odd test (the F1 / I171 measure,
                the class taken in units so that it takes the seam off).
         g1..g4 held-out bits per word the word 1..4 places back adds (ending_channel.gain over the pages, lines
                joined, even pages train), as written minus the words shuffled inside the page (PAGE_SHUFFLES):
                the F16 measure; it holds the seam inside the word's identity.
         link   word_link excess (plug-in MI of neighbours in a line minus the in-line permutation), whole words
                and the inner (the first and last unit off).
         colour the colour of a line: the mean count per inner word of each of the text's COLOUR_UNITS commonest
                units (lines of MIN_LINE_WORDS words or more); R squared of the page, minus the page labels
                permuted among the lines (COLOUR_DRAWS), mean over the units (I112 in units of the text; the book's
                commonest unit is e, I112's mean count of e).
         seam   I(last unit of the word before in the line; first unit of the word) minus the words shuffled in
                their lines (I145).
         s-e, c-e   excess MI between the slots of units2 (first two units, last two units, the rest) normed by the
                smaller entropy, minus the second slot dealt anew (cipher_units_slots, step 4).
         types M0 / M1, H tokens, H inside   core_vocabulary.measure on the first SIZE tokens as written (M0) and
                after the merge M1 of the starts the seam chooses (core_vocabulary.derive on the same text).
What is merged   nothing in the link, colour, seam and slot measures; the M1 merge only in "types M1".
Null     for every measure its own (above); for the texts the plain words shuffled across the whole text and then
         enciphered the same way ("null text"), and every hand with its words shuffled across the hand.
Checks   written before the run, printed with the result: the base must show the link (else the measure is blind),
         the no-text candidates and the null must not (else the measure sees something that is not there), the
         page shuffle must keep the base's page colour and the null must lose it (else the shuffle is wrong).
Fit      a candidate fits a measure when the range of its texts (min to max) overlaps the range of hands 1 to 3.

Draws    one random stream per unit (a hand, a period text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/sev/word_order_operations.py [--transcription zl] [--alphabet rs_hook] > word_order_operations_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import time
import argparse
import numpy as np
import unicodedata
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from language_model import WORD
from box.control import streams
from box.language.word_order import fmt
from box.language.word_order import SIZE
from box.language.word_order import build
from box.language.word_order import Cipher
from box.language.word_order import BookWords
from box.language.word_order import report_fit
from box.language.word_order import measure_text
from box.language.word_order import LINK_MEASURES
from box.language.word_order import print_summary
from box.language.word_order import SHAPE_MEASURES
from box.language.word_order import shuffled_across
from box.language.word_order import manuscript_hands

COST = "heavy"
SEED = 26
PERIOD = Path("period")
NAMES = Path("names")
GROUPS = {"latin": "latin_", "reference italianmed": "italianmed_"}
CANDIDATES = ("0 base", "a line", "a paragraph", "a page", "b first", "b word", "e book words", "e units", "d dictionary", "d names", "null text")
PREDICTION = """\
Prediction (written before the run; the hands' values of I171, I145, I112, step 4 and M1 were known from earlier runs):
  0 base          F1 0.12 to 0.25 and g1 0.10 to 0.25 (voynich-24: 0.15 to 0.2 survives), g2..g4 falling but above 0;
                  colour small (Latin pages drift little in letters, 0.00 to 0.05); seam 0.05 to 0.15 (rule 0.5);
                  s-e and c-e the Latin's (c-e about 0.3); types M0 2 500 to 4 000, M1 a little less; H inside about 3.2.
  a line          F1 and g1 fall to 0.01 to 0.05 (what remains is words of one line together); a paragraph lower;
  a page          g1..g4 = 0 by construction (F16's null is the page shuffle), F1 0.00 to 0.02; colour as the base;
                  the build of the word, types and H inside unchanged from the base: the order goes, the word stays Latin.
  b first         the link stays near the base (the word keeps all but one letter), types up a little.
  b word          F1 and g1 down to 0.01 to 0.06 (the spellings of a word split by the state), types up 2 to 4 times:
                  it kills the link and breaks the vocabulary.
  e book words    link about 0 (voynich-24: 0.004); s-e, c-e, H inside, types near the hands by construction (the words
                  are the book's), seam kept; colour about 0 (the filler does not know the page): fails the colour.
  e units         link 0; s-e, c-e about 0, H inside about 4, types far above: fails the build of the word.
  d dictionary    link 0, colour 0, types M0 near the number of tokens or the text's types; d names link 0, types ~600.
  null text       link 0, colour 0, the rest as the base.
  hands           F1 0.00 to 0.01, g1 0.01 to 0.05, colour 0.03 to 0.15, seam 0.15 to 0.20, s-e 0.20 to 0.23,
                  c-e 0.23, types M1 1 650 to 2 200, H inside 2.0 to 2.3; the hands shuffled: link and colour 0.
  fit             no candidate in every measure at once; a page fits the link and the colour, not the word;
                  e book words fits the word and the link, not the colour.
Checks (pass rules, fixed before the run):
  C1 the base shows the link: median F1 >= 0.05 and median g1 >= 0.05 over the Latin texts, and every Latin text
     above the highest hand in F1.
  C2 no link where there is none: d dictionary, d names and null text with median F1 and median g1 in -0.01 to 0.01.
  C3 the page shuffle keeps the page: median colour of a page >= 0.5 x the base's and the null text's <= 0.5 x the
     base's (void when the base's median colour is below 0.01)."""
TOOL_CHANGES = """\
Changes of the tool after a test run (every 9th text) that had shown the manuscript:
  1. one cipher (substitution, start rule, state tables of b) per period text, shared by all its candidates (the names
     their own); before, every candidate drew its own, so the colour of the base and of the page shuffle counted different
     letters and C3 compared unlike things (it passed at a ratio of 0.52). Nothing of the manuscript's side changed.
  2. (a crash before any output was read) the names restricted to those written in a to z (names in other scripts gave
     50 letters for 26 units).
  3. (a crash of the full run, no output read) the text's cipher built from every word read (the dictionary takes the
     types of up to READ_LIMIT words, letters the first SIZE words may lack), and the words lower-cased once more after
     cipher_units_slots.read_words (it lowers before NFKD; latin_bernard_gordon_de_crisi kept an M and a T: 27 letters)."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the hands' link, inner entropy and colour against the Latin candidates, the checks."""
    found = analyse(setting)
    hands, latin = found["hands"], found["latin"]
    median = lambda candidate, m: float(np.nanmedian([r[m] for r in latin[candidate]]))  # noqa: E731
    numbers = []
    for h in cu.HANDS:
        r = hands[f"hand {h}"]
        numbers += [
            result.Number(f"F1 {h}", r["F1"], "", f"vazba slov F1, ruka {h}"),
            result.Number(f"H inside {h}", r["H inside"], "bitu", f"entropie uvnitř slova, ruka {h}"),
            result.Number(f"colour {h}", r["colour"], "", f"barva stránky, ruka {h}"),
        ]
    numbers += [
        result.Number("F1 base", median("0 base", "F1"), "", "latina bez přeházení, medián F1"),
        result.Number("F1 a line", median("a line", "F1"), "", "latina přeházená v řádku, medián F1"),
        result.Number("H inside base", median("0 base", "H inside"), "bitu", "latina, medián entropie uvnitř slova"),
        result.Number("colour base", median("0 base", "colour"), "", "latina, medián barvy stránky"),
    ]
    said = lambda key: " / ".join(result.czech(hands[f"hand {h}"][key]) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="word_order_operations",
        title="Kudy mizí návaznost slov",
        question="Která operace šifry smaže vazbu slovo → slovo latiny a co z rukopisu zůstane nevysvětleno?",
        sentence=f"Vazba F1 latiny {result.czech(median('0 base', 'F1'))}, po přeházení v řádku {result.czech(median('a line', 'F1'))}, ruce 1 / 2 / 3 {said('F1')}; entropie uvnitř slova latina {result.czech(median('0 base', 'H inside'))}, ruce {said('H inside')}; barva stránky latina {result.czech(median('0 base', 'colour'))}, ruce {said('colour')}.",
        numbers=tuple(numbers),
        null="latina přeházená přes celý text (null text) a ruce přeházené přes ruku, stejný kód",
        check=result.Check(found["passed"], "C1 latina ukáže vazbu, C2 slovník, jména a přeházený text žádnou, C3 přeházení po stránce drží barvu: " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=result.DESCRIPTION if found["passed"] else result.CHECK_FAILED,
        facts=("I200",),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns the hands' rows, the candidates' rows per text and the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    pooled = cv.Lines("hands 1-3", [line for h in hands.values() for line in h.lines], [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = BookWords.of(pooled, streams.rng(SEED, "book"))
    shape = hands["hand 2"]
    print(f"\nshape of the plants: hand 2, {len(shape.lines)} lines, {len(set(shape.paragraphs))} paragraphs, {len(set(shape.pages))} pages; substitution targets: " + " ".join(cu.show((u,)) for u in units))

    print("\n" + "=" * 110 + "\nMANUSCRIPT (same code)")
    manuscript: dict[str, dict[str, float]] = {}
    for name, text in hands.items():
        manuscript[name] = measure_text(text, streams.rng(SEED, name))
        rng = streams.rng(SEED, name, "shuffled")
        manuscript[f"{name}, shuffled across the hand"] = measure_text(shuffled_across(text, rng), rng)
    print_rows(manuscript)
    print(f"  [{time.time() - started:.0f} s]")

    results: dict[str, dict[str, list[dict[str, float]]]] = {}
    names = read_names()
    for group, prefix in GROUPS.items():
        paths = sorted(PERIOD.glob(f"{prefix}*.txt"))[::stride]
        results[group] = {c: [] for c in CANDIDATES}
        print("\n" + "=" * 110 + f"\n{group.upper()}: {len(paths)} texts")
        for k, path in enumerate(paths, 1):
            rng = streams.rng(SEED, path.stem)
            words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)]
            ciphers = {"text": Cipher.of([tuple(w) for w in words], seam, units, rng), "names": Cipher.of(names, seam, units, rng)}
            for candidate in CANDIDATES:
                text = build(candidate, words, names, ciphers, shape, seam, units, book, rng)
                results[group][candidate].append(measure_text(text, rng))
            print(f"  {k}/{len(paths)} {path.stem} ({len(words)} words read)  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
        print_summary(group, results[group], manuscript)
        print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS (Latin)")
    checks, bounds = report_checks(results["latin"], manuscript)
    print("\n" + "=" * 110 + "\nFIT: the range of the texts (min - max) overlaps the range of hands 1 to 3")
    for group in results:
        report_fit(group, results[group], manuscript)
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {"hands": manuscript, "latin": results["latin"], "checks": checks, "passed": all(checks.values()), "bounds": bounds, "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th text of a group only (a quick test)")
    return parser.parse_args()


def read_names() -> list[tuple[str, ...]]:
    out = []
    for path in sorted(NAMES.glob("*.tsv")):
        for row in path.read_text(errors="ignore").splitlines()[1:]:
            name = unicodedata.normalize("NFKD", row.split("\t")[0].lower())
            name = "".join(c for c in name if not unicodedata.combining(c))
            out += [tuple(w) for w in WORD.findall(name) if w.isascii()]
    return out


def print_rows(rows: dict[str, dict[str, float]]) -> None:
    for block in (LINK_MEASURES, SHAPE_MEASURES):
        print(f"  {'text':40}" + "".join(f"{m:>11}" for m in block))
        for name, values in rows.items():
            print(f"  {name[:39]:40}" + "".join(f"{fmt(values[m]):>11}" for m in block))
        print()


def report_checks(latin: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]]) -> tuple[dict[str, bool], tuple[result.Bound, ...]]:
    def median(candidate: str, m: str) -> float:
        return float(np.nanmedian([r[m] for r in latin[candidate]]))

    top_hand = max(manuscript[f"hand {h}"]["F1"] for h in cu.HANDS)
    lowest = min(r["F1"] for r in latin["0 base"])
    c1 = median("0 base", "F1") >= 0.05 and median("0 base", "g1") >= 0.05 and lowest > top_hand
    print(f"  C1 base shows the link: median F1 {median('0 base', 'F1'):.3f}, g1 {median('0 base', 'g1'):.3f}; lowest Latin F1 {lowest:.3f} against the highest hand {top_hand:.3f}  -> {'pass' if c1 else 'FAIL'}")
    checks = {"C1": c1}
    texts = lambda candidate, m: [r[m] for r in latin[candidate]]  # noqa: E731
    bounds = [
        result.bound("C1 F1", texts("0 base", "F1"), ">= 0.05", label="C1 latina, medián F1"),
        result.bound("C1 g1", texts("0 base", "g1"), ">= 0.05", label="C1 latina, medián g1"),
        result.bound("C1 lowest", texts("0 base", "F1"), f"> {top_hand}", label="C1 nejnižší F1 latiny nad nejvyšší rukou", summary="every"),
    ]
    for candidate in ("d dictionary", "d names", "null text"):
        f1, g1 = median(candidate, "F1"), median(candidate, "g1")
        ok = abs(f1) <= 0.01 and abs(g1) <= 0.01
        checks[f"C2 {candidate}"] = ok
        bounds += [result.bound(f"C2 {candidate} {m}", texts(candidate, m), "<= 0.01", label=f"C2 {candidate}, |medián {m}|", absolute=True) for m in ("F1", "g1")]
        print(f"  C2 {candidate:13} no link: median F1 {f1:+.4f}, g1 {g1:+.4f}  -> {'pass' if ok else 'FAIL'}")
    base, page, null = median("0 base", "colour"), median("a page", "colour"), median("null text", "colour")
    if base < 0.01:
        print(f"  C3 page colour: base {base:.4f} below 0.01  -> void (the Latin pages carry no colour to keep)")
    else:
        ok = page >= 0.5 * base and null <= 0.5 * base
        checks["C3"] = ok
        bounds += [
            result.bound("C3 page", [x / base for x in texts("a page", "colour")], ">= 0.5", label="C3 barva po přeházení po stránce / barva latiny"),
            result.bound("C3 null", [x / base for x in texts("null text", "colour")], "<= 0.5", label="C3 barva přeházeného textu / barva latiny"),
        ]
        print(f"  C3 page colour: base {base:.4f}, a page {page:.4f}, null text {null:.4f}  -> {'pass' if ok else 'FAIL'}")
    for hand in cu.HANDS:
        row = manuscript[f"hand {hand}, shuffled across the hand"]
        print(f"  hand {hand} shuffled across the hand: F1 {row['F1']:+.4f}, g1 {row['g1']:+.4f}, colour {row['colour']:+.4f}, seam {row['seam']:+.4f}")
    return checks, tuple(bounds)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
