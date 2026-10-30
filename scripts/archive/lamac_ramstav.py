"""
The frame is the state, the core the content (21 Oct 2026). Ring 3 writes `okeeod` -> `lkeeol` -> `dkedar` (ring 1
above it `rkedam`): one core (`k` and a run of `e`), the front frames `o l d r` the places 1 to 4 of the row of
seventeen in order, the back frames `od ol dar dam`. The scribe writes a unit of the plain text as the core (a
fixed key) and the frame by where the wheel stands; the place moves along the line (I95) and starts again on a new
line. Deciphering = reading the cores with the key; the frame is state only.

Question  Is the sequence of the cores of the words (word order, lines whole) a language under a fixed key?
Word      read in the wheel's alphabet through canon_alphabet.unit_readings (the canon): ch = e e; a glyph in a
          bench = e + X + e in any order; sh = the bench with s, r or d (nine readings); the a family one unit; a
          bare c before a gallows the begun bench; k and t apart, p and f apart (--merge-pf merges them); q kept
          (--strip-q drops a word's first q). Units: high (a gallows bare, in a bench or after a bare c), bench (sh,
          a bench with s, r or d written into it), e (e, ch), other. The core is the span from the first to the
          last high or bench unit (--sh-core no: high only) with the runs of e next to it (--core he; --core h
          leaves those e to the frames); the front frame is what stands before it, the back frame what stands
          after. A word with no high or bench unit: its first run of e is the core (--no-high erun, the default;
          `deeodal` of ring 3 stands where `okeeod` stands in the second series), else the core is empty, the
          symbol EMPTY (--no-high empty: always), and the whole word is its front frame. A word with several
          readings of its core takes the reading whose core the book's unambiguous words write most often (the
          canonical reading on a tie): every word of one spelling reads one way, alternatives per occurrence of a
          spelling, not one fixed reading of a glyph for the whole book.
Breaker   the cores of all words in order, lines whole, scored by lamac.Scorer (trigrams of the language, a
          dropped core costs the unigram entropy, MDL prices of the cells). --variant cap1: one key core -> 0 or 1
          letter, a letter on at most one core; cap2: on at most two cores; unit: 1 to 3 letters a core (a letter
          alone on at most two cores); frame: a key per class of the front frame (the commonest --classes - 1 front
          frames and the rest as one), a letter on at most one core per class, a cell that differs from the
          commonest across classes pays half a letter (lamac's tie price). The commonest cores are symbols of their
          own, as many as the key can hold (4/3 of the letter cells), the rest one symbol RARE.
Score     as s3b: gain = bits per core of the null - bits per core of the text, the null annealed by the same code
          with the same draws (the generator of the text's phase). A cap1 core is one letter, so bits per core are
          bits per letter there.
Null      the cores shuffled only among the words of one hand with the same front frame and the same place in the
          line (--place-cap: places past it are one place): the frames, the seam, the place in the line, the pages,
          the empty cores and the count of every core type (and of every class x core) stay. The run prints the
          share of cores the shuffle moves and asserts that the counts stay.
Control   (--check) the real lines of the sample, their frames real, the cores replaced: a held-out plain text of
          the language, one letter a word with a core, through a fixed key letter -> core (the commonest cores of
          the manuscript, a random assignment), a share F of those words filler (a core drawn from the manuscript's
          cores, no letter), 4 % of the written cores wrong (another core of the key), 2 % of the letters left
          out (the scribe skips a word); the empty cores stay empty and carry nothing. F = 0.3 and 0.5, and the
          manuscript with its cores shuffled once as the null shuffles them (gain must be ~0). The breaker must
          give a gain clearly above 0 and at least ~12 of the 16 commonest letters back.
Merged    nothing beyond the canon's readings (g = m, bare h = e, j = d, b = i n, u = an, a run of i -> i); p and
          f only with --merge-pf; q only with --strip-q.

Shift     (--variant shift, 25 Oct 2026, asked by the review of voynich-24 after frame failed its check) The frame
          says where the wheel stands, the core is read at that turn: the classes of the front frame (the commonest
          16 and the rest, --classes 17) share ONE key letter -> cell, turned by k cells per class. Parameters: one
          key and 17 shifts instead of 17 keys.
  Question  Is the sequence of the cores a language under one key turned by the frame class?
  Cells     the commonest cores of the text (4/3 of the language's letters - 2, as cap1), in the order of the
            wheel (axis I, --order): row = by the place of the core's sign (its first glyph that is not e) on
            the row of seventeen (k 6, p and f 8, t 10, a run of e 15 where the row's c is read e, s off the row
            = 17), ring3 = by the first item of ring 3 whose core has that sign (t 1, f and p 2, s 3, k 6, e 15);
            inside one sign by the e before it, the glyphs after it, the spelling. The shift is counted in cells
            of this cycle, not in places of the wheel: hands 2 and 3 write 441 core types (over 5 bits a core),
            the row has seven places whose sign is a core's (d r k p t r e). Said by the review: one key turned per class, the order by
            ring 3 or by the row, homophones by canon 5. Added by the agent: the cycle is the inventory sorted
            by the sign's place, the order inside a sign, s after the row, words whose core is empty or rare
            carry nothing and are left out of the stream.
  Homophones  canon 5 (the cell is the sign, its occurrences tied): a cell is a core type, every occurrence of
            a core in one class reads one letter, and the classes are tied by the one key; a letter on one cell
            at most (--homophones 1, in the plant and in the key alike): a homophone the wheel does not show
            would be the breaker's freedom. The spare cells carry nothing (at most a quarter, as cap1).
  Breaker   per text: the shifts from the classes' profiles of cells (the profile of a class less the
            profile of the text, turned to fit the largest class: under the hypothesis a class's profile is the
            letters' profile turned by its shift), every cell turned back by its class's shift, the one key
            annealed as cap1 by lamac (native, phase base<phase>); the shifts refined with that key class by
            class (the shift whose turned cells read the stream in the fewest bits, two rounds), the key
            annealed again from where it stood. 25 Oct 2026, first try: an EM breaker with a bigram chain and every word
            either a letter or a foreign piece of the book found 0 of 16 letters at F 0.5 where the planted key
            scored 0.06 bits a core below what it found; the shifts were right, the key search was not.
  Score     the search anneals lamac.Scorer's bits as cap1 (trigrams over the cores in order, lines whole).
            The verdict is MixtureScore: every word a letter of the language (trigram over the last two letters
            written, x 1 - F) or a foreign piece of the book (F x its core's share of the stream), F the best of
            one grid for every text; gain = bits per core of the nulls - of the text, for the found key and for
            the planted key and shifts. 25 Oct 2026: under the Scorer's bits the planted key scored 0.10 above
            its nulls at F 0.5 (the filler's letters break its trigrams, a key that drops the cells the filler
            hits most scores lower), so the score did not see the planted solution; the mixture prices the
            foreign pieces as pieces of the book. F is fitted alike for the nulls, so the score is conservative:
            where the letters explain little, text and nulls alike go to F 0.95 and the gain to 0, and at high
            filler it pushes everything there. The trigram's reach falls as (1 - F)^2 (two letters in a row),
            so at F 0.85 little more than the unigram of the planted letters is left. The keys are annealed under
            the Scorer's bits and only scored by the mixture: a found key that drops the cells the filler hits
            most scores under the mixture below the planted one (26 Oct 2026: cap1 in this frame, F 0.3, found
            +0.033, planted +0.098), and the nulls' keys below the planted key read on the nulls.
  Null      as above (cores shuffled within hand x front frame x place in the line), every null through the
            same breaker with the same draws.
  Control   (--check) the real lines and frames, the cores replaced: the letters of the held-out text on random
            cells, random planted shifts, a word with a core writes the cell (letter's cell + its class's shift);
            a share F of the words with a core a filler, a core of the book drawn by the counts of all its
            cores, the cores of the key among them (the foreign pieces are pieces of the book, not noise outside
            it); 4 % wrong cores (another core of the cycle) and 2 % letters skipped, both local, the shift of a
            class never slips. F = 0.5 and 0.85 (I140: the best programs write 0.11 to 0.18 of the manuscript),
            and the manuscript's cores shuffled once. Passes: a plant's verdict gain above max(0.05, 3 x the null
            spread) for the found key and for the planted one, at least 12 of the 16 commonest planted letters read off all their cells in the largest class, the
            read stream not degenerate (its letter entropy at most 0.3 bits under held-out text of its length);
            the shuffled text's gain within the spread.
  Lattice   (--order lattice, asked by the review) a cell is (sign, number of e in the core): the signs that
            write 0.5 % of the cores or more (k p f t e s), in the order of their place on the row (f and p one
            place, kept apart), e 0 to LATTICE_E; a turn moves the sign one place on and keeps the number of e
            (6 turns, not 23); every spelling of a cell is tied (kee = eek, canon 5). A plant's letter sits only on
            cells whose every turn the book writes (e 2 to 5; e0 and s0, s1 do not exist). Whether the number
            of e is a coordinate of the letter is a question for RemoteFox; till then an axis.
  Fixed     (--order fixed, asked by the review after its step 4: the key over the book is fixed or nearly so)
            cap1 of I149 in this frame: the cycle of row with a single turn, so one key, the shifts all 0; the
            same breaker, null, plant and MixtureScore. Unlike I149's cap1 the empty and rare cores carry nothing.
  Order     (--plant-order shuffled) the plant's cells in an order drawn at random, the breaker reading in its
            own: the plant must fail, else the order of the cells means nothing.
  F sweep   --check-part plant50 / plant60 / plant70 / plant85: the share of filler WORDS the reader reads up
            to. Not I140's share of foreign PIECES: a word with a letter still has a foreign frame, so about 85 %
            foreign pieces are about 70 % filler words.
  Text      corpus (--reading remotefox: RemoteFox's pages from the scan, ZL elsewhere), --hand or --pages.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_ramstav.py --check --variant cap1 --lang latin > lamac_ramstav_check_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_ramstav.py --variant cap1 --lang latin --job ramstav_cap1_latin --checkpoint checkpoints/ramstav_cap1_latin.json > lamac_ramstav_cap1_latin_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_ramstav.py --reading remotefox --variant shift --check --lang latin > lamac_ramstav_shift_control_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_ramstav.py --reading remotefox --variant shift --lang latin --pages f66r,f49v,f58r,f85r1,f85r2 > lamac_ramstav_shift_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict
from collections.abc import Iterator
from contextlib import contextmanager

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import corpus  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from language_model import Language  # noqa: E402

HIGH = frozenset("ktpf")
BENCH_SIGNS = frozenset("srd")
EMPTY = "∅"
RARE = "·"
OTHER_CLASS = "·"
VARIANTS = ("cap1", "cap2", "unit", "frame", "shift")
CHECK_PARTS = ("plant30", "plant50", "shuffled")
SHIFT_PARTS = ("plant50", "plant85", "shuffled")
ORDERS = ("row", "ring3", "lattice", "fixed")
SHIFT_F = ("plant30", "plant40", "plant50", "plant60", "plant70", "plant85")
LATTICE_E = 5
LATTICE_SIGN = 0.005
ORDER_SEED = 2026
# The row of seventeen as the canon reads it (f57v_items.ROW, its sixteenth place `c` read `e` by f57v_reading.READ).
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "@171;", "y", "e", "@172;")
# Ring 3 in its order (data/f57v_prstence.tsv, ring 3, through f57v_reading.joined: `ch'` = `sh`, `eeety` = `chety`);
# written out here because a pool job sees only scripts/ (tests/test_lamac_ramstav.py checks it against the table).
RING3 = ("daiin", "otey", "ofchey", "shes", "o", "d", "okeeod", "l", "o", "lkeeol", "dkedar", "yf", "aros", "s", "y", "chedaiin", "k", "chety", "x", "deeodal", "vo", "tchor", "sh", "kedar", "dal", "@172;", "daiin", "aiin", "otal", "daro", "v")
ONE_PLACE = {"f": "p", "p": "f"}
CELL = "#%02d"
FOREIGN_GRID = (0.05, 0.2, 0.35, 0.5, 0.65, 0.75, 0.85, 0.9, 0.95)
WRONG_CORE = 0.04
SKIPPED_LETTER = 0.02
TOP_LETTERS = 16
LETTERS_NEEDED = 12
PLANT_SEED = 1011
SHUFFLE_SEED = 77
NULL_SEED = 1000


def main() -> None:
    started = time.time()
    source = corpus.reading_from_argv()
    args = parse_args()
    reading = Reading(args.core, args.sh_core == "yes", args.no_high, args.merge_pf, args.strip_q)
    if args.variant == "shift":
        lines = corpus_lines(None if args.pages else args.hand, args.pages, reading, args.min_words)
    else:
        lines = manuscript_lines(args.hand, reading)
    lang = Language(args.lang, "medieval")
    job = RamJob(args, lang, lamac.unigram_entropy(lang))
    n_words = sum(len(line.cores) for line in lines)
    cores = Counter(c for line in lines for c in line.cores)
    sample = f"pages {','.join(sorted(args.pages))}" if args.pages else f"hand {args.hand}"
    search = f"{args.moves} moves, {args.homophones} cell(s) at most a letter, order {args.order}" if args.variant == "shift" else f"{args.moves} moves"
    print(
        f"{sample} ({source} reading{'' if args.variant == 'shift' else ', label_pages'}): {len(lines)} lines, {n_words} words, {len(cores)} core types, empty core {cores[EMPTY] / max(1, n_words):.1%}; "
        f"variant {args.variant}; language {args.lang} ({len(letters_of(lang))} letters); core {args.core}, sh in the core {args.sh_core}, "
        f"no high sign: {args.no_high}, p and f {'merged' if args.merge_pf else 'apart'}, q {'stripped' if args.strip_q else 'kept'}; "
        f"null: cores shuffled within hand x front frame x place in the line (places from {args.place_cap} on one), {args.draws} draws; {search}"
    )
    sys.stdout.flush()
    if args.variant == "shift":
        run_shift(lines, lang, args, job)
    elif args.check:
        run_check(job, lines, lang, args)
    else:
        print("\n== manuscript")
        print(f"   prediction: the hypothesis holds -> gain over the null at least 3 x the spread of the null draws and above +0.05, the decoded stream with more words of the language than the null's; else the gain stays within the spread")
        report(job, "rukopis", lines, lang, args, None)
    job.finish()
    print(f"\ndone in {time.time() - started:.0f} s")


def run_check(job: RamJob, lines: list[Line], lang: Language, args: argparse.Namespace) -> None:
    """The control (see Control in the module): plants at F 0.3 and 0.5, and the manuscript's cores shuffled once."""
    print(f"\n== check: the real lines, their frames, the cores replaced by a fixed key of {args.lang} (cap 1), {WRONG_CORE:.0%} wrong cores, {SKIPPED_LETTER:.0%} letters skipped")
    print(f"   prediction: F 0.3 and F 0.5 gain clearly above 0 (> +0.05 and > 3 x the null spread), at least {LETTERS_NEEDED} of the {TOP_LETTERS} commonest letters back; shuffled: gain within the null spread")
    sys.stdout.flush()
    parts = CHECK_PARTS if args.check_part == "all" else (args.check_part,)
    passed = []
    for part in parts:
        if part == "shuffled":
            text, planted = shuffled_cores(lines, random.Random(SHUFFLE_SEED), args.place_cap)[0], None
            print(f"\n-- {part}: the manuscript's cores shuffled once as the null shuffles them")
        else:
            foreign = int(part.removeprefix("plant")) / 100
            text, planted = planted_lines(lines, lang, foreign, random.Random(PLANT_SEED))
            print(f"\n-- {part}: a share {foreign:.1f} of the words with a core filler")
        gain, spread, back = report(job, part, text, lang, args, planted)
        if math.isnan(gain):
            continue
        ok = abs(gain) <= max(spread, 0.02) if planted is None else gain > max(0.05, 3 * spread) and back >= LETTERS_NEEDED
        passed.append(ok)
        print(f"   {part}: {'PASSED' if ok else 'FAILED'}", flush=True)
    if len(passed) == len(parts):
        print(f"\ncheck{'' if len(parts) == len(CHECK_PARTS) else ' ' + parts[0]} {'PASSED' if all(passed) else 'FAILED: the manuscript numbers of this variant are not to be trusted'}", flush=True)


def report(job: RamJob, part: str, text: list[Line], lang: Language, args: argparse.Namespace, planted: dict[str, str] | None) -> tuple[float, float, int]:
    """
    One text broken and its nulls: the key annealed on the cores in order, every null with the same draws.
    Prints the numbers, the key of the commonest cores, three decoded lines. Returns the gain, the null spread
    and how many of the commonest letters of a plant came back (0 without a plant).
    """
    symbols = inventory(text, args.variant, args.inventory, lang)
    classes = front_classes(text, args.classes) if args.variant == "frame" else None
    n_states = len(classes) + 1 if classes else 1
    covered = sum(c in symbols or c == EMPTY for line in text for c in line.cores) / max(1, sum(len(line.cores) for line in text))
    bits, keys, sc = break_text(job, part, "states", "states", text, symbols, classes, args, lang)
    nulls, moved, null_lexicon = [], [], []
    for k in range(args.draws):
        shuffled, share = shuffled_cores(text, random.Random(NULL_SEED + k), args.place_cap)
        moved.append(share)
        null_bits, _, null_sc = break_text(job, part, f"null{k}", "states", shuffled, symbols, classes, args, lang)
        nulls.append(null_bits)
        null_lexicon.append(lang.segment(null_sc.stream(), min_len=5)[1])
    if any(math.isnan(b) for b in (bits, *nulls)):
        print(f"   {part}: a phase of another piece, numbers in its checkpoint")
        return math.nan, math.nan, 0

    m = sum(nulls) / len(nulls)
    spread = max(nulls) - min(nulls)
    gain = m - bits
    pieces, share = lang.segment(sc.stream(), min_len=5)
    found = " ".join(p for p in pieces if len(p) >= 5 and p in lang.lexicon)[:100]
    print(
        f"   {args.lang:<10} {len(symbols)} core symbols + {RARE} (cover {covered:.0%}){f', {n_states} frame classes' if classes else ''} | "
        f"text {bits:.3f} | null {m:.3f} ({' '.join(f'{b:.3f}' for b in nulls)}; spread {spread:.3f}; cores moved {min(moved):.0%} to {max(moved):.0%}) | "
        f"gain {gain:+.3f} | lexicon {share:.2f}, nulls {min(null_lexicon):.2f} to {max(null_lexicon):.2f} | {found}"
    )
    back = 0
    if planted is not None:
        back = letters_back(planted, keys, classes, lang)
        print(f"   letters back: {back} of the {TOP_LETTERS} commonest")
    print_key(text, keys, classes)
    for line, decoded in zip(text[:3], sc.decoded_rows([0, 1, 2])):
        print(f"      {' '.join(f'{f}|{c}|{b}' for f, c, b in zip(line.fronts, line.cores, line.backs))}")
        print(f"      -> {decoded}")
    sys.stdout.flush()
    return gain, spread, back


def break_text(job: RamJob, part: str, phase: str, seed_phase: str, text: list[Line], symbols: list[str], classes: list[str] | None, args: argparse.Namespace, lang: Language) -> tuple[float, list[dict], lamac.Scorer]:
    """
    The key of one text (phase `part:phase`, drawing the generator of `part:seed_phase`). cap1 is annealed as it
    is. Any other variant first anneals cap1 on cap1's symbols (phase `part:base<phase>`, natively, no frequency
    price) and starts from that key: 21 Oct 2026, started from a random key, cap2 and unit fell on a key of s and
    i (`sssis esses`) that scored 3.65 bits a core against 3.86 of the planted key and gave back 1 to 4 of the 16
    letters, and frame (eight keys, the Python loop) gave back 9; the price of letter frequencies (--freq-cost)
    is what lamac sets against that fall.
    """
    n_states = len(classes) + 1 if classes else 1
    big = set(symbols) | {RARE} if args.variant == "unit" else set()
    items = core_items(text, symbols, classes)
    if args.variant == "cap1":
        return job.anneal_seeded(f"{part}:{phase}", f"{part}:{seed_phase}", items, 1, big)

    base_items = core_items(text, inventory(text, "cap1", args.inventory, lang), None)
    with job.settings(cap=1, freq_cost=0.0):
        _, base_keys, _ = job.anneal_seeded(f"{part}:base{phase}", f"{part}:base{seed_phase}", base_items, 1, set())
    return job.anneal_seeded(f"{part}:{phase}", f"{part}:{seed_phase}", items, n_states, big, base_keys * n_states)


def letters_of(lang: Language) -> list[str]:
    """The letters a key may give, as lamac.Scorer takes them (at least 0.2 % of the language's letters)."""
    return [c for c, n in lang.uni.most_common() if n >= lang.n_uni * 0.002]


def inventory(text: list[Line], variant: str, unit_size: int, lang: Language) -> list[str]:
    """
    The commonest non-empty cores of the text, each a symbol of its own: as many as the key can hold (4/3 of the
    letter cells, cap1 / cap2 / frame, a quarter of the symbols may give nothing) or --inventory (unit); the
    others are RARE.
    """
    counts = Counter(c for line in text for c in line.cores if c != EMPTY)
    size = unit_size if variant == "unit" else len(letters_of(lang)) * (2 if variant == "cap2" else 1) * 4 // 3 - 2
    return [c for c, _ in counts.most_common(size)]


def front_classes(text: list[Line], n: int) -> list[str]:
    """The commonest n - 1 front frames of the words with a core; any other front frame is the class OTHER_CLASS (state 0)."""
    counts = Counter(f for line in text for f, c in zip(line.fronts, line.cores) if c != EMPTY)
    return [f for f, _ in counts.most_common(n - 1)]


def core_items(text: list[Line], symbols: list[str], classes: list[str] | None) -> list[list[tuple[int, list[str]]]]:
    """The text as lamac's items: a row per line, per word (its state, [its core symbol]); the state is the front frame's class."""
    known = set(symbols)
    state = {f: i + 1 for i, f in enumerate(classes or [])}
    return [[(state.get(f, 0), [c if c in known or c == EMPTY else RARE]) for f, c in zip(line.fronts, line.cores)] for line in text]


def shuffled_cores(text: list[Line], rng: random.Random, place_cap: int) -> tuple[list[Line], float]:
    """
    The null (see Null in the module): the non-empty cores permuted within every group of hand x front frame x
    place in the line (min(place, place_cap)). Returns the text and the share of words whose core changed.
    """
    groups: dict[tuple, list[tuple[int, int]]] = defaultdict(list)
    for li, line in enumerate(text):
        for j, (f, c) in enumerate(zip(line.fronts, line.cores)):
            if c != EMPTY:
                groups[(line.hand, f, min(j, place_cap))].append((li, j))
    out = [Line(line.page, line.hand, list(line.fronts), list(line.cores), list(line.backs)) for line in text]
    for places in groups.values():
        cores = [text[li].cores[j] for li, j in places]
        rng.shuffle(cores)
        for (li, j), c in zip(places, cores):
            out[li].cores[j] = c
    pairs = lambda t: Counter((f, c) for line in t for f, c in zip(line.fronts, line.cores))  # noqa: E731
    if pairs(out) != pairs(text):
        raise RuntimeError("the null changed the count of a front frame x core")
    n = sum(len(line.cores) for line in text)
    moved = sum(a != b for x, y in zip(text, out) for a, b in zip(x.cores, y.cores))
    return out, moved / max(1, n)


def planted_lines(lines: list[Line], lang: Language, foreign: float, rng: random.Random) -> tuple[list[Line], dict[str, str]]:
    """
    The control text (see Control in the module): every word with a core takes the next letter of the held-out
    plain text through the key letter -> core (the commonest cores of the manuscript, assigned at random), or with
    probability `foreign` a filler core drawn from the manuscript's cores; a letter is skipped with SKIPPED_LETTER,
    a written core is another core of the key with WRONG_CORE. Returns the text and the key letter -> core.
    """
    plain = [c for w in lang.held_out for c in w]
    alphabet = [c for c, _ in Counter(plain).most_common()]
    cores = Counter(c for line in lines for c in line.cores if c != EMPTY)
    key_cores = [c for c, _ in cores.most_common(len(alphabet))]
    if len(key_cores) < len(alphabet):
        raise ValueError(f"{len(alphabet)} letters, only {len(key_cores)} core types")
    rng.shuffle(key_cores)
    key = dict(zip(alphabet, key_cores))
    filler, weights = zip(*cores.items())
    at = 0
    out = []
    for line in lines:
        written = []
        for c in line.cores:
            if c == EMPTY:
                written.append(EMPTY)
                continue
            if rng.random() < foreign:
                written.append(rng.choices(filler, weights)[0])
                continue
            if rng.random() < SKIPPED_LETTER:
                at += 1
            if at >= len(plain):
                raise ValueError(f"the held-out text of {lang.group} ({len(plain)} letters) is shorter than the plant needs")
            core = key[plain[at]]
            at += 1
            written.append(rng.choice(key_cores) if rng.random() < WRONG_CORE else core)
        out.append(Line(line.page, line.hand, list(line.fronts), written, list(line.backs)))
    return out, key


def letters_back(planted: dict[str, str], keys: list[dict], classes: list[str] | None, lang: Language) -> int:
    """How many of the TOP_LETTERS commonest letters of the plain text the found key reads off their planted core (in the commonest class)."""
    plain = Counter(c for w in lang.held_out for c in w)
    key = keys[1] if classes else keys[0]
    return sum(key.get(planted[c]) == c for c, _ in plain.most_common(TOP_LETTERS))


def print_key(text: list[Line], keys: list[dict], classes: list[str] | None) -> None:
    """The cells of the 40 commonest cores (per class with the frame variant)."""
    counts = Counter(c for line in text for c in line.cores)
    common = [c for c, _ in counts.most_common(40)]
    for k, key in enumerate(keys):
        name = "" if not classes else f" class {'(' + OTHER_CLASS + ')' if k == 0 else repr(classes[k - 1])}"
        print(f"   key{name}: " + " ".join(f"{c}->{key[c] or '_'}" for c in common if c in key))


def run_shift(lines: list[Line], lang: Language, args: argparse.Namespace, job: RamJob) -> None:
    """The variant shift (see Shift in the module): the control's parts or the manuscript, all through report_shift."""
    reading = Reading(args.core, args.sh_core == "yes", args.no_high, args.merge_pf, args.strip_q)
    geom = make_geometry(lines, lang, args.order, reading)
    plant_geom = geom if args.plant_order == "same" else make_geometry(lines, lang, args.order, reading, random.Random(ORDER_SEED))
    classes = front_classes(lines, args.classes)
    print(f"   cells ({geom.describe()}): " + " ".join(f"{name}:{geom.counts[i]}" for i, name in enumerate(geom.names)))
    sizes = Counter(f if f in classes else OTHER_CLASS for line in lines for f, c in zip(line.fronts, line.cores) if c in geom.cell_of)
    print(f"   frame classes ({len(classes) + 1}, words with a core of a cell): " + " ".join(f"{f or '-'}:{sizes[f]}" for f in [*classes, OTHER_CLASS]))
    if not args.check:
        print("\n== manuscript")
        print("   prediction: the hypothesis holds -> verdict gain over the null above max(0.05, 3 x the spread of the null draws), the read stream not degenerate and with more words of the language than the nulls'; else the gain stays within the spread")
        if args.order == "fixed":
            print("   prediction of the review (voynich-24, written before the numbers): no up to 50 % filler words (I149's cap1), above that open")
        else:
            print("   prediction of the review (voynich-24, written before the numbers): no. Across the book the start of the word and its core are nearly bound (units1 0.433 against 0.49 of a fixed rule; machines whose alphabet turns with the state mix it to about 0.19), and a key turned per frame class would mix it too; a gain here is a surprise to be checked, not a hit")
        print("   bound: the control reads a plant up to the share of filler words it passed at (latin, hands 2+3: 0.5 passes, 0.85 does not); a no here holds only for a cipher with that much filler or less")
        gain, spread, _, degenerate, _ = report_shift(job, "rukopis", lines, lang, args, geom, classes, None, geom)
        if not math.isnan(gain):
            holds = gain > max(0.05, 3 * spread) and not degenerate
            print(f"\nmanuscript: {'ABOVE THE NULL (read the stream)' if holds else 'within the null'}: verdict gain {gain:+.3f}, spread {spread:.3f}", flush=True)
        return

    print(f"\n== check: the real lines, their frames, the cores replaced by one key letter -> cell turned per frame class (planted shifts drawn at random; the plant's order {args.plant_order}), {args.homophones} cell(s) at most a letter, {WRONG_CORE:.0%} wrong cores, {SKIPPED_LETTER:.0%} letters skipped; filler = cores of the book drawn by their counts")
    print(f"   prediction: a plant gives a verdict gain above max(0.05, 3 x the null spread) for the found key AND for the planted key and shifts, at least {LETTERS_NEEDED} of the {TOP_LETTERS} commonest letters back and a read stream that is not degenerate; shuffled: gain within the null spread")
    expected = ("the order shuffled in the plant: the breaker reads in its own order, the plant must fail (else the order means nothing)" if args.plant_order == "shuffled"
                else "cap1, one fixed key: plant50 passes (I149's cap1 read 50 %), 0.7 and 0.85 open" if args.order == "fixed"
                else "plant50 passes, plant85 does not (25 Oct 2026: planted key +0.012 at 0.85); 0.6 and 0.7 between")
    print(f"   expected beforehand (written before the numbers): {expected}")
    sys.stdout.flush()
    parts = SHIFT_PARTS if args.check_part == "all" else (args.check_part,)
    passed = []
    for part in parts:
        if part == "shuffled":
            text, plant = shuffled_cores(lines, random.Random(SHUFFLE_SEED), args.place_cap)[0], None
            print(f"\n-- {part}: the manuscript's cores shuffled once as the null shuffles them")
        else:
            foreign = int(part.removeprefix("plant")) / 100
            text, plant = planted_shift(lines, lang, foreign, random.Random(PLANT_SEED), plant_geom, classes, args.homophones)
            print(f"\n-- {part}: a share {foreign:.2f} of the words with a core filler, {len(plant['letters'])} letters planted")
        gain, spread, back, degenerate, planted_gain = report_shift(job, part, text, lang, args, geom, classes, plant, plant_geom)
        if math.isnan(gain):
            continue
        clear = max(0.05, 3 * spread)
        planted_ok = planted_gain > clear if not math.isnan(planted_gain) else True
        ok = abs(gain) <= max(spread, 0.02) if plant is None else gain > clear and planted_ok and back >= LETTERS_NEEDED and not degenerate
        passed.append(ok)
        print(f"   {part}: {'PASSED' if ok else 'FAILED'}", flush=True)
    if len(passed) == len(parts):
        print(f"\ncheck{'' if len(parts) == len(SHIFT_PARTS) else ' ' + parts[0]} {'PASSED' if all(passed) else 'FAILED: the manuscript numbers of this variant are not to be trusted'}", flush=True)


def core_sign(core: str) -> str:
    """The sign of a core: its first glyph that is not e (the gallows or the bench's letter), e for a run of e."""
    return next((g for g in core if g != "e"), "e")


def sign_places(order: str, reading: Reading) -> tuple[dict[str, int], int]:
    """
    The first place of every sign on the row of seventeen (orders row and lattice) or among the items of ring 3
    (ring3, the sign of an item's core as this script reads the item), f and p one place (canon 5); and the place
    given to a sign that is not there (one past the end).
    """
    if order in ("row", "lattice"):
        signs: list[str | None] = list(ROW)
    else:
        signs = [None if core == EMPTY else core_sign(core) for core in (parse_word(item, reading).cores[0] for item in RING3)]
    places: dict[str, int] = {}
    for i, sign in enumerate(signs):
        if sign is not None:
            places.setdefault(sign, i)
    for sign, same in ONE_PLACE.items():
        if sign not in places and same in places:
            places[sign] = places[same]
    return places, len(signs)


def shift_cycle(lines: list[Line], size: int, order: str, reading: Reading) -> list[str]:
    """
    The cells of the cycle: the `size` commonest non-empty cores of the text in the order of the wheel (axis I):
    by the place of the core's sign (sign_places), then by the e before the sign, the glyphs after it and the
    spelling (the order inside one sign is the agent's).
    """
    counts = Counter(c for line in lines for c in line.cores if c != EMPTY)
    places, end = sign_places(order, reading)

    def key(core: str) -> tuple:
        sign = core_sign(core)
        at = core.find(sign) if sign != "e" else 0
        return places.get(sign, end), at, len(core) - at - 1, core

    return sorted((c for c, _ in counts.most_common(size)), key=key)


@dataclass
class Geometry:
    """
    The cells of the turned key: their names, the core a plant writes for each ('' none), the cell of every core
    that has one, how often the text writes each, and back[k, c], the cell that a written cell c is read as when
    its class stands k turns on (the turn taken back). forward(k, c) is the cell written for c at turn k.
    """

    order: str
    names: list[str]
    writes: list[str]
    cell_of: dict[str, int]
    counts: list[int]
    back: np.ndarray

    @property
    def n_cells(self) -> int:
        return self.back.shape[1]

    @property
    def n_turns(self) -> int:
        return self.back.shape[0]

    def forward(self, k: int, cell: int) -> int:
        return int(self.back[(-k) % self.n_turns, cell])

    def writable(self, cell: int) -> bool:
        """Every turn of the cell writes a core the book has (a plant's letter must be writable in every class)."""
        return all(self.writes[self.forward(k, cell)] for k in range(self.n_turns))

    def describe(self) -> str:
        if self.order == "fixed":
            return f"cap1: one fixed key over {self.n_cells} cores, no turn (the cycle of row, one turn)"
        if self.order == "lattice":
            return f"lattice: sign by its place on the row x number of e 0 to {LATTICE_E}, turned by the sign only ({self.n_turns} turns)"
        return f"cycle of {self.n_cells} cores ordered by the sign's place on {'the row of seventeen' if self.order == 'row' else 'ring 3'}, {self.n_turns} turns"


def make_geometry(lines: list[Line], lang: Language, order: str, reading: Reading, shuffle: random.Random | None = None) -> Geometry:
    """
    The cells of axis I. row, ring3: the cycle (shift_cycle) of 4/3 x the letters - 2 cores, turned by one cell a
    turn. lattice: a cell is (sign, number of e in the core) for the signs that write at least LATTICE_SIGN of the
    cores, the signs in the order of their place on the row (f and p one place, kept apart, f first); a turn moves
    the sign one place on and keeps the number of e; every core of such a sign with at most LATTICE_E e is a cell,
    several spellings of one cell tied (canon 5). `shuffle`: the order of the cycle or of the signs drawn at random
    (the control of the order).
    """
    counts = Counter(c for line in lines for c in line.cores if c != EMPTY)
    if order != "lattice":
        cycle = shift_cycle(lines, len(letters_of(lang)) * 4 // 3 - 2, "row" if order == "fixed" else order, reading)
        if shuffle:
            shuffle.shuffle(cycle)
        geom = cycle_geometry(cycle, order, counts)
        if order == "fixed":
            geom.back = geom.back[:1]
        return geom

    places, end = sign_places("row", reading)
    by_sign = Counter()
    for core, k in counts.items():
        by_sign[core_sign(core)] += k
    total = sum(by_sign.values())
    signs = sorted((s for s, k in by_sign.items() if k >= LATTICE_SIGN * total), key=lambda s: (places.get(s, end), s))
    if shuffle:
        shuffle.shuffle(signs)
    e_rows = LATTICE_E + 1
    cell_of, written = {}, defaultdict(Counter)
    for core, k in counts.items():
        sign, e = core_sign(core), core.count("e")
        if sign in signs and e <= LATTICE_E:
            cell = signs.index(sign) * e_rows + e
            cell_of[core] = cell
            written[cell][core] += k
    n = len(signs) * e_rows
    names = [f"{s}{e}" for s in signs for e in range(e_rows)]
    writes = [written[c].most_common(1)[0][0] if written[c] else "" for c in range(n)]
    place, e = np.divmod(np.arange(n), e_rows)
    back = np.array([((place - k) % len(signs)) * e_rows + e for k in range(len(signs))])
    return Geometry(order, names, writes, cell_of, [sum(written[c].values()) for c in range(n)], back)


def cycle_geometry(cycle: list[str], order: str, counts: Counter) -> Geometry:
    """A cycle of cores as cells, a turn one cell on."""
    n = len(cycle)
    back = (np.arange(n)[None, :] - np.arange(n)[:, None]) % n
    return Geometry(order, list(cycle), list(cycle), {c: i for i, c in enumerate(cycle)}, [counts[c] for c in cycle], back)


def planted_shift(lines: list[Line], lang: Language, foreign: float, rng: random.Random, geom: Geometry, classes: list[str], homophones: int) -> tuple[list[Line], dict]:
    """
    The control text of the variant shift: the real lines and frames; the letters of the held-out plain text sit
    on the writable cells (one cell each, the commonest letters a second cell while cells are left and
    `homophones` allows), every frame class stands at its own planted turn, and a word with a core writes the
    core of its letter's cell at its class's turn, the cell of a homophone drawn at random. A share `foreign` of
    the words with a core write a filler instead: a core of the book drawn by the counts of all its non-empty
    cores, the cores of the key among them (the foreign pieces are pieces of the book). A letter is skipped with
    SKIPPED_LETTER, a written core is another core of the cells with WRONG_CORE; the empty cores stay empty.
    Returns the text and the plant: owners (letter -> cells), shifts (per class) and letters ((line, word) -> letter).
    """
    plain = [c for w in lang.held_out for c in w]
    alphabet = [c for c, _ in Counter(plain).most_common()]
    cells = [c for c in range(geom.n_cells) if geom.writable(c)]
    rng.shuffle(cells)
    owners: dict[str, list[int]] = defaultdict(list)
    for letter, cell in zip(alphabet, cells):
        owners[letter].append(cell)
    if homophones > 1:
        for letter, cell in zip(alphabet, cells[len(alphabet):]):
            owners[letter].append(cell)
    state = {f: i + 1 for i, f in enumerate(classes)}
    shifts = [rng.randrange(geom.n_turns) for _ in range(len(classes) + 1)]
    wrong = [w for w in geom.writes if w]
    counts = Counter(c for line in lines for c in line.cores if c != EMPTY)
    filler = list(counts)
    cum = list(itertools.accumulate(counts[c] for c in filler))
    at = 0
    out, letters = [], {}
    for li, line in enumerate(lines):
        written = []
        for j, (front, core) in enumerate(zip(line.fronts, line.cores)):
            if core == EMPTY:
                written.append(EMPTY)
                continue
            if rng.random() < foreign:
                written.append(rng.choices(filler, cum_weights=cum)[0])
                continue
            if rng.random() < SKIPPED_LETTER:
                at += 1
            while at < len(plain) and plain[at] not in owners:
                at += 1
            if at >= len(plain):
                raise ValueError(f"the held-out text of {lang.group} ({len(plain)} letters) is shorter than the plant needs")
            letter = plain[at]
            at += 1
            letters[(li, j)] = letter
            written.append(rng.choice(wrong) if rng.random() < WRONG_CORE else geom.writes[geom.forward(shifts[state.get(front, 0)], rng.choice(owners[letter]))])
        out.append(Line(line.page, line.hand, list(line.fronts), written, list(line.backs)))
    return out, {"owners": dict(owners), "shifts": shifts, "letters": letters}


@dataclass
class Stream:
    """The words of a text whose core is a cell, in order: per word its frame class, its cell and (line, word)."""

    states: np.ndarray
    cells: np.ndarray
    where: list[tuple[int, int]]


def shift_stream(text: list[Line], geom: Geometry, classes: list[str]) -> Stream:
    state = {f: i + 1 for i, f in enumerate(classes)}
    states, cells, where = [], [], []
    for li, line in enumerate(text):
        for j, (front, core) in enumerate(zip(line.fronts, line.cores)):
            if core in geom.cell_of:
                states.append(state.get(front, 0))
                cells.append(geom.cell_of[core])
                where.append((li, j))
    return Stream(np.array(states, dtype=np.int64), np.array(cells, dtype=np.int64), where)


def aligned_shifts(stream: Stream, n_states: int, geom: Geometry) -> np.ndarray:
    """
    A first guess of the shifts: every class's profile of cells, less the profile of the whole text, turned to
    fit the largest class's best (correlation over the turns); the largest class gets 0. Under the hypothesis the
    profile of a class is the profile of the letters turned by the class's shift.
    """
    counts = np.zeros((n_states, geom.n_cells))
    np.add.at(counts, (stream.states, stream.cells), 1.0)
    whole = counts.sum(0) / max(1.0, counts.sum())
    centred = counts / np.maximum(counts.sum(1, keepdims=True), 1.0) - whole
    ref = int(np.argmax(counts.sum(1)))
    ahead = np.array([geom.back[(-d) % geom.n_turns] for d in range(geom.n_turns)])
    return np.argmax(centred[:, ahead] @ centred[ref], axis=1)


def turned_items(text: list[Line], stream: Stream, shifts: np.ndarray, geom: Geometry) -> list[list[tuple[int, list[str]]]]:
    """The stream as lamac's items, one state: a row per line, every word its cell turned back by its class's shift (symbol CELL % cell)."""
    rows: list[list[tuple[int, list[str]]]] = [[] for _ in text]
    for (li, _), cell in zip(stream.where, geom.back[shifts[stream.states], stream.cells]):
        rows[li].append((0, [CELL % cell]))
    return rows


class TrigramTable:
    """lamac.Scorer's bits of a key for one-letter cells as a numpy table: the letters' trigram terms, the dropped cells at the drop price."""

    def __init__(self, lang: Language, drop_cost: float):
        self.letters = letters_of(lang)
        self.index = {c: i for i, c in enumerate(self.letters)}
        names = [*self.letters, None]
        self.start = len(self.letters)
        self.table = np.array([[[-math.log2(lang.prob(a, b, c)) for c in self.letters] for b in names] for a in names])
        self.drop_cost = drop_cost

    def bits(self, letters: np.ndarray) -> float:
        kept = letters[letters >= 0]
        padded = np.concatenate(([self.start, self.start], kept))
        return float(self.table[padded[:-2], padded[1:-1], padded[2:]].sum() + self.drop_cost * (len(letters) - len(kept)))


def refined_shifts(stream: Stream, key: dict, shifts: np.ndarray, geom: Geometry, table: TrigramTable, rounds: int = 2) -> np.ndarray:
    """
    The shifts with the key fixed: class by class (the largest first), the shift whose turned cells read the
    stream in the fewest bits (lamac.Scorer's terms), `rounds` times over the classes.
    """
    letter = np.array([table.index.get(key.get(CELL % cell, ""), -1) for cell in range(geom.n_cells)])
    shifts = shifts.copy()
    order = np.argsort(-np.bincount(stream.states, minlength=len(shifts)), kind="stable")
    for _ in range(rounds):
        for s in order:
            if not (stream.states == s).any():
                continue
            scores = []
            for k in range(geom.n_turns):
                shifts[s] = k
                scores.append(table.bits(letter[geom.back[shifts[stream.states], stream.cells]]))
            shifts[s] = int(np.argmin(scores))
    return shifts


class MixtureScore:
    """
    The verdict's score of the variant shift: the bits per core of the stream when every word is either a letter
    of the language or a foreign piece of the book. A letter: P(letter | the last two letters written) of the
    language's trigrams (lamac's model, renormalised over the breaker's letters) times 1 - F, written as the cell
    of the key that holds it (a cell without a letter writes only foreign pieces); a foreign piece: F times the
    share of its core among the words of the stream, the two letters before kept. Forward over the hidden last two
    letters; F the best of FOREIGN_GRID, fitted alike for the text, its nulls and the planted key. Fitted for the
    nulls too, the score is conservative: where the letters explain little, text and nulls alike go to F 0.95
    and the gain to 0 (at high filler it pushes everything there).
    """

    def __init__(self, lang: Language):
        self.letters = letters_of(lang)
        self.index = {c: i for i, c in enumerate(self.letters)}
        names = [*self.letters, None]
        tri = np.array([[[lang.prob(a, b, c) for c in self.letters] for b in names] for a in names])
        self.tri = tri / tri.sum(2, keepdims=True)

    def bits(self, stream: Stream, key: dict, shifts: np.ndarray, geom: Geometry) -> tuple[float, float]:
        """Bits per core and the F they are best at."""
        letter = np.array([self.index.get(key.get(CELL % cell, ""), -1) for cell in range(geom.n_cells)])
        written = letter[geom.back[shifts[stream.states], stream.cells]]
        share = np.bincount(stream.cells, minlength=geom.n_cells) / len(stream.cells)
        foreign = np.array(FOREIGN_GRID)[:, None, None]
        size = len(self.letters) + 1
        alpha = np.zeros((len(FOREIGN_GRID), size, size))
        alpha[:, -1, -1] = 1.0
        ll = np.zeros(len(FOREIGN_GRID))
        for cell, c in zip(stream.cells, written):
            nxt = alpha * (foreign * share[cell])
            if c >= 0:
                nxt[:, :, c] += (1 - foreign[:, :, 0]) * np.einsum("gab,ab->gb", alpha, self.tri[:, :, c])
            total = nxt.sum((1, 2))
            ll += np.log(total)
            alpha = nxt / total[:, None, None]
        best = int(np.argmax(ll))
        return float(-ll[best] / len(stream.cells) / math.log(2)), FOREIGN_GRID[best]


@dataclass
class Fit:
    """What the breaker reads in one text: bits per core (lamac.Scorer's), the key (cell symbol -> letter), the shifts and the scorer."""

    bits: float
    key: dict
    shifts: np.ndarray
    sc: lamac.Scorer


def break_shift(job: RamJob, part: str, phase: str, text: list[Line], stream: Stream, geom: Geometry, n_states: int, table: TrigramTable) -> Fit:
    """
    The breaker of the variant shift on one text (phase `part:phase`, drawing the generator of `part:states` as the
    text does): the shifts from the classes' profiles (aligned_shifts), every cell turned back by them, the one key
    annealed as cap1 (phase `part:base<phase>`); the shifts refined with that key (refined_shifts), the key annealed
    again from where it stood.
    """
    shifts = aligned_shifts(stream, n_states, geom)
    first, keys, _ = job.anneal_seeded(f"{part}:base{phase}", f"{part}:basestates", turned_items(text, stream, shifts, geom), 1, set())
    if math.isnan(first):
        return Fit(math.nan, {}, shifts, None)
    shifts = refined_shifts(stream, keys[0], shifts, geom, table)
    bits, keys, sc = job.anneal_seeded(f"{part}:{phase}", f"{part}:states", turned_items(text, stream, shifts, geom), 1, set(), keys)
    return Fit(bits, keys[0], shifts, sc)


def report_shift(job: RamJob, part: str, text: list[Line], lang: Language, args: argparse.Namespace, geom: Geometry, classes: list[str], plant: dict | None, plant_geom: Geometry) -> tuple[float, float, int, bool, float]:
    """
    One text of the variant shift and its nulls, every one through break_shift with the same draws. Prints the
    numbers (the breaker's own bits and the verdict's MixtureScore), the key, the shifts and the read stream of
    the text beside a null's. Returns the verdict's gain and null spread, the letters back (0 without a plant),
    whether the read stream is degenerate and the planted key's verdict gain (nan without a plant, or when the
    plant's cells are in another order than the breaker's, where its key has no form in the breaker's cells).
    """
    n_states = len(classes) + 1
    table = TrigramTable(lang, job.drop_cost)
    texts = [text] + [shuffled_cores(text, random.Random(NULL_SEED + k), args.place_cap)[0] for k in range(args.draws)]
    streams = [shift_stream(t, geom, classes) for t in texts]
    fits = [break_shift(job, part, "states" if k == 0 else f"null{k - 1}", t, st, geom, n_states, table) for k, (t, st) in enumerate(zip(texts, streams))]
    if any(math.isnan(f.bits) for f in fits):
        print(f"   {part}: a phase of another piece, numbers in its checkpoint")
        return math.nan, math.nan, 0, False, math.nan

    fit, nulls = fits[0], fits[1:]
    m = sum(f.bits for f in nulls) / len(nulls)
    spread = max(f.bits for f in nulls) - min(f.bits for f in nulls)
    mixture = MixtureScore(lang)
    mixed = [mixture.bits(st, f.key, f.shifts, geom) for st, f in zip(streams, fits)]
    mix_null = sum(b for b, _ in mixed[1:]) / len(nulls)
    mix_spread = max(b for b, _ in mixed[1:]) - min(b for b, _ in mixed[1:])
    mix_gain = mix_null - mixed[0][0]
    n = len(streams[0].cells)
    covered = n / max(1, sum(c != EMPTY for line in text for c in line.cores))
    lexicon = [lang.segment(f.sc.stream(), min_len=5) for f in fits]
    h, h_lang, degenerate = diversity(fit.sc.stream(), lang)
    null_h = [diversity(f.sc.stream(), lang)[0] for f in nulls]
    found = " ".join(p for p in lexicon[0][0] if len(p) >= 5 and p in lang.lexicon)[:100]
    print(
        f"   {args.lang:<10} {geom.n_cells} cells (cover {covered:.0%} of the words with a core), {n_states} classes, {n} words | breaker's bits: text {fit.bits:.3f} | null {m:.3f} "
        f"({' '.join(f'{f.bits:.3f}' for f in nulls)}; spread {spread:.3f}) | gain {m - fit.bits:+.3f} | lexicon {lexicon[0][1]:.2f}, nulls {min(x[1] for x in lexicon[1:]):.2f} to {max(x[1] for x in lexicon[1:]):.2f}"
    )
    print(f"   verdict score (letter or foreign piece): text {mixed[0][0]:.3f} (F {mixed[0][1]:.2f}) | null {mix_null:.3f} ({' '.join(f'{b:.3f}' for b, _ in mixed[1:])}; spread {mix_spread:.3f}; F {' '.join(f'{f:.2f}' for _, f in mixed[1:])}) | gain {mix_gain:+.3f}")
    print(f"   read stream: {len(fit.sc.stream())} letters, entropy {h:.2f} (held-out text of that length {h_lang:.2f}; nulls {min(null_h):.2f} to {max(null_h):.2f}){' DEGENERATE' if degenerate else ''} | {found}")
    back, planted_gain = 0, math.nan
    ref = int(np.argmax(np.bincount(streams[0].states)))
    if plant is not None:
        back = letters_back_shift(plant, plant_geom, fit, geom, streams[0])
        right = [fit.sc.out[k] == plant["letters"][w] for k, w in enumerate(streams[0].where) if w in plant["letters"]]
        if plant_geom.names == geom.names:
            true_key = {CELL % c: a for a, cells in plant["owners"].items() for c in cells if a in table.index}
            planted_bits, planted_f = mixture.bits(streams[0], true_key, np.array(plant["shifts"]), geom)
            planted_gain = mix_null - planted_bits
            print(f"   verdict score of the planted key and shifts: {planted_bits:.3f} (F {planted_f:.2f}), gain over the nulls {planted_gain:+.3f}")
        else:
            print("   the plant's cells stand in another order than the breaker's: its key has no form in the breaker's cells, no planted score")
        print(f"   letters back: {back} of the {TOP_LETTERS} commonest; planted letters read right {sum(right) / max(1, len(right)):.0%} of {len(right)}")
        print("   planted key: " + " ".join(f"{plant_geom.names[c]}->{a}" for a, _ in Counter(plant["letters"].values()).most_common(TOP_LETTERS) for c in plant["owners"][a]))
        print("   planted shifts (to the largest class): " + " ".join(f"{(k - plant['shifts'][ref]) % plant_geom.n_turns}" for k in plant["shifts"]))
    print("   key (cell -> letter): " + " ".join(f"{c}->{fit.key.get(CELL % i) or '_'}" for i, c in enumerate(geom.names) if geom.counts[i]))
    print("   shifts (to the largest class): " + " ".join(f"{f or '-'}:{(k - fit.shifts[ref]) % geom.n_turns}" for f, k in zip([OTHER_CLASS, *classes], fit.shifts)))
    for label, t, f in (("text", text, fit), ("null 0", texts[1], nulls[0])):
        print(f"   read stream, {label}:")
        for line, decoded in zip(t[:4], f.sc.decoded_rows([0, 1, 2, 3])):
            print(f"      {' '.join(f'{fr}|{c}|{bk}' for fr, c, bk in zip(line.fronts, line.cores, line.backs))}")
            print(f"      -> {decoded}")
        print(f"      lines 1 to 12 read: {' / '.join(f.sc.decoded_rows(list(range(12))))}"[:400])
    sys.stdout.flush()
    return mix_gain, mix_spread, back, degenerate, planted_gain


def diversity(stream: list[str], lang: Language) -> tuple[float, float, bool]:
    """
    The unigram entropy of the letters read and of as many letters of held-out text; degenerate (a key collapsed
    on a few letters) when the read letters fall 0.3 bits or more below it, or fewer than 50 letters are read.
    """
    if len(stream) < 50:
        return 0.0, 0.0, True
    h, h_lang = entropy(stream), entropy(lang.control(len(stream), random.Random(1)))
    return h, h_lang, h < h_lang - 0.3


def entropy(stream: list[str]) -> float:
    counts = Counter(stream)
    n = sum(counts.values())
    return -sum(k / n * math.log2(k / n) for k in counts.values())


def letters_back_shift(plant: dict, plant_geom: Geometry, fit: Fit, geom: Geometry, stream: Stream) -> int:
    """
    How many of the TOP_LETTERS commonest planted letters the found key and shifts read off every one of their
    planted cells in the largest class: the core the plant writes there, read in the breaker's cells.
    """
    top = [c for c, _ in Counter(plant["letters"].values()).most_common(TOP_LETTERS)]
    s = int(np.argmax(np.bincount(stream.states)))

    def read(core: str) -> str | None:
        cell = geom.cell_of.get(core)
        return None if cell is None else fit.key.get(CELL % int(geom.back[fit.shifts[s], cell]))

    return sum(all(read(plant_geom.writes[plant_geom.forward(plant["shifts"][s], cell)]) == letter for cell in plant["owners"][letter]) for letter in top)


def corpus_lines(hand: str | None, pages: frozenset[str] | None, reading: Reading, min_words: int) -> list[Line]:
    """
    The paragraph lines through corpus (the reading in force: RemoteFox's pages from the scan with --reading
    remotefox, ZL elsewhere): no f57v, no word with ?, lines of `min_words` words and more, every word cut by
    `reading`, the cores chosen over the whole sample (as manuscript_lines).
    """
    raw = []
    for paragraph in corpus.paragraph_tokens(hands=hand, pages=pages):
        for line in paragraph:
            if line[0].page == "f57v":
                continue
            words = ["".join(w) for token in line for w in corpus.words_of(token, ())]
            words = [w for w in words if "?" not in w and canon.GLYPHS.findall(w)]
            if len(words) >= min_words:
                raw.append((line[0].page, line[0].hand, [parse_word(w, reading) for w in words]))
    cores = iter(choose_cores([p for _, _, ps in raw for p in ps]))
    return [Line(name, h, [p.front for p in ps], [next(cores) for _ in ps], [p.back for p in ps]) for name, h, ps in raw]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--variant", choices=VARIANTS, default="cap1")
    p.add_argument("--lang", default="latin")
    p.add_argument("--hand", default="23")
    p.add_argument("--check", action="store_true", help="run the control (plants F 0.3 and 0.5, the shuffled manuscript) instead of the manuscript")
    p.add_argument("--check-part", choices=("all", *dict.fromkeys(CHECK_PARTS + SHIFT_F + SHIFT_PARTS)), default="all", help="one part of the control only (a piece of the queue's size); plant40, plant60, plant70 and plant85 are parts of shift's control only")
    p.add_argument("--core", choices=("he", "h"), default="he", help="he: the runs of e next to the high signs belong to the core; h: to the frames")
    p.add_argument("--sh-core", choices=("yes", "no"), default="yes", help="a bench with s, r or d written into it (sh) bears a core as a high sign does")
    p.add_argument("--no-high", choices=("erun", "empty"), default="erun", help="the core of a word without a high sign: its first run of e, or empty")
    p.add_argument("--merge-pf", action="store_true")
    p.add_argument("--strip-q", action="store_true")
    p.add_argument("--place-cap", type=int, default=8, help="places in the line from this one on are one place of the null")
    p.add_argument("--classes", type=int, default=None, help="frame and shift: the commonest classes - 1 front frames, the rest one class (default 8, shift 17)")
    p.add_argument("--order", choices=ORDERS, default="row", help="shift: the cells (axis I): a cycle of cores by the place of the core's sign on the row of seventeen or on ring 3, or the lattice sign x number of e; fixed: cap1 (one key, no turn) in the same frame, verdict and null")
    p.add_argument("--plant-order", choices=("same", "shuffled"), default="same", help="shift --check: the plant's cells in the breaker's order, or in an order drawn at random (the control of the order)")
    p.add_argument("--homophones", type=int, default=1, help="shift: cells a letter may sit on at most, in the plant and in the key (canon 5: 1, a homophone the wheel does not show is the breaker's freedom)")
    p.add_argument("--pages", type=lambda v: frozenset(v.split(",")), default=None, help="shift: these pages (comma separated) instead of --hand")
    p.add_argument("--min-words", type=int, default=5, help="shift: lines of this many words and more")
    p.add_argument("--inventory", type=int, default=120, help="unit: core symbols of their own, the rest RARE")
    p.add_argument("--moves", type=int, default=400000)
    p.add_argument("--draws", type=int, default=4)
    p.add_argument("--freq-cost", type=float, default=None, help="price in bits per letter for letter frequencies away from the language's (lamac); default 0.3 for cap2 and unit, 0 otherwise")
    p.add_argument("--tie-cost", type=float, default=0.5, help="frame: price of a class's cell that differs from the commonest, in letters")
    p.add_argument("--job", default=None, help="the job's name (status, checkpoint); default ramstav_[check_]<variant>_<lang>")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    p.add_argument("--no-status", action="store_true", help="write no status (a try, a local check)")
    args = p.parse_args()
    if args.no_status:
        args.status_dir = None
    if args.check_part in set(SHIFT_F) - set(CHECK_PARTS) and args.variant != "shift":
        p.error(f"--check-part {args.check_part} is not a part of the {args.variant} control")
    if args.classes is None:
        args.classes = 17 if args.variant == "shift" else 8
    args.cap = args.homophones if args.variant == "shift" else 1 if args.variant in ("cap1", "frame") else 2
    args.bench, args.restarts, args.null, args.control_draws, args.part, args.phase, args.seed = "sign", 1, "random", args.draws, "all", None, None
    if args.freq_cost is None:
        args.freq_cost = 0.3 if args.variant in ("cap2", "unit") else 0.0
    if args.variant != "frame":
        args.tie_cost = 0.0
    sample = "" if args.variant != "shift" else f"_{args.order}" + ("" if args.homophones == 1 else f"_h{args.homophones}") + ("" if args.plant_order == "same" else "_pshuf") + (f"_p{'-'.join(sorted(args.pages))}" if args.pages else "" if args.hand == "23" else f"_h{args.hand}")
    args.job = args.job or f"ramstav_{'check_' if args.check else ''}{args.variant}{sample}_{args.lang}" + ("" if not args.check or args.check_part == "all" else f"_{args.check_part}")
    return args


def word_units(word: str, merge_pf: bool, strip_q: bool) -> list[tuple[tuple[str, ...], ...]]:
    """The units of a word as written (EVA) in the wheel's alphabet, every unit its readings (canon_alphabet)."""
    units = canon.unit_readings(word, merge_pf=merge_pf)
    if strip_q and units and units[0] == (("q",),):
        units = units[1:]
    return units


def unit_kind(readings: tuple[tuple[str, ...], ...]) -> str:
    """high (a gallows in some reading), bench (a bench with s, r or d written into it), e (only e), other."""
    if any(g in HIGH for r in readings for g in r):
        return "high"
    if all(set(r) == {"e"} for r in readings):
        return "e"
    if len(readings) > 1 and all(len(r) == 3 and r.count("e") == 2 and set(r) - {"e"} <= BENCH_SIGNS for r in readings):
        return "bench"
    return "other"


def core_span(kinds: list[str], core: str, sh_core: bool, no_high: str) -> tuple[int, int] | None:
    """The units [lo, hi) of the core (see Word in the module), None for an empty core."""
    bearers = [i for i, k in enumerate(kinds) if k == "high" or (sh_core and k == "bench")]
    if bearers:
        lo, hi = bearers[0], bearers[-1] + 1
        if core == "he":
            while lo > 0 and kinds[lo - 1] == "e":
                lo -= 1
            while hi < len(kinds) and kinds[hi] == "e":
                hi += 1
        return lo, hi

    if no_high == "erun" and "e" in kinds:
        lo = kinds.index("e")
        hi = lo + 1
        while hi < len(kinds) and kinds[hi] == "e":
            hi += 1
        return lo, hi
    return None


def spelled(units: list[tuple[tuple[str, ...], ...]]) -> str:
    """Units in their canonical reading as one string."""
    return "".join(g for readings in units for g in readings[0])


def core_readings(units: list[tuple[tuple[str, ...], ...]]) -> list[str]:
    """Every reading of a core span as a string, the canonical first, no repeats."""
    out = []
    for choice in itertools.product(*units):
        s = "".join(g for r in choice for g in r)
        if s not in out:
            out.append(s)
    return out


@dataclass(frozen=True)
class Reading:
    """How a word is cut (the command line's --core, --sh-core, --no-high, --merge-pf, --strip-q)."""

    core: str = "he"
    sh_core: bool = True
    no_high: str = "erun"
    merge_pf: bool = False
    strip_q: bool = False


@dataclass(frozen=True)
class Parsed:
    """A word as front frame + core + back frame; `cores` all readings of the core (the canonical first)."""

    front: str
    cores: tuple[str, ...]
    back: str


def parse_word(word: str, reading: Reading) -> Parsed:
    units = word_units(word, reading.merge_pf, reading.strip_q)
    span = core_span([unit_kind(u) for u in units], reading.core, reading.sh_core, reading.no_high)
    if span is None:
        return Parsed(spelled(units), (EMPTY,), "")

    lo, hi = span
    return Parsed(spelled(units[:lo]), tuple(core_readings(units[lo:hi])), spelled(units[hi:]))


def choose_cores(parsed: list[Parsed]) -> list[str]:
    """The core of every word: its only reading, or the reading the unambiguous words write most (canonical on a tie)."""
    plain = Counter(p.cores[0] for p in parsed if len(p.cores) == 1)
    return [max(p.cores, key=lambda c: plain[c]) if len(p.cores) > 1 else p.cores[0] for p in parsed]


@dataclass
class Line:
    """A paragraph line of the sample: its page, hand, and per word the front frame, core and back frame."""

    page: str
    hand: str
    fronts: list[str]
    cores: list[str]
    backs: list[str]


def manuscript_lines(hand: str, reading: Reading) -> list[Line]:
    """
    The paragraph lines of the hands (as lamac.lines_with_pages: no f57v, no word with ?, lines of 5 words and
    more), every word cut by `reading`, the cores chosen over the whole sample.
    """
    raw = []
    for page in read_pages().values():
        if page.name == "f57v" or page.hand not in set(hand):
            continue
        for line in page.lines:
            if not line.kind.startswith("P"):
                continue
            words = ["".join(w) for w in line.words if "?" not in "".join(w) and canon.GLYPHS.findall("".join(w))]
            if len(words) >= 5:
                raw.append((page.name, page.hand, [parse_word(w, reading) for w in words]))
    cores = iter(choose_cores([p for _, _, ps in raw for p in ps]))
    return [Line(name, h, [p.front for p in ps], [next(cores) for _ in ps], [p.back for p in ps]) for name, h, ps in raw]


class RamJob(lamac.Job):
    """lamac.Job named by --job, its phases those of this script, a null annealed with the draws of its text's phase."""

    def __init__(self, args: argparse.Namespace, lang: Language, drop_cost: float):
        super().__init__(args, lang, drop_cost)
        self.name = args.job
        every = SHIFT_PARTS if args.variant == "shift" else CHECK_PARTS
        parts = ([*every] if args.check_part == "all" else [args.check_part]) if args.check else ["rukopis"]
        self.parts = parts
        phases = ("states", *(f"null{k}" for k in range(args.draws)))
        bases = () if args.variant == "cap1" else tuple(f"base{p}" for p in phases)
        self.all_phases = self.phases = [f"{part}:{p}" for part in parts for pair in zip(bases or phases, phases) for p in dict.fromkeys(pair)]
        self.state["phases"] = self.all_phases

    def anneal_seeded(self, name: str, seed_name: str, items: list, n_states: int, big: set, start_keys: list[dict] | None = None) -> tuple[float, list[dict], lamac.Scorer]:
        """
        Job.anneal of phase `name` drawing the generator of phase `seed_name`. The deployed lamac.Job.anneal seeds by
        the phase's own name (lamac.chain_seed) and has no argument for another, so chain_seed is swapped for the call.
        """
        own = lamac.chain_seed
        lamac.chain_seed = lambda args, n: own(args, seed_name if n == name else n)
        try:
            return self.anneal(name, items, n_states, big, self.floor, start_keys)
        finally:
            lamac.chain_seed = own

    @contextmanager
    def settings(self, **values: float) -> Iterator[None]:
        """The job's arguments `values` (cap, freq_cost) for the phases inside, the run's own after."""
        own = {name: getattr(self.args, name) for name in values}
        vars(self.args).update(values)
        try:
            yield
        finally:
            vars(self.args).update(own)

    def verdict(self, part: str, done: list, floor: float) -> str:
        """The status file's line: the gain once the text and every null are done (lamac's verdict is about states)."""
        bits = dict(done)
        nulls = [b for n, b in done if n.startswith("null")]
        if "states" not in bits or len(nulls) < self.args.draws:
            return "\nverdict after the nulls"
        return f"\n{part}: text {bits['states']:.3f}, null {sum(nulls) / len(nulls):.3f} (spread {max(nulls) - min(nulls):.3f}), gain {sum(nulls) / len(nulls) - bits['states']:+.3f}"


if __name__ == "__main__":
    main()
