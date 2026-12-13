import itertools
import json
from pathlib import Path
import numpy as np
from box import sources
from box.sources import manuscript
from box.battery import models
from box.plaintext import latin17

ROOT=Path(__file__).parent
ABC=latin17.LETTERS17
SIGNS='o y ch e d l k t r sh aiin q s cth ar al ckh i p ain m a n am cph air f an cfh aiir aiiin ck ct cf v cp x z aiiir'.split()

def get_lines(hand):
    lines=[]
    for number,page in enumerate(manuscript.pages(hands=hand)):
        for line in page.lines():
            for _,part in itertools.groupby(line,key=lambda w:w.part):
                seq=[]
                for word in part:
                    x=word.readings()[0]
                    if set(x).issubset(SIGNS) and x:
                        seq.append((word.written,x))
                    else:
                        if len(seq)>1:
                            lines.append((number,word.locus,seq))
                        seq=[]
                if len(seq)>1:
                    lines.append((number,word.locus,seq))
    return lines

def build(hand):
    lines=get_lines(hand)
    words=sorted(set(w for _,_,seq in lines for w in seq))
    indices={w:i for i,w in enumerate(words)}
    rows=[[indices[w] for w in line] for _,_,line in lines]
    units=np.array([[w.count(s) for s in SIGNS] for _,w in words],dtype=np.int32)
    return units,rows,[(n,loc) for n,loc,_ in lines],[w for w,_ in words]

def lat():
    data=json.loads(models.bundled(models.LANGUAGES_FILE).read_text())
    i=data['names'].index('latin')
    return [np.array(data[k][i]).reshape((17,)*j) for j,k in enumerate(['log_uni','log_bi','log_tri'],1)]

def message():
    return np.array([x for line in sources.corpora.words('latin',tokenizer='model',only=latin17.PLANT_TEXT) for x in latin17.fold(''.join(line))])

def plant(units,rows,plain,rng,err):
    key=rng.integers(0,17,len(SIGNS)+1)
    pos=(units@key[:-1])%17
    counts=np.bincount(np.concatenate(rows),minlength=len(pos))
    by_position=[np.flatnonzero(pos==i) for i in range(17)]
    bags=[]
    for ids in by_position:
        weights=counts[ids]
        bags.append(iter(rng.choice(ids,size=sum(map(len,rows)),p=weights/weights.sum())))
    out=[]
    wanted=[]
    stream=iter(plain)
    for line in rows:
        at=rng.integers(17)
        text=[next(bags[at])]
        target=[]
        for _ in line[1:]:
            letter=next(stream)
            target.append(letter)
            at=(at+letter-key[-1])%17
            text.append(next(bags[at]))
        out.append([int(rng.choice(line)) if rng.random()<err else x for x in text])
        wanted.append(target)
    return out,wanted,key

def steps(units,rows):
    return [np.c_[np.diff(units[line],axis=0),np.ones(len(line)-1,dtype=np.int32)] for line in rows]

if __name__=='__main__':
    text=message()
    un,bi,tri=lat()
    print(len(text),ABC,2**un)
    for hand in '123':
        units,rows,info,words=build(hand)
        sample,wanted,key=plant(units,rows,text,np.random.default_rng(133),0)
        assert np.all(np.vstack(steps(units,sample))@key%17==np.concatenate(wanted))
        print(hand,len(rows),len(words),sum(map(len,rows)),np.count_nonzero(units.sum(0)))
