"""
A forward slot machine with content (RemoteFox's "kolo-assembly", 16 Oct 2026; built 19 Oct after the gate of the
skeleton): before inverting anything, find out whether ANY small machine that carries a plain text can write a
text of the manuscript's shape, and which of its parts are needed for which measure. Every wheel family so far
(sieve, stateful sieve, skeleton) tops out at 10 to 20 of the 36 measures; the measures they miss are the slot
grammar of the word (positional rigidity, "outside the pattern"), the seam (0.01 bit against 0.2 to 0.4),
locality (bursts, paragraph colour, sheet) and the k-stems after -y / -n (data/kostra_gate_run.txt, the audit of
19 Oct). So the machine here is a SLOT machine: a word is prefix + core + ending from tables; the plain letters
pick the core (and with a bigger group the ending or the prefix) through a key; the seam, the place in the line
and the page set what the letters do not.

Machine  Program (20 parameters, every one a hypothesis readable in words):
         group        plain letters per written word: 1, 2, 3
         cores        size of the core table: the CORES commonest cores of the training half (word_parts.split)
         ending_from  letter (the 2nd letter of the group), counter (place in the line), seam (the last glyph of
                      the word before), page (the page's setting)
         prefix_from  seam (kostra.seam_tables fwd: last glyph before -> start, with seam_prob), book (the seam
                      LEARNED from the training half: last glyph before -> a prefix drawn by its share there;
                      not from the wheel, which has no q and cannot write qo after -y), letter (the 3rd or last
                      letter), line (only the first word of a line, see line_start), none
         seam_prob    1.0, 0.8, 0.6 (the manuscript keeps its seam in 58 to 98 % of the pairs)
         line_start   share of first words of a line that get an extra y / d / s in front (the book: 24 %)
         rotate       clicks the core table turns after every word: 0 (no state), 1, 2, 3
         rotate_line  the table starts again at every line (1) or runs on (0)
         page_shift   every page (paragraph) has its own setting added to the tables (1) or not (0)
         homophone    a letter owns two cores and alternates them by the letter before (1) or not (0)
         silent       share of plain letters that write nothing: 0, 0.1, 0.2
         ending_pos   the ending table shifted by the quarter of the line the word stands in (drift) or not
         burst        a word repeats the word before with this probability (0, 0.05, 0.1; the scribe's echo)
         unit         letters (a group of plain letters per written word, as above) or word (one plain WORD per
                      written word: its rank by frequency in the plain window picks core, ending and prefix in
                      turn, so the written vocabulary inherits the plain language's Zipf head, its bursts and its
                      returns; the key is the rank order)
         jitter       share of written words where the scribe's hand varies a run: one `e` more or less, one `i`
                      more or less (0, 0.1, 0.2): the long tail of rare variants
         joint        the prefix is chosen together with the core after the seam: a `k` core after a word in -y
                      takes qo (60 %), after -n takes o (80 %), as the k-stems of the book do (I95); 0 or 1
         steer        key (above: the plain unit picks the core through the key) or walk (the machine walks the
                      core table and the plain unit only CHOOSES among the next `choices` cores: the content is a
                      thin stream of log2(choices) bits per word, the vocabulary, its head and its bursts come from
                      the walk; a reply to I136, where content by letter or by word gave either too little
                      repetition or too much word order)
         choices      1, 2, 3, 4 cores the plain unit chooses among in a walk (1 = no content at all, the null end
                      of the scale)
         step         the walk moves 0 or 1 core on by itself before the choice is added
         home         share of words where the walk returns to the page's home core (0, 0.2, 0.4); the home is a
                      rank drawn geometrically per page (HOME_SHAPE), so the common cores stay common in the whole
                      book while every page keeps its own favourites (locality)
Reading  --reading merged (free variants merged, sh = ch, benches whole glyphs: what metrics reads) or canon
         (ch = e e, a bench gallows = e + gallows + e, sh = e + sign + e with --sh-sign s|r|d, --bench-order
         tee|ete|eet where the gallows or the sign stands): RemoteFox, 19 Oct: every sign written into a bench is
         e + sign + e and the order is open, so the reading is a parameter of the run; the book, the tables, the
         ranges, the ceiling and the null all go through the same reading.
Tables   from the TRAINING half of language B (even pages, careful stack, in the chosen reading): the commonest cores, the 16 endings of word_parts and the empty ending, the 7 prefixes; the
         seam table of rings 1 and 3 of the wheel (kostra.seam_tables). Keys are by use: the commonest plain
         letter takes the commonest core (and so on), the setting turns the index.
Plain    Old French by default (`--language` takes any group of data/period), held-out words (kostra.plain_letters), WORDS written words laid into the paragraphs and
         lines of language B (metrics.in_lines_of_b); a paragraph stands for a page.
Score    metrics.measured on the written text (its tables are already in the merged reading) against the ranges of the training half (even, q0, q2:
         metrics.HELD_OUT), book words = the training half's words. The measures are split: OPT (two of every
         three) drive the search, VAL (every third) are only reported, so that a machine tuned on OPT shows on
         VAL whether it learned the shape or the scoreboard. The ceiling: the odd pages against the same ranges.
Coverage share of the odd pages' words (tokens) whose prefix, core and ending the machine can write at all.
Search   simulated annealing over the parameters (one changed per move), MOVES moves, the score of a program is
         deterministic (fixed plain window and rng per program), objective = inside OPT + COVER_WEIGHT x coverage.
Null     --reference shuffled: the same search against ranges made from the training half with the glyphs of
         every word shuffled (the word grammar destroyed, the vocabulary and lengths kept): how many measures a
         13-parameter machine satisfies for a target that has no word grammar.
Control  --reference plant: a random plant program writes three plain windows, the ranges come from them, the
         search starts elsewhere and must come back to >= PLANT_PASS of the measures (printed with the plant's
         and the best program's parameters side by side).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_assembly.py --moves 600 --seed 1 > wheel_assembly_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_assembly.py --reference plant --moves 300 --seed 1
PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_assembly.py --reference shuffled --moves 300 --seed 1
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import statistics
from pathlib import Path
from functools import lru_cache
from collections import Counter
from dataclasses import fields
from dataclasses import replace
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import metrics  # noqa: E402
import canon_alphabet as canon  # noqa: E402
import word_parts  # noqa: E402

STACK = "careful"
TRAIN = ("even", "q0", "q2")
TEST = "odd"
WORDS = 3000
MOVES = 600
LANGUAGE = kostra.PLAIN_LANG
READING = "merged"
SH_SIGN = "s"
BENCH_ORDER = canon.DEFAULT_ORDER
SH_SIGNS = ("s", "r", "d")
COVER_WEIGHT = 12.0
PLANT_PASS = 30
START_TEMPERATURE = 2.0
EXTRA = (("y",), ("d",), ("s",))
LINE_QUARTERS = 4
DOMAINS = {
    "group": (1, 2, 3),
    "cores": (10, 25, 50, 100),
    "ending_from": ("letter", "counter", "seam", "page"),
    "prefix_from": ("seam", "book", "letter", "line", "none"),
    "seam_prob": (1.0, 0.8, 0.6),
    "line_start": (0.0, 0.25, 0.5),
    "rotate": (0, 1, 2, 3),
    "rotate_line": (0, 1),
    "page_shift": (0, 1),
    "homophone": (0, 1),
    "silent": (0.0, 0.1, 0.2),
    "ending_pos": (0, 1),
    "burst": (0.0, 0.05, 0.1),
    "unit": ("letters", "word"),
    "jitter": (0.0, 0.1, 0.2),
    "joint": (0, 1),
    "steer": ("key", "walk"),
    "choices": (1, 2, 3, 4),
    "step": (0, 1),
    "home": (0.0, 0.2, 0.4),
}
HOME_SHAPE = 0.3

Word = tuple[str, ...]
Text = list[list[list[Word]]]


@dataclass(frozen=True)
class Program:
    group: int = 2
    cores: int = 50
    ending_from: str = "letter"
    prefix_from: str = "seam"
    seam_prob: float = 0.8
    line_start: float = 0.25
    rotate: int = 1
    rotate_line: int = 1
    page_shift: int = 1
    homophone: int = 0
    silent: float = 0.0
    ending_pos: int = 0
    burst: float = 0.0
    unit: str = "letters"
    jitter: float = 0.0
    joint: int = 0
    steer: str = "key"
    choices: int = 2
    step: int = 1
    home: float = 0.2

    def __str__(self) -> str:
        return " ".join(f"{f.name}={getattr(self, f.name)}" for f in fields(self))


@dataclass(frozen=True)
class Reference:
    bounds: dict[str, tuple[float, float]]
    known: frozenset
    opt: tuple[str, ...]
    val: tuple[str, ...]
    ceiling: int
    target_words: Counter


def main() -> None:
    global LANGUAGE, READING, SH_SIGN, BENCH_ORDER
    args = parse_args()
    LANGUAGE, READING, SH_SIGN, BENCH_ORDER = args.language, args.reading, args.sh_sign, args.bench_order
    rng = random.Random(args.seed)
    tables = Tables.learn()
    ref, plant = reference_of(args.reference, tables, rng)
    print(f"wheel assembly: reference {args.reference}, seed {args.seed}, moves {args.moves}, words {WORDS}, language {LANGUAGE}, reading {reading_name()}; measures OPT {len(ref.opt)} + VAL {len(ref.val)}; ceiling (the reference's own test text: {TEST} pages for manuscript) {ref.ceiling}/{len(ref.bounds)}")
    if plant is not None:
        print(f"plant: {plant}")

    best, trace = anneal(tables, ref, args.moves, rng)
    print()
    for line in trace:
        print(line)
    print()
    report(best, tables, ref, plant)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--reference", choices=("manuscript", "plant", "shuffled"), default="manuscript")
    p.add_argument("--moves", type=int, default=MOVES)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--language", default=kostra.PLAIN_LANG, help="group of data/period the plain text comes from")
    p.add_argument("--reading", choices=("merged", "canon"), default="merged", help="merged: free variants merged, sh = ch, benches whole glyphs; canon: ch = e e, a bench gallows = e + gallows + e, sh = e + sign + e")
    p.add_argument("--sh-sign", choices=SH_SIGNS, default="s", help="the sign written into the sh bench under the canon reading")
    p.add_argument("--bench-order", choices=canon.ORDERS, default=canon.DEFAULT_ORDER, help="where the gallows or the sign stands among the two e of its bench (tee = first)")
    return p.parse_args()


def anneal(tables: Tables, ref: Reference, moves: int, rng: random.Random) -> tuple[Program, list[str]]:
    current = random_program(rng)
    current_score, current_result = score(current, tables, ref)
    best, best_score, best_result = current, current_score, current_result
    trace = [f"move 0: {shown(current_result)} | {current}"]
    for move in range(1, moves + 1):
        temperature = START_TEMPERATURE * (1 - move / moves) + 0.05
        candidate = mutated(current, rng)
        candidate_score, candidate_result = score(candidate, tables, ref)
        if candidate_score >= current_score or rng.random() < math.exp((candidate_score - current_score) / temperature):
            current, current_score, current_result = candidate, candidate_score, candidate_result
        if candidate_score > best_score:
            best, best_score, best_result = candidate, candidate_score, candidate_result
            trace.append(f"move {move}: {shown(best_result)} | {best}")
    return best, trace


def random_program(rng: random.Random) -> Program:
    return Program(**{name: rng.choice(domain) for name, domain in DOMAINS.items()})


def mutated(program: Program, rng: random.Random) -> Program:
    name = rng.choice(list(DOMAINS))
    others = [v for v in DOMAINS[name] if v != getattr(program, name)]
    return replace(program, **{name: rng.choice(others)})


def score(program: Program, tables: Tables, ref: Reference) -> tuple[float, dict]:
    """The objective of a program: measures of OPT inside + COVER_WEIGHT x coverage; deterministic per program."""
    text = encipher(program, tables, random.Random(str(program)))
    result = judge(text, program, tables, ref)
    return result["opt"] + COVER_WEIGHT * result["coverage"], result


def judge(text: Text, program: Program, tables: Tables, ref: Reference) -> dict:
    try:
        values = metrics.measured(text, ref.known)
    except (statistics.StatisticsError, ZeroDivisionError, ValueError):
        values = None
    inside = set(metrics.inside(values, ref.bounds)) if values else set()
    return {
        "opt": sum(1 for name in ref.opt if name in inside),
        "val": sum(1 for name in ref.val if name in inside),
        "all": len(inside),
        "coverage": coverage(program, tables, ref.target_words),
        "values": values,
        "inside": inside,
    }


def shown(r: dict) -> str:
    return f"OPT {r['opt']} VAL {r['val']} all {r['all']} coverage {r['coverage']:.3f}"


def report(best: Program, tables: Tables, ref: Reference, plant: Program | None) -> None:
    text = encipher(best, tables, random.Random(str(best)))
    r = judge(text, best, tables, ref)
    print(f"best: {best}")
    print(f"best: OPT {r['opt']}/{len(ref.opt)}, VAL {r['val']}/{len(ref.val)}, all {r['all']}/{len(ref.bounds)} (ceiling {ref.ceiling}), coverage {r['coverage']:.3f}")
    print(f"best: content {bits_per_word(best):.2f} bits per written word")
    if plant is not None:
        same = [f.name for f in fields(Program) if getattr(best, f.name) == getattr(plant, f.name)]
        print(f"control: {'PASSED' if r['all'] >= PLANT_PASS else 'FAILED'} ({r['all']} of {len(ref.bounds)}, needs {PLANT_PASS}); parameters equal to the plant's: {len(same)} of {len(DOMAINS)} ({' '.join(same)})")
    print()
    print("measures of the best program (* = held out of the search):")
    for name, (lo, hi) in ref.bounds.items():
        value = r["values"][name] if r["values"] else math.nan
        mark = "in " if name in r["inside"] else "OUT"
        where = "" if name in r["inside"] else ("below" if value < lo else "above")
        print(f"  {mark} {'*' if name in ref.val else ' '} {name:36} {value:9.3f}   range {lo:9.3f} .. {hi:9.3f} {where}")
    print()
    print("sample of the written text (first two lines):")
    for line in [line for paragraph in text for line in paragraph][:2]:
        print("  " + " ".join("".join(w) for w in line))


class Tables:
    """The tables of the machine: cores by frequency, endings, prefixes, the seam of the wheel, extra letters."""

    def __init__(self, cores: list[Word], endings: list[Word], prefixes: list[Word], seam: dict[str, str], book_seam: dict[str, list[tuple[Word, float]]]):
        self.all_cores = cores
        self.endings = endings
        self.prefixes = prefixes
        self.seam = seam
        self.book_seam = book_seam

    @classmethod
    def learn(cls) -> Tables:
        lines = [line for paragraph in book_text(TRAIN[0]) for line in paragraph]
        words = [w for line in lines for w in line]
        after: dict[str, Counter] = {}
        for line in lines:
            for a, b in zip(line, line[1:]):
                after.setdefault(a[-1], Counter())[word_parts.split(b)[0]] += 1
        book_seam = {glyph: [(prefix, n / sum(counts.values())) for prefix, n in counts.most_common()] for glyph, counts in after.items()}
        cores: Counter = Counter()
        endings: Counter = Counter()
        prefixes: Counter = Counter()
        for word in words:
            prefix, core, ending = word_parts.split(word)
            cores[core] += 1
            endings[ending] += 1
            prefixes[prefix] += 1
        seam = {mark: start for mark, start in kostra.seam_tables().fwd.items()}
        return cls([c for c, _ in cores.most_common(max(DOMAINS["cores"]))], [e for e, _ in endings.most_common()], [p for p, _ in prefixes.most_common()], seam, book_seam)

    def cores_of(self, program: Program) -> list[Word]:
        return self.all_cores[: program.cores]


def encipher(program: Program, tables: Tables, rng: random.Random) -> Text:
    """WORDS written words of the plain language under the program, in the paragraphs and lines of language B."""
    cores = tables.cores_of(program)
    if program.unit == "word":
        units = plain_words(WORDS + 10, rng)
        letters = "".join(units)
        key = key_by_rank(units, len(cores), len(tables.endings), len(tables.prefixes))
    else:
        letters = kostra.plain_letters(kostra.plain_language(LANGUAGE), WORDS * program.group + 10, rng)
        units = [letters[k : k + program.group] for k in range(0, len(letters) - program.group + 1, program.group)]
        key = key_by_use(letters, len(cores), program, rng)
    layout = metrics.shape_of_b()
    at = 0
    out: Text = []
    for page_index, paragraph in enumerate(layout):
        page_setting = rng.randrange(len(cores)) if program.page_shift else 0
        page_home = home_of(len(cores), rng) if program.page_shift else 0
        setting = page_setting
        position = page_home
        lines_out = []
        for line_index, size in enumerate(paragraph):
            if program.rotate_line:
                setting = (page_setting + line_index) % len(cores)
                position = page_home
            line: list[Word] = []
            previous_letter = ""
            for place in range(size):
                if at >= len(units):
                    break
                group = units[at]
                at += 1
                if line and rng.random() < program.burst:
                    line.append(line[-1])
                    continue

                walked = None
                if program.steer == "walk":
                    if rng.random() < program.home:
                        position = page_home
                    position = (position + program.step + choice_of(group, key, program)) % len(cores)
                    walked = position
                word = written_word(group, previous_letter, line, place, size, line_index, setting, page_setting, cores, key, program, tables, rng, walked)
                previous_letter = group[-1]
                setting = (setting + program.rotate) % len(cores)
                if word:
                    line.append(word)
            if line:
                lines_out.append(line)
        if lines_out:
            out.append(lines_out)
        if at >= len(units):
            break
    return out


def home_of(n_cores: int, rng: random.Random) -> int:
    """A page's home core: a rank drawn geometrically, so most pages live near the head of the table."""
    rank = 0
    while rng.random() >= HOME_SHAPE and rank < n_cores - 1:
        rank += 1
    return rank


def choice_of(group: str, key: dict, program: Program) -> int:
    """The plain unit's choice among the next cores of a walk: its key index modulo the number of choices."""
    first = group if program.unit == "word" else group[0]
    return key[first][0] % program.choices


def written_word(group: str, previous_letter: str, line: list[Word], place: int, size: int, line_index: int, setting: int, page_setting: int, cores: list[Word], key: dict, program: Program, tables: Tables, rng: random.Random, walked: int | None = None) -> Word:
    """One written word: the core from the first letter (or from the walk), the ending and the prefix from a letter or from the state."""
    core: Word = ()
    first = group if program.unit == "word" else group[0]
    second = group if program.unit == "word" else (group[1] if len(group) >= 2 else "")
    last = group if program.unit == "word" else group[-1]
    if rng.random() >= program.silent:
        index = key[first][1] if program.homophone and previous_letter and ord(previous_letter[-1]) % 2 else key[first][0]
        core = cores[walked] if walked is not None else cores[(index + setting) % len(cores)]

    quarter = (place * LINE_QUARTERS) // max(1, size)
    endings = tables.endings
    if program.ending_from == "letter" and second:
        base = key[second][2] if program.unit == "word" else key[second][0]
    elif program.ending_from == "seam" and line:
        base = ord(line[-1][-1][0])
    elif program.ending_from == "page":
        base = page_setting
    else:
        base = place
    ending = endings[(base + program.ending_pos * quarter) % len(endings)]

    prefix: Word = ()
    if program.prefix_from == "seam" and line:
        start = tables.seam.get(line[-1][-1])
        if start is not None and rng.random() < program.seam_prob:
            prefix = (start,)
    elif program.prefix_from == "book" and line:
        prefix = drawn(tables.book_seam.get(line[-1][-1], []), rng)
    elif program.prefix_from == "letter":
        prefix = tables.prefixes[key[last][3 if program.unit == "word" else 0] % len(tables.prefixes)]
    if program.joint and line and core[:1] == ("k",):
        if line[-1][-1] == "y" and rng.random() < 0.6:
            prefix = ("q", "o")
        elif line[-1][-1] == "n" and rng.random() < 0.8:
            prefix = ("o",)
    if place == 0 and program.line_start and rng.random() < program.line_start:
        prefix = rng.choice(EXTRA) + prefix
    word = prefix + core + ending
    if program.jitter and word and rng.random() < program.jitter:
        word = jittered(word, rng)
    return word


def bits_per_word(program: Program) -> float:
    """How much plain information one written word carries: log2 of the choices in a walk, else the letters' share of the key."""
    if program.steer == "walk":
        return math.log2(program.choices)
    if program.unit == "word":
        return math.log2(program.cores)
    return program.group * math.log2(program.cores) * (1 - program.silent)


def jittered(word: Word, rng: random.Random) -> Word:
    """The scribe's hand: one `e` or one `i` more or less, where the word has one; else the word as it is."""
    for glyph in ("e", "i"):
        places = [k for k, g in enumerate(word) if g == glyph]
        if not places:
            continue
        k = rng.choice(places)
        if rng.random() < 0.5 and len(word) > 1:
            return word[:k] + word[k + 1 :]
        return word[:k] + (glyph,) + word[k:]
    return word


def plain_words(n: int, rng: random.Random) -> list[str]:
    """n running plain words of the held-out text from a random place."""
    words = list(kostra.plain_language(LANGUAGE).held_out)
    start = rng.randrange(max(1, len(words) - n))
    return words[start : start + n]


def key_by_rank(units: list[str], n_cores: int, n_endings: int, n_prefixes: int) -> dict[str, tuple[int, int, int, int]]:
    """A plain word's rank by frequency spelled out as core, ending and prefix indices (mixed radix), the second
    index a homophone twin; the commonest word takes the commonest core with the commonest ending."""
    ranks = [w for w, _ in Counter(units).most_common()]
    out = {}
    for rank, word in enumerate(ranks):
        core_i = rank % n_cores
        ending_i = (rank // n_cores) % n_endings
        prefix_i = (rank // (n_cores * n_endings)) % n_prefixes
        out[word] = (core_i, (core_i * 7 + 3) % n_cores, ending_i, prefix_i)
    return out


def drawn(choices: list[tuple[Word, float]], rng: random.Random) -> Word:
    """A prefix drawn by its share after that last glyph; the empty prefix where nothing follows."""
    point = rng.random()
    for prefix, share in choices:
        point -= share
        if point <= 0:
            return prefix
    return ()


def key_by_use(letters: str, n_cores: int, program: Program, rng: random.Random) -> dict[str, tuple[int, int]]:
    """The commonest letter takes index 0 (the commonest core) and so on; a second index for homophones."""
    ranks = [letter for letter, _ in Counter(letters).most_common()]
    second = list(range(n_cores))
    rng.shuffle(second)
    return {letter: (i % n_cores, second[i % n_cores]) for i, letter in enumerate(ranks)}


def coverage(program: Program, tables: Tables, target: Counter) -> float:
    """Share of the target's word tokens whose prefix, core and ending the machine can write."""
    cores = set(tables.cores_of(program))
    prefixes = {()}
    if program.prefix_from == "seam":
        prefixes |= {(s,) for s in tables.seam.values()}
    elif program.prefix_from in ("letter", "book"):
        prefixes |= set(tables.prefixes)
    if program.joint:
        prefixes |= {("q", "o"), ("o",)}
    if program.line_start:
        prefixes |= {e + p for e in EXTRA for p in list(prefixes)}
    endings = set(tables.endings)
    total = sum(target.values())
    covered = sum(n for word, n in target.items() if writable(word, prefixes, cores, endings))
    return covered / total if total else 0.0


def writable(word: Word, prefixes: set, cores: set, endings: set) -> bool:
    """Whether some split prefix + core + ending of the word lies in the tables (not only word_parts' canonical cut)."""
    for prefix in prefixes:
        if word[: len(prefix)] != prefix:
            continue
        rest = word[len(prefix) :]
        for ending in endings:
            if ending and rest[-len(ending) :] != ending:
                continue
            if rest[: len(rest) - len(ending)] in cores:
                return True
    return False


def reference_of(kind: str, tables: Tables, rng: random.Random) -> tuple[Reference, Program | None]:
    if kind == "manuscript":
        texts = [book_text(piece) for piece in TRAIN]
        return reference_from(texts, book_text(TEST)), None
    if kind == "shuffled":
        texts = [glyphs_shuffled(book_text(piece), rng) for piece in TRAIN]
        return reference_from(texts, glyphs_shuffled(book_text(TEST), rng)), None

    plant = random_program(rng)
    texts = [encipher(plant, tables, random.Random(f"plant window {k}")) for k in range(3)]
    return reference_from(texts, encipher(plant, tables, random.Random("plant test window"))), plant


def book_text(piece: str) -> Text:
    """The book's sample in the chosen reading: merged as metrics reads it, or the canon alphabet (see read_word)."""
    if READING == "merged":
        return metrics.sample_text(STACK, piece)
    return [[[read_word(w) for w in line] for line in paragraph] for paragraph in metrics.sample_text(STACK, piece, merged=False)]


def read_word(word: Word, sign: str | None = None, order: str | None = None) -> Word:
    """
    A word of the unmerged careful stack in the canon alphabet: ch = e e, a bench gallows = the gallows and two e in
    `order` (t marks the gallows), sh = the written-in sign and two e in the same order; t -> k, f -> p, i runs
    one i (canon_alphabet.to_wheel for everything but sh).
    """
    sign = SH_SIGN if sign is None else sign
    order = BENCH_ORDER if order is None else order
    out: list[str] = []
    for glyph in word:
        if glyph == "sh":
            out.extend(sign if c == "t" else "e" for c in order)
        else:
            out.extend(canon.to_wheel((glyph,), order))
    return tuple(out)


def reading_name() -> str:
    return "merged" if READING == "merged" else f"canon sh={SH_SIGN} order={BENCH_ORDER}"


def reference_from(texts: list[Text], test: Text) -> Reference:
    known = frozenset(w for paragraph in texts[0] for line in paragraph for w in line)
    values = [metrics.measured(t, known) for t in texts]
    bounds = {name: metrics.range_of([v[name] for v in values]) for name in values[0] if metrics.ranged(STACK, name)}
    names = list(bounds)
    opt = tuple(name for i, name in enumerate(names) if i % 3 != 2)
    val = tuple(name for i, name in enumerate(names) if i % 3 == 2)
    ceiling = len(metrics.inside(metrics.measured(test, known), bounds))
    target = Counter(w for paragraph in test for line in paragraph for w in line)
    return Reference(bounds, known, opt, val, ceiling, target)


def glyphs_shuffled(text: Text, rng: random.Random) -> Text:
    """Every word's glyphs in a random order: the vocabulary's lengths kept, the word grammar gone."""
    out = []
    for paragraph in text:
        lines = []
        for line in paragraph:
            words = []
            for w in line:
                glyphs = list(w)
                rng.shuffle(glyphs)
                words.append(tuple(glyphs))
            lines.append(words)
        out.append(lines)
    return out


if __name__ == "__main__":
    main()
