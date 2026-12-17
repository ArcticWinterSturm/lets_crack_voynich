"""Count all folded substrings with the equality patterns forced by the sample."""
from gaps import ROOT,Path,np,save,Counter,argparse
from box.plaintext import latin17
import csv
from recipe import decode,embedded

SAMPLE='sheeal qokeedy qokeedy qokeedy qotey'


def pattern(seq):
    seen={}
    return ''.join(seen.setdefault(x,chr(65+len(seen))) for x in seq)


def count(a,seq):
    z=len(seq)
    assert seq[3:7]*3==seq[3:15] and seq[15]==seq[3]
    starts=np.flatnonzero(np.lib.stride_tricks.sliding_window_view(a[:-4]==a[4:],9).all(axis=1))
    repeats=len(starts)
    n=0
    full=0
    for i in starts:
        if pattern(a[i:i+13])==pattern(seq[3:16]):
            n+=1
            if i>=3 and i+15<=len(a):
                full+=pattern(a[i-3:i+15])==pattern(seq)
    return repeats,n,int(full)


def run(out):
    rows=[]
    with (out/'fixed.tsv').open() as f:
        paths=list(csv.DictReader(f,delimiter='\t'))
    compatible=0
    for r in paths:
        t=r['slots'].split()
        assert any(t[i:i+9]==t[i+4:i+13] for i in range(len(t)-12))
        left,right=int(r['skip']),int(r['tail'])
        text=''.join(r['pieces'].split())
        keep=(not left or text.startswith('in'[-left:])) and (not right or text.endswith('qo'[:right]))
        assert keep==(left==right==0)
        if keep:
            assert r['g']=='fixed' and r['d']=='-1'
            assert t[3:12]==t[7:16]
            compatible+=1
    print('period 4 over 13 inputs',len(paths),'matching the actual edges',compatible)
    for h in (1314,2264):
        seq=[x for _,x,_ in decode(embedded(h),2,SAMPLE)]
        assert len(seq)==18
        plant=np.array(seq)
        assert count(plant,seq)[-1]==1
        for lang in ('latin','italianmed'):
            for f in sorted((ROOT.parents[1]/'period').glob(lang+'_*.txt')):
                text=np.array(latin17.fold(f.read_text().lower()))
                a,b,c=count(text,seq)
                short=int(np.lib.stride_tricks.sliding_window_view(text[:-4]==text[4:],8).all(axis=1).sum())
                # Check the length-13 claim by literal search, independent of the array comparisons.
                if h==1314:
                    import re
                    assert len(re.findall(r'(?=(.{4})\1\1.)',''.join(chr(65+v) for v in text)))>=a
                    textstr=''.join(chr(65+v) for v in text)
                    other=sum(textstr[m.start()]==textstr[m.start()+12] for m in re.finditer(r'(?=(.{4})\1\1.)',textstr))
                    assert a==other
                rows.append(dict(h=h,book=f.stem,n=len(text),twelve=short,period=a,core=b,full=c))
        print(h,pattern(seq),pattern(seq[3:16]),*[sum(r[k] for r in rows if r['h']==h) for k in ('n','twelve','period','core','full')])
    save(out/'books.tsv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
