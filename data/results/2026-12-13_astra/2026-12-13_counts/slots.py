"""Fix 68 positions per ring before any motion. Shift by place count only."""

import sys
from collections import defaultdict
from pathlib import Path

from box.wheel import cut
from box.wheel.two_discs import PLACES, Discs

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-13_qo"))
from qo import Machine, tie_choices, vocabulary


def measured(device):
    # One calibration in the drawn frame. Rotate each inner list to put its v at index zero.
    standing = device.standing(0, "drawn")
    rings = {}
    for k in (1, 3, 4):
        offset = 0
        if k != 1:
            v = device.dial_angle(f"v{k}")
            offset = int(abs((device.place_angles - v + 180) % 360 - 180).argmin())
        table = []
        for i in range(PLACES):
            lying = standing.on_spoke((i + offset) % PLACES)[k]
            table.append((lying.piece("head.row"), lying.piece("tail.row")) if lying else ("", ""))
        rings[k] = table
    return rings


def counted(device, profile, gap):
    rings = {}
    for k in (1, 3, 4):
        signs = device.items(k)
        widths = [1] * len(signs) if profile == "item" else [len(s) for s in cut.ring_atoms(k, profile)]
        start = 0 if k == 1 else signs.index(("v",))
        # Integer sizes in doubled cells allow an exact centre at the first v.
        owners = []
        for j in range(len(signs)):
            i = (start + j) % len(signs)
            owners.extend([i] * (2 * widths[i]))
            owners.extend([None] * (2 * gap))
        slots = [owners[(widths[start] + j * len(owners) // PLACES) % len(owners)] for j in range(PLACES)]
        table = []
        for p, index in enumerate(slots):
            if index is None:
                table.append(("", ""))
                continue
            left = right = 1
            while left < PLACES and slots[(p - left) % PLACES] == index:
                left += 1
            while right < PLACES and slots[(p + right) % PLACES] == index:
                right += 1
            w = signs[index]
            table.append(("".join(w[:left]), "".join(w[-right:])))
        rings[k] = table
    return rings


class Slots(Machine):
    def __init__(self, rings):
        self.pieces = defaultdict(list)
        for k in (3, 4):
            for pointer in range(PLACES):
                for p in range(PLACES):
                    a = rings[1][p][0]
                    b = rings[k][(p - pointer) % PLACES][int(bool(a))]
                    if a + b and "@" not in a + b:
                        self.pieces[k, pointer, (a + b)[0]].append((p, a + b))


def evaluate(machine, pairs):
    both = shared = joined = fixed = 0
    hits = []
    for base in pairs:

        def collect(x):
            inp = set()
            out = defaultdict(int)
            for path in machine.traces(x):
                code = path.text
                inp.add(code)
                out[code, path.steps[-1].after] |= tie_choices(path)
            return inp, out

        a, ka = collect(base)
        b, kb = collect("qo" + base)
        both += int(bool(a and b))
        if a & b:
            shared += 1
        common = ka.keys() & kb.keys()
        if common:
            joined += 1
        if any(ka[c] & kb[c] for c in common):
            fixed += 1
            hits.append(base)
    print(both, shared, joined, fixed, " ".join(hits), flush=True)


def main():
    device = Discs.drawn()
    words = vocabulary()
    pairs = sorted(w for w in words if "qo" + w in words)
    print("nominal", end=" ", flush=True)
    evaluate(Machine(device), pairs)
    print("frozen", end=" ", flush=True)
    evaluate(Slots(measured(device)), pairs)
    for profile in ("item", cut.UNIT, cut.SIGN):
        for gap in (0, 1):
            print(profile, gap, end=" ", flush=True)
            evaluate(Slots(counted(device, profile, gap)), pairs)


if __name__ == "__main__":
    main()
