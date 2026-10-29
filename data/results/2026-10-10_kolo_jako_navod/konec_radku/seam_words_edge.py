"""
Are the words that stand on the four seams of the row of f57v words of the edge of a line?

Share    for every word of rings 1 and 3: how often the word is first and how often last in its line in the
         paragraphs of the book (all hands). A word standing fewer than OWN times is given the share of its
         family: all words of the book with the same last two glyphs (last share) and the same first two
         glyphs (first share). Edge share = first share + last share.
Seams    the words of the ring that lie on a seam of the row (172 | o), from the pack.
Dealt    the words of the ring dealt anew into its word places DEALS times: how often the words on the seams
         have at least the mean last share, and at least the mean edge share, of the words drawn there.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> PACK
"""

from __future__ import annotations

import json
import random
import corpus
import argparse
from pathlib import Path
from collections import Counter

OWN = 5
DEALS = 20000
MIN_WORDS = 3
SEAMS = (304.3, 44.7, 134.1, 219.1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Words on the seams of the row and the edge of a line.")
    parser.add_argument("pack", type=Path)
    pack = json.loads(parser.parse_args().pack.read_text())
    rng = random.Random(57)

    lines = [line for paragraph in corpus.paragraphs(("unreadable",)) for line in paragraph if len(line) >= MIN_WORDS]
    times, first, last = Counter(), Counter(), Counter()
    tails, tails_last, heads, heads_first = Counter(), Counter(), Counter(), Counter()
    for line in lines:
        for place, word in enumerate(line):
            text = "".join(word)
            times[text] += 1
            first[text] += place == 0
            last[text] += place == len(line) - 1
            if len(word) >= 2:
                tails[word[-2:]] += 1
                tails_last[word[-2:]] += place == len(line) - 1
                heads[word[:2]] += 1
                heads_first[word[:2]] += place == 0
    words = sum(len(line) for line in lines)
    print(f"{len(lines)} lines, {words} words; a word is first in {len(lines) / words:.1%} and last in {len(lines) / words:.1%} of cases\n")

    for ring in ("ring1", "ring3"):
        items = [item for item in pack[ring] if item["kind"] == "word"]
        shares = []
        print(f"{ring}: word, on a seam, times in the book, first share, last share, from the word itself or from its family")
        for item in items:
            glyphs = corpus.glyphs_of(item["text"], False)
            text = item["text"]
            if times[text] >= OWN:
                first_share, last_share, source = first[text] / times[text], last[text] / times[text], "word"
            else:
                first_share = heads_first[glyphs[:2]] / heads[glyphs[:2]] if heads[glyphs[:2]] else 0.0
                last_share = tails_last[glyphs[-2:]] / tails[glyphs[-2:]] if tails[glyphs[-2:]] else 0.0
                source = f"family {''.join(glyphs[:2])}- ({heads[glyphs[:2]]}) and -{''.join(glyphs[-2:])} ({tails[glyphs[-2:]]})"
            on_seam = any((seam - item["start"]) % 360 <= (item["end"] - item["start"]) % 360 for seam in SEAMS)
            shares.append((first_share, last_share, on_seam))
            print(f"   {text:10} {'SEAM' if on_seam else '    '} {times[text]:4}   first {first_share:5.1%}   last {last_share:5.1%}   {source}")
        seam_last = [last_share for _, last_share, on_seam in shares if on_seam]
        seam_edge = [first_share + last_share for first_share, last_share, on_seam in shares if on_seam]
        seen_last, seen_edge = sum(seam_last) / len(seam_last), sum(seam_edge) / len(seam_edge)
        reached_last = reached_edge = low_last = low_edge = 0
        for _ in range(DEALS):
            drawn = rng.sample(shares, len(seam_last))
            mean_last = sum(last_share for _, last_share, _ in drawn) / len(drawn)
            mean_edge = sum(first_share + last_share for first_share, last_share, _ in drawn) / len(drawn)
            reached_last += mean_last >= seen_last
            reached_edge += mean_edge >= seen_edge
            low_last += mean_last <= seen_last
            low_edge += mean_edge <= seen_edge
        print(f"   {len(seam_last)} words on a seam: mean last share {seen_last:.1%} (reached by {reached_last} of {DEALS} deals, at most it in {low_last}); mean edge share {seen_edge:.1%} (reached by {reached_edge}, at most it in {low_edge})\n")


if __name__ == "__main__":
    main()
