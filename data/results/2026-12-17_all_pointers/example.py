"""The two adjacent contacts seen in the strict q witnesses, selected after inspection."""
from pointer import HERE,Path,PINK,R,HIT,CELLS,A,np,read,sites,save,argparse,SIGNS,product,csv


def run(out):
    turns=[]
    examples=[]
    for col in ['l','y']:
        for t in range(A):
            cells=[(PINK[i]+t)%A for i in [2,3,0,1]]
            if any(HIT[c]<0 for c in cells):
                continue
            if ''.join(SIGNS[HIT[c]] for c in cells)=='dyq'+col:
                assert R.texts[R.item[cells[2]]]=='qokar'
                turns.append(dict(cell=t,angle=t/10,contacts='dyq'+col,
                                  items=' '.join(R.texts[R.item[c]] for c in cells),
                                  sign_indices=' '.join(str(R.sign[c]) for c in cells)))
        print(col,[r['cell'] for r in turns if r['contacts'][-1]==col])
    for src in ['zl','it']:
        words=read(src)
        for k,last in product(['qo','qok'],'ly'):
            total=linked=0
            for loc,w,i,a,b in sites(words):
                if a[:2]!=('y','d') or tuple(k[1:]+last)!=b[:len(k)]:
                    continue
                total+=1
                line,pos=loc.rsplit('.',1)
                before=words.get((line,int(pos)-1),('','',''))[1]
                boundary=i==0 and before.endswith('dy') and w.startswith(k+last)
                linked+=boundary
                examples.append(dict(src=src,chunk='dy'+k+last,loc=loc,word=w,index=i,
                                     before=before or '-',boundary=int(boundary)))
            print(src,'dy',k,last,total,'across that gap',linked)
    save(out/'angles.tsv',turns)
    save(out/'examples.tsv',examples)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=HERE)
    run(p.parse_args().out)
