# Rám je stav, jádro je obsah

## Myšlenka

Prstenec 3 píše `okeeod` → `lkeeol` → `dkedar` (prstenec 1 nad ním `rkedam`): jedno jádro (`k` a běh `e`), přední rámy `o l d r` jsou místa 1 až 4 řady sedmnácti po pořádku, zadní rámy `od ol dar dam`. Písař píše jednotku otevřeného textu jako jádro (pevný klíč) a rám podle toho, kde kolo stojí; místo se posouvá po řádku (I95) a na novém řádku začíná znovu. Luštit = číst jádra klíčem, rám je jen stav.

## Jak

- Rukopis v abecedě kola podle kanonu (`canon_alphabet.unit_readings`): `ee` dvě `e`, znak v lavici `e` + znak + `e` v libovolném pořadí, lavice se `s`, `r` nebo `d` devět čtení, rodina `a` jedna jednotka, holé `c` před vysokým znakem načatá lavice, `k`/`t` a `p`/`f` zvlášť, `q` se nechává. Slovo jednoho zápisu bere čtení jádra, které nejčastěji píšou jednoznačná slova knihy.
- **Jádro** = úsek od prvního do posledního vysokého znaku nebo lavice se znakem, s během `e` vedle něj; před ním přední rám, za ním zadní. Slovo bez vysokého znaku a lavice: jádro je první běh `e`, jinak prázdné jádro.
- Ruce 2 a 3: 2 277 řádků, 22 064 slov, 441 typů jádra, prázdné jádro 24,7 %.
- **Lamač:** posloupnost jader všech slov v pořadí, řádky celé, pod trigramy jazyka (`lamac.Scorer`). `cap1`: jádro → 0 nebo 1 písmeno, písmeno nejvýš na jednom jádru; `cap2`: písmeno nejvýš na dvou jádrech; `unit`: 1 až 3 písmena na jádro; `frame`: klíč zvlášť pro každou třídu předního rámu.
- **Nula:** jádra zamíchaná jen mezi slovy téže ruky se stejným předním rámem a stejným místem v řádku (místa od 8 jako jedno). Drží rámy, šev, místo v řádku, stránky, prázdná jádra a počet každého typu jádra. 4 losy, 400 000 tahů.
- **Skóre:** zisk = bity na jádro nuly − bity na jádro textu (jako s3b). Předpověď „platí“: zisk aspoň 3× rozpětí losů nuly a nad +0,05.
- 9 jazyků: latina, kastilština, raná nová horní němčina, střední francouzština, středověká italština, střední angličtina, střední horní němčina, okcitánština, stará čeština.

## Kontrola

Skutečné řádky a rámy vzorku, jádra nahrazená textem jazyka drženým stranou: jedno písmeno na slovo s jádrem pevným klíčem písmeno → jádro, podíl F slov jako výplň (jádro z rukopisu bez písmene), 4 % jader špatně, 2 % písmen vynechaných. Navíc rukopis s jádry jednou zamíchanými jako v nule (zisk má být ~0).

- **`cap1` prošla.** Latina: F 0,3 +0,220, 14 ze 16 nejčastějších písmen zpět; F 0,5 +0,085 (rozpětí 0,014), 13 ze 16; zamíchaná jádra +0,003. Ostatních 8 jazyků: F 0,3 prošla v 8 z 8 (+0,095 až +0,313), F 0,5 v 5 z 8, zamíchaná jádra nic v 8 z 8.
- **`cap2` a `unit` neprošly:** skóre dá klíči zhroucenému na častá písmena 3,65 bitu na jádro, zasazenému klíči 4,22.
- **`frame` neprošla:** F 0,5 +0,046, 3 ze 16 písmen; zamíchaná jádra +0,019 při rozpětí 0,054.

## Co vyšlo

Rukopis, `cap1`: zisk −0,019 až +0,011 při rozpětí nul 0,003 až 0,011, ve všech 9 jazycích v rozpětí (latina −0,006, kastilština −0,019, střední francouzština +0,008, středověká italština +0,011). Přečtený proud je kaše (latina `sssis esses sssui …`).

Verdikt: **ne** pro `cap1` (jádro = jedno písmeno pevným klíčem, rám jen stav); `cap2`, `unit` a `frame` bez verdiktu (kontrola neprošla).

Varianta `shift` (25. a 26. 10., [I191](../../archiv/EXPERIMENTY_do_2026-10-29.md#ram-je-stav-jadro-cte-klic-otoceny-po-tride-ramu-i191)): jeden klíč jádro → buňka, buňky seřazené po řadě, po prstenci 3 nebo v mřížce znak × počet `e`, klíč otočený o posun podle třídy předního rámu. Kontrola čte zasazený text do 60 % slov výplně a zamíchané pořadí buněk padá (1 ze 16 písmen); rukopis ve všech 29 bězích (ruce 1 až 3, ruce 2+3 v 9 jazycích, pět stránek, stránky zvlášť) v nule: **ne do 60 % výplně**, nad tím je test slepý (rukopis v režimu I140 nejde od nuly odlišit). Pevný klíč v téže kostře čte zasazený text do 50 % výplně; podmínka „zasazený klíč musí projít“ u částečné šifry přefitování neměří.

## Co z toho plyne pro stroj

Jádro samo, čtené jedním klíčem přes celou knihu, jazyk nenese, ani když se rám bere jako stav a nula drží rámy, šev i místo v řádku. Obsah tedy buď mění význam se stavem jinak než výměnou celé tabulky, nebo není v jádru jako jedno písmeno.

## Meze

- Klíč je jeden pro celou knihu; homofony a klíč po třídě rámu bez prošlé kontroly.
- Řez jádra je pevný (první až poslední vysoký znak nebo lavice); jádro jako celek s rámem (víc písmen) jen ve variantě `unit`, která kontrolou neprošla.
- F 0,5 prošla jen v 6 z 9 jazyků; řidší šifra může propadnout.
- FAKTA I149.

## Soubory a kódy

- Script: `scripts/archive/lamac_ramstav.py` (`--check`, `--variant cap1|cap2|unit|frame`).
- Výpisy: kontrola latiny `data/results/2026-10-21_lamac_ramstav/2026-10-21_lamac_ramstav_check/lamac_ramstav_check_run.txt`, kontroly ostatních jazyků `data/lamac_ramstav_check_cap1_<jazyk>_<plant>_run.txt`, rukopis `data/lamac_ramstav_cap1_<jazyk>_run.txt`, souhrn všech 9 jazyků `data/results/2026-10-21_ramstav_check/ramstav_check_0627.txt`.
- Starší test jádra ve čtení před kanonem: [jádro slova](jadro.md) (I121).

Stav: **hotovo** pro `cap1` (21. 10.) a `shift` (26. 10.).
