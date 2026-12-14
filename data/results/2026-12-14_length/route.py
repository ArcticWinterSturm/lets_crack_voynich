"""Reconstruct the physical moves for one uninterrupted input and audit literal output."""

import subprocess
import sys
from pathlib import Path

import numpy as np
from capacity import compact, corpora, latin17, targets
from length import FORMS, cut, graph, sample, slots
from plain import letters
from repair import differences

BOOK = "latin_herbarium_egerton747"


def read_book(book):
    return [i for line in corpora.words("latin",tokenizer="model",only=book)
            for word in line for i in latin17.fold(word)]


def solve(exe, g, inputs, den, counts, weights):
    num = sum(c*w for c,w in zip(counts,weights))
    rows = [f"{sum(map(len,g.values()))} {den} {num} " + " ".join(map(str,weights))]
    for row in g.values():
        for s,t,d,w,_ in row:
            assert "i" not in w.replace("aiin","") and not w.startswith("h")
            rows.append(f"{s} {t} {d} {compact(w)}")
    rows.extend(letters(differences([0]+a)) for a in inputs)
    result = subprocess.run([exe], input="\n".join(rows)+"\n", text=True, capture_output=True, check=True)
    return result.stdout.splitlines()


def replay(a, mask, record):
    _, _, state, first, choices = record.split()
    gap,last = divmod(int(state),2)
    prev = (a[0]-int(first)) % 17
    pos = [(prev-last*gap)%68,(prev+(1-last)*gap)%68]
    r = slots(cut.UNIT,False,False)
    text = []
    changes = 0
    assert len(choices)==len(a)
    for x,choice in zip(a, choices):
        copy,k = divmod(int(choice),2)
        d = (x-pos[last])%17+17*copy
        p = (pos[last]+d)%68
        assert p%17 == x
        h = r[1][(p-pos[last]-(13,32)[last])%68][0]
        j = (p-pos[k])%68
        inner = r[3+k][j][bool(h)]
        if (k == 1 and j == 11 and mask & (4 if last else (2 if h else 1))
                or k == 0 and j == 52 and not h and mask & 8
                or k == 0 and j in (4,7) and h and mask & 16):
            inner = inner.replace("e","ee")
            changes += 1
        assert h+inner and "@" not in h+inner
        text.append(h+inner)
        pos[k] = p
        last = k
    return "".join(text), changes


def main():
    exe, mode, book, weight, outfile = sys.argv[1:]
    mask = int(mode)
    weights = list(map(int,weight.split(",")))
    assert len(weights)==4
    a = read_book(book)
    groups = sample()
    counts = [sum(w.count(x)*n for w,n in groups.items()) for x in FORMS]
    den = sum(len(compact(w)) for _,_,_,words in targets() for w in words)
    g = graph(mask)
    record, = solve(exe,g,[a],den,counts,weights)
    text, changed = replay(a,mask,record)
    hits = [text.count(x) for x in FORMS]
    length = len(compact(text))
    scores = [h*den - c*length for h,c in zip(hits,counts)]
    score = sum(s*w for s,w in zip(scores,weights))
    assert record.split()[:2]==[str(score),str(length)]
    print(book,"length",len(a),"mask",mask,"weights",weights)
    print("order",FORMS,"targets",counts,"per",den)
    print("actual",hits,"per",length,"raw",len(text),"expanded",changed)
    print("surpluses",scores,"weighted",score,"all",min(scores)>=0)
    print("first cuts",record.split()[2:4],record.split()[4][:30],text[:90])
    Path(outfile).write_text(record+"\n")


if __name__ == "__main__":
    main()
