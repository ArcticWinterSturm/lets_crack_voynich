"""Which q prefixes can occur anywhere inside an exact two-sign transmission?"""
from turn import ROOT,Path,SPLIT,labels,read,save,argparse,Counter,csv
from inventory import runs


def fits(vocab,d,text):
    result=[]
    for p in range(4):
        for offset in (0,1):
            t=(None,)*offset+text
            if len(t)%2:
                t+=(None,)
            if all(any((a is None or a==x) and (b is None or b==y)
                       for x,y in vocab[(p+d*i)%4])
                   for i,(a,b) in enumerate(zip(t[::2],t[1::2]))):
                result.append(f'{p+1}/{offset}')
    return result


def run(out):
    examples=[]
    for src in ('zl','it'):
        words=read(src)
        hist=Counter()
        for line in runs(words):
            for i,v in enumerate(line):
                if v=='q':
                    for k in range(1,min(9,len(line)-i)+1):
                        hist[tuple(line[i:i+k])]+=1
        with (out/'pairs.tsv').open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                h,d,o=[int(r[k]) for k in ('home','direction','copy')]
                vocab=[set(z[0] for z in labels(h,'follow',o,p,'two')) for p in range(4)]
                for n in range(1,10):
                    group=[(t,c) for t,c in hist.items() if len(t)==n]
                    good={t:c for t,c in group if fits(vocab,d,t)}
                    examples.append(dict(src=src,home=h,d=d,n=n,all=sum(c for _,c in group),
                                      admitted=sum(good.values()),spellings=' '.join(''.join(t) for t in sorted(good)) or '-'))
                if h==143:
                    print(src,h,d,[(r['n'],r['admitted'],r['all']) for r in examples[-9:]])
                    if src=='zl':
                        for w in ['qokaldar','qoke','qokee','qokedy','qokeedy','qokaiin']:
                            t=tuple(SPLIT.findall(w))
                            print(w,hist[t],fits(vocab,d,t))
    save(out/'factors.tsv',examples)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
