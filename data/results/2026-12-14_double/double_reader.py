"""Follow contiguous output directly from the possible first q in a book."""

from collections import defaultdict
from functools import lru_cache

from plain import rings

RINGS = next(rings())
D = "qokeedy"
Y = "qokeey"
CHECK = D*3+"qotey"+Y*2


def reader(a,b,mode):
    """Represent the two pointers relative to the selected one, set to zero."""
    states=frozenset((p if k else 0,0 if k else p,k)
                     for p in range(68) for k in range(2))

    def moves(state,delta):
        x,y,last=state
        assert state[last]==0
        for d in range(delta,68,17):
            h=RINGS[1][(d-(a,b)[last])%68][0]
            for k,old in enumerate((x,y)):
                slot=(d-old)%68
                w=h+RINGS[3+k][slot][int(bool(h))]
                if not last and k and slot==11 and h:
                    w+="e"
                if not w or "@" in w:
                    continue
                new=((x-d)%68,0,1) if k else (0,(y-d)%68,0)
                yield new,w

    def turn(group):
        if mode==34:
            return group | {((x+34)%68,0,1) if k else (0,(y+34)%68,0)
                            for x,y,k in group}
        if mode==1:
            rings={s[2] for s in group}
            return {s for s in states if s[2] in rings}
        return group

    @lru_cache(None)
    def options(state,d):
        return tuple(moves(state,d))

    # When no center is requested, many candidate starts have identical
    # prefixes. Memoize one-letter advances for that fixed output.
    @lru_cache(maxsize=16384)
    def advance(text,live,d):
        out=defaultdict(set)
        best=0
        for j,group in live:
            source=turn(group) if d==0 else group
            for state in source:
                for t,w in options(state,d):
                    if w[0]!=text[j]:
                        continue
                    end=j
                    for ch in w:
                        if end==len(text) or text[end]!=ch:
                            break
                        end+=1
                    best=max(best,end)
                    if end==j+len(w) and end<len(text):
                        out[end].add(t)
        return tuple((i,frozenset(turn(g) if d==0 else g))
                     for i,g in sorted(out.items())),best

    def prefix(seq,start,text):
        assert start>=1
        active=((0,states),)
        best=0
        for i in range(start,min(len(seq),start+len(text))):
            active,size=advance(text,active,(seq[i]-seq[i-1])%17)
            best=max(best,size)
            if not active or best==len(text):
                break
        return best

    def follow(seq,start,text,boundary=None):
        # Track the input index at the requested output boundary, if any.
        live={(0,-1):states}
        best=0
        centers=set()
        for i in range(start,min(len(seq),start+len(text))):
            if not live:
                break
            after=defaultdict(set)
            delta=(seq[i]-seq[i-1])%17 if i else None
            for (j,tag),group in live.items():
                if j==boundary:
                    tag=i
                for d in (range(17) if delta is None else (delta,)):
                    source=turn(group) if d==0 else group
                    for state in source:
                        for t,w in options(state,d):
                            if w[0]!=text[j]:
                                continue
                            end=j
                            for ch in w:
                                if end==len(text) or text[end]!=ch:
                                    break
                                end+=1
                            best=max(best,end)
                            if end==len(text):
                                centers.add(tag)
                            elif end==j+len(w):
                                after[end,tag,d==0].add(t)
            live=defaultdict(set)
            for (end,tag,repeat),group in after.items():
                live[end,tag].update(turn(group) if repeat else group)
        return best,centers
    follow.prefix=prefix
    return follow
