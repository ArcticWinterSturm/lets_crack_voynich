"""Can the next word supply the missing end state without an extra reset?"""
from collections import Counter
import re
from trim import fitted
from contacts import HERE,Path,paths,accepted,save,read,groups,argparse


def run(out):
    code=fitted(out)
    results=[]
    detail=[]
    offsets=[]
    for src in ('zl','it'):
        stats=Counter()
        for loc,words in groups(src,read(src)):
            if loc.startswith(('fRos.','f108v.')) or int(re.match(r'f(\d+)',loc)[1])%2:
                continue
            opts=[]
            for w in words:
                opts.append([(p[0][0]//17,(p[-1][0]//17-1)%4)
                             for p in paths(w) if accepted(p,code,'trim')])
            for i,left in enumerate(opts[:-1]):
                starts=Counter(a for a,b in left)
                ambiguous=[a for a,n in starts.items() if n>1]
                for group in ('all','pair','ambiguous'):
                    if group=='pair' and words[i] not in ('qokain','qokaiin'):
                        continue
                    if group=='ambiguous' and not ambiguous:
                        continue
                    if not left:
                        continue
                    ends=[b for a,b in left if group!='ambiguous' or a in ambiguous]
                    stats[group,'sites']+=1
                    # Keep this predecessor and draw uniformly from other positions,
                    # including the true next one. This is an exact expectation.
                    for j,right in enumerate(opts):
                        if j==i:
                            continue
                        startset={a for a,c in right}
                        matches=sum(b in startset for b in ends)
                        for shift in range(4):
                            fit=any((b+shift)%4 in startset for b in ends)
                            stats[group,shift,'null']+=fit/(len(opts)-1)
                            if j==i+1:
                                stats[group,shift,'seen']+=fit
                        flags={'readable':bool(right),'joins':matches>0,'one_path':matches==1}
                        for name,hit in flags.items():
                            stats[group,name+'_expected']+=hit/(len(opts)-1)
                            if j==i+1:
                                stats[group,name]+=hit
                        if j==i+1 and group!='all':
                            detail.append(dict(src=src,group=group,loc=loc,pos=i+1,left=words[i],
                                               right=words[j],choices=len(ends),readable=int(bool(right)),
                                               remain=matches))
        for group in ('all','pair','ambiguous'):
            row=dict(src=src,group=group,**{k:round(stats[group,k],3) for k in
                ('sites','readable','readable_expected','joins','joins_expected','one_path','one_path_expected')})
            for shift in range(4):
                offsets.append(dict(src=src,group=group,shift=shift,
                                    actual=stats[group,shift,'seen'],
                                    expected=round(stats[group,shift,'null'],3)))
            results.append(row)
            print(*row.values())
    save(out/'shifts.tsv',offsets)
    save(out/'carry.tsv',results)
    save(out/'neighbours.tsv',detail)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
