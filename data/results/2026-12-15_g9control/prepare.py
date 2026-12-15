"""Rebuild the exact I525 table from input settings on main."""

from pathlib import Path
import sys
import hashlib
from join import shifted

g = shifted(15, 52)
p = Path(sys.argv[1]) / "edges"
with p.open("w") as f:
    print(sum(map(len, g.values())), file=f)
    for s in range(136):
        for _, t, d, z, _ in g[s]:
            assert "q" not in z[1:]
            print(s, t, d, z, file=f)
print(hashlib.sha256(p.read_bytes()).hexdigest())
