"""Test the y repeat with and without the word boundaries around or ar."""

import sys
from collections import Counter
from pathlib import Path

from cross_read import extension, tree
from latin_probe import Lexicon, spell, vocab
from lex import joint
from mirror import LINES, Mirror, fragments
from next_latin import constrained


def main():
    r = Mirror()
    rows = dict(fragments())
    s = rows["f86v3.3"]
    rows[LINES[2]] = rows[LINES[2]][:5] + ["saiin", "al"]
    tables = sorted({l.split()[0] for l in Path(sys.argv[1]).read_text().splitlines()})
    maps = [{i: ord(x) - 65 for i, x in enumerate(z) if x != "-"} for z in tables]
    lex = Lexicon(vocab(), 1)
    for words in [s, s[:6], s[:4] + ["".join(s[4:])], s[:4]]:
        opts = constrained(r, words)
        keys = {x[1] for x in opts}
        print(words, len(opts), len(keys), sorted(keys)[:4])
        print("repeat fits", sum(any(next(lex.search((key,), m), None) for key in keys) for m in maps))
        if len(keys) == 1:
            key = next(iter(keys))
            print(Counter(spell(tuple(m[i] for i in key)) for m in maps))
    opts = constrained(r, s[:6])
    root = tree(opts)
    stats = Counter()
    for q in sorted(joint(r, rows)):
        for m in lex.search(q, {}):
            label = "same" if q[0] == q[2] else "different"
            stats[label, "six"] += 1
            if extension(lex, root, m, 4):
                stats[label, "six+prefix"] += 1
    print(stats)


if __name__ == "__main__":
    main()
