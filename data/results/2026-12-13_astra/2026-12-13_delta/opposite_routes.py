"""Half-turns on repeated absolute letters inside the repeated qokeedy groups."""

from collections import Counter
from itertools import pairwise

from delta_lines import Discs, cut, layout
from same_word import relative
from split import Split, copies, fragments


def rule(steps):
    return all((a - b) % 17 or (b - a) % 68 == 34 for (a, _, _), (b, _, _) in pairwise(steps))


def count(reader, prefix, suffix):
    starts = reader.run(prefix, reader.start)
    good = {s for s, t, z in copies(reader.walk, "qokeey", reader.start, 2) if reader.run(suffix, [t])}
    histories = {}
    out = Counter()
    for s, t, z in copies(reader.walk, "qokeedy", starts, 3):
        if t not in histories:
            histories[t] = bool(reader.run("qotey", [t]) & good)
        if not histories[t]:
            continue
        reader.verify(s, t, z)
        out[relative(z), all(map(rule, z)), rule(sum(z, ()))] += 1
    return out


def main():
    row = next(z for l, z in fragments() if l == "f108v.40" and z.count("qokeedy") >= 3)
    print(row)
    assert row[2:8] == ["qokeedy"] * 3 + ["qotey"] + ["qokeey"] * 2
    for shift in [15, 32, 52]:
        for atom in [cut.SIGN, cut.UNIT]:
            for runs in [False, True]:
                rings = layout(Discs.drawn(), atom, runs)
                r = Split(rings, (shift, shift))
                out = count(r, "".join(row[:2]), "".join(row[8:]))
                print(
                    shift,
                    atom,
                    runs,
                    "all",
                    sum(out.values()),
                    "within",
                    sum(v for (z, w, b), v in out.items() if w),
                    "across",
                    sum(v for (z, w, b), v in out.items() if b),
                )
                if out:
                    print(out)


if __name__ == "__main__":
    main()
