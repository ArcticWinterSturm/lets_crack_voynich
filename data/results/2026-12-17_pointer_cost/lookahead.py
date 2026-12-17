"""Standalone 17.5 degree word demonstration. Both slots and pointers start at one."""
import argparse

TABLE=[row.split() for row in (
    'dar e rok vro yv rod l dal i o a ya ch t s k yd',
    'qo m ra dar e ok rok v od ka dal ai rop ar ch y ot',
    'qok m ar e ok vro yv od k d pa r yar pch ot al yd',
    'e oke vro yv ody k da n p r a ch ypch l dk sh yd',
)]


def write(start,slots):
    if start not in range(1,5) or any(x not in range(1,18) for x in slots):
        raise ValueError('Use pointers 1 to 4 and slots 1 to 17.')
    pieces=[TABLE[(start-1-i)%4][x-1] for i,x in enumerate(slots)]
    for i,x in enumerate(slots[:-1]):
        if (start-1-i)%4==2 and x==1:
            pieces[i]={'o':'q','k':'qo'}.get(pieces[i+1][0],'qok')
    return pieces


def read(word,start):
    def visit(i,p,slots):
        if i==len(word):
            if ''.join(write(start,slots))==word:
                yield slots
            return
        for x,w in enumerate(TABLE[p],1):
            for part in (('q','qo','qok') if (p,x)==(2,1) else (w,)):
                if word.startswith(part,i):
                    yield from visit(i+len(part),(p-1)%4,slots+[x])
    yield from visit(0,start-1,[])


def display(start,slots):
    pieces=write(start,slots)
    print(''.join(pieces),'  start',start,'  slots',*slots,'  pieces',' · '.join(pieces),
          '  next',(start-1-len(slots))%4+1)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start',type=int,choices=range(1,5))
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--write',type=int,nargs='+',choices=range(1,18))
    group.add_argument('--read',nargs='+',default=['daiin','aiin','qokain','qokaiin','qokeedy','qokalar','shedy'])
    args=parser.parse_args()
    if args.write:
        display(args.start or 3,args.write)
    else:
        for word in args.read:
            found=False
            for start in ([args.start] if args.start else range(1,5)):
                for slots in read(word,start):
                    display(start,slots)
                    found=True
            if not found:
                print(word,'  no reading')
