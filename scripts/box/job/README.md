# Life of a pool job: `box.job`

What a pool job (or `try`) needs in order to survive moves between machines, stops and concurrency: stop on SIGTERM, store, checkpoint, status, data of the code bundle, piece name. Bodies verbatim from `lamac.py` (the cracker of 13 Oct, archived in phase 1b of the refactoring); changes: `bundle_file` searches from the root of `scripts/` (`parents[2]`), not from the module folder; since 10 Nov 2026 the clean stop on SIGTERM holds only for the process that called `install_stop`; a forked child (a `multiprocessing.Pool` worker) is ended by SIGTERM as usual, otherwise `Pool.terminate()` waits for the worker forever (`tests/box/test_job_stop.py`).

Progress is reported through `box.report` (which writes through `box.job.put_status`), not directly.

## How to call it

```python
from box import job

job.pull_checkpoint(Path(args.checkpoint))      # before the start: the copy in the store wins if it got further
data = job.bundle_file("page_readings.json")     # scripts/<name> from the deployed bundle, not relative to the script's __file__
name = "geo_readback3d" + job.piece_suffix(args) # _<phase>_s<seed> or _<part>, the runner composes the same thing (part_suffix)
job.not_yet("floor 2aq missing")                # exit NOT_YET: the runner puts the job back in the queue for later, not into the DLQ
```

## What it provides

| name | what |
|---|---|
| `install_stop()`, `stop_requested()`, `STOPPED` | SIGTERM sets a flag; the job saves a checkpoint and exits with code `STOPPED` (4), the runner puts it back in the queue |
| `remote_store()` | store client (`lamac_api.Api`) if the machine has access, otherwise `None`; one per process |
| `pull_checkpoint(path)` | before the start: the copy from the store replaces the local file if it got further (`lamac_api.checkpoint_progress`) |
| `push_due(job, force)`, `PUSH_EVERY` | checkpoint to the store at most once per `PUSH_EVERY` s per job, forced at the end of a phase and on a stop |
| `push_checkpoint_bytes(job, data, force)`, `TAKEN_ELSEWHERE` | checkpoint to the store; an unfinished state does not overwrite a finished one (another machine finished the job): exit `TAKEN_ELSEWHERE` (3) |
| `put_status(name, text, status_dir, force)`, `STATUS_EVERY` | job status to the store, without a store to `data/lamac_status/<job>.txt`; at most once per `STATUS_EVERY` s |
| `bundle_file(name)` | data file of the code bundle (`scripts/*.json`) next to the deployed scripts; missing = `FileNotFoundError` |
| `piece_suffix(args)` | what a part (`_kontrola`) or a piece (`_rukopis-null1_s2`) adds to the job name |
| `not_yet(why)`, `NOT_YET` | the job cannot run yet (a lower floor is missing): exit `NOT_YET` (5) |
| `pid_alive(pid)` | the process runs and is not a zombie (runner) |
| `machine_name()` | machine name (from `lamac_api`) |

Tests patch the module (`monkeypatch.setattr(box.job, "_REMOTE", None)`), so the code stands directly in `__init__.py`: a re-export from a submodule would miss the patch. Tests: `tests/box/test_report_progress.py`, `tests/test_lamac_queue.py` (checkpoint, cadence, part name, the runner's `pid_alive`).

The store client (`lamac_api.Api`) stays in the pool until phase 2; `box.job` imports it (exception `box/job` → `pool` in `scripts/tools/refaktor/manifest_check.py`).
