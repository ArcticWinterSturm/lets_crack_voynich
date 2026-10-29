"""
Going round ring 3 and then ring 1 with the mark groups taken as rules that are switched on in the order
they stand. Each meaning of a group is undone on the words that follow it, and the result is printed and
checked: is the changed word now a word of the wheel, or a word the book writes at least three times?
The same count with the groups dealt anew among the group places says what chance gives.

Usage (from data/): rings_rules.py <folder of this script>
"""

from __future__ import annotations

import sys
import random
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel
import label_pages
from lines import GLYPHS

CENTRE = ["otodaram", "arkaldy", "otardaly", "oparairdly", "aralarar", "okeely", "olkeedal", "ocfhor", "okear", "dairal"]
DEALS = 300


def glyphs(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def loop() -> list[tuple[str, str, str]]:
    return [("3", i["kind"], i["text"]) for i in wheel.RING3] + [("1", i["kind"], i["text"]) for i in wheel.RING1]


def marks_of(text: str) -> list[str]:
    if text in ("172", "sh"):
        return [text]
    return list(glyphs(text))


def stretches(items: list[tuple[str, str, str]]) -> list[tuple[list[str], list[str]]]:
    """
    (marks of the group, words after it up to the next group); the words before the first group get no marks.
    """
    out: list[tuple[list[str], list[str]]] = [([], [])]
    fresh = False
    for _, kind, text in items:
        if kind == "mark":
            if not fresh:
                out.append(([], []))
                fresh = True
            out[-1][0].extend(marks_of(text))
        else:
            out[-1][1].append(text)
            fresh = False
    return out


def sub_forward(word, marks):
    table = {a: b for a, b in zip(marks, marks[1:])}
    return tuple(table.get(g, g) for g in word)


def sub_back(word, marks):
    table = {b: a for a, b in zip(marks, marks[1:])}
    return tuple(table.get(g, g) for g in word)


def swap(word, marks):
    if len(marks) < 2:
        return word
    table = dict(zip(marks, marks[1:] + marks[:1]))
    return tuple(table.get(g, g) for g in word)


def strip_ends(word, marks):
    out = list(word)
    if out and out[0] == marks[0]:
        out = out[1:]
    if out and out[-1] == marks[-1]:
        out = out[:-1]
    return tuple(out)


def strip_dress(word, marks):
    """
    The dressing of the two examples: first mark in front, o + the other mark behind.
    """
    out = list(word)
    other = [m for m in marks if m != "o"]
    if out and out[0] == marks[0]:
        out = out[1:]
    if len(out) >= 2 and out[-2] == "o" and other and out[-1] == other[-1]:
        out = out[:-2]
    return tuple(out)


def take_out(word, marks):
    return tuple(g for g in word if g not in marks)


MEANINGS = {
    "for X write Y, undone (Y back to X)": sub_back,
    "for Y write X, undone (X back to Y)": sub_forward,
    "X and Y swapped": swap,
    "X in front and Y behind, taken off": strip_ends,
    "first mark in front and o+mark behind, taken off": strip_dress,
    "X and Y taken out": take_out,
}


def score(parts, change, scope, wheel_words, book) -> tuple[int, int, int, list[str]]:
    changed = on_wheel = in_book = 0
    shown = []
    for marks, words in parts:
        if not marks:
            shown.append(" ".join(words))
            continue
        reach = words[:1] if scope == "next word" else words
        made = []
        for word in words:
            if word in reach:
                new = "".join(change(glyphs(word), marks))
            else:
                new = word
            if new != word:
                changed += 1
                hit_wheel = new in wheel_words and wheel_words[new] > 0
                hit_book = book.get(new, 0) >= 3
                on_wheel += hit_wheel
                in_book += hit_book
                made.append(f"{word}>{new or '-'}" + ("*" if hit_wheel else "") + ("+" if hit_book else ""))
            else:
                made.append(word)
        shown.append("[" + " ".join(marks) + "] " + " ".join(made))
    return changed, on_wheel, in_book, shown


def main() -> None:
    rng = random.Random(57)
    items = loop()
    parts = stretches(items)
    pages = label_pages.read()
    book = Counter("".join(w) for name, page in pages.items() if name != "f57v" for line in page.lines for w in line.words)
    wheel_words = Counter([t for _, k, t in items if k == "word"] + [i["text"] for i in wheel.RING4 if i["kind"] == "word"] + CENTRE)
    print(f"loop of {len(items)} items, {len(parts) - 1} groups; book vocabulary {len(book)} words outside f57v")
    originals = [w for _, words in parts for w in words]
    print(f"untouched: {sum(book.get(w, 0) >= 3 for w in originals)} of {len(originals)} ring words are words the book writes at least 3 times")
    for name, change in MEANINGS.items():
        for scope in ("next word", "all words to the next group"):
            changed, on_wheel, in_book, shown = score(parts, change, scope, wheel_words, book)
            groups = [marks for marks, _ in parts[1:]]
            worse_wheel = worse_book = 0
            mean_changed = mean_wheel = mean_book = 0.0
            for _ in range(DEALS):
                dealt = groups[:]
                rng.shuffle(dealt)
                again = [parts[0]] + [(m, words) for m, (_, words) in zip(dealt, parts[1:])]
                c, w, b, _ = score(again, change, scope, wheel_words, book)
                mean_changed += c / DEALS
                mean_wheel += w / DEALS
                mean_book += b / DEALS
                worse_wheel += w >= on_wheel
                worse_book += b >= in_book
            print(f"\n{name}; {scope}")
            print(f"  changed {changed} words (groups dealt anew: {mean_changed:.1f}); now a wheel word {on_wheel} (dealt {mean_wheel:.2f}, as many in {worse_wheel / DEALS:.2f} of deals); now a book word {in_book} (dealt {mean_book:.2f}, as many in {worse_book / DEALS:.2f})")
            for line in shown:
                print("    " + line)


if __name__ == "__main__":
    main()
