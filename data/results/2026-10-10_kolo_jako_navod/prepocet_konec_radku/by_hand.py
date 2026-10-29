"""
The procedures of the hypotheses of the report 'konec_radku' run literally on places the report did not use,
and a few more places for the ledger.

  1  one word per place of the row from the sign of the line: on which place the last word of the line falls
     (f66r by the pairing of the project, f49v, f75v, f76r)
  2  rings of text of the whole book (loci of kind C): is the last word of the ring a closing form more often
     than the words before it; the same for the lines of rays (kind R)
  3  words that begin with l or r: what the word before ends with (f66r, and the book by hands); first words
     of lines that begin with l against ol
  4  the last words of each ring before the bar and the first after it: share 'last in its line' of hand 1
  5  what stands right before the words of the wheel that begin lines most often

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import sys
import json
import label_pages
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).parent))
import leaves
import text_counts

HERE = Path(__file__).parent
PLACE = leaves.PLACE | {"192": 12}


def closed(word: str) -> bool:
    return word.endswith(("m", "g", "ly", "ry"))


def main() -> None:
    raw = leaves.raw_loci()
    print("== 1  one word per place of the row from the sign of the line")
    found = [(f"f66r.{number}", sign, words) for number, sign, words in leaves.f66r(raw)]
    for page in ("f49v", "f75v", "f76r"):
        found += leaves.beside(raw, page)
    on_row = fits = 0
    for locus, sign, words in found:
        if sign not in PLACE:
            print(f"{locus:9} sign {sign:4}: not on the row, the finger has no place to start")
            continue
        on_row += 1
        last = (PLACE[sign] - 1 + len(words) - 1) % 17 + 1
        crossed = [index + 1 for index in range(len(words)) if (PLACE[sign] - 1 + index) % 17 + 1 == 17]
        at_seam = [words[index - 1] for index in crossed]
        fits += last == 17
        print(f"{locus:9} sign {sign:4} place {PLACE[sign]:2}, {len(words):2} words: last word {words[-1]:10} {'CLOSED' if closed(words[-1]) else '      '} falls on place {last:2} ({leaves.ROW[last - 1]}); word on 172: {at_seam}")
    print(f"lines whose sign is on the row: {on_row}; the last word falls on 172 at {fits}")

    pages = label_pages.read()
    print("\n== 2  rings and rays of text of the book: the last word against the words before it")
    for kind, name in (("C", "rings (loci C)"), ("R", "rays (loci R)")):
        lines = [(page.name, line) for page in pages.values() for line in page.lines if line.kind.startswith(kind) and len(line.words) >= 3 and page.name != "f57v"]
        last = [("".join(line.words[-1]), page) for page, line in lines]
        inside = ["".join(word) for _, line in lines for word in line.words[:-1]]
        print(f"{name}: {len(lines)} texts of 3+ words; last word closed {sum(closed(w) for w, _ in last)} of {len(last)} = {sum(closed(w) for w, _ in last) / len(last):.1%}; words before it closed {sum(closed(w) for w in inside)} of {len(inside)} = {sum(closed(w) for w in inside) / len(inside):.1%}")
        print("   closed last words:", [(w, p) for w, p in last if closed(w)])
        m_last = sum(w.endswith(("m", "g")) for w, _ in last)
        m_in = sum(w.endswith(("m", "g")) for w in inside)
        print(f"   -m, -g alone: last {m_last} of {len(last)}, before {m_in} of {len(inside)}")
    wheel = [line for line in pages["f57v"].lines]
    print("   f57v loci:", [(line.locus, line.kind, len(line.words)) for line in wheel])

    print("\n== 3  words that begin with l or r: the end of the word before, inside lines")
    for name, hands in (("f66r", None), ("hand 1", "1"), ("hands 2 and 3", "23"), ("hand 5", "5")):
        before = Counter()
        every = Counter()
        firsts = Counter()
        for page in pages.values():
            if (hands is None and page.name != "f66r") or (hands and page.hand not in hands):
                continue
            for line in page.lines:
                if not line.kind.startswith("P") or not line.words:
                    continue
                words = ["".join(word) for word in line.words]
                firsts[words[0][0] if not words[0].startswith("ol") else "ol"] += 1
                for one, other in zip(words, words[1:]):
                    every[one[-1]] += 1
                    if other[0] in "lr" and len(other) > 1:
                        before[one[-1]] += 1
        total = sum(before.values())
        print(f"{name}: {total} words in l-, r- after a word; after -o {before['o']} ({before['o'] / total:.0%}; -o is {every['o'] / sum(every.values()):.1%} of ends), after -y {before['y']} ({before['y'] / total:.0%}; -y is {every['y'] / sum(every.values()):.1%}), after -l -r {before['l'] + before['r']}")
        print(f"   first words of lines: begin with l {firsts['l']}, with r {firsts['r']}, with ol {firsts['ol']}, of {sum(firsts.values())} lines")

    print("\n== 4  last words of each ring before the bar: hand 1, last in its line / in the paragraphs")
    lines = [line for line in text_counts.corpus_lines() if line[0] == "1"]
    for name, words in (("ring 3, last quarter", ("dal", "daiin", "aiin", "otal", "daro")), ("ring 1, last quarter", ("qokar", "okal", "shkeal", "dydas", "sher", "saiin")), ("ring 4, last words", ("dar", "teodar", "otodal", "sheky", "oteeody")), ("ring 3, first quarter", ("daiin", "otey", "ofchey", "shes", "okeeod", "lkeeol")), ("ring 1, first quarter", ("saly", "soeos", "okees", "soefchees", "sos", "okey", "defo"))):
        shown = []
        for word in words:
            last, first, total, _ = text_counts.family_count(lines, lambda w, x=word: w == x)
            shown.append(f"{word} {last}/{total} first {first}")
        print(f"{name}: " + "; ".join(shown))
    every = sum(len(words) for _, _, words in lines)
    print(f"a word of hand 1 is last in {len(lines) / every:.1%}")

    print("\n== 5  the words of rings 1, 3, 4 that begin lines most often (all hands), and the two items before each")
    data = json.loads((HERE / "wheel_items.json").read_text())
    lines = text_counts.corpus_lines()
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        items = data["rings"][name]
        for place, item in enumerate(items):
            last, first, total, _ = text_counts.family_count(lines, lambda w, x=item["text"]: w == x)
            if total >= 5 and first / total >= 0.15:
                print(f"{name} {item['text']:9} first {first}/{total} = {first / total:.0%}, last {last}/{total}; before it: {items[place - 2]['text']} {items[place - 1]['text']}")


if __name__ == "__main__":
    main()
