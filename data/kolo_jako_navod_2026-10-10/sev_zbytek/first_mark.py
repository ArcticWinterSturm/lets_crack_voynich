"""
What is the first mark of a group (and the middle one of d o l)?

Reading A of the model takes only the last mark Y: the word W after the group has the start the text gives most
often after a word ending in Y, before the first glyph of the rest of W. Here the first mark X is given a role in
the context and the same question is asked among the pairs of the text that also satisfy the role:
   pen     the word before ends in X Y (X is its last glyph but one)
   start   the word before has the start X (or begins with X when X is no start)
   has     the word before contains X before its last glyph
   two     the word two before ends in X
   ownend  W itself ends in X
   ownhas  W itself contains X
   next    the word after W begins with X
For each role and group: pairs in the text, share of the start W has on the wheel, whether it is the commonest.
Text: bucket form merged, hands 1, 2, 3. Groups of two and more marks on rings 1 and 3.

Run: python3 first_mark.py
"""

from __future__ import annotations

from collections import Counter

import seamlib as s

GROUPS = [
    ("1", ("vs", "ar"), "soeos", "okees"),
    ("1", ("o", "d"), "okees", "soefchees"),
    ("1", ("l", "m"), "soefchees", "sos"),
    ("1", ("f", "o"), "defo", "rkedam"),
    ("1", ("s", "y"), "yty", "daiir"),
    ("1", ("a", "r"), "pchchy", "opaiin"),
    ("1", ("v", "r"), "karody", "okeey"),
    ("1", ("d", "o", "l"), "okal", "shkeal"),
    ("1", ("o", "k"), "dydas", "sher"),
    ("3", ("o", "d"), "shes", "okeeod"),
    ("3", ("l", "o"), "okeeod", "lkeeol"),
    ("3", ("s", "y"), "aros", "chedaiin"),
]


def main() -> None:
    lines = [line for line in s.text_lines() if line["hand"] in "123"]
    triples = []
    for line in lines:
        words = [tuple(word) for word in line["bucket"]]
        for place in range(1, len(words)):
            before, word = words[place - 1], words[place]
            if len(before) < 2 or len(word) < 2:
                continue
            two = words[place - 2] if place >= 2 else None
            after = words[place + 1] if place + 1 < len(words) else None
            triples.append((two, before, word, after))

    roles = {
        "none (reading A)": lambda x, two, before, word, after: True,
        "pen": lambda x, two, before, word, after: before[-2] == x,
        "start": lambda x, two, before, word, after: before[0] == x,
        "has": lambda x, two, before, word, after: x in before[:-1],
        "two": lambda x, two, before, word, after: two is not None and two[-1] == x,
        "ownend": lambda x, two, before, word, after: word[-1] == x,
        "ownhas": lambda x, two, before, word, after: x in word,
        "next": lambda x, two, before, word, after: after is not None and after[0] == x,
    }
    for name, role in roles.items():
        fits = judged = 0
        shown = []
        for ring, marks, _, after_word in GROUPS:
            x = s.glyphs(marks[0])[-1]
            y = s.glyphs(marks[-1])[-1]
            word = s.glyphs(after_word)
            start, first = s.shape(word)
            found = Counter()
            for two, before, text_word, after in triples:
                if before[-1] != y:
                    continue
                text_start, text_first = s.shape(text_word)
                if text_first != first:
                    continue
                if role(x, two, before, text_word, after):
                    found[text_start] += 1
            total = sum(found.values())
            if total < s.FLOOR:
                shown.append(f"[{' '.join(marks)}]{after_word} -- ({total})")
                continue
            judged += 1
            ok = found.most_common(1)[0][0] == start
            fits += ok
            shown.append(f"[{' '.join(marks)}]{after_word} {'ANO' if ok else 'ne'} {found[start] / total:.0%} of {total}")
        print(f"\n{name}: fits {fits} of {judged}")
        print("   " + "  |  ".join(shown))


if __name__ == "__main__":
    main()
