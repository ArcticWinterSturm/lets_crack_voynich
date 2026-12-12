# Pool operations: `pool/`

The client of the queue and its commands, deployment of code to the machines, machine bootstrap, the dashboard and overviews, downloading and cleaning up outputs. The runner `lamac_queue.py` stays at the top level of `scripts/` (the systemd units on the machines call it by that path).

Thin entry points at the top level of `scripts/` (three lines, they call `main()` of the module here) hold the paths that something outside the repo calls: `lamac_api.py` (the controller's cron, the slot helper that bootstrap writes onto the machines, skills), `lamac_dashboard.py` (a timer on the vps from the Syncthing copy of the repo), `lamac_pull.py` (the downloader unit on rpi5). The others are run as `PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/pool/<script>.py` from the repo root; the import is `from pool.lamac_api import Api`.

The code bundle for the machines (`lamac_api.build_bundle`, `lamac_bootstrap.code_files`) carries the files of the top level of `scripts/` and the folders `BUNDLE_SUBDIRS` (`box`, `analysis`, `bruteforcers`, `pool`: what the runner and the jobs import); `figures/` and `tools/` (web, refactoring) do not go to the machines.

| script | what it does |
|---|---|
| `box_bundle_probe.py` | Probe after a deploy: does the bundle carry `scripts/box/`, and can a job on the machine read the data through `box.sources`? Run as a `try`. |
| `lamac_api.py` | Operating tool of the cracker pool: enqueueing jobs, checking status, picking up results and writing into checkpoints. The operation is not described in the repo. |
| `lamac_api_setup.py` | One-off setup of access for the crackers; an operating tool, the description of the operation is not in the repo. |
| `lamac_bootstrap.py` | Adds a new computer to the crackers with one command; standard library only. Operating tool. |
| `lamac_dashboard.py` | The overview page of the crackers as a single static HTML page, refreshed every 30 s: job families from the registry `docs/distributed/rodiny/rodiny.toml` (title, link to the family page, progress, summary numbers), finished families last; takes data from `lamac_view`, without it shows the last state from the local checkpoints with a warning. |
| `lamac_deploy.py` | Operating tool: deploys the cracker scripts onto the crackers' work computers from scratch and verifies the copies. The operation is not described in the repo. |
| `lamac_metrics.py` | Core time for the cracker overviews; operating tool. |
| `lamac_pull.py` | Downloads the printouts of cracker runs from computers outside the repo into `data/pool/`; operating tool. |
| `lamac_put_aside.py` | Puts aside jobs that were read and recorded: the checkpoint and state files go to `zpracovano/`, and only then is the job deleted from the shared store. |
| `lamac_view.py` | What the cracker overviews read: checkpoints and their summaries, shared by `lamac_dashboard.py`, `lamac_hruba_rank.py`, `lamac_hruba_resplit.py` and `lamac_system_figures.py`. |
| `move_pool_outputs.py` | Moves untracked pool outputs from `data/` to `data/pool/` (dry run by default, `--apply`); leaves tracked ones, refuses on a name collision, a tracked file in `pool/` or symlinks. |
| `pool_outputs.py` | Where the pool outputs live: `data/pool/` for `lamac_*_run.txt`, `lamac_*.err`, `lamac_*.log` and `collect_*.txt` (an untracked folder = one symlink in the worktree); readers look first in `pool/`, then in the old place `data/`. |

The descriptions come from the pages of [scripts/INDEX.md](../INDEX.md) (agents wrote them from the docstrings, and nobody verified them line by line); what a script does exactly is stated by its docstring.
