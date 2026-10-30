# Dlužné testy z textu: sedm věcí, které byly navržené a nikdo je nespočítal

*Pozorování, 3. 10. 2026. Zadání RemoteFox: spočítat testy, které v projektu zůstaly jen jako návrh, a u každého říct, co plyne pro pomůcku. Přepis `data/ZL3b-n.txt`. Skript `scripts/archive/analysis/owed_tests.py` (jedna funkce na test, `t1` až `t7`), výpis `data/results/2026-10-03_owed_tests/owed_tests_run.txt`.*

Spuštění z adresáře `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/owed_tests.py` (celé asi 15 minut; jednotlivý test: přidat `t1` až `t7`).

## Shrnutí

- **Okraj f49v nehraje roli konce předchozího slova.** Řádek tabulky švu pro značku nepředpoví začátek řádku pod ní líp než řádek pro jinou značku (p 0,80 až 0,91). Zasazený signál by test poznal v 59 až 93 % běhů. Na f76r a f66r je to nerozhodnuto (7 až 8 řádků, resp. neznámé párování).
- **[Písmeno navíc](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) na začátku řádku se jako konec předchozího slova chová jen u `s` a `o`.** U `y` a `d`, která dělají 51 až 65 % případů, to neplatí: po slově na `-y` přijde `q-` (33 %), za písmenem `y` stojí `k`, `t`, `ch` a `q` nikdy.
- **[Šev](../../VLASTNOSTI.md#sev-mezi-slovy) přes konec řádku je opravdu přerušený a písmeno navíc ho nenahrazuje.** Poslední znak řádku říká o začátku dalšího řádku 0 ± 0,01 bitu ve všech podobách cíle; uvnitř řádku 0,09 až 0,26 bitu.
- **Směr ve střídání prvního znaku řádku je skutečný, ale cyklus to není.** Přežije kontrolu, která drží složení podle polohy v odstavci (131 proti 74 ± 10), je u rukou 1 a 2 a hluboko v odstavci. O dva řádky níž ale krok nepokračuje, žádná délka cyklu nevyčnívá a směr nepatří zvlášť základu ani písmenu navíc, jen tomu, co je na začátku řádku vidět.
- **Kontroly T2 a T4 selhaly kvůli šifře, ne kvůli testům.** Šifra M2 v `scripts/archive/keyword_cipher.py` nemá pevné značky (jedna značka má průměrně 9,6 podoby) ani vzácná jádra (14 a 41 kusů). Po opravě: T4 pozná třídy tam, kde vzácné jádro je jedno heslo (shoda 0,57 a 0,87), a závěr T4 se zužuje: vyloučená je jen tahle podoba M2. T2 najde jen 13 ze 48 pevných značek, takže zůstává nerozhodnutý.
- **Sousední řádky se neliší hlavně v jedné části slova.** Liší se málo a tam, kde se liší, se části mění spolu, ne jedna na úkor druhých. Nejvíc se mezi řádky mění vysoký znak (ruce 2 a 3), nejmíň začátek slova.
- **Jednotlivý znak mezi slovy není šev napsaný zvlášť.** Většinou je to odtržený první znak dalšího slova (`s aiin` = `saiin`, `l chedy` = `lchedy`). Po osamělém `y` přijde `q-` ve 12 až 13 %, po slově na `-y` ve 32 až 34 %. Znak `n`, druhý nejčastější konec slova, samostatně nestojí nikde: 3 z 1086 v textu a 0 ze 197 ve sloupcích a prstencích.
- **Pro pomůcku z toho plyne:** nic z testovaného neukazuje stav, který by se přenášel z konce řádku, z okraje nebo z osamělého znaku na další slovo. Přenáší se jen uvnitř řádku, ze slova na slovo. Začátek řádku se řídí tím, co je vidět nad ním, a písmeno před slovem je odnímatelný přední kus slova, ne nastavení.

## Společné pojmy

**[Tabulka švu](../../VLASTNOSTI.md#sev-mezi-slovy).** Pro každou dvojici sousedních slov uvnitř řádku: poslední znak prvního slova a začátek druhého. Začátek se bere dvakrát: první znak a první dva znaky. Řádek tabulky pro znak `y` je rozložení začátků po slovech končících na `y`. Řádek se počítá jen pro znaky, kterými končí aspoň 30 slov.

**Bity z řádku tabulky.** O kolik líp řádek tabulky předpoví daný začátek než rozložení všech začátků dohromady (dvojkový logaritmus poměru, řádek přitažený ke společnému rozložení). Kladné číslo znamená, že řádek sedí, záporné, že sedí hůř než nevědět nic.

**Písmeno navíc.** Kritérium ze `scripts/archive/analysis/extra_letter.py`: první slovo řádku se čte jako písmeno a základ, když je základ uvnitř řádků častější než celé slovo a stojí tam aspoň třikrát. Tady jen písmena `y`, `d`, `s`, `o`.

**Zamíchání a zasazený signál.** U každého testu je vedle rukopisu kontrola, kde má vyjít nula (zamíchané značky, písmena nebo řádky), a text se zasazeným signálem, kde má vyjít jasně. Bez druhého se nedá říct, jestli nula znamená „není“, nebo „test by to neviděl“.

## 1. Okraj f49v jako předchozí slovo

**Otázka.** Nastavuje značka před řádkem začátek prvního slova řádku tak, jak by ho nastavil poslední znak slova před ním?

**Jak se měřilo.** Sloupec a řádky čte `scripts/archive/analysis/column_f49v.py`. Tabulka švu je z odstavcového textu [ruky 1](../../PISARI.md#kdo-co-napsal) a podruhé z celé [podoby A](../../RUKOPIS.md#dve-podoby-textu-a-a-b), pokaždé bez stránky f49v. Pro každý řádek pod značkou, která má v tabulce řádek, se spočítají bity z řádku vlastní značky a sečtou se. Kontroly: značky zamíchané mezi řádky (5000krát) a každá značka čtená řádkem náhodné jiné značky (5000krát). Síla: do řádků se zasadí začátky vylosované z řádku tabulky pro jejich značku a spočítá se, v kolika z 300 běhů vyjde p pod 0,05. Na f76r stojí značka před blokem řádků, bere se řádek hned pod ní a podruhé celý blok; tabulka z ruky 2 a z podoby B. Na f66r přepis značky s řádky nepáruje (34 značek, 32 řádků), hledá se tedy nejlepší párování, které drží pořadí, a stejné hledání běží i na zamíchaných značkách.

![f76r, sloupec značek vlevo od řádků](../../images/cisla/f76r_okraj.jpg)

![f66r, levý okraj: sloupec slov, sloupec znaků, text](../../images/cisla/f66r_sloupec.jpg)

Ze 26 značek sloupce f49v má řádek tabulky šest: `y`, `e`, `o`, `r`, `s`, `d` (17 řádků). Na `p` a `k` končí v ruce 1 méně než 30 slov, takže tyhle značky test neumí posoudit.

![f49v, 26 značek sloupce na okraji, výřezy ze skenu](../../images/cisla/f49v_sloupec_26.jpg)

**Čísla.** Součet bitů přes řádky.

| stránka, tabulka, začátek | řádků | vlastní značka | značky zamíchané | p | jiný řádek tabulky | zasazený signál | poznáno v |
|---|---|---|---|---|---|---|---|
| f49v, ruka 1, první znak | 17 | −5,59 | −2,65 ± 3,33 | 0,81 | −2,03 ± 3,05 | +4,91 ± 3,93 | 61 % |
| f49v, ruka 1, první dva znaky | 17 | −7,98 | −3,71 ± 3,17 | 0,91 | −3,65 ± 3,19 | +8,56 ± 4,05 | 93 % |
| f49v, podoba A, první znak | 17 | −5,94 | −3,10 ± 3,30 | 0,80 | −2,14 ± 2,93 | +4,84 ± 3,78 | 59 % |
| f49v, podoba A, první dva znaky | 17 | −8,10 | −4,06 ± 3,24 | 0,89 | −3,33 ± 3,05 | +7,91 ± 3,83 | 92 % |
| f76r, řádek pod značkou, ruka 2, první znak | 7 | −0,93 | −5,93 ± 2,04 | 0,005 | | +5,50 ± 3,84 | 81 % |
| f76r, řádek pod značkou, ruka 2, první dva znaky | 7 | −2,06 | −4,50 ± 1,84 | 0,085 | | +6,42 ± 3,27 | 94 % |
| f76r, řádek pod značkou, podoba B, první znak | 8 | −0,71 | −5,88 ± 2,07 | 0,008 | | +4,77 ± 3,74 | 76 % |
| f76r, řádek pod značkou, podoba B, první dva znaky | 8 | −1,06 | −5,48 ± 1,72 | 0,003 | | +6,53 ± 3,45 | 85 % |
| f76r, celý blok, ruka 2, první znak | 20 | −11,38 | −19,86 ± 3,65 | 0,013 | | +14,00 ± 5,53 | 100 % |
| f76r, celý blok, ruka 2, první dva znaky | 20 | −11,24 | −14,68 ± 3,09 | 0,143 | | +17,31 ± 5,17 | 100 % |
| f76r, celý blok, podoba B, první znak | 23 | −12,55 | −19,23 ± 3,87 | 0,049 | | +12,98 ± 5,95 | 98 % |
| f76r, celý blok, podoba B, první dva znaky | 23 | −13,74 | −17,98 ± 3,41 | 0,117 | | +17,27 ± 5,59 | 100 % |
| f66r, nejlepší párování, podoba B, první znak | 32 | +6,16 | +1,20 ± 2,84 | 0,040 | | +10,05 ± 3,75 | 82 % |
| f66r, nejlepší párování, podoba B, první dva znaky | 32 | +0,27 | −1,27 ± 3,37 | 0,326 | | +12,73 ± 4,30 | 93 % |

Na f49v po značkách (ruka 1, první znak): pod `y` začíná pět řádků na `o o ch o y`, součet −1,41 a vlastní řádek tabulky je osmý nejlepší z devíti; pod `o` tři řádky na `q q sh` (−1,10, sedmý); pod `r` tři řádky na `ch d q` (−1,11, sedmý); pod `e` čtyři řádky na `sh q o q` (−0,08, pátý); pod `s` jeden řádek na `q` (−1,84, devátý).

**Výsledek: na f49v neplatí; na f76r a f66r nerozhodnuto.**

- Na f49v vychází vlastní řádek tabulky hůř než zamíchání i než cizí řádky, ve všech čtyřech podobách. Test přitom zasazený signál vidí v 59 až 93 % běhů, takže to není nula z nedostatku dat.
- Na f76r je p pro řádek hned pod značkou nízké (0,003 až 0,008, jen ruka 2 s prvními dvěma znaky 0,085), pro celý blok slabší (0,013 až 0,143). Součet je ale záporný všude: řádek tabulky začátky nepředpovídá, jen je zamíchání ještě horší. Dělají to dva řádky začínající na `q`, které stojí pod značkami `d` a `q`. Sedm až osm řádků víc neunese.
- Na f66r vyjde 0,040 pro první znak a 0,33 pro první dva znaky, při párování, které není známé a hledá se.
- Ze 14 p, která tenhle test spočítal, je šest pod 0,05, všechna na f76r a f66r. V obou podobách začátku zároveň jen f76r s tabulkou podoby B (0,008 a 0,003), a to se záporným součtem.

**Co to říká o pomůcce.** Sloupec na f49v není zapsaný konec předchozího slova a šev se jím přes začátek řádku nepřenáší. Je to [řada](rada_znacek.md#tri-mista) s vlastním pořadím (šestice třikrát), která se na začátku řádku pod ní neprojeví žádným z dosud zkoušených způsobů: ani obsahem řádku (`docs/hypotezy_agenti/mechanismus.md`, T5), ani švem.

## 2. Písmeno před řádkem jako předchozí slovo v celém rukopisu

**Otázka.** Chová se základ prvního slova řádku (bez [písmena navíc](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic)) jako slovo, které následuje po slově končícím tímhle písmenem?

**Jak se měřilo.** Řádky od druhého v odstavci, jejichž první slovo se čte jako písmeno `y`, `d`, `s` nebo `o` a základ. Tabulka švu z dvojic uvnitř řádků téže ruky. Míra: bity z řádku tabulky pro písmeno, na začátek základu, průměr na řádek. Kontroly: písmena zamíchaná mezi řádky (1000krát) a všech 24 způsobů, jak čtyřem písmenům přidělit čtyři řádky tabulky (vlastní přiřazení má být nejlepší). Zasazený signál: začátek základu vylosovaný z řádku tabulky pro jeho písmeno. Dvě obměny tabulky: bez začátků na `q` (písmeno navíc před `q` nikdy nestojí, takže by řádek `-y` prohrával už z tohohle důvodu) a jen ze slov o třech a víc znacích (osamělé `s` nebo `o` uvnitř řádku může být samo odtržené písmeno, viz test 7).

**Čísla.** První znak základu, bity na řádek.

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| řádků s písmenem (`y` / `d` / `s` / `o`) | 434 (161 / 123 / 75 / 75) | 377 (96 / 97 / 146 / 38) | 344 (118 / 74 / 111 / 41) |
| vlastní řádek tabulky | +0,296 | +0,334 | +0,371 |
| písmena zamíchaná | −0,249 ± 0,056 | −0,425 ± 0,073 | −0,487 ± 0,064 |
| aspoň tak vysoko při zamíchání | 0 z 1000 | 0 z 1000 | 0 z 1000 |
| zasazený signál | +0,302 ± 0,045 | +0,678 ± 0,069 | +0,430 ± 0,057 |
| pořadí vlastního přiřazení z 24 | 1. | 2. (líp vyjde `y` a `o` prohozené) | 1. |
| týž šev uvnitř řádku, na odložené polovině | +0,166 | +0,201 | +0,228 |

Po písmenech: bity z vlastního řádku, v závorce kolik by dal zasazený signál, za středníkem řádek tabulky, který sedí nejlíp.

| písmeno | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| `y` | +0,04 (+0,10); vlastní | −0,27 (+0,17); `-l` +0,60 | −0,43 (+0,17); `-l` +0,56 |
| `d` | +0,25 (+0,33); `-s` +0,53 | −0,38 (+0,36); `-r` +0,73 | −0,20 (+0,12); `-n` +0,42 |
| `s` | +0,98 (+0,45); vlastní | +1,12 (+1,18); vlastní | +1,46 (+0,77); vlastní |
| `o` | +0,23 (+0,58); vlastní | +0,68 (+0,86); vlastní | +0,77 (+0,90); vlastní |

- Bez začátků na `q` v tabulce: `y` +0,13 / −0,01 / −0,17. Písmeno `y` tedy nesedí ani tehdy, když se mu `q` odpustí.
- Tabulka jen ze slov o třech a víc znacích: `s` +0,79 / +1,25 / +1,47; `o` −0,01 / +0,41 / +0,82. Shoda u `s` drží, u `o` v ruce 1 mizí.
- Co stojí kde (ruka 2): po slově na `-y` začíná další slovo na `q` 33 %, `o` 19 %, `d` 10 %; za písmenem `y` začíná základ na `k` 29 %, `t` 24 %, `ch` 20 %, `sh` 19 %. Po slově na `-s`: `a` 46 %, `o` 23 %; za písmenem `s`: `o` 51 %, `a` 40 %. Po slově na `-o`: `l` 22 %; za písmenem `o`: `l` 37 %. Po slově na `-d`: `q` 26 %, `o` 24 %; za písmenem `d`: `sh` 38 %, `ch` 30 %, `a` 23 %.
- Slova uvnitř řádku, která končí na `s`, jsou z 38 / 27 / 13 % samotný znak `s`; u `o` z 11 / 31 / 13 %; u `y` z 1 až 2 %.

**Výsledek: platí pro `s` a `o`, neplatí pro `y` a `d`; jako celek neplatí.**

- Souhrnné číslo vychází (vlastní řádek nad zamícháním, 0 z 1000) a mate. Drží ho `s` a `o`. U `y` a `d`, která dělají 65, 51 a 56 % řádků, je vlastní řádek tabulky v rukách 2 a 3 záporný a líp sedí řádky jiných znaků.
- Zasazený signál test vidí ve 100 ze 100 běhů. Kdyby se `y` chovalo jako konec slova, dalo by +0,10 až +0,17 bitu a kladné znaménko; dává −0,27 a −0,43.
- Hlavní pravidlo švu (po `-y` přijde `qo-`) se na začátek řádku nepřenáší vůbec.

**Co to říká o pomůcce.** Písmeno před prvním slovem řádku není „poslední znak neexistujícího slova“. Shoda u `s` a `o` se dá číst opačně: dvojice jako `s` + `aiin` a `o` + `l…` jsou jeden kus (slovo s odnímatelným prvním znakem) a v tabulce švu se objevují proto, že se tentýž první znak občas napíše s mezerou i uvnitř řádku. Test 7 to potvrzuje. Pomůcka tedy potřebuje přední kus slova, který jde napsat zvlášť, ne stav přenesený z konce řádku.

## 3. Konec řádku a začátek dalšího řádku

**Otázka.** Je [šev](../../VLASTNOSTI.md#sev-mezi-slovy) přes konec řádku opravdu přerušený (`docs/FAKTA.md`, D5 až D7 a E1), nebo ho nahrazuje písmeno navíc?

**Jak se měřilo.** Dvojice „poslední slovo řádku, první slovo dalšího řádku téhož odstavce“. Kolik bitů říká poslední znak prvního slova o čtyřech věcech u druhého: o písmenu navíc (nebo o tom, že žádné není), o prvním znaku základu, o prvních dvou znacích základu a o prvním znaku celého slova. Míra je vzájemná informace nad průměrem téhož po zamíchání cílů uvnitř stránky (40krát; odchylka zamíchání je za znakem ±). Totéž pro dvojice sousedních slov uvnitř řádku, se stejným kritériem písmena navíc, a podruhé zmenšené na stejný počet dvojic. Zasazený signál: první slovo dalšího řádku nahrazené slovem, které uvnitř řádku následuje po stejném posledním znaku.

**Čísla.** V tisícinách bitu.

| ruka, cíl | přes konec řádku | uvnitř řádku | uvnitř, stejný počet dvojic |
|---|---|---|---|
| ruka 1 (1250 konců řádků), písmeno navíc | −2 ± 7 | +8 | +10 ± 5 |
| ruka 1, první znak základu | +1 ± 10 | +91 | +88 ± 10 |
| ruka 1, první dva znaky základu | −27 ± 14 | +116 | +94 ± 15 |
| ruka 1, první znak celého slova | −13 ± 9 | +135 | +130 ± 9 |
| ruka 2 (1067), písmeno navíc | −7 ± 6 | +8 | +3 ± 5 |
| ruka 2, první znak základu | −5 ± 12 | +185 | +185 ± 10 |
| ruka 2, první dva znaky základu | −2 ± 16 | +215 | +210 ± 14 |
| ruka 2, první znak celého slova | −6 ± 12 | +261 | +250 ± 10 |
| ruka 3 (892), písmeno navíc | −2 ± 7 | +4 | +2 ± 5 |
| ruka 3, první znak základu | +10 ± 12 | +201 | +201 ± 11 |
| ruka 3, první dva znaky základu | −26 ± 18 | +227 | +210 ± 18 |
| ruka 3, první znak celého slova | +0 ± 13 | +241 | +231 ± 10 |

- Zasazený šev přes konec řádku by dal +123 ± 10, +263 ± 11 a +303 ± 10 (ruce 1, 2, 3). Test by ho tedy viděl se stejnou silou jako uvnitř řádku.
- Totéž na jednom čísle: další slovo začíná na `q` po slově na `-y` uvnitř řádku ve 14 / 33 / 31 % a po jiném znaku v 7 / 7 / 8 %; přes konec řádku v 15 / 22 / 8 % proti 16 / 20 / 7 %.
- Písmeno navíc má první slovo dalšího řádku po `-y` ve 33 / 36 / 37 %, po jiném znaku ve 36 / 35 / 39 %.

**Výsledek: šev přes konec řádku je přerušený úplně a písmeno navíc ho nenahrazuje.**

Všech dvanáct čísel přes konec řádku leží do dvou odchylek od nuly, většina do jedné. Poslední znak řádku neříká nic o tom, jestli další řádek dostane písmeno navíc, ani které, ani jak začíná základ pod ním.

**Co to říká o pomůcce.** Na konci řádku se stav švu zahazuje a první slovo řádku se nastavuje odjinud: podle slova, ke kterému se písmeno lepí (E14), a podle začátku řádku nad ním (test 4). Stroj, který by poslední znak řádku nesl přes okraj v jakékoli podobě, tomuhle měření neodpovídá.

## 4. Krokování prvního znaku řádku podrobně

**Otázka.** Je směr ve střídání prvního znaku řádku (`docs/pozorovani/znacky_nastaveni.md`: `q` nad `ch` 37:12) cyklus, kterým se krokuje, a komu patří: celému prvnímu znaku, základu, nebo písmenu navíc?

**Jak se měřilo.** Kroky jsou dvojice řádků pod sebou v jednom odstavci s různou hodnotou. Čtyři míry:

1. *Jednostrannost:* součet (a nad b − b nad a)² / oba přes všechny dvojice hodnot. Proti dvěma kontrolám: každá dvojice otočená náhodně (1000krát) a hodnoty zamíchané jen mezi řádky téže ruky, téže polohy v odstavci (první až šestý řádek, dál dohromady) a stejné povahy „poslední řádek odstavce“ (300krát). Druhá kontrola drží složení podle polohy, takže směr, který dělá jen poloha, v ní zůstane.
2. *Kruh:* osm nejčastějších hodnot, všech 5040 pořadí na kruhu. Nejlepší pořadí se najde na každé druhé stránce a na ostatních se změří podíl kroků, které jdou o jedno místo dopředu; pak obráceně a průměr. Proti všem ostatním pořadím na týchž stránkách a proti zamíchání podle polohy. Zasazený signál: kotouč, který krokuje v 15 a ve 30 % řádků.
3. *Pokračování:* jde krok o dva řádky níž o dvě místa dopředu po témž kruhu? Kotouč to dělá, oblíbené dvojice ne.
4. *Délka cyklu:* nejlepší cyklus ze 3 až 8 hodnot, na odložených stránkách (dopředu − zpět) / (dopředu + zpět). A návrat: jak často stojí o 1 až 8 řádků níž stejná hodnota.

Všechno třikrát: pro první znak řádku (`f` se čte jako `p`), pro první znak základu po odtržení písmena navíc a pro písmeno navíc samotné (včetně hodnoty „žádné“).

**Čísla: směr prvního znaku řádku.**

| výběr | kroků | jednostrannost | dvojice otočené | poloha v odstavci držená | `q` nad `ch` | `q` nad `y` | `y` nad `d` |
|---|---|---|---|---|---|---|---|
| vše, řádky 4+ | 1366 | 131 | 78 ± 10 (0 z 1000) | 74 ± 10 (0 z 300) | 37:12 | 40:18 | 58:33 |
| ruka 1, řádky 4+ | 565 | 72 | 50 ± 7 (2) | 50 ± 7 (1) | 16:3 | 21:6 | 17:14 |
| ruka 2, řádky 4+ | 553 | 73 | 57 ± 8 (27) | 51 ± 7 (2) | 17:8 | 14:9 | 26:13 |
| ruka 3, řádky 4+ | 200 | 45 | 44 ± 7 (409) | 38 ± 6 (36) | 3:0 | 3:3 | 10:4 |
| ruka 3, řádky 2+ | 524 | 72 | 53 ± 8 (21) | 56 ± 7 (4) | 6:1 | 8:6 | 35:27 |
| herbář, řádky 2+ | 1050 | 102 | 64 ± 9 (2) | 66 ± 9 (0) | 30:14 | 28:15 | 42:27 |
| recepty, řádky 2+ | 504 | 74 | 52 ± 8 (5) | 56 ± 7 (3) | 7:1 | 8:6 | 34:28 |
| lázně, řádky 2+ | 520 | 59 | 49 ± 7 (104) | 47 ± 7 (14) | 15:8 | 23:12 | 14:5 |
| první řádek nad druhým | 720 | 614 | 60 ± 8 (0) | 620 ± 8 (231) | 7:0 | 4:0 | 4:4 |
| druhý nad třetím | 600 | 155 | 57 ± 8 (0) | 154 ± 8 (130) | 8:7 | 7:13 | 35:29 |
| třetí nad čtvrtým | 459 | 65 | 54 ± 8 (96) | 61 ± 7 (77) | 12:6 | 24:4 | 23:16 |
| čtvrtý až šestý nad dalším | 726 | 89 | 67 ± 8 (5) | 64 ± 8 (1) | 18:6 | 24:15 | 34:18 |
| sedmý a další nad dalším | 640 | 90 | 58 ± 9 (1) | 54 ± 8 (0) | 19:6 | 16:3 | 24:15 |

V závorce je, kolikrát kontrola dala aspoň tolik co rukopis. Ostatní oddíly mají pod 150 kroků.

**Čísla: kruh, pokračování, délka (první znak řádku, řádky 2+).**

| | vše | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|---|
| kroků o místo dopředu, odložené stránky | 0,192 | 0,252 | 0,217 | 0,234 |
| o místo zpět na témž kruhu | 0,166 | 0,145 | 0,162 | 0,182 |
| průměr všech pořadí | 0,143 | 0,143 | 0,143 | 0,167 |
| pořadí stejně dobrých nebo lepších | 373 z 10 080 | 5 z 10 080 | 262 z 10 080 | 159 z 1440 |
| poloha v odstavci držená | 0,161 ± 0,013 | 0,164 ± 0,016 | 0,173 ± 0,018 | 0,185 ± 0,021 |
| zasazený kotouč, krok v 15 % řádků | 0,299 ± 0,011 | 0,288 ± 0,022 | 0,293 ± 0,029 | 0,311 ± 0,036 |
| zasazený kotouč, krok ve 30 % řádků | 0,440 ± 0,009 | 0,434 ± 0,013 | 0,441 ± 0,021 | 0,458 ± 0,029 |
| o dva řádky níž o dvě místa dopředu | 0,143 | 0,148 | 0,157 | 0,173 |
| totéž při držené poloze | 0,143 ± 0,008 | 0,145 ± 0,015 | 0,148 ± 0,016 | 0,171 ± 0,026 |
| totéž u zasazeného kotouče 15 % / 30 % | 0,160 / 0,234 | 0,165 / 0,236 | 0,164 / 0,234 | 0,184 / 0,261 |

- Nalezené pořadí: ruka 1 na obou polovinách stránek stejné, `o q ch d sh s t y`. U všech rukou dohromady se poloviny neshodnou (`q s y d t ch sh o` a `q ch sh t s d y o`), u ruky 2 taky ne.
- Délka cyklu, vše: (dopředu − zpět) / (dopředu + zpět) je pro 3 až 8 hodnot +0,27, +0,20, +0,21, +0,24, +0,22, +0,21; při držené poloze 0,00 až +0,02 ± 0,05 až 0,08. Žádná délka nevyčnívá. Nejlepší trojice je `q y d`.
- Návrat stejné hodnoty o 1 až 8 řádků níž, vše: 0,085, 0,193, 0,170, 0,176, 0,160, 0,183, 0,164, 0,143; při držené poloze 0,140 až 0,143. V odchylkách: −8,8, +6,6, +3,3, +3,9, +2,0, +3,1, +1,6, +0,2.

**Čísla: základ a písmeno navíc.**

| | první znak řádku | první znak základu | písmeno navíc |
|---|---|---|---|
| jednostrannost, řádky 4+ | 131 | 101 | 10 |
| dvojice otočené | 78 ± 10 (0 z 1000) | 90 ± 11 (141) | 10 ± 4 (406) |
| poloha v odstavci držená | 74 ± 10 (0 z 300) | 86 ± 10 (27) | 7 ± 3 (46) |
| po rukách 1 / 2 / 3, aspoň tak vysoko z 300 | 1 / 2 / 36 | 66 / 145 / 270 | 64 / 66 / málo kroků |
| kruh, o místo dopředu | 0,192 | 0,202 | 0,278 |
| kruh při držené poloze | 0,161 ± 0,013 (0 z 60) | 0,152 ± 0,011 (0 z 60) | 0,286 ± 0,012 (44 z 60) |
| o dva řádky níž o dvě místa | 0,143 (0,143 ± 0,008) | 0,141 (0,144 ± 0,011) | 0,220 (0,218 ± 0,012) |
| stejná hodnota o řádek níž | 0,085 proti 0,140 | 0,084 proti 0,117 | 0,450 proti 0,463 |

`q` nad `ch` je u základu 59:39 (u prvního znaku řádku 37:12): po odtržení písmen přibudou řádky, kde `ch` stojí až za písmenem, a poměr se rozředí.

**Výsledek: směr platí, cyklus neplatí.**

- **Směr není stín polohy v odstavci.** Kontrola, která složení podle polohy drží, dává 74 ± 10 proti 131 v rukopisu, 0 z 300. V prvních třech řádcích odstavce je naopak celý směr dílem polohy (614 proti 620, 155 proti 154, 65 proti 61); směr, který poloha nevysvětlí, začíná u čtvrtého řádku a drží i od sedmého dál (90 proti 54 ± 8).
- **Po rukách a oddílech:** ruka 1 a ruka 2 ano (1 a 2 z 300), ruka 3 slabě (36 z 300 od čtvrtého řádku, 4 z 300 od druhého). Herbář ano (0 z 300), recepty ano (3 z 300), lázně slabě (14 z 300).
- **Kruh se najde, ale nekrokuje.** Podíl kroků o místo dopředu je nad kontrolou (0,192 proti 0,161 ± 0,013; ruka 1 0,252 proti 0,164 ± 0,016), ovšem hluboko pod kotoučem s krokem v 15 % řádků (0,29 až 0,31). Přímou úměrou mezi kontrolou a kotoučem to dělá krok asi ve 3 % řádků u všech rukou a asi v 11 % u ruky 1. A o dva řádky níž krok nepokračuje: 0,143 proti 0,143 ± 0,008, kotouč by dal 0,160 až 0,234.
- **Délka cyklu žádná.** Převaha „dopředu“ je stejná pro tři i osm hodnot a stejná hodnota se nevrací po určitém počtu řádků, ale o dva až šest řádků níž pořád trochu častěji a nejvíc hned ob řádek. To je střídání dvou tří oblíbených začátků v odstavci, ne otáčení.
- **Směr patří hlavně tomu, co je vidět.** Od čtvrtého řádku dál po odtržení písmena navíc směr u základu zmizí (27 z 300, po rukách 66 až 270 z 300) a u písmena samotného taky (46 z 300). U základu zbude slabý směr mezi třetím a čtvrtým řádkem (93 proti 78 ± 8, 12 z 300) a kruh nad kontrolou jen u všech rukou dohromady (0,202 proti 0,152 ± 0,011), po rukách ne (433, 1130 a 3244 pořadí z 10 080 stejně dobrých). Hluboko v odstavci směr nesou dvojice, kde jeden člen je základ bez písmena a druhý písmeno (`q` nad `y`, `q` nad `ch`, `y` nad `d`). Sedí to s E14: svislé vyhýbání se týká toho, co je na začátku řádku vidět.

**Co to říká o pomůcce.** Kotouč pootáčený po řádku, který by určoval první znak, textu neodpovídá: krok by musel být v jednotkách procent řádků a nepokračuje. Odpovídá mu písař, který se při volbě začátku řádku dívá na začátek řádku nad sebou, stejný znak nezopakuje a po některých znacích sáhne raději po určitém jiném (`q` → `ch` nebo `y`, `y` → `d`, u ruky 1 `o` → `q`). Je to pravidlo oka na hotové stránce, ne stav pomůcky. Výsledek T6 v `docs/hypotezy_agenti/mechanismus.md` (stejný krok dají náhodné obliby dvojic) se tím potvrzuje z druhé strany.

## 5. Kontroly, které neprošly u testů mechanismů (T2 a T4)

**Otázka.** Proč testy T2 a T4 nenašly zasazené značky a třídy ve zkratce M2, a mění se po opravě kontroly jejich závěr?

**Jak se měřilo.** Jádro `write` ze `scripts/archive/keyword_cipher.py` je v `scripts/archive/analysis/owed_tests.py` okopírované tak, aby u každého napsaného slova vracelo, z čeho vzniklo (slovo vstupu, zvolené jádro, zvolená koncovka, třída, jestli je to značka). Kopie píše stejný text jako originál, slovo od slova (ověřeno u latiny i italštiny). Funkce testů (`uneven`, `class_test`, `kappa`) jsou importované ze `scripts/archive/analysis/todo_mechanism.py` beze změny.

### T4: třídy koncovek

**Proč kontrola selhala.** Podezření, že si `t4` dopočítává „známé“ třídy jinak, než je šifra používá, se nepotvrdilo: obojí je pořadí koncovek v šabloně B modulo 5 a třídy vyjdou stejné (`ain dy ol`, `edy al l`, `y ey r`, `ar eey or`, žádná + `eedy am`). Příčiny jsou dvě jiné.

| | latina | italština |
|---|---|---|
| vzácných jader (2 až 6 výskytů), jak je vidí `t4` | 14 | 41 |
| dvojic na různých arších | 111 | 171 |
| slov vstupu na jedno vzácné jádro | 2,43 | 2,76 |
| dvojic se stejnou skutečnou třídou | 77 % | 39 % |
| znovu rozříznuté slovo má jádro / koncovku tak, jak je šifra zvolila | 88 % / 90 % | 92 % / 94 % |
| totéž hledání, když se místo jádra vezme slovo vstupu: dvojic | 5314 | 3312 |
| shoda známých tříd / nalezených tříd na odložené polovině | 1,00 / 1,00 | 1,00 / 1,00 |

1. **Šifra skoro nemá vzácná jádra.** Jádro je v ní první dvě písmena slova přes zásobu 60 jader, takže každé jádro je časté. T4 pracuje jen s jádry o 2 až 6 výskytech a těch je 14 a 41; rukopis jich má na 317 až 768 dvojic.
2. **Vzácné jádro tam není jedno heslo.** Stojí za 2,4 až 2,8 různými slovy vstupu, která mají různé poslední písmeno, tedy různou třídu. Předpoklad T4 („totéž jádro na jiném archu má stejnou třídu“) v téhle šifře neplatí, i když třídy má.

Hledání samo funguje: když se mu místo jádra dá slovo vstupu, vrátí třídy šifry přesně až na dvě sloučené (šifra jich má pět a koncovku `n` nepíše nikdy, takže hledání pěti tříd jednu spotřebuje na `n`).

**Opravená kontrola.** Tři šifry, ve kterých vzácné jádro vzniká poctivě, bez značek, a napsané slovo se řeže znovu stejně jako u rukopisu: „mixed“ a „skeleton+vowel“ z `scripts/archive/keyword_cipher.py` (jádro ze souhlásek slova, třída z poslední samohlásky) a nová „keyword“ (každé slovo vstupu má vlastní jádro, třída z posledního písmene). Čteno v režimu (b) jako v původním T4: 12 plných koncovek, třídy aspoň po dvou, čtyři třídy.

| | dvojic | bez slučování | 4 třídy, odložená polovina | 95 % náhodných rozdělení | známé třídy | nalezené proti známým |
|---|---|---|---|---|---|---|
| ruka 1 | 454 | 0,30 | 0,49 | 0,38 | | |
| ruka 2 | 317 | 0,23 | 0,38 | 0,29 | | |
| ruka 3 | 436 | 0,23 | 0,43 | 0,30 | | |
| keyword, latina | 5058 | 0,23 | 0,57 | 0,31 | 0,57 | 0,78 |
| keyword, italština | 2495 | 0,35 | 0,86 | 0,47 | 0,87 | 0,78 |
| skeleton+vowel, latina | 1292 | 0,17 | 0,32 | 0,22 | 0,34 | 0,67 |
| skeleton+vowel, italština | 1132 | 0,13 | 0,23 | 0,18 | 0,25 | 0,24 |
| mixed, latina | 1628 | 0,05 | 0,12 | 0,10 | 0,12 | 0,20 |
| mixed, italština | 1520 | 0,06 | 0,13 | 0,10 | 0,13 | 0,24 |

Poslední sloupec je upravený Randův index (1 = stejné rozdělení). V režimu (a) se všemi 16 koncovkami vrátí hledání u šifry „keyword“ nad latinou třídy přesně (index 1,00).

**Výsledek T4: kontrola po opravě prochází a závěr se zužuje.**

- Kde je vzácné jádro jedno heslo, hledání třídy najde a shoda vyskočí z 0,23 a 0,35 na 0,57 a 0,86, tedy přesně na to, co dávají známé třídy. Rukopis má 0,38 až 0,49. Skok téhle velikosti v něm není. To původní závěr potvrzuje, teď s kontrolou, která drží.
- Nové je, že šifra, kde jádro nese jen souhlásky ohýbaného slova, třídy má a test z nich uvidí málo: 0,23 až 0,32 proti 0,13 až 0,17 bez slučování. Stejná hesla v různých pádech mají stejné jádro a jinou poslední samohlásku. Rukopis s 0,38 až 0,49 proti 0,23 až 0,30 leží mezi touhle šifrou a šifrou „keyword“.
- Původní věta „koncovka nenese o hesle nic a M2 se scvrkne na jádro“ je tedy silnější, než čísla unesou. Platí jen: **vyloučená je podoba M2, kde jádro je celé heslo v jednom tvaru a koncovka jeho třída.** Podobu, kde jádro je začátek ohýbaného slova a koncovka třída jeho konce, T4 nerozhodne.
- Druhý argument původního závěru zůstává: nalezené třídy rukopisu (`al ar am ain`, `ey edy`, `eey eedy`) sdružují koncovky se stejným začátkem, ne zaměnitelné podoby jedné třídy, jak je kreslí M2.

### T2: značky za běžná slova

**Proč kontrola selhala.** T2 hledá slova, která se neřídí módou své koncovky. Značky v `scripts/archive/keyword_cipher.py` ale nejsou pevná slova: značka projde šifrou jako každé jiné slovo a koncovku jí vybere móda archu a šev.

| | latina | italština |
|---|---|---|
| podíl značek ve slovech | 48 % | 64 % |
| různých napsaných podob jedné značky | 9,6 | 9,5 |
| nejčastější podoba pokryje | 24 % | 23 % |
| podob ze značek mezi 60 nejčastějšími slovy | 55 | 59 |
| korelace podoby s ostatními slovy téže koncovky, značky / ostatní | +0,29 / +0,12 | +0,29 / +0,23 |
| označeno testem | 3 | 3 |

Značka `§a` se v latině píše `qokkdy` 502krát, `okkdy` 332krát, `qokkol` 329krát, `qokkain` 242krát. Podoby jdou s módou své koncovky víc než ostatní slova. Test je tedy najít nemůže, a to z konstrukce šifry: zadání kontroly („test musí najít právě značky“) chtělo po T2 něco, co tahle šifra neobsahuje.

**Opravená kontrola.** Každá značka je jedno pevné slovo (nejčastější slova šablony podle pořadí: `chedy`, `ain`, `qokain`, `okain`…), zbytek jde šifrou jako předtím, text zůstává v pořadí řeči. Čtyři hustoty značek nad latinou a italštinou.

| značky | latina: nalezeno / pevných slov | italština | falešně označeno |
|---|---|---|---|
| 200 nejčastějších slov jako 8 značek (47 a 61 % slov) | 3 / 8 | 2 / 8 | 0, 0 |
| 50 nejčastějších jako 4 značky (32 a 42 %) | 0 / 4 | 2 / 4 | 0, 0 |
| 8 nejčastějších jako 8 značek (19 a 22 %) | 1 / 8 | 1 / 8 | 0, 0 |
| 4 nejčastější jako 4 značky (14 a 16 %) | 2 / 4 | 2 / 4 | 0, 0 |
| žádné značky | 0 | 0 | 0, 0 |

Dohromady test najde 13 ze 48 pevných značek (27 %). Rovnoměrných je z nich 25 ze 48: běžná slova řeči, ze kterých značky vznikají, sama rovnoměrně nestojí.

**Výsledek T2: závěr se nemění, zůstává nerozhodnuto; je ale známo proč.**

- Test má malou sílu i pro značky v té nejpříznivější podobě: pevné slovo najde v jednom případě ze čtyř. Že ruka 2 nemá žádné označené slovo, tedy proti značkám nemluví.
- Falešně test skoro neoznačuje: 0 slov v deseti šifrových textech. Pět označených slov v ruce 3 (`chedy`, `ol`, `chckhy`, `air`, `okair`) je počet, jaký dá text se čtyřmi až osmi pevnými značkami (0 až 3 nalezené). Proti tomu stojí původní zjištění, že `gen_d` bez obsahu označí dvě slova, z toho `ol` a `chckhy`.
- Značky, které se píšou s proměnnou koncovkou jako v `scripts/archive/keyword_cipher.py`, T2 nevidí vůbec. Tahle podoba M2 zůstává tímhle testem neověřitelná.

**Co to říká o pomůcce.** T4: pomůcka, kde jádro slova je celé heslo a koncovka jeho třída, je vyloučená; pomůcka, která z hesla bere začátek a z konce třídu, vyloučená není. T2: otázku, jestli `chedy` a `ol` v ruce 3 jsou značky za běžná slova, tenhle test neumí zavřít. Potřebovala by míru, která pevné značky najde aspoň ve třech případech ze čtyř.

## 6. Místo ve slově jmenované značkou, v celém rukopisu

**Otázka.** Liší se sousední řádky téhož odstavce hlavně v jedné části slova, tedy mezi řádky se změní rozložení jedné části a ostatní zůstanou?

**Jak se měřilo.** Pět částí, odečtených u každého slova: začátek (`qo`, `o`, `q`, `d`, `y`, `s` nebo nic), koncový znak (`n`, `r`, `l`, `m`, `s` nebo nic, před případným posledním `y`), poslední místo (`y` nebo nic), počet `e` (0 až 3) a vysoký znak (první z `k`, `t`, `p`, `f` a jejich podob s lavicí, nebo nic). Berou se jen slova uvnitř řádku, bez prvního a posledního, a řádky, které jich mají aspoň tři. Pro každou dvojici sousedních řádků a každou část: vzdálenost rozložení části mezi oběma řádky (polovina součtu rozdílů podílů) proti téže vzdálenosti, když se slova obou řádků rozdají znovu (200krát). Z toho tři čísla:

- kolik je vzdálenost dané části přes všechny dvojice nad rozdáním, v odchylkách;
- u každé dvojice řádků část, která se změnila nejvíc, a druhá v pořadí, v odchylkách vlastního rozdání: když se hýbe jedna část, roste jen první číslo, když celý řádek, rostou obě;
- korelace změn dvou různých částí přes dvojice řádků: když se hýbe vždy jen jedna část, klesá, když celý řádek, stoupá.

Kontrola: slova dvou řádků rozdaná znovu a změřená jako rukopis (10krát). Zasazené signály: JEDNA náhodně vybraná část horního řádku přepsaná hodnotami z jiného řádku téže ruky, v polovině slov a ve všech slovech (po 5 bězích); a CELÝ horní řádek vzatý odjinud z téže ruky (5 běhů).

**Čísla.** Vzdálenost nad rozdáním, v odchylkách.

| | začátek | koncový znak | poslední `y` | počet `e` | vysoký znak |
|---|---|---|---|---|---|
| ruka 1, sousední řádky (935 dvojic) | +1,2 | +2,6 | +1,7 | +3,1 | +2,3 |
| ruka 1, řádky ob jeden (719) | 0,0 | +4,3 | +3,0 | +2,8 | +3,6 |
| ruka 2, sousední (970) | −1,6 | −0,6 | +0,7 | −0,8 | +3,2 |
| ruka 2, ob jeden (819) | −2,3 | −0,2 | −0,6 | +1,2 | +2,9 |
| ruka 3, sousední (843) | +1,4 | −0,4 | +2,6 | +1,4 | +7,7 |
| ruka 3, ob jeden (554) | +0,3 | +0,8 | +2,2 | +2,9 | +5,8 |
| kontrola, rozdáno znovu | 0 ± 1 | 0 ± 1 | 0 ± 1 | 0 ± 1 | 0 ± 1 |
| jedna část ve všech slovech | +4,5 až +5,9 | +5,1 až +5,7 | +3,1 až +3,8 | +4,5 až +5,8 | +4,4 až +5,5 |
| celý řádek odjinud | +7,4 až +9,8 | +7,7 až +10,1 | +6,0 až +8,1 | +10,4 až +14,4 | +7,1 až +10,9 |

Na dvojici řádků, v odchylkách vlastního rozdání.

| | nejvíc změněná část | druhá | průměr všech částí | korelace změn dvou částí |
|---|---|---|---|---|
| ruka 1, rukopis | +1,251 | +0,516 | +0,070 | +0,078 |
| ruka 1, kontrola | +1,143 ± 0,024 | +0,418 ± 0,015 | −0,003 ± 0,012 | +0,075 ± 0,015 |
| ruka 1, jedna část v polovině slov | +1,220 ± 0,032 | +0,456 ± 0,025 | +0,032 ± 0,013 | +0,055 ± 0,007 |
| ruka 1, jedna část ve všech slovech | +1,540 ± 0,033 | +0,614 ± 0,029 | +0,169 ± 0,017 | +0,017 ± 0,015 |
| ruka 1, celý řádek odjinud | +1,654 ± 0,026 | +0,822 ± 0,021 | +0,312 ± 0,020 | +0,088 ± 0,016 |
| ruka 2, rukopis | +1,134 | +0,420 | +0,018 | +0,179 |
| ruka 2, kontrola | +1,106 ± 0,033 | +0,429 ± 0,022 | −0,001 ± 0,014 | +0,162 ± 0,014 |
| ruka 2, jedna část v polovině slov | +1,210 ± 0,042 | +0,475 ± 0,023 | +0,038 ± 0,022 | +0,122 ± 0,011 |
| ruka 2, jedna část ve všech slovech | +1,502 ± 0,016 | +0,597 ± 0,030 | +0,150 ± 0,011 | +0,073 ± 0,012 |
| ruka 2, celý řádek odjinud | +1,513 ± 0,041 | +0,747 ± 0,031 | +0,273 ± 0,026 | +0,176 ± 0,020 |
| ruka 3, rukopis | +1,281 | +0,547 | +0,092 | +0,179 |
| ruka 3, kontrola | +1,143 ± 0,034 | +0,445 ± 0,023 | +0,002 ± 0,018 | +0,128 ± 0,014 |
| ruka 3, jedna část v polovině slov | +1,270 ± 0,035 | +0,504 ± 0,035 | +0,055 ± 0,020 | +0,089 ± 0,020 |
| ruka 3, jedna část ve všech slovech | +1,587 ± 0,019 | +0,633 ± 0,033 | +0,176 ± 0,017 | +0,046 ± 0,008 |
| ruka 3, celý řádek odjinud | +1,651 ± 0,029 | +0,858 ± 0,018 | +0,345 ± 0,013 | +0,161 ± 0,016 |

**Výsledek: neplatí.**

- **Řádky se mezi sebou liší málo.** Průměrná změna části je +0,07, +0,02 a +0,09 odchylky; přepsání jedné části ve všech slovech dá +0,15 až +0,18 a cizí řádek +0,27 až +0,35. Ruka 2 se od rozdaného textu skoro neliší.
- **Kde se liší, nehýbe se jedna část.** U ruky 1 stoupla nejvíc změněná část o 0,108 a druhá o 0,098 nad kontrolu; u ruky 3 o 0,138 a 0,102. Při změně jedné části stoupá první asi dvakrát víc než druhá (o 0,40 a 0,20), při výměně celého řádku skoro stejně (o 0,51 a 0,40). Rukopis se chová jako druhý případ. Korelace změn dvou částí je v ruce 1 stejná jako v kontrole (0,078 proti 0,075 ± 0,015), v ruce 3 vyšší (0,179 proti 0,128 ± 0,014); zasazená jedna část ji snižuje (na 0,017 a 0,046).
- **Která část se mění nejvíc a nejmíň.** Nejvíc vysoký znak: +7,7 odchylky v ruce 3, +3,2 v ruce 2, +2,3 v ruce 1. V ruce 1 ještě počet `e` (+3,1) a koncový znak (+2,6). Nejmíň začátek slova (+1,2, −1,6, +1,4) a v rukách 2 a 3 koncový znak (−0,6 a −0,4).
- **Síla.** Jedna část přepsaná ve všech slovech řádku je vidět jasně (průměr +0,15 až +0,18, korelace o 4 až 6 odchylek níž). Přepsaná v polovině slov je vidět jen napůl (korelace o 1 až 3 odchylky níž). Slabší jev tohoto druhu test nevyloučí.

**Co to říká o pomůcce.** Mezi řádky se nepřestavuje jedno místo pomůcky. Řádek má drobnou vlastní barvu, která jde přes víc částí naráz a nejvíc sedí na vysokém znaku (v jednom řádku převládá `k`, v dalším `t`). To je známá [ozvěna](../archiv/EXPERIMENTY_do_2026-10-29.md#ozvena-vraci-se-stejne-jadro) (stejné jádro se vrací do tří čtyř slov), ne značka, která říká, kterou částí se pohnulo. Pět značek `o r y e p` jako jména pěti částí slova nemá v běžném textu oporu.

## 7. Jednotlivý znak mezi slovy jako šev napsaný zvlášť

**Otázka.** Hraje jednotlivý znak stojící mezi slovy (v textu, ve sloupcích, v prstencích f57v) roli posledního znaku předchozího slova, tedy konce nebo nastavení bez slova?

### (a) Slovo po jednoznakovém slově, v celém textu

**Jak se měřilo.** Místa, kde uvnitř řádku stojí slovo z jednoho znaku X mezi dvěma delšími slovy. Tři čtení, každé dostane bity proti běžným začátkům a koncům slov:

- **konec bez slova:** další slovo začíná jako po slově končícím na X (řádek tabulky švu);
- **první znak dalšího slova:** další slovo začíná tak, jak pokračují slova začínající na X (druhý znak), a X je po slově před ním pravděpodobný začátek;
- **poslední znak slova před ním:** slovo před X končí tak, jak končí slova těsně před koncovým X (předposlední znak), a další slovo začíná jako po X.

Tabulky jsou z dvojic delších slov téže ruky, jednoznaková slova v nich nejsou. Kontrola: nálepka X dána náhodným místům (200krát). Zasazené signály: stejný počet míst vyrobený podle každého čtení (slovo roztržené za prvním znakem; slovo roztržené před posledním znakem; slovo vylosované z těch, která po `-X` stojí). K tomu prostý počet: jak často je X + další slovo, nebo slovo před + X, slovo doložené v textu aspoň dvakrát, proti náhodné dvojici.

**Čísla.** Bity na místo.

| ruka, znak | míst | konec | první znak dalšího | poslední znak předchozího | nejlepší čtení (náskok v chybách průměru) | X + další je slovo (náhoda) | předchozí + X je slovo (náhoda) |
|---|---|---|---|---|---|---|---|
| 1, `s` | 146 | +0,63 | +0,47 | −2,13 | konec (0,8) | 51 % (13 %) | 12 % (11 %) |
| 1, `y` | 51 | +0,22 | +1,20 | −2,64 | první znak (3,2) | 61 % (32 %) | 35 % (29 %) |
| 1, `r` | 46 | +0,39 | +2,27 | +1,55 | první znak (1,8) | 30 % (7 %) | 57 % (7 %) |
| 1, `o` | 35 | +0,90 | +1,60 | −2,47 | první znak (1,9) | 66 % (32 %) | 3 % (7 %) |
| 1, `d` | 21 | +0,25 | +0,99 | −1,43 | první znak (1,0) | 67 % (24 %) | 10 % (7 %) |
| 1, `l` | 16 | +0,03 | +1,47 | +1,54 | poslední znak (0,1) | 38 % (32 %) | 75 % (6 %) |
| 2, `s` | 49 | +2,31 | +2,12 | +0,69 | konec (0,7) | 84 % (22 %) | 18 % (7 %) |
| 2, `y` | 45 | +0,01 | −0,30 | −3,46 | konec (0,6) | 49 % (28 %) | 56 % (23 %) |
| 2, `r` | 34 | +1,22 | +1,87 | −3,26 | první znak (2,6) | 74 % (18 %) | 18 % (5 %) |
| 2, `o` | 27 | +0,83 | +0,05 | −0,21 | konec (1,2) | 67 % (31 %) | 7 % (6 %) |
| 2, `l` | 22 | +0,50 | +1,58 | −3,17 | první znak (5,0) | 77 % (31 %) | 18 % (5 %) |
| 3, `l` | 86 | +0,70 | +1,93 | −1,31 | první znak (5,4) | 60 % (26 %) | 33 % (5 %) |
| 3, `y` | 43 | −0,03 | −1,07 | −4,94 | konec (2,2) | 42 % (23 %) | 30 % (19 %) |
| 3, `r` | 29 | +1,20 | +2,75 | −1,21 | první znak (5,7) | 66 % (14 %) | 31 % (4 %) |
| 3, `o` | 26 | +0,20 | +0,37 | −2,95 | první znak (0,3) | 62 % (27 %) | 0 % (4 %) |
| 3, `s` | 25 | +1,53 | +1,80 | +0,10 | první znak (1,2) | 80 % (20 %) | 20 % (8 %) |

- Nálepka na náhodných místech dá čísla kolem nuly nebo záporná (konec −1,0 až +0,2; první znak −2,8 až +0,1; poslední znak −6,2 až −1,2).
- Zasazené signály: každé ze tří čtení se u každého znaku pozná v 98 až 100 bězích ze 100. Jak vypadá jejich trojice čísel (ruka 2, `s`): zasazený konec +0,87 / +0,07 / −1,96; zasazený první znak +1,65 / +2,39 / −1,15; zasazený poslední znak +0,85 / −3,34 / +7,02. Rukopis má +2,31 / +2,12 / +0,69.
- Po osamělém `y` začíná další slovo: ruka 1 `k` 47 %, `t` 18 %, `ch` 14 %; ruka 2 `k` 18 %, `ch` 13 %, `t` 13 %, `q` 13 %; ruka 3 `ch` 21 %, `o` 14 %, `q` 12 %. Po delším slově na `-y`: `q` 15 % (ruka 1), 34 % (ruka 2), 32 % (ruka 3). Druhý znak slov začínajících na `y`: `k` 33 až 38 %, `t` 27 až 36 %.
- Po osamělém `s` začíná další slovo na `a` v 86 % (ruka 2) a 76 % (ruka 3); po delším slově na `-s` ve 35 a 41 %; druhý znak slov na `s-` je `a` v 52 a 66 %.

### (b) Které znaky stojí samostatně

**Jak se měřilo.** Rozložení znaků na devíti místech proti rozložení posledních znaků, prvních znaků a všech znaků delších slov odstavcového textu (ruce 1 až 3) a proti rozložení osamělých znaků v textu. Vzdálenost je polovina součtu rozdílů podílů (0 = stejné, 1 = nic společného). U malého počtu znaků vyjde vzdálenost velká i tehdy, když jsou z daného rozložení opravdu losované; ta hodnota je v závorce.

Poslední znak delšího slova: `y` 41 %, `n` 17 %, `l` 16 %, `r` 15 %, `o` 3 %, `m` 3 %, `s` 2 %, `d` 2 %. První znak: `o` 21 %, `ch` 17 %, `q` 16 %, `d` 10 %, `sh` 9 %.

| místo | znaků | k posledním znakům | k prvním znakům | ke všem znakům | k osamělým v textu | `n`: je (čekáno z konců) | `q`: je (čekáno ze začátků) | nejčastější |
|---|---|---|---|---|---|---|---|---|
| jednoznaková slova v textu | 1086 | 0,42 (0,03) | 0,66 (0,04) | 0,55 (0,05) | | 3 (188,5) | 0 (172,2) | `s` 27 %, `y` 22 %, `l` 15 %, `o` 13 %, `r` 12 %, `d` 4 % |
| písmeno navíc prvního slova řádku | 1735 | 0,67 (0,02) | 0,49 (0,03) | 0,52 (0,04) | 0,39 (0,03) | 0 (301,2) | 137 (275,1) | `y` 22 %, `s` 19 %, `d` 17 %, `t` 9 %, `o` 9 %, `q` 8 % |
| sloupec f49v | 26 | 0,62 (0,19) | 0,71 (0,27) | 0,50 (0,31) | 0,49 (0,22) | 0 (4,5) | 0 (4,1) | `y`, `e`, `p`, `o`, `r`, `@140;` |
| sloupec f66r | 34 | 0,75 (0,17) | 0,54 (0,23) | 0,53 (0,27) | 0,57 (0,20) | 0 (5,9) | 0 (5,4) | `o`, `p`, `y`, `d`, `x` |
| sloupec f76r | 9 | 0,71 (0,30) | 0,57 (0,45) | 0,60 (0,52) | 0,35 (0,33) | 0 (1,6) | 1 (1,4) | `s` třikrát, `d`, `q`, `o`, `l`, `k`, `r` |
| f57v, prstenec 1 | 21 | 0,64 (0,21) | 0,45 (0,30) | 0,43 (0,35) | 0,41 (0,24) | 0 (3,6) | 0 (3,3) | `o` 4, `v`, `y`, `d`, `l`, `s`, `r` po 2 |
| f57v, prstenec 3 | 11 | 0,75 (0,28) | 0,49 (0,40) | 0,48 (0,48) | 0,54 (0,31) | 0 (1,9) | 0 (1,7) | `o` 2, ostatní po 1 |
| f57v, prstenec 4 | 28 | 0,56 (0,18) | 0,62 (0,27) | 0,55 (0,29) | 0,43 (0,21) | 0 (4,9) | 0 (4,4) | `l` 5, `r`, `s` po 3 |
| f57v, prstenec 2 (řada) | 68 | 0,69 (0,12) | 0,71 (0,17) | 0,61 (0,20) | 0,65 (0,14) | 0 (11,8) | 0 (10,8) | 17 značek po čtyřech |

V řádku „písmeno navíc“ je kritérium bez omezení na čtyři písmena, proto je v něm i `t` a `q`.

### (c) f57v: skupina znaků a slovo

**Jak se měřilo.** Dvacet položek z `data/f57v_polozky.tsv` (jeden až tři znaky a za nimi slovo). Poslední znak skupiny proti prvnímu znaku slova, stejným postupem jako v testu 1: bity z řádku tabulky švu, slova zamíchaná mezi položkami, zasazený signál. Řádek tabulky má jen 11 položek (tabulka z ruky 1) nebo 13 (ruce 1 až 3); zbylé končí vzácným znakem (`v`, `x`, `g`, `@172;`).

![f57v, kruhy; druhý prstenec zvenku je řada jednotlivých znaků](../../images/cisla/f57v_kruhy.jpg)

| tabulka | položek | vlastní znak | zamícháno | p | jiný řádek tabulky | zasazený signál | poznáno v |
|---|---|---|---|---|---|---|---|
| ruka 1 | 11 | +6,07 | −3,68 ± 3,75 | 0,004 | −5,09 ± 2,92 (0 z 5000) | +2,11 ± 2,50 | 47 % |
| ruce 1 až 3 | 13 | +9,23 | −3,84 ± 3,44 | 0,0002 | −4,64 ± 3,95 (0 z 5000) | +3,82 ± 3,20 | 81 % |

Po znacích (ruka 1): `o` před `rkedam` a `lkeeol` +6,29; `s` před `aiin` +2,12; `r` před `opaiin` a `okeey` +0,65; `y` před `daiir`, `chedaiin`, `soeos` +0,22; `l` před `shkeal` +0,11; `d` před `soefchees` a `okeeod` −3,33. V tabulce z rukou 1 až 3 k tomu `k` před `eeety` a `sher` +2,79.

### (d) f57v: dvojice znaků před slovem

**Jak se měřilo.** Sousední znaky ve skupinách (`o d` dvakrát, `s y` dvakrát, `d o`, `o l`, `o k`, `l o`; `p o`, `a r`, `l g`, `v r` mají první znak, kterým končí méně než 100 slov, a nepočítají se). U každé dvojice: kolikrát stojí jako poslední znak slova a první znak dalšího (hranice), kolikrát jako sousedé uvnitř slova, a zdvih (kolikrát víc, než kdyby se oba znaky potkávaly náhodně). Kontrola: druhé znaky zamíchané mezi dvojicemi (2000krát).

| dvojice | jako hranice slov | zdvih | pořadí mezi 268 druhy hranic | podíl všech hranic | uvnitř slova | zdvih | slov začíná touhle dvojicí | slov jí končí |
|---|---|---|---|---|---|---|---|---|
| `o d` | 108 ze 761 slov na `-o` | 1,61 | 38. | 0,40 % | 1802 | 1,24 | 0,69 % | 0,57 % |
| `s y` | 33 z 623 | 1,74 | 68. | 0,12 % | 92 | 0,70 | 0,02 % | 0,18 % |
| `d o` | 77 z 374 | 0,93 | 47. | 0,28 % | 417 | 0,30 | 0,94 % | 0,04 % |
| `o l` | 102 ze 761 | 3,34 | 40. | 0,37 % | 4926 | 3,51 | 3,23 % | 9,01 % |
| `o k` | 76 ze 761 | 3,01 | 48. | 0,28 % | 5298 | 3,83 | 6,65 % | 0,09 % |
| `l o` | 870 ze 4446 | 0,88 | 10. | 3,20 % | 476 | 0,95 | 0,50 % | 0,09 % |

- Průměrný dvojkový logaritmus zdvihu osmi dvojic jako hranice: +0,75; druhé znaky zamíchané −0,04 ± 0,36; aspoň tolik ve 13 z 2000. Uvnitř slova: +0,19 proti −1,54 ± 0,95; v 76 z 2000.
- Šest různých dvojic dohromady dělá 4,7 % všech hranic mezi delšími slovy. Šest nejčastějších druhů hranic dělá 39,3 %; šest náhodně vybraných druhů 2,2 % ± 2,9 %.
- Mezi 32 znaky všech skupin není žádné `n`; kdyby to byly konce slov, čekalo by se 5,6.

**Výsledek: neplatí. Jednotlivý znak není konec bez slova; většinou je to odtržený první znak dalšího slova.**

- **(a) Po znacích.** `r` a `l` v rukách 2 a 3: první znak dalšího slova, s náskokem 2,6 až 5,7 chyby průměru (`l chedy` = `lchedy`, `r aiin` = `raiin`); spojení s dalším slovem dá doložené slovo v 60 až 77 % proti 14 až 31 % u náhodné dvojice. `y`, `o`, `d` v ruce 1: první znak dalšího slova (náskok 3,2, 1,9 a 1,0). `r` a `l` v ruce 1: spíš odtržený konec slova před ním (`cho l` = `chol`); slovo vznikne v 57 a 75 % proti 7 a 6 %. `s`: čtení „konec“ a „první znak“ od sebe nejdou oddělit (náskok 0,7 až 1,2), protože po `s` přijde `a` nebo `o` v obou tabulkách; spojení `s` s dalším slovem ale dá slovo v 51, 84 a 80 % proti 13 až 22 %, což mluví pro první znak. `y` v rukách 2 a 3: nesedí žádné čtení (všechna čísla kolem nuly nebo záporná).
- **Rozhodující číslo pro hypotézu:** po osamělém `y` přijde `q-` ve 12 až 13 % (ruce 2 a 3), po slově končícím na `-y` ve 32 až 34 %. Osamělé `y` tedy šev nespouští.
- **(b) Které znaky.** Samostatně stojí `s`, `y`, `l`, `o`, `r`, `d`. Není to vzorek konců slov: `y` má 22 % místo 41 % a `n` chybí (3 z 1086, čekalo by se 188). Není to ani vzorek začátků: chybí `q` a `ch`. Všechna místa (písmeno navíc, sloupce, prstence) jsou blíž osamělým znakům v textu nebo všem znakům než koncům slov; sloupec f76r je od osamělých znaků v textu k nerozeznání (0,35 proti 0,33 čekaným). `n` nestojí ve sloupcích a prstencích ani jednou ze 197 znaků.
- **(c) [Položky f57v](rada_znacek.md#f57v-znacky-po-dvou-a-za-nimi-slovo).** Vazba mezi posledním znakem skupiny a začátkem slova je (p 0,004 a 0,0002), ale je silnější, než by dal šev sám (+6,07 proti +2,11 ± 2,50), a nesou ji `o` před `l…` a `r…`, `s` před `aiin`, `k` před `eeety`: znak a slovo se čtou jako jedno slovo. `y`, hlavní znak švu, dává +0,22 ze tří položek a `q-` po něm nestojí ani jednou. Síla testu je jen 47 a 81 %.
- **(d) Dvojice.** Jsou to znaky, které se k sobě hodí (zdvih nad zamíchání, 13 z 2000), ovšem stejně tak uvnitř slova (`ol`, `ok`, `od`) jako přes mezeru. Jako hranice slov jsou řídké: kromě `l o` (desátý nejčastější druh hranice) stojí na 38. až 68. místě a nejčastější švy textu (`-y` a `q-`, `-n` a `o-`) mezi nimi nejsou vůbec.

**Co to říká o pomůcce.** Jednotlivý znak není nastavení, které by řídilo další slovo jako konec slova před ním. Je to kus slova napsaný s mezerou, nejčastěji jeho první znak. Sada znaků, které takhle stojí (`s`, `y`, `l`, `o`, `r`, `d`), je stejná v textu, na začátku řádku i na okrajích a není to sada konců slov, protože v ní chybí `n`. Pro konstrukci stroje z toho plyne jedna věc: slovo má vpředu odnímatelný kus o jednom znaku, který se dá napsat zvlášť, vynechat nebo vyměnit, a zbytek je pořád běžné slovo. Stroj, který by šev zapisoval jako samostatnou značku, by musel občas zapsat i `n`, a to rukopis nedělá.

## Čím si nejsem jistý

- **Test 1, f76r.** Nízké p (0,003 až 0,049) stojí na sedmi až osmi řádcích a na tom, kam padly tři řádky začínající na `q`. Počítám to jako nerozhodnuto, ne jako nic. Při čtení skenu by stálo za to ověřit, ke kterému řádku značky na f76r patří.
- **Test 1, značky `p` a `k`.** Devět z 26 řádků f49v test neposoudí, protože na `p`, `k` a oblouček slova nekončí. Hypotéza „značka jako konec slova“ je pro ně bezobsažná, ne vyvrácená.
- **Test 2.** Rozdělení na „`s` a `o` sedí, `y` a `d` ne“ čtu jako odtržený první znak, ne jako šev. Rozhodl to až test 7; z testu 2 samotného to neplyne.
- **Test 3.** Míra je vzájemná informace nad zamícháním uvnitř stránky, ne odložený zisk jako ve `docs/FAKTA.md`. Čísla uvnitř řádku (0,09 až 0,26 bitu) proto nejsou přímo srovnatelná s řádky D a E; u ruky 1 vychází víc než „skoro nic“.
- **Test 4.** Přepočet na „krok ve 3 % a 11 % řádků“ je přímá úměra mezi dvěma kontrolami, ne měření. U ruky 1 se na obou polovinách stránek našlo stejné pořadí `o q ch d sh s t y` a 5 z 10 080 pořadí je stejně dobrých; to je nejsilnější číslo pro kruh v celém testu a vyvrací ho jen to, že o dva řádky níž krok nepokračuje (0,148 proti 0,145 ± 0,015).
- **Test 4, kontrola podle polohy.** Míchá mezi řádky téže ruky, ne téže stránky. Obliba určitého začátku na stránce nebo v odstavci v ní není držená; proto je návrat stejné hodnoty o dva až šest řádků níž nad kontrolou.
- **Test 5, T4.** Šifra „keyword“ je moje, ne z projektu, a její jádra se po slepení dvou kusů občas shodnou u různých slov (proto známé třídy dávají u latiny 0,57, ne 1). Jako strop pro „jádro = heslo“ je tedy spíš nízká. Šifry nad ohýbaným textem jsem zkoušel jen dvě a jen nad dvěma texty.
- **Test 5, T2.** Síla 13 ze 48 je z osmi textů. Značky jsem vzal jako nejčastější slova šablony; s jinými pevnými slovy může vyjít jinak.
- **Test 6.** Části jsou odečtené jednoduchým pravidlem u každého slova, ne řezem ze `scripts/archive/analysis/slot_rings.py`, který na část slov nesedí. V první verzi skriptu s tím řezem vyšlo totéž (vysoký znak v ruce 3 nejvíc), jen na méně dvojicích; ta verze ve výpisu není. Slabou změnu jedné části (v polovině slov řádku) test spolehlivě nevidí.
- **Test 7 (a).** Čtení „první znak“ a „poslední znak“ si u `r` a `l` v ruce 1 půjčují stejný doklad (slovo před končí na `o`). U `s` čtení neoddělím vůbec. Mezery beru jisté i nejisté stejně; velká část osamělých znaků stojí právě u nejistých mezer, a tam je „odtržený kus slova“ skoro totéž co „přepisovatel si nebyl jistý mezerou“.
- **Test 7 (c), (d).** Dvacet položek a osm dvojic. Výsledek (c) je průkazný, jeho výklad jako „znak a slovo je jedno slovo“ stojí na pěti položkách.
