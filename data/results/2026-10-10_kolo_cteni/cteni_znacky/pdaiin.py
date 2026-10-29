"""
The step on pdaiin, and the lines of the leaf read through the wheel sign by sign: what comes out.

Setting of a block: the turn of the inner disc (clockwise, degrees) at which every sign of the block on ring 4
stands under the next sign of the block on the row (report 'pary'; six blocks have one). A word is taken apart
into signs (aiin, ain, aiiin as the item aiin; ar, air, aiir as the item ar; a word that is an item of ring 4 is
one sign; p as f). Two readings are printed:
  inwards-out: the sign is found on ring 4 (every copy, the first from the start bar first) and the row sign
    standing over it at the setting is read;
  outwards-in: the sign is found on the row (all four copies) and the item of ring 4 standing under it is read.
A sign that is on neither ring is printed as a dot. The row cell is the one whose span holds the angle, else the
nearest one within half a row cell, else a dash.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import signs
import random
from collections import Counter

HALF_CELL = 2.65
SETTINGS = {"rary": 107.8, "qor": 351.6, "doly": 309.1, "qokal": 27.5, "qolsa": 32.5, "fary": 107.8}
GLYPHS = re.compile(r"aii*n|aii*r|ar|c[ktpf]h|ch|sh|i+|.")
ITEM_WORDS = ("dar", "teodar", "otodal", "sheky", "oteeody", "aiin", "ar")


def main() -> None:
    row = signs.row_cells()
    inner = signs.ring4_items()
    blocks = {block["column_word"]: block for block in signs.PACK["leaf_project"]}
    print("== the step on pdaiin (block rary, signs y o, inner disc turned 107.8 degrees clockwise) ==")
    for sign in taken_apart("pdaiin"):
        show(sign, SETTINGS["rary"], row, inner)

    print()
    print("== whole lines, first copy from the start bar, inwards-out (ring 4 > row) ==")
    for word, turn in SETTINGS.items():
        for line in blocks[word]["lines"]:
            if not line["words"]:
                continue

            read = [" ".join(over(sign, turn, row, inner)[0] if over(sign, turn, row, inner) else "." for sign in taken_apart(written)) for written in line["words"]]
            print(f"{line['locus']} block {word} sign {line['sign']} turn {turn}")
            print("   written: " + " | ".join(line["words"]))
            print("   read:    " + " | ".join(read))

    print()
    print("== the same lines outwards-in (row > ring 4), the four quarters of the row under one another ==")
    for word, turn in SETTINGS.items():
        for line in blocks[word]["lines"][:1]:
            if not line["words"]:
                continue

            print(f"{line['locus']} block {word} sign {line['sign']} turn {turn}")
            print("   written:   " + " | ".join(line["words"]))
            for quarter in range(4):
                read = [" ".join(under(sign, turn, quarter, row, inner) for sign in taken_apart(written)) for written in line["words"]]
                print(f"   quarter {quarter + 1}: " + " | ".join(read))

    one_speech(blocks, row, inner)


def one_speech(blocks: dict[str, dict], row: list[dict], inner: list[dict]) -> None:
    """
    If the settings are right, the lines of all blocks come out in one alphabet: the same row signs and pairs of
    row signs return from block to block. Measured by the share of equal pairs among all pairs of read signs
    (and of read neighbours inside a word), against the same lines read at random turns, one turn a block.
    """
    print()
    print("== do the blocks, each read at its own setting, come out as one speech? ==")
    rng = random.Random(20261010)
    words = {word: [written for line in blocks[word]["lines"] for written in line["words"]] for word in SETTINGS}
    observed = coincidence(words, SETTINGS, row, inner)
    same = coincidence(words, {word: 0.0 for word in SETTINGS}, row, inner)
    singles, doubles = [], []
    for _ in range(1000):
        turns = {word: rng.uniform(0, 360) for word in SETTINGS}
        turns["fary"] = turns["rary"]
        found = coincidence(words, turns, row, inner)
        singles.append(found[0])
        doubles.append(found[1])

    print(f"   signs read: equal pairs {observed[0]:.4f}; random turns {sum(singles) / 1000:.4f}, at least as many in {sum(s >= observed[0] for s in singles) / 1000:.3f}; one turn for all blocks {same[0]:.4f}")
    print(f"   neighbours read: equal pairs {observed[1]:.4f}; random turns {sum(doubles) / 1000:.4f}, at least as many in {sum(d >= observed[1] for d in doubles) / 1000:.3f}; one turn for all blocks {same[1]:.4f}")


def coincidence(words: dict[str, list[str]], turns: dict[str, float], row: list[dict], inner: list[dict]) -> tuple[float, float]:
    singles: Counter[str] = Counter()
    doubles: Counter[tuple[str, str]] = Counter()
    for word, written_words in words.items():
        table = {item["text"]: row_sign((item["middle"] + turns[word]) % 360, row) for item in reversed(inner)}
        for written in written_words:
            read = [table[sign] for sign in taken_apart(written) if sign in table and table[sign] != "-"]
            singles.update(read)
            doubles.update(zip(read, read[1:]))

    return share_equal(singles), share_equal(doubles)


def share_equal(counts: Counter) -> float:
    total = sum(counts.values())

    return sum(count * (count - 1) for count in counts.values()) / (total * (total - 1))


def taken_apart(written: str) -> list[str]:
    if written in ITEM_WORDS:
        return [written]

    parts = []
    for glyph in GLYPHS.findall(written):
        if re.fullmatch(r"aii*n", glyph):
            parts.append("aiin")
        elif re.fullmatch(r"aii*r|ar", glyph):
            parts.append("ar")
        else:
            parts.append("f" if glyph == "p" else glyph)

    return parts


def show(sign: str, turn: float, row: list[dict], inner: list[dict]) -> None:
    copies = [item for item in inner if item["text"] == sign]
    if not copies:
        print(f"   {sign}: not on ring 4")

    for item in copies:
        angle = (item["middle"] + turn) % 360
        print(f"   {sign}: ring 4 item {item['index'] + 1} at {item['middle']:.1f}, after the turn at {angle:.1f}: under row sign {row_sign(angle, row)}")

    cells = [cell for cell in row if cell["sign"].replace("169v", "169") in (sign, "p" if sign == "f" else sign)]
    for cell in cells:
        angle = (cell["middle"] - turn) % 360
        print(f"   {sign}: row quarter {cell['quarter'] + 1} at {cell['middle']:.1f}; under it on ring 4 (at {angle:.1f} of the inner disc): {inner_item(angle, inner)}")


def over(sign: str, turn: float, row: list[dict], inner: list[dict]) -> list[str]:
    return [row_sign((item["middle"] + turn) % 360, row) for item in inner if item["text"] == sign]


def under(sign: str, turn: float, quarter: int, row: list[dict], inner: list[dict]) -> str:
    cells = [cell for cell in row if cell["quarter"] == quarter and cell["sign"].replace("169v", "169") in (sign, "p" if sign == "f" else sign)]
    if not cells:
        return "."

    return inner_item((cells[0]["middle"] - turn) % 360, inner)


def row_sign(angle: float, row: list[dict]) -> str:
    for cell in row:
        if (angle - cell["start"]) % 360 <= (cell["end"] - cell["start"]) % 360:
            return cell["sign"]

    nearest = min(row, key=lambda cell: abs((angle - cell["middle"] + 180) % 360 - 180))
    if abs((angle - nearest["middle"] + 180) % 360 - 180) <= HALF_CELL:
        return nearest["sign"]

    return "-"


def inner_item(angle: float, inner: list[dict]) -> str:
    for item in inner:
        if (angle - item["start"]) % 360 <= (item["end"] - item["start"]) % 360:
            return item["text"]

    return "-"


if __name__ == "__main__":
    main()
