"""Exploratory finite-window control of eight spelling rates, with absolute replay."""

import subprocess
import sys
from pathlib import Path

import numpy as np
from route import BOOK, FORMS, compact, differences, graph, letters, read_book, replay, sample, targets

ALL = FORMS + tuple(s.replace("k","t") for s in FORMS)


def drive(exe, mask, data, den, goal, window):
    g = graph(mask)
    edges = [f"{s} {t} {d} {compact(w)}" for row in g.values() for s,t,d,w,_ in row
             if "v" not in w and "x" not in w]
    settings = f"{len(edges)} {den} -1 0 0 0 0 {window} " + " ".join(map(str,goal))
    seq = letters(differences([0]+data))
    stream = "\n".join([settings]+edges+[seq])+"\n"
    line = subprocess.run([exe], input=stream,text=True,capture_output=True,check=True).stdout.split()
    return " ".join(line[:5]), list(map(int,line[5:]))


def main():
    exe, mode, order, window, dest = sys.argv[1:]
    data = read_book(BOOK)
    if order == "shuffle":
        np.random.default_rng(140640).shuffle(data)
    else:
        assert order=="plain"
    den = sum(len(compact(w)) for _,_,_,words in targets() for w in words)
    groups = sample()
    goal = [sum(w.count(x)*n for w,n in groups.items()) for x in ALL]
    record, counts = drive(exe,int(mode),data,den,goal,int(window))
    text, changed = replay(data,int(mode),record)
    assert not set("vx@").intersection(text)
    size = len(compact(text))
    assert int(record.split()[1])==size
    assert counts==[text.count(x) for x in ALL]
    print(BOOK,order,"input",len(data),"mask",mode,"window",window)
    print("order", ALL)
    print("reference", goal,den)
    print("path",counts,size,"expanded",changed)
    print("rates per reference length", [round(n*den/size,2) for n in counts])
    print("largest absolute relative error",round(max(abs(n*den/(c*size)-1) for n,c in zip(counts,goal)),6))
    print("first cuts",record.split()[2:4],record.split()[4][:30],text[:90])
    Path(dest).write_text(record+"\n")


if __name__=="__main__":
    main()
