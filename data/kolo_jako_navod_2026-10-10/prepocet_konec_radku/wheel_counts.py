"""
Second count of the wheel claims of the report 'konec_radku'. Items and angles: wheel_items.json (from the
virtual wheel of the project). Shares 'last in its line': text_counts (corpus tokens, as written).

Word = an item of rings 1, 3, 4 that the project reads as a word (ar of ring 4 and vs, ar, yf, vo are marks).
A word lies ON a seam when its ink covers the angle of the seam. Seam = middle of the blank between 172 of
one copy of the row and o of the next.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import sys
import json
import random
import itertools
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import text_counts

HERE = Path(__file__).parent
MARKS_READ_AS_WORDS = {"vs", "ar", "yf", "vo"}
RING4_WORDS = {"aiin", "dar", "teodar", "otodal", "sheky", "oteeody"}
LIQUID = ("l", "r", "m")
DEALS = 20000
FLOOR = 5


def main() -> None:
    data = json.loads((HERE / "wheel_items.json").read_text())
    rings = data["rings"]
    row = rings["prstenec2"]
    seams = [middle(row[place * 17 + 16]["end"], row[(place * 17 + 17) % 68]["start"]) for place in (3, 0, 1, 2)]
    print("seams of the row (bar first):", [round(s, 2) for s in seams])

    words = {name: [item for item in rings[name] if is_word(name, item)] for name in ("prstenec1", "prstenec3", "prstenec4")}
    print({name: len(found) for name, found in words.items()})

    print("\n== what covers each seam, and the nearest item before and after")
    for seam in seams:
        for name in ("prstenec1", "prstenec3", "prstenec4"):
            on = [item for item in rings[name] if covers(item, seam)]
            before = max((item for item in rings[name] if not covers(item, seam)), key=lambda item: -((seam - item["end"]) % 360))
            after = min((item for item in rings[name] if not covers(item, seam)), key=lambda item: (item["start"] - seam) % 360)
            print(f"seam {seam:6.1f} {name}: on {[said(item) for item in on]}; before {said(before)} ({(seam - before['end']) % 360:.2f} off); after {said(after)} ({(after['start'] - seam) % 360:.2f} off)")
        for arc in data["arcs"]:
            if (seam - arc["start"]) % 360 <= (arc["end"] - arc["start"]) % 360:
                print(f"seam {seam:6.1f} centre arc {arc['text']} {arc['start']}-{arc['end']}: from its start {(seam - arc['start']) % 360:.1f}, to its end {(arc['end'] - seam) % 360:.1f}")
        for text, heading in data["spokes"].items():
            if apart(heading, seam) <= 8:
                print(f"seam {seam:6.1f} centre spoke {text} heads to {heading} ({apart(heading, seam):.1f} off)")

    lines = text_counts.corpus_lines()
    shares = {}
    for word in dict.fromkeys(item["text"] for found in words.values() for item in found):
        shares[word] = share_of(lines, word)
    print("\n== share 'last in its line' of the words of ring 1 (word when it stands 5+ times, else family of its last two glyphs)")
    ring1 = words["prstenec1"]
    ranked = sorted(ring1, key=lambda item: -shares[item["text"]][0])
    for item in ranked:
        rate, how = shares[item["text"]]
        nearest = min(seams, key=lambda seam: reach(item, seam))
        print(f"{item['text']:10} {rate:6.1%} {how:22} {item['start']:7.2f}-{item['end']:7.2f}  nearest seam {nearest:6.1f}: {'ON' if covers(item, nearest) else f'{reach(item, nearest):.1f} off'}")

    on_seam = [item for item in ring1 if any(covers(item, seam) for seam in seams)]
    mean = sum(shares[item["text"]][0] for item in on_seam) / len(on_seam)
    print(f"\nwords of ring 1 ON a seam: {[item['text'] for item in on_seam]}, mean share {mean:.1%}")
    rates = [shares[item["text"]][0] for item in ring1]
    subsets = list(itertools.combinations(range(len(rates)), len(on_seam)))
    reached = sum(1 for subset in subsets if sum(rates[i] for i in subset) / len(subset) >= mean - 1e-12)
    print(f"exact: {reached} of {len(subsets)} choices of {len(on_seam)} word places reach it = {reached / len(subsets):.4%} = {reached / len(subsets) * DEALS:.0f} of {DEALS}")
    top = [item["text"] for item in ranked[:4]]
    print(f"top four by share: {top}")

    print("\n== the same with other rules for the share")
    for label, rule in (("word itself whenever it stands at all, else family", 1), ("family of the last two glyphs always", 10 ** 9), ("word when 3+ times", 3)):
        other = {item["text"]: share_of(lines, item["text"], rule) for item in ring1}
        order = sorted(ring1, key=lambda item: -other[item["text"]][0])
        print(f"{label}: " + ", ".join(f"{item['text']} {other[item['text']][0]:.0%}" for item in order[:7]))

    print("\n== ring 1 turned against the row by half a degree: how many of the four seams carry one of the top four words")
    counts = []
    for step in range(720):
        by = step * 0.5
        carried = 0
        for seam in seams:
            carried += any(covers(turned(item, by), seam) and item["text"] in top for item in ring1)
        counts.append(carried)
    print("turns with 0,1,2,3,4 seams carrying a top-four word:", [counts.count(k) for k in range(5)], "as drawn:", counts[0])
    best = [step * 0.5 for step, carried in enumerate(counts) if carried >= 3]
    print("turns with 3+:", best)
    means = []
    for step in range(720):
        by = step * 0.5
        found = [shares[item["text"]][0] for seam in seams for item in ring1 if covers(turned(item, by), seam)]
        means.append(sum(found) / 4)
    print(f"sum of shares of the words on the four seams / 4 (a seam with no word gives 0): as drawn {means[0]:.1%}; turns that reach it: {sum(1 for m in means if m >= means[0] - 1e-12)} of 720")

    print("\n== ring 3 and ring 4 words on the seams")
    for name in ("prstenec3", "prstenec4"):
        for item in words[name]:
            if any(covers(item, seam) for seam in seams):
                print(name, item["text"], f"{shares[item['text']][0]:.1%}", shares[item["text"]][1])
    ring3 = words["prstenec3"]
    on3 = [item for item in ring3 if any(covers(item, seam) for seam in seams)]
    mean3 = sum(shares[item["text"]][0] for item in on3) / len(on3)
    rates3 = [shares[item["text"]][0] for item in ring3]
    subsets3 = list(itertools.combinations(range(len(rates3)), len(on3)))
    reached3 = sum(1 for subset in subsets3 if sum(rates3[i] for i in subset) / len(subset) >= mean3 - 1e-12)
    print(f"ring 3 mean {mean3:.1%}; exact {reached3} of {len(subsets3)} = {reached3 / len(subsets3) * DEALS:.0f} of {DEALS}")

    print("\n== words in -am or -ly on the leaf and how far their ink and their END stand from the nearest seam")
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        for item in words[name]:
            if item["text"].endswith(("am", "ly", "ry", "om", "ls")):
                nearest = min(seams, key=lambda seam: reach(item, seam))
                print(f"{name} {item['text']:8} {item['start']:.1f}-{item['end']:.1f}: seam {nearest:.1f}, ink {reach(item, nearest):.1f} off, end {signed(item['end'], nearest):+.1f} from it")
    near = [item for item in ring1 if min(reach(item, seam) for seam in seams) <= 8]
    print(f"word places of ring 1 within 8 degrees of a seam: {len(near)} of {len(ring1)}: {[item['text'] for item in near]}")
    closing = [item for item in ring1 if item["text"].endswith(("am", "ly"))]
    print(f"words of ring 1 in -am or -ly: {[item['text'] for item in closing]}; exact chance all in those places: {hyper(len(ring1), len(near), len(closing)):.4%} = {hyper(len(ring1), len(near), len(closing)) * DEALS:.0f} of {DEALS}")
    on = [item for item in ring1 if any(covers(item, seam) for seam in seams)]
    ams = [item for item in ring1 if item["text"].endswith("am")]
    print(f"words of ring 1 in -am: {[item['text'] for item in ams]}; exact chance both ON a seam ({len(on)} places): {hyper(len(ring1), len(on), len(ams)):.4%} = {hyper(len(ring1), len(on), len(ams)) * DEALS:.0f} of {DEALS}")

    print("\n== quarters of the row: words ending in a + l, r, m (a word belongs to the quarter of the middle of its ink)")
    quarters = {name: [quarter_of(item, seams) for item in found] for name, found in words.items()}
    table = [[0, 0] for _ in range(4)]
    for name, found in words.items():
        for item, quarter in zip(found, quarters[name]):
            table[quarter][1] += 1
            table[quarter][0] += a_liquid(item["text"])
            if a_liquid(item["text"]):
                print(f"   quarter {quarter + 1} {name} {item['text']}")
    print("a + liquid / words per quarter:", table)
    for quarter in range(4):
        print(f"   quarter {quarter + 1}: " + " | ".join(" ".join(item["text"] for item, q in zip(found, quarters[name]) if q == quarter) for name, found in words.items()))
    exact = 1.0
    for name, found in words.items():
        places = sum(1 for q in quarters[name] if q == 0)
        liquid = sum(a_liquid(item["text"]) for item in found)
        exact *= hyper_none(len(found), liquid, places)
        print(f"   {name}: {len(found)} words, {liquid} a + liquid, {places} places in quarter 1: chance of none {hyper_none(len(found), liquid, places):.4f}")
    print(f"exact chance of none in quarter 1 with the words dealt anew inside their rings: {exact:.5f} = {exact * DEALS:.0f} of {DEALS}")
    rng = random.Random(57)
    none_first = none_any = 0
    for _ in range(DEALS):
        empty = [True] * 4
        for name, found in words.items():
            texts = [item["text"] for item in found]
            rng.shuffle(texts)
            for text, quarter in zip(texts, quarters[name]):
                if a_liquid(text):
                    empty[quarter] = False
        none_first += empty[0]
        none_any += any(empty)
    print(f"dealt {DEALS}: none in quarter 1 {none_first}; none in SOME quarter {none_any}")
    print("words of quarter 1 ending in -s:", [item["text"] for name, found in words.items() for item, q in zip(found, quarters[name]) if q == 0 and item["text"].endswith("s")])
    print("words ending in -s elsewhere:", [(item["text"], q + 1) for name, found in words.items() for item, q in zip(found, quarters[name]) if q != 0 and item["text"].endswith("s")])

    print("\n== ends in l, r, m on one ray, all items of rings 1, 3, 4 and the centre arcs")
    ends = []
    for depth, name in enumerate(("prstenec1", "prstenec3", "prstenec4")):
        for item in rings[name]:
            last = text_counts.glyph_tail(item["text"], 1)[0] if not item["text"].isdigit() else item["text"]
            if last in LIQUID:
                ends.append((depth, name, said(item), last, item["end"]))
    for arc in data["arcs"]:
        if arc["text"][-1] in LIQUID:
            ends.append((3, "centre", arc["text"], arc["text"][-1], float(arc["end"])))
    for limit in (1.5, 2.0, 3.5):
        pairs = [(one, other) for one, other in itertools.combinations(ends, 2) if one[0] != other[0] and apart(one[4], other[4]) <= limit + 1e-9]
        in_order = sum(1 for one, other in pairs if LIQUID.index(one[3]) == LIQUID.index(other[3]) + 1)
        same = sum(1 for one, other in pairs if one[3] == other[3])
        print(f"within {limit}: {len(pairs)} pairs; outer one step up (l r m) {in_order}; same letter {same}; other {len(pairs) - in_order - same}")
        for one, other in pairs:
            print(f"    {one[1]} {one[2]} ({one[3]} at {one[4]:.2f}) over {other[1]} {other[2]} ({other[3]} at {other[4]:.2f}), {apart(one[4], other[4]):.2f} apart")

    print("\n== inner disc (rings 3 and 4) turned by half a degree against ring 1: word ends meeting")
    outer = [item for item in words["prstenec1"]]
    inner = words["prstenec3"] + words["prstenec4"]
    for limit in (0.7, 0.71, 1.0):
        met = []
        for step in range(720):
            by = step * 0.5
            met.append(sum(1 for one in outer for other in inner if apart(one["end"], (other["end"] + by) % 360) <= limit + 1e-9))
        print(f"limit {limit}: as drawn {met[0]}, mean {sum(met) / 720:.2f}, turns with as many or more {sum(1 for m in met if m >= met[0])} of 720")
        if limit == 0.7:
            print("   as drawn:", [(one["text"], other["text"], round(apart(one["end"], other["end"]), 2)) for one in outer for other in inner if apart(one["end"], other["end"]) <= limit + 1e-9])
    for limit in (0.7, 1.0, 1.5):
        turns = [step * 0.5 for step in range(720) if any(apart(one["end"], (other["end"] + step * 0.5) % 360) <= limit + 1e-9 for one in outer if one["text"].endswith("am") for other in inner if other["text"].endswith("ar"))]
        print(f"a word in -am of ring 1 ending on the ray (within {limit}) where a word in -ar of the inner disc ends: {len(turns)} of 720 turns")
    turns = [step * 0.5 for step in range(720) if any(apart(one["end"], (other["end"] + step * 0.5) % 360) <= 0.7 + 1e-9 for one in outer if one["text"].endswith("am") for other in words["prstenec3"] if other["text"].endswith("edar"))]
    print(f"a word in -am of ring 1 ending over a word in -edar of ring 3 (within 0.7): {len(turns)} of 720 turns: {turns}")


def is_word(name: str, item: dict) -> bool:
    text = item["text"]
    if name == "prstenec4":
        return text in RING4_WORDS
    return len(text_counts.glyph_tail(text, 9)) > 1 and text not in MARKS_READ_AS_WORDS and not text[0].isdigit()


def said(item: dict) -> str:
    return f"{item['text']} {item['start']:.1f}-{item['end']:.1f}"


def middle(end: float, start: float) -> float:
    return (end + ((start - end) % 360) / 2) % 360


def covers(item: dict, angle: float) -> bool:
    return (angle - item["start"]) % 360 <= (item["end"] - item["start"]) % 360


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def signed(one: float, other: float) -> float:
    return (one - other + 180) % 360 - 180


def reach(item: dict, angle: float) -> float:
    return 0.0 if covers(item, angle) else min(apart(item["start"], angle), apart(item["end"], angle))


def turned(item: dict, by: float) -> dict:
    return {"text": item["text"], "start": (item["start"] + by) % 360, "end": (item["end"] + by) % 360}


def quarter_of(item: dict, seams: list[float]) -> int:
    mid = (item["start"] + ((item["end"] - item["start"]) % 360) / 2) % 360
    for quarter in range(4):
        if (mid - seams[quarter]) % 360 < (seams[(quarter + 1) % 4] - seams[quarter]) % 360:
            return quarter
    raise ValueError(item)


def a_liquid(text: str) -> bool:
    return text.endswith(("al", "ar", "am"))


def share_of(lines, word: str, floor: int = FLOOR) -> tuple[float, str]:
    last, _, total, _ = text_counts.family_count(lines, lambda w: w == word)
    if total >= floor:
        return last / total, f"word {last}/{total}"
    tail = text_counts.glyph_tail(word, 2)
    last, _, total, _ = text_counts.family_count(lines, lambda w: text_counts.glyph_tail(w, 2) == tail)
    return (last / total if total else 0.0), f"-{''.join(tail)} {last}/{total}"


def choose(n: int, k: int) -> int:
    out = 1
    for i in range(k):
        out = out * (n - i) // (i + 1)
    return out if 0 <= k <= n else 0


def hyper(places: int, marked: int, words: int) -> float:
    """
    The chance that all of some words fall into the marked places when the words are dealt into the places.
    """
    return choose(marked, words) / choose(places, words)


def hyper_none(words: int, liquid: int, places: int) -> float:
    return choose(words - liquid, places) / choose(words, places)


if __name__ == "__main__":
    main()
