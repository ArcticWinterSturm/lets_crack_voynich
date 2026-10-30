# Lamač `label_readback`: `bruteforcers/label_readback/`

Čtení zpátky nad popisky (blok popisku = jeho řádek dvakrát); úlohy poolu `label_readback:`.

Ruční běh z `data/`: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/label_readback/<skript>.py`; rodiny a jména úloh v [docs/distributed/rodiny/rodiny.toml](../../../docs/distributed/rodiny/rodiny.toml).

| skript | co dělá |
|---|---|
| `label_readback.py` | Popisky jako druhé svědectví vlny 1 (RemoteFox 26. 10.: první písmeno popisku diktuje nastavení): stroje `geo_readback` (importován, neměněn) čtou popisky ruky zpět do latiny s klíčem z prvního glyfu každého popisku týmž pravidlem znak → nastavení; popisek = řádek o jednom slově, tělo bez prvního glyfu (`--body whole` celý); nuly = první glyfy rozdané mezi popisky, přeházené kolo; plant v tvaru popisků, Timm negativ; režimy check / run / jobs / merge. Výstup `data/label_readback_run.txt` Jednotka `fRos` (26. 10. večer): popisky mapy růžic s čtením RemoteFoxe ze skenu (`FROS_READINGS` = kopie `data/fRos_remotefox_readings.tsv`, test hlídá shodu) místo ZL, zbytek ZL; job soubor `data/results/2026-10-26_label_readback/2026-10-26_label_readback_fRos/label_readback_fRos_jobs.txt`. |

Popisy jsou ze stránek [scripts/INDEX.md](../../INDEX.md) (psali je agenti z docstringů, řádek po řádku je nikdo neověřil); co dělá skript přesně, říká jeho docstring.
