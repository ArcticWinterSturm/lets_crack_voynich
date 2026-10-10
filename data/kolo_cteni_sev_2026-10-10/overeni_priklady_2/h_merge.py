"""
What the proposal's merges do to the vocabulary: how many written forms fall into each of the three rests of
the 'formula', and what share of the words they hold.

1 TYPES    different written words of the text; different rests at L0 (start off), L1, L2, L3.
2 CLASSES  the rests of the header at L3 (N, key, pchey, and ches): written forms that fall into each, their
           number and the commonest; share of all words of text, of the words of first lines of paragraphs, and
           of the place they hold in the header (first, second, third word of a first line).
3 EXPECTED the number of paragraphs (734) expected to open 'N key pchey' if the three places were filled
           independently at the shares of 2; and of pairs.
4 WHAT EACH RULE BUYS  the three-rest opening of f66r.50 and f86v5.7 with one rule left out at a time: are the
           two lines still equal, is the wheel still equal to them.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > h_merge_run.txt
"""

from __future__ import annotations

import re
import base
from collections import Counter
from collections import defaultdict

RULES = {
    "paragraph letter off": "letter",
    "start off": "start",
    "run of e as one e": "e",
    "final dy as y (edy as ey)": "dy",
    "f as p": "f",
    "t as k": "t",
    "sh as ch": "sh",
    "aiin family as one sign": "N",
}


def main() -> None:
    lines, meta = base.read()
    text = {locus: words for locus, words in lines.items() if meta[locus]["kind"] == "P" and not locus.startswith("f57v.")}
    opens = {locus: words for locus, words in text.items() if meta[locus]["opens"] and len(words) >= 3}
    words = [word for row in text.values() for word in base.letter_off(row)]

    print("1 TYPES")
    print(f"   words of text {len(words)}; different written words {len(set(words))}")
    for level in base.LEVELS:
        rests = Counter(base.bare(word, level) for word in words)
        print(f"   rests at {level}: {len(rests)} different; the ten commonest hold {sum(times for _, times in rests.most_common(10)) / len(words):.0%} of the words: " + ", ".join(f"{rest} {times}" for rest, times in rests.most_common(10)))

    print("\n2 CLASSES at L3")
    forms: dict[str, Counter] = defaultdict(Counter)
    for word in words:
        forms[base.bare(word, "L3")][word] += 1
    first_words = [base.letter_off(row) for row in opens.values()]
    shares = {}
    for place, klass in enumerate(("N", "key", "pchey", "ches")):
        found = forms[klass]
        total = sum(found.values())
        in_first = [word for row in first_words for word in row]
        at_place = [row[place] for row in first_words if len(row) > place]
        share_all = total / len(words)
        share_first = sum(base.bare(word, "L3") == klass for word in in_first) / len(in_first)
        share_place = sum(base.bare(word, "L3") == klass for word in at_place) / len(at_place)
        shares[klass] = share_place
        print(f"   {klass}: {len(found)} written forms, {total} words = {share_all:.2%} of the text; {share_first:.2%} of the words of first lines; {share_place:.2%} of word {place + 1} of first lines ({sum(base.bare(word, 'L3') == klass for word in at_place)} of {len(at_place)})")
        print("      " + ", ".join(f"{form} {times}" for form, times in found.most_common(14)))

    print("\n3 EXPECTED if the three places were filled independently")
    chance = shares["N"] * shares["key"] * shares["pchey"]
    print(f"   one paragraph opens N key pchey with chance {chance:.5%}; expected among {len(opens)}: {chance * len(opens):.3f}; two or more: about {(chance * len(opens)) ** 2 / 2:.5f}")

    print("\n4 WHAT EACH RULE BUYS: the three writings with one rule left out")
    writings = {"wheel": "daiin otey ofchey".split(), "f66r.50": lines["f66r.50"][:3], "f86v5.7": lines["f86v5.7"][:3]}
    for left_out in [None] + list(RULES):
        used = [code for name, code in RULES.items() if name != left_out]
        cut = {name: [form(word, used, at == 0) for at, word in enumerate(row)] for name, row in writings.items()}
        print(f"   without '{left_out}'" if left_out else "   all rules")
        print(f"      {' | '.join(f'{name}: {chr(32).join(row)}' for name, row in cut.items())}")
        print(f"      leaf = f86v5.7: {cut['f66r.50'] == cut['f86v5.7']}; wheel = leaf: {cut['wheel'] == cut['f66r.50']}; wheel = f86v5.7: {cut['wheel'] == cut['f86v5.7']}")


def form(word: str, used: list[str], head: bool) -> str:
    if "letter" in used and head and re.match(r"^[ptkf](d|ch|sh)", word):
        word = word[1:]
    start, rest = base.cut(word)
    if "start" not in used:
        rest = start + rest
    if "e" in used:
        rest = re.sub(r"e+", "e", rest)
    if "dy" in used:
        rest = re.sub(r"dy$", "y", rest) if rest.endswith("edy") else rest
    if "f" in used:
        rest = rest.replace("cfh", "cph").replace("f", "p")
    if "t" in used:
        rest = rest.replace("cth", "ckh").replace("t", "k")
    if "sh" in used:
        rest = rest.replace("sh", "ch")
    if "N" in used:
        rest = re.sub(r"(aiiin|aiin|aiir|ain|air|ar)$", "N", rest)
    return rest


if __name__ == "__main__":
    main()
