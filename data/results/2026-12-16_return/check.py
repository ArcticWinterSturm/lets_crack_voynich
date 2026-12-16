"""Cross-check the bit masks by enumerating numeric positions and replay examples."""

import argparse
from functools import lru_cache
from itertools import accumulate
from pathlib import Path
from dial import bits, places, read, save
from stream import PathReader

EXAMPLES = {
    "f41r.7.7": "qokedy chedy qokedy",
    "f75r.38.1": "qokeedy qokeedy qokedy qokedy qokeedy",
    "f66r.54.1": "qokeeody qokeody qokeody qokar",
}


def crosscheck(root, m, tag):
    @lru_cache(None)
    def positions(w):
        return {(p, j) for a, b in m.cuts(w) for p in bits(a) for j in bits(b)}

    @lru_cache(None)
    def starts(w):
        return {j for p, j in positions(w)}

    @lru_cache(None)
    def offsets(w):
        return {(p - j) % 68 for p, j in positions(w)}

    @lru_cache(None)
    def direct(words):
        a, b, *tail = words
        if not tail:
            return {(s + d) % 68 for s in starts(a) for d in offsets(b)}
        (c,) = tail
        # The same middle contact must satisfy both transitions.
        return {(s + p - j) % 68 for p, j in positions(b) for s in starts(a) if (s + p - 2 * j) % 68 in offsets(c)}

    n = 0
    for row in read(root, "windows.tsv"):
        if row["returns"] != tag:
            continue
        assert row["sample"] == "zl"
        result = direct(tuple(row["text"].split()))
        assert places(sum(1 << i for i in result)) == row["homes"]
        n += 1
    assert n == 8095 + 3726
    print(tag, "direct checks", n)


def verify(m, h, path, text):
    assert "".join(w for w, *_ in path) == text
    last = path[0][1]
    for w, s, p, j in path:
        assert s == last and j == (s + p - h) % 68
        assert any((a >> p) & 1 and (b >> j) & 1 for a, b in m.cuts(w, m.silent))
        last = j


def main(root):
    results = []
    for outer in (True, False):
        tag = "outer" if outer else "inner"
        free = PathReader(outer, "free")
        crosscheck(root, free, tag)
        silent = PathReader(outer, "silent")
        for text in ("qokedy", "daiin", "aiin", "?"):
            for h in (0, 18, 31, 51, 67):
                path = silent.witness(text, h)
                assert bool(path) == bool(silent.homes(text, 1 << h))
                if path:
                    verify(silent, h, path, text)
        for label, seq in EXAMPLES.items():
            text = seq.replace(" ", "")
            cuts = set(accumulate(map(len, seq.split())))
            for mode, m, ends in [
                ("words", free, cuts),
                ("free", free, None),
                ("strict", PathReader(outer, "strict"), None),
            ]:
                paths = {}
                for h in range(68):
                    path = m.witness(text, h, ends)
                    if path:
                        verify(m, h, path, text)
                        paths[h] = path
                mask = sum(1 << i for i in paths)
                if ends is None:
                    assert mask == m.homes(text)
                elif len(cuts) == 3:
                    assert mask == m.triple(*seq.split())
                h = next(iter(paths), -1)
                trace = " ".join(f"{s+1}/{p+1}/{j+1}={w}" for w, s, p, j in paths.get(h, []))
                results.append(
                    dict(
                        locus=label,
                        words=seq,
                        returns=tag,
                        mode=mode,
                        n=len(paths),
                        homes=places(mask),
                        example=h + 1 if paths else "-",
                        path=trace or "-",
                    )
                )
                print(label, tag, mode, len(paths))
    save(root / "replay.tsv", results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
