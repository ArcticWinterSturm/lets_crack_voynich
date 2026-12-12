# What an analysis returns: the box `box.result`

**Every analysis of the battery is `run(sources) -> Result` plus a module constant `COST` (`"light"` / `"heavy"`).** An analysis that the alphabet profile does not concern (it reads written EVA or the atlas of the wheel in a fixed reading) says so with `ALPHABET_AWARE = False`: under a profile other than `canon` the battery skips it and writes the reason into `analysis.md` (canonical numbers under the name of another profile would be a silent lie); the default is `True`. `sources` are `box.sources` set by the transcription and the alphabet profile (`sources.using("remotefox", "canon")`, `box/sources/setting.py`); the analysis takes all text from them and calls nothing else itself. The battery `scripts/analysis/run_all.py` runs them all and the collector gathers the results into one folder in `data/results/`.

Why: RemoteFox 29 Oct: "those analysis scripts should maybe be runnable all at once somehow. all return some results. collector takes all results and dumps them into two files analysis_results.toml for you and analysis.md for me" ([plan, Battery of analyses](../../../docs/distributed/refaktor/plan.md#battery-of-analyses-goal-of-phase-3a)). A box of its own, not `box.report`: `report` is live progress for the dashboard (head, 20 s, SIGTERM), `Result` is the final artifact of a run.

## Contract

| field | what it carries |
|---|---|
| `name`, `title` | name of the script (the key of the diff) and a Czech title for `analysis.md` |
| `question` | the question in Czech |
| `sentence` | **one Czech sentence with numbers** for RemoteFox (without a conclusion the check does not allow) |
| `numbers` | `Number(name, value, unit, label)`: `name` is the key of the diff between runs (do not change it), `label` in Czech |
| `null` | what it is compared against, in one sentence |
| `check` | `Check(passed, what, numbers, bounds)`: `passed` `True` / `False` / `None` (no check, description); `what` in Czech what the check was and what it gave; `bounds` the deciding numbers against thresholds (`result.bound`, `result.control_bounds`, section Borderline check); `repeats`, `repeat_margins`, `standing` are filled in by the battery |
| `verdict` | `VERDICTS`: holds, no, weak, partly, undecided, description, check failed, borderline, borderline (not repeated), crashed (borderline is given only by the battery); from `box.control` through `from_control` |
| `facts` | codes of FAKTA that the analysis measures |
| `reads`, `banner` | what exactly it reads (and where the alphabet profile does not apply) and the `sources.banner` of the text |
| `script`, `transcription`, `alphabet`, `alphabet_sha`, `started`, `seconds`, `log` | filled in by the battery (`stamped`) |
| `analysis_verdict` | filled in by the battery: the verdict of the analysis in the registered draw, before the rule of the borderline check touches it |

From a run of `box.control`: `control_passed(verdict)`, `row_value(run, row, key)` (median over the texts of the candidate).

## Draws: a stream per unit

All drawing of a battery analysis goes through `box.control.streams` (`rng(SEED, *jednotka)`, `np_rng`, `seed_of`; in `box.control` `streams="row"` and `run.stream`): the sha256 of the seed and the names of the unit (hand, text from `data/period`, machine of the check …), so the draws of a unit do not move when another unit is added, dropped or runs in a different order, and they are the same from process to process regardless of `PYTHONHASHSEED`. Part B had its own `box.result.draws` on 30 Oct (the same through the sha512 of a string); on 31 Oct merged into `box.control.streams`. A generator seeded directly (`random.Random(SEED + k)`, a literal) goes through `streams.salted_seed(...)`, which under salt 0 returns the seed unchanged; tripwire `tests/analysis/test_battery_draws.py`. No drawing through a `set` (order by a salted `hash`); what is drawn from a set is `sorted` first.

## Borderline check

**A check holds only if it passes (or fails) with a margin, i.e. its deciding number lies at least 2 σ from the threshold (σ = the spread of that number at a new draw, one rule for all analyses in `margin.py`); a check closer to the boundary the battery repeats in 5 independent draws (a different salt of the streams) and a result that passed in most of them is "borderline", not a fact, a minority is "check failed"** (RemoteFox 30 Oct). The analysis gives `bounds` to `Check` (`result.control_bounds(run)` from `box.control`, otherwise `result.bound`); `COST = "heavy"` is not repeated and is "borderline (not repeated)"; the numbers of the result stay from the registered draw, the repetition is in the printout `<name>_draws_run.txt`.

How to recognize it: in `analysis.md` ◐ and "borderline, not a fact" with the sentence "The check is on the boundary: <number> against the threshold …, margin … σ; in 5 independent draws it passed k×"; in `analysis_results.toml` `verdict = "borderline"` (`"borderline (not repeated)"`), `analysis_verdict` (the word of the analysis itself) and in `check` `standing`, `margin`, `bounds`, `repeats`.

## Collector

`write(folder, run, results, previous)` writes `analysis_results.toml` (everything, `load()` reads it back), `analysis.md` (at the top what moved against the last run: old → new number, verdict, check; then one bullet = one analysis; a failed check ⚠ and "the numbers are not a fact") and `README.md` with a ```` ```toml ```` header for the catalogue. The folder `YYYY-MM-DD_analysis_<transcription>_<alphabet>` (`folder_name`). The previous run (`previous_run`): a toml already in the folder (the second run of the same day), otherwise the last earlier folder of the same transcription and alphabet, otherwise the last earlier battery at all.

**Reproducibility:** two runs of the same setting give an `analysis_results.toml` identical to the bit except for the run time (`run.started`, `run.seconds`, `run.previous`, `started` and `seconds` of the analyses): no drawing through a `set` / `dict` in hash order and streams per unit (`box.control` `streams="row"`, README of the box). Comparison: `python -m box.result compare A/analysis_results.toml B/analysis_results.toml` (prints the differences, code 1 if there are any); test `tests/analysis/test_battery_repro.py` (integration: two runs under a different `PYTHONHASHSEED`).

## How to call it

```
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription remotefox --alphabet canon
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription zl --alphabet rs_hook --fast --only seam_table_canon,q_origin
```

`--alphabet` is the name of a profile (`box.sources.alphabet.named`): `canon`, `rs_hook`, `bench=mark`, `rs_hook+merge_pf`, `sh_letters=s|r|d`. `--fast` skips `COST = "heavy"` (above ~3 minutes locally). `--results` = the folder into which the folder of the run goes (default `results`, i.e. `data/results/`; a trial run elsewhere). `--only` replaces only those analyses in a folder that already has results. An analysis that crashes has the verdict "crashed" and a traceback in its printout; the battery finishes and exits with code 1.

Tests: `tests/box/result/` (rule and margin `test_margin.py`), `tests/analysis/test_battery_draws.py`, `tests/box/sources/test_sources_setting.py`, `tests/analysis/test_battery.py`, `tests/analysis/test_battery_repro.py` (integration), `tests/box/test_control_streams.py`.
