"""
Is a rest a word cut down to its frame? What a rest says about the rest after it, next to what a word of a
language cut down to its first and last letter says about the next such word.

Why     The project's word dependence (lm_gain) is what the identity of the previous word adds over its class,
        and the class is the first and last sign. A sentence whose words are written as frames only has no
        identity beyond the class, so that measure cannot see it. What is left to compare is frame to frame.
Units   manuscript   the rest of a word (start off), free variants merged; its frame is the first and the last
                     glyph of the rest; the whole rest also with a run of e as one e and d before a last y
                     dropped ('bare')
        languages    one text of every group of data/period (the largest file), its first SIZE words in lines
                     of LINE words; frame = first and last letter of the word; also the syllables of the same
                     words (a syllable is a run of consonants and the vowels after it)
Measure mutual information of neighbours inside a line, plug-in, minus the mean of SHUFFLES runs with the units
        of every line in shuffled order. Three numbers: frame -> next frame; last sign -> next first sign;
        within one unit, first sign ~ last sign (dealt anew among the units for the null).
Text    Every hand in every one of the six forms of the corpus, the first SIZE rests.
Not done No planted control; the languages are the control. Lines of the languages are cut by count, not by
        sense, so a tie across a line end is lost as it is in the manuscript.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > order_run.txt
"""

from __future__ import annotations

import re
import glue
import corpus
import random
import lm_gain
import metrics
from rests import bare
from pathlib import Path
from seam_left import mutual
from collections import Counter

HANDS = ("1", "2", "3")
SIZE = 10000
LINE = 10
SHUFFLES = 10
SEED = 20261013
SYLLABLE = re.compile(r"[^aeiouy]*[aeiouy]+(?:[^aeiouy]+$)?|[^aeiouy]+$")

Unit = tuple[str, ...]


def main() -> None:
    rng = random.Random(SEED)
    print("########## manuscript: what a rest says about the next rest (bits over shuffled lines)")
    print(f"{'corpus':9} {'hand':4} {'rests':>6} | {'frame -> frame':>14} | {'bare rest -> bare rest':>22} | {'last -> first sign':>18} | {'inside: first ~ last':>20}")
    ours = []
    for stack, layers in metrics.STACKS.items():
        for hand in HANDS:
            lines = rest_lines(layers, hand)
            frames = [[(rest[0], rest[-1]) for rest in line] for line in lines]
            bares = [[(bare("".join(rest)),) for rest in line] for line in lines]
            row = (over_shuffles(frames, rng, whole), over_shuffles(bares, rng, whole), over_shuffles(frames, rng, seam), inside(frames, rng))
            ours.append(row)
            print(f"{stack:9} {hand:4} {sum(len(line) for line in lines):6} | {row[0]:14.3f} | {row[1]:22.3f} | {row[2]:18.3f} | {row[3]:20.3f}")

    print("\n########## languages: one text a group, words cut down to first and last letter; and syllables")
    print(f"{'group':14} {'words':>6} | {'frame -> frame':>14} | {'word -> word':>12} | {'last -> first letter':>20} | {'inside: first ~ last':>20} | {'syllable -> syllable':>20}")
    theirs = []
    for group, name in sorted(largest_of_groups().items()):
        words = [word for word in lm_gain.read_text(name)[:SIZE] if word]
        if len(words) < SIZE:
            continue

        lines = [words[place : place + LINE] for place in range(0, len(words), LINE)]
        frames = [[(word[0], word[-1]) for word in line] for line in lines]
        whole_words = [[(word,) for word in line] for line in lines]
        syllables = [[(syllable,) for word in line for syllable in SYLLABLE.findall(word)] for line in lines]
        row = (over_shuffles(frames, rng, whole), over_shuffles(whole_words, rng, whole), over_shuffles(frames, rng, seam), inside(frames, rng), over_shuffles(syllables, rng, whole))
        theirs.append((group, row))
        print(f"{group:14} {len(words):6} | {row[0]:14.3f} | {row[1]:12.3f} | {row[2]:20.3f} | {row[3]:20.3f} | {row[4]:20.3f}")

    print(f"\n########## where the manuscript stands among the {len(theirs)} groups")
    for column, label in ((0, "frame -> frame"), (2, "last -> first sign"), (3, "inside: first ~ last")):
        values = sorted(row[column] for _, row in theirs)
        mine = [row[column] for row in ours]
        print(f"   {label:22} languages: lowest {values[0]:.3f}, tenth {values[len(values) // 10]:.3f}, median {values[len(values) // 2]:.3f}, nine tenths {values[len(values) * 9 // 10]:.3f}, highest {values[-1]:.3f}; manuscript {min(mine):.3f} to {max(mine):.3f}; groups below the manuscript's lowest {sum(value < min(mine) for value in values)}, below its highest {sum(value < max(mine) for value in values)}")
    print("   the five groups with the weakest frame -> frame: " + "  ".join(f"{group} {row[0]:.3f}" for group, row in sorted(theirs, key=lambda item: item[1][0])[:5]))


def rest_lines(layers: tuple[str, ...], hand: str) -> list[list[Unit]]:
    """
    The lines of a hand as rests (start off, free variants merged), up to SIZE rests; a word that is all start
    is left out.
    """
    lines, taken = [], 0
    for paragraph in corpus.paragraphs(layers + ("merged",), hands=hand):
        for line in paragraph:
            rests = [glue.raw(glue.start_and_rest("".join(word))[1]) for word in line]
            rests = [rest for rest in rests if rest]
            if taken + len(rests) > SIZE:
                return lines

            lines.append(rests)
            taken += len(rests)
    return lines


def whole(lines: list[list[Unit]]) -> float:
    return mutual(Counter((a, b) for line in lines for a, b in zip(line, line[1:])))


def seam(lines: list[list[Unit]]) -> float:
    return mutual(Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:])))


def over_shuffles(lines: list[list[Unit]], rng: random.Random, measure) -> float:
    dealt = [measure([rng.sample(line, len(line)) for line in lines]) for _ in range(SHUFFLES)]
    return measure(lines) - sum(dealt) / SHUFFLES


def inside(lines: list[list[Unit]], rng: random.Random) -> float:
    firsts = [unit[0] for line in lines for unit in line]
    lasts = [unit[-1] for line in lines for unit in line]
    real = mutual(Counter(zip(firsts, lasts)))
    dealt = []
    for _ in range(SHUFFLES):
        rng.shuffle(lasts)
        dealt.append(mutual(Counter(zip(firsts, lasts))))
    return real - sum(dealt) / SHUFFLES


def largest_of_groups() -> dict[str, str]:
    largest: dict[str, Path] = {}
    for path in Path("period").glob("*.txt"):
        group = path.stem.split("_")[0]
        if group not in largest or path.stat().st_size > largest[group].stat().st_size:
            largest[group] = path
    return {group: path.stem for group, path in largest.items()}


if __name__ == "__main__":
    main()
