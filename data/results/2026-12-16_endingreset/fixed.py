"""I543. Apply I541 to the I542 match holding both endings fixed."""
from dataclasses import replace
from pathlib import Path
import random
import sys
import conditional as q
import paired
import reset as r
from box import sources


def draw(cells, context, seed, clear, text):
    rng = random.Random(seed)
    rejected = fixed = 0

    def site(e, marked):
        nonlocal rejected, fixed
        shift = rng.randrange(17)
        post = 0 if marked and clear else shift
        w = context[e.loc][1]
        follow = paired.TOK.findall(w)
        condition = follow[0]=="q" and len(follow)>1
        fixed += condition
        local = random.Random(rng.getrandbits(64))
        while True:
            i = local.randrange(len(text)-11)
            if not condition or (r.LETTER[(text[i+6]+post)%17]=="o") == w.startswith("qo"):
                break
            rejected += 1
        out = tuple(r.LETTER[(text[i+j]+(shift if j<6 else post))%17] for j in range(12))
        restored = [(r.LETTER.index(c)-(shift if j<6 else post))%17 for j,c in enumerate(out)]
        assert restored == list(text[i:i+12])
        assert (len(follow)>1 and follow[0]+out[6]=="qo")==w.startswith("qo")
        return replace(e, left=out[:6], right=out[6:])

    generated = {k:[(site(a,True),site(b,False)) for a,b in v] for k,v in cells.items()}
    return generated, fixed, rejected


def panel(source,field="real",seed=None):
    events,ctx,_ = q.load(source,field,seed)
    pairs = q.matched(events,True)
    assert all(a.prev == b.prev and q.ending(a.word)==q.ending(b.word) for a,b in pairs)
    return r.select(pairs),ctx


def calibration(root,cells,ctx):
    text = r.latin17.fold(Path("period/latin_bacon_secretum_secretorum.txt").read_text().lower())
    records = []
    for clear in (False,True):
        block = []
        for i in range(32):
            sim,n,rejections = draw(cells,ctx,543000+i,clear,text)
            s = r.measure(sim,"plant"+str(i))
            block.append(dict(clear=int(clear),conditioned=n,rejections=rejections,**s))
        print("clear",int(clear),"baseline",sum(s["baseline"] for s in block),
              "joint",sum(s["hit"] for s in block),"of",len(block),
              "means",*[round(sum(s[k+"_all"] for s in block)/len(block),5)
                         for k in ("bare","bench","loss_margin")])
        records.extend(block)
    paired.write(root/"calibration.tsv",records)


def score(root,cells,source):
    assert (root/"calibration.tsv").exists()
    audit = []
    results = [r.measure(cells,"real",audit)]
    print(results[0])
    paired.write(root/"choices.tsv",audit)
    for i in range(16):
        res,_ = panel(source,seed=536300+i)
        results.append(r.measure(res,f"shuffle{i}"))
    for name in source[0]:
        if name.startswith(("b0_","b5_")):
            res,_ = panel(source,field=name)
            results.append(r.measure(res,name))
    for label in ("shuffle","b0_","b5_"):
        group = [s for s in results if s["name"].startswith(label)]
        print(label,len(group),"enough",sum(s["enough"] for s in group),"bare",sum(s["baseline"] for s in group),
              "joint",sum(s["hit"] for s in group),"clean",sum(s["enough"] and not s["hit"] for s in group))
    indices = {s["page"]:s["odd"] for s in source}
    for arm in ("zl","it"):
        data = q.transcribed(sources.pages(arm,language="B"),indices)
        res,_ = panel(data)
        results.append(r.measure(res,arm))
        print(arm,results[-1])
    paired.write(root/"scores.tsv",results)


if __name__=="__main__":
    root = Path(sys.argv[1])
    source = r.read(paired.SOURCE)
    cells,context = panel(source)
    assert len({k[1] for k in cells})==19 and sum(map(len,cells.values()))==63
    if sys.argv[2]=="plant":
        calibration(root,cells,context)
    else:
        assert sys.argv[2]=="panel"
        score(root,cells,source)
