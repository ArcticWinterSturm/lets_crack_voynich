"""Use an arm-specific minimum length, resolving collisions by one more sign."""
from scan import (ROOT,Path,X,LEFT,RIGHT,save,argparse,product)
from gaps import (SIGNS,Counter,decode,key,test,write,csv,details,raw_cells,N,contains,SPLIT,
                  R,MID,NEAR,HIT,ITEM,read,variant,samples,reach,random)
from turn import RINGS
from fixed import domain
from recipe import embedded,read_table,encode,decode as parse
import numpy as np


def scheduled(dom,lengths):
    return [[next(w for w in options if len(w)>=n) for options in row]
            for row,n in zip(dom,lengths)]


def run(out):
    target=LEFT+X*3+RIGHT
    rows=[]
    with (out/'fixed.tsv').open() as f:
        keep={(r['start'],r['g'],int(r['o']),int(r['d']),int(r['h'])) for r in csv.DictReader(f,delimiter='\t')}
    for rule,g,o,d,h in sorted(keep):
        dom=domain(rule,g,o,h)
        for lengths in product(range(1,4),repeat=4):
            t=scheduled(dom,lengths)
            for p in range(4):
                seq=decode(t,p,d,target)
                if seq is None:
                    continue
                rows.append(dict(rule=rule,g=g,o=o,d=d,h=h,lengths=''.join(map(str,lengths)),p=p+1,
                                 slots=' '.join(str(x+1) for x in seq)))
    save(out/'schedules.tsv',rows)
    print(len(rows),Counter(r['lengths'] for r in rows))
    t=scheduled(domain('pair','fixed',1,1314),[1,1,2,2])
    test(t)
    slots=decode(t,1,-1,target)
    print('slots',slots)
    assert slots==[5,13,1]+[4,3,13,10]*3+[4,7,6]
    dial=[]
    for p,row in enumerate(t):
        for x,(a,w) in enumerate(zip(details(1314,'fixed',1,p),row)):
            j=NEAR[a]
            dial.append(dict(arm=p+1,slot=x+1,mark=RINGS[2].texts[17+x],ray=int(a),
                             nearest=int(MID[j]),direct=int(HIT[a]==j),item=R.texts[ITEM[j]],
                             minimum=[1,1,2,2][p],length=len(w),copy=''.join(w)))
    save(out/'dial.tsv',dial)
    print(Counter(r['length'] for r in dial))
    table=read_table(out/'dial.tsv')
    assert table==embedded(1314)
    for h in (2264,2265):
        alt=scheduled(domain('clip','fixed',2,h),[1,1,2,2])
        test(alt)
        assert [' '.join(map(''.join,v)) for v in alt]==[' '.join(v) for v in embedded(2264)]
        assert list(parse(embedded(2264),2,''.join(target)))
    rng=random.Random(984)
    for h,start in product((1314,2264),range(1,5)):
        table=embedded(h)
        seq=[rng.randint(1,17) for _ in range(1000)]
        result=list(encode(table,start,seq))
        assert list(parse(table,start,''.join(w for p,x,w in result)))==result
    for src in ['zl','it']:
        words=read(src)
        line=[v[1] for (loc,pos),v in words.items() if loc=='f108v.40']
        assert tuple(SPLIT.findall(''.join(line[1:6])))==target
        left=tuple(SPLIT.findall(line[0]))[::-1]
        right=tuple(SPLIT.findall(''.join(line[6:])))
        a=max(n for n in range(len(left)+1) if contains(t,-1,left[:n][::-1]+target))
        b=max(n for n in range(len(right)+1) if contains(t,-1,target+right[:n]))
        print(src,'extension left right',a,b)
        data=samples(variant(words,'Xch'))
        for fold in ['odd','even']:
            for kind in ['word','run']:
                hist=data[fold,kind]
                accepted=sum(n for w,n in hist.items() if any(decode(t,p,-1,w) is not None for p in range(4)))
                print(fold,kind,accepted,hist.total())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
