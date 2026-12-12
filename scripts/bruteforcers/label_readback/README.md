# Cracker `label_readback`: `bruteforcers/label_readback/`

Reading back over the labels (a label block = its line twice); pool jobs `label_readback:`.

Manual run from `data/`: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/label_readback/<script>.py`; families and job names in [docs/distributed/rodiny/rodiny.toml](../../../docs/distributed/rodiny/rodiny.toml).

| script | what it does |
|---|---|
| `label_readback.py` | Labels as the second witness of wave 1 (RemoteFox 26 Oct: the first letter of a label dictates the setting): the `geo_readback` machines (imported, unchanged) read the labels of a hand back into Latin with a key from the first glyph of each label by the same rule sign → setting; a label = a one-word line, the body without the first glyph (`--body whole` the whole one); nulls = first glyphs dealt among the labels, shuffled wheel; plant in the shape of the labels, Timm negative; modes check / run / jobs / merge. Output `data/label_readback_run.txt` Unit `fRos` (26 Oct evening): labels of the rosette map with RemoteFox's reading from the scan (`FROS_READINGS` = a copy of `data/fRos_remotefox_readings.tsv`, a test guards the match) instead of ZL, the rest ZL; job file `data/results/2026-10-26_label_readback/2026-10-26_label_readback_fRos/label_readback_fRos_jobs.txt`. |

The descriptions come from the pages of [scripts/INDEX.md](../../INDEX.md) (agents wrote them from docstrings, nobody verified them line by line); what a script does exactly is told by its docstring.
