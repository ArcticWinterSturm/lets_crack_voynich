"""
Is the next word an edit of the word before it, or of something the line holds? The cheap killer of "a word is a
small edit of its neighbour" before any generator is built.

Question  (the coordinator's brief, after codebook_state; a reading without the canon on bare ZL: P(distance <= 1)
          neighbours 4.1 %, the same line not neighbours 3.4 %, the next line 3.3 %, five lines on 2.9 %, a random
          pair of the book 1.6 %, and shuffling the words of a line keeps most of it.) In canon units, his pages and
          ZL by hands: is a neighbour closer than the vocabulary of its line and page make it, and how many bits about
          a word does the word before give beyond what the line gives?
Distance  the edit distance in canon units (insert, delete, replace one unit); `near` = distance <= 1, `same` = 0.
Pairs     neighbours in a part of a line; words of the same part not neighbours; a word and a word of the next line
          of the page; of the line five on; a random pair of the same text (PAIRS draws).
Nulls     the words of every part shuffled in it (the neighbours' share under the line's vocabulary; NULL_DRAWS);
          the words of a page dealt among its places (the page's vocabulary); the lines of a page in another order
          (the next line's share under the page).
Bits      the link of whole word types (plug-in MI of neighbours) minus its mean under the words shuffled in the line
          (bits the word before gives beyond the line), and under the words dealt in the page (beyond the page),
          link_bound on the lines without their edge words (I208's rule), DRAWS draws.
Cut       every text again with each word cut after an inner `l` or `al` (I374), all the same measures.
Before    I213 / neighbour_wheel_steps measured near neighbours (distance 1 to 2) against the words shuffled in the
          page and the edits against the wheel's geometry; here the null of the line's vocabulary, the bits beyond
          the line, the next line against the page's other lines and the edits against the shuffled lines are new.
Edits     the neighbours of `f66r.54` to `.56` (his reading): the edit script of every neighbour pair at distance <= 2,
          and over a text, the commonest single edits of near neighbours against those of near pairs of the shuffled
          lines (is the set of edits small and stable?).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_neighbour_edit.py > results/2026-11-24_codebook_state/neighbour_edit_run.txt
"""

from __future__ import annotations

import sys
import random
import itertools
import collections
from dataclasses import dataclass

import numpy as np

from box import sources
from box.language import link_bound

SEED = 20261124
NULL_DRAWS = 20
DRAWS = 20
PAIRS = 30_000
SHOWN = 12
FAR = 5

Units = tuple[str, ...]


@dataclass(frozen=True)
class Line:
    words: tuple[Units, ...]
    page: str


def main() -> None:
    rng = random.Random(SEED)
    print(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages()))))
    print(
        f"neighbour_edit: distance in canon units; near = distance <= 1; null draws {NULL_DRAWS}, random pairs {PAIRS}; seed {SEED}"
    )
    texts = {"his four pages": lines_of("remotefox", sources.read_pages(), None)}
    for hand in ("1", "2", "3"):
        texts[f"ZL hand {hand}"] = lines_of("zl", None, hand)
    texts["ZL all"] = lines_of("zl", None, None)
    for name, lines in texts.items():
        print(describe(name, lines, rng), flush=True)
    print(
        "\nthe same, every word cut after an inner `l` or `al` (I374: a word with `l` inside is two words written without a space)"
    )
    for name, lines in texts.items():
        cut = cut_after_l(lines)
        print(
            describe(
                f"{name}, cut after l ({sum(map(len, (l.words for l in cut))) - sum(map(len, (l.words for l in lines)))} more words)",
                cut,
                rng,
            ),
            flush=True,
        )
    print(describe_f66r())
    for name in ("ZL all", "his four pages"):
        print(describe_edits(name, texts[name], rng))


def lines_of(reading: str, pages: tuple[str, ...] | None, hand: str | None) -> list[Line]:
    """Parts of lines (word.part) of the paragraph text, canonical units."""
    out = []
    for page in sources.pages(reading, hands=hand, only=frozenset(pages) if pages else None):
        for line in page.lines():
            by_part: dict[int, list] = collections.defaultdict(list)
            for word in line:
                by_part[word.part].append(tuple(word.readings(1)[0]))
            for words in by_part.values():
                kept = tuple(w for w in words if w)
                if kept:
                    out.append(Line(kept, page.name))
    return out


def cut_after_l(lines: list[Line]) -> list[Line]:
    """Every word cut after each unit `l` or `al` that is not its last (module, the cut text)."""
    out = []
    for line in lines:
        words = []
        for word in line.words:
            start = 0
            for at, unit in enumerate(word[:-1]):
                if unit in ("l", "al"):
                    words.append(word[start : at + 1])
                    start = at + 1
            words.append(word[start:])
        out.append(Line(tuple(words), line.page))
    return out


def describe(name: str, lines: list[Line], rng: random.Random) -> str:
    adjacent = share_pairs(neighbours(lines))
    same_line = share_pairs([(a, b) for line in lines for i, a in enumerate(line.words) for b in line.words[i + 2 :]])
    next_line = share_pairs(lines_apart(lines, 1))
    far_line = share_pairs(lines_apart(lines, FAR))
    words = [w for line in lines for w in line.words]
    random_pairs = share_pairs([(rng.choice(words), rng.choice(words)) for _ in range(PAIRS)])
    in_line = np.array([share_pairs(neighbours(shuffled_in_lines(lines, rng)))[0] for _ in range(NULL_DRAWS)])
    in_page = np.array([share_pairs(neighbours(dealt_in_pages(lines, rng)))[0] for _ in range(NULL_DRAWS)])
    pages_mixed = np.array([share_pairs(lines_apart(lines_mixed(lines, rng), 1))[0] for _ in range(NULL_DRAWS)])
    beyond_line, beyond_page = link_bits(lines, rng)
    return "\n".join(
        [
            f"  {name}: {len(words)} words, {len(lines)} parts of lines",
            f"    near (same): neighbours {pct(adjacent)}; same line not neighbours {pct(same_line)}; next line {pct(next_line)}; {FAR} lines on {pct(far_line)}; random pair {pct(random_pairs)}",
            (
                f"    neighbours near {adjacent[0]:.4f}: words shuffled in the line {in_line.mean():.4f} +- {in_line.std():.4f} (z {z(adjacent[0], in_line):+.1f}, beyond the line {adjacent[0] - in_line.mean():+.4f});"
                f" words dealt in the page {in_page.mean():.4f} +- {in_page.std():.4f} (z {z(adjacent[0], in_page):+.1f})"
            ),
            f"    next line near {next_line[0]:.4f}: lines of the page in another order {pages_mixed.mean():.4f} +- {pages_mixed.std():.4f} (z {z(next_line[0], pages_mixed):+.1f})",
            f"    bits of the word before about a word (whole types, lines without their edge words): beyond the line {beyond_line:+.4f}, beyond the page {beyond_page:+.4f}",
        ]
    )


def pct(shares: tuple[float, float, int]) -> str:
    return f"{100 * shares[0]:.2f} % ({100 * shares[1]:.2f} %; {shares[2]})"


def z(value: float, nulls: np.ndarray) -> float:
    return (value - nulls.mean()) / (nulls.std() or 1e-9)


def neighbours(lines: list[Line]) -> list[tuple[Units, Units]]:
    return [pair for line in lines for pair in itertools.pairwise(line.words)]


def lines_apart(lines: list[Line], gap: int) -> list[tuple[Units, Units]]:
    """Every word of a line with the word at the same place (or the last) of the line `gap` on in the same page."""
    out = []
    for a, b in zip(lines, lines[gap:]):
        if a.page != b.page:
            continue
        for i, word in enumerate(a.words):
            out.append((word, b.words[min(i, len(b.words) - 1)]))
    return out


def share_pairs(pairs: list[tuple[Units, Units]]) -> tuple[float, float, int]:
    near = same = 0
    for a, b in pairs:
        if a == b:
            same += 1
            near += 1
        elif within_one(a, b):
            near += 1
    return near / max(1, len(pairs)), same / max(1, len(pairs)), len(pairs)


def within_one(a: Units, b: Units) -> bool:
    """Edit distance <= 1 in units."""
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    short, long = (a, b) if len(a) < len(b) else (b, a)
    return any(long[:k] + long[k + 1 :] == short for k in range(len(long)))


def shuffled_in_lines(lines: list[Line], rng: random.Random) -> list[Line]:
    return [Line(tuple(rng.sample(line.words, len(line.words))), line.page) for line in lines]


def dealt_in_pages(lines: list[Line], rng: random.Random) -> list[Line]:
    by_page: dict[str, list[Units]] = collections.defaultdict(list)
    for line in lines:
        by_page[line.page] += line.words
    for words in by_page.values():
        rng.shuffle(words)
    at: collections.Counter = collections.Counter()
    out = []
    for line in lines:
        start = at[line.page]
        out.append(Line(tuple(by_page[line.page][start : start + len(line.words)]), line.page))
        at[line.page] += len(line.words)
    return out


def lines_mixed(lines: list[Line], rng: random.Random) -> list[Line]:
    by_page: dict[str, list[Line]] = collections.defaultdict(list)
    for line in lines:
        by_page[line.page].append(line)
    out = []
    for page_lines in by_page.values():
        out += rng.sample(page_lines, len(page_lines))
    return out


def link_bits(lines: list[Line], rng: random.Random) -> tuple[float, float]:
    """The neighbours' MI of whole types minus the in-line null, and minus the words dealt in the page (edge words out)."""
    np_rng = np.random.default_rng(rng.randrange(2**63))
    rows, pages = link_bound.trimmed([list(line.words) for line in lines], [line.page for line in lines])
    coded = link_bound.Coded(rows, pages)
    beyond_line = coded.link(np_rng, DRAWS)[0]
    observed = coded.mi()
    dealt = []
    for _ in range(DRAWS):
        mixed = dealt_in_pages([Line(tuple(row), page) for row, page in zip(rows, pages)], rng)
        dealt.append(link_bound.Coded([list(line.words) for line in mixed], pages).mi())
    return beyond_line, observed - float(np.mean(dealt))


def edit_script(a: Units, b: Units) -> list[str]:
    """The edits from a to b along one shortest alignment (replace x>y, delete -x, insert +y, with the place)."""
    n, m = len(a), len(b)
    cost = np.zeros((n + 1, m + 1), dtype=int)
    cost[:, 0] = range(n + 1)
    cost[0, :] = range(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost[i, j] = min(cost[i - 1, j] + 1, cost[i, j - 1] + 1, cost[i - 1, j - 1] + (a[i - 1] != b[j - 1]))
    out, i, j = [], n, m
    while i or j:
        if i and j and cost[i, j] == cost[i - 1, j - 1] + (a[i - 1] != b[j - 1]):
            if a[i - 1] != b[j - 1]:
                out.append(f"{i}:{a[i - 1]}>{b[j - 1]}")
            i, j = i - 1, j - 1
        elif i and cost[i, j] == cost[i - 1, j] + 1:
            out.append(f"{i}:-{a[i - 1]}")
            i -= 1
        else:
            out.append(f"{i + 1}:+{b[j - 1]}")
            j -= 1
    return out[::-1]


def describe_f66r() -> str:
    out = [
        "  f66r.54 to .56 (his reading): the edits between neighbours (place from 1 in the word before; distance > 2 not shown)"
    ]
    for line in sources.f66r.lines():
        if line[0].locus not in ("f66r.54", "f66r.55", "f66r.56"):
            continue
        words = [tuple(w.readings(1)[0]) for w in line]
        out.append(f"    {line[0].locus}  " + " ".join("".join(w) for w in words))
        for a, b in itertools.pairwise(words):
            script = edit_script(a, b)
            shown = " ".join(script) if len(script) <= 2 else f"({len(script)} edits)"
            out.append(f"      {''.join(a):>10s} -> {''.join(b):<10s} {shown or 'the same'}")
    return "\n".join(out)


def describe_edits(name: str, lines: list[Line], rng: random.Random) -> str:
    """The single edits of near neighbours against those of the near neighbours of the shuffled lines."""
    real = single_edits(neighbours(lines))
    null = collections.Counter()
    for _ in range(5):
        null.update(single_edits(neighbours(shuffled_in_lines(lines, rng))))
    total_real = sum(real.values()) or 1
    total_null = sum(null.values()) or 1
    top = real.most_common(SHOWN)
    covered = sum(n for _, n in top) / total_real
    rows = " ".join(f"{e} {n} ({n / total_real:.3f} / {null[e] / total_null:.3f})" for e, n in top)
    kinds = len(real)
    return f"  {name}: {total_real} near neighbour pairs (distance 1), {kinds} kinds of edit, the {SHOWN} commonest cover {covered:.2f}: {rows}  (share in the text / in the shuffled lines)"


def single_edits(pairs: list[tuple[Units, Units]]) -> collections.Counter:
    """The edit of every pair at distance exactly 1, without its place (replace x>y, -x, +y)."""
    out: collections.Counter = collections.Counter()
    for a, b in pairs:
        if a != b and within_one(a, b):
            out[edit_script(a, b)[0].split(":", 1)[1]] += 1
    return out


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
