"""Test deterministic doubling at physical e sources in the I487 UNIT reader."""

from collections import Counter, defaultdict
from functools import lru_cache

from cutstep import arcs, cut, slots
from estep import original, paths

FORMS = ("qokey", "qokedy", "qokeey", "qokeedy")
PRIMARY = 3


def source(r, s, t, d):
    gap, last = divmod(s, 2)
    k = t % 2
    slot = (d + (last-k)*gap) % 68
    head = r[1][(d-(13,32)[last]) % 68][0]
    inner = r[k+3][slot][int(bool(head))]
    flag = 0
    if k and slot == 11:
        assert inner == "e"
        assert not (last and head)
        flag = 4 if last else (2 if head else 1)
    if not k and slot == 52 and not head:
        assert inner == "ke"
        flag = 8
    if not k and slot in (4,7) and head:
        assert inner == "ey"
        flag = 16
    return head, inner, flag


@lru_cache(None)
def base():
    r = slots(cut.UNIT,False,False)
    result = []
    for row in arcs(r).values():
        for s,t,d,w,_ in row:
            h, v, flag = source(r,s,t,d)
            assert w == h+v
            result.append((s,t,d,h,v,flag))
    return result


def graph(mask):
    result = defaultdict(list)
    for s,t,d,h,v,flag in base():
        w = h+(v.replace("e","ee") if flag & mask else v)
        result[s].append((s,t,d,w,flag))
    return result


def index(g):
    # A query may fit inside one move. Otherwise its first part ends a
    # move and its last part begins a move. Only interior moves must be whole.
    inside = set()
    ends = defaultdict(int)
    starts = defaultdict(int)
    whole = defaultdict(dict)
    for row in g.values():
        for s,t,d,w,flag in row:
            whole[w][s] = whole[w].get(s,0) | (1 << t)
            for i in range(len(w)):
                ends[w[i:]] |= 1 << t
                starts[w[:i+1]] |= 1 << s
                for j in range(i+1,len(w)+1):
                    inside.add(w[i:j])

    def accepts(x):
        if x in inside:
            return True
        reached = [0]*len(x)
        for i in range(1,len(x)):
            reached[i] |= ends.get(x[:i],0)
            if reached[i] & starts.get(x[i:],0):
                return True
            if reached[i]:
                for j in range(i+1,len(x)):
                    for s, targets in whole.get(x[i:j],{}).items():
                        if reached[i] & (1 << s):
                            reached[j] |= targets
        return False
    return accepts


def sample():
    return Counter(w for ref,w in original())


def fragments(groups):
    c = Counter()
    for w,n in groups.items():
        for a in range(len(w)):
            for b in range(a+3,min(len(w),a+7)+1):
                if "e" in w[a:b]:
                    c[w[a:b]] += n
    return c


def main():
    words = sample()
    raw = fragments(words)
    test = {x for x,n in raw.items() if n>=10}
    print("counts",[(x,raw[x]) for x in FORMS])
    print("move source flags",sorted(Counter(e[-1] for e in base()).items()))
    normal = graph(0)
    for x in FORMS:
        cnt = Counter()
        for p in paths(normal,x):
            z = "".join(e[3] for e in p)
            i = z.index(x) + x.index("e")
            for s,t,d,w,flag in p:
                if i < len(w):
                    cnt[flag] += 1
                    break
                i -= len(w)
        print("first e in", x, sorted(cnt.items()))
    orig = set(filter(index(normal),test))
    print("frequent fragments",len(test),"baseline writable",len(orig))
    print("mask lost gained lost occurrence sum (overlapping) most frequent losses")
    for mask in range(32):
        g = graph(mask)
        accepts = index(g)
        ok = set(filter(accepts,test))
        lost = orig-ok
        top = sorted(((raw[x],x) for x in lost),reverse=True)
        print(mask,len(lost),len(ok-orig),sum(n for n,x in top),top[:5])
        if mask == PRIMARY:
            for n,x in top[:5]:
                witness = next(paths(normal,x))
                assert next(paths(g,x),None) is None
                print("baseline witness",x,[(a,b,d,w) for a,b,d,w,f in witness])
                print("sample sites",[(ref,w) for ref,w in original() if x in w][:4])
            for x in FORMS:
                assert accepts(x) == (next(paths(g,x),None) is not None)


if __name__ == "__main__":
    main()
