"""
Play, nothing measured: the lines of f66r walked through the wheel of f57v by Alberti's second method.
The index is the sign o of the row. The sign before the line is turned under the index (the turn of ring 4
that is smallest from where it stands); after every word its last piece is turned under the index. Before
each turn it is written what the last piece of the word faces in the row: Alberti changes the setting with
a letter that stands under one of the four numbers, here the numbered signs 169 to 172.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from pathlib import Path
from q_marker import read_lines

ROW, INNER, REACH = "prstenec2", "prstenec4", 3.2
NUMBERED = ("169v", "170", "171", "172")
SIGNS = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 172 l r t o x p d".split()
INDEX = "o"


def last_piece(word: str) -> str:
    word = word.replace(",", "")
    for whole in ("aiin", "ain", "dar", "ar"):
        if word.endswith(whole):
            return "aiin" if whole == "ain" else whole
    return re.findall(r"c[ktpf]h|ch|sh|i+|.", word)[-1]


def facing(wheel: virtual.Wheel, piece: str) -> list[str]:
    row = wheel.standing(ROW)
    out = []
    for item in wheel.standing(INNER):
        if item.text == piece:
            above = min(row, key=lambda sign: virtual.apart(sign.middle, item.middle))
            out.append(above.shown if virtual.apart(above.middle, item.middle) <= REACH else "_")
    return out


def set_under_index(wheel: virtual.Wheel, piece: str) -> float | None:
    index = [sign.middle for sign in wheel.standing(ROW) if sign.text == INDEX]
    places = [item.middle for item in wheel.standing(INNER) if item.text == piece]
    if not places:
        return None
    turn = min(((target - place + 180) % 360 - 180 for target in index for place in places), key=abs)
    wheel.turn(INNER, turn)
    return turn


def main() -> None:
    text = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    under, words_seen = 0, 0
    for sign, line in zip(SIGNS, text):
        wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
        turn = set_under_index(wheel, sign)
        told = [f"[{sign}: {'not on ring 4' if turn is None else f'{turn:+.0f}'}]"]
        for word in line.words:
            piece = last_piece(word)
            faced = facing(wheel, piece)
            hit = any(sign_above in NUMBERED for sign_above in faced)
            words_seen += bool(faced)
            under += hit
            turn = set_under_index(wheel, piece)
            told.append(f"{word}|{piece}:{'/'.join(faced) or '-'}{'*' if hit else ''}")
        print(" ".join(told))
    print(f"\nwords whose last piece stands on ring 4: {words_seen}; of them with a place under a numbered sign: {under}")
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    print("as drawn, under the numbered signs:", {name: facing_numbers(wheel, name) for name in NUMBERED})


def facing_numbers(wheel: virtual.Wheel, name: str) -> list[str]:
    out = []
    for sign in wheel.standing(ROW):
        if sign.text == name:
            under = [item.shown for item in wheel.standing(INNER) if item.covers(sign.middle) or virtual.apart(item.middle, sign.middle) <= REACH]
            out.append("+".join(under) or "-")
    return out


if __name__ == "__main__":
    main()
