# 2026-12-04 f57r_two_knobs

```toml
jmeno = "f57r_two_knobs"
datum = 2026-12-04
co = "První odstavec f57r má znak (běh `e` + (`o`) + `d`) u 15 slov ze 41 a všech 15 s `o`. Dvě čtení: odstavec je psaný jako jazyk A, nebo je to B, kde se pohnul jeden ze dvou knoflíků (hustota znaku; `o` ve znaku). Pohled bez verdiktu: slova obou odstavců f57r vedle počtů v A a v B, a oba podíly vedle sebe po složkách, rukou, stránkách a odstavcích."
otazka = "Jsou slova prvního odstavce f57r běžná slova A, nebo v A skoro nejsou a jejich dvojčata bez `o` jsou běžná slova B? A je kombinace hustoty nad 0,25 a `o` nad 0,6 v knize jediná?"
mira = "Znak z `paragraph_common.sign_of` (2026-12-04_odstavec_o). Hustota = slova se znakem / slova. Podíl `o` = slova se znakem a s `o` / slova se znakem. Počet slova v A a v B: celé slovo (jednotky prvního čtení), bez f57r. Dvojče: slovo, kterému se `o` posledního místa znaku vyjme, nebo vloží."
nula = "Žádná."
kontrola = "Žádná: nic se neregistruje a z žádného čísla se nedělá závěr."
skript = "workbench/b0/2026-12-04_knofliky/two_knobs.py (části show a table); znak a odstavce z workbench/b0/2026-12-04_odstavec_o/paragraph_common.py"
commit = "viz git log"
verdikt = "Bez verdiktu (pohled). Ukázka podporuje obě čtení zároveň a tím je nerozliší: slova prvního odstavce jsou v A (28 ze 41 je na tisíc slov častějších v A než v B) a jejich dvojčata bez `o` jsou běžná slova B (12 z 15). Kombinace není jediná: stejnou má odstavec f88v.15 až .20 v jazyce A (ruka 1) a těsněji f105r.14 až .16 v B (ruka 3)."
vysledek = "A 11 321 slov, B bez f57r 23 092. První odstavec: 41 slov, častější v A 28, v B 6, nikde 7; z 15 slov se znakem častější v A 11, v B 1, nikde 3; dvojčata bez `o`: v B 12, nikde 3, v A žádné. Druhý odstavec: 46 slov, v A 12, v B 23, nikde 11. Oba podíly nahoře (hustota nad 0,25 a `o` nad 0,6) z 40 složek, 107 stránek a 242 odstavců: f57r.1 až .5 (0,37 a 1,00), f88v.15 až .20 (0,30 a 0,93; A), f105r.14 až .16 (0,29 a 0,67). Těsně pod: stránka f88v (0,19 a 0,88), f102v1.19 až .24 (0,24 a 1,00; A), f87r.1 až .10 (0,18 a 0,92; A), f85r1.11 až .16 (0,16 a 0,60)."
fakta = ["I418"]
soubory = ["show_run.txt", "table_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (worktree knofliky_1204), 4. 12. 2026"
```

> !! Pohled bez verdiktu. Nic tu není registrované, žádná nula, žádné p. f57r je stránka vybraná podle toho, co ukázala.

**Odkud to je.** [`2026-12-04_e_o_d_by_paragraph`](../2026-12-04_e_o_d_by_paragraph/README.md): první odstavec f57r (ř. 1 až 5) má znak u 15 slov ze 41 a všech 15 s `o`, druhý (ř. 6 až 11) 2 ze 17. V B má znak 22,7 % slov a `o` v něm 9 %; v A znak 2,8 % slov a `o` v něm 89 %. f57r je ze ZL.

**Dvě čtení.**

- „Text A“: první odstavec je psaný jako jazyk A, jeho slova jsou běžná slova A.
- „B s jedním knoflíkem“: dva knoflíky jdou od sebe (hustota `d` za `e`; `o` za `e`) a na f57r se mezi odstavci pohnul jen jeden. Slova prvního odstavce v A skoro nejsou a jejich dvojčata bez `o` jsou běžná slova B.

## (a) Ukázka (`show_run.txt`)

Počty celých slov mimo f57r: **A 11 321 slov, B 23 092 slov**. Jeden výskyt je v A 0,088 na tisíc, v B 0,043 na tisíc; stejný počet v obou tedy znamená dvakrát častější v A. `[o]` = znak s `o`, `[-]` = znak bez `o`; dvojče je slovo s `o` vyjmutým (první odstavec) nebo vloženým (druhý). Poslední sloupec: kde je slovo častější na tisíc slov (dvojče v závorce).

První odstavec, f57r.1 až .5 (41 slov, 15 se znakem, všech 15 s `o`):

```
řádek     slovo             A     B  dvojče            A     B  častější v
f57r.1    poeeockhey        0     0                             nikde
f57r.1    odain             3    12                             B
f57r.1    cheop             0     1                             B
f57r.1    sheody[o]        14    26  shedy             2   420  A (dvojče: B)
f57r.1    shocfhey          0     0                             nikde
f57r.1    dy              123   110                             A
f57r.1    sheep             0     0                             nikde
f57r.1    sheody[o]        14    26  shedy             2   420  A (dvojče: B)
f57r.1    eodam[o]          0     0  edam              0     0  nikde (dvojče: nikde)

f57r.2    daiir             9     5                             A
f57r.2    air               8    49                             B
f57r.2    chety             7    13                             A
f57r.2    cheo             26    41                             A
f57r.2    ckhy             27     6                             A
f57r.2    chockhy          12     6                             A
f57r.2    cheotey           1     0                             A
f57r.2    sh               10     7                             A
f57r.2    kchey            12     8                             A
f57r.2    s               197    99                             A
f57r.2    odaiin           29    28                             A
f57r.2    shey             59   200                             B

f57r.3    qokeeody[o]       3    11  qokeedy           0   306  B (dvojče: B)
f57r.3    cheooky           0     0                             nikde
f57r.3    qokeody[o]       17    13  qokedy            1   275  A (dvojče: B)
f57r.3    sheey            42    97                             B
f57r.3    okeody[o]         7    14  okedy             0   109  A (dvojče: B)
f57r.3    cheody[o]        27    50  chedy             1   490  A (dvojče: B)
f57r.3    cheeody[o]        4     8  cheedy            3    54  A (dvojče: B)
f57r.3    cheekeody[o]      0     0  cheekedy          0     0  nikde (dvojče: nikde)

f57r.4    dchos             1     1                             A
f57r.4    cheocthy          1     2                             A
f57r.4    cheody[o]        27    50  chedy             1   490  A (dvojče: B)
f57r.4    qoteeody[o]       1     2  qoteedy           0    76  A (dvojče: B)
f57r.4    octhody           2     0                             A
f57r.4    okeeody[o]        3     6  okeedy            2   103  A (dvojče: B)
f57r.4    chteody[o]        0     0  chtedy            0     2  nikde (dvojče: B)
f57r.4    cheody[o]        27    50  chedy             1   490  A (dvojče: B)
f57r.4    s               197    99                             A

f57r.5    qokcho            6     4                             A
f57r.5    daiin           498   305                             A
f57r.5    cheeodam[o]       1     0  cheedam           0     0  A (dvojče: nikde)

slova podle toho, kde jsou častější na tisíc: A 28, B 6, nikde 7
slova se znakem: A 11, B 1, nikde 3
jejich dvojčata: A 0, B 12, nikde 3
```

Druhý odstavec, f57r.6 až .11 (46 slov, 17 se znakem, 2 s `o`):

```
řádek     slovo             A     B  dvojče            A     B  častější v
f57r.6    tcheodal[o]       1     0  tchedal           0     1  A (dvojče: B)
f57r.6    okam              5    23                             B
f57r.6    chckhey           5    31                             B
f57r.6    okchdy            0    16                             B
f57r.6    doctho            0     0                             nikde
f57r.6    opchey            5    21                             B
f57r.6    dy              123   110                             A
f57r.6    kedaiin[-]        0     0  keodaiin          1     2  nikde (dvojče: A)
f57r.6    oforam            0     0                             nikde

f57r.7    daiis             1     1                             A
f57r.7    sheedy[-]         1    79  sheeody           2     1  B (dvojče: A)
f57r.7    qokeedy[-]        0   306  qokeeody          3    11  B (dvojče: B)
f57r.7    chetey            0     3                             B
f57r.7    oteeod[o]         1     0  oteed             0     6  A (dvojče: B)
f57r.7    shekey            1     2                             A
f57r.7    tedy[-]           0    39  teody             3     5  B (dvojče: A)
f57r.7    okaldg            0     0                             nikde

f57r.8    tair              1    10                             B
f57r.8    sheedy[-]         1    79  sheeody           2     1  B (dvojče: A)
f57r.8    ochedy[-]         0     8  ocheody           0     0  B (dvojče: nikde)
f57r.8    ckhhhdy[-]        0     0  ckheeody          1     0  nikde (dvojče: A)
f57r.8    okchy            13    10                             A
f57r.8    chedy[-]          1   490  cheody           27    50  B (dvojče: A)
f57r.8    dal              79   126                             A
f57r.8    qokedam[-]        0     1  qokeodam          0     0  B (dvojče: nikde)

f57r.9    adair             0     0                             nikde
f57r.9    sheeo             1     8                             B
f57r.9    ckhy             27     6                             A
f57r.9    sar              16    50                             B
f57r.9    al               27   184                             B
f57r.9    daiidy            4     3                             A
f57r.9    dcheckhey         0     0                             nikde
f57r.9    daiin           498   305                             A
f57r.9    chedy[-]          1   490  cheody           27    50  B (dvojče: A)
f57r.9    cthedy[-]         1    11  ctheody           6     0  B (dvojče: A)

f57r.10   qoetchey          0     0                             nikde
f57r.10   kedy[-]           0    46  keody             4    14  B (dvojče: B)
f57r.10   shedaiin[-]       1     8  sheodaiin         1     3  B (dvojče: B)
f57r.10   s               197    99                             A
f57r.10   cheos            14    19                             A
f57r.10   ykeos             0     1                             B
f57r.10   qcthhy            0     3                             B
f57r.10   tcfhy             0     0                             nikde

f57r.11   dshedy[-]         0    31  dsheody           1     1  B (dvojče: A)
f57r.11   ctechy            0     0                             nikde
f57r.11   cphedam[-]        0     0  cpheodam          0     0  nikde (dvojče: nikde)

slova podle toho, kde jsou častější na tisíc: A 12, B 23, nikde 11
slova se znakem: A 2, B 12, nikde 3
jejich dvojčata: A 9, B 5, nikde 3
```

**Věta slovy.** Ukázka nerozhodne: slova prvního odstavce jsou slova, která jazyk A má (**28 ze 41 je na tisíc slov v A častějších než v B**, 6 v B, 7 není nikde; ze slov se znakem 11 z 15), takže předpověď „v A skoro nejsou“ neplatí, a zároveň jsou jejich dvojčata bez `o` nejběžnější slova B (`chedy` 490, `shedy` 420, `qokeedy` 306, `qokedy` 275; 12 z 15), takže platí druhá půlka čtení „B s jedním knoflíkem“. Obě čtení tu říkají totéž jinými slovy.

- Slova se znakem jsou v A častější jen těsně: `cheody` 27 v A je 2,4 na tisíc proti 50 v B = 2,2 na tisíc, `sheody` 1,2 proti 1,1; zřetelně jen `qokeody` (1,5 proti 0,6). V absolutních počtech je všech těch slov víc v B.
- Stranu A drží hlavně slova BEZ znaku na řádku 2 a 4: `ckhy` 27 : 6, `chockhy` 12 : 6, `kchey` 12 : 8, `s` 197 : 99, `daiin` 498 : 305, `octhody` 2 : 0. Druhý odstavec je má obráceně (`okchdy` 0 : 16, `chckhey` 5 : 31, `al` 27 : 184, `sar` 16 : 50).
- Druhý odstavec je zrcadlo: 23 slov ze 46 častějších v B, a dvojčata jeho slov (s vloženým `o`) jsou z devíti případů častější v A.

## (b) Dva podíly vedle sebe (`table_run.txt`)

Sloupce: slova, se znakem, hustota (znak / slova), s `o`, podíl `o` (s `o` / znak).

| jazyk | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|
| A | 11 321 | 318 | 0,028 | 284 | 0,893 |
| B | 23 179 | 5 264 | 0,227 | 473 | 0,090 |
| bez jazyka | 550 | 37 | 0,067 | 25 | 0,676 |

| ruka, jazyk | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|
| 1 A | 10 573 | 302 | 0,029 | 275 | 0,911 |
| 2 B | 10 843 | 2 572 | 0,237 | 100 | 0,039 |
| 3 A | 748 | 16 | 0,021 | 9 | 0,562 |
| 3 B | 10 967 | 2 324 | 0,212 | 280 | 0,120 |
| 3 bez jazyka | 45 | 9 | 0,200 | 4 | 0,444 |
| 4 B | 39 | 5 | 0,128 | 0 | 0,000 |
| 4 bez jazyka | 505 | 28 | 0,055 | 21 | 0,750 |
| 5 B | 869 | 252 | 0,290 | 76 | 0,302 |
| bez ruky, B | 461 | 111 | 0,241 | 17 | 0,153 |

| složka, ruka, jazyk | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|
| A, 1 A | 1 533 | 18 | 0,012 | 17 | 0,944 |
| B, 1 A | 1 051 | 5 | 0,005 | 5 | 1,000 |
| C, 1 A | 1 447 | 9 | 0,006 | 9 | 1,000 |
| D, 1 A | 884 | 12 | 0,014 | 9 | 0,750 |
| D, 2 B | 396 | 118 | 0,298 | 15 | 0,127 |
| E, 1 A | 603 | 1 | 0,002 | 1 | 1,000 |
| E, 2 B | 965 | 119 | 0,123 | 5 | 0,042 |
| F, 1 A | 766 | 1 | 0,001 | 1 | 1,000 |
| F, 2 B | 578 | 137 | 0,237 | 17 | 0,124 |
| F, 5 B | 379 | 122 | 0,322 | 23 | 0,189 |
| G, 1 A | 1 095 | 38 | 0,035 | 35 | 0,921 |
| G, 2 B | 422 | 48 | 0,114 | 9 | 0,188 |
| H, 3 A | 748 | 16 | 0,021 | 9 | 0,562 |
| H, 3 bez jazyka | 45 | 9 | 0,200 | 4 | 0,444 |
| H, 5 B | 490 | 130 | 0,265 | 53 | 0,408 |
| I, 4 bez jazyka | 368 | 28 | 0,076 | 21 | 0,750 |
| J, 4 bez jazyka | 137 | 0 | 0,000 | 0 | 0,000 |
| M, 2 B | 6 821 | 1 907 | 0,280 | 1 | 0,001 |
| O, 1 A | 1 387 | 106 | 0,076 | 91 | 0,858 |
| Q, 1 A | 381 | 31 | 0,081 | 31 | 1,000 |
| Q, 3 B | 535 | 73 | 0,136 | 6 | 0,082 |
| S, 1 A | 1 426 | 81 | 0,057 | 76 | 0,938 |
| T, 3 B | 10 432 | 2 251 | 0,216 | 274 | 0,122 |
| T, bez ruky, B | 461 | 111 | 0,241 | 17 | 0,153 |
| bez vazby (rozkládací listy), 2 B | 1 661 | 243 | 0,146 | 53 | 0,218 |
| bez vazby, 4 B | 39 | 5 | 0,128 | 0 | 0,000 |

Stránky ruky 5:

| stránka | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|
| f41r | 97 | 46 | 0,474 | 4 | 0,087 |
| f41v | 65 | 17 | 0,262 | 8 | 0,471 |
| f48r | 89 | 21 | 0,236 | 7 | 0,333 |
| f48v | 128 | 38 | 0,297 | 4 | 0,105 |
| f57r | 87 | 32 | 0,368 | 17 | 0,531 |
| f66r | 289 | 74 | 0,256 | 26 | 0,351 |
| f66v | 114 | 24 | 0,211 | 10 | 0,417 |

Odstavce šesti stránek:

| odstavec | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|
| f41r.1 až .5 | 47 | 16 | 0,340 | 0 | 0,000 |
| f41r.6 až .11 | 50 | 30 | 0,600 | 4 | 0,133 |
| f41v.2 až .8 | 65 | 17 | 0,262 | 8 | 0,471 |
| f48r.1 až .9 | 89 | 21 | 0,236 | 7 | 0,333 |
| f48v.1 až .6 | 73 | 20 | 0,274 | 2 | 0,100 |
| f48v.7 až .11 | 55 | 18 | 0,327 | 2 | 0,111 |
| **f57r.1 až .5** | 41 | 15 | 0,366 | 15 | 1,000 |
| f57r.6 až .11 | 46 | 17 | 0,370 | 2 | 0,118 |
| f66r.50 až .56 | 56 | 21 | 0,375 | 8 | 0,381 |
| f66r.57 až .62 | 56 | 9 | 0,161 | 3 | 0,333 |
| f66r.63 až .66 | 36 | 8 | 0,222 | 2 | 0,250 |
| f66r.67 až .69 | 30 | 5 | 0,167 | 3 | 0,600 |
| f66r.70 až .81 | 111 | 31 | 0,279 | 10 | 0,323 |

Na f57r je hustota v obou odstavcích stejná (0,366 a 0,370) a podíl `o` skočí z 1,00 na 0,12: mezi odstavci se pohnul jen jeden podíl. Že jdou oba od sebe i jinde, je vidět na složkách: složka M (ruka 2) má hustotu 0,28 a `o` 0,001; v A drží `o` 0,86 až 1,00 a hustota jde od 0,001 (složka F) po 0,08 (složky O, Q).

**Odpověď: není jediná.** Prohlédnuto 40 složek (po ruce a jazyce i celých) a 107 stránek s aspoň 100 slovy a 242 odstavců s aspoň 8 znaky.

Oba podíly nahoře (hustota nad 0,25 a `o` nad 0,6):

| místo | ruka, jazyk, složka | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|---|
| odstavec f57r.1 až .5 | 5 B, H | 41 | 15 | 0,366 | 15 | 1,000 |
| odstavec f88v.15 až .20 | 1 A, O | 46 | 14 | 0,304 | 13 | 0,929 |
| odstavec f105r.14 až .16 | 3 B, T | 31 | 9 | 0,290 | 6 | 0,667 |

Těsně pod (hustota nad 0,15 a `o` nad 0,5):

| místo | ruka, jazyk, složka | slova | znak | hustota | s `o` | podíl `o` |
|---|---|---|---|---|---|---|
| stránka f88v | 1 A, O | 131 | 25 | 0,191 | 22 | 0,880 |
| odstavec f102v1.19 až .24 | 1 A, S | 45 | 11 | 0,244 | 11 | 1,000 |
| odstavec f87r.1 až .10 | 1 A, O | 67 | 12 | 0,179 | 11 | 0,917 |
| odstavec f85r1.11 až .16 | 2 B, rozkládací list | 64 | 10 | 0,156 | 6 | 0,600 |

Žádná složka neprojde ani těsně; ze stránek jen f88v těsně. V jazyce B je první odstavec f57r jediný čistý (15 z 15); f105r.14 až .16 je smíšený odstavec na hraně obou prahů (6 z 9). Stejná kombinace jako na f57r leží v jazyce A, ve složkách O a S (ruka 1):

```
f88v.15 až .20, ruka 1, A
    f88v.15    kosholdy qotody opykey oldaiin qoteody[o] yfolaiin oraiin
    f88v.16    ysheod[o] sheo sheody[o] qokeody[o] qoky chees cheody[o] qokeody[o] dal
    f88v.17    qokeey qokeody[o] chor oteody[o] qockhol okol cheedy[-] qokody
    f88v.18    ykeeor chockhy otol cheeol cheody[o] qotody soteol chotam
    f88v.19    odaiin sheo ol qokeey olaiin cheody[o] chocthey oteody[o] dy
    f88v.20    sqokeodaiin[o] cheody[o] oteol cheockhy chody
f102v1.19 až .24, ruka 1, A
    f102v1.19  foidaiin dair or sheol okeeol qoteol oroikhey olkey
    f102v1.20  soiin shey qokeey qoeeol qokeody[o] sheody[o] qoeteey okeey dam
    f102v1.21  qoeeody[o] ychey okeody[o] deody[o] okody cheodaiin[o] cheody[o] ram
    f102v1.22  ykeeody[o] chodaiin qokeos cheol qool chsey oteody[o] okchy
    f102v1.23  ksheody[o] sho qokey sheody[o] qockhey olcheor odain okchody
    f102v1.24  ysaiin ckhey qoor cheol
f105r.14 až .16, ruka 3, B
    f105r.14   kesoar qoeeedy[-] keeody[o] dlls air shckhy oekeody[o] cheody[o] oeey qokeeody[o] sheo lkeey
    f105r.15   lksheey ol r aiin okeedy[-] olkeeody[o] lkaiin okeeol oteeol shod daiin aral
    f105r.16   yteody[o] oteeeos aiin odal oiir okeedy[-] oral
```

## Kde se to láme a nová hypotéza

- Čtení „B s jedním knoflíkem“ se láme na předpovědi „slova prvního odstavce v A skoro nejsou“: 11 z 15 slov se znakem v A je a na tisíc slov častěji než v B. Čtení „text A“ se láme na hustotě: A jako celek má znak u 2,8 % slov, první odstavec f57r u 37 %.
- Obojí zmizí u f88v.15 až .20: odstavec jazyka A s hustotou 0,30 a `o` 0,93, a jeho slova se znakem jsou slova prvního odstavce f57r: `qokeody` (3×), `cheody` (4×), `sheody`, `oteody` (2×), `qoteody` proti `qokeody`, `cheody` (3×), `sheody` (2×), `okeody`, `qoteeody` na f57r. Sedm z patnácti slov se znakem prvního odstavce f57r (`sheody` 2×, `qokeody`, `okeody`, `cheody` 3×) stojí doslova v f88v.15 až .20 nebo v f102v1.19 až .24.

> ?? Hypotéza stavitelky (z f88v.15 až .20, jen pohled): „jazyk“ není jedno přepnutí, jsou to (aspoň) dva knoflíky a první odstavec f57r stojí v témž nastavení jako odstavce konce A ve složkách O a S (f88v.15 až .20, f102v1.19 až .24, f87r.1 až .10): `o` za během `e` zapnuté jako v A, hustota `d` za `e` nahoře jako v B. Ruka 1 tam došla z druhé strany (z A zvedla hustotu: složky O, Q, S mají 0,06 až 0,08 proti 0,001 až 0,014 ve složkách A až F), ruka 5 na f57r z B zapnula `o`. Druhý odstavec f57r je pak týž text s `o` vypnutým, ne jiný jazyk.
>
> Zkouška, beze změny o odstavec dál: (1) okolí slov. Je-li f57r.1 až .5 totéž nastavení jako f88v.15 až .20, mají se shodnout i slova bez znaku: f88v má kolem `chor`, `qockhol`, `okol`, `oteol`, `cheeol`, `chody`, `qotody` (koncovky `-ol`, `-or`, `-ody` bez `e`), f57r.1 až .5 má `ckhy`, `chockhy`, `octhody`, `cheo`, ale žádné `-ol` ani `-or`. To je první místo, kde se hypotéza může zlomit: třetí knoflík (`-ol` / `-or`), který f88v má a f57r ne. (2) Sousední odstavce f88v (.1 až .14) a f102v1 (.1 až .18): mají-li hustotu jako zbytek A a `o` stejné, pohnula se tam mezi odstavci jen hustota, tedy druhý knoflík sám, zrcadlově k f57r. (3) Dvojčata: slova f88v.15 až .20 s vyjmutým `o` (`qokedy`, `chedy`, `shedy`, `otedy`) mají být běžná slova B stejně jako u f57r; `cheedy[-]` na f88v.17 je jediné slovo odstavce, které `o` nemá.

## Meze

- Pohled bez verdiktu; f57r i prahy (0,25 a 0,6; 0,15 a 0,5; 100 slov; 8 znaků) jsou ze zadání a z toho, co f57r ukázala.
- Počty slov jsou celá slova v prvním (kanonickém) čtení; všechny stránky kromě těch s jeho čtením jsou ZL. „Častější na tisíc“ u slov s počty 1 : 0 nebo 1 : 2 nic neváží (`cheotey`, `dchos`, `cheocthy`, `qoteeody`, `cheeodam`); slov s aspoň 5 výskyty v jednom z jazyků je v prvním odstavci 27 ze 41, z nich častějších v A 22.
- Složka je z proměnných stránek ZL; rozkládací listy vazbu nemají a jsou v řádku „bez vazby“.
- Odstavce jsou ty z `box.sources`; krátký úsek s `o` uvnitř dlouhého odstavce se ztratí.

## Jak to pustit

Z `data/`, jeden proces, každá část pár vteřin:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o
R=results/2026-12-04_f57r_two_knobs
W=../workbench/b0/2026-12-04_knofliky
~/voynich_venv/bin/python3 $W/two_knobs.py show > $R/show_run.txt
~/voynich_venv/bin/python3 $W/two_knobs.py table > $R/table_run.txt
```

**Soubory:** `show_run.txt` (oba odstavce f57r po řádcích, slovo a dvojče s počty v A a v B, souhrn podle strany), `table_run.txt` (oba podíly po jazyce, ruce, složce, stránkách ruky 5 a odstavcích šesti stránek; místa, kde jsou oba podíly nahoře nebo těsně pod, a jejich řádky).
