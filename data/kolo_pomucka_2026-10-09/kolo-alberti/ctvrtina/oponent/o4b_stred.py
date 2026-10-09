"""
Opponent's run of candidate 2 over the inscriptions of the centre of f57v (the searcher did not run them),
with the steps and with e ignored (the tall sign alone names the place). cfh is taken as f.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import o4_kroky_e as second
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

CENTRE = "otodaram oparairdly olkeedal otardaly aralarar okeely ocfhor okear arkaldy".split()


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    row = wheel.standing(second.ROW)
    rings = {name: wheel.standing(name) for name in second.RINGS}
    for said, towards in (("with the steps", {"k": 1, "t": -1, "p": 0, "f": 0}), ("e ignored", {"k": 0, "t": 0, "p": 0, "f": 0})):
        second.TOWARDS = towards
        print(f"## {said}")
        hits = total = 0
        for word in CENTRE:
            found = second.address(word.replace("cfh", "f"))
            if not found:
                print(f"  {word:<11} no tall sign")
                continue

            gallows, steps, place, rest = found
            total += 1
            line = f"  {word:<11} {gallows + 'e' * steps:<4} place {place:>2}  rest {''.join(rest):<9}"
            got = False
            for how in ("ray", "ink"):
                whole, begins = second.fit(row, rings, word, place, rest, how)
                got = got or bool(begins)
                line += f" | {how}: is [{'; '.join(whole) or '-'}] begins [{'; '.join(begins) or '-'}]"
            hits += got
            print(line)
        print(f"  -> the rest begins with an item under the place (by ray or by ink) at {hits} of {total}\n")


if __name__ == "__main__":
    main()
