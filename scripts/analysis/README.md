# Analýzy: `analysis/`

Současný pohled formou kódu na Voynicha (RemoteFox 29. 10.): živé analýzy nad kanonem a jeho čteními, jedna složka na téma. Baterie, která je pustí všechny a sebere výsledky ([plán, fáze 3a](../../docs/distributed/refaktor/plan.md#baterie-analyz-cil-faze-3a)), ještě není; dnes se každá pouští sama.

Spouští se z `data/`: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/<téma>/<skript>.py`. Import z jiného kódu absolutně z kořene `scripts/`: `from analysis.lavice import bench_shape_page`.

| téma | skriptů | co tam je |
|---|---|---|
| [List f66r](f66r/README.md) | 3 | znak u řádku a slova řádku, q-řádky z kusů kola |
| [Kolo f57v](kolo/README.md) | 13 | atlas kola, zobáčky, začátek slova na prstenci, otočení po písmenu, inverze a šev |
| [Lavice](lavice/README.md) | 8 | lavice (`ch`, `sh`, `ckh`, `cth`) jako událost, tvar a čtení lavice, sousedé na kole |
| [Popisky a rozeta](popisky/README.md) | 4 | stav u popisků, rozeta jako známý text |
| [Slova s q](q/README.md) | 4 | kde se bere `q`, kotva q, `qo` po `-y` po stránkách |
| [Šev a stav](sev/README.md) | 5 | tabulka švu v abecedě kola, šev bez stavu, krok řady, vazba slov |
| [Stavba slova](slovo/README.md) | 4 | zkratky, gramatika kódových slov, počet `i` jako instrukce, substituce s nízkou entropií |
| [Stránka a její nastavení](stranka/README.md) | 14 | co se mění se stránkou (konfigurace kola): `e`, `i`, šibenice, barva stránky, dvojlist |

Mimo `analysis/` leží knihovna (`box/`), lamače (`bruteforcers/`), provoz poolu (`pool/`), obrázky (`figures/`) a nástroje (`tools/`); strom celého `scripts/` je v [INDEX.md](../INDEX.md).
