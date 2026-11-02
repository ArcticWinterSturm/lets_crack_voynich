# Analýza kola: pokusy v2

Pokusy s kolem f57v a listem f66r od 26. 10. 2026, kdy RemoteFoxova teorie stojí jako jeden dokument: [RemoteFoxova teorie](remotefox_teorie.md). Starší pokusy jsou v [pokusech do 25. 10.](remotefox_analyza_kola_pokusy.md). Každý zápis: otázka, výsledek s čísly a verdiktem, meze, soubory; kódy jsou řádky `docs/FAKTA.md`. Slova a položky v abecedě kola.

Od 2. 11. 2026 se kolo čte jinak na dvou místech ([tabulka čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis), řádky 12 a 14): dvanácté místo řady a znak čtvrtého prstence za `ar` `o` zkusmo `s?` místo `r?`, `dar` čtvrtého prstence jako `d` `as` (36 položek místo 35). Zápisy do 1. 11. včetně jsou měřené na čtení do té doby a přepočítané nejsou (např. 195 položek kola je teď 196).

### Atlas kola a dvě pravidla nad ním (I197, I198)

Odkud na kole musí písař vzít kusy každého slova f66r a 200 nejčastějších slov knihy? A sdílejí ty kusy jedno pravidlo, nebo jeden posun řady na stránku?

**Výsledek:** **ne** pro obě pravidla. Sdílené pravidlo skládání (23 vztahů mezi kusy) nejvýš z 3,1 v jedné nule ze 184 testů; posun řady na stránku 0,81 proti 0,80 ± 0,03, když se posuny permutují mezi slovy. Atlas sám je nástroj, ne měření.

**Meze:** atlas nemá počet `e` s místem, „pod čím po otočení“ ani směr zobáčků; jediný opakující se kandidát „posun řady −8“ z 2,2 až 2,8, nestavět.

**Soubory:** `scripts/analysis/kolo/wheel_atlas.py`, `data/results/2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_f66r/wheel_atlas_f66r.md`, `scripts/analysis/kolo/wheel_atlas_rules.py`, `scripts/analysis/kolo/wheel_atlas_page_turn.py` s výpisy.

### Úhly glyfů a pravítko (nástroj)

RemoteFox: „nit do středu kola, nebo pravítko, a opisovat, co je na druhé straně, a půlku z toho slova“. Změřený úhel každého glyfu na skenu a kolo jako disky, které se otáčejí po úhlech (`box.sources.wheel`, `box.wheel`).

**Výsledek:** 476 glyfů ve 195 položkách, řezy uvnitř položek prstenců s mediánem ±0,10 až 0,15°, střed ±0,4°. Co z toho vyšlo: nulová poloha 308 až 309,5° (nit na 309° protne `v` na prstenci 1, místo 1 řady `o`, `daiin` na prstenci 3 a `v` na prstenci 4; `dairal` začíná na 309,5°); pravítko na 202,3° protne `okeey` a naproti na 22,3° `okey` (prstenec 1, 178,5° od sebe); jediné `q` prstenců 1 až 4 je v `qokar` (prstenec 1, 226,9°, čtvrtina 4).

**Meze:** u spoje glyfů (lavice, šibenice se smyčkou) posun až ~0,5°; jednotka na čáře jde celá do jedné půlky. Ukázka na f76r.3 je bez nuly: `qokey` jedna čára složí ze dvou kusů 4×, `qokeey` ani jednou.

**Soubory:** `scripts/f57v_glyph_angles.py`, `data/results/2026-10-26_f57v_glyph_angles/f57v_glyph_angles_run.txt`, `scripts/box/wheel/README.md`, `scripts/analysis/kolo/f76r_ruler_line.py`, `data/results/2026-10-26_f76r_ruler_line/f76r_ruler_line_run.txt`.

### Výstupní prstenec jako skrytý stav, graf postav (I211, I212)

Vysvětlí slova líp skrytý stav „ze které části kola písař opisuje“ (výstupní prstenec, čtvrtina, nebo vstupní → výstupní prstenec) než totéž kolo s položkami rozdanými znovu mezi prstence? A jdou přechody mezi stavy sousedních slov po grafu postav středu?

**Výsledek:** emise **platí**: slova jdou z kusů jednoho prstence líp než na přeházeném kole, z 4,1 / 5,3 / 6,9, f66r 7,9; nejlíp všude vstupní → výstupní prstenec, slova berou hlavně z prstenců 1 a 3 (f66r 0,55 / 0,34), řadu jako výstup model nevybere nikde. Na f66r třeba `daiin` = celá položka `daiin` (prstenec 3), `qokeeey` = začátek `qokar` + konec `peeeey` (oba prstenec 1). Graf postav **ne**: z 0,3 / 0,6 / −3,1 při síle 1,00, f66r −2,3 slabé (síla 0,12).

**Meze:** emisi projde i plant se stavem losovaným po každém slově (z 3,6 a 9,3), takže měří, že slova jdou z kusů jednoho prstence, ne sled stavů. Bez otáčení disku; 14 až 19 % slov únikem.

**Soubory:** `scripts/analysis/kolo/wheel_ring_state.py`, `data/results/2026-10-26_wheel_ring_state/wheel_ring_state_run.txt`.

### Žvatlání jako krok na kole (I213)

RemoteFox: „`qokeey qokey qokeed okedy` … hodně umělá slova“. Jsou malé změny mezi skoro stejnými sousedními slovy řádku kroky na kole (sousední nebo protější položka) víc, než dá přeházené kolo?

**Výsledek:** **slabé**, kontrola neprošla (plant 2 z 5). Žvatlání je skutečné a místní: 17 až 21 % sousedních dvojic je skoro stejných (ruce 0,21 / 0,19 / 0,18, f66r 0,17), slova přeházená ve stránce 0,11 až 0,17 (z 3,4 až 11,1), latina 0,25 %. Geometrie kola v nich není (z −0,7 až −1,5 proti přeházenému kolu); záměna šibenic `k t p f` je proti libovolným změnám častá (z 19 / 27 / 30). `qokeey` → `qokey` vezme `okeey` a `okey`, které stojí naproti; mimo tuhle dvojici nic (z −0,2 až +0,4).

**Meze:** kontroly obou pojmenovaných hypotéz (naproti, `qo` ve čtvrtině `qokar`) taky neprošly (34 a 35 ze 40). `qo` ve čtvrtině `qokar`: z −0,2 / −0,1 / −1,6.

**Soubory:** `scripts/analysis/lavice/neighbour_wheel_steps.py`, `data/results/2026-10-26_neighbour_wheel_steps/neighbour_wheel_steps_run.txt`.

### Znak před řádkem a popisky od čáry začátku (I210)

Předtesty 1 a 2 vlny 1. Nese znak navíc před řádkem informaci o slovech od druhého dál, když první slovo známe? Pokračují popisky za `o` místy řady `l d r k t` víc než text?

**Výsledek:** znak před řádkem **nerozlišitelný za švem** (⚠): pod nulou stránka × poslední jednotka prvního slova S +3,5 sd, nese ho jen první jednotka 2. slova (+3,2 sd); od 3. slova +1,4 sd. Může jít cestou znak → začátek 1. slova → začátek 2. slova (žvatlání), kterou nula nedrží. Popisky **nepodporuje, slabé**: za `o` 0,765, slova v `o` uprostřed řádku 0,767, nula 0,838.

**Meze:** f66r (32 řádků) a f49v (26) samy pod rozlišením; jemnější nula by s 508 řádky skoro nic nepohnula; popisky bez plantu.

**Soubory:** `scripts/analysis/f66r/column_char_line_info.py`, `data/results/2026-10-26_column_char_line_info/column_char_line_info_run.txt`.

### Geometrické hledání, vlna 1

RemoteFoxova teorie, klíč ze sloupce f66r, 10 368 strojů (nit / pravítko / bez čáry, celá položka / půlka, krok 9 hodnot, disky 12|34 a 1|2|34), čtení zpět latinským LM.

**Výsledek: slabé, stránka nepřečtena (I223).** Pravé kolo nečte f66r líp než přeházená kola (830 proti 925 bitům), přeházené znaky sloupce ani přeházené řádky; zasazená latina téhož tvaru se najde a přečte (+1 855 bitů, zpět 43 % písmen). Jeho sázka (12|34, vstup řada, celá položka nebo půlka, krok o místo) byla uvnitř a stránku nepřečetla.

**Meze:** vylučuje jen tyto kombinace os; zbývá většina os (slabika / slovo, další rozdělení disků, výstupní prstenec, graf postav, nápisy středu, zobáček jako skok, místo 16 jako znak lavice, `e` a `i` z kola). Varianta „jeden znak“ neposouzena.

## Slova kola, která text nepíše (26. 10., popis)

RemoteFox: je na kole slovo, které se nepoužívá, ani jeho části? Slova prstenců 1, 3, 4 proti textu (jeho čtení kde je, EVA, bez f57v).

**Výsledek:** 11 z 55 slov text nepíše ani celé, ani jako část: `soeos`, `soefchees`, `defo`, `rkedam`, `dkals`, `pchchy`, `shkeal`, `dydas`, `sher` (prstenec 1), `dkedar`, `deeodal` (prstenec 3); prstenec 4 text píše celý. Každé z nich se dá rozříznout na začátek a konec, které text zná (`rke|dam`, `dke|dar`, `pch|chy`, `dee|odal` …): pravé půlky jsou běžné konce slov (`dar` 731, `chy` 942, `al` 2 097), levé vzácné začátky (`rke` 1, `dk` 19). U dlouhých slov to přeházená písmena skoro nedají (`soefchees` 1 %, `rkedam` 13 %).

**Meze:** popis bez registrace a bez nuly slov; směr (kniha skládá z kola, nebo kolo z knihy) to nerozhodne, to umí jen čtení zpět ve vlně 1. Podporuje kus „půlka za nití“.

**Soubory:** výpočet Fable v rozhovoru 26. 10.; zápis `~/.claude` předávky (mimo repo).

## Co kolo složit nemůže (26. 10., popis)

RemoteFox: co je v knize, co kolem složit nemůžeš, když takhle nadělíš znaky? Kusy = začátky a konce (≥ 2 znaky) všech slov prstenců 1, 3, 4, slova textu skládaná z nich za sebou (EVA, bez f57v).

**Výsledek:** ze samotných půlek nejde složit 64 % typů slov (38 % výskytů). S přidanými samostatnými značkami prstenců 1, 3, 4 už jen 19 % typů (9 % výskytů) a zbytek je skoro jen vysoký znak v lavici: `chckhy`, `cthy`, `chcthy`, `shckhy`, `cthol` … Kolo tedy složí knihu až na lavici s vysokým znakem. Zbytek mimo lavici (`pol`, `oiiin`, `shan`) bylo jen dělení v EVA: v kanonu je `p` značka a rodina `a` jeden znak, a ten zbytek zmizí (RemoteFox). S `e` jako značkou stavu (hypotéza, test běží) by zmizela i lavice a kolo by složilo všechno, což jen potvrzuje, že skladba sama nic nedokazuje. Přesněji podle jeho pravidel (značky prstenců smí samy, lavice stranou): bez lavice zbývá 2,9 % výskytů, a to `p` samostatně (kolo má na místě 9 jen `f`, ~180 výskytů), rodina `a` bez `i` (`an`: `dan`, `chan`, `qokan`, `shan`, ~120 výskytů; kolo má rodinu `a` jen s `i`) a přepisové drobnosti (`g`, holé `c`, ~60). S `p` = `f` a `g` = `m` je jediný tvar, který kolo neukazuje, `an` bez `i`; sedí to k jeho podezření o počtu `i` (test `i_pocet_stav` zadaný).

**Meze:** popis bez nuly; v EVA zápise (v kanonu je lavice `e`+znak+`e` a zvláštní případ by zmizel, to je hypotéza `e_znacka_stavu`, test běží). Směr „kniha z kola“ je RemoteFoxův prior („sepsat kolo, co skládá text, je easy“), ne nález.

