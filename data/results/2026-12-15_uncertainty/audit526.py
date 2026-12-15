"""Post hoc diagnosis of the recorded failures. Reuse exactly the scored windows."""
import re
from collections import Counter,defaultdict
from readability import Reader
from sites526 import local,HOOK,planted
from inventory import manuscript,panel
from windows import model
from compare import tail

def direct(g):
    # Independent unrestricted forward reachability from a movable left clip.
    heads=defaultdict(set)
    for row in g.values():
        for _,t,d,z,_ in row:
            for i,c in enumerate(z):
                heads[c].add((t,z[i:]))
    def test(w):
        ends=[set() for _ in w]
        for j in range(len(w)):
            for t,z in (heads[w[0]] if not j else ((e[1],e[3]) for s in ends[j] for e in g[s])):
                if z.startswith(w[j:]):
                    return True
                if w.startswith(z,j):
                    ends[j+len(z)].add(t)
        return False
    return test


def locate():
    source,raw,_=manuscript()
    hooks=0
    blocked=set()
    for first,text,ids,marks in panel(source,raw):
        hooks+=len(HOOK.findall(text))
        for a,b,v in marks:
            if set(v)!={'r','s'}:
                continue
            j=min(max(a-3,0),len(text)-7)
            for hit in re.finditer("ai+[rs]",text[j:j+7]):
                pos=j+hit.end()-1
                blocked.add((first.locus,first.index,pos))
                print(first.locus,"mark at group",ids[a]+1,"runs into",hit.group(),"at group",ids[pos]+1,"marked terminal",pos==a)
    print("different terminal positions",len(blocked),"standalone anchors",hooks)


def verify(a,anchors):
    g=model(a)
    outputs=set(e[3] for row in g.values() for e in row)
    n=sum(z.endswith('i') for z in outputs)
    pairs=sum(bool(re.search('i[rs]',z)) for z in outputs)
    print(a,"distinct outputs",len(outputs),"end i",n,"contain ir or is",pairs)
    assert not n and not pairs
    test=direct(g)
    reader=Reader(g)
    count=Counter()
    post=[]
    variants=set()
    for locus,i,j,k,hook,mark,v,span in anchors:
        variants.update(span)
        if hook:
            blocked=bool(re.search("ai+[rs]",span[0]))
            fail=int(not reader.fits(span[0]))
            post.append((k+(blocked,),int(mark),fail))
            count[mark,blocked,"n"]+=1
            count[mark,blocked,"fail"]+=fail
    for z in sorted(variants):
        assert test(z)==reader.fits(z),z
    print(a,"direct agreement",len(variants),"distinct local windows")
    for mark in (True,False):
        for blocked in (True,False):
            print(a,"marked",mark,"has ai+[rs]",blocked,"fail/total",count[mark,blocked,"fail"],count[mark,blocked,"n"])
    tail(post,str(a)+" diagnostic only, matched also on ai+[rs]")
    if a==15:
        for original,x,y in planted(g):
            assert HOOK.match(x,3) and HOOK.match(y,3)
            if not reader.fits(x):
                print("failed plant",original,x,"paired with",y)


if __name__=="__main__":
    locate()
    anchors=list(local())
    for a in (15,0):
        verify(a,anchors)
