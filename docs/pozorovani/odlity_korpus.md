# Odlitý korpus: rukopis s rozdělenými slitými slovy

> !! **Nesedí nic, ani po rozdělení slitých slov; a pořadí strojů se přeskládalo.** Rukopis odlitý opatrně (17,9 % slov rozříznuto) má v podobě B 1 894 různých slov na 20 000 místo 3 290, čtyři jádra dělají 69 % slov místo 53 % a návaznost slov je 0,033 místo 0,005; slova psaná jednou (63 %), obliba archu, okraje řádku a lokalita slov drží. Proti němu vypadne list se seznamem slov (S1, S4, S5a, S8) ze čtyř měr souhrnné tabulky na čtyřech jádrech (45 až 48 % proti pásmu 50 až 74 %) a z prvního místa jde na páté až šestnácté. Do všech čtyř pásem se nově vejdou mřížka nad slabikami (G1, G4), šifra Naibbe a návod pro písaře; každý z nich ale padá jinde: mřížka a Naibbe mají slov psaných jednou 31 až 43 % proti 63 %, Naibbe šev 0,12 proti 0,35 a žádnou oblibu archu, návod pro písaře se vrací ke svým slovům (0,18 vlastního slova na dokument proti 0,01). Kontrola bez textu (zamíchaná písmena) splní 16 faktů z 21, víc než kterýkoli stroj nad textem kromě jednoho; počet faktů tedy dál nic neříká. Čtyři pásma jsou hrubá míra: pásmo návaznosti nevyřadí skoro nic a o pořadí rozhodují čtyři jádra, u S1 o dva body.

*Pozorování, 4. 10. 2026. Otázka RemoteFox: stroje a šifry se měřily proti rukopisu, ve kterém je krátký kus (`l`, `ol`, `r`…) psaný dohromady s dalším slovem ([slitá slova jsou psaní mezer](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-slita-slova-chyba-pisare-nebo-zpusob-psani-mezer), `docs/FAKTA.md` A17). Sedí něco, když se slitá slova rozdělí? Skripty `scripts/archive/unglued.py` (korpus, kontrola, vlastnosti) a `scripts/archive/analysis/unglued_machines.py` (stroje), výpisy v `data/unglued/`.*

**Co na tenhle dokument navazuje.** Od 4. 10. večer jsou oba řezy vrstvou [normalizovaného korpusu](normalizovany_korpus.md) (`data/corpus/tokens.tsv`, čte se přes `scripts/corpus.py`) a měření má jednu cestu: [Jak měříme](../distributed/system.md), [korpusy](../distributed/korpusy/korpusy.md), [stroje](../distributed/korpusy/stroje.md). Soubory `data/unglued/*.txt` zůstávají, nové skripty ale čtou z `scripts/corpus.py`. Čísla se mírně liší: korpus „opatrně rozdělený“ má v novém systému navíc sejmutý šum přepisu a znak navíc na začátku řádku a odstavce, takže různých slov na 20 000 v B je tady 1 894 a tam 1 708 (A22). Srovnání strojů níž, se čtyřmi ručně zvolenými pásmy, je dřívější srovnání a zůstává jako záznam; měření strojů proti tabulkám s rozsahy z půlek doběhlo a je ve [výsledcích strojů](../distributed/korpusy/vysledky_stroju.md): typický stroj má v rozsahu rukopisu 10 až 11 měr z 36, nejlepší šifry nad skutečným textem 16 až 20, návod pro písaře 25 až 30; jiná část rukopisu (jiná ruka a oddíl) má v téže škále 21 až 28, vzorek téhož textu 36 (druhý běh z 5. 10.).

## Tabulka 1: vlastnosti rukopisu, jak je psán a odlitý

Ruce 1 / 2 / 3, nebo podoba A / B, podle toho, jak je která míra v projektu vedená. Táž funkce na všech třech podobách. „Opatrně“ je hlavní podoba, „volně“ horní mez řezu.

| vlastnost | jak je psáno | odlito opatrně | odlito volně | co s ní slití dělalo |
|---|---|---|---|---|
| slov odstavcového textu (ruce) | 10 481 / 10 806 / 11 703 | 11 915 / 12 783 / 14 265 | 12 423 / 13 238 / 14 907 | |
| slova ve vzorci tří částí | 77,8 / 74,8 / 69,2 % | 90,0 / 92,3 / 90,1 % | 96,9 / 97,8 / 97,3 % | **věc slití** |
| různých slov na 20 000 (A / B) | 2 578 / 3 290 | 1 764 / 1 894 | 1 487 / 1 462 | **věc slití** (B o 42 % míň) |
| z nich jednou (A / B) | 67 / 65 % | 63 / 63 % | 55 / 55 % | drží u opatrného řezu |
| délka slova ve znacích (ruce) | 3,98 / 4,36 / 4,60 | 3,50 / 3,69 / 3,78 | 3,35 / 3,56 / 3,61 | **věc slití** |
| rozptyl délky | 1,51 / 1,53 / 1,60 | 1,43 / 1,58 / 1,68 | 1,42 / 1,56 / 1,64 | drží |
| čtyři nejčastější jádra (A / B) | 45 / 53 % | 55 / 69 % | 58 / 71 % | **věc slití** (kus má prázdné jádro) |
| vazba předního a zadního kusu, bloky 300 slov (A / B) | 0,349 / 0,325 | 0,577 / 0,701 | 0,536 / 0,704 | **věc slití** (dvojnásobná) |
| totéž nad zamíchanou stránkou (ruce) | 0,559 / 0,744 / 0,584 | 0,705 / 0,897 / 0,766 | 0,558 / 0,824 / 0,674 | stoupá |
| počet `e` × zadní kus (ruce) | 0,124 / 0,487 / 0,483 | 0,126 / 0,472 / 0,473 | 0,114 / 0,437 / 0,424 | drží |
| přední kusy nad 1 % slov ve vzorci | 24 / 17 / 15 | 22 / 15 / 14 | 23 / 15 / 13 | drží |
| 17 nejčastějších předních / zadních kusů pokryje (ruka 2) | 86,6 / 95,9 % | 89,5 / 96,4 % | 87,9 / 96,1 % | drží |
| slova v políčkách zavřených zarážkami | 3,5 / 1,9 / 3,9 % | 2,8 / 1,9 / 3,1 % | 10,5 / 7,1 / 9,9 % | drží; volný řez zavřená slova vyrábí |
| **návaznost slov** (A / B) | 0,003 / 0,005 | 0,007 / 0,033 | 0,009 / 0,045 | **v B věc slití** |
| návaznost slov (ruce) | 0,002 / 0,003 / 0,002 | 0,006 / 0,021 / 0,022 | 0,006 / 0,033 / 0,033 | |
| návaznost slov bez odříznutých kusů (A / B) | | 0,004 / 0,006 | | vzrůst dělají jen kusy |
| návaznost bez všech slov typu kusu (A / B) | 0,000 / 0,001 | 0,000 / 0,000 | | |
| návaznost jader (A / B) | 0,000 / 0,003 | 0,002 / 0,011 | 0,001 / 0,012 | stoupá málo |
| koncovka → další jádro (A / B) | 0,030 / 0,082 | 0,060 / 0,111 | 0,067 / 0,113 | stoupá |
| šev, poslední → první znak (ruce) | 0,138 / 0,257 / 0,238 | 0,194 / 0,345 / 0,351 | 0,266 / 0,412 / 0,420 | stoupá o třetinu až polovinu |
| dosah švu: další slovo na `ch` má po `-l` vysoký znak (ruce 2 a 3; v závorce nula) | 16 % (26 %) a 16 % (26 %) | 9 % (20 %) a 8 % (18 %) | 5 % (11 %) a 4 % (10 %) | drží, ostřejší |
| arch → zadní kus (ruce) | 0,115 / 0,147 / 0,145 | 0,121 / 0,146 / 0,157 | 0,114 / 0,142 / 0,150 | drží |
| arch → první znak za začátkem | 0,100 / 0,076 / 0,082 | 0,095 / 0,083 / 0,068 | 0,095 / 0,082 / 0,075 | drží |
| pořadová korelace zadních kusů mezi archy | 0,70 / 0,68 / 0,67 | 0,74 / 0,73 / 0,65 | 0,73 / 0,74 / 0,69 | drží |
| stejný přední kus u sousedů, nad zamíchaný řádek (ozvěna) | +0,007 / +0,001 / +0,012 | +0,005 / −0,012 / −0,006 | −0,005 / −0,016 / −0,010 | kolem nuly, mírně pod |
| první slovo řádku bez začátku / uvnitř řádku (B) | 21 / 47 % | 21 / 53 % | 21 / 52 % | drží |
| poslední slovo řádku bez `e` / uvnitř (B) | 76 / 54 % | 79 / 62 % | 81 / 63 % | drží (rozdíl menší) |
| poslední slovo řádku končí `m` / uvnitř (B) | 18 / 0,6 % | 18 / 0,5 % | 18 / 0,5 % | drží |
| stejný první znak o řádek níž, poměr (A / B) | 0,40 / 0,68 | 0,38 / 0,67 | 0,40 / 0,67 | drží |
| vlastní opakované slovo na dokument 90 slov (ruce) | 0,07 / 0,05 / 0,01 | 0,04 / 0,02 / 0,02 | 0,04 / 0,01 / 0,01 | drží (ještě míň) |
| slova vázaná na odstavec, poměr k rozdání (ruce) | 1,13 / 1,15 / 1,08 | 1,05 / 1,10 / 1,09 | 1,16 / 1,07 / 1,09 | drží |
| opakované trojice slov, poměr k zamíchanému (A / B) | 3,46 / 4,57 | 2,32 / 2,88 | 3,01 / 3,22 | zčásti věc slití |
| slovo ob jedno (ABA), půlky B | 2,33 / 2,07 | 2,26 / 1,86 | 2,03 / 1,96 | drží |
| bity na znak, půlky B | 1,89 / 1,96 | 1,84 / 1,89 | 1,87 / 1,92 | drží |
| pevnost pozic, půlky B | 0,804 / 0,800 | 0,810 / 0,791 | 0,789 / 0,777 | drží |
| entropie slova, půlky B (bity) | 8,62 / 9,07 | 7,53 / 7,82 | 7,41 / 7,70 | **věc slití** |
| deset nejčastějších slov, půlky B | 23,4 / 20,0 % | 32,1 / 30,3 % | 31,7 / 29,5 % | **věc slití** |
| různá slova / slova na 9 000, půlky B | 0,192 / 0,245 | 0,117 / 0,144 | 0,097 / 0,116 | **věc slití** |
| půlky B splní ze 21 faktů síta se starými rozsahy | 21 a 21 | 18 a 19 | 16 a 16 | |

## Tabulka 2: stroje proti odlitému rukopisu, prvních dvanáct

Výstup stroje se nemění; rozřízne se stejnou funkcí jako rukopis (kusy rukopisu, slova stroje) a měří se proti rukopisu odlitému opatrně. „V pásmu“ počítá čtyři míry jako stará tabulka: návaznost slov −0,013 až 0,053, čtyři jádra 50 až 74 %, aspoň 1 151 různých slov, délka zápisu do 2,0. V závorce je táž míra na textu, jak ho stroj napsal, proti rukopisu jak je psán, na týchž textech; staré místo je ze [souhrnné tabulky 74 strojů](../hypotezy_agenti/mechanismus.md#souhrnna-tabulka-vsech-stroju-proti-rukopisu-jak-je-psan). Mediány přes texty.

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

Celá tabulka 66 strojů je v `docs/hypotezy_agenti/mechanismus.md`. Mimo starou tabulku:

| mimo starou tabulku | textů | slov rozříznuto | v pásmu | návaznost slov | čtyři jádra | různých slov na 20 000 | z nich jednou | fakta z 21 | koncovka → jádro | šev | vlastní slova | na čem padá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| návod pro písaře (`gen_e`), tři běhy | 3 | 19 % | 4 | 0,025 | 71 % | 1 391 | 52 % | 20 | 0,121 | 0,337 | 0,18 | slova jednou, lokalita slov |
| Naibbe, autorovy tabulky | 11 | 20 % | 4 | 0,051 | 61 % | 2 007 | 43 % | 12 | 0,093 | 0,121 | 0,00 | slova jednou, arch |
| kontrola: zamíchaná písmena (rodina šifer) | 25 | 15 % | 3 | 0,019 | 70 % | 416 | 1 % | 16 | 0,057 | 0,414 | 0,00 | slovník |
| Naibbe, tabulka opisovaná od sousedů (p = 0,9) | 10 | 20 % | 3 | 0,093 | 60 % | 2 080 | 42 % | 14 | 0,102 | 0,126 | 0,02 | návaznost |
| kontrola: S1 nad zamíchanými slovy vstupu | 25 | 10 % | 3 | 0,008 | 48 % | 1 573 | 34 % | 12 | 0,051 | 0,150 | 0,00 | jádra |
| kontrola: S8 nad zamíchanými slovy vstupu | 25 | 8 % | 3 | 0,000 | 48 % | 2 865 | 50 % | 11 | −0,005 | 0,128 | 0,00 | jádra |
| kontrola: S5a nad zamíchanými slovy vstupu | 25 | 4 % | 3 | 0,009 | 45 % | 2 619 | 42 % | 10 | 0,042 | 0,139 | 0,00 | jádra |

## Jak se řeže

Řeže se syrová EVA; volné tvary slučují až čtecí funkce jako vždy (`lines.voynich_paragraphs` a `pages.voynich_pages`: `t→k`, `f→p`, `cth→ckh`, `cfh→cph`, `sh→ch`, `ii→i`; `label_pages.read` a `machines_labels.read_rows` nic). Korpus je uložený ve formátu přepisu (`data/unglued/careful.txt`, `loose.txt`, `rest.txt`): hlavičky stránek a značky lokusů beze změny, nový řez je tečka. Čtou ho `unglued.pages(form)` a `unglued.paragraphs(language, form)`; `unglued.read_as_manuscript(form)` ho podstrčí každé staré čtecí funkci.

- **Opatrná podoba.** Slovo mimo vzorec přední kus + počet `e` + zadní kus se rozřízne na dvě, když kratší část je *kus* a delší část stojí v přepisu aspoň dvakrát sama. Kus je slovo, které (1) stojí samo aspoň v 0,1 % slov (39krát z 38 718) a (2) se s týmž sousedem píše i zvlášť aspoň v 5 % míst, kde se potkávají; vpředu a vzadu se počítá zvlášť. Z více možných řezů vyhraje ten s nejčastějšími částmi. Když řez na dvě neplatí, odřízne se kus od zbytku, který jde rozříznout na dvě.
- **Volná podoba.** Pravidlo z `scripts/archive/analysis/glued_words.py`: každé slovo mimo vzorec, které jde rozříznout na dvě slova ve vzorci, se rozřízne u nejkratšího kusu.
- **Zbytek (`rest`).** Opatrná podoba bez odříznutých kusů: text jen z „plných“ slov.

Podmínka (2) přibyla po prvním pohledu na data, před měřením vlastností. Samotná podmínka (1) řezala `chek+y` (66krát), `chd+ar`, `qo+daiin`, `o+daiin`, tedy slova, která rukopis zvlášť nepíše skoro nikdy.

**Kusy** (102 ze 158 kandidátů; vpředu se slovem za sebou, vzadu jako přívěsek):

| kus | stojí sám | slitý | zvlášť s týmž sousedem | podíl zvlášť | bere se |
|---|---|---|---|---|---|
| `l` vpředu | 188 | 1 135 | 131 | 10 % | ano |
| `ol` vpředu | 561 | 881 | 289 | 25 % | ano |
| `r` vpředu | 169 | 315 | 88 | 22 % | ano |
| `or` vpředu | 390 | 169 | 181 | 52 % | ano |
| `ar` vpředu | 403 | 119 | 124 | 51 % | ano |
| `al` vpředu | 261 | 194 | 70 | 27 % | ano |
| `aiin` vzadu | 504 | 477 | 105 | 18 % | ano |
| `ar` vzadu | 403 | 466 | 123 | 21 % | ano |
| `al` vzadu | 261 | 379 | 100 | 21 % | ano |
| `dy` vzadu | 275 | 373 | 94 | 20 % | ano |
| `o` vpředu | 200 | 1 313 | 26 | 2 % | ne |
| `y` vzadu | 306 | 721 | 4 | 1 % | ne |
| `cho` vpředu | 79 | 657 | 27 | 4 % | ne |
| `d` vpředu | 67 | 331 | 2 | 1 % | ne |
| `qo` vpředu | 52 | 301 | 5 | 2 % | ne |

Celý seznam je v `data/unglued/corpus_run.txt`.

**Kolik se řeže.** Opatrná podoba 17,9 % slov (6 649 na dvě, 280 na tři), po rukách 1 / 2 / 3 13,0 / 17,8 / 21,1 %. Volná 24,0 %, po rukách 18,5 / 22,5 / 27,4 %. Při prahu „stojí sám“ 0,05 až 0,2 % a „zvlášť“ 2,5 až 10 % řeže opatrná 16,3 až 19,7 % slov. Dvojice vzniklá řezem stojí v rukopisu i zvlášť u 51 % slov rozříznutých opatrně a u 5 % slov, která řeže jen volná podoba.

**Co rozříznout nejde.**

| | opatrná | volná |
|---|---|---|
| slov mimo vzorec, která zůstanou celá | 3 860 (10,0 %), 2 684 různých, 87 % jednou | 1 492 (3,9 %), 1 324 různých, 93 % jednou |
| dvě slova vzorce, ale žádná část není kus | 64 % (`odaiin` 66, `choky` 40, `choty` 39, `cheeky` 25) | |
| tři slova vzorce za sebou | 10 % | 58 % (`lodaiin`, `raraiin`, `lcheckhy`, `rcheky`) |
| vzácný znak nebo rozbitá ligatura (`g`, `x`, `v`, `c`, `ckhh`) | 14 % | 39 % |
| `e` mezi lavicí a vysokým znakem (`cheky` 66, `checkhy` 48, `sheky` 34) | 11 % | |
| ostatní | 1 % | 3 % |

Tři procenta slov, která nejdou rozříznout ani volně, jsou tedy z větší půlky trojité slepence a ze dvou pětin vzácné znaky a šum přepisu; nic dalšího soustavného v nich není. Deset procent, která nechá opatrná podoba, je soustavných: tvary s `o` nebo `e` před vysokým znakem (`choky`, `cheky`, `odaiin`), které vzorec tří částí nepopisuje a které rukopis zvlášť nepíše.

## Kontrola funkce

Text, kde hranice známe, a v něm krátké kusy slité se sousedem se stejnými podíly jako v rukopisu. Funkce se kusy učí z textu, který dostane.

| | opatrná | volná |
|---|---|---|
| **kontrola 1:** slova vzorce rukou 2 a 3 (16 182 slov), slito 1 169 slov; 70 z nich (6 %) padne do vzorce a nejde vidět žádným pravidlem | | |
| viditelné hranice vrácené správně | 85,2 % | 95,2 % |
| říznuto jinde | 1,8 % | 4,8 % |
| minuto | 13,0 % | 0,0 % |
| celá slova říznutá navíc | 0 z 13 844 (z konstrukce) | 0 z 13 844 (z konstrukce) |
| slovník: pravda 1 504 různých a 47 % jednou; slito 2 296 a 61 % | zpět 1 609 a 52 % | zpět 1 537 a 47 % |
| **kontrola 2:** opatrný korpus slitý znovu (20 000 slov, slito 3 906) | | |
| viditelné hranice vrácené správně | 90,2 % | 81,7 % |
| říznuto jinde | 2,4 % | 11,4 % |
| celá slova říznutá navíc | 1,8 % | 8,9 % |

V kontrole 1 jsou všechna celá slova ve vzorci a ta se neřežou, takže nula „říznuto navíc“ nic neříká; a její text je lehčí než rukopis (po slití má mimo vzorec 7 % slov, rukopis 25 až 31 %, protože kusy, které zvlášť skoro nestojí, se v ní neslévají). Kontrola 2 je pro opatrnou podobu kruh (pravda je její vlastní výstup); ukazuje, kolik slov, která opatrná drží za jedno, řeže volná. Obě kontroly slévají podle modelu „kus + soused“. Neříkají, jestli jsou `odaiin` a `choky` jedno slovo, ani jestli je řez „slovo + přívěsek“ (`ched+ar`, `qoked+aiin`) správně; ten stojí na tom, že `ched` a `qoked` jsou doložená slova, a je nejistější než řez předního kusu. Opatrná podoba zbytek po řezu dál neřeže, i když sám do vzorce nepadne (`salched`, `airorlchy`); řezů je tím asi o dvacetinu míň, než by pravidlo dalo opakovaně.

## Co z vlastností plyne

- **Velikost slovníku byla věc mezer.** Podoba B má po opatrném řezu 1 894 různých slov na 20 000, ne 3 290 (stejný počet slov, tedy kratší úsek textu). Slova jazyků mají medián 3 442, slabiky 1 114; odlitý rukopis leží mezi nimi.
- **Slova psaná jednou u opatrného řezu drží** (63 %), u volného padnou na 55 %. Rozdíl dělá desetina slov, kterou opatrná podoba nechá celou a která je z 87 % psaná jednou. Číslo 46 až 57 % z A17 platí pro volný řez.
- **Nulová návaznost slov v B byla věc slití.** Odlitý kus je slovo se silnou vazbou na další slovo: 0,005 → 0,033 bitu (ruce 2 a 3: 0,021 a 0,022). Mezi plnými slovy zůstává 0,006. Rukopis jak je psán tu vazbu schovává dovnitř slova. Podoba A stoupne jen na 0,007.
- **Čtyři jádra a vazba kusů stoupnou,** protože kus má prázdné jádro a prázdný přední kus: 53 → 69 % a 0,325 → 0,701 bitu.
- **Šev zesílí** (0,25 → 0,35) a jeho dosah na vysoký znak taky: `l` před slovem na `ch` skoro vylučuje vysoký znak.
- **Arch, okraje řádku, zarážky, lokalita slov, slovo ob jedno, bity na znak a pevnost pozic se nemění.**

## Síto pro odlitý rukopis

Rozsahy 21 faktů jsou v `scripts/archive/facts.py` dané z půlek slité podoby B. Pro odlitou podobu se každý rozsah posunul o posun středu obou půlek (odlitá minus slitá), rozšířil tam, kde by půlka vypadla, a mez, která je přirozenou hranicí podílu (0 nebo 1), zůstala. Největší posuny u opatrné podoby: poměr různých slov 0,12 až 0,26 → 0,03 až 0,17; entropie slova 8,4 až 9,6 → 7,2 až 8,4; deset nejčastějších slov 18 až 28 → 28 až 38 %; vazba na hranici slov 0,15 až 0,45 → 0,24 až 0,54; vazba uvnitř řádku 150 až 600 → 256 až 706; návaznost slov −0,020 až 0,025 → −0,001 až 0,044; slova jednou 0,58 až 0,74 → 0,55 až 0,71. Podoba A splní 15 faktů starých a 14 nových. Že půlky odlitého B splní všech 21 nových rozsahů, je dané tím, jak jsou rozsahy udělané; a posun o stejný kus uvolnil dolní meze (poměr různých slov od 0,03 při hodnotách 0,12 a 0,14). Počet splněných faktů je u odlitého síta ještě hrubší míra než u starého.

## Stroje a šifry proti odlitému rukopisu

**Jak se měří.** Starý skript stroje se pustí beze změny (stejný text, stejné semínko) a text se mu odebere v místě, kde staví síto. Řádek „jak stroj psal“ ve výpisu opakuje stará čísla: S1 13 faktů, návaznost 0,000 a 2 093 slov (stará tabulka 2 108 na padesáti textech), O10 a O2 přesně. Text se pak rozřízne kusy rukopisu se slovy stroje jako zbytky. Síto má rozsahy posunuté pro odlitý rukopis.

**Kolik se u strojů řeže.** S1 10 % slov, S4 6 %, S5a 5 %, S8 8 %; řetězy (O10, O2, M7 B) a kotouče se sedmnácti kusy nic. Šifry nad slabikami 27 až 35 %, Naibbe 20 %, mřížka nad slabikami 29 %, kontrola se zamíchanými písmeny 15 %: jejich tabulky jader jsou odečtené ze slitého rukopisu (`lk`, `lch`, `olk`), takže píšou slitá slova, i když nic nelepí. U S5a zůstane 14 % slov mimo vzorec: jeho přívěsky `che`, `she`, `ch` rukopis zvlášť nepíše, a proto se neřežou ani v rukopisu.

**Co se změnilo.**

- **List se seznamem slov (S1, S4, S5a, S8) vypadl z pásma čtyř jader.** Po řezu má 45 až 48 % proti 55 % (A) a 69 % (B). Slovník naopak sedí líp než dřív: S4 2 238 a S1 1 565 proti 1 894 (dřív 2 790 a 2 108 proti 3 290). Slova psaná jednou nesedí dál: 33 až 42 % proti 63 %; S8 50 %, ale s lokalitou 0,08 proti 0,01. Díra ve slovech jednou se rozdělením slitých slov nezavřela, protože u opatrného řezu rukopis svých 63 % drží.
- **Řetězy (O10, O2, M7 B) se nezměnily samy, změnil se cíl.** Slovník O10 (1 313) je teď v pásmu, slovník O2 a M7 B (987 a 853) ne; O10 a O2 mají čtyři jádra 45 a 46 %. Slov jednou mají 2 až 22 %.
- **Mřížka nad slabikami (G1, G4) je první ve všech čtyřech pásmech,** a to proto, že se její slova rozřežou (29 %) a čtyři jádra tím stoupnou z 27 na 56 %. Slov jednou má 32 %, vlastní opakované slovo 0,16 na dokument a šev 0,06; [test periody](../hypotezy_agenti/mechanismus.md#test-periody-jde-mrizka-poznat) ji v rukopisu nenašel.
- **Naibbe je po řezu blíž než cokoli z rodiny šifer:** čtyři jádra 61 % (dřív 48 %), 2 007 slov, návaznost 0,051, koncovka → jádro 0,093 (rukopis 0,111). Šev stoupl z 0,005 na 0,121, protože odříznutý kus `l` nebo `ol` stojí před svým slovem; rukopis má 0,348. Slov jednou 43 %, obliba archu 0,000, splní 12 faktů. S opisem tabulky od sousedů návaznost 0,093, mimo pásmo.
- **Návod pro písaře (`gen_e`)** splní 20 faktů z 21 a všechna čtyři pásma, ale je vyladěný proti rukopisu a jeho tabulky jsou rukopis sám. Padá tam, kde dřív: vlastní opakované slovo 0,18 (rukopis 0,01), poměr vázaných slov 1,46 (1,05), slov jednou 52 %.
- **W8** má rozptyl délky slova 2,63 (rukopis 1,64) a lokalitu 0,77.

**Kontroly.** Zamíchaná písmena: 16 faktů z 21, čtyři jádra 70 %, šev 0,41; slovník 416 slov. Všechno z toho dělají tabulky odečtené z rukopisu, text za tím není. S1, S5a a S8 nad zamíchanými slovy vstupu vyjdou stejně jako nad textem ve všem kromě lokality (poměr vázaných slov 1,0 místo 1,24 až 1,35) a obliby archu (0,00 místo 0,04 až 0,05): text stroji dává jen tyhle dvě věci.

**Kde je kruh.** List, kusy, přívěsky, tabulka švu a pravidla řádku jsou odečtené z rukopisu, jak je psán, i se slitými slovy. Tvar slova, podíl mimo vzorec, šev a „doloženo v B“ proto vyjdou z tabulek před řezem i po něm. Řez strojů používá kusy rukopisu, takže stroj se řeže tam, kde by se řezal rukopis, ne tam, kde stroj sám lepí.

**Volná podoba** (jen prvních sedmnáct strojů a kontrol): pásmo čtyř jader 53 až 76 %, list se seznamem slov zůstává těsně pod ním (47 až 50 %) a slov jednou má 23 až 28 % proti 55 %; návod pro písaře je jediný ve všech čtyřech pásmech. Obraz je stejný.

**Předpovědi.** Vyšlo: S1 (čtyři jádra 48 %, 1 565 slov, 33 % jednou), S8 (2 850 slov, 50 % jednou), žádný list ve všech čtyřech pásmech, řetězy bez řezu, nic nesedí na všechno. Nevyšlo: S5a se řeže v 5 % slov, ne ve 20 %; Naibbe a mřížka se řežou z pětiny až třetiny a Naibbe se do pásma čtyř jader dostal; zamíchaná písmena se řežou taky (15 %) a splní 16 faktů; vlastní slova S8 spadla na 0,08.

**Meze.**

- Pásmo návaznosti slov (−0,013 až 0,053) je široké, protože A má 0,007 a B 0,033; ze strojů, které dřív měly nulu, nevyřadí žádný. O pořadí nahoře rozhodují čtyři jádra a S1 je pod pásmem o dva body. „V pásmu“ se počítá z mediánů.
- S1, S4, S5a a S8 jsou na každém druhém z padesáti textů, a ten výběr má čtyři jádra o dva až tři body výš než všech padesát; proto je v závorkách hodnota z téhož výběru, ne ze staré tabulky. Ostatní stroje jsou na 4 až 13 textech.
- Délka zápisu se bere ze staré tabulky (řez ji nemění); Naibbe (kolem tří znaků na písmeno), návod pro písaře a kontroly ji nemají započtenou.
- Mřížky smějí psát kratší text než 20 000 slov a slovník se u nich nepřepočítává jako ve starém skriptu.
- Nepřeměřeno: P4 (je totéž co M7 A) a sedm strojů, které se na tyhle míry neměřily nikdy (M2, M3, M4, M5, F1, F2, F3). Volná podoba jen pro prvních sedmnáct.
- Nezávislá recenze skriptů proběhla před doběhem strojů; její nálezy jsou zapracované (list S2 a S3, výběr textů, meze kontroly). Souhrn strojů sám recenzí neprošel.

**Co je z mezí od té doby dodělané (4. 10. večer).**

- **Ručně zvolená pásma:** nahradily je rozsahy z půlek téhož textu, pro každou míru a každý ze čtyř korpusů (`docs/distributed/korpusy/tabulky.md`). Hotové jsou tabulky rukopisu i měření strojů proti nim ([výsledky strojů](../distributed/korpusy/vysledky_stroju.md)).
- **Volná podoba jen pro sedmnáct strojů:** nové měření vzalo všechny stroje proti všem čtyřem korpusům, tedy i proti volně rozdělenému (822 běhů, 68 strojů a šifer, pět kontrol). Proti volně rozdělenému textu má návod pro písaře 30 měr z 36 v rozsahu, Naibbe 17, S5a 15, S1 14, kontrola se zamíchanými písmeny 17; jiná část rukopisu (půlka jazyka B proti rozsahu z druhé půlky, tedy jiná ruka a oddíl) má 25 a 21, vzorek téhož textu 36, jazyk A proti rozsahu B 17 (druhý běh z 5. 10.).
- **Slova psaná jednou, která žádný stroj nemá:** rozebraná zvlášť. Z větší části jsou to slitá slova, která opatrný řez nechal, a šum přepisu, a stojí na okrajích řádku (A20).
- **Šum přepisu a znak navíc na začátku řádku:** jsou z nich vrstvy normalizovaného korpusu (A21, A22).
- **Vyloučené třídy šifer a periody po řezu:** prošlé znovu. Nic se nevrátilo do hry, tři vyloučení stojí na jiném důvodu, mřížka pevné velikosti je nejistá a čtyři třídy přeměřené nejsou ([SIFRA](../archiv/SIFRA_2026-10-13.md#co-je-jako-sifra-vyloucene), C10).

Dál platí: souhrn strojů neprošel nezávislou recenzí a tabulky strojů jsou odečtené ze slitého rukopisu (kruh).
