# 2026-12-04 e_o_d_by_paragraph

```toml
jmeno = "e_o_d_by_paragraph"
datum = 2026-12-04
co = "První odstavec f57r (rub listu s kolem) má `o` mezi během `e` a `d` u všech slov, která tam `e` + `d` mají, druhý odstavec skoro u žádného (po pohledu v 2026-12-04_inserted_o_across_bodies). Pohled bez verdiktu: je to jediný takový odstavec jazyka B, kde leží ostatní, mění se to po odstavcích nebo po stránkách, a co k těm slovům řekne kolo (tvar I290, jedna nit)."
otazka = "Je první odstavec f57r jediný odstavec B, kde má znak (běh `e` + (`o`) + `d`) skoro vždy `o`? A dá se u slov obou odstavců f57r najít na kole lidský vzor (nit stojí, krok o znak)?"
mira = "Znak slova: běh `e`, za ním hned `d` (bez `o`), nebo právě jedno `o` a `d` (s `o`), kdekoli ve slově a s jakýmkoli pokračováním. Odstavec `o`: aspoň 8 slov se znakem, nejvýš jedno bez `o`; `plain`: nejvýš jedno s `o`. Část B: natočení slova = dva kusy ze dvou různých prstenců z 1, 3, 4 pod jednou nití (první `left` nebo `whole`, druhý `right` nebo `whole`), cestou `box.wheel.thread`, disky 12|34; poloha v místech řady sedmnácti."
nula = "Jen vedle, jako orientace: `o` rozdané mezi slovy se znakem uvnitř ruky a uvnitř stránky (200 losů), počet odstavců `o`. Část B: kolo rozdané `matched` (`box.wheel.dealt_items.install_at_source`), 100 losů, medián počtu natočení na slovo a nejvíc slov odstavce při jednom natočení."
kontrola = "Žádná: nic se neregistruje a z žádného čísla se nedělá závěr. Definici znaku drží test na slovech zadání."
skript = "workbench/b0/2026-12-04_odstavec_o/paragraph_common.py (znak, odstavce, druhy odstavce, rozdání `o`, běhy `e` mimo znak), paragraph_show.py (části counts, paragraphs, pages, beyond), wheel_table.py (table, null, dealt), test_paragraph_common.py; do komponenty scripts/box/wheel/dealt_items.py přibylo `install_at_source` s testy v tests/box/wheel/test_dealt_items.py"
commit = "viz git log"
verdikt = "Bez verdiktu (pohled). První odstavec f57r je jediný odstavec jazyka B s aspoň osmi znaky a nejvýš jednou výjimkou ve směru `o`; rozdané `o` takový odstavec nedá. Tabulka na kole lidský vzor pro odstavec neukáže: z 15 slov složí jedna dvojice položek tři."
vysledek = "Dopočet kolegyně sedí: f57r první odstavec 15 z 15, druhý 2 ze 17. B: 5 264 slov se znakem, 473 s `o` (ruka 2 100 : 2 472, ruka 3 280 : 2 044, ruka 5 76 : 176). Z 488 odstavců B má 234 aspoň 8 znaků: `o` 1 (f57r.1 až .5), `plain` 168, smíšených 65. Rozdání `o` uvnitř ruky dá odstavců `o` 0 ve 200 losech, uvnitř stránky 1 ve 3 losech z 200. Ruka 5 po stránkách: f41r 4 : 42 proti f41v 8 : 9, f48r 7 : 14 proti f48v 4 : 34. A (vedle): 284 : 34, tam je `o` pravidlo. Část B: medián natočení na slovo 2 (první odstavec) a 0 (druhý), 15 slov z 32 nemá žádné; kolo rozdané `matched` dá týž medián z konstrukce."
fakta = ["I417"]
soubory = ["counts_run.txt", "paragraphs_run.txt", "pages_run.txt", "beyond_run.txt", "wheel_table_run.txt", "wheel_null_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (worktree odstavec_o_1204), 4. 12. 2026"
```

> !! Pohled bez verdiktu. Nic tu není registrované, žádné číslo není závěr. f57r je stránka vybraná podle toho, co ukázala; čísla vedle (rozdané `o`, rozdané kolo) jsou orientace.

**Odkud to je.** Zlom na f57r mezi řádky .5 a .6 je v ručním pozorování z 29. 10. 2026: [`docs/pozorovani/cast_2.md`](../../../docs/pozorovani/cast_2.md), odstavec „f57r (ruka 5, B, složka H)“, bod 6 „Zlom uvnitř strany“ (f57r mezi .5 a .6, `-eody` → `-edy`) a H8 „Koncovka závisí na odstavci/straně“, kde je vedle f57r jmenovaná i dvojice f41r (`-edy`) × f41v (`-eody/-eol`), líc a rub jednoho listu. Měřeně ho po pohledu ukázal [`2026-12-04_inserted_o_across_bodies`](../2026-12-04_inserted_o_across_bodies/README.md). f57r vlastní čtení nemá, je ze ZL.

## Znak (přesně; `paragraph_common.py`, test `test_paragraph_common.py`)

Čte se první (kanonické) čtení slova z `box.sources`: `ch` a `sh` jsou znaky kola (jedna jednotka, nikdy `e`), lavice s vysokým znakem je jednotka, rodina `a` jedna jednotka (`am`, `aiin`, `al`), holé `h` je `e`.

- **Slovo má znak**, když jeho jednotky obsahují běh jednoho nebo víc `e`, za kterým stojí hned `d` (hodnota: bez `o`), nebo právě jedno `o` a pak `d` (hodnota: s `o`). Kdekoli ve slově, s jakýmkoli pokračováním za `d`.
- **`eo` uprostřed delšího slova** se počítá, když za `o` stojí `d` (`cheodaiin`, `tcheodal`, `qokeeodain`). Když za `o` stojí cokoli jiného, znak to není (`cheol`, `cheooky`, `okeeo`). Dvě `o` mezi `e` a `d` znak nejsou.
- **`ch` / `sh` / lavice hned před `d` bez `e`** znak nejsou (`chdy`, `shdy`, `okchdy`, `octhody`).
- **Víc míst v jednom slově:** platí poslední (nejblíž konci slova), od něj se bere i pokračování. Slova, jejichž místa se neshodnou, se počítají zvlášť: v B jsou dvě (`cheodkedy` f105r.25, `qoeedeody` f105v.32), v A žádné.
- **Pokračování:** `dy`, `dam`, `daiin`, `dal`, holé `d` (za `d` nic), ostatní.
- Test drží: `qokeeody` s `o` / `dy`, `qokedy` bez / `dy`, `eodam` s / `dam`, `cheeodam` s / `dam`, `tcheodal` s / `dal`, `oteeod` s / holé `d`, `kedaiin` bez / `daiin`, `shedaiin` bez / `daiin`, `qokedam` bez / `dam`, `chedy` bez / `dy`, `chdy` znak nemá.

**Dopočet kolegyně sedí.** První odstavec f57r (ř. 1 až 5): 15 slov se znakem, všech 15 s `o` (13 na `-eody`, `eodam`, `cheeodam`). Druhý (ř. 6 až 11): 17 slov, 2 s `o` (`tcheodal`, `oteeod`), 15 bez (mezi nimi `kedaiin`, `shedaiin`, `qokedam`, `cphedam`).

## Část A: počty (`counts_run.txt`)

Jazyk B, 83 stránek, 23 179 slov, 5 264 se znakem: **473 s `o` : 4 791 bez** (0,09).

| ruka | s `o` : bez | podíl | `dy` | `dam` | `daiin` | `dal` | holé `d` | ostatní |
|---|---|---|---|---|---|---|---|---|
| 2 | 100 : 2 472 | 0,04 | 75 : 2 220 | 1 : 7 | 3 : 24 | 1 : 27 | 10 : 74 | 10 : 120 |
| 3 | 280 : 2 044 | 0,12 | 175 : 1 560 | 0 : 19 | 26 : 74 | 6 : 59 | 20 : 96 | 53 : 236 |
| 5 | 76 : 176 | 0,30 | 53 : 145 | 3 : 2 | 3 : 3 | 4 : 4 | 9 : 9 | 4 : 13 |
| 4 | 0 : 5 | 0,00 | 0 : 4 | | | | | 0 : 1 |
| bez ruky | 17 : 94 | 0,15 | 9 : 71 | 0 : 1 | 0 : 3 | | 3 : 3 | 5 : 16 |
| **B celé** | 473 : 4 791 | 0,09 | 312 : 4 000 | 4 : 29 | 32 : 104 | 11 : 90 | 42 : 182 | 72 : 386 |

- `o` je nejčastější před `daiin` (0,24) a u holého `d` (0,19), nejřidší před `dy` (0,07). Ruka 5 má u pokračování jiných než `dy` `o` zhruba v polovině (23 : 31).
- **Po stránkách** (všech 83 se zdrojem čtení, složkou a dvojlistem je v `counts_run.txt`): jeho čtení mají f66r a f85r1, ostatní stránky jsou ZL. Nejvíc `o`: f104r 34 : 62, f113r 27 : 63, f66r 26 : 48, f105r 22 : 73, f111r 19 : 168, f57r 17 : 15, f115r 17 : 94.
- **A vedle** (114 stránek, 11 321 slov, 318 se znakem): 284 : 34 (0,89), ruka 1 275 : 27. V A je `o` mezi `e` a `d` pravidlo a znak sám je vzácný (2,8 % slov proti 22,7 % v B).

## Část A: odstavce (`paragraphs_run.txt`)

Z 488 odstavců B má 234 aspoň 8 slov se znakem: **`o` 1, `plain` 168, smíšených 65.**

Jediný odstavec `o` v celém B:

```
f57r.1 až f57r.5, odstavec 1 ze 2, řádky 1 až 5 stránky; ruka 5, složka H, dvojlist H1 (týž dvojlist jako f57v s kolem a f66r), čtení ZL; s o 15, bez 0
    f57r.1     poeeockhey odain cheop sheody[o] shocfhey dy sheep sheody[o] eodam[o]
    f57r.2     daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey
    f57r.3     qokeeody[o] cheooky qokeody[o] sheey okeody[o] cheody[o] cheeody[o] cheekeody[o]
    f57r.4     dchos cheocthy cheody[o] qoteeody[o] octhody okeeody[o] chteody[o] cheody[o] s
    f57r.5     qokcho daiin cheeodam[o]
před: na stránce nic
po: f57r.6 až f57r.11, odstavec 2 ze 2, řádky 6 až 11; s o 2, bez 15 (smíšený)
    f57r.6     tcheodal[o] okam chckhey okchdy doctho opchey dy kedaiin[-] oforam
    f57r.7     daiis sheedy[-] qokeedy[-] chetey oteeod[o] shekey tedy[-] okaldg
    f57r.8     tair sheedy[-] ochedy[-] ckhhhdy[-] okchy chedy[-] dal qokedam[-]
    f57r.9     adair sheeo ckhy sar al daiidy dcheckhey daiin chedy[-] cthedy[-]
    f57r.10    qoetchey kedy[-] shedaiin[-] s cheos ykeos qcthhy tcfhy
    f57r.11    dshedy[-] ctechy cphedam[-]
```

- **Vedle, ne verdikt:** `o` rozdané mezi slovy se znakem uvnitř ruky dá odstavců `o` 0 ve všech 200 losech; uvnitř stránky v průměru 0,01, nejvýš 1, aspoň jeden ve 3 losech z 200.
- **Odstavce `plain`** je 168. Sedm z nich sousedí s odstavcem, který má aspoň 4 slova s `o` (s odstavcem `o` žádný; f57r.6 až .11 je smíšený): f41r.1 až .5 (0 : 16, vedle f41r.6 až .11 se 4 : 26), f43v.1 až .5 (1 : 10, vedle 4 : 11), f85r1.7 až .10 (1 : 7, vedle 6 : 4), f111r.1 až .5 (0 : 13) a f111r.36 až .43 (1 : 34), oba vedle f111r.6 až .35 (18 : 102), f115r.13 až .18 (1 : 14, vedle 4 : 8), f115v.21 až .23 (0 : 12, vedle 5 : 10). Celé řádky jsou ve výpisu.
- **Blízko pod prahem** (aspoň 5 slov se znakem, aspoň 0,6 s `o`, 8 odstavců): f104r.36 až .38 (5 : 0, ruka 3), f113r.10 až .12 (5 : 1, ruka 3), f104r.12 až .15 (4 : 1, ruka 3), f86v3.15 až .17 (4 : 2, ruka 2), f66r.67 až .69 (3 : 2, ruka 5), f85r1.11 až .16 (6 : 4, ruka 2), f105r.14 až .16 (6 : 3, ruka 3), f105v.32 až .38 (6 : 4, ruka 3). Žádný nemá osm slov se znakem.

```
f104r.36 až f104r.38, odstavec 11 ze 13; ruka 3, složka T, dvojlist T2; s o 5, bez 0
    f104r.36   psheody[o] qotar chopar qotaly qotsheod[o] qotechy kaiin okar qopchar opam
    f104r.37   okaiin cheodal[o] qoaiin okar oraiin okar oteody[o] qokaiin okal qotir
    f104r.38   okaiin orcheol qokchol kcheody[o] qotchdy
f113r.10 až f113r.12, odstavec 4 ze 16; ruka 3, složka T, dvojlist T4; s o 5, bez 1
    f113r.10   pcheody[o] qokeody[o] cheoar chy kcheeor ety sheody[o] sheodaiin[o] qoteoar otam otchedy[-] qoty
    f113r.11   daiin cholchey okecheey chokeo l sheo qoaiin shoo keeeol keody[o] chor chor kal laram
    f113r.12   y shoain qoeey qoaiin shol lkeeoar chodaiin otam chos aiin
```

- **A vedle:** z 234 odstavců má jen 7 aspoň 8 slov se znakem; 6 je `o` (f51r, f87r, f88v.15 až .20, f93r, f96r, f102v1.19 až .24), 1 smíšený, `plain` žádný. Rozdání tam dá odstavců `o` v průměru 5,35 (uvnitř ruky) a 5,36 (uvnitř stránky): v A je odstavec `o` obyčejný.

**Odpověď.** V jazyce B je první odstavec f57r **jediný** odstavec s aspoň osmi znaky a nejvýš jednou výjimkou ve směru `o`. Leží na rubu listu s kolem, ruka 5, složka H, dvojlist H1. f66r takový odstavec nemá (odstavec s řádky .54 a .55 je celý 8 : 13). Nejbližší jsou krátké shluky ruky 3 ve složce T (f104r.36 až .38, f113r.10 až .12, f104r.12 až .15), všechny pod prahem osmi slov.

## Část A: stránky a listy (`pages_run.txt`; dovětek k zadání: jednotkou může být stránka)

Ruka 5 (všech 7 stránek, 4 listy); líc vedle rubu téhož listu, s `o` : bez:

| list | dvojlist | líc | rub |
|---|---|---|---|
| f41 | F1 | f41r 4 : 42 (0,09) | f41v 8 : 9 (0,47) |
| f48 | F1 (druhý list téhož dvojlistu) | f48r 7 : 14 (0,33) | f48v 4 : 34 (0,11) |
| f57 | H1 | f57r 17 : 15 (0,53); odstavce 15 : 0 a 2 : 15 | f57v je kolo |
| f66 | H1 (druhý list téhož dvojlistu) | f66r 26 : 48 (0,35) | f66v 10 : 14 (0,42) |

- Ruka 5: podíly líce a rubu se liší o 0,38 (f41), 0,23 (f48) a 0,07 (f66). Na dvojlistu F1 mají vyšší podíl `o` stránky, které na rozloženém archu leží na téže straně (f41v a f48r, vnitřní).
- Ruka 2 (26 listů, vypsáno 12 s nejvíc znaky): složka M je bez `o` celá (f75r 0 : 114 až f84v 0 : 118; jediné `o` na f83v); líc a rub se liší nejvýš o 0,09 (20 listů s aspoň 5 znaky na obou stranách, medián 0,00).
- Ruka 3 (14 listů, vypsáno 12): podíly 0,04 až 0,35; líc a rub se liší nejvýš o 0,23 (f104r 34 : 62 proti f104v 14 : 91), medián 0,04; přes 0,3 žádný list.
- Ruka 5 tedy mezi lícem a rubem skáče víc než ruce 2 a 3 (jeden list ze tří přes 0,3, medián 0,23), ale stojí to na třech listech.

f41r a f41v celé po řádcích:

```
f41r, odstavec 1: s o 0, bez 16
    f41r.1     pshey kedaleey[-] oked[-] seekeeey opshes opchd qotchedy[-] shkakeedy[-]
    f41r.2     ykeeo alshey ykedy[-] kesh dy dy dor ycheoky qokeed[-] chpy qokedy[-] dy
    f41r.3     qok say qokedy[-] ychdykchdy qokedy[-] qokedy[-] shekchy cheky daly
    f41r.4     chdchy ytcheeky ypchedy[-] schdy ytedy[-] cthhy chees oteey otal dam
    f41r.5     qotchy sal yteedy[-] kchdy dchedy[-] keedy[-] dchedy[-] dalain
f41r, odstavec 2: s o 4, bez 26
    f41r.6     shedey[-] polchedy[-] qokeey chekedy[-] ytey chkeeod[o] ypchedpy[-] shepy shedy[-]
    f41r.7     parchdy kchey yteedy[-] qokeodo[o] okedy[-] chkedy[-] qokedy[-] chedy[-] qokedy[-]
    f41r.8     dair chedy[-] chckhy qokey lchdy qokedy[-] qokal chekedy[-] qodar ag
    f41r.9     qokeedy[-] okedy[-] chekedy[-] chedy[-] chckheody[o] chekol daiin cheo al otedy[-]
    f41r.10    sshok shedy[-] qekchdy dchdaldy ykedy[-] qokeedy[-] qokedy[-] qokeg
    f41r.11    ykeod[o] ykeedy[-] chekeedy[-] cheked[-]
f41v, odstavec 1: s o 8, bez 9
    f41v.2     pcheody[o] qofcheepy ofchdy cfhekchdy ypchedy[-] chepchefy shdchdy qotal dar
    f41v.3     dshedy[-] tchey s aiin shekey okedy[-] okaly daiin okedy[-] ykeeody[o] choy keoy dam
    f41v.4     qokeody[o] okey qokeody[o] oleeol lkedy[-] lkeeody[o] qokeedy[-] okeey qokol sheols
    f41v.5     ycheos olchey daiin or cholalaiin oteedy[-] qoteol oteodar[o] orain
    f41v.6     tadaiin ol cheos yteedy[-] okal old oteol qokal or oteody[o]
    f41v.7     ykeey okey ykeeol ckhdy chdal ykeo aiin okeody[o] oly
```

H8 z 29. 10. („f41r (`-edy`) × f41v (`-eody/-eol`)“) na znaku drží jako posun, ne jako přepnutí: f41v je smíšená (8 : 9), slova s `o` a bez `o` stojí na týchž řádcích (`okedy ... okedy ykeeody`, `qokeody ... lkedy lkeeody qokeedy`). Čistý je jen první odstavec f57r.

## Část B: slova f57r na kole (`wheel_table_run.txt`, `wheel_null_run.txt`)

Cesta je modul, kterým se počítalo I290 pod jednou nití: `box.wheel.thread` (`thread.compositions` nad rozklady `box.wheel.envelope`, interval niti každého kusu z `box.wheel.cut.where`; skript tehdy `scripts/analysis/kolo/thread_extract.py`). Disky 12|34: prstenec 1 a řada stojí, prstence 3 a 4 se točí spolu. Poloha niti je v místech řady, pod kterými nit leží; natočení jako místa řady, na která míří zobáček (holé `v` prstence 3).

**Podmínka předem** (medián natočení na slovo nejvýš 2):

| | medián | slov podle počtu natočení | bez natočení |
|---|---|---|---|
| první odstavec (15) | 2 | 0: 5, 1: 2, 2: 4, 6: 2, 9: 1, 23: 1 | 5 z 15 |
| druhý odstavec (17) | 0 | 0: 10, 2: 1, 5: 1, 6: 2, 12: 1, 15: 2 | 10 ze 17 |
| oba (32) | 1 | | 15 z 32 |
| kolo rozdané `matched`, 100 losů | 2 / 0 / 1 ve všech losech | slov s natočením 10 až 11 / 7 / 17 až 18 | |

Podmínka formálně prošla, tabulka je postavená. Dvě výhrady:

- Medián je nízký proto, že skoro polovinu slov tvar vůbec nenapíše, ne proto, že by slova měla jedno až dvě natočení. Slova, která natočení mají, jich mají buď 1 až 2 (`qokeeody`, `qokeody`, `qoteeody`, `cheody`, `tedy`), nebo 5 až 23 (`okeody`, `okeeody`, `sheody`, `chedy`, `kedy`).
- Počet natočení na slovo je z konstrukce stejný na nakresleném i rozdaném kole: kus ze stojícího disku a kus z otočného disku se pod jednu nit dostanou při nějakém natočení vždy, ať položky stojí kdekoli. `oteeody` navíc zůstává ve všech 100 losech na svém místě (prstenec 4 nemá jinou položku o sedmi znacích). Nula `matched` tedy o mediánu neříká nic; na poloze závisí až to, kolik slov odstavce má natočení při JEDNOM natočení disku: nakreslené kolo 4 z 15 a 5 ze 17, rozdané medián 5 (4 až 7) a 4 (3 až 6). Nakreslené kolo se tu od rozdaného neliší.

**Tabulka, první odstavec** (slova s nejvýš dvěma natočeními celá; ostatní jsou ve výpisu):

| řádek | slovo | předek + zbytek | nit nad místem řady | zobáček na |
|---|---|---|---|---|
| .3 | `qokeeody` | `qok` z r1 `qokar` + `eeody` z r4 `oteeody` | `d` q4 | `169v` až `t` q4 |
| .3 | `qokeody` | `qok` z r1 `qokar` + `eody` z r4 `oteeody` | `d` q4 | `169v` až `t` q4 |
| .4 | `qoteeody` | `qo` z r1 `qokar` + `teeody` z r4 `oteeody` | `d` q4 | `169v` až `t` q4 |
| .4 | `qoteeody` | `q` z r1 `qokar` + celé r4 `oteeody` | `l` q4 | `m` až `169v` q4 |
| .3, .4, .4 | `cheody` | `che` z r3 `chety` nebo `chedaiin` + `ody` z r1 `karody` | `t` q3 | `k` až `f/p` q1, nebo `s` až `170` q1 |
| .1, .3, .3, .4, .5 | `eodam`, `cheeody`, `cheekeody`, `chteody`, `cheeodam` | nic | | |

**Vzor, slovy.**

- Nit stojí na `d` čtvrté čtvrtiny a zobáček na `169v` až `t` čtvrté čtvrtiny: z dvojice položek `qokar` (prstenec 1) a `oteeody` (prstenec 4) jdou `qokeeody`, `qokeody` (řádek 3, vedle sebe přes `cheooky`) a `qoteeody` (řádek 4). To je nastavení I290 z f66r.54 beze změny. Tři slova z patnácti, všechna na `qo-`.
- Slova na `ok-` a `sh-` berou týž konec z `oteeody`, ale předek ze sousedních položek prstence 1 ve čtvrté čtvrtině: `ok` z `okal` (nit nad `v` nebo `k` q4, zobáček `t` až `s`, nebo `170` až `171` q4), `sh` z `shkeal` (nit nad `169v` q4, zobáček `e` až `172` q4). Nit se přitom posune o 2, 4 a 7 míst a zobáček zhruba o tolik také (o 1, 3 a 6): řez na `oteeody` zůstává a pod něj se přisouvají sousední položky prstence 1 `qokar`, `okal`, `okal`, `shkeal`. Mezi sousedními slovy textu to ale krok o znak není: z `qokeody` na `okeody` jsou to 2 místa a otočený disk, a `okeody` i `okeeody` mají 9 a 23 natočení, takže si „vzor“ vybírám já.
- Na slovech na `ch-` se to láme: prstenec 1 položku začínající `ch` nemá. `cheody` (třikrát) jde jen obráceně, `che` z prstence 3 a `ody` z `karody` (nit nad `t` q3), a `cheeody`, `cheekeody`, `chteody`, `cheeodam`, `eodam` nejdou vůbec. Osm slov z patnácti je mimo.
- Druhý odstavec je obrácený tvar a ještě řidší: kolo položku na `…edy` nemá, takže `chedy`, `kedy`, `tedy` vycházejí jako předek z prstence 3 nebo 4 (`ched` z `chedaiin`, `ked` z `kedar`, `te` z `teodar`) + `y` nebo `dy` odkudkoli z prstence 1 (`chedy` 15 natočení, `kedy` 12, `tedy` 2); `sheedy` (dvakrát), `qokeedy`, `ochedy`, `ckhhhdy`, `qokedam`, `cthedy`, `dshedy`, `cphedam`, `tcheodal` nejdou. Nastavení I290 (nit nad `d` q4 a zobáček na `169v` až `t` q4) nenapíše z druhého odstavce žádné slovo; při témž natočení disku jde jen `kedy`, s nití jinde (nad `s` q3, `ke` z `kedar` + `dy` z `karody`).

**Položky kola s `e o d` a s `e d`** (nakreslená poloha; prstenec 1 stojí s řadou, 3 a 4 se proti ní točí):

| | prstenec, položka | položka nad místy řady | znaky `e (o) d` nad |
|---|---|---|---|
| `e o d` | r3 `okeeod` | `s`, `170` q1 | `170` q1 |
| `e o d` | r3 `deeodal` | `v` až `m` q3 | `x` q3 |
| `e o d` | r4 `teodar` | `f/p` až `170` q3 | `169v` až `s` q3 |
| `e o d` | r4 `oteeody` | `m` až `t` q4 | `f/p` až `t` q4 |
| `e d` | r1 `rkedam` | `o`, `l` q2 | `o` q2 |
| `e d` | r3 `dkedar` | `l`, `d`, `r` q2 | `d` q2 |
| `e d` | r3 `chedaiin` | `170`, `171`, `y` q2 | `170` q2 |
| `e d` | r3 `kedar` | `y`, `e`, `172` q3, `o` q4 | `e` q3 |
| `e d` | střed `olkeedal` | | |

Prstenec 1 nemá `e o d` v žádné položce. Položky s `e o d` leží všechny uprostřed čtvrtin (místa 5 až 13). Tři ze čtyř položek s `e d` leží nad švem řady: `rkedam` a `dkedar` nad `o`, `l`, `d` druhé čtvrtiny, `kedar` nad `e`, `172` třetí a `o` čtvrté.

**Co leží nad švem řady** (místa `e`, `172` jedné čtvrtiny a `o`, `l`, `d` další; nit středem místa, znak pod nití v závorce):

| místo | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|
| `e` q1 | mezera `defo` / `f` | `l[k]eeol` | `[l]` |
| `172` q1 | `[o]` | `lkee[o]l` | mezera `l` / `k` |
| `o` q2 | `r[k]edam` | mezera `lkeeol` / `dkedar` | `[k]` |
| `l` q2 | `rkeda[m]` | `[d]kedar` | mezera `k` / `x` |
| `d` q2 | `[sh]` | `dked[a]r` | `[x]` |
| `e` q2 | `d[sh]dy` | `[k]` | mezera `t` / `l` |
| `172` q2 | mezera `dshdy` / `dkals` | `[ch]ety` | mezera `l` / `s` |
| `o` q3 | `d[k]als` | `che[t]y` | `[s]` |
| `l` q3 | `dkal[s]` | `chet[y]` | mezera `s` / `d` |
| `d` q3 | `o[t]y` | mezera `chety` / `x` | `[d]` |
| `e` q3 | mezera `okeey` / `daram` | `ke[d]ar` | `ot[o]dal` |
| `172` q3 | `dar[a]m` | `ked[a]r` | `oto[d]al` |
| `o` q4 | mezera `daram` / `qokar` | mezera `kedar` / `dal` | `otoda[l]` |
| `l` q4 | `[q]okar` | mezera `kedar` / `dal` | `otoda[l]` |
| `d` q4 | `qok[a]r` | `d[a]l` | mezera `otodal` / `sheky` |
| `e` q4 | `she[r]` | `[v]` | mezera `l` / `o` |
| `172` q4 | `[s]aiin` | mezera `v` / `daiin` | mezera `l` / `o` |
| `o` q1 | `[v]` | `d[a]iin` | mezera `v` / `l` |
| `l` q1 | `s[a]ly` | `daii[n]` | `[l]` |
| `d` q1 | `sal[y]` | `o[t]ey` | mezera `l` / `r` |

K hypotéze kolegyně (mezi `e` a `d` stojí na řadě přes šev `172`, `o`, `l`): nad švem žádná položka s `e o d` neleží; leží tam položky s `e d` bez `o`. Jediné místo, kde se obojí potká, je šev první a druhé čtvrtiny: `rkedam` prstence 1 má své `e d` nad `o` druhé čtvrtiny řady, o prstenec níž stojí `dkedar` se svým `e d` nad `d` téže čtvrtiny, a prstenec 3 má o místo dřív `lkee[o]l` s `o` nad `172`.

## Kde se to láme a nová hypotéza

- Znak jako „`o` před `d`“ je moc úzký. V prvním odstavci f57r stojí `o` za během `e` i tam, kde `d` nenásleduje (`cheo`, `cheop`, `cheotey`, `cheooky`, `cheocthy`), a krátké shluky ruky 3 (f104r.36 až .38, f113r.10 až .12) jsou plné `o` všude (`chopar`, `orcheol`, `qokchol`, `cheoar`, `kcheeor`, `chokeo`, `shoo`, `chor chor`). Tak vypadá text jazyka A, kde je `o` mezi `e` a `d` u 89 % slov se znakem.
- Na kole tabulka vzor pro odstavec nedá: tři slova z jedné dvojice položek, osm slov z patnácti tvar nenapíše, a položky s `e o d` neleží nad švem řady.

> ?? Hypotéza stavitelky (z `beyond_run.txt`, jen pohled): to, co se na f57r mezi řádky .5 a .6 přepne, není `o` vložené před `d`, ale `o` za během `e` vůbec, a jednotkou u ruky 5 je strana listu, na f57r odstavec. Běhy `e` mimo znak, za kterými stojí `o`: f57r první odstavec 6 z 15, druhý 3 z 15; f41r 3 z 30 proti f41v 10 z 23; f48r 13 z 35 proti f48v 2 z 18. Pokaždé týmž směrem jako znak (f41r 4 : 42, f41v 8 : 9, f48r 7 : 14, f48v 4 : 34). V rukou: ruka 2 0,15 mimo znak a 0,04 ve znaku, ruka 3 0,25 a 0,12, ruka 5 0,27 a 0,30, A ruka 1 0,38 a 0,91. Číst se to dá tak, že první odstavec f57r je psaný v nastavení jazyka A rukou, která jinak píše B.
>
> Zkouška, beze změny o odstavec dál: (1) u odstavců pod prahem (f104r.36 až .38, f113r.10 až .12, f104r.12 až .15, f86v3.15 až .17) a u jejich sousedů před a po má podíl `o` za během `e` mimo znak jít s podílem `o` ve znaku; v `beyond_run.txt` jsou zatím jen stránky ruky 5. (2) Mají s ním jít i ostatní známé rozdíly A proti B (`cho-` proti `che-`, `-ol` / `-or` proti `-edy`), měřeno jen na slovech BEZ znaku, aby to nebylo totéž číslo dvakrát; `o` rozdané mezi odstavci stránky je nula. (3) Na f66r nejde: tam znak a `o` mimo znak spolu po odstavcích nejdou (odstavec od .57 má 0 z 10 mimo znak a 3 : 6 ve znaku), což sedí s tím, že na f66r je `o` dávka jednoho těla (`qok` + `eeody`), ne nastavení.

> ?? Druhá, z kola (neměřená): nad švem první a druhé čtvrtiny leží `e d` prstence 1 (`rkedam`) přímo nad `o` řady. Kdo opisuje `…ed…` z prstence 1 a mezi `e` a `d` sáhne o prstenec níž na řadu, napíše `e o d`; o místo vedle (nad `l`, kde je na prstenci 1 `m` a na prstenci 3 `d` z `dkedar`) dostane `e d`. Zkouška: slova s `o` mají mít před `e` a za `d` to, co má `rkedam` kolem (`k` před, rodinu `a` za: `…keodam`, `…keodar`, `…keodaiin`), slova bez `o` to, co má `dkedar`. Na f57r to první odstavec nesplní (`cheody`, `sheody`, `qoteeody` nemají `k` před `e`), takže ji beru jako slabší z obou.

## Meze

- Pohled bez verdiktu; f57r je stránka vybraná podle toho, co ukázala. Práh 8 slov a jedna výjimka je ze zadání; s prahem 5 a „aspoň 0,6“ je odstavců devět.
- Odstavce jsou ty, které dává `box.sources` (`page.paragraphs`); na stránkách s jedním dlouhým odstavcem (f111r.6 až .35 má 120 slov se znakem) se kratší úsek s `o` ztratí.
- Všechny stránky kromě f66r a f85r1 jsou ZL. Složka a dvojlist jsou z proměnných stránek ZL (`analysis.stranka.bifolio_page_memory.bind`); rozkládací listy (f85r1, f86v3) a fRos vazbu nemají.
- Část B: jen tvar I290 (dva kusy ze dvou prstenců z 1, 3, 4 pod jednou nití, disky 12|34). Jiná seskupení disků, kus z řady, tři kusy a kus zevnitř položky se nezkoušely. Natočení jsou vypsaná všechna, „vzor“ je čtení stavitelky a u slov s 9 až 23 natočeními je to výběr.
- Nula `matched` nechává `oteeody` na místě ve všech losech a počet natočení na slovo z konstrukce nemění.
- Tabulka líce a rubu u ruky 5 stojí na třech listech.

## Jak to pustit

Z `data/`, jeden proces; části A po vteřinách, `null` asi 3 minuty (100 procesů po sobě):

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o
R=results/2026-12-04_e_o_d_by_paragraph
W=../workbench/b0/2026-12-04_odstavec_o
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W ../tests/box/wheel/test_dealt_items.py -q
~/voynich_venv/bin/python3 $W/paragraph_show.py --part counts > $R/counts_run.txt
~/voynich_venv/bin/python3 $W/paragraph_show.py --part paragraphs > $R/paragraphs_run.txt
~/voynich_venv/bin/python3 $W/paragraph_show.py --part pages > $R/pages_run.txt
~/voynich_venv/bin/python3 $W/paragraph_show.py --part beyond > $R/beyond_run.txt
~/voynich_venv/bin/python3 $W/wheel_table.py table > $R/wheel_table_run.txt
~/voynich_venv/bin/python3 $W/wheel_table.py null > $R/wheel_null_run.txt
```

**Soubory:** `counts_run.txt` (znak s `o` : bez po rukou, po pokračování, slova s neshodnými místy, všechny stránky se zdrojem čtení, složkou a dvojlistem; B, pak A), `paragraphs_run.txt` (druhy odstavců, rozdané `o` vedle, odstavec `o` celý se sousedy, odstavce `plain` vedle odstavce s aspoň 4 `o`, odstavce blízko pod prahem; B, pak A), `pages_run.txt` (listy po rukou, líc vedle rubu, odstavce stránek ruky 5, f57r, f41r a f41v po řádcích), `beyond_run.txt` (běhy `e` mimo znak s `o` a bez, po rukou a po stránkách a odstavcích ruky 5; k nové hypotéze), `wheel_table_run.txt` (podmínka, tabulka slovo → natočení pro oba odstavce, sousední slova, natočení s nejvíc slovy, položky s `e o d` a `e d`, šev řady), `wheel_null_run.txt` (medián natočení a nejvíc slov při jednom natočení na 100 rozdaných kolech).
