# Referenční tabulky měr

Výsledky pro čtvrtý box [systému měření](../system.md): co naměří stejná sada měr na každé z 6 podob rukopisu. Proti těmhle číslům se zkoušejí stroje. Stránku vyrábí `scripts/metrics.py markdown` z `data/metrics/tables/`; ručně se neupravuje.

## Jak tabulky číst

Každý řádek je jedna míra, každá tabulka jedna skupina měr. Co která míra počítá podrobně, je v [seznamu měr](miry.md).

Stránka má dvě osy. **Korpus** říká, jak je text upravený (jak je psán, očištěný, opatrně nebo volně rozdělený, rozdělený na samostatná slova, bucket korpus); každý korpus má níž vlastní oddíl. **Sloupce** uvnitř oddílu říkají, která část rukopisu se měřila:

- **A, B:** dva „jazyky“ rukopisu, tedy dvě skupiny stránek, které se liší slovníkem a pravopisem (A píše hlavně ruka 1, B ruce 2 a 3). Měří se jen text odstavců, bez popisků.
- **Půlky B:** jazyk B rozdělený v půli na první a druhou část. Rozdíl mezi nimi ukazuje, jak moc míra kolísá uvnitř jednoho textu.
- **Ruce 1 / 2 / 3:** tři písaři, kteří napsali většinu textu.
- **Stroj musí být mezi:** rozsah, do kterého se musí vejít stroj, aby v té míře „seděl“. Bere se od nejnižší po nejvyšší hodnotu z B a jeho dvou půlek a na obě strany se rozšíří o jejich rozpětí, nejméně o 5 % hodnoty.
- **Jednotky:** procenta jsou podíly; bity a milibity říkají, kolik informace jedna věc nese o druhé (0 = nic); „krát“ je poměr proti náhodě nebo proti zamíchanému textu (1 = jako náhoda).

Příklad, šev v podobě „jak je psán“: poslední znak slova říká o prvním znaku dalšího slova 0,137 bitu v jazyce A a 0,244 bitu v jazyce B. Půlky B mají 0,239 bitu a 0,258 bitu, takže stroj sedí, když má 0,221 bitu až 0,277 bitu. Stroj bez švu (0 bitů) na té míře padá.

Druhý příklad, slova psaná jednou: v prvních 9 000 slovech B se 66 % různých slov vyskytne jen jednou; stroj musí mít 63 % až 70 %.

## Čtyři korpusy vedle sebe

Od 6. 10. 2026 je jich 6: 5. 10. přibyl rozdělený na samostatná slova a 6. 10. bucket korpus (nadpis zůstal kvůli odkazům, které na něj vedou). Jazyk B (text odstavců), každý sloupec jedna podoba rukopisu. Tady je vidět, co která úprava textu s mírou udělá. Podrobné tabulky s jazykem A, půlkami, rukama a rozsahem pro stroje jsou pod tím, pro každý korpus zvlášť.

### Znaky a slovo

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova | bucket korpus |
|---|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 1,89 | 1,84 | 1,79 | 1,82 | 1,82 | 1,85 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 80 % | 81 % | 82 % | 79 % | 81 % | 80 % |
| délka slova | průměrný počet znaků ve slově | 4,50 | 4,46 | 3,71 | 3,56 | 3,97 | 4,43 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,54 | 1,54 | 1,58 | 1,55 | 1,53 | 1,44 |
| rozptyl délky, celý text | totéž na celém textu | 1,57 | 1,58 | 1,63 | 1,60 | 1,59 | 1,47 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,95krát | 0,95krát | 0,94krát | 0,91krát | 0,92krát | 0,95krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 28 % | 27 % | 8,0 % | 1,7 % | 16 % | 25 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 54 % | 54 % | 70 % | 73 % | 62 % | 55 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,326 bitu | 0,341 bitu | 0,724 bitu | 0,722 bitu | 0,482 bitu | 0,319 bitu |

### Slovník

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova | bucket korpus |
|---|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 23 084 | 22 873 | 27 485 | 28 621 | 25 695 | 23 050 |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 1 732 | 1 595 | 941 | 794 | 906 | 1 418 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 66 % | 65 % | 61 % | 54 % | 54 % | 63 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 11 % | 9,8 % | 4,9 % | 3,2 % | 4,4 % | 8,0 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 66 % | 65 % | 61 % | 54 % | 54 % | 63 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 19 % | 18 % | 10 % | 8,8 % | 10 % | 16 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 8,91 | 8,72 | 7,50 | 7,38 | 7,94 | 8,57 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 23 % | 25 % | 34 % | 34 % | 26 % | 23 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |

### Šev mezi slovy

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova | bucket korpus |
|---|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,244 bitu | 0,242 bitu | 0,352 bitu | 0,408 bitu | 0,276 bitu | 0,268 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,239 bitu | 0,219 bitu | 0,291 bitu | 0,360 bitu | 0,230 bitu | 0,228 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 247 mbit | 244 mbit | 353 mbit | 410 mbit | 277 mbit | 269 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 5 mbit | 6 mbit | 8 mbit | 7 mbit | 7 mbit | 7 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,38krát | 1,30krát | 1,17krát | 1,12krát | 1,25krát | 1,39krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 59 % | 59 % | 58 % | 59 % | 58 % | 58 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 74 % | 74 % | 74 % | 74 % | 74 % | 74 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 1,0 % | 1,0 % | 0,9 % | 1,1 % | 0,8 % | 1,3 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,082 bitu | 0,085 bitu | 0,116 bitu | 0,112 bitu | 0,097 bitu | 0,092 bitu |

### Pořadí slov

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova | bucket korpus |
|---|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,005 bitu | 0,004 bitu | 0,031 bitu | 0,045 bitu | 0,022 bitu | 0,010 bitu |
| návaznost jader | totéž pro jádra slov | 0,003 bitu | 0,002 bitu | 0,011 bitu | 0,012 bitu | 0,007 bitu | 0,004 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,24krát | 1,19krát | 1,13krát | 1,13krát | 1,20krát | 1,21krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 2,47krát | 2,45krát | 2,27krát | 2,10krát | 2,42krát | 2,28krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,04krát | 1,04krát | 0,99krát | 0,95krát | 1,04krát | 1,02krát |

### Stránka a arch

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova | bucket korpus |
|---|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,54krát | 1,50krát | 1,34krát | 1,33krát | 1,46krát | 1,55krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 169 mbit | 168 mbit | 161 mbit | 159 mbit | 170 mbit | 178 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,123 bitu | 0,130 bitu | 0,125 bitu | 0,131 bitu | 0,122 bitu | 0,132 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 1,6 % | 1,6 % | 1,0 % | 0,0 % | 1,4 % | 1,6 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,10krát | 1,04krát | 1,04krát | 1,04krát | 1,03krát | 1,05krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 2,43krát | 2,11krát | 2,57krát | 2,50krát | 2,54krát | 1,96krát |

## Souvislý a kresbou přerušený text vedle sebe

Za kresbou uprostřed řádku písař začíná znovu jako na začátku řádku, takže stránka s kresbami má víc začátků a konců psaní. Tři vzorky to drží zvlášť: **B souvislý** jsou řádky bez kresby na stránkách receptů, čistého textu a lázní; **A nepřerušené** a **A přerušené** jsou řádky jazyka A bez kresby a s kresbou. Řádek zůstává řádkem, vzorek je jen výběr řádků. Vzorky jsou různě dlouhé (počet slov je v tabulce) a míry slovníku na délce závisí; srovnání na stejné délce je v [krajních korpusech](../../pozorovani/krajni_korpusy.md).

### Jak je psán

| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |
|---|---|---|---|---|---|---|---|
| bity na znak | 2,16 | 2,16 | 2,16 | 1,89 | 1,81 | 1,81 / 1,93 | 1,69 až 2,06 |
| pevnost pozic znaků | 77 % | 78 % | 77 % | 80 % | 81 % | 81 / 81 % | 76 až 85 % |
| délka slova | 4,01 | 4,06 | 3,88 | 4,50 | 4,54 | 4,48 / 4,63 | 4,26 až 4,86 |
| rozptyl délky slova | 1,48 | 1,51 | 1,52 | 1,54 | 1,53 | 1,53 / 1,62 | 1,45 až 1,71 |
| rozptyl délky, celý text | 1,52 | 1,51 | 1,52 | 1,57 | 1,58 | 1,55 / 1,62 | 1,47 až 1,70 |
| délka nejčastějších slov | 0,70krát | 0,69krát | 0,75krát | 0,95krát | 0,92krát | 0,95 / 0,89krát | 0,82 až 1,01krát |
| slova mimo vzorec | 23 % | 23 % | 23 % | 28 % | 29 % | 27 / 31 % | 22 až 36 % |
| čtyři nejčastější jádra | 45 % | 45 % | 47 % | 54 % | 54 % | 57 / 49 % | 40 až 66 % |
| vazba předního a zadního kusu | 0,345 bitu | 0,345 bitu | 0,332 bitu | 0,326 bitu | 0,314 bitu | 0,358 / 0,260 bitu | 0,161 až 0,456 bitu |
| slov ve vzorku | 11 231 | 7 774 | 3 457 | 23 084 | 18 633 | 10 684 / 7 949 | bez rozsahu |
| různých slov | 2 171 | 2 028 | 1 111 | 1 732 | 1 629 | 1 629 / 1 950 | 1 308 až 2 271 |
| z nich jednou | 68 % | 69 % | 69 % | 66 % | 65 % | 65 / 67 % | 62 až 70 % |
| jednou ze všech slov | 15 % | 18 % | 22 % | 11 % | 11 % | 13 / 16 % | 5,7 až 22 % |
| jednou z různých slov (síto) | 68 % | 69 % | 69 % | 66 % | 65 % | 65 / 67 % | 62 až 70 % |
| různých slov na slovo textu | 24 % | 26 % | 32 % | 19 % | 18 % | 18 / 25 % | 12 až 31 % |
| entropie slov | 9,11 | 9,04 | 8,55 | 8,91 | 8,91 | 8,51 / 8,92 | 8,07 až 9,37 |
| deset nejčastějších slov | 20 % | 19 % | 23 % | 23 % | 24 % | 25 / 21 % | 17 až 29 % |
| slova známá z B | 81 % | 81 % | 79 % | 100 % | 100 % | 100 / 100 % | bez rozsahu |
| šev | 0,137 bitu | 0,145 bitu | 0,122 bitu | 0,244 bitu | 0,255 bitu | 0,254 / 0,258 bitu | 0,241 až 0,270 bitu |
| vazba přes mezeru (síto) | 0,139 bitu | 0,144 bitu | 0,154 bitu | 0,239 bitu | 0,230 bitu | 0,230 / 0,266 bitu | 0,194 až 0,302 bitu |
| šev uvnitř řádku | 138 mbit | 147 mbit | 127 mbit | 247 mbit | 256 mbit | 258 / 260 mbit | 244 až 273 mbit |
| šev přes konec řádku | 2 mbit | −11 mbit | 39 mbit | 5 mbit | 12 mbit | 28 / −8 mbit | −45 až 65 mbit |
| poslední znak proti slovu | 1,28krát | 1,21krát | 1,50krát | 1,38krát | 1,41krát | 1,31 / 1,50krát | 1,12 až 1,70krát |
| `qok` po `-y` | 33 % | 36 % | 26 % | 59 % | 63 % | 67 / 57 % | 47 až 76 % |
| `ok` po `-n` | 57 % | 57 % | 59 % | 74 % | 73 % | 77 / 71 % | 64 až 84 % |
| `ch` s předponou | 1,5 % | 1,8 % | 1,0 % | 1,0 % | 1,0 % | 1,1 / 0,9 % | 0,8 až 1,2 % |
| koncovka → další jádro | 0,030 bitu | 0,030 bitu | −0,001 bitu | 0,082 bitu | 0,088 bitu | 0,082 / 0,085 bitu | 0,076 až 0,094 bitu |
| návaznost slov | 0,003 bitu | 0,002 bitu | 0,001 bitu | 0,005 bitu | 0,002 bitu | 0,002 / 0,004 bitu | 0,001 až 0,006 bitu |
| návaznost jader | 0,000 bitu | 0,001 bitu | 0,001 bitu | 0,003 bitu | 0,003 bitu | 0,002 / 0,003 bitu | 0,000 až 0,004 bitu |
| opakované dvojice | 1,31krát | 1,33krát | 1,27krát | 1,24krát | 1,28krát | 1,31 / 1,44krát | 1,11 až 1,60krát |
| slovo ob jedno | 1,86krát | 1,73krát | 2,24krát | 2,47krát | 2,30krát | 2,71 / 2,01krát | 1,31 až 3,41krát |
| shoda koncovek sousedů | 1,14krát | 1,16krát | 1,14krát | 1,04krát | 1,02krát | 1,00 / 1,05krát | 0,94 až 1,11krát |
| shluky častých slov | 1,43krát | 1,33krát | 1,50krát | 1,54krát | 1,61krát | 1,77 / 1,46krát | 1,14 až 2,09krát |
| obliba koncovek | 162 mbit | 184 mbit | 96 mbit | 169 mbit | 159 mbit | 163 / 120 mbit | 78 až 206 mbit |
| arch → zadní kus | 0,126 bitu | 0,120 bitu | 0,051 bitu | 0,123 bitu | 0,135 bitu | 0,136 / 0,081 bitu | 0,025 až 0,192 bitu |
| vlastní opakovaná slova | 4,8 % | 5,8 % | 5,3 % | 1,6 % | 1,4 % | 2,5 / 5,7 % | 0,0 až 9,9 % |
| slova vázaná na úsek | 1,17krát | 1,11krát | 1,15krát | 1,10krát | 1,07krát | 1,08 / 1,08krát | 1,02 až 1,14krát |
| jednou: začátek řádku | 1,83krát | 1,91krát | 1,54krát | 2,43krát | 2,43krát | 2,17 / 2,45krát | 1,90 až 2,73krát |

### Očištěný

| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |
|---|---|---|---|---|---|---|---|
| bity na znak | 2,09 | 2,10 | 2,10 | 1,84 | 1,77 | 1,77 / 1,89 | 1,66 až 2,01 |
| pevnost pozic znaků | 78 % | 79 % | 78 % | 81 % | 82 % | 82 / 81 % | 77 až 86 % |
| délka slova | 3,95 | 4,00 | 3,84 | 4,46 | 4,51 | 4,45 / 4,59 | 4,22 až 4,82 |
| rozptyl délky slova | 1,47 | 1,51 | 1,51 | 1,54 | 1,54 | 1,54 / 1,62 | 1,46 až 1,71 |
| rozptyl délky, celý text | 1,51 | 1,51 | 1,51 | 1,58 | 1,59 | 1,55 / 1,62 | 1,48 až 1,70 |
| délka nejčastějších slov | 0,71krát | 0,72krát | 0,77krát | 0,95krát | 0,93krát | 0,93 / 0,90krát | 0,86 až 0,98krát |
| slova mimo vzorec | 21 % | 21 % | 21 % | 27 % | 28 % | 26 / 30 % | 22 až 35 % |
| čtyři nejčastější jádra | 47 % | 46 % | 49 % | 54 % | 55 % | 59 / 50 % | 41 až 68 % |
| vazba předního a zadního kusu | 0,389 bitu | 0,393 bitu | 0,353 bitu | 0,341 bitu | 0,328 bitu | 0,377 / 0,270 bitu | 0,162 až 0,484 bitu |
| slov ve vzorku | 10 985 | 7 627 | 3 358 | 22 873 | 18 490 | 10 611 / 7 879 | bez rozsahu |
| různých slov | 1 974 | 1 821 | 994 | 1 595 | 1 530 | 1 530 / 1 797 | 1 263 až 2 064 |
| z nich jednou | 68 % | 68 % | 68 % | 65 % | 65 % | 65 / 67 % | 62 až 70 % |
| jednou ze všech slov | 14 % | 16 % | 20 % | 9,8 % | 10 % | 12 / 15 % | 5,6 až 20 % |
| jednou z různých slov (síto) | 68 % | 68 % | 68 % | 65 % | 65 % | 65 / 67 % | 62 až 70 % |
| různých slov na slovo textu | 22 % | 24 % | 30 % | 18 % | 17 % | 17 / 23 % | 11 až 29 % |
| entropie slov | 8,83 | 8,77 | 8,31 | 8,72 | 8,71 | 8,32 / 8,75 | 7,89 až 9,19 |
| deset nejčastějších slov | 22 % | 21 % | 25 % | 25 % | 26 % | 26 / 21 % | 17 až 31 % |
| slova známá z B | 83 % | 83 % | 82 % | 100 % | 100 % | 100 / 100 % | bez rozsahu |
| šev | 0,137 bitu | 0,146 bitu | 0,124 bitu | 0,242 bitu | 0,252 bitu | 0,252 / 0,257 bitu | 0,239 až 0,269 bitu |
| vazba přes mezeru (síto) | 0,132 bitu | 0,136 bitu | 0,138 bitu | 0,219 bitu | 0,216 bitu | 0,216 / 0,245 bitu | 0,187 až 0,274 bitu |
| šev uvnitř řádku | 139 mbit | 147 mbit | 124 mbit | 244 mbit | 253 mbit | 254 / 258 mbit | 240 až 270 mbit |
| šev přes konec řádku | 3 mbit | −5 mbit | 74 mbit | 6 mbit | 7 mbit | 26 / −16 mbit | −58 až 67 mbit |
| poslední znak proti slovu | 1,12krát | 1,09krát | 1,09krát | 1,30krát | 1,32krát | 1,25 / 1,44krát | 1,06 až 1,63krát |
| `qok` po `-y` | 33 % | 36 % | 26 % | 59 % | 63 % | 67 / 57 % | 47 až 77 % |
| `ok` po `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 64 až 84 % |
| `ch` s předponou | 1,4 % | 1,7 % | 0,9 % | 1,0 % | 0,9 % | 1,0 / 0,9 % | 0,9 až 1,0 % |
| koncovka → další jádro | 0,034 bitu | 0,039 bitu | 0,021 bitu | 0,085 bitu | 0,094 bitu | 0,093 / 0,097 bitu | 0,088 až 0,102 bitu |
| návaznost slov | 0,001 bitu | 0,002 bitu | 0,000 bitu | 0,004 bitu | 0,003 bitu | 0,003 / 0,004 bitu | 0,002 až 0,005 bitu |
| návaznost jader | 0,002 bitu | 0,001 bitu | 0,001 bitu | 0,002 bitu | 0,003 bitu | 0,001 / 0,003 bitu | −0,000 až 0,005 bitu |
| opakované dvojice | 1,25krát | 1,24krát | 1,18krát | 1,19krát | 1,22krát | 1,23 / 1,42krát | 1,02 až 1,61krát |
| slovo ob jedno | 1,73krát | 1,61krát | 1,97krát | 2,45krát | 2,25krát | 2,31 / 1,84krát | 1,36 až 2,79krát |
| shoda koncovek sousedů | 1,15krát | 1,17krát | 1,13krát | 1,04krát | 1,03krát | 1,02 / 1,06krát | 0,97 až 1,11krát |
| shluky častých slov | 1,47krát | 1,54krát | 1,61krát | 1,50krát | 1,51krát | 1,61 / 1,37krát | 1,13 až 1,84krát |
| obliba koncovek | 163 mbit | 185 mbit | 105 mbit | 168 mbit | 163 mbit | 166 / 114 mbit | 63 až 217 mbit |
| arch → zadní kus | 0,136 bitu | 0,129 bitu | 0,056 bitu | 0,130 bitu | 0,130 bitu | 0,137 / 0,088 bitu | 0,039 až 0,186 bitu |
| vlastní opakovaná slova | 3,3 % | 8,3 % | 8,1 % | 1,6 % | 1,5 % | 3,4 / 4,6 % | 0,0 až 7,7 % |
| slova vázaná na úsek | 1,11krát | 1,12krát | 1,12krát | 1,04krát | 1,16krát | 1,18 / 1,09krát | 1,00 až 1,27krát |
| jednou: začátek řádku | 1,59krát | 1,55krát | 1,30krát | 2,11krát | 2,00krát | 1,73 / 1,86krát | 1,45 až 2,27krát |

### Opatrně rozdělený

| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |
|---|---|---|---|---|---|---|---|
| bity na znak | 2,04 | 2,05 | 2,05 | 1,79 | 1,68 | 1,68 / 1,84 | 1,52 až 2,00 |
| pevnost pozic znaků | 79 % | 80 % | 79 % | 82 % | 84 % | 84 / 80 % | 76 až 88 % |
| délka slova | 3,46 | 3,50 | 3,37 | 3,71 | 3,73 | 3,71 / 3,74 | 3,53 až 3,93 |
| rozptyl délky slova | 1,35 | 1,41 | 1,40 | 1,58 | 1,60 | 1,60 / 1,72 | 1,48 až 1,84 |
| rozptyl délky, celý text | 1,41 | 1,41 | 1,40 | 1,63 | 1,66 | 1,62 / 1,71 | 1,52 až 1,81 |
| délka nejčastějších slov | 0,69krát | 0,69krát | 0,77krát | 0,94krát | 0,99krát | 0,97 / 0,95krát | 0,90 až 1,04krát |
| slova mimo vzorec | 8,2 % | 8,1 % | 8,5 % | 8,0 % | 7,6 % | 6,9 / 8,6 % | 5,2 až 10 % |
| čtyři nejčastější jádra | 56 % | 56 % | 57 % | 70 % | 71 % | 74 / 67 % | 60 až 81 % |
| vazba předního a zadního kusu | 0,621 bitu | 0,635 bitu | 0,569 bitu | 0,724 bitu | 0,722 bitu | 0,781 / 0,650 bitu | 0,518 až 0,913 bitu |
| slov ve vzorku | 12 553 | 8 732 | 3 821 | 27 485 | 22 385 | 12 710 / 9 675 | bez rozsahu |
| různých slov | 1 204 | 1 236 | 741 | 941 | 817 | 817 / 1 147 | 487 až 1 477 |
| z nich jednou | 60 % | 61 % | 58 % | 61 % | 59 % | 59 / 61 % | 56 až 64 % |
| jednou ze všech slov | 7,5 % | 8,7 % | 11 % | 4,9 % | 5,0 % | 5,8 / 7,4 % | 2,5 až 9,9 % |
| jednou z různých slov (síto) | 60 % | 61 % | 58 % | 61 % | 59 % | 59 / 61 % | 56 až 64 % |
| různých slov na slovo textu | 13 % | 14 % | 19 % | 10 % | 9,1 % | 9,1 / 13 % | 5,4 až 16 % |
| entropie slov | 7,96 | 7,92 | 7,64 | 7,50 | 7,44 | 7,23 / 7,53 | 6,85 až 7,91 |
| deset nejčastějších slov | 29 % | 28 % | 30 % | 34 % | 35 % | 35 / 32 % | 30 až 38 % |
| slova známá z B | 90 % | 90 % | 89 % | 100 % | 100 % | 100 / 100 % | bez rozsahu |
| šev | 0,189 bitu | 0,194 bitu | 0,190 bitu | 0,352 bitu | 0,372 bitu | 0,363 / 0,391 bitu | 0,335 až 0,419 bitu |
| vazba přes mezeru (síto) | 0,181 bitu | 0,181 bitu | 0,194 bitu | 0,291 bitu | 0,323 bitu | 0,323 / 0,370 bitu | 0,276 až 0,417 bitu |
| šev uvnitř řádku | 191 mbit | 195 mbit | 191 mbit | 353 mbit | 373 mbit | 366 / 391 mbit | 340 až 417 mbit |
| šev přes konec řádku | 2 mbit | −11 mbit | 77 mbit | 8 mbit | 8 mbit | 29 / −14 mbit | −57 až 72 mbit |
| poslední znak proti slovu | 1,15krát | 1,06krát | 1,08krát | 1,17krát | 1,17krát | 1,12 / 1,22krát | 1,01 až 1,32krát |
| `qok` po `-y` | 32 % | 35 % | 25 % | 58 % | 62 % | 66 / 56 % | 46 až 75 % |
| `ok` po `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 63 až 84 % |
| `ch` s předponou | 1,4 % | 1,6 % | 1,1 % | 0,9 % | 0,8 % | 0,9 / 0,8 % | 0,7 až 0,9 % |
| koncovka → další jádro | 0,057 bitu | 0,066 bitu | 0,038 bitu | 0,116 bitu | 0,121 bitu | 0,118 / 0,136 bitu | 0,101 až 0,153 bitu |
| návaznost slov | 0,005 bitu | 0,007 bitu | 0,002 bitu | 0,031 bitu | 0,031 bitu | 0,024 / 0,025 bitu | 0,018 až 0,037 bitu |
| návaznost jader | 0,004 bitu | 0,003 bitu | 0,001 bitu | 0,011 bitu | 0,010 bitu | 0,008 / 0,008 bitu | 0,006 až 0,012 bitu |
| opakované dvojice | 1,18krát | 1,20krát | 1,25krát | 1,13krát | 1,13krát | 1,16 / 1,23krát | 1,03 až 1,32krát |
| slovo ob jedno | 1,85krát | 1,99krát | 1,88krát | 2,27krát | 1,95krát | 1,96 / 1,73krát | 1,50 až 2,20krát |
| shoda koncovek sousedů | 1,10krát | 1,12krát | 1,09krát | 0,99krát | 0,96krát | 0,93 / 1,00krát | 0,86 až 1,08krát |
| shluky častých slov | 1,44krát | 1,64krát | 1,68krát | 1,34krát | 1,40krát | 1,49 / 1,37krát | 1,25 až 1,62krát |
| obliba koncovek | 179 mbit | 198 mbit | 98 mbit | 161 mbit | 156 mbit | 151 / 131 mbit | 107 až 180 mbit |
| arch → zadní kus | 0,137 bitu | 0,134 bitu | 0,067 bitu | 0,125 bitu | 0,127 bitu | 0,129 / 0,099 bitu | 0,069 až 0,159 bitu |
| vlastní opakovaná slova | 0,7 % | 1,0 % | 4,8 % | 1,0 % | 1,2 % | 0,7 / 2,8 % | 0,0 až 4,9 % |
| slova vázaná na úsek | 1,16krát | 1,18krát | 1,25krát | 1,04krát | 1,06krát | 0,98 / 1,17krát | 0,79 až 1,36krát |
| jednou: začátek řádku | 1,84krát | 1,67krát | 1,72krát | 2,57krát | 2,58krát | 2,14 / 2,22krát | 1,71 až 3,01krát |

### Volně rozdělený

| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |
|---|---|---|---|---|---|---|---|
| bity na znak | 2,06 | 2,08 | 2,09 | 1,82 | 1,69 | 1,69 / 1,86 | 1,51 až 2,04 |
| pevnost pozic znaků | 78 % | 79 % | 78 % | 79 % | 82 % | 82 / 78 % | 74 až 86 % |
| délka slova | 3,31 | 3,35 | 3,23 | 3,56 | 3,59 | 3,59 / 3,60 | 3,41 až 3,78 |
| rozptyl délky slova | 1,35 | 1,41 | 1,39 | 1,55 | 1,59 | 1,59 / 1,67 | 1,51 až 1,75 |
| rozptyl délky, celý text | 1,40 | 1,41 | 1,39 | 1,60 | 1,63 | 1,60 / 1,67 | 1,52 až 1,75 |
| délka nejčastějších slov | 0,75krát | 0,70krát | 0,76krát | 0,91krát | 0,95krát | 0,98 / 0,94krát | 0,90 až 1,02krát |
| slova mimo vzorec | 1,4 % | 1,3 % | 1,5 % | 1,7 % | 1,8 % | 1,6 / 2,1 % | 1,0 až 2,7 % |
| čtyři nejčastější jádra | 59 % | 59 % | 61 % | 73 % | 74 % | 76 / 70 % | 64 až 82 % |
| vazba předního a zadního kusu | 0,582 bitu | 0,600 bitu | 0,519 bitu | 0,722 bitu | 0,721 bitu | 0,777 / 0,649 bitu | 0,520 až 0,906 bitu |
| slov ve vzorku | 13 104 | 9 116 | 3 988 | 28 621 | 23 225 | 13 163 / 10 062 | bez rozsahu |
| různých slov | 989 | 1 059 | 669 | 794 | 700 | 700 / 943 | 457 až 1 186 |
| z nich jednou | 50 % | 53 % | 49 % | 54 % | 55 % | 55 / 53 % | 50 až 58 % |
| jednou ze všech slov | 4,9 % | 6,1 % | 8,2 % | 3,2 % | 3,4 % | 4,0 / 5,3 % | 1,6 až 7,1 % |
| jednou z různých slov (síto) | 50 % | 53 % | 49 % | 54 % | 55 % | 55 / 53 % | 50 až 58 % |
| různých slov na slovo textu | 11 % | 12 % | 17 % | 8,8 % | 7,8 % | 7,8 / 10 % | 5,1 až 13 % |
| entropie slov | 7,85 | 7,83 | 7,58 | 7,38 | 7,33 | 7,16 / 7,46 | 6,79 až 7,82 |
| deset nejčastějších slov | 28 % | 27 % | 30 % | 34 % | 35 % | 35 / 31 % | 28 až 38 % |
| slova známá z B | 93 % | 93 % | 93 % | 100 % | 100 % | 100 / 100 % | bez rozsahu |
| šev | 0,264 bitu | 0,275 bitu | 0,254 bitu | 0,408 bitu | 0,425 bitu | 0,416 / 0,458 bitu | 0,374 až 0,499 bitu |
| vazba přes mezeru (síto) | 0,250 bitu | 0,249 bitu | 0,254 bitu | 0,360 bitu | 0,378 bitu | 0,378 / 0,428 bitu | 0,327 až 0,478 bitu |
| šev uvnitř řádku | 266 mbit | 275 mbit | 253 mbit | 410 mbit | 427 mbit | 417 / 458 mbit | 376 až 500 mbit |
| šev přes konec řádku | 5 mbit | −11 mbit | 69 mbit | 7 mbit | 8 mbit | 30 / −15 mbit | −60 až 75 mbit |
| poslední znak proti slovu | 1,33krát | 1,25krát | 1,43krát | 1,12krát | 1,10krát | 1,03 / 1,20krát | 0,85 až 1,38krát |
| `qok` po `-y` | 33 % | 36 % | 26 % | 59 % | 63 % | 67 / 57 % | 47 až 76 % |
| `ok` po `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 64 až 84 % |
| `ch` s předponou | 2,6 % | 2,6 % | 2,7 % | 1,1 % | 1,0 % | 1,0 / 1,1 % | 0,9 až 1,2 % |
| koncovka → další jádro | 0,064 bitu | 0,067 bitu | 0,047 bitu | 0,112 bitu | 0,121 bitu | 0,123 / 0,124 bitu | 0,115 až 0,130 bitu |
| návaznost slov | 0,007 bitu | 0,009 bitu | 0,003 bitu | 0,045 bitu | 0,052 bitu | 0,040 / 0,034 bitu | 0,017 až 0,069 bitu |
| návaznost jader | 0,003 bitu | 0,003 bitu | 0,000 bitu | 0,012 bitu | 0,012 bitu | 0,012 / 0,011 bitu | 0,009 až 0,014 bitu |
| opakované dvojice | 1,21krát | 1,22krát | 1,25krát | 1,13krát | 1,15krát | 1,17 / 1,27krát | 1,02 až 1,40krát |
| slovo ob jedno | 2,01krát | 1,91krát | 1,93krát | 2,10krát | 2,01krát | 1,96 / 1,93krát | 1,83 až 2,11krát |
| shoda koncovek sousedů | 1,06krát | 1,09krát | 1,08krát | 0,95krát | 0,91krát | 0,89 / 0,96krát | 0,83 až 1,02krát |
| shluky častých slov | 1,59krát | 1,71krát | 1,41krát | 1,33krát | 1,47krát | 1,58 / 1,37krát | 1,16 až 1,79krát |
| obliba koncovek | 169 mbit | 186 mbit | 102 mbit | 159 mbit | 150 mbit | 148 / 122 mbit | 94 až 178 mbit |
| arch → zadní kus | 0,138 bitu | 0,139 bitu | 0,061 bitu | 0,131 bitu | 0,132 bitu | 0,135 / 0,092 bitu | 0,049 až 0,178 bitu |
| vlastní opakovaná slova | 2,1 % | 1,0 % | 2,3 % | 0,0 % | 0,0 % | 0,7 / 0,9 % | 0,0 až 1,8 % |
| slova vázaná na úsek | 1,16krát | 1,12krát | 1,13krát | 1,04krát | 1,05krát | 1,00 / 1,15krát | 0,86 až 1,29krát |
| jednou: začátek řádku | 1,51krát | 1,42krát | 1,27krát | 2,50krát | 2,52krát | 2,15 / 2,62krát | 1,67 až 3,10krát |

### Rozdělený na samostatná slova

| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |
|---|---|---|---|---|---|---|---|
| bity na znak | 2,03 | 2,05 | 2,05 | 1,82 | 1,73 | 1,73 / 1,87 | 1,60 až 2,00 |
| pevnost pozic znaků | 79 % | 80 % | 79 % | 81 % | 83 % | 83 / 81 % | 77 až 87 % |
| délka slova | 3,50 | 3,55 | 3,40 | 3,97 | 4,01 | 3,99 / 4,03 | 3,79 až 4,23 |
| rozptyl délky slova | 1,38 | 1,43 | 1,42 | 1,53 | 1,53 | 1,53 / 1,66 | 1,40 až 1,79 |
| rozptyl délky, celý text | 1,43 | 1,43 | 1,42 | 1,59 | 1,61 | 1,56 / 1,66 | 1,46 až 1,76 |
| délka nejčastějších slov | 0,70krát | 0,72krát | 0,68krát | 0,92krát | 0,99krát | 0,95 / 0,87krát | 0,75 až 1,10krát |
| slova mimo vzorec | 10,0 % | 10,0 % | 9,9 % | 16 % | 16 % | 15 / 17 % | 13 až 19 % |
| čtyři nejčastější jádra | 54 % | 53 % | 56 % | 62 % | 62 % | 65 / 58 % | 51 až 72 % |
| vazba předního a zadního kusu | 0,509 bitu | 0,525 bitu | 0,464 bitu | 0,482 bitu | 0,471 bitu | 0,512 / 0,418 bitu | 0,325 až 0,606 bitu |
| slov ve vzorku | 12 398 | 8 606 | 3 792 | 25 695 | 20 803 | 11 827 / 8 976 | bez rozsahu |
| různých slov | 1 100 | 1 153 | 696 | 906 | 819 | 819 / 1 105 | 533 až 1 391 |
| z nich jednou | 55 % | 58 % | 55 % | 54 % | 51 % | 51 / 57 % | 46 až 62 % |
| jednou ze všech slov | 6,3 % | 7,7 % | 10 % | 4,4 % | 4,6 % | 5,2 / 7,0 % | 2,3 až 9,3 % |
| jednou z různých slov (síto) | 55 % | 58 % | 55 % | 54 % | 51 % | 51 / 57 % | 46 až 62 % |
| různých slov na slovo textu | 12 % | 13 % | 18 % | 10 % | 9,1 % | 9,1 / 12 % | 5,9 až 16 % |
| entropie slov | 8,06 | 8,04 | 7,74 | 7,94 | 7,98 | 7,71 / 8,02 | 7,31 až 8,42 |
| deset nejčastějších slov | 25 % | 24 % | 27 % | 26 % | 26 % | 26 / 23 % | 20 až 30 % |
| slova známá z B | 92 % | 92 % | 91 % | 100 % | 100 % | 100 / 100 % | bez rozsahu |
| šev | 0,158 bitu | 0,164 bitu | 0,151 bitu | 0,276 bitu | 0,290 bitu | 0,285 / 0,305 bitu | 0,266 až 0,324 bitu |
| vazba přes mezeru (síto) | 0,153 bitu | 0,153 bitu | 0,161 bitu | 0,230 bitu | 0,249 bitu | 0,249 / 0,287 bitu | 0,212 až 0,324 bitu |
| šev uvnitř řádku | 159 mbit | 165 mbit | 152 mbit | 277 mbit | 291 mbit | 287 / 304 mbit | 270 až 322 mbit |
| šev přes konec řádku | 4 mbit | −13 mbit | 69 mbit | 7 mbit | 10 mbit | 28 / −16 mbit | −60 až 73 mbit |
| poslední znak proti slovu | 1,10krát | 1,07krát | 1,02krát | 1,25krát | 1,26krát | 1,21 / 1,29krát | 1,12 až 1,38krát |
| `qok` po `-y` | 31 % | 34 % | 24 % | 58 % | 62 % | 65 / 56 % | 46 až 75 % |
| `ok` po `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 63 až 84 % |
| `ch` s předponou | 1,2 % | 1,4 % | 0,9 % | 0,8 % | 0,8 % | 0,9 / 0,7 % | 0,6 až 1,0 % |
| koncovka → další jádro | 0,057 bitu | 0,059 bitu | 0,036 bitu | 0,097 bitu | 0,103 bitu | 0,103 / 0,110 bitu | 0,096 až 0,116 bitu |
| návaznost slov | 0,006 bitu | 0,009 bitu | 0,007 bitu | 0,022 bitu | 0,021 bitu | 0,014 / 0,015 bitu | 0,007 až 0,028 bitu |
| návaznost jader | 0,004 bitu | 0,003 bitu | 0,001 bitu | 0,007 bitu | 0,008 bitu | 0,005 / 0,006 bitu | 0,001 až 0,012 bitu |
| opakované dvojice | 1,21krát | 1,22krát | 1,27krát | 1,20krát | 1,21krát | 1,25 / 1,39krát | 1,03 až 1,56krát |
| slovo ob jedno | 1,74krát | 1,94krát | 2,00krát | 2,42krát | 2,17krát | 2,32 / 2,24krát | 2,03 až 2,46krát |
| shoda koncovek sousedů | 1,13krát | 1,14krát | 1,11krát | 1,04krát | 1,02krát | 1,00 / 1,07krát | 0,94 až 1,14krát |
| shluky častých slov | 1,54krát | 1,64krát | 1,65krát | 1,46krát | 1,54krát | 1,61 / 1,42krát | 1,23 až 1,80krát |
| obliba koncovek | 184 mbit | 194 mbit | 96 mbit | 170 mbit | 159 mbit | 162 / 120 mbit | 78 až 205 mbit |
| arch → zadní kus | 0,137 bitu | 0,133 bitu | 0,062 bitu | 0,122 bitu | 0,130 bitu | 0,130 / 0,082 bitu | 0,034 až 0,178 bitu |
| vlastní opakovaná slova | 2,2 % | 3,2 % | 0,0 % | 1,4 % | 0,9 % | 1,5 / 3,0 % | 0,0 až 5,2 % |
| slova vázaná na úsek | 1,12krát | 1,22krát | 1,21krát | 1,03krát | 1,02krát | 1,04 / 1,04krát | 0,97 až 1,09krát |
| jednou: začátek řádku | 1,77krát | 1,66krát | 1,44krát | 2,54krát | 2,40krát | 2,03 / 2,30krát | 1,65 až 2,78krát |

### Bucket korpus

| míra | A | A nepřerušené | A přerušené | B | B souvislý | půlky B souvislého | rozsah ze souvislého B |
|---|---|---|---|---|---|---|---|
| bity na znak | 2,11 | 2,12 | 2,13 | 1,85 | 1,80 | 1,80 / 1,92 | 1,68 až 2,04 |
| pevnost pozic znaků | 77 % | 78 % | 77 % | 80 % | 80 % | 80 / 80 % | 76 až 85 % |
| délka slova | 3,90 | 3,95 | 3,79 | 4,43 | 4,49 | 4,47 / 4,52 | 4,25 až 4,74 |
| rozptyl délky slova | 1,33 | 1,36 | 1,38 | 1,44 | 1,43 | 1,43 / 1,51 | 1,35 až 1,59 |
| rozptyl délky, celý text | 1,37 | 1,36 | 1,38 | 1,47 | 1,48 | 1,45 / 1,51 | 1,37 až 1,58 |
| délka nejčastějších slov | 0,77krát | 0,79krát | 0,75krát | 0,95krát | 0,95krát | 0,92 / 0,95krát | 0,87 až 1,00krát |
| slova mimo vzorec | 17 % | 17 % | 17 % | 25 % | 26 % | 25 / 27 % | 23 až 29 % |
| čtyři nejčastější jádra | 51 % | 50 % | 53 % | 55 % | 55 % | 59 / 51 % | 43 až 67 % |
| vazba předního a zadního kusu | 0,302 bitu | 0,319 bitu | 0,254 bitu | 0,319 bitu | 0,306 bitu | 0,341 / 0,264 bitu | 0,187 až 0,418 bitu |
| slov ve vzorku | 11 133 | 7 736 | 3 397 | 23 050 | 18 574 | 10 557 / 8 017 | bez rozsahu |
| různých slov | 1 645 | 1 558 | 918 | 1 418 | 1 394 | 1 394 / 1 543 | 1 245 až 1 692 |
| z nich jednou | 62 % | 65 % | 65 % | 63 % | 62 % | 62 / 63 % | 59 až 66 % |
| jednou ze všech slov | 11 % | 13 % | 18 % | 8,0 % | 8,5 % | 9,9 / 12 % | 4,8 až 16 % |
| jednou z různých slov (síto) | 62 % | 65 % | 65 % | 63 % | 62 % | 62 / 63 % | 59 až 66 % |
| různých slov na slovo textu | 18 % | 20 % | 27 % | 16 % | 15 % | 15 / 19 % | 12 až 23 % |
| entropie slov | 8,60 | 8,52 | 8,19 | 8,57 | 8,59 | 8,27 / 8,58 | 7,84 až 9,02 |
| deset nejčastějších slov | 23 % | 23 % | 26 % | 23 % | 24 % | 24 / 22 % | 19 až 27 % |
| slova známá z B | 86 % | 87 % | 85 % | 100 % | 100 % | 100 / 100 % | bez rozsahu |
| šev | 0,146 bitu | 0,148 bitu | 0,148 bitu | 0,268 bitu | 0,283 bitu | 0,274 / 0,300 bitu | 0,248 až 0,326 bitu |
| vazba přes mezeru (síto) | 0,142 bitu | 0,138 bitu | 0,162 bitu | 0,228 bitu | 0,237 bitu | 0,237 / 0,282 bitu | 0,193 až 0,326 bitu |
| šev uvnitř řádku | 147 mbit | 147 mbit | 151 mbit | 269 mbit | 284 mbit | 277 / 300 mbit | 253 až 324 mbit |
| šev přes konec řádku | 5 mbit | −8 mbit | 77 mbit | 7 mbit | 8 mbit | 27 / −12 mbit | −50 až 66 mbit |
| poslední znak proti slovu | 1,31krát | 1,27krát | 1,32krát | 1,39krát | 1,40krát | 1,31 / 1,50krát | 1,12 až 1,69krát |
| `qok` po `-y` | 33 % | 36 % | 25 % | 58 % | 62 % | 66 / 56 % | 47 až 75 % |
| `ok` po `-n` | 58 % | 56 % | 62 % | 74 % | 73 % | 77 / 70 % | 64 až 84 % |
| `ch` s předponou | 2,3 % | 2,5 % | 1,8 % | 1,3 % | 1,3 % | 1,1 / 1,5 % | 0,8 až 1,9 % |
| koncovka → další jádro | 0,051 bitu | 0,053 bitu | 0,028 bitu | 0,092 bitu | 0,095 bitu | 0,088 / 0,111 bitu | 0,065 až 0,134 bitu |
| návaznost slov | 0,003 bitu | 0,006 bitu | 0,003 bitu | 0,010 bitu | 0,010 bitu | 0,009 / 0,004 bitu | −0,002 až 0,015 bitu |
| návaznost jader | 0,002 bitu | 0,001 bitu | 0,000 bitu | 0,004 bitu | 0,003 bitu | 0,001 / 0,002 bitu | −0,001 až 0,005 bitu |
| opakované dvojice | 1,25krát | 1,25krát | 1,29krát | 1,21krát | 1,25krát | 1,27 / 1,38krát | 1,12 až 1,52krát |
| slovo ob jedno | 2,04krát | 1,86krát | 1,71krát | 2,28krát | 2,25krát | 2,21 / 1,82krát | 1,40 až 2,68krát |
| shoda koncovek sousedů | 1,12krát | 1,13krát | 1,12krát | 1,02krát | 1,01krát | 0,99 / 1,04krát | 0,94 až 1,09krát |
| shluky častých slov | 1,56krát | 1,55krát | 1,52krát | 1,55krát | 1,70krát | 1,87 / 1,41krát | 0,96 až 2,32krát |
| obliba koncovek | 176 mbit | 187 mbit | 89 mbit | 178 mbit | 174 mbit | 174 / 132 mbit | 90 až 216 mbit |
| arch → zadní kus | 0,133 bitu | 0,122 bitu | 0,056 bitu | 0,132 bitu | 0,137 bitu | 0,147 / 0,094 bitu | 0,040 až 0,200 bitu |
| vlastní opakovaná slova | 3,3 % | 3,5 % | 8,1 % | 1,6 % | 1,5 % | 4,3 / 2,2 % | 0,0 až 7,1 % |
| slova vázaná na úsek | 1,19krát | 1,14krát | 1,29krát | 1,05krát | 1,09krát | 1,09 / 1,05krát | 0,99 až 1,15krát |
| jednou: začátek řádku | 1,37krát | 1,42krát | 1,27krát | 1,96krát | 1,97krát | 1,73 / 1,87krát | 1,49 až 2,21krát |

## Jen hutný text

Hutný text jsou řádky odstavců, které nepřerušuje kresba, na všech stránkách (souvislý B výš bere jen recepty, stránky s textem a lázně). Vzorek je výběr řádků, podoba textu se nemění; hutné A je sloupec „A nepřerušené“ v tabulkách výš. Vzorky jsou různě dlouhé (počet slov je v tabulce) a míry slovníku na délce závisí.

### Jak je psán

| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |
|---|---|---|---|---|
| bity na znak | 1,89 | 1,85 | 2,15 / 1,83 / 1,96 | 2,15 / 1,84 / 1,96 |
| pevnost pozic znaků | 80 % | 81 % | 77 / 81 / 80 % | 78 / 81 / 80 % |
| délka slova | 4,50 | 4,52 | 3,98 / 4,36 / 4,60 | 4,02 / 4,39 / 4,61 |
| rozptyl délky slova | 1,54 | 1,53 | 1,48 / 1,53 / 1,59 | 1,50 / 1,53 / 1,59 |
| rozptyl délky, celý text | 1,57 | 1,58 | 1,51 / 1,53 / 1,60 | 1,50 / 1,53 / 1,60 |
| délka nejčastějších slov | 0,95krát | 0,96krát | 0,72 / 0,94 / 0,86krát | 0,71 / 0,93 / 0,86krát |
| slova mimo vzorec | 28 % | 28 % | 22 / 25 / 31 % | 22 / 25 / 31 % |
| čtyři nejčastější jádra | 54 % | 53 % | 46 / 59 / 49 % | 45 / 59 / 49 % |
| vazba předního a zadního kusu | 0,326 bitu | 0,321 bitu | 0,353 / 0,394 / 0,267 bitu | 0,359 / 0,394 / 0,265 bitu |
| slov ve vzorku | 23 084 | 21 404 | 10 481 / 10 806 / 11 703 | 7 024 / 9 574 / 11 520 |
| různých slov | 1 732 | 1 695 | 2 112 / 1 603 / 2 179 | 1 818 / 1 642 / 2 188 |
| z nich jednou | 66 % | 65 % | 67 / 65 / 66 % | 68 / 65 / 66 % |
| jednou ze všech slov | 11 % | 11 % | 15 / 11 / 15 % | 18 / 12 / 15 % |
| jednou z různých slov (síto) | 66 % | 65 % | 67 / 65 / 66 % | 68 / 65 / 66 % |
| různých slov na slovo textu | 19 % | 19 % | 23 / 18 / 24 % | 26 / 18 / 24 % |
| entropie slov | 8,91 | 8,97 | 9,00 / 8,40 / 9,15 | 8,89 / 8,35 / 9,14 |
| deset nejčastějších slov | 23 % | 24 % | 21 / 25 / 20 % | 21 / 25 / 20 % |
| slova známá z B | 100 % | 100 % | 81 / 100 / 99 % | 81 / 100 / 99 % |
| šev | 0,244 bitu | 0,247 bitu | 0,139 / 0,259 / 0,239 bitu | 0,147 / 0,259 / 0,240 bitu |
| vazba přes mezeru (síto) | 0,239 bitu | 0,234 bitu | 0,137 / 0,246 / 0,249 bitu | 0,145 / 0,236 / 0,250 bitu |
| šev uvnitř řádku | 247 mbit | 249 mbit | 139 / 262 / 239 mbit | 149 / 263 / 240 mbit |
| šev přes konec řádku | 5 mbit | 6 mbit | 1 / 6 / 3 mbit | −13 / 12 / 1 mbit |
| poslední znak proti slovu | 1,38krát | 1,39krát | 1,30 / 1,23 / 1,48krát | 1,25 / 1,25 / 1,45krát |
| `qok` po `-y` | 59 % | 60 % | 32 / 62 / 55 % | 35 / 64 / 55 % |
| `ok` po `-n` | 74 % | 74 % | 56 / 78 / 73 % | 55 / 77 / 73 % |
| `ch` s předponou | 1,0 % | 1,0 % | 1,6 / 0,9 / 1,2 % | 1,8 / 0,8 / 1,2 % |
| koncovka → další jádro | 0,082 bitu | 0,082 bitu | 0,028 / 0,079 / 0,069 bitu | 0,035 / 0,074 / 0,069 bitu |
| návaznost slov | 0,005 bitu | 0,005 bitu | 0,002 / 0,003 / 0,002 bitu | 0,002 / 0,002 / 0,001 bitu |
| návaznost jader | 0,003 bitu | 0,004 bitu | 0,000 / 0,001 / 0,001 bitu | 0,000 / 0,002 / 0,002 bitu |
| opakované dvojice | 1,24krát | 1,24krát | 1,29 / 1,25 / 1,39krát | 1,29 / 1,26 / 1,39krát |
| slovo ob jedno | 2,47krát | 2,27krát | 2,01 / 2,32 / 2,28krát | 1,46 / 2,22 / 2,21krát |
| shoda koncovek sousedů | 1,04krát | 1,03krát | 1,14 / 1,02 / 1,06krát | 1,14 / 1,01 / 1,07krát |
| shluky častých slov | 1,54krát | 1,59krát | 1,44 / 1,70 / 1,40krát | 1,38 / 1,72 / 1,39krát |
| obliba koncovek | 169 mbit | 171 mbit | 149 / 172 / 150 mbit | 153 / 159 / 148 mbit |
| arch → zadní kus | 0,123 bitu | 0,126 bitu | 0,095 / 0,121 / 0,114 bitu | 0,077 / 0,116 / 0,115 bitu |
| vlastní opakovaná slova | 1,6 % | 0,8 % | 5,2 / 5,0 / 3,1 % | 6,4 / 5,7 / 3,1 % |
| slova vázaná na úsek | 1,10krát | 1,06krát | 1,12 / 1,11 / 1,12krát | 1,16 / 1,09 / 1,09krát |
| jednou: začátek řádku | 2,43krát | 2,45krát | 1,85 / 2,33 / 2,35krát | 1,91 / 2,29 / 2,40krát |

### Očištěný

| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |
|---|---|---|---|---|
| bity na znak | 1,84 | 1,81 | 2,08 / 1,78 / 1,92 | 2,08 / 1,79 / 1,92 |
| pevnost pozic znaků | 81 % | 81 % | 78 / 81 / 81 % | 79 / 81 / 81 % |
| délka slova | 4,46 | 4,48 | 3,92 / 4,33 / 4,57 | 3,96 / 4,36 / 4,57 |
| rozptyl délky slova | 1,54 | 1,54 | 1,48 / 1,53 / 1,59 | 1,50 / 1,53 / 1,59 |
| rozptyl délky, celý text | 1,58 | 1,58 | 1,50 / 1,53 / 1,60 | 1,50 / 1,53 / 1,60 |
| délka nejčastějších slov | 0,95krát | 0,97krát | 0,73 / 0,95 / 0,86krát | 0,73 / 0,94 / 0,86krát |
| slova mimo vzorec | 27 % | 28 % | 20 / 24 / 30 % | 20 / 25 / 30 % |
| čtyři nejčastější jádra | 54 % | 54 % | 47 / 60 / 49 % | 46 / 60 / 49 % |
| vazba předního a zadního kusu | 0,341 bitu | 0,336 bitu | 0,397 / 0,416 / 0,280 bitu | 0,409 / 0,413 / 0,277 bitu |
| slov ve vzorku | 22 873 | 21 218 | 10 246 / 10 711 / 11 591 | 6 888 / 9 495 / 11 411 |
| různých slov | 1 595 | 1 566 | 1 929 / 1 467 / 2 027 | 1 623 / 1 514 / 2 039 |
| z nich jednou | 65 % | 65 % | 67 / 64 / 66 % | 67 / 64 / 66 % |
| jednou ze všech slov | 9,8 % | 10 % | 14 / 10 / 14 % | 16 / 11 / 14 % |
| jednou z různých slov (síto) | 65 % | 65 % | 67 / 64 / 66 % | 67 / 64 / 66 % |
| různých slov na slovo textu | 18 % | 17 % | 21 / 16 / 23 % | 24 / 17 / 23 % |
| entropie slov | 8,72 | 8,77 | 8,72 / 8,20 / 8,96 | 8,61 / 8,14 / 8,95 |
| deset nejčastějších slov | 25 % | 25 % | 23 / 27 / 21 % | 23 / 27 / 21 % |
| slova známá z B | 100 % | 100 % | 83 / 100 / 99 % | 84 / 100 / 99 % |
| šev | 0,242 bitu | 0,245 bitu | 0,139 / 0,257 / 0,235 bitu | 0,147 / 0,255 / 0,235 bitu |
| vazba přes mezeru (síto) | 0,219 bitu | 0,217 bitu | 0,127 / 0,227 / 0,227 bitu | 0,138 / 0,221 / 0,228 bitu |
| šev uvnitř řádku | 244 mbit | 246 mbit | 140 / 260 / 236 mbit | 149 / 259 / 236 mbit |
| šev přes konec řádku | 6 mbit | 7 mbit | 1 / 4 / −4 mbit | −10 / 5 / −2 mbit |
| poslední znak proti slovu | 1,30krát | 1,31krát | 1,15 / 1,17 / 1,40krát | 1,14 / 1,17 / 1,40krát |
| `qok` po `-y` | 59 % | 60 % | 32 / 63 / 55 % | 35 / 64 / 55 % |
| `ok` po `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` s předponou | 1,0 % | 0,9 % | 1,5 / 0,9 / 1,1 % | 1,7 / 0,8 / 1,1 % |
| koncovka → další jádro | 0,085 bitu | 0,085 bitu | 0,031 / 0,087 / 0,082 bitu | 0,030 / 0,084 / 0,081 bitu |
| návaznost slov | 0,004 bitu | 0,005 bitu | 0,001 / 0,003 / 0,002 bitu | 0,002 / 0,002 / 0,001 bitu |
| návaznost jader | 0,002 bitu | 0,003 bitu | 0,001 / 0,001 / 0,001 bitu | 0,000 / 0,001 / 0,002 bitu |
| opakované dvojice | 1,19krát | 1,20krát | 1,20 / 1,22 / 1,33krát | 1,27 / 1,23 / 1,34krát |
| slovo ob jedno | 2,45krát | 2,30krát | 1,70 / 2,22 / 2,06krát | 1,69 / 2,24 / 2,01krát |
| shoda koncovek sousedů | 1,04krát | 1,04krát | 1,14 / 1,02 / 1,05krát | 1,18 / 1,02 / 1,06krát |
| shluky častých slov | 1,50krát | 1,64krát | 1,52 / 1,59 / 1,30krát | 1,46 / 1,76 / 1,34krát |
| obliba koncovek | 168 mbit | 169 mbit | 146 / 161 / 148 mbit | 154 / 172 / 148 mbit |
| arch → zadní kus | 0,130 bitu | 0,128 bitu | 0,092 / 0,121 / 0,111 bitu | 0,069 / 0,122 / 0,115 bitu |
| vlastní opakovaná slova | 1,6 % | 1,7 % | 5,3 / 4,2 / 3,1 % | 9,2 / 4,8 / 3,2 % |
| slova vázaná na úsek | 1,04krát | 0,98krát | 1,12 / 1,11 / 1,05krát | 1,18 / 1,09 / 1,15krát |
| jednou: začátek řádku | 2,11krát | 2,10krát | 1,59 / 1,81 / 1,92krát | 1,52 / 1,74 / 1,98krát |

### Opatrně rozdělený

| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |
|---|---|---|---|---|
| bity na znak | 1,79 | 1,74 | 2,03 / 1,74 / 1,87 | 2,03 / 1,70 / 1,87 |
| pevnost pozic znaků | 82 % | 83 % | 80 / 82 / 80 % | 80 / 83 / 80 % |
| délka slova | 3,71 | 3,72 | 3,45 / 3,65 / 3,74 | 3,49 / 3,67 / 3,74 |
| rozptyl délky slova | 1,58 | 1,60 | 1,35 / 1,58 / 1,65 | 1,40 / 1,59 / 1,66 |
| rozptyl délky, celý text | 1,63 | 1,64 | 1,40 / 1,57 / 1,67 | 1,40 / 1,57 / 1,67 |
| délka nejčastějších slov | 0,94krát | 0,94krát | 0,75 / 0,92 / 0,95krát | 0,76 / 0,93 / 0,95krát |
| slova mimo vzorec | 8,0 % | 8,0 % | 8,1 / 6,7 / 8,8 % | 7,9 / 6,6 / 8,7 % |
| čtyři nejčastější jádra | 70 % | 70 % | 56 / 75 / 67 % | 55 / 75 / 67 % |
| vazba předního a zadního kusu | 0,724 bitu | 0,719 bitu | 0,624 / 0,808 / 0,644 bitu | 0,639 / 0,812 / 0,645 bitu |
| slov ve vzorku | 27 485 | 25 558 | 11 630 / 12 693 / 14 160 | 7 809 / 11 274 / 13 951 |
| různých slov | 941 | 896 | 1 202 / 855 / 1 173 | 1 139 / 828 / 1 171 |
| z nich jednou | 61 % | 61 % | 59 / 61 / 63 % | 61 / 60 / 63 % |
| jednou ze všech slov | 4,9 % | 5,0 % | 7,5 / 5,1 / 6,9 % | 8,8 / 5,1 / 6,9 % |
| jednou z různých slov (síto) | 61 % | 61 % | 59 / 61 / 63 % | 61 / 60 / 63 % |
| různých slov na slovo textu | 10 % | 10,0 % | 13 / 9,5 / 13 % | 15 / 9,2 / 13 % |
| entropie slov | 7,50 | 7,48 | 7,90 / 7,16 / 7,69 | 7,84 / 7,11 / 7,68 |
| deset nejčastějších slov | 34 % | 34 % | 29 / 35 / 31 % | 29 / 35 / 31 % |
| slova známá z B | 100 % | 100 % | 90 / 100 / 99 % | 90 / 100 / 99 % |
| šev | 0,352 bitu | 0,359 bitu | 0,197 / 0,350 / 0,353 bitu | 0,203 / 0,358 / 0,356 bitu |
| vazba přes mezeru (síto) | 0,291 bitu | 0,312 bitu | 0,188 / 0,304 / 0,332 bitu | 0,187 / 0,321 / 0,335 bitu |
| šev uvnitř řádku | 353 mbit | 361 mbit | 198 / 354 / 354 mbit | 204 / 361 / 356 mbit |
| šev přes konec řádku | 8 mbit | 8 mbit | 2 / 4 / −1 mbit | −7 / 1 / −8 mbit |
| poslední znak proti slovu | 1,17krát | 1,19krát | 1,08 / 1,00 / 1,23krát | 1,08 / 1,01 / 1,23krát |
| `qok` po `-y` | 58 % | 59 % | 31 / 61 / 54 % | 34 / 63 / 55 % |
| `ok` po `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` s předponou | 0,9 % | 0,8 % | 1,5 / 0,8 / 1,0 % | 1,6 / 0,7 / 1,0 % |
| koncovka → další jádro | 0,116 bitu | 0,116 bitu | 0,056 / 0,118 / 0,115 bitu | 0,061 / 0,117 / 0,112 bitu |
| návaznost slov | 0,031 bitu | 0,037 bitu | 0,005 / 0,021 / 0,022 bitu | 0,006 / 0,021 / 0,018 bitu |
| návaznost jader | 0,011 bitu | 0,012 bitu | 0,004 / 0,006 / 0,005 bitu | 0,004 / 0,007 / 0,007 bitu |
| opakované dvojice | 1,13krát | 1,13krát | 1,18 / 1,14 / 1,19krát | 1,21 / 1,14 / 1,21krát |
| slovo ob jedno | 2,27krát | 2,05krát | 1,72 / 2,00 / 1,95krát | 1,78 / 1,82 / 1,98krát |
| shoda koncovek sousedů | 0,99krát | 0,99krát | 1,11 / 0,96 / 1,01krát | 1,16 / 0,96 / 1,02krát |
| shluky častých slov | 1,34krát | 1,41krát | 1,55 / 1,54 / 1,46krát | 1,64 / 1,62 / 1,44krát |
| obliba koncovek | 161 mbit | 160 mbit | 152 / 158 / 148 mbit | 163 / 156 / 147 mbit |
| arch → zadní kus | 0,125 bitu | 0,129 bitu | 0,097 / 0,115 / 0,131 bitu | 0,092 / 0,111 / 0,122 bitu |
| vlastní opakovaná slova | 1,0 % | 1,4 % | 0,8 / 2,1 / 1,9 % | 2,3 / 0,8 / 2,6 % |
| slova vázaná na úsek | 1,04krát | 1,02krát | 1,09 / 0,92 / 1,13krát | 1,03 / 0,99 / 1,07krát |
| jednou: začátek řádku | 2,57krát | 2,57krát | 1,78 / 2,28 / 2,54krát | 1,58 / 2,12 / 2,61krát |

### Volně rozdělený

| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |
|---|---|---|---|---|
| bity na znak | 1,82 | 1,77 | 2,06 / 1,76 / 1,90 | 2,06 / 1,72 / 1,90 |
| pevnost pozic znaků | 79 % | 81 % | 78 / 80 / 78 % | 79 / 82 / 78 % |
| délka slova | 3,56 | 3,58 | 3,31 / 3,53 / 3,58 | 3,34 / 3,55 / 3,59 |
| rozptyl délky slova | 1,55 | 1,58 | 1,35 / 1,55 / 1,61 | 1,40 / 1,58 / 1,61 |
| rozptyl délky, celý text | 1,60 | 1,61 | 1,40 / 1,55 / 1,63 | 1,40 / 1,56 / 1,63 |
| délka nejčastějších slov | 0,91krát | 0,95krát | 0,76 / 0,99 / 0,95krát | 0,70 / 0,96 / 0,95krát |
| slova mimo vzorec | 1,7 % | 1,8 % | 1,2 / 1,5 / 2,0 % | 1,1 / 1,5 / 2,0 % |
| čtyři nejčastější jádra | 73 % | 73 % | 59 / 77 / 70 % | 58 / 78 / 70 % |
| vazba předního a zadního kusu | 0,722 bitu | 0,721 bitu | 0,583 / 0,803 / 0,648 bitu | 0,599 / 0,807 / 0,647 bitu |
| slov ve vzorku | 28 621 | 26 602 | 12 153 / 13 126 / 14 774 | 8 165 / 11 653 / 14 548 |
| různých slov | 794 | 767 | 981 / 734 / 962 | 981 / 711 / 962 |
| z nich jednou | 54 % | 55 % | 49 / 54 / 55 % | 51 / 53 / 55 % |
| jednou ze všech slov | 3,2 % | 3,3 % | 4,9 / 3,8 / 4,6 % | 6,2 / 3,9 / 4,6 % |
| jednou z různých slov (síto) | 54 % | 55 % | 49 / 54 / 55 % | 51 / 53 / 55 % |
| různých slov na slovo textu | 8,8 % | 8,5 % | 11 / 8,2 / 11 % | 12 / 7,9 / 11 % |
| entropie slov | 7,38 | 7,36 | 7,79 / 7,08 / 7,59 | 7,75 / 7,04 / 7,58 |
| deset nejčastějších slov | 34 % | 34 % | 28 / 35 / 29 % | 28 / 34 / 29 % |
| slova známá z B | 100 % | 100 % | 93 / 100 / 100 % | 93 / 100 / 100 % |
| šev | 0,408 bitu | 0,416 bitu | 0,271 / 0,412 / 0,419 bitu | 0,281 / 0,419 / 0,419 bitu |
| vazba přes mezeru (síto) | 0,360 bitu | 0,377 bitu | 0,260 / 0,368 / 0,380 bitu | 0,256 / 0,387 / 0,384 bitu |
| šev uvnitř řádku | 410 mbit | 417 mbit | 271 / 415 / 418 mbit | 283 / 422 / 420 mbit |
| šev přes konec řádku | 7 mbit | 4 mbit | 2 / 2 / −5 mbit | −12 / 3 / −4 mbit |
| poslední znak proti slovu | 1,12krát | 1,12krát | 1,40 / 1,01 / 1,19krát | 1,30 / 1,00 / 1,18krát |
| `qok` po `-y` | 59 % | 60 % | 32 / 63 / 55 % | 35 / 64 / 55 % |
| `ok` po `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` s předponou | 1,1 % | 1,0 % | 2,7 / 0,9 / 1,2 % | 2,7 / 0,8 / 1,2 % |
| koncovka → další jádro | 0,112 bitu | 0,115 bitu | 0,064 / 0,123 / 0,111 bitu | 0,068 / 0,122 / 0,111 bitu |
| návaznost slov | 0,045 bitu | 0,053 bitu | 0,005 / 0,034 / 0,035 bitu | 0,007 / 0,037 / 0,036 bitu |
| návaznost jader | 0,012 bitu | 0,013 bitu | 0,003 / 0,007 / 0,004 bitu | 0,003 / 0,011 / 0,007 bitu |
| opakované dvojice | 1,13krát | 1,14krát | 1,19 / 1,17 / 1,22krát | 1,21 / 1,17 / 1,22krát |
| slovo ob jedno | 2,10krát | 2,18krát | 2,17 / 2,14 / 1,97krát | 1,98 / 1,87 / 1,98krát |
| shoda koncovek sousedů | 0,95krát | 0,95krát | 1,07 / 0,92 / 0,96krát | 1,09 / 0,93 / 0,96krát |
| shluky častých slov | 1,33krát | 1,37krát | 1,63 / 1,62 / 1,30krát | 1,72 / 1,55 / 1,46krát |
| obliba koncovek | 159 mbit | 158 mbit | 140 / 162 / 148 mbit | 145 / 152 / 144 mbit |
| arch → zadní kus | 0,131 bitu | 0,128 bitu | 0,095 / 0,118 / 0,124 bitu | 0,084 / 0,113 / 0,122 bitu |
| vlastní opakovaná slova | 0,0 % | 0,3 % | 0,7 / 1,4 / 0,6 % | 1,1 / 1,6 / 0,0 % |
| slova vázaná na úsek | 1,04krát | 1,10krát | 1,05 / 1,09 / 1,18krát | 1,24 / 1,06 / 1,11krát |
| jednou: začátek řádku | 2,50krát | 2,55krát | 1,45 / 2,19 / 2,53krát | 1,34 / 2,23 / 2,60krát |

### Rozdělený na samostatná slova

| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |
|---|---|---|---|---|
| bity na znak | 1,82 | 1,77 | 2,02 / 1,77 / 1,89 | 2,03 / 1,74 / 1,88 |
| pevnost pozic znaků | 81 % | 82 % | 80 / 82 / 81 % | 80 / 82 / 81 % |
| délka slova | 3,97 | 3,99 | 3,49 / 3,91 / 4,00 | 3,54 / 3,94 / 4,00 |
| rozptyl délky slova | 1,53 | 1,53 | 1,39 / 1,52 / 1,61 | 1,43 / 1,52 / 1,61 |
| rozptyl délky, celý text | 1,59 | 1,59 | 1,43 / 1,52 / 1,63 | 1,43 / 1,52 / 1,63 |
| délka nejčastějších slov | 0,92krát | 0,97krát | 0,72 / 0,93 / 0,86krát | 0,72 / 0,93 / 0,86krát |
| slova mimo vzorec | 16 % | 16 % | 9,8 / 15 / 17 % | 9,7 / 15 / 17 % |
| čtyři nejčastější jádra | 62 % | 62 % | 54 / 67 / 59 % | 53 / 67 / 59 % |
| vazba předního a zadního kusu | 0,482 bitu | 0,478 bitu | 0,508 / 0,540 / 0,437 bitu | 0,525 / 0,537 / 0,435 bitu |
| slov ve vzorku | 25 695 | 23 857 | 11 497 / 11 849 / 13 236 | 7 705 / 10 502 / 13 036 |
| různých slov | 906 | 851 | 1 104 / 829 / 1 135 | 1 065 / 798 / 1 131 |
| z nich jednou | 54 % | 53 % | 55 / 52 / 57 % | 57 / 50 / 56 % |
| jednou ze všech slov | 4,4 % | 4,5 % | 6,4 / 4,3 / 6,4 % | 7,9 / 4,3 / 6,4 % |
| jednou z různých slov (síto) | 54 % | 53 % | 55 / 52 / 57 % | 57 / 50 / 56 % |
| různých slov na slovo textu | 10 % | 9,5 % | 12 / 9,2 / 13 % | 14 / 8,9 / 13 % |
| entropie slov | 7,94 | 7,95 | 8,00 / 7,62 / 8,14 | 7,96 / 7,58 / 8,13 |
| deset nejčastějších slov | 26 % | 26 % | 26 / 27 / 23 % | 25 / 27 / 23 % |
| slova známá z B | 100 % | 100 % | 91 / 100 / 99 % | 92 / 100 / 100 % |
| šev | 0,276 bitu | 0,281 bitu | 0,162 / 0,282 / 0,278 bitu | 0,170 / 0,281 / 0,280 bitu |
| vazba přes mezeru (síto) | 0,230 bitu | 0,246 bitu | 0,157 / 0,251 / 0,262 bitu | 0,157 / 0,250 / 0,263 bitu |
| šev uvnitř řádku | 277 mbit | 281 mbit | 163 / 283 / 278 mbit | 171 / 284 / 280 mbit |
| šev přes konec řádku | 7 mbit | 9 mbit | 0 / 2 / −6 mbit | −8 / −3 / −5 mbit |
| poslední znak proti slovu | 1,25krát | 1,27krát | 1,14 / 1,13 / 1,28krát | 1,08 / 1,13 / 1,27krát |
| `qok` po `-y` | 58 % | 59 % | 30 / 61 / 54 % | 33 / 62 / 54 % |
| `ok` po `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` s předponou | 0,8 % | 0,8 % | 1,2 / 0,8 / 1,0 % | 1,4 / 0,7 / 1,0 % |
| koncovka → další jádro | 0,097 bitu | 0,098 bitu | 0,055 / 0,107 / 0,099 bitu | 0,063 / 0,100 / 0,091 bitu |
| návaznost slov | 0,022 bitu | 0,025 bitu | 0,005 / 0,011 / 0,015 bitu | 0,006 / 0,012 / 0,011 bitu |
| návaznost jader | 0,007 bitu | 0,009 bitu | 0,003 / 0,003 / 0,006 bitu | 0,002 / 0,004 / 0,007 bitu |
| opakované dvojice | 1,20krát | 1,20krát | 1,20 / 1,20 / 1,31krát | 1,23 / 1,20 / 1,32krát |
| slovo ob jedno | 2,42krát | 2,41krát | 1,97 / 2,41 / 1,87krát | 1,55 / 2,38 / 1,94krát |
| shoda koncovek sousedů | 1,04krát | 1,05krát | 1,12 / 1,03 / 1,04krát | 1,15 / 1,02 / 1,06krát |
| shluky častých slov | 1,46krát | 1,50krát | 1,46 / 1,68 / 1,40krát | 1,55 / 1,68 / 1,40krát |
| obliba koncovek | 170 mbit | 159 mbit | 154 / 162 / 149 mbit | 156 / 168 / 151 mbit |
| arch → zadní kus | 0,122 bitu | 0,122 bitu | 0,096 / 0,113 / 0,118 bitu | 0,081 / 0,118 / 0,118 bitu |
| vlastní opakovaná slova | 1,4 % | 0,8 % | 2,4 / 2,3 / 2,0 % | 4,7 / 1,7 / 1,4 % |
| slova vázaná na úsek | 1,03krát | 1,08krát | 1,16 / 1,04 / 1,08krát | 1,19 / 0,99 / 1,03krát |
| jednou: začátek řádku | 2,54krát | 2,47krát | 1,69 / 2,11 / 2,46krát | 1,55 / 1,99 / 2,53krát |

### Bucket korpus

| míra | B | B hutný | ruce 1 / 2 / 3 | ruce 1 / 2 / 3, hutný text |
|---|---|---|---|---|
| bity na znak | 1,85 | 1,83 | 2,11 / 1,80 / 1,93 | 2,10 / 1,82 / 1,93 |
| pevnost pozic znaků | 80 % | 80 % | 77 / 80 / 79 % | 78 / 80 / 79 % |
| délka slova | 4,43 | 4,45 | 3,89 / 4,36 / 4,47 | 3,94 / 4,39 / 4,47 |
| rozptyl délky slova | 1,44 | 1,43 | 1,34 / 1,44 / 1,48 | 1,35 / 1,43 / 1,49 |
| rozptyl délky, celý text | 1,47 | 1,47 | 1,36 / 1,43 / 1,49 | 1,35 / 1,43 / 1,50 |
| délka nejčastějších slov | 0,95krát | 0,94krát | 0,77 / 0,90 / 0,94krát | 0,79 / 0,92 / 0,95krát |
| slova mimo vzorec | 25 % | 25 % | 17 / 24 / 26 % | 17 / 24 / 26 % |
| čtyři nejčastější jádra | 55 % | 54 % | 51 / 61 / 51 % | 49 / 61 / 51 % |
| vazba předního a zadního kusu | 0,319 bitu | 0,314 bitu | 0,302 / 0,375 / 0,271 bitu | 0,320 / 0,374 / 0,270 bitu |
| slov ve vzorku | 23 050 | 21 394 | 10 330 / 10 633 / 11 856 | 6 933 / 9 422 / 11 675 |
| různých slov | 1 418 | 1 383 | 1 664 / 1 339 / 1 682 | 1 420 / 1 346 / 1 678 |
| z nich jednou | 63 % | 61 % | 63 / 62 / 63 % | 64 / 60 / 63 % |
| jednou ze všech slov | 8,0 % | 8,1 % | 11 / 8,8 / 11 % | 13 / 8,8 / 11 % |
| jednou z různých slov (síto) | 63 % | 61 % | 63 / 62 / 63 % | 64 / 60 / 63 % |
| různých slov na slovo textu | 16 % | 15 % | 18 / 15 / 19 % | 20 / 15 / 19 % |
| entropie slov | 8,57 | 8,61 | 8,52 / 8,13 / 8,72 | 8,41 / 8,09 / 8,71 |
| deset nejčastějších slov | 23 % | 23 % | 24 / 24 / 21 % | 24 / 25 / 21 % |
| slova známá z B | 100 % | 100 % | 86 / 100 / 99 % | 87 / 100 / 99 % |
| šev | 0,268 bitu | 0,272 bitu | 0,147 / 0,268 / 0,271 bitu | 0,147 / 0,270 / 0,271 bitu |
| vazba přes mezeru (síto) | 0,228 bitu | 0,231 bitu | 0,139 / 0,231 / 0,256 bitu | 0,138 / 0,234 / 0,256 bitu |
| šev uvnitř řádku | 269 mbit | 273 mbit | 148 / 271 / 270 mbit | 149 / 273 / 272 mbit |
| šev přes konec řádku | 7 mbit | 7 mbit | 1 / 3 / −3 mbit | −14 / −2 / −8 mbit |
| poslední znak proti slovu | 1,39krát | 1,41krát | 1,37 / 1,23 / 1,45krát | 1,38 / 1,24 / 1,45krát |
| `qok` po `-y` | 58 % | 59 % | 32 / 62 / 55 % | 35 / 63 / 55 % |
| `ok` po `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` s předponou | 1,3 % | 1,2 % | 2,4 / 1,0 / 1,5 % | 2,6 / 0,9 / 1,5 % |
| koncovka → další jádro | 0,092 bitu | 0,091 bitu | 0,050 / 0,095 / 0,092 bitu | 0,046 / 0,089 / 0,092 bitu |
| návaznost slov | 0,010 bitu | 0,012 bitu | 0,002 / 0,006 / 0,005 bitu | 0,006 / 0,006 / 0,004 bitu |
| návaznost jader | 0,004 bitu | 0,005 bitu | 0,002 / 0,001 / 0,002 bitu | 0,000 / 0,002 / 0,002 bitu |
| opakované dvojice | 1,21krát | 1,22krát | 1,20 / 1,25 / 1,33krát | 1,22 / 1,26 / 1,34krát |
| slovo ob jedno | 2,28krát | 2,34krát | 1,83 / 2,15 / 1,96krát | 1,72 / 2,08 / 2,02krát |
| shoda koncovek sousedů | 1,02krát | 1,03krát | 1,13 / 1,01 / 1,03krát | 1,14 / 1,00 / 1,04krát |
| shluky častých slov | 1,55krát | 1,58krát | 1,57 / 1,67 / 1,45krát | 1,51 / 1,81 / 1,50krát |
| obliba koncovek | 178 mbit | 181 mbit | 151 / 166 / 155 mbit | 156 / 170 / 164 mbit |
| arch → zadní kus | 0,132 bitu | 0,131 bitu | 0,091 / 0,122 / 0,120 bitu | 0,070 / 0,124 / 0,122 bitu |
| vlastní opakovaná slova | 1,6 % | 0,8 % | 3,5 / 5,1 / 1,5 % | 3,9 / 2,9 / 1,6 % |
| slova vázaná na úsek | 1,05krát | 1,02krát | 1,17 / 1,07 / 1,05krát | 1,16 / 1,03 / 1,13krát |
| jednou: začátek řádku | 1,96krát | 1,97krát | 1,30 / 1,64 / 2,00krát | 1,30 / 1,66 / 2,04krát |

## Jak je psán

Co tahle podoba je: [korpusy](korpusy.md#jak-je-psan). Slov v odstavcích: jazyk A 11 231, jazyk B 23 084.

### Znaky a slovo

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 2,16 | 1,89 | 1,89 / 1,96 | 2,15 / 1,83 / 1,96 | 1,79 až 2,06 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 77 % | 80 % | 80 / 80 % | 77 / 81 / 80 % | 76 až 84 % |
| délka slova | průměrný počet znaků ve slově | 4,01 | 4,50 | 4,40 / 4,63 | 3,98 / 4,36 / 4,60 | 4,17 až 4,87 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,48 | 1,54 | 1,54 / 1,62 | 1,48 / 1,53 / 1,59 | 1,46 až 1,70 |
| rozptyl délky, celý text | totéž na celém textu | 1,52 | 1,57 | 1,53 / 1,62 | 1,51 / 1,53 / 1,60 | 1,45 až 1,71 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,70krát | 0,95krát | 0,93 / 0,90krát | 0,72 / 0,94 / 0,86krát | 0,85 až 0,99krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 23 % | 28 % | 26 / 31 % | 22 / 25 / 31 % | 21 až 36 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 45 % | 54 % | 57 / 48 % | 46 / 59 / 49 % | 38 až 67 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,345 bitu | 0,326 bitu | 0,374 / 0,265 bitu | 0,353 / 0,394 / 0,267 bitu | 0,157 až 0,482 bitu |

### Slovník

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 11 231 | 23 084 | 13 580 / 9 504 | 10 481 / 10 806 / 11 703 | bez rozsahu |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 2 171 | 1 732 | 1 732 / 2 207 | 2 112 / 1 603 / 2 179 | 1 257 až 2 682 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 68 % | 66 % | 66 / 66 % | 67 / 65 / 66 % | 63 až 70 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 15 % | 11 % | 11 / 16 % | 15 / 11 / 15 % | 5,2 až 21 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 68 % | 66 % | 66 / 66 % | 67 / 65 / 66 % | 63 až 70 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 24 % | 19 % | 19 / 25 % | 23 / 18 / 24 % | 14 až 30 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 9,11 | 8,91 | 8,62 / 9,06 | 9,00 / 8,40 / 9,15 | 8,17 až 9,51 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 20 % | 23 % | 23 / 20 % | 21 / 25 / 20 % | 17 až 27 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 81 % | 100 % | 100 / 100 % | 81 / 100 / 99 % | bez rozsahu |

### Šev mezi slovy

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,137 bitu | 0,244 bitu | 0,239 / 0,258 bitu | 0,139 / 0,259 / 0,239 bitu | 0,221 až 0,277 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,139 bitu | 0,239 bitu | 0,239 / 0,264 bitu | 0,137 / 0,246 / 0,249 bitu | 0,214 až 0,289 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 138 mbit | 247 mbit | 243 / 259 mbit | 139 / 262 / 239 mbit | 227 až 275 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 2 mbit | 5 mbit | 11 / 3 mbit | 1 / 6 / 3 mbit | −4 až 18 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,28krát | 1,38krát | 1,25 / 1,54krát | 1,30 / 1,23 / 1,48krát | 0,96 až 1,83krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 33 % | 59 % | 60 / 57 % | 32 / 62 / 55 % | 54 až 63 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 57 % | 74 % | 79 / 71 % | 56 / 78 / 73 % | 64 až 86 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 1,5 % | 1,0 % | 1,0 / 1,1 % | 1,6 / 0,9 / 1,2 % | 0,9 až 1,2 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,030 bitu | 0,082 bitu | 0,079 / 0,076 bitu | 0,028 / 0,079 / 0,069 bitu | 0,070 až 0,087 bitu |

### Pořadí slov

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,003 bitu | 0,005 bitu | 0,002 / 0,002 bitu | 0,002 / 0,003 / 0,002 bitu | −0,001 až 0,007 bitu |
| návaznost jader | totéž pro jádra slov | 0,000 bitu | 0,003 bitu | 0,002 / 0,001 bitu | 0,000 / 0,001 / 0,001 bitu | 0,000 až 0,004 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,31krát | 1,24krát | 1,26 / 1,46krát | 1,29 / 1,25 / 1,39krát | 1,02 až 1,68krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 1,86krát | 2,47krát | 2,33 / 2,07krát | 2,01 / 2,32 / 2,28krát | 1,68 až 2,86krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,14krát | 1,04krát | 1,03 / 1,05krát | 1,14 / 1,02 / 1,06krát | 0,98 až 1,10krát |

### Stránka a arch

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,43krát | 1,54krát | 1,62 / 1,34krát | 1,44 / 1,70 / 1,40krát | 1,07 až 1,89krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 162 mbit | 169 mbit | 174 / 125 mbit | 149 / 172 / 150 mbit | 76 až 224 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,126 bitu | 0,123 bitu | 0,120 / 0,081 bitu | 0,095 / 0,121 / 0,114 bitu | 0,039 až 0,165 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 4,8 % | 1,6 % | 4,7 / 5,7 % | 5,2 / 5,0 / 3,1 % | 0,0 až 9,9 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,17krát | 1,10krát | 1,12 / 1,08krát | 1,12 / 1,11 / 1,12krát | 1,03 až 1,18krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 1,83krát | 2,43krát | 2,26 / 2,43krát | 1,85 / 2,33 / 2,35krát | 2,10 až 2,60krát |

## Očištěný

Co tahle podoba je: [korpusy](korpusy.md#ocisteny). Slov v odstavcích: jazyk A 10 985, jazyk B 22 873.

### Znaky a slovo

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 2,09 | 1,84 | 1,84 / 1,92 | 2,08 / 1,78 / 1,92 | 1,74 až 2,01 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 78 % | 81 % | 81 / 81 % | 78 / 81 / 81 % | 77 až 85 % |
| délka slova | průměrný počet znaků ve slově | 3,95 | 4,46 | 4,36 / 4,60 | 3,92 / 4,33 / 4,57 | 4,12 až 4,84 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,47 | 1,54 | 1,54 / 1,62 | 1,48 / 1,53 / 1,59 | 1,46 až 1,71 |
| rozptyl délky, celý text | totéž na celém textu | 1,51 | 1,58 | 1,54 / 1,62 | 1,50 / 1,53 / 1,60 | 1,45 až 1,71 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,71krát | 0,95krát | 0,94 / 0,90krát | 0,73 / 0,95 / 0,86krát | 0,85 až 1,00krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 21 % | 27 % | 25 / 30 % | 20 / 24 / 30 % | 20 až 35 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 47 % | 54 % | 58 / 49 % | 47 / 60 / 49 % | 39 až 68 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,389 bitu | 0,341 bitu | 0,390 / 0,276 bitu | 0,397 / 0,416 / 0,280 bitu | 0,162 až 0,504 bitu |

### Slovník

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 10 985 | 22 873 | 13 457 / 9 416 | 10 246 / 10 711 / 11 591 | bez rozsahu |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 1 974 | 1 595 | 1 595 / 2 051 | 1 929 / 1 467 / 2 027 | 1 139 až 2 507 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 68 % | 65 % | 65 / 66 % | 67 / 64 / 66 % | 62 až 70 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 14 % | 9,8 % | 10 / 15 % | 14 / 10 / 14 % | 4,8 až 20 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 68 % | 65 % | 65 / 66 % | 67 / 64 / 66 % | 62 až 70 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 22 % | 18 % | 18 / 23 % | 21 / 16 / 23 % | 13 až 28 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 8,83 | 8,72 | 8,41 / 8,89 | 8,72 / 8,20 / 8,96 | 7,94 až 9,36 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 22 % | 25 % | 25 / 21 % | 23 / 27 / 21 % | 16 až 30 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 83 % | 100 % | 100 / 100 % | 83 / 100 / 99 % | bez rozsahu |

### Šev mezi slovy

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,137 bitu | 0,242 bitu | 0,238 / 0,254 bitu | 0,139 / 0,257 / 0,235 bitu | 0,222 až 0,271 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,132 bitu | 0,219 bitu | 0,219 / 0,240 bitu | 0,127 / 0,227 / 0,227 bitu | 0,199 až 0,261 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 139 mbit | 244 mbit | 241 / 255 mbit | 140 / 260 / 236 mbit | 227 až 269 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 3 mbit | 6 mbit | 10 / −10 mbit | 1 / 4 / −4 mbit | −31 až 30 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,12krát | 1,30krát | 1,18 / 1,47krát | 1,15 / 1,17 / 1,40krát | 0,89 až 1,76krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 33 % | 59 % | 60 / 57 % | 32 / 63 / 55 % | 54 až 64 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 až 86 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 1,4 % | 1,0 % | 0,9 / 1,0 % | 1,5 / 0,9 / 1,1 % | 0,8 až 1,2 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,034 bitu | 0,085 bitu | 0,085 / 0,081 bitu | 0,031 / 0,087 / 0,082 bitu | 0,077 až 0,089 bitu |

### Pořadí slov

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,001 bitu | 0,004 bitu | 0,002 / 0,001 bitu | 0,001 / 0,003 / 0,002 bitu | −0,001 až 0,006 bitu |
| návaznost jader | totéž pro jádra slov | 0,002 bitu | 0,002 bitu | 0,001 / 0,001 bitu | 0,001 / 0,001 / 0,001 bitu | −0,000 až 0,003 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,25krát | 1,19krát | 1,21 / 1,39krát | 1,20 / 1,22 / 1,33krát | 0,99 až 1,60krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 1,73krát | 2,45krát | 2,41 / 2,33krát | 1,70 / 2,22 / 2,06krát | 2,20 až 2,57krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,15krát | 1,04krát | 1,03 / 1,06krát | 1,14 / 1,02 / 1,05krát | 0,98 až 1,11krát |

### Stránka a arch

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,47krát | 1,50krát | 1,62 / 1,42krát | 1,52 / 1,59 / 1,30krát | 1,23 až 1,81krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 163 mbit | 168 mbit | 174 / 129 mbit | 146 / 161 / 148 mbit | 84 až 219 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,136 bitu | 0,130 bitu | 0,126 / 0,088 bitu | 0,092 / 0,121 / 0,111 bitu | 0,046 až 0,172 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 3,3 % | 1,6 % | 4,0 / 2,9 % | 5,3 / 4,2 / 3,1 % | 0,0 až 6,5 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,11krát | 1,04krát | 1,07 / 1,06krát | 1,12 / 1,11 / 1,05krát | 0,99 až 1,12krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 1,59krát | 2,11krát | 1,86 / 1,94krát | 1,59 / 1,81 / 1,92krát | 1,62 až 2,35krát |

## Opatrně rozdělený

Co tahle podoba je: [korpusy](korpusy.md#opatrne-rozdeleny). Slov v odstavcích: jazyk A 12 553, jazyk B 27 485.

### Znaky a slovo

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 2,04 | 1,79 | 1,79 / 1,85 | 2,03 / 1,74 / 1,87 | 1,70 až 1,94 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 79 % | 82 % | 82 / 80 % | 80 / 82 / 80 % | 76 až 86 % |
| délka slova | průměrný počet znaků ve slově | 3,46 | 3,71 | 3,68 / 3,76 | 3,45 / 3,65 / 3,74 | 3,50 až 3,94 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,35 | 1,58 | 1,58 / 1,71 | 1,35 / 1,58 / 1,65 | 1,45 až 1,84 |
| rozptyl délky, celý text | totéž na celém textu | 1,41 | 1,63 | 1,57 / 1,71 | 1,40 / 1,57 / 1,67 | 1,44 až 1,84 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,69krát | 0,94krát | 0,91 / 0,94krát | 0,75 / 0,92 / 0,95krát | 0,86 až 0,99krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 8,2 % | 8,0 % | 7,5 / 8,7 % | 8,1 / 6,7 / 8,8 % | 6,3 až 10,0 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 56 % | 70 % | 73 / 66 % | 56 / 75 / 67 % | 59 až 81 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,621 bitu | 0,724 bitu | 0,781 / 0,652 bitu | 0,624 / 0,808 / 0,644 bitu | 0,523 až 0,910 bitu |

### Slovník

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 12 553 | 27 485 | 15 953 / 11 532 | 11 630 / 12 693 / 14 160 | bez rozsahu |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 1 204 | 941 | 941 / 1 186 | 1 202 / 855 / 1 173 | 696 až 1 431 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 60 % | 61 % | 61 / 62 % | 59 / 61 / 63 % | 58 až 65 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 7,5 % | 4,9 % | 5,2 / 7,4 % | 7,5 / 5,1 / 6,9 % | 2,5 až 9,8 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 60 % | 61 % | 61 / 62 % | 59 / 61 / 63 % | 58 až 65 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 13 % | 10 % | 10 / 13 % | 13 / 9,5 / 13 % | 7,7 až 16 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 7,96 | 7,50 | 7,34 / 7,64 | 7,90 / 7,16 / 7,69 | 6,96 až 8,02 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 29 % | 34 % | 34 / 32 % | 29 / 35 / 31 % | 29 až 36 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 90 % | 100 % | 100 / 100 % | 90 / 100 / 99 % | bez rozsahu |

### Šev mezi slovy

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,189 bitu | 0,352 bitu | 0,337 / 0,381 bitu | 0,197 / 0,350 / 0,353 bitu | 0,293 až 0,425 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,181 bitu | 0,291 bitu | 0,291 / 0,363 bitu | 0,188 / 0,304 / 0,332 bitu | 0,219 až 0,435 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 191 mbit | 353 mbit | 338 / 382 mbit | 198 / 354 / 354 mbit | 294 až 426 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 2 mbit | 8 mbit | 11 / −7 mbit | 2 / 4 / −1 mbit | −24 až 28 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,15krát | 1,17krát | 1,04 / 1,23krát | 1,08 / 1,00 / 1,23krát | 0,87 až 1,41krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 32 % | 58 % | 59 / 56 % | 31 / 61 / 54 % | 53 až 62 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 až 86 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 1,4 % | 0,9 % | 0,8 / 1,0 % | 1,5 / 0,8 / 1,0 % | 0,7 až 1,1 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,057 bitu | 0,116 bitu | 0,110 / 0,124 bitu | 0,056 / 0,118 / 0,115 bitu | 0,096 až 0,139 bitu |

### Pořadí slov

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,005 bitu | 0,031 bitu | 0,023 / 0,018 bitu | 0,005 / 0,021 / 0,022 bitu | 0,006 až 0,044 bitu |
| návaznost jader | totéž pro jádra slov | 0,004 bitu | 0,011 bitu | 0,009 / 0,007 bitu | 0,004 / 0,006 / 0,005 bitu | 0,003 až 0,015 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,18krát | 1,13krát | 1,14 / 1,20krát | 1,18 / 1,14 / 1,19krát | 1,05 až 1,27krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 1,85krát | 2,27krát | 2,05 / 1,85krát | 1,72 / 2,00 / 1,95krát | 1,44 až 2,69krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,10krát | 0,99krát | 0,98 / 1,03krát | 1,11 / 0,96 / 1,01krát | 0,93 až 1,08krát |

### Stránka a arch

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,44krát | 1,34krát | 1,44 / 1,43krát | 1,55 / 1,54 / 1,46krát | 1,25 až 1,53krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 179 mbit | 161 mbit | 159 / 121 mbit | 152 / 158 / 148 mbit | 81 až 200 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,137 bitu | 0,125 bitu | 0,119 / 0,093 bitu | 0,097 / 0,115 / 0,131 bitu | 0,062 až 0,157 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 0,7 % | 1,0 % | 2,3 / 3,1 % | 0,8 / 2,1 / 1,9 % | 0,0 až 5,3 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,16krát | 1,04krát | 0,97 / 1,02krát | 1,09 / 0,92 / 1,13krát | 0,90 až 1,11krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 1,84krát | 2,57krát | 2,27 / 2,42krát | 1,78 / 2,28 / 2,54krát | 1,96 až 2,87krát |

## Volně rozdělený

Co tahle podoba je: [korpusy](korpusy.md#volne-rozdeleny). Slov v odstavcích: jazyk A 13 104, jazyk B 28 621.

### Znaky a slovo

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 2,06 | 1,82 | 1,82 / 1,87 | 2,06 / 1,76 / 1,90 | 1,73 až 1,96 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 78 % | 79 % | 79 / 78 % | 78 / 80 / 78 % | 74 až 83 % |
| délka slova | průměrný počet znaků ve slově | 3,31 | 3,56 | 3,54 / 3,60 | 3,31 / 3,53 / 3,58 | 3,36 až 3,78 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,35 | 1,55 | 1,55 / 1,66 | 1,35 / 1,55 / 1,61 | 1,45 až 1,76 |
| rozptyl délky, celý text | totéž na celém textu | 1,40 | 1,60 | 1,56 / 1,66 | 1,40 / 1,55 / 1,63 | 1,46 až 1,76 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,75krát | 0,91krát | 0,98 / 0,90krát | 0,76 / 0,99 / 0,95krát | 0,83 až 1,05krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 1,4 % | 1,7 % | 1,5 / 2,0 % | 1,2 / 1,5 / 2,0 % | 1,0 až 2,6 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 59 % | 73 % | 76 / 69 % | 59 / 77 / 70 % | 62 až 82 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,582 bitu | 0,722 bitu | 0,774 / 0,657 bitu | 0,583 / 0,803 / 0,648 bitu | 0,539 až 0,891 bitu |

### Slovník

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 13 104 | 28 621 | 16 597 / 12 024 | 12 153 / 13 126 / 14 774 | bez rozsahu |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 989 | 794 | 794 / 958 | 981 / 734 / 962 | 630 až 1 122 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 50 % | 54 % | 54 / 54 % | 49 / 54 / 55 % | 51 až 57 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 4,9 % | 3,2 % | 3,6 / 5,0 % | 4,9 / 3,8 / 4,6 % | 1,3 až 6,9 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 50 % | 54 % | 54 / 54 % | 49 / 54 / 55 % | 51 až 57 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 11 % | 8,8 % | 8,8 / 11 % | 11 / 8,2 / 11 % | 7,0 až 12 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 7,85 | 7,38 | 7,24 / 7,55 | 7,79 / 7,08 / 7,59 | 6,87 až 7,92 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 28 % | 34 % | 34 / 30 % | 28 / 35 / 29 % | 27 až 37 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 93 % | 100 % | 100 / 100 % | 93 / 100 / 100 % | bez rozsahu |

### Šev mezi slovy

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,264 bitu | 0,408 bitu | 0,398 / 0,449 bitu | 0,271 / 0,412 / 0,419 bitu | 0,346 až 0,500 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,250 bitu | 0,360 bitu | 0,360 / 0,425 bitu | 0,260 / 0,368 / 0,380 bitu | 0,296 až 0,489 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 266 mbit | 410 mbit | 400 / 450 mbit | 271 / 415 / 418 mbit | 350 až 500 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 5 mbit | 7 mbit | 12 / −10 mbit | 2 / 2 / −5 mbit | −32 až 34 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,33krát | 1,12krát | 1,04 / 1,21krát | 1,40 / 1,01 / 1,19krát | 0,87 až 1,38krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 33 % | 59 % | 60 / 57 % | 32 / 63 / 55 % | 54 až 63 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 až 86 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 2,6 % | 1,1 % | 1,0 / 1,2 % | 2,7 / 0,9 / 1,2 % | 0,7 až 1,5 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,064 bitu | 0,112 bitu | 0,115 / 0,119 bitu | 0,064 / 0,123 / 0,111 bitu | 0,106 až 0,126 bitu |

### Pořadí slov

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,007 bitu | 0,045 bitu | 0,033 / 0,036 bitu | 0,005 / 0,034 / 0,035 bitu | 0,021 až 0,057 bitu |
| návaznost jader | totéž pro jádra slov | 0,003 bitu | 0,012 bitu | 0,011 / 0,007 bitu | 0,003 / 0,007 / 0,004 bitu | 0,001 až 0,017 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,21krát | 1,13krát | 1,15 / 1,24krát | 1,19 / 1,17 / 1,22krát | 1,03 až 1,34krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 2,01krát | 2,10krát | 2,03 / 1,85krát | 2,17 / 2,14 / 1,97krát | 1,61 až 2,34krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,06krát | 0,95krát | 0,94 / 0,97krát | 1,07 / 0,92 / 0,96krát | 0,89 až 1,02krát |

### Stránka a arch

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,59krát | 1,33krát | 1,43 / 1,33krát | 1,63 / 1,62 / 1,30krát | 1,23 až 1,54krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 169 mbit | 159 mbit | 166 / 115 mbit | 140 / 162 / 148 mbit | 64 až 217 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,138 bitu | 0,131 bitu | 0,129 / 0,100 bitu | 0,095 / 0,118 / 0,124 bitu | 0,070 až 0,161 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 2,1 % | 0,0 % | 1,6 / 0,8 % | 0,7 / 1,4 / 0,6 % | 0,0 až 3,3 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,16krát | 1,04krát | 1,01 / 1,12krát | 1,05 / 1,09 / 1,18krát | 0,90 až 1,23krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 1,51krát | 2,50krát | 2,17 / 2,56krát | 1,45 / 2,19 / 2,53krát | 1,79 až 2,94krát |

## Rozdělený na samostatná slova

Co tahle podoba je: [korpusy](korpusy.md#rozdeleny-na-samostatna-slova). Slov v odstavcích: jazyk A 12 398, jazyk B 25 695.

### Znaky a slovo

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 2,03 | 1,82 | 1,82 / 1,88 | 2,02 / 1,77 / 1,89 | 1,73 až 1,97 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 79 % | 81 % | 81 / 81 % | 80 / 82 / 81 % | 77 až 85 % |
| délka slova | průměrný počet znaků ve slově | 3,50 | 3,97 | 3,92 / 4,04 | 3,49 / 3,91 / 4,00 | 3,73 až 4,24 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,38 | 1,53 | 1,53 / 1,66 | 1,39 / 1,52 / 1,61 | 1,39 až 1,79 |
| rozptyl délky, celý text | totéž na celém textu | 1,43 | 1,59 | 1,53 / 1,66 | 1,43 / 1,52 / 1,63 | 1,40 až 1,79 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,70krát | 0,92krát | 0,92 / 0,89krát | 0,72 / 0,93 / 0,86krát | 0,85 až 0,96krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 10,0 % | 16 % | 15 / 17 % | 9,8 / 15 / 17 % | 13 až 19 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 54 % | 62 % | 65 / 57 % | 54 / 67 / 59 % | 50 až 73 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,509 bitu | 0,482 bitu | 0,526 / 0,433 bitu | 0,508 / 0,540 / 0,437 bitu | 0,340 až 0,619 bitu |

### Slovník

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 12 398 | 25 695 | 14 959 / 10 736 | 11 497 / 11 849 / 13 236 | bez rozsahu |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 1 100 | 906 | 906 / 1 167 | 1 104 / 829 / 1 135 | 645 až 1 428 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 55 % | 54 % | 54 / 56 % | 55 / 52 / 57 % | 51 až 59 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 6,3 % | 4,4 % | 4,4 / 6,9 % | 6,4 / 4,3 / 6,4 % | 1,8 až 9,4 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 55 % | 54 % | 54 / 56 % | 55 / 52 / 57 % | 51 až 59 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 12 % | 10 % | 10 / 13 % | 12 / 9,2 / 13 % | 7,2 až 16 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 8,06 | 7,94 | 7,78 / 8,12 | 8,00 / 7,62 / 8,14 | 7,38 až 8,52 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 25 % | 26 % | 26 / 23 % | 26 / 27 / 23 % | 20 až 29 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 92 % | 100 % | 100 / 100 % | 91 / 100 / 99 % | bez rozsahu |

### Šev mezi slovy

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,158 bitu | 0,276 bitu | 0,265 / 0,302 bitu | 0,162 / 0,282 / 0,278 bitu | 0,228 až 0,340 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,153 bitu | 0,230 bitu | 0,230 / 0,287 bitu | 0,157 / 0,251 / 0,262 bitu | 0,173 až 0,344 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 159 mbit | 277 mbit | 268 / 302 mbit | 163 / 283 / 278 mbit | 234 až 336 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 4 mbit | 7 mbit | 12 / −8 mbit | 0 / 2 / −6 mbit | −29 až 32 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,10krát | 1,25krát | 1,15 / 1,32krát | 1,14 / 1,13 / 1,28krát | 0,98 až 1,49krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 31 % | 58 % | 59 / 56 % | 30 / 61 / 54 % | 53 až 62 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 až 86 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 1,2 % | 0,8 % | 0,8 / 0,9 % | 1,2 / 0,8 / 1,0 % | 0,8 až 0,9 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,057 bitu | 0,097 bitu | 0,099 / 0,101 bitu | 0,055 / 0,107 / 0,099 bitu | 0,092 až 0,106 bitu |

### Pořadí slov

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,006 bitu | 0,022 bitu | 0,014 / 0,014 bitu | 0,005 / 0,011 / 0,015 bitu | 0,006 až 0,030 bitu |
| návaznost jader | totéž pro jádra slov | 0,004 bitu | 0,007 bitu | 0,004 / 0,009 bitu | 0,003 / 0,003 / 0,006 bitu | −0,001 až 0,014 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,21krát | 1,20krát | 1,20 / 1,35krát | 1,20 / 1,20 / 1,31krát | 1,04 až 1,50krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 1,74krát | 2,42krát | 2,39 / 2,11krát | 1,97 / 2,41 / 1,87krát | 1,80 až 2,73krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,13krát | 1,04krát | 1,03 / 1,05krát | 1,12 / 1,03 / 1,04krát | 0,97 až 1,10krát |

### Stránka a arch

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,54krát | 1,46krát | 1,67 / 1,24krát | 1,46 / 1,68 / 1,40krát | 0,81 až 2,10krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 184 mbit | 170 mbit | 171 / 121 mbit | 154 / 162 / 149 mbit | 71 až 221 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,137 bitu | 0,122 bitu | 0,118 / 0,083 bitu | 0,096 / 0,113 / 0,118 bitu | 0,044 až 0,161 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 2,2 % | 1,4 % | 1,8 / 2,5 % | 2,4 / 2,3 / 2,0 % | 0,3 až 3,6 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,12krát | 1,03krát | 1,04 / 0,98krát | 1,16 / 1,04 / 1,08krát | 0,93 až 1,09krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 1,77krát | 2,54krát | 2,19 / 2,40krát | 1,69 / 2,11 / 2,46krát | 1,83 až 2,90krát |

## Bucket korpus

Co tahle podoba je: [korpusy](korpusy.md#bucket-korpus). Slov v odstavcích: jazyk A 11 133, jazyk B 23 050.

### Znaky a slovo

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 2,11 | 1,85 | 1,85 / 1,94 | 2,11 / 1,80 / 1,93 | 1,76 až 2,03 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 77 % | 80 % | 80 / 79 % | 77 / 80 / 79 % | 75 až 84 % |
| délka slova | průměrný počet znaků ve slově | 3,90 | 4,43 | 4,37 / 4,51 | 3,89 / 4,36 / 4,47 | 4,14 až 4,74 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,33 | 1,44 | 1,44 / 1,52 | 1,34 / 1,44 / 1,48 | 1,36 až 1,59 |
| rozptyl délky, celý text | totéž na celém textu | 1,37 | 1,47 | 1,44 / 1,51 | 1,36 / 1,43 / 1,49 | 1,36 až 1,59 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,77krát | 0,95krát | 0,90 / 0,95krát | 0,77 / 0,90 / 0,94krát | 0,86 až 1,00krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 17 % | 25 % | 24 / 27 % | 17 / 24 / 26 % | 21 až 30 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 51 % | 55 % | 59 / 50 % | 51 / 61 / 51 % | 40 až 68 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,302 bitu | 0,319 bitu | 0,357 / 0,280 bitu | 0,302 / 0,375 / 0,271 bitu | 0,202 až 0,435 bitu |

### Slovník

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 11 133 | 23 050 | 13 451 / 9 599 | 10 330 / 10 633 / 11 856 | bez rozsahu |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 1 645 | 1 418 | 1 418 / 1 711 | 1 664 / 1 339 / 1 682 | 1 125 až 2 004 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 62 % | 63 % | 63 / 63 % | 63 / 62 / 63 % | 60 až 66 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 11 % | 8,0 % | 8,6 / 12 % | 11 / 8,8 / 11 % | 4,3 až 16 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 62 % | 63 % | 63 / 63 % | 63 / 62 / 63 % | 60 až 66 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 18 % | 16 % | 16 / 19 % | 18 / 15 / 19 % | 12 až 22 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 8,60 | 8,57 | 8,31 / 8,69 | 8,52 / 8,13 / 8,72 | 7,88 až 9,12 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 23 % | 23 % | 23 / 21 % | 24 / 24 / 21 % | 19 až 26 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 86 % | 100 % | 100 / 100 % | 86 / 100 / 99 % | bez rozsahu |

### Šev mezi slovy

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,146 bitu | 0,268 bitu | 0,257 / 0,293 bitu | 0,147 / 0,268 / 0,271 bitu | 0,221 až 0,329 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,142 bitu | 0,228 bitu | 0,228 / 0,275 bitu | 0,139 / 0,231 / 0,256 bitu | 0,180 až 0,322 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 147 mbit | 269 mbit | 260 / 294 mbit | 148 / 271 / 270 mbit | 226 až 328 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 5 mbit | 7 mbit | 11 / −10 mbit | 1 / 3 / −3 mbit | −31 až 32 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,31krát | 1,39krát | 1,25 / 1,50krát | 1,37 / 1,23 / 1,45krát | 0,99 až 1,76krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 33 % | 58 % | 60 / 57 % | 32 / 62 / 55 % | 54 až 62 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 58 % | 74 % | 79 / 71 % | 57 / 78 / 72 % | 63 až 86 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 2,3 % | 1,3 % | 1,0 / 1,6 % | 2,4 / 1,0 / 1,5 % | 0,5 až 2,1 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,051 bitu | 0,092 bitu | 0,085 / 0,101 bitu | 0,050 / 0,095 / 0,092 bitu | 0,069 až 0,116 bitu |

### Pořadí slov

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,003 bitu | 0,010 bitu | 0,008 / 0,005 bitu | 0,002 / 0,006 / 0,005 bitu | 0,000 až 0,015 bitu |
| návaznost jader | totéž pro jádra slov | 0,002 bitu | 0,004 bitu | 0,002 / 0,003 bitu | 0,002 / 0,001 / 0,002 bitu | 0,000 až 0,005 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,25krát | 1,21krát | 1,22 / 1,41krát | 1,20 / 1,25 / 1,33krát | 1,02 až 1,60krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 2,04krát | 2,28krát | 2,36 / 2,15krát | 1,83 / 2,15 / 1,96krát | 1,95 až 2,56krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,12krát | 1,02krát | 1,02 / 1,06krát | 1,13 / 1,01 / 1,03krát | 0,97 až 1,11krát |

### Stránka a arch

| míra | co říká | A | B | půlky B | ruce 1 / 2 / 3 | stroj musí být mezi |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,56krát | 1,55krát | 1,63 / 1,45krát | 1,57 / 1,67 / 1,45krát | 1,27 až 1,80krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 176 mbit | 178 mbit | 176 / 137 mbit | 151 / 166 / 155 mbit | 96 až 218 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,133 bitu | 0,132 bitu | 0,125 / 0,093 bitu | 0,091 / 0,122 / 0,120 bitu | 0,054 až 0,171 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 3,3 % | 1,6 % | 4,0 / 0,9 % | 3,5 / 5,1 / 1,5 % | 0,0 až 7,1 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,19krát | 1,05krát | 1,03 / 0,97krát | 1,17 / 1,07 / 1,05krát | 0,89 až 1,13krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 1,37krát | 1,96krát | 1,66 / 1,98krát | 1,30 / 1,64 / 2,00krát | 1,35 až 2,30krát |
