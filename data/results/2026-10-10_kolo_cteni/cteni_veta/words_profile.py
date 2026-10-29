"""
What does the book do with the words of rings 1 and 3 of the f57v wheel?

For every word: how often it stands in paragraph text, by hand, how often first and last in a line, how often
first in a paragraph, its commonest left and right neighbours inside the line, and which lines of the book
hold several different wheel words at once. Text as written (column `written` of corpus/tokens.tsv), no merging.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from collections import defaultdict

RING3 = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]".split()
RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin".split()
RING4 = "dar teodar otodal sheky oteeody aiin ar".split()
CENTRE = "otodaram oparairdly otardaly aralarar okeely ocfhor okear arkaldy olkeedal".split()
OUTSIDE = ["dairal"]


def main() -> None:
    rows = read()
    lines = defaultdict(list)
    for row in rows:
        lines[(row["page"], row["locus"])].append(row)
    text = {key: line for key, line in lines.items() if line[0]["kind"] == "P" and key[0] != "f57v"}
    words = [w for w in dict.fromkeys(RING3 + RING1 + RING4 + CENTRE + OUTSIDE) if not w.startswith("[")]
    total = sum(len(line) for line in text.values())
    first = sum(1 for line in text.values())
    print(f"paragraph text without f57v: {len(text)} lines, {total} words; a word is first in its line in {first / total:.3f} and last in {first / total:.3f}")
    opens = sum(1 for line in text.values() if line[0]["opens"] == "1")
    print(f"lines that open a paragraph: {opens}")
    print()
    print("word        text  hand1 hand2 hand3 hand4 hand5 other | first  last  parfirst | left neighbours | right neighbours")
    for word in words:
        profile(word, text, lines)
    print()
    together(text, set(words))


def read() -> list[dict[str, str]]:
    with open("corpus/tokens.tsv", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))


def profile(word: str, text: dict, lines: dict) -> None:
    count = 0
    hands = Counter()
    first = last = paragraph = 0
    left = Counter()
    right = Counter()
    for line in text.values():
        written = [row["written"] for row in line]
        for place, name in enumerate(written):
            if name != word:
                continue
            count += 1
            hands[line[0]["hand"]] += 1
            first += place == 0
            last += place == len(written) - 1
            paragraph += place == 0 and line[0]["opens"] == "1"
            left[written[place - 1] if place else "|"] += 1
            right[written[place + 1] if place < len(written) - 1 else "|"] += 1
    elsewhere = sum(1 for key, line in lines.items() if key[0] != "f57v" and line[0]["kind"] != "P" for row in line if row["written"] == word)
    by_hand = " ".join(f"{hands.get(h, 0):5d}" for h in "12345")
    share = lambda n: f"{100 * n / count:4.0f}%" if count else "   - "
    near = lambda counter: " ".join(f"{w}:{n}" for w, n in counter.most_common(6))
    print(f"{word:10s} {count:5d} {by_hand} {elsewhere:5d} | {share(first)} {share(last)} {share(paragraph)}    | {near(left)} | {near(right)}")


def together(text: dict, words: set[str]) -> None:
    print("lines of paragraph text with at least four different words of the wheel (rings 1, 3, 4, centre, dairal):")
    found = []
    for key, line in text.items():
        written = [row["written"] for row in line]
        hit = [w for w in dict.fromkeys(written) if w in words]
        if len(hit) >= 4:
            found.append((len(hit), key, written, hit))
    for size, key, written, hit in sorted(found, key=lambda item: (-item[0], item[1])):
        shown = " ".join(w.upper() if w in words else w for w in written)
        print(f"  {key[0]}.{key[1]} hand {text[key][0]['hand']} {size}: {shown}")
    print()
    print("pages by the number of different rare-or-common wheel words in their paragraph text (top 25):")
    pages = defaultdict(Counter)
    size = Counter()
    for key, line in text.items():
        size[key[0]] += len(line)
        for row in line:
            if row["written"] in words:
                pages[key[0]][row["written"]] += 1
    ranked = sorted(pages.items(), key=lambda item: -sum(item[1].values()) / size[item[0]])
    for page, counter in ranked[:25]:
        print(f"  {page:8s} {sum(counter.values()):3d} of {size[page]:4d} words = {100 * sum(counter.values()) / size[page]:4.1f}%: " + " ".join(f"{w}:{n}" for w, n in counter.most_common(12)))


if __name__ == "__main__":
    sys.exit(main())
