"""
The first words of paragraphs against the words of the wheel f57v: which openers are a wheel word, or a tall
sign and a wheel word; where the wheel words that begin with a tall sign stand in the book (opens a paragraph,
opens a line, inside, ends a line). Raw EVA. Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import json
import corpus
from pathlib import Path
from collections import Counter

PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"
TALL = "pftk"
CENTRE = ["otodaram", "oparairdly", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "olkeedal", "dairal"]


def main() -> None:
    pack = json.loads(PACK.read_text())
    wheel = {item["text"]: ring for ring in ("ring1", "ring3", "ring4") for item in pack[ring] if item["kind"] == "word"}
    wheel.update({word: "centre" for word in CENTRE})
    paragraphs = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    openers = Counter(p[0][0].written for p in paragraphs)
    print(f"{len(paragraphs)} paragraphs, {len(openers)} different first words")

    print("\n== first words of paragraphs that are a wheel word, or one tall sign and a wheel word")
    for word, n in openers.most_common():
        if word in wheel:
            print(f"   {word:<10} x{n}   = wheel word ({wheel[word]})")
        elif word[0] in TALL and word[1:] in wheel:
            print(f"   {word:<10} x{n}   = {word[0]} + {word[1:]} ({wheel[word[1:]]})")

    print("\n== the commonest first words of paragraphs with the tall sign taken off (what the sign stands in front of)")
    rests = Counter(word[1:] if word[0] in TALL else word for word in openers.elements())
    print("   " + ", ".join(f"{rest or '-'} {n}" for rest, n in rests.most_common(40)))

    print("\n== where the wheel words stand in the text of paragraphs: opens a paragraph / opens another line / inside / ends a line (of all)")
    places: dict[str, Counter] = {}
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            for index, token in enumerate(line):
                c = places.setdefault(token.written, Counter())
                c["all"] += 1
                if index == 0:
                    c["paragraph" if number == 0 else "line"] += 1
                elif index == len(line) - 1:
                    c["end"] += 1
                else:
                    c["inside"] += 1
                if number == 0:
                    c["first line"] += 1
    total = Counter()
    for c in places.values():
        total.update(c)
    print(f"   all words: paragraph {total['paragraph'] / total['all']:.3f}, line {total['line'] / total['all']:.3f}, inside {total['inside'] / total['all']:.3f}, end {total['end'] / total['all']:.3f}; in first lines {total['first line'] / total['all']:.3f}")
    for word in sorted(wheel, key=lambda w: (wheel[w], w)):
        c = places.get(word)
        if c:
            print(f"   {wheel[word]:<6} {word:<10} all {c['all']:>4}: paragraph {c['paragraph']:>3}, line {c['line']:>3}, inside {c['inside']:>4}, end {c['end']:>3}; in first lines {c['first line']:>3} ({c['first line'] / c['all']:.2f})")

    print("\n== wheel words with a tall sign put in front (p f t k + word): how often the book writes them and where")
    for word in sorted(wheel):
        for sign in TALL:
            c = places.get(sign + word)
            if c:
                print(f"   {sign}+{word:<10} all {c['all']:>3}: paragraph {c['paragraph']:>3}, line {c['line']:>3}, inside {c['inside']:>3}, end {c['end']:>3}; in first lines {c['first line']}")

    print("\n== wheel words (rings) in first lines against other lines, per 1000 words; by whether the wheel word holds p or f")
    for label, test in (("with p or f", lambda w: "p" in w or "f" in w), ("without", lambda w: not ("p" in w or "f" in w))):
        first = sum(places[w]["first line"] for w in wheel if w in places and test(w) and wheel[w] != "centre")
        everywhere = sum(places[w]["all"] for w in wheel if w in places and test(w) and wheel[w] != "centre")
        print(f"   {label:<12}: in first lines {first} of {total['first line']} words ({1000 * first / total['first line']:.1f} per 1000); in other lines {everywhere - first} of {total['all'] - total['first line']} ({1000 * (everywhere - first) / (total['all'] - total['first line']):.1f} per 1000)")


if __name__ == "__main__":
    main()
