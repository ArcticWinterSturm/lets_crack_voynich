"""
How often the counts of the play come out on a wheel whose words are dealt anew.

Dealing: inside each of rings 1, 3 and 4 the words (items of two and more glyphs that are not marks) are shuffled
among the places where words stand; marks stay where they are. DEALS times.

Counted on the real wheel and on every dealt one:
  A-circle     words standing right after a mark that carry the commonest start of the CIRCLE table (judged ones)
  A-paragraph  the same with the paragraph table of the model
  W-circle, W-paragraph   the same for words standing right after a word
  bare         the largest number of words beginning with a bare tall sign that fall into one quarter of the row
               (the quarter of a word is that of its first glyph; quarters of the row by its drawn starts)
  either       ring 1 only: words after a word that carry the commonest seam start (paragraph table) or a start
               the text gives more often at a line start than after that end

Run: python3 dealt_anew.py
"""

from __future__ import annotations

import json
import random
from collections import Counter

import seamlib as s

DEALS = 5000
SEED = 20261010
TALL = {"k", "p"}


def circle_table() -> dict:
    loci = json.loads((s.HERE / "loci_cache.json").read_text())
    starts: dict[tuple[str, str], Counter] = {}
    for row in loci:
        if row["kind"][0] not in "CR" or row["page"] == "f57v":
            continue
        words = [s.glyphs(word) for word in row["words"] if "?" not in word]
        for before, word in zip(words, words[1:]):
            if len(before) > 1 and len(word) > 1:
                start, first = s.shape(word)
                starts.setdefault((before[-1], first), Counter())[start] += 1
    return starts


def line_table(lines: list[dict]) -> dict[str, Counter]:
    table: dict[str, Counter] = {}
    for line in lines:
        if line["hand"] not in "123" or not line["raw"] or not line["line_in_paragraph"]:
            continue
        word = s.glyphs("".join(line["raw"][0]))
        if len(word) > 1:
            start, first = s.shape(word)
            table.setdefault(first, Counter())[start] += 1
    return table


def quarter_of(angle: float, starts: list[float]) -> int:
    offset = (angle - starts[0]) % 360
    bounds = [(start - starts[0]) % 360 for start in starts] + [360]
    return next(number for number in range(4) if bounds[number] <= offset < bounds[number + 1])


def main() -> None:
    lines = s.text_lines()
    paragraph = s.starts_table(lines, "123")
    circle = circle_table()
    at_line_start = line_table(lines)
    pack = s.wheel()
    rings = {name: pack[name] for name in ("ring1", "ring3", "ring4")}
    quarters = pack["row_quarter_starts"]

    def is_word(item: dict) -> bool:
        return item["kind"] == "word" and len(s.glyphs(item["text"])) > 1

    def measure(texts: dict[str, list[str]]) -> dict[str, int]:
        out = Counter()
        bare = Counter()
        for name, items in rings.items():
            words = texts[name]
            for place, item in enumerate(items):
                if not is_word(item):
                    continue
                word = s.glyphs(words[place])
                before_item = items[place - 1]
                before = s.glyphs(words[place - 1])
                kind = "W" if is_word(before_item) else "A"
                for table_name, table in (("circle", circle), ("paragraph", paragraph)):
                    ok = s.fits(table, before[-1], word)[0]
                    if ok is not None:
                        out[f"{kind}-{table_name} judged"] += 1
                        out[f"{kind}-{table_name}"] += ok
                if word[0] in TALL:
                    width = (item["end"] - item["start"]) % 360
                    bare[quarter_of((item["start"] + width / (2 * len(word))) % 360, quarters)] += 1
                if name == "ring1" and kind == "W":
                    ok, share, _, total = s.fits(paragraph, before[-1], word)
                    start, first = s.shape(word)
                    found = at_line_start.get(first, Counter())
                    line_share = found[start] / sum(found.values()) if sum(found.values()) >= s.FLOOR else 0
                    out["either"] += bool(ok) or line_share > (share if ok is not None else 0)
                    out["either judged"] += 1
        out["bare"] = max(bare.values()) if bare else 0
        out["bare all"] = sum(bare.values())
        return out

    real_texts = {name: [item["text"] for item in items] for name, items in rings.items()}
    real = measure(real_texts)
    print("real wheel:", dict(real))

    rng = random.Random(SEED)
    at_least = Counter()
    spreads: dict[str, Counter] = {}
    for _ in range(DEALS):
        texts = {}
        for name, items in rings.items():
            places = [place for place, item in enumerate(items) if is_word(item)]
            words = [items[place]["text"] for place in places]
            rng.shuffle(words)
            dealt = [item["text"] for item in items]
            for place, word in zip(places, words):
                dealt[place] = word
            texts[name] = dealt
        got = measure(texts)
        for key in ("A-circle", "A-paragraph", "W-circle", "W-paragraph", "bare", "either"):
            spreads.setdefault(key, Counter())[got[key]] += 1
            at_least[key] += got[key] >= real[key]
        ratio = got["A-circle"] == got["A-circle judged"] and got["A-circle judged"] >= real["A-circle judged"]
        at_least["A-circle all of at least as many"] += ratio
    for key in ("A-circle", "A-paragraph", "W-circle", "W-paragraph", "bare", "either"):
        mean = sum(value * times for value, times in spreads[key].items()) / DEALS
        print(f"{key:12} real {real[key]:2} (judged {real.get(key + ' judged', real.get('bare all', 0))}); dealt: mean {mean:.2f}, at least the real value in {at_least[key]} of {DEALS}; spread {sorted(spreads[key].items())}")
    print(f"A-circle: every judged word fits, with at least {real['A-circle judged']} judged: {at_least['A-circle all of at least as many']} of {DEALS}")


if __name__ == "__main__":
    main()
