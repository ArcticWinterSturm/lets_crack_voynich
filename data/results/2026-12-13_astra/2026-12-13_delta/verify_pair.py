"""Cross-check the pair with individual scalar state graphs and pending suffixes."""

import sys
from collections import Counter
from pathlib import Path

from forbidden import factors
from survivors import Mirror, Rule, Split, spec


def main():
    graphs = {}
    counts = Counter()
    for line in Path(sys.argv[1]).read_text().splitlines()[1:]:
        runs, shift, flip, key = map(int, line.split()[:4])
        if (runs, shift) not in graphs:
            graphs[runs, shift] = Split(Mirror(bool(runs)).rings, (shift, shift))
        r = Rule(graphs[runs, shift], shift, spec(key, flip))
        f = factors(r)
        counts[shift, bool(f("oeryche")), bool(f("opydm"))] += 1
        f.cache_clear()
    print(counts)
    assert counts == {(15, True, False): 544, (52, False, True): 1812, (52, False, False): 36}


if __name__ == "__main__":
    main()
