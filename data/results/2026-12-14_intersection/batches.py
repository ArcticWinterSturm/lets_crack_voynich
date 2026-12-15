"""Write the scratch matrix in offset order, at most two workers at once."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

work = Path(sys.argv[1]).resolve()


def batch(lo):
    stop = lo + 289
    with (work / "input").open("rb") as data:
        raw = subprocess.check_output([work / "grid", str(lo), str(stop)], stdin=data, timeout=119)
    assert len(raw) == (stop-lo)*(3*2460+1)
    print("finished", lo, stop, flush=True)
    return raw


if __name__ == "__main__":
    with ThreadPoolExecutor(2) as pool, (work / "matrix").open("wb") as out:
        for raw in pool.map(batch, range(0, 68*68, 289)):
            out.write(raw)
