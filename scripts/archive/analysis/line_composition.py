"""
Does a line have a composition that a text transposed inside the line would leave?

RemoteFox reads the centre of f57v as "swap the strings". Words swapped inside a line by any rule, another
rule for every line if need be, keep nothing of their order for us (FAKTA F25), but the line keeps what it is
made of. A language leaves a balance there: nine letters in a row hold their vowels and consonants more evenly
than nine letters drawn at random, so the count of a class of letters per line varies less than by chance. The
measure asks for any such balance without knowing the classes, and it does not look at the order at all.

Measure   Inner words of a line. Every word is given a class (the word itself, or a piece of it); the counts
          of the TOP commonest classes per line; their covariance over the lines minus the covariance under
          the null, scaled by the mean counts. The smallest eigenvalue is the most balanced mix of classes
          there is (-1 would be a mix whose count per line never varies), the largest the mix that goes
          together most (the colour of the line). z against the same of the shuffled texts. A mix is
          balanced when its classes take turns (vowels and consonants) and also when two classes always
          come together and the mix is their difference (q and u; the two halves of a word written with a
          space), so for the words of the manuscript the classes with the largest weights are printed.
Null      The words permuted among the inner places of the page: the page and the lengths of the lines stay,
          what a line is made of goes. A second null permutes only among places whose word has the same
          number of glyphs: a line is filled to the margin, long words leave room for fewer, and that
          balance is no cipher.
Planted   A Latin text one letter per word by a table dealt over the word types of the manuscript (the balance
          of twenty letters is then spread over hundreds of types), the same text read by its key (the
          classes are the letters: the measure must see it), with 0, 25 and 50 % of null words; a table
          dealt over a piece of the word, the classes being that piece; and a Latin text word for word, to
          see what the measure says of units larger than a letter. Coloured: the same table over words, but
          the scribe takes, among the words of the letter, one with the ending the manuscript has at that
          place. The lines of the manuscript are coloured (neighbours share the ending), a plain planted
          text is not, and a colour laid over the letters could blur their balance.
First     The first run had no coloured control and read the plain one as power. A try with the paragraph
          as the unit (words in any order inside a paragraph) saw nothing even in the planted text read by
          its key: paragraphs differ too much in size for this measure. It is not kept.
Text      As written and cleaned; hands 2 and 3 together and every hand apart. Free variants merged. First
          and last word of a line left out, lines with fewer than INNER inner words too. The forms with
          glued words cut are left out: the pieces of one word stay in one line, which is a balance by
          construction; the last row of the output shows it for hands 2 and 3 cut carefully.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/line_composition.py > line_composition_run.txt
"""

from __future__ import annotations

import numpy as np
from lines import GLYPHS
from collections import Counter
from shape_or_word import PIECES
from dataclasses import dataclass
from collections import defaultdict
from table_cipher_bench import Line
from table_cipher_bench import NULL
from table_cipher_bench import text
from collections.abc import Callable
from collections.abc import Hashable
from table_cipher_bench import dealt
from tie_by_distance import words_of
from tie_by_distance import laid_into
from table_cipher_bench import planted
from table_cipher_bench import letters_of
from table_cipher_bench import planted_over

TOP = 150
SHUFFLES = 100
INNER = 3
FLOOR = 20
PLAIN = "latin_platearius_practica"
SHOWN = 6
NULL_SHARES = (0.0, 0.25, 0.5)
PLANTED_HANDS = ("23", "1", "2", "3")
PLANTED_PIECES = ("ending", "beginning", "tall sign", "second glyph", "core", "core + ending")
HANDS = ("23", "1", "2", "3")
CUT = ("noise", "letters", "careful", "merged")
FORMS = (
    ("as written", ("unreadable", "merged")),
    ("cleaned", ("noise", "letters", "merged")),
)

Kind = Callable[[str], Hashable]


def main() -> None:
    rng = np.random.default_rng(13)
    latin = letters_of(PLAIN)
    print("balance of the classes of words inside a line: smallest eigenvalue of the covariance of the counts per line above the null (z), largest (z); null = words permuted among the inner places of the page | among places with a word of the same number of glyphs")
    for hands in PLANTED_HANDS:
        lines = text(FORMS[0][1], hands)
        for nulls in NULL_SHARES:
            made, key = planted(lines, latin, nulls, 0.0, rng)
            report(f"table over words, lines of hands {hands}, nulls {nulls}: classes are the words", made, whole, rng)
            report("   the same text read by its key: classes are the letters", made, lambda word: key[word] or None, rng)

        report(f"coloured table over words, lines of hands {hands}, nulls 0.0: classes are the words", coloured(lines, latin, 0.0, rng), whole, rng)
        report(f"coloured table over words, lines of hands {hands}, nulls 0.25: classes are the words", coloured(lines, latin, 0.25, rng), whole, rng)
        for name in PLANTED_PIECES:
            report(f"table over {name}, lines of hands {hands}: classes are {name}", planted_over(lines, PIECES[name], latin, 0.0, rng)[0], PIECES[name], rng)

    report("latin, word for word: classes are the words", laid_into(text(FORMS[0][1], "23"), words_of(PLAIN)), whole, rng)
    for form, layers in FORMS:
        for hands in HANDS:
            lines = text(layers, hands)
            report(f"{form}, hands {hands}: words", lines, whole, rng)
            for name, piece in PIECES.items():
                report(f"{form}, hands {hands}: {name}", lines, piece, rng)

    print(f"\nthe {SHOWN} words with the largest weights in the most balanced mix, as written; null = words permuted among the inner places of the page | among places with a word of the same number of glyphs")
    for hands in HANDS:
        counted = counted_of(text(FORMS[0][1], hands), whole)
        print(f"hands {hands:<2} | {counted.most_balanced(counted.page, rng)} | {counted.most_balanced(counted.sized, rng)}", flush=True)

    print("\nwhy the forms with glued words cut are left out: the pieces of one word stay in one line")
    report("cut carefully, hands 23: words", text(CUT, "23"), whole, rng)


def report(name: str, lines: list[Line], kind: Kind, rng: np.random.Generator) -> None:
    counted = counted_of(lines, kind)
    print(f"{name:<78} {counted.classes:>3} classes {counted.lines:>5} lines | {counted.balance(counted.page, rng)} | {counted.balance(counted.sized, rng)}", flush=True)


def coloured(lines: list[Line], plain: str, nulls: float, rng: np.random.Generator) -> list[Line]:
    """
    One letter per word by a table dealt over the word types (table_cipher_bench.dealt); among the types of
    the letter the scribe draws, by frequency, one with the ending the manuscript has at that place, and any
    type of the letter when none has it.
    """
    counts = Counter(word for line in lines for word in line.words)
    key = dealt(counts, Counter(plain), nulls, rng)
    members: dict[tuple, list[str]] = defaultdict(list)
    for word, unit in key.items():
        members[unit, None].append(word)
        members[unit, PIECES["ending"](word)].append(word)

    draw = {}
    for at, words in members.items():
        weights = np.array([counts[word] for word in words], dtype=float)
        draw[at] = (words, np.cumsum(weights / weights.sum()))

    feed = iter(letter for letter in plain if (letter, None) in draw)
    out = []
    for line in lines:
        made = []
        for word in line.words:
            unit = NULL if (NULL, None) in draw and rng.random() < nulls else next(feed)
            words, steps = draw.get((unit, PIECES["ending"](word))) or draw[unit, None]
            made.append(words[min(int(np.searchsorted(steps, rng.random())), len(words) - 1)])

        out.append(Line(line.page, line.paragraph, made))

    return out


def counted_of(lines: list[Line], kind: Kind) -> Counted:
    kept = [line for line in lines if len(line.words) >= INNER + 2]
    return Counted.of([line.words[1:-1] for line in kept], [line.page for line in kept], kind)


def whole(word: str) -> str:
    return word


def extremes(seen: np.ndarray, awaited: np.ndarray, scale: np.ndarray) -> tuple[float, float]:
    """
    The smallest and the largest eigenvalue of the covariance above the awaited one, scaled by the mean counts.
    """
    values = np.linalg.eigvalsh((seen - awaited) / np.sqrt(np.outer(scale, scale)))
    return float(values[0]), float(values[-1])


@dataclass
class Counted:
    """
    The inner words as arrays: the class of every token (the number of classes stands for a class that is not
    counted), its line, and the two pools of places it may be exchanged with under the nulls.
    """

    names: list[Hashable]
    kinds: np.ndarray
    line: np.ndarray
    page: np.ndarray
    sized: np.ndarray
    lines: int

    @property
    def classes(self) -> int:
        return len(self.names)

    @classmethod
    def of(cls, lines: list[list[str]], pages: list[str], kind: Kind) -> Counted:
        seen = {word: kind(word) for words in lines for word in words}
        counts = Counter(seen[word] for words in lines for word in words if seen[word] is not None)
        names = [name for name, n in counts.most_common(TOP) if n >= FLOOR]
        index = {name: i for i, name in enumerate(names)}
        pools: dict[Hashable, int] = {}
        kinds, line_of, page, sized = [], [], [], []
        for number, (words, where) in enumerate(zip(lines, pages)):
            for word in words:
                kinds.append(index.get(seen[word], len(names)))
                line_of.append(number)
                page.append(pools.setdefault(where, len(pools)))
                sized.append(pools.setdefault((where, len(GLYPHS.findall(word))), len(pools)))

        return cls(names, np.array(kinds), np.array(line_of), np.array(page), np.array(sized), len(lines))

    def covariance(self, kinds: np.ndarray) -> np.ndarray:
        keep = kinds < self.classes
        counts = np.zeros((self.lines, self.classes))
        np.add.at(counts, (self.line[keep], kinds[keep]), 1)
        return np.cov(counts, rowvar=False, bias=True)

    def mixed(self, pool: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        places = np.argsort(pool, kind="stable")
        drawn = np.lexsort((rng.random(len(pool)), pool))
        out = np.empty_like(self.kinds)
        out[places] = self.kinds[drawn]
        return out

    def balance(self, pool: np.ndarray, rng: np.random.Generator) -> str:
        """
        The smallest and the largest eigenvalue above the null that permutes inside the pool, each with its z.
        """
        scale = self.scale()
        runs = np.array([self.covariance(self.mixed(pool, rng)) for _ in range(SHUFFLES)])
        awaited = runs.mean(0)
        low, high = extremes(self.covariance(self.kinds), awaited, scale)
        nulls = np.array([extremes(run, (awaited * SHUFFLES - run) / (SHUFFLES - 1), scale) for run in runs])
        if nulls.std(0).max() < 1e-9:
            return "the null keeps these classes".ljust(31)

        return f"{low:6.3f} ({(low - nulls[:, 0].mean()) / nulls[:, 0].std():+5.1f}) {high:6.3f} ({(high - nulls[:, 1].mean()) / nulls[:, 1].std():+5.1f})"

    def most_balanced(self, pool: np.ndarray, rng: np.random.Generator) -> str:
        """
        The classes with the largest weights in the mix of the smallest eigenvalue, each with its weight.
        """
        scale = self.scale()
        awaited = np.mean([self.covariance(self.mixed(pool, rng)) for _ in range(SHUFFLES)], axis=0)
        _, vectors = np.linalg.eigh((self.covariance(self.kinds) - awaited) / np.sqrt(np.outer(scale, scale)))
        mix = vectors[:, 0] * np.sign(vectors[np.argmax(np.abs(vectors[:, 0])), 0])
        return " ".join(f"{self.names[i]} {mix[i]:+.2f}" for i in np.argsort(-np.abs(mix))[:SHOWN])

    def scale(self) -> np.ndarray:
        return np.bincount(self.kinds, minlength=self.classes + 1)[: self.classes] / self.lines


if __name__ == "__main__":
    main()
