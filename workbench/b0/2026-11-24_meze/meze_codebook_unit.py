"""
Does a code without state, one word of the manuscript a word or a syllable of the plain text, make the seam of the
book and its other traits?

Question  I204: a word of the manuscript carries 9 to 10 bits as a type, nearly a Latin word; seam_without_state: no
          stateless cipher letter by letter makes the seam of hands 2 and 3, "a unit of a syllable or of a code
          without state" might (remotefox/remotefox_teorie.md, "Co z dat sedí"; there from `latin ends 3`, not from
          a codebook). Here a codebook: the plain unit (a Latin word, its stem and ending, or a syllable) -> a
          codeword of frame x core x ending, the parts drawn from the words of his four pages.
Codebooks (a plain type keeps its codeword everywhere: no state; the codewords distinct)
  word grammar     a Latin word type -> frame (first unit) + core (the units between) + ending (last unit), each part
                   drawn by its share among the words of his pages (a word of one unit drawn as such, by the share
                   of such words); the commonest Latin types the likeliest codewords (Zipf)
  word grammar rnd the same codewords dealt to the types at random
  word types       a Latin type of rank r -> the manuscript's type of rank r (hands 1 to 3), past their number the
                   grammar's codewords
  stem + ending    a Latin word = stem + inflection (ENDINGS, the longest that leaves a stem of two letters): the
                   stem -> frame + core (grammar, Zipf), the inflection -> an ending unit, the commonest inflection
                   the commonest ending of his pages and so on
  syllable         a Latin syllable (meze_battery_limits.syllables) -> a codeword of the grammar (Zipf); a word of
                   the manuscript is a syllable, the Latin words run together
  word edges       a Latin word -> frame by its first letter, ending by its last letter (by rank of their shares),
  syllable edges   the core drawn to make the codeword distinct: a code without state whose edges carry the plain
                   unit's edge letters
Controls  the manuscript, hands 1 / 2 / 3 (box.control.hands: his reading where he made it, ZL elsewhere); hand 2 with
          the words of every line shuffled; Latin letter by letter (a Latin word a word, a letter a unit: every
          stateless substitution of the 17 letters has these numbers).
Measures  on the first SIZE tokens laid on the lines of hand 2 (box.control.lay_out), the same code for every text
  seam      word_order.seam_bits (I145's measure): MI of the last unit of a word and the first of the next in a line,
            minus the words shuffled in their lines
  edge      the seam of seam_without_state (I208): the same pair on the lines without their first and last word,
            link_bound, minus the in-line null
  link      MI of neighbouring word types on the lines without their first and last word minus the in-line null
            (link_bound, the words' continuity; I208's rule of the edge words)
  H type    stream_bits (I119, I204): bits of the word type, unigram Witten-Bell, every fifth token held out
  length    units a word;  types  distinct words
  spaces    the spaces taken out and found again: P(a space | the unit before, the unit after) learnt on alternate
            blocks of BLOCK lines, a space where it is above 1/2; F1 of the spaces and the share of words found whole
            (both its edges found, no space found inside)
Assumed   by the agent: the cut frame | core | ending (first unit | middle | last unit), the parts independent, Zipf
          by the product of the parts' shares, ENDINGS, the syllable rule, SIZE; the model of the spaces.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_codebook_unit.py > results/2026-11-24_codebook_unit/codebook_unit_run.txt
"""

from __future__ import annotations

import sys
import random
import itertools
import functools
import collections

import numpy as np

from box import sources
from box.control import text as control_text
from box.language import link_bound
from box.language import word_order
from box.language import stream_bits
from box.plaintext import latin17

import meze_battery_limits as limits

SEED = 20261124
SIZE = 10_000
DRAWS = 20
BLOCK = 10
SHAPE = "hand 2"
POOL_TRIES = 200
ENDINGS = (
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

Units = tuple[str, ...]


def main() -> None:
    rng = random.Random(SEED)
    hands = control_text.hands(SIZE)
    print(sources.banner(*hands.values()))
    shape = hands[SHAPE]
    layout = control_text.lay_out(SIZE, shape)
    grammar = Grammar.of_his_pages()
    print(f"codebook_unit: {SIZE} tokens a text on the lines of {SHAPE}; null draws {DRAWS}; seed {SEED}")
    print(grammar.describe())
    latin = latin_words()
    texts: dict[str, list[list[Units]]] = {}
    for name, hand in hands.items():
        texts[f"manuscript {name}"] = [list(line) for line in hand.lines]
    texts["hand 2, words shuffled in line"] = [rng.sample(line, len(line)) for line in hands[SHAPE].lines]
    texts["Latin letter by letter"] = laid([tuple(w) for w in latin], layout)
    books = {
        "word grammar": word_code(latin, grammar.zipf(collections.Counter(latin), rng)),
        "word grammar rnd": word_code(latin, grammar.dealt(collections.Counter(latin), rng)),
        "word types": word_code(latin, manuscript_ranks(latin, hands, grammar, rng)),
        "stem + ending": stem_and_ending(latin, grammar, rng),
        "syllable": syllable_code(latin, grammar, rng),
        "word edges": word_code(latin, grammar.edged(collections.Counter(latin), latin, rng)),
        "syllable edges": syllable_code(latin, grammar, rng, edged=True),
    }
    for name, tokens in books.items():
        texts[f"code: {name}"] = laid(tokens, layout)
        print(f"  {name}: " + " ".join("".join(w) for w in tokens[300:316]))
    print(f"  the Latin under them: {' '.join(''.join(w) for w in latin[300:316])}")

    print(
        f"\n{'text':40s} {'seam':>7s} {'edge':>7s} {'link':>7s} {'H type':>7s} {'length':>7s} {'types':>6s} {'sp F1':>6s} {'words':>6s}"
    )
    for name, lines in texts.items():
        row = measured(lines, shape, rng)
        print(
            f"{name:40s} {row['seam']:7.3f} {row['edge']:7.3f} {row['link']:7.3f} {row['H type']:7.2f} {row['length']:7.2f} {row['types']:6d} {row['F1']:6.3f} {row['whole']:6.3f}",
            flush=True,
        )


def measured(lines: list[list[Units]], shape: control_text.Written, rng: random.Random) -> dict:
    """Every measure of the module on one text (module, Measures)."""
    text = word_order.Written("text", lines, shape.pages[: len(lines)], shape.paragraphs[: len(lines)])
    tokens = [w for line in lines for w in line]
    np_rng = np.random.default_rng(rng.randrange(2**63))
    inner_lines, inner_pages = link_bound.trimmed(lines, list(shape.pages[: len(lines)]))
    inner = link_bound.Coded(inner_lines, inner_pages, edges=True)
    edge = inner.link(np_rng, DRAWS, left_map=inner.last, right_map=inner.first, size=inner.edge_size)[0]
    link = link_bound.Coded(inner_lines, inner_pages).link(np_rng, DRAWS)[0]
    f1, whole = spaces_found(lines)
    return {
        "seam": word_order.seam_bits(text, rng),
        "edge": edge,
        "link": link,
        "H type": stream_bits.stream_bits(["\x1f".join(w) for w in tokens], 0)[0],
        "length": float(np.mean([len(w) for w in tokens])),
        "types": len(set(tokens)),
        "F1": f1,
        "whole": whole,
    }


def spaces_found(lines: list[list[Units]]) -> tuple[float, float]:
    """The spaces taken out and found again (module, Measures: spaces): their F1 and the share of words found whole."""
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
            right_edge = end >= len(guessed) or guessed[end]
            whole += left and right_edge and not any(inside)
            words += 1
            at += len(word)
    precision, recall = right / max(1, found), right / max(1, true)
    return 2 * precision * recall / max(1e-9, precision + recall), whole / max(1, words)


def junctions(line: list[Units]) -> list[tuple[str, str, bool]]:
    """Every pair of neighbouring units of a line and whether a space stands between them."""
    units = [(u, k == len(word) - 1) for word in line for k, u in enumerate(word)]
    return [(a, b, last) for (a, last), (b, _) in itertools.pairwise(units)]


def laid(tokens: list[Units], layout: list) -> list[list[Units]]:
    return link_bound.on_lines(tokens, layout)


@functools.cache
def latin_raw() -> tuple[str, ...]:
    words = [w for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT) for w in line]
    return tuple(w for w in words if latin17.fold(w))[limits.SKIP_WORDS :]


def latin_words() -> list[Units]:
    return [limits.folded(w) for w in latin_raw()[: 3 * SIZE]]


def word_code(latin: list[Units], book: dict[Units, Units]) -> list[Units]:
    return [book[w] for w in latin[:SIZE]]


def manuscript_ranks(latin: list[Units], hands: dict, grammar: Grammar, rng: random.Random) -> dict[Units, Units]:
    """A Latin type of rank r -> the manuscript's type of rank r, past their number the grammar's (Zipf)."""
    ours = collections.Counter(w for hand in hands.values() for line in hand.lines for w in line)
    types = [w for w, _ in ours.most_common()]
    plain = [w for w, _ in collections.Counter(latin).most_common()]
    book = dict(zip(plain, types))
    rest = grammar.zipf(collections.Counter({w: 1 for w in plain[len(types) :]}), rng, taken=set(types))
    return book | rest


def stem_and_ending(latin: list[Units], grammar: Grammar, rng: random.Random) -> list[Units]:
    """A word -> the codeword of its stem (frame + core) and the ending unit of its inflection by rank."""
    cut = [split_inflection("".join(w)) for w in latin[:SIZE]]
    stems = grammar.zipf(collections.Counter(stem for stem, _ in cut), rng, parts=("frame", "core"))
    by_rank = [e for e, _ in grammar.endings.most_common()]
    inflections = [e for e, _ in collections.Counter(e for _, e in cut).most_common()]
    ending_of = {e: (by_rank[k % len(by_rank)],) for k, e in enumerate(inflections)}
    return [stems[stem] + ending_of[ending] for stem, ending in cut]


def split_inflection(word: str) -> tuple[Units, str]:
    for ending in ENDINGS:
        if word.endswith(ending) and len(word) - len(ending) >= 2:
            return tuple(word[: -len(ending)]), ending
    return tuple(word), ""


def syllable_code(latin: list[Units], grammar: Grammar, rng: random.Random, edged: bool = False) -> list[Units]:
    """Every Latin syllable a word of the manuscript (module, Codebooks: syllable, syllable edges)."""
    syllables = [
        tuple(limits.folded(s)) for w in latin_raw()[: 2 * SIZE] for s in limits.syllables(w) if limits.folded(s)
    ][:SIZE]
    counts = collections.Counter(syllables)
    book = grammar.edged(counts, syllables, rng) if edged else grammar.zipf(counts, rng)
    return [book[s] for s in syllables]


class Grammar:
    """The parts of the words of his four pages: the share of one-unit words, frames, cores, endings."""

    def __init__(
        self,
        single: collections.Counter,
        frames: collections.Counter,
        cores: collections.Counter,
        endings: collections.Counter,
    ) -> None:
        self.single = single
        self.frames = frames
        self.cores = cores
        self.endings = endings

    @classmethod
    def of_his_pages(cls) -> Grammar:
        single, frames, cores, endings = (collections.Counter() for _ in range(4))
        for word in sources.pages(only=frozenset(sources.read_pages())).words():
            units = tuple(word.readings(1)[0])
            if len(units) == 1:
                single[units] += 1
            elif units:
                frames[units[0]] += 1
                cores[units[1:-1]] += 1
                endings[units[-1]] += 1
        return cls(single, frames, cores, endings)

    def describe(self) -> str:
        words = sum(self.single.values()) + sum(self.frames.values())
        top = lambda c: " ".join(f"{''.join(k) if isinstance(k, tuple) else k or '-'} {n}" for k, n in c.most_common(8))
        return (
            f"the grammar of his four pages ({words} words): one-unit words {sum(self.single.values())}; {len(self.frames)} frames ({top(self.frames)}), "
            f"{len(self.cores)} cores ({top(self.cores)}), {len(self.endings)} endings ({top(self.endings)})"
        )

    def zipf(
        self,
        plain: collections.Counter,
        rng: random.Random,
        parts: tuple[str, ...] = ("frame", "core", "ending"),
        taken: set | None = None,
    ) -> dict:
        """The plain types, commonest first, onto distinct codewords, likeliest first."""
        words = self.drawn(len(plain), rng, parts, taken or set())
        return dict(zip([w for w, _ in plain.most_common()], words))

    def edged(self, plain: collections.Counter, tokens: list[Units], rng: random.Random) -> dict:
        """
        Codewords whose frame is a function of the plain type's first letter and whose ending of its last letter
        (the commonest first letter of the tokens the commonest frame, and so on), the core drawn to make it distinct.
        """
        frames = [f for f, _ in self.frames.most_common()]
        endings = [e for e, _ in self.endings.most_common()]
        firsts = [x for x, _ in collections.Counter(t[0] for t in tokens).most_common()]
        lasts = [x for x, _ in collections.Counter(t[-1] for t in tokens).most_common()]
        frame_of = {x: frames[k % len(frames)] for k, x in enumerate(firsts)}
        ending_of = {x: endings[k % len(endings)] for k, x in enumerate(lasts)}
        cores, weights = list(self.cores), list(self.cores.values())
        out: dict[Units, Units] = {}
        seen: set[Units] = set()
        for plain_type, _ in plain.most_common():
            for _ in range(POOL_TRIES):
                word = (frame_of[plain_type[0]], *rng.choices(cores, weights=weights)[0], ending_of[plain_type[-1]])
                if word not in seen:
                    break
            else:
                raise ValueError(f"no distinct codeword for {plain_type} in {POOL_TRIES} draws")
            seen.add(word)
            out[plain_type] = word
        return out

    def dealt(self, plain: collections.Counter, rng: random.Random) -> dict:
        words = self.drawn(len(plain), rng, ("frame", "core", "ending"), set())
        rng.shuffle(words)
        return dict(zip(list(plain), words))

    def drawn(self, n: int, rng: random.Random, parts: tuple[str, ...], taken: set) -> list[Units]:
        """n distinct codewords drawn by the shares of the parts, sorted by their probability."""
        pools = {"frame": self.frames, "core": self.cores, "ending": self.endings}
        total = sum(self.single.values()) + sum(self.frames.values())
        single_share = sum(self.single.values()) / total if "ending" in parts else 0.0
        found: dict[Units, float] = {}
        tries = 0
        while len(found) < n:
            tries += 1
            if tries > POOL_TRIES * n:
                raise ValueError(f"the grammar makes only {len(found)} distinct codewords of {n}")
            if rng.random() < single_share:
                word = rng.choices(list(self.single), weights=list(self.single.values()))[0]
                p = self.single[word] / total
            else:
                chosen = [rng.choices(list(pools[part]), weights=list(pools[part].values()))[0] for part in parts]
                word = tuple(itertools.chain.from_iterable(c if isinstance(c, tuple) else (c,) for c in chosen))
                p = float(np.prod([pools[part][c] / sum(pools[part].values()) for part, c in zip(parts, chosen)]))
            if word and word not in found and word not in taken:
                found[word] = p
        return sorted(found, key=lambda w: -found[w])


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
