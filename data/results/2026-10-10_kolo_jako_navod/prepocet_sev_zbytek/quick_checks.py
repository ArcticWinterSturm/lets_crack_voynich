"""
The places where my first count and the report's numbers parted, counted again under the report's definition
(found by reading its scripts after my own count): the word before longer than one glyph; a tall sign inside
a bench (ckh, cph) counted as a tall sign; a tie in the circle table not counted as a fit. And a few numbers
of the hypotheses not counted yet.

Run from data/: PYTHONPATH=../scripts:<here> uv run --project .. --with quickjs --with cairosvg python <here>/quick_checks.py
"""

from __future__ import annotations

import lib
import corpus
import random
import metrics
import word_parts
from collections import Counter

FOUR = ("nic", "o", "qo", "y")
WRITTEN = metrics.LAYERS["written"]


def main() -> None:
    text = corpus.paragraphs(WRITTEN, hands="123")
    print("===== B with the word before longer than one glyph")
    rows: dict[str, Counter] = {}
    for paragraph in text:
        for line in paragraph:
            for before, word in zip(line, line[1:]):
                form = tall_form(word)
                if form and len(before) > 1 and len(word) > 1:
                    rows.setdefault(before[-1], Counter())[form[0]] += 1
    for key in ("y", "d", "o", "l", "n", "r", "s", "m"):
        found = rows[key]
        four = sum(found[name] for name in FOUR)
        print(f"   -{key}: " + " ".join(f"{found[name] / four:4.0%}" for name in FOUR) + f" | qo of o+qo {found['qo'] / (found['o'] + found['qo']):.0%} | {four} (every start {sum(found.values())})")

    print("\n===== A, the whole text of hands 1-3 (bucket, merged): a tall sign inside a bench counted as tall")
    lines = lib.paragraph_lines("bucket", "123")
    table = lib.table(lines)
    kinds = Counter()
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            told = lib.judged(table, before[-1], word)
            if told is None:
                continue

            first = lib.shape(word)[1]
            name = "tall" if first in ("k", "p") else "tall in a bench" if first in ("ckh", "cph") else "rest"
            kinds[name, "words"] += 1
            kinds[name, "fit"] += told[0]
    for name in ("tall", "tall in a bench", "rest"):
        print(f"   {name}: {kinds[name, 'fit']} of {kinds[name, 'words']} ({kinds[name, 'fit'] / kinds[name, 'words']:.0%})")
    print(f"   tall with tall in a bench: {kinds['tall', 'fit'] + kinds['tall in a bench', 'fit']} of {kinds['tall', 'words'] + kinds['tall in a bench', 'words']}; all but those: {kinds['rest', 'fit']} of {kinds['rest', 'words']}")

    print("\n===== the leaf f66r under the circle table: ties")
    circle = lib.table(list(lib.locus_lines("CR", WRITTEN + ("merged",)).values()))
    leaf = [line for paragraph in corpus.paragraphs(WRITTEN + ("merged",), pages=frozenset({"f66r"})) for line in paragraph]
    found = Counter()
    for line in leaf:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue

            told = lib.judged(circle, before[-1], word)
            if told is None:
                continue

            found["judged"] += 1
            found["fits, a tie counted"] += told[0]
            found["fits on a tie"] += told[0] and told[1]
            cell = circle[before[-1], lib.shape(word)[1]]
            found["fits, the first of the tied starts only"] += cell.most_common(1)[0][0] == lib.shape(word)[0]
    print(f"   {dict(found)}")

    print("\n===== cells: after -y before e, paragraphs hands 1-3 bucket merged")
    cell = table["y", "e"]
    print(f"   {dict(cell.most_common())} of {sum(cell.values())}; d {cell['d'] / sum(cell.values()):.0%}")

    print("\n===== first word of a line with a tall sign, by form of the text")
    for stack in ("written", "clean", "bucket"):
        found = Counter()
        for paragraph in corpus.paragraphs(metrics.LAYERS[stack], hands="123"):
            for number, line in enumerate(paragraph):
                form = tall_form(line[0]) if number and len(line[0]) > 1 else None
                if form:
                    found[form[0]] += 1
        total = sum(found.values())
        print(f"   {stack}: qo {found['qo']} of {total} ({found['qo'] / total:.0%}); among the four {sum(found[name] for name in FOUR)}")

    print("\n===== two words with a tall sign after -y in one line: the same start (hands 1-3)")
    rng = random.Random(3)
    by_page: dict[str, list[list[str]]] = {}
    for paragraph_tokens in corpus.paragraph_tokens(hands="123"):
        for line_tokens in paragraph_tokens:
            line = [word for token in line_tokens for word in corpus.words_of(token, WRITTEN)]
            starts = [form[0] for before, word in zip(line, line[1:]) if before[-1] == "y" and len(before) > 1 and (form := tall_form(word))]
            if len(starts) > 1:
                by_page.setdefault(line_tokens[0].page, []).append(starts)

    def same(groups: list[list[str]]) -> tuple[int, int]:
        hits = pairs = 0
        for starts in groups:
            for one in range(len(starts)):
                for other in range(one + 1, len(starts)):
                    pairs += 1
                    hits += starts[one] == starts[other]
        return hits, pairs

    hits = pairs = 0
    for groups in by_page.values():
        h, p = same(groups)
        hits, pairs = hits + h, pairs + p
    dealt_share = []
    for _ in range(200):
        dh = dp = 0
        for groups in by_page.values():
            pool = [start for starts in groups for start in starts]
            rng.shuffle(pool)
            dealt, at = [], 0
            for starts in groups:
                dealt.append(pool[at : at + len(starts)])
                at += len(starts)
            h, p = same(dealt)
            dh, dp = dh + h, dp + p
        dealt_share.append(dh / dp)
    print(f"   pairs {pairs}; the same start {hits} ({hits / pairs:.1%}); starts dealt anew inside the page (among such words of lines with two and more): {sum(dealt_share) / len(dealt_share):.1%} on average, from {min(dealt_share):.1%} to {max(dealt_share):.1%}; at least the real share in {sum(share >= hits / pairs for share in dealt_share)} of 200")

    print("\n===== words of the wheel in the text of paragraphs: place in the line")
    counts: dict[str, Counter] = {}
    for paragraph in corpus.paragraphs(WRITTEN):
        for number, line in enumerate(paragraph):
            for at, word in enumerate(line):
                name = "".join(word)
                if name in ("daram", "tchor", "dkals", "rkedam", "qokar", "saly"):
                    counts.setdefault(name, Counter())["all"] += 1
                    counts[name]["first in line"] += at == 0
                    counts[name]["last in line"] += at == len(line) - 1
    print("   " + "; ".join(f"{name}: {dict(found)}" for name, found in counts.items()))


def tall_form(word: lib.Word) -> tuple[str, str] | None:
    prefix, core, ending = word_parts.split(word)
    rest = core + ending
    if rest and rest[0] in lib.TALL:
        return "".join(prefix) or "nic", rest[0]

    if not prefix and len(rest) > 1 and rest[0] in ("l", "r") and rest[1] in lib.TALL:
        return rest[0], rest[1]

    return None


if __name__ == "__main__":
    main()
