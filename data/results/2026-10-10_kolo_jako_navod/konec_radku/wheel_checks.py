"""
The end of a line looked for on the wheel of f57v: counts for the finds, each with the wheel dealt anew.

Looks   1  the four seams of the row (172 | o): what stands on each seam in rings 1, 3 and 4
        2  the words ending in am and in ly on ring 1 and the seams: the words dealt anew into the word
           places of the ring DEALS times
        3  ends of words on one ray: an end of a word of ring 1 and an end of a word of ring 3 or 4 within
           REACH degrees, as drawn and with the inner disc (rings 3 and 4) turned the whole way round
        4  the forms a line of hand 1 ends with, round each ring: the score of a word is the natural
           logarithm of "last word / inside" of the class of its ending in the text of hand 1
           (line_end_table_run.txt); quarters by count; the words dealt anew
        5  words ending in a and l, r or m by the quarter of the row they stand in, the words dealt anew

Run: python wheel_checks.py PACK
"""

from __future__ import annotations

import json
import math
import random
import argparse
from pathlib import Path

SEAMS = (304.3, 44.7, 134.1, 219.1)
NEAR = 8.0
REACH = 0.7
DEALS = 20000
HALF = 0.5
RATIO = {"am": 7.38, "om": 5.14, "ly": 2.08, "ry": 7.98, "al": 1.66, "ar": 1.29, "ol": 0.27, "or": 0.30, "ain": 1.45, "air": 0.61, "dy": 1.95, "edy": 1.21, "ey": 0.27, "y": 0.97, "o": 0.24, "s": 0.96, "d": 2.19, "l": 0.42, "r": 0.44}
ENDS = ("aiin", "aiir", "ain", "air", "edy", "am", "om", "ly", "ry", "al", "ar", "ol", "or", "dy", "ey", "y", "o", "s", "d", "l", "r")
CLASS = {"aiin": "ain", "aiir": "air"}


def main() -> None:
    parser = argparse.ArgumentParser(description="Counts on the wheel for the end of a line.")
    parser.add_argument("pack", type=Path)
    pack = json.loads(parser.parse_args().pack.read_text())
    rng = random.Random(57)

    at_seams(pack)
    closing_words_at_seams(pack, rng)
    ends_on_one_ray(pack)
    forms_round_the_ring(pack, rng)
    liquids_by_quarter(pack, rng)


def at_seams(pack: dict) -> None:
    print("1  the four seams of the row: the item on the seam, or the nearest item on each side with its gap in degrees")
    for seam in SEAMS:
        print(f"\n   seam {seam}°")
        for ring in ("ring1", "ring3", "ring4"):
            on = [item for item in pack[ring] if covers(item, seam)]
            if on:
                print(f"     {ring}: on the seam {on[0]['text']} ({on[0]['start']} to {on[0]['end']})")
                continue

            before = min(pack[ring], key=lambda item: turn(item["end"], seam))
            after = min(pack[ring], key=lambda item: turn(seam, item["start"]))
            print(f"     {ring}: {before['text']} ends {turn(before['end'], seam):.1f} before | {after['text']} starts {turn(seam, after['start']):.1f} after")


def closing_words_at_seams(pack: dict, rng: random.Random) -> None:
    print("\n2  ring 1: the words on am and ly and the seams of the row")
    words = [item for item in pack["ring1"] if item["kind"] == "word"]
    gaps = [seam_gap(item) for item in words]
    for item, gap in sorted(zip(words, gaps), key=lambda pair: pair[1])[:9]:
        print(f"     {item['text']:10} {gap:5.1f}° from a seam")
    texts = [item["text"] for item in words]
    on_seam = [gap == 0 for gap in gaps]
    near = [gap <= NEAR for gap in gaps]
    seen_am = sum(on for text, on in zip(texts, on_seam) if text.endswith("am"))
    seen_near = sum(close for text, close in zip(texts, near) if text.endswith(("am", "ly")))
    reached_am = reached_near = 0
    for _ in range(DEALS):
        dealt = rng.sample(texts, len(texts))
        reached_am += sum(on for text, on in zip(dealt, on_seam) if text.endswith("am")) >= seen_am
        reached_near += sum(close for text, close in zip(dealt, near) if text.endswith(("am", "ly"))) >= seen_near
    print(f"     words on am standing on a seam: {seen_am} of {sum(text.endswith('am') for text in texts)}; places on a seam {sum(on_seam)} of {len(words)}; reached by {reached_am} of {DEALS} deals")
    print(f"     words on am or ly within {NEAR}° of a seam: {seen_near} of {sum(text.endswith(('am', 'ly')) for text in texts)}; such places {sum(near)} of {len(words)}; reached by {reached_near} of {DEALS} deals")


def ends_on_one_ray(pack: dict) -> None:
    print(f"\n3  an end of a word of ring 1 and an end of a word of ring 3 or 4 within {REACH}°")
    outer = [item for item in pack["ring1"] if item["kind"] == "word"]
    inner = [dict(item, ring=ring) for ring in ("ring3", "ring4") for item in pack[ring] if item["kind"] == "word"]
    for one in outer:
        for other in inner:
            if apart(one["end"], other["end"]) <= REACH:
                print(f"     {one['text']:10} ends {one['end']:6.1f}   {other['ring']} {other['text']:9} ends {other['end']:6.1f}")
    counts = []
    steps = int(360 / HALF)
    for step in range(steps):
        by = step * HALF
        counts.append(sum(apart(one["end"], other["end"] + by) <= REACH for one in outer for other in inner))
    print(f"     as drawn {counts[0]}; inner disc turned by half a degree the whole way round: mean {sum(counts) / steps:.2f}, turns with at least {counts[0]}: {sum(count >= counts[0] for count in counts)} of {steps}")
    liquid = [(one, other) for one in outer for other in inner if apart(one["end"], other["end"]) <= REACH and one["text"][-1] in "lrm" and other["text"][-1] in "lrm"]
    print("     of these both ends l, r or m: " + "  ".join(f"{one['text']} over {other['text']}" for one, other in liquid))
    turns = sum(any(apart(one["end"], other["end"] + step * HALF) <= REACH and one["text"].endswith("am") and other["text"].endswith("ar") for one in outer for other in inner) for step in range(steps))
    print(f"     turns at which a word on am of ring 1 ends on the ray where a word on ar of the inner disc ends: {turns} of {steps}")


def forms_round_the_ring(pack: dict, rng: random.Random) -> None:
    print("\n4  forms a line of hand 1 ends with, round the ring: score = ln(last word / inside) of the class of the ending")
    for ring in ("ring1", "ring3"):
        words = [item for item in pack[ring] if item["kind"] == "word"]
        scores = [score_of(item["text"]) for item in words]
        quarters = [item["quarter_by_count"] for item in words]
        for quarter in range(4):
            here = [(item["text"], score) for item, score, where in zip(words, scores, quarters) if where == quarter]
            print(f"     {ring} quarter {quarter + 1}: mean {sum(score for _, score in here) / len(here):+.2f}   " + " ".join(f"{text}({score:+.1f})" for text, score in here))
        seen = slope(scores)
        seen_ends = edge_gap(scores, quarters)
        reached = reached_ends = 0
        for _ in range(DEALS):
            dealt = rng.sample(scores, len(scores))
            reached += slope(dealt) >= seen
            reached_ends += edge_gap(dealt, quarters) >= seen_ends
        print(f"     {ring}: slope of the score along the ring {seen:+.3f} per word, reached by {reached} of {DEALS} deals; last quarter minus first {seen_ends:+.2f}, reached by {reached_ends} of {DEALS} deals")


def liquids_by_quarter(pack: dict, rng: random.Random) -> None:
    print("\n5  words ending in a and l, r or m, by the quarter of the row they stand in (middle of the word)")
    rings = {ring: [item for item in pack[ring] if item["kind"] == "word"] for ring in ("ring1", "ring3", "ring4")}
    for quarter in range(4):
        here = [item["text"] for words in rings.values() for item in words if item["quarter_by_row_angle"] == quarter]
        liquid = [text for text in here if text.endswith(("al", "ar", "am"))]
        print(f"     quarter {quarter + 1}: {len(liquid)} of {len(here)}   {' '.join(liquid)}")
    seen = sum(item["text"].endswith(("al", "ar", "am")) for words in rings.values() for item in words if item["quarter_by_row_angle"] == 0)
    reached = 0
    for _ in range(DEALS):
        count = 0
        for words in rings.values():
            dealt = rng.sample([item["text"] for item in words], len(words))
            count += sum(text.endswith(("al", "ar", "am")) for text, item in zip(dealt, words) if item["quarter_by_row_angle"] == 0)
        reached += count <= seen
    print(f"     in the first quarter {seen}; words dealt anew inside their rings give so few in {reached} of {DEALS} deals")


def covers(item: dict, angle: float) -> bool:
    return turn(item["start"], angle) <= turn(item["start"], item["end"])


def turn(start: float, end: float) -> float:
    return (end - start) % 360


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def seam_gap(item: dict) -> float:
    if any(covers(item, seam) for seam in SEAMS):
        return 0.0

    return min(min(apart(item["start"], seam), apart(item["end"], seam)) for seam in SEAMS)


def score_of(text: str) -> float:
    ending = next(end for end in ENDS if text.endswith(end))
    return math.log(RATIO[CLASS.get(ending, ending)])


def slope(scores: list[float]) -> float:
    places = range(len(scores))
    mean_place, mean_score = sum(places) / len(scores), sum(scores) / len(scores)
    return sum((place - mean_place) * (score - mean_score) for place, score in zip(places, scores)) / sum((place - mean_place) ** 2 for place in places)


def edge_gap(scores: list[float], quarters: list[int]) -> float:
    first = [score for score, quarter in zip(scores, quarters) if quarter == 0]
    last = [score for score, quarter in zip(scores, quarters) if quarter == 3]
    return sum(last) / len(last) - sum(first) / len(first)


if __name__ == "__main__":
    main()
