"""Standard-library demonstration of the 131.4 degree f57v input reader."""
from pathlib import Path
import argparse,csv,re

HERE=Path(__file__).resolve().parent


CODES = {
    1314: [
        'm a rk or of de ey ok so l es ef ds ee ro sa sv',
        'p ot l k ydk sh ydsh t ro d yda sy yt a rd sa ol',
        'lo kal rok kar qo ra da ey ok vr yv rod lk in op ar ya',
        'ys al vs nv ii rs she ksh oksh as dy ldy shk ol ldo oka ka',
    ],
    2264: [
        'of sh am r or f de y ok sos l ee ef ds sod k ar',
        'ya ch ty so k dk sh dsh te r dai yd sy yt l dal dd',
        'ld oka kal rok kar qo ra da ee oke vr yv rod lk nd ai op',
        'oe so al sal vs ii sai er ksh ok as dy ldy shk lsh ol ldo',
    ],
}


def embedded(h):
    return [s.split() for s in CODES[h]]


def collapse(table):
    def compact(row):
        signs=[re.findall('ch|sh|.',w) for w in row]
        return [v[0] if len(v)==2 and v[0]==v[1] and sum(t[0]==v[0] for t in signs)==1
                else ''.join(v) for v in signs]
    return [compact(row) for row in table]


def read_table(path=HERE/'dial.tsv'):
    rows=list(csv.DictReader(path.open(),delimiter='\t'))
    result=[[] for _ in range(4)]
    for r in rows:
        stage=result[int(r['arm'])-1]
        assert int(r['slot'])==len(stage)+1
        stage.append(r['copy'])
    for stage in result:
        assert len(set(stage))==17
        assert not any(a!=b and a.startswith(b) for a in stage for b in stage)
    return result


def encode(table,start,slots):
    p=start-1
    for x in slots:
        if not 1<=x<=17:
            raise ValueError('Input slots run from 1 to 17.')
        yield p+1,x,table[p][x-1]
        p=(p-1)%4


def decode(table,start,text):
    text=''.join(text.split())
    p=start-1
    while text:
        possible=[(i,w) for i,w in enumerate(table[p],1) if text.startswith(w)]
        if len(possible)!=1:
            raise ValueError(f'No reading at arm {p+1} before {text[:16]}')
        x,w=possible[0]
        yield p+1,x,w
        text=text[len(w):]
        p=(p-1)%4


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--arm',type=int,choices=[1,2,3,4],default=2)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--read',type=str)
    group.add_argument('--write',type=int,nargs='+')
    parser.add_argument('--key',type=int,choices=(1314,2264),default=1314,help='reference mark in tenths of a degree')
    parser.add_argument('--collapse',action='store_true',help='shorten identical pairs when unambiguous')
    a=parser.parse_args()
    table=embedded(a.key)
    text='sheeal qokeedy qokeedy qokeedy qotey'
    if a.collapse:
        table=collapse(table)
        if a.key==1314:
            text='daiin '+text
    result=list(encode(table,a.arm,a.write) if a.write else decode(table,a.arm,a.read or text))
    print('arms   ',*[p for p,x,w in result])
    print('slots  ',*[x for p,x,w in result])
    print('pieces ',*[w for p,x,w in result])
    print(''.join(w for p,x,w in result))
