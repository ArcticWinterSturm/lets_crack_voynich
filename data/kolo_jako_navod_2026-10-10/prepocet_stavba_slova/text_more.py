"""
Second count, part two: the variants that could explain where my first counts differ from the report
'stavba_slova', and the ledger extended to other places of the book.

Text as in text_counts.py (label_pages.read(), raw EVA, f57v and f66r left out unless said). Hand 4 is also
counted on its circles and rays alone (loci C and R).

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> <pack.json>
"""

from __future__ import annotations

import re
import sys
import json
import random
import label_pages
from pathlib import Path
from slot_rings import cut
from collections import Counter
from collections import defaultdict

TALL = ("k", "t", "p", "f")
LEFT_OUT = ("f57v", "f66r")
SEED = 20261011
SHUFFLES = 500
WHEEL_WORDS = "saly soeos okees soefchees sos okey defo rkedam ofol sar ddal yty daiir otey dshdy dkals oty pchchy opaiin dal karody okeey daram qokar okal okal shkeal dydas sher saiin daiin otey ofchey shes okeeod lkeeol dkedar aros chedaiin eeety deeodal tchor kedar dal daiin aiin otal daro aiin dar teodar otodal sheky oteeody"
CENTRE = "otodaram oparairdly olkeedal otardaly arkaldy aralarar okeely ocfhor okear"

Word = tuple[str, ...]


def main() -> None:
    pages = label_pages.read()
    pack = json.loads(Path(sys.argv[1]).read_text())
    said_hand_4(pages)
    said_closing_without_single(pages)
    said_tails_of_places(pages)
    said_tall_with_bare_tail(pages)
    said_line_edges(pages)
    said_where(pages)
    said_led_before_tall(pages)
    said_bodies_under_fronts(pages)
    said_wheel_in_pattern()
    said_blocks(pack)
    said_circles(pages)
    said_columns(pages, pack)
    said_lines_for_hand(pages)


def words_of(pages: dict, hands: str, kinds: str, left_out: tuple[str, ...] = LEFT_OUT) -> list[list[Word]]:
    return [line.words for page in pages.values() if page.hand in hands and page.name not in left_out for line in page.lines if line.words and line.kind[0] in kinds]


def said_hand_4(pages: dict) -> None:
    print("## hand 4 by kind of locus")
    for kinds in ("CR", "C", "R", "L", "P", "CRP", "CRLP"):
        rows = words_of(pages, "4", kinds)
        words = [w for row in rows for w in row]
        tall = [w for w in words if set(w) & set(TALL)]
        before = Counter("".join(w[: next(n for n, g in enumerate(w) if g in TALL)]) or "nothing" for w in tall)
        both = sum(1 for w in words if "e" in w and "a" in w)
        with_e = sum(1 for w in words if "e" in w)
        with_a = sum(1 for w in words if "a" in w)
        print(f"  loci {kinds:<4}: {len(rows)} lines, {len(words)} words; with a tall sign {len(tall)}: o {before['o']} ({before['o'] / max(len(tall), 1):.1%}) y {before['y']} nothing {before['nothing']} qo {before['qo']} l {before['l']} d {before['d']} r {before['r']}; both e and a {both / len(words):.1%}, dealt apart {with_e * with_a / len(words) ** 2:.1%}")
        fitted = [w for w in words if cut(w)]
        shares = []
        for count in (0, 1, 2):
            here = [w for w in fitted if w.count("e") == count]
            a_tails = sum(1 for w in here if w[-2:] in (("a", "r"), ("a", "l")) or w[-3:] in (("a", "ii", "n"), ("a", "i", "n")))
            no_ain = sum(1 for w in here if w[-2:] in (("a", "r"), ("a", "l")) or w[-3:] == ("a", "ii", "n"))
            shares.append(f"{count} e: {a_tails} of {len(here)} = {a_tails / max(len(here), 1):.1%} (without ain {no_ain / max(len(here), 1):.1%})")
        print("      one setting, a-tails: " + "; ".join(shares))
        one_e = Counter(after_e(w) for w in fitted if w.count("e") == 1)
        total = sum(one_e.values())
        print("      one e, what stands behind the e: " + " ".join(f"{t or 'nothing'} {n / total:.1%}" for t, n in one_e.most_common(9)))
        joints = Counter(joint(w) for w in words if joint(w) is not None)
        total = sum(joints.values())
        print(f"      between the run of e and the a ({total}): " + " ".join(f"{k or 'nothing'} {n} ({n / total:.0%})" for k, n in joints.most_common(4)))
        long = [row for row in rows if len(row) >= 6]
        if long:
            a = " ".join(f"{sum('a' in row[-back] for row in long) / len(long):.0%}" for back in range(6, 0, -1))
            e = " ".join(f"{sum('e' in row[-back] for row in long) / len(long):.0%}" for back in range(6, 0, -1))
            print(f"      lines of 6+ words ({len(long)}), from the sixth-last to the last: a {a}; e {e}")
        standing = Counter(g for w in words for g in w)
        closing = Counter(w[-1] for w in words)
        fp = (closing["f"] + closing["p"]) / max(standing["f"] + standing["p"], 1)
        print("      closes a word: " + " ".join(f"{s} {closing[s] / max(standing[s], 1):.0%}" for s in "oldrkmty") + f" f,p {fp:.0%}")


def after_e(word: Word) -> str:
    last = max(n for n, g in enumerate(word) if g == "e")
    return "".join(word[last + 1 :])


def joint(word: Word) -> str | None:
    for n, g in enumerate(word):
        if g == "a" and "e" in word[:n]:
            last_e = max(k for k in range(n) if word[k] == "e")
            return "".join(word[last_e + 1 : n])

    return None


def said_closing_without_single(pages: dict) -> None:
    print("\n## T4 again: share of standings that close a word, words of one glyph left out / every standing of the sign in a word of two glyphs and more")
    for name, hands, kinds in (("1", "1", "P"), ("2+3", "23", "P"), ("4 C+R", "4", "CR"), ("4 all", "4", "CRLP")):
        words = [w for row in words_of(pages, hands, kinds) for w in row]
        long = [w for w in words if len(w) > 1]
        shown = []
        for sign in ("o", "l", "d", "r", "k", "m", "t", "y"):
            every = sum(w.count(sign) for w in words)
            closing_every = sum(1 for w in words if w[-1] == sign)
            in_long = sum(w.count(sign) for w in long)
            closing_long = sum(1 for w in long if w[-1] == sign)
            shown.append(f"{sign} {closing_every / max(every, 1):.1%} / {closing_long / max(in_long, 1):.1%}")
        fp = [sum(w.count(s) for w in long for s in "fp"), sum(1 for w in long if w[-1] in "fp")]
        print(f"  hand {name:<6}: " + "; ".join(shown) + f"; f,p {fp[1] / max(fp[0], 1):.1%}")
    d_joint = Counter()
    for w in (w for row in words_of(pages, "1", "P") for w in row):
        if joint(w) is not None:
            d_joint[joint(w)] += 1
    print(f"  hand 1, joints: d {d_joint['d']} of {sum(d_joint.values())}; nothing {d_joint['']}; od {d_joint['od']}")


def said_tails_of_places(pages: dict) -> None:
    print("\n## the tail of hand 1 read off the ten places (a/o, i, d, closing, y), words of one setting")
    words = [w for row in words_of(pages, "1", "P") for w in row]
    fitted = [found for w in words if (found := cut(w))]
    tails = Counter("".join(x for x in found[5:] if x != "-") or "-" for found in fitted)
    print("  of the words of one setting: " + " ".join(f"{t} {n / len(fitted):.1%}" for t, n in tails.most_common(12)))
    print("  of all words: " + " ".join(f"{t} {n / len(words):.1%}" for t, n in tails.most_common(6)))
    with_tail = sum(n for t, n in tails.items() if t != "-")
    print("  of the words of one setting that have a tail: " + " ".join(f"{t} {n / with_tail:.1%}" for t, n in tails.most_common(7) if t != "-"))


def said_tall_with_bare_tail(pages: dict) -> None:
    print("\n## tall sign and then nothing but one closing sign to the end of the word, of 1000 words")
    for name, hands, kinds in (("1", "1", "P"), ("2+3", "23", "P"), ("4 C+R", "4", "CR"), ("1 2 3 together", "123", "P")):
        words = [w for row in words_of(pages, hands, kinds) for w in row]
        shown = []
        for tall in TALL:
            for sign in ("l", "y", "s", "r"):
                ending = sum(1 for w in words if len(w) > 1 and w[-2] == tall and w[-1] == sign)
                holding = sum(1 for w in words if tall in w)
                shown.append(f"{tall}+{sign} {ending / len(words) * 1000:.1f} ({ending}; {ending / max(holding, 1) * 1000:.0f} of 1000 words with {tall})")
        print(f"  hand {name}: {len(words)} words: " + "; ".join(shown))
    words = [w for row in words_of(pages, "12345", "P") for w in row]
    for tall in TALL:
        behind = Counter(w[n + 1] for w in words for n, g in enumerate(w[:-1]) if g == tall)
        total = sum(behind.values())
        print(f"  right behind {tall} (every standing not at the end, {total}): " + " ".join(f"{g} {n / total * 1000:.0f}" for g, n in behind.most_common(8)) + f"; l {behind['l'] / total * 1000:.1f} y {behind['y'] / total * 1000:.1f}")


def said_line_edges(pages: dict) -> None:
    print("\n## a line that opens with one sign and closes with the sign of the next place of the row")
    rng = random.Random(SEED)
    for name, hands in (("1", "1"), ("2+3", "23"), ("1 2 3 4 5", "12345")):
        rows = [row for row in words_of(pages, hands, "P") if len(row) > 1]
        firsts = [row[0][0] for row in rows]
        lasts = [row[-1][-1] for row in rows]
        shown = []
        for a, b in (("o", "l"), ("d", "r"), ("k", "m"), ("l", "d")):
            seen = sum(1 for x, y in zip(firsts, lasts) if x == a and y == b)
            dealt = 0
            for _ in range(SHUFFLES):
                mixed = rng.sample(lasts, len(lasts))
                dealt += sum(1 for x, y in zip(firsts, mixed) if x == a and y == b)
            shown.append(f"opens {a} closes {b}: {seen} against {dealt / SHUFFLES:.1f}")
        print(f"  hand {name} ({len(rows)} lines): " + "; ".join(shown))


def said_where(pages: dict) -> None:
    print("\n## where the forms stand")
    wanted = ("lkeol", "lkeeol", "lteol", "dkedam", "lkedar", "ykedar", "okeeod", "oteeod", "rkedam", "dkedar", "dkar", "dkal", "rkal", "rkar", "shofol", "olkeeol", "ychedaiin")
    for page in pages.values():
        for line in page.lines:
            for n, w in enumerate(line.words):
                if "".join(w) in wanted:
                    said = " ".join("".join(x) for x in line.words[max(0, n - 2) : n + 3])
                    print(f"  {''.join(w):<10} {line.locus:<10} {line.kind:<3} hand {page.hand}: {said}")


def said_led_before_tall(pages: dict) -> None:
    print("\n## the words led by d, r, l before a tall sign: what stands before them (inside a line, P, every hand; f57v and f66r left out)")
    for lead in ("d", "r", "l"):
        found = []
        for page in pages.values():
            if page.name in LEFT_OUT:
                continue

            for line in page.lines:
                if not line.kind.startswith("P"):
                    continue

                for n, w in enumerate(line.words):
                    if len(w) > 1 and w[0] == lead and w[1] in TALL:
                        found.append((page.hand, line.locus, "".join(line.words[n - 1]) if n else "|", "".join(w), "".join(line.words[n + 1]) if n + 1 < len(line.words) else "|"))
        ends = Counter(before[-1] if before != "|" else "line start" for _, _, before, _, _ in found)
        print(f"  {lead} + tall: {len(found)} words; the word before ends in: " + " ".join(f"{k} {n}" for k, n in ends.most_common(8)))
        if lead != "l":
            for hand, locus, before, word, after in found:
                print(f"      {locus:<10} hand {hand}: {before} {word} {after}")
        nexts = Counter((after[0] if after != "|" else "line end") for _, _, _, _, after in found)
        print("      the word behind begins with: " + " ".join(f"{k} {n}" for k, n in nexts.most_common(8)))
        pairs = sum(1 for _, _, _, _, after in found if len(after) > 1 and after[0] in "ldr" and after[1] in "ktpf")
        print(f"      behind it stands another word led by l, d or r before a tall sign: {pairs}")


def said_bodies_under_fronts(pages: dict) -> None:
    print("\n## one body under the four signs o l d r, in the book (every locus, f57v left out): standings of front + body")
    book = Counter("".join(w) for page in pages.values() if page.name != "f57v" for line in page.lines for w in line.words)
    bodies = ("keeod", "keeol", "kedar", "kedam", "keod", "keol", "kar", "kal", "kol", "kor", "kam", "keey", "key", "kaiin", "tal", "tar", "tol", "tor", "chol", "chor", "dal", "dar", "aiin", "al", "ar", "ol", "or", "am")
    full = 0
    for body in bodies:
        counts = {front: book[front + body] for front in ("", "o", "l", "d", "r", "qo", "y", "s")}
        full += all(counts[f] for f in "oldr")
        print(f"  {body:<6} " + " ".join(f"{front or '-'}:{n}" for front, n in counts.items()))
    print(f"  bodies of the list written under all four of o l d r: {full} of {len(bodies)}")
    tall_bodies = Counter()
    fronts = defaultdict(set)
    for word, n in book.items():
        g = tuple(label_pages.GLYPHS.findall(word))
        if len(g) > 2 and g[0] in "oldr" and g[1] in TALL:
            fronts["".join(g[1:])].add(g[0])
            tall_bodies["".join(g[1:])] += n
    by_count = Counter(len(v) for v in fronts.values())
    print(f"  bodies that begin with a tall sign and stand behind o, l, d or r: {len(fronts)}; under one of the four {by_count[1]}, two {by_count[2]}, three {by_count[3]}, four {by_count[4]}")
    print("  under three or four:", " ".join(f"{b}({''.join(sorted(v))})" for b, v in fronts.items() if len(v) >= 3))


def said_wheel_in_pattern() -> None:
    print("\n## the words of the wheel as words of one setting (slot_rings.PATTERN)")
    for name, said in (("rings 1, 3, 4", WHEEL_WORDS), ("centre", CENTRE)):
        words = said.split()
        outside = [w for w in words if not cut(tuple(label_pages.GLYPHS.findall(w)))]
        print(f"  {name}: {len(words)} words, outside the pattern {len(outside)} ({' '.join(outside)})")


def said_blocks(pack: dict) -> None:
    print("\n## f66r block by block: words with e and with a in the first and in the last line of a block")
    for name in ("leaf_project", "leaf_remotefox"):
        fits_e, fits_a, counted = 0, 0, 0
        for block in pack[name]:
            lines = []
            for line in block["lines"]:
                words = line["words"] if "words" in line else [w for column in line["columns"] for w in column]
                glyphs = [tuple(label_pages.GLYPHS.findall(w)) for w in words]
                if glyphs:
                    lines.append((line["sign"], sum("e" in g for g in glyphs) / len(glyphs), sum("a" in g for g in glyphs) / len(glyphs), len(glyphs)))
            said = "; ".join(f"{sign}: e {e:.0%} a {a:.0%} ({n})" for sign, e, a, n in lines)
            print(f"  {name[5:]:<10} {block['column_word']:<7} {said}")
            if len(lines) > 1:
                counted += 1
                fits_e += lines[0][1] > lines[-1][1]
                fits_a += lines[0][2] < lines[-1][2]
        print(f"  {name[5:]}: blocks of two lines and more {counted}; e falls from the first line to the last in {fits_e}, a rises in {fits_a}")


def said_circles(pages: dict) -> None:
    print("\n## pages with four figures round a centre and text in a circle: words with e and with a by quarter of the text")
    for name in ("f85r2", "f86v4", "f67v1", "f68v3", "f57v"):
        if name not in pages:
            continue

        for line in pages[name].lines:
            if line.kind[0] in "CR" and len(line.words) >= 8:
                quarter = len(line.words) / 4
                cells = []
                for q in range(4):
                    here = line.words[round(q * quarter) : round((q + 1) * quarter)]
                    cells.append(f"e {sum('e' in w for w in here)}/{len(here)} a {sum('a' in w for w in here)}/{len(here)}")
                print(f"  {line.locus:<10} {line.kind:<3} {len(line.words)} words: " + " | ".join(cells))
    for name in ("f85r2",):
        for line in pages[name].lines:
            print(f"      {line.locus:<10} {line.kind:<3} {' '.join(''.join(w) for w in line.words)}")


def said_columns(pages: dict, pack: dict) -> None:
    print("\n## the sign columns against the places of the row")
    raw = Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines()
    column = [line for line in raw if line.startswith("<f49v.") and ",@L" in line or line.startswith("<f49v.") and "L0" in line]
    print("  f49v, loci of the column as transliterated:", " | ".join(re.sub(r"<[^>]*>\s*", "", line).strip() for line in column))
    f49v = "f o r y e ? k s p o ? y e ? ? p o ? y e ? d y e k y".split()
    f66r = "y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d".split()
    place = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "y": 15}
    for name, signs in (("f49v", f49v), ("f66r", f66r)):
        on_row = [s for s in signs if s in place]
        odd = [s for s in on_row if place[s] % 2]
        even = [s for s in on_row if not place[s] % 2]
        opening = [n for n, s in enumerate(signs) if s in ("o", "d", "k", "f", "p", "t")]
        steps = [b - a for a, b in zip(opening, opening[1:])]
        print(f"  {name}: {len(signs)} signs; plain signs of the row {len(on_row)}: on odd places {len(odd)} ({Counter(odd).most_common()}), on even {len(even)} ({Counter(even).most_common()}); not on the row: {Counter(s for s in signs if s not in place).most_common()}")
        print(f"      steps between the signs o d k f p t: {steps}; two or more others between in {sum(s >= 3 for s in steps)} of {len(steps)}")
    for name in ("leaf_project", "leaf_remotefox"):
        said = []
        for block in pack[name]:
            signs = [line["sign"] for line in block["lines"]]
            said.append(f"{block['column_word']}[{' '.join(signs)}]{'*' if 'ol' in block['column_word'] else ''}")
        print(f"  {name[5:]}: " + " ".join(said))


def said_lines_for_hand(pages: dict) -> None:
    print("\n## lines to run the procedures on by hand")
    for name, numbers in (("f2r", (1, 2, 3)), ("f20r", (7,)), ("f7v", (6,)), ("f86v5", (7,)), ("f66r", (80, 81)), ("f103r", (1, 2))):
        for line in pages[name].lines:
            if int(line.locus.split(".")[1]) in numbers:
                print(f"  {line.locus:<10} {line.kind:<3} hand {pages[name].hand}: {' '.join(''.join(w) for w in line.words)}")


if __name__ == "__main__":
    main()
