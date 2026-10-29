"""
The progress of wave 1 (geo_readback) before box.report: a head `part k/n what  NN%  … left N min`, at most once in
20 s through box.job.put_status, the last one forced; Progress(None, 0) prints to stderr only. label_readback and
wheel_vm still report through it (their registrations hash the scripts that call it); new code uses box.report.Progress.

Taken verbatim from geo_readback.py in phase 1b of the refactor.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

STATUS_DIR = Path("lamac_status")


class Progress:
    """The status of a pool job (lamac_view.PROGRESS form), at most every 20 s, the last one forced."""

    def __init__(self, name: str | None, total: int) -> None:
        self.name = name
        self.total = total
        self.done = 0
        self.started = time.time()

    def advance(self, work: int, what: str) -> None:
        self.done += work
        self.put(what)

    def finish(self) -> None:
        self.done = self.total
        self.put("done", force=True)

    def put(self, what: str, force: bool = False) -> None:
        elapsed = time.time() - self.started
        if self.name is None:
            if force or self.done % 96 == 0:
                print(
                    f"[{elapsed / 60:.1f} min] {self.done}/{self.total} {what}",
                    file=sys.stderr,
                    flush=True,
                )
            return
        from box.job import put_status
        from box.job import machine_name

        left = (self.total - self.done) * elapsed / self.done / 60 if self.done else 0
        pct = 100 * self.done / self.total if self.total else 100
        head = f"{self.name} @{machine_name()}  part {self.done}/{self.total} {what}  {pct:.0f}%  … left {left:.0f} min  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
        put_status(self.name, head + "\n", STATUS_DIR, force=force)
