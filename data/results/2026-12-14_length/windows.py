"""Exploratory extension to rarer literal groups and adjacent unmarked pairs."""

from collections import Counter
import re
from pathlib import Path

from length import fragments, graph, index, original


def neighbours():
    pages = set()
    for line in Path("ZL3b-n.txt").read_text().splitlines():
        p = re.match(r"^<(f\w+)>\s*<!", line)
        if p:
            pages.add(p[1])
        entry = re.match(r"^<(f\d+\w*)\.(\d+)[^>]*>\s+(.+)$", line)
        if not entry or entry[1] not in pages or entry[1] == "f57v":
            continue
        tokens = re.split("([.,])",entry[3].strip())
        for i in range(0,len(tokens)-2,2):
            left, gap, right = tokens[i:i+3]
            if re.fullmatch("[a-z]+",left) and re.fullmatch("[a-z]+",right):
                yield entry[1]+"."+entry[2], left+gap+right, left+right


def main():
    groups = list(original())
    pairs = list(neighbours())
    words = Counter(w for ref,w in groups if "e" in w)
    double = Counter(w for ref,label,w in pairs if "e" in w)
    frags = fragments(words)
    test = index(graph(0))
    one = set(filter(test,words))
    two = set(filter(test,double))
    inside = set(filter(test,frags))
    print("baseline writable e groups and pairs, distinct and total, then fragment types",
          len(one),sum(words[x] for x in one),len(two),sum(double[x] for x in two),len(inside))
    print("mask, losses among whole groups, paired groups and short fragments")
    for mode in [1,2,3,4,5,6,7,8,16]:
        ok = index(graph(mode))
        lost = {w for w in one if not ok(w)}
        joined = {w for w in two if not ok(w)}
        missing = {x for x in inside if not ok(x)}
        print(mode,len(lost),sum(words[w] for w in lost),len(joined),
              sum(double[w] for w in joined),len(missing))
        if mode in (2,3,8):
            print("groups",[(ref,w) for ref,w in groups if w in lost][:15])
            print("pairs",[(ref,label) for ref,label,w in pairs if w in joined][:6])


if __name__=="__main__":
    main()
