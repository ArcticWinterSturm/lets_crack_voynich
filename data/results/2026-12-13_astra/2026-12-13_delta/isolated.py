"""Drop the leading word and keep only the triple, then restore the following context."""

import sys
from pathlib import Path

from cross_read import extension, tree
from latin_probe import Lexicon, spell, vocab
from mirror import Mirror, fragments
from next_latin import constrained


def main():
    lex = Lexicon(vocab(), 1)
    r = Mirror()
    s = dict(fragments())["f86v3.3"]
    codes = sorted({l.split()[0] for l in Path(sys.argv[1]).read_text().splitlines()})
    maps = [{i: ord(x) - 65 for i, x in enumerate(z) if x != "-"} for z in codes]
    for n in (4, 6, 8):
        paths = constrained(r, s[1:n])
        root = tree(paths)
        found = [res for m in maps if root and (res := extension(lex, root, m, n))]
        print(
            n,
            len(paths),
            len(root),
            len(found),
            sorted({spell(tuple(m[d] for d in seq[0])) for seq, m in found})[:12],
            flush=True,
        )


if __name__ == "__main__":
    main()
