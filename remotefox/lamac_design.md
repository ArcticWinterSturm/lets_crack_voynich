# Lamač: design a dohody

Co o lamači (sudoku po stavech, [popis](remotefox_bruteforcer.md)) platí, co RemoteFox zadal a co je otevřené. Stav k 13. 10. 2026, 12:05. Mění se s každou dohodou; nic z toho ještě neběží.

## Dohody z 13. 10. 2026

1. **Lavice je vlastní znak.** `ch`, `sh`, `ckh`, `cth`, `cph`, `cfh` jdou do lamače jako samostatné znaky. Čtení „lavice je `e e`“ je alternativa, ne hlavní teorie. Noční běh (12.–13. 10.) jel jen pod alternativou, výpisy se přejmenují na `data/state_sudoku_fast_ee_*`.
2. **Lamač si sám vybírá, kolik písmen znak nese.** Klíč každého stavu smí lavici dát jedno, dvě nebo tři písmena (ne nutně `ee`, třeba `en`). Totéž pro rodinu `a`: `ain`, `aiin`, `air`, `aiir`, `al`, `ar`, `am`, `an` jsou každý vlastní znak a každý smí nést jedno až tři písmena. **`air` ≠ `ain`, jistě:** nikdy se neslučují, lamač je smí poslat na totéž písmeno jen tím, že si to klíč vybere. Ostatní glyfy nesou jedno písmeno. Stejnou volnost dostane srovnání s náhodnými stavy i „jeden klíč“, jinak by se zisk nafoukl.
3. **Nula třikrát.** Srovnání s náhodným rozdělením slov do stavů se udělá třikrát, ne jednou, aby bylo vidět, jak kolísá (noc: jednou; +0,24 u staré francouzštiny s místem ve slově se bez toho nedá číst).
4. **Stavy: oboje naráz.** Dosavadních 64 stavů (třída slova × půlka řádku × poslední znak slova před) a vedle toho jemnější počítadlo: čtvrtina řádku místo půlky (4 × 4 × 9 = 144 stavů). Dva samostatné běhy, srovnají se.
5. **Místo ve slově** (varianta POSITION): slovo se rozřízne na začátek, jádro a koncovku a každá část má v daném stavu vlastní klíč, takže `o` na začátku slova smí být jiné písmeno než `o` v koncovce (otázka RemoteFox z 12. 10.: „děláme i replacementy těch věcí kolem kořenů?“). Je to 248 stavů. V noci dala největší zisk (stará francouzština +0,24), běží dál.

## Co z noci platí (alternativa `e e`)

250 řádků rukou 2 a 3, 2 000 000 tahů na žíhání, kontrola prošla ve všech sedmi bězích. Zisk klíčů po stavech nad náhodnými stavy +0,06 až +0,13 bitu (kontrola +0,26 až +1,50); s místem ve slově latina +0,15, stará francouzština +0,24 (kontrola +1,33, +0,53). Slovník sbírá odpad z krátkých slov (`sssiii`, `iiii`, `uuen`), proto má stará čeština 0,52 nad svou kontrolou 0,41. **Čtení: ne**, s výhradou nuly z jednoho zamíchání u staré francouzštiny s místem ve slově. Rukopis se dostane na bity čistého jazyka (3,0 až 3,3) i pod jedním klíčem: text je málo entropický a samotné bity nic neříkají, jen zisk nad nulou a slovník.

## Návrh dalšího běhu (čeká na go)

- Volný klíč (dohoda 2), lavice jako znak (dohoda 1), nula třikrát (dohoda 3).
- Stavy 64 a 144 (dohoda 4), jazyky stará francouzština, latina, střední horní němčina (tři největší zisky z noci): šest procesů.
- Místo ve slově pro starou francouzštinu: sedmý proces.
- VPS čtyři procesy, Pi tři; volný klíč je pomalejší než noc, odhad do večera. Před během krátký test, že kontrola s volným klíčem vrátí zasazený klíč i tam, kde zasazená lavice nese dvě písmena.
- Zápis: I113 za noc (alternativa), I114 za tenhle běh; oddíl Výstupy na [stránce lamače](remotefox_bruteforcer.md); krátce.

## Otevřené

- Jazyky: jen tři, nebo všech pět (stará čeština, střední francouzština navíc = dalších čtyři procesy, nevejde se naráz).
- Horní mez písmen na znak: tři pro lavici i rodinu `a`, nebo víc pro `aiin`/`aiir`.

## Stav kódu

`scripts/state_sudoku.py` a `scripts/state_sudoku_fast.py` jsou v commitnutém stavu (čtou lavici jako `e e`); přepínač pro lavici jako znak jsem napsala a zase stáhla, protože ho nahrazuje volný klíč. Volný klíč není napsaný. Nic neběží.
