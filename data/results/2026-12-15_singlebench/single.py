"""Score the two fixed bench-shift candidates on stretches with a single bench."""
from collections import Counter
import csv
from pathlib import Path
import re
import sys
import numpy as np

from chains import KEYS, LETTERS, SETTINGS, Reader, assignments, dealt, groups, propagate
from audit_chains import accepts

ROOT = Path(__file__).resolve().parents[3]
TAGS = ["".join(map(str,k)) for k in KEYS]
FIXED = [TAGS.index(t) for t in ("0213","0231")]


def extract(parts):
    x = "".join(re.sub("ai+n","aiin",re.sub("c([ktpf])h",lambda m:m[1].upper(),p)) for p in parts)
    letters = [c.lower() for c in x if c.isupper()]
    if len(letters)==1:
        return LETTERS.index(letters[0]), re.split("[KTPF]",x)


def owner_lines():
    # Match the entire retained ZL locus. A dropped or ambiguous group could
    # move an edge. Avoid any such partial match.
    zl = {}
    for raw in Path("ZL3b-n.txt").read_text().splitlines():
        m = re.match(r"^<(f\d+\w*\.\d+)[^>]*>\s+(.+)$",raw)
        if m and re.fullmatch("[a-z]+(?:[.,][a-z]+)*",m[2].strip()):
            zl[m[1]] = re.split("[.,]",m[2].strip())
    local = {}
    for path in sorted((ROOT/"remotefox/cteni").glob("f*.txt")):
        for raw in path.read_text().splitlines():
            row = raw.partition("#")[0].strip().split("\t")
            if len(row)!=2 or row[0] not in zl:
                continue
            if re.fullmatch("[a-z]+(?:[ ,]+[a-z]+)*",row[1].strip()):
                assert row[0] not in local
                local[row[0]] = (zl[row[0]],re.split("[ ,]+",row[1].strip()))
    return local


def panel():
    h = assignments()
    owner = owner_lines()
    for name,parts in groups():
        target = extract(parts)
        if target is None:
            continue
        key = name.rsplit(".",1)[0]
        alternative = None
        if key in owner and parts==owner[key][0]:
            alternative = extract(owner[key][1])
        yield name,h.get(key,"?"),*target,alternative


def scores(support,letters):
    return support[np.arange(len(letters)),KEYS[:,letters]].sum(1)


def report(label,support,letters,log):
    z = scores(support,letters)
    print(label,"support 0..4",np.bincount(support.sum(1),minlength=5).tolist(),
          "min",z.min(),"max",z.max(),"zero shift",support[:,0].sum(),
          "within 0..2",[int((z>=z.max()-v).sum()) for v in range(3)])
    print("fixed",[(TAGS[i],int(z[i]),1+int((z>z[i]).sum()),int((z==z[i]).sum())) for i in FIXED])
    print(label,*z,sep="\t",file=log)
    return z


def controls(support,letters,hands,z):
    rng = np.random.default_rng(151530)
    pools = [np.flatnonzero(hands==h) for h in np.unique(hands)]
    sims = np.zeros((9999,24),int)
    for i in range(len(sims)):
        draw = letters.copy()
        for pool in pools:
            draw[pool] = rng.permutation(letters[pool])
        sims[i] = scores(support,draw)
    target = z[FIXED].max()
    for label,dist in [("fixed",sims[:,FIXED].max(1)),("refit",sims.max(1))]:
        print(label,"target",target,"null min median max",dist.min(),np.median(dist),dist.max(),
              "upper p %.4f"%((1+(dist>=target).sum())/10000))
    rng = np.random.default_rng(151531)
    good = support[support.any(1)]
    for i in FIXED:
        inverse = np.argsort(KEYS[i])
        unique = pair = 0
        for _ in range(200):
            # Argmax of independent uniform draws over admitted shifts is uniform.
            chosen = np.where(good,rng.random(good.shape),-1).argmax(1)
            fit = scores(good,inverse[chosen])
            assert fit[i]==len(good)
            winners = KEYS[fit==len(good)]
            unique += len(winners)==1
            pair += int((winners[:,:2]==KEYS[i,:2]).all())
        print("plant",TAGS[i],"unique",unique,"kt alone",pair,"of 200")


def main(work):
    rows = list(panel())
    assert len(rows)==len(set(r[0] for r in rows))==1169
    letters = np.array([r[2] for r in rows])
    hands = np.array([r[1] for r in rows])
    print("runs",len(rows),"hands",sorted(Counter(hands.tolist()).items()))
    with (work/"single_keys.tsv").open("w") as log:
        print("setting",*TAGS,sep="\t",file=log)
        for j,(a,b) in enumerate(SETTINGS+[(13,32)]):
            rd = Reader(a,b,None if j<len(SETTINGS) else dealt()[1:])
            mask = np.array([propagate(rd,r[3]) for r in rows])
            label = f"{a}_{b}" if j<len(SETTINGS) else "dealt"
            z = report(label,mask,letters,log)
            if j:
                continue
            local_mask,local_letters = mask.copy(),letters.copy()
            paired = changed = effect = 0
            with (work/"single_sites.tsv").open("w") as out:
                print("stretch","hand","letter","admissible","local_letter","local_admissible",sep="\t",file=out)
                def code(flags):
                    return "".join(str(q) for q in np.flatnonzero(flags)) or "-"
                for idx,(name,hand,k,parts,alt) in enumerate(rows):
                    assert all(accepts(parts,[q])==mask[idx,q] for q in range(4)),name
                    loc = "unpaired"
                    if alt is not None:
                        paired += 1
                        changed += int(alt!=(k,parts))
                        v,flank = alt
                        local_letters[idx] = v
                        local_mask[idx] = propagate(rd,flank)
                        assert all(accepts(flank,[q])==local_mask[idx,q] for q in range(4))
                        loc = code(local_mask[idx])
                        effect += int(v!=k or loc!=code(mask[idx]))
                    print(name,hand,LETTERS[k],code(mask[idx]),LETTERS[local_letters[idx]] if alt else "-",loc,
                          sep="\t",file=out)
            print("verified command decisions",mask.size,"owner paired",paired,"normalized changes",changed,
                  "letter or support changes",effect)
            for k,c in enumerate(LETTERS):
                u = mask[letters==k]
                print(c,"n",len(u),"admit 0..3",u.sum(0).tolist(),"informative",int((u.any(1)&~u.all(1)).sum()))
            responses = mask[np.arange(len(rows)),KEYS[FIXED][:,letters]]
            for label,subset in [("pf",letters>=2),("kt",letters<2)]:
                print(label,"sites",subset.sum(),"possible",mask[subset].any(1).sum(),
                      "fixed scores",responses[:,subset].sum(1).tolist(),
                      "disagreements",int((responses[0,subset]!=responses[1,subset]).sum()))
            print("fixed misses among possible",[rows[i][0] for i in np.flatnonzero(
                mask.any(1) & ~responses.all(0))])
            report("local_replacements",local_mask,local_letters,log)
            controls(mask,letters,hands,z)
            with (ROOT/"data/results/2026-12-15_benchchain/keys.tsv").open() as f:
                prior = next(csv.DictReader(f,delimiter="\t"))
                assert prior["setting"]=="13_32"
            total = z+np.array([int(prior[t]) for t in TAGS])
            print("pooled 1454 best",total.max(),"best keys",[TAGS[i] for i in np.flatnonzero(total==total.max())],
                  "fixed",total[FIXED].tolist(),"within 0..2",[int((total>=total.max()-v).sum()) for v in range(3)])
            print("pooled",*total,sep="\t",file=log)


if __name__=="__main__":
    main(Path(sys.argv[1]))
