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
          with i stays two glyphs, as in the sieve's encipher.
Decision  printed at the end of the run (see decide()).

Run from data/:
PYTHONPATH=../scripts python ../scripts/reverzni_solver.py > reverzni_solver_run.txt
"""

from __future__ import annotations

import sys
import json
import time
import random
import argparse
import statistics
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus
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

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    args = parse_args()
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
    return corpus.lines(LAYERS, kind="P", hands="23", language="B")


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
                glyphs = corpus.glyphs_of(piece, True)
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
    text = lamac_sito.encipher(wheel, program, lamac_sito.CUTS["23"], plain, key, FixedOffset(offset))
    shape = encipher_shape(len(plain))
    if [len(p) for p in text] != [len(p) for p in shape[: len(text)]]:
        raise ValueError("encipher dropped a line: the true turns of the planted lines are unknown")

    lines, truth = [], []
    for paragraph in text:
        for k, line in enumerate(paragraph):
            lines.append([corpus.glyphs_of("".join(w), True) for w in line])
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


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--recipes", type=int, default=25, help="how many recipes: the sieve's best first (up to all but ten), then random ones from the list")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--lines", type=int, default=0, help="subsample this many manuscript lines (0 = all)")
    return p.parse_args()


@dataclass(frozen=True)
class Readings:
    share: float
    median: float
    bins: dict[str, float]
    words_ok: float


class FixedOffset:
    """Stands for the rng of lamac_sito.encipher: every paragraph starts at the same turn."""

    def __init__(self, offset: int):
        self.offset = offset

    def randrange(self, n: int) -> int:
        return self.offset % n


if __name__ == "__main__":
    main()
