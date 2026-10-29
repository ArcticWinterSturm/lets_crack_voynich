"""
Second count of the text claims of the report 'konec_radku': how often a word (or a family of words by its
ending) is the last word of its line.

Two readings of the book side by side, to see what the definition does:
  A  corpus.tokens(), kind P, the word as written (token.written), last = place == length
  B  label_pages.read(), loci whose kind starts with P, words with a rare glyph dropped, last = last word kept

Nothing is merged. A family is every word whose EVA string ends with the given string.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import corpus
import label_pages
from collections import Counter
from collections import defaultdict

FAMILIES = ("edar", "edal", "edam", "kedar", "kedam", "tedar", "tedam", "arar", "aral", "aram", "odar", "odal", "odam", "ls", "als", "am", "om", "m", "g", "ly", "ry")
WORDS_23 = ("ol", "oly", "ar", "ary")
WORDS_1 = ("daiin", "dy", "dar", "dal", "dam", "aiin", "am", "sal", "otal")
RING1 = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin".split()
RING3 = "daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro".split()
RING4 = "aiin ar dar teodar otodal sheky oteeody".split()
CENTRE = "otodaram oparairdly otardaly aralarar okeely ocfhor okear arkaldy olkeedal".split()
FLOOR = 5


def main() -> None:
    for name, lines in (("A corpus tokens, as written", corpus_lines()), ("B label_pages, raw EVA", label_lines())):
        print(f"\n#################### {name}")
        report(lines)


def corpus_lines() -> list[tuple[str, str, list[str]]]:
    """
    (hand, locus, words) for every line of paragraph text; the words as written, every row kept.
    """
    out: dict[tuple[str, str], tuple[str, list[str]]] = {}
    for token in corpus.tokens():
        if token.kind != "P":
            continue
        out.setdefault((token.page, token.locus), (token.hand, []))[1].append(token.written)
    return [(hand, f"{page}.{locus}", words) for (page, locus), (hand, words) in out.items()]


def label_lines() -> list[tuple[str, str, list[str]]]:
    out = []
    for page in label_pages.read().values():
        for line in page.lines:
            if line.kind.startswith("P") and line.words:
                out.append((page.hand, line.locus, ["".join(word) for word in line.words]))
    return out


def report(lines: list[tuple[str, str, list[str]]]) -> None:
    every = sum(len(words) for _, _, words in lines)
    print(f"lines {len(lines)}, words {every}, a word is last in {len(lines) / every:.1%} of cases")
    one = [line for line in lines if line[0] == "1"]
    print(f"hand 1: lines {len(one)}, words {sum(len(w) for _, _, w in one)}, last {len(one) / sum(len(w) for _, _, w in one):.1%}")
    longer = [line for line in lines if len(line[2]) >= 3]
    print(f"lines of 3+ words: {len(longer)}; a word of them is last in {len(longer) / sum(len(w) for _, _, w in longer):.1%}")

    print("\n== families, all hands: last in its line / in the paragraphs  [first]")
    for family in FAMILIES:
        last, first, total, where = family_count(lines, lambda word, f=family: word.endswith(f))
        print(f"-{family:6} {last:4} / {total:5} = {share(last, total)}   first {first}")

    print("\n== families by the first, all lines of every length: where the last ones stand (edar, edam, kedam, kedar)")
    for family in ("edar", "edam", "kedam", "kedar", "tedam", "tedar"):
        places = [(locus, words.index(word) + 1, len(words), word) for _, locus, words in lines for word in words if word.endswith(family) and words[-1] == word]
        print(f"-{family}: " + ", ".join(f"{word} {locus}" for locus, _, _, word in places[:30]))

    print("\n== words, hands 2 and 3")
    two_three = [line for line in lines if line[0] in "23"]
    for word in WORDS_23:
        last, first, total, _ = family_count(two_three, lambda w, x=word: w == x)
        print(f"{word:6} {last:4} / {total:5} = {share(last, total)}   first {first}")

    print("\n== words, hand 1")
    for word in WORDS_1:
        last, first, total, _ = family_count(one, lambda w, x=word: w == x)
        print(f"{word:6} {last:4} / {total:5} = {share(last, total)}   first {first}")

    print("\n== words of the wheel: the word itself in the paragraphs, all hands (last / total, first)")
    for name, ring in (("ring 1", RING1), ("ring 3", RING3), ("ring 4", RING4), ("centre", CENTRE)):
        print(f"-- {name}")
        rows = []
        for word in dict.fromkeys(ring):
            last, first, total, _ = family_count(lines, lambda w, x=word: w == x)
            tail = word[-2:]
            f_last, f_first, f_total, _ = family_count(lines, lambda w, t=tail: glyph_tail(w, 2) == glyph_tail(t if False else word, 2))
            used = (last, total, "word") if total >= FLOOR else (f_last, f_total, f"family -{''.join(glyph_tail(word, 2))}")
            rows.append((used[0] / used[1] if used[1] else 0.0, word, last, total, first, f_last, f_total, used[2]))
        for rate, word, last, total, first, f_last, f_total, used in sorted(rows, reverse=True):
            print(f"{word:10} word {last:3}/{total:4} first {first:3} | last two glyphs {f_last:4}/{f_total:5} = {share(f_last, f_total)} | used {used}: {rate:.1%}")


def glyph_tail(word: str, count: int) -> tuple[str, ...]:
    return tuple(label_pages.GLYPHS.findall(word))[-count:]


def family_count(lines, belongs) -> tuple[int, int, int, list[str]]:
    last = first = total = 0
    where = []
    for _, locus, words in lines:
        for place, word in enumerate(words):
            if not belongs(word):
                continue
            total += 1
            if place == len(words) - 1:
                last += 1
                where.append(locus)
            if place == 0:
                first += 1
    return last, first, total, where


def share(part: int, whole: int) -> str:
    return f"{part / whole:6.1%}" if whole else "   -  "


if __name__ == "__main__":
    main()
