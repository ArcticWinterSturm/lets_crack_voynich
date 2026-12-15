"""Audit previous identities, compare support and report example changes."""
import csv
from collections import Counter,defaultdict
from pathlib import Path
import re
import sys
import numpy as np
from source_runs import groups

BASE=Path(__file__).resolve().parent.parent


def read(p):
    return list(csv.DictReader(p.open(),delimiter="\t"))


def code(x):
    return ''.join(str((x>>(2*k))&3) for k in range(4))


def bits(row,k):
    return int(row[k],16)


def flags(rows,k):
    a=b''.join(bits(r,k).to_bytes(32,'little') for r in rows)
    return np.unpackbits(np.frombuffer(a,dtype='uint8'),bitorder='little').reshape(len(rows),256)


def visits(rows,mode):
    return np.array([int(r[mode+"_visits"]) for r in rows])


def report(root):
    parts=dict(groups())
    old={r['run']:r for r in read(BASE/'2026-12-14_intersection/per_run.tsv')}
    ir={r['name']:r for r in read(BASE/'2026-12-14_outer/examples.tsv')}
    tables=defaultdict(list)
    for r in read(root/'paths.tsv'):
        tables[r['panel']].append(r)
    for tag in ('real','shuffle'):
        rows=tables[tag]
        assert [r['key'] for r in rows]==list(old)
        assert all((bits(r,'Q')&1)==(bits(r,'R')&1) for r in rows)
        base=np.array([bits(r,'Q')&1 for r in rows],dtype=bool)
        column='exact' if tag=='real' else 'exact_shuffle'
        any_pair=np.array([int(r[column])>0 for r in old.values()])
        print(tag,"baseline",base.sum(),"any pair",any_pair.sum(),"disagree",sum(base!=any_pair))
        assert not np.any(base&~any_pair)
        if tag=="real":
            assert base.sum()==746 and np.array_equal(base,any_pair)
            for r in rows:
                if r['key'] in ir:
                    for m,t in [('literal','literal'),('flex','variable')]:
                        assert (int(r[m+'_visits'])>=0)==bool(int(ir[r['key']]['15_52_tail_'+t]))
            print("I507 permissive readings agree at all",len(ir),"loci")
    for tag,rows in tables.items():
        if tag in ('real','shuffle'):
            continue
        a=flags(rows,tag[0])
        codes=[i for i in range(256) if set(code(i))==set(tag[1:])]
        n=next(i for i in codes if code(i)==tag[1:])
        assert a[:,n].sum()==len(rows)==40
        print("plant",tag,"own",a[:,n].sum(),"same-spellings range",min(a[:,codes].sum(0)),max(a[:,codes].sum(0)))
    z=read(root/'paths.tsv')
    with (root/'problem').open() as f:
        n,w=map(int,next(f).split())
        for _ in range(n):
            next(f)
        texts={(p,k):x for k,p,x in (s.split() for s in f)}
    assert len(texts)==len(z)
    with (root/'rules.tsv').open('w') as out,(root/'changes.tsv').open('w') as ex:
        print("panel subset mode family index rule covered gain loss ceiling_gap".replace(' ','\t'),file=out)
        print("mode family rule effect key endings groups".replace(' ','\t'),file=ex)
        for tag in ('real','shuffle'):
            rows=tables[tag]
            subset=np.array([r['key'] in ir for r in rows])
            bench=np.array([bool(re.search("c[ktpf]h",texts[tag,r['key']])) for r in rows])
            for mode in ("literal","flex"):
                v=visits(rows,mode)
                sel=[i for i in range(256) if mode=='flex' or set(code(i))<={'0','2'}]
                print(tag,mode,"minimum visits, capped at 2",sorted(Counter(map(int,np.minimum(v,2))).items()))
                for title,keep in [('all',np.ones(len(rows),dtype=bool)),('ir',subset),('bench',bench)]:
                    print(tag,mode,title,"n",keep.sum(),"ceiling",sum(keep&(v>=0)),"zero",sum(keep&(v==0)),"one",sum(keep&(v==1)),"repeat",sum(keep&(v>1)))
                    for fam in ('Q','R'):
                        a=flags(rows,fam).astype(bool)
                        base=a[:,0]
                        ceiling=(keep&(v>=0)).sum()
                        assert not np.any(a[v<0][:,sel])
                        assert a[v==0][:,sel].all()
                        scores=a[keep].sum(0)
                        gains=a[keep&~base].sum(0)
                        losses=(~a[keep&base]).sum(0)
                        winners=[j for j in sel if scores[j]==max(scores[sel])]
                        first=winners[0]
                        print(fam,"best",scores[first],"of",ceiling,"ties",len(winners),"rep",code(first),"gain/loss",gains[first],losses[first],"constant d",scores[0])
                        for j in sel:
                            print(tag,title,mode,fam,j,code(j),scores[j],gains[j],losses[j],ceiling-scores[j],sep='\t',file=out)
                            if fam=="Q":
                                rot=((j&3)<<6)+(j>>2)
                                assert np.array_equal(a[:,j],a[:,rot])
                        if tag=='real' and title=='all':
                            for i in np.flatnonzero(base!=a[:,first]):
                                key=rows[i]['key']
                                x=texts[tag,key]
                                assert x==''.join(parts[key])
                                endings=','.join(re.findall('d?ai+r',x)) or '-'
                                print(mode,fam,code(first),'lost' if base[i] else 'gained',key,endings,'.'.join(parts[key]),sep='\t',file=ex)


if __name__=="__main__":
    report(Path(sys.argv[1]))
