"""
Second count of the tables from the text in the report 'sev_zbytek' (A to E) and of the numbers from the text
its hypotheses quote.

A word "with a tall sign" here: the rest of the word after its start (word_parts: qo, o, q, d, y, s or
nothing) begins with k, t, p or f; or the word begins with l or r and the tall sign stands second. What
stands before the tall sign is the start (nic, o, qo, y, d, s, q, l, r).

Text: paragraphs as written (stack "written": only words with an unreadable glyph left out), glyphs not merged,
by hands; circles and rays (loci C and R) without f57v; labels (loci L) without f57v.

Run from data/: PYTHONPATH=../scripts:<here> uv run --project .. --with quickjs --with cairosvg python <here>/text_tables.py
"""

from __future__ import annotations

import lib
import corpus
import metrics
import word_parts
from collections import Counter

FOUR = ("nic", "o", "qo", "y")
ENDS = ("y", "d", "o", "l", "n", "r", "s", "m")


def main() -> None:
    written = metrics.LAYERS["written"]
    text = {hands: corpus.paragraphs(written, hands=hands) for hands in ("1", "2", "3", "4", "5")}
    text["123"] = text["1"] + text["2"] + text["3"]
    text["1235"] = text["123"] + text["5"]

    print("===== B  what stands before a tall sign by the end of the word before (paragraphs, hands 1-3, as written)")
    rows = before_tall(text["123"])
    print(f"   {'after':16} {'nic':>5} {'o':>5} {'qo':>5} {'y':>5} | qo of o+qo | words with one of the four | every start: " )
    for key in ("y", "d", "o", "line start", "l", "n", "r", "s", "m", "paragraph start"):
        found = rows[key]
        four = sum(found[name] for name in FOUR)
        shares = " ".join(f"{found[name] / four:5.0%}" for name in FOUR)
        both = found["o"] + found["qo"]
        print(f"   {key:16} {shares} | {found['qo'] / both if both else 0:5.0%}      | {four:5} | all {sum(found.values())}: {dict(found.most_common())}")
    every = Counter()
    for found in rows.values():
        every.update(found)
    print(f"   all rows: {sum(every.values())} words; other ends: " + ", ".join(f"-{key} {sum(found.values())}" for key, found in sorted(rows.items(), key=lambda row: -sum(row[1].values())) if key not in ENDS and "start" not in key))

    print("\n===== C  by the tall sign (paragraphs, hands 1-3)")
    signs: dict[str, Counter] = {}
    after_y: dict[str, Counter] = {}
    place: dict[str, Counter] = {}
    for paragraph in text["123"]:
        for line in paragraph:
            for at, word in enumerate(line):
                found = tall_form(word)
                if found is None:
                    continue

                signs.setdefault(found[1], Counter())[found[0]] += 1
                if at and line[at - 1][-1] == "y":
                    after_y.setdefault(found[1], Counter())[found[0]] += 1
                for name in (("second",) if at == 1 else ()) + (("tenth and on",) if at >= 9 else ()) + (("last",) if at == len(line) - 1 and at > 0 else ()) + ((f"{at + 1}.",) if 0 < at < 9 else ()):
                    place.setdefault(name, Counter())[found[0]] += 1
    for sign in "ktpf":
        found = signs[sign]
        four = sum(found[name] for name in FOUR)
        print(f"   {sign}: " + ", ".join(f"{name} {found[name] / four:.0%}" for name in FOUR) + f"  ({four} words with one of the four; every start {sum(found.values())}: {dict(found.most_common())})")
    for sign in "kt":
        found = after_y[sign]
        four = sum(found[name] for name in FOUR)
        print(f"   after -y before {sign}: " + ", ".join(f"{name} {found[name] / four:.0%}" for name in FOUR) + f" ({four})")
    for name in ("second", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "tenth and on", "last"):
        found = place[name]
        print(f"   word {name:13}: qo of o+qo {found['qo'] / (found['o'] + found['qo']):.0%} ({found['o'] + found['qo']})")

    print("\n===== D  circles and rays without f57v, labels")
    circles = lib.locus_lines("CR", written)
    rows = before_tall([[line] for line in circles.values()], line_starts=False)
    kt = before_tall([[line] for line in circles.values()], line_starts=False, signs="kt")
    for key in ENDS:
        for said, table in (("k t p f", rows), ("k t only", kt)):
            found = table.get(key, Counter())
            total = sum(found.values())
            four = sum(found[name] for name in FOUR)
            if total:
                print(f"   after -{key} before {said:8}: " + ", ".join(f"{name} {times} ({times / total:.0%})" for name, times in found.most_common(5)) + f"  | {total} pairs, {four} with one of the four")
    for kinds, said in (("L", "labels, first word"), ("C", "circles, first word"), ("R", "rays, first word"), ("CR", "circles and rays, first word")):
        first = Counter()
        for line in lib.locus_lines(kinds, written).values():
            found = tall_form(line[0])
            if found:
                first[found[0]] += 1
        total = sum(first.values())
        print(f"   {said}: " + ", ".join(f"{name} {times} ({times / total:.0%})" for name, times in first.most_common(6)) + f"  | {total} words with a tall sign")
    print("   share of qo among nic, o, qo, y after -y before a tall sign, by hand and kind:")
    for hands in "12345":
        found = before_tall(text[hands])["y"]
        four = sum(found[name] for name in FOUR)
        print(f"      paragraphs hand {hands}: qo {found['qo'] / four:.0%} of {four}  (of every start {found['qo'] / sum(found.values()):.0%} of {sum(found.values())}; qo of o+qo {found['qo'] / (found['o'] + found['qo']):.0%})")
    for hands, pictures, said in (("4", "Z", "circles hand 4 zodiac"), ("4", "C", "circles hand 4 cosmology"), ("4", "A", "circles hand 4 astronomy"), ("2", None, "circles hand 2"), ("4", None, "circles hand 4"), (None, None, "circles all")):
        for kinds in ("C", "CR"):
            found = before_tall([[line] for line in lib.locus_lines(kinds, written, hands=hands, pictures=pictures).values()], line_starts=False).get("y", Counter())
            four = sum(found[name] for name in FOUR)
            if four:
                print(f"      {said} ({kinds}): qo {found['qo'] / four:.0%} of {four}  (every start {sum(found.values())})")
    labels = before_tall([[line] for line in lib.locus_lines("L", written).values()], line_starts=False).get("y", Counter())
    print(f"      labels of more than one word, after -y: {dict(labels)}")

    print("\n===== E  after which end stands what is before a tall sign (words inside lines, hands 1, 2, 3, 5)")
    ends: dict[str, Counter] = {}
    any_word = Counter()
    for paragraph in text["1235"]:
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                any_word[before[-1]] += 1
                found = tall_form(word)
                if found:
                    ends.setdefault(found[0], Counter())[before[-1]] += 1
    total = sum(any_word.values())
    print(f"   any word: after -y {any_word['y'] / total:.0%}, after -n or -r {(any_word['n'] + any_word['r']) / total:.0%}, after -l {any_word['l'] / total:.0%}, after -o {any_word['o'] / total:.0%} ({total})")
    for start in ("o", "qo", "nic", "l", "d", "r", "y", "s", "q"):
        found = ends.get(start, Counter())
        total = sum(found.values())
        if total:
            print(f"   {start:3}: after -y {found['y']} ({found['y'] / total:.0%}), -n or -r {found['n'] + found['r']} ({(found['n'] + found['r']) / total:.0%}), -n {found['n'] / total:.0%}, -r {found['r'] / total:.0%}, -l {found['l']} ({found['l'] / total:.0%}), -o {found['o']} ({found['o'] / total:.0%})  | {total} words")
    whole = Counter()
    for token in corpus.tokens():
        for word in corpus.words_of(token, written):
            found = tall_form(word)
            if found and found[0] in ("d", "r", "l"):
                whole[found[0], "whole book"] += 1
                whole[found[0], f"kind {token.kind}"] += 1
    print("   d, r, l right before a tall sign in the whole book (every locus): " + ", ".join(f"{key} {times}" for key, times in sorted(whole.items())))

    print("\n===== first word of a line before a tall sign (hands 1-3; not the first line of a paragraph)")
    for hands in ("123", "1", "2", "3", "1235"):
        found, by_end = Counter(), {}
        m_next = Counter()
        for paragraph in text[hands]:
            for number, line in enumerate(paragraph):
                if not number:
                    continue

                form = tall_form(line[0])
                last = paragraph[number - 1][-1][-1]
                if last == "m":
                    m_next["lines"] += 1
                    m_next["qo before tall"] += bool(form and form[0] == "qo")
                    m_next["begins qo"] += line[0][:2] == ("q", "o")
                if form:
                    found[form[0]] += 1
                    by_end.setdefault(last, Counter())[form[0]] += 1
        total = sum(found.values())
        four = sum(found[name] for name in FOUR)
        print(f"   hands {hands}: " + ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(5)) + f" of {total} (among the four: qo {found['qo'] / four:.0%} of {four})")
        if hands == "123":
            print("      by the end of the line before: " + ", ".join(f"-{last} qo {c['qo'] / sum(c.values()):.0%} of {sum(c.values())}" for last, c in sorted(by_end.items(), key=lambda row: -sum(row[1].values()))[:6]))
            print(f"      after a line ending in -m: {m_next['lines']} lines; the next begins with qo and a tall sign in {m_next['qo before tall']} ({m_next['qo before tall'] / m_next['lines']:.0%}), with qo at all in {m_next['begins qo']} ({m_next['begins qo'] / m_next['lines']:.0%})")
    every_line = Counter()
    for paragraph in text["123"]:
        for number, line in enumerate(paragraph):
            if number:
                every_line["lines"] += 1
                every_line["begins qo"] += line[0][:2] == ("q", "o")
                form = tall_form(line[0])
                every_line["tall"] += bool(form)
                every_line["qo before tall"] += bool(form and form[0] == "qo")
    print(f"      every line of hands 1-3 after the first of a paragraph: {dict(every_line)}")
    first_of_circle = Counter()
    for line in lib.locus_lines("C", written).values():
        first_of_circle["circles"] += 1
        first_of_circle["begins qo"] += line[0][:2] == ("q", "o")
    print(f"   first word of a circle (loci C without f57v): {dict(first_of_circle)}")

    print("\n===== cells of the table of paragraphs (hands 1-3, bucket, merged; FAKTA I90) the hypotheses quote")
    starts = lib.table(lib.paragraph_lines("bucket", "123"))
    circle_starts = lib.table(list(lib.locus_lines("CR", written + ("merged",)).values()))
    for last, first in (("y", "a"), ("o", "a"), ("l", "a"), ("n", "a"), ("r", "a"), ("s", "a"), ("y", "ch"), ("y", "e"), ("y", "k"), ("m", "k"), ("d", "k"), ("l", "k"), ("o", "k"), ("n", "k"), ("r", "k"), ("s", "k")):
        for said, table in (("paragraphs", starts), ("circles", circle_starts)):
            found = table.get((last, first), Counter())
            total = sum(found.values())
            if total:
                print(f"   {said:10} after -{last} before {first:2}: " + ", ".join(f"{name} {times} ({times / total:.0%})" for name, times in found.most_common(4)) + f" | {total}")

    print("\n===== words repeated right after each other: does the word give back its own start")
    for hands in ("123", "1"):
        lines = lib.paragraph_lines("bucket", hands)
        table = lib.table(lib.paragraph_lines("bucket", "123"))
        for said, own in (("table of hands 123", table), ("table of the same hands", lib.table(lines))):
            repeated, every, bench = Counter(), Counter(), Counter()
            for line in lines:
                for at, word in enumerate(line):
                    if len(word) < 2:
                        continue

                    told = lib.judged(own, word[-1], word)
                    if told is None:
                        continue

                    every["judged"] += 1
                    every["fits"] += told[0]
                    is_bench = lib.shape(word)[1] == "ch"
                    bench["judged" if is_bench else "judged, no bench"] += 1
                    bench["fits" if is_bench else "fits, no bench"] += told[0]
                    if at + 1 < len(line) and line[at + 1] == word:
                        repeated["judged"] += 1
                        repeated["fits"] += told[0]
                        repeated["judged, no bench"] += not is_bench
                        repeated["fits, no bench"] += told[0] and not is_bench
            print(f"   hands {hands}, {said}: repeated {repeated['fits']} of {repeated['judged']} ({repeated['fits'] / repeated['judged']:.0%}); every word {every['fits']} of {every['judged']} ({every['fits'] / every['judged']:.0%}); without words whose rest begins with a bench: repeated {repeated['fits, no bench']} of {repeated['judged, no bench']} ({repeated['fits, no bench'] / max(1, repeated['judged, no bench']):.0%}), every word {bench['fits, no bench']} of {bench['judged, no bench']} ({bench['fits, no bench'] / bench['judged, no bench']:.0%})")

    print("\n===== A  the leaf f66r, words inside lines: does the word carry the commonest start of its cell")
    for stack in ("written", "bucket", "clean"):
        leaf = [line for paragraph in corpus.paragraphs(metrics.LAYERS[stack] + ("merged",), pages=frozenset({"f66r"})) for line in paragraph]
        for said, table in (("paragraphs 123 bucket (I90)", starts), ("paragraphs 123 written", lib.table(lib.paragraph_lines("written", "123"))), ("circles", circle_starts)):
            kinds = Counter()
            for line in leaf:
                for before, word in zip(line, line[1:]):
                    if len(before) < 2 or len(word) < 2:
                        kinds["short"] += 1
                        continue

                    told = lib.judged(table, before[-1], word)
                    if told is None:
                        kinds["not judged"] += 1
                        continue

                    first = lib.shape(word)[1]
                    name = "tall" if first in ("k", "p") else "bench" if first == "ch" else first if first in ("a", "l") else "other"
                    kinds[name, "words"] += 1
                    kinds[name, "fit"] += told[0]
                    kinds["all", "words"] += 1
                    kinds["all", "fit"] += told[0]
            rest_words = kinds["all", "words"] - kinds["tall", "words"]
            rest_fit = kinds["all", "fit"] - kinds["tall", "fit"]
            print(f"   leaf in the stack {stack:8} ({sum(len(line) for line in leaf)} words, {len(leaf)} lines), table {said:28}: all {kinds['all', 'fit']} of {kinds['all', 'words']}; bench {kinds['bench', 'fit']} of {kinds['bench', 'words']}; a {kinds['a', 'fit']} of {kinds['a', 'words']}; l {kinds['l', 'fit']} of {kinds['l', 'words']}; tall {kinds['tall', 'fit']} of {kinds['tall', 'words']}; all but tall {rest_fit} of {rest_words}; not judged {kinds['not judged']}, short {kinds['short']}")
    print("   the whole text of hands 1-3 (in the sample the table is made of):")
    for stack in ("bucket", "written"):
        lines = lib.paragraph_lines(stack, "123")
        table = lib.table(lines)
        kinds = Counter()
        for line in lines:
            for before, word in zip(line, line[1:]):
                if len(before) < 2 or len(word) < 2:
                    continue

                told = lib.judged(table, before[-1], word)
                if told is None:
                    continue

                tall = lib.shape(word)[1] in ("k", "p")
                kinds["tall" if tall else "rest", "words"] += 1
                kinds["tall" if tall else "rest", "fit"] += told[0]
        print(f"      stack {stack}: tall {kinds['tall', 'fit']} of {kinds['tall', 'words']} ({kinds['tall', 'fit'] / kinds['tall', 'words']:.0%}); the rest {kinds['rest', 'fit']} of {kinds['rest', 'words']} ({kinds['rest', 'fit'] / kinds['rest', 'words']:.0%})")


def tall_form(word: lib.Word) -> tuple[str, str] | None:
    """
    What stands before the tall sign and the tall sign, for a word whose tall sign stands first, right after
    a start, or after l or r at the head of the word; None for any other word.
    """
    prefix, core, ending = word_parts.split(word)
    rest = core + ending
    if rest and rest[0] in lib.TALL:
        return "".join(prefix) or "nic", rest[0]

    if not prefix and len(rest) > 1 and rest[0] in ("l", "r") and rest[1] in lib.TALL:
        return rest[0], rest[1]

    return None


def before_tall(paragraphs: list[list[list[lib.Word]]], line_starts: bool = True, signs: str = "ktpf") -> dict[str, Counter]:
    """
    For every word with a tall sign: the end of the word before it in the line (or "line start", "paragraph
    start"), and what the word has before the tall sign.
    """
    rows: dict[str, Counter] = {}
    for paragraph in paragraphs:
        for number, line in enumerate(paragraph):
            for at, word in enumerate(line):
                found = tall_form(word)
                if found is None or found[1] not in signs:
                    continue

                if at:
                    key = line[at - 1][-1]
                elif not line_starts:
                    continue
                else:
                    key = "line start" if number else "paragraph start"
                rows.setdefault(key, Counter())[found[0]] += 1
    return rows


if __name__ == "__main__":
    main()
