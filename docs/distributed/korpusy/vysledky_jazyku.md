# Jazyky proti tabulkám

Vyrobeno skriptem `scripts/metrics.py markdown` z `data/metrics/languages.jsonl`; ručně se neupravuje. Jak se texty jazyků měří, je v [popisu](stroje.md#jazyky-stejnou-cestou), co z toho plyne, v [krajních korpusech](../../pozorovani/krajni_korpusy.md).

Změřeno 83 textů z 83 jazykových skupin (prvních 20 000 slov, v řádcích a odstavcích dlouhých jako v jazyce B). Každý text ve třech podobách: jak je; slepený zvykem rukopisu (mezera za slovem vypadne tak často, jak ji rukopis vynechává za slovem téže délky); slepený a znovu rozdělený opatrným řezem (jen latinka). První dvě se čtou proti tabulce „jak je psán“, třetí proti „opatrně rozdělený“. Reference škály: stejnorodý vzorek rukopisu 36 z 36, jiná část rukopisu 21 až 28, jazyk A proti B 17 až 24.

Jedenáct měr je šitých na znaky rukopisu (`qok` po `-y`, jádra, přední a zadní kus) a na jiném písmu mnoho neříká; jsou označené křížkem a druhý počet je bez nich.

## Jak je

83 textů proti tabulce „jak je psán“. Měr v rozsahu B z 36: medián 7, devět textů z deseti mezi 2 a 11, nejvíc 13. Bez měr šitých na znaky rukopisu, z 25: medián 6, nejvíc 10.

| míra | rukopis B | rozsah B | texty: medián | 5 % až 95 % textů | textů v rozsahu |
|---|---|---|---|---|---|
| bity na znak | 1,89 | 1,79 až 2,06 | 3,10 | 2,69 až 3,48 | 0 z 83 |
| pevnost pozic znaků | 80 % | 76 až 84 % | 64 % | 58 až 80 % | 5 z 83 |
| rozptyl délky slova | 1,54 | 1,46 až 1,70 | 2,46 | 1,49 až 4,23 | 4 z 83 |
| jednou z různých slov (síto) | 66 % | 63 až 70 % | 63 % | 38 až 76 % | 27 z 83 |
| různých slov na slovo textu | 19 % | 14 až 30 % | 26 % | 11 až 49 % | 44 z 83 |
| vazba přes mezeru (síto) | 0,239 bitu | 0,214 až 0,289 bitu | 0,111 bitu | 0,043 až 0,335 bitu | 5 z 83 |
| shoda koncovek sousedů † | 1,04krát | 0,98 až 1,10krát | 1,10krát | 0,93 až 1,52krát | 25 z 83 |
| šev uvnitř řádku | 247 mbit | 227 až 275 mbit | 77 mbit | 25 až 255 mbit | 6 z 83 |
| šev přes konec řádku | 5 mbit | −4 až 18 mbit | 70 mbit | 26 až 212 mbit | 3 z 83 |
| poslední znak proti slovu | 1,38krát | 0,96 až 1,83krát | 0,39krát | 0,18 až 0,93krát | 2 z 83 |
| délka nejčastějších slov | 0,95krát | 0,85 až 0,99krát | 0,62krát | 0,50 až 0,81krát | 2 z 83 |
| entropie slov | 8,91 | 8,17 až 9,51 | 9,35 | 8,13 až 11,59 | 41 z 83 |
| deset nejčastějších slov | 23 % | 17 až 27 % | 22 % | 8,9 až 34 % | 45 z 83 |
| `qok` po `-y` † | 59 % | 54 až 63 % | 0,0 % | 0,0 až 0,0 % | 0 z 83 |
| `ok` po `-n` † | 74 % | 64 až 86 % | 0,0 % | 0,0 až 1,6 % | 0 z 83 |
| `ch` s předponou † | 1,0 % | 0,9 až 1,2 % | 100 % | 100 až 100 % | 0 z 83 |
| opakované dvojice | 1,24krát | 1,02 až 1,68krát | 1,93krát | 1,52 až 8,62krát | 17 z 83 |
| návaznost slov | 0,005 bitu | −0,001 až 0,007 bitu | 0,302 bitu | 0,103 až 0,596 bitu | 0 z 83 |
| slovo ob jedno | 2,47krát | 1,68 až 2,86krát | 0,98krát | 0,48 až 3,58krát | 8 z 83 |
| shluky častých slov | 1,54krát | 1,07 až 1,89krát | 1,31krát | 1,13 až 1,71krát | 79 z 83 |
| obliba koncovek † | 169 mbit | 76 až 224 mbit | 12 mbit | 0 až 38 mbit | 0 z 83 |
| návaznost jader † | 0,003 bitu | 0,000 až 0,004 bitu | 0,464 bitu | 0,142 až 0,878 bitu | 0 z 83 |
| koncovka → další jádro † | 0,082 bitu | 0,070 až 0,087 bitu | 0,081 bitu | 0,000 až 0,257 bitu | 7 z 83 |
| čtyři nejčastější jádra † | 54 % | 38 až 67 % | 16 % | 5,3 až 25 % | 0 z 83 |
| různých slov | 1 732 | 1 257 až 2 682 | 2 303 | 1 020 až 4 450 | 44 z 83 |
| z nich jednou | 66 % | 63 až 70 % | 63 % | 38 až 76 % | 27 z 83 |
| jednou ze všech slov | 11 % | 5,2 až 21 % | 12 % | 2,5 až 27 % | 62 z 83 |
| jednou: začátek řádku | 2,43krát | 2,10 až 2,60krát | 1,00krát | 0,92 až 1,10krát | 0 z 83 |
| délka slova | 4,50 | 4,17 až 4,87 | 4,54 | 3,51 až 8,87 | 30 z 83 |
| rozptyl délky, celý text | 1,57 | 1,45 až 1,71 | 2,47 | 1,48 až 4,20 | 6 z 83 |
| slova mimo vzorec † | 28 % | 21 až 36 % | 84 % | 66 až 100 % | 0 z 83 |
| šev | 0,244 bitu | 0,221 až 0,277 bitu | 0,077 bitu | 0,024 až 0,255 bitu | 6 z 83 |
| vazba předního a zadního kusu † | 0,326 bitu | 0,157 až 0,482 bitu | 0,173 bitu | 0,000 až 0,410 bitu | 47 z 83 |
| vlastní opakovaná slova | 1,6 % | 0,0 až 9,9 % | 36 % | 11 až 91 % | 2 z 83 |
| slova vázaná na úsek | 1,10krát | 1,03 až 1,18krát | 1,45krát | 1,21 až 1,80krát | 3 z 83 |
| arch → zadní kus † | 0,123 bitu | 0,039 až 0,165 bitu | 0,038 bitu | 0,000 až 0,115 bitu | 41 z 83 |

## Slepený zvykem rukopisu

83 textů proti tabulce „jak je psán“. Měr v rozsahu B z 36: medián 4, devět textů z deseti mezi 1 a 11, nejvíc 12. Bez měr šitých na znaky rukopisu, z 25: medián 3, nejvíc 10.

| míra | rukopis B | rozsah B | texty: medián | 5 % až 95 % textů | textů v rozsahu |
|---|---|---|---|---|---|
| bity na znak | 1,89 | 1,79 až 2,06 | 3,17 | 2,78 až 3,58 | 0 z 83 |
| pevnost pozic znaků | 80 % | 76 až 84 % | 66 % | 60 až 80 % | 5 z 83 |
| rozptyl délky slova | 1,54 | 1,46 až 1,70 | 2,68 | 1,80 až 4,69 | 1 z 83 |
| jednou z různých slov (síto) | 66 % | 63 až 70 % | 72 % | 62 až 80 % | 24 z 83 |
| různých slov na slovo textu | 19 % | 14 až 30 % | 37 % | 21 až 56 % | 19 z 83 |
| vazba přes mezeru (síto) | 0,239 bitu | 0,214 až 0,289 bitu | 0,104 bitu | 0,041 až 0,271 bitu | 7 z 83 |
| shoda koncovek sousedů † | 1,04krát | 0,98 až 1,10krát | 1,09krát | 0,91 až 1,49krát | 22 z 83 |
| šev uvnitř řádku | 247 mbit | 227 až 275 mbit | 67 mbit | 26 až 230 mbit | 3 z 83 |
| šev přes konec řádku | 5 mbit | −4 až 18 mbit | 70 mbit | 24 až 214 mbit | 3 z 83 |
| poslední znak proti slovu | 1,38krát | 0,96 až 1,83krát | 0,48krát | 0,21 až 1,01krát | 2 z 83 |
| délka nejčastějších slov | 0,95krát | 0,85 až 0,99krát | 0,58krát | 0,46 až 0,76krát | 2 z 83 |
| entropie slov | 8,91 | 8,17 až 9,51 | 10,45 | 9,07 až 11,90 | 9 z 83 |
| deset nejčastějších slov | 23 % | 17 až 27 % | 16 % | 6,6 až 24 % | 34 z 83 |
| `qok` po `-y` † | 59 % | 54 až 63 % | 0,0 % | 0,0 až 0,0 % | 0 z 83 |
| `ok` po `-n` † | 74 % | 64 až 86 % | 0,0 % | 0,0 až 1,5 % | 0 z 83 |
| `ch` s předponou † | 1,0 % | 0,9 až 1,2 % | 100 % | 100 až 100 % | 0 z 83 |
| opakované dvojice | 1,24krát | 1,02 až 1,68krát | 2,73krát | 1,82 až 11,87krát | 1 z 83 |
| návaznost slov | 0,005 bitu | −0,001 až 0,007 bitu | 0,206 bitu | 0,056 až 0,469 bitu | 0 z 83 |
| slovo ob jedno | 2,47krát | 1,68 až 2,86krát | 1,04krát | 0,54 až 3,40krát | 11 z 83 |
| shluky častých slov | 1,54krát | 1,07 až 1,89krát | 1,24krát | 1,07 až 1,57krát | 75 z 83 |
| obliba koncovek † | 169 mbit | 76 až 224 mbit | 12 mbit | 0 až 41 mbit | 0 z 83 |
| návaznost jader † | 0,003 bitu | 0,000 až 0,004 bitu | 0,293 bitu | 0,071 až 0,647 bitu | 0 z 83 |
| koncovka → další jádro † | 0,082 bitu | 0,070 až 0,087 bitu | 0,060 bitu | 0,000 až 0,163 bitu | 5 z 83 |
| čtyři nejčastější jádra † | 54 % | 38 až 67 % | 11 % | 4,1 až 17 % | 0 z 83 |
| různých slov | 1 732 | 1 257 až 2 682 | 3 304 | 1 927 až 5 025 | 19 z 83 |
| z nich jednou | 66 % | 63 až 70 % | 72 % | 62 až 80 % | 24 z 83 |
| jednou ze všech slov | 11 % | 5,2 až 21 % | 22 % | 10 až 38 % | 36 z 83 |
| jednou: začátek řádku | 2,43krát | 2,10 až 2,60krát | 1,06krát | 0,97 až 1,15krát | 0 z 83 |
| délka slova | 4,50 | 4,17 až 4,87 | 5,34 | 4,28 až 9,34 | 18 z 83 |
| rozptyl délky, celý text | 1,57 | 1,45 až 1,71 | 2,72 | 1,82 až 4,67 | 1 z 83 |
| slova mimo vzorec † | 28 % | 21 až 36 % | 90 % | 78 až 100 % | 0 z 83 |
| šev | 0,244 bitu | 0,221 až 0,277 bitu | 0,067 bitu | 0,026 až 0,226 bitu | 3 z 83 |
| vazba předního a zadního kusu † | 0,326 bitu | 0,157 až 0,482 bitu | 0,118 bitu | 0,000 až 0,268 bitu | 22 z 83 |
| vlastní opakovaná slova | 1,6 % | 0,0 až 9,9 % | 44 % | 15 až 92 % | 1 z 83 |
| slova vázaná na úsek | 1,10krát | 1,03 až 1,18krát | 1,50krát | 1,24 až 1,86krát | 1 z 83 |
| arch → zadní kus † | 0,123 bitu | 0,039 až 0,165 bitu | 0,039 bitu | 0,000 až 0,106 bitu | 40 z 83 |

## Slepený a znovu rozdělený

70 textů proti tabulce „opatrně rozdělený“. Měr v rozsahu B z 36: medián 2, devět textů z deseti mezi 0 a 6, nejvíc 10. Bez měr šitých na znaky rukopisu, z 25: medián 2, nejvíc 8.

| míra | rukopis B | rozsah B | texty: medián | 5 % až 95 % textů | textů v rozsahu |
|---|---|---|---|---|---|
| bity na znak | 1,79 | 1,70 až 1,94 | 3,11 | 2,70 až 3,34 | 0 z 70 |
| pevnost pozic znaků | 82 % | 76 až 86 % | 63 % | 58 až 80 % | 5 z 70 |
| rozptyl délky slova | 1,58 | 1,45 až 1,84 | 2,73 | 1,82 až 5,06 | 3 z 70 |
| jednou z různých slov (síto) | 61 % | 58 až 65 % | 67 % | 53 až 78 % | 16 z 70 |
| různých slov na slovo textu | 10 % | 7,7 až 16 % | 26 % | 13 až 49 % | 7 z 70 |
| vazba přes mezeru (síto) | 0,291 bitu | 0,219 až 0,435 bitu | 0,118 bitu | 0,040 až 0,315 bitu | 8 z 70 |
| shoda koncovek sousedů † | 0,99krát | 0,93 až 1,08krát | 1,10krát | 0,91 až 1,48krát | 29 z 70 |
| šev uvnitř řádku | 353 mbit | 294 až 426 mbit | 81 mbit | 30 až 237 mbit | 1 z 70 |
| šev přes konec řádku | 8 mbit | −24 až 28 mbit | 69 mbit | 25 až 228 mbit | 7 z 70 |
| poslední znak proti slovu | 1,17krát | 0,87 až 1,41krát | 0,40krát | 0,18 až 0,65krát | 1 z 70 |
| délka nejčastějších slov | 0,94krát | 0,86 až 0,99krát | 0,60krát | 0,45 až 0,75krát | 2 z 70 |
| entropie slov | 7,50 | 6,96 až 8,02 | 9,13 | 7,95 až 11,47 | 2 z 70 |
| deset nejčastějších slov | 34 % | 29 až 36 % | 24 % | 9,1 až 35 % | 13 z 70 |
| `qok` po `-y` † | 58 % | 53 až 62 % | 0,0 % | 0,0 až 0,0 % | 0 z 70 |
| `ok` po `-n` † | 74 % | 63 až 86 % | 0,0 % | 0,0 až 1,5 % | 0 z 70 |
| `ch` s předponou † | 0,9 % | 0,7 až 1,1 % | 100 % | 100 až 100 % | 0 z 70 |
| opakované dvojice | 1,13krát | 1,05 až 1,27krát | 1,82krát | 1,40 až 7,01krát | 2 z 70 |
| návaznost slov | 0,031 bitu | 0,006 až 0,044 bitu | 0,287 bitu | 0,094 až 0,612 bitu | 1 z 70 |
| slovo ob jedno | 2,27krát | 1,44 až 2,69krát | 0,92krát | 0,49 až 2,96krát | 7 z 70 |
| shluky častých slov | 1,34krát | 1,25 až 1,53krát | 1,27krát | 1,09 až 1,62krát | 31 z 70 |
| obliba koncovek † | 161 mbit | 81 až 200 mbit | 13 mbit | 0 až 39 mbit | 0 z 70 |
| návaznost jader † | 0,011 bitu | 0,003 až 0,015 bitu | 0,439 bitu | 0,123 až 0,809 bitu | 0 z 70 |
| koncovka → další jádro † | 0,116 bitu | 0,096 až 0,139 bitu | 0,092 bitu | 0,000 až 0,234 bitu | 13 z 70 |
| čtyři nejčastější jádra † | 70 % | 59 až 81 % | 18 % | 5,4 až 28 % | 0 z 70 |
| různých slov | 941 | 696 až 1 431 | 2 336 | 1 186 až 4 414 | 7 z 70 |
| z nich jednou | 61 % | 58 až 65 % | 67 % | 53 až 78 % | 16 z 70 |
| jednou ze všech slov | 4,9 % | 2,5 až 9,8 % | 14 % | 4,1 až 29 % | 14 z 70 |
| jednou: začátek řádku | 2,57krát | 1,96 až 2,87krát | 1,23krát | 1,02 až 1,44krát | 1 z 70 |
| délka slova | 3,71 | 3,50 až 3,94 | 4,59 | 3,43 až 9,42 | 4 z 70 |
| rozptyl délky, celý text | 1,63 | 1,44 až 1,84 | 2,72 | 1,81 až 5,04 | 3 z 70 |
| slova mimo vzorec † | 8,0 % | 6,3 až 10,0 % | 81 % | 67 až 99 % | 0 z 70 |
| šev | 0,352 bitu | 0,293 až 0,425 bitu | 0,079 bitu | 0,029 až 0,237 bitu | 1 z 70 |
| vazba předního a zadního kusu † | 0,724 bitu | 0,523 až 0,910 bitu | 0,190 bitu | 0,020 až 0,396 bitu | 1 z 70 |
| vlastní opakovaná slova | 1,0 % | 0,0 až 5,3 % | 24 % | 7,4 až 73 % | 2 z 70 |
| slova vázaná na úsek | 1,04krát | 0,90 až 1,11krát | 1,41krát | 1,20 až 1,76krát | 0 z 70 |
| arch → zadní kus † | 0,125 bitu | 0,062 až 0,157 bitu | 0,041 bitu | 0,009 až 0,106 bitu | 10 z 70 |

## Slepený podle pořadí krátkých slov

83 textů proti tabulce „jak je psán“. Měr v rozsahu B z 36: medián 4, devět textů z deseti mezi 1 a 10, nejvíc 12. Bez měr šitých na znaky rukopisu, z 25: medián 3, nejvíc 10.

| míra | rukopis B | rozsah B | texty: medián | 5 % až 95 % textů | textů v rozsahu |
|---|---|---|---|---|---|
| bity na znak | 1,89 | 1,79 až 2,06 | 3,18 | 2,79 až 3,56 | 0 z 83 |
| pevnost pozic znaků | 80 % | 76 až 84 % | 66 % | 60 až 80 % | 5 z 83 |
| rozptyl délky slova | 1,54 | 1,46 až 1,70 | 2,87 | 1,91 až 4,75 | 1 z 83 |
| jednou z různých slov (síto) | 66 % | 63 až 70 % | 71 % | 62 až 79 % | 24 z 83 |
| různých slov na slovo textu | 19 % | 14 až 30 % | 36 % | 20 až 55 % | 22 z 83 |
| vazba přes mezeru (síto) | 0,239 bitu | 0,214 až 0,289 bitu | 0,108 bitu | 0,041 až 0,288 bitu | 7 z 83 |
| shoda koncovek sousedů † | 1,04krát | 0,98 až 1,10krát | 1,10krát | 0,91 až 1,53krát | 24 z 83 |
| šev uvnitř řádku | 247 mbit | 227 až 275 mbit | 73 mbit | 26 až 243 mbit | 3 z 83 |
| šev přes konec řádku | 5 mbit | −4 až 18 mbit | 72 mbit | 25 až 216 mbit | 2 z 83 |
| poslední znak proti slovu | 1,38krát | 0,96 až 1,83krát | 0,43krát | 0,20 až 1,00krát | 2 z 83 |
| délka nejčastějších slov | 0,95krát | 0,85 až 0,99krát | 0,58krát | 0,43 až 0,75krát | 1 z 83 |
| entropie slov | 8,91 | 8,17 až 9,51 | 10,31 | 9,05 až 11,85 | 13 z 83 |
| deset nejčastějších slov | 23 % | 17 až 27 % | 16 % | 7,0 až 25 % | 34 z 83 |
| `qok` po `-y` † | 59 % | 54 až 63 % | 0,0 % | 0,0 až 0,0 % | 0 z 83 |
| `ok` po `-n` † | 74 % | 64 až 86 % | 0,0 % | 0,0 až 2,9 % | 0 z 83 |
| `ch` s předponou † | 1,0 % | 0,9 až 1,2 % | 100 % | 100 až 100 % | 0 z 83 |
| opakované dvojice | 1,24krát | 1,02 až 1,68krát | 2,64krát | 1,83 až 12,47krát | 3 z 83 |
| návaznost slov | 0,005 bitu | −0,001 až 0,007 bitu | 0,227 bitu | 0,061 až 0,464 bitu | 0 z 83 |
| slovo ob jedno | 2,47krát | 1,68 až 2,86krát | 1,15krát | 0,53 až 4,12krát | 12 z 83 |
| shluky častých slov | 1,54krát | 1,07 až 1,89krát | 1,28krát | 1,10 až 1,71krát | 79 z 83 |
| obliba koncovek † | 169 mbit | 76 až 224 mbit | 13 mbit | 0 až 41 mbit | 0 z 83 |
| návaznost jader † | 0,003 bitu | 0,000 až 0,004 bitu | 0,326 bitu | 0,091 až 0,700 bitu | 0 z 83 |
| koncovka → další jádro † | 0,082 bitu | 0,070 až 0,087 bitu | 0,058 bitu | 0,000 až 0,178 bitu | 7 z 83 |
| čtyři nejčastější jádra † | 54 % | 38 až 67 % | 12 % | 3,9 až 18 % | 0 z 83 |
| různých slov | 1 732 | 1 257 až 2 682 | 3 211 | 1 807 až 4 917 | 22 z 83 |
| z nich jednou | 66 % | 63 až 70 % | 71 % | 62 až 79 % | 24 z 83 |
| jednou ze všech slov | 11 % | 5,2 až 21 % | 21 % | 9,7 až 35 % | 40 z 83 |
| jednou: začátek řádku | 2,43krát | 2,10 až 2,60krát | 1,06krát | 0,99 až 1,18krát | 0 z 83 |
| délka slova | 4,50 | 4,17 až 4,87 | 5,26 | 4,11 až 9,35 | 18 z 83 |
| rozptyl délky, celý text | 1,57 | 1,45 až 1,71 | 2,83 | 1,91 až 4,70 | 1 z 83 |
| slova mimo vzorec † | 28 % | 21 až 36 % | 88 % | 77 až 100 % | 0 z 83 |
| šev | 0,244 bitu | 0,221 až 0,277 bitu | 0,072 bitu | 0,026 až 0,242 bitu | 3 z 83 |
| vazba předního a zadního kusu † | 0,326 bitu | 0,157 až 0,482 bitu | 0,120 bitu | 0,000 až 0,302 bitu | 29 z 83 |
| vlastní opakovaná slova | 1,6 % | 0,0 až 9,9 % | 45 % | 14 až 96 % | 1 z 83 |
| slova vázaná na úsek | 1,10krát | 1,03 až 1,18krát | 1,48krát | 1,24 až 1,83krát | 1 z 83 |
| arch → zadní kus † | 0,123 bitu | 0,039 až 0,165 bitu | 0,041 bitu | 0,000 až 0,107 bitu | 41 z 83 |

## Slepený podle pořadí a znovu rozdělený

70 textů proti tabulce „opatrně rozdělený“. Měr v rozsahu B z 36: medián 2, devět textů z deseti mezi 0 a 6, nejvíc 10. Bez měr šitých na znaky rukopisu, z 25: medián 2, nejvíc 8.

| míra | rukopis B | rozsah B | texty: medián | 5 % až 95 % textů | textů v rozsahu |
|---|---|---|---|---|---|
| bity na znak | 1,79 | 1,70 až 1,94 | 3,11 | 2,70 až 3,34 | 0 z 70 |
| pevnost pozic znaků | 82 % | 76 až 86 % | 63 % | 59 až 80 % | 5 z 70 |
| rozptyl délky slova | 1,58 | 1,45 až 1,84 | 2,86 | 1,95 až 5,06 | 2 z 70 |
| jednou z různých slov (síto) | 61 % | 58 až 65 % | 67 % | 52 až 77 % | 13 z 70 |
| různých slov na slovo textu | 10 % | 7,7 až 16 % | 26 % | 13 až 49 % | 7 z 70 |
| vazba přes mezeru (síto) | 0,291 bitu | 0,219 až 0,435 bitu | 0,118 bitu | 0,039 až 0,312 bitu | 9 z 70 |
| shoda koncovek sousedů † | 0,99krát | 0,93 až 1,08krát | 1,09krát | 0,92 až 1,47krát | 29 z 70 |
| šev uvnitř řádku | 353 mbit | 294 až 426 mbit | 85 mbit | 26 až 238 mbit | 1 z 70 |
| šev přes konec řádku | 8 mbit | −24 až 28 mbit | 69 mbit | 27 až 229 mbit | 7 z 70 |
| poslední znak proti slovu | 1,17krát | 0,87 až 1,41krát | 0,39krát | 0,18 až 0,62krát | 1 z 70 |
| délka nejčastějších slov | 0,94krát | 0,86 až 0,99krát | 0,59krát | 0,45 až 0,75krát | 2 z 70 |
| entropie slov | 7,50 | 6,96 až 8,02 | 9,18 | 7,93 až 11,46 | 2 z 70 |
| deset nejčastějších slov | 34 % | 29 až 36 % | 24 % | 8,8 až 35 % | 8 z 70 |
| `qok` po `-y` † | 58 % | 53 až 62 % | 0,0 % | 0,0 až 0,0 % | 0 z 70 |
| `ok` po `-n` † | 74 % | 63 až 86 % | 0,0 % | 0,0 až 2,1 % | 0 z 70 |
| `ch` s předponou † | 0,9 % | 0,7 až 1,1 % | 100 % | 100 až 100 % | 0 z 70 |
| opakované dvojice | 1,13krát | 1,05 až 1,27krát | 1,82krát | 1,41 až 7,70krát | 2 z 70 |
| návaznost slov | 0,031 bitu | 0,006 až 0,044 bitu | 0,287 bitu | 0,090 až 0,613 bitu | 1 z 70 |
| slovo ob jedno | 2,27krát | 1,44 až 2,69krát | 0,94krát | 0,54 až 3,07krát | 8 z 70 |
| shluky častých slov | 1,34krát | 1,25 až 1,53krát | 1,26krát | 1,09 až 1,56krát | 35 z 70 |
| obliba koncovek † | 161 mbit | 81 až 200 mbit | 15 mbit | 0 až 38 mbit | 0 z 70 |
| návaznost jader † | 0,011 bitu | 0,003 až 0,015 bitu | 0,440 bitu | 0,132 až 0,814 bitu | 0 z 70 |
| koncovka → další jádro † | 0,116 bitu | 0,096 až 0,139 bitu | 0,080 bitu | 0,000 až 0,233 bitu | 10 z 70 |
| čtyři nejčastější jádra † | 70 % | 59 až 81 % | 18 % | 5,0 až 27 % | 0 z 70 |
| různých slov | 941 | 696 až 1 431 | 2 328 | 1 192 až 4 401 | 7 z 70 |
| z nich jednou | 61 % | 58 až 65 % | 67 % | 52 až 77 % | 13 z 70 |
| jednou ze všech slov | 4,9 % | 2,5 až 9,8 % | 15 % | 4,3 až 29 % | 15 z 70 |
| jednou: začátek řádku | 2,57krát | 1,96 až 2,87krát | 1,23krát | 1,02 až 1,48krát | 0 z 70 |
| délka slova | 3,71 | 3,50 až 3,94 | 4,63 | 3,51 až 9,42 | 6 z 70 |
| rozptyl délky, celý text | 1,63 | 1,44 až 1,84 | 2,85 | 1,94 až 5,07 | 2 z 70 |
| slova mimo vzorec † | 8,0 % | 6,3 až 10,0 % | 81 % | 66 až 99 % | 0 z 70 |
| šev | 0,352 bitu | 0,293 až 0,425 bitu | 0,084 bitu | 0,026 až 0,238 bitu | 1 z 70 |
| vazba předního a zadního kusu † | 0,724 bitu | 0,523 až 0,910 bitu | 0,196 bitu | 0,018 až 0,400 bitu | 1 z 70 |
| vlastní opakovaná slova | 1,0 % | 0,0 až 5,3 % | 26 % | 7,8 až 95 % | 1 z 70 |
| slova vázaná na úsek | 1,04krát | 0,90 až 1,11krát | 1,41krát | 1,16 až 1,82krát | 0 z 70 |
| arch → zadní kus † | 0,125 bitu | 0,062 až 0,157 bitu | 0,039 bitu | 0,010 až 0,107 bitu | 11 z 70 |

## Kontroly beze slov a bez pořadí

Největší text každé skupiny se slovy zamíchanými a se znaky zamíchanými uvnitř každého slova, stejnou cestou. Měr v rozsahu B (medián):

| kontrola | jak je | slepený | slepený a rozdělený |
|---|---|---|---|
| slova zamíchaná (74 textů) | 9 | 5 | 6 |
| znaky zamíchané ve slovech (73 textů) | 6 | 5 | 4 |
