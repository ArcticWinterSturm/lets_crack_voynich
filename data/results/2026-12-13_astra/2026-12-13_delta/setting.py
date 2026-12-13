"""A separate initial marker, with one written copy if the next unit is identical."""

from collections import Counter
from functools import lru_cache

from box.sources import manuscript
from shared import KEYS, machine

ZERO = (0, 0)


def starts():
    for page in manuscript.pages():
        for line in page.lines():
            words = []
            for w in line:
                units = w.readings()[0]
                if w.part != line[0].part or not units or "?" in units or w.uncertain:
                    break
                words.append("".join(units))
            if words and words[0] in ("daiin", "pdaiin", "ydaiin", "ddor", "dain", "daiiin"):
                yield line[0].locus, words


def reader(r):
    @lru_cache(None)
    def fits(s, x):
        if not x:
            return True
        return any(x.startswith(w) and fits(t, x[len(w) :]) for d, w, t in r.edges.get((s, x[0]), ()))

    return fits


def branches(r, sign, body):
    return [(t, (d, *z)) for d, w, s in r.edges.get((ZERO, sign), ()) if w == sign for t, z in r.walk(s, body)]


def compare(r, rows):
    fits = reader(r)
    normal = r.walk(ZERO, "daiin")
    double = branches(r, "d", "daiin")
    for label, paths in [("literal", normal), ("collision", double), ("p+daiin", branches(r, "p", "daiin"))]:
        print(label, [(z, t) for t, z in paths])
    for n in (1, 2, None):
        c = Counter()
        unique = []
        for loc, words in rows:
            if words[0] != "daiin" or len(words) < (n or 1) + 1:
                continue
            x = "".join(words[1 : 1 + n] if n else words[1:])
            a, b = [any(fits(t, x) for t, z in paths) for paths in (normal, double)]
            c[a, b] += 1
            if b and not a:
                unique.append((loc, words[1]))
        print(n, [c[u, v] for u, v in [(True, False), (False, True), (True, True), (False, False)]], unique[:4])
    for loc, words in rows:
        if words[0] == "pdaiin":
            print(loc, [(z, fits(t, words[1]), fits(t, "".join(words[1:]))) for t, z in branches(r, "p", "daiin")])
    for w in ("ydaiin", "dain", "daiiin", "ddor"):
        print(w, len(r.walk(ZERO, w)))


def parts(r):
    groups = Counter()
    for opts in r.edges.values():
        for d, w, t in opts:
            if w not in ("aiin", "daiin", "ddaiin"):
                continue
            h = r.rings[1][(d - 52) % 68][0]
            groups[w, h, w[len(h) :]] += 1
    print(sorted(groups.items()))


def opposed(r, x):
    # The full target begins with q, which cannot occur inside a movement.
    @lru_cache(None)
    def walk(s, i, last):
        total = 0
        for d, w, t in r.edges.get((s, x[i]), ()):
            if last is not None and d % 17 == last % 17 and (d - last) % 68 != 34:
                continue
            if w.startswith(x[i:]):
                total += 1
            elif x.startswith(w, i):
                total += walk(t, i + len(w), d)
        return total

    return sum(walk(s, 0, None) for s in r.history)


def split_r(r):
    for tail in ("chedy", "cheey"):
        before = [(t, z) for s in r.history for t, z in r.walk(s, "qokeey")]
        literal = {(z, a) for s, z in before for t, a in r.walk(s, tail)}
        marker = {
            (z, b) for s, z in before for d, w, t in r.edges.get((s, "r"), ()) if w == "r" for u, b in r.walk(t, tail)
        }
        keys = [{tuple(d % 17 for d in a + b) for a, b in v} for v in [literal, marker]]
        print(
            tail,
            "no r, extra r, common physical",
            len(literal),
            len(marker),
            len(literal & marker),
            "inputs",
            len(keys[0]),
            len(keys[1]),
            len(keys[0] & keys[1]),
        )
        for ins in ("r", ""):
            x = "qokeey" + ins + tail
            print(x, "opposite rule", opposed(r, x))


def main():
    rows = list(starts())
    print(Counter(w[0] for l, w in rows))
    for k in KEYS:
        r = machine(k)
        print(k)
        parts(r)
        for z in [(16,), (46,), (42, 13), (21, 34)]:
            s = (0, 0, 0)
            pieces = []
            for d in z:
                s, w = r.step(s, d)
                h = r.rings[1][(d - 52) % 68][0]
                pieces.append((h, w[len(h) :]))
            print("components", z, pieces)
        compare(r, rows)
        split_r(r)


if __name__ == "__main__":
    main()
