"""
One system taught to five scribes? The rules of the script measured hand by hand.

For every hand (Fagin Davis's scribes, $H in the ZL transliteration) with enough paragraph text, and for the
two Currier languages inside a hand where both occur:
- letters: bits per glyph, q at the word start, n at the word end, words with two gallows,
- word: endings needed for 90 % of words, endings per stem,
- seam: share of qo- after -y and after other endings, points of accuracy the last glyph adds to guessing the
  next first glyph,
- line: first word of a line starting with y, s or d against inner words; -am and -y at the line end against
  inner words,
- paragraph: first word starting with a gallows p (EVA p or f),
- free variants: share of k written as t, of ch written as sh, of ain written as aiin (raw EVA).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/hands.py
"""

from __future__ import annotations

import math
from pathlib import Path
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from collections import Counter
from pages import voynich_pages
from q_marker import PAGE_HEADER
from seam_rule import guess
from seam_rule import start
from collections import defaultdict
from ending_typology import features

MINIMUM = 500
GALLOWS = ("k", "p", "ckh", "cph")


def main() -> None:
    groups = defaultdict(list)
    for page in voynich_pages():
        if page.lines:
            groups[page.hand, page.language].append(page)
    raw = raw_words()
    rows = {}
    for (hand, language), pages in sorted(groups.items()):
        words = [w for p in pages for w in p.words]
        if len(words) < MINIMUM or hand == "?":
            continue
        rows[f"hand {hand}, {language}"] = measure(pages, raw[hand, language])
    names = list(next(iter(rows.values())))
    print(f"  {'':<34}" + "".join(f"{name:>14}" for name in rows))
    for name in names:
        print(f"  {name:<34}" + "".join(f"{rows[group][name]:>14}" for group in rows))


def measure(pages: list, raw: list[str]) -> dict[str, str]:
    lines = [line for p in pages for line in p.lines]
    words = [w for line in lines for w in line]
    glyphs = Counter()
    pairs = Counter()
    for w in words:
        padded = ("^",) + w + ("$",)
        for a, b in zip(padded, padded[1:]):
            pairs[a, b] += 1
            glyphs[a] += 1
    bits = -sum(c / sum(pairs.values()) * math.log2(c / glyphs[a]) for (a, _), c in pairs.items())
    q_total = sum(w.count("q") for w in words)
    n_total = sum(w.count("n") for w in words)
    typology = features(words[:10_000])
    inside = [(a, b) for line in lines for a, b in zip(line, line[1:])]
    after_y = [start(b) == "qo" for a, b in inside if a[-1] == "y"]
    after_other = [start(b) == "qo" for a, b in inside if a[-1] != "y"]
    half = len(inside) // 2
    train = [((a[-1],), start(b)) for a, b in inside[::2]]
    test = [((a[-1],), start(b)) for a, b in inside[1::2]]
    seam = guess(train, test) - guess([((), o) for _, o in train], [((), o) for _, o in test])
    first = [line[0] for line in lines if len(line) > 2]
    last = [line[-1] for line in lines if len(line) > 2]
    inner = [w for line in lines if len(line) > 2 for w in line[1:-1]]
    marked = lambda group: sum(w[0] in ("y", "s", "d") for w in group) / len(group)
    ending = lambda group, tail: sum(w[-len(tail):] == tail for w in group) / len(group)
    paragraph = [p.lines[0][0] for p in pages if p.lines and p.lines[0]]
    return {
        "words": f"{len(words)}",
        "bits per glyph": f"{bits:.2f}",
        "q at word start": f"{sum(w[0] == 'q' for w in words) / q_total:.1%}",
        "n at word end": f"{sum(w[-1] == 'n' for w in words) / n_total:.1%}",
        "words with two gallows": f"{sum(sum(g in GALLOWS for g in w) >= 2 for w in words) / len(words):.1%}",
        "endings for 90 % of words": f"{typology[0]:.0f}",
        "endings per stem": f"{typology[3]:.2f}",
        "qo- after -y": f"{sum(after_y) / len(after_y):.0%}",
        "qo- after other endings": f"{sum(after_other) / len(after_other):.0%}",
        "seam: accuracy gained": f"{seam:+.1%}",
        "line start with y/s/d": f"{marked(first):.0%}",
        "inner word with y/s/d": f"{marked(inner):.0%}",
        "-am at line end": f"{ending(last, ('a', 'm')):.1%}",
        "-am inside line": f"{ending(inner, ('a', 'm')):.1%}",
        "-y at line end": f"{ending(last, ('y',)):.0%}",
        "-y inside line": f"{ending(inner, ('y',)):.0%}",
        "page starts with gallows p": f"{sum(w[0] in ('p', 'cph') for w in paragraph) / len(paragraph):.0%}",
        "t among k and t": f"{share(raw, 't', 'k'):.0%}",
        "sh among ch and sh": f"{share(raw, 'sh', 'ch'):.0%}",
        "aiin among ain and aiin": f"{share(raw, 'aiin', 'ain'):.0%}",
    }


def share(words: list[str], variant: str, base: str) -> float:
    text = " ".join(words)
    if variant == "aiin":
        a, b = text.count("aiin"), text.count("ain")
        return a / (a + b) if a + b else float("nan")
    if variant == "sh":
        a, b = text.count("sh"), text.count("ch") - text.count("cth") - text.count("ckh") - text.count("cph") - text.count("cfh")
        return a / (a + b)
    a = text.count("t") - text.count("cth")
    b = text.count("k") - text.count("ckh")
    return a / (a + b)


def raw_words() -> dict[tuple[str, str], list[str]]:
    """
    Paragraph words in raw EVA (no merging of variants), by hand and language.
    """
    out = defaultdict(list)
    key = ("?", "?")
    for line in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(line)
        if header:
            v = dict(PAGE_VAR.findall(header.group(2)))
            key = (v.get("H", "?"), v.get("L", "?"))
            continue
        locus = LOCUS.match(line)
        if locus and locus.group(4) == "P":
            out[key].extend(w for w in tokenize(locus.group(6)) if "?" not in w)
    return out


if __name__ == "__main__":
    main()
