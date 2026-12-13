"""Keep f108v.40's partial assignment fixed on f86v3.3."""

import sys
from pathlib import Path

from latin_probe import Lexicon, spell, vocab
from transfer import other


def tree(paths):
    root = {}
    for path in sorted(paths):
        cur = root
        for word in path:
            cur = cur.setdefault(word, {})
    return root


def extension(lex, node, table, depth):
    if not node or not depth:
        return (), table
    for word, rest in node.items():
        for new in lex.search((word,), table):
            found = extension(lex, rest, new, depth - 1)
            if found:
                seq, final = found
                return (word, *seq), final
    return None


def main():
    c = vocab()
    lex = Lexicon(c, 3)
    paths = other()
    root = tree(paths)
    rows = Path(sys.argv[1]).read_text().splitlines()
    tables = sorted({x.split()[0] for x in rows})
    print("tables", len(tables), "readings", len({tuple(x.split()[1:]) for x in rows}), flush=True)
    for shift in range(17):
        hits = [0, 0, 0]
        for table in tables:
            m = {(i + shift) % 17: ord(x) - 65 for i, x in enumerate(table) if x != "-"}
            for j, d in enumerate((2, 4, 6)):
                res = extension(lex, root, m, d)
                if not res:
                    break
                hits[j] += 1
                if shift == 0 and j == 2 and hits[j] == 1:
                    seq, final = res
                    print(
                        "first",
                        next(x for x in rows if x.startswith(table)),
                        [spell(tuple(final[i] for i in w)) for w in seq],
                        flush=True,
                    )
        print(shift, *hits, flush=True)


if __name__ == "__main__":
    main()
