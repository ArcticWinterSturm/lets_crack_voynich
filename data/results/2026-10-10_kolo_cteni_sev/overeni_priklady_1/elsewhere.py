"""
The steps of the proposal 'priklady' on a part of my own choice: every other place of the book where a single
sign stands as a word.

Question  The proposal reads a mark and the word after it on rings 1 and 3 of f57v as a key and its specimen,
          a form the book does not otherwise use. Its own way to kill it: a second text with marks whose words
          after the marks are common. Is the word after a single sign rare elsewhere, and is the word before a
          single sign rare too (on f57v it is the rarer one)? If ordinary text shows the same, the statement
          needs no list of specimens.
Text      Every locus outside f57v, by kind: paragraphs of hand 1, of hands 2 and 3, of other hands, ring texts
          (C), rays (R), labels (L). A mark is a token of one glyph without an unreadable sign; a word is a
          token of two glyphs or more without rare or unreadable glyphs.
Counted   For the words right after a mark, right before a mark, between two marks and for the other words of
          the loci that hold a mark: times in the book (the word itself not counted), median and share
          nowhere else, as written and with free variants merged over joined runs. Once with any space between
          mark and word, once with the certain space only (an uncertain space may be a word cut in two).
Null      The words of every locus dealt anew over its word places (the marks stay), SHUFFLES times: how often
          as many words nowhere else stand after a mark, before a mark.
Listed    The ring texts with three marks or more, each with its words after and before the marks.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > elsewhere_run.txt
"""

from __future__ import annotations

import base
import corpus
import random
import statistics

SEED = 5702
SHUFFLES = 2000
GROUPS = (
    ("paragraphs, hand 1", "P", "1"),
    ("paragraphs, hands 2 and 3", "P", "23"),
    ("paragraphs, other hands", "P", "45?-"),
    ("ring texts (C)", "C", None),
    ("ray texts (R)", "R", None),
    ("labels (L)", "L", None),
)


def main() -> None:
    lines = loci()
    for way in ("written", "both"):
        for certain in (False, True):
            print(f"\n######## times in the book counted '{way}', space between mark and word: {'certain only' if certain else 'any'}")
            for label, kind, hands in GROUPS:
                kept = [line for line in lines if line.kind == kind and (hands is None or line.hand in hands)]
                with_mark = [line for line in kept if any(is_mark(token) for token in line.tokens)]
                marks = sum(is_mark(token) for line in kept for token in line.tokens)
                print(f"\n   {label}: {len(kept)} loci, {len(with_mark)} with a mark, {marks} marks")
                classes = {"between": [], "after": [], "before": [], "apart": []}
                for line in with_mark:
                    for word, touch in touches(line, certain):
                        classes[touch].append(base.times(word, way) - 1)
                everything = [base.times(token.written, way) - 1 for line in kept for token in line.tokens if is_word(token)]
                for touch, values in classes.items():
                    print(f"      {touch:8} {base.summary(values)}")
                print(f"      all words of the kind: {base.summary(everything)}")
                print(f"      {shuffled(with_mark, certain, way)}")

    print("\n######## ring texts with three marks or more: the words after and before the marks (times as written)")
    for line in lines:
        if line.kind != "C" or sum(is_mark(token) for token in line.tokens) < 3:
            continue

        found = touches(line, False)
        after = [f"{word} {base.times(word, 'written') - 1}" for word, touch in found if touch in ("after", "between")]
        before = [f"{word} {base.times(word, 'written') - 1}" for word, touch in found if touch in ("before", "between")]
        apart = [base.times(word, "written") - 1 for word, touch in found if touch == "apart"]
        print(f"   {line.page}.{line.locus} (hand {line.hand}): {' '.join(token.written if not is_mark(token) else '[' + token.written + ']' for token in line.tokens)}")
        print(f"      after: {', '.join(after) or '-'} | before: {', '.join(before) or '-'} | the other {len(apart)} words: median {statistics.median(apart) if apart else '-'}, nowhere else {sum(value == 0 for value in apart)}")


def loci() -> list[Locus]:
    found: dict[tuple[str, str], Locus] = {}
    for token in corpus.tokens():
        if token.page == base.PAGE:
            continue

        key = (token.page, token.locus)
        if key not in found:
            found[key] = Locus(token.page, token.locus, token.kind, token.hand, [])
        found[key].tokens.append(token)
    return list(found.values())


def is_mark(token: corpus.Token) -> bool:
    return "?" not in token.written and len(base.glyphs(token.written)) == 1


def is_word(token: corpus.Token) -> bool:
    return token.noise == "-" and len(base.glyphs(token.written)) > 1


def touches(line: Locus, certain: bool) -> list[tuple[str, str]]:
    """
    Every word of a locus with what it touches: a mark before it ('after'), a mark behind it ('before'), both
    ('between') or none ('apart').
    """
    found = []
    tokens = line.tokens
    for place, token in enumerate(tokens):
        if not is_word(token):
            continue

        after = place > 0 and is_mark(tokens[place - 1]) and (not certain or token.before == ".")
        before = place + 1 < len(tokens) and is_mark(tokens[place + 1]) and (not certain or token.after == ".")
        found.append((token.written, "between" if after and before else "after" if after else "before" if before else "apart"))
    return found


def shuffled(lines: list[Locus], certain: bool, way: str) -> str:
    rng = random.Random(SEED)
    plan = []
    for line in lines:
        found = touches(line, certain)
        if len(found) > 1:
            plan.append(([base.times(word, way) - 1 <= 0 for word, _ in found], [touch in ("after", "between") for _, touch in found], [touch in ("before", "between") for _, touch in found]))
    real_after = sum(zero and flag for zeros, afters, _ in plan for zero, flag in zip(zeros, afters))
    real_before = sum(zero and flag for zeros, _, befores in plan for zero, flag in zip(zeros, befores))
    count_after = sum(flag for _, afters, _ in plan for flag in afters)
    count_before = sum(flag for _, _, befores in plan for flag in befores)
    dealt_after, dealt_before = [], []
    for _ in range(SHUFFLES):
        total_after = total_before = 0
        for zeros, afters, befores in plan:
            mixed = rng.sample(zeros, len(zeros))
            total_after += sum(zero and flag for zero, flag in zip(mixed, afters))
            total_before += sum(zero and flag for zero, flag in zip(mixed, befores))
        dealt_after.append(total_after)
        dealt_before.append(total_before)
    if not plan:
        return "words dealt anew inside every locus: no locus with a mark and two words"

    return (
        f"words dealt anew inside every locus: after a mark nowhere else {real_after} of {count_after} (deals {statistics.mean(dealt_after):.1f}, as many in {sum(value >= real_after for value in dealt_after) / SHUFFLES:.1%}); "
        f"before a mark {real_before} of {count_before} (deals {statistics.mean(dealt_before):.1f}, as many in {sum(value >= real_before for value in dealt_before) / SHUFFLES:.1%})"
    )


class Locus:
    def __init__(self, page: str, locus: str, kind: str, hand: str, tokens: list[corpus.Token]) -> None:
        self.page, self.locus, self.kind, self.hand, self.tokens = page, locus, kind, hand, tokens


if __name__ == "__main__":
    main()
