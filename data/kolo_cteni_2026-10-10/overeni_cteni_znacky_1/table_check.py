"""
The table of the reading 'znacky' counted again, and three things it claims in passing.

1. The numbers of the table: what the two signs of a group are in the paragraph text of the book (raw EVA, f57v
   left out): words they open and close (a word of just the two signs counted in both, as the reading counts),
   the word itself, and how often the first closes a word and the second opens the next one.
2. 'The frame signs of the script': which glyphs open and close the words of the book, and what share of the
   word starts and word ends is written with a sign that stands as a mark on the wheel.
3. 'Joined, six groups are words of the book': the groups of two or more marks joined as written (v left out);
   how many are a word of the book standing at least WORD_MINIMUM times. Null: the same marks dealt anew.
4. The loose groups of the book used as control: are the single signs parted by a sure space or by a doubtful
   one (comma of the transcription)?

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import numpy
import label_pages
import wheel_marks
from pathlib import Path
from collections import Counter
from wheel_marks import Places
from wheel_marks import share

DEALS = 20000
SEED = 20261013
WORD_MINIMUM = 3
TRANSCRIPTION = Path("ZL3b-n.txt")
TABLE = [("o", "k"), ("o", "l"), ("l", "o"), ("o", "d"), ("d", "o"), ("f", "o"), ("o", "f"), ("a", "r"), ("s", "y"), ("y", "f"), ("l", "m")]
MARK_SIGNS = {"o", "d", "l", "y", "f", "p", "s", "k", "t", "r", "m", "sh", "a", "x", "c", "v"}
GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
LOCUS = re.compile(r"^<(f\w+)\.\d+,.(\w)\w*>\s+(.*)$")


def main() -> None:
    lines = paragraph_lines()
    words = Counter(word for line in lines for word in line)
    numbers_of_the_table(lines, words)
    frame_signs(words)
    joined_groups_as_words(words)
    how_loose_groups_are_parted()


def paragraph_lines() -> list[list[tuple[str, ...]]]:
    lines = []
    for name, page in label_pages.read().items():
        if name == "f57v":
            continue

        lines += [[tuple(word) for word in line.words] for line in page.lines if line.kind.startswith("P")]

    return lines


def numbers_of_the_table(lines: list[list[tuple[str, ...]]], words: Counter[tuple[str, ...]]) -> None:
    print(f"== 1. the numbers of the table ({sum(words.values())} paragraph words) ==")
    seam = Counter((first[-1], second[0]) for line in lines for first, second in zip(line, line[1:]) if first and second)
    print(f"   {'pair':6s} {'opens':>6s} {'closes':>7s} {'a word':>7s} {'over a space':>13s}")
    for pair in TABLE:
        opens = sum(count for word, count in words.items() if word[:2] == pair)
        closes = sum(count for word, count in words.items() if len(word) >= 2 and word[-2:] == pair)
        print(f"   {' '.join(pair):6s} {opens:6d} {closes:7d} {words[pair]:7d} {seam[pair]:13d}")

    print(f"   the words dol {words[('d', 'o', 'l')]}, sar {words[('s', 'a', 'r')]}, sy {words[('s', 'y')]}, lo {words[('l', 'o')]}")


def frame_signs(words: Counter[tuple[str, ...]]) -> None:
    print()
    print("== 2. the signs that open and close the words of the book, and the marks ==")
    first = Counter()
    last = Counter()
    for word, count in words.items():
        if word:
            first[word[0]] += count
            last[word[-1]] += count

    for name, edge in (("open", first), ("close", last)):
        total = sum(edge.values())
        as_marks = sum(count for glyph, count in edge.items() if glyph in MARK_SIGNS)
        missing = [(glyph, count) for glyph, count in edge.most_common(8) if glyph not in MARK_SIGNS]
        print(f"   words {name} with: " + ", ".join(f"{glyph} {count / total:.1%}" for glyph, count in edge.most_common(8)))
        print(f"      with a sign that stands as a mark on the wheel: {as_marks / total:.1%}; commonest that are no mark: " + ", ".join(f"{glyph} {count / total:.1%}" for glyph, count in missing))


def joined_groups_as_words(words: Counter[tuple[str, ...]]) -> None:
    print()
    print(f"== 3. groups joined as written (v left out) that are words of the book at least {WORD_MINIMUM} times ==")
    rng = numpy.random.default_rng(SEED)
    places = Places(wheel_marks.loop_groups())
    known = {word for word, count in words.items() if count >= WORD_MINIMUM}
    seen = [group for group in places.groups if len(group) >= 2 and joined(group) in known]
    rows = places.dealt(DEALS, rng)
    dealt = numpy.array([words_among(places, row, known) for row in rows])
    print(f"   on the wheel {len(seen)}: {wheel_marks.show(seen)}")
    print(f"   the same marks dealt anew: mean {dealt.mean():.2f}, at least {len(seen)} in {share(dealt >= len(seen)):.4f}")


def joined(group: list[str]) -> tuple[str, ...]:
    return tuple(sign for sign in group if sign != "v")


def words_among(places: Places, row: numpy.ndarray, known: set[tuple[str, ...]]) -> int:
    found = 0
    for start, size in zip(places.starts, places.sizes):
        if size >= 2 and joined([places.signs[code] for code in row[start : start + size]]) in known:
            found += 1

    return found


def how_loose_groups_are_parted() -> None:
    """
    Runs of two or three one-glyph words in the paragraph lines, read from the transcription file with the
    spaces kept: a dot is a sure space, a comma a doubtful one.
    """
    print()
    print("== 4. the loose groups of the book: what parts their signs in the transcription ==")
    parted: dict[str, list[list[str]]] = {"doubtful space only": [], "sure space only": [], "both": []}
    for line in TRANSCRIPTION.read_text(encoding="latin-1").splitlines():
        found = LOCUS.match(line)
        if not found or found.group(1) == "f57v" or found.group(2) != "P":
            continue

        text = re.sub(r"<->", ".", found.group(3))
        text = re.sub(r"<[^>]*>", "", text)
        text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
        tokens = re.split(r"([.,])", text.strip())
        run: list[int] = []
        for at in list(range(0, len(tokens), 2)) + [None]:
            if at is not None and GLYPH.fullmatch(tokens[at]):
                run.append(at)
                continue

            if 2 <= len(run) <= 3:
                spaces = {tokens[place + 1] for place in run[:-1]}
                name = "doubtful space only" if spaces == {","} else "sure space only" if spaces == {"."} else "both"
                parted[name].append([wheel_marks.HOOK.get(tokens[place], tokens[place]) for place in run])

            run = []

    print(f"   {sum(map(len, parted.values()))} groups")
    for name, groups in parted.items():
        if not groups:
            continue

        with_either = sum("o" in group or "R" in group for group in groups)
        with_both = sum("o" in group and "R" in group for group in groups)
        signs = Counter(sign for group in groups for sign in group).most_common(4)
        print(f"   {name}: {len(groups)} groups; commonest signs {signs}; o or the hook in {with_either}, both in {with_both}")
        print("      " + ", ".join(f"{' '.join(group)} {count}" for group, count in Counter(tuple(group) for group in groups).most_common(10)))


if __name__ == "__main__":
    main()
