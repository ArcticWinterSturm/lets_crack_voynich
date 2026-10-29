# Slotový stroj s obsahem (kolo-assembly dopředu)

## Myšlenka

Obrátit pořadí: místo luštit rukopis zařízením z kola napřed najít *jakýkoli* malý stroj, který nese otevřený text a píše text tvaru rukopisu, a teprve ten přiřadit dílům kola. Každá rodina z kola dosud končí na 10 až 20 z 36 měr a mine vždy totéž: stavbu slova (pozice znaků, „mimo vzorec“), šev, lokalitu (shluky, barva odstavce, obliba archu) a `k`-kmeny po `-y`/`-n` ([brána kostry, I135](../../archiv/EXPERIMENTY_do_2026-10-29.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135), staženo). Stroj je proto slotový: slovo = předpona + jádro + koncovka ze sad, písmena otevřeného textu volí jádro (a se skupinou i koncovku nebo předponu), šev, místo v řádku a stránka nastavují zbytek. Návrh „kolo-assembly“ je RemoteFoxův (16. 10.), tohle je jeho dopředná půlka.

## Jak

- **Stroj** (`scripts/archive/wheel_assembly.py`): 16 parametrů, každý hypotéza čitelná slovy: písmen na slovo 1 až 3 nebo celé slovo jako jednotka; tabulka jader 10 / 25 / 50 / 100 nejčastějších jader tréninkové půlky; koncovka podle písmene, počítadla v řádku, švu nebo stránky; předpona podle švu z kola (prstence 1 a 3), švu naučeného z knihy, písmene, jen na začátku řádku, nebo žádná; pravděpodobnost švu 1,0 / 0,8 / 0,6; písmeno navíc na začátku řádku 0 / 25 / 50 %; otočení tabulky po slově o 0 až 3; nový start po řádku; nastavení po stránce; homofony; tiché písmeno 0 / 10 / 20 %; posun koncovky po čtvrtinách řádku; ozvěna slova; kolísání písaře (`e`, `i` ± 1); sdružená volba `qo`/`o` před `k`-jádrem po `-y`/`-n`.
- **Sady** z tréninkové půlky knihy (sudé stránky B, podoba `careful`, sloučené volné tvary); klíč podle četnosti (nejčastější písmeno → nejčastější jádro), nastavení otáčí index.
- **Otevřený text** stará francouzština (odložená slova), 3 000 slov do řádků a odstavců knihy; odstavec = stránka.
- **Míra** 36 měr `metrics.measured` proti rozsahům tréninkové půlky (`even`, `q0`, `q2`); 24 měr řídí hledání (OPT), 12 je odložených (VAL), aby bylo vidět, jestli se stroj naučil tvar, nebo tabuli. Strop: liché stránky proti týmž rozsahům **34/36**. Pokrytí = podíl slov lichých stránek, která stroj umí napsat.
- **Hledání** žíhání, 600 tahů na seed, 24 seedů; tah = zašifruj 3 000 slov a změř (asi 2 s).
- **Nula** totéž hledání proti rozsahům z knihy se zamíchanými glyfy uvnitř slov (slovník a délky zůstanou, stavba slova zmizí), 8 seedů po 400 tazích.
- **Kontrola** zasazený náhodný stroj píše tři okna, rozsahy jsou z nich, hledání startuje jinde a musí dojít na ≥ 30/36; 8 seedů.

## Kontrola

| kolo | kontrola prošla | všech měr | parametrů shodných se zasazeným |
|---|---|---|---|
| 1 (13 parametrů) | 4 z 8 | 19 až 35, medián 28,5 | medián 8 z 13 |
| 2 (16 parametrů) | 5 z 8 | 14 až 34, medián 32 | medián 10 z 16 |

Hledání tedy stroj své třídy najde, když tam je; 400 tahů někdy nestačí (žíhání uvízne na 14 až 22).

## Co vyšlo

| cíl | kolo 1: všech měr (24 seedů) | kolo 2: všech měr (24 seedů) | pokrytí |
|---|---|---|---|
| rukopis (strop 34) | 10 až 16, medián 14 | **12 až 20, medián 15,5** | 0,80 až 0,96 |
| zamíchané glyfy (nula) | 12 až 17, medián 13,5 | 10 až 17, medián 14 | 0,17 až 0,31 |

- **Verdikt: staženo** (19. 10., [FAKTA N23](../../FAKTA.md#n-stazene-a-opravene-zavery-nevracet-se-k-nim)): test četl rukopis jedním čtením na knihu a skládal slovo z pevných sad; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola. Čísla jako data: slotový stroj s obsahem dojde proti rukopisu nejvýš na 20/36 (seed 103: jednotka slovo, 100 jader, předpona ze švu kola 0,8, koncovka podle písmene, sdružené `qo`/`o`, kolísání 0,1, nastavení po stránce), medián 15,5; proti textu bez stavby slova 14. Rukopis leží na úrovni nuly, strop je 34. Odložené míry: nejvýš 6 z 12.
- **Co blokuje ve všech 24 seedech kola 2:** čtyři nejčastější jádra pod 0,65 (24/24), vazba předpona × koncovka 0,3 bitu proti 0,62 až 0,77 (24/24), návrat ob jedno 0 proti 1,8 až 2,2 (22), poslední znak předpovídá slovo moc (20), shluky častých slov 1,0 proti 1,55 až 1,89 (20), „mimo vzorec“ nad 0,10 (20), deset nejčastějších slov kryje míň než 29 % (19), hapaxy pod 57 % (17). V kole 1 navíc `qok` po `-y` a `ok` po `-n` (24/24, sdružená volba to spravila), klima koncovek a obliba archu (24/24), předpona před `ch`-jádrem, kterou kniha nepíše (22).
- **Co z toho plyne pro stroj:** obsah z jazyka dává stroji buď málo opakování (hapaxy 29 %, shluky 1,0, návrat ob jedno 0) nebo moc pořadí slov (0,13 bitu proti ≤ 0,034); rukopis má obojí naráz: strmou hlavu slovníku s lokálními shluky a žádné pořadí. Uvnitř slova nejsou sloty nezávislé: předpona jde s typem jádra (`k`-jádra berou `qo`/`o`, `ch`-jádra nic) a s koncovkou.

## Meze

- Sady jader, koncovek a předpon jsou z knihy (tréninková půlka), ne z kola; z kola je jen šev prstenců 1 a 3. Pokrytí a strop se měří na lichých stránkách, které stroj neviděl.
- 36 měr je 36 měr: stroj tuněný na 24 z nich dosáhl na odložených 12 nejvýš 6; ověření jinou sadou měr (otisky mechanismu I128) neproběhlo.
- Hledání 600 tahů, 24 seedů, jeden jazyk; kontrola prošla v 4 a 5 z 8.
- Práh „≥ 30/36“ pro kontrolu je volba (strop rukopisu 34).

## Soubory

- Scripty: `scripts/archive/wheel_assembly.py`, `scripts/archive/wheel_assembly_summary.py`, `tests/archive/test_wheel_assembly.py`.
- Výpisy: `data/results/2026-10-19_wheel_assembly/wheel_assembly_run.txt` (obě kola, běh po běhu s tabulkou měr nejlepšího programu), `data/results/2026-10-19_wheel_assembly_summary/wheel_assembly_summary_run.txt`.
- FAKTA: I136. Zápis: [EXPERIMENTY](../../archiv/EXPERIMENTY_do_2026-10-29.md#slotovy-stroj-s-obsahem-nedosahne-tvaru-rukopisu-i136).

Stav: **staženo** (19. 10. 2026, [FAKTA N23](../../FAKTA.md#n-stazene-a-opravene-zavery-nevracet-se-k-nim)): test četl rukopis jedním čtením na knihu a skládal slovo z pevných sad; kolo přitom píše slovo po krocích (`e` dvakrát = `ee`, `e`+`d`+`e` = lavice s `d`), takže „ne“ je vlastnost testu, ne kola.
