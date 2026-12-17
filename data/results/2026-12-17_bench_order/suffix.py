"""Full suffix pairs and the return-to-ch condition in the example readers."""
from order import ROOT,B,Path,csv,argparse,save,Counter
from collections import defaultdict


def run(out):
    groups=defaultdict(list)
    with (out/'contexts.tsv').open() as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['readable']=='1' and r['left'] in ('o','ch','sh'):
                start=int(r['index'])-1
                middle=r['word'][start:start+3]
                assert middle==('c'+r['x']+'h' if r['merged']=='1' else r['x']+'ch')
                groups[r['page'],r['x'],r['word'][start+3:]].append(r)
    pairs=[]
    for (page,x,tail),rows in groups.items():
        for a in rows:
            for b in rows:
                if a['left']=='o' or b['left']!='o':
                    continue
                pairs.append(dict(page=page,x=x,suffix=tail or '$',left=a['word'],at=a['loc'],
                                  other=b['word'],other_at=b['loc'],same_line=int(a['loc'].rsplit('.',1)[0]==b['loc'].rsplit('.',1)[0]),
                                  direction=int(a['merged'])-int(b['merged']),agree=int(a['agreement']==b['agreement']=='1')))
    save(out/'suffix.tsv',pairs)
    for k in ('all','agree','same_line'):
        print(k,Counter(r['direction'] for r in pairs if k=='all' or r[k]))
    for key in [1,2]:
        with (B/f'key_{key}.tsv').open() as f:
            table=list(csv.DictReader(f,delimiter='\t'))
        assert all((r['unit']=='ch')==(int(r['after'])%17==39%17) for r in table)
        by={(int(r['start']),r['unit']):r for r in table}
        for u in ['ch','sh','o','e']:
            for x in 'ktpf':
                starts=[int(by[i,u]['after']) for i in range(1,69)]
                ends=[int(by[int(by[i,x]['after']), 'ch']['after']) for i in starts]
                assert set(ends)=={39}
                assert sum(i==j for i,j in zip(starts,ends))==(68 if u=='ch' else 0)
        print(key,'returns after ch only, all 68 starts')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
