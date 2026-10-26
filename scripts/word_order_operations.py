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

Reading  one loader: corpus.use_reading("remotefox") (his readings of the scan where he made them, ZL elsewhere),
         paragraph text, stack "without noise", every word through canon_alphabet.unit_readings (the a family one
         unit, ch = e e, a sign in a bench e + X + e in three orders, sh the bench with s, r or d, k and t apart, f
         and p apart); a word type takes the reading the MDL inventory of cipher_units codes cheapest (as in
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

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/word_order_operations.py > word_order_operations_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import corpus
import random
import lm_gain
import argparse
import word_link
import numpy as np
import unicodedata
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from pathlib import Path
from collections import Counter
from ending_channel import gain
from language_model import WORD
from dataclasses import dataclass

SEED = 26
DRAWS = 20
SIZE = 10000
GAPS = (1, 2, 3, 4)
PAGE_SHUFFLES = 3
MIN_PAGE_WORDS = 30
COLOUR_DRAWS = 100
COLOUR_UNITS = 3
MIN_LINE_WORDS = 5
PHI = 0.5
SHIFTS = 17
CONTENT_SHARE = 0.15
CONTENT_TYPES = 100
F1_BLOCK = 20
ERRORS = cv.ERRORS
SEAM_FLOOR = cv.SEAM_FLOOR
START = cv.START
PERIOD = Path("period")
NAMES = Path("names")
GROUPS = {"latin": "latin_", "reference italianmed": "italianmed_"}
CANDIDATES = ("0 base", "a line", "a paragraph", "a page", "b first", "b word", "e book words", "e units", "d dictionary", "d names", "null text")
SCOPES = {"a line": "line", "a paragraph": "paragraph", "a page": "page", "null text": "text"}
LINK_MEASURES = ("F1", "g1", "g2", "g3", "g4", "link word", "link inner")
SHAPE_MEASURES = ("colour", "seam", "s-e", "c-e", "types M0", "types M1", "H tokens", "H inside")
MEASURES = LINK_MEASURES + SHAPE_MEASURES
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

Units = tuple[str, ...]


def main() -> None:
    args = parse_args()
    started = time.time()
    rng = random.Random(SEED)
    corpus.use_reading("remotefox")
    print(__doc__.split("\n\n")[0].strip())
    print("\nreading: corpus.use_reading('remotefox') (his readings of the scan replace ZL where he made them), paragraph text, canon units, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = manuscript_hands()
    pooled = cv.Lines("hands 1-3", [line for h in hands.values() for line in h.lines], [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = BookWords.of(pooled, rng)
    shape = hands["hand 2"]
    print(f"\nshape of the plants: hand 2, {len(shape.lines)} lines, {len(set(shape.paragraphs))} paragraphs, {len(set(shape.pages))} pages; substitution targets: " + " ".join(cu.show((u,)) for u in units))

    print("\n" + "=" * 110 + "\nMANUSCRIPT (same code)")
    manuscript: dict[str, dict[str, float]] = {}
    for name, text in hands.items():
        manuscript[name] = measure_text(text, rng)
        manuscript[f"{name}, shuffled across the hand"] = measure_text(shuffled_across(text, rng), rng)
    print_rows(manuscript)
    print(f"  [{time.time() - started:.0f} s]")

    results: dict[str, dict[str, list[dict[str, float]]]] = {}
    names = read_names()
    for group, prefix in GROUPS.items():
        paths = sorted(PERIOD.glob(f"{prefix}*.txt"))[:: args.stride]
        results[group] = {c: [] for c in CANDIDATES}
        print("\n" + "=" * 110 + f"\n{group.upper()}: {len(paths)} texts")
        for k, path in enumerate(paths, 1):
            words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)]
            ciphers = {"text": Cipher.of([tuple(w) for w in words], seam, units, rng), "names": Cipher.of(names, seam, units, rng)}
            for candidate in CANDIDATES:
                text = build(candidate, words, names, ciphers, shape, seam, units, book, rng)
                results[group][candidate].append(measure_text(text, rng))
            print(f"  {k}/{len(paths)} {path.stem} ({len(words)} words read)  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
        print_summary(group, results[group], manuscript)
        print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS (Latin)")
    report_checks(results["latin"], manuscript)
    print("\n" + "=" * 110 + "\nFIT: the range of the texts (min - max) overlaps the range of hands 1 to 3")
    for group in results:
        report_fit(group, results[group], manuscript)
    print(f"\n[done in {time.time() - started:.0f} s]")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stride", type=int, default=1, help="every k-th text of a group only (a quick test)")
    return parser.parse_args()


def manuscript_hands() -> dict[str, Written]:
    """Hands 1, 2, 3 in the reading the MDL inventory of each picks, with pages and paragraphs, first SIZE tokens."""
    docs = cus.manuscript_docs(rs_hook=False)
    out = {}
    for hand in cu.HANDS:
        doc = docs[f"hand {hand}"]
        cut = cu.segment(cu.Text(doc.name, doc.lines))
        paragraphs, k = [], -1
        for meta in doc.meta:
            k += meta.paragraph_first
            paragraphs.append(f"{meta.page}:{k}")
        lines = [[cut.best[key][0] for key in line] for line in doc.lines]
        out[doc.name] = Written(doc.name, lines, [m.page for m in doc.meta], paragraphs).first(SIZE)
    return out


def shuffled_across(text: Written, rng: random.Random) -> Written:
    pool = [w for line in text.lines for w in line]
    rng.shuffle(pool)
    lines, at = [], 0
    for line in text.lines:
        lines.append(pool[at : at + len(line)])
        at += len(line)
    return Written(f"{text.name}, shuffled", lines, text.pages, text.paragraphs)


def read_names() -> list[tuple[str, ...]]:
    out = []
    for path in sorted(NAMES.glob("*.tsv")):
        for row in path.read_text(errors="ignore").splitlines()[1:]:
            name = unicodedata.normalize("NFKD", row.split("\t")[0].lower())
            name = "".join(c for c in name if not unicodedata.combining(c))
            out += [tuple(w) for w in WORD.findall(name) if w.isascii()]
    return out


def build(candidate: str, words: list[str], names: list[tuple[str, ...]], ciphers: dict[str, Cipher], shape: Written, seam: cv.SeamTable, units: list[str], book: BookWords, rng: random.Random) -> Written:
    """The text a candidate writes from one period text (one cipher for every candidate of the text), on the lines, paragraphs and pages of the shape."""
    if candidate.startswith("e "):
        letters = [c for w in words for c in w]
        return write_filler(letters, candidate, shape, seam, units, book, rng)

    if candidate == "d dictionary":
        types = sorted(set(words))
        source: list[tuple[str, ...]] = []
        while len(source) < min(SIZE, len(words)):
            source += [tuple(w) for w in rng.sample(types, len(types))]
    elif candidate == "d names":
        source = [rng.choice(names) for _ in range(SIZE)]
    else:
        source = [tuple(w) for w in words]
    source = source[:SIZE]
    layout = lay_out(len(source), shape)
    order = reorder(len(source), layout, SCOPES.get(candidate), rng)
    cipher = ciphers["names" if candidate == "d names" else "text"]
    rewrite = {"b first": "first", "b word": "word"}.get(candidate)
    return write_cipher([source[i] for i in order], layout, cipher, rewrite, seam, units, rng)


def lay_out(n: int, shape: Written) -> list[Slot]:
    """n tokens on the lines of the shape in reading order, cycling through it."""
    slots, at, cycle = [], 0, 0
    while at < n:
        for line, page, paragraph in zip(shape.lines, shape.pages, shape.paragraphs):
            if at >= n:
                break

            k = min(len(line), n - at)
            slots.append(Slot(at, k, f"{cycle}:{page}", f"{cycle}:{paragraph}"))
            at += k
        cycle += 1
    return slots


def reorder(n: int, layout: list[Slot], scope: str | None, rng: random.Random) -> list[int]:
    """The source index written at every position: the identity, or the words permuted inside each line / paragraph / page / the text."""
    order = list(range(n))
    if scope is None:
        return order

    groups: dict[object, list[int]] = {}
    for k, slot in enumerate(layout):
        key = {"line": k, "paragraph": slot.paragraph, "page": slot.page, "text": 0}[scope]
        groups.setdefault(key, []).extend(range(slot.at, slot.at + slot.length))
    for positions in groups.values():
        drawn = rng.sample(positions, len(positions))
        for p, i in zip(positions, drawn):
            order[p] = i
    return order


def write_cipher(plain: list[tuple[str, ...]], layout: list[Slot], cipher: Cipher, rewrite: str | None, seam: cv.SeamTable, units: list[str], rng: random.Random) -> Written:
    """The plain words enciphered in writing order: rewrite by the state, substitution, start rule, local errors."""
    lines, pages, paragraphs = [], [], []
    for slot in layout:
        previous = START
        line = []
        for token in plain[slot.at : slot.at + slot.length]:
            if rewrite == "first":
                token = (cipher.first_letter[previous],) + token[1:]
            elif rewrite == "word":
                shift = cipher.shift[previous]
                token = tuple(cipher.letters[(cipher.index[c] + shift) % len(cipher.letters)] for c in token)
            core = tuple(cipher.substitution[c] for c in token)
            start = cipher.rule[previous] if rng.random() < PHI else ()
            word = with_errors(start, core, seam, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return Written("plant", lines, pages, paragraphs)


def with_errors(start: Units, core: Units, seam: cv.SeamTable, units: list[str], rng: random.Random) -> Units:
    """core_vocabulary.plant's local errors: one unit miswritten, one left out, or the start drawn wrong."""
    roll = rng.random()
    if roll < ERRORS / 3:
        k = rng.randrange(len(core))
        core = core[:k] + (rng.choice(units),) + core[k + 1 :]
    elif roll < 2 * ERRORS / 3 and len(core) > 1:
        k = rng.randrange(len(core))
        core = core[:k] + core[k + 1 :]
    elif roll < ERRORS:
        start = seam.draw_overall(rng)
    return start + core


def write_filler(letters: list[str], candidate: str, shape: Written, seam: cv.SeamTable, units: list[str], book: BookWords, rng: random.Random) -> Written:
    """The I140 mode: a word carries the next plain letter (its fixed word type) in CONTENT_SHARE of the words, the rest is filler."""
    alphabet = sorted(set(letters))
    content = dict(zip(alphabet, rng.sample(book.commonest, len(alphabet))))
    rule = {u: seam.draw(u, rng) for u in [*units, START]}
    stream = iter(letters)
    lines, pages, paragraphs = [], [], []
    for slot in lay_out(SIZE, shape):
        previous = START
        line = []
        for _ in range(slot.length):
            letter = next(stream, None) if rng.random() < CONTENT_SHARE else None
            if letter is not None:
                start, core = (), content[letter]
            elif candidate == "e book words":
                start, core = (), book.draw_after(previous, rng)
            else:
                start, core = rule.get(previous, ()) if rng.random() < PHI else (), rng.choice(book.dealt)
            word = with_errors(start, core, seam, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return Written(candidate, lines, pages, paragraphs)


def measure_text(text: Written, rng: random.Random) -> dict[str, float]:
    tokens = [w for line in text.lines for w in line]
    out = {"F1": f1_gain(text.lines)}
    out.update(zip(("g1", "g2", "g3", "g4"), f16_profile(text, rng)))
    links = word_link.word_link(text.lines, variants=("word", "inner"), draws=DRAWS // 2, seed=rng.randrange(2**31))
    out["link word"] = links["word"].excess
    out["link inner"] = links["inner"].excess
    out["colour"] = page_colour(text, rng)
    out["seam"] = seam_bits(text, rng)
    out["s-e"], out["c-e"] = slot_links(tokens, rng)
    lines = cv.Lines(text.name, text.lines, text.pages)
    m0 = cv.measure(tokens, SIZE)
    if m0 is None:
        out.update({k: math.nan for k in ("types M0", "types M1", "H tokens", "H inside")})
        return out

    passed = cv.derive(lines, rng, DRAWS).passed
    m1 = cv.measure(cv.merge(lines, passed, "M1")[0].tokens(), SIZE)
    out.update({"types M0": m0["types"], "types M1": m1["types"], "H tokens": m0["H tokens"], "H inside": m0["H inside"]})
    return out


def f1_gain(lines: list[list[Units]]) -> float:
    """lm_gain's word bigram over the class bigram, the class the first and last unit; blocks of F1_BLOCK lines alternate train / test."""
    blocks = [lines[i : i + F1_BLOCK] for i in range(0, len(lines), F1_BLOCK)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, class_bigram, word_bigram = lm_gain.evaluate(train, test, edge_class)
    return class_bigram - word_bigram


def edge_class(word: Units) -> tuple[str, str]:
    return word[0], word[-1]


def f16_profile(text: Written, rng: random.Random) -> list[float]:
    """word_distance.profile on the pages (lines joined): gain as written minus the words shuffled inside the page."""
    by_page: dict[str, list[Units]] = {}
    for line, page in zip(text.lines, text.pages):
        by_page.setdefault(page, []).extend(line)
    pages = [p for p in by_page.values() if len(p) >= MIN_PAGE_WORDS]
    written = [gain(pages, g) for g in GAPS]
    shuffled = [0.0] * len(GAPS)
    for _ in range(PAGE_SHUFFLES):
        mixed = [rng.sample(p, len(p)) for p in pages]
        for k, g in enumerate(GAPS):
            shuffled[k] += gain(mixed, g) / PAGE_SHUFFLES
    return [w - s for w, s in zip(written, shuffled)]


def page_colour(text: Written, rng: random.Random) -> float:
    """Mean over the text's commonest units of R squared (page -> mean count per inner word in the line) minus its null."""
    counts = Counter(u for line in text.lines for w in line for u in w)
    top = [u for u, _ in counts.most_common(COLOUR_UNITS)]
    rows, labels = [], []
    for line, page in zip(text.lines, text.pages):
        if len(line) < MIN_LINE_WORDS:
            continue

        inner = line[1:-1]
        rows.append([sum(w.count(u) for w in inner) / len(inner) for u in top])
        labels.append(page)
    x = np.array(rows)
    g = cus.encode(labels)
    nrng = np.random.default_rng(rng.randrange(2**32))
    observed = np.array([r_squared(g, x[:, k]) for k in range(len(top))])
    null = np.zeros(len(top))
    for _ in range(COLOUR_DRAWS):
        h = nrng.permutation(g)
        null += np.array([r_squared(h, x[:, k]) for k in range(len(top))]) / COLOUR_DRAWS
    return float((observed - null).mean())


def r_squared(groups: np.ndarray, values: np.ndarray) -> float:
    n = np.bincount(groups)
    sums = np.bincount(groups, values)
    mean = values.mean()
    total = ((values - mean) ** 2).sum()
    between = (sums[n > 0] ** 2 / n[n > 0]).sum() - len(values) * mean**2
    return float(between / total) if total else 0.0


def seam_bits(text: Written, rng: random.Random) -> float:
    """I(last unit of the word before; first unit of the word) inside lines, minus the words shuffled in their lines."""
    observed = edge_mi(text.lines)
    null = [edge_mi([rng.sample(line, len(line)) for line in text.lines]) for _ in range(DRAWS)]
    return observed - float(np.mean(null))


def edge_mi(lines: list[list[Units]]) -> float:
    pairs = [(a[-1], b[0]) for line in lines for a, b in zip(line, line[1:])]
    return cus.mi_bits(cus.encode([p[0] for p in pairs]), cus.encode([p[1] for p in pairs]))[0]


def slot_links(tokens: list[Units], rng: random.Random) -> tuple[float, float]:
    """cipher_units_slots' excess MI start-end and core-end of the units2 slots, normed by the smaller entropy."""
    nrng = np.random.default_rng(rng.randrange(2**32))
    labels = [cus.slots(cus.Word(w, ()), "units2")[0] for w in tokens[:SIZE]]
    start_end = cus.excess_mi([(s, e) for s, _, e in labels], DRAWS, nrng)
    core_end = cus.excess_mi([(c, e) for _, c, e in labels], DRAWS, nrng)
    return start_end.value, core_end.value


def print_rows(rows: dict[str, dict[str, float]]) -> None:
    for block in (LINK_MEASURES, SHAPE_MEASURES):
        print(f"  {'text':40}" + "".join(f"{m:>11}" for m in block))
        for name, values in rows.items():
            print(f"  {name[:39]:40}" + "".join(f"{fmt(values[m]):>11}" for m in block))
        print()


def print_summary(group: str, by_candidate: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]]) -> None:
    hands = [manuscript[f"hand {h}"] for h in cu.HANDS]
    for block in (LINK_MEASURES, SHAPE_MEASURES):
        print(f"\n  {group}: median [min max] over the texts")
        print(f"  {'candidate':16}" + "".join(f"{m:>22}" for m in block))
        for candidate, rows in by_candidate.items():
            print(f"  {candidate:16}" + "".join(f"{cell([r[m] for r in rows]):>22}" for m in block))
        print(f"  {'hands 1/2/3':16}" + "".join(f"{' / '.join(fmt(h[m]) for h in hands):>22}" for m in block))


def cell(values: list[float]) -> str:
    xs = [v for v in values if math.isfinite(v)]
    if not xs:
        return "-"
    return f"{fmt(float(np.median(xs)))} [{fmt(min(xs))} {fmt(max(xs))}]"


def fmt(x: float) -> str:
    if not math.isfinite(x):
        return "-"
    if abs(x) >= 100:
        return f"{x:.0f}"
    return f"{x:.3f}"


def report_checks(latin: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]]) -> None:
    def median(candidate: str, m: str) -> float:
        return float(np.nanmedian([r[m] for r in latin[candidate]]))

    top_hand = max(manuscript[f"hand {h}"]["F1"] for h in cu.HANDS)
    lowest = min(r["F1"] for r in latin["0 base"])
    c1 = median("0 base", "F1") >= 0.05 and median("0 base", "g1") >= 0.05 and lowest > top_hand
    print(f"  C1 base shows the link: median F1 {median('0 base', 'F1'):.3f}, g1 {median('0 base', 'g1'):.3f}; lowest Latin F1 {lowest:.3f} against the highest hand {top_hand:.3f}  -> {'pass' if c1 else 'FAIL'}")
    for candidate in ("d dictionary", "d names", "null text"):
        f1, g1 = median(candidate, "F1"), median(candidate, "g1")
        ok = abs(f1) <= 0.01 and abs(g1) <= 0.01
        print(f"  C2 {candidate:13} no link: median F1 {f1:+.4f}, g1 {g1:+.4f}  -> {'pass' if ok else 'FAIL'}")
    base, page, null = median("0 base", "colour"), median("a page", "colour"), median("null text", "colour")
    if base < 0.01:
        print(f"  C3 page colour: base {base:.4f} below 0.01  -> void (the Latin pages carry no colour to keep)")
    else:
        ok = page >= 0.5 * base and null <= 0.5 * base
        print(f"  C3 page colour: base {base:.4f}, a page {page:.4f}, null text {null:.4f}  -> {'pass' if ok else 'FAIL'}")
    for hand in cu.HANDS:
        row = manuscript[f"hand {hand}, shuffled across the hand"]
        print(f"  hand {hand} shuffled across the hand: F1 {row['F1']:+.4f}, g1 {row['g1']:+.4f}, colour {row['colour']:+.4f}, seam {row['seam']:+.4f}")


def report_fit(group: str, by_candidate: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]]) -> None:
    hands = [manuscript[f"hand {h}"] for h in cu.HANDS]
    print(f"\n  {group}   (Y = overlaps the hands, lo / hi = the texts lie below / above)")
    print(f"  {'candidate':16}" + "".join(f"{m:>10}" for m in MEASURES) + "   fits")
    for candidate, rows in by_candidate.items():
        marks = []
        for m in MEASURES:
            xs = [r[m] for r in rows if math.isfinite(r[m])]
            low, high = min(h[m] for h in hands), max(h[m] for h in hands)
            marks.append("-" if not xs else "hi" if min(xs) > high else "lo" if max(xs) < low else "Y")
        print(f"  {candidate:16}" + "".join(f"{x:>10}" for x in marks) + f"   {marks.count('Y')}/{len(MEASURES)}")


class Cipher:
    """The fixed parts of one plant: substitution, start rule per last unit, the state tables of (b)."""

    def __init__(self, letters: list[str], substitution: dict[str, str], rule: dict[str, Units], first_letter: dict[str, str], shift: dict[str, int]):
        self.letters = letters
        self.index = {c: i for i, c in enumerate(letters)}
        self.substitution = substitution
        self.rule = rule
        self.first_letter = first_letter
        self.shift = shift

    @classmethod
    def of(cls, source: list[tuple[str, ...]], seam: cv.SeamTable, units: list[str], rng: random.Random) -> Cipher:
        letters = sorted({c for t in source for c in t})
        if len(letters) > len(units):
            raise ValueError(f"{len(letters)} letters for {len(units)} units")
        substitution = dict(zip(letters, rng.sample(units, len(letters))))
        ends = Counter(substitution[t[-1]] for t in source)
        row_of = {u: last for (u, _), last in zip(ends.most_common(), seam.ranked())}
        row_of[START] = START
        states = [*units, START]
        rule = {u: seam.draw(row_of.get(u), rng) for u in states}
        first_letter = {u: rng.choice(letters) for u in states}
        shift = {u: rng.randrange(SHIFTS) for u in states}
        return cls(letters, substitution, rule, first_letter, shift)


class BookWords:
    """The words of hands 1 to 3 for the filler of (e): rows by the last unit of the word before, units dealt anew, the commonest types."""

    def __init__(self, rows: dict[str, tuple[list[Units], list[int]]], overall: tuple[list[Units], list[int]], dealt: list[Units], commonest: list[Units]):
        self.rows = rows
        self.overall = overall
        self.dealt = dealt
        self.commonest = commonest

    @classmethod
    def of(cls, text: cv.Lines, rng: random.Random) -> BookWords:
        counts: dict[str, Counter] = {}
        for line in text.lines:
            previous = START
            for w in line:
                counts.setdefault(previous, Counter())[w] += 1
                previous = w[-1]
        rows = {last: (list(c), list(c.values())) for last, c in counts.items() if sum(c.values()) >= SEAM_FLOOR}
        overall = Counter(text.tokens())
        dealt = cv.units_shuffled(text, rng).tokens()
        return cls(rows, (list(overall), list(overall.values())), dealt, [w for w, _ in overall.most_common(CONTENT_TYPES)])

    def draw_after(self, last: str, rng: random.Random) -> Units:
        words, weights = self.rows.get(last, self.overall)
        return rng.choices(words, weights)[0]


@dataclass
class Written:
    name: str
    lines: list[list[Units]]
    pages: list[str]
    paragraphs: list[str]

    def first(self, n: int) -> Written:
        lines, pages, paragraphs, left = [], [], [], n
        for line, page, paragraph in zip(self.lines, self.pages, self.paragraphs):
            if left <= 0:
                break

            lines.append(line[:left])
            pages.append(page)
            paragraphs.append(paragraph)
            left -= len(line)
        return Written(self.name, lines, pages, paragraphs)


@dataclass(frozen=True)
class Slot:
    at: int
    length: int
    page: str
    paragraph: str


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
