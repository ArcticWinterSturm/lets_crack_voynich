# Analýzy: `analysis/`

Současný pohled formou kódu na Voynicha (RemoteFox 29. 10.): živé analýzy nad kanonem a jeho čteními, jedna složka na téma. Baterie `run_all.py` pustí každou analýzu, která má `run(sources)` a `COST` (smlouva: [box/result](../box/result/README.md)), pod jedním přepisem a profilem abecedy a sebere výsledky do `data/results/YYYY-MM-DD_analysis_<přepis>_<abeceda>/` (`analysis.md` pro RemoteFoxe, `analysis_results.toml` pro agenty; [plán, fáze 3a](../../docs/distributed/refaktor/plan.md#baterie-analyz-cil-faze-3a)). Ve smlouvě je 52 z 56 (30. 10.: pilot 10, část A 28, část B 13, ta čte přes MDL čtečku `cipher_units_slots`, `seam_row_step`, `column_char_line_info`, `label_state`; 31. 10. `neighbour_swap_steps`); 18 z části A má `COST = "heavy"` a `--fast` je vynechá. Mimo box zůstávají `wheel_inversion_seam`, `wheel_letter_turn`, `bench_reading_axis` (`canon_alphabet` / `corpus` / `page_readings`) a `bifolio_page_memory` (stojí na `page_turn_jump` a `gallows_e_setting`). Náhoda v baterii jde po jednotkách jedním mechanismem `box.control.streams` (`streams="row"`, `run.stream`, `streams.rng`; 31. 10. do něj sloučeny losy části B), dva běhy téhož nastavení dají shodný `analysis_results.toml` (`python -m box.result compare`). **Kontrola platí, jen když projde s rezervou (rozhodující číslo aspoň 2 σ od prahu); bližší hranici baterie zopakuje v 5 nezávislých losech a výsledek, který prošel většinou, je „hraniční“, ne fakt** (◐ v `analysis.md`, `verdict = "hraniční"` a `check.standing` v toml; těžké se neopakují: „hraniční (neopakováno)“; [box/result](../box/result/README.md#hranicni-kontrola)). Analýza, které se profil abecedy netýká, má `ALPHABET_AWARE = False` a pod jiným profilem než `canon` ji baterie vynechá s poznámkou.

Spouští se z `data/`: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/<téma>/<skript>.py`; baterie `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription remotefox --alphabet canon [--fast] [--only a,b]`. Import z jiného kódu absolutně z kořene `scripts/`: `from analysis.lavice import bench_shape_page`.

| téma | skriptů | co tam je |
|---|---|---|
| [List f66r](f66r/README.md) | 3 | znak u řádku a slova řádku, q-řádky z kusů kola |
| [Kolo f57v](kolo/README.md) | 13 | atlas kola, zobáčky, začátek slova na prstenci, otočení po písmenu, inverze a šev |
| [Lavice](lavice/README.md) | 8 | lavice (`ch`, `sh`, `ckh`, `cth`) jako událost, tvar a čtení lavice, sousedé na kole |
| [Popisky a rozeta](popisky/README.md) | 4 | stav u popisků, rozeta jako známý text |
| [Slova s q](q/README.md) | 4 | kde se bere `q`, kotva q, `qo` po `-y` po stránkách |
| [Šev a stav](sev/README.md) | 5 | tabulka švu v abecedě kola, šev bez stavu, krok řady, vazba slov |
| [Stavba slova](slovo/README.md) | 5 | zkratky, gramatika kódových slov, počet `i` jako instrukce, substituce s nízkou entropií, záměny mezi podobnými sousedy po řadě kola |
| [Stránka a její nastavení](stranka/README.md) | 14 | co se mění se stránkou (konfigurace kola): `e`, `i`, šibenice, barva stránky, dvojlist |

Mimo `analysis/` leží knihovna (`box/`), lamače (`bruteforcers/`), provoz poolu (`pool/`), obrázky (`figures/`) a nástroje (`tools/`); strom celého `scripts/` je v [INDEX.md](../INDEX.md).
