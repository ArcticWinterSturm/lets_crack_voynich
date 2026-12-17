"""Look both ways from the triple and count all known qokeedy neighbours."""
from gaps import (ROOT,key,contains,read,save,sites,SPLIT,decode,write,Path,product,
                  Counter,argparse,variant,samples,reach,SIGNS,test)
X=tuple('qokeedy')


def limits(t,d,left,right,middle):
    # left is in reverse reading order. Test each side independently.
    def upto(side):
        for i in range(len(side)+1):
            w=left[:i][::-1]+middle if side is left else middle+right[:i]
            if not contains(t,d,w):
                return i-1
        return len(side)
    return upto(left),upto(right)


def show(out):
    t=key()
    test(t)
    slots=[0,4,3,6]
    assert write(t,2,1,slots*3)==X*3
    assert decode(t,2,1,X*3)==slots*3
    ledger=[]
    scores=[]
    focus=[]
    for src in ['zl','it']:
        words=read(src)
        for loc,w,j,left,right in sites(words):
            if right[:6]!=X[1:]:
                continue
            right=right[6:]
            a,b=limits(t,1,left,right,X)
            joint=bool(left and right and contains(t,1,left[:1]+X+right[:1]))
            ledger.append(dict(src=src,loc=loc,word=w,index=j,left=''.join(left[::-1]),right=''.join(right),
                               before=left[0] if left else '-',after=right[0] if right else '-',
                               left_n=a,right_n=b,both=int(joint)))
        sub=[r for r in ledger if r['src']==src]
        for col,side in [('before','left_n'),('after','right_n')]:
            known=[r for r in sub if r[col]!='-']
            print(src,col,len(known),'fit',sum(r[side]>=1 for r in known),
                  Counter(r[col] for r in known if r[side]>=1))
        print(src,'both',sum(r['both'] for r in sub),'of',sum(bool(r['left'] and r['right']) for r in sub))
        line=[v[1] for (loc,pos),v in words.items() if loc=='f108v.40']
        print(src,line)
        assert line[2:5]==['qokeedy']*3
        left=tuple(SPLIT.findall(''.join(line[:2])))[::-1]
        right=tuple(SPLIT.findall(''.join(line[5:])))
        a,b=limits(t,1,left,right,X*3)
        print(src,'left',a,'right',b,'both',contains(t,1,left[:a][::-1]+X*3+right[:b]))
        for i in range(a+2):
            for j in range(b+2):
                seq=left[:i][::-1]+X*3+right[:j]
                focus.append(dict(src=src,left=i,right=j,spelling=''.join(seq),
                                  accepted=int(contains(t,1,seq)),
                                  complete=int(any(decode(t,p,1,seq) is not None for p in range(4)))))
        for trans in ['literal','Xch','chX']:
            data=samples(variant(words,trans))
            for mode in ('pair','clip','skip','end','short'):
                tables=key(mode=mode)
                use=[dict.fromkeys(v,1) for v in tables]
                r=dict(src=src,reading=trans,rule=mode)
                for (fold,kind),hist in data.items():
                    r[fold+'_'+kind]=sum(n for v,n in hist.items() if reach(use,1,v))
                scores.append(r)
                if trans=='Xch':
                    print(r)
    save(out/'neighbours.tsv',ledger)
    save(out/'triple.tsv',focus)
    save(out/'local.tsv',scores)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    show(p.parse_args().out)
