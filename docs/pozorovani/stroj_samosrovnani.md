# Stroj, který se srovnává sám: řádek tabulky podle posledního znaku na stránce

> !! **Šev z postupu padá sám, zbytek jen zčásti, a pořadí řeči postup neschová.** Šifra, u které se řádek tabulky pro další slovo bere z posledního znaku právě napsaného slova a řádek písma začíná z klidu, dá šev uvnitř řádku (0,34 až 0,36 bitu; rukopis 0,24) a po rozdělení slitých slov ho má v rozsahu rukopisu v 9 textech z 10. Písař při tom nic nehlídá a čtenář čte slovo po slovu. Nejlepší varianta (P4) má v rozsahu rukopisu 19 / 16 / 21 / 23 měr z 36 ve čtyřech korpusech; řetěz s dorazem O2 má 10 / 11 / 7 / 9, list S1 15 / 15 / 15 / 14, návod pro písaře 25 / 25 / 29 / 30 (tyhle tři z druhého běhu měření strojů, 5. 10.). Samo nepadá: podíl slov psaných jednou (41 až 52 % proti 65 %), obliba koncovek po arších, slovo vracející se ob jedno, a hlavně pořadí řeči, které je v zápisu vidět (návaznost slov 1,2 bitu proti 0,005). Pořadí schová až zápis řádku na přeskáčku podle pásku (0,04 bitu, pořád nad rozsahem).

*Pozorování, 5. 10. 2026. Zadání RemoteFox: postavit a změřit postup psaní, u kterého pravidelnosti rukopisu vzniknou samy, bez toho, aby je písař hlídal ([požadavky z praxe](../archiv/SIFRA_2026-10-13.md#provedeni)). Skript `scripts/archive/machines_selfsync.py`, výpis `data/results/2026-10-05_machines_selfsync/machines_selfsync_run.txt`. Měřeno [systémem měření](../distributed/system.md) (36 měr, čtyři korpusy, rozsahy z půlek jazyka B), srovnání s [výsledky ostatních strojů](../distributed/korpusy/vysledky_stroju.md).*

**Druhé kolo (5. 10. v noci)** zkoušelo dostat z postupu začátek řádku, oblibu koncovek po arších a slova psaná jednou; je [na konci](#druhe-kolo). Krátce: začátek řádku jde jen zčásti (70 % proti 88 %), oblibu koncovek dá list seznamu na arch přesně (176 mbit proti 169), ale za cenu hlavy slovníku, a slova jednou nezvedne nic nad 57 %.

## Krátce

- **Nápad:** řádek tabulky pro další slovo určuje poslední znak slova, které už na stránce stojí. Žádný skrytý stav. Na začátku řádku písma se začíná z pevné polohy.
- **Co z toho padá samo:** šev uvnitř řádku; nula přes konec řádku (když text sám přes konec nepokračuje); to, že poslední znak předpoví začátek dalšího slova líp než celé slovo; víc různých slov; chyba poškodí 1,06 jednotky.
- **Co vyšlo jinak, než jsem čekala:** kotouč, který pootáčí celá slova (D1), šev nedá vůbec (0,012 bitu). Šev vznikne, jen když se podle řádku mění samotný začátek slova. To sedí s měřením, že začátek jde hlavně se svým jádrem a s předchozí koncovkou jen slabě (`docs/FAKTA.md` D19).
- **Proč padají O2 a O10:** ne na švu a ne na četnostech jader, ale na dvou věcech. Kruhy po sedmnácti umí 867 slov (slovník, slova jednou, délka slova) a řetěz otáčí oběma kruhy o celou polohu, čímž srovná všechny četnosti naplocho (deset nejčastějších slov 5,7 % textu proti 23 %) a smaže oblibu archu.
- **Hlavní brzda:** jednotka menší než slovo psaná v pořadí řeči. Stejný stroj nad zamíchanými jednotkami (P1s) má 17 / 17 / 20 / 22 měr, nad textem 15 / 14 / 18 / 21.
- **Počet měr je hrubé číslo.** Samotná zásoba tvarů rukopisu bez jakéhokoli postupu (N0) dá 12 / 14 / 14 / 16. Postup přidává 5 až 7 měr, ne 20.

## Proč padají O2 a O10

[Řetěz s dorazem](../hypotezy_agenti/mechanismus.md) je tomuhle nápadu nejblíž: stav se čte z právě napsaného slova a na začátku řádku se vrací do klidu. V druhém běhu měření strojů (5. 10.) má O2 10 / 11 / 7 / 9 měr a O10 10 / 10 / 8 / 11. Srovnala jsem je se stroji stejné rodiny, které mají tytéž kruhy a řetěz nemají (O1, O3, O6, O9); čísla jsou z uložených tabulek, podoba „jak je psán“.

| míra | rukopis B | O2 | O10 | bez řetězu (O1, O3, O6, O9) | odkud to je |
|---|---|---|---|---|---|
| různých slov v 10 000 | 1 807 | 911 | 1 153 | 680 až 1 142 | kruhy |
| z nich jednou | 65 % | 14 % | 26 % | 14 až 34 % | kruhy |
| délka slova | 4,50 | 3,49 | 3,54 | 3,43 až 3,59 | kruhy |
| bity na znak | 1,89 | 2,27 | 2,31 | 2,10 až 2,21 | kruhy |
| slova mimo vzorec | 28 % | 0 % | 1,2 % | 0 až 2,9 % | kruhy |
| čtyři nejčastější jádra | 54 % | 46 % | 45 % | 45 až 57 % | v rozsahu; po rozdělení slitých slov mimo (46 % proti 59 až 81 %) |
| šev | 0,245 | 0,106 | 0,111 | 0,005 | řetěz ho dá, ale poloviční |
| návaznost slov | 0,005 | 0,007 | 0,010 | 0,18 až 0,22 | řetěz schová pořadí |
| deset nejčastějších slov | 23 % | 5,7 % | 5,3 % | 8,4 až 19 % | řetěz srovná četnosti |
| vazba předního a zadního kusu | 0,33 | 0,025 | 0,023 | 0,033 až 0,31 | řetěz (a kruhy točené zvlášť) |
| obliba koncovek (mbit) | 169 | 2,8 | 5,3 | 43 až 228 | řetěz ji smaže |
| arch → zadní kus | 0,12 | 0,004 | 0,004 | 0,04 až 0,23 | řetěz ji smaže |
| slovo ob jedno | 2,47 | 0,93 | 1,25 | 1,37 až 2,70 | řetěz |
| shluky častých slov | 1,54 | 1,07 | 1,00 | 1,13 až 1,78 | řetěz |
| poslední znak proti slovu | 1,38 | 2,40 | 2,49 | 0,08 až 0,12 | řetěz, přestřelí |

Co z toho plyne:

- **Slovník a slova jednou jsou věc kruhů, ne řetězu.** Sedmnáct předních kusů, tři počty `e` a sedmnáct zadních kusů je nejvýš 867 slov, a slabiky se do sedmnácti poloh skládají přes sebe. Stroje bez řetězu na tom padají stejně.
- **Četnosti jader to nejsou.** Čtyři jádra má O2 v rozsahu (46 %); mimo vypadnou až proti rozdělenému rukopisu.
- **Řetěz ve tvaru „otoč oba kruhy o polohu právě napsaného slova“ je moc silný stav.** Kruh předních kusů se otáčí o polohu zadního kusu a naopak, tedy o číslo, které je skoro rovnoměrné. Každý kus pak vyjde skoro stejně často. Tím zmizí těžká hlava slovníku, vazba kusů, obliba archu i shluky. Pořadí řeči to schová, ale za cenu všeho ostatního.
- **Šev je poloviční,** protože stav je poloha celého kusu a poslední znak z ní ukazuje jen část.

Úpravy, které z toho plynou a které stroje níž zkoušejí:

1. Místo kruhů po sedmnácti celá zásoba tvarů, seřazená podle četnosti.
2. Stav jen z posledního znaku (šest řádků), ne z polohy obou kusů.
3. Stav smí hýbat jen začátkem slova. Zbytek slova nese jednotku vstupu beze změny, takže četnosti zůstanou.
4. Pořadí řeči se musí schovat jinak než stavem (pásek, P3).

## Varianty

Všechny píšou nad stejnými deseti texty (albánština, bretonština, střední francouzština, židovská kastilština, litevština, střední holandština, okcitánština, kečuánština, tagalština, vietnamština; každá pátá jazyková skupina rodiny šifer), 20 000 slov, řádek 7 až 12 jednotek, odstavec 3 až 8 řádků.

**Co si každý stroj bere z rukopisu** (jazyk B, text odstavců jak je psán, volné tvary sloučené):

- seznam slov (N0, D1) nebo těl slov (ostatní) seřazený podle četnosti; tělo je slovo bez začátku, tedy jádro a koncovka. Slov je 3 729, těl 2 667;
- které začátky stojí před tělem, jež začíná daným znakem (podíl nad 5 %): před `k` to jsou `qo`, `o`, nic, `y`; před `ch` nic; před `a` nic, `d`, `s`; před `l` nic, `o`, `qo`; před `r` nic, `o`;
- které poslední znaky jsou dost časté, aby měly vlastní řádek (nad 10 %): `y`, `n`, `l`, `r`.

**Co si nebere:** žádnou tabulku „co po čem“. Řádek, ve kterém se slovo píše, určuje text napsaný dosud; jednotku určuje vstup. Jednotky se k tvarům přiřazují podle pořadí četnosti v daném textu. Pořadí řádků (`y`, `n`, `l`, `r`, jiný znak, začátek řádku = pootočení o 0 až 5 míst) je libovolné a neladila jsem ho.

| stroj | jednotka | co dělá řádek tabulky | navíc |
|---|---|---|---|
| N0 | slabika | nic (jedna tabulka) | základ: co dá sama zásoba tvarů |
| D1 | slabika | pootočí celý seznam slov o 0 až 5 míst | kotouč slov |
| P1 | slabika | pootočí kruh začátků; tělo zůstává | o jedno místo dál, když slabika začíná slovo textu |
| P1x | slabika | jako P1 | bez návratu do klidu na začátku řádku (kontrola) |
| P2 | slabika | jako P1 | zvyk: slovo o jednom nebo dvou znacích se v polovině případů napíše bez mezery k dalšímu |
| L1 | dvojice písmen | jako P1 | |
| M2 | 200 nejčastějších slov celých, zbytek po slabikách | jako P1 | zvyk jako P2 |
| W2 | každé slovo má heslo (2 592 hesel, zbytek se vynechá) | jako P1 | zvyk jako P2 |
| P3 | slabika | jako P1 | řádek se píše na přeskáčku podle pásku |
| P4 | slabika | jako P1 | pásek a zvyk jako P2 |
| P1s | slabika, vstup zamíchaný | jako P1 | kontrola: zbyde tabulka, ne text |

### P1 podrobně

**Pomůcka.** Seznam slabik s tělem slova u každé (medián 1 780 řádků; dobový nomenklátor měl stovky hesel, tohle je několik listů) a malá tabulka kruhů: dvanáct sloupců podle prvního znaku těla, šest řádků podle posledního znaku na stránce.

**Postup, čtyři kroky na slovo:**

1. Podívej se na poslední znak slova, které jsi právě napsal. Ten říká řádek (`y`, `n`, `l`, `r`, cokoli jiného; na začátku řádku písma pevný šestý řádek).
2. Najdi slabiku v seznamu a vezmi její tělo.
3. V tabulce kruhů najdi sloupec podle prvního znaku těla a v něm začátek na svém řádku. Začíná-li slabika slovo textu, vezmi začátek o jedno místo dál.
4. Napiš začátek a tělo.

**Příklad** (tabulka z latinského herbáře Egerton 747):

```
aqua vite bis in die  ->  kedy lky okeol y chekey chedy cheekeey
   a     začátek řádku, začíná slovo   tělo kedy,     kruh qo o - y, místo 5+1 -> nic   kedy
   qua   po y, uvnitř slova            tělo lky,      kruh - o qo,   místo 0   -> nic   lky
   vi    po y, začíná slovo            tělo keol,     kruh qo o - y, místo 0+1 -> o     okeol
   te    po l, uvnitř slova            tělo y,        kruh - d,      místo 2   -> nic   y
   bis   po y, začíná slovo            tělo chekey,   kruh jen nic                      chekey
   in    po y, začíná slovo            tělo chedy,    kruh jen nic                      chedy
   die   po y, začíná slovo            tělo cheekeey, kruh jen nic                      cheekeey
```

Tatáž slabika `a` se po `y` píše `qokedy` nebo `okedy`, po `n` `okedy` nebo `kedy`, po `l` `kedy` nebo `ykedy`. To je „několik zápisů téže jednotky“, jen si mezi nimi písař nevybírá: vybere stránka.

**Čtení zpět.** Čtenář má stejný seznam seřazený podle těl. Znak před slovem mu řekne řádek, tělo slabiku, místo začátku v kruhu, jestli slabika začíná slovo. Nepotřebuje nic psát a nepotřebuje číst od začátku řádku: řádek tabulky pro kterékoli slovo vidí na stránce.

**Zápis na přeskáčku (P3).** Pásek s čísly říká, v jakém pořadí se berou jednotky řádku: každá čtvrtá, pak totéž od druhé, od třetí, od čtvrté. Píše se pořád zleva doprava. Čtenář položí stejný pásek nad řádek a čte v pořadí čísel; může, protože řádek tabulky pro každé slovo mu říká znak před ním. Tohle jsem s lidmi nezkoušela.

## Výsledky

Počet měr v rozsahu jazyka B z 36, podle mediánů přes deset textů. V závorce nejnižší a nejvyšší počet u jednotlivého textu. Řádky O2, O10, S1, Naibbe, návod pro písaře a zamíchaná písmena jsou z druhého běhu měření strojů (5. 10.).

| stroj | jak je psán | očištěný | opatrně rozdělený | volně rozdělený |
|---|---|---|---|---|
| N0 zásoba bez stavu | 12 (6 až 17) | 14 (4 až 16) | 14 (8 až 17) | 16 (10 až 18) |
| D1 kotouč slov | 16 (6 až 16) | 16 (7 až 16) | 16 (11 až 18) | 16 (10 až 18) |
| P1 kruh začátků | 15 (11 až 17) | 14 (10 až 17) | 18 (13 až 18) | 21 (13 až 21) |
| P1x bez návratu do klidu | 14 (9 až 16) | 13 (8 až 16) | 17 (12 až 18) | 19 (13 až 20) |
| P2 se zvykem slévat | 16 (11 až 17) | 14 (10 až 16) | 17 (13 až 19) | 22 (16 až 21) |
| L1 dvojice písmen | 10 (8 až 14) | 12 (7 až 15) | 13 (10 až 17) | 16 (10 až 18) |
| M2 nomenklátor 200 slov | 12 (11 až 17) | 11 (9 až 17) | 17 (12 až 18) | 18 (14 až 21) |
| W2 heslo pro každé slovo | 11 (6 až 18) | 9 (6 až 18) | 11 (8 až 16) | 13 (11 až 17) |
| P3 pásek | 17 (11 až 19) | 15 (12 až 17) | 20 (16 až 20) | 23 (15 až 23) |
| **P4 pásek a zvyk slévat** | **19** (13 až 21) | **16** (12 až 21) | **21** (15 až 21) | **23** (17 až 24) |
| P1s kontrola, zamíchaný vstup | 17 (13 až 19) | 17 (13 až 21) | 20 (17 až 22) | 22 (18 až 24) |
| O2 řetěz s dorazem | 10 | 11 | 7 | 9 |
| O10 řetěz a zvyky okrajů | 10 | 10 | 8 | 11 |
| S1 list se seznamem slov | 15 | 15 | 15 | 14 |
| Naibbe | 19 | 18 | 16 | 17 |
| návod pro písaře | 25 | 25 | 29 | 30 |
| kontrola: zamíchaná písmena | 9 | 11 | 16 | 17 |

Míry, o které šlo, v podobě „jak je psán“ (mediány; tučně v rozsahu B):

| míra | rukopis B | rozsah | N0 | D1 | P1 | P1x | P2 | M2 | W2 | P3 | P4 | P1s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| šev (bity) | 0,245 | 0,221 až 0,277 | 0,021 | 0,012 | 0,355 | 0,356 | 0,349 | 0,392 | 0,724 | 0,346 | 0,336 | 0,337 |
| vazba přes mezeru | 0,239 | 0,214 až 0,289 | 0,038 | 0,024 | **0,287** | 0,377 | **0,282** | 0,298 | 0,553 | **0,262** | **0,247** | **0,262** |
| šev uvnitř řádku (mbit) | 247 | 227 až 275 | 21 | 12 | 355 | 356 | 349 | 392 | 725 | 346 | 337 | 337 |
| poslední znak proti slovu | 1,38 | 0,96 až 1,83 | 0,12 | 0,23 | **1,32** | **1,26** | **1,40** | **1,57** | 2,59 | 2,68 | 2,79 | 2,71 |
| šev přes konec řádku (mbit) | 4,9 | −4,0 až 18,1 | 18,5 | **9,0** | 31,3 | 337 | 34,4 | **12,9** | **11,7** | **1,9** | **5,1** | **0,4** |
| různých slov v 10 000 | 1 807 | 1 344 až 2 733 | 923 | 854 | **1 471** | **1 417** | **1 751** | **2 036** | **2 658** | **1 580** | **1 934** | **1 762** |
| z nich jednou | 65 % | 62 až 70 % | 35 % | 24 % | 41 % | 40 % | 48 % | 46 % | 60 % | 43 % | 52 % | 44 % |
| jednou ze všech slov | 10,5 % | 5,2 až 21 % | 2,0 % | 1,2 % | 3,9 % | 3,7 % | **5,7 %** | **6,4 %** | **10,3 %** | 4,4 % | **7,1 %** | 4,6 % |
| čtyři nejčastější jádra | 54 % | 38 až 67 % | **58 %** | **57 %** | **43 %** | **43 %** | **40 %** | 33 % | **39 %** | **42 %** | **40 %** | **42 %** |
| návaznost slov (bity) | 0,005 | do 0,007 | 1,12 | 0,38 | 1,19 | 1,25 | 1,10 | 0,95 | 0,51 | 0,039 | 0,036 | **0,005** |
| jednou: začátek řádku | 2,43 | 2,10 až 2,60 | 1,00 | 1,20 | 1,54 | 1,00 | 1,63 | 1,75 | 1,61 | 1,17 | 1,23 | 1,13 |
| vlastní opakovaná slova | 0,016 | do 0,099 | **0,063** | **0,052** | 0,101 | 0,101 | 0,133 | 0,110 | 0,295 | 0,108 | **0,097** | **0,005** |
| slova vázaná na úsek | 1,10 | 1,03 až 1,18 | 1,25 | **1,13** | 1,25 | 1,25 | 1,26 | 1,35 | 1,44 | 1,25 | 1,25 | 1,00 |

Totéž proti opatrně rozdělenému rukopisu:

| míra | rukopis B | rozsah | N0 | P1 | P2 | P3 | P4 | P1s |
|---|---|---|---|---|---|---|---|---|
| šev (bity) | 0,352 | 0,293 až 0,425 | 0,115 | **0,380** | **0,382** | **0,371** | **0,371** | **0,372** |
| poslední znak proti slovu | 1,17 | 0,87 až 1,41 | 0,52 | **1,08** | **1,10** | **1,37** | **1,38** | **1,36** |
| šev přes konec řádku (mbit) | 7,9 | −24 až 28 | **19,4** | **26,4** | 30,0 | **1,2** | **5,0** | **1,6** |
| z nich jednou | 62 % | 59 až 65 % | 32 % | 39 % | 45 % | 42 % | 49 % | 43 % |
| návaznost slov (bity) | 0,031 | 0,006 až 0,044 | 0,75 | 0,72 | 0,71 | 0,083 | 0,084 | 0,050 |
| čtyři nejčastější jádra | 70 % | 59 až 81 % | **73 %** | **64 %** | **63 %** | **64 %** | **63 %** | **64 %** |

Čtení zpět a cena (mediány přes texty; poškozen jeden znak v každém padesátém slově):

| stroj | písmen vstupu se vrátí | hranice slov se vrátí | jednotek ztracených na jeden poškozený znak | znaků na písmeno vstupu | řádků tabulky |
|---|---|---|---|---|---|
| N0 | 100 % | 0 % | 1,00 | 1,66 | 1 780 |
| D1 | 100 % | 0 % | 1,22 | 1,65 | 1 780 |
| P1, P1x, P3 | 100 % | 73 % | 1,06 až 1,07 | 1,72 | 1 780 |
| P2 | 98,7 % | 71 % | 1,06 | 1,72 | 1 780 |
| L1 | 100 % | 73 % | 1,08 | 2,32 | 350 |
| M2 | 99,1 % | 71 % | 1,06 | 1,57 | 1 948 |
| W2 | 89,4 % | 69 % | 1,04 | 0,99 | 2 592 |
| P4 | 96,6 % | 70 % | 1,27 | 1,72 | 1 780 |

- Hranice slov se nevrátí u těl, před kterými stojí jen jeden začátek (hlavně `ch`).
- U W2 chybí 5,7 % jednotek: slova, na která v zásobě nezbylo tělo.
- U P4 slité slovo, které nejde rozdělit, posune celý řádek na pásku.

## Co z rukopisu padá z postupu samo a co ne

**Padá samo:**

- **Šev uvnitř řádku.** Bez stavu 0,021 bitu (N0), s řádkem tabulky podle posledního znaku 0,34 až 0,36. Proti rozdělenému rukopisu je v rozsahu v 9 textech z 10. Proti textu, jak je psán, je asi 1,4krát silnější než rukopis a v rozsahu není; vazba přes mezeru bez odečtení náhody v rozsahu je (0,25 až 0,29).
- **Šev je věc začátku slova, ne celého slova.** Kotouč, který pootočí celý seznam slov (D1), dá 0,012 bitu: první znaky všech řádků tabulky jsou pořád stejná směs. To jsem předem čekala obráceně.
- **Nula přes konec řádku je věc návratu do klidu.** Bez něj 337 mbit (P1x), s ním 31 (P1). Těch 31 není šev, ale text: slabiky pokračují přes konec řádku a samy nesou 18,5 mbit i bez stavu (N0). Když pořadí textu vidět není, je to nula (P3 1,9; P1s 0,4).
- **Poslední znak předpoví další začátek líp než celé slovo.** P1 1,32krát jak je psán (rukopis 1,38). U strojů bez pořadí řeči (P3, P4, P1s) to proti psanému rukopisu přestřelí (2,7krát), proti rozdělenému sedí (1,37krát proti 1,17).
- **Slovník roste.** N0 923 různých slov v 10 000, P1 1 471, se zvykem slévat 1 751, s páskem a zvykem 1 934; rukopis 1 807.
- **Chyba poškodí jedno slovo.** 1,06 jednotky na poškozený znak; dvě, jen když je poškozený poslední znak.
- **První slovo řádku se liší od vnitřku.** Jen velikost a směr nesedí: u P1 má začátek nebo vysoký znak 53 % prvních slov a 62 % vnitřních, v rukopisu 88 % a 59 %. Směr určuje, kterou polohu má klid; je šest možností a zkoušela jsem jednu. Druhé slovo řádku se u stroje neliší (62 %), v rukopisu ano (48 %).
- **Slovo psané jednou stojí častěji na začátku řádku.** 1,5 až 1,6krát (P1, P2), rukopis 2,4krát; bez stavu 1,0krát. Směr sedí, velikost ne.

**Padá ze zásoby tvarů, ne z postupu** (má to i N0): bity na znak, pevnost pozic, délka slova a její rozptyl, čtyři nejčastější jádra, slova mimo vzorec, vazba předního a zadního kusu.

**Padá z textu, ne z postupu:** shluky častých slov proti textu, jak je psán (1,13 až 1,23; v rozsahu v 7 až 9 textech z 10; zamíchaný vstup 0,96 a v žádném). Proti rozděleným korpusům už ne.

**Nepadá:**

- **Pořadí řeči.** Návaznost slov 1,19 bitu (rukopis 0,005), opakované dvojice 3,5krát (rukopis 1,24krát). Řádek tabulky podle posledního znaku pořadí neschová, protože tělo slova nese jednotku beze změny. Pásek to stáhne na 0,039 a opakované dvojice do rozsahu (1,49krát), návaznost ale zůstává pětkrát nad horním okrajem rozsahu.
- **Podíl slov psaných jednou.** 41 % (P1), 48 % (P2), 52 % (P4) proti 65 %. Blíž je jen heslo pro každé slovo (W2, 60 %), které padá skoro na všem ostatním.
- **Obliba koncovek po arších** (35 až 37 mbit proti 169; v rozsahu v žádném textu) a arch → zadní kus (0,03 proti 0,12). Co tam je, nese text; zamíchaný vstup má nulu.
- **Slovo ob jedno** (0,7 až 1,0 proti 2,5).
- **`qok` po `-y` a `ok` po `-n`** (0,36 a 0,37 proti 0,59 a 0,74). Tohle je věc pořadí řádků tabulky, které jsem zvolila bez dívání; jiné pořadí by to posunulo. Není to tedy nález ani proti, ani pro.
- **Koncovka → další jádro.** S pořadím řeči 0,25 (moc), bez něj 0,013 (málo); rukopis 0,082.
- **Téma.** Text nad skutečnou řečí drží slova u svého úseku víc než rukopis (1,25krát proti 1,10krát; vlastní opakovaná slova 0,10 proti 0,016).

## Předpovědi

Zapsané v hlavičce skriptu. První zkouška (dva texty, jen šev, slovník a návaznost) ukázala, že první předpověď byla špatně; ostatní jsou zapsané po ní a před plným během. Švem a slovníkem jsem tedy návrh vybírala a nejsou to nezávislé testy.

| předpověď | vyšlo |
|---|---|
| jakákoli tabulka s řádky dá šev (D1 0,15 až 0,6) | **ne:** 0,012 |
| P1 šev 0,28 až 0,40, přes konec řádku 10 až 50 mbit, P1x nad 100 | ano: 0,355; 31; 337 |
| P1 13 až 21 měr | ano: 14 až 21 |
| N0 9 až 13 měr | zčásti: 12 až 16 |
| P2 o 5 až 10 bodů víc slov jednou než P1 | ano: 48 % proti 41 % |
| W2 55 až 62 % slov jednou, šev nad P1 | ano: 60 %; 0,72 |
| návaznost slov nad textem 0,3 až 1,2, P1s v rozsahu | skoro: 0,38 až 1,38; P1s 0,005 |
| P3 a P4 návaznost 0,01 až 0,1, opakované dvojice v rozsahu, 16 až 20 měr jak je psán a 19 až 23 po řezu | ano: 0,039 a 0,036; 1,49krát; 17 a 19; 20 až 23 |
| první slovo řádku má začátek častěji než vnitřek | **ne:** 53 % proti 62 %, opačně |
| obliba archu, shluky a slovo ob jedno nevyjdou | obliba a slovo ob jedno ne; shluky proti psanému textu vyšly z textu samy |
| čtení zpět 100 % bez slévání, 97 až 99 % s ním, chyba 1,0 až 1,3 jednotky | ano; P4 96,6 % |

## Druhé kolo

Tři věci, které nejlepšímu stroji prvního kola (P4) chybějí, zkoušené jako vedlejší účinek postupu, ne jako pravidlo navíc. Všechny varianty stojí na P4 (kruh začátků podle posledního znaku, pásek, zvyk slévat). Výpis `data/results/2026-10-05_machines_selfsync/machines_selfsync_run2.txt` (dvě volání skriptu za sebou: P4 až P11 a P12 až P14), stejných deset textů.

**Měřeno proti novým tabulkám.** Během druhého kola se po druhé recenzi změnil `scripts/metrics.py`: slovník se počítá na 9 000 slovech místo 10 000 (posunuly se rozsahy dvou měr slovníku, ostatních 34 je stejných). P4 má proti novým tabulkám stejných 19 / 16 / 21 / 23 měr jako v prvním kole. Jak tu škálu číst: vzorek téhož textu (každá druhá stránka jazyka B) má 36 měr z 36, jiná část rukopisu (jiná ruka a oddíl) 21 až 28. Srovnávací řádky ostatních strojů se v té době přeměřovaly, takže ve výpisu jsou ze staršího běhu (`machines_unmerged_*`).

| stroj | co má navíc proti P4 | co si bere z rukopisu navíc |
|---|---|---|
| P5 | řádek písma začíná v tom řádku tabulky, po kterém je začátků nejvíc (žádný vlastní řádek pro klid) | nic |
| P6 | klid je vlastní řádek, ve kterém kruh nemá prázdné místo, takže každé tělo dostane začátek | vzácnější začátky před tělem (nad 1 %): před `ch` to jsou `d`, `y`; před `k` `qo`, `o`, `y`; před `a` `d`, `s`, `o` |
| P7 | každá jednotka má tři zápisy (stejné jádro, koncovka o 0, 1, 2 místa dál v pořadí četnosti); písař má na arch (30 řádků) jeden list seznamu s jedním z nich | pořadí šestnácti koncovek podle četnosti |
| P8 | tytéž zápisy; písař drží u každé jednotky oblíbený a mění ho jednou za 50 použití | totéž |
| P9 | P6 a P7 | obojí |
| P10 | tytéž zápisy; písař píše první a v jednom použití z dvaceti sáhne po jiném | jako P7 |
| P11 | P6 a P10 | obojí |
| P12 | tři zápisy jen u nejčastějších jednotek (kolik těl v zásobě zbývá), zápis je celé tělo ze zásoby (dobové homofony); list na arch | nic |
| P13 | zápisy jako P12; první a občas jiný | nic |
| P14 | P6 a P12 | jako P6 |

Čtení zpět zůstává: čtenář zná všechny zápisy téže jednotky.

### Výsledky druhého kola

Mediány přes deset textů; míry z podoby „jak je psán“, počet měr ve čtyřech korpusech.

| stroj | měr z 36 | první slovo se začátkem / druhé / uvnitř | jednou: začátek řádku | obliba koncovek (mbit) | arch → zadní kus | shluky častých slov | z různých slov jednou | různých slov v 9 000 | čtyři jádra | vlastní opakovaná slova | slova vázaná na úsek | písmen zpět |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rukopis B | | 88 / 48 / 59 % | 2,43 | 169 | 0,123 | 1,54 | 65,8 % | 1 732 | 54 % | 0,016 | 1,10 | |
| rozsah | | | 2,10 až 2,60 | 76 až 224 | 0,039 až 0,165 | 1,07 až 1,89 | 62,5 až 69,5 % | 1 257 až 2 682 | 38 až 67 % | do 0,099 | 1,03 až 1,18 | |
| P4 | 19 / 16 / 21 / 23 | 54 / 62 / 63 % | 1,23 | 36 | 0,031 | 1,13 | 52,5 % | 1 833 | 40 % | 0,097 | 1,25 | 96,6 % |
| P5 | 19 / 15 / 21 / 23 | 70 / 63 / 62 % | 0,82 | 36 | 0,031 | 1,12 | 52,1 % | 1 758 | 40 % | 0,090 | 1,25 | 96,8 % |
| P6 | 19 / 15 / 21 / 23 | 100 / 63 / 62 % | 1,22 | 35 | 0,030 | 1,16 | 52,7 % | 1 858 | 40 % | 0,088 | 1,24 | 97,0 % |
| P7 | 10 / 9 / 16 / 16 | 55 / 61 / 61 % | 1,32 | **176** | 0,168 | 2,54 | 56,9 % | 2 927 | 25 % | 0,259 | 1,38 | 97,5 % |
| P8 | 13 / 12 / 17 / 15 | 56 / 61 / 61 % | 1,29 | **78** | **0,062** | **1,32** | 50,3 % | 2 032 | 25 % | 0,113 | 1,20 | 97,1 % |
| P9 | 10 / 10 / 15 / 15 | 100 / 61 / 61 % | 1,29 | **178** | 0,176 | 2,49 | 57,4 % | 2 987 | 25 % | 0,246 | 1,37 | 97,9 % |
| P10 | 12 / 10 / 18 / 17 | 54 / 61 / 61 % | 1,14 | 30 | 0,030 | 1,15 | 54,5 % | 2 018 | 26 % | 0,106 | 1,25 | 98,0 % |
| P11 | 13 / 10 / 15 / 17 | 100 / 60 / 61 % | 1,32 | 27 | 0,029 | 1,15 | 54,9 % | 2 091 | 26 % | 0,088 | 1,25 | 98,1 % |
| P12 | 12 / 9 / 16 / 12 | 54 / 63 / 62 % | 1,36 | 69 | **0,067** | 2,33 | 53,5 % | 2 592 | 26 % | 0,131 | 1,28 | 98,0 % |
| P13 | 14 / 12 / 16 / 18 | 54 / 60 / 60 % | 1,24 | 30 | 0,031 | 1,16 | 53,4 % | 1 931 | 30 % | 0,088 | 1,20 | 98,9 % |
| P14 | 12 / 9 / 16 / 13 | 100 / 61 / 62 % | 1,34 | 72 | **0,062** | 2,44 | 52,8 % | 2 650 | 26 % | 0,158 | 1,30 | 98,5 % |

Tučně jsou hodnoty tří měr archu, které jsou v rozsahu rukopisu. Jeden poškozený znak stojí 1,23 až 1,31 jednotky jako u P4.

Okraje řádku, stejnou funkcí na rukopisu i na strojích (řádky aspoň pěti slov):

| | první slovo psané jednou | poslední jednou | uvnitř jednou | poslední končí na `m` | uvnitř na `m` | poslední končí na `y` | uvnitř na `y` |
|---|---|---|---|---|---|---|---|
| rukopis B | 19,3 % | 20,3 % | 8,1 % | 18,6 % | 0,6 % | 42 % | 46 % |
| P4 | 8,6 % | 7,1 % | 6,9 % | 2,5 % | 2,9 % | 44,5 % | 45,6 % |
| P5 | 5,6 % | 7,1 % | 7,0 % | 2,6 % | 2,9 % | 45,0 % | 45,5 % |
| P6 | 8,4 % | 7,2 % | 7,1 % | 2,7 % | 2,9 % | 44,8 % | 45,8 % |
| P7 | 15,1 % | 12,5 % | 11,6 % | 3,8 % | 3,7 % | 43,4 % | 43,9 % |

### 1. Začátek a konec řádku

- **Klid jako běžný řádek tabulky (P5) dá směr, ne velikost.** První slovo má začátek nebo vysoký znak v 70 % případů proti 62 % uvnitř; rukopis 88 % proti 59 %. Víc z toho nejde: čtvrtina slov má tělo na `ch`, před kterým v běžném kruhu žádný začátek není.
- **Klid, který nabízí začátek každému tělu (P6), dá 100 %,** tedy víc než rukopis. To už není vedlejší účinek: je to řádek tabulky postavený tak, aby začátek dal, a bere si z rukopisu vzácné začátky navíc. Písař při něm nic nehlídá, ale tabulku někdo takhle napsat musel.
- **Druhé slovo řádku nepadá.** U všech variant má začátek stejně často jako slovo uvnitř (61 až 63 %); v rukopisu 48 % proti 59 % (A27). Druhé slovo se píše v řádku tabulky podle konce prvního slova a konec prvního slova se od jiných neliší.
- **Slovo psané jednou na začátku řádku nepadá.** Poměr proti vnitřku 0,82 (P5) a 1,22 (P6) proti 2,43. První slovo je psané jednou v 5,6 až 8,6 % případů, uvnitř v 7 %; rukopis 19 % proti 8 %. Tvary z klidového řádku se z velké části shodují s tvary z jiných řádků, takže vzácné nejsou.
- **Konec řádku: stroj tam nedělá nic a je to vidět.** Poslední slovo končí na `m` ve 2,5 % případů jako uvnitř (rukopis 18,6 % proti 0,6 %) a je psané jednou stejně často jako slovo uvnitř (rukopis 20 % proti 8 %, A29). Z tohohle postupu konec řádku nepadá; v rukopisu se na konci řádku se slovem něco dělá (A28).
- **Počet měr se nehnul** (19 / 15 / 21 / 23): sada měr začátek řádku skoro nevidí.

### 2. Obliba koncovek po arších

- **List seznamu na arch (P7) ji dá přesně.** Obliba koncovek 176 mbit (rukopis 169), v rozsahu ve všech deseti textech a ve všech čtyřech korpusech. Arch → zadní kus 0,168 (rukopis 0,123; těsně nad rozsahem jak je psán, v rozsahu po řezu ve všech textech). K tomu vyšlo, co jsem nečekala: **slovo vracející se ob jedno** 2,53 (rukopis 2,47, v 8 textech z 10), které žádná varianta prvního kola neměla.
- **Oblíbený zápis, který se pomalu mění (P8), ji dá slabší:** 78 mbit (dolní okraj rozsahu, v 5 textech z 10), arch → zadní kus 0,062 a shluky 1,32 v rozsahu ve všech textech.
- **Občasný jiný zápis (P10) nedá nic** (30 mbit).
- **Cena je hlava slovníku, u všech variant s víc zápisy.** Čtyři nejčastější jádra spadnou ze 40 na 25 až 30 % (rukopis 54 %), deset nejčastějších slov z 15 na 8 až 10 % (rukopis 23 %), slova mimo vzorec vzrostou z 37 na 47 až 56 %, bity na znak z 2,00 na 2,13 až 2,35. U listu na arch navíc: různých slov 2 927 (nad rozsahem), shluky 2,54 (moc), opakované dvojice 3,9krát (rukopis 1,24krát), protože uvnitř archu se drží stejná slova. Počet měr proto klesne z 19 na 10 až 14.
- **Ta cena není vada jedné konstrukce.** Zkusila jsem dvě: tři koncovky k jednomu jádru (P7 až P11), kde se běžná jádra `k` a `ch` spotřebují po pěti jednotkách místo šestnácti, a celá těla ze zásoby jen pro nejčastější jednotky (P12 až P14), kde zbylé jednotky dostanou těla z konce seznamu. Obojí skončí na 25 až 30 %. Zásoba tvarů rukopisu má hlavu jen jednu; kdo ji rozdá třikrát, o ni přijde.

### 3. Slova psaná jednou a téma

- **Víc zápisů podíl skoro nezvedne.** Z 52,5 % (P4) na 56,9 % s listem na arch (P7), 54,5 % s občasným jiným zápisem (P10), 53,5 % s celými těly (P12); oblíbený zápis ho sníží na 50,3 % (P8). Rukopis 65,8 %, rozsah od 62,5 %; v rozsahu není žádný text žádné varianty jak je psán.
- **Proč:** zápisy užívané stejně často vyrábějí nová běžná slova, ne vzácná. A občasný jiný zápis se u časté jednotky opakuje, takže taky není psaný jednou.
- **Téma s listem na arch vzroste, jak hrozilo.** Vlastní opakovaná slova 0,097 → 0,259 (rozsah do 0,099), slova vázaná na úsek 1,25 → 1,38 (rozsah do 1,18). To je stejná potíž jako u glosáře S8: slovo, které žije jen na svém archu, vypadá jako téma. U oblíbeného zápisu (P8) a občasného jiného (P10) téma nevzroste (0,11 a 1,20 až 1,25).

### Pořadí řeči

Neřešeno. U P4 až P6 zbývá návaznost slov 0,033 až 0,038 bitu proti 0,005 (horní okraj rozsahu 0,007), tedy pětkrát víc; s listem na arch 0,06.

### Co z druhého kola padlo samo a co ne

- **Samo, a dobře:** obliba koncovek, arch → zadní kus a slovo ob jedno z listu seznamu na arch. Písař nic nehlídá, jen má před sebou jiný list.
- **Samo, ale jen směr:** první slovo řádku má začátek častěji než vnitřek, když klid není vlastní řádek (70 % proti 62 %).
- **Nepadá:** druhé slovo řádku, slovo psané jednou na okrajích řádku, `m` a `y` na konci řádku, podíl slov psaných jednou.
- **Nejde dohromady:** obliba archu z víc zápisů a hlava slovníku. Nejlepší stroj podle počtu měr proto zůstává P4 (nebo P6 se začátkem na každém prvním slově), ne žádná varianta s oblibou archu.

### Předpovědi druhého kola

| předpověď | vyšlo |
|---|---|
| P5: první slovo se začátkem v 65 až 75 %, druhé jako uvnitř | ano: 70 %; 63 % proti 62 % |
| P6: první slovo v 95 až 100 %, druhé jako uvnitř | ano: 100 %; 63 % proti 62 % |
| P6: slovo jednou na začátku řádku 2 až 4krát častěji | **ne:** 1,22krát |
| P6: o jednu až dvě míry víc než P4 jak je psán | **ne:** stejně (19) |
| P7: obliba koncovek nad rozsahem (přes 250 mbit) | **ne:** 176, v rozsahu |
| P7: o 8 až 12 bodů víc slov jednou | **ne:** o 4,4 bodu |
| P7: téma vzroste mimo rozsah, deset nejčastějších slov klesne | ano: 0,259 a 1,38; 8,1 % |
| P8: obliba 40 až 90 mbit, téma vzroste míň než u P7 | ano: 78; 1,20 |
| P8: stejný zisk slov jednou jako P7 | **ne:** pokles o 2 body |
| poslední slovo řádku se neliší od vnitřku | ano |
| P10 (po zkoušce na dvou textech): 58 až 66 % slov jednou, o 20 až 35 % víc různých slov | **ne:** 54,5 %; o 10 % |
| P12 až P14: čtyři jádra jako P4 | **ne:** 26 až 30 % |
| P12: obliba 60 až 150 mbit, 2 300 až 2 900 různých slov, 50 až 56 % jednou | ano: 69; 2 592; 53,5 % |
| P13: do dvou měr od P4 | **ne:** 14 proti 19 |

## Čím si nejsem jistá

- **Kolik z výsledku je zásoba tvarů.** Stroje píšou tvary rukopisu v jeho četnostech. N0 bez postupu má 12 až 16 měr a zamíchaná písmena 9 až 17 (druhý běh měření strojů, 5. 10.). Rozdíl P4 proti N0 je 7 / 2 / 7 / 7 měr.
- **Velikost švu není nález.** Záleží na pořadí řádků a na tom, kolik vstupu začátek nese: když nenese nic (W2, každá jednotka začíná slovo), je šev 0,72. Dá se tedy naladit kamkoli mezi 0,3 a 0,7 a nejspíš i níž. Nález je jen to, že vzniká, kde se láme a co ho nese.
- **Rozsah z půlek je úzký** a počet měr skáče: u jednoho textu 11, u jiného 19. Deset textů, jedno semeno.
- **Míry švu proti psanému rukopisu nesedí u žádné varianty** (0 textů z 10), sedí až proti rozdělenému. V rozdělených korpusech řez sám šev přidává: stroj bez stavu má po řezu 0,11 až 0,18.
- **Pásek.** Čtení na přeskáčku díky viditelnému řádku tabulky jsem neověřila na lidech. Krok čtyři jsem zvolila jednou; jiné kroky jsem nezkoušela. Přeskládání slov má v `SIFRA.md` vlastní vyloučení (E7, E8, E15), proti kterým jsem pásek neměřila.
- **Zvyk slévat** (slovo do dvou znaků, v polovině případů) je vymyšlený, ne změřený. Řez používá kusy rukopisu.
- **Značka „začíná slovo“ v začátku slova** je moje volba, jak dát začátku nést vstup. Jiná volba dá jiný šev i jiné čtení hranic.
- **Druhé kolo: tři zápisy a koncovka „o místo dál“ jsou jedna volba.** Dva zápisy místo tří, nebo list, který se liší jen u části jednotek, by hlavu slovníku stály míň a oblibu archu daly slabší; kde je rovnováha, jsem nehledala. Arch má u stroje 30 řádků, míra měří bloky po 100 a 300 slovech; s jinou délkou archu vyjdou jiná čísla.
- **Druhé kolo: srovnávací řádky jiných strojů jsou ze staršího běhu** (texty strojů nesloučené, slovník na 10 000 slovech). Po doběhnutí přeměření je skript vezme z nových tabulek sám.
- **Výpis druhého kola je ze dvou volání skriptu** a první pokus o něj spadl v souhrnu, protože se pod ním změnily tabulky; hodnoty v dokumentu jsou z opakovaného běhu proti novým tabulkám.
- **Nezávislá recenze neproběhla.** Podle pravidel projektu má souhrn po delší samostatné práci jít před čtením do recenze se zadáním „hledej, co je špatně“.

## Co dál

- **Pořadí řeči je jediná věc, která rozhoduje.** Stojí za to změřit pásek proti testům přeskládání (E7, E8, E15, test periody) a zkusit kroky 3 až 6 a pásek přes dva řádky.
- **Poloha klidu a pořadí řádků.** Projít všech šest poloh klidu a podívat se, jestli některá dá první slovo řádku se začátkem v 84 % a druhé ve 39 % zároveň. Pokud ne, okraj řádku z tohohle postupu nepadá.
- **Kolik vstupu nese začátek.** Rukopis má šev 0,24 a začátek jde hlavně s jádrem (D19). Stroj, kde začátek nese víc než jeden bit vstupu, by měl mít šev slabší; dá se spočítat, kolik bitů by to muselo být.
- **Slova jednou.** Žádná varianta nad slabikami nepřesáhla 52 %. Zkusit jednotku mezi slabikou a slovem (nomenklátor 500 až 1 000 slov) spolu s páskem.
- **Obliba archu.** Druhé kolo: list seznamu na arch ji dá (176 mbit), ale rozdá hlavu slovníku. Zkusit list, který se od sousedního liší jen u části jednotek nebo jen u vzácnějších, a dva zápisy místo tří; a změřit proti H17, jestli takový list nevypadá jako klíč.
- **Konec řádku a druhé slovo.** Z postupu nepadají. Konec řádku má v rukopisu vlastní zásah (A28); jako zvyk ruky by šel přidat, ale to už je pravidlo navíc.
- **Recenze** tohohle dokumentu a skriptu.

## Soubory

- `scripts/archive/machines_selfsync.py`: stroje, čtení zpět, měření přes `scripts/metrics.py`
- `data/results/2026-10-05_machines_selfsync/machines_selfsync_run.txt`: celý výpis prvního kola (110 běhů, hodnoty všech 36 měr, matice po textech)
- `data/results/2026-10-05_machines_selfsync/machines_selfsync_run2.txt`: výpis druhého kola (80 a 30 běhů, proti tabulkám z 5. 10.)
- srovnávací řádky: `data/metrics/machines_*.tsv`
