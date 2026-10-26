"""
The progress of a pool job or a try: the status head lamac_view.PROGRESS reads, written through lamac.put_status (at
most once in lamac.STATUS_EVERY seconds per job, the last one forced), and, when the job has a checkpoint, the
checkpoint at most once in lamac.PUSH_EVERY seconds (lamac.push_due), forced at a phase end and on a stop; SIGTERM
saves the checkpoint and exits lamac.STOPPED, which the runner answers by putting the job back into the queue.
"""

from __future__ import annotations

import re
import sys
import time
from pathlib import Path
from collections.abc import Callable

STATUS_DIR = Path("lamac_status")
TRY_PREFIX = "try_"


def job_name(checkpoint: Path | None = None) -> str | None:
    """
    The name a status goes under: a pool job's is its checkpoint's stem (the runner passes `--checkpoint
    checkpoints/<job>.json`), a try's is its script's stem (the runner writes the script as `<try name>.py`).

    Returns:
        None for a local run with no checkpoint: no status, so a test run does not show up on the dashboard.
    """
    if checkpoint is not None:
        return Path(checkpoint).stem

    stem = Path(sys.argv[0]).stem
    return stem if stem.startswith(TRY_PREFIX) else None


class Progress:
    """
    One job's progress in work units (configurations, programs, pages; floats are fine). `total` may grow as the
    work is counted (`expect`); `done` counts from what a resumed checkpoint already holds, the rate and the time
    left from what this run did.

    Args:
        name: The job's name (job_name()); None writes nothing and never touches the checkpoint or SIGTERM.
        total: The work of the whole job.
        part: The first word of the head, the stage or the family (`sieve`, `stage2`, `part`); no spaces.
        unit: What the rate counts, one word (`conf`, `programs`); the head says `<rate> <unit>/s`.
        done: The work a resumed checkpoint already holds.
        checkpoint: Saves the job's state now and pushes it to the store forced (lamac.push_checkpoint_bytes with
            force=True); the box decides when. With it, SIGTERM is answered by a checkpoint and lamac.STOPPED.
        status_dir: Where lamac.put_status writes when there is no store (data/lamac_status from data/).
    """

    def __init__(
        self,
        name: str | None,
        total: float,
        part: str = "part",
        unit: str = "conf",
        done: float = 0.0,
        checkpoint: Callable[[], None] | None = None,
        status_dir: Path = STATUS_DIR,
    ) -> None:
        if re.search(r"\s", part) or re.search(r"\s", unit):
            raise ValueError(f"part {part!r} and unit {unit!r} must be one word each (lamac_view.PROGRESS)")

        self.name = name
        self.total = total
        self.part = part
        self.unit = unit
        self.done = done
        self.done_at_start = done
        self.checkpoint = checkpoint if name is not None else None
        self.status_dir = status_dir
        self.started = time.time()
        if self.checkpoint is not None:
            lamac().install_stop()

    def expect(self, work: float) -> None:
        self.total += work

    def advance(self, work: float = 1, what: str = "", step: tuple[int, int] | None = None, detail: str = "") -> None:
        self.done += work
        self.put(what, step=step, detail=detail)

    def put(self, what: str = "", done: float | None = None, step: tuple[int, int] | None = None, detail: str = "", force: bool = False) -> None:
        """
        The status now (lamac.put_status lets one through every STATUS_EVERY seconds unless `force`), the checkpoint
        when lamac.push_due says it is time or `force` (a phase end), and a stop when SIGTERM came.

        Args:
            what: What runs now, a few words.
            done: The work done so far, when the caller counts it itself (instead of `advance`).
            step: The k/n of the head when it is not done/total (the k-th of n texts or phases).
            detail: Lines under the head (a summary, `meaning: ...`), shown by the dashboard's detail.
            force: Write the status and the checkpoint now: a phase end.
        """
        if self.name is None:
            return

        if done is not None:
            self.done = done
        if self.checkpoint is not None and lamac().stop_requested():
            self.stop()
        if self.checkpoint is not None and (force or lamac().push_due(self.name)):
            self.checkpoint()
        self.write(what, step, detail, force)

    def finish(self, what: str = "done", detail: str = "") -> None:
        self.done = self.total
        self.put(what, detail=detail, force=True)

    def stop(self) -> None:
        """SIGTERM: the checkpoint, the status saying so, and the exit that puts the job back into the queue."""
        self.checkpoint()
        self.write("stopped", None, "", force=True)
        sys.exit(lamac().STOPPED)

    def write(self, what: str, step: tuple[int, int] | None, detail: str, force: bool) -> None:
        text = self.head(what, step) + "\n" + (detail.rstrip("\n") + "\n" if detail else "")
        lamac().put_status(self.name, text, self.status_dir, force=force)

    def head(self, what: str, step: tuple[int, int] | None = None) -> str:
        """`<job> @<host>  <part> k/n <what>  NN%  <rate> <unit>/s  left N min  running M min  HH:MM:SS`."""
        elapsed = time.time() - self.started
        rate = (self.done - self.done_at_start) / max(elapsed, 1e-9)
        left = f"{(self.total - self.done) / rate / 60:.0f} min" if rate > 0 else "?"
        pct = 100 * self.done / self.total if self.total else 100.0
        k, n = step if step is not None else (self.done, self.total)
        what = " ".join(what.split()) or "…"
        return f"{self.name} @{lamac().machine_name()}  {self.part} {k:.0f}/{n:.0f} {what}  {min(pct, 100):.0f}%  {format_rate(rate)} {self.unit}/s  left {left}  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"


def format_rate(rate: float) -> str:
    """Digits only, no exponent: lamac_view.PROGRESS reads `[\\d,.]+`."""
    return f"{rate:,.2f}" if rate >= 1 else f"{rate:.4f}"


def lamac():
    # Imported on first use: `import lamac` costs ~0.7 s (lamac_native, the language model), a local run without a
    # status never pays it. Looked up as a module attribute every time, so tests can patch lamac.put_status.
    import lamac as module

    return module
