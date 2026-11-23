# 2026-11-20 round_trip

```toml
jmeno = "round_trip"
datum = 2026-11-20
co = "Každý krátký program se stavem (1 až 3 kroky × operace × rodina zobáčku × pravidlo stavu × úsek) jako šifra: zašifruje latinu, přečte ji zpátky, pak čte rukopis a co projde, jde baterií testů (rodina pro pool)"
otazka = "Které postupy s kolem čtenář se stejným kolem přečte zpátky jednoznačně, kolik slov rukopisu každý z nich umí napsat a čte některý rukopis jako jazyk?"
mira = "Síto 1: podíl písmen latiny, která se po zašifrování a přečtení týmž programem vrátí na místo (`back`, práh 0,95). Síto 2: podíl slov jeho čtyř stránek (a vzorků jazyka A a B, ZL), které program přečte (`parsed`, Viterbi přes 68 poloh startu). Síto 3 nad 0,5 jeho stránek: baterie `untwist.judged_by_battery` (`decrypt.measure`, nula `words`, pořadí abecedy se nepředpokládá)."
nula = "V baterii slova řádku v jiném pořadí (`words`); u zasazeného textu tentýž text se slovy každé stránky přeházenými."
kontrola = "Zasazený člen `q4+thread4+thread2+item|none|f0|aim:plain.q1|page` (autoklíč na otevřené písmeno): back 1,000, rozebere 1,000 slov, baterie C z +560, E pokrytí 0,759 z +73,9, latina čitelná; tentýž text se slovy přeházenými C z +0,8. Zasazený text jde v každém dílu celou cestou: drží v 50 z 50 a 300 z 300 dílů. `control_run.txt`"
skript = "scripts/bruteforcers/short_programs/round_trip.py"
commit = "viz git log"
verdikt = "ne: z 1 045 580 členů baterií prošli 3 a žádný nestojí (C z 0,5 až 2,7, E z −0,8 až 1,0, latina nečitelná); strop okolo poloviny slov jeho stránek (nejlíp 0,514), slova `qo-` + cokoli jiného než `k` a lavice s vysokým znakem nečte skoro nikdo"
vysledek = "Várka 1 a 2 kroky: 202 032 členů, latinu vrátí 41 218, aspoň 0,3 jeho stránek rozebere 132, aspoň 0,5 tři, baterií 3, žádný nestojí. Várka 3 kroky: 843 548 členů, latinu vrátí 248 436, aspoň 0,3 rozebere 653, aspoň 0,5 nikdo (nejlíp 0,491). Nejlepší všude autoklíč na otevřené písmeno, ztrácí 0,30 až 0,55 latiny."
fakta = ["I361"]
soubory = ["control_run.txt", "probe_run.txt", "probe.json", "summary_s12_run.txt", "summary_s3_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** RemoteFox 20. 11. 2026 (chat agentky kola, ~13:40): „hele takovej napad - co takhle zkusit vzit vsechny predstavitelny zpusoby pouziti iterativne, zasifrovat jimi latinu, hned ji zkusit desifrovat a pokud vyleze, zkusit to na voynichstine s baterii testu?“; na plán agentky kola o třech sítech: „ok“.

**Verdikt: ne.** Dvě várky, 50 dílů (1 a 2 kroky) a 300 dílů (3 kroky); odhad při stavbě várek ~23 a ~160 jádro-hodin.

| | 1 a 2 kroky (`summary_s12_run.txt`) | 3 kroky (`summary_s3_run.txt`) |
|---|---|---|
| členů | 202 032 | 843 548 |
| vrátí latinu (back ≥ 0,95) | 41 218 | 248 436 |
| rozebere aspoň 0,1 / 0,3 / 0,5 jeho stránek | 30 555 / 132 / 3 | 81 379 / 653 / 0 |
| baterií | 3 | 0 |
| nejlepší (stránky / A / B) | 0,514 / 0,495 / 0,480 | 0,491 / 0,472 / 0,453 |

- **Baterie.** Tři členové (`q2+find4+above+sign|sign_bench|f3|turn:word:67,aim:plain.same|page`, `q3+find4+thread1+sign|none|f0|turn:word:67,aim:plain.same|page`, `q2+find4+above+sign|none|f3|…`): C z +0,5 / +2,7 / +1,3, E pokrytí 0,322 / 0,326 / 0,291 (z +1,0 / +0,4 / −0,8); čtou směs krátkých kusů („a e ci me e r sen o t iu eo c e cere…“).
- **Kdo je nahoře.** Všichni nejlepší jsou autoklíč na otevřené písmeno (`find` + `thread`/`above` + `sign`, `aim:plain.*`) a ztrácejí 0,30 až 0,55 své latiny (`lost`): okruhem projdou jen proto, že práh `back` se počítá z napsaných písmen.
- **Co nečte nikdo.** Po várce 1 nerozebere žádný člen, který vrací latinu, 226 z 3 269 slov (170 tvarů): skoro samá `qo-` (`qokaiin` 15, `qodaiin` 6, `qockhy` 5, `qotchy` 5, `qotaiin` 4) a lavice s vysokým znakem (`chckhey`, `checkhy`); `qokedy` (32 slov) čtou 2 členové z 41 218, `qokeedy` 1. Se třemi kroky zbývá 64 slov (53 tvarů): `qodaiin` 6, `qotaiin` 4, pak nejistá čtení s `?`; `qokaiin` čte 5 členů z 248 436. Na kole je `q` jen v `qokar`; odtud osa `q` jako značka mimo kolo v `round_trip_prefix`.

**Meze.**
- Jen krátké programy z `steps.py` (1 až 3 kroky, jedna pevná čtvrtina), operace a pravidla stavu `bench_sieve`; úseky `page` a `line`. Prahy 0,95 (back) a 0,5 (rozebraná slova) jsou volba agentky.
- Okruh je latina v tvaru tří stránek jazyka A; baterie jen nad 0,5 jeho stránek, tedy u tří členů.
- Člen, který okruhem neprojde, se nesoudí: písmena, která týž kus píše týmž natočením, čtenář nerozliší.
- `lost` se nefiltruje; autoklíč na otevřené písmeno s neznámým pořadím abecedy se tu nehledá (abeceda na řadě je klíč zasazeného textu, rukopis čte Viterbi přes polohy, pořadí řeší až baterie).

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py control > results/2026-11-20_round_trip/control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py run --steps 1,2 --part 0 --parts 5000 --limit 5 --checkpoint results/2026-11-20_round_trip/probe.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip.py summary pool/round_trip_*.json
```

Souhrny obou várek jsou `summary` nad checkpointy dílů každé várky zvlášť (`summary_s12_run.txt`, `summary_s3_run.txt`).
