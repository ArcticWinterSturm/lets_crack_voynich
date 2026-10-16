"""
The gate of the reverse solver of the wheel cipher (RemoteFox, 16 Oct 2026, 03:40: "prvně ten test"). The sieve
(lamac_sito.py) runs a program forwards: a plaintext letter is an item of the start ring, the program writes a
piece of the wheel's text at the wheel's current turn. The reverse solver takes a manuscript WORD and asks which
turns can have written it: a word is explained at turn r when it is a concatenation of pieces the program can
emit at turn r (any start item, the key is unknown). One word alone explains almost anything; the constraint is
that all words of one LINE share the turn (the sieve turns the wheel once per line). Readings of a line = the
turns that explain every word of it; 0 = the program cannot have written the line with one turn.

Question  Does the manuscript's line structure carry the sharing of a turn: do the lines of the book survive the
          intersection more (or less) often than lines whose words were never written together?
Turns     the forward model's: wheel_programs.Wheel.run(prog, item, turn) on the arcs of f57v_prstence.tsv, with
          `turn` = clicks (0..16, kolo.TURNS = 17, one click = 360/68 degrees) of the inner wheel at each cut of
          the device variant (lamac_sito.CUTS): cut 2/3 only = 17 turns; 2/3 + 1/2 or 2/3 + 3/4 = 17 x 17 = 289
          turn pairs. A recipe is run with the cut variant under which the sieve ranked it.
Measure   per line, the number of surviving turns; per recipe and text: the share of lines with at least one
          reading, the median, and the distribution 0 / 1 / 2-5 / >5.
Nulls     (words) the same lines, the words shuffled across the whole text (keeps the words and the line lengths,
          breaks which words stand together); (rings) the manuscript against the wheel with the text of every ring
          shuffled among its arcs (lamac_sito.shuffled_wheel, the sieve's null).
Control   tests/test_reverzni_solver.py and --plant here: French lines enciphered by lamac_sito.encipher with the
          turn of every paragraph fixed must give their true turn in the intersection on every line.
Merged    the manuscript is corpus.lines(noise, letters, careful, merged), hands 2 and 3, language B: the words
          cut carefully and the free variants merged (t->k, f->p, sh->ch, cth->ckh, i runs -> i); every emitted
          piece goes through the same merge (corpus.glyphs_of(piece, merged=True)), so pieces and words are
          tuples of the same glyphs (ch, sh, c?h and i+ as one glyph). A piece ending in i next to one starting
          with i stays two glyphs, as in the sieve's encipher. --bench (ladder): the bench gallows ckh, cph (the
          wheel has none) stay one glyph (glyph) or become e + gallows + e per the alphabet canon, in the order
          ete, eet or tee (remotefox_abeceda.md; the order is open, TODO T2), on the manuscript (and so on both
          nulls), the planted texts and every wheel piece alike.
Decision  printed at the end of the run (see decide()).

The freedom LADDER (--ladder; RemoteFox, 16 Oct: "every degree of freedom per piece, only the turn shared along
the line"). Cut 2/3 only (17 turns), the recipes of wheel_programs_list.jsonl merged by what they emit (two
recipes with the same set of merged texts at every turn are one). Every rung is measured on the manuscript, the
null words and the null rings (the wheel of the null rings is one shuffled_wheel for the whole run), with a
planted control, and judged by separated() against both nulls.
Rung 1   one recipe for the whole text: the best single recipe of the list per text (the run above measures 25).
Rung 2   a recipe per LINE: a line's readings are the (recipe, turn) pairs that explain every word of it.
Ceiling  the ceiling of rung 3a, no annealing: the whole list per word, the turn shared along the line.
Rung 3a  a table of <= 10 recipes, one recipe of the table per WORD, the turn shared along the line; the table is
         annealed (swap a row for a recipe of the list, uniformly or one that explains a word of a failing line;
         add or remove a row). Objective: lines with >= 1 reading, ties by the median of readings, then by the
         mean over lines of the largest share of the line's words explained at one turn (a tie-breaker added
         because the first two are flat at zero from a cold start; it is the same for every text). The same
         annealer, budget and seeds run on the nulls and on a planted text.
Rung 3b  3a plus a REWRITE table of <= 10 rows applied to the manuscript word before the decomposition, annealed
         jointly with the recipe table. Rows: glyph x -> y (applied simultaneously, the first row of an x wins),
         reverse the word or one part, swap two parts, beginning X -> Y and ending X -> Y (Y empty = drop), parts
         by word_parts.split; applied in the order glyph rows, structural rows (in table order), part rewrites.
Rung 4   free per PIECE: a word is any concatenation of texts of any branch (start ring, <= 2 moves, emit) at the
         line's turn: the vocabulary ceiling of the copy model.

Run from data/:
PYTHONPATH=../scripts python ../scripts/reverzni_solver.py > reverzni_solver_run.txt
PYTHONPATH=../scripts python ../scripts/reverzni_solver.py --ladder --bench ete --rungs 1,2,ceiling,4 >> reverzni_solver_ladder_run.txt
PYTHONPATH=../scripts python ../scripts/reverzni_solver.py --ladder --bench ete --rungs 3a,3b >> reverzni_solver_ladder_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import itertools
import statistics
import numpy as np
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus
import word_parts
import lamac_sito
import lamac_kolo as kolo
import wheel_programs as wp

LAYERS = ("noise", "letters", "careful", "merged")
PROGRAMS_LIST = Path.home() / "voynich_tables" / "wheel_programs_list.jsonl"
BEST = (
    ("k2 below below whole + below facing half2", "23"),
    ("k4 next facing whole", "23"),
    ("k2 below twin whole + above next half2", "23"),
    ("k3 above prev proj_below + next opposite half2", "23"),
    ("k3 prev above proj_below", "23"),
    ("k4 quarter twin proj_below + next quarter whole", "23"),
    ("k2 below below whole + quarter opposite proj_below", "23+12"),
    ("k3 above next proj_below", "23+12"),
    ("k4 quarter whole", "23+12"),
    ("k3 below quarter proj_above + next next proj_below", "23+34"),
    ("k4 above opposite half1 + above next half2", "23+34"),
    ("k1 prev whole", "23+34"),
    ("k2 below above proj_above | facing twin proj_below", "23"),
    ("k2 below below last3 | facing below sign", "23"),
    ("k2 below proj_below", "23"),
)
BINS = ("0", "1", "2-5", ">5")
NT = kolo.TURNS
POP = np.array([i.bit_count() for i in range(1 << NT)], dtype=np.int64)
SHIFTS = np.arange(NT, dtype=np.uint32)
PARTS = ("beginning", "core", "ending")
RULE_ORDER = {"glyph": 0, "reverse": 1, "swap": 1, "beginning": 2, "ending": 2}
BENCHES = {"glyph": None, "ete": "e{}e", "eet": "ee{}", "tee": "{}ee"}
BENCH_GALLOWS = {"ckh": "k", "cph": "p"}
bench = "glyph"

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    global bench
    args = parse_args()
    bench = args.bench
    if args.ladder:
        ladder(args)
        return

    started = time.time()
    rng = random.Random(args.seed)
    wheel = wp.Wheel(kolo.load_rings())
    lines = manuscript_lines()
    if args.lines and args.lines < len(lines):
        lines = rng.sample(lines, args.lines)
    shuffled = shuffled_words(lines, random.Random(args.seed + 1))
    recipes = choose_recipes(args.recipes, random.Random(args.seed + 2))

    print(f"manuscript: {len(lines)} lines, {sum(len(line) for line in lines)} words, {len({w for line in lines for w in line})} distinct (hands 2+3, language B, careful cut, free variants merged)")
    print(
        "turn convention: wheel_programs.Wheel.run(prog, item, turn); turn = clicks 0..16 (360/68 deg each) at every cut of the variant: cut 23 = 17 turns, 23+12 / 23+34 = 289 turn pairs; one turn per line, as the sieve"
    )
    print("readings of a line = turns under which every word of the line is a concatenation of pieces the recipe emits at that turn (any start item)")
    print()

    plant_report(wheel, args.seed)
    print()

    header = f"{'recipe':<56} {'cut':<6} {'turns':>5} {'text':<11} {'words ok':>8} {'>=1':>7} {'median':>6}   " + "  ".join(f"{b:>6}" for b in BINS)
    print(header)
    print("-" * len(header))
    rows = []
    for program, cut in recipes:
        row = measure_recipe(wheel, program, cut, lines, shuffled, random.Random(args.seed + 3))
        rows.append(row)
        for text in ("book", "null words", "null rings"):
            s = row[text]
            print(
                f"{(str(program) if text == 'book' else ''):<56} {(cut if text == 'book' else ''):<6} {(row['turns'] if text == 'book' else ''):>5} {text:<11} {s.words_ok:>8.1%} {s.share:>7.1%} {s.median:>6g}   "
                + "  ".join(f"{s.bins[b]:>6.1%}" for b in BINS)
            )
        print(f"{'':<56} {'':<6} {'':>5} {'separated':<11} {verdict_of(row, len(lines))}", flush=True)

    print()
    print(decide(rows, len(lines)))
    print(f"\nruntime {time.time() - started:.0f} s")


def manuscript_lines() -> list[Line]:
    return [[expanded(w) for w in line] for line in corpus.lines(LAYERS, kind="P", hands="23", language="B")]


def merged_glyphs(piece: str) -> Word:
    """A wheel or planted text in the manuscript's glyphs: merged as the manuscript, benches expanded by --bench."""
    return expanded(corpus.glyphs_of(piece, True))


def expanded(word: Word) -> Word:
    """
    The bench gallows (ckh, cph after merging cth, cfh) as e + gallows + e in the --bench order (alphabet canon,
    remotefox_abeceda.md; the order inside is open, TODO T2); unchanged under --bench glyph.
    """
    order = BENCHES[bench]
    if order is None:
        return word

    out: list[str] = []
    for g in word:
        gallows = BENCH_GALLOWS.get(g)
        out.extend(order.format(gallows) if gallows else (g,))
    return tuple(out)


def shuffled_words(lines: list[Line], rng: random.Random) -> list[Line]:
    """The words of all lines shuffled across the text and poured back into lines of the same lengths."""
    words = [w for line in lines for w in line]
    rng.shuffle(words)
    out, at = [], 0
    for line in lines:
        out.append(words[at : at + len(line)])
        at += len(line)
    return out


def choose_recipes(n: int, rng: random.Random) -> list[tuple[wp.Program, str]]:
    """The sieve's best (by measures and by book words, with their cut) and random programs of the list (cut 23)."""
    best = [(lamac_sito.parse_program(code), cut) for code, cut in BEST]
    with PROGRAMS_LIST.open() as f:
        listed = [json.loads(line) for line in f]
    names = {str(p) for p, _ in best}
    randoms = []
    for d in rng.sample(listed, 40):
        prog = wp.Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d.get("path2") is not None else None, d.get("emit2"), d.get("join", "cat"))
        if str(prog) not in names:
            randoms.append((prog, "23"))
    n_best = min(len(best), max(0, n - 10))
    return best[:n_best] + randoms[: n - n_best]


def turns_of(cut: str) -> list[dict[tuple[int, int], int]]:
    """Every turn of the device variant as the dict wheel_programs takes: clicks at every cut."""
    cuts = lamac_sito.CUTS[cut]
    out = [{}]
    for c in cuts:
        out = [{**t, c: k} for t in out for k in range(kolo.TURNS)]
    return out


def piece_masks(wheel: wp.Wheel, program: wp.Program, turns: list) -> dict[Word, int]:
    """Every piece the program emits at any turn, merged into glyphs, with the bitmask of the turns that emit it."""
    masks: dict[Word, int] = {}
    for k, turn in enumerate(turns):
        for item in range(len(wheel.rings[program.start])):
            piece = wheel.run(program, item, turn)
            if piece:
                glyphs = merged_glyphs(piece)
                masks[glyphs] = masks.get(glyphs, 0) | (1 << k)
    return masks


def word_turns(word: Word, masks: dict[Word, int], longest: int, everything: int) -> int:
    """Bitmask of the turns under which `word` is a concatenation of emitted pieces (DP over glyph positions)."""
    reach = [0] * (len(word) + 1)
    reach[0] = everything
    for j in range(1, len(word) + 1):
        acc = 0
        for i in range(max(0, j - longest), j):
            if reach[i]:
                acc |= reach[i] & masks.get(word[i:j], 0)
        reach[j] = acc
    return reach[-1]


def line_readings(lines: list[Line], masks: dict[Word, int], n_turns: int) -> tuple[list[int], float]:
    """Surviving turns per line, and the share of words explained under at least one turn."""
    everything = (1 << n_turns) - 1
    longest = max((len(p) for p in masks), default=0)
    cache: dict[Word, int] = {}
    readings, ok, total = [], 0, 0
    for line in lines:
        acc = everything
        for w in line:
            if w not in cache:
                cache[w] = word_turns(w, masks, longest, everything)
            acc &= cache[w]
            ok += cache[w] != 0
            total += 1
        readings.append(acc.bit_count())
    return readings, ok / max(1, total)


def measure_recipe(wheel: wp.Wheel, program: wp.Program, cut: str, lines: list[Line], shuffled: list[Line], rng: random.Random) -> dict:
    turns = turns_of(cut)
    masks = piece_masks(wheel, program, turns)
    null_masks = piece_masks(lamac_sito.shuffled_wheel(wheel, rng), program, turns)
    book, book_ok = line_readings(lines, masks, len(turns))
    words, words_ok = line_readings(shuffled, masks, len(turns))
    rings, rings_ok = line_readings(lines, null_masks, len(turns))
    return {"program": str(program), "cut": cut, "turns": len(turns), "book": summary(book, book_ok), "null words": summary(words, words_ok), "null rings": summary(rings, rings_ok)}


def summary(readings: list[int], words_ok: float) -> Readings:
    n = len(readings)
    bins = {"0": 0, "1": 0, "2-5": 0, ">5": 0}
    for r in readings:
        bins["0" if r == 0 else "1" if r == 1 else "2-5" if r <= 5 else ">5"] += 1
    return Readings(share=sum(r > 0 for r in readings) / n, median=statistics.median(readings), bins={b: c / n for b, c in bins.items()}, words_ok=words_ok)


def separated(book: Readings, null: Readings, n_lines: int) -> int:
    """
    +1 / -1 when the book is apart from the null upwards / downwards, 0 when not: the share of lines with a
    reading differs by at least 2x (the larger share covering at least 20 lines), or both medians are above zero
    and differ by at least 2x.
    """
    hi, lo = max(book.share, null.share), min(book.share, null.share)
    if hi * n_lines >= 20 and hi >= 2 * lo:
        return 1 if book.share > null.share else -1
    if book.median > 0 and null.median > 0 and max(book.median, null.median) >= 2 * min(book.median, null.median):
        return 1 if book.median > null.median else -1
    return 0


def verdict_of(row: dict, n_lines: int) -> str:
    a = separated(row["book"], row["null words"], n_lines)
    b = separated(row["book"], row["null rings"], n_lines)
    word = {1: "above", -1: "below", 0: "alike"}
    both = "SEPARATED from both nulls" if a and a == b else "not separated from both"
    return f"vs null words: {word[a]}, vs null rings: {word[b]} -> {both}"


def decide(rows: list[dict], n_lines: int) -> str:
    """POSITIVE when at least 3 recipes are apart from both nulls in the same direction, NEGATIVE when none is."""
    apart = []
    for row in rows:
        a = separated(row["book"], row["null words"], n_lines)
        b = separated(row["book"], row["null rings"], n_lines)
        if a and a == b:
            apart.append((row["program"], a))
    rule = (
        "Decision rule (fixed before the run): a recipe is SEPARATED when the book differs from BOTH nulls in the same direction, "
        "by >= 2x in the share of lines with >= 1 reading (the larger share covering >= 20 lines) or >= 2x in the median (both > 0). "
        "POSITIVE: >= 3 recipes separated. NEGATIVE: no recipe separated. Otherwise WEAK."
    )
    names = "; ".join(f"{p} ({'above' if d > 0 else 'below'})" for p, d in apart) or "none"
    word = "POSITIVE" if len(apart) >= 3 else "NEGATIVE" if not apart else "WEAK"
    return f"{rule}\nSeparated recipes: {len(apart)} of {len(rows)}: {names}\nDECISION: {word}"


def plant_report(wheel: wp.Wheel, seed: int) -> None:
    """The planted positive control on a few known programs (cut 23)."""
    for code in ("k2 below proj_below", "k4 next facing whole", "k3 prev above proj_below"):
        program = lamac_sito.parse_program(code)
        lines, truth = planted_lines(wheel, program, 7, n_words=600, seed=seed)
        turns = turns_of("23")
        masks = piece_masks(wheel, program, turns)
        everything = (1 << len(turns)) - 1
        longest = max(len(p) for p in masks)
        found, sizes = 0, []
        for line, true_turn in zip(lines, truth):
            acc = everything
            for w in line:
                acc &= word_turns(w, masks, longest, everything)
            found += bool(acc >> true_turn & 1)
            sizes.append(acc.bit_count())
        print(
            f"PLANT {code}: true turn among the readings in {found} of {len(lines)} lines; readings per planted line median {statistics.median(sizes):g}, exactly one {sum(s == 1 for s in sizes)} lines"
        )


def planted_lines(wheel: wp.Wheel, program: wp.Program, offset: int, n_words: int, seed: int) -> tuple[list[Line], list[int]]:
    """
    Old French enciphered by lamac_sito.encipher with its key by use and every paragraph starting at turn
    `offset` (the k-th line of a paragraph turns offset + k, as the sieve turns): the lines, merged as the
    manuscript, and the true turn of each.
    """
    rng = random.Random(seed)
    plain = lamac_sito.plain_words(lamac_sito.Language("ofr", "medieval"), n_words, rng)
    key = lamac_sito.keys_for(wheel, program, plain, 0, rng)[0]
    text = lamac_sito.encipher(wheel, program, lamac_sito.CUTS["23"], plain, key, FixedOffset(offset), pieces=lamac_sito.Pieces(wheel, program, convert=False))
    shape = encipher_shape(len(plain))
    if [len(p) for p in text] != [len(p) for p in shape[: len(text)]]:
        raise ValueError("encipher dropped a line: the true turns of the planted lines are unknown")

    lines, truth = [], []
    for paragraph in text:
        for k, line in enumerate(paragraph):
            lines.append([merged_glyphs("".join(w)) for w in line])
            truth.append((offset + k) % kolo.TURNS)
    return lines, truth


def encipher_shape(n_words: int) -> list[list[int]]:
    """The paragraph and line shape encipher fills with n_words words."""
    out, at = [], 0
    for paragraph in lamac_sito.metrics.shape_of_b():
        if at >= n_words:
            break
        out.append([])
        for size in paragraph:
            if at >= n_words:
                break
            out[-1].append(size)
            at += size
    return out


def ladder(args) -> None:
    """The freedom ladder (see the module docstring)."""
    started = time.time()
    rungs = set(args.rungs.split(","))
    wheel = wp.Wheel(kolo.load_rings())
    null_wheel = lamac_sito.shuffled_wheel(wheel, random.Random(args.seed + 4))
    lines = manuscript_lines()
    if args.lines and args.lines < len(lines):
        lines = random.Random(args.seed).sample(lines, args.lines)
    texts = {"book": lines, "null words": shuffled_words(lines, random.Random(args.seed + 1))}
    listed = listed_programs(args.list_size, random.Random(args.seed + 2))
    plants = planted_texts(wheel, listed, args.seed)

    print(f"LADDER, rungs {','.join(sorted(rungs))}; manuscript {len(lines)} lines{' (random subsample, seed ' + str(args.seed) + ')' if args.lines else ''}, {sum(len(x) for x in lines)} words, {len({w for x in lines for w in x})} distinct")
    print(f"recipes: {len(listed)} of {PROGRAMS_LIST.name}; cut 2/3 only, {kolo.TURNS} turns; one turn per line; free variants merged in words and pieces")
    shape = "one glyph" if BENCHES[bench] is None else f"{expanded(('ckh',))} / {expanded(('cph',))}"
    print(f"bench gallows ckh / cph (--bench {bench}): {shape}, in the manuscript, the nulls, the planted texts and the wheel's pieces")
    for name, plant in plants.items():
        print(f"planted {name}: {len(plant.lines)} lines, {sum(len(x) for x in plant.lines)} words; {plant.note}")
    print()

    rows: dict[str, dict[str, Readings]] = {}
    real, null = None, None
    if rungs & {"1", "2", "ceiling", "3a", "3b"}:
        universe = sorted({w for text in [lines, *(p.lines for p in plants.values())] for line in text for w in line})
        real = timed("recipe pool, wheel", lambda: RecipePool(wheel, listed, substrings(universe)))
        null = timed("recipe pool, null rings", lambda: RecipePool(null_wheel, listed, substrings(sorted({w for x in lines for w in x}))))
        real_texts = {**texts, "plant 2": plants["2"].lines}
        truths = {"plant 2": [(real.of_listed[r], t) for r, t in zip(plants["2"].recipes, plants["2"].turns)]}
        ex_real = timed("explain words, wheel", lambda: explain(real, universe, real_texts, truths, args.block))
        ex_null = timed("explain words, null rings", lambda: explain(null, sorted({w for x in lines for w in x}), {"null rings": lines}, {}, args.block))
        print(f"recipes merged by emitted texts: {len(real.programs)} (wheel), {len(null.programs)} (null rings); (word, recipe) pairs that explain: {ex_real.n_pairs} / {ex_null.n_pairs}")
        print()
        by_text = {"book": (ex_real, lines), "null words": (ex_real, texts["null words"]), "null rings": (ex_null, lines)}

    if "1" in rungs:
        rows["1 one recipe per text (best of the list)"] = rung_one(by_text, wheel, args.seed)
    if "2" in rungs:
        rows["2 recipe per line"] = rung_two(ex_real, ex_null, plants["2"])
    if "ceiling" in rungs:
        rows["3a ceiling: the whole list per word"] = rung_ceiling(by_text)
    if "3a" in rungs:
        rows["3a <= 10 recipes per word, annealed"] = rung_three(by_text, {"book": real, "null words": real, "null rings": null}, plants["3a"], real, ex_real, args.steps, args.seed, rewrite=False)
    if "3b" in rungs:
        rows["3b 3a + <= 10 rewrite rows, annealed"] = rung_three(by_text, {"book": real, "null words": real, "null rings": null}, plants["3b"], real, ex_real, args.steps_3b, args.seed, rewrite=True)
    if "4" in rungs:
        rows["4 free per piece"] = rung_four(wheel, null_wheel, texts, lines, plants)

    print_ladder(rows, len(lines))
    print(f"\nruntime {time.time() - started:.0f} s")


def timed(what: str, make):
    t = time.time()
    out = make()
    print(f"  [{what}: {time.time() - t:.0f} s]", flush=True)
    return out


def listed_programs(n: int, rng: random.Random) -> list[wp.Program]:
    """The recipe list, or a random subsample of n recipes of it."""
    with PROGRAMS_LIST.open() as f:
        listed = [json.loads(line) for line in f]
    if n and n < len(listed):
        listed = rng.sample(listed, n)
    return [wp.Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d.get("path2") is not None else None, d.get("emit2"), d.get("join", "cat")) for d in listed]


def planted_texts(wheel: wp.Wheel, listed: list[wp.Program], seed: int) -> dict[str, Planted]:
    """
    Old French enciphered for the planted controls of rungs 2 to 4, a fixed turn per line (paragraph offset 7,
    one click per line): "2" a recipe of the list drawn per line; "3a" a planted table of 10 recipes, one drawn
    per word; "3b" the 3a cipher rewritten by the inverse of a planted rewrite table (two glyph swaps, reversal
    of the word, beginnings o- and y- swapped), so that the planted table read forwards restores the cipher.
    """
    rng = random.Random(seed + 10)
    plain = lamac_sito.plain_words(lamac_sito.Language("ofr", "medieval"), 600, rng)
    keys = planted_keys(wheel, plain, rng)
    two = encipher_planted(wheel, listed, plain, keys, lambda: rng.randrange(len(listed)), lambda r: r)
    two.note = "a recipe of the list drawn per line"
    table = rng.sample(range(len(listed)), 10)
    three = encipher_planted(wheel, listed, plain, keys, lambda: None, lambda _: rng.choice(table))
    three.recipes = table
    three.note = "10 planted recipes, one drawn per word"

    glyphs = Counter(g for line in three.lines for w in line for g in w if g not in ("o", "y"))
    a, b, c, d = [g for g, _ in glyphs.most_common(4)]
    rules = (("glyph", a, b), ("glyph", b, a), ("glyph", c, d), ("glyph", d, c), ("reverse", "word", ""), ("beginning", ("o",), ("y",)), ("beginning", ("y",), ("o",)))
    encode = (("beginning", ("o",), ("y",)), ("beginning", ("y",), ("o",)))
    swaps = (("glyph", a, b), ("glyph", b, a), ("glyph", c, d), ("glyph", d, c))
    lines = [[rewrite(rewrite(rewrite(w, encode), (("reverse", "word", ""),)), swaps) for w in line] for line in three.lines]
    rewritten = Planted(lines, three.turns, table, rules, "the 3a cipher rewritten by the inverse of " + "; ".join(describe_rule(r) for r in rules))
    return {"2": two, "3a": three, "3b": rewritten}


def planted_keys(wheel: wp.Wheel, plain: list[str], rng: random.Random) -> dict[int, dict[str, int]]:
    """A random key per start ring: letters by frequency onto shuffled items of the ring."""
    letters = [l for l, _ in Counter(c for w in plain for c in w).most_common()]
    keys = {}
    for ring, items in wheel.rings.items():
        order = list(range(len(items)))
        rng.shuffle(order)
        keys[ring] = dict(zip(letters, order))
    return keys


def encipher_planted(wheel: wp.Wheel, listed: list[wp.Program], plain: list[str], keys: dict, pick_line, pick_word) -> Planted:
    """Every word as the merged pieces of its letters under the recipe pick_word(pick_line()) at the line's turn."""
    turns = turns_of("23")
    out = Planted([], [], [])
    at = 0
    for paragraph in encipher_shape(len(plain)):
        for k, size in enumerate(paragraph):
            turn = (7 + k) % kolo.TURNS
            line_recipe = pick_line()
            words = []
            for word in plain[at : at + size]:
                program = listed[pick_word(line_recipe)]
                glyphs: tuple[str, ...] = ()
                for letter in word:
                    item = keys[program.start].get(letter)
                    piece = wheel.run(program, item, turns[turn]) if item is not None else None
                    if piece:
                        glyphs += merged_glyphs(piece)
                if glyphs:
                    words.append(glyphs)
            at += size
            if words:
                out.lines.append(words)
                out.turns.append(turn)
                out.recipes.append(line_recipe)
    return out


def substrings(words) -> set[Word]:
    return {w[i:j] for w in words for i in range(len(w)) for j in range(i + 1, len(w) + 1)}


def explain(pool: RecipePool, words: list[Word], texts: dict[str, list[Line]], truths: dict[str, list[tuple[int, int]]], block: int) -> Explained:
    """
    For every word, the (recipe, turn) pairs under which the recipe writes it, as one big bit set per block of
    recipes (bit = recipe * 17 + turn): a word's set is the DP of word_turns over glyph positions with big ints.
    On the way, rung 2 for every text: per line the AND of its words' sets.
    """
    index = {w: k for k, w in enumerate(words)}
    longest = max(len(p) for p in pool.positions)
    n_q = len(pool.programs)
    found: list[list[np.ndarray]] = [[] for _ in words]
    stats = {name: LineStats.empty(len(lines)) for name, lines in texts.items()}
    for q0 in range(0, n_q, block):
        q1 = min(n_q, q0 + block)
        lo, hi, nbits = q0 * NT, q1 * NT, (q1 - q0) * NT
        ints = {}
        for piece, pos in pool.positions.items():
            a, b = np.searchsorted(pos, [lo, hi])
            if a < b:
                ints[piece] = int_of(pos[a:b] - lo, nbits)
        full = (1 << nbits) - 1
        word_ints = [decompose(w, ints, longest, full) for w in words]
        for k, x in enumerate(word_ints):
            if x:
                found[k].append(bits_of(x, nbits) + lo)

        turn_ints = [int_of(np.arange(q1 - q0) * NT + t, nbits) for t in range(NT)]
        for name, lines in texts.items():
            truth = truths.get(name)
            stats[name].add(lines, [word_ints[index[w]] for line in lines for w in line], full, turn_ints, q0, q1, truth)

    qs, masks = [], []
    for parts in found:
        pos = np.concatenate(parts) if parts else np.zeros(0, dtype=np.int64)
        q, t = pos // NT, pos % NT
        starts = np.flatnonzero(np.r_[True, q[1:] != q[:-1]]) if len(q) else np.zeros(0, dtype=np.int64)
        qs.append(q[starts].astype(np.int64))
        masks.append(np.bitwise_or.reduceat((1 << t).astype(np.uint32), starts) if len(q) else np.zeros(0, dtype=np.uint32))
    return Explained(words, index, qs, masks, stats, n_q, pool.programs)


def decompose(word: Word, ints: dict[Word, int], longest: int, full: int) -> int:
    """word_turns with big-int bit sets: the pairs under which `word` is a concatenation of pieces."""
    reach = [0] * (len(word) + 1)
    reach[0] = full
    last = 0
    for j in range(1, len(word) + 1):
        if j - last > longest:
            return 0
        acc = 0
        for i in range(max(0, j - longest), j):
            if reach[i]:
                m = ints.get(word[i:j])
                if m:
                    acc |= reach[i] & m
        reach[j] = acc
        if acc:
            last = j
    return reach[-1]


def int_of(bits: np.ndarray, nbits: int) -> int:
    flags = np.zeros(nbits, dtype=bool)
    flags[bits] = True
    return int.from_bytes(np.packbits(flags, bitorder="little").tobytes(), "little")


def bits_of(x: int, nbits: int) -> np.ndarray:
    raw = np.frombuffer(x.to_bytes((nbits + 7) // 8, "little"), dtype=np.uint8)
    return np.flatnonzero(np.unpackbits(raw, bitorder="little")).astype(np.int64)


def rung_one(by_text: dict, wheel: wp.Wheel, seed: int) -> dict[str, Readings]:
    """The best single recipe of the list for each text (by lines with a reading, then the median)."""
    print("RUNG 1: one recipe for the whole text, the best of the list per text")
    plant_report(wheel, seed)
    out = {}
    for name, (ex, lines) in by_text.items():
        tix = text_index(lines, ex.index)
        ptr, ids, ms = ex.by_recipe()
        buf = np.zeros(len(ex.words), dtype=np.uint32)
        best, best_key = 0, (-1, -1.0)
        for q in range(ex.n_q):
            a, b = ptr[q], ptr[q + 1]
            if a == b:
                continue
            buf[ids[a:b]] = ms[a:b]
            lm = np.bitwise_and.reduceat(buf[tix.tok], tix.starts)
            buf[ids[a:b]] = 0
            ok = int(np.count_nonzero(lm))
            key = (ok, float(np.median(POP[lm])))
            if key > best_key:
                best, best_key = q, key
        a, b = ptr[best], ptr[best + 1]
        buf[ids[a:b]] = ms[a:b]
        out[name] = readings_of(buf, tix)
        print(f"  {name:<11} best recipe {ex.pool_programs[best]}: {describe_readings(out[name])}")
    print()
    return out


def rung_two(ex_real: Explained, ex_null: Explained, plant: Planted) -> dict[str, Readings]:
    """Readings = surviving (recipe, turn) pairs per line."""
    print("RUNG 2: a recipe per line; readings of a line = (recipe, turn) pairs explaining every word")
    out = {}
    for name, stats in (("book", ex_real.stats["book"]), ("null words", ex_real.stats["null words"]), ("null rings", ex_null.stats["null rings"]), ("plant 2", ex_real.stats["plant 2"])):
        out[name] = summary(stats.pairs.tolist(), 1.0)
        turns = POP[stats.turns]
        print(
            f"  {name:<11} lines with >= 1 pair {out[name].share:.1%}; median pairs {np.median(stats.pairs):g}, median surviving turns {np.median(turns):g}, median surviving recipes {np.median(stats.recipes):g}; lines with exactly one turn {int(np.sum(turns == 1))}"
        )
    plant_stats = ex_real.stats["plant 2"]
    print(f"  plant 2: true (recipe, turn) among the readings in {int(plant_stats.truth.sum())} of {len(plant_stats.truth)} lines")
    print()
    return {k: v for k, v in out.items() if k != "plant 2"}


def rung_ceiling(by_text: dict) -> dict[str, Readings]:
    """The ceiling of rung 3a: the whole list per word, the turn shared along the line."""
    print("RUNG 3a CEILING: the whole list per word, the turn shared along the line")
    ceiling = {}
    for name, (ex, lines) in by_text.items():
        tix = text_index(lines, ex.index)
        union = np.array([np.bitwise_or.reduce(m) if len(m) else 0 for m in ex.masks], dtype=np.uint32)
        ceiling[name] = readings_of(union, tix)
        print(f"  ceiling {name:<11} {describe_readings(ceiling[name])}")
    print()
    return ceiling


def rung_three(by_text: dict, pools: dict, plant: Planted, real: RecipePool, ex_real: Explained, steps: int, seed: int, rewrite: bool) -> dict[str, Readings]:
    """The annealed table of <= 10 recipes (with rewrite rows for 3b)."""
    tag = "3b" if rewrite else "3a"
    print(f"RUNG {tag}: a table of <= 10 recipes, one per word, the turn shared along the line{' + a rewrite table of <= 10 rows' if rewrite else ''}; {steps} annealing steps per text, seed {seed}")
    plant_ex = ex_real
    tix = text_index(plant.lines, plant_ex.index)
    search = TableSearch(real, plant_ex, tix)
    table = [real.of_listed[r] for r in plant.recipes]
    W = search.word_masks(table, plant.rules)
    lm = np.bitwise_and.reduceat(W[tix.tok], tix.starts)
    true_ok = sum(int(m) >> t & 1 for m, t in zip(lm, plant.turns))
    planted_score = search.score(W)
    print(f"  plant {tag}: the planted table{' and rewrite rows' if rewrite else ''} keep the true turn in {true_ok} of {len(plant.lines)} lines; score {describe_score(planted_score)}")
    t = time.time()
    found = search.anneal(steps, random.Random(seed), rewrite)
    print(f"  plant {tag}: the cold annealer reaches {describe_score(found.score)} ({time.time() - t:.0f} s)")
    print_table(found, real)

    annealed = {}
    for name, (ex, lines) in by_text.items():
        search = TableSearch(pools[name], ex, text_index(lines, ex.index))
        t = time.time()
        found = search.anneal(steps, random.Random(seed), rewrite)
        annealed[name] = readings_of(found.W, search.tix)
        print(f"  {name:<11} annealed: {describe_score(found.score)}; {describe_readings(annealed[name])} ({time.time() - t:.0f} s)")
        print_table(found, pools[name])
    print()
    return annealed


def print_table(found: Found, pool: RecipePool) -> None:
    for q in found.table:
        print(f"      recipe  {pool.programs[q]}")
    for rule in found.rules:
        print(f"      rewrite {describe_rule(rule)}")


def rung_four(wheel: wp.Wheel, null_wheel: wp.Wheel, texts: dict, lines: list[Line], plants: dict[str, Planted]) -> dict[str, Readings]:
    """Words as concatenations of any branch's texts at the line's turn; the vocabulary ceiling."""
    print("RUNG 4: free per piece; a word is any concatenation of texts of any branch (start ring, <= 2 moves, emit) at the line's turn")
    out = {}
    real = timed("all branch texts, wheel", lambda: branch_vocabulary(wheel))
    null = timed("all branch texts, null rings", lambda: branch_vocabulary(null_wheel))
    for name, masks in (("wheel", real), ("null rings", null)):
        every = sum(m == (1 << NT) - 1 for m in masks.values())
        sizes = [sum(m >> t & 1 for m in masks.values()) for t in range(NT)]
        print(f"  {name}: {len(masks)} distinct texts, {every} written at every turn, {len(masks) - every} only at some; per turn {min(sizes)} to {max(sizes)}")
    for name, text, masks in (("book", lines, real), ("null words", texts["null words"], real), ("null rings", lines, null), ("plant 3a", plants["3a"].lines, real), ("plant 2", plants["2"].lines, real)):
        cache: dict[Word, int] = {}
        readings, ok, total = [], 0, 0
        longest = max(len(p) for p in masks)
        for line in text:
            acc = (1 << NT) - 1
            for w in line:
                if w not in cache:
                    cache[w] = word_turns(w, masks, longest, (1 << NT) - 1)
                acc &= cache[w]
                ok += cache[w] != 0
                total += 1
            readings.append(acc.bit_count())
        distinct = sum(cache[w] != 0 for w in cache) / len(cache)
        everywhere = sum(m == (1 << NT) - 1 for m in cache.values()) / max(1, sum(m != 0 for m in cache.values()))
        r = summary(readings, ok / total)
        if name in ("book", "null words", "null rings"):
            out[name] = r
        print(f"  {name:<11} vocabulary ceiling: {r.words_ok:.1%} of words ({distinct:.1%} of distinct words) are concatenations of wheel texts, {everywhere:.1%} of those at all {NT} turns; {describe_readings(r)}")
    print()
    return out


def branch_vocabulary(wheel: wp.Wheel) -> dict[Word, int]:
    """Every text of every branch (start ring, path of <= 2 moves, emit) and start item, with its turn mask."""
    turns = turns_of("23")
    paths = [()] + [p for n in range(1, wp.MAX_PATH + 1) for p in itertools.product(wp.MOVES, repeat=n)]
    masks: dict[Word, int] = {}
    for start in (1, 2, 3, 4):
        for path in paths:
            for emit in wp.EMITS:
                for k, turn in enumerate(turns):
                    for item in range(len(wheel.rings[start])):
                        piece = wheel.branch(start, item, path, emit, turn)
                        if piece:
                            g = merged_glyphs(piece)
                            masks[g] = masks.get(g, 0) | (1 << k)
    return masks


def print_ladder(rows: dict[str, dict[str, Readings]], n_lines: int) -> None:
    print("THE LADDER (share of lines with >= 1 reading; median readings: turns, at rung 2 (recipe, turn) pairs)")
    print(f"{'rung':<44} {'book':>16} {'null words':>16} {'null rings':>16}   verdict")
    for rung, row in rows.items():
        cells = "".join(f" {row[t].share:>8.1%} / {row[t].median:<5g}" for t in ("book", "null words", "null rings"))
        print(f"{rung:<44}{cells}   {verdict_of(row, n_lines)}")
    print()
    print(
        "Decision rule (fixed before the run): a rung is SEPARATED when the book differs from BOTH nulls in the same direction, by >= 2x in the "
        "share of lines with >= 1 reading (the larger share covering >= 20 lines) or by >= 2x in the median (both > 0); for 3a and 3b the annealed tables are compared."
    )
    apart = [rung for rung, row in rows.items() if "SEPARATED" in verdict_of(row, n_lines)]
    print(f"Separated rungs: {', '.join(apart) or 'none'}")


def text_index(lines: list[Line], index: dict[Word, int]) -> TextIndex:
    tok = np.array([index[w] for line in lines for w in line], dtype=np.int64)
    sizes = np.array([len(line) for line in lines], dtype=np.int64)
    starts = np.r_[0, np.cumsum(sizes)[:-1]]
    return TextIndex(tok, starts, sizes, np.unique(tok))


def readings_of(word_masks: np.ndarray, tix: TextIndex) -> Readings:
    tm = word_masks[tix.tok]
    lm = np.bitwise_and.reduceat(tm, tix.starts)
    return summary(POP[lm].tolist(), float(np.count_nonzero(tm)) / len(tm))


def describe_readings(r: Readings) -> str:
    return f"words explained {r.words_ok:.1%}, lines with >= 1 reading {r.share:.1%}, median {r.median:g}, bins " + " ".join(f"{b} {r.bins[b]:.1%}" for b in BINS)


def describe_score(score: tuple[int, float, float]) -> str:
    ok, median, consistency = score
    return f"{ok} lines with >= 1 reading, median {median:g}, mean best-turn share of a line's words {consistency:.3f}"


def rewrite(word: Word, rules) -> Word:
    """The rewrite rows applied to a word: glyph rows together, then structural rows in order, then part rewrites."""
    if not rules:
        return word
    subst = {}
    for kind, a, b in rules:
        if kind == "glyph":
            subst.setdefault(a, b)
    if subst:
        word = tuple(subst.get(g, g) for g in word)
    for kind, a, b in rules:
        if kind == "reverse":
            word = word[::-1] if a == "word" else rebuilt(word, {a: lambda p: p[::-1]})
        elif kind == "swap":
            parts = dict(zip(PARTS, word_parts.split(word)))
            parts[a], parts[b] = parts[b], parts[a]
            word = parts["beginning"] + parts["core"] + parts["ending"]
    begins = [(a, b) for kind, a, b in rules if kind == "beginning"]
    ends = [(a, b) for kind, a, b in rules if kind == "ending"]
    if begins or ends:
        p, c, e = word_parts.split(word)
        p = next((y for x, y in begins if x == p), p)
        e = next((y for x, y in ends if x == e), e)
        word = p + c + e
    return word


def rebuilt(word: Word, change: dict) -> Word:
    parts = dict(zip(PARTS, word_parts.split(word)))
    for name, f in change.items():
        parts[name] = f(parts[name])
    return parts["beginning"] + parts["core"] + parts["ending"]


def describe_rule(rule) -> str:
    kind, a, b = rule
    if kind == "glyph":
        return f"glyph substitution {a} -> {b}"
    if kind == "reverse":
        return f"reverse the {a}"
    if kind == "swap":
        return f"swap {a} <-> {b}"
    x, y = "".join(a) or "(none)", "".join(b)
    if kind == "beginning":
        return f"drop beginning {x}-" if not y else f"beginning {x}- -> {y}-"
    return f"drop ending -{x}" if not y else f"ending -{x} -> -{y}"


def random_rule(rng: random.Random, alphabet: list[str], beginnings: list[Word], endings: list[Word]):
    kind = rng.choice(("glyph", "glyph", "reverse", "swap", "beginning", "ending"))
    if kind == "glyph":
        a, b = rng.sample(alphabet, 2)
        return ("glyph", a, b)
    if kind == "reverse":
        return ("reverse", rng.choice(("word", *PARTS)), "")
    if kind == "swap":
        a, b = rng.sample(PARTS, 2)
        return ("swap", a, b)
    options = beginnings if kind == "beginning" else endings
    a, b = rng.sample(options, 2)
    return (kind, a, b)


class RecipePool:
    """
    The recipes of the list merged by what they emit (the set of merged texts at every turn); for each distinct
    recipe q and turn t, the texts it writes are indexed at bit q * 17 + t, restricted to the wanted texts
    (substrings of the words that will be explained).
    """

    def __init__(self, wheel: wp.Wheel, listed: list[wp.Program], wanted: set[Word]):
        self.wheel = wheel
        self.turns = turns_of("23")
        self.branches: dict[tuple, list[list[str | None]]] = {}
        self.glyphs: dict[str, Word] = {}
        self.mask_cache: dict[int, tuple[dict[Word, int], int]] = {}
        self.programs: list[wp.Program] = []
        self.of_listed: list[int] = []
        seen: dict[int, int] = {}
        positions: dict[Word, list[int]] = {}
        for program in listed:
            sets = tuple(frozenset(p for p in row if p) for row in self.pieces(program))
            if not any(sets):
                self.of_listed.append(-1)
                continue
            key = hash(sets)
            if key not in seen:
                q = seen[key] = len(self.programs)
                self.programs.append(program)
                for t, texts in enumerate(sets):
                    for p in texts:
                        if p in wanted:
                            positions.setdefault(p, []).append(q * NT + t)
            self.of_listed.append(seen[key])
        self.positions = {p: np.array(v, dtype=np.int64) for p, v in positions.items()}

    def pieces(self, program: wp.Program) -> list[list[Word | None]]:
        """Per turn, per start item, the merged text the recipe writes (as Wheel.run)."""
        first = self.branch(program.start, program.path1, program.emit1)
        if program.path2 is None:
            rows = first
        else:
            second = self.branch(program.start, program.path2, program.emit2)
            if program.join == "or":
                rows = [[a or b for a, b in zip(r1, r2)] for r1, r2 in zip(first, second)]
            else:
                rows = [[a + b if a and b else None for a, b in zip(r1, r2)] for r1, r2 in zip(first, second)]
        return [[self.merged(p) if p else None for p in row] for row in rows]

    def branch(self, start: int, path: tuple[str, ...], emit: str) -> list[list[str | None]]:
        key = (start, path, emit)
        if key not in self.branches:
            self.branches[key] = [[self.wheel.branch(start, i, path, emit, turn) for i in range(len(self.wheel.rings[start]))] for turn in self.turns]
        return self.branches[key]

    def merged(self, piece: str) -> Word:
        if piece not in self.glyphs:
            self.glyphs[piece] = merged_glyphs(piece)
        return self.glyphs[piece]

    def masks(self, q: int) -> tuple[dict[Word, int], int]:
        """Text -> turn mask of recipe q, and its longest text, for word_turns."""
        if q not in self.mask_cache:
            masks: dict[Word, int] = {}
            for t, row in enumerate(self.pieces(self.programs[q])):
                for p in row:
                    if p:
                        masks[p] = masks.get(p, 0) | (1 << t)
            self.mask_cache[q] = (masks, max(len(p) for p in masks))
        return self.mask_cache[q]


class TableSearch:
    """Annealing of a table of <= 10 recipes (and, for 3b, <= 10 rewrite rows) on one text."""

    def __init__(self, pool: RecipePool, ex: Explained, tix: TextIndex):
        self.pool = pool
        self.ex = ex
        self.tix = tix
        self.ptr, self.ids, self.ms = ex.by_recipe()
        self.cache: dict[tuple[Word, int], int] = {}
        words = [ex.words[k] for k in tix.ids]
        self.alphabet = sorted({g for w in words for g in w})
        self.beginnings = sorted({word_parts.split(w)[0] for w in words})
        self.endings = sorted({word_parts.split(w)[2] for w in words})
        self.line_of_token = np.repeat(np.arange(len(tix.sizes)), tix.sizes)

    def word_masks(self, table: list[int], rules) -> np.ndarray:
        W = np.zeros(len(self.ex.words), dtype=np.uint32)
        for q in table:
            a, b = self.ptr[q], self.ptr[q + 1]
            W[self.ids[a:b]] |= self.ms[a:b]
        if rules:
            for k in self.tix.ids:
                w = self.ex.words[k]
                r = rewrite(w, rules)
                if r != w:
                    W[k] = self.table_mask(r, table)
        return W

    def table_mask(self, word: Word, table: list[int]) -> int:
        acc = 0
        for q in table:
            key = (word, q)
            if key not in self.cache:
                self.cache[key] = self.recipe_mask(word, q)
            acc |= self.cache[key]
        return acc

    def recipe_mask(self, word: Word, q: int) -> int:
        if not word:
            return 0
        k = self.ex.index.get(word)
        if k is not None:
            qs = self.ex.qs[k]
            j = int(np.searchsorted(qs, q))
            return int(self.ex.masks[k][j]) if j < len(qs) and qs[j] == q else 0
        masks, longest = self.pool.masks(q)
        return word_turns(word, masks, longest, (1 << NT) - 1)

    def score(self, W: np.ndarray) -> tuple[int, float, float]:
        tm = W[self.tix.tok]
        lm = np.bitwise_and.reduceat(tm, self.tix.starts)
        per_turn = np.add.reduceat(((tm[:, None] >> SHIFTS) & 1).astype(np.int32), self.tix.starts, axis=0)
        consistency = float((per_turn.max(axis=1) / self.tix.sizes).mean())
        return int(np.count_nonzero(lm)), float(np.median(POP[lm])), consistency

    def anneal(self, steps: int, rng: random.Random, rewrite_rows: bool) -> Found:
        n_q = self.ex.n_q
        table = rng.sample(range(n_q), 10)
        rules: tuple = ()
        W = self.word_masks(table, rules)
        score = self.score(W)
        value = scalar(score)
        best = Found(list(table), rules, score, W)
        for step in range(steps):
            temperature = 2.0 * (0.01 / 2.0) ** (step / max(1, steps - 1))
            if rewrite_rows and rng.random() < 0.5:
                new_table, new_rules = table, self.propose_rules(rules, rng)
            else:
                new_table, new_rules = self.propose_table(table, rules, W, rng), rules
            new_W = self.word_masks(new_table, new_rules)
            new_score = self.score(new_W)
            new_value = scalar(new_score)
            if new_value >= value or rng.random() < pow(2.718281828, (new_value - value) / temperature):
                table, rules, W, score, value = new_table, new_rules, new_W, new_score, new_value
                if value > scalar(best.score):
                    best = Found(list(table), rules, score, W)
            if len(self.cache) > 3_000_000:
                self.cache.clear()
        return best

    def propose_table(self, table: list[int], rules, W: np.ndarray, rng: random.Random) -> list[int]:
        """Swap a row (half the time for a recipe that explains a word of a failing line), add or remove one."""
        table = list(table)
        move = rng.random()
        if move < 0.15 and len(table) > 1:
            table.pop(rng.randrange(len(table)))
            return table
        q = self.guided_recipe(rules, W, rng) if rng.random() < 0.5 else None
        if q is None:
            q = rng.randrange(self.ex.n_q)
        if move < 0.3 and len(table) < 10:
            table.append(q)
        else:
            table[rng.randrange(len(table))] = q
        return table

    def guided_recipe(self, rules, W: np.ndarray, rng: random.Random) -> int | None:
        failing = np.flatnonzero(W[self.tix.tok] == 0)
        if not len(failing):
            return None
        word = rewrite(self.ex.words[self.tix.tok[failing[rng.randrange(len(failing))]]], rules)
        k = self.ex.index.get(word)
        if k is None or not len(self.ex.qs[k]):
            return None
        return int(self.ex.qs[k][rng.randrange(len(self.ex.qs[k]))])

    def propose_rules(self, rules: tuple, rng: random.Random) -> tuple:
        rules = list(rules)
        move = rng.random()
        if move < 0.25 and rules:
            rules.pop(rng.randrange(len(rules)))
        elif move < 0.6 and len(rules) < 10:
            rules.append(random_rule(rng, self.alphabet, self.beginnings, self.endings))
        elif rules:
            rules[rng.randrange(len(rules))] = random_rule(rng, self.alphabet, self.beginnings, self.endings)
        else:
            rules.append(random_rule(rng, self.alphabet, self.beginnings, self.endings))
        return tuple(sorted(rules, key=lambda r: RULE_ORDER[r[0]]))


def scalar(score: tuple[int, float, float]) -> float:
    """Lines with a reading first, then the median (< one line), then the consistency (< half a median step)."""
    ok, median, consistency = score
    return ok + median / (NT + 1) + consistency / (2 * (NT + 1))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--recipes", type=int, default=25, help="how many recipes: the sieve's best first (up to all but ten), then random ones from the list")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--lines", type=int, default=0, help="subsample this many manuscript lines (0 = all)")
    p.add_argument("--ladder", action="store_true", help="measure the freedom ladder instead of single recipes")
    p.add_argument("--rungs", default="1,2,ceiling,3a,3b,4", help="ladder rungs to measure (ceiling = the 3a ceiling, no annealing)")
    p.add_argument("--bench", choices=tuple(BENCHES), default="glyph", help="bench gallows ckh / cph: one glyph, or e + gallows + e in this order (k for ckh, p for cph)")
    p.add_argument("--list-size", type=int, default=0, help="ladder: random subsample of the recipe list (0 = all)")
    p.add_argument("--steps", type=int, default=6000, help="ladder: annealing steps per text, rung 3a")
    p.add_argument("--steps-3b", type=int, default=3000, help="ladder: annealing steps per text, rung 3b")
    p.add_argument("--block", type=int, default=6000, help="ladder: recipes per bit block in rung 2")
    return p.parse_args()


@dataclass(frozen=True)
class Readings:
    share: float
    median: float
    bins: dict[str, float]
    words_ok: float


@dataclass
class Planted:
    lines: list[Line]
    turns: list[int]
    recipes: list
    rules: tuple = ()
    note: str = ""


@dataclass
class TextIndex:
    tok: np.ndarray
    starts: np.ndarray
    sizes: np.ndarray
    ids: np.ndarray


@dataclass
class Found:
    table: list[int]
    rules: tuple
    score: tuple[int, float, float]
    W: np.ndarray


@dataclass
class LineStats:
    """Rung 2 per line: surviving (recipe, turn) pairs, the mask of surviving turns, surviving recipes, truth kept."""

    pairs: np.ndarray
    turns: np.ndarray
    recipes: np.ndarray
    truth: np.ndarray

    @classmethod
    def empty(cls, n: int) -> LineStats:
        return cls(np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64), np.zeros(n, dtype=bool))

    def add(self, lines: list[Line], word_ints: list[int], full: int, turn_ints: list[int], q0: int, q1: int, truth) -> None:
        at = 0
        for i, line in enumerate(lines):
            acc = full
            for x in word_ints[at : at + len(line)]:
                acc &= x
                if not acc:
                    break
            at += len(line)
            if not acc:
                continue

            self.pairs[i] += acc.bit_count()
            for t, mask in enumerate(turn_ints):
                if acc & mask:
                    self.turns[i] |= 1 << t
            folded = 0
            for t in range(NT):
                folded |= acc >> t
            self.recipes[i] += (folded & turn_ints[0]).bit_count()
            if truth:
                q, t = truth[i]
                if q0 <= q < q1 and acc >> ((q - q0) * NT + t) & 1:
                    self.truth[i] = True


@dataclass(eq=False)
class Explained:
    """Per word of the universe, the recipes that write it (sorted) and their turn masks; rung 2 per text."""

    words: list[Word]
    index: dict[Word, int]
    qs: list[np.ndarray]
    masks: list[np.ndarray]
    stats: dict[str, LineStats]
    n_q: int
    pool_programs: list = None
    csr: tuple | None = None

    @property
    def n_pairs(self) -> int:
        return sum(len(q) for q in self.qs)

    def by_recipe(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """The same data per recipe: pointers, word ids, masks."""
        if self.csr is None:
            q = np.concatenate(self.qs)
            w = np.repeat(np.arange(len(self.words)), [len(x) for x in self.qs])
            m = np.concatenate(self.masks).astype(np.uint32)
            order = np.argsort(q, kind="stable")
            self.csr = (np.searchsorted(q[order], np.arange(self.n_q + 1)), w[order], m[order])
        return self.csr


class FixedOffset:
    """Stands for the rng of lamac_sito.encipher: every paragraph starts at the same turn."""

    def __init__(self, offset: int):
        self.offset = offset

    def randrange(self, n: int) -> int:
        return self.offset % n


if __name__ == "__main__":
    main()
