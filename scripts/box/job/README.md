# Život úlohy v poolu: `box.job`

Co úloha poolu (nebo `try`) potřebuje, aby přežila přesun mezi stroji, stop a souběh: stop na SIGTERM, store, checkpoint, stav, data balíku kódu, jméno dílu. Těla doslova z `lamac.py` (lamač z 13. 10., archivovaný ve fázi 1b refaktoringu); změny: `bundle_file` hledá od kořene `scripts/` (`parents[2]`), ne od složky modulu; od 10. 11. 2026 platí čistý stop na SIGTERM jen pro proces, který `install_stop` zavolal, forknutého potomka (worker `multiprocessing.Pool`) SIGTERM ukončí jako obvykle, jinak `Pool.terminate()` na workera čeká věčně (`tests/box/test_job_stop.py`).

Průběh se hlásí přes `box.report` (ten píše přes `box.job.put_status`), ne přímo.

## Jak to zavolat

```python
from box import job

job.pull_checkpoint(Path(args.checkpoint))      # před startem: kopie ve store vyhraje, když došla dál
data = job.bundle_file("page_readings.json")     # scripts/<jméno> z nasazeného balíku, ne podle __file__ skriptu
name = "geo_readback3d" + job.piece_suffix(args) # _<fáze>_s<seed> nebo _<part>, totéž skládá runner (part_suffix)
job.not_yet("floor 2aq missing")                # exit NOT_YET: runner vrátí úlohu do fronty později, ne do DLQ
```

## Co dává

| jméno | co |
|---|---|
| `install_stop()`, `stop_requested()`, `STOPPED` | SIGTERM nastaví příznak; úloha uloží checkpoint a skončí kódem `STOPPED` (4), runner ji vrátí do fronty |
| `remote_store()` | klient store (`lamac_api.Api`), když má stroj přístup, jinak `None`; jeden na proces |
| `pull_checkpoint(path)` | před startem: kopie ze store nahradí lokální soubor, když došla dál (`lamac_api.checkpoint_progress`) |
| `push_due(job, force)`, `PUSH_EVERY` | checkpoint do store nejvýš 1× za `PUSH_EVERY` s na úlohu, vynuceně na konci fáze a při stopu |
| `push_checkpoint_bytes(job, data, force)`, `TAKEN_ELSEWHERE` | checkpoint do store; nedokončený stav nepřepíše dokončený (jiný stroj úlohu dodělal): exit `TAKEN_ELSEWHERE` (3) |
| `put_status(name, text, status_dir, force)`, `STATUS_EVERY` | stav úlohy do store, bez store do `data/lamac_status/<job>.txt`; nejvýš 1× za `STATUS_EVERY` s |
| `bundle_file(name)` | datový soubor balíku kódu (`scripts/*.json`) vedle nasazených skriptů; chybí = `FileNotFoundError` |
| `piece_suffix(args)` | co k jménu úlohy přidá díl (`_kontrola`) nebo kus (`_rukopis-null1_s2`) |
| `not_yet(why)`, `NOT_YET` | úloha zatím nejde (chybí nižší floor): exit `NOT_YET` (5) |
| `pid_alive(pid)` | proces běží a není zombie (runner) |
| `machine_name()` | jméno stroje (z `lamac_api`) |

Testy patchují modul (`monkeypatch.setattr(box.job, "_REMOTE", None)`), proto kód stojí přímo v `__init__.py`: re-export z podmodulu by patch minul. Testy: `tests/box/test_report_progress.py`, `tests/test_lamac_queue.py` (checkpoint, kadence, jméno dílu, `pid_alive` runneru).

Klient store (`lamac_api.Api`) zůstává v poolu do fáze 2; `box.job` ho importuje (výjimka `box/job` → `pool` v `scripts/tools/refaktor/manifest_check.py`).
