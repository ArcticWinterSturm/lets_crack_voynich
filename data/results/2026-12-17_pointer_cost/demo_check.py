"""Cross-check every standalone reading against the segmented search."""
from lookahead import read,write
from trim import fitted
from contacts import HERE,Path,paths,accepted,data,argparse


def run(out):
    code=fitted(out)
    words=sorted(set().union(*data('zl'),*data('it')))
    total=0
    for word in words:
        solutions=sorted((p[0][0]//17+1,[j%17+1 for j,k in p])
                         for p in paths(word) if accepted(p,code,'trim'))
        actual=sorted((a,s) for a in range(1,5) for s in read(word,a))
        assert actual==solutions,word
        for a,s in actual:
            assert ''.join(write(a,s))==word
        total+=len(actual)
    print(len(words),'word types,',total,'paths verified')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE)
    run(parser.parse_args().out)
