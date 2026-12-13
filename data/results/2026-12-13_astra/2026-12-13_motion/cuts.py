"""Hold spoke ownership fixed. Vary only the spelling taken at a cut."""

from random import Random
from types import SimpleNamespace

from box.wheel import cut
from context import Reader, fragments
from factors import Factors
from reach import Discs, Last, measured


def layout(device, atom, runs, *, inscriptions=None):
    standing = device.standing(0, "drawn")
    rings = {}
    for k in (1, 3, 4):
        offset = 0
        if k != 1:
            v = device.dial_angle(f"v{k}")
            offset = int(abs((device.place_angles - v + 180) % 360 - 180).argmin())
        items = cut.ring_atoms(k, atom) if inscriptions is None else inscriptions[k]
        table = []
        for i in range(68):
            hit = standing.on_spoke((i + offset) % 68)[k]
            if not hit:
                table.append(("", ""))
                continue
            s = [a.text for a in items[hit.item]]
            left = min(len(s), max(1, hit.row_before))
            right = max(0, len(s) - max(1, hit.row_after))
            if runs:
                while left < len(s) and s[left - 1] == s[left]:
                    left += 1
                while right and s[right - 1] == s[right]:
                    right -= 1
            table.append(("".join(s[:left]), "".join(s[right:])))
        rings[k] = table
    return rings


def loose(readers):
    pieces = {w for r in readers for edges in r.edges.values() for w, _ in edges}
    return SimpleNamespace(start={0}, edges={(0, "*"): [(w, 0) for w in sorted(pieces)]})


def samples():
    rng = Random(17068)
    pairs = []
    for _, words in fragments():
        x = "".join(words)
        if len(x) >= 20:
            rng.shuffle(words)
            pairs.append((x, "".join(words)))
    return pairs


def main():
    pairs = samples()
    d = Discs.drawn()
    assert layout(d, cut.SIGN, False) == measured(d)
    targets = ["ii", "aiin", "daiin", "okee", "qokeey", "qokeedy", "tee", "cth", "dam", "tol", "qotol"]
    print(len(pairs), targets)
    for atom in (cut.SIGN, cut.UNIT):
        for runs in (False, True):
            m = Last(layout(d, atom, runs))
            readers = [Reader(m, k) for k in (3, 4)]
            for mode, group in [("motion", readers), ("free", [loose(readers)])]:
                f = Factors(group)
                flags = ["+" if f.accepts(t) else "-" for t in targets]
                a, b = zip(*[(f.accepts(x), f.accepts(y)) for x, y in pairs])
                print(atom, runs, mode, "".join(flags), sum(a), sum(b), sum(i != j for i, j in zip(a, b)), flush=True)
                f.step.cache_clear()


if __name__ == "__main__":
    main()
