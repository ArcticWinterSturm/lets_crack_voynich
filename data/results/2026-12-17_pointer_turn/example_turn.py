"""One exact round trip and its failure on the flanks, f39r.11."""
from turn import ROOT,PINK,RINGS,Path,M,A,NEAR,HIT,SIGNS,read,save,argparse,SPLIT,labels
from distinguish import roundtrip
from inventory import MID


def run(out):
    key=roundtrip(143,'follow',1,'two')
    save(out/'key143.tsv',key)
    for src in ['zl','it']:
        words=read(src)
        assert [words['f39r.11',i][1] for i in [8,9,10]]==['olkaiin','qokaldar','cheol']
    trace=[]
    seq=[]
    for p,x in zip([0,3,2,1],[14,13,9,15]):
        k=(p+1)%4
        m=int(M[k,x])
        t=(143-m)%A
        cell=(PINK[p]+t)%A
        j=int(NEAR[cell])
        unit=labels(143,'follow',1,p,'two')[x][0]
        seq.extend(unit)
        trace.append(dict(arm=p+1,quarter=k+1,slot=x+1,mark=RINGS[2].texts[17*k+x],centre=m,
                          rotation=t,ray=cell,nearest=int(MID[j]),direct=int(HIT[cell]==j),piece=''.join(unit)))
    assert ''.join(seq)=='qokaldar'
    save(out/'trace.tsv',trace)
    print(trace)
    # Try all phases, with a possible incomplete pair at either edge.
    inv=[{row[0]:x for x,row in enumerate(labels(143,'follow',1,p,'two'))} for p in range(4)]
    for w in ['qokaldar','olkaiinqokaldar','qokaldarcheol','olkaiinqokaldarcheol']:
        t=tuple(SPLIT.findall(w))
        fits=[]
        for start in range(4):
            for cut in [0,1]:
                pair=t[cut:]
                decoded=[inv[(start-i//2)%4].get(pair[i:i+2]) for i in range(0,len(pair)-1,2)]
                if None not in decoded:
                    fits.append((start+1,cut,decoded))
        print(w,fits)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
