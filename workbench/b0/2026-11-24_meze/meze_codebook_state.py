"""
A codebook of words with a state of one unit across the space: does any member give every trait of the book at once?

Question  I387: a codebook without state gives the bits a word, the length and the spaces of the book but a tenth to a
          fifth of its seam; the subagent's hypothesis (b) there: the end of a word sets a state the start of the next
          word is written from, the content of the word does not depend on it. A generator, not a reader: does a
          member give the seam, the words' continuity, the bits a word, the length, the spaces and the bench rule of
          I330 / I384 together, and how many bits a word are left for the content?
Word      head + body. The body is the codeword of the plain type (held-out Latin, latin17.PLANT_TEXT): drawn from
          the parts of the words of his four pages (core x ending, the parts independent, the likeliest bodies to the
          commonest types, Zipf); its last unit is the ending that sets the state for the next word. The head is
          written from the state: drawn from P(head | state) learnt on hands 1 to 3 (box.control.hands).
Axes      (every member of the product; none chosen)
  state   what of the word before carries it: `last` (its last unit), `last2` (its last two units), `class` (the class
          of its end: y n r l s m o other); a state seen fewer than BACK_OFF times backs off to its last unit's class
  head    what the state decides in the next word: `first` (its first unit; the body the rest), `bench` (`first`, and
          every `k` / `t` of the body written as a bench `ckh` / `cth` with P(bench | state), I330 / I384; benches of
          the body grammar read bare), `prefix` (every unit before a gallows in the first three units: the choice
          `o` / `y` / `qo` / nothing before `k` / `t` and the like; else the first unit)
  tie     `det` the likeliest head of the state; `learnt` a head drawn from P(head | state) as the hands have it;
          `half` half of the heads drawn from P(head) whatever the state
  reset   `reset`: a line's first word from the state `^` (P(head | first word of a line)); `carry`: from the last
          word of the line before
Content   (the agent's axis beyond the brief, only with tie `learnt` and `reset`) what a body codes: a Latin word,
          its stem (INFLECTIONS cut off), a Latin syllable (the rule of meze_battery_limits.py; folded `q` reads `c`).
Controls  hands 1 / 2 / 3; hand 2 with the words of every line shuffled (the seam must go); the generator with no tie
          (heads from P(head), body as `first`), drawn a token and fixed a type: the second is I387's stateless
          codebook, its numbers must come back.
Measures  on SIZE tokens laid on the lines of hand 2, the code of meze_codebook_unit.py (I387) repeated here
          (a try carries one script): seam word_order.seam_bits (I145), edge (link_bound, lines without their edge
          words, I208), link (MI of neighbouring word types, lines without their edge words, minus the in-line null),
          H type (stream_bits, I119), length, types, spaces (the rule of pairs, I372: P(space | unit before, unit
          after) on alternate blocks, F1 and words found whole), the bench rule (share of benches among `k` / `t` of
          words after an end in n r s, after y o, in the first word of a line), and H(head | state) (plug-in, the
          `first` cut and the state `last`): the bits a word the head spends that are not the body's.
Fits      a measure fits when it lies in the hands' range widened by FIT_MARGIN of the range's middle on each side;
          the bench rule fits when after n r s > after y o > first word. A member fits the book when all seven fit.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_codebook_state.py list
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_codebook_state.py run --part 0 --parts 6 > results/2026-11-24_codebook_state/part_0_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_codebook_state.py content > results/2026-11-24_codebook_state/content_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_codebook_state.py show --member class,prefix,learnt,reset > results/2026-11-24_codebook_state/show_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import argparse
import itertools
import functools
import collections
from dataclasses import dataclass

import numpy as np

from box import report
from box import sources
from box.language import link_bound
from box.plaintext import latin17
from box.language import word_order
from box.language import stream_bits
from box.control import text as control_text

SEED = 20261124
SIZE = 10_000
DRAWS = 20
BLOCK = 10
SHAPE = "hand 2"
SKIP_WORDS = 300
POOL_TRIES = 200
BACK_OFF = 5
FIT_MARGIN = 0.05
GALLOWS = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
BENCHED = {"k": "ckh", "t": "cth"}
BARE = {"ckh": "k", "cth": "t"}
STATES = ("last", "last2", "class")
HEADS = ("first", "bench", "prefix")
TIES = ("det", "learnt", "half")
RESETS = ("reset", "carry")
CONTENTS = ("word", "stem", "syllable")
VOWELS = set("aeiouy")
DIPHTHONGS = ("ae", "oe", "au")
MUTA_LIQUIDA = {a + b for a in "bcdfgpt" for b in "lr"} | {"ch", "ph", "th", "qu", "gu"}
INFLECTIONS = (
    "ibus",
    "orum",
    "arum",
    "ntur",
    "tur",
    "ium",
    "ius",
    "nt",
    "ur",
    "ae",
    "am",
    "as",
    "em",
    "es",
    "is",
    "os",
    "um",
    "us",
    "a",
    "e",
    "i",
    "o",
    "u",
    "t",
    "s",
    "m",
)
MEASURES = ("seam", "edge", "link", "H type", "length", "types", "sp F1", "words", "b nrs", "b yo", "b first", "H head")
FITTED = ("seam", "link", "H type", "length", "sp F1", "words")
SHOWN_LINES = 20

Units = tuple[str, ...]


def main() -> None:
    args = parse_args()
    members = list(itertools.product(STATES, HEADS, TIES, RESETS))
    if args.command == "list":
        print(f"{len(members)} members: " + "; ".join(",".join(m) for m in members))
        return

    world = World.built()
    if args.command == "show":
        show(world, tuple(args.member.split(",")))
        return
    if args.command == "content":
        print(sources.banner(*world.hands.values()))
        print(
            f"codebook_state, the content axis (the agent's, beyond the brief): every state x head, tie learnt, reset; contents {', '.join(CONTENTS[1:])}"
        )
        print("  " + header())
        chosen = [(*m, c) for c in CONTENTS[1:] for m in itertools.product(STATES, HEADS, ("learnt",), ("reset",))]
        progress = report.Progress(report.job_name(), total=len(chosen), part="content", unit="member")
        for member in chosen:
            values = measured(world.generated(member), world)
            print(row(",".join(member), values, world.fits(values)), flush=True)
            progress.advance(1, ",".join(member))
        progress.finish()
        return

    mine = members[args.part :: args.parts]
    if args.limit:
        mine = mine[: args.limit]
    print(sources.banner(*world.hands.values()))
    print(
        f"codebook_state: part {args.part}/{args.parts}, {len(mine)} of {len(members)} members; {SIZE} tokens a text on the lines of {SHAPE}; null draws {DRAWS}; seed {SEED}"
    )
    print(world.grammar_line())
    print("  " + header())
    progress = report.Progress(
        report.job_name(), total=len(mine) + (6 if args.part == 0 else 0), part="members", unit="text"
    )
    if args.part == 0:
        for name, lines in world.references():
            print(row(name, measured(lines, world)), flush=True)
            progress.advance(1, name)
        print(
            row("no tie, head drawn a token", measured(world.generated(("last", "first", "none", "reset")), world)),
            flush=True,
        )
        print(
            row(
                "no tie, head fixed a type (I387)",
                measured(world.generated(("last", "first", "fixed", "reset")), world),
            ),
            flush=True,
        )
        progress.advance(2, "no tie")
    for member in mine:
        values = measured(world.generated(member), world)
        print(row(",".join(member), values, world.fits(values)), flush=True)
        progress.advance(1, ",".join(member))
    progress.finish()
    print("  hands' ranges: " + "; ".join(f"{m} {lo:.3f} .. {hi:.3f}" for m, (lo, hi) in world.ranges().items()))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="the members")
    runner = commands.add_parser("run", help="the members of a part, part 0 with the references")
    runner.add_argument("--part", type=int, default=0)
    runner.add_argument("--parts", type=int, default=1)
    runner.add_argument("--limit", type=int, default=0)
    commands.add_parser("content", help="the content axis: stems and syllables instead of words, tie learnt, reset")
    shower = commands.add_parser("show", help="lines of one member beside f66r.54 to .56")
    shower.add_argument("--member", required=True)
    return parser.parse_args()


def header() -> str:
    return f"{'text':32s} " + " ".join(f"{m:>7s}" for m in MEASURES) + "  fits"


def row(name: str, values: dict, fits: dict | None = None) -> str:
    cells = " ".join(f"{values[m]:7d}" if m == "types" else f"{values[m]:7.3f}" for m in MEASURES)
    told = (
        "" if fits is None else f"  {sum(fits.values())}/{len(fits)} " + " ".join(m for m, ok in fits.items() if not ok)
    )
    return f"  {name:32s} {cells}{told}"


def show(world: World, member: tuple[str, ...]) -> None:
    """SHOWN_LINES lines of a member beside f66r.54 to .56 (module, show)."""
    print(sources.banner(sources.page("f66r")))
    lines = world.generated(member)
    print(f"member {','.join(member)}: the first {SHOWN_LINES} lines of {SIZE} tokens on the lines of {SHAPE}")
    for k, line in enumerate(lines[:SHOWN_LINES], 1):
        print(f"  {k:2d}  " + " ".join("".join(w) for w in line))
    print("f66r, his reading:")
    for line in sources.f66r.lines():
        if line[0].locus in ("f66r.54", "f66r.55", "f66r.56"):
            print(f"  {line[0].locus}  " + " ".join("".join(w.readings(1)[0]) for w in line))
    generated = collections.Counter(w for line in lines for w in line)
    book = collections.Counter(w for line in world.hands[SHAPE].lines for w in line)
    missing = [w for w, _ in book.most_common(400) if w not in generated][:25]
    extra = [w for w, _ in generated.most_common(400) if w not in book][:25]
    print("  common words of hand 2 the member never writes: " + " ".join("".join(w) for w in missing))
    print("  common words of the member hand 2 never writes: " + " ".join("".join(w) for w in extra))
    heads = collections.Counter(w[0] for w in book.elements())
    mine = collections.Counter(w[0] for w in generated.elements())
    print(
        "  first units, hand 2 / member: "
        + " ".join(
            f"{u} {heads[u] / max(1, sum(heads.values())):.3f}/{mine[u] / max(1, sum(mine.values())):.3f}"
            for u, _ in heads.most_common(10)
        )
    )


def measured(lines: list[list[Units]], world: World) -> dict:
    """Every measure of the module on one text (module, Measures)."""
    rng = random.Random(SEED)
    pages = list(world.shape.pages[: len(lines)])
    text = word_order.Written("text", lines, pages, list(world.shape.paragraphs[: len(lines)]))
    tokens = [w for line in lines for w in line]
    np_rng = np.random.default_rng(rng.randrange(2**63))
    inner_lines, inner_pages = link_bound.trimmed(lines, pages)
    inner = link_bound.Coded(inner_lines, inner_pages, edges=True)
    f1, whole = spaces_found(lines)
    after_nrs, after_yo, first = bench_rule(lines)
    return {
        "seam": word_order.seam_bits(text, rng),
        "edge": inner.link(np_rng, DRAWS, left_map=inner.last, right_map=inner.first, size=inner.edge_size)[0],
        "link": link_bound.Coded(inner_lines, inner_pages).link(np_rng, DRAWS)[0],
        "H type": stream_bits.stream_bits(["\x1f".join(w) for w in tokens], 0)[0],
        "length": float(np.mean([len(w) for w in tokens])),
        "types": len(set(tokens)),
        "sp F1": f1,
        "words": whole,
        "b nrs": after_nrs,
        "b yo": after_yo,
        "b first": first,
        "H head": head_entropy(lines),
    }


def spaces_found(lines: list[list[Units]]) -> tuple[float, float]:
    """The rule of pairs (I372): P(space | unit before, unit after) on alternate blocks; F1 and words found whole."""
    blocks = [lines[i : i + BLOCK] for i in range(0, len(lines), BLOCK)]
    train = [line for k, block in enumerate(blocks) if k % 2 == 0 for line in block]
    test = [line for k, block in enumerate(blocks) if k % 2 == 1 for line in block]
    spaces: collections.Counter = collections.Counter()
    pairs: collections.Counter = collections.Counter()
    for line in train:
        for before, after, space in junctions(line):
            pairs[(before, after)] += 1
            spaces[(before, after)] += space
    found = right = true = whole = words = 0
    for line in test:
        guessed = [(spaces[(b, a)] + 0.5) / (pairs[(b, a)] + 1) > 0.5 for b, a, _ in junctions(line)]
        actual = [space for _, _, space in junctions(line)]
        found += sum(guessed)
        true += sum(actual)
        right += sum(g and s for g, s in zip(guessed, actual))
        at = 0
        for word in line:
            inside = guessed[at : at + len(word) - 1]
            left = at == 0 or guessed[at - 1]
            end = at + len(word) - 1
            whole += left and (end >= len(guessed) or guessed[end]) and not any(inside)
            words += 1
            at += len(word)
    precision, recall = right / max(1, found), right / max(1, true)
    return 2 * precision * recall / max(1e-9, precision + recall), whole / max(1, words)


def junctions(line: list[Units]) -> list[tuple[str, str, bool]]:
    units = [(u, k == len(word) - 1) for word in line for k, u in enumerate(word)]
    return [(a, b, last) for (a, last), (b, _) in itertools.pairwise(units)]


def bench_rule(lines: list[list[Units]]) -> tuple[float, float, float]:
    """The share of benches among the `k` / `t` of words after an end in n r s, after y o, and in the first word of a line."""
    counts = {"nrs": [0, 0], "yo": [0, 0], "first": [0, 0]}
    for line in lines:
        for index, word in enumerate(line):
            gallows = [u for u in word if u in ("k", "t", "ckh", "cth")]
            if not gallows:
                continue
            where = (
                "first"
                if index == 0
                else {"n": "nrs", "r": "nrs", "s": "nrs", "y": "yo", "o": "yo"}.get(end_class(line[index - 1][-1]))
            )
            if where is None:
                continue
            counts[where][0] += sum(u in ("ckh", "cth") for u in gallows)
            counts[where][1] += len(gallows)
    return tuple(c[0] / max(1, c[1]) for c in counts.values())


def head_entropy(lines: list[list[Units]]) -> float:
    """H(first unit | last unit of the word before) inside lines, plug-in, bits."""
    pairs = collections.Counter((a[-1], b[0]) for line in lines for a, b in itertools.pairwise(line))
    by_state: dict[str, int] = collections.Counter()
    for (state, _), n in pairs.items():
        by_state[state] += n
    total = sum(pairs.values()) or 1
    return -sum(n * math.log2(n / by_state[state]) for (state, _), n in pairs.items()) / total


def end_class(unit: str) -> str:
    """The class of a word's end by the last letter of its last unit (y n r l s m o, else other)."""
    last = unit[-1] if unit else ""
    return last if last in "ynrlsmo" else "other"


def state_of(word: Units, kind: str) -> tuple:
    if kind == "last":
        return (word[-1],)
    if kind == "last2":
        return tuple(word[-2:])
    return (end_class(word[-1]),)


def cut(word: Units, head: str) -> tuple[Units, Units]:
    """A word into head and body under the axis `head` (module, Axes)."""
    if head == "prefix":
        for at, unit in enumerate(word[:3]):
            if unit in GALLOWS:
                return tuple(word[:at]), tuple(word[at:])
    return tuple(word[:1]), tuple(word[1:])


class World:
    """Everything a member is generated from and judged against, built once."""

    def __init__(self, hands: dict, his_words: list[Units], latin: list[Units]) -> None:
        self.hands = hands
        self.shape = hands[SHAPE]
        self.layout = control_text.lay_out(SIZE, self.shape)
        self.his_words = his_words
        self.latin = latin
        self.hand_rows = {name: measured([list(line) for line in hand.lines], self) for name, hand in hands.items()}

    @classmethod
    def built(cls) -> World:
        hands = control_text.hands(SIZE)
        his = [tuple(w.readings(1)[0]) for w in sources.pages(only=frozenset(sources.read_pages())).words()]
        words = [w for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT) for w in line]
        latin = [tuple(latin17.LETTERS17[x] for x in latin17.fold(w)) for w in words]
        latin = [w for w in latin if w][SKIP_WORDS : SKIP_WORDS + SIZE]
        return cls(hands, [w for w in his if w], latin)

    def grammar_line(self) -> str:
        return f"the bodies from the words of his four pages ({len(self.his_words)}); the heads learnt on hands 1 to 3 ({sum(len(l) for h in self.hands.values() for l in h.lines)} tokens)"

    def references(self) -> list[tuple[str, list[list[Units]]]]:
        rng = random.Random(SEED)
        out = [(f"manuscript {name}", [list(line) for line in hand.lines]) for name, hand in self.hands.items()]
        out.append(("hand 2, words shuffled in line", [rng.sample(list(line), len(line)) for line in self.shape.lines]))
        return out

    def ranges(self) -> dict[str, tuple[float, float]]:
        out = {}
        for m in FITTED:
            values = [row[m] for row in self.hand_rows.values()]
            lo, hi = min(values), max(values)
            margin = FIT_MARGIN * (lo + hi) / 2
            out[m] = (lo - margin, hi + margin)
        return out

    def fits(self, values: dict) -> dict[str, bool]:
        out = {m: lo <= values[m] <= hi for m, (lo, hi) in self.ranges().items()}
        out["bench"] = values["b nrs"] > values["b yo"] > values["b first"]
        return out

    def generated(self, member: tuple[str, ...]) -> list[list[Units]]:
        """The member's text: the held-out Latin's words a body each, heads from the state, on the lines of hand 2."""
        state_kind, head_kind, tie, reset, *rest = member
        content = rest[0] if rest else "word"
        rng = random.Random(f"{SEED} {','.join(member)}")
        tables = self.tables(state_kind, head_kind)
        plain = self.content(content)
        bodies = self.bodies(head_kind, plain, rng)
        fixed = {w: tables.head(("^",), "none", rng) for w in bodies} if tie == "fixed" else {}
        tokens = [bodies[w] for w in plain]
        heads_of = [fixed.get(w) for w in plain]
        lines = link_bound.on_lines(tokens, self.layout)
        fixed_lines = link_bound.on_lines(heads_of, self.layout)
        out, before = [], None
        for line, fixed_line in zip(lines, fixed_lines):
            row = []
            for index, body in enumerate(line):
                if index == 0 and (reset == "reset" or before is None):
                    state = ("^",)
                else:
                    state = state_of(before, state_kind)
                head = fixed_line[index] if tie == "fixed" else tables.head(state, tie, rng)
                if head_kind == "bench":
                    body = tables.benched(body, state, tie, rng)
                word = tuple(head) + tuple(body)
                row.append(word)
                before = word
            out.append(row)
        return out

    @functools.cache
    def tables(self, state_kind: str, head_kind: str) -> Tables:
        heads: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
        benches: dict[tuple, list[int]] = collections.defaultdict(lambda: [0, 0])
        for hand in self.hands.values():
            for line in hand.lines:
                for index, word in enumerate(line):
                    state = ("^",) if index == 0 else state_of(line[index - 1], state_kind)
                    heads[state][cut(word, head_kind)[0]] += 1
                    for unit in word:
                        if unit in ("k", "t", "ckh", "cth"):
                            benches[state][0] += unit in ("ckh", "cth")
                            benches[state][1] += 1
        return Tables(state_kind, dict(heads), dict(benches))

    @functools.cache
    def bodies_of(self, head_kind: str) -> tuple[collections.Counter, collections.Counter, collections.Counter]:
        """The parts of the bodies of his pages' words: whole bodies of one unit, cores, endings (benches read bare)."""
        single, cores, endings = collections.Counter(), collections.Counter(), collections.Counter()
        for word in self.his_words:
            _, body = cut(word, head_kind)
            if head_kind == "bench":
                body = tuple(BARE.get(u, u) for u in body)
            if len(body) == 1:
                single[body] += 1
            elif body:
                cores[body[:-1]] += 1
                endings[body[-1]] += 1
        return single, cores, endings

    @functools.cache
    def content(self, kind: str) -> tuple[Units, ...]:
        """SIZE plain units: Latin words, their stems (the inflection of INFLECTIONS cut off), or their syllables."""
        if kind == "word":
            return tuple(self.latin)
        if kind == "stem":
            return tuple(stem_of(w) for w in self.latin)
        return tuple(s for w in self.latin for s in syllables(w))[:SIZE]

    def bodies(self, head_kind: str, plain: tuple[Units, ...], rng: random.Random) -> dict[Units, Units]:
        """The plain types, commonest first, onto distinct bodies, likeliest first."""
        single, cores, endings = self.bodies_of(head_kind)
        total = sum(single.values()) + sum(cores.values())
        types = [w for w, _ in collections.Counter(plain).most_common()]
        found: dict[Units, float] = {}
        tries = 0
        while len(found) < len(types):
            tries += 1
            if tries > POOL_TRIES * len(types):
                raise ValueError(f"the grammar makes only {len(found)} distinct bodies of {len(types)}")
            if rng.random() < sum(single.values()) / total:
                body = rng.choices(list(single), weights=list(single.values()))[0]
                p = single[body] / total
            else:
                core = rng.choices(list(cores), weights=list(cores.values()))[0]
                ending = rng.choices(list(endings), weights=list(endings.values()))[0]
                body = core + (ending,)
                p = cores[core] / sum(cores.values()) * endings[ending] / sum(endings.values())
            if body and body not in found:
                found[body] = p
        return dict(zip(types, sorted(found, key=lambda b: -found[b])))


def stem_of(word: Units) -> Units:
    text = "".join(word)
    for ending in INFLECTIONS:
        if text.endswith(ending) and len(text) - len(ending) >= 2:
            return word[: -len(ending)]
    return word


def syllables(word: Units) -> list[Units]:
    """A folded Latin word cut into syllables (meze_battery_limits.syllables, the same rule)."""
    text = "".join(word)
    nuclei, at = [], 0
    while at < len(text):
        if text[at] in VOWELS and not (
            text[at] == "u" and at and text[at - 1] in "cg" and at + 1 < len(text) and text[at + 1] in VOWELS
        ):
            end = at + 2 if text[at : at + 2] in DIPHTHONGS else at + 1
            nuclei.append((at, end))
            at = end
            continue
        at += 1
    if len(nuclei) < 2:
        return [word]

    cuts = []
    for (_, end), (start, _) in itertools.pairwise(nuclei):
        between = text[end:start]
        if len(between) <= 1:
            cuts.append(end)
        elif between[-2:] in MUTA_LIQUIDA:
            cuts.append(start - 2)
        else:
            cuts.append(start - 1)
    bounds = [0, *cuts, len(text)]
    return [tuple(text[a:b]) for a, b in itertools.pairwise(bounds) if b > a]


@dataclass
class Tables:
    """P(head | state) and P(bench | state) as the hands have them, with the back-off of a thin state."""

    state_kind: str
    heads: dict[tuple, collections.Counter]
    benches: dict[tuple, list[int]]

    def __post_init__(self) -> None:
        self.marginal: collections.Counter = collections.Counter()
        for counts in self.heads.values():
            self.marginal.update(counts)
        self.by_class: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
        for state, counts in self.heads.items():
            self.by_class[self.backed(state)].update(counts)

    def backed(self, state: tuple) -> tuple:
        return state if state == ("^",) else (end_class(state[-1]),)

    def counts_of(self, state: tuple) -> collections.Counter:
        if sum(self.heads.get(state, {}).values()) >= BACK_OFF:
            return self.heads[state]
        return self.by_class.get(self.backed(state)) or self.marginal

    def head(self, state: tuple, tie: str, rng: random.Random) -> Units:
        if tie == "none" or (tie == "half" and rng.random() < 0.5):
            counts = self.marginal
        else:
            counts = self.counts_of(state)
        if tie == "det":
            return max(counts, key=counts.get)
        return rng.choices(list(counts), weights=list(counts.values()))[0]

    def benched(self, body: Units, state: tuple, tie: str, rng: random.Random) -> Units:
        bench, total = self.benches.get(state, [0, 0])
        if total < BACK_OFF:
            bench, total = sum(v[0] for v in self.benches.values()), sum(v[1] for v in self.benches.values())
        share = bench / max(1, total)
        out = []
        for unit in body:
            if unit in BENCHED:
                take = share > 0.5 if tie == "det" else rng.random() < share
                out.append(BENCHED[unit] if take else unit)
                continue
            out.append(unit)
        return tuple(out)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
