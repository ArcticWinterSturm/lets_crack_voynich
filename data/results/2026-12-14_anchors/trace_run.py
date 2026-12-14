"""Inspect a locus, test folded input, or replay a candidate at a book index."""
import argparse
from functools import lru_cache

if __name__=="__main__":
    from anchor_paths import setup
    setup()

from independent import solve
from inputs import stretches
from route import read_book, latin17, corpora


class Trace:
    def __init__(self,x):
        self.x=x
        result=solve(x)
        if result is None:
            raise ValueError("no connected wheel walk covers this run")
        self.live,self.cross=result
        self.first=[[] for _ in range(18)]
        self.following=[{} for _ in x]
        for i,row in enumerate(self.live):
            for e in sorted(row):
                self.following[i].setdefault((e[0],e[2]%17),[]).append(e)
        for s,t,d,w in sorted(self.live[0]):
            for offset in range(len(w)):
                part=w[offset:]
                if x.startswith(part) or part.startswith(x):
                    for k in (d%17,17):
                        self.first[k].append((s,t,d,w,offset))

    def show(self):
        print(self.x)
        print("cut  output ahead  states  forced state  delta mod 17  advance  edges")
        for i,row in enumerate(self.live):
            if not i or i in self.cross:
                continue
            states={s for s,t,d,w in row}
            delta={d%17 for s,t,d,w in row}
            steps={d for s,t,d,w in row}
            def single(options):
                return next(iter(options)) if len(options)==1 else "-"
            print(f"{i:3}  {self.x[i:i+10]:12} {len(states):5} {single(states):13}"
                  f" {single(delta):13} {single(steps):8} {len(row):6}")

    def witness(self,seq,start):
        if not 0<=start<len(seq):
            raise ValueError("start outside the folded input")
        @lru_cache(None)
        def walk(i,s,j):
            if i>=len(self.x):
                return ()
            if j>=len(seq):
                return None
            delta=(int(seq[j])-int(seq[j-1]))%17
            for a,t,d,w in self.following[i].get((s,delta),()):
                suffix=walk(i+len(w),t,j+1)
                if suffix is not None:
                    return ((s,t,d,w),)+suffix
            return None

        first=(int(seq[start])-int(seq[start-1]))%17 if start else 17
        for s,t,d,w,offset in self.first[first]:
            suffix=walk(len(w)-offset,t,start+1)
            if suffix is not None:
                path=((s,t,d,w),)+suffix
                full="".join(e[3] for e in path)
                assert full[offset:offset+len(self.x)]==self.x
                walk.cache_clear()
                return path,full[:offset],full[offset+len(self.x):]
        walk.cache_clear()
        return None


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run",help="folio.line.segment such as f111r.17.1")
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--book",help="project Latin name or zero-based book index")
    group.add_argument("--letters",help="input text folded by latin17")
    parser.add_argument("--start",type=int,default=0,help="zero-based folded input index")
    parser.add_argument("--alphabet",default=latin17.LETTERS17)
    args=parser.parse_args()
    text=dict(stretches())
    if args.run not in text:
        parser.error("unknown unmarked run")
    if sorted(args.alphabet)!=sorted(latin17.LETTERS17):
        parser.error("alphabet must permute "+latin17.LETTERS17)
    try:
        trace=Trace(text[args.run])
        if args.book is None and args.letters is None:
            trace.show()
            return
        if args.book is not None:
            books=[b.name for b in corpora.texts("latin")]
            book=books[int(args.book)] if args.book.isdigit() else args.book
            if book not in books:
                parser.error("unknown book")
            raw=read_book(book)
        else:
            raw=latin17.fold(args.letters.lower())
        seq=[args.alphabet.index(latin17.LETTERS17[k]) for k in raw]
        match=trace.witness(seq,args.start)
    except (ValueError,IndexError) as err:
        parser.error(str(err))
    if match is None:
        print("No path at this start.")
        return
    path,left,right=match
    part=seq[args.start:args.start+len(path)]
    print("folded input","".join(args.alphabet[j] for j in part))
    print("one witness with clipped output",left,"|",trace.x,"|",right)
    print("input  from  step  to  emission")
    for j,(s,t,d,w) in zip(part,path):
        print(f"{args.alphabet[j]} {s:8} {d:5} {t:4}  {w}")


if __name__=="__main__":
    main()
