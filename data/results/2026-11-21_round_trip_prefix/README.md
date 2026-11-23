# 2026-11-21 round_trip_prefix

```toml
jmeno = "round_trip_prefix"
datum = 2026-11-21
co = "Druhá generace round_trip: první písmeno slova píše předpona z prstence 1, zbytek slova druhý program, `q` jako značka, skok nebo kus prstence 1; větev `mark` bez niti (řez značkou otočného disku) a větev `thread` (rodina pro pool, várka `marknear2`)"
otazka = "Napíše postup s předponou z prstence 1 slova `qo-`, na kterých se první generace lámala (`qodaiin`, `qotaiin`, `qokaiin`; `q` stojí na kole jen v `qokar` prstence 1), vrátí svou latinu, přečte jeho čtyři stránky a čte se jako jazyk?"
mira = "Jako round_trip: síto 1 `back` ≥ 0,95, síto 2 podíl rozebraných slov jeho čtyř stránek (a vzorků A, B), zvlášť pro slova na `q`; baterie nad 0,5 jeho stránek. Větev `mark`: kolo 12|3|4, písmeno nastaví svůj disk značkou na znak písmene v řadě, druhý disk drží stav (místo T), předponu řeže z prstence 1 značka disku písmene, zbytek z druhého otočného prstence; řezy po znacích (`whole`, `head`, `tail`), čára v mezeře bere bližší položku (`near`)."
nula = "V baterii slova řádku v jiném pořadí (`words`, 10 losů); u zasazeného textu tentýž text se slovy každé stránky přeházenými."
kontrola = "Větev `mark` drží: zasazený člen `mark.near|q1|dr4.17|hr3.30|pr4.14.tail|rr4.33.tail|aim:plain.q1,q:qo@|page` back 0,962, ztracená písmena 0,000, rozebere 0,997 slov, q-slova 1,000, baterie C z +12,1, E z +7,8, latina čitelná; přeházený C z +0,4. Větev `thread` NEPROŠLA (E z +3,5, ztrácí 0,132 písmen) a do poolu nešla. Zasazený text drží ve 41 dílech ze 41. `control_run.txt`"
skript = "scripts/bruteforcers/short_programs/round_trip_prefix.py"
commit = "viz git log"
verdikt = "ne: z 390 096 členů várky `marknear2` vrátí latinu 61, aspoň 0,3 jeho stránek nerozebere nikdo, baterií nikdo; nejlepší 0,228 slov (q-slova 0,307); předpona z prstence 1 + jeden kus nenapíše `-edy` ani začátek `ch`/`sh`"
vysledek = "marknear2 (41 dílů, odhad ~30 jádro-hodin): 390 096 členů, latinu vrátí 61 (všichni se vstupem `q3`), aspoň 0,1 stránek rozebere 22, aspoň 0,3 nikdo. Nikdo nečte 2 131 z 3 269 slov (1 233 z 1 548 tvarů)."
fakta = ["I362"]
soubory = ["control_run.txt", "list_run.txt", "probe_run.txt", "probe_base_run.txt", "probe_base_summary_run.txt", "summary_marknear2_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** RemoteFox 21. 11. 2026 (chat agentky kola, ~02:30), po popisu tří členů první generace, kteří došli k baterii: „ok, musime tam jeste nejak zapracovat hypotezu co zpusobuje ze se berou slova po q z kola. podle me je nejak dany ze prstenec 1 nejak dela predpony“; ~02:50: „also myslel jsem ze zkousime ted programy bez nite?“.

**Verdikt: ne.** Várka `marknear2` (648 bází × 602 členů), 41 dílů.

- **Trychtýř** (`summary_marknear2_run.txt`): 390 096 členů, latinu vrátí 61, aspoň 0,1 jeho stránek rozebere 22, aspoň 0,3 nikdo, baterií nikdo (práh 0,5). Všech 61 má vstup ve čtvrtině 3.
- **Nejlepší** `mark.near|q3|dr4.1|hr3.18|pr4.1.head|rr4.1.tail|aim:lastrow.near,q:q|page`: 0,228 / 0,166 / 0,246 slov (stránky / A / B), q-slova 0,307, ostatní 0,218.
- **Osa `q`.** Holé `q` jako značka čte q-slova z 0,29 až 0,32; `qo` jen 0,09; `qok` 0,28; bez `q` (off) 0. `daiin` a `qodaiin` se čtou, q-slova ale padají na `-edy` stejně jako ostatní.
- **Co nečte nikdo** (2 131 z 3 269 slov): v šedesáti nejčastějších tvarech začíná většina na `ch`/`sh` (`chol` 38, `shedy` 37, `chedy` 34, `shol` 34, `chor` 26) a hodně končí na `-edy` (`qokedy` 32, `otedy`, `okedy`, `qotedy`). Předpona z prstence 1 + jeden kus nenapíše `-edy` (na kole není) ani začátek `ch`/`sh` (prstenec 1 má jen `sh`, `sher`, `shkeal`). Odtud větev `two` (`2026-11-21_round_trip_prefix_two/`).
- **Zkušební základ** (`probe_base_summary_run.txt`, jedna báze, 602 členů): latinu vrátí 42, aspoň 0,3 nikdo; láme se na `daiin` (90×), `dal`, `ol`, `chol`, `shedy`.
- **Nález při stavbě:** prstenec 1 dá předponu pro všech 17 písmen jen s pravidlem „čára v mezeře bere bližší položku“ (`near`); bez něj nejvýš 14.

**Meze.**
- Puštěná jen várka `marknear2` (dvě různé značky). `marknear3`, `marknear4` (3 222 dílů, ~31 mil. členů, odhad ~2 250 jádro-hodin) a celá větev `thread` nepuštěné; `thread` má díru v kontrole (prstence 3 a 4 dají v jedné čtvrtině jen 8 až 9 položek na 17 písmen).
- Role slova jen dvě (první písmeno, zbytek); poslední písmeno (Z) nepostavené.
- Z baterie proti 3 losům nuly je šum (první generace), proto 10 losů; verdikt se tím nemění.
- Autoklíč na otevřené písmeno s neznámým pořadím abecedy nepokrytý (jako `round_trip`).

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py list
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch mark
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py summary pool/round_trip_prefix_*.json
```
