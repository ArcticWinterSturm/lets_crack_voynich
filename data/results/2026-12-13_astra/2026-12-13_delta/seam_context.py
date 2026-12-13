"""Which complete paths through a word extend to the adjacent groups?"""

from collections import Counter

from opposite_local import Discs, Split, cut, fragments, layout


def check(reader, target, parts, j):
    pre, suf = parts[j - 1] if j else "", parts[j + 1] if j + 1 < len(parts) else ""
    left = reader.run(pre, reader.start)
    count = Counter()
    for s in reader.start:
        for path, t, _ in reader.walk(s, target):
            right = bool(reader.run(suf, [t]))
            count["all"] += 1
            count["left"] += s in left
            count["right"] += right
            count["both"] += s in left and right
    short = bool(reader.run(pre + target + suf, reader.start))
    whole = bool(reader.run("".join(parts), reader.start))
    return pre, suf, [count[k] for k in ("all", "left", "right", "both")], short, whole


def main():
    data = list(fragments())
    for h in (52, 8, 15, 32):
        r = Split(layout(Discs.drawn(), cut.UNIT, False), (h, h))
        for w in ("qekaiin", "qokeechy"):
            for loc, parts in data:
                for j, x in enumerate(parts):
                    if x == w:
                        print(h, loc, w, *check(r, w, parts, j))
                        if w == "qekaiin":
                            print(
                                h,
                                loc,
                                "replace by qokaiin",
                                *check(r, "qokaiin", parts[:j] + ["qokaiin"] + parts[j + 1 :], j),
                            )


if __name__ == "__main__":
    main()
