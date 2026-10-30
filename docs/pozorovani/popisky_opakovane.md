# Opakované popisky očima: stojí stejné slovo u stejné věci?

Psáno 4. 10. 2026. Otázka RemoteFox: stejné slovo stojí jako popisek u kreseb na různých stránkách ([`SIFRA.md`, oddíl Popisky](../archiv/SIFRA_2026-10-13.md#popisky)). Buď jsou ta slova obecná, nebo šifra dává stejný zápis různým věcem podle stránky. Dřív jsem očima srovnala jen kusy rostlin ([19 dvojic](ocima_kontroly.md#1-jsou-si-kusy-rostlin-se-stejnym-popiskem-podobne)). Tady je průchod všemi 121 slovy, která jsou popiskem víc než jednou. Obrázky jsou v `images/popisky_opakovane/`, dělá je `scripts/figures/label_crops.py`.

## Krátce

- **Prohlédla jsem všech 121 opakovaných slov, 357 výskytů.** U 331 jsem viděla výřez ze skenu. Bez obdélníku v `data/labels` je 26: osm na f66r jsem viděla aspoň na celé stránce, 18 jsem neviděla (z toho 12 na růžicích). Jedenáct výskytů vůbec nestojí u kresby (sloupec slov na f66r, rohový text růžic).
- **U úplně jiných věcí stojí 75 slov ze 121 (62 %).** Ze 45 slov, která jsou popiskem aspoň třikrát, je to 39 (87 %). Čím častěji se slovo jako popisek vrací, tím jistěji stojí u různých věcí: z 19 slov s pěti a více výskyty stojí 16 u tří nebo čtyř různých druhů věcí, dvě u dvou (`okal`, `okeody`) a jedno u jednoho (`okaly`).
- **U stejného druhu věci stojí 28 slov, „podobné“ jsou 4, nejde poznat u 14.** „Stejná věc“ nevyšla u žádného slova celého; jediná taková dvojice je `dar` na líci a rubu listu 99 (týž tmavě červený kořen).
- **Z 28 slov „stejný druh“ je 17 jen v zodiaku,** kde jsou skoro všechny popisky u postav, takže to nic neříká. Dalších 5 stojí u nahé ženy v zodiaku i v lázních (`okaly`, `okaldy`, `oty`, `okolshy`, `ory`), 3 u kořenů ve farmacii (`otoldy`, `otoky`, `chor`; kořeny si podobné nejsou), 1 u hvězdy (`dchol`) a 2 jsou dvojice z jedné stránky (`dair`, `daldy`).
- **Proti náhodě je to slabý přebytek.** Podle druhů z přepisu stojí u jednoho druhu 36 slov, po zamíchání slov mezi všemi popisky 21,4 ± 3,9. Jen u slov na dvou a více stránkách 27 proti 18,7 ± 3,7. Zamíchání ale nedrží oblibu stránky a oddílu, takže přebytek může být jen ta.
- **Na jedné stránce stojí stejné slovo u dvou různě vypadajících věcí:** `oky` na f99r (červenohnědý visící kořen a žlutý kořen s vějířem hrotů), `okeody` na f102v1 (dva sousední, různé kořeny), `daldy` a `dal` na f75v (pokaždé dvě různé ženy téže řady). Klíč podle stránky tohle nevysvětlí, protože stránka je stejná.
- **Dvojic „stejné slovo, úplně jiná věc, různé stránky“ je 275** u 70 slov, na 179 dvojicích stránek. Nejčastěji postava × kus rostliny (79), postava × růžice (42), postava × pás diagramu (35), postava × voda (29).

## Jak jsem postupovala

- Skript vzal každé slovo o třech a více znacích, které je popiskem aspoň dvakrát (stejný výběr jako `docs/popisky/SLOVA.md`, syrový přepis, nic se neslučuje), a ke každému výskytu vyřízl čtverec skenu kolem obdélníku z `data/labels/<stránka>.json`. Strana čtverce je 3,6násobek popisku, nejméně 760 bodů skenu. Popisek je v červeném rámečku, pod výřezem je miniatura celého skenu s polohou, lokus a číslo popisku jako v `docs/popisky/<stránka>.md`.
- Každý složený obrázek jsem prohlédla a zapsala, co je u popisku nakreslené. Přepis jsem u toho měla před očima (druh lokusu je v dlaždici), takže posuzování není slepé.
- Druhy věcí, jak je píšu v tabulce:

| druh | co to je | výskytů |
|---|---|---|
| zodiak, nahá | nahá postava v kruhu zodiaku, stojí nebo leží, většinou drží hvězdu | 85 |
| zodiak, v kádi | postava v kruhu zodiaku v kádi, nahá nebo oblečená (stránky f70v1 až f72r1) | 41 |
| lázně, postava | nahá žena v lázni, v kádi nebo v řadě postav | 30 |
| lázně, voda | trubka, výpust, proud vody, okraj kádě se skupinou žen | 20 |
| hvězda | hvězda v poli hvězd (f68r) | 15 |
| tvář měsíce | kulatá tvář měsíce v diagramu f67r2 (přepis ji vede jako „u hvězdy“) | 8 |
| pás diagramu | text v pásu nebo na obvodu kruhového diagramu, u výseče, ne u jednotlivé věci | 32 |
| kus rostliny | kořen, list nebo rostlinka ve farmacii | 60 |
| nádoba | nádoba ve farmacii | 3 |
| růžice | místo na rozkládacím listu s růžicemi; věc, ke které popisek patří, většinou nejde určit | 34 |
| text bez kresby | slovo nebo řádek bez kresby: sloupec u okraje f66r, rohový text růžic | 11 |
| neviděno | výskyt bez obdélníku, neviděla jsem ho | 18 |

- Verdikt: **stejná věc** (totéž nakreslené), **stejný druh věci** (všechny výskyty u jednoho druhu z tabulky; postavy zodiaku a lázní beru jako jeden druh), **podobné** (příbuzné druhy, třeba postava v lázni a proud vody vedle ní), **úplně jiné věci** (aspoň dva různé druhy), **nejde poznat** (druhý výskyt jsem neviděla, nebo žádný výskyt nestojí u jasné věci).
- Kontrola náhodou je z přepisu, ne z očí: `scripts/figures/label_crops.py --chance` míchá slova mezi všemi 1 037 místy popisků (2 000krát) a počítá slova, jejichž všechny výskyty jsou jednoho druhu podle typu lokusu.

## Tabulka: slovo, výskyty, co je nakreslené, verdikt

Řazeno podle počtu výskytů. Číslo za lokusem je číslo popisku v `docs/popisky/<stránka>.md`.

| slovo | lokus (číslo popisku) | druh | co je tam nakreslené | verdikt pro slovo |
|---|---|---|---|---|
| `otedy` (10×) | f73r.3 (č. 3) | zodiak, nahá | nahá postava s hvězdou, vnější kruh nahoře; popisek mezi dvěma postavami | **úplně jiné věci** |
|  | f73v.23 (č. 21) | zodiak, nahá | nahá postava ve vnitřním kruhu |  |
|  | f75v.54 (č. 31) | lázně, voda | levý okraj kádě plné žen, první ve sloupci popisků |  |
|  | f77r.3 (č. 3) | lázně, voda | mezi dvěma výpustmi trubky, ze kterých kape voda |  |
|  | f82v.2 (č. 2) | lázně, postava | nahá žena s trubkou, která končí červeným hrotem |  |
|  | f84r.8 (č. 8) | lázně, postava | žena v zelené lázni pod obloukem baldachýnu |  |
|  | fRos.72 (č. 62) | růžice | prostřední růžice, svisle mezi věžemi |  |
|  | fRos.107 (č. 95) | neviděno | bez obdélníku |  |
|  | fRos.111 (č. 99) | růžice | na pásu mezi dvěma růžicemi |  |
|  | fRos.130 (č. 115) | růžice | výseč dolní růžice |  |
| `otaly` (9×) | f70v2.15 (č. 13) | zodiak, v kádi | postava v kádi, vnější kruh dole | **úplně jiné věci** |
|  | f70v1.6 (č. 5) | zodiak, v kádi | postava v kádi, vnější kruh vpravo |  |
|  | f72v3.31 (č. 29) | neviděno | bez obdélníku |  |
|  | f72v3.32 (č. 30) | zodiak, nahá | nahá stojící postava, popisek svisle vedle ní |  |
|  | f73r.1 (č. 1) | zodiak, nahá | nahá postava s hvězdou, vnější kruh nahoře |  |
|  | f73r.6 (č. 5) | zodiak, nahá | nahá postava, druhý kruh |  |
|  | f84r.47 (č. 13) | lázně, voda | modrý proud vody na levém okraji vedle textu |  |
|  | f88r.6 (č. 6) | kus rostliny | svazek světlých kořenů se zeleným listem |  |
|  | f99v.6 (č. 6) | kus rostliny | zelený pilovitý list v horní řadě |  |
| `oky` (8×) | f68r3.15 (č. 6) | hvězda | mezi hvězdami hvězdného pole (`chky oky`) | **úplně jiné věci** |
|  | f70v2.6 (č. 4) | zodiak, v kádi | mezi dvěma postavami v kádích, vnější kruh nahoře |  |
|  | f72v3.22 (č. 20) | zodiak, nahá | mezi dvěma nahými stojícími postavami |  |
|  | f73r.26 (č. 24) | zodiak, nahá | ležící postava ve vnitřním kruhu u zvířete |  |
|  | f73v.25 (č. 23) | zodiak, nahá | postava ve vnitřním kruhu u střelce |  |
|  | fRos.147 (č. 121) | neviděno | bez obdélníku |  |
|  | f99r.4 (č. 4) | kus rostliny | červenohnědý visící kořen v horní řadě |  |
|  | f99r.24 (č. 19) | kus rostliny | žlutý kořen s vějířem hrotů |  |
| `okal` (7×) | f67r2.22 (č. 14) | pás diagramu | ve výseči diagramu nad červenou tváří měsíce | **úplně jiné věci** |
|  | f67v1.3 (č. 3) | pás diagramu | v pásu obdélníčků na obvodu kruhu (`okal ary`) |  |
|  | f72r2.9 (č. 8) | zodiak, nahá | mezi dvěma nahými postavami s hvězdou |  |
|  | f72r2.11 (č. 10) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f72v1.16 (č. 13) | zodiak, nahá | nahá postava, vnitřní kruh |  |
|  | f73v.27 (č. 24) | zodiak, nahá | ležící postava, vnitřní kruh |  |
|  | f82r.36 (č. 4) | lázně, postava | žena se zdviženou rukou v zelené lázni pod sprškou vody |  |
| `okol` (7×) | f67v1.5 (č. 5) | pás diagramu | v pásu obdélníčků na obvodu kruhu, pod ním hvězdy | **úplně jiné věci** |
|  | f73v.1 (č. 1) | zodiak, nahá | nahá postava, vnější kruh nahoře |  |
|  | f82v.44 (č. 10) | lázně, postava | žena stojící v kádi, drží nad hlavou zelenou trubku |  |
|  | f88r.15 (č. 10) | kus rostliny | mezi hnědým kořenem, zeleným listem a pařezem s kořeny |  |
|  | f89r2.10 (č. 7) | kus rostliny | velký žlutozelený propletený kořen |  |
|  | f101v.10 (č. 10) | kus rostliny | malá rostlina se zelenými listy u oranžového kořene |  |
|  | f102v2.7 (č. 7) | kus rostliny | zelený laločnatý list |  |
| `otal` (7×) | f70v2.16 (č. 14) | zodiak, v kádi | mezi dvěma postavami v kádích dole (`otal arar`) | **úplně jiné věci** |
|  | f70v1.11 (č. 10) | zodiak, v kádi | postava v kádi, vnější kruh vlevo |  |
|  | f70v1.16 (č. 14) | zodiak, v kádi | postava v kádi ve vnitřním kruhu u kozla |  |
|  | f72r2.23 (č. 21) | zodiak, nahá | nahá postava ve vnitřním kruhu nad dvojicí uprostřed |  |
|  | f73r.28 (č. 26) | zodiak, nahá | ležící postava pod zvířetem uprostřed |  |
|  | f75v.50 (č. 27) | lázně, voda | levý okraj kádě plné žen (`otal opal`) |  |
|  | f99v.27 (č. 19) | kus rostliny | narůžovělý kořen s pahýlem vedle červené nádoby |  |
| `ary` (6×) | f67v1.3 (č. 3) | pás diagramu | v pásu obdélníčků na obvodu kruhu (`okal ary`) | **úplně jiné věci**; vždy poslední slovo víceslovného popisku |
|  | f72r1.4 (č. 3) | zodiak, nahá | nahá postava s hvězdou, vnější kruh |  |
|  | f72r1.16 (č. 14) | zodiak, v kádi | postava v kádi ve vnitřním kruhu u býka (`okeey ary`) |  |
|  | f72r2.12 (č. 11) | zodiak, nahá | nahá postava s hvězdou (`okeey ary`) |  |
|  | fRos.73 (č. 63) | růžice | prostřední růžice, svisle mezi věžemi |  |
|  | f99v.5 (č. 5) | kus rostliny | tmavě červený kořen s prsty (`dar ary`) |  |
| `okeey` (6×) | f69r.8 (č. 4) | pás diagramu | nad obvodem kola s výsečemi | **úplně jiné věci** |
|  | f72r1.16 (č. 14) | zodiak, v kádi | postava v kádi ve vnitřním kruhu u býka |  |
|  | f72r2.12 (č. 11) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f72v1.25 (č. 21) | zodiak, nahá | mezi dvěma nahými postavami nad vahami |  |
|  | f73r.10 (č. 9) | zodiak, nahá | ležící nahá postava, vnější kruh |  |
|  | f75v.51 (č. 28) | lázně, voda | nad kádí plnou žen (`okeey lol`) |  |
| `otar` (6×) | f67r2.57 (č. 25) | tvář měsíce | svisle vedle žluté tváře měsíce | **úplně jiné věci**; vždy první slovo dvouslovného nebo tříslovného popisku |
|  | f70v2.22 (č. 19) | zodiak, v kádi | postava v kádi, vnitřní kruh |  |
|  | f70v2.23 (č. 20) | zodiak, v kádi | sousední postava v kádi, vnitřní kruh |  |
|  | f71v.9 (č. 8) | zodiak, v kádi | postava v kádi |  |
|  | f71v.16 (č. 14) | zodiak, v kádi | postava v kádi, vnitřní kruh |  |
|  | f88v.4 (č. 4) | kus rostliny | oranžový zkroucený kořen s chocholem |  |
| `otchdy` (6×) | f67v2.1 (č. 1) | pás diagramu | levý horní roh stránky u trojice kruhových tváří | **úplně jiné věci** |
|  | f68r1.23 (č. 16) | hvězda | hvězda v poli hvězd |  |
|  | f77r.49 (č. 9) | lázně, postava | žena v mušlovité kádi u levého okraje |  |
|  | fRos.45 (č. 38) | neviděno | bez obdélníku |  |
|  | fRos.50 (č. 42) | růžice | u okraje růžice s okvětními plátky, na přehybu |  |
|  | fRos.108 (č. 96) | růžice | na pásu mezi růžicemi, vedle `otody` |  |
| `air` (5×) | f66r.26 (č. 25) | text bez kresby | slovo ve sloupci u levého okraje textu, bez kresby | **úplně jiné věci**; na f69r dvakrát na obvodu téhož kola |
|  | f67r2.64 (č. 32) | tvář měsíce | svisle mezi tvářemi měsíce a velkou hvězdou uprostřed |  |
|  | f69r.10 (č. 6) | pás diagramu | na obvodu kola s výsečemi |  |
|  | f69r.15 (č. 11) | pás diagramu | na obvodu kola s výsečemi |  |
|  | f72v2.5 (č. 4) | zodiak, nahá | nahá postava s hvězdou, vnější kruh |  |
| `daiin` (5×) | f66r.82 (č. 47) | text bez kresby | řádek textu u ležící postavy dole na stránce | **úplně jiné věci** |
|  | f67r2.56 (č. 24) | tvář měsíce | vedle červené tváře měsíce |  |
|  | f69r.19 (č. 15) | pás diagramu | na obvodu kola s výsečemi |  |
|  | f72r3.9 (č. 7) | zodiak, nahá | bledá nahá postava, vnější kruh dole |  |
|  | f72v3.13 (č. 12) | zodiak, nahá | bledá nahá postava, vnější kruh dole |  |
| `dar` (5×) | f67v1.4 (č. 4) | pás diagramu | v pásu obdélníčků na obvodu kruhu | **úplně jiné věci**; dva kořeny ve farmacii jsou tatáž věc (líc a rub listu 99) |
|  | f69r.7 (č. 3) | pás diagramu | nad obvodem kola s výsečemi |  |
|  | f78r.44 (č. 3) | lázně, voda | vedle řetězu kádí, kterými protéká voda |  |
|  | f99r.35 (č. 26) | kus rostliny | tmavě červený kořen se stékajícími prsty |  |
|  | f99v.5 (č. 5) | kus rostliny | tmavě červený kořen se stékajícími prsty |  |
| `okaiin` (5×) | f72r3.12 (č. 10) | zodiak, nahá | bledá nahá postava | **úplně jiné věci** |
|  | f72v2.21 (č. 19) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f83v.35 (č. 4) | lázně, voda | ústí zelené trubky, ze kterého teče voda |  |
|  | f88v.14 (č. 9) | kus rostliny | světlý rozvětvený kořen mezi zelenými listy |  |
|  | f89r1.14 (č. 9) | kus rostliny | dlouhý světlý kořen stočený do smyčky |  |
| `okaly` (5×) | f72r2.10 (č. 9) | zodiak, nahá | nahá postava s hvězdou, vnější kruh | **stejný druh věci**; pětkrát u nahé ženské postavy |
|  | f72r2.18 (č. 17) | zodiak, nahá | postava ve vnitřním kruhu |  |
|  | f72v3.9 (č. 8) | zodiak, nahá | bledá nahá postava |  |
|  | f72v3.17 (č. 16) | zodiak, nahá | bledá nahá postava |  |
|  | f80r.3 (č. 3) | lázně, postava | nahá žena v horní řadě postav |  |
| `okar` (5×) | f67r2.3 (č. 3) | pás diagramu | červený text ve vnějším pásu kruhu nahoře | **úplně jiné věci**; na f67r2 dvakrát jako poslední slovo červeného textu ve vnějším pásu |
|  | f67r2.10 (č. 10) | pás diagramu | červený text ve vnějším pásu kruhu dole |  |
|  | f80r.9 (č. 9) | lázně, postava | nahá žena v horní řadě, drží ji menší postava |  |
|  | fRos.131 (č. 116) | neviděno | bez obdélníku |  |
|  | f99r.2 (č. 2) | kus rostliny | první kus v horní řadě vedle červené nádoby |  |
| `okary` (5×) | f72v3.27 (č. 25) | zodiak, nahá | bledá nahá postava | **úplně jiné věci** |
|  | f73r.23 (č. 21) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f80r.5 (č. 5) | lázně, postava | nahá žena v horní řadě postav |  |
|  | fRos.25 (č. 22) | růžice | horní růžice, svisle u paprsků z výpusti nad hvězdným polem |  |
|  | f99r.11 (č. 11) | kus rostliny | hnědý kořen s úponky v horní řadě vpravo |  |
| `okeody` (5×) | f72v2.15 (č. 14) | zodiak, nahá | bledá postava | **úplně jiné věci**; na f102v1 u dvou sousedních, různě vypadajících kořenů |
|  | f73r.7 (č. 6) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f73v.6 (č. 5) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f102v1.2 (č. 2) | kus rostliny | bílý vějířovitý pahýl s oranžovými kořínky vedle nádoby |  |
|  | f102v1.3 (č. 3) | kus rostliny | sousední růžová hlíza s oranžovými kořínky |  |
| `otol` (5×) | f68r1.25 (č. 18) | hvězda | hvězda v poli hvězd | **úplně jiné věci**; v lázních dvakrát u trubky |
|  | f77r.5 (č. 5) | lázně, voda | mezi výpustmi trubky (o dva popisky dál než `otedy`) |  |
|  | f77v.2 (č. 2) | lázně, voda | rozvětvená trubka mezi dvěma ženami |  |
|  | fRos.149 (č. 123) | neviděno | bez obdélníku |  |
|  | f101v.3 (č. 3) | kus rostliny | rostlinka se zelenými listy v horní řadě |  |
| `char` (4×) | f69r.9 (č. 5) | pás diagramu | na obvodu kola s výsečemi | **úplně jiné věci**; vždy uvnitř víceslovného popisku |
|  | f71v.2 (č. 1) | zodiak, v kádi | oblečená postava v kádi s hvězdou |  |
|  | f72r1.7 (č. 6) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f100r.5 (č. 5) | kus rostliny | rostlinka se zelenými listy vpravo nahoře |  |
| `dal` (4×) | f67r2.58 (č. 26) | tvář měsíce | svisle vedle žluté tváře měsíce | **úplně jiné věci**; na f75v dvakrát v přihrádce nad ženou |
|  | f69r.19 (č. 15) | pás diagramu | na obvodu kola s výsečemi |  |
|  | f75v.23 (č. 12) | lázně, postava | přihrádka nad ženou v řadě žen v lázni, druhý řádek |  |
|  | f75v.31 (č. 20) | lázně, postava | přihrádka nad jinou ženou téže řady, druhý řádek (první je `dary`) |  |
| `okain` (4×) | f67r2.28 (č. 15) | tvář měsíce | u červené tváře měsíce | **úplně jiné věci** |
|  | f77v.1 (č. 1) | lázně, voda | nad trubkou, kterou drží žena v kádi |  |
|  | f82v.41 (č. 7) | lázně, postava | dvě ženy v zelené lázni |  |
|  | f89r2.29 (č. 15) | nádoba | zdobená zelenočervená nádoba (mezi ní a zeleným listem) |  |
| `okchdy` (4×) | f78r.2 (č. 2) | lázně, voda | nad řetězem kádí s vodou nahoře na stránce | **úplně jiné věci** |
|  | f83v.34 (č. 3) | lázně, postava | žena, která si lije vodu z nádoby |  |
|  | fRos.90 (č. 79) | růžice | pravá růžice, modře tečkované pole u květu |  |
|  | fRos.125 (č. 110) | růžice | výseč dolní růžice, svisle |  |
| `okedy` (4×) | f72v1.28 (č. 24) | zodiak, nahá | bledá postava u díry v pergamenu | **úplně jiné věci** |
|  | f84r.4 (č. 4) | lázně, postava | ženy v zelené lázni pod obloukem baldachýnu |  |
|  | fRos.24 (č. 21) | růžice | horní růžice, svisle u paprsků z výpusti (soused `okary`) |  |
|  | fRos.104 (č. 92) | růžice | svisle mezi dvěma růžicemi |  |
| `okody` (4×) | f70v2.12 (č. 10) | zodiak, v kádi | mezi dvěma oblečenými postavami v kádích | **úplně jiné věci** |
|  | fRos.34 (č. 31) | neviděno | bez obdélníku |  |
|  | fRos.55 (č. 46) | růžice | svisle mezi růžicemi |  |
|  | f102v2.10 (č. 9) | kus rostliny | hnědý kus rostliny vedle nádoby |  |
| `oteedy` (4×) | f73v.3 (č. 3) | zodiak, nahá | nahá postava, vnější kruh nahoře | **úplně jiné věci** |
|  | f82v.48 (č. 14) | lázně, voda | uvnitř modrozeleného oblouku nad zelenou lázní |  |
|  | fRos.63 (č. 53) | růžice | u vlnitého okraje prostřední růžice |  |
|  | fRos.127 (č. 112) | růžice | výseč dolní růžice, svisle |  |
| `oteey` (4×) | f72r3.9 (č. 7) | zodiak, nahá | bledá postava, vnější kruh dole | **úplně jiné věci**; v zodiaku obakrát první slovo dvouslovného popisku úplně dole na kruhu |
|  | f72v3.14 (č. 13) | zodiak, nahá | bledá postava, vnější kruh dole |  |
|  | f75v.55 (č. 32) | lázně, voda | levý okraj kádě plné žen, hned pod `otedy` |  |
|  | fRos.61 (č. 52) | růžice | prázdná plocha u vlnité stavby |  |
| `otoldy` (4×) | fRos.45 (č. 38) | neviděno | bez obdélníku | **stejný druh věci**; tři kořeny; čtvrtý výskyt na růžicích jsem neviděla |
|  | f89r1.4 (č. 4) | kus rostliny | žlutozelený prohnutý kořen se silným stonkem |  |
|  | f99r.14 (č. 14) | kus rostliny | světle zelený prohnutý kořen s prsty |  |
|  | f99v.2 (č. 2) | kus rostliny | načervenalý ostnatý visící kořen vedle nádoby |  |
| `otoly` (4×) | f72v3.10 (č. 9) | zodiak, nahá | bledá postava | **úplně jiné věci**; v lázních dvakrát nad ženou v řadě |
|  | f75v.37 (č. 26) | lázně, postava | přihrádka nad ženou na pravém konci řady |  |
|  | f84r.11 (č. 11) | lázně, postava | žena v zelené lázni pod obloukem baldachýnu |  |
|  | f101v.8 (č. 8) | kus rostliny | rostlinka se zelenými listy vlevo nahoře |  |
| `arar` (3×) | f70v2.16 (č. 14) | zodiak, v kádi | mezi dvěma postavami v kádích dole | **úplně jiné věci**; vždy druhé slovo dvouslovného popisku |
|  | f71r.2 (č. 1) | zodiak, v kádi | oblečená postava v kádi s hvězdou |  |
|  | fRos.71 (č. 61) | růžice | prostřední růžice, svisle mezi věžemi |  |
| `chdy` (3×) | f69r.14 (č. 10) | pás diagramu | na obvodu kola s výsečemi, poslední slovo ze čtyř | **úplně jiné věci** |
|  | f73r.17 (č. 16) | zodiak, nahá | bledá ležící postava |  |
|  | fRos.151 (č. 125) | neviděno | bez obdélníku |  |
| `dary` (3×) | f66r.4 (č. 4) | text bez kresby | slovo ve sloupci u levého okraje textu, bez kresby | **úplně jiné věci** |
|  | f75v.30 (č. 19) | lázně, postava | přihrádka nad ženou v řadě, první řádek (druhý je `dal`) |  |
|  | f88r.14 (č. 9) | kus rostliny | mezi zeleným listnatým kusem a hnědým kořenem |  |
| `okaldy` (3×) | f72r2.27 (č. 25) | zodiak, nahá | nahá postava, vnitřní kruh | **stejný druh věci**; třikrát u nahé ženské postavy |
|  | f72v3.18 (č. 17) | zodiak, nahá | bledá nahá postava |  |
|  | f82r.37 (č. 5) | lázně, postava | žena v zelené lázni, sousedka té s `okal` |  |
| `okam` (3×) | f72r2.25 (č. 23) | zodiak, nahá | nahá postava, vnitřní kruh | **úplně jiné věci** |
|  | f72v3.4 (č. 3) | zodiak, nahá | mezi dvěma nahými postavami s hvězdou |  |
|  | f89v2.2 (č. 2) | kus rostliny | svazek tenkých oranžových kořenů vedle nádoby |  |
| `okeoly` (3×) | f70v2.18 (č. 16) | zodiak, v kádi | postava v kádi | **úplně jiné věci** |
|  | f72v1.5 (č. 4) | zodiak, nahá | nahá postava s hvězdou |  |
|  | f99r.25 (č. 20) | kus rostliny | oranžovohnědý zúžený pahýl |  |
| `okeos` (3×) | f73r.20 (č. 19) | zodiak, nahá | nahá postava, popisek svisle | **úplně jiné věci** |
|  | f73v.19 (č. 18) | zodiak, nahá | nahá postava, popisek svisle |  |
|  | f102v2.6 (č. 6) | kus rostliny | mezi zelenými listy nad modrým čtverečkem |  |
| `okor` (3×) | f82r.34 (č. 2) | lázně, postava | žena v kádi ukazující rukou ke spršce vody | **úplně jiné věci** |
|  | fRos.43 (č. 36) | neviděno | bez obdélníku |  |
|  | f99r.8 (č. 8) | kus rostliny | pahýl z trubiček v horní řadě |  |
| `olaiin` (3×) | f72r3.24 (č. 21) | zodiak, nahá | bledá nahá postava | **úplně jiné věci** |
|  | f82r.44 (č. 12) | lázně, postava | pod hlavami žen vykukujících ze zelené lázně |  |
|  | f89v1.23 (č. 7) | kus rostliny | mezi dvěma světlými kořeny se zelenými listy |  |
| `ols` (3×) | f67r2.2 (č. 2) | pás diagramu | text ve vnějším pásu kruhu | **podobné**; třikrát text v pásu kruhového diagramu, nikdy u jednotlivé věci |
|  | f67v1.12 (č. 12) | pás diagramu | v pásu obdélníčků na obvodu kruhu |  |
|  | fRos.75 (č. 65) | růžice | mezi šupinovými pásy u středu růžic |  |
| `otalam` (3×) | f69r.19 (č. 15) | pás diagramu | na obvodu kola s výsečemi | **úplně jiné věci** |
|  | f70v2.25 (č. 22) | zodiak, v kádi | postava v zelené kádi, vnitřní kruh |  |
|  | f99r.13 (č. 13) | kus rostliny | dlouhý vodorovný oranžovohnědý kořen |  |
| `otaldy` (3×) | f70v2.17 (č. 15) | zodiak, v kádi | mezi dvěma postavami v kádích dole | **úplně jiné věci** |
|  | f88r.12 (č. 7) | nádoba | mezi červenou nádobou a oranžovým kořenem |  |
|  | f101v.2 (č. 2) | kus rostliny | rostlinka se zelenými listy v horní řadě |  |
| `otody` (3×) | f70v2.9 (č. 7) | zodiak, v kádi | žena v kádi s hvězdou | **úplně jiné věci** |
|  | fRos.84 (č. 74) | růžice | v řadě svislých popisků v pásu pod prostřední růžicí |  |
|  | fRos.109 (č. 97) | růžice | na pásu mezi růžicemi, vedle `otchdy` |  |
| `otor` (3×) | f68r1.26 (č. 19) | hvězda | hvězda u levého okraje pole | **úplně jiné věci** |
|  | f88r.24 (č. 14) | kus rostliny | pařez s oranžovými kořeny a zeleným listem (`otor am`) |  |
|  | f99v.3 (č. 3) | kus rostliny | červeně třásnitý kořen v horní řadě (`otor chy`) |  |
| `oty` (3×) | f70v2.5 (č. 3) | zodiak, v kádi | nahá žena v kádi, vnější kruh nahoře | **stejný druh věci**; třikrát u ženy ve vodě nebo v kádi; na f70v2 u dvou postav ob jednu |
|  | f70v2.7 (č. 5) | zodiak, v kádi | nahá žena v kádi, ob jednu vedle (`oty ar`) |  |
|  | f75v.28 (č. 17) | lázně, postava | přihrádka nad ženou v řadě žen v lázni, první řádek |  |
| `qokal` (3×) | f66r.13 (č. 13) | text bez kresby | slovo ve sloupci u levého okraje textu, bez kresby | **nejde poznat**; viděla jsem jeden výskyt ze tří |
|  | f75v.25 (č. 14) | lázně, postava | přihrádka nad ženou v řadě žen v lázni, druhý řádek |  |
|  | fRos.157 (č. 131) | neviděno | bez obdélníku |  |
| `ain` (2×) | fRos.3 (č. 1) | text bez kresby | sloupec krátkých řádků v levém horním rohu růžic, ne popisek věci | **úplně jiné věci** |
|  | f99r.7 (č. 7) | kus rostliny | žlutozelený spletený kus v horní řadě |  |
| `araly` (2×) | f69r.17 (č. 13) | pás diagramu | pod obvodem kola s výsečemi | **úplně jiné věci**; obakrát poslední slovo |
|  | f70v1.15 (č. 13) | zodiak, v kádi | postava v kádi ve vnitřním kruhu u kozla |  |
| `arom` (2×) | f71v.2 (č. 1) | zodiak, v kádi | oblečená postava v kádi s hvězdou (`char arom`) | **úplně jiné věci** |
|  | f101v.11 (č. 11) | kus rostliny | mezi oranžovým kořenem a zelenými listy |  |
| `cheoldy` (2×) | f72v2.9 (č. 8) | zodiak, nahá | bledá postava u pravého okraje | **stejný druh věci**; stejná stránka |
|  | f72v2.19 (č. 18) | zodiak, nahá | bledá postava s hvězdou |  |
| `ches` (2×) | f72r3.7 (č. 5) | zodiak, nahá | bledá postava u okraje, popisek svisle | **úplně jiné věci**; obakrát poslední slovo |
|  | f89r1.12 (č. 7) | kus rostliny | tlustý světlý kořen se smyčkou vedle červené nádoby |  |
| `chky` (2×) | f67r2.11 (č. 11) | pás diagramu | červený text ve vnějším pásu kruhu | **úplně jiné věci** |
|  | f68r3.15 (č. 6) | hvězda | mezi hvězdami hvězdného pole |  |
| `chol` (2×) | f68r2.25 (č. 18) | hvězda | hvězda v poli hvězd (`odair chol`) | **úplně jiné věci** |
|  | f89r1.12 (č. 7) | kus rostliny | tlustý světlý kořen se smyčkou (`chol ches`) |  |
| `chor` (2×) | f99v.28 (č. 20) | kus rostliny | hnědožlutý vějířovitý kořen | **stejný druh věci**; dva kusy rostlin, tvarem a barvou si nepodobné |
|  | f102v2.4 (č. 4) | kus rostliny | tmavě zelený list nad hnědým kořenem |  |
| `dair` (2×) | f69r.14 (č. 10) | pás diagramu | na obvodu kola s výsečemi vpravo | **stejný druh věci**; stejná stránka, dvakrát obvod téhož kola |
|  | f69r.18 (č. 14) | pás diagramu | na obvodu kola s výsečemi vlevo dole |  |
| `daldy` (2×) | f75v.22 (č. 11) | lázně, postava | přihrádka nad ženou v řadě, první řádek | **stejný druh věci**; stejná stránka, dvě různé ženy téže řady |
|  | f75v.32 (č. 21) | lázně, postava | přihrádka nad jinou ženou téže řady, první řádek |  |
| `dam` (2×) | f65r.1 (č. 1) | neviděno | bez obdélníku (stránka herbáře) | **nejde poznat**; jeden výskyt neviděn |
|  | f99r.40 (č. 31) | kus rostliny | kořen se zeleným listem u pravého okraje |  |
| `dan` (2×) | f71v.10 (č. 9) | zodiak, v kádi | oblečená postava v kádi | **úplně jiné věci**; obakrát poslední slovo |
|  | f89r1.14 (č. 9) | kus rostliny | dlouhý světlý kořen stočený do smyčky |  |
| `darol` (2×) | f75v.21 (č. 10) | lázně, postava | přihrádka nad ženou v řadě, druhý řádek | **podobné**; obakrát u nahé ženy v zelené lázni; na f82r spíš u proudu vody |
|  | f82r.35 (č. 3) | lázně, voda | nad sprškou vody vedle ukazující ženy |  |
| `dchdy` (2×) | f77r.6 (č. 6) | lázně, voda | mezi výpustmi trubky (soused `otol` a `otedy`) | **úplně jiné věci** |
|  | f100v.8 (č. 8) | kus rostliny | stromek se zelenou korunou |  |
| `dchol` (2×) | f68r2.12 (č. 5) | hvězda | hvězda v poli hvězd | **stejný druh věci**; dvakrát jedna hvězda, dva různé diagramy téhož rozkládacího listu |
|  | f68r3.10 (č. 1) | hvězda | hvězda vedle shluku sedmi hvězdiček |  |
| `doly` (2×) | f66r.11 (č. 11) | text bez kresby | slovo ve sloupci u levého okraje textu, bez kresby | **úplně jiné věci**; na f66r nestojí u kresby |
|  | f89r2.2 (č. 2) | kus rostliny | oranžový kořen vedle nádoby |  |
| `ocfhhy` (2×) | f72v3.12 (č. 11) | zodiak, nahá | bledá postava dole | **stejný druh věci** |
|  | f72v1.7 (č. 6) | zodiak, nahá | mezi nahými postavami, jedna s korunou |  |
| `odair` (2×) | f68r2.25 (č. 18) | hvězda | hvězda v poli hvězd | **úplně jiné věci** |
|  | f69r.6 (č. 2) | pás diagramu | na obvodu kola s výsečemi |  |
| `odal` (2×) | f72v1.10 (č. 9) | zodiak, nahá | nahá postava | **úplně jiné věci** |
|  | fRos.65 (č. 55) | růžice | u vlnitého okraje prostřední růžice |  |
| `oeedy` (2×) | f72v3.25 (č. 23) | zodiak, nahá | bledá ležící postava | **stejný druh věci** |
|  | f72v2.23 (č. 21) | zodiak, nahá | mezi dvěma nahými postavami |  |
| `oeeodaiin` (2×) | f72r3.10 (č. 8) | zodiak, nahá | bledá postava dole | **stejný druh věci** |
|  | f72v2.3 (č. 2) | zodiak, nahá | nahá postava s hvězdou nahoře |  |
| `okalar` (2×) | f72r2.8 (č. 7) | zodiak, nahá | mezi dvěma nahými postavami s hvězdou | **stejný druh věci** |
|  | f72r3.22 (č. 19) | zodiak, nahá | bledá postava |  |
| `okaram` (2×) | f70v2.27 (č. 24) | zodiak, v kádi | postava v kádi | **stejný druh věci**; jednou v kádi, jednou nahá stojící |
|  | f72r2.3 (č. 3) | zodiak, nahá | mezi dvěma nahými stojícími postavami nahoře |  |
| `okchy` (2×) | f67r2.5 (č. 5) | pás diagramu | červený text ve vnějším pásu kruhu | **nejde poznat**; ani jeden výskyt nestojí u jasné věci |
|  | fRos.51 (č. 43) | růžice | u okraje růžice na přehybu, vedle `otchdy` |  |
| `okealar` (2×) | f70v1.16 (č. 14) | zodiak, v kádi | postava v kádi ve vnitřním kruhu u kozla | **stejný druh věci**; jednou v kádi, jednou nahá stojící |
|  | f72r2.5 (č. 5) | zodiak, nahá | nahá stojící postava s hvězdou nahoře |  |
| `okeeos` (2×) | f73r.32 (č. 30) | zodiak, nahá | nahá postava | **úplně jiné věci** |
|  | f100r.16 (č. 12) | kus rostliny | rostlinka s vidlicovitým zeleným listem a kořenem |  |
| `okodar` (2×) | f67r2.63 (č. 31) | tvář měsíce | svisle vedle žluté tváře měsíce | **podobné**; stejná stránka; jednou přímo u tváře, jednou ve výseči mezi tvářemi a hvězdou |
|  | f67r2.67 (č. 35) | tvář měsíce | ve výseči mezi velkou hvězdou a tvářemi měsíce |  |
| `okolar` (2×) | f71v.4 (č. 3) | zodiak, v kádi | oblečená postava v kádi s hvězdou | **úplně jiné věci** |
|  | fRos.124 (č. 109) | růžice | výseč dolní růžice |  |
| `okoldy` (2×) | f68r1.28 (č. 21) | hvězda | hvězda v poli hvězd | **úplně jiné věci** |
|  | f82v.45 (č. 11) | lázně, voda | věc podobná sprše nebo medúze se zelenými proudy u pravého okraje |  |
| `okolo` (2×) | f80r.4 (č. 4) | lázně, postava | nahá žena v horní řadě postav | **úplně jiné věci** |
|  | f99r.12 (č. 12) | kus rostliny | oranžový chlupatý kořen vedle červené nádoby |  |
| `okolshy` (2×) | f70v1.9 (č. 8) | zodiak, v kádi | postava v kádi | **stejný druh věci**; obakrát žena ve vodě: v kádi zodiaku a v lázni pod obloukem |
|  | f84r.10 (č. 10) | lázně, postava | žena v zelené lázni pod obloukem baldachýnu |  |
| `okos` (2×) | f68r3.13 (č. 4) | hvězda | hvězda u vnitřního kruhu | **úplně jiné věci** |
|  | f99r.33 (č. 24) | kus rostliny | světlý tečkovaný zkroucený kořen vedle nádoby |  |
| `okydy` (2×) | f70v2.19 (č. 17) | zodiak, v kádi | mezi dvěma postavami v kádích | **stejný druh věci**; jednou v kádi, jednou nahá |
|  | f72v1.24 (č. 20) | zodiak, nahá | nahá předkloněná postava |  |
| `olkeedal` (2×) | f57v.8 (č. 4) | pás diagramu | ve středu kotouče mezi postavou a obláčkem ve tvaru květu | **úplně jiné věci** |
|  | f77v.3 (č. 3) | lázně, voda | nad trubkou nahoře na stránce |  |
| `olky` (2×) | f80r.7 (č. 7) | lázně, postava | žena s korunou sedící na modré kádi | **úplně jiné věci** |
|  | f99v.30 (č. 22) | kus rostliny | červenohnědý vějířovitý kořen |  |
| `opaiin` (2×) | f73r.19 (č. 18) | zodiak, nahá | bledá postava | **úplně jiné věci** |
|  | fRos.49 (č. 41) | růžice | u okraje růžice s plátky |  |
| `opal` (2×) | f72v3.30 (č. 28) | neviděno | bez obdélníku | **nejde poznat**; jeden výskyt neviděn |
|  | f75v.50 (č. 27) | lázně, voda | levý okraj kádě plné žen (`otal opal`) |  |
| `opar` (2×) | fRos.27 (č. 24) | růžice | horní růžice, u paprsků z výpusti (sousedé `okedy`, `okary`) | **nejde poznat**; stejná stránka, dvě různá místa růžic |
|  | fRos.68 (č. 58) | růžice | u vlnitého okraje prostřední růžice |  |
| `opchdy` (2×) | fRos.96 (č. 84) | růžice | u výběžku levé dolní růžice | **nejde poznat**; jeden výskyt neviděn |
|  | fRos.156 (č. 130) | neviděno | bez obdélníku |  |
| `opy` (2×) | fRos.64 (č. 54) | růžice | u vlnitého okraje prostřední růžice (sousedé `oteedy`, `odal`) | **nejde poznat**; stejná stránka, dvě různá místa růžic |
|  | fRos.81 (č. 71) | růžice | v řadě svislých popisků v pásu pod prostřední růžicí |  |
| `orary` (2×) | f72r2.19 (č. 18) | zodiak, nahá | postava ve vnitřním kruhu | **úplně jiné věci** |
|  | fRos.9 (č. 7) | text bez kresby | sloupec krátkých řádků v levém horním rohu růžic, ne popisek věci |  |
| `oror` (2×) | f102v2.3 (č. 3) | kus rostliny | tmavý list vedle modré nádoby | **nejde poznat**; jeden výskyt neviděn |
|  | f116v.1 (č. 1) | neviděno | bez obdélníku (poslední stránka, řádek textu) |  |
| `ory` (2×) | f72r3.18 (č. 15) | zodiak, nahá | bledá nahá postava | **stejný druh věci**; obakrát nahá ženská postava |
|  | f75v.27 (č. 16) | lázně, postava | přihrádka nad ženou v řadě, druhý řádek |  |
| `osal` (2×) | fRos.41 (č. 34) | neviděno | bez obdélníku | **nejde poznat**; jeden výskyt neviděn |
|  | f88r.2 (č. 2) | kus rostliny | hnědočervený kořen se světlým stonkem |  |
| `otaiin` (2×) | f71v.7 (č. 6) | zodiak, v kádi | oblečená postava v kádi s hvězdou | **stejný druh věci**; obě v kádi |
|  | f72r1.9 (č. 8) | zodiak, v kádi | postava v kádi, vnitřní kruh dole (`otaiin otain`) |  |
| `otain` (2×) | f72r1.9 (č. 8) | zodiak, v kádi | postava v kádi, vnitřní kruh dole (`otaiin otain`) | **podobné**; postava v kádi a skupina žen v lázni |
|  | f81v.28 (č. 1) | lázně, voda | levý okraj zelené lázně se ženami (`otain olkal`) |  |
| `otair` (2×) | f72r2.14 (č. 13) | zodiak, nahá | nahá postava | **úplně jiné věci**; obakrát první slovo ze dvou |
|  | f89v2.12 (č. 8) | kus rostliny | oranžový zkroucený kořen se zeleným listem |  |
| `otalaiin` (2×) | f70v1.14 (č. 12) | zodiak, v kádi | postava v kádi u kozla | **stejný druh věci**; obě v kádi |
|  | f71v.15 (č. 13) | zodiak, v kádi | červeně oblečená postava v kádi |  |
| `otaldar` (2×) | f70v2.11 (č. 9) | zodiak, v kádi | oblečená postava s čapkou v kádi | **stejný druh věci**; obě oblečené, v kádi |
|  | f71r.17 (č. 15) | zodiak, v kádi | oblečená postava v kádi |  |
| `otaraldy` (2×) | f72r1.8 (č. 7) | zodiak, nahá | nahá postava s hvězdou | **stejný druh věci**; obě nahé |
|  | f72r2.7 (č. 6) | zodiak, nahá | nahá postava s hvězdou |  |
| `otcheody` (2×) | f68r1.10 (č. 3) | hvězda | hvězda v poli hvězd | **úplně jiné věci**; hvězda sama a postava držící hvězdu; může jít v obou případech o hvězdu |
|  | f72v3.6 (č. 5) | zodiak, nahá | nahá postava držící hvězdu |  |
| `otear` (2×) | f70v1.17 (č. 15) | zodiak, v kádi | postava v kádi ve vnitřním kruhu u kozla | **úplně jiné věci** |
|  | f100r.3 (č. 3) | kus rostliny | rostlina s velkými pilovitými zelenými listy nahoře |  |
| `otedal` (2×) | f82v.4 (č. 4) | lázně, postava | žena stojící v kádi na noze, pod koncem duhového oblouku | **úplně jiné věci** |
|  | fRos.48 (č. 40) | růžice | u okraje růžice s plátky |  |
| `oteody` (2×) | f73v.2 (č. 2) | zodiak, nahá | nahá stojící postava, vnější kruh nahoře | **stejný druh věci**; stejná stránka, dvě různé postavy |
|  | f73v.13 (č. 12) | zodiak, nahá | ležící postava vpravo |  |
| `oteoly` (2×) | f72v1.4 (č. 3) | zodiak, nahá | nahá postava s hvězdou | **úplně jiné věci** |
|  | fRos.115 (č. 101) | růžice | vedle malého kroužku se znakem T v levém dolním rohu |  |
| `oteos` (2×) | f69r.5 (č. 1) | pás diagramu | na obvodu kola s výsečemi | **úplně jiné věci**; obakrát první slovo |
|  | f71r.2 (č. 1) | zodiak, v kádi | oblečená postava v kádi s hvězdou |  |
| `otochedy` (2×) | f68r1.35 (č. 27) | hvězda | hvězda v poli hvězd | **úplně jiné věci** |
|  | fRos.7 (č. 5) | text bez kresby | sloupec krátkých řádků v levém horním rohu růžic, ne popisek věci |  |
| `otoky` (2×) | f88r.5 (č. 5) | kus rostliny | mezi hnědooranžovou hlízou a svazkem světlých kořenů | **stejný druh věci**; dva kořeny, tvarem a barvou si nepodobné |
|  | f99v.9 (č. 9) | kus rostliny | růžový pruhovaný kuželovitý kořen |  |
| `otolor` (2×) | f67r2.62 (č. 30) | tvář měsíce | u červené tváře měsíce | **úplně jiné věci** |
|  | f77v.4 (č. 4) | lázně, voda | uvnitř soustavy trubek a nádrží |  |
| `otory` (2×) | f89v2.11 (č. 7) | nádoba | mezi modrou zdobenou nádobou a oranžovým kořenem | **úplně jiné věci**; na f89v2 není jisté, jestli patří k nádobě, nebo ke kořenu vedle |
|  | f102v2.8 (č. 8) | kus rostliny | zelený laločnatý list |  |
| `rary` (2×) | f66r.1 (č. 1) | text bez kresby | slovo ve sloupci u levého okraje textu, bez kresby | **úplně jiné věci**; na f66r nestojí u kresby |
|  | f71r.10 (č. 9) | zodiak, v kádi | oblečená postava v kádi (`oteotey rary`) |  |
| `sary` (2×) | f67v2.20 (č. 4) | pás diagramu | pod středovým znakem diagramu (čtverec se zelenými rohy) | **úplně jiné věci** |
|  | f99v.17 (č. 13) | kus rostliny | tmavě hnědý vějířovitý kořen |  |
| `shar` (2×) | f71v.16 (č. 14) | zodiak, v kádi | postava v kádi, vnitřní kruh (`otar shar`) | **stejný druh věci**; obakrát druhé slovo |
|  | f72r3.30 (č. 26) | zodiak, nahá | bledá postava (`ytoar shar`) |  |
| `sheey` (2×) | f68r2.29 (č. 22) | hvězda | hvězda v poli hvězd | **nejde poznat**; jeden výskyt neviděn |
|  | f116v.1 (č. 1) | neviděno | bez obdélníku (poslední stránka, řádek textu) |  |
| `sheol` (2×) | f73v.7 (č. 6) | zodiak, nahá | nahá postava s hvězdou | **úplně jiné věci** |
|  | f89v2.5 (č. 5) | kus rostliny | malý bledý kořen |  |
| `ykaly` (2×) | f66r.10 (č. 10) | text bez kresby | slovo ve sloupci u levého okraje textu, bez kresby | **nejde poznat**; ani jeden výskyt nestojí u věci |
|  | f67r2.9 (č. 9) | pás diagramu | červený text ve vnějším pásu kruhu |  |
| `ykchdy` (2×) | f68r1.29 (č. 22) | hvězda | hvězda v poli hvězd | **úplně jiné věci** |
|  | f100v.7 (č. 7) | kus rostliny | rostlinka se zelenými listy a oranžovým kořenem (soused `dchdy`) |  |
| `ykedy` (2×) | f75v.35 (č. 24) | lázně, postava | přihrádka nad ženou v řadě, druhý řádek | **úplně jiné věci** |
|  | fRos.126 (č. 111) | růžice | výseč dolní růžice, svisle |  |
| `ykeedy` (2×) | f72v1.21 (č. 18) | zodiak, nahá | bledá nahá postava | **stejný druh věci** |
|  | f73r.9 (č. 8) | zodiak, nahá | nahá postava s hvězdou |  |
| `ykees` (2×) | f66r.82 (č. 47) | text bez kresby | řádek textu u ležící postavy dole na stránce | **nejde poznat**; ani jeden výskyt nestojí u jasné věci |
|  | f67r2.12 (č. 12) | pás diagramu | červený text svisle uvnitř kruhu |  |
| `ykeody` (2×) | f67r2.5 (č. 5) | pás diagramu | červený text ve vnějším pásu kruhu | **úplně jiné věci** |
|  | f73v.12 (č. 11) | zodiak, nahá | ležící nahá postava |  |
| `ykey` (2×) | f73v.28 (č. 25) | zodiak, nahá | ležící postava ve vnitřním kruhu u střelce | **stejný druh věci**; stejná stránka, dvě ležící postavy téhož vnitřního kruhu |
|  | f73v.31 (č. 28) | zodiak, nahá | ležící postava ve vnitřním kruhu u střelce |  |
| `ypaiin` (2×) | f72r3.8 (č. 6) | zodiak, nahá | bledá postava dole | **stejný druh věci** |
|  | f73v.14 (č. 13) | zodiak, nahá | bledá postava vpravo |  |
| `ypal` (2×) | f73v.32 (č. 29) | zodiak, nahá | postava ve vnitřním kruhu | **úplně jiné věci** |
|  | fRos.76 (č. 66) | růžice | mezi šupinovými pásy u středu růžic (soused `ols`) |  |
| `ytal` (2×) | f69r.10 (č. 6) | pás diagramu | na obvodu kola s výsečemi | **nejde poznat**; jeden výskyt neviděn |
|  | f101v.4 (č. 4) | neviděno | bez obdélníku (podle přepisu kus rostliny) |  |
| `ytedar` (2×) | fRos.13 (č. 11) | růžice | u vlnitě pruhovaného jazyka vlevo nahoře | **nejde poznat**; stejná stránka, dvě různá místa růžic |
|  | fRos.73 (č. 63) | růžice | prostřední růžice, svisle mezi věžemi (`ytedar ary`) |  |

Souhrn verdiktů:

| verdikt | všech 121 slov | 45 slov s třemi a více výskyty | 76 slov se dvěma |
|---|---|---|---|
| stejná věc | 0 | 0 | 0 |
| stejný druh věci | 28 | 4 | 24 |
| podobné | 4 | 1 | 3 |
| úplně jiné věci | 75 | 39 | 36 |
| nejde poznat | 14 | 1 | 13 |

## Co mají věci se stejným popiskem společného

### Co přepis nevidí

- **Tvar, barva ani velikost to nejsou.** U kořenů se stejným slovem (`otoldy`, `otoky`, `chor`, `okaiin`, `otor`, `oky`, `okeody`) jsem žádný společný rys nenašla; to souhlasí se slepým srovnáním z 2. 10. Výjimka je `dar` na f99r a f99v.
- **Káď, nebo nahá postava: řídí se stránkou, ne slovem.** V zodiaku jsou postavy na stránkách f70v1 až f72r1 v kádích, dál nahé. Slova, která jsou na obou skupinách stránek, stojí jednou u postavy v kádi a jednou u nahé (`okaram`, `okealar`, `okydy`, `okeoly`, `otal`, `otaly`, `okeey`). Dvojice „obě v kádi“ (`otaiin`, `otalaiin`, `otaldar`, `otar`) jsou všechny ze stránek, kde jsou v kádi všichni.
- **Opakovaná slova stojí pohromadě v řadách stejných věcí.** Kde je nakreslená řada podobných věcí a každá má popisek, je v té řadě opakovaných slov hodně a jsou vedle sebe:
  - f75v, řada žen s přihrádkami nad hlavou (popisky 10 až 26): 11 ze 17 popisků nese opakované slovo (`darol`, `daldy`, `dal`, `qokal`, `ory`, `oty`, `dary`, `dal`, `daldy`, `ykedy`, `otoly`).
  - f80r, horní řada postav: popisky 3, 4, 5, 7 a 9 (`okaly`, `okolo`, `okary`, `olky`, `okar`).
  - f82r, ženy v zelené lázni: čtyři po sobě jdoucí popisky 2 až 5 (`okor`, `darol`, `okal`, `okaldy`).
  - f84r, oblouky baldachýnu: popisky 4, 8, 10, 11 (`okedy`, `otedy`, `okolshy`, `otoly`).
  - f77v, trubky nahoře: první čtyři popisky stránky (`okain`, `otol`, `olkeedal`, `otolor`). f77r: popisky 3, 5, 6 u výpustí jedné trubky (`otedy`, `otol`, `dchdy`).
  - f68r1, pole hvězd: sedm hvězd má slovo, které je jinde popiskem něčeho jiného (`otcheody`, `otchdy`, `otol`, `otor`, `okoldy`, `ykchdy`, `otochedy`).
  - Růžice: ve výsečích dolní růžice nese opakované slovo šest z osmi popisků 109 až 116 (`okolar`, `okchdy`, `ykedy`, `oteedy`, `otedy`, `okar`); u výpustí horní růžice stojí vedle sebe `okedy`, `okary`, `opar`.
  - Proti tomu jsem neměřila, kolik opakovaných slov by v takové řadě bylo náhodou; opakovaná slova pokrývají 357 z 1 037 míst (34 %).
- **Poloha ve víceslovném popisku drží** (přepis ji vidí, ale v `SLOVA.md` není): `ary` je šestkrát ze šesti poslední slovo, `arar`, `araly`, `shar`, `dan`, `ches` taky; `otar` je šestkrát ze šesti první slovo, `oteos`, `otair` taky. `okeey ary` stojí celé dvakrát (f72r1 u postavy v kádi, f72r2 u nahé postavy).
- **Poloha na stránce:** nic soustavného jsem neviděla. Jediná shoda je `oteey`: v zodiaku obakrát úplně dole na vnějším kruhu a obakrát jako první slovo dvouslovného popisku (f72r3, f72v3). Polohu v kruhu (úhel, který kruh) jsem neměřila, jen četla z miniatur.

### Stejné slovo dvakrát na jedné stránce

Je to u 29 slov. Na jedné stránce stojí slovo vždy u stejného druhu věci (stránky jsou jednodruhové), ale u jiného kusu:

| slovo | stránka | u čeho |
|---|---|---|
| `oky` | f99r (č. 4 a 19) | dva kořeny, které si nejsou podobné: červenohnědý visící a žlutý s vějířem hrotů |
| `okeody` | f102v1 (č. 2 a 3) | dva sousední kořeny: bílý vějířovitý pahýl a růžová hlíza; společné mají jen oranžové kořínky |
| `daldy` | f75v (č. 11 a 21) | dvě různé ženy téže řady, pokaždé první řádek přihrádky |
| `dal` | f75v (č. 12 a 20) | dvě různé ženy téže řady, pokaždé druhý řádek přihrádky |
| `oty` | f70v2 (č. 3 a 5) | dvě ženy v kádích ob jednu |
| `otar` | f70v2 (č. 19 a 20), f71v (č. 8 a 14) | na f70v2 dvě sousední postavy v kádích; pokaždé s jiným druhým slovem (`am`, `al`, `ar aly`, `shar`) |
| `otaly` | f73r (č. 1 a 5), f72v3 (č. 29 a 30) | různé nahé postavy; na f72v3 dva sousední popisky |
| `okaly` | f72r2 (č. 9 a 17), f72v3 (č. 8 a 16) | různé postavy v různých kruzích |
| `okal` | f72r2 (č. 8 a 10) | dvě postavy ob jednu |
| `ary` | f72r1 (č. 3 a 14) | nahá postava ve vnějším kruhu a postava v kádi ve vnitřním; pokaždé poslední slovo |
| `otal` | f70v1 (č. 10 a 14) | postava ve vnějším a ve vnitřním kruhu |
| `ykey` | f73v (č. 25 a 28) | dvě ležící postavy téhož vnitřního kruhu |
| `oteody` | f73v (č. 2 a 12) | stojící postava nahoře a ležící vpravo |
| `cheoldy` | f72v2 (č. 8 a 18) | dvě bledé postavy |
| `dair`, `air` | f69r | pokaždé dva úseky obvodu téhož kola |
| `okar`, `okodar` | f67r2 | `okar` dvakrát poslední slovo červeného textu ve vnějším pásu; `okodar` u tváře měsíce a ve výseči vedle |
| `otedy`, `otchdy`, `okedy`, `okchdy`, `okody`, `oteedy`, `otody`, `opar`, `opchdy`, `opy`, `ytedar` | fRos | různá místa růžic, pokaždé daleko od sebe |

Co z toho plyne pro klíč podle stránky: na jedné stránce je klíč jeden, takže stejné slovo by mělo znamenat stejnou věc. Na f99r a f102v1 stojí u dvou kořenů, které jako stejná věc nevypadají. U postav se to rozhodnout nedá, jsou kreslené stejně. Je to málo míst (dvě ve farmacii), ale jsou to jediná, kde se dá klíč stránky vyzkoušet přímo očima.

### Slova, která stojí jen u jednoho druhu věcí napříč stránkami

Kandidáti na skutečné názvy, od nejsilnějšího. Žádný není silný.

| slovo | výskytů | stránky | u čeho | výhrada |
|---|---|---|---|---|
| `okaly` | 5 | f72r2 (2), f72v3 (2), f80r | nahá ženská postava | v textu na 16 řádcích; na f72r2 i f72v3 u dvou různých postav |
| `okaldy` | 3 | f72r2, f72v3, f82r | nahá ženská postava | stejné stránky zodiaku jako `okaly` |
| `oty` | 3 | f70v2 (2), f75v | žena v kádi nebo v lázni | v textu na 101 řádcích |
| `okolshy` | 2 | f70v1, f84r | žena v kádi a žena v lázni | jen dva výskyty |
| `ory` | 2 | f72r3, f75v | nahá ženská postava | jen dva výskyty |
| `dchol` | 2 | f68r2, f68r3 | jedna hvězda | týž rozkládací list |
| `otoldy` | 3 | f89r1, f99r, f99v | kořen | kořeny různé; čtvrtý výskyt na růžicích (fRos.45) jsem neviděla a kořen to tam nebude |
| `otoky` | 2 | f88r, f99v | kořen | kořeny různé |
| `chor` | 2 | f99v, f102v2 | kus rostliny | kořen a list; v textu na 194 řádcích |
| 14 slov jen v zodiaku na dvou stránkách | 2 | f70v1 až f73v | postava v zodiaku | `okalar`, `okaram`, `okealar`, `okydy`, `ocfhhy`, `oeedy`, `oeeodaiin`, `otaiin`, `otalaiin`, `otaldar`, `otaraldy`, `shar`, `ykeedy`, `ypaiin`; zodiak má jen postavy, takže to nic neříká |

- Pět slov společných zodiaku a lázním u ženské postavy je jediná skupina, kde stejné slovo přechází mezi oddíly a zůstává u stejného druhu věci. Proti tomu stojí osm slov, která mezi zodiakem a lázněmi přecházejí od postavy k vodě, trubce nebo okraji kádě: `otedy`, `otaly`, `otal`, `okeey`, `okaiin`, `oteedy`, `oteey`, `otain`. Sedm slov společných zodiaku a lázním stojí v lázních u postavy, ale mají ještě výskyt u jiného druhu věci (`otedy`, `okal`, `okol`, `okary`, `okedy`, `otoly`, `olaiin`).
- Ze 45 slov, která stojí ve farmacii i jinde, nezůstalo u stejného druhu žádné: 41 má „úplně jiné věci“ a u čtyř jsem druhý výskyt neviděla (`otoldy`, `dam`, `oror`, `osal`).

## Dvojice stránek: stejný popisek, úplně jiná věc

Ze slov s verdiktem „úplně jiné věci“ beru každé dva výskyty, které jsou na různých stránkách a u různých druhů věcí (postavy zodiaku a lázní jsou jeden druh; výskyty bez kresby a neviděné vynechávám). Je jich 275 u 70 slov, na 179 dvojicích stránek. Pět slov s tím verdiktem žádnou dvojici nedalo, protože jejich druhý výskyt nestojí u kresby (`ain`, `doly`, `orary`, `otochedy`, `rary`).

Podle druhů věcí:

| druh × druh | dvojic |
|---|---|
| postava × rostlina | 79 |
| postava × růžice | 42 |
| diagram × postava | 35 |
| postava × voda | 29 |
| diagram × rostlina | 14 |
| růžice × voda | 11 |
| rostlina × voda | 10 |
| měsíc × postava | 10 |
| hvězda × rostlina | 8 |
| hvězda × postava | 6 |
| diagram × voda | 4 |
| diagram × měsíc | 4 |
| diagram × růžice | 3 |
| rostlina × růžice | 3 |
| diagram × hvězda | 3 |
| hvězda × voda | 3 |
| hvězda × růžice | 2 |
| měsíc × voda | 2 |
| nádoba × postava | 2 |
| nádoba × rostlina | 2 |
| měsíc × rostlina | 1 |
| měsíc × nádoba | 1 |
| nádoba × voda | 1 |

Dvojice stránek, od těch s nejvíc slovy. V závorce druh věci a číslo lokusu na první a na druhé stránce.

| stránka | stránka | slov | slova |
|---|---|---|---|
| f67r2 | f69r | 3 | `air` (měsíc 64 × diagram 10), `air` (měsíc 64 × diagram 15), `daiin` (měsíc 56 × diagram 19), `dal` (měsíc 58 × diagram 19) |
| f70v2 | f99r | 3 | `oky` (postava 6 × rostlina 4), `oky` (postava 6 × rostlina 24), `okeoly` (postava 18 × rostlina 25), `otalam` (postava 25 × rostlina 13) |
| f70v2 | fRos | 3 | `okody` (postava 12 × růžice 55), `arar` (postava 16 × růžice 71), `otody` (postava 9 × růžice 84), `otody` (postava 9 × růžice 109) |
| f72v1 | fRos | 3 | `okedy` (postava 28 × růžice 24), `okedy` (postava 28 × růžice 104), `odal` (postava 10 × růžice 65), `oteoly` (postava 4 × růžice 115) |
| f73r | f75v | 3 | `otedy` (postava 3 × voda 54), `otal` (postava 28 × voda 50), `okeey` (postava 10 × voda 51) |
| f73r | fRos | 3 | `otedy` (postava 3 × růžice 72), `otedy` (postava 3 × růžice 111), `otedy` (postava 3 × růžice 130), `okary` (postava 23 × růžice 25), `opaiin` (postava 19 × růžice 49) |
| f73v | fRos | 3 | `otedy` (postava 23 × růžice 72), `otedy` (postava 23 × růžice 111), `otedy` (postava 23 × růžice 130), `oteedy` (postava 3 × růžice 63), `oteedy` (postava 3 × růžice 127), `ypal` (postava 32 × růžice 76) |
| f75v | fRos | 3 | `otedy` (voda 54 × růžice 72), `otedy` (voda 54 × růžice 111), `otedy` (voda 54 × růžice 130), `oteey` (voda 55 × růžice 61), `ykedy` (postava 35 × růžice 126) |
| f80r | f99r | 3 | `okar` (postava 9 × rostlina 2), `okary` (postava 5 × rostlina 11), `okolo` (postava 4 × rostlina 12) |
| f82v | fRos | 3 | `otedy` (postava 2 × růžice 72), `otedy` (postava 2 × růžice 111), `otedy` (postava 2 × růžice 130), `oteedy` (voda 48 × růžice 63), `oteedy` (voda 48 × růžice 127), `otedal` (postava 4 × růžice 48) |
| f67r2 | f73v | 2 | `okal` (diagram 22 × postava 27), `ykeody` (diagram 5 × postava 12) |
| f67r2 | f77v | 2 | `okain` (měsíc 28 × voda 1), `otolor` (měsíc 62 × voda 4) |
| f67v1 | f72r2 | 2 | `okal` (diagram 3 × postava 9), `okal` (diagram 3 × postava 11), `ary` (diagram 3 × postava 12) |
| f67v1 | f73v | 2 | `okal` (diagram 3 × postava 27), `okol` (diagram 5 × postava 1) |
| f67v1 | f99v | 2 | `ary` (diagram 3 × rostlina 5), `dar` (diagram 4 × rostlina 5) |
| f68r1 | f77r | 2 | `otchdy` (hvězda 23 × postava 49), `otol` (hvězda 25 × voda 5) |
| f68r3 | f99r | 2 | `oky` (hvězda 15 × rostlina 4), `oky` (hvězda 15 × rostlina 24), `okos` (hvězda 13 × rostlina 33) |
| f69r | f72r1 | 2 | `okeey` (diagram 8 × postava 16), `char` (diagram 9 × postava 7) |
| f69r | f73r | 2 | `okeey` (diagram 8 × postava 10), `chdy` (diagram 14 × postava 17) |
| f69r | f75v | 2 | `okeey` (diagram 8 × voda 51), `dal` (diagram 19 × postava 23), `dal` (diagram 19 × postava 31) |
| f69r | f99r | 2 | `dar` (diagram 7 × rostlina 35), `otalam` (diagram 19 × rostlina 13) |
| f70v1 | f99v | 2 | `otaly` (postava 6 × rostlina 6), `otal` (postava 11 × rostlina 27), `otal` (postava 16 × rostlina 27) |
| f70v2 | f88r | 2 | `otaly` (postava 15 × rostlina 6), `otaldy` (postava 17 × nádoba 12) |
| f70v2 | f99v | 2 | `otaly` (postava 15 × rostlina 6), `otal` (postava 16 × rostlina 27) |
| f72r2 | f75v | 2 | `otal` (postava 23 × voda 50), `okeey` (postava 12 × voda 51) |
| f72r2 | f89v2 | 2 | `okam` (postava 25 × rostlina 2), `otair` (postava 14 × rostlina 12) |
| f72r2 | f99v | 2 | `otal` (postava 23 × rostlina 27), `ary` (postava 12 × rostlina 5) |
| f72r3 | f89r1 | 2 | `okaiin` (postava 12 × rostlina 14), `ches` (postava 7 × rostlina 12) |
| f72v3 | f99r | 2 | `oky` (postava 22 × rostlina 4), `oky` (postava 22 × rostlina 24), `okary` (postava 27 × rostlina 11) |
| f72v3 | fRos | 2 | `okary` (postava 27 × růžice 25), `oteey` (postava 14 × růžice 61) |
| f73r | f99r | 2 | `oky` (postava 26 × rostlina 4), `oky` (postava 26 × rostlina 24), `okary` (postava 23 × rostlina 11) |
| f73r | f99v | 2 | `otaly` (postava 1 × rostlina 6), `otaly` (postava 6 × rostlina 6), `otal` (postava 28 × rostlina 27) |
| f73v | f102v2 | 2 | `okol` (postava 1 × rostlina 7), `okeos` (postava 19 × rostlina 6) |
| f77r | fRos | 2 | `otedy` (voda 3 × růžice 72), `otedy` (voda 3 × růžice 111), `otedy` (voda 3 × růžice 130), `otchdy` (postava 49 × růžice 50), `otchdy` (postava 49 × růžice 108) |
| f82v | f89r2 | 2 | `okol` (postava 44 × rostlina 10), `okain` (postava 41 × nádoba 29) |
| f84r | fRos | 2 | `otedy` (postava 8 × růžice 72), `otedy` (postava 8 × růžice 111), `otedy` (postava 8 × růžice 130), `okedy` (postava 4 × růžice 24), `okedy` (postava 4 × růžice 104) |
| f57v | f77v | 1 | `olkeedal` (diagram 8 × voda 3) |
| f67r2 | f68r3 | 1 | `chky` (diagram 11 × hvězda 15) |
| f67r2 | f70v2 | 1 | `otar` (měsíc 57 × postava 22), `otar` (měsíc 57 × postava 23) |
| f67r2 | f71v | 1 | `otar` (měsíc 57 × postava 9), `otar` (měsíc 57 × postava 16) |
| f67r2 | f72r2 | 1 | `okal` (diagram 22 × postava 9), `okal` (diagram 22 × postava 11) |
| f67r2 | f72r3 | 1 | `daiin` (měsíc 56 × postava 9) |
| f67r2 | f72v1 | 1 | `okal` (diagram 22 × postava 16) |
| f67r2 | f72v2 | 1 | `air` (měsíc 64 × postava 5) |
| f67r2 | f72v3 | 1 | `daiin` (měsíc 56 × postava 13) |
| f67r2 | f75v | 1 | `dal` (měsíc 58 × postava 23), `dal` (měsíc 58 × postava 31) |
| f67r2 | f80r | 1 | `okar` (diagram 3 × postava 9), `okar` (diagram 10 × postava 9) |
| f67r2 | f82r | 1 | `okal` (diagram 22 × postava 36) |
| f67r2 | f82v | 1 | `okain` (měsíc 28 × postava 41) |
| f67r2 | f88v | 1 | `otar` (měsíc 57 × rostlina 4) |
| f67r2 | f89r2 | 1 | `okain` (měsíc 28 × nádoba 29) |
| f67r2 | f99r | 1 | `okar` (diagram 3 × rostlina 2), `okar` (diagram 10 × rostlina 2) |
| f67v1 | f101v | 1 | `okol` (diagram 5 × rostlina 10) |
| f67v1 | f102v2 | 1 | `okol` (diagram 5 × rostlina 7) |
| f67v1 | f72r1 | 1 | `ary` (diagram 3 × postava 4), `ary` (diagram 3 × postava 16) |
| f67v1 | f72v1 | 1 | `okal` (diagram 3 × postava 16) |
| f67v1 | f78r | 1 | `dar` (diagram 4 × voda 44) |
| f67v1 | f82r | 1 | `okal` (diagram 3 × postava 36) |
| f67v1 | f82v | 1 | `okol` (diagram 5 × postava 44) |
| f67v1 | f88r | 1 | `okol` (diagram 5 × rostlina 15) |
| f67v1 | f89r2 | 1 | `okol` (diagram 5 × rostlina 10) |
| f67v1 | f99r | 1 | `dar` (diagram 4 × rostlina 35) |
| f67v1 | fRos | 1 | `ary` (diagram 3 × růžice 73) |
| f67v2 | f68r1 | 1 | `otchdy` (diagram 1 × hvězda 23) |
| f67v2 | f77r | 1 | `otchdy` (diagram 1 × postava 49) |
| f67v2 | f99v | 1 | `sary` (diagram 20 × rostlina 17) |
| f67v2 | fRos | 1 | `otchdy` (diagram 1 × růžice 50), `otchdy` (diagram 1 × růžice 108) |
| f68r1 | f100v | 1 | `ykchdy` (hvězda 29 × rostlina 7) |
| f68r1 | f101v | 1 | `otol` (hvězda 25 × rostlina 3) |
| f68r1 | f72v3 | 1 | `otcheody` (hvězda 10 × postava 6) |
| f68r1 | f77v | 1 | `otol` (hvězda 25 × voda 2) |
| f68r1 | f82v | 1 | `okoldy` (hvězda 28 × voda 45) |
| f68r1 | f88r | 1 | `otor` (hvězda 26 × rostlina 24) |
| f68r1 | f99v | 1 | `otor` (hvězda 26 × rostlina 3) |
| f68r1 | fRos | 1 | `otchdy` (hvězda 23 × růžice 50), `otchdy` (hvězda 23 × růžice 108) |
| f68r2 | f69r | 1 | `odair` (hvězda 25 × diagram 6) |
| f68r2 | f89r1 | 1 | `chol` (hvězda 25 × rostlina 12) |
| f68r3 | f70v2 | 1 | `oky` (hvězda 15 × postava 6) |
| f68r3 | f72v3 | 1 | `oky` (hvězda 15 × postava 22) |
| f68r3 | f73r | 1 | `oky` (hvězda 15 × postava 26) |
| f68r3 | f73v | 1 | `oky` (hvězda 15 × postava 25) |
| f69r | f100r | 1 | `char` (diagram 9 × rostlina 5) |
| f69r | f70v1 | 1 | `araly` (diagram 17 × postava 15) |
| f69r | f70v2 | 1 | `otalam` (diagram 19 × postava 25) |
| f69r | f71r | 1 | `oteos` (diagram 5 × postava 2) |
| f69r | f71v | 1 | `char` (diagram 9 × postava 2) |
| f69r | f72r2 | 1 | `okeey` (diagram 8 × postava 12) |
| f69r | f72r3 | 1 | `daiin` (diagram 19 × postava 9) |
| f69r | f72v1 | 1 | `okeey` (diagram 8 × postava 25) |
| f69r | f72v2 | 1 | `air` (diagram 10 × postava 5), `air` (diagram 15 × postava 5) |
| f69r | f72v3 | 1 | `daiin` (diagram 19 × postava 13) |
| f69r | f78r | 1 | `dar` (diagram 7 × voda 44) |
| f69r | f99v | 1 | `dar` (diagram 7 × rostlina 5) |
| f70v1 | f100r | 1 | `otear` (postava 17 × rostlina 3) |
| f70v1 | f75v | 1 | `otal` (postava 11 × voda 50), `otal` (postava 16 × voda 50) |
| f70v1 | f84r | 1 | `otaly` (postava 6 × voda 47) |
| f70v1 | f88r | 1 | `otaly` (postava 6 × rostlina 6) |
| f70v2 | f101v | 1 | `otaldy` (postava 17 × rostlina 2) |
| f70v2 | f102v2 | 1 | `okody` (postava 12 × rostlina 10) |
| f70v2 | f75v | 1 | `otal` (postava 16 × voda 50) |
| f70v2 | f84r | 1 | `otaly` (postava 15 × voda 47) |
| f70v2 | f88v | 1 | `otar` (postava 22 × rostlina 4), `otar` (postava 23 × rostlina 4) |
| f71r | fRos | 1 | `arar` (postava 2 × růžice 71) |
| f71v | f100r | 1 | `char` (postava 2 × rostlina 5) |
| f71v | f101v | 1 | `arom` (postava 2 × rostlina 11) |
| f71v | f88v | 1 | `otar` (postava 9 × rostlina 4), `otar` (postava 16 × rostlina 4) |
| f71v | f89r1 | 1 | `dan` (postava 10 × rostlina 14) |
| f71v | fRos | 1 | `okolar` (postava 4 × růžice 124) |
| f72r1 | f100r | 1 | `char` (postava 7 × rostlina 5) |
| f72r1 | f75v | 1 | `okeey` (postava 16 × voda 51) |
| f72r1 | f99v | 1 | `ary` (postava 4 × rostlina 5), `ary` (postava 16 × rostlina 5) |
| f72r1 | fRos | 1 | `ary` (postava 4 × růžice 73), `ary` (postava 16 × růžice 73) |
| f72r2 | fRos | 1 | `ary` (postava 12 × růžice 73) |
| f72r3 | f75v | 1 | `oteey` (postava 9 × voda 55) |
| f72r3 | f83v | 1 | `okaiin` (postava 12 × voda 35) |
| f72r3 | f88v | 1 | `okaiin` (postava 12 × rostlina 14) |
| f72r3 | f89v1 | 1 | `olaiin` (postava 24 × rostlina 23) |
| f72r3 | fRos | 1 | `oteey` (postava 9 × růžice 61) |
| f72v1 | f75v | 1 | `okeey` (postava 25 × voda 51) |
| f72v1 | f99r | 1 | `okeoly` (postava 5 × rostlina 25) |
| f72v2 | f102v1 | 1 | `okeody` (postava 15 × rostlina 2), `okeody` (postava 15 × rostlina 3) |
| f72v2 | f83v | 1 | `okaiin` (postava 21 × voda 35) |
| f72v2 | f88v | 1 | `okaiin` (postava 21 × rostlina 14) |
| f72v2 | f89r1 | 1 | `okaiin` (postava 21 × rostlina 14) |
| f72v3 | f101v | 1 | `otoly` (postava 10 × rostlina 8) |
| f72v3 | f75v | 1 | `oteey` (postava 14 × voda 55) |
| f72v3 | f84r | 1 | `otaly` (postava 32 × voda 47) |
| f72v3 | f88r | 1 | `otaly` (postava 32 × rostlina 6) |
| f72v3 | f89v2 | 1 | `okam` (postava 4 × rostlina 2) |
| f72v3 | f99v | 1 | `otaly` (postava 32 × rostlina 6) |
| f73r | f100r | 1 | `okeeos` (postava 32 × rostlina 16) |
| f73r | f102v1 | 1 | `okeody` (postava 7 × rostlina 2), `okeody` (postava 7 × rostlina 3) |
| f73r | f102v2 | 1 | `okeos` (postava 20 × rostlina 6) |
| f73r | f77r | 1 | `otedy` (postava 3 × voda 3) |
| f73r | f84r | 1 | `otaly` (postava 1 × voda 47), `otaly` (postava 6 × voda 47) |
| f73r | f88r | 1 | `otaly` (postava 1 × rostlina 6), `otaly` (postava 6 × rostlina 6) |
| f73v | f101v | 1 | `okol` (postava 1 × rostlina 10) |
| f73v | f102v1 | 1 | `okeody` (postava 6 × rostlina 2), `okeody` (postava 6 × rostlina 3) |
| f73v | f75v | 1 | `otedy` (postava 23 × voda 54) |
| f73v | f77r | 1 | `otedy` (postava 23 × voda 3) |
| f73v | f82v | 1 | `oteedy` (postava 3 × voda 48) |
| f73v | f88r | 1 | `okol` (postava 1 × rostlina 15) |
| f73v | f89r2 | 1 | `okol` (postava 1 × rostlina 10) |
| f73v | f89v2 | 1 | `sheol` (postava 7 × rostlina 5) |
| f73v | f99r | 1 | `oky` (postava 25 × rostlina 4), `oky` (postava 25 × rostlina 24) |
| f75v | f101v | 1 | `otoly` (postava 37 × rostlina 8) |
| f75v | f82v | 1 | `otedy` (voda 54 × postava 2) |
| f75v | f84r | 1 | `otedy` (voda 54 × postava 8) |
| f75v | f88r | 1 | `dary` (postava 30 × rostlina 14) |
| f75v | f99v | 1 | `otal` (voda 50 × rostlina 27) |
| f77r | f100v | 1 | `dchdy` (voda 6 × rostlina 8) |
| f77r | f101v | 1 | `otol` (voda 5 × rostlina 3) |
| f77r | f82v | 1 | `otedy` (voda 3 × postava 2) |
| f77r | f84r | 1 | `otedy` (voda 3 × postava 8) |
| f77v | f101v | 1 | `otol` (voda 2 × rostlina 3) |
| f77v | f82v | 1 | `okain` (voda 1 × postava 41) |
| f77v | f89r2 | 1 | `okain` (voda 1 × nádoba 29) |
| f78r | f83v | 1 | `okchdy` (voda 2 × postava 34) |
| f78r | f99r | 1 | `dar` (voda 44 × rostlina 35) |
| f78r | f99v | 1 | `dar` (voda 44 × rostlina 5) |
| f78r | fRos | 1 | `okchdy` (voda 2 × růžice 90), `okchdy` (voda 2 × růžice 125) |
| f80r | f99v | 1 | `olky` (postava 7 × rostlina 30) |
| f80r | fRos | 1 | `okary` (postava 5 × růžice 25) |
| f82r | f89v1 | 1 | `olaiin` (postava 44 × rostlina 23) |
| f82r | f99r | 1 | `okor` (postava 34 × rostlina 8) |
| f82v | f101v | 1 | `okol` (postava 44 × rostlina 10) |
| f82v | f102v2 | 1 | `okol` (postava 44 × rostlina 7) |
| f82v | f88r | 1 | `okol` (postava 44 × rostlina 15) |
| f83v | f88v | 1 | `okaiin` (voda 35 × rostlina 14) |
| f83v | f89r1 | 1 | `okaiin` (voda 35 × rostlina 14) |
| f83v | fRos | 1 | `okchdy` (postava 34 × růžice 90), `okchdy` (postava 34 × růžice 125) |
| f84r | f101v | 1 | `otoly` (postava 11 × rostlina 8) |
| f84r | f88r | 1 | `otaly` (voda 47 × rostlina 6) |
| f84r | f99v | 1 | `otaly` (voda 47 × rostlina 6) |
| f88r | f101v | 1 | `otaldy` (nádoba 12 × rostlina 2) |
| f89v2 | f102v2 | 1 | `otory` (nádoba 11 × rostlina 8) |
| fRos | f102v2 | 1 | `okody` (růžice 55 × rostlina 10) |
| fRos | f99r | 1 | `okary` (růžice 25 × rostlina 11) |
| fRos | f99v | 1 | `ary` (růžice 73 × rostlina 5) |

## Galerie

Každý obrázek: všechny výskyty slova, které mají obdélník, popisek v červeném rámečku, pod výřezem miniatura skenu s polohou, lokus, číslo popisku, celý popisek, typ lokusu a oddíl.

### otedy (10×): úplně jiné věci

![otedy: 10 výskytů, úplně jiné věci](../../images/popisky_opakovane/10_otedy.jpg)

### otaly (9×): úplně jiné věci

![otaly: 9 výskytů, úplně jiné věci](../../images/popisky_opakovane/09_otaly.jpg)

### oky (8×): úplně jiné věci

![oky: 8 výskytů, úplně jiné věci](../../images/popisky_opakovane/08_oky.jpg)

### okal (7×): úplně jiné věci

![okal: 7 výskytů, úplně jiné věci](../../images/popisky_opakovane/07_okal.jpg)

### okol (7×): úplně jiné věci

![okol: 7 výskytů, úplně jiné věci](../../images/popisky_opakovane/07_okol.jpg)

### otal (7×): úplně jiné věci

![otal: 7 výskytů, úplně jiné věci](../../images/popisky_opakovane/07_otal.jpg)

### ary (6×): úplně jiné věci

![ary: 6 výskytů, úplně jiné věci](../../images/popisky_opakovane/06_ary.jpg)

### okeey (6×): úplně jiné věci

![okeey: 6 výskytů, úplně jiné věci](../../images/popisky_opakovane/06_okeey.jpg)

### otar (6×): úplně jiné věci

![otar: 6 výskytů, úplně jiné věci](../../images/popisky_opakovane/06_otar.jpg)

### otchdy (6×): úplně jiné věci

![otchdy: 6 výskytů, úplně jiné věci](../../images/popisky_opakovane/06_otchdy.jpg)

### air (5×): úplně jiné věci

![air: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_air.jpg)

### daiin (5×): úplně jiné věci

![daiin: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_daiin.jpg)

### dar (5×): úplně jiné věci

![dar: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_dar.jpg)

### okaiin (5×): úplně jiné věci

![okaiin: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_okaiin.jpg)

### okaly (5×): stejný druh věci

![okaly: 5 výskytů, stejný druh věci](../../images/popisky_opakovane/05_okaly.jpg)

### okar (5×): úplně jiné věci

![okar: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_okar.jpg)

### okary (5×): úplně jiné věci

![okary: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_okary.jpg)

### okeody (5×): úplně jiné věci

![okeody: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_okeody.jpg)

### otol (5×): úplně jiné věci

![otol: 5 výskytů, úplně jiné věci](../../images/popisky_opakovane/05_otol.jpg)

### char (4×): úplně jiné věci

![char: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_char.jpg)

### dal (4×): úplně jiné věci

![dal: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_dal.jpg)

### okain (4×): úplně jiné věci

![okain: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_okain.jpg)

### okchdy (4×): úplně jiné věci

![okchdy: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_okchdy.jpg)

### okedy (4×): úplně jiné věci

![okedy: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_okedy.jpg)

### okody (4×): úplně jiné věci

![okody: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_okody.jpg)

### oteedy (4×): úplně jiné věci

![oteedy: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_oteedy.jpg)

### oteey (4×): úplně jiné věci

![oteey: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_oteey.jpg)

### otoldy (4×): stejný druh věci

![otoldy: 4 výskytů, stejný druh věci](../../images/popisky_opakovane/04_otoldy.jpg)

### otoly (4×): úplně jiné věci

![otoly: 4 výskytů, úplně jiné věci](../../images/popisky_opakovane/04_otoly.jpg)

### arar (3×): úplně jiné věci

![arar: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_arar.jpg)

### chdy (3×): úplně jiné věci

![chdy: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_chdy.jpg)

### dary (3×): úplně jiné věci

![dary: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_dary.jpg)

### okaldy (3×): stejný druh věci

![okaldy: 3 výskytů, stejný druh věci](../../images/popisky_opakovane/03_okaldy.jpg)

### okam (3×): úplně jiné věci

![okam: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_okam.jpg)

### okeoly (3×): úplně jiné věci

![okeoly: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_okeoly.jpg)

### okeos (3×): úplně jiné věci

![okeos: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_okeos.jpg)

### okor (3×): úplně jiné věci

![okor: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_okor.jpg)

### olaiin (3×): úplně jiné věci

![olaiin: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_olaiin.jpg)

### ols (3×): podobné

![ols: 3 výskytů, podobné](../../images/popisky_opakovane/03_ols.jpg)

### otalam (3×): úplně jiné věci

![otalam: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_otalam.jpg)

### otaldy (3×): úplně jiné věci

![otaldy: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_otaldy.jpg)

### otody (3×): úplně jiné věci

![otody: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_otody.jpg)

### otor (3×): úplně jiné věci

![otor: 3 výskytů, úplně jiné věci](../../images/popisky_opakovane/03_otor.jpg)

### oty (3×): stejný druh věci

![oty: 3 výskytů, stejný druh věci](../../images/popisky_opakovane/03_oty.jpg)

### qokal (3×): nejde poznat

![qokal: 3 výskytů, nejde poznat](../../images/popisky_opakovane/03_qokal.jpg)

### ain (2×): úplně jiné věci

![ain: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_ain.jpg)

### araly (2×): úplně jiné věci

![araly: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_araly.jpg)

### arom (2×): úplně jiné věci

![arom: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_arom.jpg)

### cheoldy (2×): stejný druh věci

![cheoldy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_cheoldy.jpg)

### ches (2×): úplně jiné věci

![ches: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_ches.jpg)

### chky (2×): úplně jiné věci

![chky: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_chky.jpg)

### chol (2×): úplně jiné věci

![chol: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_chol.jpg)

### chor (2×): stejný druh věci

![chor: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_chor.jpg)

### dair (2×): stejný druh věci

![dair: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_dair.jpg)

### daldy (2×): stejný druh věci

![daldy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_daldy.jpg)

### dam (2×): nejde poznat

![dam: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_dam.jpg)

### dan (2×): úplně jiné věci

![dan: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_dan.jpg)

### darol (2×): podobné

![darol: 2 výskytů, podobné](../../images/popisky_opakovane/02_darol.jpg)

### dchdy (2×): úplně jiné věci

![dchdy: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_dchdy.jpg)

### dchol (2×): stejný druh věci

![dchol: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_dchol.jpg)

### doly (2×): úplně jiné věci

![doly: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_doly.jpg)

### ocfhhy (2×): stejný druh věci

![ocfhhy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_ocfhhy.jpg)

### odair (2×): úplně jiné věci

![odair: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_odair.jpg)

### odal (2×): úplně jiné věci

![odal: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_odal.jpg)

### oeedy (2×): stejný druh věci

![oeedy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_oeedy.jpg)

### oeeodaiin (2×): stejný druh věci

![oeeodaiin: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_oeeodaiin.jpg)

### okalar (2×): stejný druh věci

![okalar: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_okalar.jpg)

### okaram (2×): stejný druh věci

![okaram: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_okaram.jpg)

### okchy (2×): nejde poznat

![okchy: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_okchy.jpg)

### okealar (2×): stejný druh věci

![okealar: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_okealar.jpg)

### okeeos (2×): úplně jiné věci

![okeeos: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_okeeos.jpg)

### okodar (2×): podobné

![okodar: 2 výskytů, podobné](../../images/popisky_opakovane/02_okodar.jpg)

### okolar (2×): úplně jiné věci

![okolar: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_okolar.jpg)

### okoldy (2×): úplně jiné věci

![okoldy: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_okoldy.jpg)

### okolo (2×): úplně jiné věci

![okolo: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_okolo.jpg)

### okolshy (2×): stejný druh věci

![okolshy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_okolshy.jpg)

### okos (2×): úplně jiné věci

![okos: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_okos.jpg)

### okydy (2×): stejný druh věci

![okydy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_okydy.jpg)

### olkeedal (2×): úplně jiné věci

![olkeedal: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_olkeedal.jpg)

### olky (2×): úplně jiné věci

![olky: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_olky.jpg)

### opaiin (2×): úplně jiné věci

![opaiin: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_opaiin.jpg)

### opal (2×): nejde poznat

![opal: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_opal.jpg)

### opar (2×): nejde poznat

![opar: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_opar.jpg)

### opchdy (2×): nejde poznat

![opchdy: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_opchdy.jpg)

### opy (2×): nejde poznat

![opy: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_opy.jpg)

### orary (2×): úplně jiné věci

![orary: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_orary.jpg)

### oror (2×): nejde poznat

![oror: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_oror.jpg)

### ory (2×): stejný druh věci

![ory: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_ory.jpg)

### osal (2×): nejde poznat

![osal: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_osal.jpg)

### otaiin (2×): stejný druh věci

![otaiin: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_otaiin.jpg)

### otain (2×): podobné

![otain: 2 výskytů, podobné](../../images/popisky_opakovane/02_otain.jpg)

### otair (2×): úplně jiné věci

![otair: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otair.jpg)

### otalaiin (2×): stejný druh věci

![otalaiin: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_otalaiin.jpg)

### otaldar (2×): stejný druh věci

![otaldar: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_otaldar.jpg)

### otaraldy (2×): stejný druh věci

![otaraldy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_otaraldy.jpg)

### otcheody (2×): úplně jiné věci

![otcheody: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otcheody.jpg)

### otear (2×): úplně jiné věci

![otear: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otear.jpg)

### otedal (2×): úplně jiné věci

![otedal: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otedal.jpg)

### oteody (2×): stejný druh věci

![oteody: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_oteody.jpg)

### oteoly (2×): úplně jiné věci

![oteoly: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_oteoly.jpg)

### oteos (2×): úplně jiné věci

![oteos: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_oteos.jpg)

### otochedy (2×): úplně jiné věci

![otochedy: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otochedy.jpg)

### otoky (2×): stejný druh věci

![otoky: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_otoky.jpg)

### otolor (2×): úplně jiné věci

![otolor: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otolor.jpg)

### otory (2×): úplně jiné věci

![otory: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_otory.jpg)

### rary (2×): úplně jiné věci

![rary: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_rary.jpg)

### sary (2×): úplně jiné věci

![sary: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_sary.jpg)

### shar (2×): stejný druh věci

![shar: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_shar.jpg)

### sheey (2×): nejde poznat

![sheey: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_sheey.jpg)

### sheol (2×): úplně jiné věci

![sheol: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_sheol.jpg)

### ykaly (2×): nejde poznat

![ykaly: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_ykaly.jpg)

### ykchdy (2×): úplně jiné věci

![ykchdy: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_ykchdy.jpg)

### ykedy (2×): úplně jiné věci

![ykedy: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_ykedy.jpg)

### ykeedy (2×): stejný druh věci

![ykeedy: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_ykeedy.jpg)

### ykees (2×): nejde poznat

![ykees: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_ykees.jpg)

### ykeody (2×): úplně jiné věci

![ykeody: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_ykeody.jpg)

### ykey (2×): stejný druh věci

![ykey: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_ykey.jpg)

### ypaiin (2×): stejný druh věci

![ypaiin: 2 výskytů, stejný druh věci](../../images/popisky_opakovane/02_ypaiin.jpg)

### ypal (2×): úplně jiné věci

![ypal: 2 výskytů, úplně jiné věci](../../images/popisky_opakovane/02_ypal.jpg)

### ytal (2×): nejde poznat

![ytal: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_ytal.jpg)

### ytedar (2×): nejde poznat

![ytedar: 2 výskytů, nejde poznat](../../images/popisky_opakovane/02_ytedar.jpg)

## Čím si nejsem jistá

- **Kam popisek patří.** V zodiaku stojí popisek mezi dvěma postavami a nejde říct, ke které patří; pro verdikt to nevadí (obě jsou postavy), pro „v kádi, nebo nahá“ ano. V lázních stojí popisky u okraje kádě se skupinou žen (`otedy`, `oteey`, `otal` na f75v; `otain` na f81v) a můžou patřit kádi, vodě i ženám: přepis je vede jako „u trubky, kádě nebo vody“, držela jsem se toho. Kdyby patřily ženám, dvojice „postava × voda“ u `otal`, `okeey`, `oteey` a `otain` by zmizely; „úplně jiné“ by z těch čtyř zůstalo jen u `otal` a `okeey`, která mají ještě kořen a pás diagramu.
- **Postava, nebo hvězda.** Každá postava zodiaku drží hvězdu. Jestli popisek jmenuje hvězdu, pak slova společná poli hvězd a zodiaku (`oky`, `otcheody`) nestojí u jiných věcí. Počítám je jako jiné.
- **Růžice.** U 34 výskytů na fRos většinou nejde určit, k čemu popisek patří (pás, výseč, věž, výpust). Verdikt „úplně jiné“ u slov, která mají jeden výskyt na růžicích a druhý jinde, stojí na tom, že na růžicích žádné postavy, hvězdy ani kořeny nejsou. Čtyři slova jen z růžic (`opar`, `opy`, `opchdy`, `ytedar`) mají „nejde poznat“.
- **Neviděných 18 výskytů.** Bez obdélníku a neviděné: 12 na fRos, 2 na f72v3, 2 na f116v, po jednom na f65r a f101v. Osm výskytů na f66r jsem viděla jen na celé stránce (sloupec slov u okraje textu, žádná kresba). Neviděné se dotýkají 18 slov; u osmi z nich je verdikt „nejde poznat“ jen kvůli tomu. U `otoldy` by čtvrtý výskyt (fRos.45) verdikt nejspíš změnil na „úplně jiné“.
- **Pás diagramu není věc.** 32 výskytů je text v pásu nebo na obvodu kruhu (f67r2, f67v1, f69r, f57v). Přepis je vede jako popisky, ale čtou se spíš jako krátké texty u výsečí. Dvojice „postava × pás diagramu“ (35) jsou tedy slabší doklad než „postava × kořen“ (79).
- **Bledé stránky.** Na f72r3, f72v2 a f72v3 je kresba tak bledá, že postavu poznám, ale ne její držení ani jestli je v kádi.
- **Posuzování nebylo slepé** a dělala ho jedna čtenářka jednou. Druh věci jsem ale brala hrubě (postava, kořen, hvězda), tam se splést dá těžko; jemné soudy (kořeny „si nejsou podobné“) jsou měkčí.
- **Náhoda.** Kontrola `--chance` nemá zasazený signál a její nula nedrží stránku ani oddíl. Říká jen, že přebytek slov u jednoho druhu je malý (36 proti 21,4 ± 3,9); neříká, že je to obsah.
- **Co to rozhoduje mezi „obecná slova“ a „klíč podle stránky“.** Očima skoro nic: obě čtení předpovídají stejné slovo u různých věcí na různých stránkách. Proti klíči stránky mluví jen dvě místa ve farmacii, kde stejné slovo na téže stránce stojí u dvou různých kořenů. Rozhodnout to musí dvojice „stejná věc, různé stránky“, a ty tu nejsou.
