"""Scan fixed per-ring offsets while retaining only the q windows."""

import subprocess
import sys

from phase_order import Discs, cut, layout


def scan(binary, rings):
    data = [" ".join(s or "-" for s in slot) for k in (1, 3, 4) for slot in rings[k]]
    out = subprocess.check_output([binary], input="\n".join(data) + "\n", text=True)
    for line in out.splitlines():
        a, b, both, che, key = line.split()
        yield (int(a), int(b)), int(both), int(che), tuple(ord(x) - 65 for x in key)


if __name__ == "__main__":
    for runs in (False, True):
        rows = list(scan(sys.argv[1], layout(Discs.drawn(), cut.UNIT, runs)))
        print(
            runs,
            [len({p for p, x, y, k in rows if ok(x, y)}) for ok in (lambda x, y: True, lambda x, y: x, lambda x, y: y)],
            flush=True,
        )
        for p in [(43, 52), (46, 52)]:
            print(p, [(x, y, k) for z, x, y, k in rows if z == p])
        print("survivors", [(p, k) for p, x, y, k in rows if y][:6], flush=True)
