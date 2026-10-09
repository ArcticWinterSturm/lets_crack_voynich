"""
Play, nothing measured against chance: three trials of the operations seen at the centre of f57v, done backwards
on the leaf f66r. Only "fits at k of n" is printed.

1. Unsewing: every long word of the lines of f66r (seven glyphs and more) cut at one place so that both parts
   stand as words of their own on the wheel (items of rings 1, 3, 4, the centre, dairal) or on the leaf.
2. The exchange of the liquids of two neighbours (otal daro -> otar daly): every pair of neighbours in a line where
   the first ends in a/o + l/r and the second is d + a/o + l/r (+ y/o); the pair with the liquids exchanged, and
   whether both new words stand on the leaf or on the wheel.
3. Twins: the fifteen words of the left column against the items of the wheel, literally and after the twins are
   merged (t->k, f->p, r->l, ee->e, e before d -> o, final y -> o, q taken off).

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

CENTRE = ("otodaram", "oparairdly", "olkeedal", "otardaly", "aralarar", "okeely", "ocfhor", "okear", "arkaldy", "dairal")
COLUMN = ("rary", "sals", "qor", "dary", "ykeol", "saly", "salf", "fary", "qotesy", "ykaly", "doly", "saiin", "qokal", "qolsa", "raral")
LONG = 7


def glyphs(word: str) -> list[str]:
    return GLYPHS.findall(word)


def twin(word: str) -> str:
    word = word.removeprefix("q")
    word = word.replace("t", "k").replace("f", "p").replace("r", "l")
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"e(?=d)", "o", word)
    return re.sub(r"y$", "o", word)


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    on_wheel = {item.text for name in ("prstenec1", "prstenec3", "prstenec4") for item in wheel.standing(name) if len(glyphs(item.text)) >= 2 and not item.text.isdigit()} | set(CENTRE)
    text = [line.words for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    on_leaf = {word for line in text for word in line} | set(COLUMN)
    alone = on_wheel | on_leaf

    print("1. UNSEWING: long words of the lines cut into two words that stand alone on the wheel or the leaf")
    long_words = sorted({word for line in text for word in line if len(glyphs(word)) >= LONG})
    cut = 0
    for word in long_words:
        parts = glyphs(word)
        found = [("".join(parts[:place]), "".join(parts[place:])) for place in range(2, len(parts) - 1) if "".join(parts[:place]) in alone and "".join(parts[place:]) in alone]
        if found:
            cut += 1
            said = "; ".join(f"{first}|{second}{' (wheel: ' + ' '.join(part for part in (first, second) if part in on_wheel) + ')' if first in on_wheel or second in on_wheel else ''}" for first, second in found)
            print(f"   {word:<14} {said}")
    print(f"   cut: {cut} of {len(long_words)} long words")

    print("\n2. LIQUIDS of two neighbours exchanged back")
    pairs = 0
    both = 0
    for line in text:
        for first, second in zip(line, line[1:]):
            head = re.fullmatch(r"(.*[ao])([lr])", first)
            tail = re.fullmatch(r"(d[ao])([lr])([yo]?)", second)
            if not head or not tail or head.group(2) == tail.group(2):
                continue
            pairs += 1
            new_first, new_second = head.group(1) + tail.group(2), tail.group(1) + head.group(2) + tail.group(3)
            known = new_first in alone and new_second in alone
            both += known
            print(f"   {first} {second}  ->  {new_first} {new_second}   {'both stand on the leaf or the wheel' if known else ''}")
    print(f"   pairs: {pairs}, of them both new words stand elsewhere: {both}")

    print("\n3. TWINS: the words of the column against the items of the wheel")
    merged: dict[str, list[str]] = {}
    for item in sorted(on_wheel):
        merged.setdefault(twin(item), []).append(item)
    literal = [word for word in COLUMN if word in on_wheel]
    twins = [(word, merged[twin(word)]) for word in COLUMN if word not in on_wheel and twin(word) in merged]
    inside = [(word, [item for item in on_wheel if twin(word) in twin(item) and len(twin(word)) >= 4]) for word in COLUMN]
    print(f"   literally on the wheel: {len(literal)} of {len(COLUMN)}: {' '.join(literal)}")
    print(f"   more after the twins are merged: {len(twins)}: {'; '.join(word + ' = ' + ' '.join(items) for word, items in twins)}")
    print("   inside an item after merging (four glyphs and more): " + "; ".join(f"{word} in {' '.join(items)}" for word, items in inside if items and word not in literal and word not in [twinned for twinned, _ in twins]))
    print("   the twin forms: " + " ".join(f"{word}>{twin(word)}" for word in COLUMN))


if __name__ == "__main__":
    main()
