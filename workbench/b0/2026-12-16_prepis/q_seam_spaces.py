"""
Is the pair "-y then qo-" (I266, I439, I441) made by the spaces the transcriber chose to see, or by the lines kept?

Question  alxbouchard/voynich-research, study 108: an apparent protection of the spaces before `q` vanished once it
          was seen that keeping only readable lines (both editions agree on every sign) removes exactly the lines
          where a lost space glued two words. Our strongest piece of the seam is the pair -y then qo- inside a line
          (whole hands 1.60 / 1.68 / 1.78 above the product of shares). If it were made by the spaces, it should
          (a) live on the uncertain spaces (ZL `,`) rather than on the certain ones, (b) shrink when the words the
          transcriber wrote glued (`...yqo...` inside a word) are counted as pairs too, (c) move when only the lines
          both transcriptions read alike are kept, or when lines with an unreadable sign are dropped.
Measure   pairs of neighbouring words inside a line (raw EVA of box.sources, the first reading); the ratio of the
          pairs (ends in y, begins with qo) to the product of shares, per hand, under ZL and IT.
Cuts      (a) by the separator before the second word: a space, an uncertain space; (b) every place inside a written
          word where y is followed by qo counted as one more pair of each kind; (c) lines whose words are the same in
          ZL and IT; lines without `?`.
No null   a description of where the ratio lives; the ratio itself is the registered measure of I441.

Run from data/:
  PYTHONPATH=../scripts uv run --project .. python ../workbench/b0/2026-12-16_prepis/q_seam_spaces.py > results/2026-12-16_transcription_check/q_seam_spaces_run.txt
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from box import sources

READINGS = ("zl", "it")
HANDS = ("1", "2", "3")
GLUED = re.compile(r"(?<=y)(?=qo)")


@dataclass(frozen=True)
class Pair:
    left: str
    right: str
    separator: str


def main() -> None:
    print(sources.banner(sources.pages("zl"), sources.pages("it")), flush=True)
    lines = {reading: line_words(reading) for reading in READINGS}
    agreed = {key for key, words in lines["zl"].items() if written(lines["it"].get(key, [])) == written(words)}
    print(f"lines of the text of paragraphs: ZL {len(lines['zl'])}, IT {len(lines['it'])}, the same words in both {len(agreed)}")

    for reading in READINGS:
        print(f"\n{reading}: -y then qo- above the product of shares (pairs with the pair / all pairs)")
        for hand in HANDS:
            mine = {key: words for key, words in lines[reading].items() if key[0] == hand}
            pairs = [p for words in mine.values() for p in pairs_of(words)]
            glued = sum(len(GLUED.findall(w.written)) for words in mine.values() for w in words)
            rows = {
                "all pairs": pairs,
                "after a space": [p for p in pairs if p.separator == " "],
                "after an uncertain space": [p for p in pairs if p.separator == ","],
                "lines read alike in ZL and IT": [p for key, words in mine.items() if key in agreed for p in pairs_of(words)],
                "lines without ?": [p for words in mine.values() if not any("?" in w.written for w in words) for p in pairs_of(words)],
            }
            print(f"  hand {hand}:")
            for name, chosen in rows.items():
                print(f"    {name:30s} {ratio(chosen)}")
            print(f"    {'with ' + str(glued) + ' glued yqo as pairs':30s} {ratio(pairs, glued)}", flush=True)


def line_words(reading: str) -> dict[tuple[str, str], list[sources.manuscript.Word]]:
    """The words of every line of the text of paragraphs, keyed by (hand, locus)."""
    return {(line[0].hand, line[0].locus): line for line in sources.lines(reading)}


def written(words: list[sources.manuscript.Word]) -> list[str]:
    return [w.written for w in words]


def pairs_of(words: list[sources.manuscript.Word]) -> list[Pair]:
    return [Pair(a.written, b.written, b.before) for a, b in zip(words, words[1:]) if b.before in (" ", ",")]


def ratio(pairs: list[Pair], glued: int = 0) -> str:
    n = len(pairs) + glued
    after_y = sum(p.left.endswith("y") for p in pairs) + glued
    qo = sum(p.right.startswith("qo") for p in pairs) + glued
    both = sum(p.left.endswith("y") and p.right.startswith("qo") for p in pairs) + glued
    if not (n and after_y and qo):
        return "-"
    return f"{both / (after_y * qo / n):.2f}x ({both} / {n})"


if __name__ == "__main__":
    main()
