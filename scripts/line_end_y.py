"""
What are the words in ly and ry that stand at the end of a line? (RemoteFox, 5 Oct 2026)

At the end of a line there are nine times as many words ending in y after l or r as inside (FAKTA A30), and the
plain words in l and r do not go missing by that much. Seven parts, the words in m beside them for comparison:

words     Which words: the commonest with their counts at the end of a line, before a break by a drawing and
          elsewhere, and lines with their loci. How many of the words at the end stand nowhere else and how many are written once in the
          whole text, against the other last words; z against the words shuffled inside the line.
where     Words per 1000 at the end of a line and before it, by hand, by kind of page and by language.
stops     Three places where the writing stops: the right margin (the last word of a line that does not close
          a paragraph), the end of a paragraph, the word before a break by a drawing; against the other places.
          If the words belong to a full line (no room left), they must be rare at the end of a paragraph.
          The two ends of a line are measured against the words shuffled inside the line, the place before a
          drawing against the words before the last one shuffled among themselves (the last word stays).
length    The length of the line in glyphs (spaces counted) over the median of its page, for lines that end
          at the margin and are not broken by a drawing: with the last word and without it, and the length of
          the last word. Null: the kinds of the last words (ly or ry, m, other) dealt again among the lines of
          the same page, the lengths left where they are.
before    Whether the words come after particular words: the last glyph of the word before, chi-square
          against the last words dealt again among the lines of the hand. Control: after that deal, PLANTED of
          the lines in ly, ry get a word in l in front; the test must see it. And how often the word before
          is the same word without y.
added     Is y added to a word in l or r, or do other words stand there? Words per 1000 by class (al, ar, ol,
          or and the same with y) by place, and the chi-square of line_end_m.heterogeneity for the families
          X, Xy over the stems, with y planted and with other words planted. Cleaned corpus, free variants
          merged, lines of line_end_shift.text_lines.
next      Whether the next line begins with y or with an extra glyph more often after such a line.

All parts but "added" read the text of paragraphs as transcribed (not merged) with the extra glyphs taken off;
a word with a rare or unreadable glyph is never counted, and a line whose last word is such a word is left out.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/line_end_y.py > line_end_y_run.txt
"""

from __future__ import annotations

import math
import corpus
import random
import statistics
from lines import GLYPHS
from typing import Callable
from typing import NamedTuple
from collections import Counter
from line_end_m import distance
from line_end_m import place_of
from line_end_m import shuffled
from line_end_m import words_planted
from line_end_shift import text_lines
from line_end_m import show_heterogeneity

KINDS = {"ly, ry": ("ly", "ry"), "m": ("m",)}
STOPS = ("margin", "end of a paragraph", "before a drawing", "elsewhere")
PLACES = ("last", "before the last", "inside")
GROUPS = {"hand": lambda line: line.hand, "page": lambda line: line.picture, "language": lambda line: line.language}
HANDS = ("123", "1", "2", "3")
SHUFFLES = 100
DEALS = 200
LEAST = 40
SHORT = 0.85
PLANTED = 0.2
SHOWN = 18
LINES_SHOWN = 4
CLASSES = ("al", "ar", "ol", "or", "aly", "ary", "oly", "ory")

Word = tuple[str, ...]


def main() -> None:
    lines = read_lines()
    print(f"{len(lines)} lines of the text of paragraphs with at least two words and a readable last word")
    words(lines)
    examples(lines)
    where(lines)
    stops(lines)
    length(lines)
    before(lines)
    added()
    following(lines)


def read_lines() -> list[TextLine]:
    found: dict[tuple[str, str], list[corpus.Token]] = {}
    for token in corpus.tokens():
        if token.kind == "P":
            found.setdefault((token.page, token.locus), []).append(token)

    out = []
    for tokens in found.values():
        clean = [token for token in tokens if token.noise == "-"]
        if len(clean) < 2 or tokens[-1].noise != "-":
            continue

        first = tokens[0]
        glyphs = sum(len(GLYPHS.findall(token.written)) for token in tokens) + len(tokens) - 1
        out.append(TextLine(first.page, first.locus, first.hand, first.language, first.picture, bool(first.closes), any(token.after == corpus.BREAK for token in tokens), glyphs, clean, [token.stem for token in clean]))
    return out


def kind_of(word: str) -> str:
    return next((kind for kind, tails in KINDS.items() if word.endswith(tails)), "other")


def stop_of(line: TextLine, k: int) -> str:
    if k == len(line.tokens) - 1:
        return "end of a paragraph" if line.closing else "margin"
    return "before a drawing" if line.tokens[k].after == corpus.BREAK else "elsewhere"


def mixed(lines: list[TextLine], rng: random.Random) -> list[TextLine]:
    return [line._replace(words=rng.sample(line.words, len(line.words))) for line in lines]


def mixed_before_the_last(lines: list[TextLine], rng: random.Random) -> list[TextLine]:
    return [line._replace(words=rng.sample(line.words[:-1], len(line.words) - 1) + line.words[-1:]) for line in lines]


def words(lines: list[TextLine]) -> None:
    print("\n\nWORDS: count at the end of a line / before a drawing / elsewhere")
    seen = {stop: Counter() for stop in ("end", "before a drawing", "elsewhere")}
    for line in lines:
        for k, word in enumerate(line.words):
            stop = stop_of(line, k)
            seen["end" if stop in STOPS[:2] else stop][word] += 1

    ends, rest = sum(seen["end"].values()), sum(seen["elsewhere"].values())
    for kind, tails in KINDS.items():
        for tail in tails:
            listed = [(word, n) for word, n in seen["end"].most_common() if word.endswith(tail)]
            print(f"  {tail}: {sum(n for _, n in listed)} words at the end, {len(listed)} different: " + ", ".join(f"{word} {n}/{seen['before a drawing'][word]}/{seen['elsewhere'][word]}" for word, n in listed[:SHOWN]))

    usual = [(word, n, seen["elsewhere"][word]) for word, n in seen["end"].items() if kind_of(word) == "ly, ry" and seen["elsewhere"][word] >= corpus.REST_FLOOR]
    print(f"  words in ly, ry that stand elsewhere {corpus.REST_FLOOR} times and more, per 1000 at the end / elsewhere: " + ", ".join(f"{word} {1000 * n / ends:.1f}/{1000 * m / rest:.2f}" for word, n, m in sorted(usual, key=lambda item: -item[1])))
    rng = random.Random("words")
    real = nowhere_else(lines)
    nulls = [nowhere_else(mixed(lines, rng)) for _ in range(SHUFFLES)]
    print("  of the words at the end of a line: stand nowhere else / written once in the text (z against the words shuffled inside the line)")
    for kind in (*KINDS, "other"):
        cells = [f"{real[kind, name]:.1%} ({distance(real[kind, name], [null[kind, name] for null in nulls]):+.1f})" for name in ("nowhere else", "once")]
        print(f"    {kind:<8} {real[kind, 'words']:>5.0f} words   " + "   ".join(cells))


def examples(lines: list[TextLine]) -> None:
    print("  lines (the word in ly, ry in brackets; / is a break by a drawing):")
    shown = Counter()
    pages = set()
    for line in lines:
        at = next((k for k, word in enumerate(line.words) if kind_of(word) == "ly, ry" and stop_of(line, k) != "elsewhere"), None)
        if at is None or line.page in pages or len(line.tokens) > 10 or shown[stop_of(line, at)] == LINES_SHOWN:
            continue

        shown[stop_of(line, at)] += 1
        pages.add(line.page)
        written = [f"[{token.written}]" if k == at else token.written for k, token in enumerate(line.tokens)]
        print(f"    {stop_of(line, at):<20} {line.page}.{line.locus} (hand {line.hand}): " + " ".join(word + (" /" if token.after == corpus.BREAK else "") for word, token in zip(written, line.tokens)))


def nowhere_else(lines: list[TextLine]) -> dict[tuple[str, str], float]:
    ends = Counter(line.words[-1] for line in lines)
    whole = Counter(word for line in lines for word in line.words)
    out = {}
    for kind in (*KINDS, "other"):
        group = [line.words[-1] for line in lines if kind_of(line.words[-1]) == kind]
        out[kind, "words"] = len(group)
        out[kind, "nowhere else"] = sum(whole[word] == ends[word] for word in group) / max(len(group), 1)
        out[kind, "once"] = sum(whole[word] == 1 for word in group) / max(len(group), 1)
    return out


def where(lines: list[TextLine]) -> None:
    print("\n\nWHERE: words per 1000, last word of a line / the words before it (z of the last word against the words shuffled inside the line); groups of at least " + f"{LEAST} lines")
    rng = random.Random("where")
    for name, key in GROUPS.items():
        for value in sorted({key(line) for line in lines}):
            group = [line for line in lines if key(line) == value]
            if len(group) < LEAST:
                continue

            real = end_rates(group)
            nulls = [end_rates(mixed(group, rng)) for _ in range(SHUFFLES)]
            cells = [f"{kind}: {real[kind][0]:>6.1f} / {real[kind][1]:>5.1f} ({distance(real[kind][0], [null[kind][0] for null in nulls]):>+5.1f})" for kind in KINDS]
            print(f"  {name} {value:<3} {len(group):>5} lines   " + "   ".join(cells))


def end_rates(lines: list[TextLine]) -> dict[str, tuple[float, float]]:
    rest = sum(len(line.words) - 1 for line in lines)
    return {kind: (1000 * sum(kind_of(line.words[-1]) == kind for line in lines) / len(lines), 1000 * sum(kind_of(word) == kind for line in lines for word in line.words[:-1]) / rest) for kind in KINDS}


def stops(lines: list[TextLine]) -> None:
    print("\n\nSTOPS: words per 1000 at the margin / at the end of a paragraph / before a drawing / elsewhere")
    print("  z of the two ends against the words shuffled inside the line, of the other two against the words before the last shuffled among themselves")
    rng = random.Random("stops")
    for hands in HANDS:
        group = [line for line in lines if line.hand in hands]
        real, places = stop_rates(group)
        whole = [stop_rates(mixed(group, rng))[0] for _ in range(SHUFFLES)]
        inner = [stop_rates(mixed_before_the_last(group, rng))[0] for _ in range(SHUFFLES)]
        print(f"  hands {hands}: places " + " / ".join(str(places[stop]) for stop in STOPS))
        for kind in KINDS:
            print(f"    {kind:<8}" + " / ".join(f"{real[kind, stop]:>6.1f} ({distance(real[kind, stop], [null[kind, stop] for null in (whole if stop in STOPS[:2] else inner)]):>+5.1f})" for stop in STOPS))


def stop_rates(lines: list[TextLine]) -> tuple[dict[tuple[str, str], float], Counter]:
    places, seen = Counter(), Counter()
    for line in lines:
        for k, word in enumerate(line.words):
            stop = stop_of(line, k)
            places[stop] += 1
            seen[kind_of(word), stop] += 1
    return {(kind, stop): 1000 * seen[kind, stop] / max(places[stop], 1) for kind in KINDS for stop in STOPS}, places


def length(lines: list[TextLine]) -> None:
    whole = [line for line in lines if not line.broken]
    by_page: dict[str, list[int]] = {}
    for line in whole:
        if not line.closing:
            by_page.setdefault(line.page, []).append(line.glyphs)

    median = {page: statistics.median(sizes) for page, sizes in by_page.items()}
    closing = [line.glyphs / median[line.page] for line in whole if line.closing and line.page in median]
    print("\n\nLENGTH: glyphs of the line over the median of the lines of its page; lines not broken by a drawing")
    print(f"  lines that close a paragraph: {len(closing)}, mean {statistics.fmean(closing):.2f}, under {SHORT} of the median {sum(size < SHORT for size in closing) / len(closing):.0%}")
    measured = [Measured(line.page, kind_of(line.words[-1]), line.glyphs / median[line.page], (line.glyphs - len(GLYPHS.findall(line.tokens[-1].written)) - 1) / median[line.page], len(GLYPHS.findall(line.tokens[-1].written))) for line in whole if not line.closing]
    rng = random.Random("length")
    real = length_rows(measured)
    nulls = [length_rows(dealt_in_page(measured, rng)) for _ in range(DEALS)]
    print("  lines that end at the margin, by the last word (z against the kinds dealt again among the lines of the page, and one deviation of that null):")
    print(f"    {'':<8}{'lines':>6}{'whole line':>22}{'under ' + str(SHORT):>24}{'without the last':>24}{'glyphs of the last':>24}")
    for kind in (*KINDS, "other"):
        cells = [f"{real[kind, name]:>6.2f} ({distance(real[kind, name], [null[kind, name] for null in nulls]):>+5.1f}, ±{statistics.pstdev([null[kind, name] for null in nulls]):.3f})" for name in ("whole", "short", "without", "last")]
        print(f"    {kind:<8}{real[kind, 'lines']:>6.0f}" + "  ".join(cells))


def length_rows(measured: list[Measured]) -> dict[tuple[str, str], float]:
    out = {}
    for kind in (*KINDS, "other"):
        group = [m for m in measured if m.kind == kind]
        out[kind, "lines"] = len(group)
        out[kind, "whole"] = statistics.fmean(m.whole for m in group)
        out[kind, "short"] = sum(m.whole < SHORT for m in group) / len(group)
        out[kind, "without"] = statistics.fmean(m.without for m in group)
        out[kind, "last"] = statistics.fmean(m.last for m in group)
    return out


def dealt_in_page(measured: list[Measured], rng: random.Random) -> list[Measured]:
    """
    The kinds of the last words dealt again among the lines of the same page.
    """
    pages: dict[str, list[Measured]] = {}
    for m in measured:
        pages.setdefault(m.page, []).append(m)

    out = []
    for group in pages.values():
        dealt = rng.sample(group, len(group))
        out += [m._replace(kind=other.kind) for m, other in zip(group, dealt)]
    return out


def before(lines: list[TextLine]) -> None:
    print("\n\nBEFORE: the word in front of the last word")
    pairs = [(line.hand, line.words[-2], line.words[-1]) for line in lines if line.tokens[-2].place == line.tokens[-1].place - 1]
    for kind in KINDS:
        rng = random.Random(f"before {kind}")
        fronts = Counter(front for _, front, last in pairs if kind_of(last) == kind)
        others = Counter(front for _, front, last in pairs if kind_of(last) != kind)
        size, rest = sum(fronts.values()), sum(others.values())
        print(f"  {kind}: {size} lines; in front most often (share there / in front of the other last words): " + ", ".join(f"{word} {n / size:.1%}/{others[word] / rest:.1%}" for word, n in fronts.most_common(8)))
        real = front_square(pairs, kind)
        deals = [dealt_in_hand(pairs, rng) for _ in range(DEALS)]
        nulls = [front_square(deal, kind) for deal in deals]
        planted = [front_square(front_planted(deal, kind, rng), kind) for deal in deals[: DEALS // 2]]
        print(f"    last glyph of the word in front: chi-square {real:.1f}, dealt again {statistics.fmean(nulls):.1f} ± {statistics.pstdev(nulls):.1f} (z {distance(real, nulls):+.1f}); control with a word in l in front of {PLANTED:.0%} of the lines: z {distance(statistics.fmean(planted), nulls):+.1f}")
        if kind == "ly, ry":
            same = lambda deal: sum(front + "y" == last for _, front, last in deal if kind_of(last) == kind)
            print(f"    the word in front is the same word without y (ol oly): {same(pairs)} lines, dealt again {statistics.fmean(map(same, deals)):.1f} ± {statistics.pstdev(list(map(same, deals))):.1f}")


def front_square(pairs: list[tuple[str, str, str]], kind: str) -> float:
    table = Counter((front[-1], kind_of(last) == kind) for _, front, last in pairs)
    rows, columns = Counter(), Counter()
    for (glyph, flag), n in table.items():
        rows[glyph] += n
        columns[flag] += n

    whole = sum(table.values())
    return sum((table[glyph, flag] - rows[glyph] * columns[flag] / whole) ** 2 / (rows[glyph] * columns[flag] / whole) for glyph in rows for flag in columns if rows[glyph] * columns[flag] / whole >= 1)


def dealt_in_hand(pairs: list[tuple[str, str, str]], rng: random.Random) -> list[tuple[str, str, str]]:
    hands: dict[str, list[tuple[str, str, str]]] = {}
    for pair in pairs:
        hands.setdefault(pair[0], []).append(pair)

    out = []
    for hand, group in hands.items():
        lasts = rng.sample([last for _, _, last in group], len(group))
        out += [(hand, front, last) for (_, front, _), last in zip(group, lasts)]
    return out


def front_planted(pairs: list[tuple[str, str, str]], kind: str, rng: random.Random) -> list[tuple[str, str, str]]:
    return [(hand, "ol" if kind_of(last) == kind and rng.random() < PLANTED else front, last) for hand, front, last in pairs]


def added() -> None:
    print("\n\nADDED: is y added to a word in l or r? cleaned corpus, free variants merged, lines of at least six words that do not open a paragraph")
    print("  words per 1000 by the end of the word, last / before the last / inside (z of the last place against the words shuffled inside the line)")
    rng = random.Random("added")
    for hands in HANDS:
        lines = text_lines(hands)
        real = class_rates(lines)
        nulls = [class_rates(shuffled(lines, rng)) for _ in range(SHUFFLES)]
        print(f"\n  hands {hands}: {len(lines)} lines")
        for name in real:
            print(f"    {name:<22}" + " / ".join(f"{real[name][place]:>6.1f}" for place in PLACES) + f"   ({distance(real[name]['last'], [null[name]['last'] for null in nulls]):>+6.1f})")

        last = [y_family(line[-1]) for line in lines]
        share_y = sum(1 for found in last if found and found[1] == "y") / max(sum(1 for found in last if found), 1)
        pool = [line[-1] for line in lines if (found := y_family(line[-1])) and found[1] == "y"]
        controls: dict[str, Callable[[], list[list[Word]]]] = {
            "shuffled inside the line": lambda: shuffled(lines, rng),
            f"y planted (added to {share_y:.0%} of the last words in l or r)": lambda: y_planted(shuffled(lines, rng), share_y, rng),
            f"other words planted ({len(pool) / len(lines):.1%} of the last words replaced by a real last word in ly, ry)": lambda: words_planted(shuffled(lines, rng), pool, rng),
        }
        print("    families X, Xy over the stems:")
        show_heterogeneity(lines, y_family, controls)


def class_rates(lines: list[list[Word]]) -> dict[str, dict[str, float]]:
    seen = {place: Counter() for place in PLACES}
    words = Counter()
    for line in lines:
        for k, word in enumerate(line):
            place = place_of(k, len(line))
            words[place] += 1
            seen[place][next((name for name in reversed(CLASSES) if "".join(word).endswith(name)), "-")] += 1

    rows = {name: (name,) for name in CLASSES}
    rows["l or r after a or o"] = CLASSES[:4]
    rows["the same with y"] = CLASSES[4:]
    rows["both"] = CLASSES
    return {name: {place: 1000 * sum(seen[place][key] for key in keys) / words[place] for place in PLACES} for name, keys in rows.items()}


def y_family(word: Word) -> tuple[Word, str] | None:
    if word[-1] in ("l", "r"):
        return word, "plain"
    return (word[:-1], "y") if word[-1] == "y" and word[-2:-1] and word[-2] in ("l", "r") else None


def y_planted(lines: list[list[Word]], part: float, rng: random.Random) -> list[list[Word]]:
    for line in lines:
        if line[-1][-1] in ("l", "r") and rng.random() < part:
            line[-1] = line[-1] + ("y",)
    return lines


def following(lines: list[TextLine]) -> None:
    print("\n\nNEXT: the first word of the next line of the page, by the last word of this line (share ± one deviation)")
    pairs = [(a, b) for a, b in zip(lines, lines[1:]) if a.page == b.page and b.tokens[0].place == 1]
    for kind in (*KINDS, "other"):
        group = [b.tokens[0] for a, b in pairs if kind_of(a.words[-1]) == kind]
        cells = []
        for name, test in (("begins with y", lambda token: token.written.startswith("y")), ("has an extra glyph taken off", lambda token: token.letter != "-")):
            part = sum(map(test, group)) / len(group)
            cells.append(f"{name} {part:.1%} ± {math.sqrt(part * (1 - part) / len(group)):.1%}")
        print(f"  {kind:<8} {len(group):>5} lines   " + "   ".join(cells))


class TextLine(NamedTuple):
    page: str
    locus: str
    hand: str
    language: str
    picture: str
    closing: bool
    broken: bool
    glyphs: int
    tokens: list[corpus.Token]
    words: list[str]


class Measured(NamedTuple):
    page: str
    kind: str
    whole: float
    without: float
    last: int


if __name__ == "__main__":
    main()
