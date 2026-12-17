"""Can the direction of prediction identify the alternating setting?"""
from paths_e import (ROOT,SIB,Path,ABC,LETTERS,save,np,argparse,latin17,
                     product,reader,follow,random)
from parity_e import score
from collections import Counter


def histograms(lang):
    data=[]
    for p in sorted((SIB.parent/'period').glob(lang+'_*.txt')):
        t=np.array(latin17.fold(p.read_text().lower()),dtype=np.int64)
        code=t.copy()
        hist=[]
        for i in [1,2,3]:
            code=17*code[:-1]+t[i:]
            hist.append(np.bincount(code,minlength=17**(i+1)).reshape(-1,17))
        data.append(hist)
    return [np.stack(h) for h in zip(*data)]


def predict(counts):
    a,b,c=counts
    if not c.sum():
        return '-'
    train=[]
    for v in [a,b]:
        other=v.sum(axis=0)-v
        # The e column of c is zero. Only the 16 non-e outcomes contribute.
        train.append(np.log2((other+.5)/(other.sum(axis=1,keepdims=True)+8)))
    return round(float(((train[0]-train[1])*c).sum()/c.sum()),6)


def sample(hist,perm,inv,x):
    seq,states=follow(inv,1,x+'eee')
    key=0
    out=[]
    for i,letter in enumerate(seq[1:]):
        key=17*key+perm[LETTERS.index(letter)]
        columns=[perm[inv[states[i+1],y][0]] for y in ABC]
        assert sorted(columns)==list(range(17))
        counts=hist[i][:,key,:][:,columns]
        counts[:,ABC.index('e')]=0
        out.append(counts)
    return np.array(out)


def run(out):
    toy=np.zeros((3,2,17),dtype=int)
    toy[0,:,0]=toy[2,:,0]=toy[1,:,1]=1
    assert predict(toy)==round(score(Counter('d'),Counter('y'),'d'),6)
    rows=[]
    for lang in ['latin','italianmed']:
        hist=histograms(lang)
        for tag,h in [('normal',1),('cycle',7),('k',10),('t',12)]:
            for k in [18,35]:
                inv=reader(k,h)
                for i in range(64):
                    perm=list(range(17))
                    random.Random(58000+i).shuffle(perm)
                    a,b=[sample(hist,perm,inv,x) for x in 'kt']
                    # The k and t predictions need separate denominators.
                    n,m=int(a[2].sum()),int(b[2].sum())
                    s,t=predict(a),predict(b)
                    bits=round(((s*n if n else 0)+(t*m if m else 0))/(n+m),5) if n+m else '-'
                    rows.append(dict(language=lang,mode=tag,k=k,seed=58000+i,k3=n,t3=m,total=n+m,bits=bits))
    save(out/'calibrate.tsv',rows)
    for tag in ['normal','cycle','k','t']:
        for threshold in [1,139]:
            bits=[r['bits'] for r in rows if r['mode']==tag and r['total']>=threshold]
            print(tag,threshold,len(bits),'positive',sum(v>0 for v in bits),
                  'median',round(float(np.median(bits)),5) if bits else '-',
                  'below manuscript',sum(v<=-.69334 for v in bits))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
