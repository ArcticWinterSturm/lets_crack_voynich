# 2026-12-09 end_sets_next_start

```toml
jmeno = "end_sets_next_start"
datum = 2026-12-09
co = "Popis s nulami: začátek slova jako stav po slově předchozím, řečený polohami na kole o dvou discích. Ukazatel stojí na položce vnitřního disku (prstence 3, 4), jejíž konec se právě dopsal, a položka prstence 1, která nad ní při natočení úseku leží, začne další slovo. Tabulka předpovědí pro všech 68 natočení, shoda s textem ve čtyřech mírách, šest nul s vlastním hledáním natočení, čtyři dvojice z I441, ukázka slovo po slovu, reprodukce předpovědi vnější čtenářky"
otazka = "Když se natočení zvolí tak, aby `oteeody` leželo pod `qokar` (po `-y` chodí `q-`), následují při TÉMŽ natočení po ostatních koncích (`-n`, `-l`, `-r`) kmeny těch položek prstence 1, které leží nad jejich položkami vnitřního disku, a to častěji než na kolech s rozdanými položkami?"
mira = "šev = dvojice sousedních slov řádku, kde konec slova i − 1 je konec položky vnitřního disku (nejdelší, `o` ponechané nebo vynechané) a začátek slova i je začátek položky prstence 1 (nejdelší); DRŽÍ, když položka začátku leží nad položkou konce (bod položky: začátek / střed / konec, ± půl místa řady). (a) podíl držících švů při jednom natočení pro ruku, naučeném na lichých stranách a hlášeném na sudých; (b) při nejlepším natočení každého odstavce; (c) totéž jen na švech bez `-y` → `q-`, a `bound`: natočení nalezené JEN na `-y` → `q-`, podíl ostatních švů držících při něm nad průměrem všech 68 natočení téhož kola; (d) podíl kladného přebytku tabulky poslední jednotka → první jednotka nad zamíchanými řádky, který leží na držících švech, minus podíl všech sousedů, kteří drží"
nula = "týmž kódem, každý los s vlastním hledáním natočení: kola `matched`, `slip`, `inner matched`, `inner slip` po 20 losech (u reprodukce čtenářky `slip` a `inner slip` po 50); `order` (vnitřní slova řádku v novém pořadí, okraje na místě) a `table` (švy knihy, klíče konců rozdané mezi sebou: každý konec dostane položky jiného konce) po 50 losech"
kontrola = "bez registrace, bez čtečky a bez zasazeného textu: popis s nulami. Testy `test_above_common.py` (15): natočení proti `box.wheel.two_discs`, „nad“ bez tolerance proti průsečíku `box.wheel.cut`, `oteeody` pod `qokar` při 63 až 65, klíče konců a začátků na slovech, míry na umělé tabulce, dva losy každé nuly se liší a týž los se opakuje"
skript = "workbench/b0/2026-12-09_lom/above_run.py, dodatek above_more.py (společné above_common.py, testy test_above_common.py; kolo box.wheel.two_discs a two_beats, nuly kol workbench/b0/2026-12-08_slozeni/beat_common.py, text a osa `clean` workbench/b0/2026-12-08_jednotky/unit_common.py, zamíchání řádků workbench/b0/2026-12-09_sev/seam_common.py)"
commit = "viz git log"
verdikt = "slabé: v podobě, jak byla hypotéza vyslovena (ukazatel na KONCI dopsané položky), ne; ostatní konce při natočení, které klade `y` pod `q`, drží stejně nebo hůř než na rozdaných kolech. S bodem na ZAČÁTKU položky (natočení 64 až 66) drží ostatní konce častěji než na rozdaných kolech v ruce 3 a po odstavcích i v ruce 2; rozdíl je malý (3 až 6 švů ze sta) a nesou ho hlavně `-n` / `-l` → `she-`. Je to jedna ze tří zkoušených podob bodu; čtečka se nestavěla"
vysledek = "očištěný text, 12 stran. Podoba „konec“ (vlastní): ruka 2 (a) 0,329, proti `matched` −0,053 (nad 2 z 20), `inner slip` −0,041 (0 z 20); `bound` po ruce −0,052 (−0,031, nad 2 z 20), po odstavcích −0,017 (−0,001, 9 z 20); ruka 3 (a) 0,292 (−0,027, 2 z 20), `bound` po odstavcích +0,011 (+0,017, 17 z 20). Podoba „začátek“: `bound` po odstavcích ruka 2 +0,031 (`matched` +0,038, 17 z 20; `slip` 18; `inner matched` +0,018, 17; `inner slip` +0,038, 20), ruka 3 +0,048 (+0,049, 19; 20; +0,038, 20; +0,054, 20); `bound` po ruce ruka 2 +0,006 (nad 8 až 16 z 20), ruka 3 +0,045 (16 až 20). Reprodukce čtenářky: 3 928 a 3 775 přechodů, po `-n` `ch-` 164 a `sh-` 132, po `-l` 284 a 214 (ruka 2): shodné"
fakta = ["I445"]
soubory = ["table_run.txt", "table_all_run.txt", "measure_run.txt", "carriers_run.txt", "pairs_run.txt", "show_run.txt", "reader_run.txt", "more_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev lom_1209), 12. 12. 2026"
```

**Odkud zadání.** RemoteFox 9. 12. 2026 14:00:51 na doporučení vnější čtenářky: „no dobre no“. Doporučení změřit je její. Hypotéza je stavitelky složené stavby (blok `> ??` na konci `data/results/2026-12-08_two_beats_two_pointers/README.md`), ne teze RemoteFoxe. Bod položky (začátek / střed / konec), tolerance, přiřazení konce a začátku slova položkám a všechny míry jsou osy stavitelky.

**Výsledek:** slabé. V podobě, jak byla hypotéza vyslovena (ukazatel stojí na konci položky, kterou dopsal), kolo ostatní konce nepředpovídá: při natočení, které klade konec `oteeody` pod `qokar` (60 až 62), drží švy bez `-y` → `q-` stejně nebo hůř než na kolech s rozdanými položkami (ruka 2 `bound` po ruce −0,052, pod 18 z 20 losů `inner slip`; ruka 3 −0,007, nad 11 z 20). S bodem na začátku položky (natočení 64 až 66, začátek `oteeody` pod `qokar`) drží ostatní konce častěji než na rozdaných kolech: po odstavcích v ruce 2 i 3 (+0,031 a +0,048 nad průměrem natočení, nad 17 až 20 z 20 losů každé nuly kol), po ruce jen v ruce 3 (+0,045, nad 16 až 20). Je to 3 až 6 švů ze sta a jedna ze tří podob bodu; podoba „střed“ leží v ruce 2 pod nulami.

**Meze:** jen kolo `12|34`, značka `drawn`; tři podoby bodu se zkoušely všechny a jedna vyšla, takže „nad 20 z 20“ u jedné z nich je slabší, než vypadá; konec slova se přiřazuje nejdelším koncem položky (`-edy` = `oteeody` bez `o`), při shodě všem položkám s tím koncem (konec `-y` má 9 položek, `-l` 11), začátek nejdelším začátkem položky prstence 1; slovo na `ch-`, `e-`, `t-` začátek na prstenci 1 nemá a jeho šev se nepočítá (15 až 23 % sousedů, v očištěném textu 19 až 23 %), takže míry mluví jen o zbylých čtyřech pětinách; první čtení slova z `box.sources` (na f66r čtení RemoteFoxe), lavice s vysokým znakem je znak mimo kolo; 20 losů na nulu kol, 50 na nuly textu; nula `order` má (d) nedefinované (zamíchaný text přebytek nemá); zasazený text nebyl, čtečka není.

## Co se měřilo

`above_common.py`. Při natočení `t` (značka vnitřního disku na místě `t` řady) leží bod vnitřní položky na svém nakresleném úhlu plus úhel natočení; „nad ním“ jsou položky prstence 1, jejichž oblouk je od něj do půl místa řady (2,65°). Šev drží, když některá položka začátku slova leží nad některou položkou konce slova před.

- **Konec slova:** nejdelší běh posledních znaků, který je koncem položky prstence 3 nebo 4 (`qokeedy` → `-eedy` = `oteeody` s vynechaným `o`; `daiin` → `daiin` na prstenci 3 dvakrát a konec `chedaiin`; `qokain` → `-in`; `qokal` → `-al` = `dal`, `deeodal`, `otodal`, `otal`). Konec má 99,5 % slov.
- **Začátek slova:** nejdelší běh prvních znaků, který je začátkem položky prstence 1 (`qokeedy` → `qok` = `qokar`; `okeedy` → `okee` = `okees`, `okeey`; `shedy` → `she` = `sher`). Prstenec 1 nemá položku na `ch`, `e` ani `t`.
- **Texty:** ruka 2 (f75r–f80v), ruka 3 (f103r–f108v), f57r + f88v + f66r (učí se f57r a f88v, hlásí f66r), celé ruce 1, 2, 3; syrový a očištěný text (osa `clean` z `unit_common.py`: `l`-slova rozříznutá, první řádek odstavce ven).

| text (očištěný) | sousedů v řádcích | s koncem i začátkem | z nich `-y` → `q-` |
|---|---|---|---|
| ruka 2 | 3 928 | 3 183 | 750 |
| ruka 3 | 3 775 | 2 912 | 469 |
| f57r + f88v + f66r | 398 | 293 | 42 |
| celá ruka 1 | 7 767 | 5 126 | 321 |
| celá ruka 2 | 9 103 | 7 273 | 1 344 |
| celá ruka 3 | 8 451 | 6 438 | 922 |

## 1. Tabulka předpovědí

`table_run.txt` (natočení 63 až 65 celá), `table_all_run.txt` (všech 68). Výřez pro natočení 65, položky, na které padá nejvíc konců knihy (počty konců ruka 2 / ruka 3):

| vnitřní položka | nad začátkem | nad středem | nad koncem | konce knihy |
|---|---|---|---|---|
| r4 `oteeody` | `qokar` | `okal okal` | `d o` | `-edy` 647 / 325, `-eedy` 232 / 165, `-dy` 135 / 88 |
| r3 `daiin` (první) | `k sher` | `sher` | `sher saiin` | `-in` 372 / 258, `-aiin` 177 / 412, `-daiin` 41 / 101 |
| r3 `daiin` (druhé) | `qokar` | `qokar` | `okal` | totéž |
| r3 `aiin` | `okal` | `okal` | `okal d` | `-in`, `-aiin` |
| r4 `aiin` | `saly` | `soeos` | `soeos vs` | `-in`, `-aiin` |
| r3 `chedaiin` | `ddal` | `yty` | `y` | `-in`, `-aiin`, `-daiin` |
| r3 `lkeeol` | `l m sos` | `sos okey` | `okey` | `-ol` 553 / 239, `-eol` 63 / 81 |
| r3 `dal` | `okeey` | `okeey` | `daram` | `-al` 168 / 221, `-dal` 48 / 25 |
| r3 `otal` | `okal d o` | `o l` | `shkeal` | `-al`, `-otal` 29 / 37 |
| r4 `otodal` | `karody` | `v` | `okeey` | `-al`, `-dal` |
| r3 `kedar` | `karody` | `v` | `r okeey` | `-ar` 146 / 228, `-dar` 36 / 24 |
| r4 `teodar` | `pchchy a` | `opaiin` | `dal` | `-ar`, `-dar` |
| r3 `tchor` | `r opaiin` | `opaiin` | `dal` | `-or` 143 / 120 |
| r3 `otey` | `sher saiin` | `saiin` | `v saiin` | `-ey` 366 / 452 |
| r3 `ofchey` | `v saly` | `saly` | `saly soeos` | `-ey`, `-chey` 117 / 117 |
| r4 `sheky` | `okeey daram` | `daram` | `qokar` | `-ky` 65 / 33 |

`oteeody` leží pod `qokar` začátkem při natočeních 64 až 66, středem při 62 a 63, koncem při 60 až 62. Při 63 až 65 je tedy „pod `qokar`“ začátek nebo střed položky, ne její konec; konec je při 65 už v mezeře mezi `d` a `o`.

## 2. a 3. Shoda s textem proti nulám

`measure_run.txt` (6 textů × syrový / očištěný × 3 podoby bodu). V buňkách nul: nakreslené kolo minus průměr nuly (nad kolika losy nakreslené kolo stojí). Očištěný text, 12 stran.

**Podoba „konec“ (ta, kterou hypotéza říká):**

| ruka, míra | nakreslené | `matched` | `slip` | `inner matched` | `inner slip` | `order` | `table` |
|---|---|---|---|---|---|---|---|
| 2 (a) ruka, natočení 60 | 0,329 | −0,053 (2) | −0,043 (1) | −0,051 (0) | −0,041 (0) | +0,041 (50) | +0,049 (45) |
| 2 (b) odstavec | 0,402 | −0,012 (5) | −0,009 (5) | −0,016 (0) | −0,010 (6) | +0,033 (50) | +0,074 (48) |
| 2 (c) ruka, bez `-y` → `q-` | 0,210 | −0,049 (4) | −0,050 (2) | −0,033 (3) | −0,048 (0) | −0,013 (5) | −0,020 (16) |
| 2 (c) `bound` po ruce | −0,052 | −0,036 (4) | −0,037 (2) | −0,024 (1) | −0,031 (2) | −0,035 (0) | −0,044 (2) |
| 2 (c) `bound` po odstavcích | −0,017 | −0,005 (8) | −0,005 (9) | +0,002 (12) | −0,001 (9) | −0,012 (0) | −0,011 (12) |
| 2 (d) šev | +0,042 | −0,004 (10) | 0,000 (10) | +0,002 (10) | −0,006 (8) | | +0,042 (49) |
| 3 (a) ruka, natočení 62 | 0,292 | −0,035 (4) | −0,029 (3) | −0,028 (3) | −0,027 (2) | +0,001 (22) | +0,081 (49) |
| 3 (b) odstavec | 0,447 | −0,001 (10) | +0,003 (11) | +0,001 (11) | +0,001 (9) | +0,015 (50) | +0,111 (50) |
| 3 (c) `bound` po ruce | −0,007 | −0,001 (8) | −0,007 (7) | +0,009 (11) | +0,004 (11) | 0,000 (25) | −0,002 (27) |
| 3 (c) `bound` po odstavcích | +0,011 | +0,015 (14) | +0,013 (15) | +0,024 (19) | +0,017 (17) | +0,011 (50) | +0,016 (48) |
| 3 (d) šev | +0,070 | +0,020 (15) | +0,025 (15) | +0,013 (14) | +0,012 (13) | | +0,065 (48) |

**Podoba „začátek“:**

| ruka, míra | nakreslené | `matched` | `slip` | `inner matched` | `inner slip` | `order` | `table` |
|---|---|---|---|---|---|---|---|
| 2 (a) ruka, natočení 65 | 0,386 | +0,003 (12) | +0,014 (12) | −0,015 (5) | +0,004 (12) | +0,075 (50) | +0,102 (49) |
| 2 (b) odstavec | 0,445 | +0,028 (17) | +0,034 (18) | +0,014 (16) | +0,026 (18) | +0,062 (50) | +0,115 (49) |
| 2 (c) odstavec, bez `-y` → `q-` | 0,377 | +0,041 (19) | +0,040 (20) | +0,028 (20) | +0,033 (19) | +0,027 (50) | +0,076 (48) |
| 2 (c) `bound` po ruce | +0,006 | +0,014 (16) | +0,014 (14) | −0,005 (8) | +0,012 (13) | −0,005 (13) | +0,010 (30) |
| 2 (c) `bound` po odstavcích | +0,031 | +0,038 (17) | +0,038 (18) | +0,018 (17) | +0,038 (20) | +0,011 (50) | +0,035 (49) |
| 2 (d) šev | +0,062 | +0,011 (13) | +0,019 (16) | +0,019 (18) | +0,026 (17) | | +0,064 (50) |
| 3 (a) ruka, natočení 66 | 0,337 | +0,001 (13) | +0,018 (13) | +0,008 (11) | +0,018 (15) | +0,039 (50) | +0,121 (50) |
| 3 (b) odstavec | 0,471 | +0,023 (19) | +0,029 (20) | +0,019 (20) | +0,026 (20) | +0,032 (50) | +0,133 (50) |
| 3 (c) odstavec, bez `-y` → `q-` | 0,457 | +0,020 (18) | +0,022 (19) | +0,018 (20) | +0,021 (19) | +0,016 (50) | +0,123 (50) |
| 3 (c) `bound` po ruce | +0,045 | +0,038 (16) | +0,045 (19) | +0,033 (18) | +0,052 (20) | +0,021 (50) | +0,045 (46) |
| 3 (c) `bound` po odstavcích | +0,048 | +0,049 (19) | +0,052 (20) | +0,038 (20) | +0,054 (20) | +0,032 (50) | +0,047 (50) |
| 3 (d) šev | +0,075 | +0,019 (14) | +0,027 (17) | +0,019 (15) | +0,025 (18) | | +0,068 (49) |

Co z tabulek plyne:

- **Jedno natočení pro ruku (a) nad rozdanými koly nestojí v žádné podobě** v ruce 2 a v podobě „konec“ leží pod nimi. Podíl držících švů (0,29 až 0,39) dá každé kolo, které si natočení hledá. Výjimka je ruka 3 v podobě „střed“: bere si natočení 48 (pod `qokar` tam leží jiná položka na `-y`) a stojí 0,357, nad 16 / 18 / 20 / 20 z 20 losů; `bound` je při tom −0,025.
- **Rozhodující míra je `bound`** (natočení se hledá jen na `-y` → `q-`, hlásí se ostatní konce). V podobě „konec“ záporná nebo u nuly (nejvýš ruka 3 po odstavcích +0,011, nad 14 až 19 z 20). V podobě „začátek“ kladná v ruce 3 po ruce i po odstavcích (nad 16 až 20 z 20 losů každé nuly kol) a v ruce 2 po odstavcích (nad 17 až 20); po ruce v ruce 2 ne (nad 8 až 16).
- **Totéž na jiných textech, podoba „začátek“, `bound` po odstavcích:** f57r + f88v + f66r +0,038 (nad 19, 19, 18, 20 z 20); celá ruka 2 +0,021 (18, 18, 18, 20); celá ruka 3 +0,043 (19, 20, 19, 20); celá ruka 1 −0,008 (10, 11, 8, 16). V ruce 1 dvojice `-y` → `q-` skoro není (321 z 5 126 švů) a vazba tam není.
- **Podoba „střed“:** ruka 2 pod nulami (`bound` po ruce −0,057, nad 1 až 2 z 20), ruka 3 nic.
- **Nula `table`** („sedí nějaká tabulka vždycky?“): ne. Nakreslené přiřazení konců položkám stojí nad rozdaným ve (a) a (b) ve 44 až 50 z 50 losů ve všech podobách; to ale dělá hlavně `-edy` → `oteeody` → `qokar`. V `bound` stojí nad ní v ruce 2 jen podoba „začátek“ po odstavcích (49 z 50; po ruce 30, střed a konec 2 až 12); v ruce 3 začátek po ruce i po odstavcích (46 a 50) a po odstavcích i střed a konec (46 a 48), po ruce ne (11 a 27).
- **(d) šev:** držící švy nesou 0,30 až 0,39 kladného přebytku tabulky konec → začátek a je jich 0,24 až 0,33 všech sousedů; rozdíl +0,04 až +0,08 mají i rozdaná kola (nakreslené nad nimi nejvýš +0,027). Šev knihy tahle mechanika nevysvětluje víc než kolo s rozdanými položkami; i tady je podoba „začátek“ nejvýš (nad 13 až 18 z 20).

### Která slova rozdíl nesou

`carriers_run.txt`, odložené strany, každé kolo při svém natočení; počet držících švů na nakresleném kole / průměr nuly `inner slip`.

| ruka, podoba | víc na nakresleném kole | míň na nakresleném kole |
|---|---|---|
| 2, začátek (65) | `-in` → `she-` 26 / 7,8; `-l` → `she-` 20 / 8,0; `-aiin` → `she-` 14 / 4,2; `-y` → `l-` 12 / 3,6; `-or` → `o-` 11 / 3,9 | `-ey` → `o-` 0 / 14,9; `-ol` → `o-` 0 / 14,4; `-edy` → `o-` 0 / 13,5; `-ol` → `she-` 0 / 6,5 |
| 3, začátek (66) | `-o` → `l-` 21 / 4,2; `-ar` → `a-` 25 / 13,8; `-in` → `she-` 12 / 3,6; `-daiin` → `she-` 10 / 3,0; `-aiin` → `oka-` 9 / 2,2 | `-ar` → `o-` 0 / 14,0; `-ey` → `o-` 0 / 12,6; `-ey` → `qok-` 0 / 6,8; `-aiin` → `ot-` 0 / 6,3 |
| 2, konec (60) | `-or` → `o-` 11 / 3,9; `-ey` → `she-` 6 / 0,3 | `-ey` → `o-` 0 / 11,5; `-edy` → `o-` 0 / 10,8; `-ol` → `o-` 0 / 9,6; `-l` → `she-` 0 / 6,0 |
| 3, konec (62) | `-or` → `a-` 19 / 1,9; `-ey` → `she-` 13 / 0,0; `-o` → `l-` 21 / 8,4 | `-aiin` → `o-` 0 / 23,0; `-in` → `o-` 0 / 22,0; `-ey` → `o-` 0 / 10,8 |

Zisk podoby „začátek“ je `-n` a `-l` → `she-`: při natočení 65 leží začátek prvního `daiin` prstence 3 a `l` prstence 4 pod `sher`, zároveň začátek `oteeody` a druhého `daiin` pod `qokar`. Co nakreslené kolo v žádné podobě nedrží, je `o-` po `-ey`, `-ol`, `-edy`: holé `o` a kmen `ok` / `ot` po těch koncích na nakresleném kole při natočení ruky nad jejich položkami neleží, na rozdaných kolech někdy ano. Celkový počet držících švů je proto stejný (ruka 2: 551 proti 546,0 z 1 426).

## 4. Čtyři dvojice z I441

`pairs_run.txt`. Nakreslené kolo, natočení 63 až 65:

| dvojice (I441) | 63 | 64 | 65 | proč |
|---|---|---|---|---|
| `-y` → `q-` | střed | začátek | začátek, konec (přes `sheky`) | `qokar` nad `oteeody`; při 65 leží `qokar` i nad koncem `sheky` |
| `-y` → jádro na `k` (1,44×) | ano | ano | ano | `qokar`, `okeey`, `okal` nad `oteeody` a `sheky`; „ano“ ale platí při 65 až 66 z 68 natočení, položek na `-y` je devět: předpověď bez obsahu |
| `-ain` → jádro na `ch` (2,07×) | ne | ne | ne | prstenec 1 nemá položku, která začíná na `ch` (jediné `ch` má uvnitř `pchchy` a `soefchees`). Nad `daiin` / `aiin` leží při 65: první `daiin` `k sher`, druhé `daiin` `qokar`, `aiin` r3 `okal`, `aiin` r4 `saly`, `chedaiin` `ddal` (začátky); při 63: `dydas`, `okeey daram`, `qokar`, `v saiin`, `sar` |
| `-al` → jádro na `d` (2,63×) | ano (`dshdy`, `dkals`) | ano (`dal`, `dshdy`, `dkals`) | ano (`d`, `dkals`, `daram`) | nad `deeodal` leží `dshdy` / `dkals`, nad `otal` `d`; „ano“ platí při 49 až 53 z 68 natočení |

Jediná ze čtyř dvojic, která natočení váže, je `-y` → `q-` (24 až 26 z 68 natočení, protože pod `qokar` se dostane kterákoli z devíti položek na `-y`). `-ain` → `ch-` kolo předpovědět nemůže v žádném natočení; místo `ch-` klade nad `daiin` při 65 `sher`, a po `-in` / `-aiin` `she-` v textu chodí (nosič rozdílu výš).

## 5. Ukázka slovo po slovu

`show_run.txt` (syrový text; `f66r.50–56`, `f57r.3–6`, `f88v.15–16`, tři podoby). Podoba „začátek“, natočení 65:

```
f66r.54 | form start | paragraph: best turn 65 keeps 15 of 34
    qokeeody  -eeody > qokeody   qok-   | KEPT | end of oteeody | above: qokar
    qokeody   -eody  > qokeody   qok-   | KEPT | end of oteeody | above: qokar
    qokeody   -eody  > qokar     qokar- | KEPT | end of oteeody | above: qokar
    qokar     -ar    > sheky     she-   | no   | end of ar daro dkedar kedar teodar | above: defo ofol sar pchchy a karody shkeal
    sheky     -sheky > qokeeody  qok-   | no   | end of sheky | above: okeey daram
    qokeeody  -eeody > okedy     oke-   | no   | end of oteeody | above: qokar
    okedy     -edy   > kodary    k-     | no   | end of oteeody | above: qokar
f88v.15 | form start | paragraph: best turn 65 keeps 12 of 27
    kosholdy  -dy    > qotody    qo-    | KEPT | end of oteeody | above: qokar
    qotody    -ody   > opykey    op-    | no   | end of oteeody | above: qokar
    opykey    -ey    > oldaiin   o-     | no   | end of ofchey otey | above: v saly sher saiin
    oldaiin   -daiin > qoteody   qo-    | KEPT | end of chedaiin daiin | above: ddal qokar k sher
    qoteody   -eody  > yfolaiin  y-     | no   | end of oteeody | above: qokar
    yfolaiin  -aiin  > oraiin    o-     | KEPT | end of aiin chedaiin daiin | above: saly ddal qokar okal k sher
```

Odstavec f66r s řádky 50 až 56 si v podobě „začátek“ bere natočení 65 a drží 15 z 34 švů, f88v.15–16 také 65 (12 z 27). f57r.3–5 si bere natočení 9 (7 z 18); při 65 drží také 7, jiných. Z 8 švů řádku `f57r.4` jich 4 nejdou počítat, protože další slovo začíná na `ch`.

## Předpověď vnější čtenářky, reprodukce

`reader_run.txt`. Její sonda v repu není; předpověď: po vyloučení `-y` → `q-` leží zisk zbylých konců uprostřed nebo pod nulami (ruka 2 při 61 až 65 nad 26 a 30 z 50 losů, přes všechna natočení nad 4 a 5; ruka 3 nad 13 a 12, přes všechna nad 3 a 0).

- **Počty sedí přesně:** 3 928 a 3 775 přechodů v očištěném textu; ruka 2 po `-n` `ch-` 164 a `sh-` 132, po `-l` `ch-` 284 a `sh-` 214 (ruka 3: 225, 93, 218, 81). Její důvod (prstenec 1 nemá položku na `ch-`) platí.
- **Směr sedí pro bod na konci a ve středu položky, pro bod na začátku ne.** Podíl držících švů bez `-y` → `q-`, nakreslené kolo proti 50 losům (`slip` / `inner slip`), natočení, která kladou `oteeody` pod `qokar` na kole samém:

| ruka | bod | natočení | nakreslené | nad `slip` | nad `inner slip` |
|---|---|---|---|---|---|
| 2 | konec | 60 až 62 | 0,217 | 9 z 50 | 13 z 50 |
| 2 | střed | 62, 63 | 0,209 | 3 | 2 |
| 2 | začátek | 64 až 66 | 0,280 | 43 | 45 |
| 3 | konec | 60 až 62 | 0,236 | 26 | 32 |
| 3 | střed | 62, 63 | 0,217 | 11 | 12 |
| 3 | začátek | 64 až 66 | 0,293 | 50 | 49 |

- **Kde se měřidla liší.** (1) Její okno 61 až 65 míchá tři podoby: při 61 a 62 leží pod `qokar` konec `oteeody`, při 62 a 63 střed, při 64 a 65 začátek. Moje pevné okno 61 až 65 dá v ruce 2 nad 34 až 46 z 50 a v ruce 3 nad 38 až 42 z 50, tedy výš než její 26 / 30 a 13 / 12. (2) Přes všechna natočení mi nakreslené kolo vychází uprostřed nul (ruka 2 nad 16 až 39 z 50, ruka 3 nad 10 až 48 podle podoby), jí u dna (0 až 5 z 50). Rozdíl nejspíš dělá jmenovatel: u mě šev s dalším slovem na `ch-` vypadne (začátek na prstenci 1 nemá, 19 až 23 % sousedů), u ní se podle jejího důvodu počítá jako nesplněný; a moje přiřazení konce bere všechny položky s tím koncem a toleranci ± půl místa. Její sondu nemám, takže to druhé je odhad, ne zjištění.

## 6. Kde se to láme

- **Ukazatel na konci položky ne.** Kdo dopsal `…y` z `oteeody` a stojí na jeho konci, má při natočení 65 nad sebou mezeru mezi `d` a `o`, ne `qokar`; aby nad koncem leželo `qokar`, musí být natočení 60 až 62, a při něm ostatní konce drží hůř než na rozdaných kolech.
- **Jedno natočení pro ruku nic nepřidá.** Podíl držících švů při nejlepším natočení má každé kolo stejný (kromě ruky 3 v podobě „střed“ při natočení 48); vazba je vidět jen jako přebytek ostatních konců při natočení nalezeném na `-y` → `q-`, a jen s bodem na začátku položky.
- **Pětina švů je mimo:** slova na `ch-` (a `e-`, `t-`) na prstenci 1 nezačínají. Po `-n` a `-l` je `ch-` častější než `sh-` (ruka 2: 448 proti 346) a kolo tam klade `sher`.
- **`o-` po `-ey`, `-ol`, `-edy`:** nejčastější začátek slova (`o`, `ok`, `ot`) po nejčastějších koncích nakreslené kolo při natočení 60 až 66 nedrží vůbec (0 proti 10 až 15 na rozdaných kolech). Při natočení, kde `oteeody` začíná pod `qokar`, leží `okal okal` až nad jeho středem.
- **Dvojznačné konce:** `-y` má devět položek, `-l` jedenáct, `-in` pět; „drží“ znamená „některá z nich“, a tři ze čtyř dvojic I441 proto platí skoro při každém natočení.
- **Ruka 1:** nic (`bound` −0,008).

> ?? Zisk nese `sher` nad `daiin` a nad `l`: po `-n` a `-l` chodí `she-`. Po týchž koncích chodí ještě častěji `che-`, a prstenec 1 položku na `ch` nemá. Čtu to tak, že `ch-` a `sh-` po `-n` / `-l` je JEDEN kmen kola (`sher`, `sh`, `shkeal`), psaný s kličkou nebo bez ní, a klička je druhá volba, kterou natočení neurčuje. Předpověď, kterou jde změřit týmž kódem: když se začátek na `ch` přiřadí položkám na `sh` (`che-` = `sher`, `ch-` = `sh`), musí `bound` v podobě „začátek“ při natočení 64 až 66 vzrůst nad rozdaná kola víc než dnes (dnes +0,03 až +0,05), a to v ruce 2 i po ruce, kde dnes nestojí; na rozdaných kolech vzrůst nesmí. Když nevzroste, je `sher` nad `daiin` náhoda jedné ze tří podob. Hypotéza stavitelky, neměřeno. 12. 12. 2026: měří ji dodatek (1) níž a vyšla ve směru: v podobě „začátek“ `bound` po sloučení vzroste v ruce 2 po odstavcích z +0,031 na +0,053 (nad 18 až 20 z 20 losů nul kol) a po ruce z +0,006 na +0,025 (jen nad 14 až 16 z 20), v ruce 3 z +0,048 na +0,058 a z +0,045 na +0,079 (nad 19 až 20), vzrůst je nad vzrůstem 14 až 20 z 20 losů; ruku 2 po ruce to nad nuly nezvedlo.

**Stojí to za čtečku?** Ne: vazba dvou párů při jednom natočení je vidět jen v jedné ze tří podob bodu, o 3 až 6 švech ze sta a mimo pětinu textu, takže čtečka na ní stát nemůže; třetí čisté „ne“ pro „co leží nad čím“ to ale není, protože právě ta jedna podoba stojí nad nulami kol ve dvou rukou a v návodu a dá se jedním měřením (`ch-` jako `sh-`) potvrdit nebo shodit.

## Dodatek 12. 12. 2026: hypotéza z lomu, cena výběru, kde přebytek leží

`more_run.txt` (`above_more.py`), očištěný text, míra `bound`, tytéž nuly. Doplněno po prvním hlášení; předpověď k (1) stojí v bloku `> ??` výš a byla zapsaná před během.

**(1) `ch-` jako kmen na `sh`** (slovo na `ch-` dostane začátek téhož slova se `sh`: `che-` = `sher`, `cho-` = `sh`, `sher`, `shkeal`; švů s koncem i začátkem je pak 97 % sousedů místo 77 až 81 %). Předpověď vyšla ve směru: v podobě „začátek“ `bound` na nakresleném kole vzroste a na rozdaných kolech vzroste míň; v podobách „střed“ a „konec“ klesne.

| text | míra | bez sloučení | se sloučením | nad nulami kol po sloučení (`matched` / `slip` / `inner matched` / `inner slip`) | vzrůst, a nad vzrůstem kolika losů |
|---|---|---|---|---|---|
| ruka 2 | po ruce | +0,006 | +0,025 | +0,025 (16) / +0,032 (15) / +0,016 (14) / +0,026 (15) | +0,019 (14 / 17 / 20 / 17) |
| ruka 2 | po odstavcích | +0,031 | +0,053 | +0,053 (18) / +0,056 (19) / +0,037 (19) / +0,055 (20) | +0,021 (16 / 17 / 19 / 18) |
| ruka 3 | po ruce | +0,045 | +0,079 | +0,070 (19) / +0,076 (20) / +0,063 (20) / +0,085 (20) | +0,035 (18 / 19 / 19 / 19) |
| ruka 3 | po odstavcích | +0,048 | +0,058 | +0,058 (19) / +0,061 (20) / +0,045 (20) / +0,061 (20) | +0,011 (15 / 17 / 15 / 17) |
| f57r + f88v + f66r | po odstavcích | +0,038 | +0,046 | +0,049 (19) / +0,055 (19) / +0,035 (20) / +0,051 (20) | +0,008 (14 / 18 / 18 / 17) |
| celá ruka 2 | po odstavcích | +0,021 | +0,037 | +0,041 (18) / +0,045 (19) / +0,029 (19) / +0,045 (20) | +0,016 (14 / 17 / 20 / 17) |
| celá ruka 3 | po ruce | +0,045 | +0,069 | +0,064 (19) / +0,069 (20) / +0,054 (19) / +0,078 (20) | +0,024 (14 / 16 / 18 / 19) |
| celá ruka 1 | po odstavcích | −0,008 | −0,007 | −0,001 (12) / 0,000 (9) / −0,006 (7) / −0,001 (10) | +0,002 (10 / 10 / 6 / 7) |

Podoby „střed“ a „konec“ sloučením klesnou v rukou 2 a 3, na 12 stranách i v celých rukou (ruka 2 po ruce: střed −0,057 → −0,071, konec −0,052 → −0,060; ruka 3: −0,025 → −0,041, −0,007 → −0,015); na úseku f57r + f88v + f66r střed po ruce vzroste (−0,027 → −0,016) a zůstane záporný. Slabé místo zůstává: v ruce 2 po ruce stojí nakreslené kolo i po sloučení jen nad 14 až 16 z 20 losů. Hypotéza tedy nepadla, ale ruku 2 po ruce nezvedla tam, kde jsem čekala.

**(2) Cena výběru jedné podoby ze tří.** 50 losů každé nuly kol; každý los vzatý jako „nakreslené kolo“ proti zbylým 49, jeho nejlepší podoba ze tří, a totéž nakreslené kolo. „V obou rukou“ = táž podoba musí stát v ruce 2 i 3 a bere se nižší z obou podílů.

| míra | nula | podíl losů, nad kterými nakreslené kolo stojí (nejlepší podoba = začátek) | rozdaných kol, která stojí aspoň tak vysoko |
|---|---|---|---|
| po odstavcích, v obou rukou | `matched` / `slip` / `inner matched` / `inner slip` | 0,94 / 0,96 / 0,86 / 0,98 | 2 / 1 / 8 / 1 z 50 |
| po odstavcích, jen ruka 2 | | 0,94 / 0,96 / 0,86 / 0,98 | 7 / 4 / 14 / 1 z 50 |
| po odstavcích, jen ruka 3 | | 0,98 / 1,00 / 0,98 / 0,98 | 2 / 3 / 3 / 2 z 50 |
| po ruce, v obou rukou | | 0,84 / 0,74 / 0,52 / 0,68 | 5 / 16 / 32 / 23 z 50 |
| po ruce, jen ruka 3 | | 0,90 / 0,98 / 0,92 / 0,96 | 9 / 3 / 9 / 5 z 50 |

Po zaplacení výběru zbývá: po odstavcích v obou rukou naráz je nakreslené kolo výš než 42 až 49 z 50 rozdaných kol, která si také směla vybrat nejlepší ze tří podob (2 až 16 %; nejslabší proti `inner matched`, 8 z 50). Po ruce v obou rukou nezbývá nic (5 až 32 z 50). Nad všemi losy naráz s nejlepší podobou stojí v jedné ruce 1 až 3 rozdaná kola z 50, v obou rukou 0 až 2.

**(3a) Kde přebytek podoby „začátek“ leží.** Rozklad `bound` po odstavcích podle natočení, které si odstavec vzal na `-y` → `q-`:

| text | celkem | při 64 až 66 | jinde | odstavců při 64 až 66 |
|---|---|---|---|---|
| ruka 2 | +0,0313 | +0,0187 | +0,0125 | 42,1 z 55 |
| ruka 3 | +0,0479 | +0,0328 | +0,0151 | 78,4 z 129 |
| celá ruka 2 | +0,0213 | +0,0151 | +0,0062 | 116,3 z 145 |
| celá ruka 3 | +0,0428 | +0,0328 | +0,0100 | 148,7 z 239 |

Šedesát až osmdesát procent přebytku leží při 65 a 66 (64 nese v ruce 2 −0,007 a v ruce 3 +0,003); zbytek při 47 až 49, kde pod `qokar` leží jiná položka na `-y`. Přes celý text bez hledání po odstavcích je natočení 65 mezi 68 natočeními podle podílu držících ostatních švů 7. v ruce 2 a 2. v ruce 3 (66: 12. a 4.; 64: 52. a 25.). V ruce 2 je nad ním 60, 67, 48, 7, 25 a 61, v ruce 3 jen 25.

**(3b) Bez `she-` po `-in` / `-aiin`** (švy s koncem na `n` před začátkem na `sh` vyňaté z míry; a přísněji všechny švy před začátkem na `sh`). Podoba „začátek“, `bound` po odstavcích, v závorce nad kolika z 20 losů (`matched` / `slip` / `inner matched` / `inner slip`):

| text | všechny švy | bez `-n` → `sh-` | bez všech `sh-` |
|---|---|---|---|
| ruka 2 | +0,031 (17 / 18 / 17 / 20) | +0,014 (17 / 19 / 16 / 16) | +0,001 (13 / 15 / 6 / 16) |
| ruka 3 | +0,048 (19 / 20 / 20 / 20) | +0,044 (19 / 20 / 20 / 19) | +0,040 (18 / 20 / 20 / 19) |
| f57r + f88v + f66r | +0,038 (19 / 19 / 18 / 20) | +0,017 (17 / 18 / 16 / 18) | +0,019 (19 / 19 / 17 / 20) |
| celá ruka 2 | +0,021 (18 / 18 / 18 / 20) | +0,009 (15 / 18 / 16 / 18) | +0,003 (16 / 15 / 9 / 17) |
| celá ruka 3 | +0,043 (19 / 20 / 19 / 20) | +0,039 (18 / 20 / 19 / 19) | +0,037 (18 / 20 / 19 / 19) |

V ruce 2 je to jedna dvojice položek: `daiin` a `l` pod `sher`. Bez `-n` → `sh-` zbude necelá polovina přebytku (+0,014 z +0,031), bez všech `sh-` nic (+0,001, proti `inner matched` nad 6 z 20). V ruce 3 ne: bez `-n` → `sh-` zůstává +0,044 z +0,048 a bez všech `sh-` +0,040, stále nad 18 až 20 z 20 losů; po ruce +0,045 → +0,030 → +0,025 (nad 12 až 20). V ruce 3 přebytek nesou jiné dvojice položek při témž natočení (`-ar` → `a-`: `teodar` pod `pchchy a`; `-o` → `l-`; `-aiin` → `oka-`: `aiin` pod `okal`).

**Co z dodatku plyne.** Vazba při natočení 65 a 66 s ukazatelem na začátku položky po zaplacení výběru podoby stojí po odstavcích (2 až 16 % rozdaných kol dosáhne téhož) a po ruce ne. V ruce 2 je to jediná dvojice položek (`daiin` / `l` pod `sher`) vedle `oteeody` pod `qokar`, tedy dvě shody, ne tabulka. V ruce 3 přebytek drží i bez ní a nese ho víc položek; tam je to nejbližší věc „tabulce při jednom natočení“, kterou linie „co leží nad čím“ zatím dala, o velikosti 4 až 8 švů ze sta. Verdikt „slabé“ zůstává, čtečka dál ne.

**Soubory:** `more_run.txt` (dodatek: sloučení `ch-` se `sh-`, cena výběru, rozklad po natočeních, míra bez `sh-`; běh 7 minut na jednom jádře), `table_run.txt` (předpovědi pro natočení 63 až 65), `table_all_run.txt` (všech 68 natočení), `measure_run.txt` (míry (a) až (d) proti šesti nulám, 6 textů, syrový a očištěný, 3 podoby), `carriers_run.txt` (které dvojice konec → začátek drží na nakresleném kole a na nulách), `pairs_run.txt` (čtyři dvojice I441 při natočeních 60 až 66 a přes všech 68), `show_run.txt` (ukázka slovo po slovu), `reader_run.txt` (reprodukce předpovědi čtenářky, 50 losů). Celý běh `above_run.py all` 4 minuty na jednom jádře (x86), asi 0,07 jádro-hodiny.
