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

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_ramstav.py --check --variant cap1 --lang latin > lamac_ramstav_check_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/lamac_ramstav.py --variant cap1 --lang latin --job ramstav_cap1_latin --checkpoint checkpoints/ramstav_cap1_latin.json > lamac_ramstav_cap1_latin_run.txt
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from language_model import Language  # noqa: E402

HIGH = frozenset("ktpf")
BENCH_SIGNS = frozenset("srd")
EMPTY = "∅"
RARE = "·"
OTHER_CLASS = "·"
VARIANTS = ("cap1", "cap2", "unit", "frame")
CHECK_PARTS = ("plant30", "plant50", "shuffled")
WRONG_CORE = 0.04
SKIPPED_LETTER = 0.02
TOP_LETTERS = 16
LETTERS_NEEDED = 12
PLANT_SEED = 1011
SHUFFLE_SEED = 77
NULL_SEED = 1000


def main() -> None:
    started = time.time()
    args = parse_args()
    reading = Reading(args.core, args.sh_core == "yes", args.no_high, args.merge_pf, args.strip_q)
    lines = manuscript_lines(args.hand, reading)
    lang = Language(args.lang, "medieval")
    job = RamJob(args, lang, lamac.unigram_entropy(lang))
    n_words = sum(len(line.cores) for line in lines)
    cores = Counter(c for line in lines for c in line.cores)
    print(
        f"hand {args.hand}: {len(lines)} lines, {n_words} words, {len(cores)} core types, empty core {cores[EMPTY] / n_words:.1%}; "
        f"variant {args.variant}; language {args.lang} ({len(letters_of(lang))} letters); core {args.core}, sh in the core {args.sh_core}, "
        f"no high sign: {args.no_high}, p and f {'merged' if args.merge_pf else 'apart'}, q {'stripped' if args.strip_q else 'kept'}; "
        f"null: cores shuffled within hand x front frame x place in the line (places from {args.place_cap} on one), {args.draws} draws; {args.moves} moves"
    )
    sys.stdout.flush()
    if args.check:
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


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--variant", choices=VARIANTS, default="cap1")
    p.add_argument("--lang", default="latin")
    p.add_argument("--hand", default="23")
    p.add_argument("--check", action="store_true", help="run the control (plants F 0.3 and 0.5, the shuffled manuscript) instead of the manuscript")
    p.add_argument("--check-part", choices=("all", *CHECK_PARTS), default="all", help="one part of the control only (a piece of the queue's size)")
    p.add_argument("--core", choices=("he", "h"), default="he", help="he: the runs of e next to the high signs belong to the core; h: to the frames")
    p.add_argument("--sh-core", choices=("yes", "no"), default="yes", help="a bench with s, r or d written into it (sh) bears a core as a high sign does")
    p.add_argument("--no-high", choices=("erun", "empty"), default="erun", help="the core of a word without a high sign: its first run of e, or empty")
    p.add_argument("--merge-pf", action="store_true")
    p.add_argument("--strip-q", action="store_true")
    p.add_argument("--place-cap", type=int, default=8, help="places in the line from this one on are one place of the null")
    p.add_argument("--classes", type=int, default=8, help="frame: the commonest classes - 1 front frames, the rest one class")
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
    args.cap = 1 if args.variant in ("cap1", "frame") else 2
    args.bench, args.restarts, args.null, args.control_draws, args.part, args.phase, args.seed = "sign", 1, "random", args.draws, "all", None, None
    if args.freq_cost is None:
        args.freq_cost = 0.3 if args.variant in ("cap2", "unit") else 0.0
    if args.variant != "frame":
        args.tie_cost = 0.0
    args.job = args.job or f"ramstav_{'check_' if args.check else ''}{args.variant}_{args.lang}" + ("" if not args.check or args.check_part == "all" else f"_{args.check_part}")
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
        parts = ([*CHECK_PARTS] if args.check_part == "all" else [args.check_part]) if args.check else ["rukopis"]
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
