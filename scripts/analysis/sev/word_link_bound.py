"""
Can the cipher state stay fixed (or turn "once in a while") inside a page? (voynich-24, 26 Oct 2026: if the cipher
is readable and the state does not move inside a page, word -> plain letter is a function there, so by the data
processing inequality the link word -> next word cannot fall under the link letter -> next letter of the plain
text.) This puts side by side, by ONE measure and on the SAME number of tokens (10,000, the size of a hand):
  (1) the manuscript: word -> next word inside a line (so inside a page), hands 1 / 2 / 3, box.sources through
      box.control.hands (his reading where he made it, ZL elsewhere; MDL reading per type), rs_hook beside;
  (2) the bound from Latin (all texts of data/period latin_*): letter -> next letter, the letters as tokens on the
      lines of hand 2, raw (a-z), folded to the 17 places of the row, to 9 classes (pairs of neighbouring places;
      the 17 ways to pair the cycle), to 5 classes (4 neighbouring places, the letters per item of ring 1);
  (3) Latin words -> next word (texts of at least 10,000 words);
  (4) simulations: Latin (17 letters) enciphered letter by letter into whole cipher words (homophones: the
      words of hand 2 dealt round the output places and drawn by their counts, "hv", the hand's vocabulary; or 5
      words per place drawn uniformly, h5; or one, h1), the output place = (letter + state) mod 17 ("row") or
      mod 68 (a letter on one quarter of the input disc, the output read off 68 distinct places: ring 1 / the
      quarters, "ring"); the state (A) never moves, (B) moves 1 to 3 places at every page, (C) moves 1 place
      after every word, (D) 1 to 3 places at random after every word, (E) a running key from the wheel: after
      the t-th word it moves by the number of units of item t mod 51 of ring 1 (box.sources.wheel.items(1)).
The homophones cannot pull the true link under the letter link (each word determines its place, the choice is
independent: I(w; w') = I(place; place')); what they pull down is the ESTIMATE (voynich-24, second part: the
simulation measures the floor of the measure). So every simulation also gives the truth on the long sample (all
letters of the text, 100,000 where it has them, at least 29,000): "true" = the plug-in MI of the places (17 or 68
symbols) minus its in-line null, "true pg" the same given the page, "true glob" minus the null of all tokens permuted
(the plug-in bias only: the true link; under a step per word the in-line null keeps the part of the link that the
slowly moving state leaves inside a line, so "true" is what an in-line measure could see at best), "wl 10x" the word
link of the words on 100,000 tokens (texts with 100,000 letters only).

Measure  every row the same function (measure), pairs only inside a line:
           lm_gain.evaluate (F1, I171: held-out bits per word, trained on even blocks of 20 lines, tested on odd;
           class of a word = its first and last unit / letter) on whole lines: lm total = unigram - word bigram
           (all that an order-1 model with edge classes finds: the seam and beyond), lm F1 = class bigram - word
           bigram (beyond the edges; floored at 0 by the grid's lambda 0, so its null sd is often 0);
           word_link family (the plug-in MI of word_link.mutual_information, here on integer codes in numpy):
           wl = whole words on whole lines; and on the lines WITHOUT their first and last word (in the manuscript
           the line's edge words make the whole-word excess negative, -0.12 to -0.22, against +0.06 to +0.13
           without them): wl in (whole words), wl seam (whole words against the seam null), wl top (the 20
           commonest words, the rest one class), wl page (given the page: every page's MI weighted by its pairs),
           edge (the last unit of a word -> the first unit of the next: a function of each word, so a lower bound
           of I(w; w') that a small alphabet lets one estimate; for letters the letter itself).
Null     the words of every line permuted (LM_DRAWS for lm_gain, DRAWS for the rest; the same lines for the
         truth, LONG_DRAWS); wl seam: every word swapped for a word of the text with its first and last unit
         (word_link's seam null, without pages). excess = observed - null mean, z = excess / null sd.
Control  box.control: the rule registered before any measurement of this run (header with sha256): a unit
         "holds" (a word link as visible as a fixed-state cipher's) when wl in z >= 3. Checks: the never-moving
         ciphers with the hand vocabulary, row and ring, satisfy it in at least 0.9 of the texts; the in-line null
         of the row cipher in at most 0.1. Power against the whole wl in excess of the never-moving row cipher
         with the hand vocabulary (share 1).
Merges   17 places: j y -> i, v w -> u, k q -> c, x z -> s, h dropped (the 17 letters A B C D E F G I L M N O P R S
         T U of f57v_device, in alphabetical order on the row). The plain text has no word spaces (letters
         enciphered across word boundaries, as the plant). Words of the manuscript in the MDL reading of their type
         (box.control.hands), his {a|b} beyond the main spelling not used.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/sev/word_link_bound.py > word_link_bound_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import bisect
import random
import argparse
import statistics
import numpy
import lm_gain
from collections import Counter
from dataclasses import dataclass

from box import result
from box import control
from box import sources
from box.control.plant import plain_words
from box.language.link_bound import deal
from box.language.link_bound import Coded
from box.language.link_bound import FOLD17
from box.language.link_bound import trimmed
from box.language.link_bound import on_lines
from box.language.link_bound import LETTERS17
from box.language.link_bound import ROW_PLACES

COST = "heavy"
SEED = 2610
SIZE = 10_000
LONG = 100_000
READ = 30_000
LM_DRAWS = 5
DRAWS = 20
LONG_DRAWS = 3
BLOCK = 20
TOP = 20
RING_PLACES = 68
SHAPE = "hand 2"
REFERENCE = "A never row hv"
SIMULATIONS = (
    ("A never row hv", "never", "row", "hand"),
    ("B page row hv", "page", "row", "hand"),
    ("C word+1 row hv", "word", "row", "hand"),
    ("D word rnd row hv", "random", "row", "hand"),
    ("E running key row hv", "running", "row", "hand"),
    ("A never ring hv", "never", "ring", "hand"),
    ("B page ring hv", "page", "ring", "hand"),
    ("C word+1 ring hv", "word", "ring", "hand"),
    ("D word rnd ring hv", "random", "ring", "hand"),
    ("E running key ring hv", "running", "ring", "hand"),
    ("A never row h5", "never", "row", "h5"),
    ("B page row h5", "page", "row", "h5"),
    ("C word+1 row h5", "word", "row", "h5"),
    ("A never ring h5", "never", "ring", "h5"),
    ("C word+1 ring h5", "word", "ring", "h5"),
    ("A never row h1", "never", "row", "h1"),
)
HOLDS = "wl in z >= 3"
FIXED = ("A never row hv", "A never ring hv")
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        *(control.Check(f"K {name}", name, HOLDS, "at least 0.9") for name in FIXED),
        control.Check("K null", "null words in line", HOLDS, "at most 0.1"),
    ),
    power=control.Power(effect="wl in", sd="wl in null sd", reference=REFERENCE, share=1.0),
    show=("lm total", "lm F1", "wl in", "wl in z", "wl seam", "wl page", "edge", "true", "true pg", "types"),
    prediction=(
        "voynich-24 (before any run): the estimate on a hand's size with the hand's vocabulary 0.08 to 0.15 bit for a fixed\n"
        "state, not 0.005; the true link of 17 letters 0.45 to 0.50, 9 classes 0.14 to 0.16; a fixed step per word keeps ~1.1\n"
        "bit with the output off 68 places (ring 1 / quarters) and ~0.06 off the row mod 17; the running key wipes the link;\n"
        "the manuscript under the bound.\n"
        "Mine, written AFTER the looks listed under changes: the checks pass; lm_gain recovers ~1 % of the truth with the hand\n"
        "vocabulary; the manuscript holds (wl in +0.06 to +0.13, at the level of the never-moving hv row cipher, ~0.08), so the\n"
        "measure does not put the manuscript under a fixed-state cipher; beyond the seam (wl seam) the manuscript ~0; its edge\n"
        "link ~0.2 to 0.3 (the seam, I171 0.24 to 0.26): over the 9-class bound, under the 17-place one."
    ),
    changes=(
        "1. a probe on hand 2 (lm_gain.evaluate only): word bigram over a constant class 0.016 bit, class bigram over the edge\n"
        "   class 0.049 and word over it 0.000; hence lm total = unigram - word bigram over the edge class.\n"
        "2. a reduced run (stride 8, rule fb7174d8 on 'z >= 3' of the lm_gain F1): the F1 z is undefined (F1 floored at 0 by\n"
        "   lambda 0 in lm_gain.GRID, null sd 0: hand 3 NaN, hand 2 z 12 from 0.0003) and F1 saw the never-moving hv row\n"
        "   cipher in 1 of 4 texts (0.003 of a truth of 0.44): control failed. The rule moved to the word_link z.\n"
        "3. the per-page ciphers (B) left the checks: pooled over pages their true MI is 0.01 to 0.07 (a mixture of settings);\n"
        "   wl page and true pg (given the page) added.\n"
        "4. a one-text run (rule 0d32bc21 on 'wl z >= 3', whole lines): the manuscript 'no' (wl -0.13 to -0.22, z -11 to -16),\n"
        "   but wl top +0.02 to +0.04 like the hv cipher; a probe found the line's first and last words making the excess\n"
        "   negative (without them +0.058 / +0.131 / +0.066; repeated words in a line do not). The word_link family now on\n"
        "   lines without their edge words (wl on whole lines kept), the rule on wl in z; wl seam and edge added; power share\n"
        "   1.0 (was 0.25); the nulls in numpy (the same plug-in MI), lm_gain nulls 5 draws (was 10).\n"
        "5. the full run of that rule (d17a148c: holds, checks passed) printed the truth only against the in-line null; under\n"
        "   a step per word that null keeps the line-local part of the link (C ring 'true' 0.20 against log2 68 - H(step) ~1.1).\n"
        "   true glob added (all tokens permuted); nothing else changed.\n"
        "6. 30 Oct 2026 (battery, phase 3a): the hands from the battery's setting (control.hands with its transcription and\n"
        "   alphabet, rs_hook beside from the same); every row, the deal of the homophones, the encipherment and the in-line\n"
        "   null of every text from their own stream (box.control streams=\"row\"; before, one stream through the rows in order)."
    ),
)


@dataclass
class Sample:
    """What one row measures: the hand-size text with its pages, and for the truth the long text, its pages and output places."""

    short: list[list]
    pages: list[str]
    long: list[list] | None = None
    long_pages: list[str] | None = None
    places: list[list] | None = None
    long_full: bool = False


def main(argv: list[str] | None = None) -> control.Control:
    return measure_all(sources.using(), parse_args(argv).stride)[0]


def run(setting: sources.Sources) -> result.Result:
    """The battery: wl in and its z per hand, the never-moving ciphers beside, the checks."""
    control_run, verdict, banner = measure_all(setting, 1)
    numbers = []
    for h in ("1", "2", "3"):
        row = f"hand {h}"
        numbers += [
            result.Number(f"wl in {h}", result.row_value(control_run, row, "wl in"), "bitu", f"vazba slov bez okrajových slov řádku, ruka {h}"),
            result.Number(f"wl in z {h}", result.row_value(control_run, row, "wl in z"), "", f"z, ruka {h}"),
            result.Number(f"edge {h}", result.row_value(control_run, row, "edge"), "bitu", f"okraje slov (poslední → první jednotka), ruka {h}"),
            result.Number(f"lm F1 {h}", result.row_value(control_run, row, "lm F1"), "bitu", f"F1 (lm_gain), ruka {h}"),
        ]
    for name in FIXED:
        numbers.append(result.Number(f"wl in {name}", result.row_value(control_run, name, "wl in"), "bitu", f"vazba slov, šifra s pevným stavem ({name})"))
        numbers.append(result.Number(f"true {name}", result.row_value(control_run, name, "true"), "bitu", f"pravda, šifra s pevným stavem ({name})"))

    def said(key: str) -> str:
        return " / ".join(result.czech(result.row_value(control_run, f"hand {h}", key)) for h in ("1", "2", "3"))

    shares = {name: statistics.fmean(float(r.values["wl in z"]) >= 3 for r in control_run.rows if r.name == name) for name in (*FIXED, "null words in line")}
    passed = result.control_passed(verdict)
    return result.Result(
        name="word_link_bound",
        title="Vazba slov proti mezi šifry s pevným stavem",
        question="Může stav šifry uvnitř stránky stát (nebo se jen občas pohnout), když vazba slovo → slovo nesmí klesnout pod vazbu písmen otevřeného textu?",
        sentence=f"Vazba slov bez okrajových slov řádku ruce {said('wl in')} bitu (z {said('wl in z')}), latina šifrovaná s pevným stavem a homofony ze slovníku ruky {result.czech(result.row_value(control_run, FIXED[0], 'wl in'))} (pravda {result.czech(result.row_value(control_run, FIXED[0], 'true'))}); F1 rukou {said('lm F1')}; okraje slov {said('edge')}.",
        numbers=tuple(numbers),
        null=f"slova zamíchaná v řádku ({DRAWS} losů, lm_gain {LM_DRAWS})",
        check=result.Check(passed, f"šifra s pevným stavem má z ≥ 3 aspoň v 0,9 textů (řada {result.czech(shares[FIXED[0]])}, 68 míst {result.czech(shares[FIXED[1]])}), nula slov v řádku nanejvýš v 0,1 ({result.czech(shares['null words in line'])})" + (", prošla." if passed else ", neprošla."), tuple(result.Number(f"share {name}", value, "", f"podíl textů se z ≥ 3, {name}") for name, value in shares.items()), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I208",),
        reads="jedno čtení typu slova (MDL, box.control.hands), 10 000 tokenů na ruku; vedle háček r/s; latina z box.sources.corpora",
        banner=banner,
    )


def measure_all(setting: sources.Sources, stride: int) -> tuple[control.Control, control.Verdict, str]:
    hands = control.hands(SIZE, alphabet=setting.alphabet, reading=setting.transcription)
    hooked = control.hands(SIZE, alphabet=setting.hooked().alphabet, reading=setting.transcription)
    run = control.Control("word_link_bound", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*hands.values())
    print(run.header(banner))
    print(f"merges: 17 places {' '.join(LETTERS17.upper())}; " + ", ".join(f"{a}->{b or '(dropped)'}" for a, b in FOLD17.items()))
    shape = hands[SHAPE]
    print(f"tokens per row {SIZE:,}; long sample up to {LONG:,}; shape {SHAPE} ({len(shape.lines)} lines, {len(set(shape.pages))} pages)")
    key = [len(item.units) for item in sources.wheel.items(1)]
    print(f"running key (units of the {len(key)} items of ring 1): {' '.join(map(str, key))}")

    vocabulary = Counter(shape.tokens())
    layout = control.lay_out(SIZE, shape)
    pages = [s.page for s in layout]
    texts = sources.corpora.texts("latin")[::stride]
    for k, text in enumerate(texts, 1):
        words = plain_words(text.name, "latin", READ)
        raw = [c for c in "".join(words) if "a" <= c <= "z"]
        folded = [LETTERS17.index(c) for c in "".join(FOLD17.get(c, c) for c in raw)]
        layout_long = control.lay_out(min(LONG, len(folded)), shape)
        long_pages = [s.page for s in layout_long]
        full = len(folded) >= LONG

        for name, when, output, homophones in SIMULATIONS:
            places = RING_PLACES if output == "ring" else ROW_PLACES
            pools = deal(vocabulary, places, homophones, run.stream("deal", name, text.name))
            lines, place_lines = encipher(folded, layout_long, when, places, pools, key, run.stream("encipher", name, text.name))
            short = first(lines, SIZE)
            run.candidate(name, text.name, Sample(short, pages[: len(short)], lines, long_pages, place_lines, full))
            if name == REFERENCE:
                written = control.Written("plant", short, pages[: len(short)], [s.paragraph for s in layout][: len(short)])
                run.candidate("null words in line", text.name, Sample(control.null_text(written, "words in line", run.stream("null words in line", text.name)).lines, pages[: len(short)]))

        run.candidate("latin letters raw", text.name, letters_sample(raw, layout, layout_long, full))
        run.candidate("latin letters 17", text.name, letters_sample(folded, layout, layout_long, full))
        for offset in range(ROW_PLACES):
            run.candidate("latin 9 classes", text.name, letters_sample([(i - offset) % ROW_PLACES // 2 for i in folded], layout, layout_long, full))
            run.candidate("latin 5 classes", text.name, letters_sample([(i - offset) % ROW_PLACES // 4 for i in folded], layout, layout_long, full))
        if len(words) >= SIZE:
            whole = control.lay_out(len(words), shape)
            run.candidate("latin words", text.name, Sample(on_lines(words, layout), pages, on_lines(words, whole), [s.page for s in whole]))
        print(f"  {k}/{len(texts)} {text.name}  [{time.time() - run.started:.0f} s]", file=sys.stderr, flush=True)

    for name, hand in hands.items():
        run.manuscript(name, Sample(hand.lines, hand.pages))
    for name, hand in hooked.items():
        run.manuscript(f"{name} rs_hook", Sample(hand.lines, hand.pages), verdict=False)

    verdict = run.verdict()
    print(run.report(verdict))
    print(summary(run))
    return run, verdict, banner


def measure(sample: Sample, rng: random.Random) -> dict[str, float]:
    """The one measure of every row: lm_gain total and F1 on whole lines, the word_link family on lines without their edge words, the truth."""
    np_rng = numpy.random.default_rng(rng.randrange(2**63))
    total, f1 = lm(sample.short)
    nulls = [lm([rng.sample(line, len(line)) for line in sample.short]) for _ in range(LM_DRAWS)]
    whole = Coded(sample.short, sample.pages)
    inner_lines, inner_pages = trimmed(sample.short, sample.pages)
    inner = Coded(inner_lines, inner_pages, edges=True)
    top = top_map(inner)
    wl_whole = whole.link(np_rng, DRAWS)
    wl_in = inner.link(np_rng, DRAWS)
    out = {
        "lm total": total - statistics.fmean(t for t, _ in nulls),
        "lm F1": f1 - statistics.fmean(f for _, f in nulls),
        "wl": wl_whole[0],
        "wl z": wl_whole[2],
        "wl in": wl_in[0],
        "wl in null sd": wl_in[1],
        "wl in z": wl_in[2],
        "wl seam": inner.link(np_rng, DRAWS, null="seam")[0],
        "wl top": inner.link(np_rng, DRAWS, left_map=top, right_map=top, size=TOP + 1)[0],
        "wl page": inner.link(np_rng, DRAWS, by_page=True)[0],
        "edge": inner.link(np_rng, DRAWS, left_map=inner.last, right_map=inner.first, size=inner.edge_size)[0],
        "types": whole.size,
        "true": math.nan,
        "true pg": math.nan,
        "true glob": math.nan,
        "wl 10x": math.nan,
    }
    if sample.places is not None:
        lines, pages = trimmed(sample.places, sample.long_pages)
        places = Coded(lines, pages)
        out["true"] = places.link(np_rng, LONG_DRAWS)[0]
        out["true pg"] = places.link(np_rng, LONG_DRAWS, by_page=True)[0]
        out["true glob"] = places.link(np_rng, LONG_DRAWS, null="global")[0]
    if sample.long is not None and sample.long_full:
        lines, pages = trimmed(sample.long, sample.long_pages)
        out["wl 10x"] = Coded(lines, pages).link(np_rng, LONG_DRAWS)[0]
    return out


def lm(lines: list[list]) -> tuple[float, float]:
    """lm_gain.evaluate over blocks of BLOCK lines (even train, odd test), the edge class: (unigram - word bigram, class bigram - word bigram)."""
    blocks = [lines[i : i + BLOCK] for i in range(0, len(lines), BLOCK)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    unigram, class_bigram, word_bigram = lm_gain.evaluate(train, test, edge_class)
    return unigram - word_bigram, class_bigram - word_bigram


def edge_class(word) -> tuple:
    return (word[0], word[-1])


def top_map(coded: Coded) -> numpy.ndarray:
    """Code -> class: the TOP commonest words their own class, every other word class TOP."""
    counts = numpy.bincount(coded.tokens, minlength=coded.size)
    out = numpy.full(coded.size, TOP, dtype=numpy.int64)
    out[numpy.argsort(-counts, kind="stable")[:TOP]] = numpy.arange(min(TOP, coded.size))
    return out


def encipher(letters: list[int], layout: list, when: str, places: int, pools: list, key: list[int], rng: random.Random) -> tuple[list[list], list[list]]:
    """Every letter one cipher word of the output place (letter + state) mod places; the state steps by `when`."""
    state, t, page = 0, 0, None
    lines, place_lines = [], []
    for slot in layout:
        if slot.page != page:
            if page is not None and when == "page":
                state += rng.randint(1, 3)
            page = slot.page
        line, place_line = [], []
        for letter in letters[slot.at : slot.at + slot.length]:
            place = (letter + state) % places
            words, cumulative = pools[place]
            line.append(words[bisect.bisect_right(cumulative, rng.random() * cumulative[-1])])
            place_line.append(place)
            if when == "word":
                state += 1
            elif when == "random":
                state += rng.randint(1, 3)
            elif when == "running":
                state += key[t % len(key)]
            t += 1
        lines.append(line)
        place_lines.append(place_line)
    return lines, place_lines


def letters_sample(letters: list, layout: list, layout_long: list, full: bool) -> Sample:
    """Letters (or class numbers, as one-sign strings: the edge class of a token is the token) on the lines of the shape; they are the places of the truth."""
    letters = [x if isinstance(x, str) else chr(ord("A") + x) for x in letters]
    long = on_lines(letters, layout_long)
    return Sample(on_lines(letters, layout), [s.page for s in layout], long, [s.page for s in layout_long], long, full)


def first(lines: list[list], n: int) -> list[list]:
    out, left = [], n
    for line in lines:
        if left <= 0:
            break
        out.append(line[:left])
        left -= len(line)
    return out


def summary(run: control.Control) -> str:
    """The juxtaposition: medians over texts of every measure and of the truth, row by row."""
    keys = ("lm total", "lm F1", "wl", "wl in", "wl in z", "wl seam", "wl top", "wl page", "edge", "true glob", "true", "true pg", "wl 10x")
    out = ["", "SIDE BY SIDE (bits per token; medians over texts, manuscript rows as measured)", f"  {'row':24}" + "".join(f"{k:>9}" for k in keys)]
    for kind, name in dict.fromkeys((r.kind, r.name) for r in run.rows):
        rows = [r.values for r in run.rows if r.kind == kind and r.name == name]
        cells = [median([r[k] for r in rows]) for k in keys]
        out.append(f"  {name:24}" + "".join(f"{c:9.3f}" if math.isfinite(c) else f"{'-':>9}" for c in cells))
    return "\n".join(out)


def median(xs: list) -> float:
    finite = [float(x) for x in xs if math.isfinite(float(x))]
    return statistics.median(finite) if finite else math.nan


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test; the numbers then differ)")
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
