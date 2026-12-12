# Job progress and `try`: `box.report`

**Every job in the pool and every `try` reports progress through here, or not at all.** The box writes the status head in the shape that the dashboard reads (`lamac_view.PROGRESS`), sends it through `box.job.put_status` at most once per 20 s and the last one forced, and if the job has a checkpoint it saves it at most once a minute (`box.job.push_due`), forced at the end of a phase and on a stop; on SIGTERM it saves the checkpoint and exits with the code `box.job.STOPPED`, so the runner puts the job back in the queue.

Why: every script copied the progress for itself (`solver_kolo.Progress`, `sieve_pool.Progress`, `geo_readback.Progress` …) and the copies drifted apart; `geo_readback` wrote `… left N min` without a rate and the dashboard showed "no status yet" for `geo_readback_*` and `label_readback_*` (RemoteFox 26 Oct, for the third time: "things should use standard components").

## How to call it

A pool job (name = the stem of `--checkpoint`, which the runner supplies):

```python
from box import report

progress = report.Progress(report.job_name(args.checkpoint), total=len(items), part="sieve", checkpoint=save_now)
for item in items:
    ...
    progress.advance(1, item.name)
progress.finish()
```

`try` (name = the name of the try, the runner stores the script as `<try name>.py`; without a checkpoint SIGTERM simply kills the job and the runner puts it back in the queue):

```python
progress = report.Progress(report.job_name(), total=len(items))
for item in items:
    ...
    progress.advance(1, item.name)
progress.finish()
```

A local run without a checkpoint and outside `try` writes nothing (`job_name()` returns `None`), so tests and local checks do not appear on the dashboard. Scripts are run from `data/` (`PYTHONPATH=../scripts`), the status without a store goes to `data/lamac_status/<job>.txt`.

## Interface

| call | what it does |
|---|---|
| `report.job_name(checkpoint=None)` | status name: the stem of the checkpoint; without it the stem of the script if it starts with `try_`; otherwise `None` |
| `report.Progress(name, total, part="part", unit="conf", done=0, checkpoint=None, status_dir=Path("lamac_status"))` | `part` and `unit` one word; `done` = work that the restored checkpoint already has (counted into %, not into the rate); `checkpoint` = a function without arguments that saves the state and sends it to the store forced (`box.job.push_checkpoint_bytes(..., force=True)`), when to call it is decided by the box |
| `progress.expect(work)` | the work is added up during the run (`total += work`) |
| `progress.advance(work=1, what="", step=None, detail="")` | `work` units done, `what` = what runs now |
| `progress.put(what="", done=None, step=None, detail="", force=False)` | the same, when the script counts the finished work itself (`done=`); `force=True` = end of a phase: status and checkpoint at once |
| `progress.finish(what="done", detail="")` | 100 %, status and checkpoint forced |

- `step=(k, n)`: k/n in the head when it is not done/total (the k-th of n texts, phases); the percentage and the remaining time keep coming from the work.
- `detail`: lines under the head (summary, `meaning: …`); the dashboard takes `meaning:` / `co to znamená:` as an explanation.
- `name=None`: nothing is written, the checkpoint is not called, SIGTERM is not installed.

The status head (in English, like all outputs of scripts):

```
<job> @<host>  <part> k/n <what>  NN%  <rate> <unit>/s  left N min  running M min  HH:MM:SS
```

The rate and the remaining time come from the work of this run (from the start of the process, including preparation), `left ?` until anything has been done.

## Tripwire

`tests/box/test_report_only_door.py` walks through `scripts/*.py` (without `scripts/box/`) and fails the test when a script has its own `class Progress` or calls `put_status(` itself (`box.job.put_status`, `api.put_status`, a custom helper). Today's exceptions stand in `tests/box/report_allowlist.txt` with a reason and a date, and the list may only shrink: a new script does not go on the list; an exception whose script already reports progress through the box also fails the test and is deleted.

Exceptions of 26 Oct: scripts of live families (`reads` in `docs/distributed/rodiny/rodiny.toml` or running in the pool): `kostra_fingerprints.py` (shared state of all tiers of the skeleton), `kostra_sieve.py`, `lamac_hruba.py`, `lamac_verdict.py`, `sieve_pool.py`, `sieve_survivor_read.py`, `solver_kolo.py`; `lamac.py` (`Job.status` of the annealing crackers).

The old progress of wave 1 (`Progress` from `geo_readback.py`, head `part k/n …  NN%  … left N min`) has stood since phase 1b of the refactoring in `box/report/legacy.py` and writes through `box.job.put_status`; `label_readback.py` and `wheel_vm.py` still report through it (`Progress(None, 0)` = only stderr). The tripwire does not walk through `box/`, the conversion to `report.Progress` belongs to phase 2.

Converted on 26 Oct: `box_bundle_probe.py`, `cipher_units_slots.py`, `sieve_grammar.py` (pilot of the mark), `lamac_f66r.py`, `lamac_solver.py`, `lamac_sito.py`, `sito_stateful.py`.

## Dashboard

`lamac_view.PROGRESS` takes the rate as optional and the unit as any word, so it also reads heads without a rate (`box.report.legacy.Progress`: `NN%  … left N min`, `sieve_survivor_read`: `NN%  left N min`); `row.speed` is then `None`.

Tests: `tests/box/test_report_progress.py` (the head against `lamac_view.PROGRESS`, 20 s, `job_name`, checkpoint cadence, real SIGTERM → checkpoint and `STOPPED`), `tests/box/test_report_only_door.py` (tripwire).
