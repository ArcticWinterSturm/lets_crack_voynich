# (e) Audit testů lamačů, sít a solverů

Otázka RemoteFox 16. 10. 2026 ~05:00: máme dost testů, že lamače, síta a solvery opravdu fungují a něco vracejí?
Stav: 126 testů z dotčených souborů zelených (jádra lamačů 64 za 14 s, síto/programy/jazyk 35 za 34 s, solvery 27 za 253 s; zátěž 9,9 od runnerů).
Třídy: **A** běží, výstup neprázdný · **B** zasazený signál se vrátí · **C** nula drží · **D** rukopis → zdokumentovaný verdikt · **E** determinismus / regrese.

## Nástroj × test

| nástroj | testy (soubor: počet) | A | B | C | D | E |
|---|---|---|---|---|---|---|
| `lamac.py` | `test_lamac.py`: 23 | ✔ malé žíhání | ½ zasazený klíč inverzi dá (`planted_share` = 1,0), žíhání ho nehledá | ½ nula `class`/`classpart` zachová skupiny | ✖ | ✔ checkpoint → stejné bity a klíč; přírůstek = přepočet |
| `lamac_kolo.py` (`WheelJob`) | `test_lamac_kolo.py`: 16 | ✔ `bits < 6` | ½ kontrola dekódovatelná zasazeným nastavením (šum < 0,1), žíhání ji nehledá | ½ zamíchané kolo drží znaky | ✖ | ✔ checkpoint; přírůstek = přepočet |
| `lamac_teorie.py` (+ `--phase` kusy) | `test_lamac_teorie.py`: 12 | ✔ | ½ kontrola dekódovatelná (≥ 12 znaků, šum < 0,5); `initial_turns` vrací otočení až na posun (90 řádků, 3 stavy) — heuristika, ne žíhání | ½ `shuffled` mění geometrii, drží kusy | ✖ | ✖ |
| `lamac_slozeny.py` | žádný | ✖ | ✖ | ✖ | ✖ | ✖ |
| `lamac_prstenec3.py` | žádný | ✖ | ✖ | ✖ | ✖ | ✖ |
| `lamac_jadro.py` | `test_lamac_jadro.py`: 5 | ✖ | ½ stavba kontroly (≥ 15 homofonů, plain < 3,5 b) | ½ zamíchání drží četnosti | ✖ | ✖ |
| `lamac_jednotky.py` | `test_lamac_jednotky.py`: 5 | ✖ | ½ kontrola bez předpon a dekódovatelná | ½ zamíchání drží délky a glyfy | ✖ | ✖ |
| `lamac_hruba.py` | `test_lamac_hruba_resplit.py`: 5 (jen střípky), `test_wheel_programs.py`: 1 (jméno úlohy) | ✖ | ✖ | ½ nula = program na zamíchaném kole (`test_wheel_programs`) | ✖ | ✖ |
| `lamac_sito.py` (+ `--homophones`) | `test_lamac_sito.py`: 14 (+1 param.), `test_sito_lavice_check.py`: 5 | ✖ | ½ známý program projde bránou na 5 seedech (nejnižší poměr druhů ≥ 0,25); `plant_verdict` jen formát na vymyšlených záznamech | ✖ | ✖ | ✔ hash zašifrovaného textu (`713da538…`); homofonní sloty deterministické |
| `reverzni_solver.py` (žebřík) | `test_reverzni_solver.py`: 12 (+ param.) | ✔ | ✔ žíhání najde zasazenou tabulku přesně (30 programů, 15 řádků, 1500 tahů, skóre = 15/15); zasazené řádky drží pravé otočení (3 programy × 400 slov); 3a/3b ≥ 95 % řádků | ✔ náhodné řetězce 8 glyfů: < 30/300 se rozloží; nula slov drží délky řádků | ✖ | ✖ |
| `lamac_solver.py` | `test_lamac_solver.py`: 6 | ✔ malý běh, checkpoint `finished` | ½ `plant_holds` = zasazená tabulka vysvětlí vlastní řádky; že ji žíhání najde, se nekontroluje | ✖ | ✖ | ✔ jména úloh |
| `kolo.py` | soubor neexistuje; geometrie kola v `lamac_kolo.py` (`TURNS`, `CLICK`), viz výše | | | | | |
| `metrics.py` (36 měr, `held_out`, rozsahy) | žádný (`test_lamac_metrics.py` testuje `lamac_metrics.py` = jádrohodiny runnerů, ne míry) | ✖ | ✖ | ✖ | ✖ | ✖ |
| `language_model.py` | `test_language_model.py`: 2 (+ nepřímo 7 souborů) | ✔ | ✔ latina: vlastní < 3,5 b, zamíchaná > 4,0 b, podíl slov > 0,5 proti < 0,1 | ✔ zamíchání = stejný IoC | ✖ | ✖ |
| `null_readings.py`, `order_beyond_seam.py` | žádný | ✖ | ✖ | ✖ | ✖ | ✖ |

½ = kontrola je postavená a dekódovatelná zasazeným klíčem (konstrukce, inverze), ale nástroj sám ji v testu nehledá.

## Mezery

- **Žádný test nespustí lamač na kontrole a nechce klíč zpět.** Výsledek „kontrola vrací 13 až 15 ze 17 písmen“ (skill, commity 71548582, 7abc7bee) existuje jen z běhů fronty, ne jako test. Chyba z 15. 10. (kvóta zahazování ze všech položek, chybějící prohození) by testy prošla.
- **Žádný test nechce, aby žíhání zlepšilo start.** `test_tiny_anneal_keeps_the_constraints_and_checkpoints` a `test_tiny_wheel_anneal_runs_and_checkpoints` chtějí `bits < 6`; start z náhodného klíče je 5,3 až 5,4 b (`test_lamac_prehled.py` ř. 26, 588) → projde i žíhání, které nic neudělá.
- **Triviální assert:** `tests/archive/test_lamac.py:115` `assert d_drop * sc.n > 0 or True` — vždy pravda; cena za zahozený znak se netestuje.
- **Mrtvé testy:** `tests/archive/test_wheel_programs.py` definuje `test_tables_round_trip_through_the_file` a `test_queue_names_brute_jobs` dvakrát (ř. 66/94, 80/108), sebráno 8 z 10 definic; obsah shodný, nic se neztrácí, jen šum.
- **Prahy kontroly v kódu ≠ v dokumentech:**
  - `lamac.py:125` `ok = bs <= control_bits + 0.25 and gain >= 0.1`; podíl zasazených políček (`planted_share`) se jen vypíše. Docstring `lamac_prehled.py:18` slibuje „≥ 15 % zasazených políček“, `piece_verdict` (ř. 651–658) bez `units_right`/`turns_right` dá `key_ok = True`.
  - `lamac_slozeny.py:76` `ok` bez vrácených otočení (vypíše je, nevyžaduje).
  - `lamac_jadro.py:71` práh `right >= 0.3` (ne 60 %); `lamac_kolo.py:115`, `lamac_prstenec3.py:84`, `lamac_teorie.py:129`, `lamac_jednotky.py:69` 60 % + zisk 0,1.
  - `lamac_hruba.py`: kontrola žádná; program jen proti jedné nule (zisk = nula − program), „výherci pak dostanou celý běh s kontrolou“ (ř. 15).
  - Testy prahy 0,1 / 15 % / 60 % vidí jen na vymyšlených číslech (`test_verdict_in_words`, `test_lamac_prehled.py` ř. 260–265); síla zasazeného signálu v testech (šum < 0,1 / < 0,35 / < 0,5) se k prahům nevztahuje.
- **Sebereferenční kontrola síta:** `--plant` bere za knihu text šifrovaný zasazeným programem a měří proti jeho vlastním třetinám (`planted_reference`, `lamac_sito.py:176`); 27/36 proti vlastní referenci, proti rozsahům rukopisu 3 až 5/36 jako nula (FAKTA I122, `sito_lavice_check.py`). Kontrola tak dokazuje, že program je podobný sám sobě, ne že síto rozezná pravý program na referenci tvaru rukopisu.
  - Správná kontrola: reference z textu A (plain seed 1, klíč 1), síto běží na plain seed 2 s jiným klíčem a jiném řezu otočení; zasazený program mezi ≥ 200 náhodnými musí být 1. s odstupem od 2. ≥ 3 míry a nad svou nulou; negativ: reference ze zamíchaného textu → žádný program nad nulou.
  - Druhá kontrola: reference z rukopisu, zasazený program „jakoby rukopis“ — rozsahy z poloviny A rukopisu, ne z rukopisu celého (held-out přes `metrics.held_out`).
- **Nuly bez testu:** `null_readings.py`, `order_beyond_seam.py` — nikde se nechce, aby nula držela šev (tabulka konec → začátek, 0,26 b) ani známou stavbu slova; `metrics.py` bez testu, že rukopis padne 36/36 do vlastních rozsahů a zamíchaný ne.
- **D chybí všude:** žádný golden-file běh na rukopisu (verdikt + čísla z FAKTA).

## 5 chybějících testů, podle váhy

| # | test | spec na řádek | náklad |
|---|---|---|---|
| 1 | `test_wheel_control_gives_the_key_back` (`lamac_kolo` / `lamac_teorie`) | kontrola `--sample 6 --lang ofr`, seed 5, plné žíhání (~20 000 tahů), 1 nula: `turns_right ≥ 0,6·stavů`, `letters_right ≥ 0,6·17`, zisk ≥ 0,1, `bits ≤ floor + 0,25`; marker `slow` | ½ dne, běh 2 až 5 min |
| 2 | `test_sieve_finds_a_planted_program_on_unseen_text` | reference z šifry P (plain seed 1), síto na plain seed 2 + jiný klíč, P mezi 200 náhodnými programy → P 1. s odstupem ≥ 3 míry a nad nulou; negativ: reference ze zamíchaného textu → nikdo nad nulou | 1 den, běh ~5 min |
| 3 | `test_anneal_improves_over_its_start` (všechny `Job.anneal*`, jádro, jednotky) | na kontrole `best ≤ start_bits − 0,5` a `best ≤ floor + 0,25`; nahradit `bits < 6`; zároveň opravit `test_lamac.py:115` | 2 h |
| 4 | `test_lamac_control_returns_planted_cells` (+ `ok` v `lamac.py` s `planted_share ≥ 0,15`) | kontrola `states64 ofr`, seed 5: `planted_share(planted, ks, enc) ≥ 0,15` a zisk ≥ 0,1; stejné pro `lamac_slozeny` (otočení ≥ 60 %) | ½ dne |
| 5 | `test_brute_force_ranks_the_planted_program_first` (`lamac_hruba`) | šifra `k2 below proj_below` na ofr, shard s tímto programem + 20 náhodných: pravý program nejvyšší zisk nad nulou, ≥ 0,1 | ½ až 1 den, běh ~10 min |

Další v pořadí: `metrics.py` (rukopis 36/36 ve vlastních rozsazích, zamíchaný < 10/36, `held_out` neprosakuje); `null_readings`/`order_beyond_seam` (nula drží tabulku švu ± 0,02 b); golden běh `reverzni_solver` na rukopisu (rozhodnutí 3a).

## Verdikt: nástroj prokazatelně vrací zasazený signál?

| nástroj | ano/ne | čím |
|---|---|---|
| `reverzni_solver.py` | **ano** | žíhání najde zasazenou tabulku 15/15 (malý pool) |
| `language_model.py` | **ano** | latina proti zamíchané (detektor, ne lamač) |
| `lamac_solver.py` | ne | jen že zasazená tabulka drží sama sebe |
| `lamac.py`, `lamac_kolo.py`, `lamac_teorie.py`, `lamac_prstenec3.py`, `lamac_slozeny.py`, `lamac_jadro.py`, `lamac_jednotky.py` | **ne** (testy) | kontrola jen postavená; návrat klíče jen z běhů fronty (13 až 15 ze 17 u kola), testem nehlídaný |
| `lamac_hruba.py` | **ne** | kontrolu nemá vůbec |
| `lamac_sito.py` | **ne** | `--plant` sebereferenční, test jen brány a hashe |
| `metrics.py`, `null_readings.py`, `order_beyond_seam.py` | **ne** | bez testu |
