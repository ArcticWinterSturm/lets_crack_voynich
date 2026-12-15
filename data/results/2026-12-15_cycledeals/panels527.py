"""Rebuild all four I525 panels with the original seed."""
import random
from pathlib import Path
import sys
from windows import panels,sites,plant,model


def main(root):
    rng=random.Random(525)
    rows=list(sites([r for part in panels().values() for r in part],rng))
    g=model(15)
    for cycle in (False,True):
        rows.extend(plant(g,rng,cycle))
    with (root/"sites").open("w") as out:
        for r in rows:
            print(*r,file=out)
    (root/"types").write_text("".join(w+"\n" for w in sorted({r[3] for r in rows})))


if __name__=="__main__":
    main(Path(sys.argv[1]))
