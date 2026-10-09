"""
Play 8: how cheap are the short windows of play 5? The same windows on ring 4 with its items put in an
order that is wrong on purpose (no drawing of lots): every second item first and then the rest; the first
half woven with the second; the ring read with a step of five and of seven items. The stock of the ring
stays, only what stands next to what changes.

Printed for every order: how many words of the column have a window at most one item longer than their
pieces, and how many of those with three different pieces.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import listlib
import hra5_okna_prstence4 as play5


def stepped(ring: list, step: int) -> list:
    count = len(ring)
    out, at, seen = [], 0, set()
    while len(out) < count:
        while at in seen:
            at = (at + 1) % count
        out.append(ring[at])
        seen.add(at)
        at = (at + step) % count
    return out


def woven(ring: list) -> list:
    half = len(ring) // 2
    out = []
    for index in range(half + 1):
        if index < half:
            out.append(ring[index])
        if half + index < len(ring):
            out.append(ring[half + index])
    return out


def counted(ring: list) -> tuple[int, int, int, int]:
    tight = total = tight3 = total3 = 0
    for word in listlib.BESIDE:
        wanted = play5.pieces(word)
        got = play5.window(ring, wanted)
        if got is None:
            continue
        size = len(set(wanted))
        fits = got[1] <= size + 1
        total += 1
        tight += fits
        if size == 3:
            total3 += 1
            tight3 += fits
    return tight, total, tight3, total3


def main() -> None:
    wheel = listlib.build()
    ring = wheel.standing(listlib.INNER)
    orders = {"as drawn": ring, "every second item, then the rest": ring[::2] + ring[1::2], "halves woven": woven(ring),
              "step of five": stepped(ring, 5), "step of seven": stepped(ring, 7), "step of eleven": stepped(ring, 11), "step of thirteen": stepped(ring, 13)}
    for name, order in orders.items():
        tight, total, tight3, total3 = counted(order)
        print(f"{name:<34} words with a tight window {tight} of {total}; with three pieces {tight3} of {total3}")
        print("    " + " ".join(item.shown for item in order))


if __name__ == "__main__":
    main()
