"""
Three checks of the reading 'a mark group is the end of what stands' on text the reading was not built on.

A TWO SIGNS  Is a group of two marks the last TWO glyphs of what stands? In the text: how much the glyph before
             the last one tells about the start of the next word once the last glyph and the first glyph of the
             rest are known (bits, against the same with that glyph shuffled inside its cell); and for every
             group of the rings whose two-glyph end stands in the text five times or more: is the start of the
             word after the group the commonest one after that two-glyph end?
B LOOSE SIGN A single glyph standing as a word in running text (raw transcription, hands 1, 2, 3): is it the
             end of what stands (the next word carries the commonest start after that end), or the start of
             the next word written apart (the next word has no start of its own and the glyph is one of o d y
             s q)? Counted for every glyph, with the same count for two-glyph and longer words before.
C OTHER RINGS The seam rule (table of paragraphs, hands 1 to 3) on the ring texts of other pages: how many words
             after a word carry the commonest start of their place, against the words of every ring in
             shuffled order (2000 shuffles); f67v1 and f68v1 alone; and what start the ring texts themselves
             give after -y, -n, -r before k and before a.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > text_tests_run.txt
"""

from __future__ import annotations

import math
import corpus
import common
import random
import metrics
from collections import Counter

SEED = 20261010
SHUFFLES = 2000


def main() -> None:
    rng = random.Random(SEED)
    two_signs(rng)
    loose_sign()
    other_rings(rng)


def two_signs(rng: random.Random) -> None:
    print("A TWO SIGNS")
    for hands in ("123", "1"):
        text = corpus.paragraphs(metrics.LAYERS["bucket"] + ("merged",), hands=hands)
        rows = []
        deep: dict[tuple[str, str, str], Counter] = {}
        flat: dict[tuple[str, str], Counter] = {}
        for paragraph in text:
            for line in paragraph:
                for before, word in zip(line, line[1:]):
                    if len(before) > 1 and len(word) > 1:
                        start, first = common.shape(word)
                        rows.append((before[-2], before[-1], first, start))
                        deep.setdefault((before[-2], before[-1], first), Counter())[start] += 1
                        flat.setdefault((before[-1], first), Counter())[start] += 1
        real = conditional_information(rows)
        dealt = []
        cells: dict[tuple[str, str], list[int]] = {}
        for place, (_, last, first, _) in enumerate(rows):
            cells.setdefault((last, first), []).append(place)
        for _ in range(30):
            mixed = list(rows)
            for places in cells.values():
                penults = [rows[place][0] for place in places]
                rng.shuffle(penults)
                for place, penult in zip(places, penults):
                    mixed[place] = (penult,) + rows[place][1:]
            dealt.append(conditional_information(mixed))
        mean = sum(dealt) / len(dealt)
        spread = (sum((value - mean) ** 2 for value in dealt) / len(dealt)) ** 0.5
        print(f"   hands {hands}: the glyph before the last tells {real:.4f} bit about the next start beyond the last glyph; shuffled {mean:.4f} +- {spread:.4f} ({len(rows)} pairs)")
        fits_two = fits_one = judged = 0
        for ring, written in (("3", common.RING3), ("1", common.RING1)):
            for marks, words in common.entries(written):
                if not marks or not words:
                    continue
                signs = [glyph for mark in marks for glyph in common.glyphs(mark)]
                if len(signs) < 2:
                    continue
                start, first = common.shape(common.glyphs(words[0]))
                found = deep.get((signs[-2], signs[-1], first), Counter())
                total = sum(found.values())
                one = flat.get((signs[-1], first), Counter())
                top = ", ".join(f"{name} {times / total:.0%}" for name, times in found.most_common(3)) if total else "-"
                verdict = "few" if total < common.FLOOR else "FITS" if found[start] == found.most_common(1)[0][1] else "no"
                one_verdict = "few" if sum(one.values()) < common.FLOOR else "FITS" if one[start] == one.most_common(1)[0][1] else "no"
                if total >= common.FLOOR and sum(one.values()) >= common.FLOOR:
                    judged += 1
                    fits_two += verdict == "FITS"
                    fits_one += one_verdict == "FITS"
                print(f"      ring {ring} [{' '.join(marks):6}] {words[0]:10} after -{signs[-2]}{signs[-1]:3} before {first:3}: wheel {start:3} | text ({total:4}): {top:30} {verdict:5} | one sign: {one_verdict}")
        print(f"      judged by both: two signs {fits_two} of {judged}, one sign {fits_one} of {judged}")


def conditional_information(rows: list[tuple[str, str, str, str]]) -> float:
    joint = Counter(rows)
    cell = Counter((last, first) for _, last, first, _ in rows)
    with_penult = Counter((penult, last, first) for penult, last, first, _ in rows)
    with_start = Counter((last, first, start) for _, last, first, start in rows)
    total = len(rows)
    value = 0.0
    for (penult, last, first, start), times in joint.items():
        value += times / total * math.log2(times * cell[last, first] / (with_penult[penult, last, first] * with_start[last, first, start]))
    return value


def loose_sign() -> None:
    print("\nB LOOSE SIGN in running text (hands 1, 2, 3; raw words, free forms merged)")
    starts = common.seam_table("123")
    as_end = Counter()
    judged = Counter()
    bare_next = Counter()
    seen = Counter()
    longer = [0, 0, 0, 0]
    for paragraph in corpus.paragraph_tokens(hands="123"):
        for line in paragraph:
            words = [common.glyphs(part) for token in line if token.noise == "-" for part in token.written.split()]
            for before, word in zip(words, words[1:]):
                if len(word) < 2:
                    continue
                start, first = common.shape(word)
                fits = common.told(starts, before[-1], "".join(word))[4]
                if len(before) == 1:
                    sign = before[0]
                    seen[sign] += 1
                    bare_next[sign] += start == "nic"
                    if fits is not None:
                        judged[sign] += 1
                        as_end[sign] += fits
                else:
                    longer[0] += 1
                    longer[1] += start == "nic"
                    if fits is not None:
                        longer[2] += 1
                        longer[3] += fits
    print(f"   after a word of two glyphs or more: next word carries the commonest start {longer[3]} of {longer[2]} = {longer[3] / longer[2]:.0%}; next word has no start {longer[1] / longer[0]:.0%}")
    total_fits = sum(as_end.values())
    total_judged = sum(judged.values())
    print(f"   after a single glyph: next word carries the commonest start after that glyph as an end {total_fits} of {total_judged} = {total_fits / total_judged:.0%}; next word has no start {sum(bare_next.values()) / sum(seen.values()):.0%}")
    for sign, times in seen.most_common(12):
        share = f"{as_end[sign]} of {judged[sign]}" if judged[sign] else "-"
        print(f"      {sign:3} {times:4} times: as an end {share:12} next word without a start {bare_next[sign] / times:.0%}")


def other_rings(rng: random.Random) -> None:
    print("\nC OTHER RINGS")
    starts = common.seam_table("123")
    rings: dict[tuple[str, str], list[tuple[str, ...]]] = {}
    for token in corpus.tokens():
        if token.kind == "C" and token.noise == "-" and token.page != "f57v":
            for part in token.written.split():
                rings.setdefault((token.page, token.locus), []).append(common.glyphs(part))
    for label, kept in (("all ring texts but f57v", None), ("f67v1", "f67v1"), ("f68v1", "f68v1"), ("f85r2", "f85r2")):
        lines = [words for (page, _), words in rings.items() if kept is None or page == kept]
        real, judged = carried(lines, starts)
        dealt = []
        for _ in range(SHUFFLES if kept else 200):
            dealt.append(carried([rng.sample(words, len(words)) for words in lines], starts)[0])
        mean = sum(dealt) / len(dealt)
        print(f"   {label}: {real} of {judged} = {real / max(judged, 1):.0%} carry the commonest start of their place; shuffled {mean:.1f} on average, as many in {sum(value >= real for value in dealt)} of {len(dealt)}")
    own: dict[tuple[str, str], Counter] = {}
    for words in rings.values():
        for before, word in zip(words, words[1:]):
            if len(before) > 1 and len(word) > 1:
                start, first = common.shape(word)
                own.setdefault((before[-1], first), Counter())[start] += 1
    print("   what the ring texts themselves put, against the paragraphs:")
    for cell in (("y", "k"), ("n", "k"), ("r", "k"), ("l", "k"), ("y", "a"), ("r", "a"), ("o", "l"), ("y", "ch")):
        ring, text = own.get(cell, Counter()), starts.get(cell, Counter())
        print(f"      after -{cell[0]} before {cell[1]:2}: rings ({sum(ring.values()):3}) " + ", ".join(f"{name} {times / sum(ring.values()):.0%}" for name, times in ring.most_common(3)) + f"   | paragraphs ({sum(text.values())}) " + ", ".join(f"{name} {times / sum(text.values()):.0%}" for name, times in text.most_common(3)))


def carried(lines: list[list[tuple[str, ...]]], starts: dict) -> tuple[int, int]:
    fits = judged = 0
    for line in lines:
        for before, word in zip(line, line[1:]):
            if len(before) < 2 or len(word) < 2:
                continue
            start, first = common.shape(word)
            found = starts.get((before[-1], first), Counter())
            if sum(found.values()) >= common.FLOOR:
                judged += 1
                fits += found.most_common(1)[0][0] == start
    return fits, judged


if __name__ == "__main__":
    main()
