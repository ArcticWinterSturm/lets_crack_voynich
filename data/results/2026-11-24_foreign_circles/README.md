# 2026-11-24 foreign_circles

```toml
jmeno = "foreign_circles"
datum = 2026-11-24
co = "Míry, kterými se dokládá „kniha je otisk kola“ (I327, I344), puštěné beze změny s kolem f57v nahrazeným kruhovými texty jiných stránek knihy a úseky běžného textu stočenými do kruhu; k tomu podíl slov stránky, která kniha jinde nepíše (2c), a opakovaná řada jednotlivých znaků v jiných kruzích"
otazka = "Vyjde na cizím kruhovém textu totéž co na f57v? Když ano, kolo se chová jako vzorek textu knihy a „otisk“ o směru kolo → kniha nic neříká; když ne, čím přesně je f57v zvláštní? (I88: slova kola nejdou odlišit od textů stránek s kruhy.)"
mira = "I327 okna: typy slov, které prstenec napíše jedním nebo dvěma okny jen přes hranici sousedních položek (`ring_windows.against_orders`, všechen text, 200 nových pořadí), z a počet pořadí s aspoň tolik. I327 hranice: kolikrát text píše dvojici (poslední znak položky, první znak další) uvnitř slova a jako šev dvou slov (`ring_windows.border_pairs`, 1 000 nových pořadí). I344: podíl dvojic znaků uvnitř slov textu, které leží uvnitř některé položky prstence. 2c: podíl typů slov stránky (aspoň dva znaky, jednotky kanonu), které jinde v knize nestojí."
nula = "U I327 táž jako v původním měření: položky téhož prstence v novém pořadí. Pro srovnání f57v s cizími kruhy: rozložení hodnot přes cizí kruhy (a) a úseky textu (b) o stejném počtu položek."
kontrola = "Bez zasazeného textu. Kalibrace je sama srovnávací skupina: (a) a (b) jsou měřené týmž kódem jako f57v."
skript = "`workbench/b0/2026-11-24_zdi/foreign_circles.py measure | strange | rows` (sonda, ne komponenta); míry z `scripts/analysis/kolo/ring_windows.py` a `joints.py` volané beze změny"
commit = "viz git log"
verdikt = "kolo se v těchto mírách chová jako vzorek kruhového textu knihy: I344 dá každý kruh i úsek textu (platí); I327 okna na prstenci 1 nejvýš ze 61, ale cizí kruhy dosahují z 2,85 (slabé); f57v je „cizí“ (3. z 227 stránek), ale stejně jako kruhové texty vůbec, ne kvůli čtení ZL (platí)"
vysledek = "Prstenec 1: okna z 3,00 (cizí kruhy medián 0,59, nejvýš 2,85, 0 z 30 aspoň tolik; text nejvýš 2,52); hranice uvnitř slova z 3,91 (cizí 2 z 30 výš, nejvýš 5,01; text 1 z 30); hranice jako šev z −1,96 (nejnižší cizí −1,87); I344 0,78 (cizí medián 0,79, 0,67 až 0,87; text 0,79). Prstenec 4: šev z 2,11 (nejvyšší cizí 2,09). 2c: f57v 27 z 62 typů (0,435), 3. z 227 stránek (medián 0,207); jeho čtení prstenců 1, 3, 4 i ZL 19 z 51 (0,373); proti 67 kruhovým lokusům (medián 0,250) prstenec 1 0,400 (7 z 67 aspoň tolik), prstenec 3 0,389 (8 z 67). Opakovanou řadu jednotlivých znaků nemá žádný jiný kruh."
fakta = ["I373"]
soubory = ["circles_measure_run.txt", "strange_run.txt", "rows_run.txt"]
data_v_gitu = true
vyplneno = "subagentka vlákna b0 (worktree `zdi_1124`), 24. 11. 2026; FAKTA zapíše agentka kola"
```

**Jak jsou cizí „prstence“ nařezané (mez, na které stojí verdikt).** (a) Lokusy typu C (kruhy) jedné stránky ZL, kromě f57v, v pořadí lokusů za sebou jako jeden proud slov; ten nařezaný na po sobě jdoucí úseky po 51, 31 a 36 slovech (počet položek prstenců 1, 3, 4) a každý úsek čtený dokola jako prstenec. Shoda je v počtu položek, NE znaků: prstenec 1 má 157 znaků (nese jednoznakové značky), cizí úseky po 51 slovech 193 až 277. Úseky nejsou celé přirozené kruhy (začátek a konec úseku se dotknou jen v míře, ne na pergamenu). Slovo se znakem, který kolo nemá, se vynechá a vezme se další. (b) Úseky běžného textu (`ring_windows` `all`: jeho čtyři stránky a ZL jazyk A a B mimo ně) od náhodného místa, stejně dlouhé v položkách, 30 na velikost. Prstenec 2 (řada sedmnácti) se nebere. Tahle mez mění výklad I344 z „vlastnost kola“ na „vlastnost kruhového textu knihy (a textu vůbec)“: 0,80 až 0,88 dvojic uvnitř položky dá kterýkoli takový kus knihy.

**Výsledek** (`circles_measure_run.txt`, souhrn na konci; počet cizích prstenců: 30 po 51, 58 po 31, 49 po 36; úseků textu 30 na velikost):

| prstenec | míra | f57v | (a) cizí kruhy: medián (rozsah), aspoň tak vysoko | (b) text: medián (rozsah), aspoň tak vysoko |
|---|---|---|---|---|
| 1 | okna, z | 3,00 | 0,59 (−0,76 až 2,85), 0 z 30 | 0,22 (−1,14 až 2,52), 0 z 30 |
| 1 | hranice uvnitř slova, z | 3,91 | 1,16 (−0,42 až 5,01), 2 z 30 | 1,02 (−0,78 až 5,01), 1 z 30 |
| 1 | hranice jako šev, z | −1,96 | 0,19 (−1,87 až 2,30), nižší žádný | 0,06 (−0,82 až 1,37) |
| 1 | I344 podíl | 0,78 | 0,79 (0,67 až 0,87), 20 z 30 | 0,79 (0,69 až 0,87), 16 z 30 |
| 3 | okna, z | 1,00 | 0,88 (−1,00 až 2,70), 27 z 58 | 0,05, 12 z 30 |
| 3 | I344 podíl | 0,67 | 0,73 (0,62 až 0,84), 51 z 58 | 0,75, 24 z 30 |
| 4 | okna, z | −0,30 | 0,66 (−1,49 až 2,56), 42 z 49 | 0,66, 25 z 30 |
| 4 | hranice jako šev, z | 2,11 | 0,34 (−2,21 až 2,09), 0 z 49 | 0,24 (−1,12 až 2,13), 1 z 30 |
| 4 | I344 podíl | 0,43 | 0,75 (0,57 až 0,85), 49 z 49 | 0,75, 30 z 30 |

Cizí kruhy, které se f57v blíží nebo ho přesahují: okna f70r2 #1 (`sal air am shedy …`) a f72v3 #1 (`soees otchs otedar …`) z 2,85; hranice uvnitř slova f72r3 #2 5,01, f72v2 #1 4,64, fRos #6 3,45, f68v3 #1 3,42.

Čím je f57v zvláštní: jen polaritou hranic, a i tou na okraji: hranice prstence 1 se v textu píšou nejméně jako šev ze všech 61 prstenců velikosti 51 (z −1,96, nejnižší cizí −1,87), hranice prstence 4 nejvíc jako šev (z 2,11, nejvyšší cizí 2,09). Obojí nesou jednoznakové značky mezi slovy (`o`·`rkedam`, `sh`·`ofol`, `k`·`sher`, `d o l`; prstenec 4 je skoro celý ze značek); jiné kruhy je skoro nemají.

**2c** (`strange_run.txt`). Pro každou stránku ZL (všechny lokusy: odstavce, popisky, kruhy, paprsky) podíl jejích typů slov (aspoň dva znaky, jednotky kanonu, první čtení), které na jiné stránce nestojí. Medián 0,207 (kvartily 0,163 až 0,249). f57v (ZL, všechny lokusy) 27 z 62 (0,435), 3. z 227; stránky s podobným počtem typů (32 až 92) medián 0,196. Nejcizejší stránky: f67v2, f96v, f57v, f68r2, f72v3, fRos, f72r3, f72v1, f25v, f71r, f58r, f67r2 – převážně kruhové. Kolo po prstencích proti knize bez f57v: jeho čtení prstence 1 12 z 30 (0,400), prstence 3 7 z 18 (0,389), prstence 4 0 z 5; ZL 11 z 30, 8 z 18, 0 z 5; prstence 1, 3, 4 dohromady jeho čtení i ZL 19 z 51 (0,373). Není to tedy artefakt čtení ZL a souhlasí to s I88 (41 z 65 jsou slova knihy, tj. 0,63; tady 32 z 51). Proti 67 kruhovým lokusům jiných stránek s aspoň deseti typy (medián 0,250, 0,048 až 0,550) je prstenec 1 v horní desetině (7 z 67 aspoň tak cizích), prstenec 3 taky (8 z 67).

Slova kola (jeho čtení), která kniha jinde nepíše: prstenec 1 `ddal defo dkals dydas ofol pchchy rkedam sher shkeal soefchees soeos vs`; prstenec 3 `aros daro deeodal dkedar okeeod vo yf`. Rozdíl čtení: ZL má navíc `dar das dy eeety sal`, jeho čtení `as chety dydas saiin saly`.

**Řada jednotlivých znaků** (`rows_run.txt`). Na 27 stránkách s kruhovým lokusem nemá žádný lokus kromě f57v.3 (řada) a f57v.5 (prstenec 4) běh aspoň čtyř jednoznakových slov, který by se opakoval. Nejblíž: fRos.62 (`s y o d`, `x k r`) a fRos.94 (`o r a r`), jednou. Jednotka kanonu, takže `aiin`, `ar` se počítají jako jeden znak.

**Meze.** Bez zasazeného textu. Nařezání cizích prstenců viz výš (shoda v položkách, ne ve znacích; úseky, ne celé kruhy). Podíl I344 bere dvojice z `joints.text_of` (pages, A, B), a `bench_seam.manuscript_words("A"/"B")` čtyři stránky nevynechává (docstring `joints.py` říká opak), takže čtyři stránky jsou v textu této míry (tři texty naráz) dvakrát (1 162 z 35 662 slov; A 521 z 11 337, B 641 z 23 188; docstringy opraveny 24. 11.); platí stejně pro f57v i pro srovnávací prstence. Text I327 (`ring_windows` `all`) je čtyři stránky vynechává správně. 2c: kniha je ZL, jeho stránky jen v ZL; velikost stránky podíl ovlivňuje (proto srovnání se stránkami podobné velikosti).

**Soubory.** `circles_measure_run.txt` (I327, I344, cizí kruhy a text), `strange_run.txt` (2c), `rows_run.txt` (řady); sonda `workbench/b0/2026-11-24_zdi/foreign_circles.py`, pouštěná z `data/`.
