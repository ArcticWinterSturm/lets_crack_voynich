"""Find inclusion-minimal conflicts and check the full sets in absolute coordinates."""

import json
import subprocess
import sys
from itertools import combinations
from pathlib import Path

from join_hold import alternatives
from joined import compact, corpus, machine


def main(path):
    data = json.loads((path / "sixteen.json").read_text())
    known = set(data[0][0])
    rows = {}
    for transcription in ("remotefox", "zl"):
        for loc, _, z in corpus(transcription):
            words = [compact(w) for w in z]
            for a, b, c in zip(words, words[1:], words[2:]):
                if not c.startswith("q"):
                    continue
                for i, (x, y) in enumerate([(b, a), (a, b)]):
                    if x in known and y in ("qoty", "qockhy"):
                        print(transcription, loc, a, b, c)
                        if transcription == "remotefox":
                            rows[loc] = x, y, i
    get = alternatives()
    reader = machine((13, 32))
    candidates = {}
    for loc, (x, y, i) in rows.items():
        keys = sorted({tuple(f[x]) for f, m in data})
        a, b = (x, y) if i else (y, x)
        requests = [f"{a} {b} {1 - i} " + "".join(chr(65 + l) for l in k) for k in keys]
        raw = subprocess.check_output(
            [path / "join_abs"], input=(path / "unit00").read_text() + "\n".join(requests) + "\n", text=True
        )
        allowed = set()
        assert len(raw.splitlines()) == len(keys)
        for k, r in zip(keys, raw.splitlines()):
            vals = {tuple(ord(t) - 65 for t in s) for s in r.split()}
            assert get(x, k, y)[i] == {v for v in vals if len(v) >= 2}
            allowed.update(vals)
        print(
            loc,
            "free",
            reader((a, b), ()),
            "anchors",
            len(keys),
            "inputs",
            len(allowed),
            "lengths",
            sorted(set(map(len, allowed))),
        )
        if y == "qoty":
            candidates[loc] = allowed
            print("input set", loc, sorted(allowed))
    conflicts = []
    for n in range(1, len(candidates) + 1):
        for sites in combinations(candidates, n):
            opts = set.intersection(*(candidates[t] for t in sites))
            if not opts and not any(s.issubset(sites) for s in conflicts):
                print("minimal conflict", *sites)
                conflicts.append(set(sites))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
