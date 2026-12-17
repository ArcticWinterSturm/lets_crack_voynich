"""Standard-library demonstration of the fitted f108v.40 reader. Arms are numbered 1 to 4."""
import argparse

TEXT='daiin sheeal qokeedy qokeedy qokeedy qotey qokeey qokeey otedy qotaiin'
TABLE=[s.split() for s in (
    'am ara dar ee ok r v dy k dal iin op aro ch y ot l',
    'q m ar yd ok rok v od k da ai rop ya p ot al dk',
    'ra da e oke rok y rod kar al i pa rop ar pch ot kal dk',
    'e ok rok v od kar da n pa rop a ch pch ot kal dk sh')]
for row in TABLE:
    assert len(set(row))==17
    assert not any(a!=b and a.startswith(b) for a in row for b in row)


def read_word(word,p,table=TABLE):
    slots=[]
    while word:
        match=next(((x,w) for x,w in enumerate(table[p]) if word.startswith(w)),None)
        if match is None:
            return None
        x,w=match
        word=word[len(w):]
        slots.append(x+1)
        p=(p+1)%4
    return tuple(slots)


def write(p,slots):
    return [TABLE[(p+i)%4][x-1] for i,x in enumerate(slots)]


def encode(steps):
    """Use @N for a pointer, / for a space and 1..17 for an input."""
    p=None
    output=[]
    for step in steps:
        if step in ('@1','@2','@3','@4'):
            p=int(step[1])-1
        elif step=='/':
            output.append(' ')
        elif p is not None and step.isdecimal() and 1<=int(step)<=17:
            output.append(TABLE[p][int(step)-1])
            p=(p+1)%4
        else:
            raise ValueError('Choose an initial @1 to @4, then use slots 1 to 17, / for a space or @N to reset.')
    return ''.join(output)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    actions=parser.add_mutually_exclusive_group()
    actions.add_argument('--read',default=TEXT)
    actions.add_argument('--write',nargs='+',help='Use @N for a pointer, / for a space and 1..17 for an input.')
    args=parser.parse_args()
    if args.write:
        try:
            print(encode(args.write))
        except ValueError as exc:
            parser.error(str(exc))
        return
    p=None
    changes=0
    for i,word in enumerate(args.read.split(),1):
        possible={a:read_word(word,a) for a in range(4)}
        valid=[a for a in possible if possible[a]]
        if p in valid:
            a=p
        elif len(valid)==1:
            a=valid[0]
        else:
            parser.error(f'Word {i} ({word}) has {len(valid)} possible starts after the expected start failed.')
        if p is not None and p!=a:
            changes+=1
            print(f'Reset {p+1} -> {a+1}')
        slots=possible[a]
        blocks=write(a,slots)
        assert ''.join(blocks)==word
        print(f'{i:2d}  {word:10s} arm {a+1}  {str(slots):20s}', ' | '.join(blocks))
        p=(a+len(slots))%4
    print('Resets',changes)


if __name__=='__main__':
    main()
