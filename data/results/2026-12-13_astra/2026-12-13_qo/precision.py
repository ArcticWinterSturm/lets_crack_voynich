"""Recheck nominal witnesses on a grid of angular errors, with paths held fixed."""

from box.wheel.two_discs import Discs
from qo import Machine, tie_choices, vocabulary


def candidates(machine):
    """Keep only paths participating in a same-input, same-end pair at zero offset."""
    words = vocabulary()
    for x in sorted(w for w in words if "qo" + w in words):
        pair = [list(machine.traces(s)) for s in (x, "qo" + x)]
        for mask in (1, 2):
            by_key = []
            for group in pair:
                index = {}
                for t in group:
                    if tie_choices(t) & mask:
                        key = (t.text, t.steps[-1].after)
                        index.setdefault(key, []).append(t)
                by_key.append(index)
            for key in by_key[0].keys() & by_key[1].keys():
                yield x, by_key[0][key], by_key[1][key]


def requirements(trace):
    state = trace.start
    keys = []
    for step in trace.steps:
        keys.append((step.ring, state[step.ring - 3], step.place, step.output))
        state = step.after
    return keys


def compatible(device, keys, delta):
    outer = device.standing(0, "v3").outer
    keep = set()
    by_dial = {}
    for ring, j, p, output in sorted(keys):
        if (ring, j) not in by_dial:
            angle = (device.place_angles[j] - device.dial_angle(f"v{ring}") + delta) % 360
            by_dial[ring, j] = device.met(ring, angle, 0)
        inner = by_dial[ring, j][p]
        a = outer[p][0].piece("head.row") if outer[p] else ""
        b = inner[0].piece("tail.row" if a else "head.row") if inner else ""
        if a + b == output:
            keep.add((ring, j, p, output))
    return keep


def main():
    device = Discs.drawn()
    machine = Machine(device)
    paths = list(candidates(machine))
    keys = {k for _, a, b in paths for group in (a, b) for t in group for k in requirements(t)}
    assert keys == compatible(device, keys, 0.0)
    for i in range(11):
        if i:
            for delta in [-i / 10, i / 10]:
                keys &= compatible(device, keys, delta)
        hits = sorted(
            {x for x, a, b in paths if all(any(keys.issuperset(requirements(t)) for t in group) for group in (a, b))}
        )
        print(i / 10, len(hits), *hits)


if __name__ == "__main__":
    main()
