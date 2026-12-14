"""Isolate the qok + e transfer without freezing the Latin route."""

from collections import Counter
import sys
from pathlib import Path

from length import base, graph
from records import unpack
from route import BOOK, compact, read_book, solve, FORMS, sample, targets, replay


def change(g, keep):
    result = {}
    for s,row in g.items():
        updated = []
        for _,t,d,w,f in row:
            if f == 2 and ((s,t,d)==(112,135,67)) != keep:
                assert w.endswith("ee")
                w = w[:-1]
            updated.append((s,t,d,w,f))
        result[s] = updated
    return result


def direct(data, g, record):
    _,_,state,first,choices = record.split()
    state = int(state)
    table = {(s,d%17,2*(d//17)+t%2):(t,w,f) for s,row in g.items() for _,t,d,w,f in row}
    out = []
    cuts = Counter()
    for i, (x,v) in enumerate(zip(data,choices,strict=True)):
        d = (x-data[i-1]) % 17 if i else int(first)
        state,w,f = table[state,d,int(v)]
        if f == 2:
            cuts[w] += 1
        out.append(w)
    text = "".join(out)
    other = "".join("!" if w=="qokee" else w for w in out)
    print("expanded outputs at flagged transfers",cuts.most_common(10))
    print("counts",*[text.count(w) for w in FORMS],"long forms beginning on direct qokee",
          *[text.count(w)-other.count(w) for w in FORMS[2:]])
    return text


def main():
    exe, source = sys.argv[1:]
    data = read_book(BOOK)
    groups = sample()
    counts = [sum(w.count(x)*n for w,n in groups.items()) for x in FORMS]
    den = sum(len(compact(w)) for _,_,_,words in targets() for w in words)
    g = graph(2)
    print("direct transition",[(s,t,d,h,w) for s,t,d,h,w,f in base() if h=="qok" and f==2])
    print("outer matches with flag 2",sum(e[-1]==2 for e in base()))
    rec = unpack(Path(source))["narrow2"]
    assert direct(data,g,rec)==replay(data,2,rec)[0]
    print("combined reference",sum(counts[2:]),"per",den)
    for name,arcs in (("normal",graph(0)),("all",g),("direct",change(g,True)),("others",change(g,False))):
        record, = solve(exe,arcs,[data],den,counts,[0,0,1,1])
        text = direct(data,arcs,record)
        length = len(compact(text))
        hits = sum(text.count(w) for w in FORMS[2:])
        score = den*hits - sum(counts[2:])*length
        assert record.split()[:2]==[str(score),str(length)]
        print(name,"hits",hits,"length",length,"signed optimum",score,"at least target",score>=0)


if __name__=="__main__":
    main()
