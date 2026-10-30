# Slova jako indexy do stromového slovníku

Hypotéza od kralyka (2. 10. 2026) a co na ni říkají měření. Skript: `scripts/archive/analysis/tree_index.py`.

## Hypotéza

Slovo není slovo, ale adresa ve slovníku. Slovník je strom: nejdřív se vybere předpona, pak jádro, pak koncovka, a cesta stromem dává jak tvar slova, tak jeho index.

![strom: předpona, jádro, koncovka, slovo, index](../../images/strom_slovnik.png)

`qokal` je tedy cesta `qo` → `k` → `al`, index 0.0.3. K tomu dva doplňky:

1. Strom je do jisté míry **redundantní**: k jednomu heslu slovníku vede víc cest.
2. Platí pravidlo typu **„cestu, kterou jsi na řádku už použil, nesmíš použít znovu, vezmi další volnou“**. To by vyrobilo jevy, které se v textu mění podél řádku. Zbytek řádkových zvláštností (značky na začátku a konci řádku, zdobené první řádky odstavců) jsou písařské kudrlinky.

Co by to vysvětlovalo: na úrovni slov se text chová jako slova, protože to nakonec slova jsou; na úrovni znaků se chová jako zápis po slabikách (podobnost s čínštinou v pinyinu), protože každý znak je krok ve stromu.

## Co z ní plyne a dá se změřit

Čtyři předpovědi. U každé je vedle rukopisu kontrola: text rukopisu, ve kterém jsem předpony rozdala znovu přesně podle kralykova pravidla (první výskyt hesla na řádku dostane `qo-`, druhý `o-`, třetí nic). Tak je vidět, co by míra ukázala, kdyby pravidlo platilo. Měřeno zvlášť pro [tři hlavní písaře](../../PISARI.md) (asi 10 až 12 tisíc slov každý).

### 1. Stejný tvar by se na řádku neměl opakovat

Když už použitou cestu nesmím použít znovu, stejné slovo se na jednom řádku objeví nejvýš jednou, nebo aspoň míň často, než dá náhoda.

| stejný tvar podruhé na řádku, na 1000 slov | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| rukopis | 35,9 | 46,2 | 30,5 |
| slova zamíchaná uvnitř stránky (náhoda) | 29,2 ± 1,3 | 36,5 ± 1,6 | 22,8 ± 1,2 |
| kontrola: cesty rozdané podle pravidla | 31,1 | 31,9 | 18,8 |

Rukopis má opakování **víc** než náhoda, u všech tří písařů, o pět až šest směrodatných odchylek. Pravidlo by dalo míň. Řádky jako `qokal qokal cheety qokaiin qokar qokain chedy qokam` (f80r.13) jsou v textu běžné.

### 2. Totéž heslo dvakrát na řádku by mělo jít dvěma různými cestami

Heslo beru jako jádro + koncovku (podle obrázku jsou předpona a volba `k`/`t` ta redundantní část). Když stejné heslo stojí na řádku dvakrát, mají obě slova stejnou předponu?

| totéž heslo dvakrát | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| na jednom řádku: stejná předpona | 66 % (112 dvojic) | 62 % (430) | 51 % (470) |
| na různých řádcích stránky: stejná předpona | 55 % | 62 % | 52 % |
| kontrola podle pravidla, na jednom řádku | 0 % | 3 % | 4 % |
| na jednom řádku: stejný vysoký znak (`k` nebo `t`) | 68 % | 63 % | 64 % |
| na různých řádcích: stejný vysoký znak | 68 % | 63 % | 60 % |

Na řádku se cesty **nevyhýbají**. Stejná předpona i stejný vysoký znak vycházejí na jednom řádku stejně často jako na různých řádcích; u ruky 1 dokonce častěji. Pravidlo by dalo skoro nulu.

### 3. Volba cesty by měla záviset na tom, co už na řádku bylo

Zkusila jsem hádat předponu slova (`qo-`, `o-`, nic) na polovině stránek podle toho, co jsem se naučila na druhé polovině.

| úspěšnost hádání předpony | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| vždy nejčastější předpona | 59,7 % | 57,6 % | 51,0 % |
| podle posledního znaku předchozího slova | 58,7 % | 69,7 % | 69,0 % |
| podle toho a navíc předpon použitých dřív na řádku | 63,0 % | 69,3 % | 68,9 % |

U rukou 2 a 3 rozhoduje **poslední znak slova těsně před** (po `-y` přijde `qo-`, po `-n` přijde `o-`). Co bylo na řádku dřív, nepřidá nic. U ruky 1, která tuhle vazbu skoro nemá, historie řádku pomůže o tři body, a to směrem k opakování (kdo psal `qo-`, píše ho dál), ne k vyhýbání.

Tohle je asi nejdůležitější bod: předpona není patro slovníku. Je to tvar, který slovo dostane [podle svého souseda](../../VLASTNOSTI.md#sev-mezi-slovy), jako když se v češtině píše „v“ nebo „ve“ podle dalšího slova.

### 4. Index zachová pořadí toho, co indexuje

Když je každé slovo index hesla ve slovníku a hesla jdou za sebou jako řeč, zůstane v řadě indexů to, co je v každém jazyce: [znalost předchozího slova pomáhá uhodnout další](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova). Ve všech 503 srovnávacích textech je ten zisk aspoň 0,02 bitu, typicky 0,25.

| zisk z předchozího slova (bity) | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| celá slova | 0,003 | 0,001 | 0,002 |
| hesla (jádro + koncovka, `k` a `t` sloučené) | 0,003 | 0,000 | 0,003 |

Ani po odstranění redundantních částí cesty na sebe hesla nenavazují.

Poznámka ke kontrole: rozdání předpon „podle pravidla“ je jen jedna z možných podob pravidla a změní 15 až 28 % slov, takže u ruky 1 v první tabulce nevychází pod náhodou. [Recenze](../archiv/EXPERIMENTY_do_2026-10-29.md#pata-recenze-hesla-ve-zkratce-strom-zodiak-nazvy) proto přidala přímější srovnání: stejný tvar ve vzdálenosti dvou slov uvnitř řádku proti přes zlom řádku. Uvnitř řádku je opakování víc, ne míň (ruka 1: 11,3 proti 6,4 na tisíc dvojic, ruka 2: 14,7 proti 8,2, ruka 3: 9,1 proti 1,7). I mírnější podoba pravidla („další volná cesta = jiná koncovka téhož jádra“) nesedí: stejná koncovka u stejného jádra je uvnitř řádku častější než přes zlom.

## Co z hypotézy padá a co zůstává

**Padá pravidlo o řádku.** Tvary se na řádku neopakují míň, ale víc; cesty se nevyhýbají; a volbu předpony řídí sousední slovo, ne historie řádku.

**Padá index do slovníku jazyka psaného v pořadí řeči.** Hesla na sebe nenavazují vůbec. To je stejná potíž, na které padá každý zápis „slovo jazyka → slovo rukopisu“.

**Zůstává stavba.** Že slovo je cesta přes tři přihrádky, je přesný popis toho, jak slova vypadají: 7 začátků, pár desítek jader, 16 koncovek, a tabulka je skoro plná. Podobnost se zápisem po slabikách z toho opravdu plyne. Jen první patro (předpona) a volba `k`/`t` nenesou nic ze slovníku, takže „index“ má ve skutečnosti dvě patra: jádro a koncovku.

**Zůstává možnost, že se indexuje něco, co nemá pořadí řeči.** Když písař zapisuje jen hesla a běžná slova vynechává, návaznost zmizí sama (zkoušeli jsme to se zkratkou místo indexu: `EXPERIMENTY.md`, [„Hesla ve zkratce bez míchání“](../archiv/EXPERIMENTY_do_2026-10-29.md#hesla-ve-zkratce-bez-michani-staci-vynechavat-bezna-slova)). Pozdější recenze ale ukázala, že u zkratky návaznost nemizí, jen ji míra na celých slovech přestane vidět; na samotných jádrech vidět je a rukopis ji tam nemá (0,003 bitu). Index do slovníku nad hesly v pořadí, jak jdou, by na tom dopadl stejně.

**Popisky strom nepodpírají.** Vypadalo to, že [popisky](../../VLASTNOSTI.md#popisky-a-obrazky) u jedné kresby jsou obměny jednoho jádra (`okaly okary okar okan okolo` u pěti postav v jedné kádi), tedy sourozenci v jedné větvi. [Spočítáno přes všechny kresby](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedne-kresby-sourozenci-vic-nez-da-mala-zasoba-t7) to neplatí: popisky jedné skupiny sdílejí jádro stejně často jako náhodně vybrané popisky oddílu (7,0 % proti 7,1 % v lázních). Jen sousedé v prstenci zodiaku mají stejné jádro dvakrát častěji než náhodou (`scripts/archive/analysis/todo_labels.py`).

**A jedna věc do stromu nezapadá.** Na [jednom archu pergamenu](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) jsou oblíbené určité koncovky napříč všemi jádry (na jednom archu všechno na `-edy`, na jiném na `-ol`). Kdyby koncovka byla poslední patro indexu, znamenalo by to, že na daném archu se ze všech větví slovníku berou položky se stejným pořadovým číslem. To dává smysl jen tehdy, když koncovka není položka, ale něco jako druhá souřadnice (tabulka místo stromu, řádek × sloupec) a arch má svůj oblíbený sloupec.

## Kde to je v projektu

- Podobnou myšlenku („kód ze souřadnic“, „kódová kniha s tabulkami po arších“) rozebírá `HYPOTEZY.md`, oddíl „Mnoho tabulek, které se střídají po arších“.
- Proč zápis v pořadí řeči nejde: `VLASTNOSTI.md`, oddíl [„Pořadí slov“](../../VLASTNOSTI.md#poradi-slov), a `docs/pozorovani/poradi_slov.md`.
- Jak se začátek slova řídí sousedem: `docs/pozorovani/hranice_slov.md`.
- Čísla jsou ve `docs/FAKTA.md`, oddíl L.
