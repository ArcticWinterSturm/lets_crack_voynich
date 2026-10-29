"""
Hunt for places where the scribe may have written down the setting of a device: a series of marks in a fixed
order, a key, a counter, a mark next to a line. (RemoteFox, 2 Oct 2026)

Two such places are known: the margin column of f49v (p o r y e @140; three times) and the ring of f57v (a
series of seventeen single signs four times round). Seven searches over the whole transcription look for more:
1. loci: loci of one sign, runs of single-sign words inside any locus and runs of one sign; does a series
   repeat in them.
2. vertical: the first, second and last sign of the text lines of a page read downwards, the first sign of
   labels and of paragraphs; series of three signs or more that come back in the same order.
3. ring: pieces of the series of f57v elsewhere, and words whose signs run in the order of that series.
4. notes: what the transcribers wrote about margins, marks, numbers and other hands.
5. rare: rare signs at the edges of lines, loci and paragraphs, and at a regular step of lines.
6. lone: words of one sign in the text: place in the line, step of lines, order.
7. heads: the first sign, word and line of every page against its sheet and quire.

f is read as p everywhere. Every search is repeated on SHUFFLES shuffled copies (lines inside the page, pages
inside the section and hand, signs inside a sequence). A page or series counts only when the same search on
the shuffled copies does not turn up one as strong: "shuffled manuscripts with one as strong" is that count.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/setting_marks.py [loci|vertical|ring|notes|rare|lone|heads]
"""

from __future__ import annotations

import re
import sys
import math
import random
import itertools
import statistics
from lines import GLYPHS
from pathlib import Path
from q_marker import LOCUS
from functools import cache
from dataclasses import field
from q_marker import PAGE_VAR
from bisect import bisect_left
from collections import Counter
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from collections import defaultdict

SIGN = re.compile(r"@\d+;|" + GLYPHS.pattern)
SAME = {"f": "p"}
RING = "o l d r v x k m p @169; v t r @170; @171; y c @172;".split()
RING_LOCUS = "f57v.3"
FOURTH_RING = "f57v.5"
COLUMN_SERIES = [("o", "r", "y", "e"), ("p", "o", "r", "y", "e"), ("o", "r", "y"), ("r", "y", "e"), ("p", "o", "r")]
NOTE_WORDS = re.compile(
    r"margin|key|sequence|column|quire|gathering|folio (mark|number)|month|extraneous|weirdo|numbered|digit|letter|alphabet|non-voynich"
    r"|symbol|justified|flushed|indented|\bmark|different hand|red ink|signature|aligned|start (marker|indicator|here|of text)|corner|single char|extra first|star (near|at)",
    re.IGNORECASE,
)
PLAIN_NOTE = re.compile(r"^(\d+:\d+|\d+[abc]?|corr\?|[NSWE]|gap)$")
SHUFFLES = 1000
RARE_LIMIT = 60
MIN_COLUMN = 6
LAGS = (1, 2, 3)
DEEP = 4
SHOWN = 6

Signs = tuple[str, ...]


def main() -> None:
    pages = read_pages()
    searches = {
        "loci": single_sign_loci,
        "vertical": vertical_series,
        "ring": ring_series,
        "notes": transcriber_notes,
        "rare": rare_signs,
        "lone": lone_signs,
        "heads": page_heads,
    }
    for number, (name, search) in enumerate(searches.items(), 1):
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue

        print(f"\n\n=== {number}. {name}: {search.__doc__.strip().splitlines()[0]}")
        search(pages, random.Random(number))


def single_sign_loci(pages: list[Page], rng: random.Random) -> None:
    """
    Loci of one sign and runs of single-sign words inside a locus; does a series repeat in them.
    """
    sequences = {}
    print("\n  pages with loci that hold one sign:")
    for page in pages:
        marks = [line for line in page.lines if is_lone(line)]
        pairs = [line for line in page.lines if len(line.words) == 1 and len(line.words[0]) == 2]
        if marks:
            kinds = dict(Counter(line.kind for line in marks))
            sequences[f"{page.name} loci"] = [line.words[0][0] for line in marks]
            print(f"     {page.name:<7} section {page.section} hand {page.hand}  {len(marks):>2} loci {kinds}: {show(sequences[f'{page.name} loci'])}")
        if marks and pairs:
            print(f"             and loci of two signs: {', '.join(line.locus + ' ' + show(line.words[0]) for line in pairs)}")

    print("\n  runs of three or more single-sign words inside one locus:")
    for page in pages:
        for line in page.lines:
            for start, run in lone_runs(line.words):
                sequences[f"{line.locus} word {start + 1}"] = run
                print(f"     {line.locus:<10} {line.kind}  from word {start + 1:>2}, {len(run):>2} signs: {show(run)}")

    same = [(line.locus, sign, len(list(run))) for page in pages for line in page.lines for sign, run in itertools.groupby(flat(line)) if sign != "?"]
    print(
        "\n  the same sign four times or more in a row along a line, spaces ignored: "
        + ", ".join(f"{sign} {size} times: {count} places" for (sign, size), count in sorted(Counter((sign, size) for _, sign, size in same if size >= 4).items()))
    )
    print("     other than e: " + ", ".join(f"{locus} {sign} x {size}" for locus, sign, size in same if size >= 4 and sign != "e"))

    long = {name: sequence for name, sequence in sequences.items() if len(sequence) >= MIN_COLUMN}
    real = {name: longest_repeat(sequence)[0] for name, sequence in long.items()}
    null = {name: [longest_repeat(rng.sample(sequence, len(sequence)))[0] for _ in range(SHUFFLES)] for name, sequence in long.items()}
    chance, beaten = family(real, null)
    print(f"\n  longest series that stands twice in one sequence (sequences of {MIN_COLUMN} signs or more), against its own signs shuffled:")
    for name in sorted(long, key=lambda name: chance[name]):
        size, series = longest_repeat(long[name])
        print(f"     {name:<20} {len(long[name]):>2} signs  repeat of {size}: {show(series):<24} shuffled mean {statistics.mean(null[name]):.2f}  p {chance[name]:.3f}")
    print(f"     shuffled manuscripts with a sequence as strong as the best: {beaten} of {SHUFFLES}")

    for size in (3, 4):
        found = shared_series(sequences, size)
        mixed = [len(shared_series({name: rng.sample(s, len(s)) for name, s in sequences.items()}, size)) for _ in range(SHUFFLES)]
        print(f"\n  series of {size} signs that stand in two different sequences: {len(found)}; shuffled mean {statistics.mean(mixed):.2f}, as many or more in {sum(m >= len(found) for m in mixed)} of {SHUFFLES}")
        for series, names in sorted(found.items()):
            print(f"     {show(series):<12} {', '.join(sorted(names))}")


def vertical_series(pages: list[Page], rng: random.Random) -> None:
    """
    Signs read downwards: first, second and last sign of the lines, first sign of labels and of paragraphs.
    """
    picks = {
        "first sign of a text line": ("P", lambda line: line.words[0][0]),
        "second sign of a text line": ("P", lambda line: (flat(line) + ["-"])[1]),
        "last sign of a text line": ("P", lambda line: line.words[-1][-1]),
        "first sign of a label": ("L", lambda line: line.words[0][0]),
    }
    for title, (kind, pick) in picks.items():
        chosen = {page.name: [line for line in page.lines if line.kind[0] == kind and line.words and not is_lone(line)] for page in pages}
        columns = {name: [pick(line) for line in lines] for name, lines in chosen.items() if len(lines) >= MIN_COLUMN}
        report_columns(title, columns, {}, rng)
        if kind == "P":
            report_columns(title, columns, {name: [line.opens for line in chosen[name]] for name in columns}, rng)

    report_steps(pages, rng)
    openers = {page.name: paragraph_openers(page) for page in pages}
    report_columns("first sign of a paragraph, down the page", {name: column for name, column in openers.items() if len(column) >= MIN_COLUMN}, {}, rng)

    blocks = [(page.section, openers[page.name]) for page in pages if openers[page.name]]
    sequence = [sign for _, block in blocks for sign in block]
    print(f"\n  first sign of a paragraph in page order through the manuscript: {len(sequence)} paragraphs, {dict(Counter(sequence).most_common(8))}")
    nulls = {
        "pages shuffled inside the section": lambda: [sign for _, block in shuffled_within(blocks, [section for section, _ in blocks], rng) for sign in block],
        "paragraphs shuffled inside the page": lambda: [sign for _, block in blocks for sign in rng.sample(block, len(block))],
    }
    for name, mix in nulls.items():
        mixed = [mix() for _ in range(SHUFFLES)]
        for size in (3, 4, 5):
            real = equal_pairs(windows([sequence], size))
            draws = [equal_pairs(windows([m], size)) for m in mixed]
            print(f"     {name}: pairs of equal series of {size}: {real}, shuffled {statistics.mean(draws):.0f} ± {statistics.stdev(draws):.0f}, as many or more in {sum(d >= real for d in draws)} of {SHUFFLES}")
        size, series = longest_repeat(sequence)
        draws = [longest_repeat(m)[0] for m in mixed]
        print(f"     {name}: longest series standing twice: {size} ({show(series)}), shuffled mean {statistics.mean(draws):.1f}, as long or longer in {sum(d >= size for d in draws)} of {SHUFFLES}")


def report_columns(title: str, columns: dict[str, list[str]], opening: dict[str, list[bool]], rng: random.Random) -> None:
    """
    One kind of column for every page: the longest series repeated on the page, equal series across the
    manuscript, the series that come back most above chance, and the series of the column of f49v.

    With `opening`, the lines that open a paragraph are shuffled only among themselves, so that the
    gallows at the head of every paragraph stays where it is.
    """
    sizes = (3, 4, 5)
    real = {name: longest_repeat(column)[0] for name, column in columns.items()}
    grams = {size: windows(columns.values(), size) for size in sizes}
    null = {name: [] for name in columns}
    pairs = {size: [] for size in sizes}
    totals = {size: Counter() for size in sizes}
    frequent = {size: [] for size in sizes}
    fixed = {series: [] for series in COLUMN_SERIES}
    below = {lag: [] for lag in LAGS}
    for _ in range(SHUFFLES):
        mixed = {name: shuffled_within(column, opening[name], rng) if opening else rng.sample(column, len(column)) for name, column in columns.items()}
        for name, column in mixed.items():
            null[name].append(longest_repeat(column)[0])

        for size in sizes:
            counts = windows(mixed.values(), size)
            pairs[size].append(equal_pairs(counts))
            totals[size].update(counts)
            frequent[size].append({series: count for series, count in counts.items() if count >= 3})
        for lag in LAGS:
            below[lag].append(same_below(mixed.values(), lag))
        for series in COLUMN_SERIES:
            fixed[series].append(sum(count for found, count in windows(mixed.values(), len(series)).items() if found == series))

    chance, beaten = family(real, null)
    how = "lines shuffled inside the page, paragraph openings kept in place" if opening else "lines shuffled inside the page"
    print(f"\n  {title}: {len(columns)} pages with {MIN_COLUMN} lines or more, {sum(len(c) for c in columns.values())} lines; {how}")
    print("     longest series standing twice on one page (pages with the lowest p):")
    for name in sorted(columns, key=lambda name: (chance[name], name))[:SHOWN]:
        size, series = longest_repeat(columns[name])
        print(f"        {name:<7} {len(columns[name]):>3} lines  repeat of {size}: {show(series):<16} shuffled mean {statistics.mean(null[name]):.2f}  p {chance[name]:.3f}")
    print(f"        pages with p of 0.01 or less: {sum(p <= 0.01 for p in chance.values())} of {len(columns)}; shuffled manuscripts with a page as strong as the best: {beaten} of {SHUFFLES}")

    for size in sizes:
        found = equal_pairs(grams[size])
        print(
            f"     pairs of equal series of {size} anywhere in the manuscript: {found}, shuffled {statistics.mean(pairs[size]):.0f} ± {statistics.stdev(pairs[size]):.0f}, as many or more in {sum(p >= found for p in pairs[size])} of {SHUFFLES}"
        )

    for lag in LAGS:
        found = same_below(columns.values(), lag)
        print(f"     the same sign {lag} lines lower: {found}, shuffled {statistics.mean(below[lag]):.0f} ± {statistics.stdev(below[lag]):.0f}, as many or more in {sum(b >= found for b in below[lag])} of {SHUFFLES}")

    for size in sizes[1:]:
        mean = lambda series, own=0: max((totals[size][series] - own) / (SHUFFLES - bool(own)), 1 / SHUFFLES)
        scored = sorted(((surprise(count, round(mean(series), 4)), series, count) for series, count in grams[size].items() if count >= 3 and len(set(series)) > 1), reverse=True)
        top = scored[0][0] if scored else 0.0
        mixed = [max((surprise(count, round(mean(series, count), 4)) for series, count in draw.items() if len(set(series)) > 1), default=0.0) for draw in frequent[size]]
        print(f"     series of {size} that come back most above chance (count, shuffled mean): " + "; ".join(f"{show(series)} {count} ({mean(series):.2f})" for _, series, count in scored[:4]))
        print(f"        shuffled manuscripts with a series as far above chance as the best: {sum(m >= top for m in mixed)} of {SHUFFLES}")
        for _, series, _ in scored[:2]:
            print(f"        {show(series)} starts at: " + ", ".join(f"{name} line {i + 1}" for name, column in columns.items() for i in range(len(column) - size + 1) if tuple(column[i : i + size]) == series))

    for series in COLUMN_SERIES:
        found = grams[len(series)][series]
        print(f"     {show(series):<10} downwards: {found}, shuffled mean {statistics.mean(fixed[series]):.2f}, as many or more in {sum(f >= found for f in fixed[series])} of {SHUFFLES}")


def report_steps(pages: list[Page], rng: random.Random) -> None:
    """
    Does the first sign of a line step through a fixed cycle? A stepping mark goes from a to b far more often
    than from b to a. Counted between lines deeper than DEEP in their paragraph, where the place in the
    paragraph no longer sets the first sign; the null turns every pair of lines round at random.
    """
    steps = Counter()
    triples = Counter()
    for page in pages:
        depth = 0
        column = []
        for line in page.lines:
            if line.kind[0] != "P" or not line.words:
                continue

            depth = 1 if line.opens else depth + 1
            column.append((depth, line.words[0][0]))
        steps.update((a, b) for (deep, a), (next, b) in zip(column, column[1:]) if DEEP <= deep < next and a != b)
        triples.update((a, b, c) for (deep, a), (_, b), (last, c) in zip(column, column[1:], column[2:]) if DEEP <= deep == last - 2 and len({a, b, c}) == 3)

    couples = sorted({tuple(sorted(pair)) for pair in steps})
    skew = lambda counts: sum((counts[a, b] - counts[b, a]) ** 2 / (counts[a, b] + counts[b, a]) for a, b in couples)
    real = skew(steps)
    draws = []
    for _ in range(SHUFFLES):
        turned = Counter()
        for a, b in couples:
            forward = sum(rng.random() < 0.5 for _ in range(steps[a, b] + steps[b, a]))
            turned[a, b] = forward
            turned[b, a] = steps[a, b] + steps[b, a] - forward
        draws.append(skew(turned))

    print(f"\n  direction of the step between the first signs of two lines, lines {DEEP} and deeper of a paragraph: {sum(steps.values())} steps between different signs")
    print(
        f"     one-sidedness (sum of (a to b - b to a)^2 / both): {real:.0f}; every pair turned round at random {statistics.mean(draws):.0f} ± {statistics.stdev(draws):.0f}, as high in {sum(d >= real for d in draws)} of {SHUFFLES}"
    )
    lopsided = sorted(couples, key=lambda pair: -abs(steps[pair] - steps[pair[::-1]]) / (steps[pair] + steps[pair[::-1]]) ** 0.5)
    print("     most one-sided pairs (a to b : b to a): " + "; ".join(f"{a} {b} {steps[a, b]}:{steps[b, a]}" for a, b in lopsided[:10]))
    rounds = sorted(((count, triples[series[::-1]], series) for series, count in triples.items() if triples[series[2:] + series[:2]] and triples[series[1:] + series[:1]]), reverse=True)
    print("     three different signs in a row that also stand in both turned orders (count : count read upwards): " + "; ".join(f"{show(series)} {count}:{back}" for count, back, series in rounds[:9]))


def ring_series(pages: list[Page], rng: random.Random) -> None:
    """
    The series of f57v: its pieces elsewhere, and words whose signs run in its order.
    """
    lines = [line for page in pages for line in page.lines if line.locus != RING_LOCUS]
    orders = [rng.sample(RING, len(RING)) for _ in range(SHUFFLES)]
    print(f"\n  the series: {show(RING)}; the null is the same signs in {SHUFFLES} random orders")

    columns = [[line.words[0][0] for line in page.lines if line.kind[0] == "P" and line.words] for page in pages]
    sources = {"along the line, spaces ignored": [flat(line) for line in lines], "down the first signs of the text lines": columns}
    for name, sequences in sources.items():
        for size in (3, 4, 5):
            grams = windows(sequences, size)
            real = sum(grams[piece] for piece in pieces(RING, size))
            draws = [sum(grams[piece] for piece in pieces(order, size)) for order in orders]
            print(f"     pieces of {size} signs {name}: {real}; random orders mean {statistics.mean(draws):.2f}, as many or more in {sum(d >= real for d in draws)} of {SHUFFLES}")

    grams = windows(sources["along the line, spaces ignored"], 3)
    print("        which pieces of 3: " + ", ".join(f"{show(piece)} {grams[piece]}" for piece in sorted(pieces(RING, 3), key=lambda piece: -grams[piece]) if grams[piece]))
    for line in lines:
        signs = flat(line)
        found = sorted({tuple(signs[i : i + 4]) for i in range(len(signs) - 3)} & pieces(RING, 4))
        if found:
            print(f"        4 signs: {line.locus:<10} {line.kind}  {', '.join(show(piece) for piece in found)}   in: {'.'.join(''.join(w) for w in line.words)[:90]}")

    alphabet = set(RING)
    words = Counter(word for line in lines for word in line.words if len(word) >= 3 and set(word) <= alphabet)
    print(f"\n  words of three signs or more written only with signs of the series: {sum(words.values())} tokens, {len(words)} different")
    for least in (3, 4):
        for name, fits in (("from o to the end", in_order), ("inside one turn from any start", in_turn)):
            real = sum(count for word, count in words.items() if len(word) >= least and fits(word, RING))
            draws = [sum(count for word, count in words.items() if len(word) >= least and fits(word, order)) for order in orders]
            print(
                f"     words of {least}+ signs in the order of the series, {name}: {real} tokens; random orders mean {statistics.mean(draws):.0f}, median {statistics.median(draws):.0f}, as many or more in {sum(d >= real for d in draws)} of {SHUFFLES}"
            )
    fitting = sorted(((count, word) for word, count in words.items() if in_order(word, RING)), reverse=True)
    print("     commonest words in the order of the series: " + ", ".join(f"{''.join(word)} {count}" for count, word in fitting[:16]))
    missing = sorted(((count, word) for word, count in words.items() if not in_turn(word, RING)), reverse=True)
    print("     commonest words against it: " + ", ".join(f"{''.join(word)} {count}" for count, word in missing[:16]))

    neighbours = Counter((a, b) for line in lines for word in line.words for a, b in zip(word, word[1:]) if a != b and a in alphabet and b in alphabet)
    real = agreement(neighbours, RING)
    draws = [agreement(neighbours, order) for order in orders]
    print(
        f"     neighbouring signs inside words that stand in the order of the series (signs that are twice in the series left out): {real:.1%}; random orders mean {statistics.mean(draws):.1%}, as high in {sum(d >= real for d in draws)} of {SHUFFLES}"
    )
    fourth = [mark for page in pages for line in page.lines if line.locus == FOURTH_RING for word in line.words if is_mark(word) for mark in word]
    print(f"     the same for the order of the single signs of the fourth ring ({show(fourth)}): {agreement(neighbours, fourth):.1%}")


def transcriber_notes(pages: list[Page], rng: random.Random) -> None:
    """
    Notes of the transcribers about margins, marks, numbers, keys and other hands.
    """
    print("\n  comment lines:")
    for page in pages:
        for note in page.notes:
            if NOTE_WORDS.search(note):
                print(f"     {page.name:<7} {note}")

    print("\n  comments inside loci (clock positions, numbers and gaps left out):")
    for page in pages:
        for line in page.lines:
            notes = [note for note in line.notes if not PLAIN_NOTE.match(note)]
            if notes:
                print(f"     {line.locus:<10} {line.kind}  {' | '.join(notes)}")


def rare_signs(pages: list[Page], rng: random.Random) -> None:
    """
    Rare signs at the start or end of a line, locus or paragraph, and at a regular step of lines.
    """
    counts = Counter(sign for page in pages for line in page.lines for word in line.words for sign in word)
    rare = {sign for sign, count in counts.items() if sign != "?" and (sign.startswith("@") or count < RARE_LIMIT)}
    letters = sorted((sign for sign in rare if not sign.startswith("@")), key=lambda sign: (-counts[sign], sign))
    print(f"\n  rare signs: {len(rare) - len(letters)} codes @NNN; and the letters " + ", ".join(f"{sign} {counts[sign]}" for sign in letters) + f"; {sum(counts[s] for s in rare)} occurrences")

    edges = Counter()
    places = defaultdict(list)
    odds = {"line start": [], "line end": []}
    elsewhere = defaultdict(Counter)
    for page in pages:
        text = [line for line in page.lines if line.kind[0] == "P" and line.words]
        share = len(text) / max(1, sum(len(line.words) for line in text))
        for line in page.lines:
            signs = flat(line)
            if line.kind[0] != "P":
                elsewhere[page.name].update(where for where, sign in (("first", signs[:1]), ("last", signs[-1:])) if sign and sign[0] in rare and len(signs) > 1)
                continue

            for word in line.words:
                for place, sign in enumerate(word):
                    if sign in rare:
                        odds["line start"].append(share * (place == 0))
                        odds["line end"].append(share * (place == len(word) - 1))
            if signs[0] in rare:
                edges["line start"] += 1
                edges["paragraph start"] += line.opens
                places["line start"].append(f"{line.locus} {signs[0]}" + (" (paragraph)" if line.opens else ""))
            if signs[-1] in rare:
                edges["line end"] += 1
                edges["paragraph end"] += line.closes
                places["line end"].append(f"{line.locus} {signs[-1]}" + (" (paragraph)" if line.closes else ""))

    print(f"     rare signs in text lines: {len(odds['line start'])}")
    for where, chances in odds.items():
        draws = [sum(rng.random() < chance for chance in chances) for _ in range(SHUFFLES)]
        print(
            f"     first or last sign of a text line, {where}: {edges[where]}; with the word put at a random place of its page {statistics.mean(draws):.1f} ± {statistics.stdev(draws):.1f}, as many or more in {sum(d >= edges[where] for d in draws)} of {SHUFFLES}"
        )
        print(f"        by sign: {dict(Counter(place.split()[1] for place in places[where]).most_common())}")
        print(f"        places: {'; '.join(places[where])}")
    print(f"     first sign of a paragraph: {edges['paragraph start']}; last sign of a paragraph: {edges['paragraph end']}")
    print("     loci outside the text (labels, rings, rays) of more than one sign that open or close with a rare sign: " + "; ".join(f"{name} {dict(found)}" for name, found in elsewhere.items() if found))

    real, null, shown = {}, {}, {}
    for page in pages:
        for kind in "PLCR":
            lines = [line for line in page.lines if line.kind[0] == kind and line.words]
            marked = {"any rare sign": [i for i, line in enumerate(lines) if rare & set(flat(line))]}
            for sign in sorted(rare):
                marked[sign] = [i for i, line in enumerate(lines) if sign in flat(line)]
            for name, found in marked.items():
                if not 3 <= len(found) < len(lines):
                    continue

                key = f"{page.name} {kind} {name}"
                real[key], *shown[key] = longest_progression(found)
                shown[key] += [len(found), len(lines)]
                null[key] = [longest_progression(sorted(rng.sample(range(len(lines)), len(found))))[0] for _ in range(SHUFFLES)]

    chance, beaten = family(real, null)
    print("\n  rare signs on every n-th line (pages and kinds of loci with three or more marked lines); longest even step against the same number of lines picked at random:")
    for key in sorted(real, key=lambda key: chance[key]):
        start, step, marked, total = shown[key]
        print(f"     {key:<28} {marked:>2} of {total:>3} lines marked  longest: {real[key]} lines from line {start + 1} by {step}  random mean {statistics.mean(null[key]):.2f}  p {chance[key]:.3f}")
    print(f"     shuffled manuscripts with a case as strong as the best: {beaten} of {SHUFFLES}")


def lone_signs(pages: list[Page], rng: random.Random) -> None:
    """
    Words of one sign in the text lines: place in the line, step of lines, order.
    """
    found = {}
    lengths = {}
    for page in pages:
        text = [line for line in page.lines if line.kind[0] == "P" and len(line.words) >= 3]
        lengths[page.name] = len(text)
        found[page.name] = [(row, place, len(line.words), word[0]) for row, line in enumerate(text) for place, word in enumerate(line.words) if len(word) == 1]

    every = [lone for lones in found.values() for lone in lones]
    first = sum(place == 0 for _, place, _, _ in every) / len(every)
    last = sum(place == size - 1 for _, place, size, _ in every) / len(every)
    even = statistics.mean(1 / size for _, _, size, _ in every)
    print(f"\n  words of one sign in text lines of three words or more: {len(every)}; {dict(Counter(sign for *_, sign in every).most_common(10))}")
    print(f"     first word of the line {first:.1%}, last word {last:.1%}; a random place would give {even:.1%}")

    tests = {name: ({}, {}, {}) for name in ("first word of the line", "last word of the line", "even step of lines", "same sign, even step of lines", "series standing twice")}
    for name, lones in found.items():
        if len(lones) < 4:
            continue

        for title, rate, hits in (("first word of the line", first, sum(p == 0 for _, p, _, _ in lones)), ("last word of the line", last, sum(p == s - 1 for _, p, s, _ in lones))):
            real, null, shown = tests[title]
            real[name] = hits
            null[name] = [sum(rng.random() < rate for _ in lones) for _ in range(SHUFFLES)]
            shown[name] = f"{hits} of {len(lones)}"

        marked = {"": sorted({row for row, *_ in lones})}
        for sign, count in Counter(sign for *_, sign in lones).items():
            marked[sign] = sorted({row for row, _, _, s in lones if s == sign})
        for sign, rows in marked.items():
            if not 3 <= len(rows) <= min(25, lengths[name] - 1):
                continue

            real, null, shown = tests["same sign, even step of lines" if sign else "even step of lines"]
            key = f"{name} {sign}".strip()
            real[key], start, step = longest_progression(rows)
            null[key] = [longest_progression(sorted(rng.sample(range(lengths[name]), len(rows))))[0] for _ in range(SHUFFLES)]
            shown[key] = f"{len(rows)} of {lengths[name]} lines marked, {real[key]} lines from line {start + 1} by {step}"

        order = [sign for *_, sign in lones]
        if len(order) >= MIN_COLUMN:
            real, null, shown = tests["series standing twice"]
            real[name], series = longest_repeat(order)
            null[name] = [longest_repeat(rng.sample(order, len(order)))[0] for _ in range(SHUFFLES)]
            shown[name] = f"{len(order)} lone signs, repeat of {real[name]}: {show(series)}"

    for title, (real, null, shown) in tests.items():
        chance, beaten = family(real, null)
        print(f"\n  {title}: {len(real)} pages or signs tested")
        for key in sorted(real, key=lambda key: (chance[key], key))[:SHOWN]:
            print(f"     {key:<10} {shown[key]}; random mean {statistics.mean(null[key]):.2f}  p {chance[key]:.3f}")
        print(f"     cases with p of 0.01 or less: {sum(p <= 0.01 for p in chance.values())} of {len(real)}; shuffled manuscripts with a case as strong as the best: {beaten} of {SHUFFLES}")


def page_heads(pages: list[Page], rng: random.Random) -> None:
    """
    The first sign, word and line of every page against its sheet and quire.
    """
    heads = [(page, next(line for line in page.lines if line.kind[0] == "P" and line.words)) for page in pages if any(line.kind[0] == "P" and line.words for line in page.lines)]
    strata = [page.section + page.hand for page, _ in heads]
    print("\n  first word of every page, by quire and sheet (quire + sheet number):")
    for quire in dict.fromkeys(page.quire for page, _ in heads):
        print(f"     {quire}: " + "  ".join(f"{page.name}/{page.sheet[1:]} {''.join(line.words[0])}" for page, line in heads if page.quire == quire))

    measures = {
        "first sign": lambda line: line.words[0][0],
        "first two signs": lambda line: line.words[0][:2],
        "first word": lambda line: line.words[0],
        "last word of the first line": lambda line: line.words[-1],
    }
    print("\n  pairs of pages with the same value; the values are shuffled among the pages of one section and hand:")
    for title, measure in measures.items():
        values = [measure(line) for _, line in heads]
        mixed = [shuffled_within(values, strata, rng) for _ in range(SHUFFLES)]
        for unit, groups in (("sheet", [page.sheet for page, _ in heads]), ("quire", [page.quire for page, _ in heads])):
            real = same_in_group(values, groups)
            draws = [same_in_group(m, groups) for m in mixed]
            print(f"     {title:<28} same {unit}: {real:>4}, shuffled {statistics.mean(draws):6.1f} ± {statistics.stdev(draws):4.1f}, as many or more in {sum(d >= real for d in draws)} of {SHUFFLES}")

    lines = [frozenset(line.words) for _, line in heads]
    sheets = [page.sheet for page, _ in heads]
    likeness = lambda order: sum(len(a & b) / len(a | b) for i, a in enumerate(order) for j, b in enumerate(order[:i]) if sheets[i] == sheets[j])
    real = likeness(lines)
    draws = [likeness(shuffled_within(lines, strata, rng)) for _ in range(SHUFFLES)]
    print(
        f"     words shared by the first lines of two pages of one sheet (sum of shared / all): {real:.2f}, shuffled {statistics.mean(draws):.2f} ± {statistics.stdev(draws):.2f}, as high in {sum(d >= real for d in draws)} of {SHUFFLES}"
    )

    signs = [line.words[0][0] for _, line in heads]
    for unit, groups in (("quire", [page.quire for page, _ in heads]), ("sheet", sheets)):
        split = lambda order: [[sign for sign, group in zip(order, groups) if group == name] for name in dict.fromkeys(groups)]
        mixed = [split(shuffled_within(signs, strata, rng)) for _ in range(SHUFFLES)]
        for size in (3, 4):
            real = equal_pairs(windows(split(signs), size))
            draws = [equal_pairs(windows(m, size)) for m in mixed]
            print(
                f"     first signs of the pages of one {unit} in page order, pairs of equal series of {size}: {real}, shuffled {statistics.mean(draws):.1f} ± {statistics.stdev(draws):.1f}, as many or more in {sum(d >= real for d in draws)} of {SHUFFLES}"
            )
        if unit == "quire":
            for name, column in zip(dict.fromkeys(groups), split(signs)):
                print(f"        {name}: {show(column)}")

    for size in (3, 4):
        grams = windows([signs], size)
        print(
            f"     pieces of {size} of the series of f57v in the first signs of the pages: {sum(grams[p] for p in pieces(RING, size))}; of p o r y e: {sum(grams[tuple(COLUMN_SERIES[1][i : i + size])] for i in range(6 - size))}"
        )


def read_pages() -> list[Page]:
    pages = []
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VAR.findall(header.group(2)))
            quire = variables.get("Q", "?")
            pages.append(Page(header.group(1), variables.get("I", "?"), variables.get("H", "?"), quire, quire + variables.get("B", "?")))
            continue

        if not pages:
            continue

        locus = LOCUS.match(raw)
        if locus:
            pages[-1].lines.append(read_line(locus))
        elif raw.startswith("#") and raw.strip("# "):
            pages[-1].notes.append(raw.strip("# "))

    return pages


def read_line(locus: re.Match) -> Line:
    body = locus.group(6)
    text = re.sub(r"<![^>]*>", "", body)
    plain = text.replace("<->", ".").replace("<~>", ".")
    plain = re.sub(r"<[^>]*>", "", plain)
    plain = re.sub(r"\[([^:\]]*)(?::[^\]]*)*\]", r"\1", plain)
    plain = plain.replace("{", "").replace("}", "").replace("'", "").strip()
    words = [tuple(SAME.get(sign, sign) for sign in SIGN.findall(word)) for word in re.split(r"[.,]", plain) if word]
    return Line(f"{locus.group(1)}.{locus.group(2)}", locus.group(4) + locus.group(5), words, "<%>" in text, "<$>" in text, re.findall(r"<!([^>]*)>", body))


def is_lone(line: Line) -> bool:
    return len(line.words) == 1 and len(line.words[0]) == 1


def is_mark(word: Signs) -> bool:
    """
    A word that is one sign; the rare sign @169; of f57v is written with a v after it and counts as one.
    """
    return len(word) == 1 or (len(word) == 2 and word[0].startswith("@"))


def flat(line: Line) -> list[str]:
    return [sign for word in line.words for sign in word]


def show(signs) -> str:
    return " ".join(signs)


def lone_runs(words: list[Signs]) -> list[tuple[int, list[str]]]:
    runs = []
    run = []
    for place, word in enumerate([*words, ()]):
        if is_mark(word):
            run.append("".join(word))
            continue

        if len(run) >= 3:
            runs.append((place - len(run), run))
        run = []

    return runs


def paragraph_openers(page: Page) -> list[str]:
    text = [line for line in page.lines if line.kind[0] == "P" and line.words]
    return [line.words[0][0] for place, line in enumerate(text) if line.opens or place == 0]


def longest_repeat(sequence: list[str]) -> tuple[int, Signs]:
    """
    The longest series of at least two different signs that stands twice in the sequence without overlap.
    """
    best = (0, ())
    size = 2
    while size <= len(sequence) // 2:
        seen = {}
        found = None
        for place in range(len(sequence) - size + 1):
            series = tuple(sequence[place : place + size])
            if place - seen.setdefault(series, place) >= size and len(set(series)) > 1:
                found = series
                break

        if found is None:
            break

        best = (size, found)
        size += 1

    return best


def longest_progression(rows: list[int]) -> tuple[int, int, int]:
    """
    The longest run of marked lines at an even step: its length, first line and step.
    """
    marked = set(rows)
    best = (min(len(rows), 1), rows[0] if rows else 0, 0)
    for i, start in enumerate(rows):
        for after in rows[i + 1 :]:
            step = after - start
            if start - step in marked:
                continue

            size = 2
            while start + size * step in marked:
                size += 1
            if size > best[0]:
                best = (size, start, step)

    return best


def windows(sequences, size: int) -> Counter:
    return Counter(tuple(sequence[i : i + size]) for sequence in sequences for i in range(len(sequence) - size + 1))


def same_below(columns, lag: int) -> int:
    return sum(a == b for column in columns for a, b in zip(column, column[lag:]))


def equal_pairs(counts: Counter) -> int:
    return sum(count * (count - 1) // 2 for series, count in counts.items() if len(set(series)) > 1)


def shared_series(sequences: dict[str, list[str]], size: int) -> dict[Signs, set[str]]:
    where = defaultdict(set)
    for name, sequence in sequences.items():
        for series in windows([sequence], size):
            if len(set(series)) > 1:
                where[series].add(name)

    return {series: names for series, names in where.items() if len(names) > 1}


def pieces(order: list[str], size: int) -> set[Signs]:
    turn = order + order
    return {tuple(turn[i : i + size]) for i in range(len(order))}


def in_order(word: Signs, order: list[str]) -> bool:
    rest = iter(order)
    return all(sign in rest for sign in word)


def in_turn(word: Signs, order: list[str]) -> bool:
    return any(in_order(word, order[start:] + order[:start]) for start in range(len(order)))


def agreement(neighbours: Counter, order: list[str]) -> float:
    place = {sign: i for i, sign in enumerate(order) if order.count(sign) == 1}
    known = {pair: count for pair, count in neighbours.items() if pair[0] in place and pair[1] in place}
    return sum(count for (a, b), count in known.items() if place[a] < place[b]) / sum(known.values())


def same_in_group(values: list, groups: list[str]) -> int:
    counts = Counter(zip(groups, values))
    return sum(count * (count - 1) // 2 for count in counts.values())


def shuffled_within(values: list, strata: list, rng: random.Random) -> list:
    """
    The values shuffled among the places that carry the same stratum.
    """
    places = defaultdict(list)
    for place, stratum in enumerate(strata):
        places[stratum].append(place)

    mixed = list(values)
    for group in places.values():
        for place, source in zip(group, rng.sample(group, len(group))):
            mixed[place] = values[source]

    return mixed


@cache
def surprise(count: int, mean: float) -> float:
    """
    Minus log10 of the chance that a Poisson count with this mean reaches the count.
    """
    below = sum(math.exp(-mean + k * math.log(mean) - math.lgamma(k + 1)) for k in range(count))
    if below < 1 - 1e-9:
        return -math.log10(1 - below)

    return -(-mean + count * math.log(mean) - math.lgamma(count + 1)) / math.log(10)


def family(real: dict[str, float], null: dict[str, list[float]]) -> tuple[dict[str, float], int]:
    """
    The chance of every tested case against its own shuffles, and the number of shuffled manuscripts in which
    the same search over all the cases finds one at least as far out as the best real one.
    """
    if not real:
        return {}, 0

    ranked = {key: sorted(draws) for key, draws in null.items()}
    above = {key: SHUFFLES - bisect_left(ranked[key], value) for key, value in real.items()}
    best = min(above.values())
    beaten = sum(min(SHUFFLES - bisect_left(ranked[key], draws[k]) - 1 for key, draws in null.items()) <= best for k in range(SHUFFLES))
    return {key: (1 + count) / (SHUFFLES + 1) for key, count in above.items()}, beaten


@dataclass
class Line:
    locus: str
    kind: str
    words: list[Signs]
    opens: bool
    closes: bool
    notes: list[str]


@dataclass
class Page:
    name: str
    section: str
    hand: str
    quire: str
    sheet: str
    lines: list[Line] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


if __name__ == "__main__":
    main()
