from __future__ import annotations

from pathlib import Path
from variants import merge
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from collections import Counter
from q_marker import PAGE_HEADER
from variants import FREE_VARIANTS

SECTIONS = {"S": "stars/recipes", "H": "herbal"}


def main() -> None:
    paragraphs, line_starts, all_words = read_sections(Path("ZL3b-n.txt"))
    for section, name in SECTIONS.items():
        report(name, paragraphs[section], line_starts[section], all_words[section])


def read_sections(transcription: Path) -> tuple[dict, dict, dict]:
    """
    Paragraphs (lists of words), starts of non-first lines, and all words, per section.

    A paragraph starts at a line carrying the <%> marker, or whose locus position is '@' or '*'.
    """
    variants = dict(FREE_VARIANTS, sh="ch")
    paragraphs: dict[str, list[list[str]]] = {s: [] for s in SECTIONS}
    line_starts: dict[str, list[str]] = {s: [] for s in SECTIONS}
    all_words: dict[str, list[str]] = {s: [] for s in SECTIONS}
    section = None
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            section = dict(PAGE_VAR.findall(header.group(2))).get("I")
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or section not in SECTIONS:
            continue

        words = [merge(w, variants) for w in tokenize(locus.group(6)) if "?" not in w]
        if not words:
            continue

        all_words[section].extend(words)
        if "<%>" in locus.group(6) or locus.group(3) in "@*" or not paragraphs[section]:
            paragraphs[section].append(list(words))
        else:
            paragraphs[section][-1].extend(words)
            line_starts[section].append(words[0])
    return paragraphs, line_starts, all_words


def report(name: str, paragraphs: list[list[str]], line_starts: list[str], all_words: list[str]) -> None:
    overall = Counter(all_words)
    total = len(all_words)
    print(f"\n== {name}: {len(paragraphs)} paragraphs, {total} words")
    rows = [(f"paragraph word {i + 1}", [p[i] for p in paragraphs if len(p) > i]) for i in range(4)]
    rows.append(("start of other lines", line_starts))
    for label, words in rows:
        counts = Counter(words)
        top5 = sum(c for _, c in counts.most_common(5)) / len(words)
        enriched = sorted(
            ((c / len(words)) / (overall[w] / total), w, c) for w, c in counts.items() if c >= 4
        )[-4:]
        print(
            f"  {label:<22} n={len(words):4}  distinct {len(counts) / len(words):4.0%}  top-5 share {top5:4.0%}"
            f"   most over-represented: {', '.join(f'{w} ×{r:.1f} ({c})' for r, w, c in reversed(enriched))}"
        )


if __name__ == "__main__":
    main()
