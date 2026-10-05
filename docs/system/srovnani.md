# Srovnání: dva zdroje textu, jedna otázka

Čtvrtý box [systému měření](../../SYSTEM.md). Do 5. 10. 2026 uměl systém jediné srovnání: stroj proti rozsahu jazyka B. Teď je srovnání funkce dvou textů: jeden dá rozsah, druhý se do něj má vejít. Kterýkoli zdroj může být na kterékoli straně.

## Co je zdroj

Text, který prošel vrstvami jedné [podoby](korpusy.md) a změřil se [sadou měr](miry.md), a to celý a ve dvou půlkách:

- kus rukopisu (jazyk A nebo B, ruka, souvislý nebo přerušený text),
- text stroje nebo šifry ([stroje](stroje.md)),
- text jazyka, jak je ([jazyky](jazyky.md)),
- text jazyka poškozený stejně jako rukopis: slepený, nebo slepený a znovu rozdělený.

V kódu je to `metrics.source_of(název, text, podoba)`, výsledek `Source` (celek a dvě půlky). Uložený běh stroje půlky nemá; dá se srovnat s rozsahem jiného zdroje, ale sám rozsah dát nemůže.

## Jak se dělá rozsah

Stejně, jako se odjakživa dělal rozsah B: u každé míry od nejnižší po nejvyšší hodnotu z celku a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty. Rozsah tedy říká, jak moc se liší dva kusy téhož textu.

Aby šel text rozpůlit a půlky něco říkaly, musí mít aspoň 10 000 slov. Kratší text funkce jako referenci odmítne chybou.

## Jedna funkce

`metrics.similar(reference, text, podoba)` vrátí seznam měr, které má `text` v rozsahu `reference`, a seznam těch, které má mimo. Počet prvních je „kolik měr sedí“.

Staré srovnání „stroj proti B“ je tatáž funkce s B jako referencí. Kontrola na 822 uložených bězích: u 814 vyjde do míry stejný seznam; osm běhů se liší, nejspíš proto, že tabulka rukopisu je uložená na čtyři platné číslice a hodnota stroje leží na hraně rozsahu; po jednom jsem je neprošla. Stránky s výsledky strojů se dál počítají z tabulky jako dřív.

## Proč oběma směry

Srovnání není souměrné. Pestrý text má široké rozsahy a jednotvárný se do nich vejde snáz než naopak. Proto se uvádí obojí: `text` v rozsahu `reference` i `reference` v rozsahu `textu`. Příklad (jak je psán): návod pro písaře má v rozsahu B 26 měr z 36, B v rozsahu návodu 20.

## Tři reference škály

Počet měr se nedá číst bez toho, kolik jich má text, o kterém odpověď známe:

| co proti čemu | jak je psán | očištěný | opatrně | volně | na samostatná slova |
|---|---|---|---|---|---|
| každá druhá stránka B proti rozsahu B z tabulky | 36 | 36 | 36 | 36 | 34 |
| liché stránky B proti rozsahu ze sudých a naopak | 35 a 35 | 34 a 32 | 34 a 33 | 30 a 34 | 33 a 34 |
| půlka B proti rozsahu z druhé půlky (jiná ruka a oddíl) | 23 a 26 | 25 a 28 | 26 a 21 | 25 a 21 | 21 a 23 |
| jazyk A proti rozsahu B | 24 | 23 | 18 | 17 | 20 |

Stroj nebo jazyk s 25 měrami je tedy tak blízko jako jiná část rukopisu, ne jako vzorek téhož textu.

## Pravítko mezi jazyky

K číslu „jazyk A proti B má 17 až 24 měr“ chybělo, kolik mají dva skutečné texty. Šest dvojic textů z `data/period` (prvních 20 000 slov, jak jsou), oběma směry:

| dvojice | měr z 36 v rozsahu druhého |
|---|---|
| dva texty téhož jazyka: latina, dvě díla | 25 a 23 |
| dva texty téhož jazyka: italština, dvě díla | 18 a 20 |
| příbuzné jazyky: italština a kastilština | 13 a 14 |
| příbuzné jazyky: raná nová a střední horní němčina | 21 a 20 |
| nepříbuzné jazyky: latina a hebrejština | 11 a 10 |
| nepříbuzné jazyky: stará čeština a arabština | 12 a 8 |
| **rukopis: A v rozsahu B, B v rozsahu A (jak je psán)** | **24 a 25** |

Jazyky A a B rukopisu jsou si tedy tak blízko jako dvě díla v téže řeči, na horním konci toho pásma, a dál než nepříbuzné jazyky od sebe nejsou ani zdaleka. Meze: šest dvojic je málo, 11 z 36 měr je šitých na znaky rukopisu a na latince říká málo, a „stejná řeč“ tu znamená jen „stejně podobné jako dvě díla v jedné řeči“; totéž by dal jeden postup psaný dvěma lidmi o dvou věcech.

## Kde jsou výsledky

- [Tabulky rukopisu](tabulky.md): každá míra na každém kusu rukopisu, s rozsahy.
- [Stroje proti tabulkám](vysledky_stroju.md).
- [Jazyky proti tabulkám](vysledky_jazyku.md).
- Tabulka obou směrů (kusy rukopisu, stroje, tucet jazyků) a rozbor: [krajní korpusy](../pozorovani/krajni_korpusy.md). Vyrábí ji `scripts/metrics.py compare`, výpis `data/metrics/compare_run.txt`.
