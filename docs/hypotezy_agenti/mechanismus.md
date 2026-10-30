# Mechanismus: stroje, které by mohly vyrobit text rukopisu

> !! **[Třetí recenze](../pozorovani/recenze_2026-10-06.md) z 5. 10. 2026 změnila, jak číst závěry o stroji S1 a o testu periody.** Shrnutí níž, rámeček syntézy a „Co z toho plyne“ u strojů S1 až S3 jsou podle ní opravené. Jako záznam zůstaly neopravené: tabulka „Dotestované věci“ (mřížka po arších tam není „neviditelná“, test ji vidět nemohl; popisky S1 až S3 jsou do stroje vložené, ne změřené), „Co vyšlo, krátce“ a verdikt u S1 (šev mezi výjimkami chybí: S1 má 0,105 bitu proti 0,24 až 0,26), bod 4 v „Co text říká o pomůcce“, verdikt „nejbližší celek“ v souhrnné tabulce, a všude čísla míry „koncovka → další jádro“ (nula nedrží okraje řádku; s nulou, která je drží, má rukopis v A 0,054 místo 0,030 a v B 0,112 místo 0,082, zatím jen z recenze).

Otázka RemoteFox: jaká pomůcka se stavem vyrobí text s naměřenými vlastnostmi a popisky, kde totéž slovo stojí u různých věcí a tatáž věc vychází pokaždé jinak? Tahle stránka sbírá všechny zkoušené stroje na jednom místě: co text od pomůcky vyžaduje, každý stroj s nákresem, příkladem, měřením a verdiktem, a na konci souhrnnou tabulku. Testy T1 až T7 stojí u strojů a vlastností, které testují.

Tabulky uvnitř strojů (které písmeno nebo slabika stojí na kterém políčku, která slova jsou v seznamu) jsou vymyšlené: seřazené podle četnosti v zapisovaném textu, nejčastější na nejčastější kus rukopisu. Jde o to, aby byl vidět postup a aby měření mělo co měřit; nejsou to odhady skutečných tabulek. Ve všech pomůckách se zapisuje slovo *aqua*, aby šly srovnat. Příklady počítají skripty uvedené u každé skupiny, takže nakreslená pomůcka opravdu dává nakreslená slova.

**Proti čemu se tu měří.** Čísla rukopisu na téhle stránce jsou z textu, jak je psán, tedy se slitými slovy nerozdělenými; výjimkou je [tabulka proti odlitému rukopisu](#souhrnna-tabulka-proti-odlitemu-rukopisu) u konce. Od 4. 10. 2026 má měření jednu cestu se čtyřmi podobami rukopisu a tabulkou měr pro každou z nich: [Jak měříme](../distributed/system.md). Všechny stroje touhle cestou prošly (druhý běh 5. 10.): typický stroj má v rozsahu rukopisu 10 až 11 měr z 36, nejlepší šifry nad skutečným textem 16 až 20, návod pro písaře 25 až 30; jiná část rukopisu (jiná ruka a oddíl) má v téže škále 21 až 28, vzorek téhož textu 36 ([výsledky strojů](../distributed/korpusy/vysledky_stroju.md)). Obě souhrnné tabulky na konci jsou dřívější srovnání a zůstávají jako záznam.

## Shrnutí

- **Slovo** je přední kus, počet `e` a zadní kus. Přední kus má kolem sedmnácti běžných nastavení, zadní kolem patnácti, ale části jsou svázané (0,56 až 0,74 bitu) a zavřené kombinace tvoří třídy, které popíšou tři zarážky.
- **Slovník** je slovník slov, ne slabik: 3 290 různých slov na 20 000, dvě třetiny jen jednou. To platí pro text, jak je psán: po opatrném rozdělení slitých slov je různých slov 1 894, slovník je velký jako u slabik (v prvních 10 000 slovech 995, slabiky 545 až 1 362) a slovům odpovídá už jen tím, že slovník dál roste, a podílem slov psaných jednou (A19, C10; `docs/pozorovani/odlity_korpus.md`). I to je po druhé recenzi slabé: totéž dá proud slabik, kde je pár procent sousedů slitých, a co slova psaná jednou jsou, se od 5. 10. prověřuje. Délka slova je přitom úzká (rozptyl 1,56 znaku); druhý kus slova je krátký přívěsek, ne další slabika.
- **Řádek ani odstavec nic nenastavují.** [Arch](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) mění četnosti kusů, ne jejich pořadí. Mezi slovy vede [šev](../../VLASTNOSTI.md#sev-mezi-slovy) o jednom článku, který se na konci řádku přetrhne. První slovo za kresbou uprostřed řádku se chová jako první slovo řádku (`docs/FAKTA.md` A35), takže jednotkou je souvislý kus psaní, ne řádek stránky. [Popisek](../../VLASTNOSTI.md#popisky-a-obrazky) je slovo bez souseda.
- **Rukopis má zároveň nulovou návaznost slov (0,005 bitu) a nerovné četnosti jader** (čtyři nejčastější dělají 45 až 53 % slov). Obojí je změřeno na textu, jak je psán: po opatrném rozdělení slitých slov je návaznost v podobě B 0,033 (mezi plnými slovy 0,006) a čtyři jádra dělají 69 % slov (A19). Šifra psaná v pořadí řeči padá na návaznosti; stav měněný po každém slově pořadí schová, ale buď nechá stopu (koncovka prozradí další jádro), nebo srovná jádra naplocho.
- **V dřívějším srovnání čtyř pásem byly nejblíž stroje s řetězem s dorazem** (O10, O2, M7 B): všechny čtyři míry v pásmu rukopisu při zápisu 1,4 znaku na písmeno vstupu. Padají na slovníku, který mají třikrát až čtyřikrát menší.
- **Přeházení celých slov mřížkou** srazí návaznost bez stopy stavu (W3, W8, G1), ale [test periody](../archiv/EXPERIMENTY_do_2026-10-29.md#je-v-textu-videt-kolo-s-periodou) mřížku 3 × 3 až 6 × 6 v rukopisu nenajde, a délku slova to nespraví. Mřížka pevné velikosti je tím vyloučená jen slabě (test ji najde, jen když se při opisu nezměnil počet slov) a mřížku, jejíž velikost se mění po arších, test tak, jak běžel, vidět nemohl.
- **[Řada značek](../pozorovani/rada_znacek.md)** (sloupec na f49v, kruh na f57v, sloupce na f66r) jako klíč nikam nevede: šifry nad ní (M8 až M11), tři pomůcky postavené doslova podle f57v (F1 až F3) i test T5 padají.
- **Jako popis stavby slova** obstojí tři části na jedné ose se zarážkami (P6) a klidová poloha pro popisek (P2). Jako šifra nesedí žádný ze 74 strojů přehledu (P4 je totéž co M7 A a sedm strojů se na souhrnné míry neměřilo; jednou cestou měření prošlo zbylých 66, dvě podoby šifry Naibbe, návod pro písaře a čtyři kontroly).
- **Proti rukopisu s rozdělenými slitými slovy** (`docs/pozorovani/odlity_korpus.md`, tabulka [na konci](#souhrnna-tabulka-proti-odlitemu-rukopisu)) nesedí taky nic: S1 a jeho zlepšení vypadnou na čtyřech jádrech, do čtyř pásem se mediánem vejde mřížka nad slabikami (po textech G1 u 8 ze 13, G4 u 7 ze 13; pořadí nahoře se tedy po řezu určit nedá). Body výš a níž jsou proti rukopisu, jak je psán.
- **List se seznamem slov a zkratkou jedním políčkem, mřížka měněná po arších a pravidla opisu (S1, skupina h)** schová pořadí řeči, a to je jediné, co má z mechanismu. Četnosti jader, délku slova, okraje řádku a popisky má z tabulek a pravidel odečtených z rukopisu a týž stroj nad zamíchanými slovy vstupu vyjde stejně. Šev nesplní ani s tabulkou švu opsanou z rukopisu (0,105 bitu proti 0,24 až 0,26); chybí slova stojící jednou (34 % proti 65 %) a obliba archu (třetina). Jako „nejbližší celek“, jak jsme ho psaly 3. 10., po [třetí recenzi](../pozorovani/recenze_2026-10-06.md) neplatí.

> !! **Žádný stroj nevyrobí rukopis celý.** Každý padá aspoň na jedné ze čtyř věcí: pořadí řeči (návaznost slov), četnosti jader, velikost slovníku, délka zápisu nebo slova. Stroje, které splní první dvě, mají malý slovník (kotouče se sedmnácti kusy umí kolem 860 slov); stroje se slovníkem slov mají jinou délku slova. Řádek, odstavec, popisek ani značka na okraji v rukopisu nic nenastavují. V měření jednou cestou (36 měr proti čtyřem podobám textu) má typický stroj v rozsahu rukopisu 10 až 11 měr a skoro všechny padají na švu a na slovech psaných jednou. Jestli podíl slov psaných jednou obstojí jako důvod proti konečné zásobě slov (kotouče, seznamy), se od 5. 10. prověřuje.

## Co text od pomůcky vyžaduje

Čísla jsou z měření rukopisu, [ruce 1 / 2 / 3](../../PISARI.md) odstavcového textu, kde není řečeno jinak; bity jsou nad týmž textem zamíchaným uvnitř větší jednotky. Podrobnosti jsou u skupin strojů níž a v `docs/pozorovani/krouzky.md`.

Tabulka měří text, jak je psán, se slitými slovy nerozdělenými. Rozdělení mění řádky o velikosti slovníku, délce slova, svázanosti částí, návaznosti slov, četnostech jader a švu; arch, okraje řádku a zarážky drží (`docs/pozorovani/odlity_korpus.md`, tabulka 1). Dnešní cesta měření je v [Jak měříme](../distributed/system.md); z téhle tabulky je v ní zatím jen část (šev, vazba kusů, arch po blocích 300 slov).

| vlastnost textu | změřeno | co musí pomůcka mít |
|---|---|---|
| stavba slova | přední kus (začátek, lavice, vysoký znak): 17 nastavení nad 1 % slov, pokryjí 82 %; zadní kus (vše za `e`): 15 nastavení, 17 nejčastějších pokryje 94 %; počet `e` žádné / jedno / dvě, bez `e` 59 až 78 %; do vzorce padne 69 až 78 % slov | tři části: kotouč s 15 až 25 polohami vpředu, kotouč vzadu, malé počítadlo `e` |
| části jsou svázané | přední × zadní kus 0,56 až 0,74 bitu, počet `e` s kusy 0,12 až 0,49; slovo nese 7,8 až 8,5 bitu, tři volné části by daly 9,5 až 9,9, deset volných míst 12,5 až 13,1 | části se nesmí nastavovat každá zvlášť; deset kroužků vazby nevyrobí (M7b) |
| zarážky | tabulka 17 × 3 × 17: použito 60 % políček, z 555 slibných 274 zavřených; tři zarážky pokryjí 78 % zavřených s přesností 87 %; do zavřených padá 3,1 % slov; zavřená políčka tvoří třídy (rozptyl 2,9, společných 60 %) | zarážky mezi částmi podle tříd: počítadlo `e` zamčené při holém předním kusu, po `e` jen zadní kusy na `o`, `d`, `y`, `s`, holý koncový znak jen po holém předním kusu (P6) |
| rozpočet slova | informace se dělí 1,4 + 5,3 + 2,2 bitu (začátek, jádro, koncovka; FAKTA A11); začátek je celý stav, z koncovky patří jádru 0,85 bitu | na vstup zbývá nejvýš pět až šest bitů na slovo |
| velikost slovníku | 3 290 různých slov na 20 000 ([podoba B](../../RUKOPIS.md#dve-podoby-textu-a-a-b)); slova jazyků medián 3 442, slabiky 1 114 | tisíce nastavení na slovo; kotouč 17 × 3 × 17 (867 nastavení) nestačí |
| jednorázová slova | 65 až 68 % různých slov jen jednou; slova jazyků 57 %, slabiky 32 % | psané slovo odpovídá slovu textu, ne slabice |
| délka slova | rozptyl 1,56 znaku (slova psaná po slabikách 3,71); slova z 1 / 2 / 3 kusů 57 / 27 / 4 %, každý další kus přidá asi jeden znak (slabika tři a půl) | jedno nastavení na slovo a nanejvýš krátký přívěsek (`o`, `y`, `l`, `d`, `s`) |
| [arch](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) | arch → zadní kus 0,126 / 0,131 / 0,120 bitu, → přední kus 0,156 / 0,143 / 0,087; po úrovních (ruce dohromady): složka 0,064, arch 0,049, stránka 0,045, odstavec 0,042; skutečné texty na archu 0,049 | změna obliby obou konců slova, velikostí jako změna tématu; žádný zvláštní díl na arch |
| pořadí podílů mezi archy | pořadová korelace podílů zadních kusů dvou archů 0,68 až 0,75; seřazené podíly se mění o 0,105 až 0,132; pootočený kotouč dá korelaci 0,07, vyměněný 0,00 | nic se neotáčí ani nevyměňuje; mění se, jak často se který kus píše, ne co znamená |
| řádek | řádek uvnitř odstavce nese nejvýš 0,027 bitu; první znak řádku → kusy dalších slov řádku −0,007 až 0,017 (stroj s klíčem řádku dá 0,09 až 0,16) | žádný klíč řádku, žádné počítadlo, žádný pásek po řádcích |
| [písmeno na začátku řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) | prázdný začátek prvního slova 18 / 18 / 14 % proti 50 / 39 / 45 % uvnitř; navíc `y`, `s`, `d`; táž hodnota pod sebou 5,5 / 9,2 / 12,4 % proti 13,6 / 15,9 / 15,8 %; slabý směr `d` → `q` → `y`, pevný následník vysvětlí 26 až 31 % kroků | pravidlo písaře: písmeno podle slova, ke kterému se lepí, a jiné než o řádek výš (O10) |
| konec řádku | poslední slovo bez `e` 90 / 79 / 78 % proti 75 / 60 / 57 %; končí `m` 10 / 14 / 23 % proti 2 / 1 / 1 %; různých posledních slov stejně jako uvnitř | tvar „před pauzou“ (bez `e`, `-m`), ne zvláštní slovo ani výplň; žádný stroj ho nevyrobí jinak než výplní |
| první řádek odstavce | první slovo začíná `p` 40 / 53 / 57 %, `t` 22 / 20 / 24 %; o odstavci nic (−0,015 až 0,005) | ozdobný začátek, ne klíč odstavce |
| [šev](../../VLASTNOSTI.md#sev-mezi-slovy) | poslední znak → první znak dalšího slova 0,133 / 0,254 / 0,236 bitu uvnitř řádku; slovo o dvě dál kolem nuly; přes zlom řádku −0,015 až 0,004 | stav pro další slovo se čte z konce právě napsaného slova, jeden článek, na konci řádku návrat do klidu |
| [návaznost slov](../pozorovani/poradi_slov.md) | předchozí slovo říká o dalším 0,005 bitu, jádro o jádru 0,000 až 0,003, koncovka o dalším jádru 0,030 (A) až 0,082 (B) | pořadí řeči schované; stav nesmí nechat silnější stopu na hranici slov |
| četnosti jader | čtyři nejčastější jádra dělají 45 % (A) a 53 % (B) slov | nerovné četnosti spolu s nulovou návazností |
| [ozvěna](../archiv/EXPERIMENTY_do_2026-10-29.md#ozvena-vraci-se-stejne-jadro) | sousedé se stejným předním kusem 10,4 / 8,7 / 11,2 % proti 9,8 / 8,9 / 10,1 % v zamíchaném řádku | žádná část, která drží, dokud ji vstup nepohne |
| [popisky](../../VLASTNOSTI.md#popisky-a-obrazky) | začátek `o-` před vysokým znakem 80 až 90 %; první písmeno o druhu věci nic (+0,005 bitu, p 0,13); konec jako poslední slovo řádku (bez `e` 90 a 84 %) | popisek je obyčejné slovo stroje ve stavu „nic před ním“ |
| délka zápisu | podmínka zadání: písař, který šetří pergamen a inkoust, nenapíše zápis delší než asi dvojnásobek vstupu | nejvýš asi 2 znaky na písmeno vstupu |

## Slovo AQUA ve všech pomůckách

Délka je počet znaků zápisu na písmeno vstupu: medián měření, kde je; hvězdička znamená, že je spočítaná jen na větě `AQUA VITAE BIS IN DIE`.

| stroj | vstup | AQUA vyjde | délka | čte se zpět |
|---|---|---|---|---|
| M1 kotouč se třemi kruhy | písmena po dvojicích | `cham otar`, na dalším archu `chey qoty` | 1,81 | ano, kdo zná polohu kotouče |
| M2 zkratka hesla | heslo | `y`, na jiném archu `eey` | pod 1 | ne: totéž dá každé slovo od samohlásky končící samohláskou |
| M3 políčko tabulky | číslo položky (34) | `okaiin` | pod 1 | jen se seznamem |
| M4 šev jako klíč | písmena, každé dvě číslice | `dkeedy otain aedy qokal char qool okey oaiin` | 9,8* | ano, s tabulkou |
| M5 síť s věncem | písmena | `kol teedy char kar` | 3,8* | ano, se sítí |
| M6 A slabiky, kotouč za arch | slabiky | `ar cheokar` | 1,79 | ano, s tabulkou |
| M6 B slabiky, točí se po slově | slabiky | `al alkal` | 1,92 | ano, s tabulkou |
| M6 C slabiky, běžící klíč | slabiky | `cheosar alchr` | 2,02 | s tabulkou a textem klíče |
| M7 A dva kotouče a počítadlo `e` | slabiky | `chor tey`, na dalším archu `cham teain` | 1,38 | ano, až na osm slov |
| M7 B totéž, točí se po slově | slabiky | podle slova před ním | 1,39 | ano, až na osm slov |
| M7b a hranol, slabika jako číslo | slabiky | `qo am` | 0,97 | ano, se seznamem |
| M7b b hranol, slabika po kusech | slabiky | `e otii` | 1,25 | 98 % slov |
| M8 kolo se čtyřmi zastávkami | písmena po dvojicích | `otal okchey` (`okal kedy`, když písař napíše `k`) | 2,16 | ano |
| M9 posuvný pásek | písmena po dvojicích | `rolky kcheal` na řádku se značkou `r`, `pokal kedy` se značkou `p` | 2,18 | ano |
| M10 kolo s ukazatelem | písmena po dvojicích | `okd okchey` na začátku řádku | 2,21 | ano |
| M11 list 17 × 17 s hesly | slova | `ofol` (heslo), hláskováno `okal kedy` | 2,11 | ano, s listem |
| F1 kotouč sedmnácti značek f57v | písmena | `o d ‹172› o`, nastavení 4 `v k r v` | 1,0* | ano; text rukopisu jen z 55 % znaků |
| F2 druhý prstenec proti čtvrtému | písmena | `v r l v` (čtvrtina 1), `otodal sheky o otodal` (čtvrtina 4) | 1,0* | ne: 17 značek dá 6 až 11 výstupů |
| F3 tabulka položek f57v | písmena po dvojicích | `okeeod` + chybí (UA v tabulce není) | | jen 6 dvojic |
| O1 značka řádku nastaví kotouč | slabiky | `ochdy tes` | 1,40 | 94 až 99 % slov |
| O2 řetěz s dorazem | slabiky | `chor deaiin` | 1,37 | 94 až 99 % |
| O3 pásek po řádcích | slabiky | `chor teaiin` | 1,37 | 94 až 99 % |
| O4 klíč odstavce | slabiky | `ksor eaiin` | 1,38 | 94 až 99 % |
| O5 sloupec jako druhá zpráva | slabiky | `ychor teaiin` | 1,37 | 94 až 99 % |
| O6 výplň na okrajích | slabiky | `y chor teaiin oly` | 1,71 | 94 až 99 % |
| O7 šev jako kontrolní znak | slabiky | `or pcheaiin` | 1,43 | 94 až 99 % |
| O8 počítadlo řádků | slabiky | `chor teaiin` | 1,41 | 94 až 99 % |
| O9 kontrolní slovo | slabiky | `chor teaiin dal` | 1,52 | 94 až 99 % |
| O10 řetěz a zvyky okrajů | slabiky | `pchor deaiin` | 1,40 | 94 až 99 % |
| P1 popisek nastavuje kotouč | slabiky | `chody teal` (kresba `ot…`), `cham teain` (kresba `ok…`) | 1,38 | ano |
| P2 klidová poloha | slabiky | `dy chcther` | 1,46 | ano |
| P3 vyměněný kotouč | slabiky | `char teody`, na dalším archu `chody tel` | 1,38 | ano |
| P4 pootočený kotouč (= M7 A) | slabiky | `chor tey`, `cham teain` | 1,38 | ano |
| P5 přední kotouč se nevrací | slabiky | `chdy ter` na začátku řádku, `otdy sher` uvnitř | 1,39 | ano |
| P6 zarážky | slabiky | `chdy teeos` | 1,35 | 82 % slabik |
| P7 mřížka na tabulce | slabiky | `chol teel`, na dalším archu `chdy teeal` | 1,42 | 87 % |
| P8 `e` jako přenos | slabiky | `chor teey`, `cham teeain` | 1,46 | ano |
| P9 seznam archu | slova | `cheeair`, na dalším archu `ctheeair` | 1,44 | ano |
| P10 dvě sady kotoučů | slabiky | `chol kcheos` (ruka 1), `qoky ykeam` (ruka 2) | 1,44 | ano |
| W1 slabiky slova za sebou | slova | `chortear` (`chamteody`) | 1,46 | 3 % slov jednoznačně, zbytek s jazykem |
| W2 otočení po slově | slova | `chortear` | 1,46 | s jazykem |
| W3 mřížka slov | slova | `chortear`, ve čtverci jinde | 1,46 | s jazykem a mřížkou |
| W4 zkratka slova | slova | `chalqoeaiin` (`chrqoel`) | 1,21 | s jazykem |
| W5 seznam a hláskování | slova | `yal` (`yr`) | 1,39 | 87 % jednoznačně |
| W6 slabiky podle kotouče | slova | `chortear` | 1,46 | s jazykem |
| W7 nomenklátor a zkratka | slova | `yal` (`yr`) | 1,17 | 97 % jednoznačně |
| W8 nomenklátor, zkratka, mřížka, šev | slova | `yal`, ve čtverci jinde | 1,17 | šev sundán v 90 % slov |
| G1 čtverec, v okénku slovo | slabiky | `or cheokor`, ve čtverci na 3. a 6. místě | 1,7 | ano, s mřížkou |
| G2 čtverec z půlek slov | slabiky | `chain ter` | 1,4 | 97 % slov |
| G3 pásek přes dva řádky | slabiky | `or cheokor` na 2. a 4. místě horního řádku | 1,7 | ano |
| G4 mřížka podle archu | slabiky | jako G1 | 1,7 | ano |
| S1 list, mřížka po arších, opis | slova | `kar` (v seznamu), v opisu `ykar` po slově na `-y` | 0,89 | slova seznamu ano, zkratky s jazykem |
| S2 list s dvojníky | slova | `kar`, `pkar` na začátku odstavce | 0,91 | slova seznamu ano, zkratky s jazykem |
| S3 list na řetězu | slova | `kar` na začátku řádku, uprostřed podle slova před ním | 0,94 | 57 % slov |

U M1 a M7 A vyjde totéž slovo na každém archu jinak, u M2 z *aqua* zbude jediná koncovka, u M4 stojí čtyři písmena osm slov.

## Stroje

**Jak se měří.** Stroj zapíše srovnávací texty z `data/period` (po jednom z každé jazykové skupiny; počet textů je u každé skupiny), z každého 20 000 slov, a zápis se měří stejně jako rukopis. Čísla jsou mediány přes texty.

- **fakta z 21:** kolik vlastností rukopisu ze síta `scripts/archive/facts.py` zápis splní;
- **návaznost slov:** kolik bitů říká předchozí slovo o dalším (rukopis, jak je psán, 0,005);
- **návaznost jader:** totéž jen na jádrech slov (rukopis 0,000 až 0,003);
- **koncovka → jádro:** kolik bitů říká koncovka slova o jádru dalšího slova nad tímtéž textem zamíchaným v blocích po 300 slovech; stopa, kterou nechá stav řízený právě napsaným slovem (rukopis 0,030 v A, 0,082 v B);
- **čtyři jádra:** díl slov, který dělají čtyři nejčastější jádra (rukopis 45 % v A, 53 % v B);
- **různých slov na 20 000** (rukopis B, jak je psán, 3 290) a **slova doložená v B:** díl napsaných slov, která v rukopisu podoby B stojí;
- **délka:** znaků zápisu na písmeno vstupu.

Hranice pro délku je podmínka zadání: zápis několikrát delší než vstup by písař šetřící pergamen nepsal.

## (a) Kotouče a tabulky od nápadu (M1 až M7b)

Obrázky kreslí `scripts/archive/mechanism_figures.py` a každý příklad v nich počítá kód; ukázky v blocích kódu počítá týž skript (u M7b `scripts/archive/machine_prism.py examples`). Šířky výsečí vnějšího kotouče u M1 jsou změřené podíly jader. Ukázky u M1, M4 a M5 jsou na větě `AQUA VITAE BIS IN DIE` (voda života dvakrát denně).

### M1. Šifrovací kotouč se třemi kruhy, pootočený jednou za arch

![šifrovací kotouč: pevný kruh písmen a jader, otočný kotouč koncovek se začátky; zápis slova AQUA na dvou arších](../../images/mechanismus/m1_kotouce.svg)

**Z čeho vychází.** Slovo má začátek, jádro a koncovku a každá část se chová jinak. Jádro se neřídí ničím v okolí, tedy pevný kruh písmeno → jádro. Koncovka má oblibu po arších společnou všem jádrům, tedy kotouč písmeno → koncovka, pootočený jednou za arch; častá písmena pak na každém archu padnou na jiné koncovky a „móda archu“ vznikne sama. Začátek zprávu nenese a řídí se posledním znakem slova před ním ([šev](../../VLASTNOSTI.md#sev-mezi-slovy)): začátky jsou natištěné na témže kotouči pod koncovkami. Podoba bez vstupu (paleta, která slova jen vyrábí) je „[postup bez čitelného obsahu](../../HYPOTEZY.md#postup-bez-citelneho-obsahu)“ v `HYPOTEZY.md` a `scripts/archive/gen_e.py`; na ni míří kontroly v testu T1. Námitka RemoteFox: kdo si takovou pomůcku udělá, něco jí šifruje; proto je tu kotouč jako šifra.

**Pomůcka.** Pevný kruh písmen a jader a otočný zelený kotouč koncovek se začátky; dva kruhy pergamenu na čepu, jedna pohyblivá část. Abeceda o 18 písmenech (K a Q se píšou jako C, V jako U, Y jako I, X a Z jako S). Jádra a koncovky jsou osmnáct nejčastějších v rukopisu, rozložení písmen je vymyšlené.

**Vstup.** Písmena po dvojicích.

**Stav.** Poloha zeleného kotouče (jednou za arch) a konec minulého slova.

**Krok.**
1. První písmeno dvojice najdi na vnějším kruhu; pod ním je jádro.
2. Druhé písmeno najdi na vnějším kruhu; jdi dovnitř na zelený kotouč, tam je koncovka.
3. Před jádrem `k` a `t` napiš začátek, který stojí na kotouči pod koncovkou minulého slova.
4. Na novém archu kotouč pootoč.

**Příklad.** AQUA je `cham otar` na jednom archu a `chey qoty` na dalším. Celá věta na dvou arších:

```
cham otar otdy shar al oko kedy pchdy y
chey qoty qoto shy dy qokain okar pcho ol
```

Zpět (počítá týž skript): `ACUAUITAEBISINDIEH`; lichý počet písmen se doplní písmenem H.

**Co vyrobí.** Stavbu slova ze tří částí, šev, oblibu koncovek po arších napříč jádry, totéž slovo u různých věcí a tutéž věc pokaždé jinak, text, který [záměna znak za písmeno](docs/archiv/HYPOTEZY_2026-10-13.md#zamena-pismen-kazde-pismeno-jazyka-ma-svuj-znak) nerozlomí. Slovo ze dvou písmen umí nejvýš 18 × 18 = 324 různých slov.

**Co změřeno.** Kotoučem bylo zapsáno 574 srovnávacích textů (`scripts/archive/disc_cipher.py`, `data/results/2026-10-02_disc_cipher/disc_cipher_run.txt`). Kolik jádro slova říká o jádru dalšího slova: medián 0,088 bitu, nejméně 0,008, u 5 % textů do 0,027, nejvýš 0,574; rukopis 0,000 (A) až 0,003 (B) a tak nízko se nedostal žádný text. Tatáž písmena zamíchaná před zápisem dají 0,000, míra tedy měří pořadí písmen. V rodině šifer (oddíl g, „dvojice písmen“, 63 textů): fakta 13, návaznost slov 0,151, jader 0,055, koncovka → jádro 0,022, čtyři jádra 50 %, délka 1,81.

**Test T1: je „počasí“ archu poloha na kruhu?** Kotouč čeká, že archy popsané podíly 16 koncovek leží v rovině prvních dvou hlavních os na prstenci a že existuje jedno kruhové pořadí koncovek, ve kterém má každý arch zvýšené koncovky v jednom souvislém oblouku. Text bez obsahu (`gen_e`, `gen_d`) čeká nezávislé obliby, tedy mrak bez prstence a bez pořadí. Měří `scripts/archive/analysis/todo_mechanism.py t1`, výpis `data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`: síla os proti slovům rozdaným náhodně, prstenec (rozptyl vzdálenosti od středu dělený střední vzdáleností; prstenec je nízko, mrak kolem 0,5), oblouk (podíl odložených archů, jejichž zvýšené koncovky tvoří jeden oblouk v pořadí nalezeném na druhé polovině) a sousedé na kruhu (korelace oblib). Vedle rukopisu tři zasazené podoby se stejnými velikostmi jednotek a rozptylem: kotouč s okénkem 4, rodiny (čtyři skupiny koncovek se společnou oblibou), zvyky (každá koncovka zvlášť). V závorce směrodatná odchylka deseti běhů, za lomítkem odchylky nad náhodnými pořadími.

| | osa 2 / osa 1 | prstenec | oblouk | sousedé |
|---|---|---|---|---|
| ruka 1, herbář A, 23 archů | 0,44 | 0,35 | 0,09 / +2,0 | 0,20 / +3,4 |
| zasazený kotouč | 0,61 (0,09) | 0,35 (0,05) | 0,24 / +6,0 | 0,21 / +4,0 |
| zasazené rodiny | 0,54 (0,18) | 0,49 (0,08) | 0,25 / +6,7 | 0,35 / +5,2 |
| zasazené zvyky | 0,66 (0,12) | 0,48 (0,06) | 0,03 / +0,3 | 0,03 / +1,1 |
| slova rozdaná náhodně | | 0,58 (0,09) | 0,07 / 0,0 | −0,03 / +0,4 |
| ruka 2, 28 stránek z 8 archů | 0,34 | 0,50 | 0,04 / +0,4 | 0,14 / +3,4 |
| zasazený kotouč | 0,61 (0,17) | 0,25 (0,05) | 0,18 / +6,2 | 0,10 / +1,9 |
| ruka 2, 11 archů | 0,31 | 0,13 | 0,10 / +2,6 | 0,29 / +3,0 |
| zasazený kotouč | 0,59 (0,21) | 0,26 (0,09) | 0,27 / +9,1 | 0,21 / +2,8 |
| ruka 3, 22 stránek z 6 archů | 0,42 | 0,32 | 0,00 / −0,4 | −0,01 / +0,4 |
| zasazený kotouč | 0,57 (0,15) | 0,31 (0,11) | 0,08 / +2,0 | −0,01 / +0,4 |
| ruka 3, 7 archů | 0,48 | 0,41 | 0,00 / −0,2 | −0,06 / −0,2 |

`gen_e` a `gen_d` dají osa 2 / osa 1 0,71 až 0,91, prstenec 0,42 až 0,53, oblouk 0,00 až 0,05, sousedy −0,07 až −0,01. 82 skutečných textů v blocích velikosti archů ruky 1: prstenec medián 0,55 (5 % 0,39), pod 0,35 jen 2 texty, oblouk nad náhodou 3 texty z 82, sousedé aspoň 2 odchylky nad náhodou 20 textů.

Výsledek: **nerozhodnuto, čistý kotouč se nepotvrdil.** Proti mnoha nezávislým zvykům mluví ruce 1 a 2 (obliby koncovek drží spolu, sousedé 0,14 až 0,29 proti 0,00 až 0,03 u zvyků). Pro kotouč mluví jen prstenec u ruky 1 (0,35, jako zasazený kotouč); oblouk 0,09 leží na hranici náhody, kotouč dává 0,24. U ruky 3 test sílu nemá. Nejblíž číslům je „pár skupin koncovek se společnou oblibou“: pořadí nalezené u ruky 1 (`ey eey dy - eedy edy n ain y or am r l ar al ol`) dává vedle sebe koncovky s `e` a koncovky s `o` a `a`. Meze: sloupec nejširší prázdné výseče nerozlišuje a do závěru nevstupuje; prstenec ruky 1 leží přesně na hranici 0,35; kotouč s jiným okénkem zkoušen nebyl. Z druhé strany to potvrzuje měření „pootočení, nebo výměna kotouče“ ve skupině (d): pootočený kotouč by rozbil pořadí podílů mezi archy, rukopis ho drží.

**Verdikt: nedává smysl.** Dvě písmena za sebou jdou v pořadí řeči a v jádrech je to vidět (0,088 proti nejvýš 0,003), slovník má nejvýš 324 slov a pootočení kotouče po arších T1 nepotvrdil.

### M2. Zkratka hesla, kde stav volí zaměnitelný tvar

![převod hesla na jádro a třídu koncovky s příklady](../../images/mechanismus/m2_zkratka.svg)

**Z čeho vychází.** Z písařského zkracování: slovo uťaté za začátkem a značka za třídu konce (`-us`, `-um`, `-orum`), tironské noty s hlavním znakem a znakem koncovky, a italské šifry z počátku 15. století s víc zaměnitelnými znaky pro časté písmeno (mantovská šifra 1401). Historické údaje jsou z paměti, neověřené. Stav (obliba archu, šev) volí, který z rovnocenných tvarů se napíše.

**Pomůcka.** Malá tabulka začátek hesla → jádro a pět tříd koncovek, každá s několika podobami; seznam pár stálých značek za běžná slova. Jeden list, nic se nehýbe.

**Vstup.** Heslo (jméno, přísada, vlastnost). Běžná slova (spojky, předložky) se píšou jednou ze stálých značek.

**Stav.** Která podoba koncovky se na archu nosí, poslední znak, místo v řádku.

**Krok.**
1. Začátek hesla → jádro (víc písmen na jedno jádro).
2. Konec hesla → třída koncovky.
3. Uvnitř třídy vezmi podobu, která se na archu nosí a sedí k dalšímu slovu.
4. Začátek slova podle švu; `k` nebo `t`, jak jde ruka.
5. Běžné slovo → značka (kandidáti `chedy`, `ol`, `daiin`, `aiin`, `or`).

**Příklad.** Začátek `c`, `g`, `q` → `k`; `r`, `l` → `lk`; `p`, `b`, `f` → `ch`. Konec na `-r`, `-s` → třída R s podobami `ar`, `or`, `edy`; konec na samohlásku → třída Y s podobami `y`, `ey`, `eey`. AQUA je `y` na archu, kde se nosí `y`, a `eey` tam, kde se nosí `eey`. Heslo *calor* na archu „ar“: po slově na `-y` `qokar`, po slově na `-n` `okar`, jako popisek `okary`; na archu „edy“ `qokedy`, `okedy`. Hesla *color*, *cor*, *guttur*, *crater* dají totéž. Řádek receptu `aqua et calor in gutture pone rosam cum melle ter die`:

```
arch „ar“:   y daiin okar ol oky chy qolkar chedy dy qotar oty
arch „edy“:  eey daiin okedy ol okeey cheey qolkedy chedy deey qotedy qoteey
```

Zpět to přečíst nejde: `qokar` je *calor*, *color*, *cor*, *guttur*, *crater* i každé jiné slovo od `c`, `g`, `q` končící souhláskou. Je to otisk, ne zápis: různé věci vyjdou stejně, protože převod zahazuje skoro všechno, a tatáž věc jinde jinak, protože podobu dodal stav.

**Co vyrobí.** Stavbu slova, nulovou návaznost (běžná slova jsou značky), těžkou hlavu slovníku ze značek. Nevyrobí čtyři jádra jako polovinu slov a shluky po arších místo po obrázcích (FAKTA H5, H6). O hesle nese asi tři až pět bitů z jádra a dva z třídy konce, tedy jedno až dvě písmena z pěti až šesti.

**Co změřeno.** Medián 17 z 21 faktů přes 63 jazykových skupin; stejné skóre ale dá zkratka i nad šumem bez jazyka a v jádrech pořadí hesel zůstává (`HYPOTEZY.md`, oddíl „[Hesla ve zkratce](docs/archiv/HYPOTEZY_2026-10-13.md#hesla-ve-zkratce)“). Vzácné heslo psané úplněji nebo dvě hesla bez mezery opraví podíl jednorázových slov a rozbije jiné věci.

**Test T2: slova, která se neřídí módou své koncovky.** M2 čeká malou stálou množinu značek, které se v blocích po 200 slovech shlukují míň, než předpovídají jejich části (četnost jádra krát četnost koncovky), stejnou u rukou 2 a 3. Měří `scripts/archive/analysis/todo_mechanism.py t2` na 60 nejčastějších slovech každé ruky; „značka“ je slovo rovnoměrné a zároveň aspoň 2 odchylky pod předpovědí.

| | rovnoměrných z 60 | pod částmi | značky |
|---|---|---|---|
| ruka 1 | 49 | 0 | 0 |
| ruka 2 | 35 | 1 (`ol`) | 0 |
| ruka 3 | 49 | 5 | 5: `chedy` (1,17 proti 2,06), `ol` (0,85 proti 1,58), `chckhy`, `air`, `okair` |
| `gen_e` | 49 | 2 | 2: `ain`, `chody` |
| `gen_d` | 48 | 2 | 2: `ol` (1,38 proti 2,59), `chckhy` |
| ruka 3 zamíchaná | 55 | 0 | 0 |
| zkratka M2, latina / italština | 57 / 54 | 3 / 3 | 3 / 3 |

Ruce 2 a 3 nemají žádnou společnou značku; v ruce 2 jdou `chedy` a `ol` se svou koncovkou (korelace +0,57 a +0,51), v ruce 3 ne (+0,29 a +0,05). Ruka 2 má mezi 20 nejčastějšími slovy neobvykle málo rovnoměrných (0,25; z 409 textů je stejně nízko 8). Kontrola zasazených značek ve zkratce M2 neprošla; po opravě (`docs/pozorovani/dluzne_testy.md`, oddíl 5) najde test pevné značky jen ve 13 ze 48 případů a falešně neoznačí nic. Výsledek: **nerozhodnuto.** Pět označených slov ruky 3 odpovídá textu se čtyřmi až osmi pevnými značkami, ale `gen_d` bez obsahu označí dvě z nich (`ol`, `chckhy`) a test má malou sílu.

**Test T4: mají koncovky třídy?** M2 čeká, že totéž vzácné jádro má na různých arších koncovku ze stejné třídy, a že shoda po sloučení koncovek do 4 až 6 tříd vyskočí z 0,28 až 0,35 nad 0,5. Měří `scripts/archive/analysis/todo_mechanism.py t4` (jádra o aspoň třech znacích se 2 až 6 výskyty, třídy hledané na polovině jader a měřené na druhé; v závorce 95 % náhodných rozdělení). Varianta (b) bere jen 12 plných koncovek.

| | dvojic | bez slučování | 4 třídy | 5 tříd | 6 tříd |
|---|---|---|---|---|---|
| (a) ruka 1 / 2 / 3 | 768 / 481 / 592 | 0,34 / 0,35 / 0,31 | 0,63 / 0,67 / 0,65 (0,42 až 0,48) | 0,61 / 0,52 / 0,58 | 0,58 / 0,49 / 0,54 |
| (a) `gen_e` | 436 | 0,29 | 0,48 (0,38) | 0,46 | 0,45 |
| (b) ruka 1 / 2 / 3 | 454 / 317 / 436 | 0,30 / 0,23 / 0,23 | 0,47 / 0,34 / 0,40 (0,30 až 0,40) | 0,45 / 0,29 / 0,37 | 0,39 / 0,23 / 0,27 |
| (b) `gen_e` | 356 | 0,26 | 0,29 (0,33) | 0,25 | 0,24 |
| (b) ruka 3 + zasazené třídy 100 / 50 / 25 % | 436 | 0,34 / 0,17 / 0,15 | 1,00 / 0,31 / 0,23 | | |

Skutečné texty mají bez slučování medián 0,77, s 5 třídami 0,85. Čísla v (a) dělá rozdělení „skoro všechno v jedné třídě a `n`, `r`, žádná zvlášť“; v (b) je to nad náhodou, ale do pásma textů nedosáhne. Společné třídy rukou 2 a 3 jsou `al ar am ain`, `ey edy`, `eey eedy`: koncovky se stejným začátkem, ne zaměnitelné podoby jedné třídy konce hesla. Kontrola po opravě (`docs/pozorovani/dluzne_testy.md`, oddíl 5): kde je vzácné jádro jedno heslo, hledání třídy najde (0,57 a 0,86), rukopis má 0,38 až 0,49. Výsledek: **vyloučená je podoba M2, kde jádro je celé heslo v jednom tvaru a koncovka jeho třída;** podobu, kde jádro je začátek ohýbaného slova, test nerozhodne.

**Verdikt: nedává smysl.** Podobu s celým heslem v jádru vylučuje T4, čtyři jádra jako polovinu slov stroj nevyrobí, a je navíc nepravděpodobný: „otisk“ celé knihy, který nejde přečíst, nikdo v té době nedělal.

### M3. Slovo jako číslo nebo políčko tabulky

![tabulka jádro krát koncovka jako čísla položek](../../images/mechanismus/m3_tabulka.svg)

**Z čeho vychází.** Z číselných zápisů a tabulek: cisterciácké číslice skládají číslo z jedné značky se čtyřmi místy, řecké a hebrejské číslice mají pro každý řád vlastní písmena, Tacuinum sanitatis má věc v řádku a povahu, stupeň a užitek ve sloupcích (z paměti). Slovo tu je číslo položky, hodnota nebo adresa políčka; je to jediná podoba „popisek je souřadnice nebo hodnota“.

**Pomůcka.** Tabulka jádro × koncovka a seznam položek. Jeden list, nic se nehýbe.

**Vstup.** Číslo položky v seznamu, hodnota (stupeň, dávka) nebo adresa políčka.

**Stav.** Kde se počítá od začátku (stránka, arch); jinak žádný.

**Krok.** Vyšší řád nebo řádek tabulky → jádro; jednotky nebo sloupec → koncovka; šev a značky řádku jako písařská vrstva navíc.

**Příklad.** Pod číslem 34 je v seznamu *aqua*: AQUA = `okaiin`. Řada položek 34, 31, 32, 12, 47, 34, 58, 26, 35, 34:

```
okaiin okal okar oar chy okaiin shdy otor okol okaiin
```

Deset žen na f80r jako položky 31 až 35 místního seznamu: stejná „desítka“ `k`, různé „jednotky“ `aly`, `ary`, `ar`, `an`, `olo`. Zpět se slovo najde v tabulce a v seznamu se zjistí, co je pod číslem; bez seznamu zbude řada čísel.

![f80r: deset popisků nad řadou žen v lázních, očíslované](../../images/popisky/f80r.jpg)

**Co vyrobí.** To, co žádný jazyk nemá: 1,8 až 2,0 bitu na znak, málo konců na kmeni, nulovou návaznost, 9 bitů na slovo (změřeno na [římských číslicích](../archiv/EXPERIMENTY_do_2026-10-29.md#text-z-cisel-psanych-rimskymi-cislicemi), FAKTA oddíl L, `scripts/archive/numerals.py`). Totéž slovo u různých věcí je u čísel samozřejmost, častá malá čísla dají těžkou hlavu.

**Co změřeno.** Proti: popisky se v jednom prstenci opakují (`okaly` třikrát v prstenci f72r2) a nepočítají ani při neznámém začátku a směru (I15, I18); sousední slova nepočítají (F19); jádro o koncovce ví 0,85 bitu, řády čísla o sobě nevědí nic (G10); oblíbená koncovka archu napříč jádry by znamenala stejné jednotky ze všech desítek; šev u čísel není z čeho. Text stránky se na vzácné popisky neodkazuje: z 24 vzácných popisků postav není na vlastní stránce žádný (I13). Test T7 (skupina d) čeká u tříd nebo hodnot víc shod mezi popisky jedné kresby, než dá losování ze stránky; vyšlo jich míň.

**Verdikt: nedává smysl.** Popisky se opakují a nepočítají, jádro a koncovka jsou svázané a T7 shody tříd nenašel; drží jen myšlenka, že slovo je notace, ne zápis hlásek.

### M4. Šev jako klíč

![čtverec 5 × 5, tabulka začátků podle švu a zápis slova RE](../../images/mechanismus/m4_sev.svg)

**Z čeho vychází.** Ze švu: začátek slova řídí poslední znak slova před ním, jen uvnitř řádku a dopředu, i u slov, která jsou v rukopisu jednou (FAKTA D1, D2, D5 až D7). Tady je ten znak klíč: řádek tabulky, ve kterém se číslice zprávy převede na druh začátku. Myšlenka nastavení psaného přímo do textu je u Albertiho (1467; z paměti); základ má `docs/hypotezy_agenti/koder.md` (rodina 4).

**Pomůcka.** Čtverec 5 × 5 (písmeno → dvě číslice) a tabulka o pěti řádcích (poslední znak `y`, `n`, `l`, `r`, `s`, jiný, začátek řádku) a pěti sloupcích (číslice) s druhem začátku v políčku (`qo-`, `o-`, holý vysoký znak, `ch-`, `d-`, `a-`, `l-`). Jeden list.

**Vstup.** Číslice 1 až 5; písmeno jsou dvě číslice.

**Stav.** Poslední znak předchozího slova; písař ho volí sám tím, jakou koncovku předtím vzal, a je vidět.

**Krok.** Řádek tabulky podle posledního znaku, sloupec podle číslice, v políčku druh začátku dalšího slova; zbytek slova je volný jako v M1.

**Příklad.** Po `-y`: 1 `qo`, 2 `o`, 3 `ch`, 4 `d`, 5 `l`; po `-n`: 1 `ch`, 2 `o`, 3 `d`, 4 `a`, 5 `qo`. Písmeno R = (2, 2): `okeedy` (2 na začátku řádku), `otain` (2 po `-y`). `AQUAVITAE` jsou číslice 1 2 4 1 2 3 1 2 4 3 1 3 1 4 1 2 1 1; AQUA je prvních osm slov:

```
dkeedy otain aedy qokal char qool okey oaiin akeedy chtain chedy chkal oar dol okey oaiin chkeedy qotain
```

Zpět (počítá týž skript): `AQUAVITAE`. Na 9 písmen je potřeba 18 slov, 9,8 znaku na písmeno vstupu.

**Co vyrobí.** Šev přesně v jeho zvláštnostech: rozhoduje znak, ne slovo, směr je dopředný, platí i u jednorázových slov, na konci řádku se přeruší. Nejvýš jedno písmeno na dvě slova, v celém rukopisu kolem 17 tisíc písmen.

**Co změřeno.** Čistá tabulka (každý řádek jen přeskládá tytéž sloupce) žádá stejné seřazené podíly začátků po každém konci; nejčastější začátek má ale 31 % po `-y`, 41 % po `-n`, 43 % po `-s`, 24 % po `-r` (D15). Ruka 1 šev skoro nemá (H11), třetina knihy by nenesla nic.

**Test T3: odklíčování švu.** Každé slovo uvnitř řádku je dvojice (klíč = třída posledního znaku předchozího slova, nosič = jeden z 8 druhů začátku). Pro každý klíč se na lichých stránkách hledá přeznačení nosičů na číslice s největším ziskem z předchozí číslice a z číslice ob jednu, měří se na sudých. Proti tomu řetěz švu uvnitř stránky, slova zamíchaná v řádku, `gen_e` a zasazený klíč (latina a italština přes čtverec 5 × 5, čistě a s pětinou slov špatně). Měří `scripts/archive/analysis/todo_mechanism.py t3`.

Předběžný krok, vzdálenost seřazených podílů od společného profilu (v závorce, co dá výběr: průměr, nejvíc): ruka 1 531 (34, 66), ruka 2 821 (31, 64), ruka 3 686 (33, 59), `gen_e` 1334; zasazený klíč čistě 6 a 15, s pětinou chyb 47 a 79.

| zisk v bitech na odložených stránkách | z předchozí | ob jednu | uvnitř dvojice | přes dvojice | bez přeznačení |
|---|---|---|---|---|---|
| ruka 1 | +0,002 | −0,010 | −0,017 | +0,009 | +0,006 |
| ruka 2 | +0,046 | +0,002 | +0,037 | +0,054 | +0,056 |
| řetěz švu, ruka 2 | +0,014 | −0,013 | +0,003 | +0,010 | +0,023 |
| ruka 3 | +0,038 | −0,002 | +0,032 | +0,024 | +0,048 |
| řetěz švu, ruka 3 | +0,003 | −0,015 | −0,002 | −0,008 | +0,006 |
| `gen_e` | +0,022 | +0,001 | +0,018 | +0,014 | +0,016 |
| zasazený klíč, latina / italština | +0,105 / +0,138 | +0,029 / +0,011 | +0,443 / +0,500 | +0,034 / +0,026 | +0,022 / +0,023 |
| totéž, pětina slov špatně | +0,064 / +0,065 | +0,003 / −0,003 | +0,185 / +0,179 | +0,013 / +0,020 | +0,012 / +0,015 |

Zasazený klíč test přečte z 85 a 94 %, s pětinou chyb z 81 %. Výsledek: **M4 neplatí.** Čistá tabulka padá na předběžném kroku (531 až 821 proti nejvýš 79). Rukopis nemá rozdíl mezi zarovnáními (zasazený klíč 0,18 až 0,50 uvnitř dvojice proti 0,01 až 0,03 přes dvojice) a přeznačení jeho zisk snižuje, místo aby ho zvedlo; ruka 1 nemá nic. Vedlejší nález: u rukou 2 a 3 druh začátku předpovídá druh začátku dalšího slova o 0,03 až 0,04 bitu víc, než vysvětlí šev, a zamíchání v řádku dá nulu. Meze: zkoušená podoba má 5 číslic, 8 druhů začátku a zarovnání od začátku řádku; písmeno přecházející přes konec řádku by smazalo rozdíl zarovnání a zbyl by jen argument s přeznačením.

**Verdikt: nedává smysl.** Zápis je desetkrát delší než vstup, seřazené podíly začátků po různých koncích se liší desetkrát víc, než tabulka dovolí, a odklíčování nic nenašlo.

### M5. Síť s otočným věncem koncovek

![síť tří kruhů a osmi směrů s věncem koncovek, zápis slova AQUA po písmenech](../../images/mechanismus/m5_sit.svg)

**Z čeho vychází.** Z nápadu RemoteFox: skautská „pavoučí síť“ a čtverec s okénky, jen místo písmen jádra a koncovky a otáčení podle koncovek.

**Pomůcka.** Síť tří kruhů a osmi směrů, v každém políčku písmeno; kolem otočný věnec s osmi koncovkami. Jedna pohyblivá část.

**Vstup.** Písmeno.

**Stav.** Poloha věnce; řídí ji koncovka právě napsaného slova, je vidět v textu.

**Krok.** Najdi písmeno v síti; kruh, ve kterém leží, dá jádro. Jdi od písmene ven na věnec: koncovka, která tam stojí, je koncovka slova. Pak otoč věncem, až bude právě použitá koncovka nahoře u značky.

**Příklad.** AQUA vyjde `kol teedy char kar`: totéž A poprvé `kol`, podruhé `kar`. `AQUAVITAE`:

```
kol teedy char kar chedy tedy chol kol ky
```

Zpět (počítá týž skript): `AQUAVITAE`. Zápis 3,8 znaku na písmeno vstupu.

**Co vyrobí.** Totéž písmeno pokaždé jinak, text, který nejde rozlomit záměnou. Síť umí jen 24 různých slov.

**Co změřeno** (`scripts/archive/analysis/rotating_web.py`, 635 textů zapsaných sítí ve dvou rozloženích písmen a se třemi pravidly otáčení). Kolik koncovka říká o koncovce dalšího slova: rukopis 0,034 až 0,048 bitu, síť s písmeny rozdanými rovnoměrně 0,030 až 0,032; tahle míra síť nevylučuje (vyloučila by jen síť s písmeny podle četnosti, 0,10 až 0,48). Koncovky po otáčení vyjdou rovnoměrně (0,97 až 1,00 nejvyšší rozmanitosti), rukopis 0,84 až 0,94. Na sousední slovo ale v rukopisu reaguje hlavně začátek: poslední znak říká o začátku dalšího slova 0,2 až 0,36 bitu, o koncovce 0,03 až 0,05, a to druhé je z velké části barva řádku (stejně silná shoda koncovek je ob slovo; FAKTA P30). Věnec točený po slově by rozmazal oblibu koncovek, která drží celý arch.

**Verdikt: nedává smysl.** Síť umí 24 slov proti tisícům v rukopisu, a co se v textu řídí koncem předchozího slova, je začátek (M4), ne koncovka.

### M6. Slabičná šifra ve třech podobách

![slabičná šifra: rozdělení na slabiky a tři způsoby posunu](../../images/mechanismus/m6_slabiky.svg)

**Z čeho vychází.** Z nápadu RemoteFox: když dvě písmena na slovo dají malý slovník, vzít za jednotku slabiku.

**Pomůcka.** Tabulka jader (1 494 řádků, tolik různých jader má [podoba B](../../RUKOPIS.md#dve-podoby-textu-a-a-b), seřazené podle četnosti) a kotouč koncovek s 18 místy. List a kotouč; posouvá se tabulka i kotouč.

**Vstup.** Slabika, dělená na první půlku (vše po samohlásku včetně: `qua`, `ca`, `lo`) a druhou půlku (co zbývá: `r` nebo nic).

**Stav.** Posun tabulky a kotouče. Tři podoby se liší tím, kdo posun určuje:
- **A:** kotouč koncovek otočený jednou za arch, tabulka stojí (M1 se slabikou);
- **B:** tabulku posune koncovka právě napsaného slova, kotouč jeho jádro; stav je vidět v textu;
- **C:** oba posuny určuje slabika jiného textu čteného souběžně (běžící klíč, v obrázku *pater noster qui es*); stav v textu vidět není.

**Krok.**
1. Rozděl slovo na slabiky a slabiku na dvě půlky.
2. První půlka má v tabulce řádek; přičti posun a napiš jádro.
3. Druhá půlka má na kotouči místo; přičti posun a napiš koncovku.
4. Před jádrem na `k` a `t` napiš začátek podle konce minulého slova.
5. Podle podoby nastav posun pro další slovo.

**Příklad.** AQUA je v A `ar cheokar`, v B `al alkal`, v C `cheosar alchr`. Věta `aqua vitae bis in die`:

```
A  ar cheokar arar pcheosar pchdn lkeey chckhhar
B  al alkal okeeol pcheokar cheedain chekaiiin aikhor
C  cheosar alchr pchdn cheoekr okchodn lkor roiar
```

Tabulky jsou seřazené podle slabik latinského herbáře (`data/period/latin_herbarium_egerton747.txt`) jako v `scripts/archive/cipher_family.py`.

**Co vyrobí.** Slovník, který velikostí stačí (slabik jsou tisíce), slovo z jádra a koncovky, kolem dvou znaků na písmeno vstupu, u B a C totéž slovo pokaždé jinak.

**Co změřeno** (50 textů psaných latinkou, mediány; řádky „slabiky“, „slabiky, oba kruhy se točí“ a „slabiky, běžící klíč“ v oddílu g). A: návaznost slov 0,636, jader 0,521, 10 faktů. B: návaznost 0,001, jádra 0,000, ale koncovka → jádro 0,205 a čtyři jádra 15 %, 11 faktů. C: všechny tři míry 0,000, čtyři jádra 9 %, 12 faktů.

**Verdikt: nedává smysl.** A píše v pořadí řeči, B nechá stopu stavu a srovná jádra, C srovná jádra naplocho; žádná podoba nedá zároveň těžkou hlavu jader a nulové pořadí.

### M7. Dva kotouče po sedmnácti a počítadlo e

![dva kotouče po sedmnácti kusech a počítadlo e mezi nimi; zápis slova AQUA po slabikách na dvou arších](../../images/mechanismus/m7_dva_kotouce.svg)

**Z čeho vychází.** Z měření tvaru slova v `docs/pozorovani/krouzky.md`: slovo se chová jako přední kus (vše před `e`: `qok`, `ch`, `ot`), počet `e` a zadní kus (vše za `e`: `aiin`, `dy`, `ol`). Přes ruce 1, 2 a 3 má přední kus 17 nastavení nad 1 % slov a zadní 15. M7 dělí slovo tam, kde ho dělí měření vazeb.

**Pomůcka.** Tři vrstvy na jednom čepu: přední kotouč (17 předních kusů `ch qok d sh ∅ ok o ot s qot k cth qo t yk yt y`, pokryjí 82 % slov ve vzorci), pevný kroužek (17 začátků slabik na vnější stopě a 51 zbytků slabik ve třech stopách počítadla `e`) a zadní kotouč (17 zadních kusů `y dy aiin ol ar al or ain ∅ l o ody r am air s os`, pokryjí 94 %). Dva pergamenové kotouče a kroužek, dvě pohyblivé části. Kusy jsou skutečné, rozložení slabik vymyšlené (nejčastější část slabiky latinského herbáře na nejčastější kus).

**Vstup.** Slabika: začátek (souhlásky před první samohláskou) a zbytek (od první samohlásky). Latinský herbář má 49 začátků a 190 zbytků; 17 nejčastějších začátků pokryje 96 % slabik, 51 nejčastějších zbytků 92 %. Vzácnější se píšou náhradní slabikou.

**Stav.** Poloha kotoučů. **A:** zadní kotouč otočený jednou za arch, přední stojí. **B:** přední kotouč se pootočí o tolik míst, kolikátý zadní kus se právě napsal, zadní o tolik, kolikátý přední kus.

**Krok.**
1. Rozděl slovo na slabiky a slabiku na začátek a zbytek.
2. Začátek slabiky najdi na vnější stopě; o políčko ven je přední kus.
3. Zbytek najdi ve třech stopách počítadla; stopa říká počet `e`.
4. Jdi od zbytku dovnitř na zadní kotouč; tam je zadní kus.
5. Napiš přední kus, `e` a zadní kus.
6. Na novém archu (A) nebo po každém slově (B) pootoč kotouče.

**Příklad.** AQUA jsou slabiky *a* a *qua*: na prvním archu `chor tey` (*a* bez začátku dá `ch`, zbytek `a` ve vnější stopě nad `or`; *qua* dá `t`, zbytek `ua` v prostřední stopě nad `y`), na dalším archu se zadním kotoučem pootočeným o 7 míst `cham teain`. Věta `aqua vite bis in die`:

```
chor tey kal qokain cthr chs ees
cham teain kr qokair cthaiin chal eeal
```

Zpět: `a qua vi te bis in die`; na téhle větě 1,6 znaku na písmeno vstupu.

**Co vyrobí.** Slova tvaru, jaký mají tři čtvrtiny slov rukopisu, krátký zápis (medián 1,38), u A zadní kusy měněné po arších, u B totéž slovo pokaždé jinak. Kotouče mají 867 nastavení; osm slov jde složit dvojím způsobem (`ol` je ∅ + `ol` i `o` + `l`; stejně `or`, `os`, `ody`, `dy`, `y`, `o`, `s`) a nastavení (∅, žádné `e`, ∅) nenapíše nic, takže různých slov je asi 860.

**Co změřeno** (50 textů psaných latinkou, 20 000 slov z každého, mediány; `scripts/archive/cipher_family.py`, `data/results/2026-10-02_cipher_family/cipher_family_run3.txt`):

| | A, za arch | B, po slově | rukopis |
|---|---|---|---|
| návaznost slov | 0,277 (nejméně 0,067) | 0,003 | 0,005 |
| návaznost jader | 0,032 | 0,002 | 0,000 až 0,003 |
| koncovka → jádro | 0,026 | 0,072 | 0,030 až 0,082 |
| čtyři jádra | 51 % | 51 % | 45 až 53 % |
| různých slov na prvních 10 000 | 723 | 823 | 2 378 (A), 1 807 (B) |
| různých slov na 20 000 | 797 | 855 | 3 290 (B) |
| z nich jen jednou | 8 % | 2 % | 65 až 68 % |
| fakta z 21 | 10 | 9 | |
| délka | 1,38 | 1,39 | |

- **B má všechny čtyři míry, na kterých ostatní šifry padaly, v pásmu rukopisu.** Padá na slovníku (podíl jednorázových slov, různých slov na 9 000, pokrytí deseti nejčastějšími slovy), na bitech na znak, na oblibě koncovek po arších a na shlucích častých slov.
- **Slovník je asi čtyřikrát menší než v rukopisu** a skoro žádné slovo nestojí jednou.
- **Těžká hlava jader je tu zadarmo.** `qok`, `ok`, `k`, `yk` mají všechny jádro `k`, `qot`, `ot`, `t`, `yt` jádro `t`, šest kusů žádné; i při rovnoměrném výběru všech nastavení udělají čtyři jádra 32 % slov. Nerovnost je v seznamu kusů, ne v textu.
- **Přední a zadní kus na sebe v rukopisu vidí** (0,56 až 0,74 bitu); v podobě B je posouvá předchozí slovo, takže by neměly mít nic společného. V tomto běhu to změřeno není.

Podoba A je stroj P4 ve skupině (d) (tam jsou k ní míry archu), podoba B s návratem do klidu na začátku řádku je O2 ve skupině (c).

**Verdikt: nedává smysl.** A píše v pořadí řeči; B sedí na čtyřech mírách, ale slovník má asi čtyřikrát menší a skoro bez jednorázových slov. Pevné krokování po slově, které řídí aspoň polovinu slov, je navíc vyloučené měřením: hledání period kol v rukopisu žádnou periodu od 2 do 40 nenašlo a zasazené kolo s 4 až 17 polohami najde pokaždé (`docs/pozorovani/periody_kol.md`).

### M7b. Hranol s navlečenými kroužky

![hranol s deseti kroužky v klidu, zápis slova AQUA ve dvou podobách krok za krokem a výsledek s delší větou](../../images/mechanismus/m7b_hranol.svg)

**Z čeho vychází.** Slovo jde rozložit na deset míst a na každém stojí jedna z mála možností nebo nic (`scripts/archive/analysis/slot_rings.py`, `data/results/2026-10-02_slot_rings/slot_rings_run.txt`, `docs/pozorovani/krouzky.md`); do rozkladu padne 69 až 78 % slov. Počet stran kroužku je počet možností nad 2 % slov, proto jen velikosti 2, 3 a 6.

| místo | strany kroužku | nic: ruka 1 / 2 / 3 | při počítání se točí |
|---|---|---|---|
| začátek | nic, `o`, `qo`, `d`, `y`, `s` | 45 / 36 / 42 % | 1. |
| lavice | nic, `ch`, `sh` | 70 / 75 / 75 % | 7. |
| vysoký znak | nic, `k`, `t`, `p`, `cth`, `ckh` | 58 / 50 / 47 % | 4. |
| lavice 2 | nic, `ch` | 88 / 93 / 92 % | 10. |
| počet `e` | nic, `e`, `ee` | 78 / 61 / 59 % | 6. |
| a/o | nic, `a`, `o` | 35 / 58 / 47 % | 3. |
| počet `i` | nic, `ii`, `i` | 84 / 84 / 79 % | 9. |
| `d` | nic, `d` | 94 / 71 / 78 % | 8. |
| koncový znak | nic, `l`, `n`, `r`, `s`, `m` | 40 / 50 / 46 % | 2. |
| `y` | nic, `y` | 71 / 53 / 59 % | 5. |

**Pomůcka.** Dřevěná tyčka a deset kroužků ze dřeva nebo kosti (šestiboké, trojboké, destička), strany popsané inkoustem; deset pohyblivých částí, k tomu list se seznamem. Nastavení je 139 968.

**Vstup.** Slabika, ve dvou podobách. **a, slabika jako číslo:** slabiky stojí v seznamu od nejčastější a u každé je nastavení kroužků napočítané jako na počítadle (nejrychlejší je začátek, pak podle posledního sloupce tabulky); vynechají se nastavení, která píšou nic nebo dvojznačné slovo (3 976). **b, slabika po kusech:** začátek nastaví čtyři přední kroužky (210 nastavení), samohlásky tři počty (26), konec tři zadní (24); latinský herbář se na ně vejde z 100, 99,9 a 99,99 %.

**Stav.** Žádný; táž slabika vyjde vždy stejně.

**Krok.**
1. Rozděl slovo na slabiky (v b ještě slabiku na začátek, samohlásky a konec).
2. Najdi slabiku (v b každý kus) v seznamu.
3. Otoč kroužky do nastavení ze seznamu; od minulého slova se v průměru otáčí 2,7 (a) nebo 3,6 (b) kroužku.
4. Opiš strany obrácené k sobě zleva doprava a vynech prázdné.

**Příklad** (`scripts/archive/machine_prism.py examples`, seznamy z latinského herbáře):

```
a, slabika jako číslo
  a      2. v seznamu              začátek na qo                            qo
  qua    65. v seznamu             a/o na a, koncový znak na m              am
b, slabika po kusech
  a      začátek nic 1., samohlásky a 3., konec nic 1.     počet e na e     e
  qua    začátek q 14., samohlásky ua 9., konec nic 1.     o, t, ii         otii

aqua vite bis in die
  a   qo am sal r sta s dtan          zpět: a qua vi te bis in die
  b   e otii yko oa skon or yaii      zpět: a qua vi te bis in die
AQUA se seznamy z jiného textu (Legenda aurea):  a  dn sks    b  e skeeii
```

**Co vyrobí.** Krátká slova, která všechna padnou do rozkladu na deset míst; v podobě a pro nejčastější slabiky jednoznakové a dvouznakové kousky (`o`, `qo`, `d`, `y`, `s`, `l`, `ol`). Zpět podoba a vždy, podoba b u mediánu 98,3 % slov (48 slov jde napsat dvojím způsobem).

**Co změřeno** (50 textů psaných latinkou, mediány; `scripts/archive/machine_prism.py`, `data/results/2026-10-03_machine_prism/machine_prism_run.txt`):

| | a, číslo | b, po kusech | rukopis |
|---|---|---|---|
| fakta z 21 | 4 (nejvíc 7) | 4 (nejvíc 9) | |
| návaznost slov | 0,939 | 0,863 | 0,005 |
| návaznost jader | 0,028 | 0,317 | 0,000 až 0,003 |
| koncovka → jádro | 0,048 | 0,168 | 0,030 až 0,082 |
| místo v řádku → koncovka | 0,000 | 0,000 | 0,026 (A), 0,045 (B) |
| čtyři jádra | 61 % | 40 % | 45 až 53 % |
| doloženo v B | 55 % | 28 % | |
| délka | 0,97 | 1,25 | |
| různých slov na 10 000 / 20 000 | 838 / 1 114 | 810 / 1 062 | 2 378 (A) a 1 807 (B) / 3 290 (B) |
| z nich jen jednou | 32 % | 30 % | 65 až 68 % |
| nic na místě: začátek / lavice / vysoký znak | 13 / 100 / 71 % | 21 / 99 / 57 % | 36 až 45 / 70 až 75 / 47 až 58 % |
| nic na místě: počet `e` / a/o / počet `i` | 100 / 59 / 100 % | 56 / 26 / 92 % | 59 až 78 / 35 až 58 / 79 až 84 % |
| nic na místě: `d` / koncový znak / `y` | 100 / 26 / 97 % | 99 / 60 / 94 % | 71 až 94 / 40 až 50 / 53 až 71 % |
| nejsilnější vazba dvou předních / dvou zadních míst | 0,004 / 0,014 | 0,017 / 0,037 | 0,36 až 0,40 / 0,59 až 0,66 |
| bitů na slovo (kdyby místa byla volná) | 7,9 (8,1) | 7,9 (9,7) | 7,8 až 8,5 (12,5 až 13,1) |

Vazba je počet bitů, které dvě místa téhož slova sdílejí nad tímtéž po zamíchání druhého místa mezi slovy stránky (u šifry bloku po 300). Kontrola na ruce 2: místa zamíchaná každé zvlášť dají 0,000 až 0,001; slova z volných kroužků s podíly ruky 2 taky; zasazené pravidlo „`y` stojí právě tehdy, když je koncový znak v klidu“ dá vazbu 1,000 jen u té dvojice.

- **Pořadí řeči je vidět** (0,86 až 0,94 bitu), víc než u kterékoli šifry v rodině.
- **Místa slova jsou skoro nezávislá:** nejsilnější vazba 0,04 (a) a 0,14 (b), v rukopisu 0,59 až 0,66.
- **Točí se jiné kroužky:** latinský text vystačí se čtyřmi pěti nejrychlejšími, lavice, `e`, `d`, `i` a `y` v podobě a skoro nevyjdou z klidu. Shoda v bitech na slovo (7,9) jen opakuje, co nesou slabiky latiny.

**Verdikt: nedává smysl.** Každý kroužek nese svou část vstupu, takže místa slova vyjdou nezávislá, kdežto rukopis je má svázaná tak, že zadní místa se chovají jako jeden kus o patnácti až sedmnácti polohách, tedy kotouč z M7.

## (b) Šifry nad řadou značek (M8 až M11, F1 až F3)

Na třech místech rukopisu vypadá, že si písař zapsal řadu značek s pevným pořadím: sloupec před řádky f49v (`p o r y e ɔ` třikrát), kruh sedmnácti značek na f57v (`o l d r v x k m p @169 t r @170 @171 y c @172` čtyřikrát dokola) a sloupce na f66r. Všechna tři místa jsou rozebraná v `docs/pozorovani/rada_znacek.md`, f57v jako nákres kotoučů v `docs/pozorovani/f57v_nakres_kotoucu.md`. Tady jsou stroje, které řadu používají jako nastavení, a test T5.

**Společné pro M8 až M11.**

- **Abeceda o 17 písmenech**, jedno pod každou značkou: A B C D E F G I L M N O P R S T U (K a Q se píšou C, V a W jako U, J a Y jako I, X a Z jako S, H se nepíše).
- **Slovo zápisu jsou dvě písmena vstupu.** První dá přední kus, druhé zadní kus. Kusy jsou skutečné: sedmnáct předních (`ch qok ok ∅ k s chckh yk lch lk olk qo qokch okch kch ol r`) a sedmnáct zadních (`dy y ain ar al ol l r or am n o s d ary aly ody`), vybrané z nejčastějších kusů [podoby B](../../RUKOPIS.md#dve-podoby-textu-a-a-b) tak, aby každé složené slovo šlo rozložit jedním způsobem. Ze 867 slov, která kusy s nula až dvěma `e` složí, jich 421 v podobě B stojí.
- **Počítadlo `e`** se píše z hlavy mezi kusy a říká, kde končí slovo vstupu: žádné `e` = tady nekončí, `e` = končí za dvojicí, `ee` = končí mezi oběma písmeny, `eee` = druhé písmeno je výplň.
- **Rozložení je vymyšlené.** Ze stránek je jen řada značek, její pořadí a to, kde se opakuje. V obrázcích je rozložení zvolené tak, aby AQUA dalo čitelná slova; v měření dostane nejčastější písmeno textu nejčastější kus.

Obrázky a příklady počítá `scripts/archive/mark_figures.py`, měření `scripts/archive/cipher_marks.py`, výpis `data/results/2026-10-03_cipher_marks/cipher_marks_run.txt` (63 textů, jeden z každé jazykové skupiny, 20 000 slov z každého, mediány). Ukázky jsou na větě `AQUA VITAE BIS IN DIE`; zpět se čtou jako `ACUA UITAE BIS IN DIE`.

### M8. Kolo se čtyřmi zastávkami, přepíná vysoký znak

![kolo s řadou sedmnácti značek a otočným kotoučem se čtyřmi zastávkami k, t, p, f; zápis slova AQUA ve dvou polohách kotouče](../../images/mechanismus/m8_kolo_se_zastavkami.svg)

**Z čeho vychází.** Na f57v stojí řada čtyřikrát dokola, každé opakování nad jednou postavou. Tady jsou čtyři opakování čtyři polohy kotouče, tedy čtyři abecedy. Přepíná vysoký znak: rukopis má čtyři (`k`, `t`, `p`, `f`) a stojí skoro jen v předním kusu.

**Pomůcka.** Pevný kruh se sedmnácti značkami a písmeny a otočný kotouč s předními a zadními kusy a se čtyřmi zastávkami `k`, `t`, `p`, `f`. Dva kruhy pergamenu nebo tenkého dřeva na čepu, jedna pohyblivá část.

**Vstup.** Písmena po dvojicích.

**Stav.** Zastávka kotouče; řekne ji vysoký znak minulého slova, jehož podobu si písař zvolil.

**Krok.**
1. První písmeno najdi na pevném kruhu; pod ním je přední kus.
2. Druhé písmeno najdi na pevném kruhu; pod ním je zadní kus.
3. Mezi kusy napiš počítadlo `e`.
4. Má-li přední kus vysoký znak, napiš ho jako `k`, `t`, `p` nebo `f`, jak chceš, a kotouč otoč na tu zastávku.

**Příklad.** AQUA se píše A C U A. Kotouč stojí na `k`: AC dá `ok` a `al`, písař napíše vysoký znak jako `t`, tedy `otal`; kotouč se otočí na `t` a UA dá `okchey`. AQUA = `otal okchey`; s `k` v prvním slově `okal kedy`, s `p` `opal qoen`, s `f` `ofal qokcher`. Věta s vysokými znaky v pořadí t, k, p, k, f, t, k, k:

```
otal okchey pain qokn cheeary qofel otcheo qokam cheeey
```

**Co vyrobí.** Čtyři prosté záměny střídané po slovech podle volby písaře.

**Co změřeno.** Návaznost slov 0,419 (nejméně 0,061), jader 0,127, koncovka → jádro 0,147, čtyři jádra 32 % (čtyři abecedy rozprostřou častá písmena na víc kusů), různých slov 1 145, fakta 6 (nejvíc 10), délka 2,16.

**Verdikt: nedává smysl.** Přepínání srazí návaznost proti holé tabulce (0,957) na 0,419, do rukopisu chybějí dva řády; k tomu malý slovník a ploché jádra.

### M9. Posuvný pásek, značka před řádkem je jeho poloha

![pevný pásek se značkami a písmeny, pod ním posuvný pásek s kusy slova a šesti značkami ze sloupce f49v; zápis slova AQUA na začátku řádku](../../images/mechanismus/m9_pasek_radku.svg)

**Z čeho vychází.** Ze sloupce před řádky f49v (`p o r y e ɔ | k s | p o 2 y e ɔ | @164 | p o 2 y e ɔ | d y e k y`): šest značek se třikrát opakuje a u druhé až šesté stojí číslice 1 až 5. Tady je to šest poloh pomůcky. Jinde se značka píše jako první znak řádku, který se pod sebou skoro neopakuje (`docs/pozorovani/znacky_nastaveni.md`).

**Pomůcka.** Pevný pásek se sedmnácti značkami a písmeny a pod ním posuvný pásek s předními a zadními kusy a se šesti značkami `p o r y e ɔ` na okraji. Dva proužky pergamenu, užší provlečený zářezy v širším; jedna pohyblivá část.

**Vstup.** Písmena po dvojicích.

**Stav.** Poloha pásku 0 až 5; s novým řádkem o políčko dál, na začátku odstavce zpět na `p`.

**Krok.**
1. Na novém řádku posuň pásek a značku napiš jako první znak řádku (`ɔ` přepis nezná, píše se `s`).
2. Pod prvním písmenem je přední kus, pod druhým zadní kus.
3. Mezi kusy napiš počítadlo `e`.

**Příklad.** AQUA na začátku třetího řádku (pásek na `r`): `rolky kcheal`; se značkami `p`, `o`, `y`, `e`, `ɔ` `pokal kedy`, `okchd okeary`, `yokchody olked`, `echo okchey`, `srain cheody`. Věta jako začátek řádku se značkou `p` a se značkou `y`:

```
pokal kedy kain dy cheeary qokel qokeor okchain cheeey
yokchody olked olkor kchd qokeey ykedy yker olor qokeeeain
```

**Co vyrobí.** Znak navíc na začátku řádku, který se o řádek níž nikdy neopakuje, a uvnitř řádku jednu prostou záměnu.

**Co změřeno.** Návaznost slov 0,436 (nejméně 0,051), jader 0,098. Koncovka → jádro 0,068 je vada míry: zamíchání v blocích po 300 slovech přenese slova do řádků s jiným posunem; kontrola nad zamíchanými písmeny má −0,105. První znak řádku stojí o řádek níž znovu 0,00krát tolik, co dá náhoda (rukopis 0,38 v A a 0,68 v B), o dva řádky níž 1,33krát (rukopis 1,15 a 1,35); druhé číslo plyne z osmiřádkového odstavce a cyklu šesti značek. Různých slov 1 710 (díky značce přilepené k prvnímu slovu), čtyři jádra 35 %, fakta 7, délka 2,18.

**Verdikt: nedává smysl.** Píše v pořadí řeči a má malý slovník; jako pravidlo pro první znak řádku je nejblíž ze čtyř, ale pevný cyklus je přísnější než rukopis.

### M10. Kolo s ukazatelem: značky jako číslice, počítá se dál

![kolo s řadou sedmnácti značek a s kusy slova pod pevným ukazatelem; zápis slova AQUA po písmenech](../../images/mechanismus/m10_kolo_s_ukazatelem.svg)

**Z čeho vychází.** Řada na f57v je napsaná dokola; značky jsou číslice 1 až 17 a písmeno je počet kroků po kruhu od místa, kde se minule skončilo.

**Pomůcka.** Jedno kolo na čepu se třemi kruhy (značky, přední kusy, zadní kusy) a pevný ukazatel na podložce; jedna pohyblivá část.

**Vstup.** Písmena po dvojicích.

**Stav.** Značka, na které kolo stojí; na začátku řádku poslední značka řady (`@172`), jinak ta, u které skončil zadní kus minulého slova.

**Krok.**
1. První písmeno: otoč kolo o tolik značek, kolikáté je písmeno; pod ukazatelem čti přední kus.
2. Druhé písmeno: otoč dál; pod ukazatelem čti zadní kus.
3. Mezi kusy napiš počítadlo `e`. Kolo nevracej.

**Příklad.** Na začátku řádku: A o 1 krok (`ok`), C o 3 dál (`d`), slovo nekončí: `okd`; U o 17 (celé kolo, `okch`), A o 1 (`y`): `okchey`. AQUA = `okd okchey`; uprostřed řádku po slově na `r`, `p` nebo `y` `chain qokealy`, `lks qokcher`, `ary kcheal`. Věta, pod ní totéž bez otáčení (holá tabulka):

```
okd okchey chs lchs okeeal ykealy keor sody ykeeeol
okal kedy kain dy cheeary qokel qokeor okchain cheeey
```

**Co vyrobí.** Přední kus závislý na zadním kusu slova před ním; mělo schovat pořadí řeči.

**Co změřeno.** Návaznost slov 0,579 (nejméně 0,116), jader 0,201, koncovka → jádro 0,362 a zůstane i nad zamíchanými písmeny (0,144): stav je napsaný v textu. Čtyři jádra 28 %, různých slov 786, fakta 6, délka 2,21.

**Verdikt: nedává smysl.** Zadní kus se počítá od předního kusu téhož slova, takže slovo samo prozradí své druhé písmeno a s polohou kola i další přední kus; pořadí se neschová.

### M11. List s tabulkou 17 × 17 a sloupcem hesel

![list pergamenu s tabulkou 17 krát 17 nadepsanou značkami řady a se sloupcem sedmnácti hesel; zápis slova AQUA heslem i hláskováním](../../images/mechanismus/m11_tabulka_s_hesly.svg)

**Z čeho vychází.** Na f66r stojí vedle sloupce 34 značek sloupec 15 slov stavěných jako tabulka (`rary dary fary`, `sals salf saly`); slovo končí značkou, u které stojí, 4krát z 15. V prvním a třetím prstenci f57v stojí značky po dvou nebo třech a za nimi slovo. Tady je to list: tabulka, jejíž řádky a sloupce jsou značky řady, a sloupec hesel.

![sloupec značek a sloupec slov vedle textu na f66r](../../images/cisla/f66r_sloupec.jpg)

**Pomůcka.** Jeden list: tabulka 17 × 17 (řádek = první písmeno, sloupec = druhé, v políčku přední a zadní kus) a sedmnáct hesel, nejčastějších slov vstupu, každé se slovem ze sloupce f66r (`sals dary salf fary qotesy doly saiin qolsa raral`) nebo z prstenců f57v (`soefchees rkedam ofol daiir opaiin shkeal sher okeeod`). Nic se nehýbe.

**Vstup.** Slova; heslo celým slovem, ostatní po dvojicích písmen.

**Stav.** Žádný.

**Krok.**
1. Je slovo mezi hesly? Napiš slovo, které u něj stojí.
2. Jinak opiš políčka pro dvojice písmen a mezi kusy vlož počítadlo `e`; liché písmeno doplň výplní (`eee`).

**Příklad.** V latinském herbáři je *aqua* dvanácté nejčastější slovo a stojí u něj `ofol`; hláskováno by bylo `okal kedy`. Hesla v obrázku: *et* `sals`, *in* `dary`, *est* `salf`, *cum* `fary`, *de* `qotesy`, *contra* `doly`, *ex* `saiin`, *ad* `qolsa`, *vel* `raral`, *eius* `soefchees`, *quod* `rkedam`, *aqua* `ofol`, *alii* `daiir`, *etiam* `opaiin`, *valet* `shkeal`, *si* `sher`, *per* `okeeod`. Věta, pod ní s listem, kde *aqua* a *in* mezi hesly nejsou:

```
ofol kain dy cheeary qokel dary okchain cheeey
okal kedy kain dy cheeary qokel qokeor okchain cheeey
```

**Co vyrobí.** Sedmnáct stálých častých slov a zbytek jako holá tabulka.

**Co změřeno.** Návaznost slov 0,922 (nejméně 0,370), jader 0,368, koncovka → jádro 0,415, čtyři jádra 41 %, různých slov 532, fakta 7 (nejvíc 11), délka 2,11.

**Verdikt: nedává smysl.** Bez stavu padá jako holá tabulka; hesla zkrátí zápis, pořadí řeči neschovají.

### Šifry nad řadou sedmnácti: srovnání

Holá tabulka je list 17 × 17 bez hesel a bez stavu, ze kterého M8 až M11 vycházejí. Kontroly (na každém třetím textu, 21 textů) běží nad písmeny téhož textu v náhodném pořadí.

| šifra | textů | fakta z 21 | návaznost slov | návaznost jader | koncovka → jádro | čtyři jádra | různých slov na 20 000 | doloženo v B | délka |
|---|---|---|---|---|---|---|---|---|---|
| holá tabulka 17 × 17 | 63 | 8 | 0,957 | 0,258 | 0,454 | 46 % | 518 | 71 % | 2,11 |
| M8 kolo se zastávkami | 63 | 6 | 0,419 | 0,127 | 0,147 | 32 % | 1 145 | 58 % | 2,16 |
| M9 posuvný pásek | 63 | 7 | 0,436 | 0,098 | 0,068 (vada míry) | 35 % | 1 710 | 56 % | 2,18 |
| M10 kolo s ukazatelem | 63 | 6 | 0,579 | 0,201 | 0,362 | 28 % | 786 | 55 % | 2,21 |
| M11 list s hesly | 63 | 7 | 0,922 | 0,368 | 0,415 | 41 % | 532 | 64 % | 2,11 |
| holá tabulka bez počítadla `e` | 21 | 8 | 0,626 | 0,120 | 0,279 | 64 % | 258 | 81 % | 1,78 |
| kontrola: holá tabulka / M8 / M9 / M10 / M11, zamíchaná písmena | 21 | 9 / 8 / 7 / 8 / 10 | 0,000 až 0,003 | 0,001 až 0,016 | 0,012 / 0,008 / −0,105 / 0,144 / 0,017 | 27 až 46 % | 859 / 1 299 / 2 147 / 866 / 891 | 55 až 69 % | 2,13 až 2,23 |
| **rukopis** | | | 0,005 | 0,000 až 0,003 | 0,030 až 0,082 | 45 až 53 % | 3 290 (B) | | |

- **Všechny čtyři píšou v pořadí řeči** (0,42 až 0,92). Čtyři nebo šest poloh nestačí; M10 má stav po slově, ale slovo prozradí své druhé písmeno.
- **Slovník je malý:** dvě písmena a počítadlo dají nejvýš 1 156 slov; víc vyjde jen díky přidaným znakům (vysoký znak ve čtyřech podobách u M8, značka řádku u M9). Podíl jednorázových slov nesplní žádná šifra na žádném textu.
- **Počítadlo `e` přidá pořadí:** konce slov jdou v řeči pravidelně (s ním 0,957, bez něj 0,626). Bez počítadla je zápis kratší (1,78) a čtyři jádra 64 %.
- **Čtyři jádra v pásmu má jen holá tabulka (46 %),** a to rozložením: nejčastější písmena dostala nejčastější přední kusy. Každý stav, který písmena rozhází, podíl srazí.
- **Délka 2,1 až 2,2** je nad hranicí; za větší část může počítadlo.
- **Kontroly:** nad zamíchanými písmeny šifry splní 7 až 10 faktů, víc než nad skutečným textem; počet faktů tedy neříká, jestli za zápisem je text. U M10 zůstane koncovka → jádro i bez jazyka (0,144): je to stopa pomůcky.

Meze: kusy a jejich počet jsou z podoby B a rozložení pod značkami nastavené podle četnosti písmen, což pomáhá u čtyř jader a škodí u návaznosti. Pořadí řeči ani malý slovník jiné rozložení nespraví, protože plynou z toho, že slovo jsou dvě písmena.

### F1 až F3. Tři pomůcky postavené doslova podle f57v

Stránka f57v vypadá jako nákres kotouče (kružnice z jednoho vpichu po stejném kroku, řada sedmnácti čtyřikrát nad čtyřmi postavami); rozbor stránky je v `docs/pozorovani/f57v_nakres_kotoucu.md` (skript `scripts/archive/analysis/f57v_device.py`, výpis `data/results/2026-10-03_f57v_device/f57v_device_run.txt`). Tři pomůcky berou ze stránky doslova, co nabízí. Abeceda vstupu je doplněná: sedmnáct značek je sedmnáct písmen latinky podle abecedy (`A B C D E F G I L M N O P R S T U`; H vynechané, Q a K jako C, X a Z jako S, Y a J jako I, V jako U); ze stránky je jen pořadí značek, čtvrtý prstenec a položky. Jiné pořadí písmen změní jen to, které písmeno vyjde; počet přečtených znaků a zásoba znaků na tom nezávisí. [Síto](../archiv/EXPERIMENTY_do_2026-10-29.md#sito-faktu) z rodiny šifer na ně spuštěné není: všechny tři padají dřív, na zásobě znaků.

#### F1. Kotouč se sedmnácti značkami

![Kotouč sedmnácti značek druhého prstence f57v otočný proti pevnému kruhu sedmnácti písmen; zápis slova AQUA ve čtyřech krocích a jiné nastavení](../../images/stroje/f57v_01_kotouc_sedmnact.svg)

**Z čeho vychází.** Řada sedmnácti značek je jediná věc na stránce, která vypadá jako stupnice; čtyři opakování nad postavami jsou čtyři nastavení.

**Pomůcka.** Pevný kruh se 17 písmeny a otočný kotouč se 17 značkami v pořadí řady; dva kruhy pergamenu na čepu, jedna pohyblivá část.

**Vstup.** Písmena latinky.

**Stav.** Pootočení kotouče 0 až 16; kolik, stránka neříká.

**Krok.**
1. Nastav kotouč (pro celý text, nebo podle postavy).
2. Najdi písmeno na pevném kruhu.
3. Opiš značku, která stojí pod ním.

**Příklad.**

```
nastavení 0: A=o B=l C=d D=r E=v F=x G=k I=m L=p M=‹169› N=t O=r2 P=‹170› R=‹171› S=y T=c U=‹172›
AQUA -> A C U A -> o d ‹172› o
nastavení 4: AQUA -> v k r v
'aqua vitae est medicina omnium infirmitatum' (nastavení 0) ->
  o d ‹172› o . ‹172› m c o v . v y c . ‹169› v r m d m t o . r2 ‹169› t m ‹172› ‹169› . m t x m ‹171› ‹169› m c o c ‹172› ‹169›
```

Zpět na textu rukopisu (nastavení 0; `r` čteno jako D; tečka je znak, který na kotouči není):

```
f1r.1   fachys ykal ar ataiin shol shory cthres y kor sholdy
        L··S· SG·B ·D ·N··· ·AB ·ADS ·D·· S GAD ·ABCS
f58r.1  kor cholfy shofchy otoralchy chofchol sholy otaly dal m
        GAD ·ABLS ·AL·S ANAD·B·S ·AL·AB ·ABS AN·BS C·B I
```

**Co vyrobí.** Jednu značku na písmeno, slova stejně dlouhá jako latinská a plná vzácných znaků.

**Co změřeno.** Celý text rukopisu přečtený zpět: přečtených znaků 55 % (latina a italština 100 %), slov celých 11 %, různých písmen 12 ze 17, nejčastější A 27 %, 7 písmen pod 0,1 %. Vzdálenost seřazených četností od latiny 0,32 (dvě půlky latiny 0,01, latina proti italštině 0,05, proti rovnoměrnému 0,24).

**Verdikt: nedává smysl.** Polovina znaků rukopisu na kotouči není a sedm značek kotouče (`v x c` a čtyři vzácné tvary) v textu skoro nestojí; jazyk o sedmnácti písmenech by každé psal aspoň v 0,8 %.

#### F2. Druhý prstenec proti čtvrtému, jak stojí na stránce

![Tři mezikruží: písmena, značky druhého prstence a pod každou značkou to, co na stránce stojí ve čtvrtém prstenci; zápis slova AQUA a třetí čtvrtina](../../images/stroje/f57v_02_dva_kotouce.svg)

**Z čeho vychází.** Druhý a čtvrtý prstenec mají tutéž zásobu značek (24 z 28). Čtou se doslova jako dva kotouče v nakreslené poloze: pod každou značkou řady se odečte, co stojí ve čtvrtém prstenci na stejném úhlu. Nastavení je čtvrtina (postava).

**Pomůcka.** Tři kruhy pergamenu na čepu (písmena, značky, čtvrtý prstenec), dvě pohyblivé části.

**Vstup.** Písmena. **Stav.** Čtvrtina 1 až 4.

**Krok.**
1. Vyber čtvrtinu.
2. Písmeno → značka řady (jako F1).
3. Opiš, co stojí pod značkou ve čtvrtém prstenci.

**Příklad.**

```
čtvrtina 1: o>v l>l d>r r>r v>m x>m k>aiin m>aiin p>aiin ‹169›>d t>‹170› r2>c ‹170›>f ‹171›>s y>y c>l ‹172›>l   (11 různých výstupů)
čtvrtina 3: o>s l>s d>d r>y v>y x>dar k>dar m>dar p..‹170›>teodar ‹171›..‹172›>otodal   (6)
AQUA: čtvrtina 1 -> v r l v; čtvrtina 2 -> k x l k; čtvrtina 3 -> s d otodal s; čtvrtina 4 -> otodal sheky o otodal
'aqua vitae est medicina omnium infirmitatum' (čtvrtina 1) ->
  v r l v . l aiin l v m . m y l . d m r aiin r aiin ‹170› v . c d ‹170› aiin l d . aiin ‹170› m aiin s d aiin l v l l d
```

**Co vyrobí.** Jednotlivé znaky a ve druhé polovině kruhu celá slova; různá písmena dají totéž (`teodar` = L, M, N, O nebo P).

**Co změřeno.** Zpět na celém textu je výstupem 31, 43, 20 a 21 % znaků (čtvrtiny 1 až 4), jako celé slovo 1 až 4 % slov. Čtvrtina 1 čte 32 % znaků, 9 písmen ze 17, vzdálenost od latiny 0,50.

**Verdikt: nedává smysl.** Převod nejde přečíst zpět (17 značek, 6 až 11 výstupů) a z textu rukopisu přečte třetinu znaků.

#### F3. Tabulka položek

![Tabulka skupin značek z prvního a třetího prstence se slovy, sloupec pro každý prstenec; zápis AQUA: AQ se najde, UA v tabulce chybí](../../images/stroje/f57v_03_tabulka_polozek.svg)

**Z čeho vychází.** Položky „značky + slovo“ v prvním a třetím prstenci jako kódová kniha: skupina značek (písmena) → slovo, sloupec = prstenec = nastavení.

**Pomůcka.** Jeden list, žádný pohyblivý díl. **Vstup.** Písmena po dvou. **Stav.** Sloupec.

**Krok.**
1. Rozděl slovo na dvojice písmen.
2. Každé písmeno → značka řady.
3. Najdi řádek se skupinou značek a opiš slovo ze zvoleného sloupce.

**Příklad.** AQUA → AC UA → `[o d] [‹172› o]` → sloupec 3. prstence `okeeod` + chybí, sloupec 1. prstence `soefchees` + chybí. Z 21 kusů delší věty tabulka zapíše dva:

```
'aqua vitae est medicina omnium infirmitatum', sloupec 1. prstence ->
  soefchees [UA?] . [UI?] [TA?] saly . [ES?] [T?] . [ME?] [DI?] [CI?] [NA?] . [OM?] [NI?] [UM?] . [IN?] [FI?] [RM?] [IT?] [AT?] [UM?]
```

**Co vyrobí.** Slovo na dvojici písmen jen pro šest dvojic (AC, AG, BA, LA, ED, EO) a pět písmen.

**Co změřeno.** V latinském textu je v tabulce 5,8 % dvojic písmen, v italském 9,1 %. Zpět tvoří slova tabulky 4,3 % slov rukopisu, z toho 3,7 % `daiin` a `aiin`. Slova položek nejsou častěji slova textu než jiná slova kruhů (53 % proti 54 %).

**Verdikt: nedává smysl.** Většinu dvojic písmen nezapíše; jako výčet „značka a slovo“ obstojí, ale pravidlo v něm není.

**Varianta: značky jako čísla poloh dvou kotoučů s kusy slova.** První značka je poloha předního kusu, druhá zadního (přiřazení podle četnosti, stránka ho neukazuje). Z textu se přečte 57 % slov jako dvě písmena, seřazené četnosti předních „písmen“ jsou od latiny 0,09 a zadních 0,14, přední a zadní sdílejí 0,65 bitu (latinská dvojice písmen 0,67). Je to ale vlastnost slov rukopisu (M7), ne stránky: stránka spojení značky s kusem nedává a dvě písmena na slovo o pěti znacích jsou zápis 2,5krát delší než vstup.

### Test T5: vede klíč řádku na f49v někam?

> !! **Řada značek jako klíč řádku nikam nevede.** Značka na okraji neříká nic o slovech svého řádku ani na f49v, ani obecně na začátku řádků, a všechny tři stroje, které klíč řádku používají (M9, O1, O8), nechávají stopy, které rukopis nemá. Otevřené zůstává jen to, proč tam značky jsou (`docs/pozorovani/rada_znacek.md`).

![f49v, horní polovina sloupce: vlevo bledé číslice 1 až 5, vedle nich sloupec znaků, vpravo text](../../images/cisla/f49v_sloupec_nahore.jpg)

![f57v, kruhy; druhý prstenec zvenku je řada jednotlivých znaků](../../images/cisla/f57v_kruhy.jpg)

**Co se testuje.** Na f49v stojí před každým z 26 řádků jeden znak (FAKTA E18, `docs/pozorovani/cisla.md`). Mechanismus s nastavením po řádcích čeká, že řádky pod stejným znakem jsou si bližší (společná jádra, profil koncovek, první slovo řádku); bez nastavení nic. Totéž na f66r a f76r.

**Výsledek.**

1. **Řádky pod stejným znakem** (`data/results/2026-10-02_todo_mechanism/todo_mechanism_run.txt`, oddíl t5). Na f49v mají o něco podobnější profil koncovek (0,537 proti 0,463, p 0,07); jádra (p 0,25) ani první slovo (p 0,62) ne. Test má na 26 řádcích malou sílu: zasazený vliv znaku vidí s jistotou, jen když určuje aspoň polovinu slov řádku. Na f76r nic (p 0,99 a 0,89); na f66r znaky s řádky spárovat nejde (34 znaků vedle 20 řádků).
2. **Je sloupec písmeno ze začátku řádku, napsané stranou?** (`scripts/archive/analysis/margin_key.py`, `data/results/2026-10-02_margin_key/margin_key_run.txt`). Řádky f49v začínají na `y`, `d` nebo `s` jen ve 12 % (stránky téže ruky medián 38 %, níž jen 5 z 88), přísnější míra rozdíl neukazuje (46 % proti 47 %).
3. **Říká značka něco o obsahu řádku?** (`scripts/archive/analysis/column_f49v.py`, `data/results/2026-10-02_column_f49v/column_f49v_run.txt`). Nic: nejlepší shoda (`oke` v prvním slově 4 z 5 řádků pod `y`) vyjde stejně silná i při zamíchaných značkách v 600 z 5 000 případů.
4. **Značka jako konec předchozího slova** pro první slovo řádku: neplatí, test měl sílu 59 až 93 % (`docs/pozorovani/dluzne_testy.md`, test 1).
5. **Řádky rukopisu podle prvního písmene** se za prvním slovem neliší (skupina c, „Řádky podle prvního písmene“).
6. **Tvary značek** sloupce proti kruhu f57v na skenu ve dvojnásobném rozlišení: `e` ani oblouček v řadě sedmnácti nejsou (`docs/pozorovani/skeny_dluhy.md`).

![značky e a ɔ ze sloupce f49v proti místům kruhu f57v a sloupci f66r](../../images/cisla/sloupec_kruh_e_obloucek.jpg)

Sloupec po sloučení `f` = `p` a `@192;` = `r` je řada `p o r y e ɔ` třikrát přesně, s vložkou `k s`, jedním vzácným znakem a zbytkem `d y e k y`; cykly nehledí na hranice odstavců. Arabské číslice 1 až 5 stojí u `o r y e ɔ`, `p` číslo nemá: kdo je připsal, četl řadu jako značku `p` a pět očíslovaných míst.

| stroj na klíč řádku | jak klíčuje | co by v textu nechal | rukopis | verdikt |
|---|---|---|---|---|
| M9 posuvný pásek | značka = posun pásku, píše se jako první znak řádku | týž znak o dva řádky níž 1,33krát, o řádek níž nikdy | 1,15 a 1,35; 0,38 a 0,68 | nedává smysl |
| O1 značka řádku nastaví kotouč | písmeno na začátku řádku nastaví kotouč koncovek | značka → koncovky řádku 0,158 bitu | −0,007 až 0,003 | nedává smysl |
| O8 počítadlo řádků | první znak řádku je číslo řádku v cyklu | směr 51 sd, pevný kruh 77 % | 2,0 až 5,8 sd, 26 až 31 % | nedává smysl |

## (c) Stroje z okrajů řádku a řetězu (O1 až O10)

> !! **Řádek ani odstavec nic nenastavují.** Značka před řádkem, vysoký znak odstavce, počet slov ani tvar posledního slova neříkají o slovech řádku nic měřitelného (nejvýš 0,003 bitu; stroj, který tak klíčuje, dá 0,09 až 0,20). Nastavuje se jednou za [arch](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b), a to oba konce slova. Mezi slovy jde řetěz dlouhý jeden článek, který se na konci řádku přetrhne. Písmeno na začátku řádku je předpona vybraná podle začátku slova, ne nastavení. Z deseti strojů obstojí jen dva postavené na řetězu s dorazem a návratu do klidu (O2, O10): jako jediné schovají pořadí řeči (0,007 a 0,010), slovník ale mají malý (987 a 1 359 různých slov proti 3 290).

Skript `scripts/archive/machines_edges.py`, výpis `data/results/2026-10-03_machines_edges/machines_edges_run.txt`, mezivýsledky ve `data/results/2026-10-03_machines_edges/`. Čísla jsou bity nad zamícháním, [ruce 1 / 2 / 3](../../PISARI.md), odstavcový text (ruka 1 10 481 slov ve 27 arších, ruka 2 10 806 v 11, ruka 3 11 703 v 8).

### Co se jak často otáčí: žebřík (změřeno)

Pro každou část slova: kolik bitů o ní říká arch, stránka uvnitř archu, odstavec uvnitř stránky, řádek uvnitř odstavce a sousední slovo v řádku (jen slova uvnitř řádku), každý stupeň nad slovy zamíchanými uvnitř nadřazené jednotky; vedle toho místo v řádku (první, uvnitř, poslední). Části: začátek (`qo`, `o`, `q`, `d`, `y`, `s` nebo nic), přední kus, počet `e`, zadní kus podle `scripts/archive/analysis/slot_rings.py` (slova mimo vzor, 22 až 31 %, se u nich nepočítají), první a poslední znak u všech slov.

| část | arch | stránka | odstavec | řádek | soused | místo v řádku |
|---|---|---|---|---|---|---|
| začátek | 0,061 / 0,071 / 0,019 | 0,028 / 0,021 / 0,017 | 0,006 / 0,019 / 0,025 | −0,002 / −0,015 / 0,016 | 0,004 / 0,020 / 0,007 | 0,046 / 0,050 / 0,092 |
| přední kus | 0,156 / 0,143 / 0,087 | 0,050 / 0,052 / 0,038 | 0,024 / 0,043 / 0,070 | 0,011 / 0,000 / 0,025 | 0,094 / 0,179 / 0,162 | 0,123 / 0,118 / 0,151 |
| počet `e` | 0,094 / 0,039 / 0,034 | 0,015 / 0,018 / 0,017 | 0,007 / 0,017 / 0,022 | 0,014 / 0,016 / 0,011 | 0,008 / −0,002 / 0,011 | 0,012 / 0,010 / 0,010 |
| zadní kus | 0,126 / 0,131 / 0,120 | 0,067 / 0,050 / 0,046 | 0,029 / 0,046 / 0,067 | 0,018 / 0,015 / 0,016 | 0,026 / 0,044 / 0,072 | 0,075 / 0,082 / 0,090 |
| první znak | 0,105 / 0,103 / 0,050 | 0,042 / 0,032 / 0,034 | 0,012 / 0,018 / 0,042 | 0,027 / 0,007 / 0,025 | 0,043 / 0,061 / 0,057 | 0,086 / 0,115 / 0,153 |
| poslední znak | 0,073 / 0,061 / 0,035 | 0,046 / 0,017 / 0,020 | 0,013 / 0,022 / 0,027 | 0,020 / 0,000 / 0,005 | 0,000 / 0,006 / 0,015 | 0,056 / 0,043 / 0,072 |

Kontrola (ruka 2, zadní kus nahrazený vymyšlenou hodnotou o osmi možnostech): slova zamíchaná přes ruku dají všude −0,003 až 0,008; jedna hodnota na arch se ukáže jen na archu (0,271), jedna na řádek na řádku (0,228), hodnota opsaná ze souseda na sousedovi (0,271) i na řádku (0,293), vlastní hodnota na začátku řádku jen v místě v řádku (0,113). Řetěz se tedy ukáže i na úrovni řádku, opačně ne: malé číslo u řádku v rukopisu je opravdu malé.

- **Nejvíc se mění po arších** a hýbe oběma konci slova (zadní kus 0,12 až 0,13, přední 0,09 až 0,16). Stránka uvnitř archu nese 0,015 až 0,067, odstavec u ruky 3 skoro tolik co stránka.
- **Řádek uvnitř odstavce nejvýš 0,027:** řádek nic nenastavuje.
- **Sousední slovo** říká o předním kusu 0,09 až 0,18 bitu, o zadním 0,03 až 0,07, o počtu `e` nic: jeden článek řetězu nastaví hlavně začátek dalšího slova.

### Paměť řetězu a šev (změřeno)

| část | n+1 | n+2 | n+3 | přes zlom řádku | první slovo pod prvním | poslední pod posledním |
|---|---|---|---|---|---|---|
| začátek | 0,005 / 0,021 / 0,006 | −0,002 / 0,011 / 0,004 | 0,001 / −0,008 / 0,008 | 0,001 / −0,001 / 0,014 | 0,142 / 0,095 / 0,014 | −0,037 / −0,026 / −0,033 |
| přední kus | 0,089 / 0,177 / 0,163 | 0,005 / −0,006 / −0,010 | −0,020 / 0,009 / −0,004 | 0,016 / 0,024 / −0,008 | −0,013 / 0,139 / 0,006 | −0,104 / −0,039 / −0,050 |
| počet `e` | 0,007 / −0,002 / 0,011 | −0,005 / 0,001 / 0,004 | −0,003 / 0,001 / −0,001 | −0,003 / 0,005 / 0,010 | −0,022 / 0,022 / 0,006 | −0,008 / −0,004 / 0,001 |
| zadní kus | 0,027 / 0,046 / 0,072 | −0,001 / 0,011 / 0,002 | 0,006 / 0,004 / −0,005 | −0,010 / 0,018 / 0,004 | −0,045 / 0,008 / 0,006 | −0,127 / −0,072 / 0,047 |
| první znak | 0,042 / 0,063 / 0,056 | 0,005 / 0,004 / 0,011 | 0,001 / −0,002 / 0,005 | 0,003 / −0,008 / −0,008 | 0,147 / 0,124 / 0,034 | −0,056 / −0,002 / −0,020 |
| poslední znak | 0,002 / 0,007 / 0,014 | −0,001 / 0,000 / 0,002 | 0,002 / −0,001 / −0,003 | 0,004 / 0,006 / 0,003 | −0,055 / 0,010 / 0,000 | −0,053 / 0,009 / 0,006 |

| šev | uvnitř řádku | přes zlom řádku |
|---|---|---|
| poslední znak → první znak dalšího slova | 0,133 / 0,254 / 0,236 | −0,015 / −0,008 / 0,004 |
| poslední znak → začátek | 0,039 / 0,158 / 0,132 | −0,007 / −0,016 / 0,001 |
| zadní kus → začátek | 0,055 / 0,171 / 0,167 | 0,049 / −0,010 / −0,009 |
| zadní kus → přední kus | 0,140 / 0,250 / 0,253 | 0,006 / 0,008 / −0,002 |
| přední kus → přední kus | 0,065 / 0,161 / 0,150 | 0,031 / 0,013 / 0,004 |
| zadní kus → zadní kus | 0,029 / 0,024 / 0,059 | −0,012 / 0,018 / 0,009 |
| zadní kus → počet `e` | 0,001 / 0,012 / 0,019 | 0,002 / 0,028 / 0,027 |

Řetěz sahá o jedno slovo (n+2 kolem nuly) a přes zlom řádku nejde nic; stav pro další slovo se čte z konce právě napsaného slova. [Šev](../../VLASTNOSTI.md#sev-mezi-slovy) přes konec řádku je přerušený úplně i v dalších podobách cíle a písmeno navíc ho nenahrazuje (`docs/pozorovani/dluzne_testy.md`, test 3). Okrajových dvojic je kolem tisíce na ruku, sloupce u okrajů kolísají asi o ±0,05; kladné a stálé jsou jen první znak a začátek prvního slova pod sebou u rukou 1 a 2.

### Okraje řádku: první slovo, první slovo odstavce, poslední slovo (změřeno)

- **První slovo řádku** (od druhého řádku odstavce): prázdný začátek 18 / 18 / 14 % proti 50 / 39 / 45 %; písmeno navíc `y` 17 % proti 5 % (ruka 1), `s` 15 % proti 3 % (ruka 2), `d` 24 % a `y` 22 % proti 3 % (ruka 3). Přední kus se od vnitřku liší o 1,1 / 1,4 / 2,2 bitu, zadní o 0,2 / 0,2 / 0,3, počet `e` vůbec.
- **První slovo odstavce:** první znak `p` 40 / 53 / 57 %, `t` 22 / 20 / 24 %; zadní kus `ol` a `or` častěji, `y` méně.
- **Poslední slovo řádku:** bez `e` 90 / 79 / 78 % proti 75 / 60 / 57 %; končí `m` 10 / 14 / 23 % proti 2 / 1 / 1 %; začíná `d` 33 / 16 / 10 % proti 15 / 8 / 3 %. U ruky 1 ubývá `-l`, u rukou 2 a 3 `-r`. Do vzoru slova nepadne 33 / 41 / 49 % posledních slov proti 19 / 22 / 28 % uvnitř.
- **Rozmanitost:** z prvních 1 209 / 1 038 / 888 slov stojí na konci řádku 658 / 508 / 569 různých, uvnitř 579 / 463 / 488, na začátku 611 / 476 / 482; deset nejčastějších dělá na konci 23 / 16 / 12 %, uvnitř 21 / 23 / 16 %. Okrajová slova nejsou z krátkého seznamu.

### Nastavuje okrajové slovo řádek? (změřeno)

Kolik bitů říká část okrajového slova o částech všech slov uvnitř téhož řádku (nebo odstavce), uvnitř každé stránky zvlášť; značky se přehazují mezi řádky téže stránky a řádek zůstává celý.

| okrajová část → části řádku | začátek | přední kus | počet `e` | zadní kus | první znak | poslední znak |
|---|---|---|---|---|---|---|
| první znak řádku | 0,000 / −0,001 / 0,003 | 0,017 / 0,002 / 0,015 | −0,006 / −0,002 / 0,003 | 0,001 / −0,006 / 0,006 | 0,009 / −0,005 / 0,012 | −0,003 / 0,002 / 0,003 |
| začátek prvního slova | −0,006 / −0,002 / 0,005 | −0,001 / −0,009 / −0,006 | −0,003 / −0,002 / −0,004 | 0,001 / −0,013 / −0,014 | −0,010 / −0,008 / −0,001 | 0,001 / 0,000 / −0,007 |
| zadní kus posledního slova | −0,007 / −0,006 / 0,000 | −0,007 / 0,021 / −0,009 | 0,006 / 0,002 / −0,003 | 0,009 / −0,006 / 0,012 | −0,010 / 0,004 / −0,001 | 0,001 / 0,006 / 0,006 |
| poslední znak řádku | 0,002 / 0,005 / 0,002 | −0,003 / −0,003 / 0,007 | −0,002 / 0,000 / 0,001 | 0,017 / −0,002 / −0,002 | 0,005 / 0,001 / 0,001 | 0,016 / −0,002 / −0,001 |
| první znak odstavce | 0,002 / −0,002 / 0,000 | −0,006 / −0,020 / 0,002 | 0,000 / −0,001 / 0,003 | −0,005 / −0,009 / −0,001 | 0,003 / −0,005 / −0,003 | 0,002 / −0,006 / 0,001 |

Zamíchaný rukopis dá −0,005 až 0,010; stroje, které značkou klíčují, 0,141 (O8), 0,158 (O1) a 0,092 (O4), stroje bez klíče řádku −0,005 až 0,008. Míra značku umí najít a v rukopisu žádnou nenajde. Poslední znak řádku → počet slov v řádku: −0,005 / 0,014 / 0,049 (O9 dá 2,244). Starší verze míry, která míchala slova řádku místo značek, dávala 0,020 až 0,029 i strojům bez klíče, protože slova jednoho řádku jsou si podobná; platí jen čísla v tabulce.

### Řádky podle prvního písmene (změřeno)

Liší se slova v řádku podle toho, jakým písmenem řádek začíná? Řádky odstavcového textu (aspoň tři slova) jsou rozdělené podle prvního znaku; v každé skupině se počítá, jak často mají slova ZA prvním slovem nejčastější koncovky, jádra a začátky `qo-` a `o-`, proti všem řádkům téže ruky. Přerozdělení: první znaky se tisíckrát rozdají znovu mezi řádky téže stránky. Skript `scripts/archive/analysis/line_groups.py`, výpis `data/results/2026-10-03_line_groups/line_groups_run.txt`. Ruka 1:

```
     group  lines      -y    -dy   -edy  -aiin   -ain    -ol    -or    -al    -ar      -      k      t     ch     sh    qo-     o-  words
     all     1435     19%     6%     0%    11%     2%    14%     8%     3%     4%    17%     6%     4%     9%     4%     9%    15%    7.3
     y        211     18%     5%     0%    10%     2%    15%     9%     3%     4%    18%     7%     4%     9%     3%     8%    19%    6.9
     d        219     17%     6%     0%    11%     2%    15%     9%     3%     3%    19%     6%     3%    10%     4%     9%    16%    7.6
     s         86     18%     6%     0%    11%     2%    15%     7%     2%     4%    14%     7%     3%    11%     5%     8%    13%    7.2
     o        255     18%     5%     0%    13%     2%    14%     8%     3%     4%    19%     6%     4%    11%     4%     7%    16%    7.1
     q        201     21%     5%     0%    12%     2%    12%     8%     3%     4%    20%     6%     4%    11%     3%     9%    12%    7.0
     ch        70     18%     3%     0%    12%     3%    16%     9%     2%     3%    16%     5%     3%    14%     4%     6%     9%    6.5
     sh        96     19%     6%     0%    15%     2%    16%     7%     2%     4%    18%     4%     4%     9%     5%     8%    10%    6.8
     k, t     179     17%     7%     0%    10%     2%    13%     9%     4%     4%    14%     6%     4%     6%     6%    11%    18%    7.9
     p, f      92     24%     6%     0%    10%     1%    12%     7%     4%     6%    14%     2%     4%     5%     7%     9%    18%    7.9
     how much the groups differ from the rest: 5.878; first glyphs dealt again among the lines of the page: as much or more in 1 of 1000
```

Kontrola, kde písmeno opravdu posouvá koncovky slov za prvním slovem (tytéž řádky, koncovky posunuté klíčem podle prvního znaku): rozdíl 57,5 místo 5,9 a koncovky skupin jsou v tabulce vidět na první pohled (ve výpisu).

| stejně velký rozdíl při přerozdělení | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| všechny skupiny | 1 z 1 000 | 42 z 1 000 | 0 z 1 000 |
| bez řádků začínajících vysokým znakem (`p`, `f`, `k`, `t`) | 700 z 1 000 | 537 z 1 000 | 243 z 1 000 |
| jen `y`, `d`, `s`, `o` (písmeno navíc) | 697 z 1 000 | 524 z 1 000 | 252 z 1 000 |
| kontrola s klíčem podle prvního znaku | 0 z 1 000 | 0 z 1 000 | 0 z 1 000 |

Řádky se liší jen tehdy, když začínají vysokým znakem: řádky na `p`/`f` jsou hlavně první řádky odstavců a mají jiná jádra (méně `k` a `ch`) a o slovo víc (FAKTA E13). Řádky začínající písmenem navíc nebo `q`, `ch`, `sh` se neliší víc než náhodou. Měření se netýká prvního slova samotného (o tom další dva oddíly) ani vlivu na pár procent slov.

### Proč písmeno na začátku řádku (změřeno)

- **Písmeno a první slovo spolu silně souvisí** (FAKTA E14): před slovem na `t` stojí `y` v 93 %, před `k` `y` v 75 %, před `l` `o` v 84 %, před `a` `s` v polovině případů, před `sh` `d` ve 44 %.
- **Na zbytek řádku písmeno nesahá** (předchozí oddíl).
- **Jako konec předchozího slova se chová jen u `s` a `o`** (`docs/pozorovani/dluzne_testy.md`, test 2). U `y` a `d`, která dělají 51 až 65 % případů, ne: po slově na `-y` začíná další slovo na `qok`/`qot`, po písmenu `y` na začátku řádku rovnou na `k`/`t` (`ykal`, ne `yqokal`). `y` stojí místo `qo`: slova na `yk-`/`yt-` mají v 79 až 87 % dvojče na `ok-`/`ot-`.
- **Kontrolní znak ani počítadlo řádků to není:** stroje O8 a O9 nechávají stopy, které rukopis nemá.

### Nastavuje písmeno první slovo? (změřeno)

**Nenastavuje.** Základ prvního slova (slovo bez písmena navíc) je obyčejné slovo z vnitřku řádku beze stopy po písmenu a písmeno se k němu vybírá podle jeho prvních jednoho dvou znaků, s volností mezi dvěma třemi písmeny, kterou nic dalšího neřídí.

Kdyby písmeno nastavovalo pomůcku pro první slovo, nechalo by v základu stopu i mimo jeho začátek (koncovka, počet `e`, délka). Skript `scripts/archive/analysis/line_letter.py`, výpis `data/results/2026-10-03_line_letter/line_letter_run.txt`; ruce 1, 2, 3 zvlášť, řádky aspoň o třech slovech. Písmeno + základ se čte kritériem ze `scripts/archive/analysis/extra_letter.py` (první slovo začíná `y`, `d`, `s` nebo `o` a slovo bez prvního znaku je uvnitř řádků aspoň třikrát a častější než celé slovo); koncovka je zadní kus podle `scripts/word_parts.py`. Základ se srovnává se slovy uvnitř řádku se stejným prvním znakem: základ `kal` po `y` proti slovům `kal…`, ne proti `qokal`/`okal` (od slov bez předpony je vzdálen 0,19 / 0,16 / 0,16, od slov `qo-`/`o-` + týž začátek 0,44 / 0,36 / 0,38). Kritérium samo vybírá podle koncovky (`daiin` je uvnitř častější než `aiin`, takže `d` + `aiin` se nepřečte), proto rozhoduje srovnání (iii): základ na začátku řádku proti základu uvnitř řádku čtenému týmž kritériem, se stejným písmenem a prvním znakem. Zasazený signál posune koncovky základů klíčem podle písmene, u všech nebo u čtvrtiny.

**1. Základ proti slovům uvnitř.** Vzdálenost rozdělení koncovek nad přerozdělením značek „první slovo“ a „uvnitř“ mezi slova téže stránky se stejným prvním znakem; v závorce kolikrát z 1 000 vyjde aspoň tolik.

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| prvních slov čtených jako písmeno + základ | 426 | 367 | 353 |
| základ proti slovům uvnitř se stejným prvním znakem | +0,114 (0) | +0,072 (0) | +0,079 (0) |
| kontrola: první slova řádků na `q`, `ch`, `sh` proti slovům uvnitř | +0,062 (18) | +0,073 (26) | +0,142 (0) |
| kontrola: základy slov uvnitř řádku čtených týmž kritériem (843 / 921 / 520) | +0,081 (0) | +0,066 (0) | +0,075 (0) |
| **(iii) základ na začátku proti základu uvnitř** | **+0,030 (187)** | **+0,021 (56)** | **+0,053 (9)** |
| (iii), počet `e`, z 1 000 | 522 | 76 | 307 |
| (iii), délka, z 1 000 | 195 | 474 | 435 |
| (iii) se zasazeným signálem, všechny základy | +0,062 (0) | +0,099 (0) | +0,110 (0) |
| (iii) se zasazeným signálem, čtvrtina základů | +0,033 (127) | +0,017 (6) | +0,058 (32) |

Velký rozdíl proti slovům uvnitř vyjde stejně i u slov uvnitř čtených týmž kritériem: dělá ho kritérium a slovník. Při stejném písmenu a prvním znaku se základ na začátku řádku neliší v rukou 1 a 2 a v počtu `e` a délce nikde. Ruka 3 má malý posun koncovek (na začátku víc `-aiin`/`-ain`, 26 proti 14 %, méně `-edy` a `-al`/`-ar`), velikostí asi čtvrtina základů s posunutou koncovkou; při třech rukou a třech vlastnostech může být náhoda. Posun u všech základů test vidí ve všech rukou, posun u čtvrtiny jen v ruce 2. První slovo řádku má i bez písmena trochu jiný tvar (v ruce 1 méně `e`, 14 proti 34 %); to patří k začátku řádku, ne k písmenu.

**2. Závisí základ na písmenu i mimo začátek?** Rozdíl skupin podle písmene nad přerozdělením písmen mezi řádky téže ruky se stejným prvním znakem základu, na jeden základ; koncovky, v závorce délka. Počet `e` se podle písmene neliší v žádné ruce.

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| základy na začátku řádku | 0,027 (0,024) | 0,026 (0,029) | 0,041 (0,035) |
| kontrola: základy uvnitř řádku | 0,053 (0,066) | 0,066 (0,105) | 0,039 (0,080) |
| zasazený signál, všechny základy | 0,083 (0,078) | 0,093 (0,077) | 0,105 (0,071) |
| zasazený signál, čtvrtina základů | 0,026 (0,026) | 0,014 (0,008) | 0,022 (0,000) |

Rozdíly podle písmene jsou skutečné, ale stejně velké nebo větší vyjdou uvnitř řádku. Základ na `a` po `d` končí na začátku řádku na `-ar` v 93 / 50 / 75 %, po `s` na `-aiin` v 37 / 34 / 40 %, a uvnitř řádku je obraz stejný: `dar` a `daiin` jsou slova, `saiin` skoro ne. Je to slovník, ne nastavení.

**3. Co řídí písmeno.** Řádky s písmenem, nad kterými je další řádek: 439 / 379 / 354. Bity, které písmeno sdílí s věcí v řádku tabulky nad rámec prvního znaku základu, nad přerozdělením; v závorce kolikrát z 200 vyjde aspoň tolik.

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| týž základ dvakrát na začátku řádku, totéž písmeno | 38 % z 1 768 dvojic | 58 % z 2 175 | 61 % z 1 537 |
| totéž po přerozdělení | 36 % | 56 % | 56 % |
| zasazeno pevné písmeno pro každý základ | 100 % (46 %) | 100 % (72 %) | 100 % (81 %) |
| celý základ | +0,047 (6) | +0,047 (3) | +0,053 (8) |
| první dva znaky základu | +0,065 (0) | +0,046 (1) | +0,055 (1) |
| písmeno nebo první znak řádku nad | +0,069 (0) | +0,024 (29) | +0,005 (81) |
| poslední znak řádku nad | −0,043 (199) | −0,005 (113) | −0,013 (146) |
| stránka | +0,026 (33) | +0,051 (2) | +0,035 (21) |
| zasazeno pevné písmeno pro základ: celý základ | +0,77 (0) | +0,44 (0) | +0,42 (0) |
| zasazeno pevné písmeno pro stránku a první znak: stránka | +0,47 (0) | +0,41 (0) | +0,40 (0) |

Písmeno patří k začátku slova, ne ke slovu: celý základ přidá stejně málo jako první dva znaky (asi 0,05 bitu), pevné písmeno pro slovo by dalo osmkrát až šestnáctkrát víc, a týž základ dostane jinde jiné písmeno ve 40 až 60 %. Mimo slovo písmeno nic neřídí: konec řádku nad nic, stránka 0,03 až 0,05 proti 0,4 u zasazené, řádek nad jen v ruce 1 (+0,07, známé vyhýbání pod sebou). Data sedí na pořadí „nejdřív slovo, pak k němu písmeno podle začátku, s volností“; opačný směr nevylučují, ale nic ho nepodporuje. Měření stojí na kritériu písmeno + základ, takže slova, která kritérium nepřečte (`daiin` na začátku řádku), v něm nejsou.

**Výsledek pro čtení písmene:**

- **Sada předpon vybraná podle slova: sedí.** Písmeno se volí podle prvních jednoho dvou znaků slova ze dvou tří možností, slovo zůstává nezměněné.
- **Nastavení pomůcky pro první slovo: nesedí.** Nastavení, které změní jen první znak a nenechá stopu v koncovce, počtu `e`, délce ani zbytku řádku, se od výběru předpony nedá odlišit; jako díl pomůcky nic nedělá.
- **Počáteční hodnota řetězu: nesedí.** Konec řádku nad o písmenu neříká nic a `y` a `d` tabulce švu neodpovídají.
- **Kontrolní znak, počítadlo řádků, klíč řádku: nesedí** (O1, O8, O9, T5).

### Krokování prvního znaku řádku a test T6 (změřeno)

První znak řádku proti prvnímu znaku řádku pod ním (řádky jednoho odstavce, `f` čteno jako `p`; rozvádí `docs/pozorovani/znacky_nastaveni.md`, bod 3). Míry: kolik dvojic má tentýž znak (proti řádkům zamíchaným v odstavci); nesouměrnost (součet |a nad b − b nad a|) proti otáčení dvojic mincí a proti znakům rozdaným znovu mezi řádky na stejném místě odstavce; podíl kroků k nejčastějšímu následníkovi (pevný kruh by měl skoro 100 %).

| skupina | kroků | stejný znak (zamíchaně) | nesouměrnost (mince; z 1 000 stejně) | místo v odstavci zachováno (z 300) | nejlepší kruh |
|---|---|---|---|---|---|
| ruka 1, od 2. řádku | 1 023 | 5,5 % (13,6 %) | 253 (153 ± 19; 0) | 153 ± 16; 0 | 31 % |
| ruka 2, od 2. řádku | 896 | 9,2 % (15,9 %) | 208 (150 ± 16; 1) | 143 ± 13; 0 | 29 % |
| ruka 3, od 2. řádku | 598 | 12,4 % (15,8 %) | 140 (113 ± 14; 28) | 124 ± 13; 36 | 26 % |
| ruka 1, od 4. řádku | 598 | 5,5 % (14,4 %) | 157 (114 ± 14; 6) | 103 ± 14; 0 | 31 % |
| ruka 2, od 4. řádku | 595 | 8,7 % (16,0 %) | 149 (119 ± 14; 15) | 112 ± 13; 2 | 30 % |
| ruka 3, od 4. řádku | 226 | 11,5 % (15,5 %) | 72 (70 ± 8; 430) | 60 ± 8; 29 | 29 % |
| ruka 1 / 2, řádek 2 → 3 | 225 / 157 | 5,8 / 8,3 % | 116 / 80 | 111 ± 5; 61 / 72 ± 5; 17 | 37 % |
| herbář (H) | 1 074 | 5,8 % (13,4 %) | 254 (163 ± 19; 0) | 163 ± 17; 0 | 30 % |
| lázně (B) | 563 | 9,1 % (16,8 %) | 124 (104 ± 13; 82) | 100 ± 13; 13 | 35 % |
| recepty (S) | 561 | 12,8 % (16,2 %) | 139 (109 ± 13; 11) | 118 ± 12; 19 | 26 % |
| farmacie (P) | 136 | 5,1 % (12,4 %) | 47 (44 ± 7; 401) | 43 ± 6; 71 | 35 % |

- **Vyhýbání má každá ruka, směr jen ruce 1 a 2,** a drží i od čtvrtého řádku. Na druhém a třetím řádku odstavce směr vysvětlí z velké části místo v odstavci.
- **Směr je u všech rukou stejný:** `q` nad `ch` 28:13, 21:10, 6:1; `o` nad `q` 78:46, 31:20, 17:6; `d` nad `q` 40:24, 56:35, 18:5; `q` nad `y` 32:12, 28:15, 8:6; `y` nad `d` 39:26, 34:17, 35:27. Kruh `d` → `q` → `y` → `d` má 111 / 118 / 61 kroků po směru a 62 / 67 / 38 proti; kruh je vybraný až po pohledu na dvojice, je to popis.
- **Pevný kruh to není:** nejlepší následník vysvětlí 26 až 31 % kroků (po zamíchání 20 až 27 %). Tři stejné znaky pod sebou 3 / 10 / 3, čekáno 2,4 / 6,2 / 5,4. Druhé slovo řádku nemá směr ani vyhýbání.
- Podrobněji (`docs/pozorovani/dluzne_testy.md`, test 4): směr přežije kontrolu, která drží složení podle polohy v odstavci (131 proti 74 ± 10), ale o dva řádky níž krok nepokračuje, žádná délka cyklu nevyčnívá a po odtržení písmena navíc směr hluboko v odstavci zmizí: patří tomu, co je na začátku řádku vidět.

**Test T6: jdou začátky řádků pod sebou po kruhu?** Kotouč pootočený po řádku čeká jedno kruhové pořadí znaků, ve kterém jsou přechody soustředěné na krok o jedno a dvě místa a které drží na odložené polovině; pouhé vyhýbání čeká chybějící stejný znak a ostatní rovnoměrně. Měří `scripts/archive/analysis/todo_mechanism.py t6`: řádky od druhého, 8 nejčastějších prvních znaků, všech 5 040 kruhových pořadí na polovině odstavců, míra (podíl přechodů o jedno nebo dvě místa nad četnostmi) na druhé polovině.

| | jazyk A (1 014 přechodů) | jazyk B (1 314) | `gen_e` |
|---|---|---|---|
| stejný znak pod sebou (podle četností) | 5,9 % (15,3 %) | 12,2 % (15,7 %) | 11,4 % (15,1 %) |
| celková vazba | 0,235 bitu | 0,144 bitu | 0,034 bitu |
| **krok po kruhu, odložená polovina** | **+0,100** | **+0,064** | −0,013 |
| řádky zamíchané | +0,016 ± 0,018 (nejvíc +0,076) | +0,013 ± 0,015 (nejvíc +0,051) | +0,006 ± 0,014 |
| jen vyhýbání | +0,005 ± 0,016 (nejvíc +0,039) | +0,002 ± 0,012 (nejvíc +0,027) | −0,001 ± 0,013 |
| zasazený kruh, celá vazba | +0,191 ± 0,022 (krok v 27 % řádků) | +0,159 ± 0,013 (21 %) | |
| zasazený kruh, poloviční | +0,076 ± 0,027 | +0,063 ± 0,021 | |
| náhodné obliby dvojic bez kruhu | +0,097 ± 0,030; 18 běhů ze 40 aspoň jako rukopis | +0,087 ± 0,027; 32 ze 40 | |

Nejlepší pořadí: A `o s q y ch d t sh`, B `d s q sh ch o y t`; nejsilnější přechody A `q→ch` 2,8×, `o→q` 2,0×, B `q→ch` 3,2×, `q→sh` 2,4×. Výsledek: **kruh se nepotvrdil, pouhé vyhýbání ale nestačí.** Rukopis má víc než vyhýbání (vazba 0,235 a 0,144 bitu proti 0,034 u `gen_e`), ale stejný krok dají náhodné obliby dvojic bez kruhu. Kotouč nesoucí celou vazbu je 4 a 7 odchylek nad rukopisem, tedy vyloučený; kotouč v polovině síly nejde od oblib dvojic odlišit. Úspornější popis je několik oblíbených dvojic (`o→q`, `q→ch`, `y→o`) a vyhýbání stejnému znaku, tedy pravidlo oka na hotové stránce, ne stav pomůcky. Stejný test kruhu, puštěný na sousední slova místo začátků řádků, dopadl stejně: rukopis je nad zamíchaným textem, ale stejně vysoko vyjdou náhodné obliby dvojic sousedních slov bez kruhu (`docs/pozorovani/periody_kol.md`).

### Společný základ strojů O1 až O10

Tělo je M7: slabika se dělí na začátek a zbytek; začátek vybere přední kus ze sedmnácti (`ch qok d sh ∅ ok o ot s qot k cth qo t yk yt y`); zbytek leží v jednom ze tří kruhů po sedmnácti, kruh dá počet `e` a místo zadní kus (`y dy aiin ol ar al or ain ∅ l o ody r air s os d`; `am` vynechané, protože ho dva stroje píšou jen na konci řádku); kotouč zadních kusů se pootočí jednou za arch (30 řádků). Mění se jen díl, který vychází z okraje nebo ze švu. Řádek má 7 až 12 slov, odstavec 3 až 8 řádků. Ukázky jsou na tabulkách latinského herbáře se zeleným kotoučem pootočeným o 5 políček (jiný arch o 12), věta `aqua vite bis in die` na dva řádky.

Každý stroj zapsal 20 000 slov z devíti textů psaných latinkou (albánština, baskičtina, kastilština, finština, havajština, kannadština, leónština, maltština, střední holandština; prvních devět z každé třetí jazykové skupiny, víc se do času nevešlo); čísla jsou mediány přes devět textů a můžou se na víc textech posunout o jeden fakt. Míry jsou ty z rodiny šifer a k nim míry okrajů spočítané stejnou funkcí na rukopisu i na strojích. Čtení zpět hrubou silou (všechny slabiky a značky ve stavu, který zná čtenář): 94 až 99 % slov jednoznačně u všech strojů.

#### O1. Kotouč, který se na začátku řádku nastaví značkou

![O1: kotouč se značkami řádku; zápis AQUA](../../images/stroje/okraje_01_znacka_radku.svg)

**Z čeho vychází.** Z [písmena navíc na začátku řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) a z toho, že se první znak pod sebou neopakuje. Kdyby písmeno bylo klíč, je to pět poloh (∅, `y`, `d`, `s`, `o`), nastavení za řádek, a písař ho musí napsat, aby ho čtenář znal.

**Pomůcka.** Podložka se začátky slabik, kruhy zbytků a předních kusů, otočný kotouč zadních kusů s jezdcem na arch, u středu pět značek; dva kotouče z pergamenu na kolíčku, jedna pohyblivá část. **Vstup.** Slabiky. **Stav.** Poloha kotouče: arch + značka řádku (0, 3, 6, 9, 12 políček).

**Krok.**
1. Na začátku řádku zvol značku jinou než o řádek výš a otoč kotouč k ní.
2. Slabiky zapiš tělem.
3. Před první slovo napiš značku; začíná-li na `q`, značku ∅.

**Příklad.**

```
aqua: ochdy tes            (jiný arch: och tear)
   a     o + ch + ∅ + dy  = ochdy     značka o, kotouč o 12 políček dál
   qua   ∅ + t + e + s    = tes
   ochdy tes ky qokaiin
   dcthdy chol eear       značka d
```

**Co změřeno.** Značka → zadní kusy řádku 0,158 bitu (rukopis −0,007 až 0,003); řádek → zadní kus 0,171 (0,012 až 0,018); vyhýbání 7,1 % proti 13,6 %, směr žádný (−0,1 sd, rukopis 2,0 až 5,8); první znak řádku se liší od vnitřku o 0,61 bitu (0,50 / 0,90 / 1,59). Návaznost slov 0,196, čtyři jádra 45 %, délka 1,40, fakta 10.

**Verdikt: nedává smysl.** Značka jako klíč řádku by v zadních kusech nechala stopu desetkrát silnější, než rukopis unese.

#### O2. Řetěz s dorazem

![O2: tři kruhy, oba vnitřní se po každém slově otočí podle právě napsaného slova; zápis AQUA](../../images/stroje/okraje_02_retez_s_dorazem.svg)

**Z čeho vychází.** Ze švu (zadní kus → přední kus 0,13 až 0,26 bitu), z řetězu dlouhého jedno slovo a z přerušení na zlomu řádku. Díl, který po každém slově dorazí na právě napsaný konec a na konci řádku se vrátí do klidu; návrat písař zapíše tahem `m`.

**Pomůcka.** Podložka se začátky slabik a kruhy zbytků, otočný kruh předních kusů a otočný kotouč zadních kusů s drobně připsaným pořadím; tři kruhy z pergamenu na ose, dvě pohyblivé části. **Vstup.** Slabiky. **Stav.** Natočení obou kruhů (dané právě napsaným slovem) a nastavení archu.

**Krok.**
1. Na začátku řádku dej oba kruhy do klidu.
2. Slabiku zapiš tělem.
3. Otoč kruh předních kusů o tolik políček, kolikátý je právě napsaný zadní kus, a kotouč zadních kusů o tolik, kolikátý je právě napsaný přední kus.
4. Končí-li poslední slovo řádku na `r`, napiš místo `r` tah `m`.

**Příklad.**

```
aqua: chor deaiin          (jiný arch: chair qotel)
   a     ∅ + ch + ∅ + or  = chor      z klidu; pak doraz: přední kruh o 6, zadní o 0
   qua   ∅ + d + e + aiin = deaiin
   chor deaiin qoain saiin
   cthr qo qoeeo
```

**Co změřeno.** Šev uvnitř řádku 0,106 bitu (rukopis 0,133 / 0,254 / 0,236), přes zlom −0,002; zadní kus → přední kus 0,348 (0,134 až 0,256), tedy silnější; slovo o dvě dál 0,001. Návaznost slov 0,007 (8 textů z 9 do 0,025; jeden 0,086), jader 0,002, koncovka → jádro 0,065, místo v řádku → koncovka 0,017, čtyři jádra 46 %: všechno v pásmu rukopisu. `m` na konci řádku 24 % (rukopis 10 až 23 %). Slov bez `e` na konci řádku 80 % jako uvnitř (rukopis 78 až 90 % proti 57 až 75 %); první slovo řádku se liší od vnitřku jen o 0,30 bitu. Délka 1,37, fakta 10 (7 až 10); padá na slovníku (987 různých slov), podílu jednorázových slov, bitech na znak, oblibě koncovek po arších a shlucích častých slov. Bez návratu do klidu je to M7 B (9 faktů).

**Verdikt: dává smysl jako kostra:** jediný druh stroje, který schová pořadí řeči a nechá šev jen uvnitř řádku; sám nestačí, slovník má třikrát menší a konec řádku bez `e` nevyrobí.

#### O3. Pásek posouvaný po řádcích

![O3: pevné pásky a posuvný pásek zadních kusů; zápis AQUA](../../images/stroje/okraje_03_pasek_po_radcich.svg)

**Z čeho vychází.** Začátek řádku se chová jako místo, kde se pomůcka nastavuje; nejprostší pomůcka bez psané značky je pásek posunutý s každým řádkem o políčko, na novém odstavci znovu.

**Pomůcka.** Pevné pásky (začátky s předními kusy, tři pásky zbytků) a posuvný pásek zadních kusů; proužky pergamenu nebo dřevěná pravítka, jedna pohyblivá část. **Vstup.** Slabiky. **Stav.** Arch + číslo řádku v odstavci.

**Krok.** Na začátku archu nastav pásek, na začátku odstavce ho vrať; s každým dalším řádkem posuň o políčko; slabiky zapiš tělem.

**Příklad.**

```
aqua: chor teaiin          (jiný arch: chair tel)
   chor teaiin kal qokain
   cthair chos eed        pásek o políčko dál
```

**Co změřeno.** Řádek → zadní kus 0,174 bitu (rukopis 0,012 až 0,018); první znak řádku 0,006 bitu od vnitřku (0,50 až 1,59). Návaznost slov 0,214, čtyři jádra 46 %, délka 1,37, fakta 9.

**Verdikt: nedává smysl.** Posun po řádcích by byl v zadních kusech desetkrát vidět a okraje řádku nevysvětlí.

#### O4. Klíč odstavce vysokým znakem

![O4: tabulka předních kusů o čtyřech řádcích p, t, k, f a posuvný pásek; zápis AQUA](../../images/stroje/okraje_04_klic_odstavce.svg)

**Z čeho vychází.** Z prvního slova odstavce (`p` 40 až 57 %, `t` 20 až 24 %) a z toho, že u ruky 3 nese odstavec skoro tolik co stránka. Klíč odstavce o čtyřech polohách, ohlášený vysokým znakem.

**Pomůcka.** Tabulka na listu (sloupce začátky slabik, čtyři řádky `p`, `t`, `k`, `f` s předními kusy posunutými o čtyři políčka), pásky zbytků a posuvný pásek zadních kusů; jedna pohyblivá část. **Vstup.** Slabiky. **Stav.** Řádek tabulky (za odstavec), posun pásku (za arch).

**Krok.** Na začátku odstavce zvol řádek tabulky a jeho znak napiš před první slovo; přední kus čti v tom řádku, zbytek tělem.

**Příklad.**

```
aqua: ksor eaiin           (jiný arch: ksair el)
   a     k + s + ∅ + or   = ksor      odstavec v řádku k
   qua   ∅ + ∅ + e + aiin = eaiin
   ksor eaiin qokal qotain
   dr ss qoeeos
```

**Co změřeno.** Znak odstavce → přední kusy odstavce 0,092 bitu (rukopis −0,015 až 0,005). Návaznost slov 0,094, čtyři jádra 49 %, délka 1,38, fakta 7.

**Verdikt: nedává smysl.** Vysoký znak odstavce v rukopisu o odstavci nic neříká.

#### O5. Dva průchody: sloupec začátků je druhá zpráva

![O5: kotouč a tabulka 5 × 5 pro sloupec značek; zápis AQUA](../../images/stroje/okraje_05_dva_pruchody.svg)

**Z čeho vychází.** Vazba prvních znaků jde svisle (0,12 až 0,15 bitu u rukou 1 a 2): sloupec začátků čtený shora dolů by mohl nést vlastní zprávu připsanou ve druhém průchodu. Písmeno jsou dvě značky pod sebou z tabulky 5 × 5 bez úhlopříčky.

**Pomůcka.** Kotouč těla a lísteček s tabulkou 5 × 5; jedna pohyblivá část. **Vstup.** Slabiky pro slova, druhý text pro sloupec. **Stav.** Kotouč; místo ve druhé zprávě.

**Krok.** První průchod: slabiky tělem. Druhý průchod: písmeno druhé zprávy najdi v tabulce; řádek je značka pro tento řádek textu, sloupec pro další; připiš ji před první slovo.

**Příklad.**

```
aqua: ychor teaiin         (jiný arch: ychair tel)
   ychor teaiin kal qokain      značka y
   cthr chs eeos                značka ∅; y nad ∅ je políčko 5, tedy písmeno R
```

**Co změřeno.** Vyhýbání slabé (12,3 % proti 15,6 %), směr žádný (0,2 sd); tabulka bez úhlopříčky zakazuje tři stejné značky pod sebou, rukopis jich má 3 / 10 / 3 (čekáno 2,4 / 6,2 / 5,4). Návaznost slov 0,265, čtyři jádra 44 %, délka 1,37, fakta 10.

**Verdikt: nedává smysl.** Sloupec jako zpráva nevyrobí směr a rukopis má tři stejné začátky pod sebou tak často, jak dá náhoda.

#### O6. Zpráva jen uvnitř řádku, na okrajích výplň

![O6: kotouč a dva seznamy výplní pro začátek a konec řádku; zápis AQUA](../../images/stroje/okraje_06_vypln_na_okrajich.svg)

**Z čeho vychází.** První a poslední slovo řádku mají jiný tvar než slova uvnitř; okrajová slova by nic nenesla a dorovnávala řádek.

**Pomůcka.** Kotouč těla a dva seznamy po osmi slovech na okraji podložky (začátek `daiin saiin dain sain y sol sar dar`, konec `dam am daiin dy dal oly otam aiin`); jedna pohyblivá část. **Vstup.** Slabiky. **Stav.** Kotouč; slovo, kterým začal řádek výš.

**Krok.** Na začátku řádku napiš slovo ze seznamu začátků jiné než o řádek výš, slabiky tělem, řádek uzavři slovem ze seznamu konců.

**Příklad.**

```
aqua: y chor teaiin oly    (jiný arch: y chair tel oly)
   y chor teaiin kal qokain oly
   daiin cthr chs eeos aiin
```

**Co změřeno.** Na okrajích osm slov; rukopis má na konci řádku 658 / 508 / 569 různých slov z 1 209 / 1 038 / 888, jako uvnitř. `m` na konci 38 % (10 až 23 %), bez `e` na konci 100 % (78 až 90 %), místo v řádku → koncovka 0,262 (0,026 a 0,045). Návaznost slov 0,184, čtyři jádra 57 %, délka 1,71, fakta 9.

**Verdikt: nedává smysl.** Okrajová slova rukopisu jsou stejně rozmanitá jako slova uvnitř, nejsou to výplně z krátkého seznamu.

#### O7. Šev jako kontrolní znak

![O7: kotouč s barevnými tečkami a tabulka 3 × 3; zápis AQUA](../../images/stroje/okraje_07_sev_kontrolni_znak.svg)

**Z čeho vychází.** Ze švu a z toho, že začátek slova nenese zprávu: kontrolní znak spočítaný z předchozího slova pozná vypadlé slovo; první slovo řádku bere znak z prvního slova řádku výš.

**Pomůcka.** Kotouč s holými jádry, každé políčko obou kruhů s jednou ze tří barevných teček, a lísteček 3 × 3 (tečka × tečka → ∅, `o`, `qo`); jedna pohyblivá část. **Vstup.** Slabiky. **Stav.** Tečky posledního slova a prvního slova řádku výš.

**Krok.** Slabiku zapiš s holým jádrem; začíná-li jádro na `k`, `t`, `l`, `p` nebo `r`, napiš před něj znak z tabulky podle teček minulého slova.

**Příklad.**

```
aqua: or pcheaiin          (jiný arch: air opchel)
   or pcheaiin cthal kain
   lchr s sheeos
```

**Co změřeno.** Šev 0,028 bitu (0,13 až 0,25): znak závisí na celém minulém slově, a fakt „poslední znak předpovídá líp než celé slovo“ padá ve všech 9 textech. Čtyři jádra 30 %, návaznost slov 0,360 (nejhorší z deseti), délka 1,43, fakta 8.

**Verdikt: nedává smysl.** Šev rukopisu se řídí posledním znakem slova, kontrolní znak z celého slova ho nevyrobí.

#### O8. Začátek řádku jako počítadlo řádků

![O8: kotouč a destička s pěti dírkami a kolíčkem; zápis AQUA](../../images/stroje/okraje_08_pocitadlo_radku.svg)

**Z čeho vychází.** Ze směru krokování (`q` nad `ch` 55:24, kruh `d` → `q` → `y`): počítadlo, které krokuje v pevném pořadí a posouvá koncovky.

**Pomůcka.** Kotouč těla a destička s pěti dírkami a kolíčkem (nebo provázek s pěti uzly) se značkami ∅, `y`, `d`, `s`, `o`; dvě pohyblivé části. **Vstup.** Slabiky. **Stav.** Poloha kolíčku; kotouč = arch + 3 × poloha.

**Krok.** S každým řádkem přendej kolíček o dírku dál, pootoč kotouč o tři políčka a značku napiš před první slovo; slabiky tělem.

**Příklad.**

```
aqua: chor teaiin          (jiný arch: chair tel)
   chor teaiin kal qokain       kolíček u ∅
   ycthos chy eedy              kolíček u y, kotouč o 3 dál
```

**Co změřeno.** Směr 51 sd nad mincí (rukopis 2,0 až 5,8), nejlepší kruh 77 % kroků (26 až 31 %); značka → zadní kusy řádku 0,141 bitu, řádek → zadní kus 0,200. Návaznost slov 0,209, čtyři jádra 46 %, délka 1,41, fakta 9.

**Verdikt: nedává smysl.** Počítadlo dá pevný kruh a stopu v koncovkách; rukopis má slabý směr a koncovky řádku na značce nezávisí.

#### O9. Kontrolní slovo na konci řádku

![O9: kotouč a pět kamínků s koncovkami; zápis AQUA](../../images/stroje/okraje_09_kontrolni_slovo.svg)

**Z čeho vychází.** Poslední slovo řádku častěji začíná `d` a nemá `e`; mezi nejčastějšími posledními slovy ruky 1 jsou `daiin`, `dy`, `dar`, `dal`, `dam`. Rodina `d` + koncovka jako kontrolní slovo o počtu slov řádku.

**Pomůcka.** Kotouč těla a pět kamínků s koncovkami `am aiin al ar y`; jedna pohyblivá část. **Vstup.** Slabiky. **Stav.** Kamínek, u kterého písař stojí.

**Krok.** Za každé slovo postup o kamínek; na konci řádku napiš `d` a koncovku, u které stojíš.

**Příklad.**

```
aqua: chor teaiin dal      (jiný arch: chair tel dal)
   chor teaiin kal qokain dy     čtyři slova
   cthr chs eeos dar             tři slova
```

**Co změřeno.** Poslední znak → počet slov v řádku 2,244 bitu (rukopis −0,005 / 0,014 / 0,049); místo v řádku → koncovka 0,161. Návaznost slov 0,224, čtyři jádra 52 %, délka 1,52, fakta 10.

**Verdikt: nedává smysl.** Poslední slovo řádku o délce řádku nic neříká a koncová slova jsou rozmanitá, ne pět tvarů.

#### O10. Řetěz s dorazem a zvyky okrajů

![O10: tři kruhy s dorazem a tabulka písmen před řádkem; zápis AQUA](../../images/stroje/okraje_10_retez_a_zvyky.svg)

**Z čeho vychází.** Ze všech měření okrajů dohromady: klíč je jen v nastavení archu a v řetězu (O2); okraje jsou pevná pravidla písma: písmeno před prvním slovem řádku podle slova, ke kterému se lepí (E14), jiné než o řádek výš, před `q` nic; první slovo odstavce `p` (dvě třetiny) nebo `t`; poslední slovo řádku na `r` končí `m`.

**Pomůcka.** Jako O2 a k tomu tabulka písmen před řádkem (`t`, `k`, `ch` → `y`; `l`, `e` → `o`; `a` → `s`; `sh` → `d`; zjednodušení z E14, ne změřená tabulka); dvě pohyblivé části. **Vstup.** Slabiky. **Stav.** Jako O2; písmeno před řádkem výš.

**Krok.**
1. Jako O2, kroky 1 až 4.
2. Před první slovo řádku napiš písmeno podle jeho prvního znaku; je-li stejné jako o řádek výš, napiš `d` místo `y` a `y` místo ostatních; před `q` nic.
3. Před první slovo odstavce napiš `p` nebo `t`.

**Příklad.**

```
aqua: pchor deaiin         (jiný arch: pchair qotel)
   a     p + ch + ∅ + or  = pchor     první slovo odstavce
   qua   ∅ + d + e + aiin = deaiin
   pchor deaiin qoain saiin
   cthr qo qoeeo
```

**Co změřeno.** Fakta 11 (10 až 12, nejvíc z deseti). Návaznost slov 0,010 (jednou 0,085), jader 0,003, koncovka → jádro 0,040, čtyři jádra 45 %. Šev uvnitř 0,109, přes zlom −0,002. První znak řádku se liší od vnitřku o 0,60 bitu (rukopis 0,50 / 0,90 / 1,59); táž hodnota pod sebou 16,3 % proti 19,7 % zamíchaně (poměr 0,83; rukopis 0,40 / 0,58 / 0,77); směr 1,6 sd (5,8 / 3,3 / 2,0); nejlepší kruh 32 % (26 až 31 %); značka → slova řádku 0,005; `m` na konci 24 %. Délka 1,40. Padá na slovníku (1 359 různých slov), bitech na znak, jednorázových slovech, oblibě koncovek po arších a shlucích; slov bez `e` na konci řádku nepřibude. Vyhýbání v rukopisu je silnější, takže písař se tomu, co stojí o řádek výš, vyhýbal víc, než pravidlo předpokládá.

**Verdikt: nerozhodnuto jako celá pomůcka, dává smysl pro okraje a řetěz:** pravidlo vybírat písmeno podle slova a nebrat totéž co o řádek výš vyrobí vyhýbání i slabý směr bez klíče; slovník a konec řádku nesedí.

### Souhrn O1 až O10

| stroj | vlastnost | splní ji? | návaznost slov | čtyři jádra | délka | fakta | verdikt |
|---|---|---|---|---|---|---|---|
| O1 značka řádku | písmeno navíc, vyhýbání | vyhýbání ano; stopa 0,158 (do 0,003) | 0,196 | 45 % | 1,40 | 10 | nedává |
| O2 řetěz s dorazem | šev, zlom, `m` | ano: šev 0,106, zlom −0,002, `m` 24 % | 0,007 | 46 % | 1,37 | 10 | kostra |
| O3 pásek po řádcích | začátek řádku jako nastavení | ne: řádek 0,174 (do 0,018) | 0,214 | 46 % | 1,37 | 9 | nedává |
| O4 klíč odstavce | `p`/`t` v odstavci | ne: 0,092 (do 0,005) | 0,094 | 49 % | 1,38 | 7 | nedává |
| O5 druhá zpráva | svislá vazba | ne: směr 0,2 sd | 0,265 | 44 % | 1,37 | 10 | nedává |
| O6 výplň | tvar okrajových slov | ne: 8 slov proti 508 až 658 | 0,184 | 57 % | 1,71 | 9 | nedává |
| O7 kontrolní znak | šev | ne: 0,028 (0,13 až 0,25) | 0,360 | 30 % | 1,43 | 8 | nedává |
| O8 počítadlo řádků | směr krokování | ne: 51 sd, kruh 77 % | 0,209 | 46 % | 1,41 | 9 | nedává |
| O9 kontrolní slovo | `d` + koncovka na konci | ne: 2,244 (do 0,049) | 0,224 | 52 % | 1,52 | 10 | nedává |
| O10 řetěz a zvyky | všechno z okrajů | ano kromě konce bez `e` | 0,010 | 45 % | 1,40 | 11 | nerozhodnuto |
| **rukopis** | | | 0,005 | 45 / 53 % | | | |

Pomůcka podle okrajů **nemá** díl nastavovaný po řádcích, klíč odstavce, výplně ani kontrolní slova. **Má** nastavení jednou za arch, které hýbe oběma konci slova, a řetěz o jednom článku: po napsaném slově se dorazí podle jeho konce a na konci řádku se vrátí do klidu. Fyzicky tři kruhy z pergamenu na jedné ose. Okraje řádku jsou pravidla písaře (předpona podle slova, jiná než o řádek výš; `p` nebo `t` na začátku odstavce; `m` na konci řádku). Otevřené zůstávají slovník a konec řádku bez `e`, který žádný z deseti strojů nevyrobí jinak než výplní.

## (d) Stroje z popisků, archu a gramatiky (P1 až P10)

Měření i stroje počítá `scripts/archive/machines_labels.py`, výpis měření je `data/results/2026-10-03_machines_labels/machines_labels_run.txt`, řádky strojů po textech `data/machines_labels_rows.jsonl`, ukázky `scripts/archive/machines_labels.py samples`. Slovo se dělí jako ve `scripts/archive/analysis/slot_rings.py`: přední kus (začátek, lavice a vysoký znak), počet `e` a zadní kus; u slov, která do vzoru nesedí, se přední kus bere zepředu a zadní zezadu.

### Nastavuje první písmeno popisku něco? (změřeno)

> !! **Ne.** První písmeno popisku neříká nic o druhu věci, o místě v kresbě ani o sousedním popisku, a stránku „nastavuje“ přesně tak málo, jak stránka nastavuje první písmena slov v běžném textu. Je to výchozí začátek slova, před kterým nic nestojí: `o-` před vysokým znakem, stejně jako po slově zakončeném souhláskou.

[918 popisků](../../VLASTNOSTI.md#popisky-a-obrazky) o dvou a více znacích, první slovo každého; bity nad týmiž prvními písmeny zamíchanými uvnitř stránky (nebo oddílu a ruky), 300 zamíchání; zasazený signál znamená, že 30 % popisků dostane první písmeno určené tím, co se testuje.

| co by první písmeno mohlo říkat | rukopis, bity nad zamícháním | p | zasazený signál |
|---|---|---|---|
| druh věci (postava, hvězda, kus rostliny, nádoba), uvnitř stránky | +0,005 | 0,13 | +0,059 (+11,5 sd) |
| druh věci, uvnitř oddílu | +0,014 | 0,007 | +0,076 |
| třetina stránky | +0,005 | 0,12 | +0,165 |
| čtvrtina prstence | +0,011 | 0,19 | +0,27 až +0,32 |
| popisek otvírá prstenec, nebo v něm pokračuje (zodiak) | +0,014 | 0,06 | +0,09 |
| poslední znak předchozího popisku (762 dvojic) | +0,035 | pod 0,001 | +0,21 |
| první písmeno předchozího popisku | −0,016 | 0,86 | +0,19 |
| nejčastější zadní kus textu téže stránky | +0,022 | 0,003 | +0,09 |
| stránka | +0,081 | pod 0,001 | +0,29 |
| arch | +0,032 | pod 0,001 | |

- První písmeno popisku: `o` 62,9 %, `d` 9,4 %, `y` 7,7 %, `ch` 5,7 %, `s` 4,5 %; nese 1,86 bitu (první písmeno slova uvnitř řádku 2,25).
- Číslo u druhu věci uvnitř oddílu zmizí při míchání uvnitř stránky: dělají ho různé druhy věcí na různých stránkách.
- [Šev](../../VLASTNOSTI.md#sev-mezi-slovy) mezi sousedními popisky je slabý (0,035 bitu, v textu 0,135 až 0,261): popisky nejsou řetěz slov psaných za sebou.
- Stránka říká o prvním písmenu popisků +0,081 bitu, o prvním písmenu slov textu +0,082 (ruka 1) a +0,051 (ruka 2): popisky nosí módu stránky (FAKTA P15), nic navíc.
- První písmeno je svázané s vysokým znakem téhož slova jako v textu (+0,333, v textu ruky 1 +0,348), protože `o-` patří před `k` a `t`.

### Kterému místu v textu se popisek podobá (změřeno)

Jensenova a Shannonova divergence rozložení části popisku od téže části slov na daném místě textu (oba vzorky stažené na stejnou velikost); v závorce rozdíl dvou vzorků téhož místa.

| ruka | první písmeno | začátek | přední kus | počet `e` | zadní kus |
|---|---|---|---|---|---|
| 1 (farmacie) | poslední slovo řádku 0,216 (0,034) | poslední slovo 0,169 (0,009) | poslední slovo 0,291 (0,078) | poslední slovo 0,006 (0,005) | poslední slovo 0,195 (0,070) |
| 2 (lázně) | poslední slovo 0,250 (0,051) | poslední slovo 0,196 (0,021) | poslední slovo 0,342 (0,112) | poslední slovo 0,011 (0,011) | po `-y` 0,196 (0,085) |
| 4 (zodiak, nebe, růžice) | po `-n` 0,094 (0,019) | po `-n` 0,054 (0,010) | po `-n` 0,192 (0,052) | po `-l` 0,003 (0,002) | po `-r` 0,107 (0,034) |

- Zadní kus a počet `e` popisku jsou tvar posledního slova řádku: bez `e` 90 % (ruka 1) a 84 % (ruka 2), u posledních slov řádku 92 a 82 %, uvnitř řádku 77 a 62 %.
- Začátek popisku není žádné místo v textu: i nejbližší je desetkrát dál, než dá velikost vzorku. Popisky začínají `o-` v 54, 64 a 68 % (ruce 1, 2, 4), poslední slova řádku v 15, 29 a 36 %, první slova řádku v 18, 9 a 43 %.
- Před holým vysokým znakem mají popisky `o-` v 80 až 90 %. Nejbližší řádky tabulky švu jsou „po `-s`, `-r`, `-n`“, nejdál „začátek řádku“ a „po `-y`“: popisek je slovo, jako by před ním stálo slovo zakončené souhláskou, nebo nic.

### Jak často se co otáčí: úrovně a arch (změřeno)

Kolik bitů o části slova ví každá jednotka navíc proti jednotce o stupeň větší (část zamíchaná uvnitř větší jednotky; rozptyl zamíchání 0,000 až 0,008). Ruce 1 až 3 dohromady, 32 990 slov v 19 složkách, 46 arších, 189 stránkách, 690 odstavcích a 3 891 řádcích. U skutečných textů stojí za úrovně bloky 4 400, 1 100, 275, 70 a 10 slov. Totéž po jednotlivých rukou je ve [skupině (c), „Žebřík“](#co-se-jak-casto-otaci-zebrik-zmereno).

| část | bitů celkem | složka | arch | stránka | odstavec | řádek | všechny úrovně |
|---|---|---|---|---|---|---|---|
| začátek | 2,12 | 0,024 | 0,024 | 0,019 | 0,016 | 0,004 | 0,087 |
| přední kus | 4,61 | 0,061 | 0,055 | 0,044 | 0,041 | 0,031 | 0,232 |
| počet `e` | 1,23 | 0,036 | 0,010 | 0,013 | 0,014 | 0,012 | 0,086 |
| zadní kus | 3,99 | 0,064 | 0,049 | 0,045 | 0,042 | 0,025 | 0,225 |
| celé slovo | 10,16 | 0,162 | 0,087 | 0,063 | 0,031 | 0,011 | 0,354 |
| skutečné texty, poslední dvě písmena (medián 63) | | 0,030 | 0,049 | 0,070 | 0,070 | 0,002 | |

Kontroly: zadní kus zamíchaný v celé ruce dá −0,003 až +0,001; zasazená [obliba archu](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) se objeví na archu (+0,099) a ve složce (+0,041), obliba odstavce na odstavci (+0,096) a stránce (+0,046).

- **Přední kus se s archem mění stejně jako zadní** (0,055 proti 0,049). Počet `e` se mění hlavně se složkou a jeho pořadí nikdy: na všech arších je nejčastější „žádné `e`“, pořadí podílů má mezi archy korelaci 0,96 až 1,00.
- **Žádná úroveň nevyčnívá.** Obliba archu je velikostí taková, jakou má každý text se změnou tématu. Liší se jen řádek: rukopis 0,025 až 0,031, texty medián 0,002 (95 % 0,079); co to na řádku dělá, ukazuje [skupina (c)](#c-stroje-z-okraju-radku-a-retezu-o1-az-o10): je to řetěz mezi sousedy, ne nastavení řádku.

**Pootočení, nebo výměna kotouče?** Archy o 300 a více slovech, podíly 17 nejčastějších zadních kusů. „Pořadí“ je průměrná pořadová korelace podílů dvou archů, „stejný první“ podíl dvojic archů se stejným nejčastějším kusem, „seřazené“ rozdíl podílů seřazených podle velikosti (pootočený nebo vyměněný kotouč je nemění), „bity“ arch → zadní kus.

| | pořadí | stejný první | seřazené | bity |
|---|---|---|---|---|
| ruka 1, 20 archů | 0,73 | 65 % | 0,131 | 0,195 |
| kusy rozdané archům náhodně | 0,85 | 100 % | 0,066 | 0,088 |
| zasazený kotouč pootočený kamkoli | 0,07 | 6 % | 0,069 | 0,538 |
| zasazený kotouč pootočený o jedno místo nebo vůbec | 0,62 | 32 % | 0,075 | 0,204 |
| zasazený jiný kotouč na každém archu | 0,00 | 6 % | 0,065 | 0,611 |
| zasazená výměna čtyř kusů | 0,55 | 72 % | 0,070 | 0,220 |
| zasazený týž kotouč, jen jiné obliby kusů | 0,69 | 72 % | 0,145 | 0,148 |
| ruka 2, 11 archů | 0,68 | 67 % | 0,132 | 0,165 |
| ruka 3, 8 archů | 0,75 | 39 % | 0,105 | 0,132 |

U rukou 2 a 3 dávají zasazené podoby totéž. Pootočení kamkoli a výměna kotouče jsou vyloučené (pořadí 0,00 až 0,07, rukopis 0,68 až 0,75); pootočení o jedno místo nebo výměna několika kusů nechají seřazené podíly na místě (0,04 až 0,08, rukopis 0,105 až 0,132). Sedí jen „týž kotouč, jiné obliby“: arch nemění, co který kus znamená, ale jak často se píše. Tahle podoba je zasazená z podílů samotného rukopisu, takže seřazené podíly jí sedí z definice; vyloučené jsou jen pootočení a výměna.

**Jsou ruce tentýž stroj s jinou sadou kotoučů?** Polovina součtu rozdílů podílů, kusy na místě / podíly seřazené podle velikosti.

| | přední kus | počet `e` | zadní kus |
|---|---|---|---|
| ruka 1 proti ruce 2 | 0,291 / 0,179 | 0,161 / 0,161 | 0,383 / 0,107 |
| ruka 1 proti ruce 3 | 0,320 / 0,102 | 0,153 / 0,153 | 0,330 / 0,091 |
| ruka 2 proti ruce 3 | 0,180 / 0,119 | 0,050 / 0,050 | 0,140 / 0,122 |
| liché proti sudým stránkám téže ruky | 0,055 až 0,094 / 0,039 až 0,058 | 0,010 až 0,020 | 0,045 až 0,072 / 0,032 až 0,051 |

Ruka 1 a ruka 2 se liší hlavně tím, které kusy píšou, méně strmostí rozložení. Počet `e` ale ruka 1 používá jinak (bez `e` 77,6 % proti 61 %), a to výměna kotoučů nevysvětlí.

### Gramatika: co smí stát vedle čeho (změřeno)

Pravidla z `docs/gramatika/KATALOG.md` a `docs/gramatika/SYNTEZA.md` a co by znamenala mechanicky:

| pravidlo (násobek nezávislého čekání) | mechanicky |
|---|---|
| `q` + `l` nikdy (0×), `q` + nic 3,5× | zarážka: začátek `q` drží koncovku na „nic“ |
| `d` + `ey`, `eey`, `eedy`, `l` 0,2× až 0,3×; `s` + `eey`, `eedy`, `l` totéž; `y` + `l` 0,2× | holý začátek nepustí počítadlo `e` (zarážka 1) |
| `o` + `r` 2,2×, `o` + `l` 2,7× | holý začátek a holý koncový znak (zarážka 3) |
| `qo` + `eedy` 2,5×, `eey` 1,7× | žádná zarážka, jen obliba |
| jádra na `ch`, `sh` skoro bez `qo-`, `o-` (3 578 z 4 039 holých) | začátek se otočí jen při prázdné lavici |
| `chckh` bere v 311 ze 445 případů `-y`, mřížka plná ze 14 % | po vrostlém vysokém znaku jen `-y` |
| jádro `s` bere v 330 ze 349 případů nic | zarážka |
| `che`, `ke`, `kee` berou `-ol`, `-or`; `cho`, `cheo`, `keo` nic nebo `-dy` | po `e` stojí `o` (zarážka 2) |
| `ai` + `r` 229 z 258, `i`, `oi` + `n` | počet `i` a koncový znak se točí spolu |
| `ched`, `ked`, `chd` berou `-ain`, `-ar`, `-al`, nic, ne koncovky s `e` | po `d` není `e` |
| [obsazenost mřížky](../gramatika/KATALOG.md#jak-plna-je-mrizka) předpona × koncovka: `k` 66 %, `ch` 61 %, `chckh` 14 %, `s` 10 % | různě dlouhé seznamy povolených poloh u různých jader |

Tabulka přední kus × počet `e` × zadní kus (17 × 3 × 17 = 867 políček, ruce 1 až 3, slova, která do vzoru sedí přesně):

- Použito 521 políček (60 %). Okraje slibují aspoň pět slov v 555 políčkách a 274 z nich (49 %) je zavřených nebo skoro zavřených (nejvýš pětina slibu).
- Tři zarážky: **(1)** počet `e` jde nastavit jen po předním kusu s lavicí nebo vysokým znakem (0,06 slibu), **(2)** po `e` stojí jen zadní kus na `o` nebo `d`, nebo `y` či `s` (0,15 slibu), **(3)** holý koncový znak nebo nic stojí jen po holém předním kusu (0,14 slibu). Pokryjí 213 z 274 zavřených políček (78 %); z 245 políček, která zavírají, je zavřených 213 (87 %). Do políček zavřených zarážkami padá 3,1 % slov. Zarážky jsou vybrané podle téže tabulky, takže je to popis, ne nezávislý test.
- Největší zavřená políčka mimo zarážky: `ch` + `aiin` (47 slov místo 247), `qok` + `dy` (3 místo 226), stejně `ok`, `ot` + `dy`, `sh` + `aiin`, `ain`, `al`.
- **Zakázané kombinace jsou zarážky podle tříd.** Rukopis zavírá předním kusům 1 až 12 zadních kusů (rozptyl 2,9) a dva přední kusy mají společných 60 % zavřených kusů. Spojené kotouče (úhlopříčky) dají rozptyl 0,0 a 25 %, dvě třídy se zarážkami 2,3 a 56 %, náhodné rozházení 1,8 a 35 %.

Počet `e` × zadní kus, násobek slibu (čte se po sloupcích):

| | `y` | `dy` | `aiin` | `ol` | `ar` | `al` | `or` | `ain` | nic | `l` | `o` | `ody` | `r` | `am` | `air` | `s` | `os` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bez `e` | 0,5 | 0,1 | 1,5 | 1,0 | 1,4 | 1,4 | 1,1 | 1,5 | 1,4 | 1,5 | 0,8 | 0,6 | 1,5 | 1,4 | 1,5 | 0,4 | 0,6 |
| `e` | 1,4 | 2,9 | 0,0 | 1,3 | 0,3 | 0,3 | 1,1 | 0,1 | 0,1 | 0,0 | 1,4 | 2,1 | 0,0 | 0,2 | 0,0 | 1,3 | 2,0 |
| `ee` | 2,7 | 2,4 | 0,0 | 0,4 | 0,1 | 0,1 | 0,5 | 0,0 | 0,1 | 0,0 | 1,4 | 1,2 | 0,0 | 0,1 | 0,0 | 3,6 | 1,2 |

### Ozvěna: drží se přední kus, dokud ho něco nezmění? (změřeno)

**Ne.** Sousední slova v řádku mají stejný přední kus v 10,4 / 8,7 / 11,2 % (ruce 1 / 2 / 3), slova zamíchaná v řádku v 9,8 / 8,9 / 10,1 %; zadní kus 14,9 / 17,2 / 14,3 % proti 13,5 / 16,1 / 12,6 %. Běh, který už trvá dvě tři slova, pokračuje jako v zamíchaném řádku. Zasazené „přední kus se v 15 % slov podrží“ dá 23 % proti 13,7 % (+31 sd). Proti slovům zamíchaným v celé stránce je stejný přední kus o 1,5 až 2,5 bodu častější o jedno až dvě slova dál a pak se ztrácí: ozvěna je barva řádku a nejbližšího okolí, ne setrvačnost. Skutečné texty se opakování prvních dvou písmen v sousedství spíš vyhýbají (medián −0,012).

### Test T7: jsou popisky jedné kresby sourozenci víc, než dá malá zásoba?

Totéž slovo stojí u ženy, trubky, hvězdy i kořene a tatáž věc vychází pokaždé jinak. Popisek s jádrem na vysoký znak je v 92 % `ok-` (FAKTA D9), dvě třetiny popisků v lázních mají jádro na vysoký znak (P10), `k` a `t` jsou jeden znak (B1) a koncovek je šestnáct: deset popisků jedné kresby má šest až sedm slov tvaru `ok` + koncovka i bez vztahu mezi nimi (řada `okaly okary okar okan okolo` na f80r). Popisky nosí koncovky textu své stránky (f84r `-edy`, f80r `-al`/`-ar`/`-ain`; P15) a mezi stránkami se skoro nesdílejí (I11, I18). Pořadové značky to nejsou: popisky se v kresbě opakují (`okaly` třikrát v prstenci f72r2, `daldy` a `dal` po dvou na f75v; I15) a nepočítají (I18). Popisků je 1 037 a různých slov 801 (`docs/popisky/SLOVA.md`).

![popisky u koupajících se žen na f80r, deset popisků v horní řadě](../../images/popisky/f80r.jpg)

**Co se testuje.** Pro každou kresbu s aspoň pěti popisky podíl dvojic se stejným jádrem, průměrná vzdálenost popisků a počet doslova stejných dvojic, proti losování stejného počtu slov ze čtyř zdrojů. Stejné jako losování z téže stránky: popisek je slovo ve stavu stránky. Podobnější: popisky se odvozují jeden z druhého (řada). Méně shod: písař rozlišoval věci (jména). Víc shod: třídy nebo hodnoty (M3). Měří `scripts/archive/analysis/todo_mechanism.py t7`; 62 skupin, 3 117 dvojic, 300 losování. Zápis: rukopis | průměr losování (odchylek).

| zdroj losování | skupin | stejné jádro % | vzdálenost | stejné dvojice |
|---|---|---|---|---|
| popisky oddílu | 62 | 3,66 \| 2,84 (+1,5) | 0,68 \| 0,70 (−3,2) | 22 \| 10,2 (+3,4) |
| konce řádků stránky, tvar s `o-` | 33 | 3,36 \| 2,95 (+0,7) | 0,71 \| 0,76 (−6,3) | 6 \| 17,5 (−3,1) |
| konce řádků jiné stránky archu | 35 | 3,43 \| 2,76 (+1,3) | 0,70 \| 0,76 (−5,9) | 6 \| 15,6 (−2,4) |
| slova textu stránky stejné délky | 58 | 3,65 \| 4,89 (−1,8) | 0,67 \| 0,66 (+0,7) | 21 \| 41,2 (−3,0) |

| kontroly (proti všem takto vyrobeným popiskům) | stejné jádro % | vzdálenost | stejné dvojice |
|---|---|---|---|
| jména, každé jednou ve skupině | 0,22 \| 0,36 (−1,1) | 0,88 \| 0,88 (+0,5) | 0 \| 5,7 (−2,4) |
| římská čísla od 1 | 2,34 \| 10,12 (−11,8) | 0,65 \| 0,61 (+4,2) | 0 \| 242,6 (−15,2) |
| římská čísla náhodná | 8,15 \| 7,41 (+1,1) | 0,59 \| 0,59 (+0,5) | 115 \| 103,7 (+1,2) |
| deset tříd, stejné šance | 19,96 \| 19,99 (0,0) | 0,51 \| 0,50 (+0,1) | 579 \| 577,5 (0,0) |
| deset tříd, dvě oblíbené na skupinu | 25,99 \| 18,01 (+6,8) | 0,48 \| 0,54 (−4,8) | 729 \| 465,2 (+8,4) |

Po oddílech: lázně (8 skupin) proti popiskům oddílu nic, proti slovům stránky stejné jádro 6,83 proti 15,79 % (−2,6); zodiak (26 skupin) proti popiskům oddílu stejné dvojice 15 proti 6,4 (+2,9); farmacie (21 až 22 skupin) proti slovům stránky stejné jádro 0,96 proti 2,87 % (−2,0).

Výsledek: **popisky jedné kresby nejsou sourozenci víc, než dá stav stránky.** Proti popiskům celého oddílu jsou si o něco bližší (22 stejných dvojic proti 10), ale ten příklon celý vysvětlí stránka: proti slovům textu téže stránky stejné délky vyjde vzdálenost stejně (0,67 proti 0,66). Nejsou to jména po jednom ani pořadová čísla a shod je míň, než by daly třídy (M3). Doslova stejných dvojic je míň než při losování z textu stránky (21 proti 41); mezi „písař se shodám vyhýbal“ a „popisky jsou vzácnější slova než běžný text“ výpis nerozliší. Meze: kontroly jsou jen proti losování z celku a používají jiný řez jádra.

Do popisku se tak vejdou tři až pět bitů o věci a věcí je přes osm set; že totéž slovo stojí u různých věcí, je při tomhle rozpočtu nutné. Popisek nese nejvýš značku, které rozumí ten, kdo jméno zná; jméno nést nemůže (námitka RemoteFox „k obrázku se píše jméno“ platí).

### Stroje P1 až P10

Všechny píšou slabiku jako jedno slovo: začátek slabiky (do první samohlásky) vybere přední kus, zbytek slabiky počet `e` a zadní kus, jako M7. Liší se tím, co se kdy hýbe. Kotouče nesou 17 nejčastějších předních a zadních kusů rukopisu. Měřeno jako rodina šifer na 50 textech psaných latinkou (20 000 slov, řádky po 10 slovech, odstavce po 8 řádcích, „arch“ po 300 slovech, „stránka“ po 150), k tomu míry vlastnosti, ze které stroj vychází, spočítané touž funkcí na stroji i na rukopisu (rukopis v blocích po 300 slovech uvnitř archů). „Čte se zpět“ je podíl jednoznačně čitelných slabik. Každý obrázek má pomůcku v klidu, zápis AQUA po slabikách a výsledek se dvěma nastaveními. Věta je vždy `aqua vite bis in die`.

#### P1. Popisek říká, jak je kotouč natočený

![P1: kolo se zeleným kotoučem, popisek kresby říká, kam kotouč natočit; zápis slova AQUA](../../images/stroje/popisky_01_popisek_nastavuje.svg)

**Z čeho vychází.** Z dojmu RemoteFox, že první písmeno popisku něco nastavuje, a z toho, že popisky nosí módu stránky. Kotouč s jednou polohou na kresbu, kterou popisek zapíše svým prvním kusem.

**Pomůcka.** Deska s popsanými kruhy a na kolíku kotouč zadních kusů s červenou značkou; jedna pohyblivá část se 17 polohami, přestavovaná u každé kresby (ve stroji za 150 slov).

**Vstup.** Slabiky; u kresby první slabika jména věci. **Stav.** Natočení kotouče, zapsané v popisku.

**Krok.**
1. U nové kresby natoč kotouč a popisek začni předním kusem, na který ukazuje značka; za něj počet `e` a zadní kus první slabiky jména.
2. Začátek slabiky dá přední kus, zbytek počet `e` a zadní kus z kotouče.

**Příklad.**

```
kresba s popiskem ot…  (popisek nádoby s vodou: otody)
  aqua vite bis in die  chody teal ko qokr cthy chol eeol
kresba s popiskem ok…  (popisek nádoby s vodou: okam)
  aqua vite bis in die  cham teain kr qokair cthaiin chal eeal
```

**Co vyrobí.** Popisky jedné kresby se stejným začátkem.

**Co změřeno.** Dvojice popisků stránky se stejným prvním znakem 96 % (rukopis 33 % ruka 1, 53 % ruka 2); první znak popisku → mód stránky 2,306 bitu (rukopis 0,038 a 0,045); popisky na `o` 19 % (rukopis 54 a 64 %). Fakta 9, návaznost slov 0,231, jader 0,026, koncovka → jádro 0,032, čtyři jádra 51 %, délka 1,38, různých slov 800.

**Verdikt: nedává smysl.** Popisky jedné stránky by měly skoro vždy stejný začátek a první znak by předpověděl módu stránky o dva bity; v rukopisu je obojí na úrovni běžného textu.

#### P2. Popisek je slovo psané z klidové polohy

![P2: kolo bez pohyblivých částí a tabulka švu; zápis slova AQUA a popisek k růži](../../images/stroje/popisky_02_klidova_poloha.svg)

**Z čeho vychází.** Začátek popisku odpovídá řádku tabulky švu „po `-n`, `-r`, `-s`“, koncovka konci řádku. Pomůcka potřebuje díl, který píše začátek podle konce slova před ním, s klidovou polohou „nic před tím = `o-`“, zvláštním řádkem pro začátek řádku a tvarem před pauzou.

**Pomůcka.** Deska s kruhy a přilepeným kotoučem zadních kusů (v modrém kruhu střed slova bez začátku) a tabulka švu na pergamenu (řádky „začátek řádku“, „po `-y`“, „po `-n`“, „po `-r`“, „po `-l`“, „nic před tím“; sloupce `o-`, `qo-`, `y-`, nic). Žádná pohyblivá část.

**Vstup.** Slabiky. **Stav.** Poslední znak právě napsaného slova a to, jestli je začátek řádku.

**Krok.**
1. Začátek slabiky dá střed slova, zbytek počet `e` a zadní kus.
2. Začíná-li střed holým vysokým znakem, napiš před něj začátek z řádku tabulky švu; na začátku řádku řádek „začátek řádku“, v popisku `o-`.
3. Na konci řádku a v popisku přidej za `-ar`, `-al`, `-ol`, `-or` někdy `-y` (ve stroji 30 %).

**Příklad.**

```
aqua vite bis in die   dy chcther chckhy qokaiin opain o sheeo
tytéž slabiky jako popisky: dy chcther chckhy okaiin opain o sheeo
rosa na začátku řádku  tol tchdy;   po slově chedy: qotol;   popisek: otol
```

**Co vyrobí.** Šev mezi slovy, popisky na `o-`, koncovky popisků jako na konci řádku.

**Co změřeno.** Popisky na `o` před vysokým znakem 100 % (rukopis 80 a 90 %); šev 0,135 bitu (rukopis 0,139 ruka 1, 0,258 ruka 2); stejný první znak popisků stránky 30 % (33 a 53 %). Fakta 10, návaznost slov 0,563, jader 0,292, koncovka → jádro 0,285, čtyři jádra 36 %, délka 1,46, různých slov 1 274.

**Verdikt: dává smysl jako popis popisků a švu, ne jako šifra:** šifra po slabikách nechá návaznost 0,563 a začátek řízený předchozím slovem stopu 0,285.

#### P3. Kotouč zadních kusů vyměněný na každém archu

![P3: kolo s výměnným kotoučem; vedle kotouč pro další arch; zápis slova AQUA](../../images/stroje/popisky_03_vymeneny_kotouc.svg)

**Z čeho vychází.** Z obliby koncovek po arších (H3 až H6) v podobě „na každém archu jiný kotouč“: tytéž zadní kusy v jiném pořadí.

**Pomůcka.** Deska s kruhy a několik kotoučů z pergamenu, na archu se nasadí jeden; jedna výměnná část, jednou za arch. **Vstup.** Slabiky. **Stav.** Nasazený kotouč.

**Krok.** Na novém archu nasaď kotouč archu; začátek slabiky dá přední kus, zbytek počet `e` a místo na kotouči.

**Příklad.**

```
první arch  aqua: char teody   aqua vite bis in die: char teody kain qokal cthdy chaiin eeaiin
další arch  aqua: chody tel    aqua vite bis in die: chody tel kain qokor cthdy chair eeair
```

**Co změřeno.** Pořadová korelace podílů zadních kusů dvou bloků 0,00 (rukopis 0,67 až 0,70); seřazené podíly 0,043 (0,047 až 0,061); blok → zadní kus 0,365 bitu (0,115 až 0,147). Fakta 9, návaznost slov 0,113 (dva texty z 50 do 0,025), jader 0,020, koncovka → jádro 0,016, čtyři jádra 51 %, délka 1,38, různých slov 794.

**Verdikt: nedává smysl.** Vyměněný kotouč rozbije pořadí podílů mezi archy a dá trojnásobnou oblibu; v rukopisu se mění výška podílů, ne to, který kus je nejčastější.

#### P4. Kotouč zadních kusů pootočený na každém archu (= M7 A)

![P4: kolo se zeleným kotoučem pootočeným jednou za arch; zápis slova AQUA](../../images/stroje/popisky_04_pootoceny_kotouc.svg)

**Z čeho vychází.** Z téže obliby v podobě „kotouč se na archu pootočí“; je to M7 A (šifra „syllables, two discs“ ve `scripts/archive/cipher_family.py`), tady s mírami archu.

**Pomůcka.** Deska s kruhy a kotouč zadních kusů na kolíku; jedna pohyblivá část se 17 polohami, jednou za arch. **Vstup.** Slabiky. **Stav.** Natočení kotouče.

**Krok.** Jako P3, jen se kotouč pootočí.

**Příklad.**

```
první arch  aqua: chor tey     aqua vite bis in die: chor tey kal qokain cthr chs ees
další arch  aqua: cham teain   aqua vite bis in die: cham teain kr qokair cthaiin chal eeal
```

**Co změřeno.** Pořadová korelace 0,00, seřazené podíly 0,041, blok → zadní kus 0,367 bitu. Text podle `data/results/2026-10-02_cipher_family/cipher_family_run3.txt` (neměřeno znovu): fakta 10, návaznost slov 0,277, jader 0,032, koncovka → jádro 0,026, čtyři jádra 51 %, délka 1,38, různých slov 797.

**Verdikt: nedává smysl.** Pootočení kamkoli je v míře archu totéž co výměna; pootočení o jedno místo by korelaci udrželo, ale nechá seřazené podíly beze změny. Pevné krokování po slově, které řídí aspoň polovinu slov, je navíc vyloučené měřením: hledání period kol v rukopisu žádnou periodu od 2 do 40 nenašlo a zasazené kolo s 4 až 17 polohami najde pokaždé (`docs/pozorovani/periody_kol.md`).

#### P5. Přední kotouč se nevrací

![P5: kolo s otočným modrým kotoučem na kraji, který se po každém slově přetočí; zápis slova AQUA](../../images/stroje/popisky_05_setrvacnost.svg)

**Z čeho vychází.** Z ozvěny jádra do tří čtyř slov, vyložené jako setrvačnost: přední kus drží, dokud ho vstup nepohne. Začátek slabiky říká, o kolik přední kotouč pootočit; nejčastější začátek (samohláska) ho nepootočí.

**Pomůcka.** Tři kotouče z pergamenu na kolíku (deska se začátky slabik, modrý kotouč předních kusů na kraji, kotouč zbytků a zadních kusů); jedna pohyblivá část, po každém slově, domů na začátku řádku. **Vstup.** Slabiky. **Stav.** Přední kus slova před tím.

**Krok.**
1. Nad začátkem slabiky je na modrém kotouči, jak právě stojí, přední kus.
2. Zbytek slabiky dá počet `e` a zadní kus.
3. Otoč modrým kotoučem, až bude napsaný přední kus pod ukazatelem; na začátku řádku ho vrať domů.

**Příklad.**

```
na začátku řádku  aqua: chdy ter   aqua vite bis in die: chdy ter oy otaiin qokain qoko okeeo
uvnitř řádku      aqua: otdy sher  aqua vite bis in die: otdy sher ty ykaiin sain so qoeeo
```

**Co změřeno.** Sousedé se stejným předním kusem nad zamícháním v řádku 0,077 (rukopis +0,001 až +0,012); čtyři jádra 64 %. Fakta 6, návaznost slov 0,383, jader 0,024, koncovka → jádro 0,031, délka 1,39, různých slov 852.

**Verdikt: nedává smysl.** Přední kus, který se drží, je vidět okamžitě a zvedne čtyři jádra na 64 %; ozvěna rukopisu je barva řádku.

#### P6. Tři kroužky na tyčce se zarážkami

![P6: tyčka se třemi kroužky a kolíčky mezi nimi; řádek tabulky se zavřenými polohami; zápis slova AQUA](../../images/stroje/popisky_06_zarazky.svg)

**Z čeho vychází.** Z gramatiky: zavřená políčka tvoří třídy a tři zarážky jich pokryjí 78 %. Tři části na jedné ose a mezi nimi zarážky.

**Pomůcka.** Dřevěná tyčka se třemi kroužky (17, 3 a 17 stran) a kolíčky mezi nimi, které některé polohy nepustí; dva seznamy na pergamenu (začátky a zbytky slabik v pořadí). Tři pohyblivé části. **Vstup.** Slabiky. **Stav.** Žádný; zarážky jsou pevné.

**Krok.**
1. Začátek slabiky má v seznamu místo; tolikátou stranu předního kroužku obrať k sobě.
2. Zbytek slabiky má v seznamu místo n; otáčej kroužkem `e` a zadním kroužkem a počítej jen polohy, které zarážky pustí; nastav n-tou.
3. Opiš tři strany.

**Příklad.**

```
se zarážkami  aqua: chdy teeos   aqua vite bis in die: chdy teeos ky qokaiin cthain cham am
bez zarážek   aqua: chdy ter     aqua vite bis in die: chdy ter ky qokaiin cthain cho eeo
```

**Co změřeno.** Slova v políčkách zavřených zarážkami 0 % (rukopis 2 až 4 %, ostatní stroje 18 až 33 %); použitá políčka 44 % (rukopis 40 až 46 %, ostatní stroje 50 až 98 %); slova, jejichž zadní kus bere `e` skoro vždy nebo skoro nikdy, 36 % (rukopis 28, 66 a 70 %, ostatní stroje 0 až 13 %); počet `e` ~ zadní kus 0,133 bitu (rukopis 0,12 až 0,42). Čte se zpět 82 % slabik. Fakta 8, návaznost slov 0,660, jader 0,095, koncovka → jádro 0,142, čtyři jádra 68 %, délka 1,35, různých slov 378.

**Verdikt: dává smysl jako popis stavby slova** (jediný stroj, který vyrobí zavřená políčka i vazbu `e` na zadní kus), **ne jako šifra:** pořadí řeči zůstane vidět (0,660) a zarážky ubírají polohy, takže se hůř čte zpět.

#### P7. Mřížka s okénky položená na tabulce

![P7: tabulka na listu a mřížka s okénky položená jinak na každém archu; zápis slova AQUA](../../images/stroje/popisky_07_mrizka.svg)

**Z čeho vychází.** Tabulka je ze dvou třetin plná a [arch](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) má oblibu, která se týká všech předních kusů: mřížka s okénky, přiložená na každém archu jinak, zakryje třetinu tabulky, na každém archu jinou.

**Pomůcka.** Tabulka na listu (řádek pro přední kus, sloupce zadních kusů třikrát pro žádné, jedno a dvě `e`) a druhý list s vyřezanými okénky; jedna pohyblivá část, jednou za arch. **Vstup.** Slabiky. **Stav.** Posun mřížky.

**Krok.** Na novém archu přilož mřížku posunutou na místo archu; začátek slabiky vybere řádek, zbytek říká, kolikáté viditelné políčko opsat.

**Příklad.**

```
první arch  aqua: chol teel    aqua vite bis in die: chol teel kdy qokar cthody chr edy
další arch  aqua: chdy teeal   aqua vite bis in die: chdy teeal kdy qokol ctho cham air
```

**Co změřeno.** Pořadová korelace 0,52 (rukopis 0,67 až 0,70), seřazené podíly 0,023 (0,047 až 0,061), blok → zadní kus 0,078 bitu (0,115 až 0,147). Čte se zpět 87 %. Fakta 10, návaznost slov 0,134, jader 0,020, koncovka → jádro 0,034, čtyři jádra 59 %, délka 1,42, různých slov 806.

**Verdikt: nedává smysl,** ze strojů měněných s archem je ale nejblíž: pořadí podílů udrží zčásti, oblibu dá slabší a pořadí řeči zůstane vidět.

#### P8. Počet `e` jako přenos ze zadního kotouče

![P8: kolo se zeleným kotoučem se značkou a dva kamínky; zápis slova AQUA](../../images/stroje/popisky_08_prenos_e.svg)

**Z čeho vychází.** Z otázky, jestli je počet `e` počítadlo, které přičte, když zadní kotouč přeteče přes svůj začátek. P4 se značkou na kotouči: leží-li zbytek slabiky za značkou, přičte se jedno `e`.

**Pomůcka.** Deska s kruhy, kotouč zadních kusů se značkou a dva kamínky; jedna pohyblivá část, jednou za arch. **Vstup.** Slabiky. **Stav.** Natočení kotouče a s ním místo přenosu.

**Krok.**
1. Jako P4.
2. Leží-li zbytek po směru hodin od ukazatele až za značkou, přidej kamínek, o jedno `e` víc; po dvou `e` se počítá znovu.

**Příklad.**

```
první arch  aqua: chor teey     aqua vite bis in die: chor teey kal qokain cthr chs ees
další arch  aqua: cham teeain   aqua vite bis in die: cham teeain kr qokair ctheaiin cheal al
```

**Co změřeno.** Počet `e` ~ zadní kus 0,067 bitu (rukopis 0,121 ruka 1, 0,41 až 0,42 ruce 2 a 3); slova se zadním kusem, který `e` bere skoro vždy nebo skoro nikdy, 12 % (28 až 70 %); slova v zavřených políčkách 33 % (2 až 4 %). Fakta 9, návaznost slov 0,330, jader 0,043, koncovka → jádro 0,027, čtyři jádra 43 %, délka 1,46, různých slov 818.

**Verdikt: nedává smysl.** Přenos dá každému zadnímu kusu všechny počty `e`; rukopis má kusy, které `e` berou skoro vždy (`dy`, `ody`, `os`), a jiné skoro nikdy (`aiin`, `ain`, `ar`, `al`, `l`, `r`): počet `e` je zarážka, ne přenos.

#### P9. Seznam archu a kolo

![P9: seznam čtyřiceti slov psaný pro arch a kolo pro ostatní slova; zápis slova AQUA](../../images/stroje/popisky_09_seznam_archu.svg)

**Z čeho vychází.** Arch ví o celém slově 0,087 bitu, víc než o kterékoli části, a slovník má těžkou hlavu. Nomenklátor: nejčastější slova mají hotový zápis v seznamu psaném pro každý arch znovu, ostatní se píšou po slabikách.

**Pomůcka.** Seznam čtyřiceti slov na pergamenu (přední kus, `ee`, zadní kus) a kolo bez `ee`, aby se slovo ze seznamu poznalo. Žádná pohyblivá část, seznam se mění za arch. **Vstup.** Slova. **Stav.** Seznam archu.

**Krok.** Je slovo v seznamu archu? Opiš jeho zápis; jinak ho napiš po slabikách.

**Příklad.**

```
první arch  aqua: cheeair    aqua vite bis in die: cheeair ky qokaiin cthain qokees o
další arch  aqua: ctheeair   aqua vite bis in die: ctheeair ky qokaiin cthain deer o
```

**Co změřeno.** Blok → celé slovo 0,323 bitu (rukopis 0,057 až 0,151); slova ze seznamu 24 %. Fakta 8, návaznost slov 0,577, jader 0,072, koncovka → jádro 0,108, čtyři jádra 52 %, délka 1,44, různých slov 756.

**Verdikt: nedává smysl.** Seznam archu dá několikrát silnější oblibu celých slov a slova psaná kolem nesou pořadí řeči.

#### P10. Dvě sady kotoučů, pro každou ruku jedna

![P10: kolo ruky 1 a kusy kola ruky 2; zápis slova AQUA oběma](../../images/stroje/popisky_10_dve_sady.svg)

**Z čeho vychází.** Ruka 1 a ruka 2 píšou jiné přední i zadní kusy se zčásti podobným rozložením: tentýž stroj, každý písař s vlastními kusy. Nic se neotáčí, takže je to i zkouška, co dá pevný stroj.

**Pomůcka.** Dvě kola stavby P4 s přilepeným kotoučem, každé s kusy své ruky; žádná pohyblivá část. **Vstup.** Slabiky. **Stav.** Která ruka píše.

**Krok.** Jako P4 bez otáčení, každý písař svým kolem.

**Příklad.**

```
kolo ruky 1  aqua: chol kcheos  aqua vite bis in die: chol kcheos ky daiin qotody chr seer
kolo ruky 2  aqua: qoky ykeam   aqua vite bis in die: qoky ykeam kdy chaiin qool qokor oeeor
```

**Co změřeno.** Kolem ruky 2 doloženo v B 52 %, kolem ruky 1 v A 54 %. Bez otáčení pořadová korelace 0,69, seřazené podíly 0,012, blok → zadní kus 0,026 bitu: tolik obliby po arších dá samo téma vstupu. Fakta 8, návaznost slov 0,820, jader 0,093, koncovka → jádro 0,145, čtyři jádra 65 %, délka 1,44, různých slov 615.

**Verdikt: nedává smysl jako šifra** (pevné kolo nechá pořadí celé); ukazuje ale, že pevný stroj má pořadí podílů jako rukopis a oblibu jen asi pětkrát slabší, tedy chybí zesílení obliby, ne otáčení.

### Souhrn P1 až P10

| stroj | vlastnost, ze které vychází | splní ji | návaznost slov | čtyři jádra | délka | fakta | verdikt |
|---|---|---|---|---|---|---|---|
| P1 popisek nastavuje kotouč | první písmeno popisku | ne: stejný začátek 96 % (33 až 53 %) | 0,231 | 51 % | 1,38 | 9 | nedává |
| P2 klidová poloha | začátek popisku jako po souhlásce | ano: `o-` 100 % (80 až 90 %), šev 0,135 | 0,563 | 36 % | 1,46 | 10 | jako popis ano |
| P3 vyměněný kotouč | obliba po arších | ne: pořadí podílů 0,00 (0,7) | 0,113 | 51 % | 1,38 | 9 | nedává |
| P4 pootočený kotouč | obliba po arších | ne: pořadí podílů 0,00 | 0,277 | 51 % | 1,38 | 10 | nedává |
| P5 setrvačnost | ozvěna | ne: sousedé 0,077 (do 0,012) | 0,383 | 64 % | 1,39 | 6 | nedává |
| P6 zarážky | zavřená políčka | ano: 0 % v zavřených, `e` vázané 36 % | 0,660 | 68 % | 1,35 | 8 | jako popis ano |
| P7 mřížka na tabulce | obliba a plnost tabulky | zčásti: pořadí 0,52, obliba 0,078 | 0,134 | 59 % | 1,42 | 10 | nedává |
| P8 `e` jako přenos | počet `e` | ne: `e` vázané 12 % | 0,330 | 43 % | 1,46 | 9 | nedává |
| P9 seznam archu | obliba celých slov | ne: 0,323 (0,06 až 0,15) | 0,577 | 52 % | 1,44 | 8 | nedává |
| P10 dvě sady | rozdíl rukou | zčásti: doloženo 54 a 52 % | 0,820 | 65 % | 1,44 | 8 | nedává |
| rukopis | | | 0,005 | 45 a 53 % | | | |

Popisky a arch nepotřebují žádnou zvláštní část pomůcky: popisek je slovo bez souseda a arch mění četnosti, ne polohu. Na pomůcku ukazuje jen gramatika slova (tři části na jedné ose se zarážkami, P6). Všech deset strojů nechá mezi slovy 0,1 až 0,8 bitu. Meze: míry archu u strojů jsou na blocích po 300 slovech, u rukopisu na blocích uvnitř archů, takže velikost obliby u P7 a P10 je srovnaná jen zhruba; u ruky 4 jsou slova z kruhů a paprsků, ne z odstavců.

## (e) Psané slovo = slovo textu (W1 až W8)

> !! **Na slovník sedí, na délku slova ne.** Podíl jednorázových slov (rukopis 65 %, slova jazyků 57 %, slabiky 32 %) i počet různých slov odpovídá slovům, ne slabikám. Slovo složené z nastavení kotoučů po slabikách má ale rozptyl délky v mediánu 3,7 znaku, rukopis 1,56: v rukopisu přidá každý další kus slova jen asi jeden znak, ve slově ze slabik tři a půl. Žádný z osmi strojů nesplní zároveň délku slova, slovník a nulovou návaznost. Slovník a návaznost jsou tu z textu, jak je psán; po rozdělení slitých slov je slovník velký jako u slabik a návaznost v podobě B 0,033 (A19, C10).

Měří `scripts/archive/machines_words.py`, výpis `data/results/2026-10-03_machines_words/machines_words_run.txt`, mezivýsledky v `data/results/2026-10-03_machines_words/`. Kus je jedno nastavení dvou kotoučů z M7 (přední kus, počet `e`, zadní kus); takový kotouč umí 859 různých slov. Každé slovo se rozloží na co nejmenší počet kusů. Rukopis je odstavcový text [rukou 2 a 3](../../PISARI.md#kdo-co-napsal), jak je přepsaný (22 509 slov); srovnávací texty jsou skupiny psané latinkou s textem nad 400 kB (50 textů, 20 000 slov z každého; čeština z největšího staročeského textu). „Zápis slovo za slovo“ je stroj W1.

### Délka slova (změřeno)

| | znaků ve slově | rozptyl | slov z 1 / 2 / 3 / více kusů | nejde rozložit | znaků u slov z 1 / 2 / 3 kusů |
|---|---|---|---|---|---|
| rukopis, ruce 2 a 3 | 4,49 | 1,57 | 57 / 27 / 4 / 0 % | 12 % | 4,0 / 5,1 / 6,3 |
| rukopis, ruka 1 | 3,98 | 1,51 | 55 / 26 / 5 / 0 % | 15 % | 3,3 / 4,8 / 5,9 |
| latina (herbář), slovo za slovem | 8,31 | 4,68 | 29 / 33 / 23 / 15 % | 0 | 3,4 / 7,4 / 10,9 |
| italština (Boccaccio) | 7,12 | 4,16 | 41 / 29 / 20 / 10 % | 0 | 3,6 / 7,1 / 10,3 |
| stará čeština | 6,29 | 3,84 | 48 / 35 / 13 / 5 % | 0 | 3,3 / 7,3 / 11,3 |
| středohornoněmčina (Herbort) | 4,67 | 2,43 | 64 / 29 / 6 / 1 % | 0 | 3,8 / 7,2 / 10,7 |
| medián 50 textů | 6,28 | 3,71 | 48 / 30 / 14 / 5 % | 0 | |

- **Počet kusů by seděl na jazyk s krátkými slovy:** aspoň tolik jednokusových slov jako rukopis má 13 textů z 50 (středohornoněmčina 64 %, 1,45 slabiky na slovo).
- **Délka ve znacích nesedí na žádný:** rozptyl nižší než rukopis má jen jeden text z 50 (téměř jednoslabičný jazyk); délky by muselo změnit 38 % slov.
- **Druhý kus slova rukopisu je krátký:** 4,0 → 5,1 → 6,3 znaku, kdežto slabika přidá tři a půl (3,4 → 7,2 → 10,8). Je to krátký přívěsek (`o`, `y`, `l`, `d`, `s`), ne další nastavení celé slabiky.

Kontroly: se zamíchanými znaky ve slovech jde jako jeden kus zapsat 9 % slov a 49 % nejde rozložit; 3 000 slepených dvojic jednokusových slov rozklad najde jako dva kusy z 99 %.

### Jsou vzácná slova slepence dvou běžných? (změřeno)

Slovo stojící jednou je slepenec, když jde rozříznout na dvě slova, která stojí aspoň pětkrát; srovnání s náhodnými řetězci stejné délky ze stejných kusů.

| | slov jednou | slepenec | náhodné řetězce | poměr |
|---|---|---|---|---|
| rukopis, ruce 2 a 3 | 2 882 | 54,0 % | 44,1 % | 1,22 |
| rukopis, ruka 1 | 2 041 | 45,3 % | 33,4 % | 1,35 |
| medián 50 textů, slovo za slovem | | 6,5 % | 6,4 % | 1,18 (0,75 až 33,8) |
| medián 50 textů, slova samotná | | 4,8 % | 1,9 % | 2,57 |

Míra „slovo = slovo textu“ ani nepotvrdí, ani nevyvrátí: poměr 1,18 dá kterýkoli jazyk zapsaný slovo za slovem. Zasazená dvacetina slepených sousedů je vidět na latině (12krát), na rukopisu skoro nic nezmění, protože 57 % sousedních dvojic rukopisu jsou dvě běžná slova. Dvě sousední slova rukopisu napsaná dohromady dají existující slovo v 7,1 %, dvě náhodná v 3,4 %: hranice slova je nestálá (FAKTA P4).

### Křivka četností (změřeno)

| | sklon (300 nejčastějších) | deset nejčastějších | jednou stojících | různých slov na 20 000 |
|---|---|---|---|---|
| [rukopis B](../../RUKOPIS.md#dve-podoby-textu-a-a-b) (volné varianty sloučené) | −1,04 | 22 % | 65 % | 3 290 |
| rukopis A (11 231 slov) | −0,96 | 20 % | 67 % | 2 578 |
| ruce 2 a 3, jak jsou přepsané | −0,91 | 15 % | 68 % | 4 261 |
| slova textů, medián 50 | −0,94 (−1,25 až −0,39) | 22 % | 57 % (19 až 89) | 3 442 |
| slabiky textů, medián 50 | −1,01 (−1,90 až −0,71) | 24 % | 32 % (17 až 55) | 1 114 |

Podíl jednou stojících je u slov blíž rukopisu než u slabik ve 49 textech z 50, počet různých ve 37 z 50; sklon a deset nejčastějších nerozliší. Slovník rukopisu je slovník slov, ne slabik; to platí pro text, jak je psán (po rozdělení slitých slov viz C10). Malé kotouče s jedním nastavením na slabiku dají 794 různých slov a 13 % jednou, kotouč bez otáčení se slovem textu 3 425 a 57 % (`scripts/archive/analysis/vocabulary_of_discs.py`, `data/results/2026-10-03_vocabulary_of_discs/vocabulary_of_discs_run.txt`).

### Popisky jako jména (změřeno)

| | slov | z víc než jednoho kusu | kusů | znaků |
|---|---|---|---|---|
| popisky, všechny výskyty | 1 164 | 70 % | 1,82 | 4,91 |
| odstavcový text, všechny výskyty | 34 863 | 44 % | 1,42 | 4,33 |
| popisky, každé různé slovo jednou | 837 | 84 % | 2,08 | 5,40 |
| text, každé různé slovo jednou | 7 022 | 93 % | 2,21 | 5,51 |
| text, slova stojící jednou | 4 776 | 98 % | 2,43 | 5,83 |
| popisky, které v textu nikde nestojí | 447 | 100 % | 2,60 | 6,19 |

Popisky jsou složitější než běžný výskyt slova jen proto, že jsou vzácné; mezi stejně vzácnými slovy jsou spíš jednodušší (84 proti 92 %, losování nejvýš 95 %). Nejdelší jsou popisky, které v textu nejsou (2,6 kusu, 6,2 znaku), což sedí na [jména věcí](docs/archiv/HYPOTEZY_2026-10-13.md#popisky-jako-jmena-cisla-nebo-nazvy), která v řeči nepadnou.

### Stroje W1 až W8

Všechny mají kotouč z M7: podložku se 17 začátky slabik a stopami zbytků (51 ve třech stopách, u strojů se seznamem 34 ve dvou), modrý kruh 17 předních kusů a zelený kotouč 17 zadních kusů, otočený jednou za arch (300 slov). Začátky a zbytky za sedmnáctým a padesátým prvním místem připadnou obtočením na cizí políčko. Každý stroj zapsal 20 000 slov ze čtyř textů (latinský herbář, italština, stará čeština, středohornoněmčina; víc se do času na plně vytíženém stroji nevešlo), v řádcích po deseti slovech; čísla jsou mediány čtyř textů. [Šev](../../VLASTNOSTI.md#sev-mezi-slovy), okraje řádku a popisky nejsou součástí kotoučů (u W8 je šev vrstva při opisu); popisek je slovo zapsané jako slovo textu. Ukázky jsou na větě `aqua vitae bis in die`.

**Otáčení po arších rozdělí každé slovo textu do až sedmnácti podob.** Kotouč bez otáčení dá na 20 000 slov 3 425 různých slov, W1 s otáčením 8 012. Proto mají všechny stroje deset nejčastějších slov jen na 2 až 9 % textu (rukopis 15 až 22 %), oblibu koncovek po arších 290 až 700 mbit (rukopis 70 až 200) a shluky častých slov 4,4 až 5,0 (rukopis 1,25 až 2,0).

#### W1. Slabiky jednoho slova psané za sebou

![W1: kotouč, zápis slabik a a qua a výsledné slovo chortear](../../images/stroje/slova_01_slabiky_za_sebou.svg)

**Z čeho vychází.** Ze slovníku: slova textu po slabikách dají slovník velikosti a tvaru rukopisu. Jedno nastavení na slabiku, nastavení slova za sebou, mezera za slovem.

**Pomůcka.** Podložka a dva pergamenové kruhy na kolíčku; jedna pohyblivá část (zelený kotouč). **Vstup.** Slova po slabikách. **Stav.** Poloha zeleného kotouče na archu.

**Krok.**
1. Rozděl slovo na slabiky, slabiku na začátek a zbytek.
2. Začátek dá přední kus, stopa zbytku počet `e`, směrem ke středu zadní kus.
3. Další slabiku téhož slova piš hned za ni bez mezery; za slovem mezera. Na novém archu pootoč kotouč.

**Příklad.**

```
aqua              a-qua                     chortear   (jiný arch chamteody)
a    ch + ∅ + or
qua  t + e + ar
tento arch:  chortear kalqokee cthr chair eeair
jiný arch:   chamteody krqokees cthaiin char eear
zpět:        a-qua (a další tři rozdělení) | vi-tae (a další) | bis / bo-dis | in / o-din | die / dui-din / ...
```

Jednoznačně jde psané slovo rozdělit jen u 3 % slov; čtenář vybere rozdělení, které dá slovo.

**Co změřeno.** Návaznost slov 0,168, jader 0,085, koncovka → jádro 0,072, čtyři jádra 23 %, doloženo v rukopisu 35 %, délka 1,46, 8 012 různých slov a 72 % jednou, rozptyl délky slova 4,09, slova z 1 / 2 / 3 kusů 44 / 32 / 16 %, fakta 4,5.

**Verdikt: nedává smysl.** Píše v pořadí řeči a slova jsou dvakrát až třikrát rozptýlenější v délce.

#### W2. Kotouče pootočené po každém slově

![W2: zápis AQUA a poloha kotoučů po dopsaném slově](../../images/stroje/slova_02_otoceni_po_slove.svg)

**Z čeho vychází.** Z nulové návaznosti: stav měněný po každém slově pořadí schová (M7 B); tady se oba kruhy točí po slově.

**Pomůcka.** Tři kruhy na ose, dvě pohyblivé části. **Vstup.** Slova po slabikách. **Stav.** Poloha obou kruhů, daná posledním nastavením předchozího slova.

**Krok.** Jako W1 v současné poloze; po slově otoč modrý kruh o tolik políček, kolik kusů stojí na zeleném kotouči před posledním napsaným zadním kusem, a zelený o tolik, kolik jich stojí na modrém kruhu před posledním předním kusem.

**Příklad.**

```
tento arch:  chortear ykdyokeear yty chr yeeair
jiný arch:   chamteody lqoeeody okair ykl teedy
```

**Co změřeno.** Návaznost slov 0,000, jader 0,000, ale koncovka → jádro 0,117; 11 520 různých slov a 90 % jednou, deset nejčastějších 2 %; rozptyl délky 3,85; šev 0,160 (rukopis 0,248) vzniká sám ze stopy stavu; fakta 7.

**Verdikt: nedává smysl.** Pořadí schová, ale slovník rozmetá (devět slov z deseti jednou) a nechá stopu stavu. Pevné krokování po slově, které řídí aspoň polovinu slov, je navíc vyloučené měřením: hledání period kol v rukopisu žádnou periodu od 2 do 40 nenašlo a zasazené kolo s 4 až 17 polohami najde pokaždé (`docs/pozorovani/periody_kol.md`).

#### W3. Slova psaná okénky otočné mřížky

![W3: mřížka 4 × 4 na listu, čtyři polohy a opsaný čtverec](../../images/stroje/slova_03_mrizka_slov.svg)

**Z čeho vychází.** Mřížka slova nemění, jen přehází jejich pořadí: slovník zůstane, pořadí se ztratí.

**Pomůcka.** Kotouč z W1 a čtverec tuhého pergamenu 6 × 6 s devíti okénky, vyříznutými tak, aby dvě slova psaná po sobě nestála vedle sebe; dvě pohyblivé části. **Vstup.** Slova. **Stav.** Poloha mřížky (čtyři) a kotouče (arch).

**Krok.**
1. Slovo zapiš jako u W1 do dalšího volného okénka.
2. Když jsou okénka plná, otoč mřížku o čtvrt kruhu; po čtyřech polohách opiš čtverec po řádcích.

**Příklad.** Věta o šestnácti slovech v mřížce 4 × 4:

```
eeair            chair            chortear         qookeal
kalo             kalqokee         shaindalqotain   cthr
oteeokos         cheeocth         chl              shoraldam
chair            dteos            chl              chdyteos
```

**Co změřeno.** Návaznost slov 0,008, jader 0,001, koncovka → jádro 0,002, čtyři jádra 23 %; sousedé textu nejsou sousedy zápisu nikdy; slovník, délka a kusy jako W1 (7 956 různých, rozptyl 4,10); šev 0,000; fakta 5,5.

**Verdikt: nedává smysl.** Pořadí schová úplně, ale tvar a délku slov nechá jako W1.

#### W4. Zkratka: první a poslední slabika

![W4: zápis AQUA a slova RECIPE zkráceného na re a pe](../../images/stroje/slova_04_zkratka_prvni_posledni.svg)

**Z čeho vychází.** Z úzkého pásu délek: zkratka slova na první a poslední slabiku (písařská suspenze) omezí slovo na dvě nastavení.

**Pomůcka.** Kotouč z W1, jedna pohyblivá část. **Vstup.** Slova; ze slova o třech a víc slabikách jen první a poslední. **Stav.** Poloha kotouče.

**Krok.** Má-li slovo víc než dvě slabiky, vynech prostřední; dál jako W1.

**Příklad.**

```
aqua              chalqoeaiin   (jiný arch chrqoel)
tento arch:  chalqoeaiin kqokee cthody chair sheear
jiný arch:   chrqoel ksqokees cthdy char sheeody
zpět:        a-qua | vi-tium | bis (a další) | in / i-rin | die (a další)
```

`vitae` se čte `vi-tium`: zbytek `ae` je vzácný a připadne na políčko `ium`.

**Co změřeno.** Návaznost slov 0,176, jader 0,071; rozptyl délky 2,48; slova z 1 / 2 kusů 44 / 56 %; 7 060 různých slov, 66 % jednou; čtyři jádra 24 %; délka 1,21; fakta 5.

**Verdikt: nedává smysl.** Délku stáhne jen do půlky cesty a pořadí řeči nechá.

#### W5. Seznam častých slov a hláskování ostatních

![W5: list se seznamem, AQUA ze seznamu, VITAE hláskované](../../images/stroje/slova_05_seznam_a_hlaskovani.svg)

**Z čeho vychází.** 57 % slov rukopisu nemá `e` a většina slov je z jednoho kusu: nejčastější slova dostanou jedno nastavení bez `e`, ostatní se hláskují nastaveními s `e`.

**Pomůcka.** List s tabulkou 16 × 17 s 272 nejčastějšími slovy a kotouč s dvěma stopami zbytků (`e`, `ee`); jedna pohyblivá část. **Vstup.** Slova. **Stav.** Poloha kotouče, platí pro seznam i hláskování.

**Krok.** Slovo ze seznamu: přední kus jeho sloupce a zadní kus, na který kotouč ukazuje u jeho řádku. Jinak hláskuj po slabikách se zbytky ve stopách s `e`.

**Příklad.**

```
aqua              yal   (ze seznamu; jiný arch yr)
tento arch:  yal cthealcheeam keody qokal otam
jiný arch:   yr cthercheeol kedy qokr otol
zpět:        aqua | vi-tae / vi-to-lus | bis | in | die
```

**Co změřeno.** Návaznost slov 0,058, jader 0,007; čtyři jádra 39 %; slova z 1 / 2 / 3 kusů 67 / 14 / 13 %, ale rozptyl délky 5,06, nejširší ze všech; 6 225 různých slov, 79 % jednou; doloženo 51 %; jednoznačně rozdělitelných 87 %; délka 1,39; fakta 5,5.

**Verdikt: nedává smysl.** Krátkých slov je dost, ale hláskovaná vzácná slova jsou dlouhá, rozptyl délky je trojnásobný a pořadí zůstane.

#### W6. Slabiky v pořadí, jak jdou po kotouči

![W6: slabiky slova napsané v pořadí předních kusů na kruhu](../../images/stroje/slova_06_slabiky_podle_kotouce.svg)

**Z čeho vychází.** Z pevného pořadí znaků ve slově (poziční pevnost 0,80): kusy slova psané v pořadí daném kotoučem.

**Pomůcka.** Kotouč z W1, jedna pohyblivá část. **Vstup.** Slova po slabikách. **Stav.** Poloha kotouče.

**Krok.** Připrav nastavení všech slabik slova; obejdi modrý kruh od ukazatele a napiš je v pořadí, v jakém narazíš na jejich přední kusy.

**Příklad.**

```
slabiky:     a-qua tae-vi bis in die
tento arch:  chortear qokeekal cthr chair eeair
```

**Co změřeno.** Poziční pevnost 0,79 (W1 0,78, rukopis 0,80); ostatní jako W1 (návaznost 0,212, rozptyl délky 4,12); fakta 5,5.

**Verdikt: nedává smysl.** Pevné pořadí znaků má rukopis i bez toho a přerovnání nic jiného nezmění.

#### W7. Nomenklátor na listu a zkratka zbytku

![W7: AQUA ze seznamu, RECIPE zkrácené na re a pe](../../images/stroje/slova_07_nomenklator_a_zkratka.svg)

**Z čeho vychází.** Z úzkého pásu délek a podílu jednokusových slov: časté slovo je jedno nastavení (seznam z W5), ostatní nejvýš dvě (zkratka z W4).

**Pomůcka.** List s 272 slovy a kotouč se dvěma stopami; jedna pohyblivá část. **Vstup.** Slova. **Stav.** Poloha kotouče.

**Krok.** Slovo ze seznamu jako u W5; jiné zkrať na první a poslední slabiku a napiš z kotouče s `e` nebo `ee`.

**Příklad.**

```
aqua              yal   (jiný arch yr)
tento arch:  yal ctheqokees keo qokal otam
jiný arch:   yr cthesqokeeal key qokr otol
zpět:        aqua | vi-tom | bis | in | die
```

**Co změřeno.** Slova z 1 / 2 kusů 67 / 33 %, rozptyl délky 2,86; návaznost slov 0,069, jader 0,009; koncovka → jádro 0,016; čtyři jádra 39 %; 5 771 různých slov, 74 % jednou; doloženo 52 %; jednoznačně 97 %; délka 1,17; fakta 5,5.

**Verdikt: nedává smysl.** Počet kusů sedí, ale pořadí řeči zůstane a délka je skoro dvakrát rozptýlenější.

#### W8. Nomenklátor, zkratka, mřížka a šev při opisu

![W8: seznam, zkratka, mřížka 4 × 4 a čtverec opsaný se švem](../../images/stroje/slova_08_nomenklator_mrizka_sev.svg)

**Z čeho vychází.** Ze všeho najednou: seznam a zkratka (W7) pro úzký pás délek, mřížka (W3) pro nulovou návaznost se zachovanými četnostmi, šev jako vrstva při opisu (po `-y` `qo-`, po `-n`, `-l`, `-r` `o-`).

**Pomůcka.** List s tabulkou, kotouč a mřížka 6 × 6; dvě pohyblivé části. **Vstup.** Slova. **Stav.** Poloha kotouče (arch) a mřížky.

**Krok.**
1. Slovo zapiš jako u W7 do okénka mřížky; po zaplnění okének mřížku otoč.
2. Plný čtverec opiš po řádcích; slovo na `k` nebo `t` dostane začátek podle konce slova před ním (po `-y` `qo`, po `-n`, `-l`, `-r`, `-s`, `-m` `o`), na začátku řádku nic.

**Příklad.** Věta o šestnácti slovech, mřížka 4 × 4, opsaná se švem:

```
otam             qokal            yal              ykl
qoor             ctheqokees       sheorqoteor      okeo
oeerctheear      cheerkeain       chal             shealdeair
qokal            okol             chal             ys
```

**Co vyrobí.** Slova W7 bez pořadí řeči; čtenář nejdřív sundá šev (správně v 90 % slov), pak položí mřížku.

**Co změřeno.** Návaznost slov 0,001, jader 0,000, koncovka → jádro 0,000, čtyři jádra 40 %; slova z 1 / 2 kusů 67 / 33 %, rozptyl délky 2,85; 5 743 různých slov, 74 % jednou, deset nejčastějších 6 %; šev 0,041 (rukopis 0,248); doloženo 53 %; délka 1,17; fakta 7,5 (padá na bitech na znak, rozptylu délky, poměru různých slov k délce, entropii slov, deseti nejčastějších, vazbě znaků přes hranici slova a uvnitř řádku, poměru délek dvaceti nejčastějších, oblibě koncovek po arších a shlucích).

**Verdikt: nedává smysl v téhle podobě, ze W je nejblíž:** pořadí a stopu stavu srovná na úroveň rukopisu, padá na délce slova, slabém švu (dostanou ho jen slova na `k` a `t`) a otáčení po arších, které rozdělí častá slova do mnoha podob.

### Souhrn W1 až W8

Rukopis: návaznost 0,005, čtyři jádra 45 až 53 %, rozptyl délky 1,56, kusy 58 / 27 / 4 %.

| stroj | vlastnost | splní ji? | návaznost slov | čtyři jádra | rozptyl délky | kusy 1 / 2 / 3 | délka | fakta | verdikt |
|---|---|---|---|---|---|---|---|---|---|
| W1 slabiky za sebou | slovník slov | ne, otáčení ho zdvojí (8 012) | 0,168 | 23 % | 4,09 | 44 / 32 / 16 % | 1,46 | 4,5 | nedává |
| W2 otočení po slově | nulová návaznost | ano, ale stopa 0,117 a 90 % jednou | 0,000 | 23 % | 3,85 | 44 / 31 / 16 % | 1,46 | 7 | nedává |
| W3 mřížka slov | návaznost při zachovaných četnostech | ano (0,008) | 0,008 | 23 % | 4,10 | 44 / 32 / 16 % | 1,46 | 5,5 | nedává |
| W4 zkratka | úzký pás délek | napůl (2,48) | 0,176 | 24 % | 2,48 | 44 / 56 / 0 % | 1,21 | 5 | nedává |
| W5 seznam a hláskování | slova bez `e`, jednokusová | podíl ano, délka ne | 0,058 | 39 % | 5,06 | 67 / 14 / 13 % | 1,39 | 5,5 | nedává |
| W6 slabiky podle kotouče | pevné pořadí znaků | nic nezmění | 0,212 | 24 % | 4,12 | 44 / 32 / 16 % | 1,46 | 5,5 | nedává |
| W7 nomenklátor a zkratka | pás délek, jednokusová | kusy skoro, délka ne | 0,069 | 39 % | 2,86 | 67 / 33 / 0 % | 1,17 | 5,5 | nedává |
| W8 nomenklátor, zkratka, mřížka, šev | W3 a W7, šev | pořadí ano, šev slabě, délka ne | 0,001 | 40 % | 2,85 | 67 / 33 / 0 % | 1,17 | 7,5 | nedává, nejblíž |

Slovo = slovo textu potřebuje stroj, který každé slovo zapíše jedním nastavením a jen výjimečně přidá krátký přívěsek (při 859 nastaveních tedy seznam slov, ne hláskování), klíč, který nemění všechna slova archu najednou, a skrytí pořadí přeházením celých slov: jen to (W3, W8) srazilo návaznost na úroveň rukopisu bez stopy stavu.

## (f) Otočná mřížka (G1 až G4)

> !! **Mřížka nad slovy v rukopisu není vidět.** Mřížka nad celými slovy pořadí řeči rozhází a četnosti nechá (návaznost slov 0,60 → 0,016, čtyři jádra beze změny). [Test periody](../pozorovani/periody_kol.md), který mřížku 3 × 3 až 6 × 6 v textu o 11 000 slovech najde s jistotou 95 až 100 % a v zamíchaných textech nenašel nic, nedá u rukou 1, 2 a 3 při žádném zarovnání (ruka, stránka, odstavec, řádek) víc než z 6,2; práh nálezu je 12. Platí to, pokud políčko mřížky je slovo přepisu a čtverce začínají se stránkou, odstavcem nebo řádkem. [Šev](../../VLASTNOSTI.md#sev-mezi-slovy) ani značky na krajích řádku mřížka nevyrobí.

Kód: `scripts/archive/machines_grille.py` (stroje, příklady, měření, výpis `data/results/2026-10-03_machines_grille/machines_grille_run.txt`), `scripts/archive/analysis/grille_test.py` (test periody, výpis `data/results/2026-10-03_grille_test/grille_test_run.txt`), `scripts/archive/grille_figures.py` (obrázky). Tabulky slabik a kusů jsou tytéž jako u M6 A a M7 A; mřížky jsou vyřezané náhodně tak, aby každé políčko přišlo pod okénko právě jednou.

**Co je to za pomůcku.** Čtverec z pergamenu nebo tenkého plechu rozdělený na políčka, čtvrtina políček vyříznutá jako okénka. Mřížka se položí na list se stejným čtvercem a do okének se píše po řádcích; pak se otočí o čtvrt otáčky a píše se dál. Po čtyřech polohách je čtverec plný a opíše se po řádcích do knihy. Ze čtyř políček, která na sebe otáčení převádí, se vyřízne vždy jedno; u liché velikosti zůstane prostřední políčko samo a píše se do něj jen v první poloze. Obvyklé velikosti podle RemoteFox jsou 3 × 3 až nejvýš asi 6 × 6. Otočná mřížka je v literatuře spojená s Fleissnerem (1881), Cardanova mřížka (1550) se neotáčí; doklad otočné mřížky z doby rukopisu (radiokarbon 1404 až 1438) není znám (z paměti, neověřeno). Mřížka slova nevyrábí, jen určuje, kam které přijde: každý stroj má tabulku, která dělá slova, a mřížku, která je přehází. Aby šel čtverec otočit, musí mít čtvercová políčka; čtverec 6 × 6 slov by byl vysoký jako šest řádků a široký jako řádek.

### G1. Čtverec, v každém okénku celé slovo

![G1: čtverec 4 × 4 v klidu, ve čtyřech polohách a opsaný po řádcích](../../images/stroje/mrizka_01_ctverec_slova.svg)

**Z čeho vychází.** Z rozporu, na kterém padla rodina šifer: rukopis nemá návaznost slov a přitom nerovné četnosti jader. Přeskládání slov mění jen pořadí, ne kolikrát které slovo stojí: tabulka bez stavu a mřížka se čtyřmi polohami.

**Pomůcka.** Čtverec 6 × 6 (v obrázku 4 × 4) z pergamenu s 9 okénky a značkou v rohu, za odpoledne nožem a pravítkem; jedna pohyblivá část. K tomu slabičná tabulka na listu.

**Vstup.** Text po slabikách. **Stav.** Poloha mřížky (1 až 4) a kolik okének je zaplněno.

**Krok.**
1. Slabiku přelož tabulkou na slovo.
2. Napiš slovo do dalšího volného okénka (po řádcích zleva doprava).
3. Když jsou okénka polohy plná, otoč mřížku o 90° po směru hodin.
4. Plný čtverec opiš po řádcích a polož mřížku na nový čtverec.

Dvě podoby: okénka náhodně, a okénka tak, aby žádná dvě slova psaná po sobě nestála v řádku vedle sebe.

**Příklad.** AQUA jsou slabiky `a` a `qua`, tabulka z nich dá `or` a `cheokor`; ve čtverci 4 × 4 padnou na 3. a 6. místo, mezi nimi dvě slova z jiných slabik.

```
G1, square 4 x 4; windows cut at (row, column): (1,3) (2,2) (2,4) (4,1)
   syllables: a qua vi tae bis in die re ci pe ra di cem et fo lia
   words:     or cheokor aror pcheosor pchdl lkaiin chckhhor aior dor chkor kaior chedor keoain kar kchoor olkor
   position 1           .          .       [or]          .
                        .  [cheokor]          .     [aror]
                        .          .          .          .
               [pcheosor]          .          .          .
   position 2     [pchdl]          .         or          .
                        .    cheokor   [lkaiin]       aror
                        .          .          . [chckhhor]
                 pcheosor          .     [aior]          .
   position 3       pchdl          .         or      [dor]
                        .    cheokor     lkaiin       aror
                  [chkor]          .    [kaior]   chckhhor
                 pcheosor   [chedor]       aior          .
   position 4       pchdl   [keoain]         or        dor
                    [kar]    cheokor     lkaiin       aror
                    chkor   [kchoor]      kaior   chckhhor
                 pcheosor     chedor       aior    [olkor]
   copied out by rows: pchdl keoain or dor kar cheokor lkaiin aror chkor kchoor kaior chckhhor pcheosor chedor aior olkor
   read back through the grille: a qua vi tae bis in die re ci pe ra di cem et fo lia
```

Delší věta ve čtverci 6 × 6:

```
G1, square 6 x 6; windows cut at (row, column): (1,1) (1,5) (2,3) (2,6) (4,1) (4,3) (4,5) (5,2) (6,3)
   syllables: re ci pe ra di cem et fo lia sal viae et co que in vi no al bo us que ad con sum ptio nem me die ta tis et da bi be re ma
   copied out by rows: aior chckhhor alkn kalchor dor pcheosor lor kar chkor pchl kchdl kaior kchor loor loor r lkaiin kchaiin chedor kar keoain cheekor kar pchdor ckhain kchoor aror rolkor cheesor kalor aior checkhain olkor oor n por
   read back through the grille: re ci pe ra di cem et fo lia sal viae et co que in vi no al bo us que ad con sum ptio nem me die ta tis et da bi be re ma
```

**Co vyrobí.** Slova slabičné šifry přeházená po blocích 36 slov; 1,7 znaku na písmeno vstupu; zpět beze ztráty (12 textů přečteno přesně).

**Co změřeno** (12 textů, každá druhá jazyková skupina psaná latinkou, mediány):

| | návaznost slov | návaznost jader | koncovka → jádro | čtyři jádra | sousedé ze vstupu vedle sebe |
|---|---|---|---|---|---|
| slabiky v pořadí řeči (bez mřížky) | 0,604 | 0,532 | 0,048 | 24 % | 100 % |
| G1, okénka náhodně | 0,042 | 0,014 | 0,007 | 24 % | 22 % |
| G1, okénka nikdy vedle sebe | 0,016 | 0,001 | 0,001 | 24 % | 0 % |
| rukopis | 0,005 | 0,000 až 0,003 | 0,030 až 0,082 | 45 až 53 % | |

Fakta 7 (nejlépe 8), doloženo v B 51 %, různých slov na 20 000 2 731, z nich jednou 36 %. Čtyři jádra jsou na 24 % kvůli tabulce slabik. Náhodná okénka nechají pětinu sousedů vedle sebe (0,04 bitu); okénka bez sousedů dají 0,016 (10 z 12 textů pod 0,025), pořád trojnásobek rukopisu, protože sousedé stojí ob jedno nebo dvě místa.

**Verdikt: nerozhodnuto jako myšlenka, nedává smysl v téhle podobě.** Přeskládání po blocích je jediná zkoušená věc, která rozpor rodiny šifer řeší, ale zbytková návaznost je trojnásobná a test periody takovou mřížku v rukopisu nenachází.

### G2. Čtverec z půlek: přední a zadní kus z různých slabik

![G2: mřížka nad půlkami slov, ve čtyřech polohách](../../images/stroje/mrizka_02_casti_slova.svg)

**Z čeho vychází.** Slovo je přední kus + počet `e` + zadní kus a kusy jdou rozříznout; mřížka nad políčky velikosti půlky slova přehází kusy. Dva kotouče z M7 A a mřížka 6 × 6 půlek, sloupce půlek se střídají.

**Pomůcka.** Čtverec 6 × 6 půlek (v obrázku 4 × 4), 9 okének; na listu tři slova na řádek po dvou půlkách. Jedna pohyblivá část (mřížka), dva papírové kotouče se neotáčejí. Každá poloha má okénka nad levými i pravými půlkami.

**Vstup.** Text po slabikách. **Stav.** Poloha mřížky a dvě fronty kusů.

**Krok.**
1. Každou slabiku přelož na přední a zadní kus a napiš je do dvou front (na voskovou tabulku).
2. Okénko nad levou půlkou dostane další přední kus, nad pravou další zadní kus.
3. Po zaplnění polohy otoč mřížku; plný čtverec opiš, dvě půlky vedle sebe jsou slovo.

**Příklad.** AQUA: `a` dá `ch` a `dy`, `qua` dá `t` a `er`; psaná slova jsou `chain` (přední z `a`, zadní z `bis`) a `ter`.

```
G2, square 4 x 4 half cells (8 words); windows cut at: (1,1) (1,3) (3,2) (4,3)
   syllables: a qua vi tae bis in die re
   pieces:    ch|dy t|er k|y qok|ain cth|ain ch|o -|eeo sh|aiin
   position 1:    ch     .     t     . /     .     .     .     . /     .    dy     .     . /     .     .     k     .
   position 2:    ch     .     t    er /     .     y     .     . /   qok    dy     .   ain /     .     .     k     .
   position 3:    ch   ain     t    er /     .     y   cth     . /   qok    dy     .   ain /     .     o     k   eeo
   position 4:    ch   ain     t    er /    ch     y   cth  aiin /   qok    dy     -   ain /    sh     o     k   eeo
   copied out by rows: chain ter chy cthaiin qokdy ain sho keeo
   read back through the grille: ch|dy t|er k|y qok|ain cth|ain ch|o -|eeo sh|aiin
```

**Co vyrobí.** Slova z kusů dvou různých slabik, 1,4 znaku na písmeno; čtenář psané slovo rozřízne správně u 97 % slov.

**Co změřeno** (12 textů). Návaznost slov 0,000, jader 0,000, koncovka → jádro 0,001, čtyři jádra 52 %, doloženo v B 55 %, fakta 11,5 (nejlépe 13). Různých slov na 20 000 jen 808 a jednou 7 %.

**Verdikt: nedává smysl.** Pořadí schová a jádra sedí, ale slovník je čtyřikrát menší, stejná vada jako u M7; mřížka slovník nezvětší.

### G3. Pásek přes dva řádky, obracený a otáčený

![G3: pásek přes dva řádky ve čtyřech polohách](../../images/stroje/mrizka_03_pasek.svg)

**Z čeho vychází.** Řádek je v rukopisu jednotka a slovo je široké: obdélník má taky čtyři polohy bez překryvu (jak leží, otočený o 180°, rubem nahoru, obojí). Pásek 2 × 8 políček na dva řádky, 4 okénka.

**Pomůcka.** Proužek pergamenu na šířku řádku a výšku dvou řádků se značkou v rohu; jedna pohyblivá část, nemusí být čtvercový. **Vstup.** Text po slabikách. **Stav.** Poloha pásku.

**Krok.**
1. Slabiku přelož tabulkou na slovo a piš do okének po řádcích.
2. Po zaplnění otoč pásek koncem napřed, pak rubem nahoru, pak znovu koncem napřed.
3. Dva plné řádky opiš do knihy.

**Příklad.** AQUA: `or` a `cheokor` na místa 2 a 4 horního řádku.

```
G3, strip 2 x 8; windows cut at (row, column): (1,2) (1,4) (1,8) (2,6)
   syllables: a qua vi tae bis in die re ci pe ra di cem et fo lia
   position 1           .       [or]          .  [cheokor]          .          .          .     [aror]
                        .          .          .          .          . [pcheosor]          .          .
   position 4         dor         or      pchdl    cheokor      chkor   [keoain]      kaior       aror
                   lkaiin      [kar]     chedor   [kchoor]   chckhhor   pcheosor       aior    [olkor]
   copied out by rows: dor or pchdl cheokor chkor keoain kaior aror lkaiin kar chedor kchoor chckhhor pcheosor aior olkor
   read back through the grille: a qua vi tae bis in die re ci pe ra di cem et fo lia
```

**Co změřeno** (12 textů). Návaznost slov 0,019 (9 z 12 pod 0,025), jader 0,002, koncovka → jádro 0,002, čtyři jádra 24 %, fakta 7, různých slov 2 694, 1,7 znaku na písmeno.

**Verdikt: nedává smysl.** Měří se jako G1 a řádek, ze kterého vychází, mu nic nedá: opsané řádky pásku nemají první ani poslední slovo jinak než ostatní.

### G4. Na každém archu mřížka jiné velikosti

![G4: čtyři mřížky různé velikosti a dva archy](../../images/stroje/mrizka_04_velikosti.svg)

**Z čeho vychází.** Arch má oblíbené koncovky, tedy se na archu něco nastavuje; u mřížky nejjednodušeji velikost. Čtyři mřížky (3 × 3 až 6 × 6) v pouzdře a poznámka na okraji archu.

**Pomůcka.** Čtyři výměnné mřížky z pergamenu, jedna leží. **Vstup.** Text po slabikách a volba mřížky pro arch. **Stav.** Která mřížka leží, její poloha a zaplnění.

**Krok.** Na začátku archu vyber mřížku a poznamenej ji na okraj; piš jako u G1; čtverce archu opisuj jeden za druhým.

**Příklad.** AQUA ve čtverci 4 × 4 jako u G1; na archu s mřížkou 5 × 5 dá věta 25 slabik do 7 okének v první poloze (s prostředním) a po 6 v dalších.

**Co změřeno** (12 textů). Návaznost slov 0,017 (9 z 12 pod 0,025), jader 0,001, koncovka → jádro 0,002, čtyři jádra 24 %, fakta 8; blok 9 až 36 slov.

**Verdikt: nedává smysl.** Čísla jako u G1; test periody ji vidí hůř, což pomůcce nic nedává, a poznámka na okraji archu by v rukopisu musela být vidět.

### Test periody: jde mřížka poznat?

![Skládání přes periodu: text z mřížky při správném a špatném N, rukopis při nejlepším nalezeném N, a hrbolatost podle N](../../images/stroje/mrizka_05_slozeni.svg)

**Jak to funguje.** Mřížka položí sousedy ze vstupu pokaždé na tatáž dvě místa čtverce. Když se text rozřeže na kusy po N slovech a pro každé místo v kusu a každý posun d sečte, jak moc k sobě patří slovo na tom místě a slovo o d dál, pak při správném N některá místa svítí, při špatném se to rozmaže.

**Postup** (`scripts/archive/analysis/grille_test.py`):
1. Tabulka sousedů z téhož textu: o kolik častěji stojí druhé slovo 1 až 24 míst za prvním, než dávají četnosti (logaritmus poměru, hodnocená dvojice se ze svého počtu vynechá), srovnaná na řádky a sloupce.
2. Každé místo p a posun d dostane hodnotu dvojice (slovo na p, slovo na p + d).
3. Skládání: hodnoty se sečtou podle p modulo N, od každého kusu se odečte průměr; míra je chí-kvadrát profilu proti rovnému v odchylkách (hrbolatost z).
4. Spektrum: tytéž hodnoty jako periodogram; výkon v prvních šesti čarách na násobcích 1/N.
5. N od 8 do 200. Nález je, když nejvyšší z stojí na správném N a je aspoň 12; práh je nad vším, co daly texty bez mřížky (zamíchané nejvýš 8,8, jeden text se skutečnou periodou ve zdroji 10,4; spektrum na zamíchaném textu až 12,6).

**Síla.** 20 textů, z každého 11 000 jednotek zapsaných náhodně vyříznutou mřížkou, a tytéž texty zamíchané uvnitř stránek po 300 slovech; vstup jako obyčejná slova textu, nebo jako slova slabičné tabulky (návaznost 0,6 bitu). „Správné N nalezeno“, v závorce „zamíchaný text: něco nalezeno“.

| blok | skládání, slova textu | skládání, slabičná tabulka | spektrum, slova textu | spektrum, slabičná tabulka | z při správném N, medián a nejméně |
|---|---|---|---|---|---|
| 9 (3 × 3) | 95 % (0 %) | 100 % (0 %) | 95 % (0 %) | 100 % (0 %) | 29,3; 10,7 |
| 16 (4 × 4) | 95 % (0 %) | 95 % (0 %) | 90 % (0 %) | 95 % (0 %) | 32,6; 14,4 |
| 25 (5 × 5) | 100 % (0 %) | 100 % (0 %) | 100 % (0 %) | 100 % (0 %) | 36,1; 17,4 |
| 36 (6 × 6) | 100 % (0 %) | 100 % (0 %) | 60 % (10 %) | 30 % (0 %) | 34,0; 13,1 |
| 64 a 100 (doplněk) | | 100 % (0 %) | | 50 a 25 % (0 %) | |

Skládání je citlivější než spektrum: spektrum u větších bloků vybere dělitel, protože ostrý vzor mřížky rozdělí výkon do mnoha čar.

![Spektrum: text z mřížky 6 × 6 a tři ruce rukopisu](../../images/stroje/mrizka_06_spektrum.svg)

**Kdy test slepne** (10 textů, slabičná tabulka, skládání, N po čtyřech):

| případ | nalezeno | z, medián |
|---|---|---|
| stránky po 150 až 350 slovech, poslední čtverec nedopsaný, začátky stránek známé | 100 % | 33 až 96 |
| totéž, začátky stránek neznámé | 0 % | 4 až 5 |
| okénka plněná po sloupcích | 100 % | 27 až 71 |
| v každém druhém čtverci se při opisu ztratí slovo | 0 % | 4 až 5 |
| G2 měřeno na celých slovech | 1 z 10 | 4,8 |
| G2 měřeno přední kus proti zadnímu | 10 z 10 (N = 18) | 78,5 |
| G3 | 10 z 10 (N = 16, někdy 8) | 88,0 |
| G4 | 0 z 10 | 7,4 |

Test potřebuje, aby se nezměnilo počítání míst (žádné ztracené, přidané ani mezerou rozdělené slovo) a aby se vědělo, kde čtverce začínají.

**Rukopis.** [Ruce 1, 2 a 3](../../PISARI.md) zvlášť (10 481, 10 806 a 11 703 slov odstavcového textu), N od 8 do 200, čtverce přes celou ruku, nebo od každé stránky, odstavce či řádku. Nejvyšší z:

| | celá slova | slova bez začátku | stejné stránky zamíchané |
|---|---|---|---|
| ruka 1 | 4,2 až 5,5 | 4,1 až 5,8 | 1,4 až 4,7 |
| ruka 2 | 3,7 až 5,8 | 4,4 až 5,9 | 4,1 až 4,8 |
| ruka 3 | 3,7 až 6,2 | 3,6 až 7,2 | 2,5 až 4,7 |

Na velikostech 9, 16, 25, 36 je z nejvýš 5,5 a nejlepší N skáče bez řádu. Přední kus proti zadnímu dá v odstavcích a na řádcích rukou 2 a 3 z 8 až 19, ale zvednuté přes všechna N naráz; bez prvního řádku odstavce spadne na 4,5 až 6,9 a s bloky od druhého slova řádku na 6,0 až 9,9: je to první řádek odstavce a první slovo řádku, ne perioda. Mřížku s jinými začátky, s velikostí měněnou po arších, s políčky, která se při opisu slévají a dělí, nebo mřížku nad znaky či slabikami uvnitř řádku tento test nevyloučí; ty jsou v `TODO.md`.

**Proti dřívějším mírám.** [Stará míra zisku ze slova](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) o 1 až 300 míst zpět (`scripts/archive/analysis/word_distance.py`, F16) dává na textech z mřížky na vzdálenostech 1 / 2 / 3 / 4: bez mřížky 0,884 / 0,377 / 0,182 / 0,115, mřížka 3 × 3 0,144 / 0,076 / 0,066 / 0,034, mřížka 6 × 6 0,070 / 0,047 / 0,021 / 0,025; rukopis na vzdálenostech 2 až 4 nejvýš 0,004. Mřížku nad slovy se silnou návazností by tedy viděla i ona. Test periody navíc najde mřížku plněnou po sloupcích, určí velikost čtverce a pracuje i se slabou vazbou obyčejných slov.

### Periody kol: táž stavba nad kusy slova (změřeno)

Tentýž přístup (skládání přes periodu a spektrum) hledal nad předním kusem, počtem `e` a zadním kusem kolo krokované po slově, po řádku, po archu a jen v řádcích se stejným prvním písmenem, pro 2 až 40 poloh (`docs/pozorovani/periody_kol.md`, skript `scripts/archive/analysis/wheel_periods.py`, výpis `data/results/2026-10-03_wheel_periods/wheel_periods_run.txt`). **V rukopisu nic:** nejvyšší skóre 4,1 při prahu 5, kontroly bez kola dávají až 4,5. Síla: kolo krokované po slově, které řídí aspoň polovinu slov, najde test pokaždé (4 až 17 poloh, i dvě kola naráz); kolo krokované po řádku jen tehdy, když řídí každý řádek; kolo po archu test nerozhodne, archů je málo. Kruh posouvaný podle obsahu dopadl jako T6: rukopis je nad zamíchaným textem, ale stejně vysoko jsou náhodné obliby dvojic sousedních slov.

### Co mřížka neumí (změřeno)

- **Šev.** Poslední znak slova → první znak dalšího (nad zamíchanou stránkou): rukopis 0,138 / 0,257 / 0,238, text z mřížky 0,000 u všech čtyř strojů. Šev vznikne jen vrstvou při opisu (`-y` → `qo-`, `-n`, `-l`, `-r` → `o-` u slov na `k` a `t`): G1 0,265, G3 0,253, G4 0,259 bitu, návaznost slov se zvedne jen z 0,016 na 0,020 a vrstva jde sundat z 99,9 % (u G2 jen z 89 % a šev skoro nevznikne, 0,021).
- **Značky na krajích řádku.** První slovo řádku začíná na `y`, `d` nebo `s` u 36 až 44 % řádků, uvnitř 7 až 24 % slov; v G1 se švem 3,9 % na začátku i uvnitř. Místo v řádku → koncovka: rukopis 0,026 a 0,045, všechny čtyři stroje 0,000.
- **Arch.** Oblíbené koncovky archu mřížka neudělá; dělá je kotouč otočený jednou za arch.

| stroj | vlastnost | splní ji | návaznost slov | čtyři jádra | délka | verdikt |
|---|---|---|---|---|---|---|
| G1 okénka náhodně / nikdy vedle sebe | návaznost při nerovných četnostech | napůl: 0,042 / 0,016, četnosti beze změny | 0,042 / 0,016 | 24 % (tabulka) | 1,7 | nedává; jako myšlenka nerozhodnuto |
| G2 čtverec půlek | slovo z předního a zadního kusu | ano: 0,000 a 52 % | 0,000 | 52 % | 1,4 | nedává (808 slov) |
| G3 pásek 2 × 8 | řádek jako jednotka | ne: řádky bez krajů | 0,019 | 24 % | 1,7 | nedává |
| G4 mřížka podle archu | arch jako nastavení | ne | 0,017 | 24 % | 1,7 | nedává |
| rukopis | | | 0,005 | 45 až 53 % | | |

Mřížka tedy může být nanejvýš střední vrstvou: tabulka dává slova a četnosti, mřížka maže pořadí, šev a značky řádku přibývají až při opisu, a mezi vrstvami není vazba, kterou by šlo změřit.

## (g) Rodina úsporných šifer

Otázka RemoteFox: mohla by rukopis [vyrobit úsporná šifra postavená na třech částech slova](../archiv/EXPERIMENTY_do_2026-10-29.md#muze-rukopis-vyrobit-usporna-sifra-na-trech-castech-slova), tedy taková, která není delší než asi dvojnásobek vstupu? Šifry zapsaly po jednom textu z každé jazykové skupiny v `data/period` (63 textů; šifry se slabikami a šifra bez samohlásek 50 textů psaných latinkou), z každého 20 000 slov. Počítá `scripts/archive/cipher_family.py` (hranol `scripts/archive/machine_prism.py`); výpisy `data/results/2026-10-02_cipher_family/cipher_family_run1.txt` (dávka 1), `data/results/2026-10-02_cipher_family/cipher_family_run2.txt` (dávka 2), `data/results/2026-10-02_cipher_family/cipher_family_run3.txt` (dávka 3), `data/results/2026-10-03_machine_prism/machine_prism_run.txt` (dávka 4). Mediány přes texty.

| šifra | dávka | textů | fakta z 21 | návaznost slov | návaznost jader | koncovka → jádro | čtyři jádra | délka |
|---|---|---|---|---|---|---|---|---|
| dvojice písmen (M1): první dá jádro z pevného kruhu, druhé koncovku z kotouče otočeného za arch | 1 | 63 | 13 | 0,151 | 0,055 | 0,022 | 50 % | 1,81 |
| slabiky (M6 A): začátek slabiky se samohláskou dá jádro, zbytek koncovku | 1 | 50 | 10 | 0,636 | 0,521 | 0,046 | 25 % | 1,79 |
| trojice písmen: jedno na jádro, jedno na koncovku, jedno na začátek | 1 | 63 | 7 | 0,112 | 0,014 | 0,009 | 45 % | 1,38 |
| souhlásky: samohlásky vynechané, souhlásky po dvojicích | 1 | 50 | 12 | 0,065 | 0,013 | 0,013 | 54 % | 1,81 |
| dvojice, oba kruhy se točí: kruh jader pootočí napsaná koncovka, kotouč koncovek napsané jádro | 1 | 63 | 13 | 0,011 | 0,003 | 0,255 | 34 % | 1,89 |
| slabiky, oba kruhy se točí (M6 B) | 1 | 50 | 11 | 0,001 | 0,000 | 0,205 | 15 % | 1,92 |
| slabiky, krok po řádku: kruhy se s každým slovem řádku posunou o místo, na novém řádku znovu | 1 | 50 | 10 | 0,099 | 0,040 | 0,051 | 16 % | 1,87 |
| slabiky, běžící klíč (M6 C): kruhy nastavuje jiný text čtený souběžně | 1 | 50 | 12 | 0,000 | 0,000 | 0,000 | 9 % | 2,02 |
| slabiky, klíč ze vstupu: kruhy nastaví slabika napsaná těsně předtím, jak stála ve vstupu | 1 | 50 | 9 | 0,239 | 0,260 | 0,058 | 10 % | 2,02 |
| kontrola, zamíchaná písmena: dvojice písmen nad písmeny téhož textu v náhodném pořadí | 1 | 63 | 14 | 0,004 | 0,000 | 0,000 | 50 % | 1,81 |
| indikátor: slovo je jedno písmeno; jádro si písař volí z pár oblíbených a říká jím, ve které abecedě je koncovka | 2 | 63 | 14 | 0,042 | 0,039 | 0,004 | 76 % | 3,3 |
| slabiky, běžící klíč u čtvrtiny slov | 2 | 50 | 9 | 0,198 | 0,119 | 0,020 | 21 % | 1,9 |
| slabiky, běžící klíč u poloviny slov | 2 | 50 | 10 | 0,032 | 0,010 | 0,007 | 17 % | 1,9 |
| slabiky, běžící klíč u tří čtvrtin slov | 2 | 50 | 12 | 0,000 | 0,000 | 0,001 | 9 % | 2,0 |
| slabiky s výplní: po každé druhé slabice slovo bez významu z oblíbených jader | 2 | 50 | 11 | 0,082 | 0,099 | 0,011 | 45 % | 2,4 |
| slabiky, řádek na přeskáčku (napřed sudé, pak liché) | 2 | 50 | 9 | 0,164 | 0,090 | 0,014 | 25 % | 1,8 |
| jen první slabika každého slova | 2 | 50 | 10 | 0,279 | 0,129 | 0,017 | 32 % | 1,7 |
| dva kotouče a počítadlo `e`, zadní kotouč za arch (M7 A) | 3 | 50 | 10 | 0,277 | 0,032 | 0,026 | 51 % | 1,4 |
| dva kotouče a počítadlo `e`, oba se točí (M7 B) | 3 | 50 | 9 | 0,003 | 0,002 | 0,072 | 51 % | 1,4 |
| hranol, slabika jako číslo (M7b a) | 4 | 50 | 4 | 0,939 | 0,028 | 0,048 | 61 % | 0,97 |
| hranol, slabika po kusech (M7b b) | 4 | 50 | 4 | 0,863 | 0,317 | 0,168 | 40 % | 1,25 |
| **rukopis** | | | | 0,005 | 0,000 až 0,003 | 0,030 (A), 0,082 (B) | 45 (A), 53 % (B) | |

- **Šifra, která píše v pořadí řeči, padá na návaznosti slov.** Šifry bez stavu měněného po slově nechají mezi sousedními slovy 0,07 až 0,94 bitu. Posun, který jen počítá slova v řádku, řídí se předchozí slabikou vstupu, přeháže řádek nebo píše jen první slabiky, pořadí neschová.
- **Stav měněný po každém slově pořadí schová, ale něco za to zaplatí.** Když ho určuje právě napsané slovo, návaznost spadne na 0,001 až 0,011, ale předchozí koncovka prozradí další jádro (0,2 bitu proti 0,03 až 0,08); když ho určuje něco mimo text (běžící klíč), stopa nezůstane, ale četnosti jader se srovnají naplocho (9 %).
- **Mezi „pořadí je vidět“ a „četnosti jsou ploché“ není poloha, která by seděla.** Čím větší díl slov klíč zakryje, tím míň je vidět pořadí a tím plošší jsou jádra: čtvrtina 0,198 a 21 %, polovina 0,032 a 17 %, tři čtvrtiny 0,000 a 9 %. Výplň četnosti spraví (45 %), pořadí neschová (0,082) a prodlouží zápis.
- **Nejblíž z prvních dvou dávek je indikátor:** nerovná jádra má zadarmo, protože je volí písař, splní 14 faktů, návaznost 0,042 (nejníž 0,028); pořád osmkrát víc než rukopis a zápis třikrát delší než vstup.
- **M7 B je první šifra s nerovnými jádry (51 %) a bez pořadí (0,003),** ale nerovné četnosti jsou ze seznamu sedmnácti předních kusů, ne z textu, a šifra padá na slovníku (855 různých slov na 20 000, 2 % jednou; podrobně oddíl M7).
- **Dvě písmena na slovo nestačí na slovník** (nejvýš 18 × 18); jednotkou musí být slabika nebo něco většího.
- **Kontrola:** tatáž písmena zamíchaná dají návaznost nula a 14 faktů z 21, víc než kterákoli šifra nad skutečným textem (4 až 14). Počet splněných faktů tedy neříká, jestli za zápisem je text.

Žádná z 21 šifer nedá zároveň nerovné četnosti jader z textu a žádné pořadí řeči při zápisu nejvýš dvakrát delším než vstup. Je to 21 vyzkoušených šifer, ne důkaz o celé rodině; neměřený zůstává stav, který v textu vidět není a přitom četnosti jader nesrovná.

## (h) Syntéza: co z toho plyne pro pomůcku

> !! **List se seznamem slov, jehož slova přehází mřížka měněná po arších, s pravidly opisu (S1), schová pořadí řeči; nic dalšího z mechanismu nemá.** Čtyři míry [souhrnné tabulky](#souhrnna-tabulka-vsech-stroju-proti-rukopisu-jak-je-psan) splní mediánem přes 50 textů (návaznost slov 0,000, čtyři jádra 41 %, 2 108 různých slov, 0,89 znaku na písmeno); po textech je splní 14 z 50. Četnosti jader, délku slova, okraje řádku i [popisky](../../VLASTNOSTI.md#popisky-a-obrazky) má z tabulek a pravidel odečtených z rukopisu a týž stroj nad zamíchanými slovy vstupu vyjde stejně. [Šev](../../VLASTNOSTI.md#sev-mezi-slovy) nesplní ani s tabulkou švu opsanou z rukopisu: 0,105 bitu proti 0,24 až 0,26 u rukou 2 a 3. [Test periody](#test-periody-jde-mrizka-poznat), jak běžel, mřížku nenašel, ale vidět ji nemohl: skládal přes celý text jednou velikostí. Skládaný od začátku archu ji u S1 vidí; na rukopisu takhle neběžel. Padá na podílu slov stojících jednou (34 % proti 65 %), na slovníku (2 108 různých slov proti 3 290; bez losovaného začátku slova 1 046 proti 2 363) a na oblibě archu, která je třikrát slabší. Dvojníky slov (S2) pořadí řeči neschovají, řetěz nad listem (S3) nechá stopu a srovná jádra. Kolo krokované po slově nad polovinou slov a kolo po řádku nad každým řádkem v textu nejsou; arch a slabší kola test nerozhodne. Opraveno podle [třetí recenze](../pozorovani/recenze_2026-10-06.md); dřív tu stálo, že S1 je rukopisu nejblíž a splní i šev.

Platí proti textu, jak je psán. Proti rukopisu s rozdělenými slitými slovy S1 vypadne z pásma čtyř jader a první místo ztratí ([tabulka proti odlitému rukopisu](#souhrnna-tabulka-proti-odlitemu-rukopisu)).

Oddíl má tři části: co z nedotažených věcí šlo dotestovat, co každý závěr říká o fyzické pomůcce, a tři stroje složené z toho, co v jednotlivých strojích fungovalo.

### Dotestované věci

Ze 65 strojů a testů T1 až T7 zůstalo nedotažených patnáct věcí: poznámky „neměřeno“, „změřeno jen na N textech“, „nerozhodnuto“ a „test tohle nevyloučí“. Devět šlo dotestovat stejným měřením, u šesti to nejde nebo to dělá jiná práce. Měří `scripts/archive/machines_synthesis.py` (režimy `extra` a `period`), výpis `data/machines_synthesis/run.log`, řádky po textech `data/machines_synthesis/extra.jsonl`, `data/machines_synthesis/runs.jsonl` a `data/machines_synthesis/period.jsonl`.

**Nová míra: vazba předního a zadního kusu.** Kolik bitů říká přední kus slova (se začátkem) o jeho zadním kusu, nad zadními kusy zamíchanými v blocích po 300 slovech. Rukopis 0,35 (jazyk A) a 0,32 (B); je to jiný řez slova než u čísla 0,56 až 0,74 nahoře, proto se srovnává jen s tímhle. Kontrola: M7 B, kde oba kusy posouvá předchozí slovo, má dát skoro nulu, a dá 0,026.

| co bylo nedotažené | jak dotestováno | výsledek |
|---|---|---|
| M7 B a O2: „přední a zadní kus na sebe v rukopisu vidí; v podobě B by neměly mít nic společného, změřeno není“ | vazba kusů a míry listu na 13 textech (každá čtvrtá skupina) | **potvrzeno, B vazbu ničí:** M7 B 0,026, M7 A 0,061, rukopis 0,32 až 0,35; v zavřených políčkách M7 B 20 % slov (rukopis 2 až 4 %), počet `e` o zadním kusu 0,000 bitu (rukopis 0,12 až 0,42). Kotouče točené zvlášť nevyrobí stavbu slova, i když pořadí schovají |
| W8 změřen jen na čtyřech textech | týž stroj na 17 textech (každá třetí skupina) | čísla drží: návaznost 0,001 (15 ze 17 do 0,025), čtyři jádra 42 %, 4 705 různých slov, rozptyl délky 2,68, šev 0,039, fakta 8 |
| O10 na devíti textech, „nerozhodnuto jako celá pomůcka“ | týž stroj na 17 textech | čísla drží: návaznost 0,011 (15 ze 17), koncovka → jádro 0,032, čtyři jádra 46 %, 1 352 různých slov, fakta 10; padá dál na slovníku |
| konec řádku bez `e`: „žádný stroj ho nevyrobí jinak než výplní“ | pravidlo opisu ve S1 až S3: řádek se láme za slovem bez `e`, když je skoro plný (8 až 11 slov) | **pravidlo zlomu stačí, ale přestřelí:** poslední slovo bez `e` 95 % proti 59 % uvnitř (rukopis 76 až 87 % proti 54 až 74 %); `-m` na konci 22 % proti 3 % uvnitř (rukopis 11 až 18 % proti 1 až 2 %) |
| W8: slabý šev, „dostanou ho jen slova na `k` a `t`“ | lísteček švu odečtený z rukopisu pro všechna slova (S1 až S3) | šev 0,105 až 0,152 bitu (rukopis 0,136 ruka 1, 0,26 a 0,24 ruce 2 a 3; W8 0,039); začátek jde při čtení sundat jedním způsobem u 90 % slov |
| G1 „nerozhodnuto jako myšlenka“; test periody „nevyloučí mřížku s velikostí měněnou po arších“ | S1 je mřížka nad celými slovy listu, 3 × 3 až 6 × 6 po arších; test periody na 7 textech | **mřížku po arších test skládaný přes celý text nevidí (velikosti 9 a 25 se nezkoušely):** nejvyšší skóre 3,8 až 9,0 (práh 12), nejlepší N nikdy 9, 16, 25 ani 36; tentýž test na S2 bez mřížky dá 2,9 až 10,2. Návaznost slov 0,000 na všech 50 textech |
| „neměřený zůstává stav, který v textu vidět není a přitom četnosti jader nesrovná“ (rodina šifer) | S2: volné dvojníky slov seznamu, žádný stav v textu | **pořadí neschová:** návaznost 0,177 (nejníž 0,033, žádný text do 0,025); dvojníky pořadí jen rozředí |
| P10: „chybí zesílení obliby, ne otáčení“ | S2: písař volí dvojníka s koncem, který je módou archu (2,5krát častěji) | **nezesílí:** arch → zadní kus 0,041 jako bez módy (S1 0,042), rukopis 0,110 až 0,154; dvojníky má jen šedesát nejčastějších slov a na koncovky archu to nestačí |
| P2 „dává smysl jako popis popisků“ | popisky S1 až S3 psané řádkem švu „nic před tím“ | `o-` před vysokým znakem 100 % (rukopis 80 a 90 %), popisky na `o` 52 % (54 a 64 %) |

**Co dotestovat nejde nebo to dělá jiná práce:**

- **T1, kotouč s jiným okénkem** (M1). Netřeba: pootočení i výměnu kotouče po arších vylučuje měření pořadí podílů ve skupině (d) (pořadová korelace 0,00 proti 0,67 až 0,75 v rukopisu) a to platí pro každé okénko, protože jakékoli okénko přesune kusy na jiná místa.
- **T2, značky pro běžná slova** (M2, „test má malou sílu“). Síla roste jen s počtem slov jedné ruky a ten je daný; jiný test na stejných datech by měl tutéž mez.
- **T4, podoba „jádro je začátek ohýbaného slova“.** Tu podobu mají právě zkratky strojů S1 až S3 (první slabika → políčko, konec slova → předpona), jenže T4 hledá třídu konce v koncovce, ne v předponě; pro předponu by byl potřeba nový test a ten tady není.
- **T6, kotouč v poloviční síle** (krokování prvního znaku řádku). Hledání period kol (`docs/pozorovani/periody_kol.md`): kolo krokované po řádku, které by řídilo první slovo každého řádku, v rukopisu není; kolo, které řídí jen část řádků, test nevyloučí, takže poloviční síla zůstává otevřená.
- **T7, „písař se shodám vyhýbal“, nebo „popisky jsou vzácnější slova“.** Na rozlišení je potřeba zdroj vzácných slov se stejnou četností jako popisky, který rukopis nemá; s 1 037 popisky se to rozhodnout nedá.
- **M9, vada míry koncovka → jádro.** Je to vada míry u stroje, který padá na pořadí řeči (0,436), oprava by verdikt nezměnila.

### Co text říká o pomůcce

Každá řádka tabulky „[Co text od pomůcky vyžaduje](#co-text-od-pomucky-vyzaduje)“ (nahoře) přeložená na fyzickou věc, jednou větou:

| vlastnost textu | co z ní plyne pro pomůcku |
|---|---|
| stavba slova | slovo se bere z jednoho políčka tabulky, jejíž řádky jsou přední kusy a sloupce počet `e` se zadním kusem; tři části slova jsou tři okraje jednoho listu, ne tři kola |
| části jsou svázané | políčko se vybírá celé, ne dvěma kotouči nastavovanými každý zvlášť; vazba je v tom, která políčka jsou vyplněná |
| zarážky | tabulka má proškrtnutá políčka podle tří pravidel a písař píše jen do otevřených; zarážka je vlastnost listu, ne kolíček na ose |
| rozpočet slova | začátek slova (1,4 bitu) zprávu nenese a dodá ho až opis; na políčko zbývá pět až šest bitů, tedy list o několika stech otevřených políčkách |
| velikost slovníku | několik set políček na 3 290 různých slov nestačí; slovník musí přibrat tím, co se k políčku přidá (předpona, začátek) |
| jednorázová slova | psané slovo patří jednomu slovu textu, ne slabice; vzácné slovo vstupu dostane vzácný tvar |
| délka slova | jedno políčko na slovo a nanejvýš krátká předpona (`l`, `ol`, `r`), nikdy dvě plná nastavení za sebou |
| arch | na archu se nic neotáčí ani nevyměňuje; obliba archu přichází ze vstupu (téma) nebo ze zvyku písaře, který volí mezi rovnocennými tvary |
| pořadí podílů mezi archy | tentýž list platí pro celou knihu; mění se, jak často se které políčko použije, ne co znamená |
| řádek | řádek nemá polohu pomůcky; začátek řádku je jen místo, kde se šev vrací do klidu |
| písmeno na začátku řádku | lísteček předpon pro opis (podle prvního znaku slova, jiná než o řádek výš), mimo šifru |
| konec řádku | tvar „před pauzou“ dělá opis: řádek se láme za slovem bez `e` a koncové `r` se píše jako `m` |
| první řádek odstavce | ozdobné `p` nebo `t` před prvním slovem odstavce, pravidlo písma |
| šev | začátek slova (`qo`, `o`, `d`, `y`, `s` nebo nic) se při opisu volí podle posledního znaku slova před ním v témže řádku; lísteček s tabulkou švu, jeden článek |
| návaznost slov | pevný list nechá pořadí řeči celé, takže je potřeba přeházet celá slova, nebo stav, který pořadí rozbije bez stopy |
| četnosti jader | nerovnost jader je v listu (častá slova vstupu stojí na častých políčkách); stav ani přeházení nesmí měnit, které políčko slovo dostane, nanejvýš volit mezi rovnocennými |
| ozvěna | nic nedrží polohu přes několik slov |
| popisky | popisek je slovo z listu napsané s řádkem tabulky švu „nic před tím“ (`o-` před vysokým znakem) |
| délka zápisu | políčko na slovo dá kolem jednoho znaku na písmeno vstupu, hluboko pod hranicí |

Z toho plyne pomůcka o dvou až třech dílech a s pravidly opisu:

1. **List s tabulkou** přední kus × (počet `e`, zadní kus) s proškrtnutými políčky; jedno políčko na jedno slovo textu.
2. **Seznam častých slov na políčkách** (nomenklátor): nejčastější slovo vstupu na nejčastějším políčku.
3. **Zkratka pro ostatní slova jedním políčkem:** začátek první slabiky vybere řádek, zbytek první slabiky otevřené políčko v řádku, konec slova krátkou předponu; předpona zároveň říká, že slovo není ze seznamu.
4. **Nic se nemění po řádcích ani po arších a nic se pevně nekrokuje po slově:** kolo krokované po slově, které by řídilo aspoň polovinu slov, by hledání period kol našlo, a nenašlo nic (`docs/pozorovani/periody_kol.md`).
5. **Pořadí řeči se schová bez stopy a bez srovnání četností:** přeházením celých slov, nebo volbou mezi rovnocennými tvary téhož slova.
6. **Pravidla opisu:** začátek slova podle švu, předpona prvního slova řádku, `p`/`t` na začátku odstavce, zlom řádku za slovem bez `e`, koncové `r` jako `m`; popisek s řádkem švu „nic před tím“.

Tabulka i seznamy ve strojích S1 až S3 jsou vymyšlené stejně jako jinde na stránce: políčka jsou otevřená tam, kde rukopis daný tvar aspoň třikrát má, a seřazená podle četnosti v rukopisu; nejčastější slovo vstupu dostane nejčastější políčko.

### Stroje S1 až S3

**Předpovědi, zapsané před měřením.** Všechny tři mají tentýž list a tatáž pravidla opisu, takže by měly shodně splnit délku slova (rozptyl kolem 1,6 až 1,9, slova z jednoho a dvou kusů), šev (0,13 až 0,25 bitu), předpony řádku, konec řádku bez `e`, popisky na `o-`, čtyři jádra 45 až 53 % a délku zápisu kolem jednoho znaku na písmeno. Slovník čekám 2 500 až 3 500 různých slov. Obliba archu bude slabší než v rukopisu, protože se nic neotáčí (P10: asi pětkrát), pořadí oblíbenosti mezi archy zůstane. Liší se tím, jak schovají pořadí řeči:

- **S1 (mřížka po arších):** návaznost slov 0,005 až 0,02, stopa koncovka → jádro pod 0,03, test periody nic nenajde, protože velikost mřížky se po arších mění.
- **S2 (dvojníky):** dvojníky pořadí jen rozředí; návaznost 0,03 až 0,08, tedy nad rukopisem. Móda archu při volbě dvojníka zesílí oblibu archu a pořadí oblíbenosti nechá.
- **S3 (řetěz):** návaznost pod 0,02, ale stopa koncovka → jádro 0,06 až 0,2 a slabší vazba předního a zadního kusu, protože se oba kruhy točí zvlášť; slovník větší, víc slov jednou.

**Co vyšlo, krátce.** Společné části dopadly, jak se čekalo, kromě čtyř jader (41 % u S1, ne 45 až 53 %) a slovníku (2 000 až 2 700 různých slov a jen 34 až 40 % jednou). U S1 vyšla předpověď celá, u S2 hůř (návaznost 0,177), u S3 stopa ještě silnější (0,366) a vazba kusů naopak drží, protože řetěz padá jen na otevřená políčka.

#### Společné: list a opis

**List.** Pergamen s tabulkou: 20 řádků jsou jádra (přední kus bez začátku: nic, `k`, `ch`, `t`, `sh`, `kch`, `tch`, `cth`, `pch`…), 60 sloupců je počet `e` se zadním kusem (`aiin`, `edy`, `y`, `ar`, `ol`, `ey`, `eey`…). Otevřených je 514 políček (tam, kde rukopis daný tvar má aspoň dvakrát), ostatní jsou proškrtnutá. Na horní polovině otevřených políček (podle četnosti) stojí slova seznamu: nejčastější slovo vstupu na nejčastějším políčku. K listu dva lístečky: předpony (konec slova → `l` nebo `ol`, jinak nic) a švu (začátek slova podle posledního znaku slova před ním a prvního znaku nového slova, s podíly z rukopisu). Za odpoledne: list a dva lístečky perem a pravítkem, žádná pohyblivá část.

**Zkratka.** Slovo, které není v seznamu, se píše jedním políčkem: začátek první slabiky (souhlásky do samohlásky) vybere řádek, zbytek první slabiky vybere jedno z volných otevřených políček řádku (těch, kde slovo seznamu nestojí), a druhé nebo třetí nejčastější koncové písmeno textu přidá předponu `l` nebo `ol`. Čtenář pozná zkratku podle toho, že políčko není v seznamu; zkratku dočte jazykem (první slabika a třída konce), jednoznačná je u 5 % zkratek.

**Opis.** (1) Začátek slova (`qo`, `o`, `d`, `y`, `s` nebo nic) podle lístečku švu, jen uvnitř řádku. (2) První slovo řádku dostane začátek z řádku „začátek řádku“, jiný než první znak řádku nad ním. (3) První slovo odstavce dostane `p` nebo `t`. (4) Řádek se láme za slovem bez `e`, když má aspoň o slovo méně, než písař chtěl (8 až 11 slov), nejpozději o slovo později; koncové `r` posledního slova se píše jako `m`. (5) Popisek: slovo s řádkem „nic před tím“, `o` před vysokým znakem. Začátek nenese zprávu, takže list ho nemá.

**Jak se měří.** Jako rodina šifer ([oddíl g](#g-rodina-uspornych-sifer)): 50 textů, jeden z každé jazykové skupiny psané latinkou (první soubor skupiny nad 400 kB), 20 000 slov z každého, mediány. K tomu míry tvaru slova ze skupiny (e), míry archu, vazby `e` a popisků ze skupiny (d) spočítané touž funkcí na rukopisu (bloky po 300 slovech uvnitř archů), okraje řádku, šev a vazba kusů touž funkcí na jazyku A a B. Skript `scripts/archive/machines_synthesis.py`, výpis `data/machines_synthesis/run.log`, řádky `data/machines_synthesis/runs.jsonl`, rukopis `data/machines_synthesis/reference.json`, ukázky `data/machines_synthesis/examples.json`, obrázky `scripts/archive/synthesis_figures.py`.

| | S1 mřížka po arších | S2 dvojníky | S3 řetěz | rukopis |
|---|---|---|---|---|
| fakta z 21 | 13 (nejvíc 16) | 11 | 11 | |
| návaznost slov | **0,000** (50 z 50 do 0,025) | 0,177 (0 z 50) | 0,060 (4 z 50) | 0,005 |
| návaznost jader | 0,000 | 0,066 | 0,091 | 0,000 až 0,003 |
| koncovka → jádro | −0,031 | 0,106 | 0,366 | 0,030 až 0,082 |
| čtyři jádra | 41 % | 39 % | 18 % | 45 a 53 % |
| různých slov na 20 000 | 2 108 (1 275 až 2 684) | 2 022 | 2 722 | 3 290 |
| z nich jednou | 34 % | 35 % | 40 % | 65 až 68 % |
| doloženo v B | 47 % | 44 % | 42 % | |
| rozptyl délky slova | 1,43 | 1,46 | 1,38 | 1,56 |
| slova z 1 / 2 / 3 kusů, nejde rozložit | 60 / 18 / 4 %, 17 % | 57 / 19 / 6 %, 18 % | 40 / 24 / 6 %, 29 % | 57 / 27 / 4 %, 12 % |
| šev | 0,105 | 0,114 | 0,152 | 0,136 / 0,26 / 0,24 |
| vazba předního a zadního kusu | 0,44 | 0,51 | 0,59 | 0,35 (A), 0,32 (B) |
| počet `e` o zadním kusu | 0,36 | 0,38 | 0,35 | 0,12 / 0,42 / 0,41 |
| slova v proškrtnutých políčkách | 10 % | 12 % | 23 % | 2 až 4 % |
| první slovo řádku bez začátku, proti vnitřku | 42 / 53 % | 41 / 52 % | 42 / 54 % | 21 až 23 / 47 až 52 % |
| poslední slovo bez `e`, proti vnitřku | 95 / 59 % | 94 / 57 % | 95 / 58 % | 76 až 87 / 54 až 74 % |
| poslední slovo na `-m`, proti vnitřku | 22 / 3 % | 22 / 3 % | 20 / 3 % | 11 až 18 / 1 až 2 % |
| týž první znak pod sebou (poměr k zamíchání) | 0,41 | 0,41 | 0,42 | 0,39 (A), 0,67 (B) |
| arch → zadní kus | 0,042 | 0,041 | 0,010 | 0,110 / 0,154 / 0,147 |
| pořadová korelace podílů archů; seřazené podíly | 0,73; 0,011 | 0,71; 0,010 | 0,74; 0,003 | 0,67 až 0,70; 0,044 až 0,064 |
| popisky: `o-` před vysokým znakem; na `o` | 100 %; 52 % | 100 %; 55 % | 100 %; 52 % | 80 a 90 %; 54 a 64 % |
| délka zápisu | 0,89 | 0,91 | 0,94 | |

Arch → zadní kus a seřazené podíly jsou nad kusy rozdanými archům náhodně, rukopis po rukou 1 / 2 / 3. Šev rukopisu je táž míra po rukou.

#### S1. List se seznamem slov, mřížka po arších a pravidla opisu

![S1: list s tabulkou a slovy seznamu, lísteček předpon a švu, mřížka z pergamenu; zápis AQUA ve čtyřech polohách mřížky a opis](../../images/stroje/synteza_01_seznam_a_mrizka.svg)

**Z čeho vychází.** Ze všech řádek tabulky požadavků najednou: slovo je jedno políčko listu (stavba, vazba, zarážky, délka), častá slova mají vlastní políčko (těžká hlava slovníku), pořadí řeči schová jen přeházení celých slov (W3, W8, G1), a aby ho test periody neviděl, mění se velikost mřížky po arších (G4). Šev, okraje řádku a popisky jsou pravidla opisu (O10, P2).

**Pomůcka.** List s tabulkou a dva lístečky (výše) a čtyři mřížky z tuhého pergamenu 3 × 3, 4 × 4, 5 × 5 a 6 × 6 s okénky vyříznutými nožem; jedna pohyblivá část, mřížka. Velikost se bere podle pořadí archu (první arch 3 × 3, druhý 4 × 4…), takže ji čtenář zná bez poznámky. Doklad otočné mřížky z doby rukopisu chybí ([oddíl f](#f-otocna-mrizka-g1-az-g4)).

**Vstup.** Slova textu. **Stav.** Mřížka archu, její poloha a kolik okének je plných; nic se neodvozuje z napsaného.

**Krok.**
1. Slovo najdi v seznamu; je-li tam, opiš jeho políčko. Jinak zkratka: řádek podle začátku první slabiky, volné políčko podle jejího zbytku, předpona podle posledního písmene.
2. Napiš ho do dalšího okénka mřížky; po zaplnění okének otoč mřížku o čtvrt kruhu, po čtyřech polohách opiš čtverec po řádcích na voskovou tabulku.
3. Do knihy opiš s pravidly opisu (začátek podle švu, předpona řádku, `p`/`t` odstavce, zlom za slovem bez `e`, `-m`).

**Příklad** (`scripts/archive/machines_synthesis.py examples`, tabulky latinského herbáře; *aqua* je v něm 16. nejčastější slovo):

```
aqua    v seznamu: řádek k, sloupec ar              -> kar
        mřížka 3 × 3 (první arch) ji dá na 3. místo; po slově na -y opis přidá y -> ykar
věta aqua vitae bis in die recipe radicem et folia salviae et coque in vino albo
  po mřížce:  et recipe aqua in vitae folia radicem bis die albo salviae in et coque vino
  políčka:    aiin tcheody kar l pchody kair tcham olchckhd keed eaiin ch l aiin kcheody cheey
              (recipe, vitae, radicem, bis, albo, salviae jsou zkratky; bis má předponu ol)
  opis:       taiin tcheody ykar ol pchody kair tcham dolchckhd / keed seaiin ch ol daiin okcheody cheey
```

**Co vyrobí.** Slova o jednom políčku a krátké předponě bez pořadí řeči; totéž slovo pokaždé s jiným začátkem; šev jen uvnitř řádku; popisky na `o-`.

**Co změřeno.** Tabulka výše. Všechny čtyři míry souhrnné tabulky v pásmu; test periody na 7 textech nic nenajde ([dotesty výše](#dotestovane-veci)). Padá na podílu slov stojících jednou (34 %; ve faktech „hapax share“ na všech 50 textech), na slovníku (2 108 proti 3 290), na bitech na znak a vazbě znaků přes hranici slova, na oblibě archu (0,042 proti 0,11 až 0,15, seřazené podíly čtyřikrát menší) a na shlucích častých slov (1,19, rukopis 1,25 až 2,0). Čtyři jádra 41 % jsou na hranici jazyka A (45 %): slova seznamu mají 60 %, zkratky padají na vzácná políčka. První slovo řádku má začátek častěji než v rukopisu nemá (42 % bez začátku proti 21 až 23 %) a konec řádku bez `e` přestřelí (95 %).

**Verdikt: dává smysl jako nejbližší celek, nerozhodnuto jako pomůcka rukopisu:** jediný stroj, který splní pořadí, četnosti, délku slova, šev, okraje a popisky najednou; slovník je o třetinu menší a slov jednou polovina, protože zkratka jedním políčkem slévá vzácná slova, a obliba archu bez otáčení nestačí.

#### S2. List se seznamem, kde častá slova mají dvojníky

![S2: list, kde slovo et stojí na mnoha políčkách; zápis AQUA a výsledek na dvou arších s různou módou](../../images/stroje/synteza_02_seznam_s_dvojniky.svg)

**Z čeho vychází.** Z otevřené otázky rodiny šifer: stav, který v textu vidět není a přitom četnosti jader nesrovná. Volba mezi dvojníky (historicky homofony nomenklátorů) je takový stav; dvojníci leží na častých políčkách, takže četnosti zůstanou. Móda archu při volbě dvojníka je zkouška, jestli obliba archu může být zvyk písaře (P10).

**Pomůcka.** List jako u S1; seznam má polovinu slov a horní políčka připadnou šedesáti nejčastějším slovům jako dvojníci podle toho, jak často se slovo píše (na latinském herbáři dostane *et* 130 políček). Žádná pohyblivá část.

**Vstup.** Slova. **Stav.** Žádný; móda archu (dva oblíbené konce) v hlavě písaře.

**Krok.**
1. Slovo ze seznamu: vyber jedno z jeho políček, raději (2,5krát) takové, jehož konec je módou archu. Ostatní slova jako zkratka u S1.
2. Opis jako u S1, bez mřížky.

**Příklad.**

```
aqua    v seznamu, jedno políčko: řádek k, sloupec ar -> kar; první slovo odstavce -> pkar
věta    kar tched olpoly l kched pchal pchar ody kair ch par kom l cheey eaiin
        (et jednou jako ody, podruhé jako par)
opis    pkar tched dolpoly l okched ypchal pchar sody kair ch / opar kom ol cheey qeaiin
```

**Co vyrobí.** Totéž slovo pokaždé jinak; pořadí řeči rozředěné.

**Co změřeno.** Návaznost slov 0,177 (nejníž 0,033), jader 0,066, koncovka → jádro 0,106; ostatní jako S1. Móda archu nezesílí oblibu archu (0,041).

**Verdikt: nedává smysl.** Volní dvojníci pořadí neschovají, jen ho rozředí, a na oblibu archu nestačí; zbývající otázka rodiny šifer má tedy odpověď „ne, aspoň v téhle podobě“.

#### S3. List na řetězu s dorazem (kolo se dvěma prsteny)

![S3: list, lísteček švu a kolo se dvěma prsteny (jádra a sloupce listu); zápis AQUA a pootočení po slově](../../images/stroje/synteza_03_seznam_na_retezu.svg)

**Z čeho vychází.** Z O2 a O10, jediných strojů, které pořadí schovaly stavem, přenesených na list se slovy: místo slabik se po řetězu posouvá políčko celého slova. Zarážky listu (proškrtnutá políčka) mají udržet vazbu kusů, kterou M7 B ničí.

**Pomůcka.** List a lístečky jako u S1 a kolo ze dvou prstenů pergamenu na čepu: vnitřní prsten jader má 34 míst (častá jádra víckrát: nic osmkrát, `k` pětkrát, `ch` třikrát), vnější prsten 60 sloupců listu. Dvě pohyblivé části.

**Vstup.** Slova. **Stav.** Pootočení obou prstenů, dané právě napsaným slovem; na začátku řádku klid.

**Krok.**
1. Najdi políčko slova (seznam nebo zkratka jako u S1).
2. Řádek čti o tolik míst dál na vnitřním prstenu, sloupec o tolik dál na vnějším, kolik ukazuje pootočení; padne-li to na proškrtnuté políčko, jdi k dalšímu otevřenému v řádku.
3. Pootoč vnitřní prsten o tolik míst, kolikátý je napsaný sloupec, vnější o tolik, kolikáté je místo napsaného jádra. Na začátku řádku vrať oba do klidu.
4. Opis jako u S1.

**Příklad.**

```
aqua    první slovo řádku, klid: řádek k, sloupec ar -> kar; potom vnitřní prsten o 3, vnější o 8
věta    kar pod olchckhol eeor keed shckhedy cthes eor chkaly am teol shckhedy aiiin keey al
opis    tkar pod solchckhol seeor okeed shckhedy cthes yeor chkaly dam / daiin okcheody tcheos okeey sal
```

**Co vyrobí.** Slova listu přeházená řetězem; vazba kusů zůstane (0,59), protože se píše jen do otevřených políček.

**Co změřeno.** Koncovka → jádro 0,366, čtyři jádra 18 %, návaznost slov 0,060 (O2 nad slabikami 0,007: řádek o deseti slovech začíná z klidu a častá slova jsou pak vidět), slova v proškrtnutých políčkách 23 %, arch → zadní kus 0,010; zpět jednoznačně jen 57 % slov, protože víc sloupců řádku dorazí na totéž otevřené políčko.

**Verdikt: nedává smysl.** Řetěz nad listem nechá silnou stopu, srovná jádra a smaže oblibu archu; drží jen vazbu kusů.

#### Co z toho plyne

- **Pořadí řeči schová bez stopy jen přeházení celých slov.** Stav po slově (S3, M7 B, O2) nechá stopu nebo srovná jádra, dvojníky (S2) pořadí jen rozředí, pevné krokování po slově, které by řídilo aspoň polovinu slov, vylučují periody kol. U S1 pořadí schová mřížka: bez ní má týž stroj návaznost slov 0,13 až 0,14.
- **Délka slova, okraje řádku a popisky jdou do stroje vložit pravidly opisu a tabulkou; šev takhle vložit nejde (0,105 proti 0,24 až 0,26):** jedno políčko na slovo, krátká předpona a pravidla opisu je dají u všech tří strojů, nezávisle na tom, jak se schovává pořadí. Vložené ale není vysvětlené: políčka jsou slova rukopisu bez začátku a pravidlo popisku (`o` před vysoký znak) je ve stroji napsané natvrdo, takže 100 % u popisků je z konstrukce, ne z měření. Pravidlo opisu „začátek podle posledního znaku“ vyrobí asi 40 % švu rukopisu; zbytek sedí v těle slova.
- **Zbývají dvě věci, které nesplní žádný ze 74 strojů:** slovník s dvěma třetinami slov stojících jednou (zkratka jedním políčkem slévá vzácná slova, hláskování po slabikách dá dlouhá slova) a obliba archu bez otáčení (pevný list dá třetinu). Obojí by mohlo mít společnou příčinu, kterou list nemá: vzácná slova psaná pokaždé trochu jinak podle archu. To je další otázka, ne výsledek. Co slova stojící jednou jsou, se od 5. 10. prověřuje: po volném rozdělení slitých slov jich v textu odstavců zbývá asi 1 215 a rychlý počet říká, že 1 110 z nich jde zapsat jako řetízek dvou až čtyř běžných slov. Hotový výsledek to není; do té doby platí první z těch dvou věcí jen s výhradou.
- **Kruh.** Z 15 měr, které má S1 v jednotné cestě měření v rozsahu proti textu, jak je psán, dělá mřížka dvě (návaznost slov, opakované dvojice), text vstupu dvě a zbytek tabulky. Týž stroj nad zamíchanými slovy vstupu má 13 / 17 / 15 / 13 měr z 36, S1 sám 15 / 15 / 15 / 14. S1 tedy ukazuje, že jde postavit stroj, který pořadí schová a tabulky rukopisu nepokazí; není to stroj, který by z textu vyrobil něco, co rukopis má ([třetí recenze](../pozorovani/recenze_2026-10-06.md)).

### Stroje S4 až S8: velký list, přívěsek a dlouhé kotouče

> !! **Dvouvrstvý slovník díru S1 nezavře.** Větší list a přívěsek nesoucí konec slova (S5a) přidají slovník (3 064 slov proti 2 108) a rozptyl délky, slov stojících jednou je ale 42 % proti 65 až 68 %. Všechna vzácná slova udrží jen úplný glosář (S8: 4 750 slov, 64 % jednou), a ten vrátí slova vázaná na místo v textu, která rukopis nemá. Obliba archu je u všech strojů jen téma vstupu a zůstává na třetině.

**Z čeho vychází.** Ze dvou vrstev slovníku (`docs/FAKTA.md` A16): do vzorce přední kus + počet `e` + zadní kus padne 72 % slov a jen 1 397 různých; zbylých 28 % nese dvě třetiny slovníku a z 81 % jde rozříznout na dvě slova ve vzorci, typicky `l` nebo `ol` před běžným slovem. S1 má 514 políček a předponu jen u zkratek. Otázka RemoteFox: kolik z jeho díry dělá velikost listu, kolik přívěsek a jestli pomůžou delší kotouče.

**Předpovědi, zapsané před měřením** (v docstringu `scripts/archive/machines_appended.py`). S4: 2 800 slov, 40 % jednou. S5a: 3 200 slov, 45 %, rozptyl délky 1,55, pětina slov s přívěskem. S5b: 4 500 slov a 55 % jednou, stejně i nad zamíchaným vstupem; obliba zadního kusu se nezmění, obliba prvního znaku aspoň zdvojnásobí. S6: návaznost 0,03, stopa 0,25, čtyři jádra 22 %, 3 500 slov. S7: čtyři jádra 45 %, 1 800 slov, vazba kusů 0,25. S8: 5 500 slov, 62 % jednou, vlastní slova 0,3 na dokument a poměr vázaných slov 1,45.

**Co vyšlo, krátce.** S4, S5a a S8 podle předpovědi. U S5b obliba archu z volby přívěsku nevznikla vůbec. S6 dopadl hůř, než se čekalo: návaznost 0,330 místo 0,03 a slovník nepřibyl. U S7 vyšla vazba kusů opačně (0,77).

#### Společné: velký list a přívěsky

**Velký list.** Tabulka S1 s otevřeným každým políčkem, kde rukopis daný tvar má aspoň jednou: 49 řádků (jádra), 156 sloupců (počet `e` se zadním kusem), 1 016 otevřených políček. Číslo 1 397 z A16 počítá slova i se začátkem, který list nemá a dodává ho opis.

**Přívěsky.** Krátké kusy, které rukopis lepí před slovo, odečtené ze slov mimo vzorec rozříznutých na kus do dvou znaků a slovo ve vzorci, podle prvního znaku toho slova: před `k` `l` 355, `ol` 315, `che` 112, `she` 71; před `ch` `l` 276, `ol` 128, `r` 40; před `a` `r` 134, `ol` 85, `or` 74; před `o` `ch` 405, `l` 140, `sh` 121. Nejvýš šest na znak. Smí se použít jen přívěsek, se kterým slovo vypadne ze vzorce, jinak by se četlo jako jiné políčko (`ch` + `ol` = `chol`).

**Jak se měří.** Jako S1 až S3: 50 textů, 20 000 slov, mediány, tytéž funkce. K tomu lokalita slov (`docs/FAKTA.md` P43: vlastní opakované slovo na dokument o 90 slovech a poměr slov vázaných na odstavec, slova bez začátku), podíl slov mimo vzorec, obliba archu na prvním znaku za začátkem a čitelnost zpět. **Kontrola na kruh:** tentýž stroj nad týmž textem se zamíchanými slovy vstupu. Skript `scripts/archive/machines_appended.py`, souhrn `data/results/2026-10-03_machines_appended/summary_run.txt`, tabulky a příklady `data/results/2026-10-03_machines_appended/tables_run.txt`, řádky `data/results/2026-10-03_machines_appended/runs.jsonl`.

| | S1 | S4 | S5a | S5b | S6 | S7 | S8 | rukopis |
|---|---|---|---|---|---|---|---|---|
| fakta z 21 | 13 | 12 | 12 | 10 | 10 | 14 | 12 | |
| návaznost slov | 0,000 | 0,000 | 0,000 | 0,000 | 0,330 (0 z 50 do 0,025) | 0,000 | 0,000 | 0,005 |
| koncovka → jádro | −0,031 | −0,028 | −0,030 | −0,032 | 0,652 | −0,029 | −0,024 | 0,030 až 0,082 |
| čtyři jádra | 41 % | 41 % | 40 % | 31 % | 36 % | 33 % | 41 % | 45 a 53 % |
| různých slov na 20 000 | 2 108 | 2 790 | 3 064 | 4 550 | 2 096 | 1 988 | 4 750 | 3 290 (sloučeno), 4 261 (jak je v přepisu) |
| z nich jednou | 34 % | 38 % | 42 % | 50 % | 30 % | 41 % | 64 % | 65 až 68 % |
| doloženo v B | 47 % | 46 % | 43 % | 41 % | 40 % | 34 % | 45 % | |
| rozptyl délky slova | 1,43 | 1,41 | 1,60 | 1,60 | 1,21 | 1,50 | 1,51 | 1,56 |
| slova mimo vzorec | 12 % | 8 % | 22 % | 31 % | 1 % | 26 % | 15 % | 27,5 % |
| vazba předního a zadního kusu | 0,44 | 0,48 | 0,45 | 0,29 | 0,60 | 0,77 | 0,34 | 0,35 (A), 0,32 (B) |
| slova v proškrtnutých políčkách | 10 % | 8 % | 5 % | 8 % | 20 % | 17 % | 6 % | 2 až 4 % |
| šev | 0,105 | 0,101 | 0,099 | 0,105 | 0,117 | 0,078 | 0,098 | 0,136 / 0,26 / 0,24 |
| arch → zadní kus | 0,042 | 0,054 | 0,056 | 0,053 | 0,007 | 0,050 | 0,047 | 0,110 / 0,154 / 0,147 |
| arch → první znak za začátkem | 0,026 | 0,027 | 0,026 | 0,025 | 0,001 | 0,029 | 0,057 | 0,100 / 0,076 / 0,082 |
| vlastní opakované slovo na dokument | 0,02 | 0,04 | 0,06 | 0,07 | 0,00 | 0,05 | 0,28 | 0,07 / 0,05 / 0,01 |
| poměr slov vázaných na odstavec | 1,27 | 1,33 | 1,36 | 1,31 | 1,04 | 1,26 | 1,38 | 1,13 / 1,15 / 1,08 |
| vstup určen jednoznačně | 69 % | 80 % | 81 % | 80 % | 2 % | 19 % | 100 % | |
| délka zápisu | 0,89 | 0,88 | 0,94 | 0,96 | 0,88 | 0,97 | 0,91 | |

Okraje řádku a popisky vyšly u všech jako u S1 (dělá je opis). Vstupní texty samy: 3 442 různých slov, 57 % jednou, vlastní slova 0,33, poměr vázaných 1,45.

**Co je vložené a co je zkouška.** Políčka, přívěsky, šev a pravidla řádku jsou odečtené z rukopisu, takže tvar a délka slova, šev, okraje, popisky, zavřená políčka, „doloženo v B“ a podíl mimo vzorec vyjdou z velké části zadarmo. Zkouška jsou slova jednou, slovník, obliba archu, lokalita, návaznost, stopa a čtyři jádra. Kontrola se zamíchaným vstupem: slovník a slova jednou vyjdou u každého stroje stejně (dělají je četnosti slov vstupu a tabulka, ne pořadí); obliba archu spadne u všech na 0,000 a lokalita na poměr 1,00, obojí je tedy téma vstupu a stroj k němu nic nepřidá; návaznost S6 zůstane 0,267, vyrábí ji řetěz.

#### S4. Velký list

**Z čeho vychází.** Z otázky, kolik z díry S1 dělá velikost listu. **Pomůcka.** List S1 s 1 016 otevřenými políčky; na horní polovině slova seznamu, zbytek pro zkratky. Lístečky a mřížky jako S1. **Vstup, stav, krok.** Jako S1.

**Příklad** (tabulky latinského herbáře):

```
aqua    v seznamu: řádek k, sloupec ar -> kar; v opisu qokar
věta po mřížce:  in aqua recipe et vitae die bis radicem folia in salviae albo et vino coque
políčka:         l kar tchaly aiin cthan kshey pcheeody keain kair l chiin cthes aiin cheey ail
opis:            pl qokar tchaly daiin cthan qokshey qopcheeody okeain okaim / l chiin cthes aiin cheey dail
```

**Co vyrobí.** Totéž co S1 s větším seznamem (77 % slov ze seznamu místo 68 %). **Co změřeno.** 2 790 různých slov (1 571 až 3 611), 38 % jednou, vstup jednoznačně u 80 % slov. Ostatní jako S1.

**Verdikt: nedává jako oprava S1.** Dvojnásobný list přidá třetinu slovníku a čtyři body slov jednou; díra je jinde.

#### S5. Velký list a přívěsek

**Z čeho vychází.** Z druhé vrstvy slovníku: čtvrtina slov má před běžným slovem krátký kus. Dvě podoby toho, co kus nese.

**Pomůcka.** List S4 a lísteček přívěsků podle prvního znaku políčka. **Vstup.** Slova. **Stav.** Mřížka archu; u S5b navíc móda archu v hlavě písaře.

**Krok S5a.** Slovo mimo seznam dostane místo předpony přívěsek podle posledního písmene: nejčastější poslední písmena žádný, další první, druhý… přívěsek, který před políčko smí. Přívěsek zároveň říká, že slovo není ze seznamu.

**Krok S5b.** S4, a písař před 26 % slov bez předpony přilepí přívěsek podle chuti, 2,5krát častěji jeden ze dvou, které má na archu v oblibě. Nic nenese, čtenář ho sundá.

**Příklad.**

```
aqua    S5a i S5b: kar (v seznamu, bez přívěsku)
S5a     recipe -> ol + tchaly = oltchaly, vitae -> she + cthan = shecthan, salviae -> r + chiin = rchiin
        opis: tl kar doltchaly daiin shecthan okshey qopcheeody ykeain kaim / ol rchiin cthes aiin cheey dail
S5b     et jednou aiin, podruhé olaiin; salviae lchiin
        opis: pl qokar tchaly dolaiin cthan ykshey qopcheeody ykeain okair ol / olchiin cthes aiin cheey dail
```

**Co změřeno.** S5a: přívěsek u 21 % slov, 3 064 různých slov (1 604 až 4 166), 42 % jednou, rozptyl délky 1,60, mimo vzorec 22 %, zavřená políčka 5 %, vstup jednoznačně u 81 %. Obliba archu 0,056, poměr vázaných slov 1,36. S5b: 4 550 slov a 50 % jednou, nad zamíchaným vstupem 4 532 a 50 %; obliba prvního znaku 0,025 (S4 0,027), z módy písaře samotné 0,007 (rukopis 0,076 až 0,100); čtyři jádra 31 %, slovo se rozloží jedním způsobem jen u 72 %.

**Verdikt: S5a dává smysl jako zlepšení S1, díru nezavírá; S5b nedává.** S5a je rukopisu blíž než S1 ve slovníku, délce slova a podílu mimo vzorec a nic neztrácí; slov jednou má 42 % a oblibu archu třetinovou. Volná vata slovník nafoukne kostkou, pokazí jádra a oblibu archu v téhle síle nevyrobí.

#### S6. Dlouhé kotouče se zarážkami a řetězem

**Z čeho vychází.** Z A16: kusů je víc než sedmnáct, a z řetězu s dorazem (M7 B, O2, S3). **Pomůcka.** Dva kotouče na čepu, žádný seznam: přední s 49 jádry na 154 místech, zadní se 156 počty `e` a zadními kusy na 347 místech (častý kus víckrát), zavřené kombinace jako zarážky. Kotouč s 347 místy má při čitelném písmu přes půl metru. **Vstup.** Slova. **Stav.** Pootočení obou kotoučů podle napsaného slova.

**Krok.**
1. Začátek první slabiky nastaví přední kotouč, její zbytek zadní; na zavřené kombinaci jdi k další otevřené.
2. Čti o pootočení dál.
3. Přední kotouč otoč o místo napsaného zadního kusu, zadní o místo napsaného jádra; na začátku řádku klid.
4. Opis jako S1, bez mřížky.

**Příklad.**

```
aqua    první slovo řádku, klid: jádro nic, sloupec aiin -> aiin; potom kotouče o 0 a 0
věta    aiin kchol keel al kail chy y ky ey aly chy tal shcthdy shtaiin aiin
opis    taiin qokchol okeel dal okail chy dy / dy ar pshod chl kal shcthal cheor okoin
```

**Co změřeno.** Návaznost slov 0,330 (nejníž 0,158, žádný text do 0,025) a 0,267 i nad zamíchaným vstupem; koncovka → jádro 0,652; 2 096 slov, 30 % jednou; rozptyl délky 1,21; zavřená políčka 20 %; obliba archu 0,007; zpět jde určit 2 % slov, protože víc nastavení dopadne na totéž místo a slova se stejnou první slabikou splývají.

**Verdikt: nedává smysl.** Delší kotouče slovník nespraví, řetěz nad nimi nechá stopu osmkrát silnější než rukopis a text nejde přečíst.

#### S7. Dlouhé kotouče, přívěsek, mřížka po arších

**Z čeho vychází.** S6 bez řetězu. Dva kotouče se zarážkami bez otáčení jsou totéž co list, takže se od S5a liší jen tím, že nemá seznam slov. **Pomůcka.** Kotouče S6 v klidu, lísteček přívěsků, mřížky S1. **Stav.** Mřížka archu.

**Krok.** První slabika nastaví kotouče jako u S6; poslední písmeno dá přívěsek jako u S5a (čtvrtina slov); mřížka a opis jako S1.

**Příklad.**

```
aqua    jádro nic, sloupec aiin -> aiin; v opisu saiin
věta    y chckhedy aiin oley kchol cthar chckhaiin chcthody tail raly cheo oley y kar lkchol
opis    ty chckhedy saiin doley qokchol cthar chckhaiin chcthody tail oraly / cheo soley dy qokar olkchol
```

**Co změřeno.** 1 988 slov (818 až 4 028), 41 % jednou, čtyři jádra 33 %, vazba kusů 0,77, doloženo v B 34 %, zavřená políčka 17 %, šev 0,078, zpět 19 %.

**Verdikt: nedává smysl.** Bez seznamu splývají slova se stejnou první slabikou a častá slova vstupu svážou oba kotouče dvakrát silněji než rukopis.

#### S8. Velký list jako úplný glosář

**Z čeho vychází.** Z horní meze: kolik ze vstupu udrží políčko s přívěskem, když má každé slovo vlastní tvar. **Pomůcka.** List S4 a glosář všech slov textu seřazených podle četnosti (na 20 000 slov kolem 3 400 hesel): první dávka na holých políčkách, další na týchž políčkách s prvním, druhým… přívěskem. Mřížky a lístečky jako S1. Glosář o tisících hesel z 15. století doložený není.

**Krok.** Najdi slovo v glosáři, napiš políčko a přívěsek jeho dávky; mřížka a opis jako S1.

**Příklad.**

```
aqua    16. nejčastější slovo: řádek k, sloupec ar -> kar; v opisu qokar
        recipe (není mezi prvními 1 016) -> al + kair = alkair
opis    paiin dalkair qokar ol setchol okair okeain opcheeody okshey cthes / qetchdy ol aiin dail cheey
```

**Co změřeno.** 4 750 slov (1 840 až 10 081), 64 % jednou, přívěsek u 14 % slov, vstup jednoznačně u 100 % (u textů se slovníkem nad kapacitu listu míň). Vlastní opakované slovo 0,28 na dokument (rukopis 0,01 až 0,07, holý vstup 0,33), poměr vázaných slov 1,38 (rukopis 1,08 až 1,15).

**Verdikt: nedává smysl jako pomůcka, platí jako mez.** Slova stojící jednou jdou vyrobit jen tak, že vzácné slovo vstupu dostane vlastní tvar; pak ale zůstane vidět, o čem text je, a to rukopis neukazuje.

#### Co z S4 až S8 plyne

- **Díra S1 je ve zkratce, ne ve velikosti listu.** Dvojnásobný list přidá čtyři body slov jednou, přívěsek další čtyři; úplný glosář třicet.
- **Slova jednou a lokalita jdou proti sobě.** Stroj, který vzácná slova vstupu slévá (S1, S4, S5a), má málo slov jednou; stroj, který je drží (S8), má vlastní slova dokumentu jako text. Rukopis má obojí naráz: 65 až 68 % slov jednou a skoro žádná vlastní opakovaná slova.
- **Obliba archu není ve stroji.** U všech strojů je celá ze vstupu (nad zamíchaným vstupem 0,000) a stojí na třetině rukopisu; volba přívěsku podle módy dala v zkoušené síle 0,007 bitu.
- **Řetěz nad dlouhými kotouči je horší než nad krátkými.**
- Dávka neprošla nezávislou recenzí.

## Stroje proti rukopisu s rozdělenými slitými slovy

> !! **Proti rukopisu s rozdělenými slitými slovy nesedí taky nic, jen jinak.** Odlitý rukopis má menší slovník (1 894 slov na 20 000), čtyři jádra dělají 69 % slov a návaznost slov v B je 0,033. List se seznamem slov (S1, S4, S5a, S8) tím vypadne z pásma čtyř jader (45 až 48 %) a ztratí první místo; do všech čtyř pásem se vejde mřížka nad slabikami (G1, G4), mimo tabulku Naibbe a návod pro písaře. Slova psaná jednou (63 % u opatrného řezu) nemá žádný stroj.

Krátký kus (`l`, `ol`, `r`…) se v rukopisu píše dohromady s dalším slovem (`docs/FAKTA.md` A17) a všechny stroje se měřily proti téhle slité podobě. `docs/pozorovani/odlity_korpus.md` má rukopis s rozdělenými slitými slovy, jeho vlastnosti vedle sebe a přeměřené stroje; tady je jen nová souhrnná tabulka. Stroj se před měřením rozřízne stejnou funkcí jako rukopis. Pásma čtyř měr jsou z odlitého rukopisu: návaznost slov −0,013 až 0,053, čtyři jádra 50 až 74 %, aspoň 1 151 různých slov, délka do 2,0. V závorce je táž míra na textu, jak ho stroj napsal, proti rukopisu jak je psán a na týchž textech (ty jsou výběrem z textů staré tabulky, proto se čísla od ní mírně liší). Skript `scripts/archive/analysis/unglued_machines.py`, výpisy `data/unglued/machines_summary_run.txt` a `data/unglued/machines_table_run.txt`, řádky `data/unglued/machines_runs.jsonl`.

### Souhrnná tabulka proti odlitému rukopisu

Tabulka měří proti rukopisu odlitému opatrně (`data/unglued/careful.txt`), se čtyřmi pásmy zvolenými ručně. Je to dřívější srovnání z noci 4. 10. 2026 a zůstává jako záznam. Dnešní cesta měření je v [Jak měříme](../distributed/system.md): stroje proti tabulkám čtyř korpusů s rozsahy z půlek; výsledek je ve [výsledcích strojů](../distributed/korpusy/vysledky_stroju.md): typický stroj má v rozsahu 10 až 11 měr z 36, jiná část rukopisu 21 až 28, vzorek téhož textu 36. Korpus „opatrně rozdělený“ má tam navíc sejmutý šum a znak navíc na začátku řádku a odstavce, proto se jeho čísla od zdejších mírně liší (různých slov na 20 000 v B 1 708 místo 1 894).

| nové místo | staré | stroj | textů | slov rozříznuto | v pásmu (dřív) | návaznost slov (dřív) | čtyři jádra (dřív) | různých slov na 20 000 (dřív) | z nich jednou (dřív) | fakta z 21 (dřív) | na čem padá teď (dřív) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | **rukopis odlitý opatrně, B (A)** | | 17,9 % | 4 | 0,033 (A 0,007) | 69 % (A 55 %) | 1 894 (A 1 764) | 63 % | 21 (A 14) | |
| 1 | 12 | G1 čtverec, slovo v okénku | 13 | 29 % | 4 (3) | 0,049 (0,028) | 56 % (27 %) | 1 389 (2 451) | 32 % (33 %) | 10 (7) | slova jednou, lokalita slov (perioda) |
| 2 | 36 | G4 mřížka podle archu | 13 | 30 % | 4 (2) | 0,052 (0,031) | 57 % (27 %) | 1 348 (2 425) | 31 % (32 %) | 10 (6) | slova jednou, lokalita slov (návaznost) |
| 3 | 17 | dvojice, oba kruhy se točí | 10 | 21 % | 3 (2) | 0,036 (0,014) | 61 % (34 %) | 420 (487) | 0 % (0 %) | 14 (12,5) | slovník (stopa) |
| 4 | 51 | jen první slabika | 10 | 27 % | 3 (1) | 0,250 (0,284) | 58 % (31 %) | 1 884 (3 205) | 37 % (37 %) | 12,5 (10) | návaznost (návaznost) |
| 5 | 1 | S1 list se seznamem, mřížka po arších, opis | 25 | 10 % | 3 (4) | 0,011 (0,000) | 48 % (44 %) | 1 565 (2 093) | 33 % (34 %) | 12 (13) | jádra (slova jednou, arch) |
| 6 | 3 | S4 velký list (1 016 políček), mřížka po arších | 25 | 6 % | 3 (4) | 0,006 (0,000) | 46 % (43 %) | 2 238 (2 781) | 37 % (38 %) | 12 (13) | jádra (slova jednou, arch) |
| 7 | 4 | S8 list jako úplný glosář, přívěsek = dávka | 25 | 8 % | 3 (4) | 0,001 (0,000) | 48 % (43 %) | 2 850 (4 410) | 50 % (63 %) | 12 (12) | jádra (lokalita slov) |
| 8 | 50 | běžící klíč u poloviny slov | 10 | 33 % | 3 (1) | 0,055 (0,032) | 50 % (18 %) | 2 662 (4 699) | 44 % (42 %) | 11,5 (9,5) | návaznost (jádra) |
| 9 | 7 | G2 čtverec z půlek | 13 | 0 % | 3 (3) | 0,001 (0,001) | 53 % (53 %) | 783 (783) | 11 % (11 %) | 11 (11) | slovník (slovník) |
| 10 | 20 | běžící klíč u tří čtvrtin slov | 10 | 35 % | 3 (2) | 0,021 (0,000) | 44 % (10 %) | 3 156 (5 502) | 42 % (40 %) | 11 (12) | jádra (jádra) |
| 11 | 46 | M6 A slabiky, kotouč za arch | 10 | 29 % | 3 (1) | 0,400 (0,611) | 56 % (27 %) | 2 080 (3 554) | 41 % (40 %) | 11 (9,5) | návaznost (návaznost) |
| 12 | 53 | řádek na přeskáčku | 10 | 29 % | 3 (1) | 0,154 (0,163) | 56 % (27 %) | 2 107 (3 580) | 41 % (41 %) | 11 (9) | návaznost (návaznost) |
| 13 | 15 | S7 dlouhé kotouče, přívěsek, mřížka | 10 | 12 % | 3 (2) | 0,041 (0,001) | 43 % (32 %) | 1 490 (1 922) | 40 % (41 %) | 11 (13,5) | jádra (slovník, vazba kusů) |
| 14 | 52 | běžící klíč u čtvrtiny slov | 10 | 31 % | 3 (1) | 0,149 (0,188) | 53 % (23 %) | 2 419 (4 243) | 43 % (43 %) | 10,5 (9) | návaznost (návaznost) |
| 15 | 6 | S5b velký list, přívěsek podle módy archu | 10 | 22 % | 3 (3) | 0,008 (0,000) | 49 % (31 %) | 2 614 (4 528) | 49 % (51 %) | 10,5 (10,5) | jádra (jádra, arch) |
| 16 | 2 | S5a velký list, přívěsek nese konec slova, mřížka | 25 | 5 % | 3 (4) | 0,011 (0,000) | 45 % (43 %) | 2 631 (2 963) | 42 % (42 %) | 10 (12) | jádra (slova jednou, arch) |
| 17 | 13 | G3 pásek přes dva řádky | 13 | 30 % | 3 (3) | 0,060 (0,045) | 56 % (27 %) | 1 417 (2 509) | 31 % (32 %) | 10 (6) | návaznost (perioda) |
| 18 | 8 | O10 řetěz a zvyky okrajů | 9 | 0 % | 3 (3) | 0,011 (0,010) | 45 % (45 %) | 1 313 (1 359) | 22 % (23 %) | 9 (11) | jádra (slovník) |
| 19 | 21 | M6 B slabiky, točí se po slově | 10 | 30 % | 3 (2) | 0,020 (0,002) | 45 % (15 %) | 2 430 (4 067) | 42 % (41 %) | 9 (11) | jádra (jádra) |
| 20 | 10 | M7 B dva kotouče, točí se po slově | 25 | 0 % | 3 (3) | 0,004 (0,004) | 52 % (52 %) | 853 (853) | 2 % (2 %) | 8 (9) | slovník (slovník) |
| 21 | 5 | W8 nomenklátor, zkratka, mřížka, šev | 13 | 2 % | 3 (4) | 0,017 (0,004) | 44 % (43 %) | 3 871 (4 133) | 71 % (71 %) | 7 (8) | jádra (délka slova) |
| 22 | 37 | trojice písmen | 10 | 15 % | 3 (2) | 0,120 (0,124) | 62 % (47 %) | 1 376 (1 736) | 9 % (8 %) | 6 (7) | návaznost (návaznost) |
| 23 | 11 | W2 otočení po slově | 4 | 11 % | 3 (3) | 0,004 (0,000) | 35 % (23 %) | 8 078 (11 520) | 89 % (90 %) | 4,5 (7) | jádra (slovník) |
| 24 | 62 | M7b a hranol, slabika jako číslo | 10 | 0 % | 3 (1) | 0,955 (0,955) | 57 % (57 %) | 1 248 (1 248) | 32 % (32 %) | 4,5 (3,5) | návaznost (vazby) |
| 25 | 18 | M1 kotouč se třemi kruhy | 10 | 15 % | 2 (2) | 0,149 (0,165) | 70 % (52 %) | 414 (484) | 2 % (1 %) | 15 (13) | návaznost, slovník (návaznost) |
| 26 | 19 | souhlásky | 10 | 14 % | 2 (2) | 0,085 (0,070) | 70 % (54 %) | 402 (472) | 2 % (2 %) | 15 (13) | návaznost, slovník (návaznost) |
| 27 | 45 | výplň | 10 | 19 % | 2 (1) | 0,060 (0,079) | 65 % (47 %) | 1 776 (2 878) | 44 % (44 %) | 12 (11) | návaznost, délka (návaznost) |
| 28 | 44 | M6 C slabiky, běžící klíč | 10 | 35 % | 2 (1) | 0,022 (0,000) | 44 % (10 %) | 3 084 (5 491) | 42 % (41 %) | 11 (11) | jádra, délka (jádra) |
| 29 | 49 | slabiky, krok po řádku | 10 | 33 % | 2 (1) | 0,099 (0,091) | 49 % (16 %) | 2 273 (3 891) | 44 % (41 %) | 10,5 (10) | návaznost, jádra (návaznost) |
| 30 | 48 | P7 mřížka na tabulce | 10 | 0 % | 2 (1) | 0,115 (0,115) | 56 % (56 %) | 829 (829) | 5 % (5 %) | 10,5 (10) | návaznost, slovník (arch) |
| 31 | 23 | S3 list na řetězu s dorazem | 10 | 10 % | 2 (2) | 0,075 (0,055) | 26 % (19 %) | 1 716 (2 706) | 31 % (40 %) | 10 (11) | návaznost, jádra (stopa, jádra) |
| 32 | 33 | O6 výplň na okrajích | 9 | 0 % | 2 (2) | 0,184 (0,184) | 57 % (57 %) | 749 (749) | 9 % (9 %) | 10 (9) | návaznost, slovník (rozmanitost) |
| 33 | 26 | O9 kontrolní slovo | 9 | 0 % | 2 (2) | 0,224 (0,224) | 52 % (52 %) | 755 (755) | 8 % (8 %) | 10 (10) | návaznost, slovník (konec řádku) |
| 34 | 47 | P2 klidová poloha | 10 | 0 % | 2 (1) | 0,560 (0,560) | 36 % (36 %) | 1 342 (1 342) | 26 % (26 %) | 9,5 (9,5) | návaznost, jádra (návaznost) |
| 35 | 58 | P10 dvě sady kotoučů | 10 | 0 % | 2 (1) | 0,833 (0,833) | 63 % (63 %) | 652 (652) | 13 % (13 %) | 9,5 (8) | návaznost, slovník (návaznost) |
| 36 | 9 | O2 řetěz s dorazem | 9 | 0 % | 2 (3) | 0,007 (0,007) | 46 % (46 %) | 987 (987) | 7 % (7 %) | 9 (10) | jádra, slovník (slovník) |
| 37 | 22 | S2 list s dvojníky slov | 10 | 12 % | 2 (2) | 0,247 (0,191) | 46 % (40 %) | 1 399 (1 996) | 35 % (35 %) | 9 (11) | návaznost, jádra (návaznost) |
| 38 | 25 | O5 sloupec jako druhá zpráva | 9 | 3 % | 2 (2) | 0,255 (0,265) | 46 % (44 %) | 1 186 (1 520) | 27 % (36 %) | 9 (10) | návaznost, jádra (směr) |
| 39 | 57 | P6 zarážky | 10 | 0 % | 2 (1) | 0,638 (0,638) | 67 % (67 %) | 388 (388) | 6 % (6 %) | 9 (8) | návaznost, slovník (návaznost) |
| 40 | 35 | P9 seznam archu | 10 | 0 % | 2 (2) | 0,547 (0,547) | 51 % (51 %) | 781 (781) | 5 % (5 %) | 9 (8) | návaznost, slovník (arch) |
| 41 | 16 | S6 dlouhé kotouče na řetězu | 10 | 0 % | 2 (2) | 0,312 (0,312) | 36 % (36 %) | 2 126 (2 136) | 30 % (30 %) | 8 (10) | návaznost, jádra (návaznost, stopa) |
| 42 | 24 | O1 značka řádku | 9 | 2 % | 2 (2) | 0,199 (0,196) | 46 % (45 %) | 1 191 (1 459) | 25 % (31 %) | 8 (10) | návaznost, jádra (značka) |
| 43 | 34 | O8 počítadlo řádků | 9 | 3 % | 2 (2) | 0,213 (0,209) | 47 % (46 %) | 1 272 (1 624) | 27 % (36 %) | 7 (9) | návaznost, jádra (kruh) |
| 44 | 41 | W4 zkratka | 4 | 22 % | 2 (2) | 0,206 (0,176) | 40 % (24 %) | 3 737 (7 060) | 64 % (66 %) | 6,5 (5) | návaznost, jádra (návaznost) |
| 45 | 61 | W6 slabiky podle kotouče | 4 | 12 % | 2 (1) | 0,257 (0,212) | 34 % (24 %) | 5 804 (7 882) | 71 % (71 %) | 6,5 (5,5) | návaznost, jádra (návaznost) |
| 46 | 40 | W7 nomenklátor a zkratka | 4 | 2 % | 2 (2) | 0,084 (0,069) | 39 % (39 %) | 5 366 (5 771) | 74 % (74 %) | 6 (5,5) | návaznost, jádra (návaznost) |
| 47 | 60 | P5 přední kotouč se nevrací | 10 | 0 % | 2 (1) | 0,362 (0,362) | 61 % (61 %) | 854 (854) | 1 % (1 %) | 6 (6) | návaznost, slovník (setrvačnost) |
| 48 | 42 | W1 slabiky za sebou | 4 | 13 % | 2 (2) | 0,223 (0,168) | 34 % (23 %) | 5 596 (8 012) | 71 % (72 %) | 5,5 (4,5) | návaznost, jádra (návaznost) |
| 49 | 14 | W3 mřížka slov | 4 | 13 % | 2 (3) | 0,084 (0,008) | 35 % (23 %) | 5 514 (7 956) | 71 % (72 %) | 5 (5,5) | návaznost, jádra (délka slova) |
| 50 | 39 | W5 seznam a hláskování | 4 | 1 % | 2 (2) | 0,062 (0,058) | 39 % (39 %) | 6 067 (6 225) | 79 % (79 %) | 5 (5,5) | návaznost, jádra (délka slova) |
| 51 | 43 | M7b b hranol, slabika po kusech | 10 | 0 % | 2 (2) | 0,887 (0,887) | 37 % (37 %) | 1 172 (1 172) | 31 % (31 %) | 5 (3,5) | návaznost, jádra (vazby) |
| 52 | 32 | O3 pásek po řádcích | 9 | 0 % | 1 (2) | 0,214 (0,214) | 46 % (46 %) | 787 (787) | 8 % (8 %) | 10 (9) | návaznost, jádra, slovník (řádek) |
| 53 | 64 | slabiky, klíč ze vstupu | 10 | 33 % | 1 (0) | 0,189 (0,216) | 43 % (11 %) | 3 026 (5 253) | 43 % (39 %) | 9,5 (9) | návaznost, jádra, délka (návaznost) |
| 54 | 27 | M7 A dva kotouče za arch (= P4) | 10 | 0 % | 1 (2) | 0,249 (0,249) | 50 % (50 %) | 818 (818) | 6 % (6 %) | 9 (9) | návaznost, jádra, slovník (návaznost) |
| 55 | 30 | P3 vyměněný kotouč | 10 | 0 % | 1 (2) | 0,101 (0,101) | 49 % (49 %) | 822 (822) | 6 % (6 %) | 9 (9) | návaznost, jádra, slovník (arch) |
| 56 | 31 | P8 `e` jako přenos | 10 | 0 % | 1 (2) | 0,297 (0,297) | 42 % (42 %) | 834 (834) | 4 % (4 %) | 9 (10) | návaznost, jádra, slovník (`e`) |
| 57 | 29 | P1 popisek nastavuje kotouč | 10 | 0 % | 1 (2) | 0,188 (0,188) | 48 % (48 %) | 821 (821) | 5 % (5 %) | 8,5 (8,5) | návaznost, jádra, slovník (popisky) |
| 58 | 54 | holá tabulka 17 × 17 | 10 | 15 % | 1 (1) | 0,937 (1,024) | 65 % (48 %) | 410 (522) | 9 % (11 %) | 8,5 (8) | návaznost, slovník, délka (návaznost) |
| 59 | 56 | O7 kontrolní znak | 9 | 15 % | 1 (1) | 0,293 (0,360) | 44 % (30 %) | 1 062 (1 458) | 17 % (17 %) | 8 (8) | návaznost, jádra, slovník (šev) |
| 60 | 66 | M8 kolo se čtyřmi zastávkami | 10 | 21 % | 1 (0) | 0,407 (0,466) | 53 % (32 %) | 837 (1 126) | 12 % (11 %) | 8 (6) | návaznost, slovník, délka (návaznost) |
| 61 | 59 | M11 list s hesly | 10 | 17 % | 1 (1) | 0,938 (1,016) | 61 % (42 %) | 426 (530) | 11 % (12 %) | 8 (7) | návaznost, slovník, délka (návaznost) |
| 62 | 55 | holá tabulka bez počítadla `e` | 10 | 16 % | 1 (1) | 0,591 (0,622) | 84 % (66 %) | 188 (252) | 3 % (4 %) | 8 (7,5) | návaznost, jádra, slovník (návaznost) |
| 63 | 38 | O4 klíč odstavce | 9 | 0 % | 1 (2) | 0,094 (0,094) | 49 % (49 %) | 1 117 (1 151) | 23 % (24 %) | 7 (7) | návaznost, jádra, slovník (odstavec) |
| 64 | 65 | M9 posuvný pásek | 10 | 22 % | 1 (0) | 0,445 (0,515) | 54 % (36 %) | 1 129 (1 682) | 30 % (33 %) | 6,5 (7) | návaznost, slovník, délka (návaznost) |
| 65 | 63 | indikátor | 10 | 4 % | 0 (0) | 0,057 (0,046) | 81 % (76 %) | 408 (480) | 6 % (5 %) | 16 (14) | návaznost, jádra, slovník, délka (délka) |
| 66 | 67 | M10 kolo s ukazatelem | 10 | 25 % | 0 (0) | 0,597 (0,694) | 50 % (28 %) | 590 (788) | 5 % (4 %) | 7 (6) | návaznost, jádra, slovník, délka (návaznost) |

V tabulce je 66 strojů; P4 je totéž co M7 A a sedm strojů z konce staré tabulky (M2, M3, M4, M5, F1, F2, F3) se na tyhle míry neměřilo. Mimo starou tabulku:

| mimo starou tabulku | textů | slov rozříznuto | v pásmu | návaznost slov | čtyři jádra | různých slov na 20 000 | z nich jednou | fakta z 21 | koncovka → jádro | šev | vlastní slova | na čem padá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| návod pro písaře (`gen_e`), tři běhy | 3 | 19 % | 4 | 0,025 | 71 % | 1 391 | 52 % | 20 | 0,121 | 0,337 | 0,18 | slova jednou, lokalita slov |
| Naibbe, autorovy tabulky | 11 | 20 % | 4 | 0,051 | 61 % | 2 007 | 43 % | 12 | 0,093 | 0,121 | 0,00 | slova jednou, arch |
| kontrola: zamíchaná písmena (rodina šifer) | 25 | 15 % | 3 | 0,019 | 70 % | 416 | 1 % | 16 | 0,057 | 0,414 | 0,00 | slovník |
| Naibbe, tabulka opisovaná od sousedů (p = 0,9) | 10 | 20 % | 3 | 0,093 | 60 % | 2 080 | 42 % | 14 | 0,102 | 0,126 | 0,02 | návaznost |
| kontrola: S1 nad zamíchanými slovy vstupu | 25 | 10 % | 3 | 0,008 | 48 % | 1 573 | 34 % | 12 | 0,051 | 0,150 | 0,00 | jádra |
| kontrola: S8 nad zamíchanými slovy vstupu | 25 | 8 % | 3 | 0,000 | 48 % | 2 865 | 50 % | 11 | −0,005 | 0,128 | 0,00 | jádra |
| kontrola: S5a nad zamíchanými slovy vstupu | 25 | 4 % | 3 | 0,009 | 45 % | 2 619 | 42 % | 10 | 0,042 | 0,139 | 0,00 | jádra |

Při shodě v pásmech rozhoduje počet faktů síta s rozsahy posunutými pro odlitý rukopis. Zamíchaná písmena splní 16 faktů, tedy víc než všechny stroje nad textem kromě indikátoru; pořadí uvnitř skupiny se stejným počtem pásem proto neříká skoro nic. Pásmo návaznosti nevyřadí žádný stroj, který měl dřív nulu, a S1 je pod pásmem čtyř jader o dva body.

## Souhrnná tabulka všech strojů proti rukopisu, jak je psán

Tabulka měří proti rukopisu, jak je psán (slitá slova nerozdělená, volné varianty sloučené), se čtyřmi pásmy zvolenými ručně. Je to dřívější srovnání a zůstává jako záznam; dnešní cesta měření s rozsahy z půlek je v [Jak měříme](../distributed/system.md) a její výsledek ve [výsledcích strojů](../distributed/korpusy/vysledky_stroju.md): typický stroj má v rozsahu 10 až 11 měr z 36, jiná část rukopisu 21 až 28, vzorek téhož textu 36.

Seřazeno podle blízkosti k rukopisu: sloupec „v pásmu“ počítá, kolik ze čtyř měr stroj splní (návaznost slov do 0,025, čtyři jádra 40 až 58 %, aspoň 2 000 různých slov na 20 000, délka do 2,0), při shodě rozhoduje počet faktů. Stroje, které na tyhle míry měřené nejsou, jsou na konci. Fakta jsou mediány z různých sad textů (rodina šifer a M 50 až 63 textů, O 9 textů, W 4 texty, G 12 textů), takže mezi skupinami jsou srovnatelná jen zhruba. Kontrola se zamíchanými písmeny stroj není a v tabulce chybí. Pomůcka: kotouč (kruhy na čepu), pásek, tabulka (list), mřížka, hranol.

| stroj | vychází z | pomůcka | v pásmu | návaznost slov | čtyři jádra | různých slov na 20 000 | délka | fakta z 21 | verdikt | na čem padá |
|---|---|---|---|---|---|---|---|---|---|---|
| **rukopis** | | | 4 | 0,005 | 45 / 53 % | 3 290 | | 21 | | |
| S1 list se seznamem, mřížka po arších, opis | syntéza | tabulka, mřížka | 4 | 0,000 | 41 % | 2 108 | 0,89 | 13 | nejbližší celek, nerozhodnuto | slova jednou, arch |
| S5a velký list, přívěsek nese konec slova, mřížka | dvě vrstvy slovníku | tabulka, mřížka | 4 | 0,000 | 40 % | 3 064 | 0,94 | 12 | zlepšení S1, nerozhodnuto | slova jednou, arch |
| S4 velký list (1 016 políček), mřížka po arších | velikost listu | tabulka, mřížka | 4 | 0,000 | 41 % | 2 790 | 0,88 | 12 | nedává jako oprava | slova jednou, arch |
| S8 list jako úplný glosář, přívěsek = dávka | horní mez slovníku | tabulka, mřížka | 4 | 0,000 | 41 % | 4 750 | 0,91 | 12 | nedává (jako mez ano) | lokalita slov |
| W8 nomenklátor, zkratka, mřížka, šev | slovo = slovo textu | tabulka, kotouč, mřížka | 4 | 0,001 | 40 % | 5 743 | 1,17 | 7,5 | nedává | délka slova |
| S5b velký list, přívěsek podle módy archu | obliba archu bez otáčení | tabulka, mřížka | 3 | 0,000 | 31 % | 4 550 | 0,96 | 10 | nedává | jádra, arch |
| G2 čtverec z půlek | stavba slova | mřížka, kotouč | 3 | 0,000 | 52 % | 808 | 1,4 | 11,5 | nedává | slovník |
| O10 řetěz a zvyky okrajů | šev, okraje řádku | kotouč | 3 | 0,010 | 45 % | 1 359 | 1,40 | 11 | nerozhodnuto | slovník |
| O2 řetěz s dorazem | šev | kotouč | 3 | 0,007 | 46 % | 987 | 1,37 | 10 | dává smysl jako kostra | slovník |
| M7 B dva kotouče, točí se po slově | stavba slova | kotouč | 3 | 0,003 | 51 % | 855 | 1,39 | 9 | nedává | slovník |
| W2 otočení po slově | nulová návaznost | kotouč | 3 | 0,000 | 23 % | 11 520 | 1,46 | 7 | nedává | slovník |
| G1 čtverec, slovo v okénku | návaznost při nerovných četnostech | mřížka | 3 | 0,042 / 0,016 | 24 % | 2 731 | 1,7 | 7 | nerozhodnuto jako myšlenka | perioda |
| G3 pásek přes dva řádky | řádek jako jednotka | mřížka | 3 | 0,019 | 24 % | 2 694 | 1,7 | 7 | nedává | perioda |
| W3 mřížka slov | nulová návaznost | kotouč, mřížka | 3 | 0,008 | 23 % | 7 956 | 1,46 | 5,5 | nedává | délka slova |
| S7 dlouhé kotouče, přívěsek, mřížka | delší kotouče | kotouč, mřížka | 2 | 0,000 | 33 % | 1 988 | 0,97 | 14 | nedává | slovník, vazba kusů |
| S6 dlouhé kotouče na řetězu | delší kotouče, řetěz | kotouč | 2 | 0,330 | 36 % | 2 096 | 0,88 | 10 | nedává | návaznost, stopa |
| dvojice, oba kruhy se točí | nulová návaznost | kotouč | 2 | 0,011 | 34 % | | 1,89 | 13 | nedává | stopa |
| M1 kotouč se třemi kruhy | obliba po arších | kotouč | 2 | 0,151 | 50 % | nejvýš 324 | 1,81 | 13 | nedává | návaznost |
| souhlásky | úspornost | kotouč | 2 | 0,065 | 54 % | | 1,81 | 12 | nedává | návaznost |
| běžící klíč u tří čtvrtin slov | nulová návaznost | kotouč, tabulka | 2 | 0,000 | 9 % | | 2,0 | 12 | nedává | jádra |
| M6 B slabiky, točí se po slově | nulová návaznost | kotouč, tabulka | 2 | 0,001 | 15 % | | 1,92 | 11 | nedává | jádra |
| S2 list s dvojníky slov | skrytý stav bez srovnání jader | tabulka | 2 | 0,177 | 39 % | 2 022 | 0,91 | 11 | nedává | návaznost |
| S3 list na řetězu s dorazem | řetěz nad slovy | tabulka, kotouč | 2 | 0,060 | 18 % | 2 722 | 0,94 | 11 | nedává | stopa, jádra |
| O1 značka řádku | písmeno na začátku řádku | kotouč | 2 | 0,196 | 45 % | | 1,40 | 10 | nedává | značka |
| O5 sloupec jako druhá zpráva | svislá vazba začátků | kotouč, tabulka | 2 | 0,265 | 44 % | | 1,37 | 10 | nedává | směr |
| O9 kontrolní slovo | konec řádku | kotouč | 2 | 0,224 | 52 % | | 1,52 | 10 | nedává | konec řádku |
| M7 A dva kotouče za arch (= P4) | stavba slova, arch | kotouč | 2 | 0,277 | 51 % | 797 | 1,38 | 10 | nedává | návaznost |
| P4 pootočený kotouč (= M7 A) | obliba po arších | kotouč | 2 | 0,277 | 51 % | 797 | 1,38 | 10 | nedává | arch |
| P1 popisek nastavuje kotouč | první písmeno popisku | kotouč | 2 | 0,231 | 51 % | 800 | 1,38 | 9 | nedává | popisky |
| P3 vyměněný kotouč | obliba po arších | kotouč | 2 | 0,113 | 51 % | 794 | 1,38 | 9 | nedává | arch |
| P8 `e` jako přenos | počet `e` | kotouč | 2 | 0,330 | 43 % | 818 | 1,46 | 9 | nedává | `e` |
| O3 pásek po řádcích | začátek řádku | pásek | 2 | 0,214 | 46 % | | 1,37 | 9 | nedává | řádek |
| O6 výplň na okrajích | tvar okrajových slov | kotouč | 2 | 0,184 | 57 % | | 1,71 | 9 | nedává | rozmanitost |
| O8 počítadlo řádků | směr krokování | kotouč | 2 | 0,209 | 46 % | | 1,41 | 9 | nedává | kruh |
| P9 seznam archu | obliba slov po arších | tabulka, kotouč | 2 | 0,577 | 52 % | 756 | 1,44 | 8 | nedává | arch |
| G4 mřížka podle archu | arch | mřížka | 2 | 0,017 | 24 % | | 1,7 | 8 | nedává | návaznost |
| trojice písmen | úspornost | kotouč | 2 | 0,112 | 45 % | | 1,38 | 7 | nedává | návaznost |
| O4 klíč odstavce | první slovo odstavce | tabulka, pásek | 2 | 0,094 | 49 % | | 1,38 | 7 | nedává | odstavec |
| W5 seznam a hláskování | jednokusová slova | tabulka, kotouč | 2 | 0,058 | 39 % | 6 225 | 1,39 | 5,5 | nedává | délka slova |
| W7 nomenklátor a zkratka | délka a kusy slova | tabulka, kotouč | 2 | 0,069 | 39 % | 5 771 | 1,17 | 5,5 | nedává | návaznost |
| W4 zkratka | délka slova | kotouč | 2 | 0,176 | 24 % | 7 060 | 1,21 | 5 | nedává | návaznost |
| W1 slabiky za sebou | slovník | kotouč | 2 | 0,168 | 23 % | 8 012 | 1,46 | 4,5 | nedává | návaznost |
| M7b b hranol, slabika po kusech | deset míst slova | hranol | 2 | 0,863 | 40 % | 1 062 | 1,25 | 4 | nedává | vazby |
| M6 C slabiky, běžící klíč | nulová návaznost | kotouč, tabulka | 1 | 0,000 | 9 % | | 2,02 | 12 | nedává | jádra |
| výplň | nerovná jádra | kotouč, tabulka | 1 | 0,082 | 45 % | | 2,4 | 11 | nedává | návaznost |
| M6 A slabiky, kotouč za arch | slovník | kotouč, tabulka | 1 | 0,636 | 25 % | | 1,79 | 10 | nedává | návaznost |
| P2 klidová poloha | popisky, šev | kotouč, tabulka | 1 | 0,563 | 36 % | 1 274 | 1,46 | 10 | nedává (jako popis ano) | návaznost |
| P7 mřížka na tabulce | obliba po arších | tabulka, mřížka | 1 | 0,134 | 59 % | 806 | 1,42 | 10 | nedává | arch |
| slabiky, krok po řádku | nulová návaznost | kotouč, tabulka | 1 | 0,099 | 16 % | | 1,87 | 10 | nedává | návaznost |
| běžící klíč u poloviny slov | nulová návaznost | kotouč, tabulka | 1 | 0,032 | 17 % | | 1,9 | 10 | nedává | jádra |
| jen první slabika | úspornost | kotouč, tabulka | 1 | 0,279 | 32 % | | 1,7 | 10 | nedává | návaznost |
| běžící klíč u čtvrtiny slov | nulová návaznost | kotouč, tabulka | 1 | 0,198 | 21 % | | 1,9 | 9 | nedává | návaznost |
| řádek na přeskáčku | nulová návaznost | kotouč, tabulka | 1 | 0,164 | 25 % | | 1,8 | 9 | nedává | návaznost |
| holá tabulka 17 × 17 | řada značek | tabulka | 1 | 0,957 | 46 % | 518 | 2,11 | 8 | nedává | návaznost |
| holá tabulka bez počítadla `e` | řada značek | tabulka | 1 | 0,626 | 64 % | 258 | 1,78 | 8 | nedává | návaznost |
| O7 kontrolní znak | šev | kotouč, tabulka | 1 | 0,360 | 30 % | | 1,43 | 8 | nedává | šev |
| P6 zarážky | zavřená políčka | hranol | 1 | 0,660 | 68 % | 378 | 1,35 | 8 | nedává (jako popis ano) | návaznost |
| P10 dvě sady kotoučů | rozdíl rukou | kotouč | 1 | 0,820 | 65 % | 615 | 1,44 | 8 | nedává | návaznost |
| M11 list s hesly | řada značek, f66r | tabulka | 1 | 0,922 | 41 % | 532 | 2,11 | 7 | nedává | návaznost |
| P5 přední kotouč se nevrací | ozvěna | kotouč | 1 | 0,383 | 64 % | 852 | 1,39 | 6 | nedává | setrvačnost |
| W6 slabiky podle kotouče | pořadí znaků | kotouč | 1 | 0,212 | 24 % | | 1,46 | 5,5 | nedává | návaznost |
| M7b a hranol, slabika jako číslo | deset míst slova | hranol | 1 | 0,939 | 61 % | 1 114 | 0,97 | 4 | nedává | vazby |
| indikátor | nerovná jádra | kotouč | 0 | 0,042 | 76 % | | 3,3 | 14 | nedává | délka |
| slabiky, klíč ze vstupu | nulová návaznost | kotouč, tabulka | 0 | 0,239 | 10 % | | 2,02 | 9 | nedává | návaznost |
| M9 posuvný pásek | sloupec f49v | pásek | 0 | 0,436 | 35 % | 1 710 | 2,18 | 7 | nedává | návaznost |
| M8 kolo se čtyřmi zastávkami | řada f57v | kotouč | 0 | 0,419 | 32 % | 1 145 | 2,16 | 6 | nedává | návaznost |
| M10 kolo s ukazatelem | řada f57v | kotouč | 0 | 0,579 | 28 % | 786 | 2,21 | 6 | nedává | návaznost |
| M2 zkratka hesla | písařské zkratky | tabulka | | | | | pod 1 | 17 | nedává | čitelnost |
| M3 slovo jako číslo | číselné zápisy | tabulka | | | | | pod 1 | | nedává | popisky |
| M5 síť s věncem | otáčení po slově | kotouč | | | | nejvýš 24 | 3,8 | | nedává | slovník |
| M4 šev jako klíč | šev | tabulka | | | | | 9,8 | | nedává | délka |
| F1 kotouč sedmnácti značek | řada f57v | kotouč | | | | | 1,0 | | nedává | znaky |
| F2 druhý proti čtvrtému prstenci | prstence f57v | kotouč | | | | | 1,0 | | nedává | čitelnost |
| F3 tabulka položek | položky f57v | tabulka | | | | | | | nedává | pokrytí |

V tabulce je 74 strojů (P4 je totéž co M7 A; posledních sedm se na tyhle míry neměřilo). Dva dávají smysl jako popis části textu (P2 popisky a šev, P6 stavba slova), dva jako kostra nebo celek, který zůstává nerozhodnutý (O2, O10), mřížka G1 jako myšlenka a S1 jako stroj, který schová pořadí řeči, ale všechno ostatní má z tabulek rukopisu a šev nesplní (skupina h; verdikt „nejbližší celek“ v tabulce je z 3. 10. a po [třetí recenzi](../pozorovani/recenze_2026-10-06.md) neplatí); jako šifra, která vyrobí celý rukopis, nesedí žádný.
