# Vlastnosti šifry

Kdyby rukopis byl šifra, co o ní víme. Tahle stránka nebere text jako text (to dělá `VLASTNOSTI.md`), ale jako výstup stroje: z čeho je složená jednotka, co má stav a kdy se mění, kde by byl klíč, co se děje s pořadím, jak velký je slovník a jak se to dalo psát. U každé vlastnosti je číslo a odkaz do `docs/FAKTA.md` (písmeno a číslo v závorce) nebo na dokument, kde je měření rozepsané. Stav k 5. 10. 2026.

Dvě věci předem. Všechno, co tu stojí, platí i pro postup bez obsahu: popisuje to pomůcku, ne to, jestli do ní něco vstupuje. A recenze: stroje a [periody kol](docs/pozorovani/periody_kol.md) z 3. 10. prošly 5. 10. [třetí recenzí](docs/pozorovani/recenze_2026-10-06.md). Hlavní záporný závěr stojí; dvě věty byly špatně, čtyři tvrzení silnější než měření a jedna míra má chybu v nule. Opravy jsou u řádků, kterých se týkají. Vnitřky strojů O, P a W a testy T1 až T7 recenze neprověřila. Lokalita slov, šev za prvním znakem, počasí jako klíč a ověření koncovek, které si mění strany obliby, nezávislou recenzí neprošly. U rozdělení slitých slov ze 4. 10. prošly recenzí skripty a měření strojů proti čtyřem podobám textu ([druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md)).

Čísla bez poznámky platí pro text, jak je psán. Kde je rozdělení slitých slov mění, stojí vedle hodnota po rozdělení: první je opatrný řez, druhá volný. Hodnoty pro všechny čtyři podoby textu jsou v `docs/system/tabulky.md`, vlastnosti před řezem a po něm v [odlitém korpusu](docs/pozorovani/odlity_korpus.md).

## Krátce

- **Jednotka je menší než psané slovo, ale není to slabika ani znak.** Krátký kus (`l`, `ol`, `r`) se píše dohromady s dalším slovem; je to zvyk v psaní mezer (A17). Po rozdělení slitých slov (4. 10.) má podoba B 1 300 až 1 900 různých slov na 20 000 místo 3 290, tedy slovník velký jako u slabik. Dál ale roste jako slovník slov a slov psaných jednou zůstává 63 % (opatrný řez; volný 53 až 55 %) (A19, A22, C10). Od slabik to ale neodliší: totéž dá proud slabik, kde je pár procent sousedů slitých (C10 po druhé recenzi), a co slova psaná jednou jsou, se právě prověřuje.
- **Slovo je jedno políčko tabulky,** ne tři kola točená každé zvlášť: části slova jsou svázané a polovina kombinací chybí. Po rozdělení je vazba částí dvojnásobná (0,33 → 0,72 bitu) a čtyři nejčastější jádra dělají 70 % slov místo 54 %.
- **Stav má jeden článek a žije uvnitř řádku:** konec slova řídí začátek dalšího a to, jestli další slovo dostane vysoký znak. Na konci řádku se vrací do klidu. Po rozdělení je šev silnější (0,24 → 0,35 bitu) a přes konec řádku dál nic nevede. Začátek řádku není věc levého okraje: první slovo za kresbou, která řádek přeruší, se chová jako první slovo řádku (A35).
- **Klíč není.** Řádek, odstavec, stránka ani arch nic nepřepínají; mezi archy se mění, jak často se co píše, ne co který tvar znamená. Perioda klíče v textu není, ani po rozdělení; kolo krokované po slově by test viděl, kdyby řídilo aspoň polovinu slov. Kolo po archu test nerozhodne. Signál, který test otočné mřížky ukazoval po rozdělení, je místo slova v řádku (E23); mřížka pevné velikosti je vyloučená jen slabě a mřížku, jejíž velikost se mění po arších, test tak, jak běžel, vidět nemohl.
- **Pořadí vstupu ve výstupu není,** a vzácné slovo se v okolí nevrací. Po rozdělení slitých slov je v podobě B vidět vazba krátkého kusu (`l`, `ol`, `r`) na slovo za ním (0,033 bitu); mezi plnými slovy pořadí dál není.
- **[Volné tvary](EXPERIMENTY.md#2-volne-varianty-dva-tvary-jedno-pismeno) nenesou nic.**
- **Psalo se to z hlavy, plynule, [pěti lidmi](PISARI.md),** skoro bez oprav.
- **Rozdělení nezměnilo** oblibu archu, okraje řádku, zarážky, lokalitu slov ani bity na znak (A19).
- **Stroje jsou změřené znovu,** proti čtyřem podobám textu a s rozsahy vzatými z dat ([Jak měříme](SYSTEM.md), [výsledky strojů](docs/system/vysledky_stroju.md)). Vzorek téhož textu má v rozsahu rukopisu 36 měr z 36, jiná část rukopisu (jiná ruka a oddíl) 21 až 28, jazyk A 17 až 24. Typický stroj má 10 až 11. Nejlepší šifry nad skutečným textem mají 16 až 20, tedy jako jazyk A. Návod pro písaře má 25 až 30, tedy jako jiná část rukopisu a o 6 až 11 měr pod vzorkem téhož textu; je to ale model naučený na rukopisu. Podrobněji v oddílu „Co šifra ještě být může“.

## Jednotka

| vlastnost | změřeno | co z toho plyne pro šifru |
|---|---|---|
| kolik nese slovo | 8,9 bitu (B), 9,1 (A); slova jazyků 8,3 až 11,3 (C1). Po rozdělení 7,5 / 7,4 (B) a 8,0 / 7,9 (A) (`docs/system/tabulky.md`) | psané slovo nese tolik co slovo textu; rozdělené slovo míň, pod nejnižší hodnotou slov jazyků |
| kolik nese znak | 1,9 bitu; hlásková písma 2,7 až 3,5 (A2). Po rozdělení 1,8 (A19) | znak není písmeno; málo informace je ve znaku, ne ve slově |
| slovo je skoro celé dané pravidlem „který znak smí po kterém“ | poměr 1,14 až 1,17; jazyky 1,6 až 2,0 (A5) | uvnitř slova není volnost navíc |
| velikost slovníku | 3 290 různých slov na 20 000 (B); slova jazyků medián 3 442, slabiky 1 114. Po rozdělení 1 894 / 1 462 (A19) | text, jak je psán, má slovník slov. Po rozdělení leží mezi slovy a slabikami, takže velikost slovníku sama mezi nimi nerozhodne (řádky níž) |
| slova psaná jen jednou | 65 až 68 % různých slov; slova jazyků 57 %, slabiky 32 až 33 % (C2). Po rozdělení 63 / 55 % (A19); v 10 000 slovech 62 / 55 % proti 26 až 47 % u slabik (C10) | drží i po rozdělení: víc než slabiky. Od slabik to ale neodliší: proud slabik, kde se náhodně slije 3 až 10 % sousedů, má 48 až 64 % jednotek psaných jednou (C10 po [druhé recenzi](docs/pozorovani/recenze_2026-10-05_b.md)) |
| [slovník je otevřený](EXPERIMENTY.md#je-slovnik-otevreny-sifra-pismeno-slovo-z-tabulky) | Heapsův exponent 0,65 až 0,69; šifra s konečnou tabulkou slov 0,24 (C3). Po rozdělení roste slovník z 10 000 na 20 000 slov 1,72 / 1,58krát; slabiky nejvýš 1,47krát (C10) | slova se tvoří, neberou se ze seznamu. Po rozdělení je to slabší důvod: proud slabik s pár procenty slitých sousedů roste 1,41 až 1,60krát (C10 po recenzi), a co jsou slova psaná jednou, se právě prověřuje (viz „Co šifra ještě být může“) |
| délka slova | 4,4 znaku, rozptyl 1,54 až 1,56; slovo složené ze slabik 3,7 (A6). Po rozdělení 3,7 / 3,6 znaku, rozptyl 1,58 / 1,55 (`docs/system/tabulky.md`) | jedno nastavení na slovo a nanejvýš krátký přívěsek; nikdy dvě plná nastavení za sebou. Po rozdělení stojí přívěsek jako vlastní slovo, proto je slovo kratší; rozptyl drží |
| z kolika kusů slovo je | jeden 57 %, dva 27 %, tři 4 %; druhý kus má asi jeden znak. Po rozdělení je mimo vzorec tří částí 8,0 / 1,7 % slov místo 28 % (`docs/system/tabulky.md`) | přívěsek (`o`, `y`, `l`, `d`, `s`), ne další slabika |
| [slepence](EXPERIMENTY.md#slepena-slova-je-slovo-nejmensi-jednotka) | slovo psané jednou jde rozříznout na dvě běžná slova v 33 až 41 % (zamíchaná písmena 4 až 5 %); běžné delší slovo v 79 až 80 % (P4) | mezera není spolehlivá hranice jednotky |
| slovník je ze dvou vrstev | do vzorce tří částí padne 72 % slov a jen třetina slovníku (1 397 různých); zbylých 28 % slov nese dvě třetiny slovníku a z 81 % jde rozříznout na dvě slova ve vzorci (`lchedy`, `olkeedy`). Jedno nastavení a u čtvrtiny slov krátké druhé dá 3 905 různých slov, 58 % jednou a délku 4,58 ± 1,65; rukopis 4 261, 68 %, 4,48 ± 1,56 (A16) | malý slovník kotoučů není překážka: stačí krátký přívěsek u čtvrtiny slov. Kusů je 124 předních a 81 zadních, ne sedmnáct |
| slitá slova jsou psaní mezer, ne slovník | krátký kus se píše dohromady s dalším slovem podle toho, který to je: `l` 90 %, `ol` 71 %, `ar` 31 %; kde stojí zvlášť, je mezera nejistá ve 36 až 62 % (jinde 8 %). Po rozříznutí slitých slov 2 069 různých slov a 57 % jednou místo 4 397 a 69 % (A17) | jednotka je menší než psané slovo; čísla 2 069 a 57 % jsou z volného řezu, který řeže i slova, jež jsou jedno (další řádek) |
| [po rozdělení slitých slov](docs/pozorovani/odlity_korpus.md) | opatrný řez (jen kusy, které rukopis píše i zvlášť; 17,9 % slov): B má 1 894 různých slov na 20 000 místo 3 290, jednou 63 % (volný řez 1 462 a 55 %), délka slova 3,7 znaku místo 4,4, čtyři jádra 69 % místo 53 %. Funkce vrátí 85 % známých hranic (A18, A19). Když se navíc vynechá šum přepisu a sejme znak před prvním slovem řádku a odstavce, vyjde 1 708 a 63 % (volný řez 1 317 a 53 %) místo 3 342 a 65 % (A21, A22) | velikost slovníku byla z velké části věc mezer: odlitý rukopis leží mezi slovy jazyků (3 442) a slabikami (1 114). Slova psaná jednou drží; nese je desetina slov mimo vzorec (`odaiin`, `choky`, `cheky`) |
| [slova psaná jednou](EXPERIMENTY.md#jsou-slova-psana-jednou-preklepy-slita-slova-nebo-vyjimky) | hromadí se na okrajích řádku: první slovo řádku 14,8 %, poslední 12,3 %, uvnitř 5,7 %; první slovo odstavce 35,5 %. 55 % jde rozdělit na dvě nebo tři slova vzorce, 16 % má vzácný nebo nečitelný znak, 6 % je z obvyklých kusů (A20) | jisté je místo na řádku. Že nejsou překlepy a že jsou to hlavně slitá slova, stojí na slabé kontrole ([druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md)). Právě se to prověřuje: po volném řezu jich v textu odstavců zbývá asi 1 215 a rychlý počet říká, že 1 110 z nich jde zapsat jako řetízek dvou až čtyř běžných slov; hotový výsledek to není |
| [mezera je daná okolím](EXPERIMENTY.md#je-mezera-dana-okolnimi-znaky) | ze dvou znaků vlevo a vpravo jde vrátit s přesností 94 až 96 % (E11) | mezera sama nic nenese |
| délka zápisu | podmínka zadání, ne měření: nejvýš asi dva znaky na písmeno vstupu | šifry „písmeno na slovo“ jsou kapacitou drahé: 35 tisíc slov je pár stran textu |

## Tvar slova

| vlastnost | změřeno | co z toho plyne |
|---|---|---|
| [tři přihrádky](EXPERIMENTY.md#ma-slovo-stavbu-predpona-jadro-koncovka) | začátek (`qo`, `o`, `q`, `d`, `y`, `s` nebo nic), jádro, jedna z 16 koncovek (A4) | |
| rozpočet | začátek 1,41 + jádro 5,26 + koncovka 2,24 bitu (A11) | začátek je celý stav; na vstup zbývá nejvýš pět až šest bitů na slovo |
| jiný řez: přední kus, počet `e`, zadní kus | přední kus 17 nastavení nad 1 % slov, zadní 15; do vzorce padne 69 až 78 % slov (A13 až A15). Po rozdělení 90 až 92 % / 97 až 98 % slov; předních kusů nad 1 % je 22 / 15 / 14 (ruce 1 / 2 / 3) místo 24 / 17 / 15 (`docs/pozorovani/odlity_korpus.md`) | sedmnáctka závisí na prahu a na ruce, není to počet poloh |
| [části jsou svázané](docs/pozorovani/krouzky.md#jsou-to-tri-nezavisle-casti) | přední × zadní kus 0,56 až 0,74 bitu; slovo nese 7,8 až 8,5 bitu, tři volné části by daly 9,5 až 9,9. Po rozdělení 0,71 až 0,90 / 0,56 až 0,82 bitu; táž vazba měřená po blocích 300 slov 0,33 → 0,72 (B) (A19) | části se nenastavují každá zvlášť; dva kotouče točené zvlášť vazbu ničí (0,026). Vazbu zvedá odříznutý kus, který má prázdný přední kus i prázdné jádro |
| zarážky | z tabulky 17 × 3 × 17 je použito 60 % políček; tři pravidla vysvětlí 78 % zavřených; do zavřených padá 2 až 4 % slov. Po opatrném řezu 2 až 3 %; volný řez zavřená slova vyrábí (7 až 11 %) | tabulka s proškrtnutými políčky, ne kolíčky na ose |
| nerovné četnosti | čtyři jádra (`k`, prázdné, `ch`, `kch`) dělají 45 % (A) a 53 % (B) slov; 80 % slov pokryje 51 jader (G11). Po rozdělení 55 % (A) a 69 % (B), volný řez 58 a 71 % (A19) | stav nesmí četnosti srovnat naplocho; po rozdělení jsou četnosti ještě nerovnější |
| pevná místa znaků | `q` na začátku 99,4 %, `n` na konci 98,8 %, `i` a `e` jen uprostřed (A1, A3) | |
| vysoký znak | ve slově nejvýš jeden; dva má 1 % slov (A7) | jedno místo ve slově |
| `p` a `f` nestojí před `e` | po `k` je `e` v 39 %, po `p` pod 1 % (A12) | v prvním řádku odstavce se mění jen `kch` na `pch` |
| [kmen si koncovku nedrží](EXPERIMENTY.md#drzi-si-kmen-svou-koncovku-a-zacatek-na-jinem-archu) | stejný kmen na jiném archu má stejný konec ve 28 až 35 % toho, co je možné; texty typicky 70 % (G12) | koncovka nepatří ke slovu tak jako v jazyce |

Rozpočet bitů, pevná místa znaků, pravidlo o vysokém znaku a kmen s koncovkou se po rozdělení nepřeměřovaly. Pevnost pozic znaků ze sady měr drží (80 % → 82 / 79 %; `docs/system/tabulky.md`).

## Co nenese nic

| vlastnost | změřeno |
|---|---|
| [volné tvary](EXPERIMENTY.md#ktere-dvojice-znaku-jsou-zamenitelne) `k`/`t`, `p`/`f`, `ch`/`sh` | volbu nepředpoví nic (rám slova 7 % informace, sousedé 2 až 3 %, písař 0 %); má setrvačnost ruky: opakování 62,5 % proti 57,5 % (B2, B3) |
| počet čárek `ain`/`aiin` | zvyk ruky a archu; jádro ho nepředpoví (B4, P29) |
| bit na slovo ve volných tvarech | nenalezen; test má sílu jen při bezchybném zápisu (B8) |
| délky běhů volných tvarů | všech 18 kanálů v nule |
| [proud koncovek](EXPERIMENTY.md#je-zprava-v-proudu-koncovek) | 0,03 bitu; proud písmen textu nejméně 0,22 (G9) |
| proud jader | 0,000 až 0,003 bitu (F2); po rozdělení 0,011 / 0,012 (B) a 0,004 / 0,003 (A), protože odříznutý kus má prázdné jádro (`docs/system/tabulky.md`) |
| jeden rys slova (poslední znak, délka, počet `e`) | nejvýš 0,05 bitu; písmena italštiny 0,58 (F9) |
| první znaky řádků | sloupec má fakticky osm znaků; [akrostich](EXPERIMENTY.md#akrostich-zprava-v-prvnich-znacich-radku) vyloučen jen slabě (E16) |

Co naopak volné není: počet `e` a volbu `a`/`o` v koncovce jádro předpoví (odstraní 23 až 37 % chyb; B5).

Volné tvary, počet čárek a první znaky řádků se po rozdělení nepřeměřovaly; řez znaky uvnitř slova nemění. Mění, které slovo je kolikáté, takže proudy koncovek a jednotlivých rysů slova (G9, F9) platí pro text, jak je psán.

## Stav: co se kdy mění

| kdy | co se děje | změřeno |
|---|---|---|
| po každém slově | **[šev](docs/pozorovani/hranice_slov.md):** poslední znak slova řídí první znak dalšího | 0,13 / 0,25 / 0,24 bitu (ruce 1 / 2 / 3); po `-y` začíná další na `qo-` v 31 %, jinde v 5 až 9 % (D1, D2). Po rozdělení 0,19 / 0,35 / 0,35, volný řez 0,27 / 0,41 / 0,42 (A19) |
| | rozhoduje znak, ne slovo | poslední znak předpoví začátek líp než celé slovo: poměr 1,38 (B), jazyky 0,28 až 0,58 (D5). Po rozdělení 1,17 / 1,12 (`docs/system/tabulky.md`): znak vede dál, ale míň |
| | je to sklon, ne zákon | úspěšnost odhadu začátku 25 → 34 % (D14) |
| | **[šev sahá za první znak](EXPERIMENTY.md#jak-hluboko-do-dalsiho-slova-sev-saha):** konec slova řídí, jestli další slovo dostane vysoký znak | další slovo na `ch`: po `-l` 18 / 14 / 16 % proti 22 / 25 / 27 %, po `-n` 33 / 39 / 37 % proti 29 / 30 / 31 %; má to i ruka 1 (D18). Po rozdělení je to ostřejší: po `-l` u rukou 2 a 3 9 a 8 % proti 20 a 18 % (`docs/pozorovani/odlity_korpus.md`) |
| | paměť je jeden článek | slovo o dvě dál kolem nuly; devět dvojic částí slova na vzdálenost 2 až 4 v šumu (F16, F17) |
| | nic nedrží přes několik slov | sousedé se stejným předním kusem 8,7 až 11,2 % proti 8,9 až 10,1 % |
| | [ozvěna](EXPERIMENTY.md#ozvena-vraci-se-stejne-jadro) | stejné jádro se vrací do tří čtyř slov; slovo ob jedno 2,6krát častěji než náhodou (F6). Sada měr dává pro B 2,47krát, po rozdělení 2,27 / 2,10krát (`docs/system/tabulky.md`) |
| po řádku | šev se přetrhne | přes konec řádku 0 ± 0,01 bitu (E1); po rozdělení 0,008 / 0,007 bitu (`docs/system/tabulky.md`) |
| | [první slovo dostane písmeno navíc](EXPERIMENTY.md#ma-prvni-slovo-radku-znak-navic) | `y`, `d`, `s`, `o`; volí se podle prvních znaků slova (před `t` je to `y` v 93 %), jiné než o řádek výš (E3, E12, E14). Pravidlo korpusu znak sejme u 24,1 % prvních slov řádku a zbyde běžné slovo (u druhých slov řádku 2,1 %): `y` 237krát, `d` 214, `t` 157, `s` 156, `p` 37; spolehlivé je to u `y`, `d`, `s` (A21). První slovo za kresbou uprostřed řádku se chová stejně: na `d`, `y`, `s` začíná v 50 %, první slovo řádku ve 47 %, slovo uvnitř týchž řádků ve 27 % (A35) |
| | poslední slovo má tvar „před pauzou“ | bez `e` 78 až 90 %, na `-m` 10 až 23 % proti 1 až 2 % uvnitř (E4). Slov na `-am` je 135 na tisíc posledních slov a 5 uvnitř; slova na `-ol` a `-or` se konci řádku vyhýbají u všech rukou (45 proti 105 a 31 proti 62). Jestli se tam znak mění (`m` místo `r` nebo `l`), nebo tam stojí jiná slova, z počtů poznat nejde (A30, A33). Slova na `-ly` a `-ry` stojí všude, kde psaní končí, slova na `-m` hlavně u okraje (A32) |
| | **řádek nic nenastavuje** | první znak řádku o dalších slovech řádku −0,007 až 0,017 bitu; stroj s klíčem řádku dá 0,09 až 0,16 |
| po odstavci | ozdobné `p` nebo `t` a `p`/`f` v prvním řádku | první slovo začíná `p` ve 40 až 57 %; o odstavci neříká nic (E5). Vysoký znak jde sejmout u 45,5 % prvních slov odstavce a zbyde běžné slovo: `p` 182krát, `t` 94, `k` 34, `f` 14 (A21) |
| po stránce a [archu](EXPERIMENTY.md#je-jednotkou-arch-pergamenu) | mění se obliba koncovek a slov | arch → zadní kus 0,12 až 0,13 bitu; index koincidence koncovek po arších +12 až +16 %, slov +27 až +36 % (H5, H17) |
| | **je to obliba, ne klíč** | pořadí oblíbenosti koncovek mezi archy drží (0,68 až 0,75; pootočený kotouč 0,07); mezi stránkami z obou konců osy počasí se nepřejmenuje žádná koncovka ani jádro (H17) |
| [mezi rukama](PISARI.md) | společná pravidla, osobní síla | šev: ruka 1 skoro nic, ruka 2 nejsilnější; `-am` na konci řádku 6 / 11,5 / 20 % (H11) |
| [mezi A a B](RUKOPIS.md#dve-podoby-textu-a-a-b) | jeden slovník, jiná obliba, a pár tvarů mění roli | `ain` ruky 1 se chová jako `aiin` rukou 2 a 3 (0,78 proti 0,49), `or` jako `ol`, `cho` jako `cheo`; šest koncovek z šestnácti (H1, H17) |

Co se po rozdělení slitých slov nemění: tvar posledního slova řádku (bez `e` 79 % proti 62 % uvnitř, na `-m` 18 % proti 0,5 %; B), arch → zadní kus (0,12 / 0,15 / 0,16 bitu) a pořadí oblíbenosti zadních kusů mezi archy (0,65 až 0,74) (A19, `docs/pozorovani/odlity_korpus.md`). Párování koncovek mezi stranami obliby (H17) je po rozdělení přeměřené, viz tabulka vyloučení níž; testy prvního znaku řádku běžely jen na textu, jak je psán.

## Klíč

| kde by mohl být | výsledek |
|---|---|
| první znak řádku | ne: řádky se stejným prvním znakem se sobě nepodobají víc než jiné; text se podle něj nezostří (index koincidence do +1 %); liší se jen první řádky odstavců, a to pravidlem `p`/`f` před `e` (F20, H17) |
| [první znak řádku jako klíč, který nemění četnosti, ale vztahy](EXPERIMENTY.md#meni-prvni-znak-radku-vztahy-uvnitr-radku-kdyz-cetnosti-necha) | ne: třináct vztahů uvnitř řádku (uvnitř slova, mezi sousedy, podle místa) se podle něj neliší, −1,5 až +2,8 odchylky; zasazený posun začátků po řádku test najde s +5 až +37 (`scripts/line_key_relations.py`) |
| [nuly poznatelné podle jednoho nebo dvou rysů slova](EXPERIMENTY.md#spatna-dobova-sifra-nuly-poznatelne-od-oka-a-symbol-z-casti-slova), symbol v jádru, koncovce nebo políčku jádro × koncovka | ne v rozsahu 1 256 zkoušených čtení: žádný výběr pořadí nesoustředí; zasazené čtení hledání najde (`scripts/null_readings.py`) |
| [poslední znak slova jako klíč, kterým se čte další slovo](EXPERIMENTY.md#je-posledni-znak-slova-klic-kterym-se-cte-dalsi-slovo) | ne v podobě, která přepíná abecedy: další slovo je podle něj ostřejší o 1,5 až 4 % (zasazený klíč 24 až 34 %), tvary se nepřejmenují, třetí slovo o něm ví 0,012 bitu (klíč 0,083) a to může být průsak přes jádro prostředního slova (`scripts/seam_key.py`) |
| písmeno navíc na začátku řádku | první slovo nenastavuje; je to předpona vybraná podle slova. Sedí s tím, že po sejmutí znaku zbyde u 24,1 % prvních slov řádku běžné slovo (A21). Stejně začíná i první slovo za kresbou uprostřed řádku (A35), takže to není značka levého okraje ani sloupce na okraji; patří každému začátku psaní |
| stránka, arch | ne: obliba, ne přejmenování; zasazené pootočení osmi koncovek o krok test najde s odchylkou přes +180 (H17) |
| kolo krokované po slově | ne: žádná perioda 2 až 40; kolo, které řídí aspoň polovinu slov, by test našel vždy, i dvě kola naráz (`docs/pozorovani/periody_kol.md`). Po rozdělení taky nic: nejvyšší skóre 4,1 při prahu 5 (`data/recheck/wheel_periods_*.txt`) |
| kolo krokované po řádku | ne, pokud řídí první slovo každého řádku |
| kolo krokované po archu | test nerozhodne (28, 11 a 8 archů) |
| [klíč posouvaný po slovech](EXPERIMENTY.md#klic-ktery-se-posouva-s-kazdym-slovem), běžící klíč | ne: žádná perioda, žádný restart na odstavci nebo stránce (F20). Po rozdělení žádná perioda 2 až 40: nejvýš 1,10, texty s klíčem 1,39 až 1,70 (`data/recheck/period_key_*.txt`) |
| [otočná mřížka pevné velikosti](EXPERIMENTY.md#otocna-mrizka-a-test-periody-g1-az-g4) | vyloučená jen slabě. Na textu, jak je psán, test najde mřížku 3 × 3 až 6 × 6 v 95 až 100 % případů a v rukopisu nic, ale jen když se při opisu nezměnil počet slov: při jednom ztraceném slově v každém druhém čtverci ji najde v 0 případech z 10, a rukopis má slitých 18 až 24 % slov ([třetí recenze](docs/pozorovani/recenze_2026-10-06.md)). Signál po rozdělení (u rukou 2 a 3 na blocích od druhého slova řádku 9 až 17 odchylek, nejlepší velikost 8 až 9) je místo slova v řádku: proti nule, která ho drží, zbyde −1,2 až +1,0 (E23) |
| mřížka měněná po arších | otevřené. Test v podobě, v jaké běžel, ji vidět nemohl (skládal přes celý text jednou velikostí a velikosti 9 a 25 nezkoušel). Skládaný od začátku archu ji u stroje S1 vidí (10,5 až 33 při 4 800 slovech na velikost, zamíchaný text nejvýš 2,6); při jednom ztraceném slově na arch 5,6 až 18, při třech nic. Na rukopisu takhle neběžel ([recenze](docs/pozorovani/recenze_2026-10-06.md)) |
| [šev jako klíč](EXPERIMENTY.md#je-sev-klic-t3) | ne (test T3) |
| sloupec na f49v, kruh na f57v, sloupce na f66r | společná zásoba značek, ale o svých řádcích značka neříká nic; šifry nad řadou sedmnácti padají; f57v není tabulka čtená po paprsku (`docs/pozorovani/rada_znacek.md`) |
| kruh posouvaný podle obsahu | nepotvrzen: stejný krok dají obliby dvojic bez kruhu (T6) |

Po rozdělení slitých slov se přeměřily tři testy periody (klíč po slovech, kola, mřížka), protože řez mění, kolikáté slovo které je, a párování koncovek mezi stranami obliby (H17; tabulka vyloučení níž). Ostatní řádky tabulky platí pro text, jak je psán.

![kruh f57v: čtyři prstence značek a slov kolem postav](images/cisla/f57v_kruhy.jpg)

![sloupec znaků a číslice 1 až 5 u okraje f49v](images/cisla/f49v_sloupec_nahore.jpg)

![sloupec znaků vedle řádků na f66r](images/cisla/f66r_sloupec.jpg)

## Pořadí

| vlastnost | změřeno | co z toho plyne |
|---|---|---|
| [předchozí slovo nenapovídá další](EXPERIMENTY.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) | 0,005 bitu (B), 0,003 (A); 503 textů nejméně 0,020, typicky 0,25 (F1) | pořadí vstupu ve výstupu není, nebo je schované; platí pro text, jak je psán, a po rozdělení pro plná slova (řádek o rozdělení níž) |
| platí i s mírou, která sloučí volné tvary | 0,001 až 0,002; skutečný text v písmu se dvěma tvary na znak nejméně 0,05 u 35 z 35 jazyků | nula není slepota míry |
| [po rozdělení slitých slov nula v B není](docs/pozorovani/odlity_korpus.md) | B 0,033 (ruce 2 a 3: 0,021 a 0,022), A 0,007; volný řez B 0,045. Bez odříznutých kusů 0,006, bez všech slov typu kusu 0,000 až 0,001 (A19) | nulová návaznost v B stála na tom, že kus a jeho slovo jsou psané jako jedno. Vazba je mezi kusem (`l`, `ol`, `r`) a slovem za ním; mezi plnými slovy pořadí dál není. Texty mají nejméně 0,020, typicky 0,25 |
| žádný směr v pořadí | 0,14 až 0,18; texty nejméně 0,37 (F14) | |
| [žádné opakované řady](EXPERIMENTY.md#opakovane-rady-tri-az-sesti-slov) | čtveřice slov 0 až 1 z tisíce u rukou 1 a 3; texty typicky 87. Ruka 2 má 29, ale z šesti nejčastějších slov (F18, P41). Po rozdělení se dvojice sousedů opakují 1,13krát častěji než v zamíchaném textu místo 1,24krát (slova 40 textů nejméně 1,35krát) a trojice v B 2,9 / 3,2krát místo 4,6krát (C10, `docs/pozorovani/odlity_korpus.md`) | pevný zápis v pořadí řeči by řady zachoval; část opakovaných řad byla věc slití |
| přeskládání | vedle, pod sebou, šikmo, do 300 slov: nic (E7, E8, E15) | |
| pořadí nad šev existuje, ale je malé | [hledání tříd](EXPERIMENTY.md#hledani-skrytych-trid-slov) nad nulou se zachovaným švem +4,0 / +4,2 / +5,0 odchylky; zisk nad šev 0,021 / 0,042 / 0,023 bitu (texty nejméně 0,031) | z větší části je to šev za prvním znakem (D18), ozvěna a slova psaná s mezerou (`or ain`) |
| i nad šev a vysoký znak něco zbývá | políčko jádro × koncovka o dalším políčku 0,024 / 0,028 / 0,040 bitu nad nulu, přes různé symboly | barva místa: sousedé mají častěji stejnou koncovku (`-edy` po `-edy` 376krát proti 309) a vyhýbají se sesterské (`-eey` → `-eedy` 19 proti 33); žádný výběr slov to nesoustředí. Po rozdělení shoda koncovek sousedů v B mizí: 0,99 / 0,95krát proti náhodě místo 1,04krát (`docs/system/tabulky.md`); políčka se nepřeměřovala |
| vzácné slovo se nevrací | vlastní opakované slovo na 90 slov 0,01 až 0,07 (herbář 0,60, [návod pro písaře](docs/gramatika/navod_pisare.md) 0,31 až 0,37); slova vázaná na odstavec 1,08 až 1,15krát nad rozdání (texty medián 1,5) (P43, P14, P39). Po rozdělení 0,04 / 0,02 / 0,02 a 1,05 až 1,10krát (A19) | zdroj nemá paměť ani u vzácných slov; žádné téma stránky. Drží |
| [častá slova se shlukují](EXPERIMENTY.md#shlukuji-se-casta-slova) | 1,46 až 1,72; šifra s pevným klíčem 0,9 až 1,0 (H3). Po rozdělení 1,34 / 1,33 (B; `docs/system/tabulky.md`) | shlukují se rodiny tvarů se stejnou koncovkou, ne jednotlivá slova (H4) |

## Popisky

> !! **Silné podezření na klíč podle stránky.** Stejné slovo stojí jako popisek na různých stránkách u úplně jiných věcí: `otedy` u postavy v zodiaku, u postavy v lázni i u trubky s vodou; `okol` u postavy, u kusu rostliny i v diagramu; `otol` u hvězdy, u trubky i u kusu rostliny. Ze 121 slov, která jsou popiskem víckrát, je to tak u 75; u slov s třemi a více výskyty u 39 ze 45 ([prohlédnuto očima](docs/pozorovani/popisky_opakovane.md), I28). Buď jsou ta slova tak obecná, že nic nepojmenují, nebo šifra dává různým věcem stejný zápis podle toho, na které stránce se píše: „jablko“ je na jedné stránce `otoldy` a na jiné `dar`, a `otoldy` jinde znamená něco jiného. Popisky navíc nosí oblibu koncovek své stránky, což k tomu druhému čtení sedí. Je to námět RemoteFox ze 4. 10. Hledání pravidla mezi stránkami (5. 10.) ho nenašlo a silnou podobu klíče vyloučilo (I29); co zbývá otevřené, je pod tabulkou.

| vlastnost | změřeno |
|---|---|
| [popisek](docs/popisky/PREHLED.md) je slovo bez souseda | začátek `ok-`/`ot-` (92 %), konec jako poslední slovo řádku (D9, D16) |
| [první písmeno popisku nic nenastavuje](docs/hypotezy_agenti/mechanismus.md#nastavuje-prvni-pismeno-popisku-neco-zmereno) | o druhu věci +0,005 bitu |
| totéž slovo u různých věcí | 55 z 85 slov, která jsou popiskem víckrát (podle druhu věci); při prohlídce všech výskytů očima 75 ze 121 (I28) |
| nejsou to čísla, názvy ani jména | [zodiak není řada](EXPERIMENTY.md#jsou-popisky-zodiaku-ciselna-rada-stupne-dny); dosazování názvů v jedenácti jazycích přečte 4 až 7 popisků z 380 (I18, I20) |
| nosí módu své stránky | [popisky jedné kresby nejsou řada jednoho jádra](EXPERIMENTY.md#jsou-popisky-jedne-kresby-sourozenci-vic-nez-da-mala-zasoba-t7) (T7) |

**Tři čtení a co mezi nimi rozhodne.**

- **Obecná slova.** Popisek říká něco jako „horký“, „první“ nebo „část“, ne jméno věci. Mluví pro to, že časté popisky jsou zároveň častá slova textu (`otedy` na 130 řádcích, `dar` na 267). Mluví proti tomu, že 47 % popisků se v textu nevyskytuje vůbec (I2).
- **Klíč podle stránky.** Stejná věc má na každé stránce jiný zápis a stejný zápis znamená na každé stránce něco jiného. Předpověď: tatáž věc nakreslená na dvou stránkách má různé popisky a mezi stránkami existuje pravidlo, které jeden převede na druhý.
- **Žádný obsah.** Popisek je jen slovo v oblibě své stránky. Pak žádné pravidlo mezi stránkami není.

Co ukázal průchod očima (4. 10., I28): stejné slovo stojí i na jedné stránce u dvou různě vypadajících věcí (`oky` u dvou kořenů na f99r, `okeody` na f102v1, `daldy` a `dal` u dvou žen na f75v). Uvnitř jedné stránky je klíč jeden, takže čtení „jméno věci pod klíčem stránky“ tohle nevysvětlí; obecná slova ano. Jinak oči mezi čteními nerozhodnou.

Co ukázalo hledání pravidla (5. 10., [zápis](EXPERIMENTY.md#jsou-popisky-jmena-veci-zapsana-klicem-podle-stranky), I29): pravidlo mezi stránkami se nenašlo. Klíč podle stránky, který by měnil koncovku nad společným seznamem věcí, by test v zodiaku viděl s odchylkou +49 až +61; rukopis má +0,9. Jedna záměna začátku, koncovky nebo vysokého znaku mezi dvěma stránkami nevysvětlí nic; zasazená kontrola je ale jen pro koncovky v zodiaku, jinde je to slabý výsledek. Stránky sdílejí celá slova a popisek se opakuje hlavně uvnitř své stránky (35krát proti 18 při rozdání). Sdílené popisky jsou běžná slova textu, což ale mezi čteními nerozhoduje ([recenze](docs/pozorovani/recenze_2026-10-05_a.md)). Otevřené zůstává jen to, co test nevidí: klíč nad celým slovem a jiný seznam věcí na každé stránce.

Co už víme a co druhé čtení brzdí: obliba koncovek archu se nechová jako klíč, který přehazuje významy (H17), a klíč „znak řádku × stránka“ v textu není (A24). Popisky samy se takhle zkoušely až 5. 10. (odstavec výš): dvojice „stejný popisek, různé věci, různé stránky“ a dvojice „stejná věc, různé stránky“ (40 párů rostlin z herbáře a farmacie) žádné převodní pravidlo neukázaly. Zbývá jen to, co test nevidí.

Popisky se po rozdělení slitých slov nepřeměřovaly: sada měr v `docs/system/tabulky.md` bere jen text odstavců. Čísla v tabulce platí pro popisky, jak jsou psané.

## Provedení

- **[Pět písařů, stejná pravidla](PISARI.md).** Z 52 archů píše 50 jedna ruka (H12).
- **Plynule a skoro bez oprav.** Přepis značí asi dvacet možných oprav na 38 tisíc slov; na skenech je jistý zásah na třech místech a žádný nemění běžné slovo na jiné běžné. Chybí opravy typické pro opisování (přeškrtnutí, slovo dopsané nad řádek) (P35).
- **[Tvar slova se řídí řádkem písma](docs/clanky/NAMETY.md#5-radek-pisma-ridi-tvar-slova),** a řádky se lámou podle kresby. Text tedy vznikal při psaní na stránku, ne předem.
- **[Styl jde za rukou](docs/clanky/NAMETY.md#7-styl-jde-za-rukou-ne-za-jazykem),** ne za předlohou: síla švu, `-am`, počet čárek (H11).

Tři požadavky z praxe ručního šifrování (RemoteFox, 4. 10.). Nejsou to měření, ale každý návrh šifry by je měl splnit:

- **Čte se bez otevřeného mezikroku.** Pomalé čtení se u vážné věci snese. Dešifrování na papír ne: otevřený text by zůstal ležet a tajení by ztratilo smysl. Šifra tedy musí jít číst slovo po slovu z hlavy nebo s pomůckou, která čtení zrychlí (kotouč, tabulka). Výhrada: vosková tabulka se dá smazat. Obrázky jsou otevřené, takže se neskrývá, o čem kniha je, jen co přesně říká.
- **Pravidla musí padat z postupu sama.** Jemné pravidelnosti textu (šev, řádek, obliba archu) nikdo v patnáctém století neviděl a nemohl zkontrolovat, a nebyl důvod je držet: od hodu kostkou by je nikdo nerozeznal. Přesto drží u všech rukou. Postup, kde by je písař musel hlídat hlavou, tedy nepřichází v úvahu; pravidelnosti musí být vedlejší účinek toho, jak text vzniká. To platí pro šifru i pro postup bez obsahu a vyřazuje náš návod pro písaře jako doslovný popis toho, co písař dělal.
- **Chyba nezničí víc než slovo.** Opravy v textu skoro nejsou, zkomolené slovo tedy zůstalo stát a čtenář musel umět pokračovat. V rukopisu tomu odpovídají dvě změřené věci: vazba mezi slovy končí na konci řádku (E1), a jediný prokázaný stav se čte z konce právě napsaného slova, které čtenář vidí na stránce. První znak řádku k tomu potřeba není a sám nic nenastavuje (H17). Znaky přidané navíc před první slovo řádku netvoří řadu ani nenesou stav (A23); jako značka „tady začíná řádek, začni od klidu“ obstojí, jako značka „nastav se na tuhle polohu“ ne. Od 5. 10. víme, že stejně začíná i první slovo za kresbou uprostřed řádku (A35): byla by to tedy značka každého nového začátku psaní, ne řádku stránky.

## Co je jako šifra vyloučené

Tabulka vznikla proti textu, jak je psán. Třetí sloupec říká, co s každým vyloučením udělalo rozdělení slitých slov: slovník klesl na polovinu až třetinu, slovo se zkrátilo ze 4,5 na 3,6 znaku a čtyři nejčastější jádra pokrývají 70 % slov místo 54 %.

| třída | na čem padá (text, jak je psán) | po rozdělení slitých slov (4. 10.) |
|---|---|---|
| záměna jeden znak za jedno písmeno | [lamač rozlomí každý ze 463 textů](EXPERIMENTY.md#lamac-prisne-zameny-proti-463-textum), rukopis pod žádným; znaky mají pevná místa (A1, A2) | drží; míra je na znacích (bity na znak 1,89 → 1,79 až 1,84) |
| slovo za slovo: [kódová kniha, zkratky podle pravidla](HYPOTEZY.md#kodova-kniha-zamena-celych-slov-pevne-zkratky), index do slovníku | pořadí slov a opakované řady by zůstaly (F1, F18) | drží; návaznost celých slov bez odříznutých kusů je 0,006 a dvojice sousedů se opakují jen 1,13 až 1,15krát častěji než v zamíchaném textu (slova 40 textů nejméně 1,35krát) |
| slabika na slovo | slovník slabik je malý; [dosazování](EXPERIMENTY.md#dosazovani-slabik-slovo-gulas-slovo) nedá nic nad zamíchaný text (C2) | důvod se změnil. Slovník už je velký jako u slabik (834 až 995 různých v 10 000; slabiky 545 až 1 362). Drží jistě jen na pořadí (opakované dvojice 1,13 až 1,15krát; slabiky nejméně 1,57krát). Růst slovníku (1,58 až 1,72krát z 10 000 na 20 000; slabiky nejvýš 1,47krát) jako důvod po druhé recenzi neobstál: proud slabik s 3 až 10 % slitých sousedů roste 1,41 až 1,60krát ([C10](EXPERIMENTY.md#je-slovo-slabika-kdyz-se-slita-slova-rozdeli)) |
| [výplň, rozvláčná záměna](HYPOTEZY.md#vypln-a-rozvlacna-zamena) | skoro prázdných znaků je 8 %, muselo by jich být 40 % (A10) | drží; řez přidává jen mezery a znaky uvnitř slov nemění: skoro jistých znaků je 9,6 % před řezem i po něm (jazyky 0 až 3 %), bity na znak 2,12 → 2,06 až 2,08 ([přeměření](docs/pozorovani/vylouceni_po_rezu.md)) |
| [písmeno na slovo z jedné tabulky](HYPOTEZY.md#pismeno-slovo-z-tabulky-trithemius) | slovník by byl uzavřený a slova rozprostřená rovnoměrně (C3, H3) | drží; slovník roste dál (C10) a častá slova se shlukují 1,33 až 1,35krát (šifra s pevnou tabulkou 0,9 až 1,0). Růst slovníku je po druhé recenzi slabší důvod (vysvětlí ho i zbylá slití); shlukování na něm nestojí |
| přeskládání písmen, slov, sloupců | E7, E8, E15 | drží; slova navazují vedle sebe víc než dřív (372 až 435 tisícin bitu, pod sebou 39 až 40; latina po sloupcích 8 a 166), slovo nad → slovo pod nejvýš 0,008 bitu (texty po sloupcích nejméně 0,068). Polovinu nárůstu u sousedů dělá řez sám ([přeměření](docs/pozorovani/vylouceni_po_rezu.md)) |
| klíč posouvaný po slovech nebo řádcích | F20, periody kol | drží pro klíč po slovech: po řezu žádná perioda 2 až 40 nevyskočila (nejvýš 1,10; texty bez klíče 1,05 až 1,09, s klíčem 1,39 až 1,70; `data/recheck/period_key_*.txt`). Kola krokovaná po slově, řádku a archu taky nic: nejvyšší skóre 4,1 při prahu 5 (`data/recheck/wheel_periods_*.txt`). Síla testu: kolo po slově vidí, když řídí aspoň polovinu slov, kolo po řádku, když řídí první slovo každého řádku, kolo po archu nerozhodne |
| [šifra v pořadí řeči nad třemi částmi slova](EXPERIMENTY.md#muze-rukopis-vyrobit-usporna-sifra-na-trech-castech-slova) | nechá návaznost 0,07 až 0,94 bitu | drží; rukopis má po řezu návaznost 0,031 až 0,045 proti nejméně 0,07 u šifer, ten nárůst ale dělají jen odříznuté kusy. V [měření strojů proti tabulkám](docs/system/vysledky_stroju.md) mají tyhle šifry (M6 A, B, C) v rozsahu rukopisu 9 až 16 měr z 36; jiná část rukopisu má 21 až 28, vzorek téhož textu 36 |
| stav měněný po každém slově | pořadí schová, ale nechá stopu (koncovka → další jádro 0,2 bitu proti 0,03 až 0,08) nebo srovná jádra naplocho (9 až 34 % proti 45 až 53 %) | pásma se posunula; koncovka → další jádro 0,112 až 0,116 (šifry 0,2), čtyři jádra 70 až 73 % (šifry 9 až 34 %). Na jádrech padá víc než dřív. Čísla stopy v rukopisu jsou podhodnocená, protože nula téhle míry nedrží okraje řádku: text, jak je psán, má s nulou, která je drží, 0,054 (A) a 0,112 (B) místo 0,030 a 0,082, zatím jen z [třetí recenze](docs/pozorovani/recenze_2026-10-06.md) |
| [kotouče se sedmnácti kusy](EXPERIMENTY.md#vyrobi-rukopis-dva-kotouce-po-sedmnacti-a-pocitadlo-e-m7-treti-davka) | umí nejvýš 867 slov; rukopis 3 290 | drží; rukopis má 1 317 až 1 708 různých slov na 20 000, kotouče umí 867, takže slovník sám je slabší důvod. V [měření strojů proti tabulkám](docs/system/vysledky_stroju.md) mají kotouče (M7) v rozsahu rukopisu 6 až 10 měr z 36; jiná část rukopisu má 21 až 28, vzorek téhož textu 36 |
| otočná mřížka pevné velikosti | test periody | signál vázaný na řádek, který se po řezu objevil (9 až 17 odchylek), je místo slova v řádku: proti nule, která drží místo slova a to, jestli je poslední, zbyde −1,2 až +1,0 ([zápis](EXPERIMENTY.md#je-signal-testu-mrizky-po-rezu-neco-vic-nez-misto-slova-v-radku), E23). Vyloučení tím nezesílilo: proti téhle nule test vidí jen mřížku přes všechny bloky (+2,6 až +5,4). A na textu, jak je psán, platí síla testu jen tehdy, když se při opisu nezměnil počet slov (řádek v tabulce klíčů výš). Mřížka pevné velikosti je vyloučená jen slabě |
| [hesla ve zkratce](HYPOTEZY.md#hesla-ve-zkratce) | v jádrech zůstane pořadí hesel (medián 0,047 bitu); píše slova, která v rukopisu nejsou | drží slabě jako dřív, ale jen mezi plnými slovy: bez odříznutých kusů má rukopis 0,000 až 0,003 a šifra medián 0,040, nejméně 0,005. Na celém rozděleném textu test nemá sílu: i šifra se zamíchanými slovy dá po řezu medián 0,065, takže míra tam neměří pořadí hesel ([přeměření](docs/pozorovani/vylouceni_po_rezu.md)) |
| klíč po stránkách nebo arších, který mění význam koncovek nebo jader | H17 | drží pro klíč, který přejmenuje sadu koncovek nebo jader: zasazené pootočení osmi koncovek dá zisk 3,4 až 5,2, rukopis po řezu nejvýš 0,104. „Přesunuto 0“ už ale neplatí: po řezu si mezi stranami obliby vymění místa dvě až pět podobných koncovek (`al`, `am`, `ar`, `ol`, `or`, `aiin`), u volného řezu jistě nad náhodou jen u ruky 2 (u ruky 3 to proti půlkám z celých stránek vychází kolem +3,4). Ověřeno 5. 10.: je to obliba slov, ne malý klíč. Koncovka si po řezu drží svou společnost (místo v řádku, sousední znaky) stejně jako v textu, kde je zasazená jen obliba; klíč `al` ↔ `am` zasazený na jediné stránce z dvanácti by test viděl. Starý zisk párování dá obliba kusů sama ([přeměření](docs/pozorovani/vylouceni_po_rezu.md), [ověření](docs/pozorovani/koncovky_strany_obliby.md)). Délka řádku to nedělá. Test nevidí klíč pod jednu stránku z dvanácti u ruky 3, pod desetinu stránek u ruky 2, pod třetinu u ruky 1 a dvojici `aiin`/`ain`; nezávislou recenzí ověření neprošlo. Dvojice klíčů „znak na začátku řádku × stránka“ v textu není ([A24](EXPERIMENTY.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky)) |

Ze 74 strojů v [přehledu](docs/hypotezy_agenti/mechanismus.md#souhrnna-tabulka-vsech-stroju-proti-rukopisu-jak-je-psan) nevyrobí celý rukopis žádný. Počítá se tak: souhrnná tabulka má 74 řádků, z toho P4 je totéž co M7 A a sedm strojů (M2 až M5, F1 až F3) se na souhrnné míry neměřilo. Jednou cestou měření prošlo zbylých 66 a k nim dvě podoby šifry Naibbe (dohromady 68 strojů a šifer), návod pro písaře a čtyři kontroly.

## Co šifra ještě být může

- **Proti čtyřem podobám textu je typický stroj daleko, nejlepší šifry jsou tak blízko jako jazyk A a návod pro písaře jako jiná část rukopisu.** Od 4. 10. se stroje zkoušejí jednou cestou ([Jak měříme](SYSTEM.md)): text stroje projde stejnými vrstvami jako rukopis a 36 měr se porovná s tabulkou každé ze čtyř podob textu, s rozsahy vzatými z půlek rukopisu. Doběhlo 822 běhů: 68 strojů a šifer, návod pro písaře a čtyři kontroly (dřív psáno „pět kontrol“; pátý je návod), 5. 10. podruhé po opravě chyby (text stroje se dřív na rozdíl od rukopisu neslučoval ve volných variantách znaků; [výsledky strojů](docs/system/vysledky_stroju.md)). Čísla níž jsou měry v rozsahu z 36, v pořadí jak je psán / očištěný / opatrně / volně rozdělený. Škála má tři reference. Vzorek téhož textu (každá druhá stránka jazyka B) má proti rozsahům z tabulky 36 / 36 / 36 / 36, proti rozsahu jen z ostatních stránek 30 až 35. Jiná část rukopisu má 21 až 28: druhá půlka jazyka B proti rozsahu z první 23 / 25 / 26 / 25, první proti rozsahu z druhé 26 / 28 / 21 / 21; půlky jdou za sebou a liší se rukou a oddílem. Jazyk A proti rozsahu B má 24 / 23 / 18 / 17. Všech 68 strojů má nejméně 3, medián 10 / 10 / 10 / 11 a nejvíc 20 / 19 / 17 / 17; typický stroj má tedy míň než polovinu toho, co jiná část rukopisu. Nejlepší šifry nad skutečným textem mají 16 až 20, tedy tolik co jazyk A proti B: Naibbe 19 / 18 / 16 / 17, Naibbe s opisem 20 / 18 / 17 / 16, S5a 17 / 19 / 14 / 15. List se seznamem slov S1 má 15 / 15 / 15 / 14 a týž list nad zamíchanými slovy vstupu 13 / 17 / 15 / 13 (S5a 17 / 19 / 14 / 15 a 14 / 18 / 14 / 15): blízkost listů dělají tabulky odečtené z rukopisu, ne text ([třetí recenze](docs/pozorovani/recenze_2026-10-06.md)). Návod pro písaře má 25 / 25 / 29 / 30: je tak blízko jako jiná část rukopisu a o 6 až 11 měr pod vzorkem téhož textu; doklad pro postup bez obsahu to ale není, protože je to model naučený na rukopisu. Kontrola se zamíchanými písmeny má 9 / 11 / 16 / 17, proti rozdělenému textu tedy stejně jako nejlepší šifry. Skoro všechny stroje padají na švu ve všech jeho podobách a na slovech psaných jednou. Výhrady: počet měr je hrubé číslo (míry nejsou nezávislé a rozsahy z půlek jsou u některých měr úzké), víc říká, které míry padají, a návod běžel jen na třech semínkách. Jedna z 36 měr, „koncovka → další jádro“, má nulu, která nedrží okraje řádku; rozsah B je u ní úzký (0,070 až 0,087) a přepočet je dlužný. Všechno níž v tomhle oddílu kromě bodu o šifře z 5. 10. je dřívější srovnání.
- **Dřívější srovnání proti [rukopisu s rozdělenými slitými slovy](docs/pozorovani/odlity_korpus.md)** (66 strojů, noc na 4. 10., čtyři ručně zvolená pásma): nesedělo nic. List se seznamem slov (S1, S4, S5a, S8) měl po řezu čtyři jádra 45 až 48 % proti 55 % (A) a 69 % (B) a slov psaných jednou 33 až 50 % proti 63 %; slovník mu seděl líp než dřív. Do čtyř pásem se mediánem vešla mřížka nad slabikami (po textech G1 u 8 ze 13, G4 u 7 ze 13), Naibbe a návod pro písaře, každý s jinou dírou. Pásma byla hrubá: pásmo návaznosti nevyřadilo skoro nic a o pořadí rozhodovala čtyři jádra, u S1 o dva body.
- **Body níž popisují stroje proti rukopisu, jak je psán** (slovník 3 290, slov psaných jednou 65 %). Proti rozdělenému textu je cílem slovník 1 300 až 1 900 a slov psaných jednou 53 až 63 %, a tím se mění, na čem který stroj padá; u každého bodu je to dopsané podle dřívějšího srovnání.
- **Šifra, která se srovnává podle posledního znaku napsaného slova** (5. 10., [zápis](EXPERIMENTY.md#padaji-pravidelnosti-rukopisu-samy-z-sifry-ktera-se-srovnava-podle-posledniho-znaku)). Splňuje všechny tři požadavky z Provedení: čte se zpět slovo po slovu, chyba stojí jedno slovo a šev i jeho konec na konci řádku z ní padají samy (šev 0,34 až 0,36 bitu proti 0,02 bez stavu). Nesedí ale: má 16 až 23 měr z 36 (jiná část rukopisu 21 až 28, vzorek téhož textu 36), pořadí řeči v ní zůstává (návaznost 1,19 bitu, s psaním řádku na přeskáčku 0,036 proti 0,005) a slov psaných jednou má nejvýš 52 %. Ukázala, že šev vznikne jen tehdy, když stav mění začátek slova, ne celé slovo. Druhé kolo ([zápis](EXPERIMENTY.md#da-stroj-se-samosrovnanim-zacatek-radku-oblibu-archu-a-slova-psana-jednou-jako-vedlejsi-ucinek-druhe-kolo)): oblibu koncovek po arších dá jiný list seznamu na každý arch (176 milibitů proti 169), ale za cenu četností (čtyři jádra 25 % místo 54 %); slova psaná jednou a okraje řádku z postupu nepadají.
- **[List se seznamem slov a přeházení celých slov](docs/hypotezy_agenti/mechanismus.md#stroje-s1-az-s3)** (stroj S1). Pořadí řeči schová mřížkou (bez ní má návaznost 0,13 až 0,14). Četnosti jader, vazbu kusů, délku slova, okraje řádku a popisky má z tabulek a pravidel odečtených z rukopisu: s náhodně otevřenými políčky dělají čtyři jádra 20 % slov místo 41 %. Šev nesplní, i když má tabulku švu opsanou z rukopisu: 0,105 bitu proti 0,24 až 0,26 u rukou 2 a 3. Délka slova je do stroje vložená, ne vysvětlená: políčka jsou slova rukopisu bez začátku. Chybí mu slova psaná jednou (34 % proti 65 %) a obliba archu (třetina); polovinu jeho slovníku dělá losovaný začátek slova (2 108 různých slov, bez začátku 1 046; rukopis 3 290 a 2 363). Nad zamíchanými slovy vstupu vyjde stejně ([recenze](docs/pozorovani/recenze_2026-10-06.md)). Že „splní všechny čtyři míry na 50 textech“, platilo pro medián; po textech je to 14 z 50. Na slovech vázaných na odstavec leží rukopis pod 43 z 50 textů zapsaných S1. Proti rozdělenému textu padal S1 jinde: slovník mu seděl (1 565 slov proti 1 894), ale čtyři jádra měl 48 % proti 69 % a slov psaných jednou dál 33 % proti 63 %.
- **List s velkým seznamem a přívěskem (S5a)** je nejlepší zlepšení S1: 3 064 slov, 42 % jednou, délka slova sedí. Stroje S4 až S8 ale ukázaly mez: slova psaná jednou spraví jen glosář, kde má každé slovo vstupu vlastní tvar (S8, 64 %), a ten vrátí téma stránky, které rukopis nemá. Šifra, která píše slovo za slovo, tedy nemůže mít obojí; vzácné tvary rukopisu musí pocházet odjinud než ze vzácných slov vstupu. Odkud, se právě prověřuje: po volném rozdělení slitých slov zbývá v textu odstavců asi 1 215 slov psaných jednou a rychlý počet říká, že 1 110 z nich jde zapsat jako řetízek dvou až čtyř běžných slov. Je to rychlý počet, ne hotový výsledek ([co se právě dělá](ZMENY.md#prave-se-dela)). Dokud není, platí podíl slov psaných jednou jako důvod proti konečné zásobě slov (kotouče, seznamy) jen s výhradou. Proti rozdělenému textu velký seznam potřeba není: slovník S4 (2 238) a S8 (2 850) vyšel nad 1 894 rukopisu. Všechny čtyři listy padaly na čtyřech jádrech (45 až 48 %) a díra ve slovech psaných jednou se nezavřela (S5a 42 %, S8 50 % proti 63 %), protože rukopis svůj podíl po opatrném řezu drží.
- **[Písmeno nebo jiná malá jednotka na slovo](docs/pozorovani/poradi_slov.md#3b-primy-utok-na-sifru-pismeno-na-slovo), s volnou výplní.** Vyloučené jen s jednou pevnou tabulkou. Hledání tříd ji od rukopisu neodliší: nemá na to sílu. Proti mluví kapacita a útok s přechody evropských jazyků (+0,01 proti +0,28 u simulace).
- **Symbol čtený ze společné funkce jádra a koncovky** (políčko tabulky po úhlopříčce). Změřeno 3. 10.: ani přes všechna slova, ani po výběru podle jednoho nebo dvou rysů proud políček pořadí nemá, jen barvu místa. Zbývá symbol ze tří rysů a výběr podle slova před.
- **[Písmo se třemi a více tvary na písmeno](HYPOTEZY.md#jazyk-psany-pismem-s-vice-tvary-na-pismeno), varianty celých slov.** Pro jeden volný druhý tvar na znak vyloučeno, dál ne.
- **[Rozvláčná šifra typu Naibbe a dva kralykovy návrhy](HYPOTEZY.md#rozvlacna-sifra-naibbe-a-dva-kralykovy-navrhy)** (3. 10., změřeno; výsledky níž v oddílu „Návrhy zvenku“ a v `docs/hypotezy_agenti/kralyk.md`). Naibbe s Greshkovými tabulkami trefí pořadí, četnosti jader a velikost slovníku, ale nemá šev a má málo slov psaných jednou; opis od sousedů nespraví ani jedno a rukopis přečtený jejími tabulkami sled písmen nenese. Řídká šifra s přeskokem poznatelným od oka v rukopisu není, vata psaná opisem taky ne. Otevřené zůstává: šifra typu Naibbe s jinými tabulkami a řídká šifra s přeskokem podle celého slova. Proti rozdělenému textu byla Naibbe blíž než cokoli z rodiny šifer (čtyři jádra 61 %, 2 007 slov) a dostala šev 0,12, protože odříznutý kus stojí před svým slovem; rukopis má 0,35. Slov psaných jednou měla 43 % proti 63 % a oblibu archu žádnou.
- **[Postup bez obsahu](HYPOTEZY.md#postup-bez-citelneho-obsahu).** Popisuje text nejlíp. [Návod pro písaře](docs/gramatika/navod_pisare.md) ale padá na lokalitě slov (nová slova znovu používá, rukopis ne) a [osm z devíti čtenářů ho od rukopisu rozezná](EXPERIMENTY.md#slepe-srovnani-rukopis-navod). Proti rozdělenému textu padal na tomtéž: vlastní opakované slovo 0,18 na dokument proti 0,01 a slov psaných jednou 52 % proti 63 %.

## Návrhy zvenku, které se zkoušely

Kralyk poslal 3. 10. dva návrhy pokusů; doslova jsou v `docs/hypotezy_agenti/kralyk_naibbe_c.md` a `docs/hypotezy_agenti/kralyk_pevny_odstup.md`, rozbor proti našim měřením a šest testů, které by rozhodly, v `docs/hypotezy_agenti/kralyk.md`.

### Řídká šifra s pevným odstupem

Platné slovo je slovo zprávy, za ním stojí 5 až 10 slov vaty a jejich počet určuje to slovo samo; čte se po odstavcích. Nulová návaznost slov z toho plyne sama a naše míry vzdálenosti takovou šifru nevidí, protože sčítají přes všechna slova. Test podle kralykovy specifikace hledá u každého častého slova hrot na jednom odstupu a u dvojic slov přebytek na jednom odstupu.

| co | zasazená šifra bez chyb | rukopis, všechny ruce |
|---|---|---|
| součet skóre hrotů proti slovům zamíchaným v řádku | −1,5 odchylky | +2,9 |
| průměr dvaceti nejvyšších dvojic | −1,3 | +0,5 |
| z dvaceti nejvyšších dvojic na pravém odstupu | 5 | |

Test zasazenou šifru nevidí, takže o rukopisu neříká nic. Nejčastější platné slovo stojí několikrát častěji jako vata a ty výskyty žádný odstup nemají; při 33 tisících slov se signál v součtu ani v jednotlivých dvojicích neukáže. Tenhle test tedy nerozhodl (`scripts/fixed_offset.py`). Rozhodly další, které sčítají přes celý text (`scripts/kralyk_tests.py`):

| test | zasazená šifra | rukopis |
|---|---|---|
| řetěz od začátku odstavce, přeskok 5 až 10 podle rysu slova poznatelného od oka | nalezen ve 14 případech ze 14, +9,9 až +22,1 odchylky | žádný ze sedmi rysů, −1,3 až +1,9 |
| pět slov za prvním slovem odstavce se mu podobá (vata psaná opisem) | +5,4 až +25,7 | −0,3 až +1,8 |
| část slova opsaná od slova na řádku výš | 15 až 16 buněk z 54 | 0 z 54 |

Řídká šifra v podobě, kterou by písař zvládl (přeskok poznatelný podle délky slova, prvního nebo posledního znaku, koncovky, začátku, počtu `e` nebo vysokého znaku), v rukopisu není, a vata psaná opisem platného slova taky ne. Otevřený zůstává přeskok podle celého slova, stálý přeskok a kombinace rysů. Vedlejší výsledek: řetěz sám naše hotové míry (vzdálenost slov, návaznost, lokalita) nevidí, takže jejich nuly o řídké šifře nic neříkaly.

### Naibbe s volbou opisovanou od sousedů

Naibbe (Greshko 2025) píše jedno nebo dvě písmena jedním slovem ze šesti tabulek, tabulku volí karta. Kralykův návrh: tabulku písař opisuje od sousedních slov. Šifra z autorových tabulek zapsala 50 textů a měřila se jako stroje.

| míra | Naibbe | s opisem (p = 0,5) | rukopis B |
|---|---|---|---|
| návaznost slov | 0,006 | 0,009 | 0,005 |
| čtyři nejčastější jádra | 47 % | 47 % | 54 % |
| různých slov na 20 000 | 3 203 | 3 223 | 3 290 |
| z nich psaných jednou | 41 % | 41 % | 65 % |
| šev | 0,005 | 0,005 | 0,245 |
| vazba předního a zadního kusu | 0,373 | 0,377 | 0,325 |
| znaků zápisu na písmeno vstupu | 3,02 | 3,04 | |
| fakta ze síta z 21 | 12 | 12 | 21 |

Naibbe je z vyzkoušených šifer nejblíž v pořadí, jádrech a velikosti slovníku naráz, a přitom jde číst zpět. Padá na švu, který nemá vůbec, a na slovech psaných jednou; opis od sousedů nespraví ani jedno. Tabulka je proti textu, jak je psán; čísla po rozdělení slitých slov jsou v [odlitém korpusu](docs/pozorovani/odlity_korpus.md). Tabulky jsou laděné na slova podoby B, takže shoda v četnostech není nezávislý doklad, a zápis je třikrát delší než vstup.

Druhý test jde opačným směrem: slova rukopisu se přečtou Greshkovými tabulkami (jedno čtení má 80 % slov B) a měří se, jestli „písmena“ sousedních slov na sebe navazují. Nenavazují: B +0,012 bitu nad nulou, která drží šev, kdežto skutečná šifra dá +0,588 a šifra s polovinou slov nahrazenou náhodnými ještě +0,065. Tabulka slova v rukopisu jde za posledním znakem slova před ním, ne za jeho tabulkou, tedy šev, ne opis. Platí jen pro Greshkovy tabulky; šifru téhož typu s jinými tabulkami test nevidí (`scripts/naibbe_tests.py`).

## Kde testy nevidí

- **Klíč nad celými slovy nebo nad začátky slov:** párování v H17 hlídá jen koncovky a jádra.
- **Slabý klíč z posledního znaku slova:** test vidí klíč, který přepíná celé abecedy; klíč, který by měnil čtení jen u malé části slov, by vypadal jako to, co rukopis má (zostření o pár procent).
- **Kolo po archu** a kolo jen na části řádků.
- **Mřížka měněná po arších:** test periody ji tak, jak běžel, vidět nemohl. Skládaný od začátku archu ji u stroje S1 vidí; na rukopisu takhle neběžel a při 8 až 28 arších na ruku by měl sílu na hraně ([třetí recenze](docs/pozorovani/recenze_2026-10-06.md)).
- **Mřížka pevné velikosti:** test ji najde v 95 až 100 % případů, jen když se při opisu nezměnil počet slov; při jednom ztraceném slově v každém druhém čtverci ani jednou z deseti. Proti nule, která drží místo slova v řádku, vidí jen mřížku přes všechny bloky (E23).
- **Míra „koncovka → další jádro“:** nula nedrží okraje řádku, takže čísla rukopisu jsou podhodnocená (A 0,030 → 0,054, B 0,082 → 0,112; zatím jen z třetí recenze, pět zamíchání). Přepočet u rukopisu i u strojů je dlužný.
- **Konec řádku:** jestli se tam znak mění, nebo tam stojí jiná slova, z počtů poznat nejde (A30). Které z `r` a `l` by `m` nahrazovalo, jde uhodnout v 58 až 60 % případů, naslepo v 56 % (A31).
- **Souvislý a přerušený text:** stránky bylin mají kresbou přerušených 34 % řádků a 85 slov na stránku, recepty 0 % a 465. Za kresbou se začíná znovu (A35), takže míry citlivé na okraje řádku se mezi oddíly liší už kvůli rozvržení stránky. Kolik to dělá z rozdílu mezi A a B, změřeno není.
- **Slova psaná jednou:** co jsou, se právě prověřuje; do té doby je podíl slov psaných jednou jako důvod proti konečné zásobě slov jen s výhradou.
- **Vnitřky strojů O, P a W a testy T1 až T7** třetí recenze neprověřila.
- **Řez slitých slov sám:** kontroly slévají podle modelu „kus + soused“ a vrátí 85 až 90 % hranic. O tom, jestli jsou `odaiin` a `choky` jedno slovo a jestli je správně řez „slovo + přívěsek“, neříkají nic (A18). Všechna čísla „po rozdělení“ platí pro tenhle řez.
- **Znak navíc na začátku řádku:** pravidlo sejme jen znak, po kterém zbyde běžné slovo; znak před vzácným slovem nechá. Číslo 24,1 % je tedy počet zásahů pravidla (s planými zásahy kolem 2 %), ne počet slov, která znak navíc mají. Řez navíc používá kusy naučené na textu se znaky navíc (`docs/pozorovani/normalizovany_korpus.md`).
- **Rozsahy z půlek:** rozsah, do kterého se musí stroj vejít, stojí na jazyce B a jediném jeho rozdělení na dvě půlky. Kde se půlky liší hodně, je rozsah široký a nevyřadí skoro nic (čtyři jádra 59 až 81 %, různých slov v 10 000 704 až 1 577 u opatrného řezu); kde se náhodou shodnou, je úzký a stroj může vypadnout o vlas. Jazyk A leží u řady měr mimo rozsah B (`docs/system/tabulky.md`).
- **Stroje proti rozdělenému textu:** v dřívějším srovnání se stroj řezal kusy rukopisu, tedy tam, kde by se řezal rukopis, ne tam, kde sám lepí; a jeho tabulky jsou odečtené z rukopisu i se slitými slovy (`docs/pozorovani/odlity_korpus.md`).
- **Slabý signál:** kolo nebo klíč, který řídí čtvrtinu slov a míň; bit na slovo při jednom vynechaném bitu na sto; akrostich.
- **[Číslovky psané slovy](EXPERIMENTY.md#daji-se-najit-cislovky-psane-slovy):** hledání je nenajde ani ve skutečných textech.
- **Kolik lokality slov dá samotná obliba archu,** změřeno není.
- **Šev za prvním znakem** nemá kontrolu na srovnávacích textech.
- **Absolutní bity:** míra návaznosti na slovech vrací 15 až 20 % skutečné vazby; platí jen srovnání stejnou mírou (N17).
