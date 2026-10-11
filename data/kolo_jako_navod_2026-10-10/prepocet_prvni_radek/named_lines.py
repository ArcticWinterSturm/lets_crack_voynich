"""
Every line the report prvni_radek names, as the corpus has it: hand, whether it is the first line of a
paragraph (with and without the paragraph mark of the transliteration), the sign taken off by the layer
'letters', the words. And where single words named by the report stand in the book.
"""

from __future__ import annotations

import corpus
from collections import Counter

NAMED = ("f66r.50", "f66r.51", "f86v5.7", "f86v6.20", "f86v6.36", "f86v6.40", "f86v6.42", "f105v.29", "f108v.20", "f66r.57", "f66r.63", "f66r.67", "f66r.70", "f49v.1", "f49v.2", "f3v.7", "f16r.5", "f18r.5", "f36v.5", "f112v.11", "f66r.58", "f66r.68", "f66r.71", "f66r.74")
WORDS = ("tchor", "karody", "kedar", "teodar", "pchchy", "dairal", "shofol", "ofol", "pdaiin", "opdaiin", "qopdaiin", "polkeedal", "olkeedal", "tdol", "daiin", "saiin", "aiin", "air", "dair", "sair", "saly", "ofchey", "opchey", "ofchedy", "opchedy", "otey", "chor", "pchedar", "dol", "soeos", "okees")


def main() -> None:
    paragraphs = corpus.paragraph_tokens()
    where = {}
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            where[f"{line[0].page}.{line[0].locus}"] = (number, len(paragraph), line, bool(paragraph[0][0].opens))
    for name in NAMED:
        if name not in where:
            print(name, "not a paragraph line")
            continue
        number, length, line, marked = where[name]
        print(f"{name}: hand {line[0].hand}, line {number + 1} of {length} of its paragraph (paragraph with the mark: {marked}), sign taken off: {line[0].letter}, stem {line[0].stem}: {' '.join(t.written for t in line)}")
    print()
    every = corpus.tokens()
    lines: dict[str, list] = {}
    for token in every:
        lines.setdefault(f"{token.page}.{token.locus}", []).append(token)
    first_lines = {name for name, (number, *_rest) in where.items() if number == 0}
    for word in WORDS:
        found = [(name, i, len(line), line[0].kind) for name, line in lines.items() for i, t in enumerate(line) if t.written == word]
        text = [f for f in found if f[3] == "P"]
        first = sum(1 for name, i, n, _ in text if i == 0)
        last = sum(1 for name, i, n, _ in text if i == n - 1)
        opening = [name for name, i, n, _ in text if i == 0 and name in first_lines]
        in_first = [name for name, i, n, _ in text if name in first_lines]
        shown = ", ".join(f"{name}[{i + 1}/{n}]" for name, i, n, _ in found[:14]) if len(found) <= 14 else ""
        print(f"{word}: {len(found)} in the book, {len(text)} in paragraph text; first in a line {first}, last {last}; opens a paragraph {len(opening)} {opening[:8]}; in first lines of paragraphs {len(in_first)}  {shown}")
    print()
    print("f49v: every locus")
    for name, line in lines.items():
        if name.startswith("f49v."):
            print(f"  {name} kind {line[0].kind} mark {line[0].mark} opens {line[0].opens} letter {line[0].letter}: {' '.join(t.written for t in line)}")
    print("f66r: loci that are not paragraph text, and the first two words of every text line")
    for name, line in lines.items():
        if name.startswith("f66r."):
            print(f"  {name} kind {line[0].kind} mark {line[0].mark} opens {line[0].opens} letter {line[0].letter}: {' '.join(t.written for t in line[:3])}")


if __name__ == "__main__":
    main()
