# f57v čtená jako doslovný nákres kotoučů

> !! **Odpověď.** Stránka vypadá jako nákres kotouče, ale jako pomůcka na text rukopisu nefunguje. Pro nákres mluví kružnice z jednoho vpichu s nápadně stejnými rozestupy (stejně pravidelné jsou jen 1 % náhodných sad poloměrů) a řada sedmnácti značek čtyřikrát dokola, každé opakování nad jednou postavou. Proti mluví všechno, co jde změřit na obsahu: položky „značky + slovo“ nemají žádné pravidlo, sedm ze šestnácti značek řady se v textu rukopisu skoro nevyskytuje (každé písmeno latiny a italštiny má aspoň 0,8 %), prázdné pásy jsou holý pergamen a nápisy u postav nejsou jedno slovo prošlé čtyřmi nastaveními.

*Zadání RemoteFox, 3. 10. 2026: je f57v doslovný nákres kotoučů, případně s popisky nebo ukázkami toho, co ze šifrování vychází? Dosavadní měření stránky jako převodní tabulky čtené po paprsku je v `docs/pozorovani/f57v_kotouc.md` a tady se neopakuje. Skript `scripts/archive/analysis/f57v_device.py`, výpis `data/results/2026-10-03_f57v_device/f57v_device_run.txt`; spouští se z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/f57v_device.py > f57v_device_run.txt` (asi 5 minut). Podklady: `data/f57v_prstence.tsv`, `data/f57v_polozky.tsv`, sken `data/scans/f57v.jpg`, nákres `images/cisla/f57v_prepis.svg`.*

Kde se kreslí pomůcka (bod 6), stránka neříká, jaká písmena vstupu značky nesou. Abecedu vstupu jsem doplnil sám: sedmnáct značek je sedmnáct písmen latinky podle abecedy (`A B C D E F G I L M N O P R S T U`; H vynechané, Q a K psané C, X a Z psané S, Y a J psané I, V psané U). Tabulky v pomůckách jsou tedy z poloviny vymyšlené; ze stránky je jen pořadí značek, čtvrtý prstenec a položky.

## Shrnutí

| čtení | co předpovídá | co vyšlo | verdikt |
|---|---|---|---|
| 1. Položka je ukázka „vstup → výstup“, první značka dává začátek slova, poslední konec | stejná značka ve stejném prstenci, stejný začátek (konec) slova | v 1. prstenci 0 ze 3 opakování značky (zamíchaná slova 0,5); ve 3. prstenci se žádná značka neopakuje, takže se to tam změřit nedá | neplatí, kde se to dá změřit |
| 1. Slovo je vstup, značky výstup | stejný začátek slova, stejná značka | 0 z 10 opakování (zamíchaná 0,95) | neplatí |
| 1. Značky jsou čísla poloh v řadě sedmnácti | všechny značky položek stojí v řadě; místo souvisí se slovem | 25 z 32 značek v řadě, mimo ni `s` třikrát, `a`, `g`, `sh`, `ch`; místo první značky proti délce slova −0,12 (náhodně stejně nebo víc 67 %) | spíš ne |
| 1. Prstenec = nastavení, 3. prstenec je 1. pootočený | pro nějaké pootočení sedí začátky slov | nejlepší pootočení 1 ze 6 položek, stejně jako po zamíchání | neplatí |
| 2. Řada sedmnácti je obvod kotouče s předními nebo zadními kusy slova | značky = okrajové znaky kusů | 8 z 10 běžných značek je okrajovým znakem kusu; náhodných 10 znaků podle četnosti dá 7,4 (stejně nebo víc 46 %) | nerozhodne; řada má znaky jednotlivých míst slova a chybí jí `e a i n ch sh q s` |
| 3. Prázdné pásy jsou mezery mezi kotouči | ryska, vpich nebo stopa v pásech | inkoust 1,9 až 2,6 % (holý pergamen vně kruhu 2,3 %), žádná soustředná stopa, tečky jako na pergamenu | nic tam není |
| 3. Poloměry v jednoduchém poměru | poměry blízko 1/2, 2/3, 3/4 | 2 ze 7 do 1 % (náhodně 1,6); stejné kroky ano (kolísání 9,5 bodu, náhodně 22; lepší jen 1 %) | stejný krok kružítka ano, poměry ne |
| 4. Čtvrtý prstenec je druhý kotouč | 17 různých značek, pořadí řady nebo zrcadlo | 28 znaků, 16 různých, `l` pětkrát; sousedé v pořadí řady 0 (zamíchané 1,4), v obráceném 1 (1,4) | ne |
| 5. Nápisy jsou výstupy téhož vstupu ve čtyřech nastaveních | stejný vzor opakování znaků, žádný společný začátek | čtyři různé vzory; všechny začínají `o`, což u popisků jiných kruhových stránek vyjde ve 11 až 19 % | ne; podobnost je móda popisků |
| 7. Řetěz: postava podává slovo další, ta posílá jiné | stejná operace v každém kroku, cyklus délky 4 | žádná operace ve všech čtyřech krocích; opakované operace na úrovni náhody (23 %); druhý znak `t → p → l → t → t` není pravidlo | ne |
| 6. Pomůcka 1: kotouč 17 značek proti 17 písmenům | text rukopisu přečtený zpět dá rozložení písmen jako jazyk | přečte se 55 % znaků a 11 % slov celých; 12 ze 17 písmen; vzdálenost seřazených četností od latiny 0,32 (latina proti italštině 0,05, proti rovnoměrnému 0,24) | nedává smysl |
| 6. Pomůcka 2: 2. prstenec proti 4., jak stojí | čitelný převod | 17 značek dá 11, 9, 6 a 6 různých výstupů; zpět čte 20 až 43 % znaků, vzdálenost od latiny 0,50 | nedává smysl |
| 6. Pomůcka 3: tabulka položek | zapíše latinský text | v tabulce je 5,8 % dvojic písmen latinského textu (italština 9,1 %); zpět: 4,3 % slov rukopisu jsou slova tabulky, skoro všechno `daiin` a `aiin` | nedává smysl |

## 1. Položky jako ukázky „vstup → výstup“

Položek je 20 (`data/f57v_polozky.tsv`): 12 v prvním prstenci, 8 ve třetím, 15 z přepisu a 5 doplněných podle skenu.

![Rozvinuté prstence f57v s položkami značek a slov, pod nimi přepis](../../images/cisla/f57v_pasy.jpg)

| prstenec | značky | místa v řadě | slovo | předpona / jádro / koncovka |
|---|---|---|---|---|
| 1 | `v` | 5 | `saly` | s / al / y |
| 1 | `o d` | 1 3 | `soefchees` | s / oefchees / - |
| 1 | `f o` | 9 1 | `rkedam` | - / rked / am |
| 1 | `sh` | - | `ofol` | o / f / ol |
| 1 | `s y` | - 15 | `daiir` | d / aii / r |
| 1 | `a r` | - 4 nebo 12 | `opaiin` | o / p / aiin |
| 1 | `d o l` | 3 1 2 | `shkeal` | - / shke / al |
| 1 | `o k` | 1 7 | `sher` | - / she / r |
| 1 | `y` | 15 | `soeos` | sken |
| 1 | `l g` | 2 - | `sos` | sken |
| 1 | `v r` | 5 4/12 | `okeey` | sken |
| 1 | `s` | - | `aiin` | sken |
| 3 | `o d` | 1 3 | `okeeod` | o / keeod / - |
| 3 | `l o` | 2 1 | `lkeeol` | - / lkee / ol |
| 3 | `s y` | - 15 | `chedaiin` | - / ched / aiin |
| 3 | `k` | 7 | `eeety` | - / eeet / y |
| 3 | `x` | 6 | `deeodal` | d / eeod / al |
| 3 | `ch` | - | `kedar` | - / ked / ar |
| 3 | `‹172›` | 17 | `daiin` | d / - / aiin |
| 3 | `v` | 5 | `daiin` | sken |

**Jak se měří.** Pravidlo „značka → kus slova“ jde ověřit jen tam, kde stejná značka stojí víckrát. Míra: kolik položek pravidlo vysvětlí nad samozřejmost (u každé značky počet nejčastějšího kusu minus jedna). Kontrola: táž slova zamíchaná mezi položkami, 20 000krát. Kontrola zasazeným signálem: slova postavená přesně podle pravidla (první značka → přední kus, poslední značka → zadní kus) se značkami, jaké na stránce jsou.

| | opakování, která můžou pravidlo ověřit | vysvětleno | zamíchaná slova | stejně nebo víc |
|---|---|---|---|---|
| 1. prstenec, první značka → první znak slova | 3 | 0 | 0,46 | 100 % |
| 1. prstenec, první značka → předpona | 3 | 0 | 0,67 | 100 % |
| 1. prstenec, poslední značka → poslední znak | 2 | 0 | 0,21 | 100 % |
| 1. prstenec, poslední značka → koncovka | 2 | 0 | 0,15 | 100 % |
| 3. prstenec, cokoli | 0 | | | |
| oba prstence jako jedno nastavení, první značka → první znak | 7 | 0 | 0,98 | 100 % |
| oba prstence, poslední značka → předpona (nejlepší ze všech dvanácti spojení) | 7 | 3 | 1,89 | 27 % |
| zasazené pravidlo, 1. prstenec, první značka | 3 | 3 | 0,23 | 0,0 % |
| zasazené pravidlo, 1. prstenec, poslední značka | 2 | 2 | 0,19 | 0,8 % |

- **V prvním prstenci pravidlo není.** Tři značky stojí dvakrát (`o` před `soefchees` a `sher`, `v` před `saly` a `okeey`, `s` před `daiir` a `aiin`) a pokaždé je za nimi slovo s jiným začátkem. Zasazené pravidlo by míra na týchž místech našla (3 ze 3, náhodou nikdy).
- **Ve třetím prstenci se to změřit nedá.** Osm položek, osm různých značek. Jakékoli přiřazení je tam „konzistentní“, protože nic se neopakuje.
- **Obráceně (slovo je vstup, značky výstup):** v obou prstencích dohromady začíná deset dvojic slov stejným znakem a stejnou první značku nemá žádná (náhodou 0,95). `daiin` stojí ve třetím prstenci dvakrát, jednou za `‹172›`, jednou za `v`.
- **Slovo obsahuje své značky:** všechny ve 2 z 20 položek (`okeeod`, `lkeeol`), náhodou 1,76; aspoň jednu v 5, náhodou 6,45.
- **Značky jako čísla poloh:** 25 z 32 značek položek stojí v řadě sedmnácti; mimo ni je `s` třikrát, `a`, `g`, `sh`, `ch`. Dvojice se v rámci jednoho prstence nikdy neopakuje, takže pravidlo „dvojice míst → slovo“ změřit nejde. Místo první značky nesouvisí s délkou slova (−0,12) ani s počtem `e` (−0,31, náhodně stejně silné nebo silnější ve 29 %).
- **Prstenec = nastavení:** kdyby třetí prstenec byl první se značkami pootočenými o k míst, začínalo by slovo pod značkou m ve třetím prstenci jako slovo pod značkou m + k v prvním. Nejlepší pootočení (k = 4) sedí v 1 ze 6 položek, stejně jako průměr nejlepšího pootočení po zamíchání.
- **Tři společné skupiny:** `[o d]` dá `soefchees` a `okeeod`, `[s y]` dá `daiir` a `chedaiin`, `[v]` dá `saly` a `daiin`. Přepis jednoho slova na druhé má 6, 3 a 3 změny a společnou mají dva přepisy jednu změnu (náhodné dvojice slov z obou prstenců 0,74; stejně nebo víc 52 %).

## 2. Řada sedmnácti jako obvod kotouče

Řada: `o l d r v x k m p ‹169› t r ‹170› ‹171› y c ‹172›`. Z toho je deset různých běžných znaků textu (`c d k l m o p r t y`, `p` a `f` jako jedno místo, `r` na dvou místech), šest znaků se v textu nevyskytuje nebo skoro ne (`v`, `x` a čtyři vzácné tvary), `c` samo stojí v 0,07 % znaků.

17 nejčastějších předních kusů: `ch qok d sh - ok o ot s qot k cth qo t yk yt y`; zadních: `y dy aiin ol ar al or ain - l o ody r am air s os` (`docs/pozorovani/krouzky.md`).

| z deseti běžných značek řady | řada | 10 náhodných znaků abecedy, každý stejně pravděpodobný | stejně nebo víc | 10 náhodných znaků podle četnosti v textu | stejně nebo víc |
|---|---|---|---|---|---|
| první znak některého předního kusu | 5 (`o d k t y`) | 4,0 | 34 % | 5,6 | 88 % |
| poslední znak některého zadního kusu | 5 (`o l r m y`) | 2,8 | 6 % | 3,9 | 23 % |
| jedno nebo druhé | 8 | 5,6 | 5 % | 7,4 | 46 % |

- **Proti rovnoměrně vybraným znakům je řada „okrajová“ (5 %), proti znakům vybraným podle četnosti ne (46 %).** Řada má běžné znaky textu a běžné znaky stojí na okrajích kusů. Rozhodnout to nejde: řada odpovídá kusům slova přesně tak, jak by jim odpovídalo deset běžných znaků.
- **Co je vidět jasněji, je co chybí.** Řada nemá `e` (11,8 % znaků textu), `a` (8,5 %), `ch` (6,7 %), `i` (4,5 %), `n` (3,9 %), `q` (3,6 %), `sh` (2,8 %), `s` (1,5 %). Po místech slova (`docs/pozorovani/krouzky.md`): začátek má `o d y` a nemá `q s`; lavice nemá nic; vysoký znak má všechny čtyři `k t p f`; počet `e`, `a` a počet `i` nemá; `d` má; koncový znak má `r l m` a nemá `n s`; `y` má. Řada tedy obsahuje znaky, které ve slově stojí samy na jednom místě, a nemá znaky, které tvoří řetězy (`ee`, `aiin`, `ch`, `qo`). Je to pozorování po prohlédnutí, ne test.
- Na kotouči je 55 % znaků textu. Na kotouč s předními kusy (`qok`, `cth`, `yk`) by se jednotlivé znaky nehodily; jako číslování poloh by šly, ale stránka žádné spojení značka ↔ kus neukazuje.

**Proč čtyřikrát.**

| opakování | od | do | střed | hlava postavy | rozdíl | začátek od úhlopříčky |
|---|---|---|---|---|---|---|
| 1 | 308,6° | 46,3° | 357,5° | 12° | 14,5° | −6,4° |
| 2 | 46,3° | 135,2° | 90,8° | 95° | 4,2° | +1,3° |
| 3 | 135,2° | 219,9° | 177,6° | 178° | 0,4° | +0,2° |
| 4 | 219,9° | 308,6° | 264,2° | 273° | 8,8° | −5,1° |

- Opakování začínají 0° až 6° od úhlopříček a jejich středy leží 0° až 15° od hlav postav. Čtyři opakování jsou tedy rozvržená na čtyři postavy, ne jen dopsaná, dokud zbývalo místo.
- Při rozteči prvního opakování (5,77°) by obvod pojal 62 značek, tedy 3,67 opakování. Písař od druhého opakování zhustil (5,27°, 5,03°, 4,87°), aby se vešla čtyři. Kdyby šlo jen o vyplnění obvodu, stačilo psát dál a skončit, kde místo dojde.
- Čtyři opakování nejsou čtyři nastavení kotouče: jsou skoro stejná (liší se jen `f`/`p` na 9. místě a `I`/`c` na 16.), a stejná stupnice čtyřikrát nic nenastavuje. Kotouč se sedmnácti polohami má sedmnáct nastavení, ne čtyři. Sedí to spíš na „jedna řada ke každé postavě“ (oddíly, ruce, osoby) než na mechaniku.

![Řada sedmnácti značek na f57v ve čtyřech opakováních pod sebou](../../images/cisla/f57v_rada_ctyrikrat.jpg)

## 3. Prázdné pásy

Rozvinul jsem každý pás do pruhu (0,2° na sloupec) a odečetl rozmazané pozadí. Kontrola je holý pergamen vně kruhu (poloměr 1200 až 1275, úhly 115° až 250°). Soustředná stopa: v každém úseku 10° nejtmavší řádek mediánů, z úseků medián; stejně měřené narýsované kružnice dají −6 až −50 stupňů šedi (vnější jsou bledé).

| pás | inkoust | soustředná stopa | podíl hloubky kružnice | drobných teček na 100 000 bodů | drsnost povrchu |
|---|---|---|---|---|---|
| prázdný 601 až 677 | 1,90 % | −2,0 | 8 % | 43,8 | 7,97 |
| prázdný 783 až 871 | 1,96 % | −2,6 | 10 % | 41,7 | 7,98 |
| prázdný 971 až 1069 | 2,59 % | −2,7 | 10 % | 64,6 | 8,31 |
| holý pergamen vně kruhu | 2,25 % | −3,5 | 13 % | 41,5 | 7,78 |
| popsaný prstenec (pro srovnání) | 11,9 až 15,2 % | | | 51 až 148 | 9,7 až 10,2 |

- **V pásech není nic, co by nebylo na holém pergamenu.** Inkoustu je tam tolik co vně kruhu (a ten, který tam je, jsou ocasy vysokých znaků sousedních prstenců a průsvit z druhé strany listu). Soustředná ryska by se ukázala jako stopa blízko hloubky kružnice; žádný pás nemá víc než pergamen vně kruhu. Teček je v nejvnějším pásu o něco víc (64,6), ve dvou vnitřních stejně jako na pergamenu.
- Pohledem na rozvinuté pásy se zesíleným kontrastem: žádný vpich, žádná čárka napříč, žádná stopa po čepu nebo výřezu. Střed: tečka v kroužku uprostřed leží 21 bodů od společného středu kružnic (`docs/pozorovani/f57v_kotouc.md`), takže vpich kružítka to není.
- **Poloměry:** 514, 601, 677, 783, 871, 971, 1069, 1180; kroky 87, 76, 106, 88, 100, 98, 111 (průměr 95, kolísání 12 %).

| | f57v | náhodné poloměry (stejný rozsah, kroky aspoň 60 bodů) | stejně dobré nebo lepší |
|---|---|---|---|
| poloměry do 1 % od jednoduchého zlomku vnějšího (jmenovatel 2 až 6) | 2 ze 7 (601 blízko 1/2, 783 blízko 2/3) | 1,6 | 53 % |
| všechny poloměry jako násobky jedné jednotky | 0,121 | 0,145 | 21 % |
| stejné kroky (odchylka od pravidelného žebříku, body) | 9,5 | 22,2 | 1 % |

- **Kružítko se posouvalo o skoro stejný krok** (asi 95 bodů, tedy jeden pás), a popsané i prázdné pásy jsou stejně široké. To je rýsování linek po jednom kroku, jak se rýsují řádky. Jednoduché poměry (polovina, dvě třetiny) v tom nejsou nad náhodu.
- Pro otočné kotouče by prázdný pás nebyl potřeba: kotouče se kladou na sebe a vidět je jen okraj každého. Stejně široké mezery mezi všemi prstenci odpovídají spíš psaní do každé druhé linky.

## 4. Čtvrtý prstenec

Kusy: `o v l r m aiin d ‹170› c f s y l k x l r ‹171› ar o r a t l s d y dar teodar otodal sheky oteeody x s l`. Jednotlivých znaků je 28 (přepis jich má 27, protože `‹171›` a `ar` píše dohromady), slov 7.

- **Znaky:** 16 různých. `l` pětkrát, `r` a `s` třikrát, `o d y x` dvakrát, ostatní jednou. 24 z 28 stojí v řadě sedmnácti, mimo ni `s` (třikrát) a `a`. Z řady chybí `‹169›` a `‹172›`.
- **Úseky mezi slovy:** `o v l r m` (5) | `d ‹170› c f s y l k x l r ‹171›` (12) | `o r a t l s d y` (8) | `x s l` (3). Prvních sedmnáct znaků má jen 14 různých, druhý kotouč o sedmnácti polohách by jich měl 17.
- **Pořadí řady ani zrcadlo:** místa v řadě jdou `1 5 2 4 8 3 13 16 9 - 15 2 7 6 2 4 14 1 4 - 11 2 - 3 15 6 - 2`.

| | čtvrtý prstenec | zamíchané pořadí | stejně nebo víc | prstenec opakující řadu (kontrola) |
|---|---|---|---|---|
| sousedé v pořadí řady | 0 | 1,43 | 100 % | 27 z 27 |
| sousedé v obráceném pořadí | 1 | 1,44 | 78 % | |
| nejdelší rostoucí úsek | 3 | 3,26 | 91 % | 17 |
| dvojice, které se opakují | 1 (`l r`) | 0,86 | 63 % | |

Čtvrtý prstenec je zásoba týchž značek v pořadí, které z řady nevychází a samo se neopakuje. Druhý kotouč to není.

![Čtvrtý prstenec f57v, jednotlivé značky a slova](../../images/cisla/f57v_ctvrty_prstenec.jpg)

## 5. Postavy, střed a nápisy

**Co dělají postavy** (pohledem na sken, polohy dlaní z `docs/pozorovani/f57v_kotouc.md`; úhel po směru hodin od horního okraje):

| postava | hlava | kam hledí | ruce |
|---|---|---|---|
| horní | 12° | tvář není vidět (hlava je chomáč rozježených vlasů, spíš zezadu) | pravá natažená k vnitřní kružnici na 37°, levá svěšená, dlaň na 310° u paprsku `arkaldy` |
| pravá | 93° | dolů, k dolní postavě | drží kulatý předmět na 119°, ke středu |
| dolní | 182° | vlevo (po směru hodin, k levé postavě) | jedna zvednutá k předmětu pravé postavy (dlaň na 137°, 18° a 19 bodů od předmětu), druhá natažená vlevo podél kružnice (215°) |
| levá | 270° | dolů ke středu (nejisté) | natažená dolů k dolní postavě, dlaň na 236°, 21° od dlaně dolní postavy |

Střed je laločnatý obrys s kroužkem a tečkou. Žádná postava nemá v ruce ukazovátko ani nesahá na druhý prstenec.

![Střed f57v: čtyři postavy, laločnatý obrys uprostřed a nápisy mezi postavami](../../images/cisla/f57v_stred.jpg)

**Osm [nápisů](../popisky/f57v.md)** (čtyři po obvodu u postav, čtyři paprsky v mezerách):

| nápis | znaků | předpona / jádro / koncovka | vzor opakování znaků |
|---|---|---|---|
| `otodaram` | 8 | o / todar / am | 1.2.1.3.4.5.4.6 |
| `oparairdly` | 10 | o / parairdl / y | 1.2.3.4.3.5.4.6.7.8 |
| `olkeedal` | 8 | o / lkeed / al | 1.2.3.4.4.5.6.2 |
| `otardaly` | 8 | o / tardal / y | 1.2.3.4.5.3.6.7 |
| `arkaldy` | 7 | - / arkal / dy | |
| `ara?arar` | 8 | - / ara?ar / ar | |
| `okeely` | 6 | o / keel / y | |
| `ocfhor okear` | 4 + 5 | o / cfh / or; o / ke / ar | |

Kontrola: popisky a paprsky jiných stránek s kruhy (oddíly C, A, Z; slova o pěti a více písmenech; 736 slov na 26 stránkách), devět náhodných 20 000krát; zvlášť náhodných devět stejné délky (±1 znak) a devět z jedné stránky.

| | f57v | devět náhodných | stejně podobné nebo víc | devět stejné délky | | devět z jedné stránky | |
|---|---|---|---|---|---|---|---|
| průměrná vzdálenost dvou nápisů (0 stejné, 1 nic společného) | 0,719 | 0,759 | 21 % | 0,752 | 22 % | 0,713 | 48 % |
| podíl začínajících na `o` | 0,78 | 0,58 | 20 % | 0,63 | 29 % | 0,60 | 36 % |
| dvojice se stejným posledním znakem | 0,25 | 0,30 | 59 % | 0,26 | 49 % | 0,30 | 61 % |
| dvojice se stejnými dvěma posledními | 0,11 | 0,07 | 26 % | 0,08 | 29 % | 0,08 | 31 % |

- **Nápisy si nejsou podobné víc, než si bývají popisky jedné stránky.** Devět popisků z jedné stránky je v průměru stejně podobných (0,713 proti 0,719).
- **Všechny čtyři popisky postav začínají `o`.** U popisků jiných kruhových stránek začíná na `o` 58 %, čtyři ze čtyř tedy vyjdou náhodou v 11 %. To je známá móda popisků (`ot-`, `ok-`, `op-`, `ol-`), ne stopa pomůcky.
- **Čtyři nastavení téhož vstupu by vypadala jinak.** Kontrola: slovo AMICUS zapsané kotoučem sedmnácti při nastaveních 0, 4, 8, 12 dá čtyři slova se stejným vzorem opakování (1.2.3.4.5.6 čtyřikrát) a pokaždé s jiným prvním znakem, protože pootočený kotouč změní každý znak. Popisky postav mají čtyři různé vzory a stejný první znak, tedy přesný opak.
- Z 64 znaků nápisů je 42 v řadě sedmnácti; ostatní (`a`, `e`, `cfh`) v ní nejsou, takže výstupem kotouče se značkami řady nápisy být nemůžou.

## 6. Pokus o použití

Tři pomůcky postavené doslova z toho, co stránka nabízí (kotouč se sedmnácti značkami, druhý prstenec proti čtvrtému, tabulka položek) a varianta se značkami jako čísly poloh dvou kotoučů jsou popsané a změřené jako [F1 až F3](../hypotezy_agenti/mechanismus.md#f1-az-f3-tri-pomucky-postavene-doslova-podle-f57v) v `docs/hypotezy_agenti/mechanismus.md`, skupina (b). Všechny tři nedávají smysl: F1 přečte z textu rukopisu 55 % znaků a sedm jeho značek v textu skoro nestojí, F2 nejde přečíst zpět (17 značek dá 6 až 11 výstupů), F3 zapíše 5,8 % dvojic písmen latinského textu.

## 7. Řetěz: postava podává slovo další postavě

Čtení RemoteFox: stránka vypadá, jako by jedna postava „házela“ slovo na druhou a ta posílala dál jiné. Test: totéž slovo prochází čtyřmi nastaveními.

![Čtyři postavy na f57v, mezi nimi obvodové a paprskové nápisy, šipky po směru hodin a u každé šipky nejkratší přepis jednoho obvodového nápisu na další](../../images/stroje/f57v_04_retez_postav.svg)

V každé mezeře mezi postavami leží jeden obvodový a jeden paprskový nápis: horní → pravá `otodaram` / `ara?arar`; pravá → dolní `oparairdly` / `okeely`; dolní → levá `olkeedal` / `ocfhor okear`; levá → horní `otardaly` / `arkaldy`.

**(a) Nejkratší přepisy po směru hodin** (x→y záměna, −x vypuštění, +y vložení; v závorce posun v řadě sedmnácti, kde jsou oba znaky v řadě):

```
po obvodu
otodaram   -> oparairdly  7 změn z 10: t→p(+15) o→a d→r(+1) +i +d a→l m→y(+7)
oparairdly -> olkeedal    8 změn z 10: −p −a r→l(+15) a→k i→e r→e l→a y→l(+4)
olkeedal   -> otardaly    5 změn z 8:  −l k→t(+4) e→a e→r +y
otardaly   -> otodaram    5 změn z 8:  −a r→o(+14) +r l→a y→m(+10)
paprsky
ara?arar   -> okeely      8 změn z 8:  −a −r a→o ?→k a→e r→e a→l r→y(+11)
okeely     -> ocfhorokear 7 změn z 9:  +o +cfh +r k→o(+11) e→k l→a y→r(+6)
ocfhorokear-> arkaldy     8 změn z 9:  −o −cfh o→a o→k(+6) k→a e→l a→d r→y(+11)
arkaldy    -> ara?arar    5 změn z 8:  +a k→? l→r(+2) d→a y→r(+6)
```

Po kusech: první znak obvodových nápisů je `o` čtyřikrát, druhý `t p l t`, počet `e` 0, 0, 2, 0, koncovka `am`, `y`, `al`, `y`, délka 8, 10, 8, 8. Proti směru hodin jsou to tytéž kroky pozpátku, míry níže se nemění; směr řetězu z textu nevyplývá.

**(b) Kontrola** stejnými mírami na náhodných popiscích jiných kruhových stránek, každý stejné délky jako nápis f57v na svém místě (±1 znak), 5 000krát; zvlášť ze všech stránek a z jedné stránky:

| míra | po obvodu | náhodně | stejně pravidelné | paprsky | náhodně | stejně pravidelné | obvod a paprsek střídavě (8) | náhodně | stejně pravidelné |
|---|---|---|---|---|---|---|---|---|---|
| průměrný krok (podíl přepsaného slova) | 0,69 | 0,75 | 23 % | 0,82 | 0,74 | 81 % | 0,68 | 0,75 | 16 % |
| operace ve dvou a více krocích | 2 (`−a`, `l→a`) | 0,88 | 23 % | 2 (`r→y`, `y→r`) | 0,94 | 25 % | 9 | 4,94 | 5 % |
| totéž na stejném místě slova | 1 | 0,15 | 12 % | 0 | 0,27 | 100 % | 2 | 1,40 | 40 % |
| všechny začínají stejným znakem | ano | 0,19 | 19 % | ne | | | ne | | |
| různých druhých znaků | 3 | 3,23 | 62 % | 3 | 3,18 | 64 % | 6 | 5,09 | 91 % |
| záměny, které jsou jedním posunem v řadě | 2 | 1,64 | 56 % | 3 (+11) | 1,51 | 5 % | 3 | 2,43 | 41 % |

- **Žádná operace není ve všech čtyřech krocích** ani v jedné ze tří verzí řetězu. Ve dvou krocích se opakuje to, co se opakuje i u náhodných čtveřic popisků (23 až 25 %).
- Dvě čísla jsou na hraně: střídání obvod/paprsek má 9 opakovaných operací (náhodně 4,9; stejně nebo víc 5 %, z jedné stránky 7 %) a paprsky mají třikrát posun +11 (5 %). Je to 18 měření, takže jedno nebo dvě kolem 5 % vyjdou i náhodou. Opakované operace u střídání jsou běžné záměny konců (`r→y`, `a→l`, `o→a`), ne jedna stejná.
- Že čtyři obvodové nápisy začínají stejným znakem, mají nejvýš tři různé druhé znaky a průměrný krok 0,69 nebo menší, vyjde u náhodných čtveřic stejné délky v 7,9 %.
- **Druhý znak `t → p → l → t` není pravidlo:** jako „znak → další znak“ dává `t` jednou `p` a jednou `t` (`otardaly` → `otodaram`). V řadě sedmnácti jsou to místa 11, 9, 2, 11, kroky 15, 10, 9, 0; stálý posun to není.
- **Kontrola zasazeným řetězem:** AMICUS zapsané kotoučem při nastaveních 0, 4, 8, 12 má průměrný krok 1,00 (změní se každý znak) a 15 z 24 záměn je týž posun. Řetěz přes pootočený kotouč tedy dává slova úplně jiná, ale se stálou operací; nápisy f57v jsou si naopak podobné a stálou operaci nemají.

**(c) Operace jako pravidlo stroje.** Protože společná operace nevyšla, není co použít čtyřikrát dokola. Obecně: kotouč se sedmnácti polohami se po čtyřech stejných pootočeních nevrátí (17 není dělitelné čtyřmi; vrátí se až po sedmnácti). Cyklus délky 4 by potřeboval kotouč o 4, 8, 12 nebo 16 polohách. Dvojice z 1. a 3. prstence: `soefchees` → `okeeod` 6 změn (`−s −e f→k ch→e e→o s→d`), `daiir` → `chedaiin` 3 změny (`+ch +e r→n`), `saly` → `daiin` 3 změny (`s→d l→ii y→n`); společná operace mezi nimi jedna (náhodné dvojice 0,74, stejně nebo víc 52 %).

**(d) Směr podávání.** Dlaně se scházejí ve dvou mezerách: pravá postava drží předmět na 119° a dolní k němu zvedá ruku (137°); dolní natahuje ruku na 215° a levá na 236°. V mezeře levá → horní je jen svěšená ruka horní postavy (310°), v mezeře horní → pravá jen natažená ruka horní postavy (37°). Pohledy: pravá hledí dolů (po směru hodin), dolní vlevo (po směru hodin), levá dolů ke středu (spíš proti směru), horní nejde poznat. Podávání mezi sousedy je tedy nakreslené ve dvou mezerách ze čtyř a obě míří k dolní postavě nebo od ní; jeden směr kolem dokola z rukou ani z pohledů nevychází. Nápisy leží v mezerách, kde se ruce scházejí, takže jako „co si postavy podávají“ se číst dají, ale ne jako jedno slovo měněné stále stejným krokem.

## Čím si nejsem jistý

- **Abeceda vstupu** v pomůckách je moje. Jiné pořadí písmen změní jen to, které písmeno vyjde; počet přečtených znaků, počet výstupů a zásoba znaků na tom nezávisí.
- **Položky:** dělení na značky a slovo je podle skenu (`docs/pozorovani/f57v_kotouc.md`, bod 8); `f o` může být slovo `fo` a `s aiin` slovo `saiin`. V prvním prstenci jde ověřit tři opakování, ve třetím žádné; víc stránka nedá.
- **Řada jako obvod (bod 2):** výsledek závisí na tom, s čím se srovnává. Proti rovnoměrně vybraným znakům 5 %, proti znakům podle četnosti 46 %. Druhé srovnání je podle mě správnější.
- **Pohledy postav** jsem odečetl od oka; u horní postavy tvář vidět není, u levé si nejsem jistý, jestli hledí ke středu, nebo dolů k dolní postavě.
- **Prázdné pásy:** sken je JPEG; jemná slepá ryska bez inkoustu (rydlem) by se na něm nemusela ukázat. Na skenu v šikmém světle by byla vidět; ten nemáme.
- **Poloměry:** do 1 % od jednoduchého zlomku vnějšího poloměru jsou 2 ze 7 (601 blízko 1/2, 783 blízko 2/3), náhodou 1,6; to nic neříká.
- **Bod 7:** 18 měr na třech verzích řetězu, dvě kolem 5 %; beru to jako náhodu z mnoha pokusů.
