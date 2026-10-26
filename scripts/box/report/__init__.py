"""
The progress box: the progress of every pool job and every try (README.md beside this file). The only way a script reports its
progress; a script of scripts/ with its own `class Progress` or its own lamac.put_status fails tests/box.

    from box import report
    progress = report.Progress(report.job_name(args.checkpoint), total=len(items), part="sieve")
    for item in items:
        ...
        progress.advance(1, item.name)
    progress.finish()
"""

from box.report.progress import Progress
from box.report.progress import job_name
from box.report.progress import STATUS_DIR

__all__ = ["STATUS_DIR", "Progress", "job_name"]
