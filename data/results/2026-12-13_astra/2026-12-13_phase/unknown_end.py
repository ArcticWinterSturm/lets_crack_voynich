"""Measure ambiguity without conditioning on a handpicked terminal setting."""

from collections import Counter

from decode import Discs, Split, cut, emit, example, key, layout, paths


def report(r):
    reference, selected, text = example()[0]
    suffix = "dshedytedy"
    allowed = {s for s in r.start if r.run(suffix, [s])}
    groups = ["all", "all45", "picked", "picked45", "continues", "continues45"]
    seen = {name: set() for name in groups}
    counts = Counter()
    endings = Counter()
    order = Counter()
    for trial in paths(r, None):
        state, parts = emit(r, (0, 0, 0), trial)
        assert "".join(parts) == text
        a, b, l = state
        rel = ((b - a) % 68, (l - a) % 68)
        endings[state] += 1
        seq = key(trial)
        for tag, ok in [("all", True), ("picked", state == selected), ("continues", rel in allowed)]:
            if not ok:
                continue
            counts[tag] += 1
            seen[tag].add(seq)
            if len(trial) == len(reference):
                counts[tag + "45"] += 1
                seen[tag + "45"].add(seq)
        if state == selected:
            order[len(seq)] += 1
    print("ends", len(endings), "picked", selected, "picked lengths", order)
    for name in groups:
        print(name, counts[name], len(seen[name]))


if __name__ == "__main__":
    report(Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52)))
