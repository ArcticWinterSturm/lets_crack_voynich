# Referenční tabulky měr

Výsledky pro čtvrtý box [systému měření](../../SYSTEM.md): co naměří stejná sada měr na každé z 5 podob rukopisu. Proti těmhle číslům se zkoušejí stroje. Stránku vyrábí `scripts/metrics.py markdown` z `data/metrics/tables/`; ručně se neupravuje.

## Jak tabulky číst

Každý řádek je jedna míra, každá tabulka jedna skupina měr. Co která míra počítá podrobně, je v [seznamu měr](miry.md).

Stránka má dvě osy. **Korpus** říká, jak je text upravený (jak je psán, očištěný, opatrně nebo volně rozdělený, rozdělený na samostatná slova); každý korpus má níž vlastní oddíl. **Sloupce** uvnitř oddílu říkají, která část rukopisu se měřila:

- **A, B:** dva „jazyky“ rukopisu, tedy dvě skupiny stránek, které se liší slovníkem a pravopisem (A píše hlavně ruka 1, B ruce 2 a 3). Měří se jen text odstavců, bez popisků.
- **Půlky B:** jazyk B rozdělený v půli na první a druhou část. Rozdíl mezi nimi ukazuje, jak moc míra kolísá uvnitř jednoho textu.
- **Ruce 1 / 2 / 3:** tři písaři, kteří napsali většinu textu.
- **Stroj musí být mezi:** rozsah, do kterého se musí vejít stroj, aby v té míře „seděl“. Bere se od nejnižší po nejvyšší hodnotu z B a jeho dvou půlek a na obě strany se rozšíří o jejich rozpětí, nejméně o 5 % hodnoty.
- **Jednotky:** procenta jsou podíly; bity a milibity říkají, kolik informace jedna věc nese o druhé (0 = nic); „krát“ je poměr proti náhodě nebo proti zamíchanému textu (1 = jako náhoda).

Příklad, šev v podobě „jak je psán“: poslední znak slova říká o prvním znaku dalšího slova 0,137 bitu v jazyce A a 0,244 bitu v jazyce B. Půlky B mají 0,239 bitu a 0,258 bitu, takže stroj sedí, když má 0,221 bitu až 0,277 bitu. Stroj bez švu (0 bitů) na té míře padá.

Druhý příklad, slova psaná jednou: v prvních 9 000 slovech B se 66 % různých slov vyskytne jen jednou; stroj musí mít 63 % až 70 %.

## Čtyři korpusy vedle sebe

Od 5. 10. 2026 je jich pět: přibyl rozdělený na samostatná slova (nadpis zůstal kvůli odkazům, které na něj vedou). Jazyk B (text odstavců), každý sloupec jedna podoba rukopisu. Tady je vidět, co která úprava textu s mírou udělá. Podrobné tabulky s jazykem A, půlkami, rukama a rozsahem pro stroje jsou pod tím, pro každý korpus zvlášť.

### Znaky a slovo

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova |
|---|---|---|---|---|---|---|
| bity na znak | kolik informace nese jeden znak, když znám znak před ním | 1,89 | 1,84 | 1,79 | 1,82 | 1,82 |
| pevnost pozic znaků | jak často stojí znak na svém obvyklém místě ve slově (začátek, vnitřek, konec) | 80 % | 81 % | 82 % | 79 % | 81 % |
| délka slova | průměrný počet znaků ve slově | 4,50 | 4,46 | 3,71 | 3,56 | 3,97 |
| rozptyl délky slova | jak moc se délky slov liší (první část textu) | 1,54 | 1,54 | 1,58 | 1,55 | 1,53 |
| rozptyl délky, celý text | totéž na celém textu | 1,57 | 1,58 | 1,63 | 1,60 | 1,59 |
| délka nejčastějších slov | délka dvaceti nejčastějších slov proti průměru; pod 1 jsou častá slova kratší | 0,95krát | 0,95krát | 0,94krát | 0,91krát | 0,92krát |
| slova mimo vzorec | slova, která nejdou zapsat jako přední kus + počet `e` + zadní kus | 28 % | 27 % | 8,0 % | 1,7 % | 16 % |
| čtyři nejčastější jádra | kolik slov má jedno ze čtyř nejčastějších jader | 54 % | 54 % | 70 % | 73 % | 62 % |
| vazba předního a zadního kusu | co přední kus slova říká o zadním | 0,326 bitu | 0,341 bitu | 0,724 bitu | 0,722 bitu | 0,482 bitu |

### Slovník

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova |
|---|---|---|---|---|---|---|
| slov ve vzorku | kolik slov se měřilo | 23 084 | 22 873 | 27 485 | 28 621 | 25 695 |
| různých slov | kolik různých slov je v prvních 9 000 slovech | 1 732 | 1 595 | 941 | 794 | 906 |
| z nich jednou | kolik z těch různých slov se vyskytne jen jednou | 66 % | 65 % | 61 % | 54 % | 54 % |
| jednou ze všech slov | jak často čtenář narazí na slovo, které se už neopakuje | 11 % | 9,8 % | 4,9 % | 3,2 % | 4,4 % |
| jednou z různých slov (síto) | totéž jako „z nich jednou“, na prvních 9 000 slovech | 66 % | 65 % | 61 % | 54 % | 54 % |
| různých slov na slovo textu | bohatost slovníku na prvních 9 000 slovech | 19 % | 18 % | 10 % | 8,8 % | 10 % |
| entropie slov | jak rovnoměrně se slova střídají, v bitech na slovo | 8,91 | 8,72 | 7,50 | 7,38 | 7,94 |
| deset nejčastějších slov | kolik textu dělá deset nejčastějších slov | 23 % | 25 % | 34 % | 34 % | 26 % |
| slova známá z B | kolik slov vzorku se vyskytuje i v jazyce B | 100 % | 100 % | 100 % | 100 % | 100 % |

### Šev mezi slovy

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova |
|---|---|---|---|---|---|---|
| šev | co poslední znak slova říká o prvním znaku dalšího, nad zamíchaný text | 0,244 bitu | 0,242 bitu | 0,352 bitu | 0,408 bitu | 0,276 bitu |
| vazba přes mezeru (síto) | totéž bez odečtení náhody | 0,239 bitu | 0,219 bitu | 0,291 bitu | 0,360 bitu | 0,230 bitu |
| šev uvnitř řádku | šev jen mezi slovy téhož řádku | 247 mbit | 244 mbit | 353 mbit | 410 mbit | 277 mbit |
| šev přes konec řádku | šev mezi posledním slovem řádku a prvním slovem dalšího | 5 mbit | 6 mbit | 8 mbit | 7 mbit | 7 mbit |
| poslední znak proti slovu | kolikrát líp předpoví začátek dalšího slova poslední znak než celé slovo | 1,38krát | 1,30krát | 1,17krát | 1,12krát | 1,25krát |
| `qok` po `-y` | jak často má slovo na `k` po slově na `-y` podobu `qok` | 59 % | 59 % | 58 % | 59 % | 58 % |
| `ok` po `-n` | jak často má slovo na `k` po slově na `-n` podobu `ok` | 74 % | 74 % | 74 % | 74 % | 74 % |
| `ch` s předponou | jak často má slovo na `ch` před sebou `o` nebo `qo` | 1,0 % | 1,0 % | 0,9 % | 1,1 % | 0,8 % |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího slova | 0,082 bitu | 0,085 bitu | 0,116 bitu | 0,112 bitu | 0,097 bitu |

### Pořadí slov

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova |
|---|---|---|---|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | 0,005 bitu | 0,004 bitu | 0,031 bitu | 0,045 bitu | 0,022 bitu |
| návaznost jader | totéž pro jádra slov | 0,003 bitu | 0,002 bitu | 0,011 bitu | 0,012 bitu | 0,007 bitu |
| opakované dvojice | kolikrát častěji se dvojice sousedních slov opakuje než v zamíchaném textu | 1,24krát | 1,19krát | 1,13krát | 1,13krát | 1,20krát |
| slovo ob jedno | kolikrát častěji se slovo vrátí ob jedno, než by dal samotný šev | 2,47krát | 2,45krát | 2,27krát | 2,10krát | 2,42krát |
| shoda koncovek sousedů | kolikrát častěji mají sousední slova stejnou koncovku než náhodou | 1,04krát | 1,04krát | 0,99krát | 0,95krát | 1,04krát |

### Stránka a arch

| míra | co říká | jak je psán | očištěný | opatrně rozdělený | volně rozdělený | rozdělený na samostatná slova |
|---|---|---|---|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích 200 slov; 1 = hod mincí | 1,54krát | 1,50krát | 1,34krát | 1,33krát | 1,46krát |
| obliba koncovek | co blok sta slov říká o koncovce slova | 169 mbit | 168 mbit | 161 mbit | 159 mbit | 170 mbit |
| arch → zadní kus | co blok 300 slov říká o zadním kusu slova | 0,123 bitu | 0,130 bitu | 0,125 bitu | 0,131 bitu | 0,122 bitu |
| vlastní opakovaná slova | kolik úseků po 90 slovech má slovo, které se opakuje jen v nich (téma) | 1,6 % | 1,6 % | 1,0 % | 0,0 % | 1,4 % |
| slova vázaná na úsek | kolikrát víc se slova drží svého úseku než při rozdání náhodou; 1 = žádné téma | 1,10krát | 1,04krát | 1,04krát | 1,04krát | 1,03krát |
| jednou: začátek řádku | kolikrát častěji stojí slovo psané jednou na začátku řádku než uvnitř | 2,43krát | 2,11krát | 2,57krát | 2,50krát | 2,54krát |

## Souvislý a kresbou přerušený text vedle sebe

Za kresbou uprostřed řádku písař začíná znovu jako na začátku řádku, takže stránka s kresbami má víc začátků a konců psaní. Tři vzorky to drží zvlášť: **B souvislý** jsou řádky bez kresby na stránkách receptů, čistého textu a lázní; **A nepřerušené** a **A přerušené** jsou řádky jazyka A bez kresby a s kresbou. Řádek zůstává řádkem, vzorek je jen výběr řádků. Vzorky jsou různě dlouhé (počet slov je v tabulce) a míry slovníku na délce závisí; srovnání na stejné délce je v [krajních korpusech](../pozorovani/krajni_korpusy.md).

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
