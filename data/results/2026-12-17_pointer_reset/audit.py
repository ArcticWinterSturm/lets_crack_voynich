"""Check neighbours, unseen contacts and readings shared by ZL and IT."""
from corpus_reset import groups, spans
from screen import ROOT, Path, read, prepare, allowed, domain, LINE, save, argparse, Counter
from search import paths
from verify import KEY, best


def trace(words, mode):
    """Minimize changes, then changes inside words, and save one witness."""
    t,e=prepare(words)
    switches=allowed(t,e,mode)
    dp=[{} for _ in range(len(t)+1)]
    dp[0][None]=(0,0,())
    for i,starts in enumerate(dp[:-1]):
        for expected,(cost,internal,steps) in starts.items():
            for p,row in enumerate(KEY):
                jump=expected is not None and expected!=p
                if jump and i not in switches:
                    continue
                for x,w in enumerate(row):
                    if t[i:i+len(w)]!=w:
                        continue
                    q=(p+1)%4
                    target=dp[i+len(w)]
                    value=(cost+jump,internal+(jump and i not in e),
                           steps+((i,p+1,x+1,''.join(w),jump),))
                    if q not in target or value<target[q]:
                        target[q]=value
    cost,internal,steps=min(dp[-1].values())
    assert cost==best(t,switches)[0]
    return dict(resets=cost,inside=internal,offsets=' '.join(str(i) for i,p,x,w,j in steps if j),
                pieces=' '.join(('!' if j else '')+str(p)+'/'+str(x)+'='+w for i,p,x,w,j in steps))


def run(out):
    t,e=prepare(LINE)
    dom=domain('clip','follow',3,1079)
    given=paths(dom,1,t,allowed(t,e,'word'))[2]
    free=[[w for x,pool in enumerate(stage) for w in ([given[p,x]] if (p,x) in given else pool)]
          for p,stage in enumerate(dom)]
    examples=[]
    for mode in ('word','any'):
        shared=None
        for src in ('zl','it'):
            lines=dict(groups(src,read(src)))
            if mode=='word':
                for width in (5,len(lines['f77r.42'])):
                    sample=lines['f77r.42'][:width]
                    text,edges=prepare(sample)
                    print(src,'f77r.42',*sample,best(text,allowed(text,edges,mode)))
            windows={}
            counts=Counter()
            for loc,row in lines.items():
                text,edges=prepare(row)
                reset=allowed(text,edges,mode)
                fixed=best(text,reset)[0]
                relaxed=best(text,reset,free)[0]
                assert fixed is None or (relaxed is not None and relaxed<=fixed)
                scope='near' if loc.startswith('f108v.') else 'other'
                if loc=='f108v.40':
                    assert fixed==3
                    continue
                if fixed is not None:
                    counts[scope,'fixed']+=1
                    counts[scope,'longest_full']=max(counts[scope,'longest_full'],len(row))
                if relaxed is not None:
                    counts[scope,'upper']+=1
                if scope=='other':
                    for a,b,c in spans(row,mode,KEY,1):
                        if b-a>=5:
                            windows[loc,tuple(row[a:b])]=(a+1,b,c)
            print(src,mode,sorted(counts.items()))
            shared=set(windows) if shared is None else shared.intersection(windows)
            for loc,words in sorted(windows if src=='zl' else shared,key=lambda k:(-len(k[1]),k))[:1]:
                a,b,c=windows[loc,words]
                print('ZL' if src=='zl' else 'common',loc,a,b,c,*words)
            longest=max(len(w) for l,w in windows)
            for (loc,words),(a,b,c) in sorted(windows.items()):
                if len(words)==longest:
                    witness=trace(words,mode)
                    assert witness['resets']==c
                    examples.append(dict(src=src,mode=mode,loc=loc,first=a,last=b,text=' '.join(words),**witness))
            for side in ('left','right'):
                left=side=='left'
                row=lines['f108v.39' if left else 'f108v.41']
                ext=[]
                for k in range(1,len(row)+1):
                    words=row[-k:]+LINE if left else LINE+row[:k]
                    text,edges=prepare(words)
                    reset=allowed(text,edges,mode)
                    for name,table in [('fixed',KEY),('upper',free)]:
                        cost=best(text,reset,table)[0]
                        if cost is not None:
                            ext.append((name,k,cost))
                print(src,mode,side,row[-1] if left else row[0],ext)
        print('common max length',max(len(w) for l,w in shared))
    save(out/'examples.tsv',examples)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
