"""Apply the same successful weights and both gates to alternative readings."""

import sys
import numpy as np
from capacity import SECOND
from length import fragments, index
from route import BOOK, FORMS, compact, graph, latin17, read_book, replay, sample, solve, targets


def main():
    exe, *names = sys.argv[1:]
    words = sample()
    raw = fragments(words)
    test = {x for x,n in raw.items() if n>=10}
    normal = set(filter(index(graph(0)),test))
    counts = [raw[x] for x in FORMS]
    den = sum(len(compact(w)) for _,_,_,words in targets() for w in words)
    book = read_book(BOOK)
    for name in names:
        data = book.copy()
        mask = int(name) if name.isdecimal() else 3
        if name == "shuffle":
            np.random.default_rng(140640).shuffle(data)
        elif name == "second":
            data = [SECOND.index(latin17.LETTERS17[x]) for x in data]
        else:
            assert name.isdecimal()
        g = graph(mask)
        lost = len(normal-set(filter(index(g),test)))
        weights = [1,1,3,1]
        record, = solve(exe,g,[data],den,counts,weights)
        text, changes = replay(data,mask,record)
        length = len(compact(text))
        hits = [text.count(x) for x in FORMS]
        scores = [h*den - c*length for h,c in zip(hits,counts)]
        assert int(record.split()[0])==sum(v*w for v,w in zip(scores,weights))
        print(name,"lost",lost,"counts",hits,"length",length,"both",not lost and min(scores)>=0,flush=True)


if __name__=="__main__":
    main()
