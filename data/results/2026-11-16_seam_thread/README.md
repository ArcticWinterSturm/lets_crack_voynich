# 2026-11-16 seam thread

```toml
jmeno = "seam_thread"
datum = 2026-11-16
co = "Jedna nit pro šev i pro začátek slova: nit stojí na hranici dvou sousedních položek prstence 4 (`X|Y`), předchozí slovo končí na X a další slovo začíná dvěma nebo třemi znaky, které má prstenec 3 od téže niti dál. Pro každé pootočení prstence 3 proti prstenci 4 (po 1°) se počítá, kolik švů textu to tak napíše."
otazka = "Při kterém vzájemném pootočení prstenců 3 a 4 dá jedna nit šev na prstenci 4 a začátek dalšího slova na prstenci 3?"
mira = "Pro každé pootočení: počet druhů švu (poslední znak slova + první dva nebo tři znaky dalšího), které pravidlo napíše, a počet míst v textu s těmi druhy. Špička přes pootočení a její ostrost (špička − průměr přes pootočení)."
nula = "Položky prstenců, každá s mezerou před sebou, v novém pořadí (200 nebo 1 000 rozdání, týž kód); zvlášť obojí rozdané, jen prstenec 4 rozdaný, jen prstenec 3 rozdaný."
kontrola = "Co kresba nabízí bez textu a co dají samotné četnosti konců a začátků slov (`offer_run.txt`): rozhodující kontrola, míra jí neprošla. Dál táž míra pro prstenec 4 s prstencem 1 (`turns_ring1_run.txt`), zrcadlové pravidlo (`mirror_run.txt`) a poloha hledaná bez textu (`index_run.txt`). Testy `tests/analysis/test_seam_thread.py`, `tests/box/wheel/test_blocks.py`."
skript = "scripts/analysis/kolo/seam_thread.py turns | kinds | nulls | lines | index | offer"
commit = "viz git log"
verdikt = "ne: text tu polohu nepodporuje. Špička druhů švu při jednom pootočení (úhel na prstenci 3 = úhel na prstenci 4 + 66,15°) je vlastnost kresby: při něm leží nejvíc hranic prstence 4 nad stejným znakem prstence 3. Text z toho, co kresba nabízí, píše právě tolik, kolik dají samotné četnosti konců a začátků slov."
vysledek = "Všechen text (34 214 slov), dva znaky: kresba při místním pootočení 59 nabízí 12 druhů švu (nejvíc ze všech pootočení, průměr 3,7; aspoň 12 má 16 z 500 rozdání), text z nich píše 10 na 2 808 místech; ze samotných četností posledního znaku slova a prvních dvou znaků dalšího vychází 2 790 (poměr 1,006; přes všechna pootočení 1,009). Míra sama: 10 druhů při 59 (průměr přes pootočení 2,8), rozdané prstence špička 7,0 (4 až 10), aspoň tak vysoká u 6 z 1 000."
fakta = ["I329"]
soubory = ["offer_run.txt", "turns_run.txt", "turns_ring1_run.txt", "kinds_run.txt", "nulls_run.txt", "mirror_run.txt", "lines_59_run.txt", "index_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 16. 11. 2026)"
```

## Proč

Hranice sousedních položek prstence 4 je dvojice znaků, kterou text píše jako šev dvou slov ([I328](../2026-11-16_ring_windows/README.md)). To říká, co šev je, ale ne, kde kolo stojí. Když nit, která na prstenci 4 ukazuje šev, ukazuje zároveň na jiném prstenci začátek dalšího slova, pak je v textu vidět, jak jsou ty dva prstence proti sobě pootočené: při správném pootočení napíše jedna nit šev i začátek slova, při jiném ne.

## Co vyšlo

Pravidlo: nit stojí na hranici dvou sousedních položek prstence 4, `X|Y` (X poslední znak položky, Y první znak další). Předchozí slovo textu končí na X. Další slovo začíná N znaky (2 nebo 3), které má prstenec 3 od téže niti dál; první z nich je Y a běh po prstenci nehledí na konec položky. Druh švu je dvojice X + začátek slova (`y|da`: slovo na `-y`, další na `da-`).

Text: čtyři stránky v RemoteFoxově čtení (f66r, f58r, f49v, f85r1) a zbytek rukopisu v přepisu ZL po jazycích A a B. Lavice s vysokým znakem je čtená jako holý vysoký znak; slovo je jeho první čtení ve znacích kola.

**Které číslo je který úhel.** Skript měří každý prstenec od jeho vlastního počátku, konce poslední položky: prstenec 4 od 288,40°, prstenec 3 od 295,55°. „Místní pootočení“ 59 je tedy rozdíl těch dvou místních úhlů. Na kole, jak je nakreslené, to znamená: **nit na úhlu a prstence 4 stojí na prstenci 3 na úhlu a + 66,15°** (59 + 295,55 − 288,40). Výpisy uvádějí oboje (`local turn 59 (shift 66.15)`); níž je „při 59“ vždy místní pootočení.

**Kontrola, kterou to neprošlo** (`offer_run.txt`, všechen text, dva znaky, 500 rozdání). Dvě otázky: kolik druhů švu nabízí při každém pootočení sama kresba, bez textu (hranice `X|Y` prstence 4 nad během dvou znaků prstence 3, který začíná Y), a kolik míst by text napsal, kdyby se konec slova a začátek dalšího potkávaly jen podle svých četností (slov končících na X krát slov začínajících tím během, děleno počtem slov).

- Kresba při místním pootočení 59 nabízí 12 druhů švu, nejvíc ze všech pootočení (průměr 3,7). Rozdané prstence mají špičku nabídky 9,32 (7 až 13); aspoň 12 jich má 16 z 500. Špička při 59 tedy stojí na kole už bez textu, a ani tam není silná: hledalo se přes 360 pootočení a dvě dvojice prstenců.
- Text z těch 12 píše 10. Zbylé dva (`v|lo`, `f|sy`) text nemá vůbec.
- Míst text píše 2 808, ze samotných četností vychází 2 790, poměr 1,006. Přes všechna pootočení dohromady 1,009.

| šev | text píše | ze samotných četností |
|---|---|---|
| `-y da-` | 938 | 847,1 |
| `-y ot-` | 775 | 761,4 |
| `-n da-` | 290 | 345,2 |
| `-r ot-` | 287 | 277,8 |
| `-l ok-` | 283 | 317,1 |
| `-y tch-` | 125 | 104,0 |
| `-r od-` | 47 | 31,8 |
| `-l od-` | 32 | 33,3 |
| `-s da-` | 23 | 65,9 |
| `-s ych-` | 8 | 6,5 |

Text tedy nepíše švy, které to pootočení nabízí, častěji, než by je psal bez kola. Čísla níž jsou míra, jak vyšla; o poloze kola neříkají nic, co by neřekla kresba a četnosti znaků.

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

Špička míry potřebuje nakreslené pořadí obou prstenců; to sedí s tím, že ji dělá kresba.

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

Poloha prstence 4 proti prstenci 3 z toho neplyne. Při pootočení o 66,15° leží na kresbě nejvíc hranic prstence 4 nad stejným znakem prstence 3 (tabulka „co leží proti čemu“ je popis kresby), ale text ty švy píše jen tolikrát, kolik dají četnosti znaků na konci a na začátku slov. Špička v počtu druhů proti rozdaným prstencům je špička nabídky kresby, ne textu.

Hypotézy agentky kola „prstenec 4 nese šev, pod touž nití na prstenci 3 začíná další slovo“ a „prstenec 3 je proti prstenci 4 pootočený o 66,15°“ touhle kontrolou neprošly.

**Meze:**

- Kontrola proti četnostem je spočítaná pro dva znaky a všechen text; pro tři znaky a po částech textu ne.
- Samotná nabídka kresby při 59 (12 druhů, 16 z 500 rozdání) je slabá odchylka po hledání přes 360 pootočení; bez textu podle začátků položek ta poloha nevyčnívá (50 z 1 000 do 3°, 718 z 1 000 do 1,5°).
- Zkoušeno osm kombinací míry (prstenec 4 s prstencem 1 nebo 3, dva nebo tři znaky, druhy nebo místa).
- Zrcadlové pravidlo při témž pootočení nedává nic: hodnota při 59 je 213. z 360 a špička je jinde (208).
- Pravidlo pokrývá 141 z 1 001 švů čtyř stránek (14 %); švy před `q-`, `ch-`, `sh-` na hranicích prstence 4 nejsou.
- V počtu míst v textu špička při 59 není všude: jazyk B se dvěma znaky ji má při 110, jazyk A se třemi při 299.
- Slovo je v míře jen své první čtení; jen běhy do deseti znaků; nit smí stát kdekoli v mezeře mezi položkami a půl stupně za ní.

**Soubory:** `offer_run.txt` (nabídka kresby, co text píše a co dají samotné četnosti), `turns_run.txt` (míra po textech, prstenec 4 + 3), `turns_ring1_run.txt` (prstenec 4 + 1), `kinds_run.txt` (druhy švu při špičce a co leží proti čemu, dva a tři znaky), `nulls_run.txt` (který prstenec špičku nese), `mirror_run.txt` (zrcadlové pravidlo), `lines_59_run.txt` (řádky čtyř stránek při jednom pootočení), `index_run.txt` (bez textu).
