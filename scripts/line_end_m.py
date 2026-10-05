"""
The m at the end of a line: does it stand for r or l, can the glyph be guessed, and what would the layer change?
(RemoteFox, 5 Oct 2026)

FAKTA A30 reads the m at the end of a line as a written form of r or l, because the family of forms in r, l and
m weighs the same at the end of a line as inside (270 against 275 words per 1000). corpus.py now has the layer
"ends" that marks such words. Five parts:

classes     Words per 1000 that end in a or o followed by r, l or m, at the last place, before it and inside
            the line, by hand; z against the words shuffled inside the line. No floor and no families: every
            word counts. If m only replaces r or l, the sum of the three must stay and r and l must lose what
            m gains, for a and for o apart.
stems       The same by stem (the word without its last glyph): forms in r, l, m at the end of a line against
            the rest of the line. The statistic is the chi-square, over the stems expected at least MIN_EXPECTED
            times at the end, of the family at the end against its rate before the end: it is small when every
            family keeps its weight, as a swap of the last glyph would leave it. Controls, each on the words
            shuffled inside the line: the shuffled text alone; "swap planted" (a final r or l of the last word
            turned into m as often as the manuscript has m among the three); "other words planted" (the last
            word replaced by a word in m drawn from the real ends of lines, as often as the manuscript has
            them). The test must stay low on the first two and rise on the third.
guess       The final r or l is hidden on the words before the last two of a line and guessed from the rest
            of the reference without that word: always the commoner glyph (the baseline; under the weights
            the commoner one is r, so that row is the baseline there), the commoner by hand,
            in the family of the stem, in the family within the hand or the page, on the page, and a naive
            Bayes sum over stem, page and the last glyph of the word before. Accuracy over all the hidden
            words and weighted to the stems of the words in m that end lines. Then the guess only where the
            family is one-sided (the commoner form at least REST_FLOOR times and K times the other): how many
            words that decides and how often it is right. The answer at the end of a line is not known; the
            test tells only whether the stem and its surroundings carry the glyph.
layer       What corpus.py marked: how many last words, by hand; the words marked most; the words in m the
            rule leaves; lines with their loci.
vocabulary  Different words and words written once, in the four corpora of metrics.STACKS (copied here, free
            variants merged), without the layer, with it, and with every marked word read as the commoner
            form (a bound, not a reading). On the text of paragraphs and on the first corpus.SIZE paragraph
            words of language B.

Classes and stems read the cleaned corpus with free variants merged, lines of at least six words that do not
open a paragraph (line_end_shift.text_lines, as A30). Guess and layer read the words as corpus.py does: text of
paragraphs, noise left out, extra glyphs taken off, not merged.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_end_m.py > line_end_m_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import statistics
from typing import Callable
from typing import NamedTuple
from collections import Counter
from line_end_shift import text_lines
from unglued import manuscript_cutter

HANDS = ("123", "1", "2", "3")
STACKS = {
    "written": ("unreadable",),
    "clean": ("noise", "letters"),
    "careful": ("noise", "letters", "careful"),
    "loose": ("noise", "letters", "loose"),
}
VOWELS = ("a", "o")
FINALS = ("r", "l", "m")
PLAIN = ("r", "l")
PLACES = ("last", "before the last", "inside")
SHUFFLES = 100
MIN_EXPECTED = 3
STEMS_SHOWN = 14
RATIOS = (1, 2, 3, 5, 10)
SMOOTHING = 2
SHOWN = 14
LINES_SHOWN = 8

Word = tuple[str, ...]
Key = Callable[["Hidden"], object]
Member = Callable[[Word], "tuple[Word, str] | None"]


def main() -> None:
    classes()
    stems()
    guess()
    layer()
    vocabulary()


def classes() -> None:
    print("CLASSES: words per 1000 ending in a or o and r, l or m; last / before the last / inside (z of the last place against the words shuffled inside the line)")
    rng = random.Random("classes")
    for hands in HANDS:
        lines = text_lines(hands)
        real = class_rates(lines)
        mixed = [class_rates(shuffled(lines, rng)) for _ in range(SHUFFLES)]
        print(f"\n  hands {hands}: {len(lines)} lines")
        for name in real:
            z = distance(real[name]["last"], [m[name]["last"] for m in mixed])
            print(f"    {name:<22}" + " / ".join(f"{real[name][place]:>6.1f}" for place in PLACES) + f"   ({z:>+6.1f})")


def class_rates(lines: list[list[Word]]) -> dict[str, dict[str, float]]:
    seen = {place: Counter() for place in PLACES}
    words = Counter()
    for line in lines:
        for k, word in enumerate(line):
            place = place_of(k, len(line))
            words[place] += 1
            if word[-1] in FINALS:
                seen[place]["".join(word[-2:]) if word[-2:-1] and word[-2] in VOWELS else "other" + word[-1]] += 1

    rows = {f"{vowel}{final}": (f"{vowel}{final}",) for vowel in VOWELS for final in FINALS}
    for vowel in VOWELS:
        rows[f"{vowel} and r, l or m"] = tuple(f"{vowel}{final}" for final in FINALS)
    rows["r or l after anything"] = tuple(f"{vowel}{final}" for vowel in (*VOWELS, "other") for final in PLAIN)
    rows["m after anything"] = tuple(f"{vowel}m" for vowel in (*VOWELS, "other"))
    rows["r, l or m"] = rows["r or l after anything"] + rows["m after anything"]
    return {name: {place: 1000 * sum(seen[place][key] for key in keys) / words[place] for place in PLACES} for name, keys in rows.items()}


def place_of(k: int, size: int) -> str:
    return "last" if k == size - 1 else "before the last" if k == size - 2 else "inside"


def shuffled(lines: list[list[Word]], rng: random.Random) -> list[list[Word]]:
    return [rng.sample(line, len(line)) for line in lines]


def distance(value: float, mixed: list[float]) -> float:
    return (value - statistics.fmean(mixed)) / (statistics.pstdev(mixed) or 1e-9)


def stems() -> None:
    print("\n\nSTEMS: the forms in r, l and m of one stem, per 1000 words, last word / the words before it; in brackets the count at the end and the count expected from the rate before the end")
    rng = random.Random("stems")
    for hands in HANDS:
        lines = text_lines(hands)
        last, before = family_counts(lines, m_family)
        ends, rest = len(lines), sum(len(line) - 1 for line in lines)
        whole = lambda counts: sum(n for forms in counts.values() for n in forms.values())
        print(f"\n  hands {hands}: {len(lines)} lines; all the families together {1000 * whole(last) / ends:.0f} / {1000 * whole(before) / rest:.0f}")
        if hands == HANDS[0]:
            show_stems(last, before, ends, rest)

        share_m = sum(forms["m"] for forms in last.values()) / whole(last)
        pool = [line[-1] for line in lines if line[-1][-1] == "m"]
        controls = {
            "shuffled inside the line": lambda: shuffled(lines, rng),
            f"swap planted (r or l to m in {share_m:.0%} of the last words in r or l)": lambda: swap_planted(shuffled(lines, rng), share_m, rng),
            f"other words planted ({len(pool) / ends:.1%} of the last words replaced by a real last word in m)": lambda: words_planted(shuffled(lines, rng), pool, rng),
        }
        show_heterogeneity(lines, m_family, controls)


def m_family(word: Word) -> tuple[Word, str] | None:
    return (word[:-1], word[-1]) if word[-1] in FINALS else None


def family_counts(lines: list[list[Word]], member: Member) -> tuple[dict[Word, Counter], dict[Word, Counter]]:
    """
    For every stem how often each of its forms stands as the last word of a line and before it; member gives
    the stem and the form of a word of a family, None for any other word.
    """
    last: dict[Word, Counter] = {}
    before: dict[Word, Counter] = {}
    for line in lines:
        for k, word in enumerate(line):
            found = member(word)
            if found:
                (last if k == len(line) - 1 else before).setdefault(found[0], Counter())[found[1]] += 1
    return last, before


def show_heterogeneity(lines: list[list[Word]], member: Member, controls: dict[str, Callable[[], list[list[Word]]]]) -> None:
    value, count = heterogeneity(lines, member)
    print(f"    the manuscript: chi-square {value:.0f} over {count} stems")
    for name, make in controls.items():
        values = [heterogeneity(make(), member)[0] for _ in range(SHUFFLES)]
        print(f"    {name}: {statistics.fmean(values):.0f} ± {statistics.pstdev(values):.0f}; the manuscript stands {distance(value, values):+.1f} deviations from it")


def show_stems(last: dict[Word, Counter], before: dict[Word, Counter], ends: int, rest: int) -> None:
    weight = Counter({stem: sum(last.get(stem, Counter()).values()) + sum(forms.values()) for stem, forms in before.items()})
    print(f"    {'stem':<8}" + "".join(f"{final:>14}" for final in FINALS) + f"{'r + l + m':>16}   (at the end r l m; expected r + l + m)")
    for stem, _ in weight.most_common(STEMS_SHOWN):
        here, there = last.get(stem, Counter()), before[stem]
        cells = [f"{1000 * here[final] / ends:>7.1f} /{1000 * there[final] / rest:>5.1f}" for final in FINALS]
        cells.append(f"{1000 * sum(here.values()) / ends:>9.1f} /{1000 * sum(there.values()) / rest:>5.1f}")
        print(f"    {''.join(stem) or '(none)':<8}" + "".join(cells) + f"   ({' '.join(str(here[final]) for final in FINALS)}; {sum(there.values()) * ends / rest:.0f})")


def heterogeneity(lines: list[list[Word]], member: Member) -> tuple[float, int]:
    """
    The chi-square of the families at the end of a line against their rate before the end, and the number of
    stems in it.
    """
    last, before = family_counts(lines, member)
    ends, rest = len(lines), sum(len(line) - 1 for line in lines)
    value, count = 0.0, 0
    for stem, forms in before.items():
        expected = sum(forms.values()) * ends / rest
        if expected >= MIN_EXPECTED:
            value += (sum(last.get(stem, Counter()).values()) - expected) ** 2 / expected
            count += 1
    return value, count


def swap_planted(lines: list[list[Word]], part: float, rng: random.Random) -> list[list[Word]]:
    for line in lines:
        if line[-1][-1] in PLAIN and rng.random() < part:
            line[-1] = line[-1][:-1] + ("m",)
    return lines


def words_planted(lines: list[list[Word]], pool: list[Word], rng: random.Random) -> list[list[Word]]:
    part = len(pool) / len(lines)
    for line in lines:
        if rng.random() < part:
            line[-1] = rng.choice(pool)
    return lines


def guess() -> None:
    hidden = hidden_words()
    truth = Counter(item.glyph for item in hidden)
    weights = end_weights(hidden)
    effective = sum(weights) ** 2 / sum(w * w for w in weights)
    print(f"\n\nGUESS: the final r or l hidden on {len(hidden)} words before the last two of a line ({truth['r']} r, {truth['l']} l); share guessed right")
    print(f"  weighted = to the stems of the last words in m (worth {effective:.0f} words; one deviation of a share is about {math.sqrt(0.25 / len(hidden)):.1%} and {math.sqrt(0.25 / effective):.1%})")
    by_stem: Key = lambda item: item.stem
    by_hand: Key = lambda item: item.hand
    by_page: Key = lambda item: item.page
    chains: dict[str, tuple[Key, ...]] = {
        "always the commoner glyph (baseline)": (lambda item: 0,),
        "always r (baseline under the weights)": (lambda item: "r",),
        "the commoner of the hand": (by_hand,),
        "the commoner on the page": (by_page, by_hand),
        "the family of the stem": (by_stem, by_hand),
        "the family within the hand": (lambda item: (item.stem, item.hand), by_stem, by_hand),
        "the family on the page": (lambda item: (item.stem, item.page), by_stem, by_hand),
        "the family after the same last glyph": (lambda item: (item.stem, item.before), by_stem, by_hand),
    }
    for name, chain in chains.items():
        tables = counted(chain, hidden)
        show_accuracy(name, [by_majority(item, chain, tables) for item in hidden], hidden, weights)

    sums = {"stem": (by_stem,), "stem, page": (by_stem, by_page), "stem, page, glyph before": (by_stem, by_page, lambda item: item.before)}
    whole = counted((lambda item: 0,), hidden)[0]
    for name, keys in sums.items():
        tables = counted(keys, hidden)
        show_accuracy(f"naive Bayes: {name}", [by_sum(item, keys, tables, whole) for item in hidden], hidden, weights)

    print("  only where the family is one-sided: share of the words decided, right among them (weighted: decided, right)")
    family = counted((by_stem,), hidden)[0]
    for ratio in RATIOS:
        guesses = [one_sided(item, ratio, family) for item in hidden]
        made = [(g == item.glyph, w) for g, item, w in zip(guesses, hidden, weights) if g]
        print(
            f"    commoner form {corpus.REST_FLOOR} times and {ratio:>2} times the other: {len(made) / len(hidden):>5.1%}, {sum(r for r, _ in made) / max(len(made), 1):.1%}"
            f"   ({sum(w for _, w in made) / sum(weights):>5.1%}, {sum(w for r, w in made if r) / max(sum(w for _, w in made), 1e-9):.1%})"
        )


def hidden_words() -> list[Hidden]:
    out = []
    for line in paragraph_lines():
        for k, token in enumerate(line[:-2]):
            word = token.stem
            if word[-1] in PLAIN:
                out.append(Hidden(word[:-1], word[-1], token.hand, token.page, line[k - 1].stem[-1] if k else "|"))
    return out


def paragraph_lines() -> list[list[corpus.Token]]:
    """
    The lines the layer of corpus.py reads: text of paragraphs, noise left out, lines of at least two words.
    """
    found: dict[tuple[str, str], list[corpus.Token]] = {}
    for token in corpus.tokens():
        if token.kind == "P" and token.noise == "-" and token.length > 1:
            found.setdefault((token.page, token.locus), []).append(token)
    return list(found.values())


def end_weights(hidden: list[Hidden]) -> list[float]:
    """
    For every hidden word the weight that makes the stems as common as they are among the last words in m.
    """
    ends = Counter(line[-1].stem[:-1] for line in paragraph_lines() if line[-1].place == line[-1].length and line[-1].stem.endswith(corpus.END))
    families = Counter(item.stem for item in hidden)
    return [ends[item.stem] / families[item.stem] for item in hidden]


def show_accuracy(name: str, guesses: list[str], hidden: list[Hidden], weights: list[float]) -> None:
    right = [g == item.glyph for g, item in zip(guesses, hidden)]
    print(f"    {name:<40} {sum(right) / len(right):.1%}   weighted {sum(w for r, w in zip(right, weights) if r) / sum(weights):.1%}")


def counted(keys: tuple[Key, ...], hidden: list[Hidden]) -> list[Counter]:
    return [Counter((key(item), item.glyph) for item in hidden) for key in keys]


def others(table: Counter, key: object, item: Hidden) -> tuple[int, int]:
    """
    How often the other hidden words with the key end in r and in l (the word itself is taken out).
    """
    if key == "r":
        return 1, 0
    return table[key, "r"] - (item.glyph == "r"), table[key, "l"] - (item.glyph == "l")


def by_majority(item: Hidden, chain: tuple[Key, ...], tables: list[Counter]) -> str:
    for key, table in zip(chain, tables):
        r, l = others(table, key(item), item)
        if r != l:
            return "r" if r > l else "l"
    return "l"


def by_sum(item: Hidden, keys: tuple[Key, ...], tables: list[Counter], whole: Counter) -> str:
    r_all, l_all = others(whole, 0, item)
    prior = r_all / (r_all + l_all)
    odds = math.log(r_all / l_all)
    for key, table in zip(keys, tables):
        r, l = others(table, key(item), item)
        odds += math.log((r + SMOOTHING * prior) / r_all) - math.log((l + SMOOTHING * (1 - prior)) / l_all)
    return "r" if odds > 0 else "l"


def one_sided(item: Hidden, ratio: int, family: Counter) -> str | None:
    r, l = others(family, item.stem, item)
    often, seldom = max(r, l), min(r, l)
    if often == seldom or often < corpus.REST_FLOOR or often < ratio * seldom:
        return None
    return "r" if r > l else "l"


def layer() -> None:
    lines = paragraph_lines()
    last = [line[-1] for line in lines if line[-1].place == line[-1].length]
    print(f"\n\nLAYER: what corpus.py marked ({corpus.TABLE})")
    print(f"  {'hand':<6}{'last words':>11}{'in m':>7}{'marked':>8}{'decided':>9}")
    for hands in ("12345-", *"12345"):
        group = [token for token in last if token.hand in hands]
        in_m = [token for token in group if token.stem.endswith(corpus.END)]
        marked = [token for token in group if token.end != "-"]
        print(f"  {'all' if len(hands) > 1 else hands:<6}{len(group):>11}{len(in_m):>7}{len(marked):>8}{sum(map(corpus.decided, marked)):>9}   in m {len(in_m) / len(group):.1%}, marked {len(marked) / max(len(in_m), 1):.0%} of them")

    marked = Counter((token.written, token.end) for token in last if token.end != "-")
    print("  marked most: " + ", ".join(f"{word} {end} {n}" for (word, end), n in marked.most_common(SHOWN)))
    decided = Counter((token.written, token.restored) for token in last if corpus.decided(token))
    print("  decided: " + ", ".join(f"{word} -> {new} {n}" for (word, new), n in decided.most_common()))
    left = [token for token in last if token.stem.endswith(corpus.END) and token.end == "-"]
    cut = sum(" " in token.careful for token in left)
    print(f"  in m and not marked: {len(left)} words, {len(set(token.written for token in left))} different; the careful cut divides {cut / len(left):.0%} of them (of the marked {sum(' ' in token.careful for token in last if token.end != '-') / sum(marked.values()):.0%})")
    print("    " + ", ".join(f"{word} {n}" for word, n in Counter(token.written for token in left).most_common(SHOWN)))
    print("  lines:")
    seen = set()
    for line in lines:
        token = line[-1]
        if token.end == "-" or token.place != token.length or token.page in seen or len(line) > 9:
            continue

        seen.add(token.page)
        print(f"    {token.page}.{token.locus} (hand {token.hand}): {' '.join(t.written for t in line)}   [{token.end}]")
        if len(seen) == LINES_SHOWN:
            break


def vocabulary() -> None:
    cutter = manuscript_cutter()
    rows = [token for token in corpus.tokens() if token.kind == "P"]
    samples = {
        "text of paragraphs": (rows, None),
        f"language B, first {corpus.SIZE} paragraph words": ([token for token in rows if token.language == "B"], corpus.SIZE),
    }
    readings = {"without the layer": plain_words, "with the layer": layered_words, "every marked word as the commoner form": lambda token, layers: guessed_words(token, layers, cutter)}
    print("\n\nVOCABULARY: free variants merged; words, different words, written once of the different and of all words")
    for label, (sample, limit) in samples.items():
        print(f"\n  {label}: {sum(token.end != '-' for token in sample)} words marked, {sum(map(corpus.decided, sample))} decided")
        for stack, layers in STACKS.items():
            for name, read in readings.items():
                words = [word for token in sample for word in read(token, layers + ("merged",))][:limit]
                seen = Counter(words)
                once = sum(1 for n in seen.values() if n == 1)
                print(f"    {stack:<8} {name:<40} {len(words):>6} {len(seen):>6} {once / len(seen):>6.1%} {once / len(words):>6.2%}")


def plain_words(token: corpus.Token, layers: tuple[str, ...]) -> list[Word]:
    return corpus.words_of(token, layers)


def layered_words(token: corpus.Token, layers: tuple[str, ...]) -> list[Word]:
    return corpus.words_of(token, layers + ("ends",))


def guessed_words(token: corpus.Token, layers: tuple[str, ...], cutter) -> list[Word]:
    """
    The words of a row with every marked m read as the commoner of its two forms, cut the way the layers cut.
    """
    if token.end == "-" or ("noise" in layers and token.noise != "-"):
        return corpus.words_of(token, layers)

    word = token.written[: -len(corpus.END)] + token.end.split(">")[1][0]
    careful, loose = corpus.cuts(cutter, word, token.noise)
    text = loose if "loose" in layers else careful if "careful" in layers else word
    return [corpus.glyphs_of(part, "merged" in layers) for part in text.split()]


class Hidden(NamedTuple):
    stem: str
    glyph: str
    hand: str
    page: str
    before: str


if __name__ == "__main__":
    main()
