from __future__ import annotations

import re
import sys
import random
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

PAGE_HEADER = re.compile(r"^<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"^<(f\w+)\.(\d+),(.)(.)(.)>\s*(.*)$")
PAGE_VAR = re.compile(r"\$(\w)=(\w)")
ALTERNATIVE = re.compile(r"\[([^:\]]*)(?::[^\]]*)*\]")
RARE_GLYPH = re.compile(r"@\d+;")
INLINE_COMMENT = re.compile(r"<![^>]*>")
INLINE_TAG = re.compile(r"<[^>]*>")


def main() -> None:
    transcription = Path(sys.argv[1])
    lines = read_lines(transcription)
    paragraph_lines = [line for line in lines if line.locus_type == "P"]

    report_q_position(paragraph_lines)
    report_q_frequency(paragraph_lines)
    report_q_adjacency(paragraph_lines)
    report_q_gaps(paragraph_lines)
    report_q_line_position(paragraph_lines)


def read_lines(transcription: Path) -> list[Line]:
    """
    Parse IVTFF into text lines with per-page metadata.

    Args:
        transcription: Path to an IVTFF file in EVA.

    Returns:
        Lines in manuscript order, each with its words already tokenized.
    """
    lines = []
    page_vars: dict[str, str] = {}
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        if raw.startswith("#"):
            continue

        header = PAGE_HEADER.match(raw)
        if header:
            page_vars = dict(PAGE_VAR.findall(header.group(2)))
            continue

        locus = LOCUS.match(raw)
        if not locus:
            continue

        page, number, _, locus_type, _, text = locus.groups()
        lines.append(
            Line(
                page=page,
                number=int(number),
                locus_type=locus_type,
                language=page_vars.get("L", "?"),
                illustration=page_vars.get("I", "?"),
                words=tokenize(text),
            )
        )

    return lines


def tokenize(text: str) -> list[str]:
    text = INLINE_COMMENT.sub("", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = INLINE_TAG.sub("", text)
    text = ALTERNATIVE.sub(r"\1", text)
    text = RARE_GLYPH.sub("?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "")
    return [word for word in re.split(r"[.,]", text) if word]


def report_q_position(lines: list[Line]) -> None:
    positions = Counter()
    non_initial_examples = []
    for line in lines:
        for word in line.words:
            for index, glyph in enumerate(word):
                if glyph != "q":
                    continue

                positions["initial" if index == 0 else "non-initial"] += 1
                if index > 0:
                    non_initial_examples.append(f"{line.page}.{line.number}:{word}")

    total = sum(positions.values())
    print("== q position in word (paragraph text)")
    print(f"q total: {total}")
    for key, count in positions.most_common():
        print(f"  {key}: {count} ({count / total:.1%})")
    print(f"  non-initial examples: {non_initial_examples[:25]}")
    after_q = Counter(
        word[word.index("q") + 1 : word.index("q") + 2] or "<end>"
        for line in lines
        for word in line.words
        if "q" in word
    )
    print(f"  glyph after q: {after_q.most_common(6)}")


def report_q_frequency(lines: list[Line]) -> None:
    print("\n== q-initial word frequency by Currier language")
    for language in ("A", "B"):
        words = [w for line in lines if line.language == language for w in line.words]
        glyphs = sum(len(w) for w in words)
        q_words = sum(1 for w in words if w.startswith("q"))
        print(
            f"  {language}: {len(words)} words, {q_words} q-initial ({q_words / len(words):.1%}),"
            f" one q per {glyphs / q_words:.1f} EVA glyphs, mean word length {glyphs / len(words):.2f}"
        )


def report_q_adjacency(lines: list[Line]) -> None:
    """
    Compare P(next word is q-initial | this one is) with the base rate.

    A word-boundary marker should almost never follow itself.
    """
    print("\n== q-word followed by q-word (within line)")
    for language in ("A", "B"):
        pairs = [
            (a.startswith("q"), b.startswith("q"))
            for line in lines
            if line.language == language
            for a, b in zip(line.words, line.words[1:])
        ]
        base = sum(b for _, b in pairs) / len(pairs)
        after_q = [b for a, b in pairs if a]
        conditional = sum(after_q) / len(after_q)
        print(
            f"  {language}: base rate {base:.1%}, after q-word {conditional:.1%}"
            f" (n={len(after_q)}, ratio {conditional / base:.2f})"
        )


def report_q_gaps(lines: list[Line]) -> None:
    """
    Distribution of gaps between successive q-initial words, against a shuffle null.

    Gaps are counted in words within a page's running paragraph text. A boundary
    marker gives a peaked distribution (few gaps of 1); random placement gives a
    geometric one, monotonically decreasing from 1.
    """
    print("\n== gaps between q-words (in words), observed vs shuffled within page")
    rng = random.Random(408)
    for language in ("A", "B"):
        pages = words_by_page(lines, language)
        observed = gap_histogram(pages)
        shuffled = Counter()
        for _ in range(20):
            shuffled_pages = [rng.sample(words, len(words)) for words in pages]
            shuffled.update(gap_histogram(shuffled_pages))

        total_observed = sum(observed.values())
        total_shuffled = sum(shuffled.values())
        print(f"  {language}: n={total_observed}")
        for gap in range(1, 11):
            print(
                f"    gap {gap:2}: observed {observed[gap] / total_observed:6.1%}"
                f"  shuffled {shuffled[gap] / total_shuffled:6.1%}"
            )


def words_by_page(lines: list[Line], language: str) -> list[list[str]]:
    pages: dict[str, list[str]] = {}
    for line in lines:
        if line.language == language:
            pages.setdefault(line.page, []).extend(line.words)
    return list(pages.values())


def gap_histogram(pages: list[list[str]]) -> Counter:
    gaps = Counter()
    for words in pages:
        indexes = [i for i, word in enumerate(words) if word.startswith("q")]
        gaps.update(b - a for a, b in zip(indexes, indexes[1:]))
    return gaps


def report_q_line_position(lines: list[Line]) -> None:
    print("\n== q-initial rate by position in line")
    for language in ("A", "B"):
        first = [line.words[0] for line in lines if line.language == language and line.words]
        last = [line.words[-1] for line in lines if line.language == language and len(line.words) > 1]
        middle = [w for line in lines if line.language == language for w in line.words[1:-1]]
        print(
            f"  {language}: first {rate_q(first):.1%}, middle {rate_q(middle):.1%},"
            f" last {rate_q(last):.1%}"
        )


def rate_q(words: list[str]) -> float:
    return sum(1 for w in words if w.startswith("q")) / len(words)


@dataclass
class Line:
    page: str
    number: int
    locus_type: str
    language: str
    illustration: str
    words: list[str]


if __name__ == "__main__":
    main()
