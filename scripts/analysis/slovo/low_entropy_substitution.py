"""
Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to
2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_operations, f72eef44) and keeps
the length of the word in units (hands 4.3 to 4.5) and the vocabulary (types M1 1 650 to 2 300 on 10 000 tokens,
core_vocabulary)?

RemoteFox, 6 Oct 2026 (remotefox_analyza_kola.md, line ~1901): the wheel is an alphabet of settings, "do this
transposition like this and you get these others"; the signs that are not on the wheel (ee, the benches) are made,
not set. Line ~305 to 345: frames around a core, what changes between the steps is the number of e. Proposed by
voynich-24 (review of word_order_operations): (i) a letter -> a unit + a glue chosen by the neighbour, (ii) more
units a letter in a fixed order (verbose: a vowel -> a run of e), (iii) a syllable -> a unit as the check from the
other side. Prescribed by the controller: 3 to 5 candidates in the wheel alphabet, by hand (at most 5 steps a
letter), every Latin text of data/period plus one more language, the measures below, the manuscript by the same
code, no page setting and no shuffling of words: the substitution only. Added by the agent (axes, not fixed
choices): the target classes of units (e; e and o for vowels; the 8 commonest units that end a word in at least 80 %
of their tokens as the ending signs; the rest as the body), which letters are vowels (a e i o u y; front e i y,
back a o u), the glue (e) and its rule (before a consonant), the endings (the 8 commonest two-letter word ends of
the text, words of 3 letters or more), the syllables (core_vocabulary.syllabify), letters beyond the targets
sharing a unit (lossy), the start of the seam table in front of half the words and the local errors of
word_order_operations' base (kept so that the seam and M1 measure the same thing as there), and the language
(italianmed).

Candidates (one table per text, drawn at random inside the classes; each written as start + core + errors)
  N0 letter            every letter -> one unit of the 30 commonest (word_order_operations' base; the negative check)
  P+ letter + e        every letter -> one unit other than e, followed by e (strong verbose; the positive check)
  K1 glue              every letter -> one unit other than e; e between two letters when the second is a consonant
                       (i: the glue chosen by the right neighbour)
  K2 vowel e-run       a consonant -> one unit other than e; a back vowel -> e, a front vowel -> e e
                       (ii: the vowels become the runs of e between the steps, lossy a/o/u and e/i/y)
  K3 syllable          every orthographic syllable -> a unit of its own (iii: lossless, the inventory grows)
  K4 ending + e/o      a common ending -> one ending sign; in the stem a consonant -> a body unit, a front vowel -> e,
                       a back vowel -> o (an abbreviation of the endings, a two-vowel script)
  K5 ending + skeleton as K4, the stem vowels left out except the first letter of the word (-> o)
Reading  manuscript: one loader, box.sources under the battery's transcription and alphabet (his readings of the
         scan where he made them, ZL elsewhere, by default), the units of the main spelling of every word (box.
         language.word_order.manuscript_hands), a word type takes the reading the MDL
         inventory of cipher_units codes cheapest; hands 1, 2, 3, first 10 000 tokens each; once more with
         rs_hook=True (bare r and s both readings). Plants: the first 10 000 words of the text laid on the lines of
         hand 2 (word_order_operations.lay_out).
Measures (core_vocabulary.measure on the first 10 000 tokens as written; the same code for hands and plants)
         H inside   H(next unit | unit) inside the word, word start and end marked; length = mean units a word;
         spelling  (length + 1) x H inside: what the bigram of units spends spelling a word (a cost of spelling,
                   not the information of the word);
         H type    bits of the word type: unigram of whole words, every fifth token held out, Witten-Bell with an
                   add-one unigram and an unknown type (information_budget.stream_bits, the estimate of I119), on the
                   first 10 000 tokens as written;  ratio  spelling / H type (how much the spelling costs over what
                   the vocabulary carries: near 1 when the words are what a positional grammar of units makes).
         types M0 / M1   types as written, and after core_vocabulary's merge M1 of the starts the seam chooses;
         seam      word_order_operations.seam_bits (I145);  s-e, c-e  word_order_operations.slot_links (step 4).
What is merged  only in types M1 (the starts the seam chooses).
Check of the ratio  words drawn from the bigram of units of hands 1-3 (word start and end marked), laid on
         the lines of hand 2: a vocabulary made by a positional grammar; its ratio must lie near the hands'.
Null     the negative check N0 (a fixed letter substitution must lie above the hands in H inside); the hands' rows
         are not compared with a null, only with the candidates.
Fit      a candidate fits a measure when the range of its texts (min to max) overlaps the range of hands 1 to 3.

Draws    one random stream per unit (a hand, a period text and candidate; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/low_entropy_substitution.py [--transcription zl] [--alphabet rs_hook] > low_entropy_substitution_run.txt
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
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from box.control import streams
from box.language import word_order
from box.language import stream_bits
from collections.abc import Callable

COST = "heavy"
SEED = 27
SIZE = 10000
DRAWS = 20
PHI = 0.5
N_ENDINGS = 8
END_SHARE = 0.8
VOWELS = frozenset("aeiouy")
FRONT = frozenset("eiy")
START = cv.START
PERIOD = Path("period")
GROUPS = {"latin": "latin_", "italianmed": "italianmed_"}
CANDIDATES = ("N0 letter", "P+ letter + e", "K1 glue", "K2 vowel e-run", "K3 syllable", "K4 ending + e/o", "K5 ending + skeleton")
TARGETS = ("H inside", "length", "types M1")
MEASURES = ("H inside", "length", "types M1", "spelling", "H type", "ratio", "types M0", "seam", "s-e", "c-e")
RATIO_NEAR = 0.2
SAMPLE_WORDS = 12
PREDICTION = """\
Prediction (written before the run; the hands' H inside, length and types M1 were known from earlier runs, the
orientation numbers below were looked at before the candidates were fixed, no candidate had been run):
  orientation  hands: e 0.31 to 0.34 and o 0.13 to 0.18 of the units, length 4.32 / 4.49 / 4.49, H inside
               2.21 / 2.06 / 2.22, so bits/word 11.8 / 11.3 / 12.2; ending signs (word-final >= 0.8, the 8 commonest)
               y aiin ar ain am air n m. Latin: 5.3 to 6.1 letters a word, H inside 3.23 to 3.34 (bits/word about
               21 to 24), vowels 0.45 of the letters, the 12 commonest two-letter ends cover 0.41 to 0.51 of the tokens.
  the budget   a lossless substitution keeps the bits a word roughly (Latin about 22), so H inside falls only as
               the length grows (H ~ 22 / (length + 1)): to reach 2.1 it needs length about 9, twice the hands'.
               Length and H together ask for half the bigram bits a word: a lossy map, or units that carry
               structure the letter bigram does not see.
  N0 letter            H 3.25 to 3.40, length 5.6 to 6.6, types M1 2 800 to 6 000; every Latin text above the hands.
  P+ letter + e        H 1.6 to 2.0 (half the transitions are fixed), length 11 to 13, bits/word about as N0.
  K1 glue              H 2.7 to 3.0, length 7 to 8; types as N0 (lossless). Fails length and types.
  K2 vowel e-run       H 2.4 to 2.8, length 7 to 8, types M1 2 300 to 5 000 (lossy on the vowels): nearer in H,
                       fails the length.
  K3 syllable          length 2.6 to 3.3 (lo), H inside 3.5 to 5 (hi), types as N0 (hi): the other side.
  K4 ending + e/o      H 2.5 to 2.9, length 5.0 to 6.0 (hi), types M1 2 000 to 4 500.
  K5 ending + skeleton length 3.6 to 4.6 (fits), H 2.9 to 3.4 (hi), types M1 1 600 to 3 500 (overlaps).
  fit                  no candidate fits H inside, length and types M1 at once; bits/word of every lossless
                       candidate 19 to 25, of the lossy ones 14 to 19, the hands 11.3 to 12.2.
Checks (pass rules, fixed before the run):
  NEG  every Latin text of N0 above the highest hand in H inside (else the measure or the plant is wrong).
  POS  median H inside of P+ at least 1.0 bit below the median of N0 (else the measure does not see a verbose code).
  MOVE the medians of H inside over the candidates spread over at least 0.5 bits (else H inside changes with nothing).
Addendum, written before the second run (review of voynich-24 after the first run, 4cafdb4e): the first run read
  (length + 1) x H as the bits of a word and concluded that half of them must be lost; that is the cost of spelling,
  not the information of the word (I119: H of the word type 9.99 for hands 2 and 3, languages 9.5 to 12.0). Added
  the columns H type and ratio = spelling / H type, and the check of the ratio. Prediction (voynich-24): hands 1.1
  to 1.2; Latin, italianmed and every candidate letter by letter (N0, P+, K1 to K5) 1.8 or more; none comes near
  the hands.
  RATIO  the words drawn from the hands' bigram of units give a ratio within RATIO_NEAR (0.2) of the hands' range
         (else the ratio does not see a vocabulary made by a positional grammar)."""
TOOL_CHANGES = """\
Changes of the tool after a look at the manuscript: none. The orientation above was read before the candidates
were written and is listed there; a test run on every 9th text (which printed the hands too) changed nothing.
  Second run (after voynich-24's review): the columns H type and ratio and the check of the ratio added, and the column
  bits/word renamed spelling; a test run on every 9th text before the full one changed nothing."""

Units = tuple[str, ...]
Encoder = Callable[[str], Units]


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the hands' H inside, length, types and ratio, the best candidate and its fit, the checks."""
    found = analyse(setting)
    rows = found["hands"]
    numbers = []
    for h in cu.HANDS:
        r = rows[f"hand {h}"]
        numbers += [
            result.Number(f"H inside {h}", r["H inside"], "bitu", f"entropie jednotky uvnitř slova, ruka {h}"),
            result.Number(f"length {h}", r["length"], "", f"jednotek na slovo, ruka {h}"),
            result.Number(f"types M1 {h}", r["types M1"], "", f"typů po sloučení začátků, ruka {h}"),
            result.Number(f"H type {h}", r["H type"], "bitu", f"bity typu slova, ruka {h}"),
            result.Number(f"ratio {h}", r["ratio"], "", f"cena hláskování / H typu, ruka {h}"),
        ]
    best, hits = found["best"], found["hits"]
    numbers.append(result.Number("best hits", hits, "", f"cílů (z {len(TARGETS)}) trefených nejlepším kandidátem latiny"))
    said = lambda key: " / ".join(result.czech(rows[f"hand {h}"][key]) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="low_entropy_substitution",
        title="Záměna s nízkou entropií",
        question="Dá záměna latiny po písmenech s pevným vzorem entropii uvnitř slova, délku a slovník rukopisu naráz?",
        sentence=f"Ruce 1 / 2 / 3: H uvnitř {said('H inside')} bitu, délka {said('length')}, typy {said('types M1')}, cena hláskování / H typu {said('ratio')}; nejlepší kandidát latiny {best} trefí {hits} ze {len(TARGETS)} cílů.",
        numbers=tuple(numbers),
        null="negativní kontrola N0 (pevná záměna písmen musí ležet nad rukama v H uvnitř); ruce se srovnávají s kandidáty",
        check=result.Check(found["passed"], "NEG, POS, MOVE a slova z bigramu jednotek rukou (poměr u rukou): " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in found["checks"].items()) + ".", bounds=found["bounds"]),
        verdict=(result.HOLDS if hits == len(TARGETS) else result.NO) if found["passed"] else result.CHECK_FAILED,
        facts=("I203", "I204"),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky; vedle háček r/s",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride)


def analyse(setting: sources.Sources, stride: int = 1) -> dict:
    """The whole run as the printout shows it; returns the hands' rows, the best Latin candidate, the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each; plants on the lines of hand 2\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = word_order.manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    pooled = cv.Lines("hands 1-3", [line for h in hands.values() for line in h.lines], [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    classes = UnitClasses.of(pooled)
    shape = hands["hand 2"]
    print(f"\nunits: {' '.join(cu.show((u,)) for u in classes.units)}")
    print(f"ending signs: {' '.join(cu.show((u,)) for u in classes.endings)};  body: {' '.join(cu.show((u,)) for u in classes.body)}")

    print("\n" + "=" * 110 + "\nMANUSCRIPT (same code)")
    manuscript = {name: measure_text(text, streams.rng(SEED, name)) for name, text in hands.items()}
    for name, text in manuscript_hands_rs_hook(setting).items():
        manuscript[f"{name}, rs_hook"] = measure_text(text, streams.rng(SEED, name, "rs_hook"))
    rng = streams.rng(SEED, "bigram words")
    manuscript["check: hands' unit bigram"] = measure_text(bigram_words(pooled, shape, rng), rng)
    print_rows(manuscript)
    hand_rows = [manuscript[f"hand {h}"] for h in cu.HANDS]
    print("  commonest words, hands 1-3: " + " ".join(cu.show(w) for w, _ in Counter(pooled.tokens()).most_common(30)))
    print(f"  [{time.time() - started:.0f} s]")

    results: dict[str, dict[str, list[dict[str, float]]]] = {}
    samples: dict[str, list[tuple[str, Units]]] = {}
    commonest: dict[str, list[Units]] = {}
    for group, prefix in GROUPS.items():
        paths = sorted(PERIOD.glob(f"{prefix}*.txt"))[::stride]
        results[group] = {c: [] for c in CANDIDATES}
        print("\n" + "=" * 110 + f"\n{group.upper()}: {len(paths)} texts")
        for k, path in enumerate(paths, 1):
            words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)]
            shared = []
            for candidate in CANDIDATES:
                rng = streams.rng(SEED, path.stem, candidate)
                encode, lost = make_encoder(candidate, words, classes, rng)
                shared.append(f"{candidate.split()[0]} {lost}")
                text = write(words[:SIZE], encode, shape, seam, classes.units, rng)
                results[group][candidate].append(measure_text(text, rng))
                if group == "latin" and k == 1:
                    samples[candidate] = [(w, encode(w)) for w in words[:SAMPLE_WORDS]]
                    commonest[candidate] = [w for w, _ in Counter(t for line in text.lines for t in line).most_common(20)]
            print(f"  {k}/{len(paths)} {path.stem}: {len(words)} words read; letters sharing a unit: {', '.join(shared)}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
            print(f"  {path.stem}: letters sharing a unit (lossy beyond the targets): {', '.join(shared)}")
        print_summary(group, results[group], hand_rows)
        print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS (Latin)")
    checks, bounds = report_checks(results["latin"], hand_rows)
    check = manuscript["check: hands' unit bigram"]["ratio"]
    low, high = min(h["ratio"] for h in hand_rows), max(h["ratio"] for h in hand_rows)
    near = low - RATIO_NEAR <= check <= high + RATIO_NEAR
    print(f"  RATIO words of the hands' unit bigram: ratio {check:.3f} against the hands {low:.3f} to {high:.3f} (within {RATIO_NEAR})  -> {'pass' if near else 'FAIL'}")
    checks["RATIO"] = near
    bounds += (
        result.bound("RATIO low", check, f">= {low - RATIO_NEAR}", label="RATIO slova z bigramu jednotek rukou: poměr nad rozsahem rukou"),
        result.bound("RATIO high", check, f"<= {high + RATIO_NEAR}", label="RATIO slova z bigramu jednotek rukou: poměr pod rozsahem rukou"),
    )
    print("\n" + "=" * 110 + "\nFIT: the range of the texts (min - max) overlaps the range of hands 1 to 3")
    fitted = {group: report_fit(group, results[group], hand_rows) for group in results}
    best = {group: candidate for group, (candidate, _) in fitted.items()}
    print("\n" + "=" * 110 + f"\nSAMPLES: the first {SAMPLE_WORDS} words of the first Latin text, each candidate's core (no start, no errors)")
    for candidate, pairs in samples.items():
        print(f"  {candidate:22}" + "  ".join(f"{w}={cu.show(c)}" for w, c in pairs))
    print("\n  the commonest written words of the first Latin text per candidate, against the hands'")
    for candidate, words in commonest.items():
        print(f"  {candidate:22}" + " ".join(cu.show(w) for w in words))
    print(f"  {'hands 1-3':22}" + " ".join(cu.show(w) for w, _ in Counter(pooled.tokens()).most_common(20)))
    print(f"\nbest by the three targets: latin {best['latin']}, italianmed {best['italianmed']}")
    print(f"\n[done in {time.time() - started:.0f} s]")
    return {"hands": manuscript, "best": best["latin"], "hits": fitted["latin"][1], "checks": checks, "passed": all(checks.values()), "bounds": bounds, "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th text of a group only (a quick test)")
    return parser.parse_args()


def manuscript_hands_rs_hook(setting: sources.Sources) -> dict[str, word_order.Written]:
    """word_order.manuscript_hands with bare r and s read as both (canon rule 6); the paragraphs are the pages."""
    docs = cus.manuscript_docs(setting.hooked())
    out = {}
    for hand in cu.HANDS:
        doc = docs[f"hand {hand}"]
        cut = cu.segment(cu.Text(doc.name, doc.lines))
        lines = [[cut.best[key][0] for key in line] for line in doc.lines]
        out[doc.name] = word_order.Written(doc.name, lines, [m.page for m in doc.meta], [m.page for m in doc.meta]).first(SIZE)
    return out


def bigram_words(text: cv.Lines, shape: word_order.Written, rng: random.Random) -> word_order.Written:
    """SIZE words drawn from the bigram of units of the text (start and end marked), on the lines of the shape: the check of the ratio."""
    follow: dict[str, Counter] = {}
    for w in text.tokens():
        marked = (START, *w, ">")
        for a, b in zip(marked, marked[1:]):
            follow.setdefault(a, Counter())[b] += 1
    table = {a: (list(c), list(c.values())) for a, c in follow.items()}
    words = []
    while len(words) < SIZE:
        word, unit = [], START
        while True:
            options, weights = table[unit]
            unit = rng.choices(options, weights)[0]
            if unit == ">":
                break

            word.append(unit)
        if word:
            words.append(tuple(word))
    lines = []
    slots = word_order.lay_out(SIZE, shape)
    for slot in slots:
        lines.append(words[slot.at : slot.at + slot.length])
    return word_order.Written("bigram words", lines, [s.page for s in slots], [s.paragraph for s in slots])


def make_encoder(candidate: str, words: list[str], classes: UnitClasses, rng: random.Random) -> tuple[Encoder, int]:
    """The fixed table of a candidate for one text; returns the encoder and how many letters (or syllables) share a unit."""
    letters = [c for c, _ in Counter(c for w in words for c in w).most_common()]
    consonants = [c for c in letters if c not in VOWELS]
    non_e = [u for u in classes.units if u != "e"]
    if candidate == "N0 letter":
        table, lost = assign(letters, classes.units, rng)
        return lambda w: tuple(table[c] for c in w), lost

    if candidate == "P+ letter + e":
        table, lost = assign(letters, non_e, rng)
        return lambda w: tuple(u for c in w for u in (table[c], "e")), lost

    if candidate == "K1 glue":
        table, lost = assign(letters, non_e, rng)
        return lambda w: glued(w, table), lost

    if candidate == "K2 vowel e-run":
        table, lost = assign(consonants, non_e, rng)
        table.update({v: ("e", "e") if v in FRONT else ("e",) for v in VOWELS})
        return lambda w: tuple(u for c in w for u in as_units(table[c])), lost

    if candidate == "K3 syllable":
        return lambda w: tuple("σ" + s for s in cv.syllabify(w)), 0

    endings = [e for e, _ in Counter(w[-2:] for w in words if len(w) >= 3).most_common(N_ENDINGS)]
    end_sign = dict(zip(endings, rng.sample(classes.endings, len(endings))))
    table, lost = assign(consonants, classes.body, rng)
    skeleton = candidate == "K5 ending + skeleton"
    return lambda w: abbreviated(w, table, end_sign, skeleton), lost


def assign(symbols: list[str], targets: list[str], rng: random.Random) -> tuple[dict[str, str], int]:
    """A random bijection of the commonest symbols onto the targets; the symbols beyond the targets share a drawn target."""
    drawn = rng.sample(targets, len(targets))
    table = dict(zip(symbols, drawn))
    for s in symbols[len(targets) :]:
        table[s] = rng.choice(targets)
    return table, max(0, len(symbols) - len(targets))


def glued(word: str, table: dict[str, str]) -> Units:
    out = []
    for i, c in enumerate(word):
        if i > 0 and c not in VOWELS:
            out.append("e")
        out.append(table[c])
    return tuple(out)


def as_units(value: str | Units) -> Units:
    return (value,) if isinstance(value, str) else value


def abbreviated(word: str, table: dict[str, str], end_sign: dict[str, str], skeleton: bool) -> Units:
    """K4 / K5: the ending as one sign, the stem letter by letter (vowels e / o, or left out but the first)."""
    stem, end = word, ()
    if len(word) >= 3 and word[-2:] in end_sign:
        stem, end = word[:-2], (end_sign[word[-2:]],)
    out = []
    for i, c in enumerate(stem):
        if c not in VOWELS:
            out.append(table[c])
        elif skeleton:
            if i == 0:
                out.append("o")
        else:
            out.append("e" if c in FRONT else "o")
    return tuple(out) + end


def write(words: list[str], encode: Encoder, shape: word_order.Written, seam: cv.SeamTable, units: list[str], rng: random.Random) -> word_order.Written:
    """The words enciphered in reading order on the lines of the shape: start of the seam table by rule, core, local errors."""
    cores = [encode(w) for w in words]
    ends = Counter(c[-1] for c in cores)
    row_of = {u: last for (u, _), last in zip(ends.most_common(), seam.ranked())}
    row_of[START] = START
    rule: dict[str, Units] = {}
    lines, pages, paragraphs = [], [], []
    for slot in word_order.lay_out(len(cores), shape):
        previous = START
        line = []
        for core in cores[slot.at : slot.at + slot.length]:
            if previous not in rule:
                rule[previous] = seam.draw(row_of.get(previous), rng)
            start = rule[previous] if rng.random() < PHI else ()
            word = word_order.with_errors(start, core, seam, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return word_order.Written("plant", lines, pages, paragraphs)


def measure_text(text: word_order.Written, rng: random.Random) -> dict[str, float]:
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
        "spelling": spelling,
        "H type": h_type,
        "ratio": spelling / h_type,
        "types M0": m0["types"],
        "seam": word_order.seam_bits(text, rng),
        "s-e": s_e,
        "c-e": c_e,
    }


def print_rows(rows: dict[str, dict[str, float]]) -> None:
    print(f"  {'text':28}" + "".join(f"{m:>11}" for m in MEASURES))
    for name, values in rows.items():
        print(f"  {name[:27]:28}" + "".join(f"{word_order.fmt(values[m]):>11}" for m in MEASURES))


def print_summary(group: str, by_candidate: dict[str, list[dict[str, float]]], hands: list[dict[str, float]]) -> None:
    print(f"\n  {group}: median [min max] over the texts")
    print(f"  {'candidate':22}" + "".join(f"{m:>22}" for m in MEASURES))
    for candidate, rows in by_candidate.items():
        print(f"  {candidate:22}" + "".join(f"{word_order.cell([r[m] for r in rows]):>22}" for m in MEASURES))
    print(f"  {'hands 1/2/3':22}" + "".join(f"{' / '.join(word_order.fmt(h[m]) for h in hands):>22}" for m in MEASURES))


def report_checks(latin: dict[str, list[dict[str, float]]], hands: list[dict[str, float]]) -> tuple[dict[str, bool], tuple[result.Bound, ...]]:
    def median(candidate: str) -> float:
        return float(np.nanmedian([r["H inside"] for r in latin[candidate]]))

    top = max(h["H inside"] for h in hands)
    lowest = min(r["H inside"] for r in latin["N0 letter"])
    print(f"  NEG  lowest Latin H inside of N0 {lowest:.3f} against the highest hand {top:.3f}  -> {'pass' if lowest > top else 'FAIL'}")
    drop = median("N0 letter") - median("P+ letter + e")
    print(f"  POS  median H inside N0 {median('N0 letter'):.3f}, P+ {median('P+ letter + e'):.3f}, drop {drop:.3f} (needs >= 1.0)  -> {'pass' if drop >= 1.0 else 'FAIL'}")
    medians = [median(c) for c in CANDIDATES]
    spread = max(medians) - min(medians)
    print(f"  MOVE medians of H inside over the candidates {min(medians):.3f} to {max(medians):.3f}, spread {spread:.3f} (needs >= 0.5)  -> {'pass' if spread >= 0.5 else 'FAIL'}")
    values = {c: [r["H inside"] for r in latin[c]] for c in CANDIDATES}
    low, high = min(CANDIDATES, key=median), max(CANDIDATES, key=median)
    bounds = (
        result.bound("NEG", values["N0 letter"], f"> {top}", label="NEG nejnižší H uvnitř latiny N0 nad nejvyšší rukou", summary="every"),
        result.bound("POS", drop, ">= 1.0", label="POS pokles H uvnitř N0 → P+", sigma=math.hypot(result.median_sigma(values["N0 letter"]), result.median_sigma(values["P+ letter + e"]))),
        result.bound("MOVE", spread, ">= 0.5", label="MOVE rozpětí mediánů H uvnitř přes kandidáty", sigma=math.hypot(result.median_sigma(values[low]), result.median_sigma(values[high]))),
    )
    return {"NEG": lowest > top, "POS": drop >= 1.0, "MOVE": spread >= 0.5}, bounds


def report_fit(group: str, by_candidate: dict[str, list[dict[str, float]]], hands: list[dict[str, float]]) -> tuple[str, int]:
    """The fit table; returns the candidate with most of the three targets fitting (ties: the nearer medians) and its hits."""
    print(f"\n  {group}   (Y = overlaps the hands, lo / hi = the texts lie below / above; targets: {', '.join(TARGETS)})")
    print(f"  {'candidate':22}" + "".join(f"{m:>11}" for m in MEASURES) + "   targets   all")
    ranked = []
    for candidate, rows in by_candidate.items():
        marks, distance = [], 0.0
        for m in MEASURES:
            xs = [r[m] for r in rows if math.isfinite(r[m])]
            low, high = min(h[m] for h in hands), max(h[m] for h in hands)
            marks.append("-" if not xs else "hi" if min(xs) > high else "lo" if max(xs) < low else "Y")
            if m in TARGETS and xs:
                mid = float(np.median(xs))
                distance += max(0.0, low - mid, mid - high) / ((low + high) / 2)
        hits = sum(1 for m, x in zip(MEASURES, marks) if m in TARGETS and x == "Y")
        ranked.append((-hits, distance, candidate))
        print(f"  {candidate:22}" + "".join(f"{x:>11}" for x in marks) + f"   {hits}/{len(TARGETS)}       {marks.count('Y')}/{len(MEASURES)}")
    ranked.sort()
    return ranked[0][2], -ranked[0][0]


class UnitClasses:
    """The hands' commonest units, the ending signs (word-final in END_SHARE of their tokens, N_ENDINGS commonest) and the body (the rest but e and o)."""

    def __init__(self, units: list[str], endings: list[str], body: list[str]):
        self.units = units
        self.endings = endings
        self.body = body

    @classmethod
    def of(cls, text: cv.Lines) -> UnitClasses:
        tokens = text.tokens()
        counts = Counter(u for w in tokens for u in w)
        final = Counter(w[-1] for w in tokens)
        units = [u for u, _ in counts.most_common(30)]
        endings = [u for u in units if final[u] >= END_SHARE * counts[u]][:N_ENDINGS]
        body = [u for u in units if u not in endings and u not in ("e", "o")]
        return cls(units, endings, body)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
