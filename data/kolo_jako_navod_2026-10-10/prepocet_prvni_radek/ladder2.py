"""
Second count of table C of the report prvni_radek (the 'ladder'): the first glyph of a unit by the kind of
unit. Units: a word inside a line of a paragraph, a label (locus of kind L), a ring of text (locus of kind
C), a line of a paragraph that is not its first, a paragraph. Raw EVA, corpus.tokens(), nothing merged.
Variants are printed side by side: with and without units whose first word is unreadable, with and without
f57v, and the first word of the unit against every word of it.
"""

from __future__ import annotations

import corpus
from base import glyphs
from collections import Counter

GROUPS = (("o", ("o",)), ("d,y", ("d", "y")), ("k,t", ("k", "t")), ("p,f", ("p", "f")), ("s", ("s",)), ("q", ("q",)), ("ch,sh", ("ch", "sh")), ("l,r", ("l", "r")), ("a", ("a",)))


def shares(name: str, firsts: list[str]) -> None:
    counts = Counter(firsts)
    said = "  ".join(f"{label} {sum(counts[g] for g in group)} = {sum(counts[g] for g in group) / len(firsts):.3f}" for label, group in GROUPS)
    print(f"  {name}: n {len(firsts)}: {said}")


def first_glyph(word: str) -> str:
    found = glyphs(word)
    return found[0] if found else "?"


def units(kind: str, without: tuple[str, ...] = ()) -> list[list]:
    out: dict[tuple[str, str], list] = {}
    for token in corpus.tokens():
        if token.kind == kind and token.page not in without:
            out.setdefault((token.page, token.locus), []).append(token)
    return list(out.values())


def main() -> None:
    found = [p for p in corpus.paragraph_tokens() if p[0][0].opens]
    lines = [(line, number == 0) for p in found for number, line in enumerate(p)]
    print("paragraph text (paragraphs with the mark of the transliteration):")
    shares("word inside a line", [first_glyph(t.written) for l, _ in lines for t in l[1:]])
    shares("line of a paragraph (first word of a line that is not the first)", [first_glyph(l[0].written) for l, first in lines if not first])
    shares("paragraph (first word)", [first_glyph(l[0].written) for l, first in lines if first])
    every = corpus.paragraph_tokens()
    shares("paragraph, corpus definition (750)", [first_glyph(p[0][0].written) for p in every])
    shares("line, corpus definition", [first_glyph(l[0].written) for p in every for l in p[1:]])
    for kind, name in (("L", "label"), ("C", "ring of text"), ("R", "ray")):
        print(f"{name}:")
        for without in ((), ("f57v",)):
            found_units = units(kind, without)
            shares(f"first word of each locus, without {without or 'nothing'}", [first_glyph(u[0].written) for u in found_units])
            readable = [u for u in found_units if u[0].noise != "unreadable"]
            shares(f"  the same, first word readable", [first_glyph(u[0].written) for u in readable])
            clean = [u for u in found_units if u[0].noise == "-"]
            shares(f"  the same, first word neither unreadable nor rare", [first_glyph(u[0].written) for u in clean])
            shares(f"every word of the loci, without {without or 'nothing'}", [first_glyph(t.written) for u in found_units for t in u])
    print("rings of text: every locus of kind C with its page, length and first word")
    for unit in units("C"):
        print(f"  {unit[0].page}.{unit[0].locus} mark {unit[0].mark} hand {unit[0].hand} words {len(unit)}: {unit[0].written} {unit[1].written if len(unit) > 1 else ''} ... noise {unit[0].noise}")
    print("behind the paragraph sign (second glyph of the first word of a paragraph), by the sign:")
    for sign in "ptkf":
        second = Counter((glyphs(l[0].written) + ("",))[1] for l, first in lines if first and first_glyph(l[0].written) == sign)
        whole = sum(second.values())
        print(f"  {sign} ({whole}): " + ", ".join(f"{g or '-'} {n} = {n / whole:.2f}" for g, n in second.most_common(8)))
    print("leaks of the rungs:")
    opening_lines = Counter(first_glyph(l[0].written) for l, first in lines if not first)
    opening_pars = Counter(first_glyph(l[0].written) for l, first in lines if first)
    print("  first glyph of ordinary lines:", opening_lines.most_common(16))
    print("  first glyph of paragraphs:", opening_pars.most_common(16))
    letters = Counter(l[0].letter for l, first in lines if not first)
    print("  corpus layer 'letters' on ordinary lines:", letters.most_common())
    letters_all = Counter(t.letter for t in corpus.tokens() if t.letter != "-")
    print("  corpus layer 'letters' on all tokens:", letters_all.most_common())
    print("share of a glyph that is the last glyph of its word (all words of the paragraph text; then all tokens of the book):")
    for scope, words in (("paragraph text", [glyphs(t.written) for l, _ in lines for t in l]), ("whole book", [glyphs(t.written) for t in corpus.tokens()])):
        total, final, initial = Counter(g for w in words for g in w), Counter(w[-1] for w in words if w), Counter(w[0] for w in words if w)
        print(f"  {scope}: " + ", ".join(f"{g}: final {final[g]} of {total[g]} = {final[g] / total[g]:.2f}, initial {initial[g] / total[g]:.2f}" for g in ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y", "s")))


if __name__ == "__main__":
    main()
