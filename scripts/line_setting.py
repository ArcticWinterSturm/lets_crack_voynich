"""
Is there a setting of the device that changes with every line and is written nowhere?

RemoteFox, 10 Oct 2026: the leaf f66r has a sign before every line, and read as pairs they look like two parts
of the wheel turned against each other. If the wheel is set anew for every line, would the counts of the whole
book hide it: the table "last glyph of a word -> start of the next word" averaged over the settings?

The settings tried so far were all read from something written: the first glyph of the line (FAKTA A24, I42,
I57, I59), the place of the line in a cycle (I51), the page and the sheet (I50), a turn of the row against the
fourth ring free for every line (I80). A setting kept on the device and written nowhere needs the old test of
a cipher with several alphabets: two pieces written under one setting agree more often than two pieces written
under two. It needs no knowledge of the wheel, of its order, or of what the setting does.

Measure   Inner words of a line (the first and the last left out). For two places i < j of one line: how often
          the two words agree in a feature, against how often the word at place i agrees with the word at the
          same place j of another line of the same page ("other lines"), and of the line just above or below
          ("next line"). The places are the same on both sides, so what the place in the line does to a word
          cancels. By the distance j - i, from 1 to REACH; "far" is FAR and more, where the echo of a core
          (FAKTA F6) has died out. A setting of the line lifts the agreement inside the line by the same
          amount at every distance; an echo lifts it next to the word and fades. A text that changes slowly
          down the page lifts the line and the lines next to it alike, so the difference that tells a setting
          of the line from such a drift is "same line minus next line"; "next line minus other lines" is the
          drift itself.
Features  The word, its beginning, core and ending (word_parts), its first glyph. And the seam read as a
          table: the beginning (and the first glyph) of a word, compared only between words that stand after
          the same last glyph. If the seam were set anew for every line, two words after the same last glyph
          would begin alike inside a line and otherwise across lines.
Null      The words of every place dealt anew among the lines of the page that have that place (SHUFFLES
          times): the page, the place and the pairs of the seam stay, the line a word stands in goes. z is
          the difference from the mean of the dealt texts in their standard deviations.
Planted   The text dealt anew (nothing of a line left), and then every line given a setting: the values of
          the feature stand on a ring by their frequency and the line writes each one moved by its setting.
          Two devices: a wheel of WHEEL places set at random for every line, and a weak one that stands at
          its default in half of the lines and one or two places off in the rest. In all words of the line,
          in half and in a quarter. DRAWS draws of each; the mean and the lowest are printed, against the
          other lines and against the next line.
Predicted before the first run: in hands 2 and 3 the far difference of every feature within two deviations
          of the dealt texts, the near one above them for the word, the core and the ending (echo, colour of
          the place); the seam the same table in every line (nothing at any distance); the planted wheel of
          17 seen in all three shares, the weak device at least in all words. (The comparison with the next
          line was added after a trial run of one text with six dealings showed the next line agreeing as
          often as the line itself; nothing was predicted for it.)
Text      Six forms; hands 2 and 3 together, and hand 1. Free variants merged (t as k, f as p, sh as ch, cth
          as ckh, cfh as cph). First lines of paragraphs left out; they keep their number, so the lines
          around them are not neighbours.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/line_setting.py > line_setting_run.txt
"""

from __future__ import annotations

import random
import corpus
import metrics
import statistics
import word_parts
from collections import Counter
from multiprocessing import Pool

REACH = 8
FAR = 4
SHUFFLES = 300
DRAWS = 5
WHEEL = 17
WORKERS = 3
HANDS = ("23", "1")
SHARES = (1.0, 0.5, 0.25)
SIDES = ("other lines", "next line")
COMPARED = (("same line", "other lines"), ("same line", "next line"), ("next line", "other lines"))

Word = tuple[str, ...]
Unit = tuple[object, object]
Page = list[list[Unit]]


def main() -> None:
    jobs = [(stack, hands) for stack in metrics.STACKS for hands in HANDS]
    with Pool(WORKERS) as pool:
        for block in pool.imap(report, jobs):
            print(block, flush=True)


def report(job: tuple[str, str]) -> str:
    stack, hands = job
    rng = random.Random(f"{stack} {hands}")
    text = lines_by_page(stack, hands)
    lines = sum(len(line) > 2 for page in text for line in page)
    out = [f"\n##### {stack}, hands {hands}: {len(text)} pages, {lines} lines with inner words"]
    for name, feature in FEATURES.items():
        pages = [[units_of(line, feature) for line in page] for page in text]
        out.extend(feature_report(name, pages, rng))
    return "\n".join(out)


def lines_by_page(stack: str, hands: str) -> list[list[list[Word]]]:
    layers = metrics.LAYERS[stack] + ("merged",)
    pages: dict[str, list[list[Word]]] = {}
    for paragraph in corpus.paragraph_tokens(hands=hands):
        for number, line in enumerate(paragraph):
            words = [word for token in line for word in corpus.words_of(token, layers)]
            pages.setdefault(line[0].page, []).append(words if number else [])
    return list(pages.values())


def units_of(line: list[Word], feature) -> list[Unit]:
    return [feature(before, word) for before, word in zip(line, line[1:-1])]


def feature_report(name: str, pages: list[Page], rng: random.Random) -> list[str]:
    seen = coincidences(pages)
    dealt_texts = [coincidences(dealt(pages, rng)) for _ in range(SHUFFLES)]
    out = [f"\n  == {name}", "     distance   same line   other lines   next line      pairs"]
    for distance in range(1, REACH + 1):
        rates = "".join(f"{rate(seen[side][distance]):12.4f}" for side in ("same line", *SIDES))
        out.append(f"     {distance:8}{rates}{seen['same line'][distance][1]:11}")

    spans = {"near": (1, FAR - 1), "far": (FAR, REACH)}
    spread = {}
    for span, (low, high) in spans.items():
        for one, other in COMPARED:
            drawn = [difference(tally, one, other, low, high) for tally in dealt_texts]
            spread[span, one, other] = (statistics.mean(drawn), statistics.stdev(drawn))
            value = difference(seen, one, other, low, high)
            out.append(f"     {span} ({low} to {high}), {one} minus {other}: {value:+.4f}  {in_deviations(value, spread[span, one, other])}")

    ring = [value for value, _ in Counter(unit[1] for page in pages for line in page for unit in line).most_common()]
    for device, setting in DEVICES.items():
        for share in SHARES:
            drawn = [coincidences(with_setting(pages, ring, setting, share, rng)) for _ in range(DRAWS)]
            shown = []
            for other in SIDES:
                values = [difference(tally, "same line", other, FAR, REACH) for tally in drawn]
                mean, deviation = spread["far", "same line", other]
                shown.append(f"minus {other} {statistics.mean(values):+.4f} (z {(statistics.mean(values) - mean) / deviation:+.1f}, lowest {(min(values) - mean) / deviation:+.1f})")
            out.append(f"     planted {device}, {share:.0%} of the words, far: same line {'; '.join(shown)}")
    return out


def coincidences(pages: list[Page]) -> dict[str, dict[int, list[int]]]:
    """
    For every distance the agreements and the pairs: of two places of one line, of a place with the same later
    place of the other lines of the page, and of the lines next to it. Only units with the same key are a pair.
    """
    tally = {side: {distance: [0, 0] for distance in range(1, REACH + 1)} for side in ("same line", *SIDES)}
    for page in pages:
        places = units_by_place(page)
        for number, line in enumerate(page):
            neighbours = [page[n] for n in (number - 1, number + 1) if 0 <= n < len(page)]
            for i, first in enumerate(line):
                for j in range(i + 1, min(i + REACH + 1, len(line))):
                    second = line[j]
                    distance = j - i
                    alike = second[0] == first[0]
                    if alike:
                        tally["same line"][distance][0] += second[1] == first[1]
                        tally["same line"][distance][1] += 1

                    units, keys = places[j]
                    tally["other lines"][distance][0] += units[first] - (second == first)
                    tally["other lines"][distance][1] += keys[first[0]] - alike
                    for neighbour in neighbours:
                        if j < len(neighbour) and neighbour[j][0] == first[0]:
                            tally["next line"][distance][0] += neighbour[j][1] == first[1]
                            tally["next line"][distance][1] += 1
    return tally


def units_by_place(page: Page) -> list[tuple[Counter, Counter]]:
    longest = max(map(len, page), default=0)
    places = [(Counter(), Counter()) for _ in range(longest)]
    for line in page:
        for (units, keys), unit in zip(places, line):
            units[unit] += 1
            keys[unit[0]] += 1
    return places


def dealt(pages: list[Page], rng: random.Random) -> list[Page]:
    out = []
    for page in pages:
        lines = [list(line) for line in page]
        for place in range(max(map(len, lines), default=0)):
            holders = [line for line in lines if len(line) > place]
            units = [line[place] for line in holders]
            rng.shuffle(units)
            for line, unit in zip(holders, units):
                line[place] = unit
        out.append(lines)
    return out


def with_setting(pages: list[Page], ring: list[object], setting, share: float, rng: random.Random) -> list[Page]:
    place = {value: number for number, value in enumerate(ring)}
    out = dealt(pages, rng)
    for page in out:
        for line in page:
            turn = setting(rng)
            for number, (key, value) in enumerate(line):
                if turn and rng.random() < share:
                    line[number] = (key, ring[(place[value] + turn) % len(ring)])
    return out


def rate(counted: list[int]) -> float:
    return counted[0] / counted[1] if counted[1] else float("nan")


def difference(tally: dict[str, dict[int, list[int]]], one: str, other: str, low: int, high: int) -> float:
    return pooled(tally[one], low, high) - pooled(tally[other], low, high)


def pooled(by_distance: dict[int, list[int]], low: int, high: int) -> float:
    agreed = sum(by_distance[distance][0] for distance in range(low, high + 1))
    pairs = sum(by_distance[distance][1] for distance in range(low, high + 1))
    return agreed / pairs if pairs else float("nan")


def in_deviations(value: float, spread: tuple[float, float]) -> str:
    mean, deviation = spread
    return f"(dealt {mean:+.4f} ± {deviation:.4f}, z {(value - mean) / deviation:+.1f})"


def wheel_set_at_random(rng: random.Random) -> int:
    return rng.randrange(WHEEL)


def default_and_a_step_or_two(rng: random.Random) -> int:
    return rng.choice((0, 0, 0, 0, -1, 1, -2, 2))


FEATURES = {
    "word": lambda before, word: (None, word),
    "beginning": lambda before, word: (None, word_parts.parts(word)[0]),
    "core": lambda before, word: (None, word_parts.parts(word)[1]),
    "ending": lambda before, word: (None, word_parts.parts(word)[2]),
    "first glyph": lambda before, word: (None, word[0]),
    "beginning, after the same last glyph": lambda before, word: (before[-1], word_parts.parts(word)[0]),
    "first glyph, after the same last glyph": lambda before, word: (before[-1], word[0]),
}
DEVICES = {"wheel of 17 set at random": wheel_set_at_random, "weak device (default in half of the lines)": default_and_a_step_or_two}


if __name__ == "__main__":
    main()
