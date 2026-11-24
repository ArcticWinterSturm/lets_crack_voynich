# 2026-11-24 line_centre

```toml
jmeno = "line_centre"
datum = 2026-11-24
co = "Střed řádku: kterou pozici rámu slova řádek drží (je v řádku užší než ve stránce), jak se to, co drží, mění od řádku k řádku, a jde s tím znak sloupce f66r a f49v; jen text, žádné kolo"
otazka = "Které pozice slova (první jednotka, volba před vysokým znakem, vysoký znak, délka běhu `e`, `ch`/`sh`, koncovka) jsou nastavení řádku a které obsah? Mění se střed krokem v jedné pozici, driftem, nebo skokem, a jinak na hranici odstavce? Souvisí znak sloupce se středem řádku absolutně, jako změna, nebo na zvláštních znacích jako „pokračuj“?"
mira = "(1) podíl dvojic slov téhož řádku se stejnou hodnotou pozice proti slovům rozdaným ve stránce; drženo = (řádek − stránka) / (1 − stránka). (2) modus pozice v řádku a slovo s nejmenší průměrnou vzdáleností k ostatním (střed): shoda modů na odstupu 1, 2, 3, 5 řádků a vzdálenost středů proti řádkům stránky v jiném pořadí; přes hranici odstavce zvlášť. (3) stejný znak sloupce → víc shodných modů, stejná změna, krok znaku po řadě proti velikosti změny, zvláštní znaky proti ostatním"
nula = "slova rozdaná ve stránce (50 losů); řádky zalomené jinde; text rozříznutý po vnitřním `l`/`al`; řádky stránky v jiném pořadí (10 až 20 losů); znaky sloupce rozdané řádkům znovu (2 000 losů)"
kontrola = "zasazený text: slova ZL rozdaná ve stránce, šibenice `k`/`t` každého řádku nastavená na skryté nastavení řádku s pravděpodobností h, nastavení se mezi řádky překlopí s pravděpodobností 0,3; 10 zasazení na sílu. (1) najde (z ≥ 3 a šibenice nejvíc držená) při h 0,1 2 z 10, 0,2 10 z 10, 0,3 až 0,8 10 z 10; (2) najde (odstup 1 nad řádky v jiném pořadí, z ≥ 3) při h 0,2 1 z 10, 0,3 8 z 10, 0,5 a 0,8 10 z 10; text bez zasazení nedá nic (drženo −0,004 až +0,001)"
skript = "workbench/b0/2026-11-24_meze/meze_line_centre.py; meze_line_unit.py a meze_line_state.py (jednotka, stavy)"
commit = "viz git log"
verdikt = "(1) platí: řádek drží vysoký znak a délku běhu `e`, slabě volbu před vysokým znakem a `ch`/`sh`, skoro vůbec první jednotku a koncovku; (2) platí na ZL, slabě: to, co řádek drží, se mění pomalu driftem bez návratu a na hranici odstavce skočí; (3) ne / otevřené: znak sloupce se středem řádku nesouvisí, jen krok znaku po řadě jde slabě s velikostí změny středu (r +0,33 až +0,37, p 0,06 až 0,10, 30 až 32 řádků)"
vysledek = "ZL drženo: vysoký znak +0,070 (z +18,7), běh `e` +0,081 (z +15,7), volba před vysokým znakem +0,022, `ch`/`sh` +0,021, první jednotka +0,008, koncovka +0,009 (ruce 1 až 3 totéž pořadí); rukopis odpovídá zasazení se silou mezi 0,3 a 0,5; shoda modu vysokého znaku na odstupu 1 / 2 / 3 / 5 řádků 0,509 / 0,487 / 0,486 / 0,482, řádky v jiném pořadí 0,471 (z +9,0), běh `e` z +5,2; přes hranici odstavce 0,383 a vzdálenost středů 3,07 proti 2,59 uvnitř a 2,80 náhodně; sloupec f66r stejný znak −0,051 / −0,076 modů (pořadí / geometrie), stejná změna nic, krok po řadě r +0,37 / +0,33, zvláštní znaky nic; f49v nic"
fakta = ["I394"]
soubory = ["line_centre_run.txt", "lag_z_run.txt", "line_unit_run.txt", "line_state_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree meze_1124), 24. 11. 2026"
```

**Čím se tahle otázka liší od I377 a I378** (napsáno před čísly, na upozornění původní agentky kola). I377 a I378 hledaly jednu informaci na řádek ve stavu kola (čtvrtina, půlka, prstenec, otočení disku na řádek; I378 s kontrolou bez síly) a četly po paprsku. Tady není žádné kolo ani čtení po paprsku: měří se jen text, a to, kterou POZICI rámu slova řádek drží, ne které místo kola. Nevracím ani „znak = nastavení jednoho disku pro jeden řádek“ (I277, I245, I340), ani to, že řádky se stejným znakem sdílejí méně kusů (T158, I72).

Proč je to otázka: „nastavení řádku, které se mění pomalu“ vychází ze tří stran: I388 (drift po řádku), I390 (další řádek bližší než ostatní řádky stránky, z +6,9) a I382 (délka běhu `e` jde v B se stránkou a řádkem). Jeho věty: 24. 11.: „ty polozky sloupce 66 jsou docela zajimavy, ptze skoro urcite jsou nastaveni kola, takze ti rikaj neco co se nastavuje a kde se sifruje“; 11. 11.: „asi meni nastaveni po kazdym radku“.

**Pozice slova** (jednotky kanonu; slovo bez vysokého znaku se u pozic vysokého znaku nepočítá):

- `start`: první jednotka;
- `prefix`: jednotky před vysokým znakem v prvních třech jednotkách (`o`, `y`, `qo`, nic, …);
- `gallows`: ten vysoký znak (`k t p f` a lavice `ckh cth cph cfh`);
- `erun`: počet `e` hned za ním (0 až 3+);
- `chsh`: které z `ch`/`sh` slovo má;
- `ending`: poslední jednotka.

**Kontrola napřed (bod 4, povinná).** Zasazený text drží šibenici `k`/`t` podle skrytého nastavení řádku, které se mezi řádky překlápí. Najde se takto:

| síla h | (1) nalezeno | (2) nalezeno | drženo šibenice (rozpětí 10 zasazení) | při řádcích zalomených jinde |
|---|---|---|---|---|
| 0,1 | 2 z 10 | 0 z 10 | +0,005 (−0,004 až +0,014) | +0,005 |
| 0,2 | 10 z 10 | 1 z 10 | +0,021 (+0,015 až +0,025) | +0,015 |
| 0,3 | 10 z 10 | 8 z 10 | +0,046 (+0,038 až +0,055) | +0,033 |
| 0,5 | 10 z 10 | 10 z 10 | +0,116 (+0,110 až +0,125) | +0,087 |
| 0,8 | 10 z 10 | 10 z 10 | +0,303 (+0,296 až +0,311) | +0,229 |

Při síle 0,8 je držena jen šibenice (+0,311, ostatní pozice −0,005 až +0,001); text bez zasazení dá všude −0,004 až +0,001. Rukopisné držení šibenice (+0,070) leží mezi silou 0,3 a 0,5, tedy tam, kde kontrola najde (1) 10 z 10 a (2) 8 až 10 z 10. **Mez:** řádky zalomené jinde nechají i u zasazení, které drží právě řádek, 75 až 76 % držení. Tahle nula tedy řádek od úseku textu délky řádku skoro neodliší (rukopis nechá 85 %).

**(1) Které pozice řádek drží** (`line_centre_run.txt`, drženo a z proti slovům rozdaným ve stránce):

| text | start | prefix | gallows | erun | chsh | ending |
|---|---|---|---|---|---|---|
| jeho 4 stránky | +0,023 (+4,7) | +0,029 (+2,4) | +0,104 (+5,0) | +0,028 (+0,9) | +0,031 (+3,2) | +0,023 (+3,0) |
| ZL ruka 1 | +0,010 | +0,010 | +0,067 (+8,4) | +0,085 (+7,4) | +0,020 | +0,015 |
| ZL ruka 2 | +0,003 | +0,022 | +0,059 (+8,3) | +0,091 (+9,3) | +0,016 | +0,005 |
| ZL ruka 3 | +0,010 | +0,029 | +0,075 (+12,2) | +0,080 (+11,9) | +0,029 | +0,008 |
| ZL celé | +0,008 (+9,2) | +0,022 (+9,0) | +0,070 (+18,7) | +0,081 (+15,7) | +0,021 (+9,4) | +0,009 (+9,0) |
| ZL rozříznuté po `l` | +0,007 | +0,027 | +0,068 (+18,9) | +0,084 (+17,2) | +0,020 | +0,006 |

**Verdikt (1): platí.** Nastavení řádku je vysoký znak (`k`/`t`/`p`/`f`) a délka běhu `e` za ním: v řádku mají 7× až 10× víc nad stránkou než první jednotka a koncovka, ve všech třech rukou a i po rozříznutí po `l`. Volba před vysokým znakem a `ch`/`sh` drží slabě (+0,02). První jednotka a koncovka skoro nedrží; ty patří obsahu a švu. Meze: držení je podíl shod, ne bity; nula řádků zalomených jinde řádek od úseku neodliší; jeho čtyři stránky drží hlavně vysoký znak (+0,104, z +5,0).

**(2) Jak se střed mění** (shoda modu pozice mezi řádky; ZL celé):

| odstup | start | prefix | gallows | erun | chsh | ending | vzdálenost středů |
|---|---|---|---|---|---|---|---|
| 1 | 0,278 | 0,321 | 0,509 | 0,693 | 0,698 | 0,534 | 2,65 |
| 2 | 0,281 | 0,333 | 0,487 | 0,685 | 0,687 | 0,543 | 2,71 |
| 3 | 0,274 | 0,320 | 0,486 | 0,679 | 0,681 | 0,526 | 2,73 |
| 5 | 0,260 | 0,309 | 0,482 | 0,674 | 0,683 | 0,532 | 2,78 |
| řádky v jiném pořadí | 0,259 | 0,304 | 0,471 | 0,669 | 0,676 | 0,518 | 2,80 ± 0,01 |
| přes hranici odstavce | 0,214 | 0,266 | 0,383 | 0,686 | 0,626 | 0,521 | 3,07 |
| uvnitř odstavce | 0,288 | 0,330 | 0,528 | 0,694 | 0,709 | 0,536 | 2,59 |

- Odstup 1 proti řádkům v jiném pořadí (`lag_z_run.txt`): vysoký znak z +9,0, běh `e` +5,2, koncovka +4,5, `ch`/`sh` +3,5, volba +3,1, první jednotka +2,9. Na jeho stránkách nic (z −1,2 až +1,8), na to tam není síla.
- **Drift bez návratu:** shoda klesá s odstupem plynule (0,509 → 0,487 → 0,486 → 0,482) k náhodné úrovni 0,471. Odstup 2 není nad odstupem 1, takže nic se nevrací ani neopakuje.
- **Na hranici odstavce skok:** shoda vysokého znaku 0,383, pod náhodnou úrovní; vzdálenost středů 3,07 proti 2,59 uvnitř a 2,80 náhodně. Totéž v rukou 1, 2 i 3.
- **Pohyb středového slova o jednu editaci** (509 případů na ZL) mění nejčastěji první jednotku (219) a koncovku (165), vysoký znak a běh `e` jen 102 a 102. Středové slovo se tedy hýbe v obsahu, ne v nastavení; nastavení driftuje v modech, ne krokem jedné pozice středového slova.

**Verdikt (2): platí na ZL, slabě.** To, co řádek drží (vysoký znak, běh `e`), se od řádku k řádku mění pomalu, driftem bez návratu a bez periody, a na hranici odstavce skočí. Meze: kontrola má při síle rukopisu 8 až 10 z 10; jeho čtyři stránky na to sílu nemají; zda je to drift jednoho nastavení, nebo pomalu se měnící slovník, míra nerozliší.

**(3) Proti sloupci** (f66r 32 řádků po pořadí, 30 geometricky; f49v 26 řádků, z toho 4 se znakem, který kanon přečte prázdně):

| | f66r po pořadí | f66r geometricky | f49v |
|---|---|---|---|
| (a) stejný znak → víc shodných modů | −0,051 (stejně nebo níž 0,108) | −0,076 (0,078) | −0,019 (0,42) |
| (b) stejný znak → stejná změna | −0,020 (stejně nebo výš 0,62) | −0,018 (0,48) | +0,048 (0,17) |
| (b) krok znaku po řadě × vzdálenost středů, r | +0,366 (stejně nebo výš 0,060) | +0,331 (0,101) | +0,161 (0,28) |
| (c) zvláštní znak (169, `x`, 172, 195) → menší změna | −0,053 (stejně nebo výš 0,62) | +0,181 (0,40) | nedefinováno |

**Verdikt (3): ne pro (a), (b) a (c); otevřené pro krok po řadě.** Řádky se stejným znakem nemají podobnější střed (spíš méně, jako T158), nemají stejnou změnu a zvláštní znaky nejsou „pokračuj“. Krok znaku po řadě sedmnácti jde s velikostí změny středu kladně v obou přiřazeních f66r (r +0,37 a +0,33, p 0,06 a 0,10; stejně nebo výš v 0,060 a 0,101 losů), na f49v slaběji (+0,16). Na 30 řádcích je to stopa, ne nález.

**(5) Ukázka `f66r.50` až `.56`** (jeho čtení; v hranatých závorkách znak sloupce po pořadí / geometricky):

| řádek | znak | střed | volba | vysoký znak | běh `e` | `ch`/`sh` | koncovka | změna proti řádku nad |
|---|---|---|---|---|---|---|---|---|
| `f66r.50` | y / y | `opchedy` | `o` | `p` | 0 | `ch` | `y` | |
| `f66r.51` | o / o | `okedy` | `qo` | `k` | 1 | žádné | `y` | start, volba `o`>`qo`, `p`>`k`, běh 0>1, `ch`>žádné |
| `f66r.52` | s / s | `chedy` | `y` | `k` | 0 | `ch` | `y` | start, volba `qo`>`y`, běh 1>0, `ch` |
| `f66r.53` | sh / sh | `chedy` | `qo` | `t` | 1 | žádné | `y` | start, volba `y`>`qo`, `k`>`t`, běh 0>1 |
| `f66r.54` | y / y | `qokeody` | `qo` | `k` | 1 | žádné | `y` | jen `t`>`k` |
| `f66r.55` | d / d | `okeody` | `y` | `k` | 0 | žádné | `y` | start, volba `qo`>`y`, běh 1>0 |
| `f66r.56` | o / o | `sheodaiin` | `o` | `k` | 0 | `sh` | `aiin` | start, volba, `sh`, koncovka |

**Anomálie a nová hypotéza.** Na `f66r.51` až `.55` se volba před vysokým znakem a délka běhu `e` překlápějí spolu: `qo` jde s během 1, `y` s během 0 (`qo`/1, `y`/0, `qo`/1, `qo`/1, `y`/0). Hypotéza: volba `qo`/`y` a délka běhu `e` jsou jedno nastavení řádku, ne dvě. Zkouška: na ZL tabulka modů volby × modů běhu po řádcích proti řádkům stránky v jiném pořadí. Pokud drží, je nastavení řádku dvojice (vysoký znak, `qo`+běh / `y`+bez běhu) a obsah je zbytek slova.

## Řádek, nebo úsek? A stav, záměna, přechody (druhý krok)

Zadání agentky kola přes koordinátorku: rozhodnout jednotku dřív než počet stavů. Úvaha agentky kola (nezměřená): volná volba, kterou zároveň drží řádek, je tvar klíče řádku. Předpovědi jsou ve výpisech před čísly.

**Jednotka** (`line_unit_run.txt`). Míra: dvě slova téže stránky, d slov od sebe (d 1 až 10); shoda hodnoty pozice nad shodou vlastní stránky dvojice, zvlášť když stojí v jednom řádku, přes hranici řádku a přes hranici odstavce, při stejném d. Řádek je jednotka, když je při stejné vzdálenosti shoda v řádku vyšší než přes hranici. Kontroly na slovech ZL rozdaných ve stránce: (i) nastavení šibenice `k`/`t` po řádcích (síla 0,4, překlopení 0,3 na řádek), (ii) drift téhož nastavení po slovech bez ohledu na řádky (překlopení 0,3 / 8,5 na slovo, stejná délka úseku), (iii) bez zasazení.

| v řádku minus přes hranici řádku | všechna slova | bez prvního a posledního slova řádku |
|---|---|---|
| kontrola (i) nastavení po řádcích | +0,046 (z +10,3) | +0,052 (z +7,4) |
| kontrola (ii) drift po slovech | +0,011 (z +2,4) | +0,019 (z +2,7) |
| kontrola (iii) bez zasazení | +0,003 (z +0,8) | +0,012 (z +1,6) |
| ZL vysoký znak | −0,005 (z −1,1) | +0,005 (z +0,7) |
| ZL běh `e` | +0,021 (z +4,7) | −0,006 (z −0,8) |
| ruce 1 / 2 / 3, vysoký znak | +0,004 / −0,007 / −0,015 | +0,000 / −0,004 / +0,010 |
| ruce 1 / 2 / 3, běh `e` | +0,019 / +0,016 / +0,029 | +0,014 / −0,015 / −0,011 |

- Hranice odstavce (přes hranici řádku minus přes hranici odstavce, vysoký znak): ZL +0,108 (z +18,0), bez krajních slov +0,056 (z +6,5); kontroly +0,000 až +0,011. U běhu `e` hranice odstavce nic (+0,009, z +1,1).
- Dvě poučení z míry: (a) srovnání proti průměrné stránce bylo zkreslené (dvojice daleko od sebe v jednom řádku pocházejí ze stránek s dlouhými řádky; i rozdaný text dal u běhu −0,033, z −7,4), proto se měří proti vlastní stránce dvojice; (b) krajní slova řádku mají vlastní vysoké znaky a běhy (I255, I208): „řádek drží běh“ (+0,021) dělala krajní slova, bez nich nic.

**Verdikt jednotky: platí „úsek“, ne „řádek“** (kontrola rozliší: řádkové zasazení +0,05, z 7 až 10; drift +0,01 až +0,02). Co drží vysoký znak a běh `e`, je úsek textu, který se mění pomalu bez ohledu na hranici řádku a na hranici odstavce se přeruší. „Nastavení řádku“ je pro to špatné jméno; je to pomalu se měnící slovník / drift přes text s předělem na odstavci. Mez: drift po slovech dává v kontrole sám +0,01 až +0,02 (rukopis +0,005), takže malé řádkové nastavení pod tuhle úroveň míra nevylučuje.

**(1) `qo`/`y` + běh = jedno nastavení?** (`line_state_run.txt`, bez prvních slov `line_unit_run.txt`; vzájemná informace modů po řádcích nad mody běhu rozdanými mezi řádky stránky):

- ZL −0,0017 (z −0,9), bez prvních slov −0,0025 (z −1,2); A −1,5, B −0,2; ruce −1,0 / 0,0 / −0,9.
- Na jeho čtyřech stránkách bez prvních slov +0,052 (z +3,0), ale ze 45 řádků, z toho dva `y`/1.
- **Verdikt (1): ne na ZL** (popis s nulou; to, co mělo pět řádků f66r, se na 1 600 řádcích nevrátí).
- Navíc `qo`/`y` × vysoký znak: nad rozdané mody řádků +0,0115 (z +5,0), nad slova rozdaná ve stránce jen +0,0041: to je vazba uvnitř slova (`qo` před `k`), ne nastavení.

**(2) Kolik stavů.** Směs součinů multinomií (vysoký znak, běh, volba, `ch`/`sh`) na polovině stránek, věrohodnost na druhé polovině.

- Nejlepší K: ZL 17, A 8, B 17, ruce 6 / 8 / 8.
- Kontroly ale ukazují, že metoda počet nevrací: slova rozdaná ve stránce (žádné stavy řádku) → K 17; zasazené 2 stavy → K 17 (síla 0,3) a 8 (0,5); 4 stavy → 17; 17 stavů → 17. Roste i s rozdíly mezi stránkami.
- **Verdikt (2): nerozhodnuto, metoda nemá rozlišení.** Navíc jednotkou není řádek, takže počet stavů řádku podle pokynu nesoudím. Zisk rukopisu nad rozdaným textem (vynechaná věrohodnost K 1 → 17: +0,68 proti +0,27 na řádek) říká jen, že řádky nejsou ze slov stránky rozdaných naslepo.

**(3) Záměna?** Každý řádek prohozením `k`↔`t` a běhů 1↔2 srovnaný na rozdělení své stránky.

- ZL: typy 7 095 → 7 136; s prohozením podle jiného řádku 7 159 ± 11, náhodně 7 204 ± 5; opakování typů mezi řádky 0,438 → 0,442 (jiný řádek 0,433, náhodně 0,427).
- **Kontrola neprošla:** text, jehož řádky skrytým bitem prohazují `k`↔`t`, po srovnání typy neztratil (7 143 → 7 184, stejně jako bez zasazení +43). Opakování jen trochu stouplo (0,434 → 0,444), protože prohození běhů 1↔2 vyrábí nové typy.
- **Verdikt (3): nerozhodnuto, kontrola neprošla.** Rukopis se proto nesoudí.

**(4) Přechody** (stavy K 17 z (2), jen jako popis).

- Sousední řádek drží stav 0,182 proti 0,162 ± 0,005 v jiném pořadí (z +3,8); rozdaný text 0,215 proti 0,211 (z +0,8).
- Prvním řádkům odstavce patří nejčastější stav v 0,195 proti 0,145 ve všech řádcích: žádný tvrdý reset do jednoho stavu, ale hranice odstavce je skutečná (vysoký znak +0,056, z +6,5 bez krajních slov, viz Jednotka).
- Sloupec s novým popisem: krok znaku po řadě × vzdálenost podílů sousedních řádků r +0,135 (f66r po pořadí, stejně nebo výš 0,28), −0,108 (geometricky, 0,66), +0,143 (f49v, 0,30). Dřívější stopa r +0,33 až +0,37 se s novou mírou nevrátila.
- Aby r 0,35 rozhodlo, je potřeba 32 dvojic sousedních řádků se znakem na řadě (p 0,05 oboustranně), 53 (p 0,01) a 62 pro 80% sílu; f66r jich má pod 30.
- **Verdikt (4): slabé.** Pomalý drift stavu ano (z +3,8), reset do jednoho stavu na odstavci ne, ale předěl ano; sloupec nic a na rozhodnutí je málo řádků.

**(5) Ukázka** (`line_state_run.txt`, srovnání jen k ilustraci, protože (3) neprošla):

- Stav (K 17): `f66r.50` 12, `.51` 6, `.52` 14, `.53` 13, `.54` 6, `.55` 14, `.56` 8.
- Řádky `.51` a `.54` jsou ve stejném stavu (8× `k`, `qo` 4 a 5), stejně `.52` a `.55`. Střídání 6, 14, 13, 6, 14 se kryje se střídáním `qo`/`y` z prvního kroku.
- Srovnání přepíše `f66r.53` `qotedy … qotey kolar` na `qokedy … qokey tolar` (prohozené `k`↔`t`) a v `f66r.52` zkrátí `qokees` na `qokes`.

**Osy rozhodnuté mnou:**
- vzdálenosti 1 až 10 slov;
- shoda nad vlastní stránkou;
- krajní slova ven jako druhé čtení;
- zasazení síla 0,4 a překlopení 0,3 na řádek, drift se stejnou délkou úseku;
- vektor řádku (`k t p f`, běh 0 až 3+, `qo o y` / nic / jiné, `ch`/`sh`);
- K 1, 2, 3, 4, 6, 8, 17;
- dělení stránek na sudé a liché;
- záměna jen `k`↔`t` a běh 1↔2;
- vzdálenost stavů jako L1 podílů.

**Nová hypotéza z anomálie.** Šibenice se přes hranici řádku nepřeruší, ale přes hranici odstavce ano (+0,056 až +0,108). Odstavec je tedy jednotka nastavení a uvnitř něj se nastavení pomalu mění po slovech, ne po řádcích. Zkouška: shoda vysokého znaku podle vzdálenosti od začátku odstavce ve slovech (ne v řádcích), a zda první slova odstavce (znak navíc `p`/`f`, I255) předpovídají vysoký znak zbytku odstavce víc, než dá stránka.

**Soubory.** `line_centre_run.txt` (body 1 až 5 a síla), `lag_z_run.txt` (z odstupu 1 po pozicích), `line_unit_run.txt` (řádek, nebo úsek; bod 1 bez prvních slov), `line_state_run.txt` (jedno nastavení, stavy, záměna, přechody, ukázka). Běh: Run from data/: `PYTHONPATH=../scripts python3 ../workbench/b0/2026-11-24_meze/meze_line_centre.py`, jedno vlákno, ~6 min.
