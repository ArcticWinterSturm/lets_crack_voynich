"""
The opponent against variants 1 to 4 of the direction "latina": the counts "fits k of n" again, with code of
the opponent's own, and three checks of the finder's code.

  A  what each variant could write of the sample set (T1 column, T2 words after marks, T3 first line, the lines
     of f66r), counted anew from the items of the wheel;
  B  the same on wheels with the items dealt anew among the places of their ring: a count that does not move
     says nothing about where things stand on the wheel;
  C  variant 3 taken as a rule (marks in, word out) on the twenty items "marks and word" of T2, every fill;
  D  the finder's own function for the frame on his two examples (imported, nothing written to his folder);
  E  the play "marks as a setting of the disc": which daiin of ring 3 the finder's script takes.

Nothing is tested against chance.

Run from data/ with PYTHONPATH=../scripts:<this folder>:<the finder's folder> and PYTHONDONTWRITEBYTECODE=1
"""

from __future__ import annotations

import re
import random
import opwheel
import word_parts
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

COLUMN = ["rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral"]
COLUMN_SIGNS = {
    "rary": ("y", "o"),
    "sals": ("s", "sh"),
    "qor": ("y", "d", "o"),
    "dary": ("f", "169"),
    "ykeol": ("x", "air", "d"),
    "saly": ("sh", "y"),
    "salf": ("f", "f"),
    "fary": ("y", "o"),
    "qotesy": ("d", "s", "f"),
    "ykaly": ("c", "172"),
    "doly": ("x", "t"),
    "saiin": ("o", "195", "l"),
    "qokal": ("r", "t"),
    "qolsa": ("o", "x", "p"),
    "raral": ("d",),
}
MARKED = [
    (opwheel.THIRD, ("o", "d"), "okeeod", 0),
    (opwheel.THIRD, ("l", "o"), "lkeeol", 0),
    (opwheel.THIRD, ("yf",), "aros", 0),
    (opwheel.THIRD, ("s", "y"), "chedaiin", 0),
    (opwheel.THIRD, ("k",), "eeety", 0),
    (opwheel.THIRD, ("x",), "deeodal", 0),
    (opwheel.THIRD, ("vo",), "tchor", 0),
    (opwheel.THIRD, ("sh",), "kedar", 0),
    (opwheel.THIRD, ("172",), "daiin", 1),
    (opwheel.OUTER, ("v",), "saly", 0),
    (opwheel.OUTER, ("vs", "ar"), "okees", 0),
    (opwheel.OUTER, ("o", "d"), "soefchees", 0),
    (opwheel.OUTER, ("l", "g"), "sos", 0),
    (opwheel.OUTER, ("f", "o"), "rkedam", 0),
    (opwheel.OUTER, ("sh",), "ofol", 0),
    (opwheel.OUTER, ("s", "y"), "daiir", 0),
    (opwheel.OUTER, ("a", "r"), "opaiin", 0),
    (opwheel.OUTER, ("v", "r"), "okeey", 0),
    (opwheel.OUTER, ("d", "o", "l"), "shkeal", 0),
    (opwheel.OUTER, ("o", "k"), "sher", 0),
]
FIRST_LINE = ["pdaiin", "oteedy", "opchedy"]
EXTRA_SIGN = ("p", "t", "k", "f", "y", "d", "s")
OWN_ENDINGS = ("od", "os", "s", "m", "d", "o")
MARKS_OF_TWO = ("vs", "ar", "yf", "vo")
FILLS = ("kee", "keee", "ke", "")
ENDS_ALONE = ("y", "o", "aiin", "ar", "dar", "teodar", "otodal", "sheky", "oteeody")
SHUFFLES = 30
SEED = 20261009


def main() -> None:
    wheel = opwheel.drawn_wheel()
    leaf = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    words, firsts = [], set()
    for line in leaf:
        firsts.add(len(words))
        words += [word for word in line.words if "?" not in word]
    sets = (("T1 column", COLUMN, frozenset()), ("T2 after marks", [word for _, _, word, _ in MARKED], frozenset()), ("T3 first line", FIRST_LINE, frozenset({0})), (f"lines of f66r ({len(leaf)})", words, frozenset(firsts)))

    print("## A what each variant could write, counted anew")
    drawn = coverage(wheel, sets, loud=True)

    print()
    print(f"## B the same on {SHUFFLES} wheels with the items of rings 1, 3, 4 dealt anew among the places of their ring")
    rng = random.Random(SEED)
    moved = sum(coverage(opwheel.shuffled_wheel(rng), sets) != drawn for _ in range(SHUFFLES))
    print(f"  the counts differ from those of the drawn wheel on {moved} wheels of {SHUFFLES}")

    print()
    print("## C variant 3 as a rule on T2: the first mark in front, a fill, then o and the second mark (a mark that is an ending by itself goes without the o)")
    hits = []
    for name, marks, word, _ in MARKED:
        signs = [sign for mark in marks for sign in ({"yf": ("y", "f"), "vo": ("v", "o"), "vs": ("v", "s")}.get(mark, (mark,)))]
        made = {framed(signs[0], signs[1] if len(signs) > 1 else None, fill) for fill in FILLS}
        swapped = {framed(signs[0], signs[0], fill) for fill in FILLS} | ({framed(signs[1], signs[0], fill) for fill in FILLS} if len(signs) > 1 else set())
        said = "the rule" if word in made else ("only with the marks turned or doubled" if word in swapped else "no")
        hits.append(word in made)
        print(f"  ({' '.join(marks)}) {word:<10} the rule gives {' '.join(sorted(made))}:  {said}")
    print(f"  the rule gives the word that stands there on {sum(hits)} of {len(MARKED)}")

    print()
    print("## D the finder's own frame (v3_ram.wrapped) on his two examples")
    import v3_ram

    for marks, word in ((["o", "d"], "okeeod"), (["l", "o"], "lkeeol")):
        made = v3_ram.wrapped(marks, [0, 0])[0]
        print(f"  marks {' '.join(marks)}, first quarter: his frame writes {made}; on the wheel stands {word}: {'the same' if made == word else 'not the same'}")

    print()
    print("## E 'marks as a setting': which daiin of ring 3 the finder's script takes for the item (172) daiin")
    third = wheel.standing(opwheel.THIRD)
    places = [place for place, item in enumerate(third) if item.text == "daiin"]
    print("  ring 3 has daiin at " + " and ".join(f"{third[place].start:.1f} to {third[place].end:.1f} (after {third[place - 1].text})" for place in places) + "; next(...) takes the first, the item of T2 is the one after 172")


def cut(word: str) -> tuple[str, str]:
    """
    A word as body and ending: the cut of word_parts, and for a word with none of the sixteen endings one of OWN_ENDINGS.
    """
    prefix, core, ending = word_parts.split(tuple(GLYPHS.findall(word)))
    if ending:
        return "".join(prefix + core), "".join(ending)

    for own in OWN_ENDINGS:
        if word.endswith(own) and len(word) > len(own):
            return word[: -len(own)], own
    return word, ""


def is_word(text: str) -> bool:
    return not any(sign.isdigit() for sign in text) and len(GLYPHS.findall(text)) > 1 and text not in MARKS_OF_TWO


def spelled(word: str, stock: list[str]) -> bool:
    return not word or any(word.startswith(item) and spelled(word[len(item) :], stock) for item in stock)


def framed(first: str, second: str | None, fill: str) -> str:
    if second is None:
        return first + fill

    return first + fill + (second if second in ENDS_ALONE else "o" + second)


def coverage(wheel: virtual.Wheel, sets: tuple, loud: bool = False) -> list[tuple[int, ...]]:
    items = {name: [item.text for item in wheel.standing(name)] for name in opwheel.TEXT_RINGS}
    everything = set().union(*items.values())
    stock = sorted({text for text in items[opwheel.INNER] if text not in opwheel.NOT_WRITTEN}, key=len, reverse=True)
    signs = "|".join(re.escape(text) for text in stock)
    last = "|".join(re.escape(text) for text in ("y", "o", "aiin", "ar", "dar")) + "|o(?:" + signs + ")"
    shape = re.compile(rf"(?:{signs})(?:keee|kee|ke|)(?:{last})?")
    filled = re.compile(rf"(?:{signs})(?:keee|kee|ke)(?:{last})?")
    bodies: dict[str, set[str]] = {}
    for name in (opwheel.THIRD, opwheel.OUTER):
        for text in items[name]:
            if is_word(text):
                bodies.setdefault(cut(text)[0], set()).add(cut(text)[1])
    ends = {(cut(text)[1] if is_word(text) or text == "ar" else text) for text in stock} - {""}

    def can(word: str) -> tuple[bool, ...]:
        return (
            word in everything,
            spelled(word, stock),
            bool(shape.fullmatch(word)),
            bool(filled.fullmatch(word)),
            any(word.startswith(body) and (word[len(body) :] in ends or word[len(body) :] in own) for body, own in bodies.items()),
        )

    out = []
    for title, words, firsts in sets:
        counts = [0] * 5
        named: list[list[str]] = [[] for _ in range(5)]
        for place, word in enumerate(words):
            found = can(word)
            if place in firsts and word[:1] in EXTRA_SIGN and len(word) > 2:
                found = tuple(one or other for one, other in zip(found, can(word[1:])))
            for index, fits in enumerate(found):
                counts[index] += fits
                if fits:
                    named[index].append(word)
        out.append(tuple(counts))
        if loud:
            print(f"  {title}: {len(words)} words")
            for index, said in enumerate(("1 an item of the wheel", "2 spelled from ring 4", "3 the shape of a frame, any fill", "3 a frame with a fill that is not empty", "4 a body and an end")):
                print(f"      {said:<40} {counts[index]:>3}   {' '.join(dict.fromkeys(named[index]))[:110]}")
    return out


if __name__ == "__main__":
    main()
