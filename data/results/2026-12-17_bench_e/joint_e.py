"""Enumerate all label combinations clearing both nested prefix requirements."""
from paths_e import (ROOT,SIB,Path,ABC,LETTERS,save,np,argparse,permutations,latin17,csv,
                     Counter,defaultdict,product,reader,follow,panels,segment,pattern,random)
import re


def load():
    with (SIB.parent/'corpus'/'tokens.tsv').open() as f:
        den=sum(len(r['written']) for r in csv.DictReader(f,delimiter='\t')
                if r['kind']=='P' and r['page'] not in ('f57v','f66r'))
    words=[]
    for _,w,_ in panels()['agreement'].values():
        try:
            segment(ABC,w)
        except ValueError:
            continue
        words.append(w)
    return den,requirements(words)


def requirements(words):
    req={}
    for x in 'kt':
        for rest in ('','e','ee','eee','ed','ey','eed','eey'):
            w='qo'+x+rest
            req[w]=sum(s.startswith(w) for s in words)
    return req


def initial(text,den,req):
    n=len(text)
    hist=[Counter(text[j:j+i] for j in range(n-i+1)) for i in [2,3,4]]
    pools=[defaultdict(list),defaultdict(list)]
    for w in hist[-1]:
        for pool,x in zip(pools,'kt'):
            if all(tab[w[:i+2]]*den>=req['qo'+x+'e'*i]*n for i,tab in enumerate(hist)):
                pool[w[0]].append(w)
    for a,items in pools[0].items():
        for u,v in product(items,pools[1][a]):
            yield u,v,pattern((u,v))


def extend(text,den,req,pair,h,k):
    # Reuse exactly the same inverse row when two prefixes end together.
    inv=reader(k,h)
    alphabet={}
    for w,seq in zip(('qokee','qotee'),pair):
        for label,c in zip(follow(inv,1,w)[0][1:],seq,strict=True):
            assert alphabet.setdefault(label,c)==c
    assert len(set(alphabet.values()))==len(alphabet)
    groups=defaultdict(list)
    for w,seq in zip(('qokee','qotee'),pair):
        for i in [4,5]:
            p=w[:i]
            state=follow(inv,1,p)[1][-1]
            j=inv[state,'e'][0]
            seen=Counter(re.findall('(?='+seq[:i-1]+'(.))',text))
            groups[state].append((p,LETTERS[j],seen))
    missing=sorted({letter for g in groups.values() for _,letter,_ in g if letter not in alphabet})
    best=third=dy=sum(req.values())*len(text)
    for more in permutations(sorted(set(LETTERS)-set(alphabet.values())),len(missing)):
        assign={**alphabet,**dict(zip(missing,more))}
        ecost=dcost=0
        for g in groups.values():
            en=assign[g[0][1]]
            if any(len(p)==5 and freq[en]*den<req[p+'e']*len(text) for p,_,freq in g):
                ecost+=sum(max(0,req[p+'e']*len(text)-freq[en]*den) for p,_,freq in g if len(p)==5)
            dcost+=min(sum(max(0,req[p+c]*len(text)-freq[v]*den) for p,_,freq in g for c,v in [('d',a),('y',b)])
                      for a,b in permutations(sorted(set(LETTERS)-{en}),2))
        best=min(best,ecost+dcost)
        third=min(third,ecost)
        dy=min(dy,dcost)
    return best,third,dy


def planted(h,k):
    inv=reader(k,h)
    rng=random.Random(h*580+k)
    labels=list(LETTERS)
    rng.shuffle(labels)
    mapping=dict(zip(LETTERS,labels))
    text=''
    rows=[]
    state=rng.randrange(1,69)
    for _ in range(3):
        for x,r in product('kt',('eee','ed','ey','eed','eey')):
            w='qo'+x+r
            rows.append(w)
            raw,path=follow(inv,state,w)
            state=path[-1]
            text+=''.join(mapping[c] for c in raw)
    pair=tuple(''.join(mapping[c] for c in follow(inv,1,w)[0][1:]) for w in ['qokee','qotee'])
    req=requirements(rows)
    assert (*pair,pattern(pair)) in list(initial(text,len(text),req))
    assert extend(text,len(text),req,pair,h,k)==(0,0,0)


def run(out):
    den,req=load()
    print(den,req)
    with (out/'paths.tsv').open() as f:
        modes={}
        groups=defaultdict(set)
        for r in csv.DictReader(f,delimiter='\t'):
            modes.setdefault(r['mode'],(int(r['home']),int(r['k']),tuple(r['short'].split())))
            inv=reader(int(r['k']),int(r['home']))
            traces=[follow(inv,1,w) for w in ('qokeee','qoteee')]
            shape=pattern(tuple(a[1:] for a,b in traces))
            ends=tuple(b[i] for a,b in traces for i in [3,4])
            groups[r['mode']].add((shape,tuple(ends.index(v) for v in ends)))
    assert all(len(v)==1 for v in groups.values()) and len(groups)==4
    for tag,(h,k,_) in modes.items():
        for kg in [18,35]:
            planted(h,kg)
        print(tag,'planted ok')
    rows=[]
    for lang in ('latin','italianmed'):
        for p in sorted((SIB.parent/'period').glob(lang+'_*.txt')):
            text=''.join(LETTERS[i] for i in latin17.fold(p.read_text().lower()))
            possible=list(initial(text,den,req))
            for tag,(h,k,pat) in modes.items():
                survivors=[(u,v) for u,v,shape in possible if shape==pat]
                costs=[extend(text,den,req,pair,h,kg) for pair in survivors for kg in [18,35]]
                assert costs[::2]==costs[1::2]
                joint,e3,dy=zip(*costs[::2]) if costs else ([],[],[])
                rows.append(dict(book=p.stem,mode=tag,pairs=len(survivors),
                                 labels=' '.join(u+'/'+v for u,v in survivors) or '-',
                                 min_extra=round(min(joint)/len(text),3) if costs else '-',
                                 third_only=e3.count(0),dy_only=dy.count(0),after=joint.count(0)))
    save(out/'joint.tsv',rows)
    for tag in modes:
        pool=[r for r in rows if r['mode']==tag]
        print(tag,'books',sum(r['pairs']>0 for r in pool),'after',sum(r['after'] for r in pool))
        for r in pool:
            if r['pairs']:
                print(r)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
