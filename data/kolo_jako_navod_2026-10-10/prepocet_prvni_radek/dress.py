"""
Second count of tables A, B, D, E and of the numbers of the 'regularity' of the report prvni_radek.
Text of paragraphs, raw EVA, all hands. Two definitions of a paragraph: 'corpus' (corpus.paragraph_tokens,
750) and 'opens' (only paragraphs whose first token carries the paragraph mark of the transliteration; the
lines of the others are left out).
"""

from __future__ import annotations

import sys
import corpus
from base import TALL
from base import BENCH
from base import glyphs
from base import BENCHED
from collections import Counter


def text(definition: str) -> list[list[list]]:
    found = corpus.paragraph_tokens()
    if definition == "opens":
        found = [p for p in found if p[0][0].opens]
    return found


def share(part: int, whole: int) -> str:
    return f"{part} of {whole} = {part / whole:.3f}" if whole else f"{part} of 0"


def tall_counts(words: list[tuple[str, ...]]) -> Counter:
    return Counter(g for w in words for g in w if g in TALL)


def row_a(name: str, words: list[tuple[str, ...]]) -> None:
    tall = tall_counts(words)
    pf, kt = tall["p"] + tall["f"], tall["k"] + tall["t"]
    bench = Counter(w[0] for w in words if w and w[0] in BENCH)
    print(f"  {name}: words {len(words)}; p+f among plain tall {share(pf, pf + kt)}; t among k+t {share(tall['t'], kt)}; p among p+f {share(tall['p'], pf)}; sh among ch/sh-initial {share(bench['sh'], bench['sh'] + bench['ch'])}")


def behind(words: list[tuple[str, ...]]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = {}
    for w in words:
        for i, g in enumerate(w[:-1]):
            if g in TALL:
                cell = out.setdefault(w[i + 1], [0, 0])
                cell[1] += 1
                cell[0] += g in "pf"
    return out


def main() -> None:
    for definition in ("corpus", "opens"):
        found = text(definition)
        lines = [(line, number == 0, number, len(p)) for p in found for number, line in enumerate(p)]
        print(f"=== definition {definition}: paragraphs {len(found)}, lines {len(lines)}, words {sum(len(l) for l, *_ in lines)}")
        first_word_par = [glyphs(l[0].written) for l, first, *_ in lines if first]
        rest_first = [glyphs(t.written) for l, first, *_ in lines if first for t in l[1:]]
        first_word_other = [glyphs(l[0].written) for l, first, *_ in lines if not first]
        rest_other = [glyphs(t.written) for l, first, *_ in lines if not first for t in l[1:]]
        opening = Counter(w[0] if w else "" for w in first_word_par)
        print("  R1 paragraphs open with:", {g: opening[g] for g in ("p", "t", "k", "f")}, "tall together", sum(opening[g] for g in TALL), "others", [(g, n) for g, n in opening.most_common() if g not in TALL][:12])
        letters = Counter(l[0].letter for l, first, *_ in lines if first)
        print("  R2 corpus layer 'letters' on the first word of a paragraph:", letters.most_common())
        print("  A:")
        row_a("first word of a paragraph", first_word_par)
        row_a("rest of the first line", rest_first)
        row_a("first word of another line", first_word_other)
        row_a("rest of other lines", rest_other)
        print("  B (first word of every line left out): p+f of plain tall signs by the glyph behind")
        one, other = behind(rest_first), behind(rest_other)
        for g in ("ch", "sh", "o", "y", "a", "e", "d", "l", "r", "s", "ee", "eee"):
            a, b = one.get(g, [0, 0]), other.get(g, [0, 0])
            print(f"    behind {g:3}: first lines {share(*a)}   other lines {share(*b)}")
        last_one = sum(1 for w in rest_first if w and w[-1] in TALL), sum(1 for w in rest_first if w and w[-1] in "pf")
        print("    tall sign as the last glyph: first lines", last_one)
        b_one, b_other = Counter(g for w in rest_first for g in w if g in BENCHED), Counter(g for w in rest_other for g in w if g in BENCHED)
        print(f"    benched: cph+cfh of benched tall: first lines {share(b_one['cph'] + b_one['cfh'], sum(b_one.values()))}; other lines {share(b_other['cph'] + b_other['cfh'], sum(b_other.values()))}")
        b_all_one = Counter(g for l, first, *_ in lines if first for t in l for g in glyphs(t.written) if g in BENCHED)
        b_all_other = Counter(g for l, first, *_ in lines if not first for t in l for g in glyphs(t.written) if g in BENCHED)
        print(f"    benched with the first words: first lines {share(b_all_one['cph'] + b_all_one['cfh'], sum(b_all_one.values()))}; other lines {share(b_all_other['cph'] + b_all_other['cfh'], sum(b_all_other.values()))}")
        print("  R4 second lines: sh among ch/sh-initial words (first word left out / all words)")
        second = [glyphs(t.written) for l, first, number, _ in lines if number == 1 for t in l[1:]]
        second_all = [glyphs(t.written) for l, first, number, _ in lines if number == 1 for t in l]
        for name, words in (("line 2 without its first word", second), ("line 2 whole", second_all), ("line 1 without first word", rest_first), ("line 1 whole", first_word_par + rest_first)):
            bench = Counter(w[0] for w in words if w and w[0] in BENCH)
            print(f"    {name}: {share(bench['sh'], bench['sh'] + bench['ch'])}")
        print("  D p+f per word, first word left out (plain glyphs; in brackets words holding p or f; then with benched cph cfh)")
        by_line: dict[str, list[tuple[str, ...]]] = {}
        for l, first, number, length in lines:
            words = [glyphs(t.written) for t in l[1:]]
            by_line.setdefault(f"line {number + 1}" if number < 4 else "line 5+", []).extend(words)
            if number == length - 1 and number > 0:
                by_line.setdefault("last line (not the first)", []).extend(words)
            if number == length - 1:
                by_line.setdefault("last line (any)", []).extend(words)
        for name, words in by_line.items():
            plain = sum(g in "pf" for w in words for g in w)
            holding = sum(any(g in "pf" for g in w) for w in words)
            benched = sum(g in ("cph", "cfh") for w in words for g in w)
            print(f"    {name}: {plain / len(words):.3f} ({holding / len(words):.3f}); with benched {(plain + benched) / len(words):.3f}; words {len(words)}")
        print("  D along the first line by place of the word: p+f plain glyphs per word")
        for place in range(14):
            words = [glyphs(l[place].written) for l, first, *_ in lines if first and len(l) > place]
            if words:
                print(f"    word {place + 1}: {sum(g in 'pf' for w in words for g in w) / len(words):.3f} (words {len(words)})")
        print("  E share of f among p+f")
        for name, words in (("opening word", first_word_par), ("rest of first line", rest_first)):
            tall = tall_counts(words)
            print(f"    {name}: {share(tall['f'], tall['f'] + tall['p'])}")
        for hand in "12345":
            words = [glyphs(t.written) for l, first, *_ in lines if first and l[0].hand == hand for t in l[1:]]
            whole = [glyphs(t.written) for l, first, *_ in lines if first and l[0].hand == hand for t in l]
            everywhere = [glyphs(t.written) for l, first, *_ in lines if l[0].hand == hand for t in l]
            a, b, c = tall_counts(words), tall_counts(whole), tall_counts(everywhere)
            print(f"    hand {hand}: rest of first lines {share(a['f'], a['f'] + a['p'])}; first lines whole {share(b['f'], b['f'] + b['p'])}; all text {share(c['f'], c['f'] + c['p'])}")
        print("  hands: paragraphs opening with a tall sign")
        for hand in "12345-":
            opened = [glyphs(l[0].written) for l, first, *_ in lines if first and l[0].hand == hand]
            print(f"    hand {hand}: {share(sum(1 for w in opened if w and w[0] in TALL), len(opened))}")


if __name__ == "__main__":
    main()
