"""Read space-separated units using the constructed home-31 example."""
import argparse,csv
from pathlib import Path


def load():
    with Path(__file__).with_name('home31.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    read={(int(r['start']),r['unit']):(r['input'],int(r['after'])) for r in rows}
    write={(int(r['start']),r['input']):(r['unit'],int(r['after'])) for r in rows}
    assert len(read)==len(write)==len(rows)==68*17
    return read,write


def run(start,seq,read,write):
    s=start
    words=[]
    path=[str(s)]
    for unit in seq:
        c,j=read[s,unit]
        assert write[s,c]==(unit,j)
        words.append(c)
        path.extend((unit,str(j)))
        s=j
    return ' '.join(path),''.join(words)


def main():
    read,write=load()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--start',type=int,default=31,metavar='N')
    p.add_argument('units',nargs='*')
    args=p.parse_args()
    if not 1<=args.start<=68 or any((args.start,v) not in read for v in args.units):
        p.error('Choose a start from 1 to 68 and separate units with spaces. Units are '+', '.join(sorted(v for s,v in read if s==1)))
    cases=[args.units] if args.units else [['q','o','k','ch','y'],['ch','o','k','ch','y'],['ch','k','ch','y']]
    print('Constructed I578 key. Each unit is followed by the new position.')
    for seq in cases:
        path,plain=run(args.start,seq,read,write)
        print(path,'   example inputs',plain)


if __name__=='__main__':
    main()
