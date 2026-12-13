"""Audit the row omitted from the five-line test without changing its fitted inputs."""

from pathlib import Path

from forbidden import factors
from seam_replay import Discs, Split, cut, fragments, layout, witness


def gaps(r):
    for g, l in sorted(r.start):
        for p in range(68):
            if r.rings[1][(p - l) % 68][0]:
                continue
            for k, old in [(3, 0), (4, g)]:
                if r.rings[k][(p - old) % 68][0]:
                    continue
                a, b = (p, g) if k == 3 else (0, p)
                t = ((b - a) % 68, (p + 52 - a) % 68)
                assert t in r.start
                r.options[(g, l), "~"].append(("~", t, p, a, k))


def main():
    row = next(w for l, w in fragments() if l == "f83r.5")
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    print(row)
    ok = factors(r)
    print(
        "substrings",
        [(w, bool(ok(w))) for w in ("ck", "kh", "ckh", "checkhy")],
        "joined",
        bool(r.run("".join(row), r.start)),
    )
    fixed = {}
    for line in Path(__file__).with_name("seam_replay_run.txt").read_text().splitlines():
        if line.startswith(("f83r.", "verified")):
            continue
        w, seq, *_ = line.split()
        fixed[w] = tuple(map(int, seq.split(",")))
    print("fixed", [(x, fixed[x]) for x in row if x in fixed])
    gaps(r)
    for symbol in ["~", "", "k", "ch"]:
        words = [w.replace("ckh", symbol) for w in row]
        known = {w: fixed[w] for w in row if w in fixed}
        try:
            s, off, trace = witness(r, words, known)
        except AssertionError as err:
            print("marker", repr(symbol), "fails", err, flush=True)
            continue
        a, b, l = off, (off + s[0]) % 68, (off + s[1]) % 68
        print("marker", repr(symbol), "success", a, b, l, flush=True)
        for word, path in zip(words, trace):
            if word in known:
                assert tuple(p % 17 for p, w, k in path) == known[word]
            for p, w, k in path:
                head = r.rings[1][(p - l) % 68][0]
                tail = r.rings[k][(p - (a if k == 3 else b)) % 68][int(bool(head))]
                assert head + tail == ("" if w == "~" else w)
                if k == 3:
                    a = p
                else:
                    b = p
                l = (p + 52) % 68
            if symbol == "~" or word == words[2]:
                print(word, " ".join(f"{p}/{k}/{w}" for p, w, k in path))


if __name__ == "__main__":
    main()
