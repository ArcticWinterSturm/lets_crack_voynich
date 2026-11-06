# 2026-11-06 instructions

```toml
jmeno = "instructions"
datum = 2026-11-06
co = "Znaky a lavice jako pokyny (položky 4 a 5 plánu vlákna kola): číslovaný znak nebo `v` pod nití přepne výstupní prstenec (pro písmeno, nebo jako stav s novým opisem písmene) nebo se zapíše jako lavice se znakem řady; lavice je opsaný znak řady místo kusu, nebo jako stav přepne výstupní prstenec. Operace VM nad pozicí krátkého programu, krok 0: pokrytí f58r a f66r."
otazka = "Napíšou krátké programy s některou z těch operací slova f58r a f66r vůbec? Bez výplně musí pravý program napsat skoro každé slovo (plant 98–100 %)."
mira = "Podíl slov stránky, která program napíše (nejlepší nastavení odstavce; `StateCoverage` = `reading.Coverage` nad strojem se dvěma stavy: segmentace slova jde přes stavy, stav se nese do dalšího slova, nenapsané slovo ho uvolní; horní mez každého čtení, pořadí písmen stranou). Přírůstek proti témuž programu bez operace."
nula = "žádná: bez výplně je pokrytí nutná podmínka a nulu nepotřebuje (I283, I285); `loose_rings` a `ceiling` (každé písmeno z kteréhokoli prstence) jsou velikost volnosti, ne hypotéza"
kontrola = "Plant psaný strojem operace (tvar stránky, latina v 17 třídách, příznivý los, bez výplně) pokryje touž mírou 1,000 čistě a 0,979–1,000 se 4 % chyb písaře u všech operací na obou stránkách; se šumem čtenáře (mezery a `r`/`s` jako jeho čtení proti ZL, i tolik špatných mezer, kolik jich má nejistých) pravý program 0,92–0,99, nejhůř 0,90; všechny kusy kola dohromady 1,000; `StateCoverage` bez stavu = `reading.Coverage` bit po bitu (testy)."
skript = "scripts/bruteforcers/short_programs/instructions_coverage.py, instructions_check.py; operace scripts/bruteforcers/short_programs/instructions.py"
commit = "460ad082"
verdikt = "ne v prostoru: q1–q4, 1–3 kroky, výstupy `item`, `sign` a 34 pevných řezů, přepnutí na prstenec 1/3/4 (pro písmeno, nebo stav mezi vlastním a jedním dalším prstencem), lavice se znakem řady"
vysledek = "Žádná operace nenapíše f58r ani f66r na úrovni plantu (pravý program i se šumem čtenáře ≥ 0,90): nejlíp `sign_ring` (u pokynu volba prstence pro písmeno) 0,815 / 0,735, a to jen s výstupem `sign`; přepnutí jako stav (číslovaným znakem i lavicí) končí na 0,65–0,66, na stropu holé rodiny (0,649 / 0,652); lavice přidají nanejvýš +0,035. Teprve volné sjednocení prstenců pro každé písmeno dá 0,96–1,00. Čtení `sign_ring` proti poziční nule nejde posoudit: kontrola na plantu neprošla plochým dW ani dV."
fakta = ["I287"]
soubory = ["instructions_coverage_run.txt", "measure_part0.txt", "measure_part1.txt", "instructions_calibrate_run.txt", "instructions_positional_plant_run.txt", "instructions_positional_f58r_run.txt", "instructions_positional_dV_plant_run.txt", "instructions_positional_dV_f58r_run.txt"]
data_v_gitu = true
```

**Hypotézy** (RemoteFox 6. 11.: „možná některé znaky značí speciální operace … možná ti to říká lavice, nebo ti říká ať změníš kvadrant, nebo ti říká ať změníš prstenec“). Pokyn je znak pod nití zásahu programu: `v`, `169v`, `170`, `171`, `171'`, `172` (kniha je nepíše). Otočení a čtvrtinu jako pokyn zkoušel I278; tady zbylé dva pokyny a lavice.

**Operace VM** (`instructions.py`, jedna implementace pro pokrytí, plant i čtení): stroj se dvěma stavy výstupu (0 = vlastní prstenec programu, 1 = niť dál na prstenec r, natočení zůstává); v každém stavu kusy, které stav drží, a kusy, které ho přepnou.

| operace | co písař dělá | kdo |
|---|---|---|
| `sign_ring1/3/4` | u pokynu opíše písmeno z prstence r | RemoteFox „změň prstenec“, prstenec agent |
| `sign_ring` | u pokynu prstenec r podle volby písaře (horní mez každého přiřazení znak → prstenec) | agent |
| `sign_switch1/3/4` | pokyn přepne výstup mezi vlastním prstencem a r a písmeno se opíše znovu v novém stavu (jako `sign_ops` z I278) | RemoteFox, stav a nový opis agent |
| `sign_bench` | u pokynu lavice se znakem řady pod nití (`bench2` jako pokyn) | RemoteFox „napiš lavici“ |
| `sign_bench_any` | u pokynu kterákoli ze čtyř lavic | agent, strop |
| `bench_row` | písmeno smí být místo kusu lavice se znakem řady pod nití | RemoteFox „opsal znak řady do lavice“ |
| `bench_ring1/3/4` | lavice (jako `bench_row`) přepne výstup mezi vlastním prstencem a r | RemoteFox „přešel na jiný prstenec“ |
| `loose_rings` / `ceiling` | každé písmeno z kteréhokoli prstence (a lavice) bez stavu | velikost volnosti |

**Krok 0, pokrytí** (`instructions_coverage_run.txt`, jeho čtení f58r a f66r, `sh` a `ch` znaky kola; 1 176 různých pozic z 13 600 vstupů a kroků, programy píšící otevřený text vyřazené; maximum f58r / f66r, v závorce medián f58r):

| operace | `item` | `sign` | pevné řezy |
|---|---|---|---|
| bez operace | 0,190 / 0,199 (0,059) | 0,649 / 0,652 (0,188) | 0,512 / 0,550 (0,054) |
| `sign_ring1` / `3` / `4` | 0,429 / 0,236 / 0,193 (f58r) | 0,649 všechny (f58r) | 0,520 / 0,670 / 0,512 (f58r) |
| `sign_ring` | 0,442 / 0,425 | **0,815 / 0,735** (0,284) | 0,737 / 0,686 |
| `sign_switch1` / `3` / `4` | 0,239 / 0,252 / 0,239 (f58r) | 0,651 / 0,651 / 0,651 (f58r) | 0,525 / 0,525 / 0,517 (f58r) |
| `sign_bench`, `sign_bench_any`, `bench_row` | ≤ 0,206, přírůstek ≤ +0,014 | ≤ 0,655, přírůstek ≤ +0,035 | ≤ 0,557, přírůstek ≤ +0,035 |
| `bench_ring1` / `3` / `4` | 0,220 / 0,231 / 0,193 (f58r) | 0,654 všechny (f58r), 0,655 (f66r) | 0,528 / 0,528 / 0,517 (f58r) |
| `loose_rings` | 0,593 / 0,565 | 1,000 / 1,000 (0,858) | 0,957 / 0,969 |
| kontrola: plant strojem, čistě / 4 % chyb | | 1,000 / 0,979–1,000 | |
| žvatlání rukopisu: stejná / o jednotku | | f58r 0,005 / 0,049, f66r 0,011 / 0,036 | |

Pravidlo `letter` (nastavení píše aspoň 12 písmen) maxima nemění kromě `sign_ring` s řezem na f66r (0,686 → 0,676) a `item` `sign_ring4` (0,193 → 0,190).

**Co z toho plyne.** Lavice jako pokyn pokrytí nezvedne: lavice v rukopisu stojí jen se šibenicí a písmeno se šibenicí pod nití je vzácné. Přepnutí prstence jako stav (číslovaným znakem i lavicí) jednotlivé programy zlepší až o +0,58, ale jen na úroveň nejlepšího holého programu (0,65); nad strop rodiny nejde. Nad strop jde jen `sign_ring`: u 5 z 17 míst řady (pokyny) si písař vybere ze tří prstenců, což jsou homofony navíc. Nejlepší program `q2+find4+thread2+next2+sign` píše hlavně znaky řady a u pokynů znak jiného prstence; i ten nechá 18–26 % slov nenapsaných, plant 0–2 %. Volné sjednocení prstenců (0,96–1,00) ukazuje, že samotné pokrytí velkou volnost nepozná: proto stavové operace měří těsná mez přes stav, ne sjednocení. Pool se nedělal.

**Kalibrace nutné podmínky** (`instructions_calibrate_run.txt`; agentka kola: drží-li pravý program ~0,95 i se šumem přepisu, je 0,815 opravdu ne). Plant f58r psaný pravým programem, pak přečtený se šumem z jeho čtení proti ZL (`box.sources diff`): `readers` = spojená slova 18 z 658 hranic (f58r 8 / 372, f66r 10 / 286), rozdělená 6 z 660 slov, `r`/`s` 3 z 93 (f66r); `uncertain` = tolik špatných mezer, kolik jich na f58r značí čárkou (40 z 372, spojení : rozdělení 3 : 1), `r`/`s` 0,03. Pokrytí, průměr / minimum ze 3 losů (čistě vždy 1,000):

| program | 4 % chyb písaře | + `readers` | + `uncertain` |
|---|---|---|---|
| `q1+next2+above+thread3+sign` | 0,988 / 0,981 | 0,982 / 0,978 | 0,976 / 0,966 |
| `sign_ring` `q2+find4+thread2+next2+sign` | 0,995 / 0,992 | 0,993 / 0,986 | 0,991 / 0,982 |
| `bench_ring3` `q1+next2+above+sign` | 0,988 / 0,976 | 0,975 / 0,967 | 0,975 / 0,966 |
| řez `q3+thread4+find3+find4+unit` | 0,987 / 0,984 | 0,976 / 0,962 | 0,977 / 0,963 |
| `q2+thread4+item` | 0,968 / 0,963 | 0,949 / 0,925 | 0,922 / 0,902 |

Pravý program tedy píše ≥ 0,95 slov při realistickém šumu, nejhůř 0,90 (celé položky, pesimistické mezery). To je hranice nutné podmínky i pro další položky plánu; 0,815 / 0,735 pod ní leží.

**`sign_ring` proti poziční nule** (`instructions_positional_*`; agentka kola: nejlepší programy přečíst a změřit proti jednotkám rozdaným v rámci pozice ve slově). Vzorek 12 nejlepších programů s výstupem `sign`, plant psaný prvním z nich (platný los, 4 % chyb, bez výplně), pásma zapsaná ve výpisu předem. Plochý dW (přečtená slova textu − jeho pozičního rozdání): pravý program na vlastním plantu 0,000, falešné do +0,013; slepé z principu, písmeno je jeden znak, takže rozdané jednotky jdou napsat stejně. dV po rovnání (bity jazyka přes klíč, jako I281, s poziční nulou, 2 nulové texty): pravý program na plantu −261, falešné až +2 657, nulové texty až +2 685; rovnák u homofonů s jednoznakovým písmenem na stránce velikosti f58r klíč nenajde. Kontrola neprošla ani jednou mírou, f58r (dV nejlepší +3 151 proti nulovým textům 1 785 / 2 837; plochý dW +0,027 proti +0,021) proto nic neříká a f66r se nepouštěla. Verdikt položek stojí na pokrytí.

**Meze:** jedno nastavení na odstavec; vstup q1–q4 (bez `any` a cest), 1–3 kroky; stav jen přepínač mezi vlastním prstencem a jedním dalším (cyklus tří prstenců a přiřazení znak → prstenec 3^6 nezkoušené, `sign_ring` je jejich horní mez jen bez stavu); lavice se znakem řady pod nití jako u `bench2` (lavice vlastního znaku písmene je v `sign_bench_any`); pokyn = znak pod nití zásahu, ne položka, která ho obsahuje (`vs`, `vo`); jen f58r a f66r, jeho čtení; plant u `sign_switch` přepnul jen 0–3×, protože příznivý los dá vzácná písmena na pokyny (pokrytí plantu to neovlivní, pro dV/dW by se to muselo změnit).

**Soubory:** `instructions_coverage_run.txt` (souhrn, nejlepší programy, planty), `measure_part0.txt`, `measure_part1.txt` (běh po dvou dílech pozic; řádky strojů, 150 MB, nejsou v gitu, vyrobí je `--rows`), `instructions_calibrate_run.txt`, `instructions_positional_plant_run.txt`, `instructions_positional_f58r_run.txt` (plochý dW), `instructions_positional_dV_plant_run.txt`, `instructions_positional_dV_f58r_run.txt`.
