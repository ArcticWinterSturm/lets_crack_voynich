# 2026-11-16 seam thread

```toml
jmeno = "seam_thread"
datum = 2026-11-16
co = "Jedna nit pro šev i pro začátek slova: nit stojí na hranici dvou sousedních položek prstence 4 (`X|Y`), předchozí slovo končí na X a další slovo začíná dvěma nebo třemi znaky, které má prstenec 3 od téže niti dál. Pro každé pootočení prstence 3 proti prstenci 4 (po 1°) se počítá, kolik švů textu to tak napíše."
otazka = "Při kterém vzájemném pootočení prstenců 3 a 4 dá jedna nit šev na prstenci 4 a začátek dalšího slova na prstenci 3?"
mira = "Pro každé pootočení: počet druhů švu (poslední znak slova + první dva nebo tři znaky dalšího), které pravidlo napíše, a počet míst v textu s těmi druhy. Špička přes pootočení a její ostrost (špička − průměr přes pootočení)."
nula = "Položky prstenců, každá s mezerou před sebou, v novém pořadí (200 nebo 1 000 rozdání, týž kód); zvlášť obojí rozdané, jen prstenec 4 rozdaný, jen prstenec 3 rozdaný."
kontrola = "Táž míra pro prstenec 4 s prstencem 1 (`turns_ring1_run.txt`) a pro zrcadlové pravidlo (`mirror_run.txt`); tatáž poloha hledaná bez textu (`index_run.txt`). Zasazený text není: je to hledání kandidáta polohy, ne verdikt o pravidle. Testy `tests/analysis/test_seam_thread.py`, `tests/box/wheel/test_blocks.py`."
skript = "scripts/analysis/kolo/seam_thread.py turns | kinds | nulls | lines | index"
commit = "viz git log"
verdikt = "kandidát, slabé: druhů švu je nejvíc při jednom pootočení (úhel na prstenci 3 = úhel na prstenci 4 + 66,15°) na čtyřech stránkách, v jazyce A i B zvlášť; proti rozdaným prstencům 0,6 až 2,2 %, zkoušeno osm kombinací. Nese to málo druhů švu a bez textu ta poloha na kresbě nevyčnívá."
vysledek = "Všechen text (34 214 slov), dva znaky: 10 druhů švu při místním pootočení 59 (při 60 devět, průměr přes pootočení 2,8), 2 808 míst v textu (průměr 546,6). Rozdané prstence (1 000): špička druhů 7,0 (4 až 10), aspoň tak vysoká u 6 z 1 000; jen prstenec 4 rozdaný 11 z 1 000, jen prstenec 3 rozdaný 22 z 1 000. Čtyři stránky 9 při 59, jazyk A 10 při 59, jazyk B 10 při 59 (ostrost 0 z 200 u všech tří). Po řádcích čtyř stránek při tom pootočení: z 1 001 švů 141 přečte aspoň dva znaky dalšího slova (průměr přes pootočení 23,8)."
fakta = ["I329"]
soubory = ["turns_run.txt", "turns_ring1_run.txt", "kinds_run.txt", "nulls_run.txt", "mirror_run.txt", "lines_59_run.txt", "index_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 16. 11. 2026)"
```

## Proč

Hranice sousedních položek prstence 4 je dvojice znaků, kterou text píše jako šev dvou slov ([I328](../2026-11-16_ring_windows/README.md)). To říká, co šev je, ale ne, kde kolo stojí. Když nit, která na prstenci 4 ukazuje šev, ukazuje zároveň na jiném prstenci začátek dalšího slova, pak je v textu vidět, jak jsou ty dva prstence proti sobě pootočené: při správném pootočení napíše jedna nit šev i začátek slova, při jiném ne.

## Co vyšlo

Pravidlo: nit stojí na hranici dvou sousedních položek prstence 4, `X|Y` (X poslední znak položky, Y první znak další). Předchozí slovo textu končí na X. Další slovo začíná N znaky (2 nebo 3), které má prstenec 3 od téže niti dál; první z nich je Y a běh po prstenci nehledí na konec položky. Druh švu je dvojice X + začátek slova (`y|da`: slovo na `-y`, další na `da-`).

Text: čtyři stránky v RemoteFoxově čtení (f66r, f58r, f49v, f85r1) a zbytek rukopisu v přepisu ZL po jazycích A a B. Lavice s vysokým znakem je čtená jako holý vysoký znak; slovo je jeho první čtení ve znacích kola.

**Které číslo je který úhel.** Skript měří každý prstenec od jeho vlastního počátku, konce poslední položky: prstenec 4 od 288,40°, prstenec 3 od 295,55°. „Místní pootočení“ 59 je tedy rozdíl těch dvou místních úhlů. Na kole, jak je nakreslené, to znamená: **nit na úhlu a prstence 4 stojí na prstenci 3 na úhlu a + 66,15°** (59 + 295,55 − 288,40). Výpisy uvádějí oboje (`local turn 59 (shift 66.15)`); níž je „při 59“ vždy místní pootočení.

**Špička** (`turns_run.txt`, 200 rozdání obou prstenců; „rozdané“ = průměr špičky a rozsah):

| text | znaků | druhy švu: špička | při | rozdané | ostrost: rozdaných aspoň tak ostrých | místa v textu: špička | při | rozdané | aspoň tak vysoká |
|---|---|---|---|---|---|---|---|---|---|
| vše (34 214 slov) | 2 | 10 | 59 | 7,0 (4 až 10) | 3 z 200 | 2 808 | 59 | 1 371,3 (412 až 2 618) | 0 z 200 |
| vše | 3 | 10 | 59 | 5,6 (3 až 9) | 0 z 200 | 822 | 59 | 597,3 (131 až 1 200) | 34 z 200 |
| čtyři stránky | 2 | 9 | 59 | 4,6 (3 až 7) | 0 z 200 | 142 | 59 | 63,9 (10 až 127) | 0 z 200 |
| čtyři stránky | 3 | 8 | 59 | 3,4 (2 až 6) | 0 z 200 | 46 | 59 | 23,9 (4 až 54) | 1 z 200 |
| jazyk A | 2 | 10 | 59 | 6,4 (4 až 9) | 0 z 200 | 962 | 59 | 468,8 (151 až 937) | 0 z 200 |
| jazyk A | 3 | 9 | 59 | 4,9 (3 až 8) | 0 z 200 | 373 | 299 | 240,0 (48 až 506) | 17 z 200 |
| jazyk B | 2 | 10 | 59 | 6,6 (4 až 9) | 0 z 200 | 1 784 | 110 | 885,2 (259 až 1 638) | 0 z 200 |
| jazyk B | 3 | 10 | 59 | 5,3 (3 až 8) | 0 z 200 | 605 | 59 | 382,3 (101 až 726) | 9 z 200 |

Na všem textu se dvěma znaky: při 59 deset druhů, při 60 devět, při 0 čtyři, průměr přes všech 360 pootočení 2,8; míst v textu 2 808 proti průměru 546,6. Počet druhů má špičku při 59 ve všech osmi řádcích. Počet míst ne: jazyk B se dvěma znaky má špičku při 110 a jazyk A se třemi při 299.

**Co leží proti čemu** (`kinds_run.txt`, všechen text, dva znaky, místní pootočení 59; úhly niti na kole, jak je nakreslené):

| šev (konec slova, začátek dalšího) | míst v textu | hranice prstence 4 | nit na prstenci 4 | prstenec 3 pod nití | nit na prstenci 3 |
|---|---|---|---|---|---|
| `-y da-` | 938 | `y` · `d` | 154,25 až 160,60° | `dal` od začátku | 220,35 až 223,30° |
| `-y ot-` | 775 | `sheky` · `oteeody` | 243,85 až 248,85° | `otey` od začátku | 314,75 až 316,60° |
| `-n da-` | 290 | `aiin` · `d` | 348,35 až 352,90° | `dar`, konec položky `dkedar` | 55,15° |
| `-r ot-` | 287 | `teodar` · `otodal` | 197,75 až 202,65° | `otal` od začátku | 264,70 až 267,70° |
| `-l ok-` | 283 | `l` · `o` | 288,40 až 298,85° | `okeeod` od začátku | 4,00 až 8,05° |
| `-y tch-` | 125 | `y` · `t` | 114,55 až 117,65° | `tchor` od začátku | 179,45 až 181,95° |
| `-r od-` | 47 | `ar` · `o` | 93,35 až 97,60° | `odal`, konec položky `deeodal` | 159,70° |
| `-l od-` | 32 | `l` · `o` | 288,40 až 298,85° | položky `o` · `d` před `okeeod` | 353,05 až 355,60° |
| `-s da-` | 23 | `s` · `d` | 139,40 až 144,25° | `dar`, konec položky `kedar` | 210,35° |
| `-s ych-` | 8 | `s` · `y` | 26,00 až 30,20° | `y` · `chedaiin` | 94,10 až 96,35° |

Dohromady 2 808 míst. Šest druhů začíná na prstenci 3 na začátku položky (`dal`, `otey`, `otal`, `okeeod`, `tchor`, `y`), tři uprostřed položky (`dar` v `dkedar` a `kedar`, `odal` v `deeodal`). Se třemi znaky je druhů zase deset na týchž místech (`y|ote` 313, `y|dal` 176, `r|ota` 115, `l|oke` 108, `n|dar` 39, `y|tcho` 37, `r|oda` 25, `s|dar` 5, `s|yche` 2, `l|odo` 2), dohromady 822.

**Který prstenec to nese** (`nulls_run.txt`, všechen text, dva znaky, 1 000 rozdání; kolik rozdaných kol má špičku aspoň tak vysokou):

| co je rozdané | druhy švu: špička rozdaných | aspoň tak vysoká | místa v textu: špička rozdaných | aspoň tak vysoká |
|---|---|---|---|---|
| oba prstence | 7,0 (4 až 10) | 6 z 1 000 | 1 337,2 (351 až 3 002) | 4 z 1 000 |
| jen prstenec 4 | 7,0 (4 až 11) | 11 z 1 000 | 1 356,0 (330 až 2 808) | 1 z 1 000 |
| jen prstenec 3 | 7,4 (6 až 12) | 22 z 1 000 | 2 037,8 (1 367 až 2 997) | 4 z 1 000 |

Špička potřebuje nakreslené pořadí obou prstenců; s kterýmkoli z nich rozdaným klesne.

**Jedno pootočení po řádcích** (`lines_59_run.txt`, čtyři stránky, pootočení se nemění; zkouší se každé čtení slova): z 1 001 švů jich 315 stojí na některé hranici prstence 4, u 141 nit při pootočení 59 přečte na prstenci 3 aspoň dva znaky dalšího slova a u 47 aspoň tři. Kdyby si každý šev směl vybrat pootočení sám, šlo by nejvýš 253 a 152. Průměr přes pootočení je 23,8; nejlepší pootočení 59: 141, 60: 136, 61 a 62: 122, 110 až 112: 100.

Ukázka z f66r (`=n`: nit přečte n znaků toho slova; `.` by značila šev na hranici prstence 4, kde prstenec 3 přečte míň než dva znaky; bez značky šev na žádné hranici prstence 4 nestojí):

```
  2  sair shekey qokeedar okal. okedy=3 qokeedy qokal okedy=3 qokshd
  4  shdy qotedy chdy chedy qotedal chcpheor ykady dar=2 qotey kolar
  9  dsholdaiir dalky=2 shky qoky shekair choty dar=2 okeey. shdy ykol
 12  qokchey qokaiir cheky daly=3 daiin=2 dalshedy=2 chedy lkarol. okedy=3
 14  pchof sholfosdaiin qotar otalor=4 fchedys chedy dar=2 odair=3 ofaram.
 19  sair ol. daiin daiin=2 dal=2 dol cheody dairaly=2 dairal=2 dolarshydor
 25  ydaiin shedy otchedy=2 oteochey=3 tolchedy. lsheody. qoky daiin=2 otam
 26  tcheo sheor oteody=2 lpchees. ol ar alkey otey=4 ltsholy. shecthy rol
```

Na řádku 26 je `alkey otey=4`: šev `y|o` stojí na hranici `sheky` · `oteeody` a prstenec 3 má od téže niti celé `otey`. Na řádcích 1, 3, 5 a 6 není značka žádná.

**Prstenec 4 s prstencem 1** (`turns_ring1_run.txt`, 100 rozdání): žádná špička. Všechen text, druhy švu: dva znaky 10 při 112 proti 9,7 (7 až 14), ostrost 59 ze 100; tři znaky 8 při 285 proti 6,6 (5 až 9), ostrost 18 ze 100. Po částech je špička pokaždé jinde než 59: čtyři stránky při 117, jazyk A při 13, jazyk B při 112.

**Zrcadlové pravidlo** (`mirror_run.txt`: konec předchozího slova jako běh na prstenci 3, který na téže niti končí): nic. Dva znaky, druhy: špička 7 při 208 proti 6,4 (5 až 10), 81 z 200; při 59 jsou to 2 druhy a 213 z 360 pootočení má stejně nebo víc.

**Bez textu** (`index_run.txt`, 1 000 rozdání): položky prstence 4, jejichž první znak začíná do 3° od začátku položky prstence 3 se stejným prvním znakem. Nejvíc 7, při místním pootočení 58,5 (6 nebo 7 jich je od 58 do 60,5), proti 5,15 (4 až 8); aspoň tolik má 50 z 1 000 rozdání. Do 1,5°: 4 proti 3,87 (3 až 7), 718 z 1 000. Proti kterémukoli znaku prstence 3 (ne jen začátku položky): 10 při 71,5 proti 9,28, 350 z 1 000.

## Co to říká

> ?? Hypotéza agentky kola, RemoteFox ji neschválil: prstenec 4 nese šev. Nit na hranici dvou jeho položek říká, čím předchozí slovo skončilo, a na prstenci 3 pod touž nití začíná další slovo.

> ?? Hypotéza agentky kola, RemoteFox ji neschválil: kandidát vzájemné polohy prstenců 3 a 4. Prstenec 3 je proti nakreslenému stavu pootočený tak, že nit na úhlu a prstence 4 stojí na prstenci 3 na úhlu a + 66,15° (místní pootočení 59; při 60 je druhů devět).

Je to první kandidát polohy dvou prstenců odvozený z textu. Drží v počtu druhů švu na čtyřech stránkách, v jazyce A i v jazyce B zvlášť, a potřebuje nakreslené pořadí položek obou prstenců.

**Meze:**

- Zkoušeno osm kombinací (prstenec 4 s prstencem 1 nebo 3, dva nebo tři znaky, druhy nebo místa). Špička 0,6 až 2,2 % proti rozdaným prstencům (6, 11 a 22 z 1 000) je tedy slabší, než vypadá.
- Zrcadlové pravidlo při témž pootočení nedává nic: hodnota při 59 je 213. z 360 a špička je jinde (208).
- Nese to málo druhů švu, hlavně `-y da-` (938) a `-y ot-` (775), dohromady 1 713 z 2 808 míst. Pravidlo pokrývá 141 z 1 001 švů čtyř stránek (14 %); švy před `q-`, `ch-`, `sh-` na hranicích prstence 4 nejsou.
- V počtu míst v textu špička při 59 není všude: jazyk B se dvěma znaky ji má při 110, jazyk A se třemi při 299. Na všem textu se třemi znaky má počet míst aspoň tak vysokou špičku 34 z 200 rozdání.
- Bez textu ta poloha na kresbě nevyčnívá (50 z 1 000 do 3°, 718 z 1 000 do 1,5°).
- Polohu prstence 1 to neurčuje.
- Zasazená kontrola není; míra hledá pootočení, o pravidle samotném neříká víc než nula s rozdanými prstenci.
- Slovo je v míře jen své první čtení; jen běhy do deseti znaků; nit smí stát kdekoli v mezeře mezi položkami a půl stupně za ní.

**Soubory:** `turns_run.txt` (míra po textech, prstenec 4 + 3), `turns_ring1_run.txt` (prstenec 4 + 1), `kinds_run.txt` (druhy švu při špičce a co leží proti čemu, dva a tři znaky), `nulls_run.txt` (který prstenec špičku nese), `mirror_run.txt` (zrcadlové pravidlo), `lines_59_run.txt` (řádky čtyř stránek při jednom pootočení), `index_run.txt` (bez textu).
