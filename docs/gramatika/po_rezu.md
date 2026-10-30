# Gramatika po řezu: drží „tvarosloví ano, skladba ne“ i na textu s rozdělenými slitými slovy?

> !! **Pátá recenze (5. 10. 2026) opravila tři věci v tomhle dokumentu.** ([recenze](../pozorovani/recenze_2026-10-05_e.md), nálezy 1 až 3; `docs/FAKTA.md` P46, P48, C13.) Verdikt „tvarosloví ano, skladba ne“ stojí. (1) Test mince není doklad, že slitá slova jsou dvě slova bez mezery: rukopis se zamíchanými slovy a zachovaným švem dá skoro totéž (rozptyl 2,2 až 2,6 místo 2,05; jednou cestou 28 až 31 % dvojic místo 25 %). Test říká jen, že slitý tvar není slovo s vlastní četností. (2) „Pořadí tříd nad šev je čtvrtina nejslabšího jazyka“ platí jen mezi častými slovy. Přes všechna slova má rukopis po opatrném řezu 75 tisícin bitu a jazyky slité a rozříznuté 93 až 333; hebrejština a arabština rozříznuté pravidlem mají 41 a 72, míň než rukopis. Stojí: slabší než u šesti jazyků z osmi. (3) Vazbu kusu na slovo, od kterého byl odříznut, vyrábí opatrný řez z části sám: text se znaky zamíchanými uvnitř slov má po něm návaznost slov 0,022 až 0,027 bitu, rukopis 0,031. Rámeček pod tímhle a oddíl Verdikt jsou opravené; ostatní oddíly jsou v původním znění.

> !! **Drží.** Po rozdělení slitých slov se nezměnil žádný z verdiktů [syntézy gramatiky](SYNTEZA.md). Koncovka ani začátek slovo do třídy neřadí, třídy slov jsou dál třídy tvaru a pořadí tříd nad [šev](../../VLASTNOSTI.md#sev-mezi-slovy) je slabší než u šesti z osmi srovnávacích jazyků, i když se jazyky poškodí stejně jako rukopis (mezi častými slovy 93 proti 380 až 703 tisícinám bitu, přes všechna slova 75 proti 93 až 333). Změnily se tři věci. Krátké kusy (`ol`, `l`, `ar`, `or`, `r`, `ain`) jsou po řezu čtvrtina všech slov a tvoří vlastní třídy. Mezi kusem a slovem, od kterého byl odříznut, je vazba, která před řezem vidět nebyla; z části ji ale vyrábí řez sám. A nově je změřeno, že slitý tvar se nechová jako dlouhé slovo jazyka: táž dvojice kus + slovo stojí jednou slitá a jindy zvlášť skoro tak, jak by dal hod mincí. Totéž ale dá i text, ve kterém jsou psaná slova zamíchaná a zůstal jen šev; test tedy říká, že slitý tvar není slovo s vlastní četností, ne že jde o mezery. Gramatika se toho chytit nemůže: kusy o dalším slově říkají polovinu toho, co krátká slova v nejslabším jazyce, a pořadí celých psaných slov se řezem nezměnilo vůbec.

*Měření, 5. 10. 2026. Otázka RemoteFox: pokusy o gramatiku četly slova, jak jsou psána. Od té doby víme, že pětina „slov“ můžou být dvě slova psaná dohromady ([rukopis s rozdělenými slitými slovy](../pozorovani/odlity_korpus.md), `docs/FAKTA.md` A17, A18). Platí verdikty i na textu, kde jsou slitá slova rozdělená?*

## Co se měřilo a na čem

Čtyři podoby téhož textu z `scripts/corpus.py` ([korpusy](../distributed/korpusy/korpusy.md)), vždy vedle sebe:

| podoba | vrstvy | slov odstavců B | různých | rozříznutých psaných slov |
|---|---|---|---|---|
| jak je psán | jen bez nečitelných slov | 23 084 | 3 729 | 0 |
| očištěný | šum, znaky navíc před řádkem | 22 873 | 3 434 | 0 |
| **opatrně rozdělený** (hlavní) | očištěný + opatrný řez | 27 485 | 2 146 | 4 478 |
| volně rozdělený (horní mez) | očištěný + volný řez | 28 621 | 1 663 | 5 748 |

Počty jsou se sloučenými volnými tvary. Řez „do konce“ jsem nepoužila, [nerozliší rukopis od zamíchaných znaků](../pozorovani/recenze_2026-10-06_b.md).

Každý psaný řádek před řezem a po něm:

| místo | jak je psán | opatrně rozdělený | volně rozdělený |
|---|---|---|---|
| f34v.6 | `pchedar shear qokchdy qokees cheol ypchdaiin chedy lr ar chedain` | `ched ar shear qokchdy qokees cheol y pchdaiin chedy l r ar ched ain` | `che dar shear qokchdy qokees cheol ypch daiin chedy l r ar che dain` |
| f50r.4 | `tchdy qokas chedy qokchdy qokaiin or ar alol keodaiin ols` | `chdy qokas chedy qokchdy qokaiin or ar al ol keodaiin ol s` | `chdy qokas chedy qokchdy qokaiin or ar al ol keo daiin ol s` |
| f58v.20 | `tolain ar ykeain qokeey otal chol okal ar chhty chkalarol` | `ol ain ar ykeain qokeey otal chol okal ar chkal ar ol` | `ol ain ar ykeain qokeey otal chol okal ar chkalarol` |
| f75r.13 | `pchedy keedy qokedy qokedy qokedy qokedy qokain olshedy` | `chedy keedy qokedy qokedy qokedy qokedy qokain ol shedy` | stejně |
| f106r.30 | `ycheeo lkaiin cho ror sheo l kain shor sar aiiry sheo al kairam` | `cheeo l kaiin cho r or sheo l kain shor sar aiiry sheo al kair am` | stejně |
| f107r.9 | `okaiin sheey tcheol kain okeey chedy okeedy chdykchedy chey kain an` | `okaiin sheey tcheol kain okeey chedy okeedy chdy kchedy chey kain an` | `… okeedy chd ykchedy chey kain an` |
| f111v.39 | `dsheey qokal chedy chcthy qokain chedy lkeey shey qokain chedy lchdy` | `sheey qokal chedy chcthy qokain chedy l keey shey qokain chedy l chdy` | stejně |
| f3r.3 | `ochor qocheor chol daiin cthy` | beze změny | beze změny |
| f84v.8 | `qokedy okedy qokeedy okeedy shedy qoky` | beze změny | beze změny |
| f113r.38 | `daiin sheor qoteey daiin okchedy sheos aiin` | beze změny | beze změny |

Na f106r.30 je vidět, proč na řezu záleží: písař na jednom řádku napsal `lkaiin` dohromady a `l kain` zvlášť. Na f34v.6 je vidět, kde se oba řezy rozcházejí (`ched ar` proti `che dar`).

**Jak se měřilo.** Staré testy jsem nepřepisovala. Skript `scripts/archive/analysis/cut_grammar_tests.py` jim jen podá slova z `scripts/corpus.py`. Podoba „jak je psán“ je do slova text starého čtenáře (5 352 lokusů, 0 přečtených jinak) a její výpis je do znaku výpis původních skriptů, takže rozdíl v jiné podobě je řez a ne obal. Nové otázky mají vlastní skripty a u každé kontrolu se známou odpovědí.

**Kontrola na jazycích.** Osm textů z `data/period` po 24 000 slovech (latinský lékařský spis, italský herbář, středoanglická chirurgie, německý herbář, staročeská bible, maďarský kodex, hebrejský komentář, arabský lékařský spis) v pěti podobách:

- **jak je psán**: funkční slova tam jsou, to je známá odpověď;
- **slitý**: krátká slova (do tří písmen) přilepená k dalšímu slovu s podíly, jaké mají kusy rukopisu, tak aby slitých bylo 18 % psaných slov jako v rukopisu;
- **slitý a rozříznutý pravidlem**: pravidlo vidí jen slitý text. Vrátí 44 až 86 % hranic (hebrejština 8 %), rukopisný opatrný řez na své kontrole 85 %; analogie je tedy hrubší než originál;
- **slitý a rozříznutý s chybami opatrného řezu**: 85 % hranic správně, 1,8 % celých slov říznuto vedle. To je přesně stejné poškození z konstrukce;
- **neslitý, jen rozříznutý**: nic se neslilo, řez tu dělá dvě slova z jednoho (`et+iam`, `de+inde`, `s+i`, `je+ho`). Ukazuje, co vyrobí řez sám z vnitřku slov.

## Tabulka tvrzení syntézy

Sloupce: jak je psán / po opatrném řezu / po volném řezu / kontrola. Tvrzení jsou seřazená podle oddílů [syntézy](SYNTEZA.md); u každého je, jestli ho řez mohl změnit.

| tvrzení syntézy | mohl ho řez změnit? | jak je psán | opatrně | volně | kontrola | drží? |
|---|---|---|---|---|---|---|
| Pět tříd podle tvaru; podíl slov B ve třídě P (kousky) | ano, řez kusy osamostatní | 11,4 % | 26,5 % | 25,2 % | popis, kontrolu nemá | třídy drží, váhy se přesunuly |
| Zbytková skupina slov na `l-`, `r-` před jádrem (`lchedy`, `lkain`; v syntéze „nerozhodnuto“) | ano | 17,6 % slov mimo pět tříd | 5,3 % | 5,0 % | — | **rozhodnuto: je to odříznutý kus** |
| `chol daiin` u ruky 1 je šev `-l` → `d-`, ne pořadí slov (P9) | málo, ruka 1 má řez u 13 % slov | `chol` před / za `daiin` 21 / 5; slovo na `-l` 90 / 47 (zamíchané 58 / 50) | 25 / 7; 99 / 65 (70 / 67) | 24 / 10; 99 / 75 (80 / 80) | zamíchání v pětině řádku | drží, sklon slábne |
| Popisek má tvar slova, za kterým nic není (P10) | ano, řez dělí i popisky | `-y`: popisek / konec řádku / uvnitř 27 / 26 / 11 %; `o-` 63 / 29 / 22 % | 24 / 30 / 10 %; 69 / 27 / 21 % | 25 / 30 / 9 %; 66 / 26 / 20 % | — ; jednoslovných popisků zbude 54 z 99 | drží |
| Třídy slov se po stránkách nerozkládají různě (P11) | málo | 0,93 / 0,93 / 0,90 | 0,94 / 0,93 / 0,90 | 0,93 / 0,95 / 0,90 | náhodné rozmístění 1,03 | drží (test vidí jen silný signál) |
| Koncovka slovo do třídy neřadí: podobnost okolí vlevo / vpravo (P12), B | ano, řez koncovky odřezává | 1,10 / 1,47 (zamíchané 1,03 / 1,04) | 1,07 / 1,39 (1,00 / 0,98) | 1,10 / 1,40 (1,01 / 1,00) | jazyky vlevo 1,20 až 2,08, po slití a řezu 1,13 až 2,22; zasazený signál 1,09 až 1,20 | **drží** |
| totéž při pevném začátku slova, vlevo, B | ano | 0,98 (0,96) | 0,88 (0,93) | 0,84 (0,88) | jazyky 1,28 až 2,74 (hebrejština 0,95) | drží |
| Začátek slova slovo do třídy neřadí (nový zrcadlový test): podobnost okolí vpravo, B | ano | 1,01 (0,97) | 1,02 (1,00) | 1,00 (0,98) | jazyky 1,24 až 1,94 | drží |
| `-edy` v B není přilepené `d` z A (P13): součet volného a přilepeného `d`, poslední pětina stránek / první | ano, volný řez dělí `che dar` | 1,91 | 1,58 | 1,59 | při stejném součtu 0,92 až 1,09 | drží, slabší |
| V receptech se slovo nedrží odstavce (P14) | málo | 391 proti 384 ± 19 | 449 proti 440 ± 18 | 461 proti 473 ± 19 | latinský herbář 1 318 proti 854; zasazené slovo ve čtvrtině odstavců +3,0 / +4,8 / +3,9 odchylky | drží |
| Slova na sebe nenavazují: zisk nejlepších dvaceti tříd (`class_search.py`), B | **ano** | 0,046 | 0,193 | 0,249 | viz další řádek | **změnilo se**, viz oddíl o pořadí |
| Pořadí tříd nad šev, tisíciny bitu (nová míra, jen mezi častými slovy), B | ano | 58 (očištěný) | 93 | 112 | jazyky 334 až 759; po slití a řezu 380 až 703; zamíchaný řádek 0 | drží: čtvrtina nejslabšího jazyka |
| z toho pořadí celých psaných slov | ne | 58 | 49 | 50 | jazyky po slití a řezu 277 až 648 | **beze změny** |
| Třídy ob jedno slovo (`hidden_class.py`), ruce 1 / 2 / 3, tisíciny bitu | ano | −4,0 / 5,6 / −0,4 | 2,4 / 13,5 / 7,4 | 2,8 / 6,6 / 6,0 | metoda zasazený text nenajde | nic neříká, před řezem ani po něm |
| Koncovky nemají tiché směry jako šifra písmen (`stable_classes.py`), B | málo | 6 z 15 | 8 z 15 | 7 z 15 | — | drží |
| Paralelních míst je málo: míst s vahou aspoň 24, text / zamíchané stránky | ano | 73 / 23 | 52 / 27 | 60 / 19 | zamíchané stránky téže podoby | drží, po řezu jich víc není |
| … a nejsou doslovná: shodná slova doslova stejná | ano | 53 % (zamíchané 50 %) | 63 % (59 %) | 65 % (64 %) | — | drží: přírůstek má i zamíchaný text |

## Třídy slov

**Třídy podle tvaru.** Po řezu se pět tříd syntézy nerozpadne, jen se přelije váha. Třída P (holá koncovka nebo jeden znak) má v podobě B 26,5 % slov místo 11,4 %: `ol` 1 416krát, `l` 1 236krát, `ain` 1 088krát, `ar` 658krát, `or` 594krát, `al` 562krát, `r` 390krát. Slova, která do žádné třídy nepatřila (`lchedy` 155krát, `lkain` 87krát, `olkain`, `olchedy`), skoro zmizí: ze 17,6 % na 5,3 %. Řádek syntézy „`l-`, `r-` před jádrem: nerozhodnuto“ tím dostává odpověď. Třídy K, C, X a D se skoro nehnou (K 39,0 → 35,5 %, C 22,3 → 23,0 %, D 5,5 → 6,4 %).

**Třídy podle okolí.** Hledání dvaceti tříd, ve kterých o sobě sousedé vědí nejvíc, dá po opatrném řezu pět tříd skoro čistě z kusů: `ar al am air`, `l qol sol`, `ol`, `or r s`, `ain oin`. Před řezem byly tři (`or ar s r`, `ol l y`, `ain air`). Kusy tedy třídu podle okolí tvořily už předtím; řez ji zvětšil.

Jak moc nalezené třídy sledují třídy tvaru (0 nic, 1 totéž dělení):

| podoba B | skutečný text | hledání na textu, kde zůstal jen šev | hledání na zamíchaném řádku |
|---|---|---|---|
| jak je psán | 0,54 | 0,50 a 0,51 | 0,41 a 0,43 |
| opatrně | 0,73 | 0,66 a 0,67 | 0,39 a 0,43 |
| volně | 0,70 | 0,65 a 0,67 | 0,38 a 0,45 |

Shoda po řezu stoupla, ale skoro stejně stoupne i na textu, kde jsou slova zpřeházená tak, že zůstal jen šev. **Třídy podle okolí jsou z velké části třídy podle prvního a posledního znaku.** A i zamíchaný řádek, kde žádné okolí není, dá 0,4: míra je hrubá, čte se jen rozdíl.

Padnou stejná slova k sobě před řezem a po něm? Shoda dvou dělení mezi očištěným a opatrně rozděleným textem je 0,25. Dvě hledání na tomtéž textu s jiným náhodným začátkem se ale shodnou taky jen na 0,22 až 0,45. Hledání samo je tedy tak nestálé, že „stejná slova spolu“ tímhle nástrojem potvrdit ani vyvrátit nejde. **Slabé.**

**Chovají se kusy jako funkční slova jazyka?** Čtyři znaky funkčního slova, vedle krátkých slov jazyků:

| | kusy, B jak je psán | kusy, B opatrně | krátká slova jazyků, jak jsou psány | jazyky slité a rozříznuté s chybami řezu | jazyky neslité, jen rozříznuté |
|---|---|---|---|---|---|
| podíl slov | 10,5 % | 25,7 % | 23 až 47 % | 21 až 44 % | 25 až 57 % |
| dva vedle sebe, proti zamíchanému řádku | 1,43 | 1,06 | 0,61 až 0,97 | 0,64 až 0,97 | 0,77 až 1,03 |
| co říká o třídě dalšího slova nad šev (bity na dvojici) | +0,085 | +0,093 | +0,16 až +0,53 | +0,17 až +0,47 | +0,17 až +0,40 |
| co říká o třídě slova před sebou nad šev | +0,071 | +0,049 | +0,10 až +0,30 | +0,12 až +0,28 | +0,12 až +0,28 |

Kusy jsou časté a krátké jako funkční slova. O dalším slově ale říkají asi polovinu toho, co krátká slova v nejslabším z osmi jazyků (arabština 0,16, čeština 0,18), a pětinu toho, co v nejsilnějším. A nestojí „mezi slovy“: dva kusy vedle sebe jsou stejně časté jako v zamíchaném řádku (`l r ar`, `or ar al ol` na příkladech výš), kdežto krátká slova jazyků se sobě většinou vyhýbají. Kontrola prošla: poškození stejné jako u rukopisu funkční slova jazyků nesmaže (sloupec čtvrtý je skoro stejný jako třetí). Zároveň ale ani poslední sloupec není jiný, takže **tahle míra nerozliší funkční slovo od kusu slova, který řez osamostatnil.** Slova třídy D (`dain`, `dar`, `dal`, `dy`) neříkají o dalším slově nad šev nic (−0,024 po řezu, −0,032 před ním).

## Pořadí

Míra: kolik říká třída slova o třídě dalšího slova na polovině textu, na které se třídy nehledaly. Vedle ní čtyři zamíchání. Rozhodující je to, které drží šev (slova stránky se prohazují jen mezi místy se stejným prvním a posledním znakem); co je nad ním, je pořadí nad šev. Tisíciny bitu, jen mezi častými slovy:

| text | zamíchaný řádek | jen šev | skutečný text | nad šev | z toho pořadí celých psaných slov |
|---|---|---|---|---|---|
| B jak je psán | 88 | 252 | 327 | +75 | +75 |
| B očištěný | 88 | 253 | 311 | +58 | +58 |
| **B opatrně** | 53 | 363 | 456 | **+93** | +49 |
| B volně | 54 | 404 | 515 | +112 | +50 |
| A očištěný | 223 | 283 | 322 | +39 | +39 |
| A opatrně | 126 | 286 | 338 | +52 | +37 |
| A volně | 127 | 318 | 373 | +55 | +10 |
| osm jazyků, jak jsou psány | 89 až 329 | 390 až 772 | 734 až 1 267 | +334 až +759 | totéž |
| jazyky slité | | | | +179 až +759 | |
| jazyky slité a rozříznuté pravidlem | | | | +325 až +701 | +237 až +665 |
| jazyky slité a rozříznuté s chybami řezu | | | | +380 až +703 | +277 až +648 |
| jazyky neslité, jen rozříznuté | | | | +254 až +592 | +35 až +579 |

Poslední sloupec je totéž proti zamíchání, které prohazuje celá psaná slova i s jejich řezem: co zbyde nad ním, je pořadí psaných slov, ne vnitřek slova, který řez otevřel.

Co z tabulky plyne:

1. **Řez pořadí zvedl, ale málo.** V podobě B z 58 na 93 tisícin bitu (volný řez 112). Nejslabší jazyk má 334, a když se poškodí stejně jako rukopis, 380. Rukopis po řezu má čtvrtinu.
2. **Celý přírůstek je uvnitř psaných slov.** Pořadí celých psaných slov je po řezu 49 až 50 tisícin, před ním 58. Řez mezi psanými slovy nic neodkryl. Počítáno i druhou cestou, jen přes dvojice sousedů přes psanou mezeru (všechna slova, ne jen častá): 40 před řezem, 46 a 43 po něm.
3. **Jazyky stejné poškození unesou.** Slití pořadí některým jazykům sníží (hebrejštině ze 455 na 179), jiným skoro ne; řez ho vrátí skoro celé (380 až 703 proti 334 až 759). Kdyby rukopis byl jazyk se slitými funkčními slovy, řez by měl ukázat stovky tisícin bitu. Ukázal 35.
4. **Vazba po řezu není šev v jiném převleku.** Je nad zamíchání, které šev drží. Je to vztah mezi kusem a slovem, od kterého byl odříznut, hlubší než první znak: po `ol` odříznutém řezem začíná zbytek na vysoký znak ve 48 % případů a na `ch` ve 25 %; po `ar` je zbytek v 79 % zase kus.

Starý test hledání tříd (`class_search.py`) ukazuje totéž hruběji: zisk 0,046 → 0,193 → 0,249 bitu na slovo v B a −0,009 → 0,011 → 0,043 v A. Ten ale šev neodečítá.

Jedna věc se v tabulce tvrzení změnila číselně a patří sem: co říká koncovka slova o koncovce slova před ním, když je začátek slova známý (P12, míra v bitech). Před řezem 54 tisícin nad zamíchání, po opatrném řezu 116, po volném 129; jazyky mají 36 až 190. Když ale psaná slova zpřeházím a řez nechám, zůstane 89 ze 116 (volný 102 ze 129). Je to tedy zase vnitřek psaného slova, ne sousedé.

## Koncovka a začátek

Test P12: slova se stejnou koncovkou a jiným jádrem mají podobné okolí? V jazyce hlavně vlevo (co stojí před slovem, určuje jeho druh). V rukopisu hlavně vpravo, což je šev.

Po řezu se obraz nezměnil. V podobě B je podobnost vlevo 1,07 proti 1,00 v zamíchaném textu a vpravo 1,39 proti 0,98. Když psaná slova zpřeházím a řez nechám, zbyde vlevo 0,99, tedy nic, a vpravo 1,32. Osm jazyků má vlevo 1,20 až 2,08 a po slití a řezu 1,13 až 2,22. Při pevném začátku slova je v rukopisu vlevo 0,88 (zamíchané 0,93), v jazycích 1,28 až 2,74.

**Podoba A má vlevo malý signál,** který s řezem mírně roste: 1,13 → 1,20 → 1,22 proti 1,06 až 1,08 v zamíchaném textu, tedy tři až čtyři odchylky. Je na úrovni dvou nejslabších jazyků (hebrejština 1,20 proti 1,07, arabština 1,33 proti 1,15), u kterých „poslední dvě písmena“ koncovku skoro nevystihují. Při pevném začátku slova z něj nezbude nic (0,92 proti 0,94) a na zpřeházených psaných slovech zůstává 1,11. **Slabé; za třídu to nepovažuju,** ale je to jediné místo, kde se řezem něco pohnulo směrem k jazyku.

**Začátek slova** (nový zrcadlový test: stejný začátek, jiné jádro). Tady je šev vlevo, takže třídu by prozradila pravá strana. V podobě B vpravo 1,01 → 1,02 → 1,00 proti 0,97 až 1,00; jazyky 1,24 až 1,94. Začátek slovo do třídy neřadí, před řezem ani po něm. Při pevném konci slova po řezu vpravo něco vyskočí (1,29 proti 0,82), ale na zpřeházených psaných slovech je toho ještě víc (1,63), takže to dělá řez.

## Paralelní místa

**Srovná se jich po řezu víc?** Ne. Stejné hledání jako v [paralelních místech](PARALELY.md) na čtyřech podobách, vždy proti zamíchaným stránkám téže podoby (podoba „jak je psán“ dává do čísla tabulku z `PARALELY.md`):

| váha aspoň | 20 | 24 | 28 |
|---|---|---|---|
| jak je psán: text / zamíchané | 213 / 133 | 73 / 23 | 14 / 1 |
| opatrně | 206 / 119 | 52 / 27 | 14 / 3 |
| volně | 190 / 97 | 60 / 19 | 13 / 3 |

Doslova stejných slov mezi shodnými je po řezu víc (53 → 63 → 65 %), ale stejně přibude i v zamíchaných stránkách (50 → 59 → 64 %); dělá to menší slovník. Váhy mezi podobami nejsou úplně srovnatelné (vzácné dlouhé slovo se řezem rozpadne na dvě běžnější), takže čtu jen poměr k zamíchanému textu, a ten neroste.

**Slité tady, zvlášť tam: v paralelách to změřit nejde.** V 332 místech s vahou aspoň 18 je jediný případ, kde jeden člen má `XY` a druhý `X Y`: `ykaiin` (f58v.11) proti `y kaiin` (f23r.3), a to ještě ve slabém místě; náhodné spárování členů dá 0,5 ± 0,7. Dvanáct ukázek tedy dát nemůžu, žádné nejsou. Jenže ta nula nic neznamená. Když jsem ve 129 místech jeden člen uměle rozřízla (131 slov), hledání z nich nenašlo ani jeden případ a 82 míst úplně ztratilo: slité slovo je vzácné a je to právě ono, podle čeho hledání místo najde. **Test nemá sílu; z paralel o „slité, ne dlouhé“ neplyne nic.**

**Totéž přes celý text: hod mincí.** Vzala jsem každou dvojici kus + slovo, která se v textu potká aspoň pětkrát, ať slitá (řez ji dělí), nebo zvlášť (stojí jako dvě sousední slova). Je-li slévání zvyk v psaní mezer, který se na dvojici nedívá, je počet slitých výskytů dvojice hod mincí s podílem jejího kusu. Rozptyl 1 znamená minci; „jednou cestou“ je podíl dvojic vždy slitých nebo vždy zvlášť.

| text | dvojic | míst | rozptyl (mince 1,0) | jednou cestou (mince) | rozptyl, když se podíl bere podle kusu a prvního znaku dalšího slova |
|---|---|---|---|---|---|
| **B opatrně** | 268 | 3 605 | **2,05** | 25 % (20 %) | 1,08 |
| B volně | 294 | 3 999 | 2,35 | 30 % (24 %) | 1,07 |
| A opatrně | 78 | 673 | 0,90 | 30 % (31 %) | 0,33 |
| A volně | 91 | 855 | 1,98 | 38 % (33 %) | 0,35 |
| jazyky slité mincí a rozříznuté s chybami řezu | | | 0,81 až 2,90 | 17 až 49 % (10 až 50 %) | 0,11 až 1,39 |
| jazyky slité zvykem, který se dívá na první písmeno dalšího slova | | | 1,71 až 5,62 | | 0,12 až 2,04 |
| jazyky neslité, jen rozříznuté (`XY` je tam vlastní slovo) | | | **5,63 až 32,5** | **75 až 97 %** | 4,45 až 34,5 |

Rukopis leží mezi „slito mincí“ a „slito zvykem podle dalšího znaku“ a daleko od třetího řádku. Kdyby `olkeedy` bylo vlastní dlouhé slovo a ne `ol` + `keedy`, stály by dvojice skoro vždy jednou cestou, jako `et+iam` v latině. Nestojí: `l` + `chedy` 115krát slito a 11krát zvlášť, `ol` + `chedy` 45 / 25, `ol` + `shedy` 24 / 29, `or` + `aiin` 25 / 49, `ar` + `aiin` 9 / 27, `r` + `aiin` 59 / 18. A když se podíl bere i podle prvního znaku dalšího slova, je rozptyl 1,08, tedy mince: **co zbývá nad mincí, je zvyk, který se dívá na další znak.** To je přímý doklad pro „slité, ne dlouhé“, pro dvojice, které se vracejí. Výjimky jsou vidět taky: `ched` + `aiin` 40krát slito a nikdy zvlášť, `s` + `aiin` nikdy slito a 35krát zvlášť.

Druhý pohled na totéž (jestli po kusu psaném zvlášť následuje stejný druh slova jako po kusu odříznutém) vyšel stejným směrem, ale slaběji: rozdíl v podobě B je 69 tisícin bitu, jazyky slité mincí mají 18 až 91, slité zvykem 72 až 164, jen rozříznuté 49 až 239. Rozsahy se překrývají; sám o sobě by ten test nerozhodl.

## Co řez rozhodnout nemůže

1. **Jestli je kus slovo.** Třídu z kusů a vazbu kusu na zbytek vyrobí řez z čehokoli, co má uvnitř slov pravidelnost. Kontrola „neslitý, jen rozříznutý“ jazyk to ukazuje: odříznuté začátky skutečných slov (`de+inde`, `je+ho`) vyjdou v míře „co říká o dalším slově“ stejně jako skutečná funkční slova. Že rukopisné kusy jsou slité a ne součást dlouhého slova, říká až test mince, a ten mluví jen o dvojicích viděných aspoň pětkrát (268 dvojic na 3 605 místech v B). O slově slitém jednou neříká nic.
2. **Jestli vazba kus → zbytek je skladba, nebo pravopis.** Je nad šev prvního znaku, ale to je všechno. Stejně dobře je to pravidlo, co se s čím píše dohromady (šev o dva znaky hlubší, `docs/FAKTA.md` D15 a „Jak hluboko šev sahá“ v `EXPERIMENTY.md`), jako vztah slova ke slovu. Proti skladbě mluví velikost (polovina nejslabšího jazyka) a to, že kusy stojí vedle sebe bez omezení.
3. **Kterou hranici řez minul.** Opatrný řez vrací 85 % hranic; zbytek jsou slitá slova, která vypadají jako jedno. Kontrola s jazyky rozříznutými s toutéž chybovostí ukazuje, že to výsledek nezmění (pořadí se vrátí skoro celé), ale jen za předpokladu, že rukopis je slitý tak, jak ho řez modeluje: kus + sousední slovo.
4. **Hledání tříd je nestálé.** Dvě hledání se shodnou na 0,2 až 0,45. Co je o třídách řečeno výš, stojí na rozdílech proti zamíchání při týchž třídách, ne na tom, která slova spolu skončila.
5. **Míry, které neprošly kontrolou, zůstávají bez síly i po řezu:** třídy ob jedno slovo (`hidden_class.py`; po řezu navíc „ob jedno“ často znamená bývalé sousedy, takže do míry prosakuje šev) a podíl kusů ve vlastních třídách (vyjde 94 %, ale i hledání na zamíchaném řádku dá 80 %).

## Verdikt

**„Tvarosloví ano, skladba ne“ platí i po řezu,** opatrném i volném.

- Koncovka slovo do třídy neřadí a začátek taky ne. Jazyky to po stejném poškození ukazují dál.
- Pořadí tříd nad šev je mezi častými slovy 93 tisícin bitu proti 334 až 759 v jazycích, jak jsou psány, a 380 až 703 po stejném poškození. Přes všechna slova je to 75 proti 93 až 333, a hebrejština s arabštinou rozříznuté pravidlem mají 41 a 72. Rukopis je tedy pod šesti jazyky z osmi, ne pod všemi (pátá recenze). Pořadí celých psaných slov se řezem nezměnilo (58 → 49).
- Jméno od slovesa odlišit dál není čím: K a C berou po řezu stejné konce jako před ním, jen část těch konců teď stojí zvlášť.

**Čeho by se gramatika mohla chytit, a proč to nestačí.** Po řezu je v textu vrstva krátkých kusů, čtvrtina slov, s vlastními třídami podle okolí a s vazbou na slovo za sebou. Navenek to vypadá jako předložky nebo členy. Tři věci do toho nesedí: vazba je poloviční proti nejslabšímu jazyku; kusy se řetězí (`l r ar`, `or ar al ol`), což předložky ani členy nedělají; a který kus stojí před kterým slovem, se z velké části řídí znakem, kterým slovo začíná. Nejúspornější čtení je, že kusy jsou části zápisu slova psané někdy zvlášť, jak říkala syntéza o třídě P, jen je jich dvakrát tolik, než bylo vidět.

Co je nové, ale slabší, než tu stálo: **slitý tvar není slovo s vlastní četností.** Syntéza tvrdila z příkladů (`otar am` = `otaram`), že slévání je zvyk v psaní mezer. Test mince odliší rukopis od dlouhých slov jazyka, ale ne dvě slova bez mezery od jednoho slova s volně se pojícím začátkem: rukopis se zamíchanými slovy a zachovaným švem vyjde skoro stejně (pátá recenze, P48).

## Co jsem ověřila a co odvozuji

**Ověřeno výpočtem s kontrolou:** tabulka tvrzení (staré testy na čtyřech podobách, podoba „jak je psán“ shodná s původními výpisy do znaku); pořadí tříd nad šev proti čtyřem zamíchání a osmi jazykům v pěti podobách; koncovka a začátek; počet paralel; test mince.

**Odvozuji:** že vazba kus → zbytek je pravopis, ne skladba (z velikosti a z řetězení, ne z testu, který by to rozlišil); že malý signál vlevo v podobě A není třída.

**Nešlo udělat:** spočítat v paralelách případy „slité tady, zvlášť tam“ (hledání je k nim slepé); pustit `class_seam.py` na rozděleném textu (sám si rovná mezery hlasováním okolních znaků, čímž řez vrátí; nahrazuje ho `cut_classes.py`); ověřit uložená čísla `hidden_class.py` a `stable_classes.py` (výpisy v `data/` nejsou; podoba „jak je psán“ čte stejný text). Analogické pravidlo řezu pro jazyky je slabší než rukopisné (44 až 86 % hranic, hebrejština 8 %), proto vedle něj stojí podoba s chybovostí zadanou přímo. Slévají se jen přední kusy; rukopis lepí i zadní (`-aiin`, `-dy`).

## Co jsem našla v původních skriptech

- `scripts/archive/analysis/grammar_tests.py`, funkce `spread` (T7): podmínka `elif not core` nikdy neplatí, protože `word_parts.parts` vrací pro prázdné jádro `"-"`. Třída „no core“ se nikdy nevypíše a slova bez jádra padají do „the rest“. Verdikt P11 to nemění (tři vypsané třídy vyšly stejně), ale třída D a P v testu chybí.
- `docs/FAKTA.md` P12 uvádí „vazba koncovka → koncovka předchozího slova B asi 35 tisícin“. Skript dává 278 proti 224, tedy 54 (sloupec „prev ending | start“). Jedno z čísel je z jiného běhu nebo jiného sloupce; stálo by za to srovnat.
- `scripts/archive/analysis/class_seam.py` a `scripts/archive/unglued.py` (`depth`) volají `order_beyond_seam.respace`, který mezery přepíše podle hlasování okolních znaků. Na rozděleném textu to řez zčásti zruší; `unglued.py` to ví a obchází, `class_seam.py` ne.
- `scripts/archive/analysis/parallels.py` není chybně, ale je slepý ke slitým slovům (viz výš); věta „opisování s obměnou to není“ v `PARALELY.md` na tom nestojí, stojí na zasazených okopírovaných řadách.

## Navržené změny vět

Do žádného z dokumentů jsem nesáhla.

**`docs/gramatika/SYNTEZA.md`**

- Tabulka 1.1, řádek „`l-`, `r-` před jádrem … nerozhodnuto“ → „odříznutý kus `l`, `r`, `ol` předchozího zápisu, psaný dohromady s dalším slovem; po rozdělení slitých slov takových slov zbude třetina (17,6 → 5,3 % slov B) (`docs/gramatika/po_rezu.md`)“.
- Oddíl 2, třída P: za první odstavec doplnit „Po rozdělení slitých slov je kousků čtvrtina všech slov B (26,5 % místo 11,4 %). Že jsou slité a ne součást delšího slova, je změřeno: táž dvojice kus + slovo stojí slitě i zvlášť skoro jako při hodu mincí (rozptyl 2,05; skutečná dlouhá slova 5,6 až 32).“
- Dodatek, za poslední odstavec: „**Po rozdělení slitých slov** (`docs/gramatika/po_rezu.md`) se verdikt nemění. T1, T2, T4, T5, T6 a T7 vyšly na opatrně i volně rozděleném textu stejně. Pořadí tříd nad šev stouplo z 58 na 93 tisícin bitu, celé uvnitř psaných slov (kus → zbytek); osm jazyků má 334 až 759 a po stejném poškození 380 až 703.“

**`docs/archiv/KARTA_2026-10-29.md`**, „Co je vyloučeno“

- „**Gramatika jazyka:** tvarosloví ano, skladba ne; jméno od slovesa odlišit nejde, koncovka slovo do třídy neřadí.“ → „**Gramatika jazyka:** tvarosloví ano, skladba ne; jméno od slovesa odlišit nejde, koncovka ani začátek slovo do třídy neřadí. Platí i [po rozdělení slitých slov](docs/gramatika/po_rezu.md): pořadí tříd nad šev je čtvrtina nejslabšího z osmi jazyků a mezi celými psanými slovy se řezem nezměnilo.“
- Věta 1 („Po rozdělení slitých slov je v podobě B vidět vazba krátkého kusu na slovo za ním (0,033 bitu, texty nejméně 0,020)“) srovnává rozdělený rukopis s nerozdělenými texty. Navrhuji: „… vazba krátkého kusu na slovo za ním. Měřeno stejně na rukopisu i na jazycích slitých a rozdělených tímtéž způsobem je to čtvrtina toho, co má nejslabší jazyk (93 proti 380 tisícinám bitu nad šev); mezi plnými slovy zůstává, co bylo.“

**`HYPOTEZY.md`**

- „**Gramatika z toho nevyjde.** Koncovka slovo do třídy neřadí, žádná skupina slov nemá vlastní místo ani vlastní tvary“ → doplnit „… a platí to i po rozdělení slitých slov (`docs/gramatika/po_rezu.md`). Krátké kusy po řezu tvoří vlastní třídu a vážou se na slovo za sebou, ale z poloviny tak silně jako krátká slova nejslabšího jazyka a řetězí se.“

**`VLASTNOSTI.md`**

- Odstavec „Rozdělení slitých slov ten rozpor posune, ale nezruší“: za větu „Návaznost v podobě B už není nulová, ale dělají ji jen odříznuté krátké kusy; celá slova na sebe nenavazují dál.“ doplnit „Osm jazyků slitých a rozdělených stejným způsobem si přitom pořadí udrží (380 až 703 tisícin bitu nad šev proti 93 v rukopisu), takže slévání samo návaznost jazyka neschová.“
- K slitým slovům (oddíl o mezerách): „Slévání je zvyk v psaní mezer, ne dlouhá slova: dvojice kus + slovo stojí slitě i zvlášť skoro jako při hodu mincí a zbytek nad mincí vysvětlí první znak dalšího slova.“

## Navržené řádky do `docs/FAKTA.md`

Kódy přidělí hlavní session.

| fakt | čísla | kontrola / skript |
|---|---|---|
| Verdikty gramatiky (P9 až P14) platí i po rozdělení slitých slov | jak je psán / opatrně / volně: `chol` před a za `daiin` 21 a 5 / 25 a 7 / 24 a 10; podobnost okolí při stejné koncovce vlevo B 1,10 / 1,07 / 1,10 (zamíchané 1,03 / 1,00 / 1,01); součet `d` poslední / první pětina 1,91 / 1,58 / 1,59; slova vázaná na odstavec 391 proti 384 / 449 proti 440 / 461 proti 473 | `cut_grammar_tests.py`; podoba „jak je psán“ shodná s původními výpisy do znaku; jazyky vlevo 1,20 až 2,08, po slití a řezu 1,13 až 2,22 (`cut_endings.py`) |
| Začátek slova slovo do třídy neřadí | podobnost okolí vpravo při stejném začátku, B: 1,01 / 1,02 / 1,00 (zamíchané 0,97 až 1,00), A 1,02 / 1,01 / 0,97 | osm jazyků 1,24 až 1,94; `cut_endings.py` |
| Po řezu stoupne pořadí tříd nad šev, ale jen uvnitř psaných slov, a zůstává čtvrtinou nejslabšího jazyka | tisíciny bitu mezi častými slovy, B: 58 (očištěný) → 93 → 112; pořadí celých psaných slov 58 → 49 → 50; A 39 → 52 → 55 | osm jazyků 334 až 759, slité 179 až 759, slité a rozříznuté s chybami opatrného řezu 380 až 703; zamíchaný řádek 0; `cut_classes.py`; třídy hledané na polovině textu, hledání nestálé (shoda dvou běhů 0,2 až 0,45) |
| Krátké kusy jsou po řezu čtvrtina slov a tvoří vlastní třídy podle okolí; o dalším slově říkají polovinu toho co krátká slova nejslabšího jazyka | třída P v B 11,4 → 26,5 % slov, slova mimo pět tříd 17,6 → 5,3 %; pět z dvaceti nalezených tříd z kusů (před řezem tři); kus → třída dalšího slova nad šev 0,093 bitu na dvojici (před řezem 0,085), jazyky 0,16 až 0,53; dva kusy vedle sebe 1,06krát proti zamíchanému řádku, jazyky 0,61 až 0,97 | `cut_classes.py`, `cut_texts.py`; míra nerozliší funkční slovo od kusu slova osamostatněného řezem (jazyk neslitý, jen rozříznutý: 0,17 až 0,40) |
| Slévání je zvyk v psaní mezer, ne dlouhá slova | dvojice kus + slovo viděné aspoň pětkrát, B opatrně: 268 dvojic, 3 605 míst, rozptyl slitých výskytů proti minci 2,05 (volně 2,35; A 0,90 a 1,98), vždy jednou cestou 25 % (mince 20 %); s podílem podle prvního znaku dalšího slova 1,08 | jazyky slité mincí 0,81 až 2,90, slité zvykem podle prvního písmene 1,71 až 5,62, neslité a jen rozříznuté 5,63 až 32,5 a 75 až 97 % jednou cestou; `cut_parallels.py`; neříká nic o slovech slitých jednou |
| Paralelních míst po řezu nepřibude | váha aspoň 24, text / zamíchané stránky: 73 / 23 → 52 / 27 → 60 / 19; doslova stejných slov 53 → 63 → 65 % (zamíchané 50 → 59 → 64 %) | `cut_parallels.py`; případy „slité tady, zvlášť tam“ v paralelách spočítat nejde: ze 131 zasazených hledání nenašlo žádný |

## Soubory

- `scripts/archive/cut_texts.py`, `data/results/2026-10-05_cut_texts/cut_texts_run.txt`: čtyři podoby rukopisu, třídy tvaru, jazyky slité a rozříznuté, zamíchání; kolik hranic vrátí pravidla na jazycích.
- `scripts/archive/analysis/cut_grammar_tests.py`, `data/results/2026-10-05_cut_grammar_tests/cut_grammar_tests_run.txt`: staré testy na čtyřech podobách.
- `scripts/archive/analysis/cut_classes.py`, `data/results/2026-10-05_cut_classes/cut_classes_run.txt`: třídy, pořadí, kusy jako funkční slova, kus zvlášť proti kusu odříznutému.
- `scripts/archive/analysis/cut_endings.py`, `data/results/2026-10-05_cut_endings/cut_endings_run.txt`: koncovka a začátek, rukopis a jazyky.
- `scripts/archive/analysis/cut_parallels.py`, `data/results/2026-10-05_cut_parallels/cut_parallels_run.txt`: paralely po řezu, zasazená kontrola, test mince.
- `data/cut_cache/`: uložené mezivýsledky (přerušený běh pokračuje, kde skončil; smazáním souboru se blok spočítá znovu).
