"""
Jobs read and written up out of the overviews: their checkpoint (the store's copy first when it got further or
there is no local one) and status files go to zpracovano/, and only then is the job deleted from the store
(lamac_view.put_aside_jobs). The run files stay. Until 17 Oct 2026 this was `lamac_prehled.py --put-aside`.

Run from the repository root:
    PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/pool/lamac_put_aside.py <job> [<job> ...]
"""

from __future__ import annotations

import argparse
from pool import lamac_view


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("jobs", nargs="+", help="the jobs to put aside")
    lamac_view.put_aside_jobs(p.parse_args().jobs)


if __name__ == "__main__":
    main()
