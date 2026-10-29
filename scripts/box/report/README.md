# Průběh úlohy a `try`: `box.report`

**Každá úloha v poolu i každý `try` hlásí průběh tudy, jinak ne.** Krabička napíše hlavu stavu ve tvaru, který čte dashboard (`lamac_view.PROGRESS`), pošle ji přes `box.job.put_status` nejvýš 1× za 20 s a poslední vynuceně, a když úloha má checkpoint, uloží ho nejvýš 1× za minutu (`box.job.push_due`), vynuceně na konci fáze a při stopu; na SIGTERM uloží checkpoint a skončí kódem `box.job.STOPPED`, takže ji runner vrátí do fronty.

Proč: každý skript si průběh opisoval (`solver_kolo.Progress`, `sieve_pool.Progress`, `geo_readback.Progress` …) a opisy se rozešly; `geo_readback` psal `… left N min` bez rychlosti a dashboard u `geo_readback_*` a `label_readback_*` ukazoval „no status yet“ (RemoteFox 26. 10. potřetí: „věci mají používat standardní komponenty“).

## Jak to zavolat

Úloha v poolu (jméno = stem `--checkpoint`, který dává runner):

```python
from box import report

progress = report.Progress(report.job_name(args.checkpoint), total=len(items), part="sieve", checkpoint=save_now)
for item in items:
    ...
    progress.advance(1, item.name)
progress.finish()
```

`try` (jméno = jméno try, runner ukládá skript jako `<jméno try>.py`; bez checkpointu SIGTERM úlohu prostě zabije a runner ji vrátí do fronty):

```python
progress = report.Progress(report.job_name(), total=len(items))
for item in items:
    ...
    progress.advance(1, item.name)
progress.finish()
```

Lokální běh bez checkpointu a mimo `try` nepíše nic (`job_name()` vrátí `None`), takže testy a lokální kontroly se na dashboardu neobjeví. Skripty se pouštějí z `data/` (`PYTHONPATH=../scripts`), stav bez store jde do `data/lamac_status/<job>.txt`.

## Rozhraní

| volání | co dělá |
|---|---|
| `report.job_name(checkpoint=None)` | jméno stavu: stem checkpointu; bez něj stem skriptu, když začíná `try_`; jinak `None` |
| `report.Progress(name, total, part="part", unit="conf", done=0, checkpoint=None, status_dir=Path("lamac_status"))` | `part` a `unit` jedno slovo; `done` = práce, kterou už má obnovený checkpoint (počítá se do %, ne do rychlosti); `checkpoint` = funkce bez argumentů, která stav uloží a pošle do store vynuceně (`box.job.push_checkpoint_bytes(..., force=True)`), kdy ji zavolat, rozhoduje krabička |
| `progress.expect(work)` | práce se dopočítá za běhu (`total += work`) |
| `progress.advance(work=1, what="", step=None, detail="")` | hotovo `work` jednotek, `what` = co běží teď |
| `progress.put(what="", done=None, step=None, detail="", force=False)` | totéž, když skript počítá hotovou práci sám (`done=`); `force=True` = konec fáze: stav i checkpoint hned |
| `progress.finish(what="done", detail="")` | 100 %, stav i checkpoint vynuceně |

- `step=(k, n)`: k/n v hlavě, když to není hotovo/celkem (k-tý z n textů, fází); procento a zbývající čas jdou dál z práce.
- `detail`: řádky pod hlavou (souhrn, `meaning: …`); dashboard bere `meaning:` / `co to znamená:` jako vysvětlivku.
- `name=None`: nic se nepíše, checkpoint se nevolá, SIGTERM se neinstaluje.

Hlava stavu (anglicky, jako všechny výstupy skriptů):

```
<job> @<host>  <part> k/n <what>  NN%  <rate> <unit>/s  left N min  running M min  HH:MM:SS
```

Rychlost a zbývající čas jsou z práce tohoto běhu (od spuštění procesu, včetně přípravy), `left ?`, dokud se nic neudělalo.

## Rohatka

`tests/box/test_report_only_door.py` projde `scripts/*.py` (bez `scripts/box/`) a shodí test, když skript má vlastní `class Progress` nebo sám volá `put_status(` (`box.job.put_status`, `api.put_status`, vlastní pomocník). Dnešní výjimky stojí v `tests/box/report_allowlist.txt` s důvodem a datem a seznam smí jen ubývat: nový skript na seznam nejde, výjimka, jejíž skript už průběh hlásí přes krabičku, test shodí taky a smaže se.

Výjimky 26. 10.: skripty živých rodin (`reads` v `docs/distributed/rodiny/rodiny.toml` nebo běží v poolu): `kostra_fingerprints.py` (sdílený stav všech pater kostry), `kostra_sieve.py`, `lamac_hruba.py`, `lamac_verdict.py`, `sieve_pool.py`, `sieve_survivor_read.py`, `solver_kolo.py`; `lamac.py` (`Job.status` žíhacích lamačů).

Starý průběh vlny 1 (`Progress` z `geo_readback.py`, hlava `part k/n …  NN%  … left N min`) stojí od fáze 1b refaktoringu v `box/report/legacy.py` a píše přes `box.job.put_status`; hlásí přes něj ještě `label_readback.py` a `wheel_vm.py` (`Progress(None, 0)` = jen stderr). Rohatka `box/` neprochází, převod na `report.Progress` patří do fáze 2.

Převedeno 26. 10.: `box_bundle_probe.py`, `cipher_units_slots.py`, `sieve_grammar.py` (pilot značky), `lamac_f66r.py`, `lamac_solver.py`, `lamac_sito.py`, `sito_stateful.py`.

## Dashboard

`lamac_view.PROGRESS` bere rychlost jako volitelnou a jednotku jako libovolné slovo, takže čte i hlavy bez rychlosti (`box.report.legacy.Progress`: `NN%  … left N min`, `sieve_survivor_read`: `NN%  left N min`); `row.speed` je pak `None`.

Testy: `tests/box/test_report_progress.py` (hlava proti `lamac_view.PROGRESS`, 20 s, `job_name`, kadence checkpointu, skutečný SIGTERM → checkpoint a `STOPPED`), `tests/box/test_report_only_door.py` (rohatka).
