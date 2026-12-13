"""Necessary condition for a common first input. No inner movements are assumed."""

from box.wheel.two_discs import LETTERS
from slots import PLACES, Discs, counted, cut, measured, vocabulary


def candidates(x, outer):
    # q occurs only on the outer ring. An empty outer slot cannot produce initial q.
    return {
        (p, i)
        for i, (chunk, _) in enumerate(outer)
        if chunk.startswith("q") and ("qo" + x).startswith(chunk)
        for p in range(i % LETTERS, PLACES, LETTERS)
        if x.startswith(outer[p][0])
    }


def main():
    d = Discs.drawn()
    assert all("q" not in word for k in (3, 4) for word in d.items(k))
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words)
    ts = [x for x in pairs if x.startswith("t")]
    print("t types and tokens", len(ts), sum(words[x] for x in ts), sum(words["qo" + x] for x in ts))
    outer = measured(d)[1]
    for i, (q, _) in enumerate(outer):
        if q.startswith("q"):
            print(i, [(p, outer[p][0]) for p in range(i % LETTERS, PLACES, LETTERS)])
    layouts = [("frozen", outer)]
    for profile in ("item", cut.UNIT, cut.SIGN):
        for gap in (0, 1):
            layouts.append((profile + str(gap), counted(d, profile, gap)[1]))
    for name, r in layouts:
        keep = [x for x in pairs if candidates(x, r)]
        print(name, len(keep), sum(x.startswith("k") for x in keep), sum(x.startswith("t") for x in keep))


if __name__ == "__main__":
    main()
