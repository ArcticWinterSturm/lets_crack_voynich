"""
A word that wears the end it follows: is a word repeated at once (W W inside a line) a fixed point of the seam, a
word whose own last glyph gives back its own start?

For every word type of the text (bucket form, merged, hands 1, 2, 3): fixed = its start is the commonest start of
the text after its own last glyph and before the first glyph of its rest. Then: the share of fixed words among all
word tokens that follow a word, and among tokens that repeat the word before them. The same for the wheel's words.

Run: python3 fixed_points.py
"""

from __future__ import annotations

from collections import Counter

import seamlib as s


def main() -> None:
    lines = s.text_lines()
    for hands in ("123", "1", "2", "3"):
        starts = s.starts_table(lines, hands)
        tokens = repeated = fixed_tokens = fixed_repeated = 0
        repeats = Counter()
        for before, word, _, _ in s.seam_pairs(lines, hands):
            ok = s.fits(starts, word[-1], word)[0]
            if ok is None:
                continue
            tokens += 1
            fixed_tokens += ok
            if before == word:
                repeated += 1
                fixed_repeated += ok
                repeats["".join(word), bool(ok)] += 1
        print(f"hands {hands}: words that give back their own start: {fixed_tokens} of {tokens} tokens ({fixed_tokens / tokens:.0%}); among words repeated at once: {fixed_repeated} of {repeated} ({fixed_repeated / repeated:.0%})")
        if hands == "123":
            print("   the commonest repeated words:", [(word, "fixed" if ok else "not", times) for (word, ok), times in repeats.most_common(14)])
    starts = s.starts_table(lines, "123")
    print("\nwords of the wheel: does the word give back its own start (paragraph table)?")
    wheel = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal shkeal dydas sher saiin daiin ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar aiin otal daro ar dar teodar otodal sheky oteeody"
    out = []
    for text in wheel.split():
        word = s.glyphs(text)
        ok, share, best, total = s.fits(starts, word[-1], word)
        out.append(f"{text} {'ANO' if ok else '--' if ok is None else 'ne'}")
    print("   " + "  ".join(out))


if __name__ == "__main__":
    main()
