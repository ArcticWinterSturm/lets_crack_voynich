# 2026-12-04 stem_edit_capacity

```toml
jmeno = "stem_edit_capacity"
datum = 2026-12-04
co = "Kapacita úpravy u hypotézy „nosný kmen a úprava“: kolik bitů volby zbude v úpravě slova (předpona, běhy `e`, konec) u slov se stejným kmenem, když se odečte, co úpravu určuje z okolí, a je to víc nebo míň než u koncovky slova v přirozeném jazyce měřené stejným kódem?"
otazka = "Kolik bitů na slovo zbude o úpravě na odložených stránkách po kmeni, poloze v řádku, prvním řádku odstavce a dřívějších řádcích stránky (okolí), a kolik potom ještě po švu a úpravě předchozího slova (předchozí šifrový text)?"
mira = "Slovo = (kmen N4, předpona, běhy `e`, konec) podle `stem_common` (první čtení slova). Bity na slovo, které o složce zbudou: křížová ztráta multinomického logistického modelu (L2, jedno vlákno) na ODLOŽENÝCH STRÁNKÁCH, stránky rozdané střídavě do pěti dílů; ne dosazovací entropie. Šest skupin podmínek v pevném pořadí (kmen → poloha → první řádek → stránka | šev → předchozí úprava) a každá zvlášť nad kmenem; celá úprava řetězovým pravidlem (předpona, `e` při dané předponě, konec při obou). Hodnota = podíl zbytku po okolí k zbytku po kmeni samém (horní mez)."
nula = "Žádná losovaná; reference je přirozený jazyk týmž kódem: latina (kmen = slovo bez nejdelší přípony ze seznamu, úprava = přípona) položená na řádky ruky 2 jazyka B, rozptyl přes díly a texty. Vedle italština a neutrální řez (poslední dvě písmena)."
kontrola = "`box.control`, registrace před měřením rukopisu (rule sha256 53d33b9b…, každá část běhu tiskne tutéž). Zasazené texty na slovech a tvaru ruky 2 (stejné kmeny, stejné počty, mění se jen úprava): PROŠLA. Úprava daná polohou vrátí 0,06 horní meze (pravda 0); zpráva 2,70 bitu na slovo vrátí 2,80 (+0,03 horní meze); půl okolí, půl zpráva 1,93 vrátí 2,24 (+0,12); úprava daná předchozím šifrovým textem nechá po okolí 0,85 horní meze a po všem 0,09 (pravda 0)."
skript = "workbench/b0/2026-12-04_uprava/edit_common.py (slovo, podmínky, odhad, zasazené texty, řez jazyka), edit_capacity.py (registrace, části běhu, tabulky, brána, žvatlání), edit_show.py (ukázka na slovech), test_edit_common.py; kmen a úprava importem z workbench/b0/2026-12-04_kmen/stem_common.py"
commit = "viz git log"
verdikt = "Úprava není pravopis okolí: po okolí jí zbývá 96,6 % (ruka 2) a 96,5 % (ruka 3) bitů, po předchozím šifrovém textu 94,8 % a 94,2 %. Brána proti jazyku vyšla po rukou různě (ruka 2 „víc pravopis než jazyk“, z −3,45; ruka 3 „jako jazyk“, z −1,96), tedy podle registrace nerozhodnuto; latina i italština mají podíl přesně 1,000, takže brána měří jen to, že okolí v rukopise bere 3,5 %. Kontrola prošla."
vysledek = "B ruka 2: horní mez 1,911 bitu na slovo, po okolí 1,846, po předchozím šifrovém textu 1,812; ruka 3: 2,001 / 1,931 / 1,886; B obě ruce 1,943 / 1,848 / 1,787; A ruka 1 1,363 / 1,309 / 1,290. To je 0,41 až 0,43 písmene 23znakové abecedy na slovo (A 0,29). Slova s kmenem položky kola (B obě ruce, 5 937 slov) 2,321 / 2,218 / 2,102, ostatní 1,801 / 1,710 / 1,669. Po složkách (B obě ruce, kmen → okolí → vše): předpona 0,706 → 0,639 → 0,591, běhy `e` 0,707 → 0,687 → 0,687, konec 0,542 → 0,528 → 0,522; tři složky po kmeni sdílejí nejvýš 0,02 bitu. Žvatlání: 611 dvojic v B (ruce 2 a 3), druhé slovo nese 3,13 bitu po kmeni a 2,89 po všem."
fakta = ["I412"]
soubory = ["plants_first_run.txt", "plants_run.txt", "language_latin_suffix_run.txt", "language_latin_cut_run.txt", "language_italian_suffix_failed_run.txt", "language_italian_suffix_run.txt", "language_italian_cut_run.txt", "manuscript_run.txt", "beside_run.txt", "show_run.txt", "rows_plants.json", "rows_language_latin_suffix.json", "rows_language_latin_cut.json", "rows_language_italian_suffix.json", "rows_language_italian_cut.json", "rows_manuscript.json", "rows_beside.json"]
data_v_gitu = true
vyplneno = "stavitelka (worktree uprava_1204), 4. 12. 2026"
```

**Hypotéza „nosný kmen a úprava“.** Kolo dá základ slova (kmen), zpráva sedí v tom, jak je kmen upravený: předpona nic / `o` / `qo` / `y`, délka běhů `e`, konec. I411 ukázal, že kmeny po prstenci nejdou; úpravu nesoudil. Tahle zkouška měří kapacitu úpravy: kdyby ji určovalo okolí, je to pravopis a zpráva v ní nesedí.

**Výsledek.** Okolí úpravu neurčuje. Po kmeni zbývá o úpravě 1,9 až 2,0 bitu na slovo (B) a poloha v řádku, první řádek odstavce a dřívější řádky stránky z toho vezmou 3,5 %; šev a úprava předchozího slova další 2 %. Zbytek, 1,8 až 1,9 bitu na slovo, je 0,4 písmene 23znakové abecedy: jedno písmeno na dvě a půl slova. Na okolí reaguje jen předpona; délku běhu `e` a konec nezlepší nad kmen nic z měřeného. Tři složky jsou po kmeni skoro nezávislé (sdílejí nejvýš 0,02 bitu): tři kanály, ne jeden.

> !! „Volné vůči okolí“ není totéž co „nese zprávu“. Náhodná volba písaře dá stejné číslo (mez I382). Zkouška říká jen to, že úprava jako místo vstupu vyloučená není, a kolik by se do ní vešlo.

## Co je slovo a co podmínka (zapsáno před měřením)

- **Slovo** = (kmen N4, předpona, `e`, konec) z `stem_common.stem` a `stem_common.adjustment`, na prvním čtení slova z `box.sources`. Předpona: `-`, `o`, `qo`, `y` (to, co uřízne N1). `e`: délky všech běhů `e` za předponou po řadě (`-`, `1`, `2`, `1,2` …). Konec: konec, který N4 slučuje, bez svých `e` (`-`, `y`, `dy`, `aiin`, `ain`). `e` před koncovým `y` se počítá do `e`, takže se složky nepřekrývají. `qokeedy` = kmen `k y`, `qo` / `2` / `dy`.
- **Okolí** (na něm stojí verdikt): kmen (a jeho tvar: první a poslední jednotka, má `e`, délka), poloha v řádku (první / poslední / uvnitř / jediné slovo, třetina řádku), první řádek odstavce, stránka.
- **Stránka je adaptivní:** model vidí jen DŘÍVĚJŠÍ ŘÁDKY téže stránky. Pro každou složku podíl každé z šesti nejčastějších hodnot mezi (a) všemi slovy dřívějších řádků stránky, (b) dřívějších řádků odstavce, (c) slovy dřívějších řádků stránky se stejnou první jednotkou kmene, (d) se stejným kmenem; a značka, když žádné není. Jak s těmi podíly naložit, se model učí na jiných stránkách; na odložené stránce vidí jen její vlastní dřívější řádky. Nic z řádku slova samého.
- **Předchozí šifrový text** (u šifry se stavem z napsaného znaku je to stav, ne okolí; do verdiktu nejde, stojí vedle): šev (poslední jednotka slova před, první jednotka slova za v řádku) a úprava předchozího slova řádku (se značkou, když má stejný kmen) a nejbližšího dřívějšího slova řádku se stejnou první jednotkou kmene.
- **Odhad.** Hodnota podmínky, kterou text má méně než pětkrát, se zahazuje. Síla L2 se vybírá ze čtyř na jednom dílu. Podmínka nemůže odhad zhoršit: pro každou sadu se bere model, který na ověřovacím dílu předpovídá nejlíp, z té sady a sad před ní v pořadí; skupina bez informace tak nechá bity, kde byly.
- **Sady kmenů:** slova s kmenem položky prstenců 1, 3, 4 (67 kmenů včetně jednoznakových značek) a všechna slova. Model se učí na všech slovech, zbytek se čte na podmnožině.

## Verdikt předem

Pro jednotky B ruka 2 a B ruka 3: z = (podíl jednotky − průměrný podíl latinských textů) / √(sd jednotky přes pět dílů² + sd přes všechny díly všech latinských textů²). „Víc pravopis než jazyk“ při z ≤ −2, „nese víc než koncovka“ při z ≥ 2, jinak „jako jazyk“; slovo jen s prošlou kontrolou. Očekávání zapsané v registraci: rukopis trochu pod latinou (podíl 0,85 až 0,95 proti 0,95 až 1,0), předpona skoro volná, konec nejméně volný. Vyšlo: rukopis 0,965, latina 1,000; nejméně volná je předpona, konec a `e` jsou volné úplně.

## Kontrola (`plants_run.txt`)

Zasazené texty mají slova a tvar ruky 2 (10 843 slov): každé slovo si nechá kmen a dostane jednu z úprav, které jeho kmen bere (mřížka 4 předpony × běh 1 nebo 2 `e` × 6 konců na `y` nebo 2 na `aiin`, jen kde se kmen i složky vrátí). Zasazená entropie se počítá přesně z možností každého slova. Dva texty od každého.

| zasazeno | zasazeno, bity na slovo | vráceno po kmeni | po okolí | po všem | chyba po okolí (v horní mezi) |
|---|---|---|---|---|---|
| úprava daná polohou a prvním řádkem | 0 | 1,64 a 1,66 | 0,10 a 0,09 | 0,11 a 0,09 | +0,06 |
| úprava daná koncem slova před a polohou | 0 (po všem) | 1,72 a 1,66 | 1,45 a 1,41 | 0,15 a 0,17 | po všem +0,08 a +0,10 |
| zpráva (rovnoměrně z možností) | 2,703 | 2,80 a 2,79 | 2,80 a 2,79 | 2,80 a 2,79 | +0,04 a +0,03 |
| půl poloha, půl zpráva | 1,926 | 2,51 | 2,23 a 2,24 | 2,23 a 2,24 | +0,12 |
| přání stránky, drženo v 0,7 (jen ukázáno) | 1,340 při známém přání | 2,98 a 2,92 | 1,97 a 1,93 | 1,98 a 1,93 | +0,21 a +0,20 |

- Práh kontroly 0,15 horní meze: prošlo (nejhůř +0,123).
- **Odhad čte výš** o 0,03 až 0,12 horní meze. Čísla z rukopisu jsou horní odhad zbytku.
- Kaskáda oddělí oba druhy podmínek: úprava daná předchozím šifrovým textem po okolí zůstane (0,85) a zmizí až po švu.
- Nastavení stránky model z dřívějších řádků uhodne jen zčásti: z 2,95 bitu sejde na 1,95, pravda při známém přání je 1,34. Vliv stránky v rukopise může být o tolik podceněný.
- První registrace (9b87047d…, `plants_first_run.txt`) změřila jen zasazené texty; nástroj se pak dvakrát změnil (zahazování vzácných hodnot, podmínka nesmí zhoršit) a kontrola se měřila znovu. Rukopis byl změřen jednou, registrací 53d33b9b….

## Rukopis (`manuscript_run.txt`, `beside_run.txt`)

**Celá úprava, bity na slovo** (v závorce podíl horní meze; sd přes díly):

| jednotka | slov | bez podmínek | po kmeni (horní mez) | po okolí | po předchozím šifrovém textu | písmen z 23 na slovo |
|---|---|---|---|---|---|---|
| B ruka 2 | 10 843 | 4,81 | 1,911 | 1,846 (0,966; sd 0,010) | 1,812 (0,948) | 0,41 / 0,40 |
| B ruka 3 | 10 967 | 5,04 | 2,001 | 1,931 (0,965; sd 0,018) | 1,886 (0,942) | 0,43 / 0,42 |
| B ruce 2 a 3 | 21 810 | 4,94 | 1,943 | 1,848 (0,951; sd 0,007) | 1,787 (0,920) | 0,41 / 0,40 |
| A ruka 1 | 10 573 | 3,89 | 1,363 | 1,309 (0,961; sd 0,007) | 1,290 (0,947) | 0,29 / 0,29 |

„Bez podmínek“ je součet tří složek (řetěz se tam neměřil).

**Kmeny z kola proti ostatním** (celá úprava: po kmeni / po okolí / po všem):

| jednotka | slova s kmenem položky | ostatní slova | kmen aspoň 10× v jednotce |
|---|---|---|---|
| B ruka 2 | 3 111 slov: 2,310 / 2,211 / 2,142 | 7 732: 1,750 / 1,699 / 1,680 | 8 299: 1,973 / 1,904 / 1,862 |
| B ruka 3 | 2 826: 2,299 / 2,266 / 2,175 | 8 141: 1,898 / 1,815 / 1,785 | 7 714: 2,083 / 2,025 / 1,955 |
| B ruce 2 a 3 | 5 937: 2,321 / 2,218 / 2,102 | 15 873: 1,801 / 1,710 / 1,669 | |
| A ruka 1 | 1 990: 1,290 / 1,250 / 1,218 | 8 583: 1,379 / 1,322 / 1,307 | |

Slova s kmenem položky kola mají v B o půl bitu víc volby v úpravě než ostatní (v A ne) a okolí z ní bere stejný díl (0,96 proti 0,95 až 0,97). Jinak se nechovají.

**Kaskáda po složkách, v pevném pořadí** (bity na slovo, které zbudou):

| podmínky | B ruka 2: předpona / `e` / konec | B ruka 3 | B ruce 2 a 3 | A ruka 1 |
|---|---|---|---|---|
| nic | 1,329 / 1,476 / 2,006 | 1,363 / 1,628 / 2,044 | 1,350 / 1,558 / 2,030 | 1,081 / 1,139 / 1,667 |
| kmen | 0,683 / 0,691 / 0,554 | 0,731 / 0,731 / 0,535 | 0,706 / 0,707 / 0,542 | 0,646 / 0,502 / 0,208 |
| + poloha | 0,658 / 0,693 / 0,554 | 0,688 / 0,728 / 0,535 | 0,668 / 0,705 / 0,542 | 0,623 / 0,502 / 0,208 |
| + první řádek | 0,655 / 0,693 / 0,554 | 0,684 / 0,728 / 0,535 | 0,663 / 0,705 / 0,542 | 0,610 / 0,502 / 0,208 |
| + stránka (konec okolí) | 0,623 / 0,693 / 0,554 | 0,678 / 0,722 / 0,535 | 0,639 / 0,687 / 0,528 | 0,610 / 0,487 / 0,208 |
| + šev | 0,595 / 0,693 / 0,554 | 0,630 / 0,722 / 0,535 | 0,597 / 0,687 / 0,528 | 0,592 / 0,487 / 0,208 |
| + předchozí úprava | 0,589 / 0,693 / 0,554 | 0,630 / 0,722 / 0,535 | 0,591 / 0,687 / 0,522 | 0,592 / 0,487 / 0,208 |

**Každá podmínka sama nad kmenem** (kolik bitů vezme ze součtu tří složek):

| podmínka | B ruka 2 | B ruka 3 | B ruce 2 a 3 | A ruka 1 |
|---|---|---|---|---|
| poloha | 0,022 | 0,047 | 0,040 | 0,023 |
| první řádek | 0,029 | 0,049 | 0,046 | 0,040 |
| stránka | 0,048 | 0,034 | 0,070 | 0,021 |
| šev | 0,070 | 0,095 | 0,094 | 0,039 |
| předchozí úprava | 0,060 | 0,074 | 0,083 | 0,026 |

- **Předpona** je jediná složka, na kterou okolí sahá: z 0,71 bitu (B obě ruce) vezme okolí 0,07 a šev s předchozí úpravou dalších 0,05. Souhlasí s I388 (před vysokým znakem zbude 0,988 z 1,128 bitu).
- **Běhy `e`** a **konec**: po kmeni je nezlepší skoro nic (B obě ruce `e` 0,707 → 0,687 po stránce, konec 0,542 → 0,522). U ruky 2 model s polohou, švem ani předchozí úpravou nepředpovídá `e` líp než kmen sám. Souhlasí s I382 (okolí ubere délce běhu 4 až 16 %); vliv stránky na `e` z I219 je tu vidět jen u obou rukou dohromady (0,018 bitu) a zasazený text říká, že ho adaptivní stránka podceňuje.
- **Tři kanály, ne jeden.** Co složky po podmínění sdílejí (součet tří zvlášť minus řetěz): po kmeni 0,016 (ruka 2), −0,003 (ruka 3), 0,012 (obě), −0,005 (A); po okolí 0,024 / 0,005 / 0,006 / −0,003. Po dvojicích (B obě ruce, po okolí): předpona s `e` 0,000, konec s předponou a `e` 0,005. Vazby z A14 a G10 (zadní kus s počtem `e` 0,49 bitu) tedy nese kmen; uvnitř téhož kmene jsou složky nezávislé.

## Srovnání s přirozeným jazykem (`language_*_run.txt`)

Text položený na řádky, odstavce a stránky ruky 2 (prvních 10 843 slov textu); úprava = koncovka.

| jazyk, řez | textů | koncovka bez podmínek | po kmeni | po okolí | po všem | podíl |
|---|---|---|---|---|---|---|
| latina, přípona ze seznamu (reference) | 4 | 4,18 až 4,67 | 1,96 až 2,99 (medián 2,54) | totéž | totéž | 1,000 |
| latina, poslední dvě písmena | 4 | 5,47 až 5,67 | 2,07 až 2,96 (medián 2,73) | totéž | totéž | 1,000 |
| italština, přípona ze seznamu | 2 | 2,77 a 2,82 | 1,18 a 1,20 | totéž | totéž | 1,000 |
| italština, poslední dvě písmena | 2 | 4,81 a 4,88 | 1,69 a 1,80 | totéž | totéž | 1,000 |
| zasazená zpráva v úpravě (šifra, kde zpráva v úpravě sedí) | 2 | | 2,80 | 2,80 | 2,80 | 1,000 |
| zasazená úprava z okolí | 2 | | 1,65 | 0,10 | 0,10 | 0,060 |
| **rukopis, B ruka 2 / ruka 3** | | 4,81 / 5,04 | 1,911 / 2,001 | 1,846 / 1,931 | 1,812 / 1,886 | 0,966 / 0,965 |

- V jazyce na cizích řádcích nezlepší koncovku nad kmen nic, ani koncovka předchozího slova: zvlášť nad kmenem vezme předchozí úprava nejvýš 0,04 bitu a dřívější řádky stránky nejvýš 0,02 (italština, `latin_platearius_practica`, `latin_legenda_aurea`; u ostatních textů nic) a v pořadí kaskády se to ztratí v šumu odhadu. Latinská shoda je na 10 843 slovech a 44 třídách koncovky pod rozlišením odhadu.
- Rukopis leží u „zprávy“ a u jazyka, daleko od „pravopisu okolí“: 0,965 proti 1,000, 1,000 a 0,060. Bity po kmeni má úprava stejné jako latinská koncovka (1,9 až 2,0 proti 2,0 až 3,0).
- **Brána:** ruka 2 z −3,45 („víc pravopis než jazyk“), ruka 3 z −1,96 („jako jazyk“); vedle B obě ruce −7,15 a A −5,44. Proti latině s řezem i proti italštině stejně. Reference má nulový rozptyl a podíl 1,000, takže z je jen (0,965 − 1) / sd dílů: brána rozhoduje, jestli okolí v rukopise bere něco mimo rozptyl dílů. Bere, 3,5 %; u ruky 3 je to na hraně.

## Žvatlání (`manuscript_run.txt`, `beside_run.txt`, `show_run.txt`)

Dvě po sobě jdoucí slova řádku se stejným kmenem N4.

| | B ruka 2 | B ruka 3 | B ruce 2 a 3 | A ruka 1 |
|---|---|---|---|---|
| dvojic | 324 | 287 | 611 | 166 |
| totéž slovo | 99 (0,306) | 81 (0,282) | 180 (0,295) | 92 (0,554) |
| liší se jen předpona | 66 (0,204) | 59 (0,206) | 125 (0,205) | 32 (0,193) |
| jen běhy `e` | 39 (0,120) | 29 (0,101) | 68 (0,111) | 14 (0,084) |
| jen konec | 28 (0,086) | 30 (0,105) | 58 (0,095) | 16 (0,096) |
| víc složek | 92 (0,284) | 88 (0,307) | 180 (0,295) | 12 (0,072) |
| druhé slovo, celá úprava: po kmeni / po všem | 3,048 / 2,870 | 3,094 / 3,070 | 3,131 / 2,894 | 1,648 / 1,573 |
| předpona: kmen / kmen a úprava prvního slova | 1,209 / 1,110 | 1,085 / 1,041 | 1,157 / 1,075 | 0,813 / 0,772 |
| `e`: kmen / kmen a úprava prvního slova | 1,109 / 1,109 | 1,118 / 1,118 | 1,168 / 1,088 | 0,519 / 0,531 |
| konec: kmen / kmen a úprava prvního slova | 0,860 / 0,895 | 0,895 / 0,895 | 0,880 / 0,857 | 0,269 / 0,269 |

- Druhé slovo žvatlání nese v úpravě 3 bity po kmeni, o bit víc než průměrné slovo (žvatlají kmeny s nejvíc úpravami, `k y` a `t y`), a první slovo z toho vezme 0,1 až 0,2 bitu. Rozdíl mezi oběma slovy tedy má, podmíněně prvním slovem, 2,9 bitu (0,64 písmene z 23).
- Celé B (640 dvojic, `show_run.txt`): obě slova mají stejnou celou úpravu v 0,297 dvojic; kdyby druhé bralo úpravu nezávisle z rozdělení svého kmene, bylo by to 0,214. Po složkách: předpona 0,573 proti 0,525, `e` 0,681 proti 0,559, konec 0,692 proti 0,578. Druhé slovo se prvnímu podobá jen o málo víc než náhodné slovo téhož kmene.
- Nejčastější dvojice B (ruce 2 a 3): `qokeedy qokeedy` 18, `qokedy qokeedy` 15, `qokedy qokedy` 14, `qokeey qokeey` 12, `qokeedy qokedy` 11, `chedy chedy` 9, `qokeey qokedy` 9, `qokeedy qokeey` 9. V A je to z poloviny opakování (`chol chol` 23).

## Ukázka na slovech (`show_run.txt`; celé B, všechny ruce, 23 179 slov; popis bez registrace)

**Pět nejčastějších kmenů položek kola v B** (bez jednoznakových značek; úprava = předpona / `e` / konec):

| kmen (položky) | slov | různých úprav | úpravy s počty |
|---|---|---|---|
| `k y` (1:`okeey`, 1:`okey`) | 1 779 | 32 | `qokeedy` qo/2/dy 307, `qokedy` qo/1/dy 275, `qokeey` qo/2/y 262, `okeey` o/2/y 123, `qoky` qo/-/y 112, `okedy` o/1/dy 109, `okeedy` o/2/dy 103, `qokey` qo/1/y 89, `keedy` -/2/dy 62, `oky` o/-/y 49, `kedy` -/1/dy 47, `okey` o/1/y 33, `ykeey` y/2/y 30, `ykeedy` y/2/dy 29, dalších 18 úprav 149 slov |
| `t y` (1:`otey`, 1:`oty`, 1:`yty`, 3:`otey`) | 879 | 28 | `otedy` o/1/dy 140, `oteey` o/2/y 94, `oteedy` o/2/dy 89, `qotedy` qo/1/dy 87, `qoteedy` qo/2/dy 76, `oty` o/-/y 60, `qoty` qo/-/y 57, `tedy` -/1/dy 40, `otey` o/1/y 36, `qoteey` qo/2/y 32, `yteedy` y/2/dy 27, `ytedy` y/1/dy 23, `yteey` y/2/y 21, `qotey` qo/1/y 20, dalších 14 úprav 77 slov |
| `d ain` (3:`daiin`) | 418 | 2 | `daiin` 307, `dain` 111 |
| `k ar` (1:`qokar`) | 326 | 4 | `qokar` 141, `okar` 109, `kar` 50, `ykar` 26 |
| `k al` (1:`okal`) | 294 | 4 | `qokal` 170, `okal` 96, `kal` 22, `ykal` 6 |

Šestý je `p ch y` (`ofchey`, 276 slov v rukou 2 a 3).

**Kmen `otey` na f66r, všech sedm slov** (jeho čtení; stránka byla při předpovědi odložená). U každé složky nejpravděpodobnější hodnota podle modelu, její pravděpodobnost a pravděpodobnost napsané hodnoty; bity = překvapení z celé úpravy.

| řádek, místo | před [slovo] za | napsáno | model z okolí | s předchozím šifrovým textem |
|---|---|---|---|---|
| f66r.50, 2. z 9, první řádek odstavce | `pdaiin` [`oteedy`] `opchedy` | o/2/dy | `o` 0,46, `2` 0,45, `dy` 0,72; trefil vše; 3,22 bitu | `o` 0,65; 2,46 bitu |
| f66r.53, 2. z 10 | `shdy` [`qotedy`] `chdy` | qo/1/dy | `o` 0,67 (napsané `qo` 0,14), `2` 0,61 (napsané `1` 0,34), `dy` 0,68; 4,93 bitu | `qo` 0,18; 4,30 bitu |
| f66r.53, 9. z 10 | `dar` [`qotey`] `kolar` | qo/1/y | `o` 0,77 (`qo` 0,09), `2` 0,56 (`1` 0,38), `dy` 0,64 (`y` 0,36); 7,05 bitu | `o` 0,91 (`qo` 0,02); 8,20 bitu |
| f66r.60, 6. z 9 | `qopchy` [`qoty`] `chedaiir` | qo/-/y | `o` 0,53 (`qo` 0,34), `1` 0,46 (žádné `e` 0,11), `dy` 0,61 (`y` 0,39); 4,96 bitu | 5,08 bitu |
| f66r.72, 2. z 10 | `sshedy` [`oteedy`] `ykeeody` | o/2/dy | `qo` 0,39 (`o` 0,38), `1` 0,45 (`2` 0,35), `dy` 0,58; 3,91 bitu | `qo` 0,51 (`o` 0,26); 4,11 bitu |
| f66r.75, 8. z 11 | `alkey` [`otey`] `ltsholy` | o/1/y | `o` 0,50, `1` 0,46, `dy` 0,62 (`y` 0,38); 3,57 bitu | `o` 0,54; 2,82 bitu |
| f66r.79, 2. z 8 | `sheol` [`oteey`] `ldaiin` | o/2/y | `o` 0,41, `1` 0,43 (`2` 0,42), `dy` 0,59 (`y` 0,41); 3,69 bitu | 3,20 bitu |

Model z okolí trefí celou úpravu u jednoho slova ze sedmi (f66r.50). Průměrné překvapení je 4,5 bitu na slovo: `otey` na f66r je psané méně předvídatelně než průměrné slovo B (1,9).

**Tři dvojice, kde stejný kmen ve stejném okolí má různou úpravu** (stejná stránka, stejná poloha v řádku, stejná jednotka před i za; v B je takových dvojic u kmenů z kola 959; vybrány tři s nejméně čekanou úpravou, jedna na kmen):

1. Kmen `k y`, f114r, uvnitř řádku, před ním `-aiin`, za ním `o`:
   - f114r.37 `odar or aiin otshedy okaiin` [`yky`] `ols ol kaiin chees air qotaiin chedaiiin`: y/-/y (model: `o` 0,62, `2`, `dy`)
   - f114r.41 `oshey daiin sheody qoty cheey taiin qokaiin` [`qokeeedy`] `oqotaiiin o qoeeosain`: qo/3/dy
2. Kmen `t y`, f48v.4, obě slova v témž řádku, před oběma `-y`, za oběma `o`:
   - `dchedy tchddy otsh okeey` [`ty`] `otar alchdy` [`yteedy`] `oteed y kedy m`: -/-/y a y/2/dy
3. Kmen `k al`, f78v, páté slovo z deseti, před ním `-y`, za ním `o`:
   - f78v.11 `qol chedy qol okeey` [`ykal`] `ol chdy qokain chcthy daiin`: `y`
   - f78v.22 `okol shey ol shedy` [`okal`] `okchey okeol ol chedy qol`: `o` (model u obou čeká `qo`, 0,64 a 0,78)

## Meze

- **Volné není nosné.** Zbytek 1,8 bitu na slovo je horní mez toho, co by úprava mohla nést; náhodná volba písaře nebo stav kola, který měřené podmínky nevidí, dá totéž.
- Odhad čte výš o 0,03 až 0,12 horní meze (kontrola); skutečný zbytek je spíš 1,6 až 1,8 bitu než 1,85.
- Kontrola sahá na pravidla, která model umí zapsat: funkce polohy, prvního řádku, konce slova před, každá i spolu s kmenem a jeho tvarem. Pravopis závislý na třech věcech naráz nebo na slově o dvě místa zpět by zůstal ve zbytku.
- Nastavení stránky vidí model jen přes dřívější řádky a zasazené nastavení uhodne zhruba z poloviny. Poloha stránky ve složce se neměřila.
- Jazyk je položený na cizí řádky: poloha, první řádek a stránka v něm z konstrukce nic nenesou, takže reference je „okolí nebere nic“ a brána proti ní je přísná jen jedním směrem. Text s vlastními řádky (verše) by byl lepší reference; `box.sources.corpora` řádky nedává.
- Brána vyšla po rukou různě (hrana −2: ruka 2 −3,45, ruka 3 −1,96); slovo brány je tedy „nerozhodnuto“, čísla po obou rukou jsou stejná (0,966 a 0,965), liší se rozptyl dílů.
- Italština má dva texty místo čtyř: čtvrtý vybraný text je kratší než tvar ruky 2 a běh na něm spadl (`language_italian_suffix_failed_run.txt` má tři hotové texty bez tabulky); druhý běh s `--texts 2` vybral jiné dva.
- Úprava je tu jen to, co N4 slučuje. `f` proti `p`, třída konce (`otey` proti `otedaiin`) a znak vložený dovnitř patří ke kmeni, ne k úpravě. Pravidlo dělení přípon latiny a italštiny je seznam stavitelky.
- Kromě stránek, které přečetl sám (v B f66r a f85r1), je text ZL. f66r (ruka 5) není v jednotkách verdiktu, jen v ukázce; má 7 slov s kmenem `otey`, na číslo to není.
- U žvatlání má odhad málo dvojic (287 až 611); „první slovo nevezme skoro nic“ platí v mezích ±0,1 bitu.
- Latinský běh s řezem trval 22 minut (o dvě víc, než bylo domluveno); ostatní části 2 až 8 minut.

## Kde se to láme a hypotéza

Po kmeni se na okolí ohlíží jen předpona; délka běhu `e` a konec jsou vůči všemu měřenému volné a navzájem nezávislé. A kapacita je malá: 0,4 písmene na slovo.

> ?? Hypotéza stavitelky (neměřená): úprava sama zprávu po slovech nenese, na písmeno by musela dvě a půl slova. Buď nese písmeno kmen a úprava dohromady (slovo má 7,8 až 8,5 bitu, A13), nebo je jednotkou zprávy běh slov téhož kmene: žvatlání je místo, kde kmen stojí a mění se jen úprava, a tam má druhé slovo 2,9 bitu. Zkouška: v bězích dvou a více slov téhož kmene vzít posloupnost úprav jako text (`e` a konec jako dvě nezávislé číslice, předpona zvlášť, protože ji určuje šev) a pustit na ni `box.battery`; a zeptat se, jestli pořadí úprav v běhu má směr (`qokedy qokeedy` 15 proti `qokeedy qokedy` 11 zatím směr nemá).

## Jak to pustit

Z `data/`; `edit_common.py` bere kmen ze `stem_common.py` a ten nuly z `order_common.py`, takže v `PYTHONPATH` musí být tři složky workbenche:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_uprava/test_edit_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part plants > results/2026-12-04_stem_edit_capacity/plants_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language latin --split suffix > results/2026-12-04_stem_edit_capacity/language_latin_suffix_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language latin --split cut > results/2026-12-04_stem_edit_capacity/language_latin_cut_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language italian --split suffix --texts 2 > results/2026-12-04_stem_edit_capacity/language_italian_suffix_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part language --language italian --split cut --texts 2 > results/2026-12-04_stem_edit_capacity/language_italian_cut_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part manuscript > results/2026-12-04_stem_edit_capacity/manuscript_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_capacity.py --part beside > results/2026-12-04_stem_edit_capacity/beside_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_uprava/edit_show.py > results/2026-12-04_stem_edit_capacity/show_run.txt
```

Části jdou v tomto pořadí: každá si řádky dřívějších částí načte z `rows_*.json` a odmítne je, když mají jinou registraci. Na jednom jádru: zasazené texty 6,5 minuty, latina s příponami 8, latina s řezem 22, italština 2 a 6,5, rukopis 2,5, vedle 4, ukázka 2.
