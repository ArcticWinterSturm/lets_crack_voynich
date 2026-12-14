"""Screen one continuous plaintext for f111r.17 under arbitrary 17-letter orders."""
import argparse
from pathlib import Path

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file",type=Path,help="UTF-8, Latin17 folding, a single stream")
    source.add_argument("--book",help="project Latin name or zero-based book index")
    parser.add_argument("--list",action="store_true",help="print starts passing at least the two central branches")
    args=parser.parse_args()
    if args.file is not None:
        args.file=args.file.resolve()
    from anchor_paths import setup
    setup()

import numpy as np
from branch_order import anchor, cuts, extend, windows
from independent import solve
from inputs import stretches
from route import read_book, latin17, corpora


def screen(seq,listing=False):
    x=dict(stretches())["f111r.17.1"]
    live,skip=solve(x)
    limits=[(30,49),(30,51),(27,54),(0,len(x))]
    assert all(lo not in skip and hi not in skip for lo,hi in limits)
    table=cuts(x,live)
    for k,(pos,steps) in enumerate(anchor(x,live)):
        totals=[0]*5
        for start in windows(seq,pos):
            stage=0
            totals[0]+=1
            for j,(lo,hi) in enumerate(limits,1):
                if not extend(table,seq,start,steps,pos,lo,hi):
                    break
                totals[j]+=1
                stage=j
            if listing or stage==4:
                print("branch",k,"folded window start",start,"stage",stage,
                      "".join(latin17.LETTERS17[v] for v in seq[start:start+11]))
        print("branch",k,"core, 30-49, 30-51, 27-54, entire run",*totals)


if __name__=="__main__":
    if args.file is not None:
        values=latin17.fold(args.file.read_text(encoding="utf-8").lower())
    else:
        names=[b.name for b in corpora.texts("latin")]
        if args.book.isdigit() and int(args.book)<len(names):
            args.book=names[int(args.book)]
        if args.book not in names:
            parser.error("unknown Latin book")
        values=read_book(args.book)
    if len(values)<11:
        parser.error("at least eleven folded letters are required")
    print("folded input letters",len(values))
    screen(np.asarray(values,dtype=np.uint8),args.list)
