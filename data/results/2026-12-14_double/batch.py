"""Run one form in bounded batches. Write text grids outside the repository."""
import subprocess
import sys
from pathlib import Path


def run(exe, deck, form, mode):
    dest = deck.parent / f"{form}.{mode}.grid"
    # The unmodified mode only needs the original books.
    rows = deck.read_text().splitlines()
    assert len(rows)==340+75
    if mode==0:
        rows=rows[:340+25]
    stream="\n".join(rows)+"\n"
    with dest.open("w") as grid, dest.with_suffix(".close").open("w") as close:
        for i in range(0,4624,272):
            temp=dest.with_suffix(".part")
            res=subprocess.run([exe,form,str(mode),str(i),str(i+272),temp],
                               text=True,input=stream,stdout=subprocess.PIPE,
                               check=True,timeout=119)
            assert res.stdout.count("\n")==272
            grid.write(res.stdout)
            close.write(temp.read_text())
            grid.flush()
            close.flush()
    print(form,mode,"complete",flush=True)


if __name__=="__main__":
    exe,deck,form=sys.argv[1:4]
    for mode in sys.argv[4:]:
        run(exe,Path(deck),form,int(mode))
