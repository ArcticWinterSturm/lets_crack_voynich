"""Reorder each held line while preserving endpoints and all adjacent counts."""
from collections import Counter, defaultdict
from check import HERE, Path, lines, summary, setting, menu, np, save, argparse, random
from gaps import SIGNS


def shuffle_path(text,rng):
    out=defaultdict(list)
    for a,b in zip(text,text[1:]):
        out[a].append(b)
    for row in out.values():
        rng.shuffle(row)
    path=[text[0]]
    done=[]
    while path:
        options=out[path[-1]]
        if options:
            path.append(options.pop())
        else:
            done.append(path.pop())
    done.reverse()
    assert done[0]==text[0] and done[-1]==text[-1]
    assert Counter(zip(text,text[1:]))==Counter(zip(done,done[1:]))
    return tuple(done)


def shuffled(text,edges,mode,rng):
    if mode=='fixed':
        return shuffle_path(text,rng),edges
    assert mode=='space'
    seq=[]
    for i,x in enumerate(text):
        if i and i in edges:
            seq.append('|')
        seq.append(x)
    seq=shuffle_path(seq,rng)
    row=[]
    new={0,len(text)}
    for x in seq:
        if x=='|':
            new.add(len(row))
        else:
            row.append(x)
    assert len(new)==len(edges)
    return tuple(row),new


def score(text,edges,words):
    # For 17.5 degrees the order is 1,4,3,2. Store the next cost by arm.
    dp=[[0]*4 for _ in range(len(text)+1)]
    for i in range(len(text)-1,-1,-1):
        escape=min(dp[i+1])+1
        row=[escape]*4
        for n in range(1,min(3,len(text)-i)+1):
            for p in words.get(text[i:i+n],()):
                row[p]=min(row[p],dp[i+n][p-1])
        dp[i]=[min(row)]*4 if i in edges else row
    return dp[0][0]


def run(out):
    rows=[r for r in lines('zl') if not r[1]]
    tables=[]
    for item in summary(out):
        key=setting(item)
        if item['mode']=='any':
            assert {w[0] for arm in menu(key,'short') for w in arm if len(w)==1}==set(SIGNS)
            continue
        assert key==('pair','follow',2,-1,175)
        words=defaultdict(list)
        for p,row in enumerate(menu(key,item['table'])):
            for w in row:
                words[w].append(p)
        tables.append(words)
    rng=random.Random(586)
    results=[]
    for mode in ('actual','fixed','space'):
        for repeat in range(1 if mode=='actual' else 19):
            total=[0,0]
            moved=0
            for loc,f,t,e in rows:
                a,b=(t,e) if mode=='actual' else shuffled(t,e,mode,rng)
                moved+=a!=t or b!=e
                for j,words in enumerate(tables):
                    total[j]+=score(a,b,words)
            results.append(dict(mode=mode,repeat=repeat,changed=moved,relax=total[0],short=total[1]))
        for field in ('relax','short'):
            values=[r[field] for r in results if r['mode']==mode]
            print(mode,field,min(values),int(np.median(values)),max(values),flush=True)
    save(out/'nulls.tsv',results)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
