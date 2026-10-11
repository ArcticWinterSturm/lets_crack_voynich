"""
Second count of the tables the report 'stavba_slova' reads off the text.

The text is the transliteration as written (label_pages.read(), raw EVA, glyphs by lines.GLYPHS), f57v and
f66r left out unless a line says otherwise. Hand groups: 1, 2+3, 4, 5. "P" is the text of paragraphs, "all"
every locus (labels, circles, rays too). Nothing is merged. A tall sign is k t p f; with "benched" also ckh
cth cph cfh. A word of one setting is a word of slot_rings.PATTERN.

Shuffles: the words of every line in a new order (kept: the words of the line), SHUFFLES times.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import random
import word_parts
import label_pages
from slot_rings import cut
from collections import Counter
from collections import defaultdict
from corpus import tokens

TALL = ("k", "t", "p", "f")
BENCHED = ("ckh", "cth", "cph", "cfh")
GROUPS = {"1": "1", "2+3": "23", "4": "4", "5": "5"}
LEFT_OUT = ("f57v", "f66r")
A_TAILS = (("a", "ii", "n"), ("a", "r"), ("a", "l"), ("a", "i", "n"))
ROW_SIGNS = ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y")
STRETCH = 48
SHUFFLES = 200
SEED = 20261011
WHEEL_A = 11 / 12 - 2 / 13
WHEEL_E = 10 / 13 - 2 / 12

Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    text = {(name, kinds): lines_of(pages, hands, kinds) for name, hands in GROUPS.items() for kinds in ("P", "all")}
    said_census(text)
    said_before_tall(text)
    said_e_against_tail(text)
    said_closing(text)
    said_letters()
    said_along_the_line(text, pages)
    said_stretches(text, pages)
    said_frames(pages)
    said_steps(text)
    said_tails(text)
    said_tall_and_closing(text)
    said_places(text)
    said_joined_with_marks(pages)
    said_leaves(pages)


def lines_of(pages: dict, hands: str, kinds: str, left_out: tuple[str, ...] = LEFT_OUT) -> list[Line]:
    found = []
    for page in pages.values():
        if page.hand not in hands or page.name in left_out:
            continue

        for line in page.lines:
            if (kinds == "all" or line.kind.startswith("P")) and line.words:
                found.append(Line(page.name, line.locus, line.kind, line.words))
    return found


def said_census(text: dict) -> None:
    print("## census: words, and words with a tall sign (k t p f / also benched)")
    for (name, kinds), lines in text.items():
        words = [w for line in lines for w in line.words]
        tall = sum(1 for w in words if set(w) & set(TALL))
        benched = sum(1 for w in words if set(w) & set(TALL + BENCHED))
        loci = Counter(line.kind[0] for line in lines)
        print(f"  hand {name:<3} {kinds:<3}: {len(lines):>5} lines {dict(loci)}, {len(words):>6} words, with a tall sign {tall} / {benched}")


def said_before_tall(text: dict) -> None:
    print("\n## T2: what stands before the first tall sign of a word")
    for (name, kinds), lines in text.items():
        for tall in (TALL, TALL + BENCHED):
            before = Counter()
            for line in lines:
                for w in line.words:
                    first = next((n for n, g in enumerate(w) if g in tall), None)
                    if first is not None:
                        before["".join(w[:first]) or "nothing"] += 1
            total = sum(before.values())
            shown = " ".join(f"{k} {before[k]} ({before[k] / total:.1%})" for k in ("o", "nothing", "qo", "y", "l", "d", "r", "s"))
            print(f"  hand {name:<3} {kinds:<3} {'k t p f' if tall == TALL else 'with benched'}: {total} words: {shown}")

    print("\n  a word led by l + tall sign after a word in -o (inside a line)")
    for (name, kinds), lines in text.items():
        if kinds != "P":
            continue

        led, after_o, pairs, o_pairs = 0, 0, 0, 0
        alone = 0
        for line in lines:
            for n, w in enumerate(line.words):
                l_tall = len(w) > 1 and w[0] == "l" and w[1] in TALL
                if n == 0:
                    alone += l_tall
                    continue

                pairs += 1
                o_pairs += line.words[n - 1][-1] == "o"
                led += l_tall
                after_o += l_tall and line.words[n - 1][-1] == "o"
        usual = o_pairs / pairs
        times = after_o / led / usual if led else 0
        print(f"  hand {name:<3}: l + tall with a word before it {led} (first in the line {alone}); after -o {after_o}; words in -o before any word {usual:.1%}; {times:.1f} times")


def said_e_against_tail(text: dict) -> None:
    print("\n## T3: count of e against the tail")
    for (name, kinds), lines in text.items():
        if (kinds == "all") != (name == "4"):
            continue

        words = [w for line in lines for w in line.words]
        for only_pattern in (True, False):
            by_e = defaultdict(Counter)
            for w in words:
                if only_pattern and not cut(w):
                    continue

                by_e[min(w.count("e"), 3)][tail_of(w)] += 1
            shares = []
            for count in (0, 1, 2):
                total = sum(by_e[count].values())
                a_tails = sum(n for t, n in by_e[count].items() if t in ("aiin", "ar", "al", "ain"))
                shares.append(f"{count} e: {a_tails} of {total} = {a_tails / total:.1%}")
            print(f"  hand {name:<3} {kinds:<3} {'words of one setting' if only_pattern else 'all words'}: a-tails (aiin ar al ain) " + "; ".join(shares))
            if only_pattern:
                total = sum(by_e[1].values())
                print("      tails with one e: " + " ".join(f"{t} {n / total:.1%}" for t, n in by_e[1].most_common(9)))

        with_e = sum(1 for w in words if "e" in w)
        with_a = sum(1 for w in words if "a" in w)
        both = [w for w in words if "e" in w and "a" in w]
        print(f"      words {len(words)}; with e {with_e / len(words):.1%}, with a {with_a / len(words):.1%}; with both {len(both)} = {len(both) / len(words):.1%}; dealt apart {with_e * with_a / len(words) ** 2:.1%}")
        between = Counter(joint(w) for w in both)
        total = sum(n for k, n in between.items() if k is not None)
        print(f"      between the run of e and the a behind it ({total} words with an a behind an e): " + " ".join(f"{k or 'nothing'} {n} ({n / total:.0%})" for k, n in between.most_common(6) if k is not None))


def tail_of(word: Word) -> str:
    for tail in A_TAILS:
        if word[-len(tail) :] == tail:
            return "".join(tail)

    return "".join(word_parts.split(word)[2]) or "-"


def joint(word: Word) -> str | None:
    for n, g in enumerate(word):
        if g == "a" and "e" in word[:n]:
            last_e = max(k for k in range(n) if word[k] == "e")
            return "".join(word[last_e + 1 : n])

    return None


def said_closing(text: dict) -> None:
    print("\n## T4: share of a sign's standings that close a word")
    for (name, kinds), lines in text.items():
        if (kinds == "all") != (name == "4"):
            continue

        words = [w for line in lines for w in line.words]
        standing = Counter(g for w in words for g in w)
        closing = Counter(w[-1] for w in words)
        opening = Counter(w[0] for w in words)
        shown = []
        for sign in ("o", "l", "d", "r", "k", "m", "f", "p", "t", "y", "s"):
            shown.append(f"{sign} {closing[sign]}/{standing[sign]}={closing[sign] / max(standing[sign], 1):.0%} (opens {opening[sign] / max(standing[sign], 1):.0%})")
        both = (closing["f"] + closing["p"]) / (standing["f"] + standing["p"])
        print(f"  hand {name:<3} {kinds:<3}: " + "; ".join(shown) + f"; f and p together {both:.0%}")


def said_letters() -> None:
    print("\n## the sign glued before the first word of a line (L) or of a paragraph (P), from corpus/tokens.tsv")
    for left_out in ((), LEFT_OUT):
        seen = Counter()
        for token in tokens():
            if token.letter != "-" and token.page not in left_out:
                seen[token.letter.split(":")[1]] += 1
        print(f"  left out {left_out or 'nothing'}: " + " ".join(f"{k} {n}" for k, n in seen.most_common()) + f"; t y p d k f together {sum(seen[k] for k in 'typdkf')}")


def said_along_the_line(text: dict, pages: dict) -> None:
    print("\n## share of words with a and with e by place from the end of the line (lines of six words and more)")
    leaf = [Line("f66r", line.locus, line.kind, line.words) for line in pages["f66r"].lines if line.kind.startswith("P") and line.words]
    for label, lines in [(f"hand {name} {kinds}", lines) for (name, kinds), lines in text.items() if kinds == "P" or name == "4"] + [("f66r", leaf)]:
        for least in (6, 1):
            long = [line.words for line in lines if len(line.words) >= least]
            shown = {}
            for kind in "ae":
                shares = []
                for back in range(6, 0, -1):
                    here = [w[-back] for w in long if len(w) >= back]
                    shares.append(f"{sum(kind in x for x in here) / len(here):.0%}")
                first = [w[0] for w in long]
                inside = [x for w in long for x in w[1:]]
                shown[kind] = " ".join(shares) + f" | first word {sum(kind in x for x in first) / len(first):.0%}, the others {sum(kind in x for x in inside) / max(len(inside), 1):.0%}"
            print(f"  {label:<12} lines of {least}+ words ({len(long)}): a {shown['a']}")
            print(f"  {'':<12} {'':<24} e {shown['e']}")


def said_stretches(text: dict, pages: dict) -> None:
    print(f"\n## running text cut in four like the wheel: a rises by {WHEEL_A:.3f} and e falls by {WHEEL_E:.3f} from the first to the last quarter")
    for (name, kinds), lines in text.items():
        if kinds != "P":
            continue

        by_page = defaultdict(list)
        for line in lines:
            by_page[line.page] += line.words
        for size in (STRETCH, 32):
            stretches = [words[n : n + size] for words in by_page.values() for n in range(0, len(words) - size + 1, size)]
            print(f"  hand {name:<3} stretches of {size} words inside a page: {said_steep(stretches)}")
    circles = [line.words for line in text[("4", "all")] if line.kind.startswith("C")]
    for least in (8, 12, 20):
        print(f"  hand 4, texts in a circle of {least}+ words: {said_steep([c for c in circles if len(c) >= least])}")
    every = [line.words for page in pages.values() for line in page.lines if line.kind.startswith("C") and page.name not in LEFT_OUT]
    print(f"  every hand, texts in a circle of 12+ words: {said_steep([c for c in every if len(c) >= 12])}")
    steepest = sorted(((rise(c, 'a'), fall(c, 'e'), len(c), line.locus) for page in pages.values() for line in page.lines if line.kind.startswith("C") and len(c := line.words) >= 12 and page.name not in LEFT_OUT), reverse=True)[:6]
    print("  the circles with the steepest rise of a:", "; ".join(f"{locus} ({size} words) a {a:+.2f} e {e:+.2f}" for a, e, size, locus in steepest))


def said_steep(stretches: list[list[Word]]) -> str:
    a = sum(rise(s, "a") >= WHEEL_A - 1e-9 for s in stretches)
    e = sum(fall(s, "e") >= WHEEL_E - 1e-9 for s in stretches)
    both = sum(rise(s, "a") >= WHEEL_A - 1e-9 and fall(s, "e") >= WHEEL_E - 1e-9 for s in stretches)
    return f"as steep in a {a} of {len(stretches)}, in e {e}, in both {both}"


def rise(words: list[Word], kind: str) -> float:
    quarter = len(words) // 4
    first, last = words[:quarter], words[-quarter:]
    return sum(kind in w for w in last) / len(last) - sum(kind in w for w in first) / len(first)


def fall(words: list[Word], kind: str) -> float:
    return -rise(words, kind)


def said_frames(pages: dict) -> None:
    print("\n## the frames of the four words in the book (every locus, f57v left out)")
    words = Counter("".join(w) for page in pages.values() if page.name != "f57v" for line in page.lines for w in line.words)
    frames = {
        "o + k/t + e.. + od": r"o[kt]e+od",
        "o + k/t + e.. + ol": r"o[kt]e+ol",
        "o + anything + ol": r"o.*ol",
        "o + k/t + anything + ol": r"o[kt].*ol",
        "l + k/t + e.. + ol": r"l[kt]e+ol",
        "l + anything + ol": r"l.+ol",
        "d + k/t + e.. + dar": r"d[kt]e+dar",
        "d + k/t + anything + dar": r"d[kt].*dar",
        "r + k/t + e.. + dam": r"r[kt]e+dam",
        "r + k/t + anything + dam": r"r[kt].*dam",
        "anything + ke + dar": r".*kedar",
        "anything + ke + dam": r".*kedam",
    }
    for name, pattern in frames.items():
        found = {w: n for w, n in words.items() if re.fullmatch(pattern, w)}
        top = " ".join(f"{w} {n}" for w, n in sorted(found.items(), key=lambda item: -item[1])[:8])
        print(f"  {name:<26} {sum(found.values()):>5} standings, {len(found)} forms: {top}")


def said_steps(text: dict) -> None:
    print("\n## first glyphs of neighbouring words stepping along the row (inside a line)")
    rng = random.Random(SEED)
    for (name, kinds), lines in text.items():
        if kinds != "P":
            continue

        rows = [line.words for line in lines]
        seen = steps(rows)
        dealt = Counter()
        for _ in range(SHUFFLES):
            shuffled = [rng.sample(row, len(row)) for row in rows]
            for pair, n in steps(shuffled).items():
                dealt[pair] += n / SHUFFLES
        print(f"  hand {name:<3}: " + "; ".join(f"{a} then {b} {seen[(a, b)]} against {dealt[(a, b)]:.1f}" for a, b in (("o", "l"), ("l", "d"), ("d", "r"), ("k", "m"))))

    triples = []
    for (name, kinds), lines in text.items():
        if kinds != "P":
            continue

        for line in lines:
            for n in range(len(line.words) - 2):
                three = line.words[n : n + 3]
                if [w[0] for w in three] == ["o", "l", "d"]:
                    triples.append((name, line.locus, " ".join("".join(w) for w in three)))
    in_o = sum(1 for _, _, said in triples if said.split()[0].endswith("o"))
    print(f"  words beginning o, l, d in a row: {len(triples)} places, the first of them ends in -o in {in_o}: " + "; ".join(f"{said} ({locus}, hand {name})" for name, locus, said in triples))


def steps(rows: list[list[Word]]) -> Counter:
    return Counter((a[0], b[0]) for row in rows for a, b in zip(row, row[1:]))


def said_tails(text: dict) -> None:
    print("\n## the endings of hand 1 (word_parts), share of all words")
    words = [w for line in text[("1", "P")] for w in line.words]
    endings = Counter("".join(word_parts.split(w)[2]) or "-" for w in words)
    print("  " + " ".join(f"{e} {n / len(words):.1%}" for e, n in endings.most_common(12)))
    last_two = Counter("".join(w[-2:]) for w in words if len(w) > 1)
    print("  last two glyphs: " + " ".join(f"{e} {n / len(words):.1%}" for e, n in last_two.most_common(10)))


def said_tall_and_closing(text: dict) -> None:
    print("\n## a tall sign with a closing sign right behind it, of 1000 words that hold the tall sign (hands 1, 2+3, 4, 5 together, P)")
    words = [w for (name, kinds), lines in text.items() if kinds == "P" for line in lines for w in line.words]
    for tall in TALL:
        holding = [w for w in words if tall in w]
        behind = Counter(w[n + 1] for w in holding for n, g in enumerate(w[:-1]) if g == tall)
        ends = sum(1 for w in holding if w[-1] == tall)
        print(f"  {tall}: {len(holding)} words; " + " ".join(f"+{g} {behind[g] / len(holding) * 1000:.1f}" for g in ("l", "s", "y", "r", "m", "d", "o")) + f"; closes the word {ends / len(holding) * 1000:.1f}")
    print("  of 1000 of all words:", " ".join(f"{a}{b} {sum(1 for w in words if any(x == a and y == b for x, y in zip(w, w[1:]))) / len(words) * 1000:.1f}" for a, b in (("k", "l"), ("t", "l"), ("p", "l"), ("f", "l"), ("t", "y"), ("p", "y"), ("f", "s"), ("f", "y"), ("k", "y"))))


def said_places(text: dict) -> None:
    print("\n## T1: the ten places (slot_rings.cut) and the share of words outside the pattern")
    for (name, kinds), lines in text.items():
        if kinds != "P" and name != "4":
            continue

        words = [w for line in lines for w in line.words]
        fitted = [found for w in words if (found := cut(w))]
        print(f"  hand {name:<3} {kinds:<3}: {len(words)} words, outside the pattern {1 - len(fitted) / len(words):.1%}")
        if name != "1" or kinds != "P":
            continue

        names = ("beginning", "bench", "tall", "bench 2", "e", "a/o", "i", "d", "closing", "y")
        for place, said in enumerate(names):
            seen = Counter(found[place] for found in fitted)
            print(f"      {said:<10} " + " ".join(f"{k} {n / len(fitted):.0%}" for k, n in seen.most_common(7)))


def said_joined_with_marks(pages: dict) -> None:
    print("\n## a mark group written together with the word behind it, as a word of the book (f57v left out)")
    book = Counter("".join(w) for page in pages.values() if page.name != "f57v" for line in page.lines for w in line.words)
    groups = [("vs ar", "okees"), ("o d", "soefchees"), ("l m", "sos"), ("f o", "rkedam"), ("sh", "ofol"), ("s y", "daiir"), ("a r", "opaiin"), ("v r", "okeey"), ("d o l", "shkeal"), ("o k", "sher"), ("o d", "okeeod"), ("l o", "lkeeol"), ("yf", "aros"), ("s y", "chedaiin"), ("k", "eeety"), ("x", "deeodal"), ("vo", "tchor"), ("sh", "kedar"), ("172", "daiin"), ("v", "saly")]
    whole = [(marks, word, book[marks.replace(" ", "") + word]) for marks, word in groups]
    last = [(marks, word, book[marks.split()[-1] + word]) for marks, word in groups]
    print("  all marks + word:", " ".join(f"{m.replace(' ', '')}{w}:{n}" for m, w, n in whole if n))
    print("  last mark + word:", " ".join(f"{m.split()[-1]}{w}:{n}" for m, w, n in last if n))
    wheel_only = ["soeos", "soefchees", "defo", "rkedam", "ofol", "ddal", "dkals", "pchchy", "shkeal", "dydas", "sher", "okeeod", "dkedar", "aros", "eeety", "deeodal", "daro"]
    cut_off = [(w, "".join(label_pages.GLYPHS.findall(w)[1:]), book["".join(label_pages.GLYPHS.findall(w)[1:])]) for w in wheel_only]
    print("  the 17 words written only on the wheel, first glyph off, standings in the book:", " ".join(f"{w}>{rest}:{n}" for w, rest, n in cut_off))
    print(f"  twice or more: {sum(1 for _, _, n in cut_off if n >= 2)} of {len(cut_off)}")


def said_leaves(pages: dict) -> None:
    print("\n## f49v and f66r as the transliteration has them")
    for name in ("f49v", "f66r"):
        for line in pages[name].lines:
            print(f"  {line.locus:<9} {line.kind:<3} {' '.join(''.join(w) for w in line.words)}")


class Line:
    def __init__(self, page: str, locus: str, kind: str, words: list[Word]) -> None:
        self.page = page
        self.locus = locus
        self.kind = kind
        self.words = words


if __name__ == "__main__":
    main()
