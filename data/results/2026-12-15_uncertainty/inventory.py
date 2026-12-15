"""Read recorded alternatives without importing the wheel reader."""
import re
import sys
import csv
from collections import Counter
from pathlib import Path
from box.sources import manuscript as ms
from reading_templates import read_pages,render_page
from page_readings import parse_word

ROOT=Path("../remotefox/cteni")
BRACE=re.compile(r"\{([^{}]+)\}")


def lines(text):
    return {f[0]:f[1].split("#")[0].strip() for f in (s.split("\t") for s in text.splitlines() if s.startswith("f"))}


def groups(body):
    return re.split(r" */ *| *, *| +",body) if body else []


def manuscript():
    pages=ms.read_pages()
    source=ms.pages(reading="remotefox",kind="P",only=frozenset(pages),unsure="defined")
    originals=read_pages(set(pages))
    raw={}
    fresh={}
    for p in pages:
        raw.update(lines((ROOT/f"{p}.txt").read_text()))
        fresh.update(lines(render_page(originals[p])))
    assert raw.keys()==fresh.keys()
    return source,raw,fresh


def inventory(source,raw,fresh):
    pwords={(w.locus,w.index):w for w in source.words()}
    for locus,body in raw.items():
        old=Counter(tuple(sorted(x.split('|'))) for x in BRACE.findall(fresh[locus]))
        new=Counter(tuple(sorted(x.split('|'))) for x in BRACE.findall(body))
        for i,word in enumerate(groups(body)):
            matches=list(BRACE.finditer(word))
            assert len(matches)==word.count('{')==word.count('}')<=1
            if (locus,i) in pwords:
                assert pwords[locus,i].variants==parse_word(word,"defined").variants
            if not matches and not word.endswith('?'):
                continue
            opts=matches[0][1] if matches else '?'
            key=tuple(sorted(opts.split('|')))
            if old[key]:
                origin="shared"
                old[key]-=1
            else:
                origin="new"
            v=parse_word(word,"defined").variants
            yield (locus,i+1,int((locus,i) in pwords),word,opts,"/".join(v),origin,int(new[key]>1 and key in old))


def stretches(source,raw):
    for line in source.lines():
        parts=[]
        for w in line:
            if w.before=='/' or not all(re.fullmatch('[a-z]+',s) for s in w.variants):
                if parts:
                    yield parts
                parts=[]
            if all(re.fullmatch('[a-z]+',s) for s in w.variants):
                parts.append((w,groups(raw[w.locus])[w.index]))
        if parts:
            yield parts


def panel(source,raw):
    for parts in stretches(source,raw):
        first=parts[0][0]
        seq=''
        marks=[]
        ids=[]
        for w,word in parts:
            ids.extend([w.index]*len(w.written))
            if len(w.variants)>1:
                b=BRACE.search(word)
                left=word[:b.start()]
                right=word[b.end():].rstrip('?')
                assert all(t.startswith(left) and t.endswith(right) for t in w.variants)
                choices=tuple(t[len(left):len(t)-len(right)] for t in w.variants)
                assert all(choices)
                j=len(seq)+len(left)
                marks.append((j,j+len(choices[0]),choices))
            seq+=w.written
        yield first,seq,ids,marks


def main(root):
    source,raw,fresh=manuscript()
    marks=list(inventory(source,raw,fresh))
    with (root/"inventory.tsv").open('w') as f:
        print("locus group P written options defined provenance repeated".replace(" ","\t"),file=f)
        for row in marks:
            print(*row,sep="\t",file=f)
    print("pages",*ms.read_pages(),"P lines",len(source.lines()),"P groups",len(source.words()))
    print("braces",len(marks),"word question marks",sum(z.endswith('?') for s in raw.values() for z in groups(s)))
    print("defined alternatives",sum('/' in r[5] for r in marks),"multiple matches",sum(r[-1] for r in marks))
    print("origin",Counter(r[-2] for r in marks))
    print("sets",Counter('/'.join(sorted(r[4].split('|'))) for r in marks))
    print("r/s",Counter(r[-2] for r in marks if set(r[4].split('|'))=={'r','s'}))
    print("unchanged templates",sorted(p.stem for p in ROOT.glob("*.txt") if p.stem not in ms.read_pages() and lines(p.read_text())==lines(render_page(read_pages({p.stem})[p.stem]))))
    totals=Counter()
    for first,seq,ids,m in panel(source,raw):
        totals["included groups"]+=len(set(ids))
        totals["alternatives"]+=len(m)
        for i in range(len(seq)-6):
            if seq[i]=='q':
                totals["q"]+=1
                if any(j<i+7 and k>i for j,k,v in m):
                    totals["marked"]+=1
                    print(first.locus,i,seq[i:i+7])
    print(totals)


if __name__=="__main__":
    main(Path(sys.argv[1]))
