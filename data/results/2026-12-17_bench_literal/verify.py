"""Re-read IVTFF before corpus layers and verify the literal ledger by regex."""
from literal import ROOT,DATA,Path,csv,hashlib,Counter,defaultdict,save,argparse
from itertools import product
import re,corpus


def run(out):
    data=list(csv.DictReader((out/'windows.tsv').open(),delimiter='\t'))
    for panel,name,table in [('zl','ZL3b-n.txt','tokens.tsv'),('it','IT2a-n.txt','tokens_it.tsv')]:
        path=DATA/name
        raw=[(r.page,str(r.locus),str(r.place),r.written) for r in corpus.read_source(source=path) if r.kind=='P']
        with (DATA/'corpus'/table).open() as f:
            saved=[(r['page'],r['locus'],r['place'],r['written']) for r in csv.DictReader(f,delimiter='\t') if r['kind']=='P']
        assert raw==saved
        ledger=Counter((r['loc'],int(r['gallows_index']),r['form']) for r in data if r['sample']==panel)
        check=Counter()
        for form in ('Xch','chX','cXh','eXe','Xee','eeX'):
            expr=re.compile('(?='+form.replace('X','([ktpf])')+')')
            for p,l,i,w in raw:
                if p in ('f66r','f57v') or '?' in w:
                    continue
                for m in expr.finditer(w):
                    check[f'{p}.{l}.{i}',m.start(1)+1,form]+=1
        assert check==ledger
        print(panel,len(raw),'pre-layer words',len(check),'windows',hashlib.sha256(path.read_bytes()).hexdigest())
    body={}
    for path in sorted((DATA.parent/'remotefox'/'cteni').glob('*.txt')):
        for line in path.read_text().splitlines():
            t=line.split('#')[0].strip().split('\t')
            if len(t)>=2:
                body[t[0]]=t[1]
    pool=defaultdict(list)
    for r in data:
        if r['sample']!='manual' or r['windows']!='1' or r['form'] not in ('cXh','Xch') or r['left'] not in ('ch','sh','o'):
            continue
        line=r['loc'].rsplit('.',1)[0]
        assert r['word'] in re.split(r'[ ,/]+',body[line]),(line,r['word'],body[line])
        pool[line.split('.')[0],r['x'],r['tail']].append(r)
    pairs=[]
    for (p,x,tail),rows in pool.items():
        for a,b in product(rows,repeat=2):
            if a['left']=='o' or b['left']!='o':
                continue
            pairs.append(dict(page=p,x=x,tail=tail,first=a['loc'],word=a['word'],other=b['loc'],other_word=b['word'],
                              direction=int(a['form']=='cXh')-int(b['form']=='cXh')))
    save(out/'manual_pairs.tsv',pairs)
    print('manual exact words',sum(map(len,pool.values())))
    for p in sorted({k[0] for k in pool}):
        rows=[r for r in pairs if r['page']==p]
        print(p,Counter(r['direction'] for r in rows),len({(r['word'],r['other_word']) for r in rows if r['direction']}),'distinct discordant spelling pairs')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
