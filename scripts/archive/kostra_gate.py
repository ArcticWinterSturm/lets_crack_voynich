"""
The forward gate of the skeleton of the wheel (kostra.py), to run before any floor of the stateful breaker. Two
questions per device, answered without a key search, in minutes:

Coverage  can the device write the manuscript at all? The share of the manuscript's words (the form, q and the
          folds as kostra.manuscript) that split into lo..hi pieces the device writes. `one`: all pieces of one
          setting, the best setting per word (turn vword and line: the letters of a word share the setting).
          `any`: pieces from any setting (an upper bound for turn char too). A word the device cannot write at
          any setting cannot be its cipher. Floor 2 (kostra_unwind --measure v2) charges such a word a fixed
          penalty, so at coverage c only c of its bits depend on the wheel: kostra_p2v2_coverage.py gives
          0.008 to 0.48 over the devices measured by 19 Oct 2026, 0.011 for k2c23copy3wholernearest_g4_A.
Threshold the device's own cipher (the plant below) with NOISE of its glyphs replaced at random, as
          transcription errors and uncertain readings would, and its coverage `one` measured the same way: a
          true device still reaches that much, the gate asks for that minus MARGIN. Per device, printed.
Shape     does what the device writes look like the manuscript? Plain Old French (held-out words) enciphered by
          the device (kostra.encipher: random key, random page settings, the layout of the form's first PAGES
          pages, seam none, turn vword at STEPS random steps), measured by the measures of metrics.measured in
          the alphabet of the skeleton against ranges made again in that alphabet from the form's thirds
          (metrics.RANGED, as lamac_sito.manuscript_reference does for the sieve's alphabet); the count inside,
          the best step kept. Null: the same plain text enciphered on the shuffled wheel (kostra.shuffled_device)
          with its own random key (the real wheel's key need not write at every setting there), NULLS seeds. The
          manuscript itself against its own thirds prints as the ceiling (I127: the sieve's ranges are of the
          same kind, held-out odd pages of B reach nearly all of them, a planted wheel cipher 5 of 36).
Verdict   per device, both conditions (verdict_of): coverage `one` at or above the threshold (else OUT with the
          share of the manuscript the device cannot write), AND the best shape at least half the measures and
          above every null's (else OUT: the device writes the words but its cipher does not look like the book;
          19 Oct 2026: the devices with coverage 0.8 to 0.97 all had shape 4 to 9 of 36 at the nulls' level,
          because a projected piece is a short arbitrary fragment that writes anything). Only devices IN go to
          floors 1 to 3. A device without items that write at every setting is planted with silent letters
          (empty yes, printed e1), and a word may then hold fewer pieces than letters: the group's lower bound
          is 1 for it. A device that cannot hold the alphabet at all is OUT without a plant.
Merges    kostra's alphabet (fingerprints.to_alphabet: ch -> e e), pf and rs folds on both sides, q on the
          manuscript as kostra.manuscript; the reference texts go through the same fold and q.
Reading   the benches as kostra's sh and bench_order (default sh bench, order open: a bench with X written
          into it is eXe, eeX or Xee, sh with X one of s, r, d; TODO.md, RemoteFox 11, 16 and 19 Oct 2026). The
          coverage takes every reading of a manuscript word and of a piece of the device (a word is covered when
          one of its readings splits); the shapes need one text and take the canonical reading (X in front, sh
          as s e e) on the manuscript's thirds and on the device's cipher alike. Until 19 Oct 2026 (I135) the gate
          read sh as one glyph and the bench gallows in one order (--sh glyph --bench-order fixed repeats it).
          This reading fix (assigned by RemoteFox) is the only change; the logic of the gate is not touched.

Group    --group: plain letters per written word. 2-4 (the grid of I135: with pieces of one glyph a word of five
         or more glyphs is unwritable by arithmetic, and one-letter words are forbidden, so coverage <= 0.48 said
         nothing about the wheel), 1-8, or word: the plain words themselves (1 to kostra.WORD_LETTERS letters,
         kostra.plain_text), the natural hypothesis that a word of the book is a word of the plain text;
         piece_counts counts up to MOST_PIECES = WORD_LETTERS pieces. (RemoteFox, 19 Oct 2026 evening.)

Run from data/ (one device, or every device variant x form x fold, in parts):
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_gate.py --ring 2 --cut 23 --family copy --out 3 --emit whole --reach nearest --group 4 --form A
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_gate.py --all --part 1/48 > kostra_gate_1of48_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
import statistics
from pathlib import Path
from functools import lru_cache
from collections import Counter
from dataclasses import replace
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import metrics  # noqa: E402
import fingerprints as fp  # noqa: E402

STACK = "careful"
PAGES = 40
STEPS = 3
NULLS = 2
NOISE = 0.05
MARGIN = 0.10
MOST_PIECES = kostra.WORD_LETTERS
FOLDS = (("asis", "asis"), ("merge", "merge"))
FORMS = ("B", "A")

Word = tuple[str, ...]
Text = list[list[list[Word]]]


def main() -> None:
    args = parse_args()
    skeletons = skeletons_of(args)
    print(f"kostra gate: {len(skeletons)} device runs; pages {PAGES}, steps {STEPS}, nulls {NULLS}, noise {NOISE}, margin {MARGIN}")
    print(f"reading: sh {args.sh}, bench order {args.bench_order}")
    for form in sorted({sk.form for sk in skeletons}):
        for pf, rs in sorted({(sk.pf, sk.rs) for sk in skeletons}):
            ref = reference(form, args.q, pf, rs, args.sh, args.bench_order)
            print(f"manuscript {form} (q {args.q}, pf {pf}, rs {rs}) against the range of its thirds: {ref.ceiling}/{len(ref.bounds)} measures inside")

    verdicts: list[tuple[str, dict]] = []
    for n, sk in enumerate(skeletons, 1):
        result = judge(sk, random.Random(f"{args.seed}:{sk.name}"))
        verdicts.append((sk.name, result))
        print(f"{n:4d}. {line_of(sk, result)}", flush=True)

    kept = [(name, r) for name, r in verdicts if r["verdict"] == "IN"]
    print()
    print(f"IN {len(kept)} of {len(verdicts)}; best coverage one: " + ", ".join(f"{name} {r['one']:.3f}" for name, r in sorted(verdicts, key=lambda nr: -nr[1]["one"])[:10]))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kostra.add_arguments(p)
    p.add_argument("--all", action="store_true", help="every device variant x form x fold (FOLDS); --group as given")
    p.add_argument("--part", default="1/1", help="i/n of the --all list")
    p.add_argument("--seed", type=int, default=1)
    return p.parse_args()


def skeletons_of(args: argparse.Namespace) -> list[kostra.Skeleton]:
    base = replace(kostra.from_args(args, step=1), turn="vword", seam="none", empty=False)
    if not args.all:
        return [base]

    out = []
    for ring, cut, family, o, emit, reach, read in kostra.device_variants():
        for form in FORMS:
            for pf, rs in FOLDS:
                out.append(replace(base, ring=ring, cut=cut, family=family, out=o, emit=emit, reach=reach, read=read, form=form, pf=pf, rs=rs))
    i, n = (int(x) for x in args.part.split("/"))
    return out[i - 1 :: n]


def judge(sk: kostra.Skeleton, rng: random.Random) -> dict:
    """Coverage of the manuscript, the noisy plant's coverage as the threshold, the shape of the plant; the verdict."""
    device = kostra.Device(sk)
    lo, hi = kostra.GROUPS[sk.group]
    if not holds_the_alphabet(device):
        one, any_setting = coverage(device, manuscript_words(sk.form, sk.q, sk.pf, sk.rs, sk.sh, sk.bench_order), 1, hi)
        return {
            "one": one,
            "any": any_setting,
            "noisy": None,
            "threshold": None,
            "empty": True,
            "shape": [],
            "measures": 0,
            "verdict": "OUT",
            "reason": "cannot hold the alphabet",
            "items": len(device.writing),
        }

    ref = reference(sk.form, sk.q, sk.pf, sk.rs, sk.sh, sk.bench_order)
    layout = kostra.shape(kostra.manuscript(sk.form, sk.q, sk.pf, sk.rs)[:PAGES])
    text, key, empty = plant(device, sk, layout, rng)

    if empty:
        lo = 1
    one, any_setting = coverage(device, manuscript_words(sk.form, sk.q, sk.pf, sk.rs, sk.sh, sk.bench_order), lo, hi)
    noisy = coverage(device, words_of(with_noise(text, NOISE, rng)), lo, hi)[0]
    threshold = noisy - MARGIN

    steps = [k for k in kostra.steps(device) if k] or [0]
    shape: list[tuple[int, int, list[int]]] = []
    for k in rng.sample(steps, min(STEPS, len(steps))):
        stepped, _, _ = plant(device, replace(sk, step=k, empty=empty), layout, rng, key)
        shape.append((shape_inside(stepped, ref), k, null_shapes(sk, k, layout, rng, ref)))
    shape.sort(reverse=True)

    best, _, nulls = shape[0]
    verdict, reason = verdict_of(one, threshold, best, nulls, len(ref.bounds))
    return {"one": one, "any": any_setting, "noisy": noisy, "threshold": threshold, "empty": empty, "shape": shape, "measures": len(ref.bounds), "verdict": verdict, "reason": reason}


def verdict_of(one: float, threshold: float, shape: int, nulls: list[int], measures: int) -> tuple[str, str]:
    """
    IN only when the device can write the manuscript AND its cipher looks like it.

    Returns:
        (verdict, reason): OUT names the first condition that failed.
    """
    if one < threshold:
        return "OUT", f"cannot write {100 * (1 - one):.1f} % of the words"
    if shape * 2 < measures:
        return "OUT", f"shape {shape}/{measures} under half the measures"
    if nulls and shape <= max(nulls):
        return "OUT", f"shape {shape}/{measures} not above the shuffled wheel ({max(nulls)})"
    return "IN", "goes to the floors"


def line_of(sk: kostra.Skeleton, r: dict) -> str:
    head = f"{sk.device_name} g{sk.group} {sk.form} pf {sk.pf} rs {sk.rs} q {sk.q} sh {sk.sh} {sk.bench_order}: coverage one {r['one']:.3f} any {r['any']:.3f}"
    if r["threshold"] is None:
        return f"{head} | no plant: {r['items']} items write, {len(kostra.plain_alphabet())} letters | OUT: cannot hold the alphabet"

    best, k, nulls = r["shape"][0]
    steps = " ".join(f"k{k}:{inside}" for inside, k, _ in r["shape"])
    return (
        f"{head} | noisy plant {r['noisy']:.3f} threshold {r['threshold']:.3f}"
        f" | shape {best}/{r['measures']} ({steps}; null {' '.join(map(str, nulls))}; e{int(r['empty'])}) | {r['verdict']}: {r['reason']}"
    )


def null_shapes(sk: kostra.Skeleton, k: int, layout: list, rng: random.Random, ref: Reference) -> list[int]:
    """The shape count of the plain text enciphered on NULLS shuffled wheels at step k; a shuffled wheel that cannot hold the alphabet is skipped."""
    out = []
    for seed in range(1, NULLS + 1):
        null_device = kostra.shuffled_device(sk, seed)
        if not holds_the_alphabet(null_device):
            continue
        out.append(shape_inside(plant(null_device, replace(sk, step=k), layout, rng)[0], ref))
    return out


def holds_the_alphabet(device: kostra.Device) -> bool:
    """Whether the device has an item for every plain letter, silent letters allowed (else no key, no plant)."""
    return len(device.writing) >= len(kostra.plain_alphabet())


@lru_cache(maxsize=8)
def manuscript_words(form: str, q: str, pf: str, rs: str, sh: str = "bench", bench_order: str = "open") -> Counter:
    """The words of the form counted by their readings (a tuple of the alternatives, the canonical first)."""
    return Counter(fp.alternatives(w) for page in kostra.manuscript(form, q, pf, rs, sh, bench_order) for line in page.lines for w in line)


def coverage(device: kostra.Device, words: Counter, lo: int, hi: int) -> tuple[float, float]:
    """
    Share of the words (weighted by count; a key is the tuple of a word's readings) that split into lo..hi
    pieces of the device, in some reading of the word and some reading of the pieces.

    Returns:
        (one, any): pieces of one setting, the best setting per word; pieces of any setting.
    """
    tables = {tuple(t) for t in device.readings}
    per_setting = [frozenset(p for item in table if item for p in item) for table in tables]
    every = frozenset().union(*per_setting)
    wanted = set(range(lo, hi + 1))
    total = sum(words.values())
    one = any_setting = 0
    for alts, n in words.items():
        if not any(piece_counts(word, every, device.longest) & wanted for word in alts):
            continue

        any_setting += n
        if any(piece_counts(word, pieces, device.longest) & wanted for pieces in per_setting for word in alts):
            one += n
    return one / total, any_setting / total


def piece_counts(word: Word, pieces: frozenset | set, longest: int) -> set[int]:
    """Every number of pieces (up to MOST_PIECES) the word splits into, each piece one of `pieces`."""
    reached: list[set[int]] = [set() for _ in range(len(word) + 1)]
    reached[0].add(0)
    for at in range(len(word)):
        if not reached[at]:
            continue
        for length in range(1, min(longest, len(word) - at) + 1):
            if word[at : at + length] in pieces:
                reached[at + length] |= {min(c + 1, MOST_PIECES) for c in reached[at]}
    return reached[len(word)]


def plant(device: kostra.Device, sk: kostra.Skeleton, layout: list, rng: random.Random, key: dict | None = None) -> tuple[Text, dict, bool]:
    """
    Plain Old French enciphered by the device into the layout, seam none, random page settings.

    Returns:
        (text, key, empty): the paragraphs of the cipher, the key used, and whether silent letters had to be
        allowed (a device without enough items that write at every setting takes empty yes).
    """
    words = sum(sum(sum(paragraph) for paragraph in page) for page in layout)
    lo, hi = kostra.GROUPS[sk.group]
    if sk.group == "word":
        letters = kostra.plain_text(kostra.plain_language(), words * 6 + 10, rng)
    else:
        letters = kostra.plain_letters(kostra.plain_language(), words * hi + 10, rng)
    alphabet = letters.replace(" ", "")
    empty = sk.empty
    if key is None:
        try:
            key = kostra.random_key(device, alphabet, rng)
        except ValueError:
            empty = True
            key = kostra.random_key(kostra.Device(replace(sk, empty=True), device.wheel), alphabet, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, replace(sk, seam="none", empty=empty), key, letters, layout, settings, rng)
    return [paragraph for page in pages for paragraph in page.paragraphs], key, empty


def words_of(text: Text) -> Counter:
    """The words of a cipher counted, each as the one reading it has (the key shape of manuscript_words)."""
    return Counter((w,) for paragraph in text for line in paragraph for w in line)


def with_noise(text: Text, rate: float, rng: random.Random) -> Text:
    """The text with `rate` of its glyphs replaced by a random glyph of the text."""
    glyphs = sorted({g for paragraph in text for line in paragraph for w in line for g in w})
    return [[[tuple(rng.choice(glyphs) if rng.random() < rate else g for g in w) for w in line] for line in paragraph] for paragraph in text]


def shape_inside(text: Text, ref: Reference) -> int:
    try:
        values = metrics.measured(text, ref.known)
    except (statistics.StatisticsError, ZeroDivisionError, ValueError):
        return 0
    return len(metrics.inside(values, ref.bounds))


@dataclass(frozen=True)
class Reference:
    """The manuscript in the skeleton's alphabet: the ranges of the measures over its thirds, its words, its own count inside."""

    bounds: dict[str, tuple[float, float]]
    known: frozenset
    ceiling: int


@lru_cache(maxsize=8)
def reference(form: str, q: str, pf: str, rs: str, sh: str = "bench", bench_order: str = "open") -> Reference:
    fold = kostra.fold_of(pf, rs)
    texts = [in_alphabet(metrics.sample_text(STACK, piece, merged=False), q, fold, sh, bench_order) for piece in metrics.RANGED[form]]
    known = frozenset(w for paragraph in texts[0] for line in paragraph for w in line)
    values = [metrics.measured(text, known) for text in texts]
    bounds = {name: metrics.range_of([v[name] for v in values]) for name in values[0] if metrics.ranged(STACK, name)}
    return Reference(bounds, known, len(metrics.inside(values[0], bounds)))


def in_alphabet(text: Text, q: str, fold: dict[str, str], sh: str = "bench", bench_order: str = "open") -> Text:
    """The text in the skeleton's alphabet, every word in its canonical reading (the measures need one text)."""
    out = []
    for paragraph in text:
        lines = [[tuple(w) for w in (kostra.manuscript_word(fp.read_word(word, sh, bench_order), q, fold) for word in line) if w] for line in paragraph]
        lines = [line for line in lines if line]
        if lines:
            out.append(lines)
    return out


if __name__ == "__main__":
    main()
