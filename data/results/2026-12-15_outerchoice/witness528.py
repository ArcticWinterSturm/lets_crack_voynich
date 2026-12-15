"""One fixed selector per search using sets of absolute positions for its predecessor."""
from collections import defaultdict, Counter
from functools import lru_cache
import sys
import re
from pathlib import Path
from report528 import read,BASE
from supply528 import visit,shifted,SPELL,panel

ALL=(1<<68)-1


def solver(family,code):
    g=shifted(15,52)
    edges=defaultdict(list)
    left=defaultdict(list)
    for row in g.values():
        for e in row:
            s,t,d,z,_=e
            choices=[(z,ALL,'-')]
            if visit(e):
                choices=[]
                for c in sorted(set(code)):
                    if family=='Q':
                        mask=sum(((1<<17)-1)<<(17*i) for i in range(4) if code[i]==c)
                    else:
                        mask=ALL if c==code[2*(s%2)+t%2] else 0
                    if mask:
                        choices.append((SPELL[int(c)]+z[1:],mask,SPELL[int(c)]))
            for w,m,h in choices:
                edges[s,w[0]].append((s,t,d,w,m,h,0))
                for i in range(len(w)):
                    left[w[i]].append((s,t,d,w,m,h,i))
    def solve(text,trace=False):
        def continuations(s,i):
            options=edges[s,text[i]] if i else left[text[i]]
            for a,t,d,w,m,h,k in options:
                j=min(len(text),i+len(w)-k)
                if text.startswith(w[k:k+j-i],i):
                    after=valid(t,j)&m
                    if after:
                        yield ((after>>d)|(after<<(68-d)))&ALL,(a,t,d,w,h,k,j)
        @lru_cache(None)
        def valid(s,i):
            if i==len(text):
                return ALL
            result=0
            for mask,_ in continuations(s,i):
                result|=mask
                if result==ALL:
                    break
            return result
        positions=valid(-1,0)
        if not trace or not positions:
            return bool(positions)
        x=(positions&-positions).bit_length()-1
        i=0
        s=-1
        path=[]
        while i<len(text):
            a,t,d,w,h,k,j=next(e for mask,e in continuations(s,i) if mask>>x&1)
            y=(x+d)%68
            assert s==-1 or a==s
            assert w[k:k+j-i]==text[i:j]
            if h!='-':
                index=y//17 if family=='Q' else 2*(a%2)+t%2
                assert h==SPELL[int(code[index])]
            path.append((i,j,a,t,x,y,y//17+1,h,w,text[i:j]))
            i,s,x=j,t,y
        return path
    return solve


def main(root):
    paths=read(root/'paths.tsv')
    originals={r['key']:r for r in paths if r['panel']=='real'}
    rows=list(panel())
    grid=next(r for r in read(BASE/'2026-12-14_intersection/grid.tsv') if r['a']=='15' and r['b']=='52')
    for tag,field in (('real','real'),('shuffle','perm')):
        for b in (0,1):
            n=sum(int(r['Q'],16)&1 for r in paths if r['panel']==tag and int(re.match('f([0-9]+)',r['key'])[1])%2==b)
            assert n==int(grid[f'exact_{field}{b}'])
    print("Both exact baseline panels match I504 at (15,52), separately for even and odd folios.")
    for fam in ("Q","R"):
        print("f66r.58.1",fam,"passing rules",int(originals["f66r.58.1"][fam],16).bit_count())
        fails=[r['key'] for r in originals.values() if int(r["flex_visits"])>1 and not int(r[fam],16)]
        print(fam,"repeated sites with no rule",len(fails),*fails)
    for fam,code in [('Q','2110'),('R','0210')]:
        k=sum(int(c)<<(2*i) for i,c in enumerate(code))
        solve=solver(fam,code)
        n=hits=0
        for key,f,h,x,y in rows:
            r=originals[key]
            if int(r['flex_visits'])<2:
                continue
            n+=1
            ok=solve(x)
            assert ok==bool(int(r[fam],16)>>k&1)
            hits+=int(ok)
            if key=='f66r.58.1' and fam=='Q':
                trace=solve(x,True)
                with (root/'f66r.tsv').open('w') as out:
                    print("start stop state_in state_out previous destination quadrant outer29 emission visible".replace(" ","\t"),file=out)
                    for item in trace:
                        print(*item,sep='\t',file=out)
                        if item[7]!='-':
                            print(key,"special",item)
                assert "".join(z[-1] for z in trace)==x
        print("Independent",fam,code,"on repeated visits",hits,"of",n)
    for mode in ('literal','flex'):
        for family in ('Q','R'):
            a=[r for r in read(root/'rules.tsv') if r['family']==family and r['mode']==mode and r['subset']=='all']
            winners=[]
            for tag in ('real','shuffle'):
                top=max(int(r['covered']) for r in a if r['panel']==tag)
                winners.append({r['rule'] for r in a if int(r['covered'])==top and r['panel']==tag})
            print(mode,family,"shared winners",len(set.intersection(*winners)))
            if family=='Q':
                print("Winning rotation classes",sorted({min(k[j:]+k[:j] for j in range(4)) for k in winners[0]}))


if __name__=="__main__":
    main(Path(sys.argv[1]))
