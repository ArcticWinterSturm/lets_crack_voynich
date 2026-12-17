"""List all surviving pairs, then check length budgets and the next e."""
from echo import ROOT,SIB,Path,ABC,LETTERS,csv,panels,segment,Counter,save,np,argparse
from box.plaintext import latin17
from echo import BEN
from collections import defaultdict
import re


def manuscript():
    with (SIB.parent/'corpus'/'tokens.tsv').open() as f:
        words=[r['written'] for r in csv.DictReader(f,delimiter='\t')
               if r['kind']=='P' and r['page'] not in ('f57v','f66r')]
    gross=sum(map(len,words))
    reduced=gross
    complete=0
    read=0
    for w in words:
        if '?' not in w:
            reduced-=len(re.findall('c[ktpf]h|ch|sh',w))
        try:
            t=segment(ABC+BEN,w)
            complete+=len(t)+sum(u in BEN for u in t)
            read+=1
        except ValueError:
            complete+=len(w)
    budgets=dict(gross=gross,reduced=reduced,complete=complete)
    print('limits',budgets,'readable',read)
    data=panels()
    z=[v[1] for v in data['zl'].values()]
    a=[v[1] for v in data['agreement'].values()]
    good=[]
    for w in a:
        try:
            segment(ABC,w)
        except ValueError:
            continue
        good.append(w)
    req={}
    for name,pool in [('zl',z),('agree',a),('split',good),('initial',good)]:
        req[name]=np.array([[sum(t.startswith(w) if name=='initial' else t.count(w) for t in pool)
                   for w in ('qo'+x+'e'*i for i in range(4))] for x in 'kt'])
        print(name,req[name].tolist())
    return budgets,req


def candidates(text,den,demands):
    hist=[Counter(text[i:i+k] for i in range(len(text)-k+1)) for k in (2,3,4)]
    def cut(w,branch):
        return all(hist[i][w[:i+2]]*den>=demands[branch,i]*len(text) for i in range(3))
    def freq(w):
        last=w+w[-1]
        return [h[w[:i+2]] for i,h in enumerate(hist)]+[sum(1 for _ in re.finditer('(?='+last+')',text))]
    good=[defaultdict(list),defaultdict(list)]
    for w in hist[-1]:
        k=w[0],w[-1]
        if len(set(w))==4 and cut(w,0):
            good[0][k].append(w)
        if (len(set(w))==4 or (len(set(w))==3 and w[0]==w[2])) and cut(w,1):
            good[1][k].append(w)
    for k,options in good[0].items():
        for u in options:
            for v in good[1][k]:
                if set(u[1:3]).isdisjoint(v[1:3]):
                    yield u,v,np.array([freq(u),freq(v)])


def run(out):
    budgets,req=manuscript()
    for r in req.values():
        assert (r>=req['initial']).all()
    results=[]
    for language in ('latin','italianmed'):
        for p in sorted((SIB.parent/'period').glob(language+'_*.txt')):
            raw=p.read_text().lower()
            text=''.join(LETTERS[i] for i in latin17.fold(raw))
            for u,v,avail in candidates(text,budgets['gross'],req['initial']):
                print(p.stem,len(text),u,v,avail.tolist())
                if u=='idem':
                    print('literal idem',len(re.findall(r'\bidem\b',raw)))
                for panel,need in req.items():
                    minimum=(need*len(text)/np.maximum(1,avail))
                    minimum[avail==0]=np.inf
                    for name,den in budgets.items():
                        slack=avail*den-need*len(text)
                        results.append(dict(book=p.stem,letters=len(text),k=u,t=v,panel=panel,budget=name,
                                            den=den,min4=round(float(minimum[:,:3].max()),2),
                                            min5=round(float(minimum.max()),2),pass4=int(slack[:,:3].min()>=0),
                                            pass5=int(slack.min()>=0),k5=avail[0,3],t5=avail[1,3]))
    save(out/'survivors.tsv',results)
    for panel in req:
        for name in budgets:
            q=[r for r in results if r['panel']==panel and r['budget']==name]
            print(panel,name,'assignments through 4 and 5',sum(r['pass4'] for r in q),sum(r['pass5'] for r in q))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT)
    run(p.parse_args().out)
