"""
The tall signs of the wheel of f57v: where each stands, what stands with it, and the readings of the wheel
tried for the regularity of the tall signs.

Signs     Every tall sign of rings 1, 3, 4, of the row and of the centre, with the angle of its legs read off
          enlarged cut-outs of the scan (zoom_*.jpg, centre_arcs.jpg of this folder; good to about half a
          degree). Ring 3 at 207 to 220 degrees is read tedar (the left leg carries a loop, as in tchor and
          otey beside it); the transliteration has kedar.
Loops     k and f have one loop, t and p two (t is k with a loop on the left leg, p is f with one).
Before    What stands right before the sign: the glyph before it in its item, or for a sign that starts an
          item or is a single mark the item before it on the ring.
Forced    A place where the text writes k whatever else: after l inside the word, after the start qo, and a
          sign that starts a word after a word ending in l (the shares from the text are printed). On the
          wheel k also follows r, d and sh; those are listed apart, the text has too few such places.

Printed   1 the table of signs; 2 the arcs: the signs of every band in order round the wheel and the number of
          changes of the loop, with the same signs dealt anew among their places (DEALS times) as information;
          3 what stands before k and before t; 4 l followed by a two-legged sign; 5 the rule of the text
          "after -l fewer tall signs, after -n and -y more" read on the wheel through the groups of marks and
          through neighbouring words; 6 rays that cross two tall signs; 7 ring 4 as four rows of nine cells;
          8 the row: which tall sign is nearer to every place.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import json
import random
import corpus
import metrics
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
PACK = HERE.parent.parent / "isolog" / "pack.json"
DEALS = 5000
REACH = 3.0
LOOPS = {"k": 1, "f": 1, "t": 2, "p": 2, "cfh": 1}
LEGS = {"k": 2, "t": 2, "f": 1, "p": 1, "cfh": 1}
TALL = ("k", "t", "p", "f")
SIGNS = (
    ("ring1", 5, "okees", "k", 345.8),
    ("ring1", 8, "soefchees", "f", 2.8),
    ("ring1", 12, "okey", "k", 24.0),
    ("ring1", 13, "defo", "f", 33.5),
    ("ring1", 14, "f", "f", 38.3),
    ("ring1", 16, "rkedam", "k", 46.2),
    ("ring1", 18, "ofol", "f", 64.5),
    ("ring1", 21, "yty", "t", 92.0),
    ("ring1", 25, "otey", "t", 116.8),
    ("ring1", 27, "dkals", "k", 135.8),
    ("ring1", 28, "oty", "t", 145.8),
    ("ring1", 29, "pchchy", "p", 150.5),
    ("ring1", 32, "opaiin", "p", 168.5),
    ("ring1", 34, "karody", "k", 183.6),
    ("ring1", 37, "okeey", "k", 204.8),
    ("ring1", 39, "qokar", "k", 227.2),
    ("ring1", 40, "okal", "k", 235.4),
    ("ring1", 41, "okal", "k", 242.4),
    ("ring1", 45, "shkeal", "k", 263.2),
    ("ring1", 48, "k", "k", 285.3),
    ("ring3", 1, "otey", "t", 320.8),
    ("ring3", 2, "ofchey", "f", 333.0),
    ("ring3", 6, "okeeod", "k", 11.2),
    ("ring3", 9, "lkeeol", "k", 36.8),
    ("ring3", 10, "dkedar", "k", 53.4),
    ("ring3", 11, "yf", "f", 71.8),
    ("ring3", 16, "k", "k", 125.6),
    ("ring3", 17, "eeety", "t", 138.0),
    ("ring3", 21, "tchor", "t", 184.0),
    ("ring3", 23, "tedar", "t", 209.1),
    ("ring3", 28, "otal", "t", 270.5),
    ("ring4", 9, "f", "f", 16.0),
    ("ring4", 13, "k", "k", 46.3),
    ("ring4", 22, "t", "t", 121.0),
    ("ring4", 28, "teodar", "t", 177.8),
    ("ring4", 29, "otodal", "t", 208.0),
    ("ring4", 30, "sheky", "k", 240.0),
    ("ring4", 31, "oteeody", "t", 254.4),
    ("arcs", 0, "otodaram", "t", 48.5),
    ("arcs", 1, "oparairdly", "p", 127.0),
    ("arcs", 2, "olkeedal", "k", 207.0),
    ("arcs", 3, "otardaly", "t", 261.0),
    ("spokes", 0, "arkaldy", "k", 330.0),
    ("spokes", 1, "okeely", "k", 135.0),
    ("spokes", 2, "ocfhor", "cfh", 222.0),
    ("spokes", 3, "okear", "k", 226.0),
)
FORCING_TEXT = ("l", "qo")
FORCING_WHEEL = ("r", "d", "sh")
SAID = {"ring1": "ring 1", "ring3": "ring 3", "ring4": "ring 4", "row": "row, place 9", "arcs": "centre, arcs", "spokes": "centre, spokes"}


def main() -> None:
    rng = random.Random(1)
    pack = json.loads(PACK.read_text())
    pack["ring3"][23]["text"] = "tedar"
    signs = [described(pack, *sign) for sign in SIGNS]
    signs += [{"band": "row", "item": item["sign"], "kind": item["sign"], "angle": item["middle"], "before": "", "state": "free", "place": 9, "quarter": item["quarter"] + 1, "by_count": item["quarter"] + 1} for item in pack["row"] if item["place"] == 8]

    print("##### 1. the tall signs of the wheel\n")
    print("band            item        sign  loops  angle   before        state            row place / quarter   quarter by count")
    for sign in signs:
        print(f"{SAID[sign['band']]:<15} {sign['item']:<11} {sign['kind']:<5} {LOOPS[sign['kind']]:<6} {sign['angle']:6.1f}  {sign['before']:<13} {sign['state']:<16} {sign['place']:>4} / {sign['quarter']:<14} {sign['by_count']}")

    print("\n##### 2. the arcs: signs of a band in order round the wheel, 1 = one loop (k, f), 2 = two loops (t, p); brackets = forced k\n")
    for band in ("ring1", "ring3", "ring4", "row", "arcs", "spokes"):
        own = sorted((sign for sign in signs if sign["band"] == band), key=lambda sign: (sign["angle"] - 300) % 360)
        for name, kept in (("all signs", own), ("free signs", [sign for sign in own if sign["state"] == "free"])):
            states = [LOOPS[sign["kind"]] for sign in kept]
            changed = changes(states)
            fewer = sum(1 for _ in range(DEALS) if changes(rng.sample(states, len(states))) <= changed)
            run = " ".join(f"{sign['kind']}@{sign['angle']:.0f}" if sign["state"] == "free" else f"[{sign['kind']}@{sign['angle']:.0f}]" for sign in kept)
            print(f"  {SAID[band]:<15} {name:<10} {len(states):2} signs, {states.count(2)} with two loops, changes round the wheel {changed}; as few with the loops dealt anew: {fewer} of {DEALS}")
            print(f"      {run}")
    free = [sign for sign in signs if sign["state"] == "free" and sign["band"] in ("ring1", "ring3", "ring4", "row")]
    print(f"\n  free signs of rings 1, 3, 4 and place 9 of the row: {len(free)}; with two loops {sum(1 for sign in free if LOOPS[sign['kind']] == 2)}")
    print("  two-loop arc of every band (first to last sign with two loops, clockwise) and what else stands in it:")
    for band, (start, end) in (("ring1", (92.0, 168.5)), ("ring3", (138.0, 320.8)), ("ring4", (121.0, 254.4)), ("row", (175.2, 254.9))):
        inside = [sign for sign in signs if sign["band"] == band and (sign["angle"] - start) % 360 <= (end - start) % 360]
        print(f"    {SAID[band]:<13} {start:5.1f} to {end:5.1f}: " + " ".join(f"{sign['item']}({sign['kind']}{'' if sign['state'] == 'free' else ', ' + sign['state']})" for sign in sorted(inside, key=lambda sign: (sign["angle"] - start) % 360)))

    print("\n##### 3. what stands before k and before t (two-legged signs), wheel and text\n")
    table = Counter((sign["before_class"], sign["kind"]) for sign in signs if sign["band"] != "row" and LEGS[sign["kind"]] == 2)
    for key in sorted({key for key, _ in table}, key=lambda key: -(table[key, "k"] + table[key, "t"])):
        items = ", ".join(sign["item"] for sign in signs if sign["band"] != "row" and LEGS[sign["kind"]] == 2 and sign["before_class"] == key)
        print(f"  wheel, after {key:<12} k {table[key, 'k']:2}  t {table[key, 't']:2}   ({items})")
    text_before()

    print("\n##### 4. l followed at once by a two-legged sign on the wheel\n")
    for name in ("ring1", "ring3", "ring4"):
        items = pack[name]
        for one, other in zip(items, items[1:] + items[:1]):
            first, second = glyphs(one["text"]), glyphs(other["text"])
            if first[-1] == "l" and second[0] in ("k", "t"):
                print(f"  {SAID[name]}: {one['text']} then {other['text']} ({one['middle']:.0f} and {other['middle']:.0f} degrees): {second[0]}")
        for item in items:
            found = glyphs(item["text"])
            for place in range(1, len(found)):
                if found[place - 1] == "l" and found[place] in ("k", "t"):
                    print(f"  {SAID[name]}: inside {item['text']} ({item['middle']:.0f} degrees): {found[place]}")
    print("  centre: inside olkeedal (arc, 207 degrees): k")

    print("\n##### 5. 'after -l fewer tall signs, after -n and -y more' read on the wheel\n")
    seam_readings(pack)

    print("\n##### 6. rays that cross two tall signs of different bands (legs within 3 degrees)\n")
    on_rings = [sign for sign in signs if sign["band"] in ("ring1", "ring3", "ring4", "row", "arcs")] + row_tall(pack)
    pairs = Counter()
    for number, one in enumerate(on_rings):
        for other in on_rings[number + 1 :]:
            if one["band"] != other["band"] and apart(one["angle"], other["angle"]) <= REACH:
                same = LOOPS[one["kind"]] == LOOPS[other["kind"]]
                pairs[same] += 1
                print(f"  {one['angle']:5.1f}  {SAID.get(one['band'], one['band']):<13} {one['item']:<10} {one['kind']:<3} | {SAID.get(other['band'], other['band']):<13} {other['item']:<10} {other['kind']:<3} at {other['angle']:5.1f}   {'same number of loops' if same else 'one loop against two'}")
    print(f"  same number of loops {pairs[True]}, different {pairs[False]}")

    print("\n##### 7. ring 4 as four rows of nine cells (quarters by count; the fourth row ends at the start bar)\n")
    for quarter in range(4):
        print("  " + "".join(f"{item['text']:<9}" for item in pack["ring4"][quarter * 9 : quarter * 9 + 9]))

    print("\n##### 8. the row as a circle of 17: places to k (ahead) and to t (behind) from every sign; share of t after that glyph inside words of the text\n")
    text = text_shares()
    row = [item["sign"] for item in pack["row"][:17]]
    for place, sign in enumerate(row, start=1):
        to_k = (7 - place) % 17
        from_t = (place - 11) % 17
        nearer = "k" if min(to_k, 17 - to_k) < min(from_t, 17 - from_t) else "t" if min(to_k, 17 - to_k) > min(from_t, 17 - from_t) else "either"
        shown = sign.replace("?", "").replace("169v", "169")
        seen = "  ".join(f"hand {hand}: t {t} of {both}" for hand, (t, both) in text.get(shown, {}).items() if both)
        print(f"  {place:2} {sign:<5} k is {min(to_k, 17 - to_k)} places away, t is {min(from_t, 17 - from_t)}: nearer {nearer:<7} {seen}")


def described(pack: dict, band: str, index: int, item: str, kind: str, angle: float) -> dict:
    found = glyphs(item)
    place = next(number for number, glyph in enumerate(found) if glyph == kind or (kind == "cfh" and glyph == "cfh"))
    if band in pack:
        items = pack[band]
        own = items[index]
        assert own["text"] == item, (band, index, own["text"], item)
        previous = items[index - 1]["text"]
        by_count = own["quarter_by_count_with_start_bar"] + 1
    else:
        previous, by_count = "", "-"
    if place:
        before = "".join(found[:place])
        before_class = "qo" if found[:place] == ("q", "o") else found[place - 1]
        state = "k forced (text)" if before_class in FORCING_TEXT else "k on the wheel" if before_class in FORCING_WHEEL else "free"
    else:
        before = f"<{previous}>"
        last = glyphs(previous)[-1] if previous else ""
        before_class = f"-{last}" if previous else "-"
        state = "k forced (text)" if last == "l" else "free"
    over = min(pack["row"], key=lambda sign: apart(sign["middle"], angle))
    return {"band": band, "item": item, "kind": kind, "angle": angle, "before": before, "before_class": before_class, "state": state, "place": over["place"] + 1, "quarter": over["quarter"] + 1, "by_count": by_count}


def row_tall(pack: dict) -> list[dict]:
    return [{"band": "row", "item": f"place {item['place'] + 1}", "kind": item["sign"], "angle": item["middle"]} for item in pack["row"] if item["sign"] in ("k", "t")]


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(corpus.glyphs_of(word, False)) if not word[0].isdigit() else (word,)


def changes(states: list[int]) -> int:
    return sum(1 for number, state in enumerate(states) if state != states[number - 1]) if len(set(states)) > 1 else 0


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def text_words(hand: str) -> list[list[tuple[str, ...]]]:
    return [[word for token in line for word in corpus.words_of(token, metrics.LAYERS["written"])] for paragraph in corpus.paragraph_tokens(hands=hand) for line in paragraph[1:]]


def text_shares() -> dict[str, dict[str, tuple[int, int]]]:
    out: dict[str, dict[str, tuple[int, int]]] = {}
    for hand in ("1", "2", "3"):
        table = Counter()
        for line in text_words(hand):
            for word in line[1:]:
                for place in range(1, len(word)):
                    if word[place] in ("k", "t"):
                        table[word[place - 1], word[place]] += 1
        for key in {key for key, _ in table}:
            out.setdefault(key, {})[hand] = (table[key, "t"], table[key, "k"] + table[key, "t"])
    return out


def text_before() -> None:
    for hand in ("1", "2", "3"):
        table = Counter()
        for line in text_words(hand):
            for number, word in enumerate(line):
                if not number:
                    continue

                for place, glyph in enumerate(word):
                    if glyph not in ("k", "t"):
                        continue

                    if place == 0:
                        key = "-" + line[number - 1][-1]
                    else:
                        key = "qo" if word[:place] == ("q", "o") else word[place - 1]
                    table[key, glyph] += 1
        keys = Counter()
        for (key, _), times in table.items():
            keys[key] += times
        print(f"  text, hand {hand} (k and t; a key with - is the end of the word before a sign that starts its word): " + "  ".join(f"{key} t {table[key, 't']}/{times}" for key, times in keys.most_common() if times >= 8))


def seam_readings(pack: dict) -> None:
    for name in ("ring1", "ring3", "ring4"):
        items = pack[name]
        after_marks, after_words = Counter(), Counter()
        shown_marks, shown_words = [], []
        for number, item in enumerate(items):
            following = items[(number + 1) % len(items)]
            if single(following["text"]) or following["kind"] != "word":
                continue

            tall = next((glyph for glyph in glyphs(following["text"]) if glyph in TALL), "")
            end = glyphs(item["text"])[-1]
            if item["kind"] != "word" or single(item["text"]):
                after_marks[end, bool(tall)] += 1
                shown_marks.append(f"[{item['text']}] {following['text']}:{tall or '-'}")
            else:
                after_words[end, bool(tall)] += 1
                shown_words.append(f"{item['text']} {following['text']}:{tall or '-'}")
        print(f"  {SAID[name]}, the last mark of a group as the end, the word after it (with its tall sign):")
        print("      " + "  ".join(shown_marks))
        print("      " + "  ".join(f"after {end}: tall {after_marks[end, True]} of {after_marks[end, True] + after_marks[end, False]}" for end in sorted({end for end, _ in after_marks})))
        print(f"  {SAID[name]}, a word and the word right after it:")
        print("      " + "  ".join(shown_words))
        print("      " + "  ".join(f"after -{end}: tall {after_words[end, True]} of {after_words[end, True] + after_words[end, False]}" for end in sorted({end for end, _ in after_words})))


def single(text: str) -> bool:
    return len(glyphs(text)) == 1


if __name__ == "__main__":
    main()
