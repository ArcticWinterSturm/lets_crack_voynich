"""Recheck every surviving word solution with the absolute-coordinate program."""

import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from echo_data import A, B, C
from latin_free import cases
from latin_more import observations
from latin_next import spell, vocab


def main():
    directory = Path(sys.argv[1])
    solutions = json.loads((directory / "extensions.json").read_text())
    assert len({str(s) for s in solutions}) == len(solutions)
    closed = cases()
    words = set(map(spell, vocab()))
    fitted = [(a, b, c) for _, a, b, c in observations() if b not in ("qotey", "qotedy")]
    fitted.extend([(A, A, A, "qotey", C, C), (A, "qotedy", A, A, C), (C, C, A), (A, A, B, B, A)])
    queries = {}

    def query(h, g, keys, text):
        request = f"{h} {g} {len(text)} " + " ".join(w + " " + keys.get(w, "-") for w in text)
        return queries.setdefault(request, len(queries))

    fitted_ids = []
    transfer_ids = []
    for (h, g), keys, names, labels in solutions:
        assert len(names) == len(set(names)) == 10
        alphabet = {}
        for seq, label in zip(keys, labels):
            assert len(seq) == len(label) and label in words
            for i, c in zip(seq, label):
                assert alphabet.setdefault(i, c) == c
        assert len(set(alphabet.values())) == len(alphabet)
        code = {w: "".join(chr(65 + i) for i in key) for w, key in zip(names, keys)}
        fitted_ids.extend(query(h, g, code, t) for t in fitted)
        transfer_ids.append([(query(h, g, code, (w, t, "q")), len(sites)) for (w, t), sites in closed.items()])
    inputs = (directory / "unit00").read_text() + "\n".join(queries) + "\n"
    result = subprocess.check_output([directory / "verify_echo"], input=inputs, text=True)
    flags = list(map(int, result.splitlines()))
    assert len(flags) == len(queries) and all(flags[i] for i in fitted_ids)
    print("solutions", len(solutions), "fitted checks passed", len(fitted_ids), "distinct queries", len(flags))
    print("failed sites", Counter(sum(n for i, n in sample if not flags[i]) for sample in transfer_ids))


if __name__ == "__main__":
    main()
