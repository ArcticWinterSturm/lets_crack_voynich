# 2026-12-04 carrier_stem_walk

```toml
jmeno = "carrier_stem_walk"
datum = 2026-12-04
co = "Brána před stavbou postupu „nosný kmen a úprava“: jdou kmeny po sobě jdoucích slov řádku po sousedních položkách jednoho prstence kola f57v?"
otazka = "Je mezi dvojicemi po sobě jdoucích slov řádku, která obě mají kmen některé položky prstence, víc dvojic, které stojí na téže položce nebo jdou o jednu položku dál, než na kole se stejnými položkami jinde?"
mira = "Kmen slova i položky kola jedním pravidlem ve čtyřech úrovních (N1 předpona `qo` / `o` / `y` před vysokým znakem nebo `ch` / `sh` pryč; N2 navíc běh `e` = jedno `e`; N3 navíc `f` = `p`, `aiin` = `ain`, konec `-edy` / `-dy` → `y`; N4 navíc `-ey` → `y`). Slovu množina položek prstence se stejným kmenem; dvojici po sobě jdoucích slov řádku, která obě položku mají, nejbližší krok. Hodnota = podíl dvojic, které stojí nebo jdou o jednu položku po směru čtení prstence (a totéž proti směru). Vedle: krok o jednu sám, krok v ±1 a ±2, nejdelší běh v řádku."
nula = "Stejným kódem: (a) kolo rozdané `matched` (`box.wheel.dealt_items`), 9 999 losů; (b) položky prstence v náhodném pořadí, 9 999 losů; (c) slova zamíchaná v řádku, 200 losů. Verdikt proti (a) a (b); obě drží množiny slov, tedy i každou dvojici, která stojí."
kontrola = "`box.control`, registrace před měřením rukopisu (sha256 pravidla ve `walk_run.txt`). Zasazené texty tvaru f66r a tvaru ostatních řádků B, psané z prstence 3: prst stojí (0,3) nebo jde o položku dál, řádek začíná na náhodné položce, položka dostane předponu, počty `e` a konec v četnostech B, 5 % slov je místo toho slovo knihy. PROŠLA: chůze u všech slov nalezena ve 20 z 20 v obou tvarech, u poloviny slov 20 z 20, u třetiny slov 20 z 20; náhodné položky 0 z 80."
skript = "workbench/b0/2026-12-04_kmen/stem_common.py (kmen, shoda, krok, nuly, chůze v řádku, zasazený text), stem_walk.py (registrace, kontrola, rukopis, brána, tabulky), stem_beside.py (vedlejší varianty bez verdiktu), stem_show.py (ukázka na slovech), test_stem_common.py, stem_slope.py (navazující zkouška A: spád po řádku), stem_divider.py (navazující zkouška B: `daiin` jako oddělovač), stem_language_a.py (navazující zkouška C: jazyk A), test_stem_slope.py; z workbench/b0/2026-11-25_poradi/order_common.py nuly (a), (b) a p"
commit = "viz git log"
verdikt = "Ne (kontrola prošla): kmeny po sobě jdoucích slov po sousedních položkách prstence nechodí, ani v jedné ze 72 variant. Na f66r test nemá sílu (5 dvojic)."
vysledek = "Po opravě na 72 variant žádná jednotka neprojde (p opravené 1,000 všude). Nejlepší varianta všech tří jednotek je prstenec 3, N4, PROTI směru čtení: ostatní řádky B 0,363 na 311 dvojicích, (a) 0,303 (p 0,049), (b) 0,297 (p 0,034); první řádky odstavců B 0,496 na 113 dvojicích, (a) 0,367 (p 0,015), (b) 0,362 (p 0,004); f66r 0,400 na 5 dvojicích. Zasazená chůze dává 0,50 až 1,00 (mediány 0,73 až 0,99). Nejdelší chůze v celé knize má 2 pohyby přes 3 slova."
fakta = ["I411"]
soubory = ["probe_run.txt", "walk_run.txt", "beside_run.txt", "show_run.txt", "slope_probe_run.txt", "slope_run.txt", "divider_probe_run.txt", "divider_run.txt", "language_a_probe_run.txt", "language_a_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (worktree kmen_1204), 4. 12. 2026"
```

**Hypotéza „nosný kmen a úprava“.** Písař jde po položkách jednoho prstence kola, položku po položce. Položka dá základ slova; písmeno otevřeného textu určí, jak se základ upraví (předpona, počet `e`, konec). Žvatlání je táž položka upravená dvakrát: prst stojí. Kolo rozdané náhodně napíše stejná slova (I373), neumí jen jejich POŘADÍ. Proto se měří pořadí.

**Výsledek:** Ne. Kontrola prošla (zasazená chůze 20 z 20, i u třetiny slov 20 z 20; náhodné položky 0 z 80) a žádná ze 72 variant verdiktu neprojde. Dvojice po sobě jdoucích slov s kmenem položky stojí nebo jdou o jednu po směru v 6 až 40 % případů (ostatní řádky B), stejně jako na rozdaném kole; zasazená chůze dává v mediánu 73 až 99 %. Na f66r má test v rukopise jen 5 dvojic a neříká nic.

## Pravidla kmene (zapsaná před měřením)

Na jednotkách `box.sources` (`ch`, `sh` znaky kola, lavice s vysokým znakem jedna jednotka). Položky kola se normalizují týmž pravidlem.

| úroveň | pravidlo | `otey` | `oteedy` | `ofchey` | `opchedy` | `daiin` |
|---|---|---|---|---|---|---|
| N1 | předpona pryč, jednou: `q o` před vysokým znakem (`t k p f`) nebo `ch` / `sh`, jinak `o` nebo `y` před ním | `t e y` | `t e e d y` | `f ch e y` | `p ch e d y` | `d aiin` |
| N2 | N1 + běh `e` je jedno `e` | `t e y` | `t e d y` | `f ch e y` | `p ch e d y` | `d aiin` |
| N3 | N2 + `f` = `p`, poslední `aiin` = `ain`, konec `e d y`, jinak `d y`, je `y` (zbude-li před ním aspoň jednotka) | `t e y` | `t y` | `p ch e y` | `p ch y` | `d ain` |
| N4 | N3 + konec `e y` je `y` | `t y` | `t y` | `p ch y` | `p ch y` | `d ain` |

- **N4 je přidaná úroveň.** N3 podle zadání nechá `otey` a `oteedy` od sebe (`t e y` proti `t y`), tedy nespojí ani místa, ze kterých hypotéza vzešla. Zapsáno do registrace před pohledem na rukopis; rodina má tím čtyři úrovně.
- První slovo odstavce, které začíná vysokým znakem, se čte obojím způsobem, jak je psané i bez něj (`pdaiin` = `p d aiin` nebo `d aiin`).
- Shoda = stejný kmen. Místo = pořadí položky po prstenci včetně jednoznakových značek. Má-li slovo víc položek, bere se nejbližší dvojice (v nulách stejně).

## Rodina a verdikt předem

72 variant: 3 jednotky (f66r, ostatní řádky B, první řádky odstavců B) × prstence 1, 3, 4 × N1 až N4 × 2 směry; přesná shoda, každá položka je místo. p se násobí 72. „Chůze je“, když f66r nebo ostatní řádky B projdou (p opravené ≤ 0,01 proti (a) i (b)) a nejlepší varianta je nad průměrem obou nul aspoň na 3 z 5 dalších stránek; „jen první řádky“, když projdou jen první řádky; jinak „ne“, sahá-li kontrola; „nerozhodnuto“, když kontrola neprojde.

Mimo verdikt, jen popis: střed (rozdané kolo ho nerozdává), volná shoda (kmen položky je začátek kmene slova nebo naopak, aspoň 2 jednotky), místa počítaná jen přes slovní položky.

Tři řádky, ze kterých hypotéza vzešla (f66r.50, f86v5.7, f108v.20), jsou ze všech jednotek vyřazené a stojí zvlášť níž. Všechny tři jsou první řádky odstavce.

## Text a zdroje

- f66r: papírový přepis (`box.sources.f66r.lines("paper")`), 31 řádků bez řádku 50, 278 slov.
- B: celý jazyk B (`box.sources.pages(language="B")`), text odstavců; ostatní řádky 1 990 řádků a 18 302 slov, první řádky odstavců 485 řádků a 4 848 slov. f66r má v B jeho čtení (`remotefox/cteni`), ostatní stránky ZL.
- Další stránky: f85r1, f58r, f49v jeho čtení; f80r a f85r2 ZL.

## Kontrola (`probe_run.txt`, znovu ve `walk_run.txt`)

| zasazený text | tvar f66r: nalezeno, hodnota, dvojic | tvar ostatních řádků B: nalezeno, hodnota, dvojic |
|---|---|---|
| chůze u všech slov | 20 z 20; 0,993; 144 | 20 z 20; 0,992; 9 317 |
| chůze u poloviny slov | 20 z 20; 0,877; 45 | 20 z 20; 0,851; 2 742 |
| chůze u třetiny slov | 20 z 20; 0,750; 24 | 20 z 20; 0,735; 1 433 |
| náhodné položky | 0 z 20; 0,257; 33 | 0 z 20; 0,271; 1 976 |
| náhodné položky u třetiny slov | 0 z 20; 0,153; 29 | 0 z 20; 0,239; 407 |

Hodnoty a počty dvojic jsou mediány. Nula (a) u zasazené chůze 0,34 až 0,45. Výpis `box.control` končí slovem `weak`: krabička bez deklarované síly „ne“ nedává; brána zapsaná v registraci dává NE.

## Rukopis (`walk_run.txt`)

Hlavní míra (stojí nebo o jednu), přesná shoda, každá položka místo. V buňce hodnota, pak průměr nuly (p).

**Ostatní řádky B**

| prstenec, úroveň | slov s položkou | dvojic | po směru | (a) | (b) | (c) | proti směru | (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, N1 | 2 203 | 281 | 0,270 | 0,242 (0,145) | 0,240 (0,120) | 0,207 (0,015) | 0,246 | 0,249 (0,458) | 0,241 (0,354) | 0,208 (0,045) |
| 1, N2 | 2 398 | 334 | 0,311 | 0,297 (0,278) | 0,296 (0,249) | 0,235 (0,005) | 0,293 | 0,304 (0,614) | 0,297 (0,516) | 0,236 (0,020) |
| 1, N3 | 2 880 | 447 | 0,304 | 0,307 (0,521) | 0,300 (0,406) | 0,229 (0,005) | 0,293 | 0,311 (0,756) | 0,300 (0,610) | 0,228 (0,005) |
| 1, N4 | 3 856 | 879 | 0,404 | 0,438 (0,755) | 0,428 (0,681) | 0,323 (0,005) | 0,407 | 0,440 (0,733) | 0,428 (0,606) | 0,323 (0,005) |
| 3, N1 | 1 393 | 128 | 0,062 | 0,100 (0,865) | 0,090 (0,771) | 0,268 (1,000) | 0,172 | 0,100 (0,098) | 0,090 (0,063) | 0,269 (1,000) |
| 3, N2 | 1 560 | 160 | 0,113 | 0,142 (0,856) | 0,134 (0,731) | 0,267 (1,000) | 0,206 | 0,143 (0,079) | 0,134 (0,055) | 0,268 (0,975) |
| 3, N3 | 1 778 | 198 | 0,141 | 0,153 (0,594) | 0,148 (0,487) | 0,283 (1,000) | 0,207 | 0,154 (0,081) | 0,147 (0,056) | 0,285 (1,000) |
| 3, N4 | 2 333 | 311 | 0,322 | 0,303 (0,241) | 0,297 (0,133) | 0,351 (0,896) | **0,363** | 0,303 (0,049) | 0,297 (0,034) | 0,348 (0,254) |
| 4, N1 | 1 092 | 149 | 0,134 | 0,158 (0,551) | 0,164 (0,571) | 0,279 (1,000) | 0,221 | 0,155 (0,162) | 0,163 (0,203) | 0,281 (0,910) |
| 4, N2 | 1 132 | 152 | 0,132 | 0,156 (0,559) | 0,163 (0,582) | 0,263 (1,000) | 0,217 | 0,156 (0,171) | 0,161 (0,206) | 0,261 (0,851) |
| 4, N3 | 1 220 | 182 | 0,121 | 0,147 (0,575) | 0,157 (0,607) | 0,253 (1,000) | 0,192 | 0,148 (0,194) | 0,155 (0,244) | 0,254 (0,960) |
| 4, N4 | 1 230 | 184 | 0,120 | 0,146 (0,575) | 0,155 (0,609) | 0,252 (1,000) | 0,190 | 0,147 (0,194) | 0,154 (0,245) | 0,252 (0,925) |
| střed, N1 až N4 | 11 až 18 | 0 | | | | | | | | |

**První řádky odstavců B**

| prstenec, úroveň | slov s položkou | dvojic | po směru | (a) | (b) | (c) | proti směru | (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, N1 | 391 | 47 | 0,234 | 0,222 (0,401) | 0,223 (0,426) | 0,203 (0,313) | 0,191 | 0,231 (1,000) | 0,223 (1,000) | 0,203 (0,592) |
| 1, N2 | 426 | 57 | 0,246 | 0,245 (0,525) | 0,246 (0,550) | 0,205 (0,259) | 0,228 | 0,252 (0,855) | 0,245 (0,828) | 0,202 (0,338) |
| 1, N3 | 576 | 84 | 0,286 | 0,290 (0,571) | 0,284 (0,480) | 0,212 (0,035) | 0,262 | 0,294 (0,947) | 0,283 (0,907) | 0,210 (0,114) |
| 1, N4 | 765 | 158 | 0,405 | 0,443 (0,766) | 0,433 (0,730) | 0,300 (0,005) | 0,392 | 0,444 (0,983) | 0,433 (0,971) | 0,300 (0,010) |
| 3, N1 | 263 | 14 | 0,000 | 0,033 (1,000) | 0,040 (1,000) | 0,199 (1,000) | 0,071 | 0,076 (0,703) | 0,039 (0,394) | 0,191 (0,915) |
| 3, N2 | 306 | 20 | 0,050 | 0,095 (1,000) | 0,088 (1,000) | 0,188 (0,960) | 0,150 | 0,116 (0,361) | 0,087 (0,164) | 0,185 (0,687) |
| 3, N3 | 375 | 30 | 0,100 | 0,088 (0,472) | 0,073 (0,317) | 0,187 (0,896) | 0,167 | 0,090 (0,101) | 0,073 (0,053) | 0,191 (0,642) |
| 3, N4 | 699 | 113 | 0,389 | 0,376 (0,298) | 0,362 (0,137) | 0,344 (0,169) | **0,496** | 0,367 (0,015) | 0,362 (0,004) | 0,343 (0,005) |
| 4, N1 | 212 | 21 | 0,095 | 0,156 (1,000) | 0,175 (1,000) | 0,205 (0,796) | 0,143 | 0,157 (0,662) | 0,174 (0,729) | 0,199 (0,692) |
| 4, N2 | 226 | 23 | 0,087 | 0,164 (1,000) | 0,162 (1,000) | 0,186 (0,836) | 0,130 | 0,165 (0,859) | 0,161 (0,744) | 0,181 (0,716) |
| 4, N3 | 244 | 25 | 0,080 | 0,156 (1,000) | 0,156 (1,000) | 0,176 (0,841) | 0,120 | 0,157 (0,859) | 0,155 (0,744) | 0,182 (0,741) |
| 4, N4 | 245 | 25 | 0,080 | 0,156 (1,000) | 0,156 (1,000) | 0,180 (0,861) | 0,120 | 0,157 (0,859) | 0,155 (0,744) | 0,176 (0,736) |

**f66r** (bez řádku 50): prstenec 1 má 2 dvojice při N1 až N3 a 6 při N4, prstenec 3 má 4 a 5, prstenec 4 a střed žádnou. Nejlepší varianta prstenec 3, N4, proti směru: 0,400 (2 z 5), (a) 0,218 (p 0,088), (b) 0,240 (p 0,184), (c) 0,220 (p 0,271). Po směru nejde o jednu žádná dvojice na žádném prstenci.

**Další stránky** (prstenec 3, N4, proti směru, tedy nejlepší varianta): f80r 0,571 na 7 dvojicích, nad oběma nulami; f85r1 0,286 na 7, pod; f85r2 1 dvojice, f58r 3, f49v 1, žádná nad. Znaménko drží na 1 z 5.

**Po rukou** (prstenec 3, N4, proti směru; krok o jednu proti směru sám, hodnota / (a) / (b)): ruka 2 ostatní řádky 0,101 / 0,039 / 0,031, první řádky 0,125 / 0,026 / 0,026; ruka 3 ostatní 0,092 / 0,041 / 0,036, první 0,162 / 0,034 / 0,026; ruka 5 ostatní 0,091 / 0,027 / 0,033 na 11 dvojicích. Hlavní míra nikde pod p 0,01 proti oběma nulám (nejníž ruka 3, první řádky: 0,017 a 0,005).

**Vedlejší varianty** (`beside_run.txt`, 999 losů, bez verdiktu): volná shoda i místa jen přes slovní položky dávají totéž na tomtéž místě (prstenec 3, N4, první řádky proti směru: 0,366 proti 0,281 a 0,276; 0,556 proti 0,437 a 0,422); jinde nic pod 0,05 proti oběma nulám.

**Nula (c)** na prstencích 3 a 4 leží NAD hodnotou (ostatní řádky, prstenec 3, N1: 0,062 proti 0,268): dvě sousední slova s kmenem položky prstence 3 mají týž kmen řidčeji než dvě slova řádku vzatá náhodně. Na prstenci 1 je to obráceně (stojí častěji). Verdikt na (c) nestojí.

## Kde se to láme (`show_run.txt`, popis bez registrace)

**Nejdelší chůze v celé knize má 2 pohyby přes 3 slova.** Řádků s chůzí o 2 pohybech je v knize přes všechny prstence a oba směry 3 (N2, N3) a 7 (N4); o 3 pohybech žádná. Sloupec „nula (b)“ = kolik řádků knihy má na prstenci v náhodném pořadí chůzi aspoň tak velkou (průměr; v závorce podíl kol aspoň s jedním).

Deset největších při **N4** (úprava = předpona / běhy `e` / konec):

| řádek | prstenec, směr | slova → položky | úpravy | pohyby / slova | kniha | nula (b) |
|---|---|---|---|---|---|---|
| f107v.14 | 1, po | `qokar qokal qokal` → 39:`qokar` 40:`okal` 41:`okal` | qo/–/–, qo/–/–, qo/–/– | 2 / 3 | 1 | 0,43 (0,22) |
| f66r.50 (výchozí místo) | 3, po | `pdaiin oteedy opchedy` → 0:`daiin` 1:`otey` 2:`ofchey` | –/–/aiin, o/2/eedy, o/1/edy | 2 / 3 | 2 | 0,17 (0,15) |
| f86v5.7 (výchozí místo) | 3, po | `pdaiin qoteedy opchey` → 0, 1, 2 | –/–/aiin, qo/2/eedy, o/1/ey | 2 / 3 | 2 | 0,17 (0,15) |
| f10v.1 | 3, proti | `pcheey qoty daiin` → 2:`ofchey` 1:`otey` 0:`daiin` | –/2/eey, qo/–/y, –/–/aiin | 2 / 3 | 2 | 0,13 (0,11) |
| f86v5.33 | 3, proti | `qopcheey oty daiin` → 2, 1, 0 | qo/2/eey, o/–/y, –/–/aiin | 2 / 3 | 2 | 0,13 (0,11) |
| f13v.4 | 4, proti | `o l s` → 0:`o` 35:`l` 34:`s` | značky | 2 / 3 | 2 | 0,32 (0,20) |
| f67r1.4 | 4, proti | `s o ar` → 20:`s` 19:`o` 18:`ar` | značky | 2 / 3 | 2 | 0,32 (0,20) |
| f26v.5 | 3, po | `qotedy qotedy opchedy ofchy` → 1, 1, 2, 2 | qo/1/edy, qo/1/edy, o/1/edy, o/–/y | 1 / 4 | 3 | 0,20 (0,17) |
| f39r.13 | 1, po | `otedy tedy s` → 21:`yty` 21 22:`s` | o/1/edy, –/1/edy, – | 1 / 3 | 2 | 9,39 (0,89) |
| f40v.16 | 1, proti | `qoky kedy r` → 37:`okeey` 37 36:`r` | qo/–/y, –/1/edy, – | 1 / 3 | 1 | 9,85 (0,93) |

Při **N2** a **N3** zbudou z těchto jen f107v.14, f13v.4 a f67r1.4 (2 pohyby); dál f56v.2 `qoteeey qoteey daiin` (prstenec 3 proti směru, 1:`otey` 1 0:`daiin`, úpravy qo/3/eeey, qo/2/eey, –/–/aiin; nula 0,46 při N2), při N3 navíc f84r.35 `daiin dain otey` (0, 0, 1 po směru; nula 0,83), f95v1.10 `k chedain chedaiin` (16:`k` 15:`chedaiin` 15; nula 0,89) a f39r.13. Zbytek desítky jsou dvouslovné chůze po značkách prstence 1, `o l` (43:`o` 44:`l`) a `s y` (22:`s` 23:`y`); chůzi aspoň o jednom pohybu má na prstenci 1 po směru při N2 42 řádků knihy, nula (b) 22,4.

**Na čem stojí krok o jednu na prstenci 3** (N4, oddíl NEIGHBOURS):

| dvojice položek | ostatní řádky B, v pořadí / obráceně | první řádky B, v pořadí / obráceně |
|---|---|---|
| 0:`daiin` → 1:`otey` | 10 / 9 | 1 / 3 |
| 1:`otey` → 2:`ofchey` | 5 / 6 | 4 / 14 |
| 8:`o` → 7:`l` (zvlášť psané `o l`) | 0 / 12 | 0 / 1 |
| ostatní sousedé dohromady | 3 / 4 | 1 / 0 |

Ze 49 kroků o jednu v ostatních řádcích jich 30 leží v trojici `daiin · otey · ofchey` (položky 0, 1, 2 od nuly) a text ji píše v obou pořadích stejně často; 12 je zvlášť psané `o l`. V prvních řádcích je to 22 z 24, s převahou `op…` před `ot…` (14 proti 4: `opchedy otedy`, `ypchedy teedy`, `opcheey oty`). Čtvrtá položka `shes` za trojicí nenásleduje nikde.

### Tři výchozí místa (z testu vyřazená)

- **f66r.50** `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals`: při N1 až N3 má položku prstence 3 jen `pdaiin`; při N4 jde chůze 0:`daiin` → 1:`otey` → 2:`ofchey` a láme se na čtvrtém slově `chap` (žádné další slovo řádku položku prstence 3 nemá).
- **f86v5.7** `pdaiin qoteedy opchey qopor otol kshdy qopcheey shdar fchcfhy`: totéž, při N4 tři slova, láme se na `qopor`; `qopcheey` o čtyři slova dál má znovu kmen `ofchey`.
- **f108v.20** `polkeedal sheo kchey lotedaiin otedy opchedaiin otshedy qotey r aiin ol`: žádná chůze na žádné úrovni. `lotedaiin` a `opchedaiin` kmen položky nemají (konec `-daiin` na kmeni `ot` / `opch` žádná úroveň nesjednotí); `otedy` a `qotey` stojí na 1:`otey`, ale nejsou vedle sebe. První slovo `polkeedal` bez `p` je přesně nápis středu `olkeedal`.

### Kolik úprav téhož nosiče píše f66r (prstenec 3, N4, všechny řádky)

| položka | slov | různých úprav | úpravy |
|---|---|---|---|
| 0 / 26 `daiin` | 8 | 1 | –/–/aiin (`daiin`, `pdaiin`) |
| 1 `otey` | 7 | 6 | o/2/eedy ×2, qo/1/edy, qo/1/ey, qo/–/y, o/1/ey, o/2/eey |
| 2 `ofchey` | 3 | 3 | o/1/edy (`opchedy`), qo/–/y (`qopchy`), –/1/edy (`pchedy`) |
| 24 `dal` | 3 | 1 | beze změny |
| 3 `shes`, 9 `lkeeol`, 17 `chety`, 23 `kedar`, 27 `aiin`, 28 `otal`, značky 7 `l`, 14 `y`, 22 `sh` | po 1 | 1 | `shes`, `lkeol` (–/1/–), `chety`, `qokeedar` (qo/2/–), `aiin`, `qotal` (qo/–/–) |

Kmen některé položky prstence 3 má při N4 30 z 287 slov f66r (38 shod slovo–položka, `daiin` stojí na dvou položkách). Víc úprav téhož nosiče píší jen `otey` a `ofchey`; `daiin` a `dal` se píšou vždy stejně.

> ?? Hypotéza stavitelky (neměřená): začátek prstence 3 od nuly, `daiin · otey · ofchey`, není cesta prstu, ale trojice tří nejčastějších kmenů B vedle sebe, mezi kterými text přechází oběma směry a dál nejde. Totéž I404 našlo na prstenci 1 (`daram · qokar · okal`, všech 16 krátkých kroků) a tady f107v.14 (`qokar qokal qokal`). Písmeno by pak nesla volba uvnitř trojice a úprava, ne postup po prstenci. Zkouška: součet četností kmenů v nejlepším okně tří sousedních položek proti rozdanému kolu, na každém prstenci; a zda první řádky odstavců píšou `op…` před `ot…` i mimo slova s kmenem položky.

**Meze:**
- Na f66r má položku téhož prstence u dvou sousedních slov jen 2 až 6 dvojic; zasazený text s chůzí u třetiny slov jich má 17 až 33. Na f66r test v rukopise sílu nemá, „ne“ stojí na B.
- Zasazený text upravuje položku jen tak, jak to úrovně umějí vrátit (předpona, běh `e`, konec uvnitř třídy `-y` nebo `-aiin`). Úpravu, která mění třídu konce (`otey` → `otedaiin`) nebo vkládá znak dovnitř, míra nevidí; f108v.20 je takový řádek.
- Zasazený text má 5 % lokálních chyb a je psaný jen z prstence 3 po směru čtení.
- U textu z náhodných položek o velikosti B je hodnota mírně nad nulami (medián 0,271 proti 0,233; nejmenší p opravené mezi 80 texty 0,014): na velkém textu měří (a) a (b) i to, jak je skutečné pořadí značek na kole neobvyklé, ne jen pořadí slov. Práh to nepřekročilo.
- p proti (a) a (b) má dno 0,0001 (9 999 losů); po násobení 72 je dno 0,0072.
- N4 a čtení prvního slova odstavce s vysokým znakem i bez něj jsou volby stavitelky, zapsané před měřením. Předpona se před lavicí neodřízne a samotné `q` předpona není.
- Střed má dvojici nula; nula (a) ho nerozdává.
- f80r, f85r2 a všechny stránky B kromě f66r jsou ZL.
- Ukázka, rozpad na sousedy a tabulka úprav jsou popis po pohledu; hypotéza z nich není změřená.

**Soubory:** `probe_run.txt` (sonda síly, jen zasazené texty, před rukopisem), `walk_run.txt` (registrace, kontrola, rukopis, brána, tabulky všech jednotek, stránek a rukou), `beside_run.txt` (volná shoda a místa jen přes slovní položky), `show_run.txt` (největší chůze knihy, nejdelší běhy, sousedé, tři výchozí místa, úpravy na f66r).

## Navazující zkoušky (4. 12. 2026, každá s vlastní registrací před během)

Čísla výš se nemění. Obě zkoušky stojí na N4, prstenci 3 a na B bez tří výchozích řádků.

### A. Je „`op…` před `ot…`“ v prvních řádcích kolo, nebo spád po řádku? (`slope_probe_run.txt`, `slope_run.txt`)

Třída slova = jeho první vysoký znak, lavice podle svého znaku (`cph` je `p`): `p`/`f`, nebo `t`. Verdikt předem: „spád po řádku“, když přesný test (1) dá p > 0,1 nebo nula (3) p > 0,05; „víc než spád“, když obě p < 0,01; jinak nerozhodnuto.

**Výsledek A: nerozhodnuto (kontrola prošla).** Přesný test p 0,054, nula držící polohu p 0,003: převaha `op…` před `ot…` je větší, než dá spád, ale 18 dvojic na registrovaný práh nestačí.

| | dvojice s kmeny `ofchey` / `otey`: `p`/`f` první / `t` první | ostatní dvojice `p`/`f` s `t` | přesný test (jednostranně) |
|---|---|---|---|
| první řádky B | 14 / 4 (0,778) | 142 / 113 (0,557) | p 0,054 |
| první řádky, ruka 2 | 3 / 1 (0,750) | 45 / 32 (0,584) | p 0,460 |
| první řádky, ruka 3 | 9 / 3 (0,750) | 89 / 72 (0,553) | p 0,152 |
| ostatní řádky B | 6 / 5 (0,545) | 37 / 38 (0,493) | p 0,500 |

- **(2) Poloha v řádku** (0 první slovo, 1 poslední): v prvních řádcích slova s `p`/`f` 0,440 (1 037 slov), s `t` 0,512 (894). Bez prvního slova řádku 0,599 (762) proti 0,593 (773): celý spád je první slovo řádku, uvnitř řádku `p`/`f` před `t` nestojí. V ostatních řádcích 0,479 proti 0,531, bez prvního slova 0,592 proti 0,594.
- **(3) Krok o jednu proti směru** (prstenec 3, N4), nula = slova zamíchaná jen uvnitř třetin řádku, 1 000 losů: první řádky 0,159 proti 0,085 (p 0,003); ruka 3 0,162 proti 0,085 (p 0,008), ruka 2 0,125 proti 0,078 (p 0,125); ostatní řádky 0,100 proti 0,090 (p 0,232).
- **Kontrola** (20 textů od každého, tvar prvních řádků B, slova z prvních řádků B): zasazený spád bez vazby na položky hlásí „víc než spád“ v 0 z 20 (ve 20 z 20 „spád“); spád a dvojice z kola (za slovem s kmenem `ofchey` je s pravděpodobností q upravené `otey`) ve 20 z 20 při q 0,5, 20 z 20 při q 0,25 a 11 z 20 při q 0,1.
- **Ukázka** (18 dvojic prvních řádků, `slope_run.txt`, oddíl PAIRS): f46v.1 slova 5 a 6 z 12 `opchedy ytedy`, f48v.7 slova 3 a 4 z 11 `ypchedy otedy`, f76v.34 slova 6 a 7 z 9 `opcheey oty`, f103v.30 slova 5 a 6 z 10 `fchedy otedy`, f108r.5 slova 10 a 11 z 12 `pchedy qotedy`; obráceně f43r.10 `qotedy yfchdy`, f103r.24 `oty opchedy`, f106v.11 `qotedy opchy`, f108r.21 `qotedy qopchedy`. Žádná z 18 dvojic nezačíná prvním slovem řádku.

**Meze A:** 18 dvojic je méně, než kolik má zasazený text při q 0,1 (25 až 47), kde míra hlásí jen v 11 z 20; test (1) na skutečné velikosti sílu nemá. Zasazený spád má u ostatních dvojic podíl 0,52 až 0,61, rukopis 0,557. Běh se po prvním změření opakoval beze změny míry (soubor byl jen přeformátován, registrace to uvádí; čísla jsou táž). Po rukou a ostatní řádky jsou vedle, bez verdiktu.

### B. `daiin` jako oddělovač? (`divider_probe_run.txt`, `divider_run.txt`)

Oddělovač = slovo s kmenem položky `daiin` nebo `aiin` (`daiin`, `dain`, `aiin`, `ain`). Pro každé slovo řádku se slovem po obou stranách se porovnají obě sousední slova (soused, který je sám oddělovač, se vynechá). Hodnota = podíl dvojic sousedů, které se liší, když uprostřed stojí oddělovač, minus tentýž podíl, když tam stojí jiné slovo. Nula: polohy oddělovačů v řádku přelosované (stejný počet na řádek), 1 000 losů, p horní. Registrované míry: (1) úprava = předpona, nejdelší běh `e`, konec, všechna slova; (3) první vysoký znak (oba sousedé ho musí mít). Verdikt předem: „dělí“, když p < 0,01 a kontrola projde.

**Výsledek B: nedělí, ani (1), ani (3) (kontrola prošla).** Úprava se přes `daiin` mění řidčeji než přes jiné slovo (0,848 proti 0,900, p horní 0,999), vysoký znak stejně často (0,489 proti 0,466, p 0,22).

| B, 882 oddělovačů ve 23 150 slovech | liší se přes oddělovač / přes jiné slovo | dvojic přes oddělovač | rozdíl | p horní | p dolní |
|---|---|---|---|---|---|
| (1) úprava | 0,848 / 0,900 | 673 | −0,051 | 0,999 | 0,002 |
| (3) vysoký znak | 0,489 / 0,466 | 141 | +0,024 | 0,222 | 0,780 |
| běh `e` | 0,550 / 0,546 | 673 | +0,004 | 0,482 | 0,520 |
| předpona | 0,409 / 0,495 | 673 | −0,086 | 1,000 | 0,001 |
| konec | 0,626 / 0,756 | 673 | −0,130 | 1,000 | 0,001 |
| úprava, oba sousedé s kmenem `otey` / `ofchey` | 1,000 / 0,802 | 2 | +0,198 | 0,383 | 0,852 |
| úprava, ostatní sousedé | 0,839 / 0,892 | 623 | −0,052 | 0,999 | 0,002 |

Řádek brány ve výpisu má pro (1) p 1,000 a pro (3) 0,218 (jiný los téže nuly).

- **Po rukou a f66r** (úprava; vysoký znak): ruka 2 −0,069 (p 0,995); −0,036 (p 0,697). Ruka 3 −0,034 (p 0,959); +0,069 (p 0,084). Ruka 5 −0,035; +0,138 na 7 dvojicích. f66r má 8 oddělovačů a 3 dvojice, neříká nic.
- **Kontrola** (20 textů od každého, tvar B se stejným počtem oddělovačů na řádek; slovo = předpona + vysoký znak + běh `e` + konec, drží se od slova před s pravděpodobností 0,6): změna právě na oddělovači u poloviny výskytů nalezena oběma mírami ve 20 z 20, u čtvrtiny ve 20 z 20; oddělovače jen rozházené 0 z 20.
- **(2) Co stojí kolem** (B, podíly; `divider_run.txt`, oddíl SEAM):

| poslední jednotka slova PŘED | před `daiin` / `dain` (292) | před `aiin` / `ain` (461) | před jiným slovem na `d` (869) | před kterýmkoli slovem (20 675) |
|---|---|---|---|---|
| `y` | 0,582 | 0,046 | 0,601 | 0,454 |
| `al` | 0,096 | 0,017 | 0,099 | 0,058 |
| `l` | 0,092 | 0,065 | 0,063 | 0,086 |
| `o` | 0,065 | 0,022 | 0,030 | 0,024 |
| `aiin` | 0,055 | 0,009 | 0,092 | 0,105 |
| `ain` | 0,027 | 0,030 | 0,041 | 0,061 |
| `ar` | 0,024 | 0,223 | 0,031 | 0,084 |
| `r` | 0,021 | 0,293 | 0,008 | 0,045 |
| `p` | 0,007 | 0,000 | 0,000 | 0,001 |
| `n` | 0,007 | 0,002 | 0,002 | 0,005 |

| první jednotka slova ZA | za oddělovačem (821) | za jiným slovem na `-aiin` / `-ain` (2 606) | za kterýmkoli slovem |
|---|---|---|---|
| `o` | 0,328 | 0,335 | 0,238 |
| `ch` | 0,264 | 0,270 | 0,161 |
| `sh` | 0,150 | 0,140 | 0,093 |
| `d` | 0,054 | 0,037 | 0,056 |
| `y` | 0,046 | 0,045 | 0,030 |
| `q` | 0,039 | 0,079 | 0,186 |
| `al` | 0,033 | 0,020 | 0,016 |
| `ar` | 0,022 | 0,018 | 0,018 |
| `s` | 0,010 | 0,007 | 0,016 |
| `t` | 0,007 | 0,004 | 0,017 |

  První vysoký znak slova před `daiin` / `dain`: žádný 0,418, `k` 0,373, `t` 0,161, `p` 0,041 (před jiným slovem na `d` 0,360 / 0,383 / 0,188 / 0,056). Okolí oddělovače je skoro celé známý šev: před `daiin` stojí totéž co před jiným slovem na `d` (`-y` 0,582 proti 0,601), před `aiin` stojí `-r` a `-ar` (dohromady 0,516, šev `-s` / `-r` → `aiin` z I145), a za oddělovačem totéž co za jiným slovem na `-aiin` (jen `q` řidčeji, 0,039 proti 0,079).
- **Ukázka** (`divider_run.txt`, oddíl CASES): f66r.61 `daly` (–/–/y) | `daiin` | `dalshedy` (–/1/edy); f66r.74 `qoky` (qo/–/y) | `daiin` | `otam` (o/–/–), vysoký znak `k` → `t`; f66r.78 `dor` | `aiin` | `sheeol`. Oba sousedé s kmenem `otey` jsou v B jen dvakrát: f103r.24 `otey` (o/1/ey) | `dain` | `oteey` (o/2/eey) a f114v.40 `oteeey` (o/3/eeey) | `daiin` | `oteey` (o/2/eey); mění se jen počet `e`.

**Meze B:** Skupina, kvůli které zkouška vznikla (sousedé s kmenem `otey` / `ofchey`), má v celém B 2 dvojice; registrovaná míra (1) proto stojí na všech slovech. Úpravy slov s různým kmenem se liší skoro vždy (0,90), míra má málo místa nahoru. Záporný rozdíl u konce a předpony (sousedé `daiin` jsou si podobnější) není registrovaný směr a jde s tabulkou (2): šev nutí před `daiin` konec `-y` a za něj `o` / `ch` / `sh`. Nula losuje polohy rovnoměrně po řádku, polohu `daiin` v řádku nedrží. Zasazený text je umělý (čtyři složky slova, které se drží spolu), ne slova rukopisu.

### C. Píše hnízdo prstence 3 i jazyk A? (`language_a_probe_run.txt`, `language_a_run.txt`)

Materiál, na kterém hypotéza nevznikla. JEDNA varianta zapsaná před během, bez opravy na počet: prstenec 3, N4, přesná shoda, podíl sousedních dvojic slov s položkou, které jdou o jednu položku PROTI směru čtení, první řádky odstavců A. Nuly (a) kolo rozdané `matched`, (b) položky v náhodném pořadí (po 9 999 losech), (d) slova zamíchaná uvnitř třetin řádku (1 000 losů); platí, když p < 0,01 proti (b) i (d). Hnízdní dvojice = sousední slova s kmeny `daiin` a `otey`, nebo `otey` a `ofchey`, v kterémkoli pořadí. Verdikt předem jeden ze tří; „nerozhodnutelné“, když první řádky A mají méně hnízdních dvojic než medián nejslabšího zasazeného textu nalezeného aspoň v 18 z 20.

**Výsledek C: A trojici skoro nemá, nerozhodnutelné (kontrola prošla, test nemá sílu).** První řádky A mají 7 hnízdních dvojic, potřeba je 34. Proti směru jde 9 z 35 dvojic (0,257): proti (b) 0,044 (p 0,003), proti (d) 0,140 (p 0,015), proti (a) 0,053 (p 0,004). Práh proti (d) nepřekročen.

| A | řádků, slov | dvojic s položkou | proti směru | (a) | (b) | (d) | po směru | (b) | (d) |
|---|---|---|---|---|---|---|---|---|---|
| první řádky (verdikt) | 234, 1 937 | 35 | 0,257 | 0,053 (0,004) | 0,044 (0,003) | 0,140 (0,015) | 0,029 | 0,043 (0,655) | 0,140 (0,992) |
| ostatní řádky | 1 323, 9 384 | 163 | 0,123 | 0,050 (0,050) | 0,045 (0,044) | 0,093 (0,064) | 0,067 | 0,045 (0,221) | 0,086 (0,865) |
| ruka 1, první řádky | 227, 1 874 | 35 | 0,257 | 0,053 (0,004) | 0,044 (0,003) | 0,136 (0,020) | 0,029 | 0,043 (0,655) | 0,138 (0,990) |
| ruka 1, ostatní řádky | 1 250, 8 699 | 156 | 0,122 | 0,052 (0,057) | 0,045 (0,049) | 0,093 (0,059) | 0,071 | 0,046 (0,214) | 0,086 (0,836) |
| ruka 3, ostatní řádky | 73, 685 | 7 | 0,143 | 0,022 (0,083) | 0,032 (0,156) | 0,081 (0,210) | 0,000 | | |

Ruka 3 má v A 7 prvních řádků a žádnou dvojici. p proti (d) v řádku verdiktu je z registrovaného losu (0,015); tabulka STEP ve výpisu má z jiného losu 0,025.

**Počty (N4):**

| A | slov | kmen `daiin` | kmen `otey` | kmen `ofchey` | `otey` pak `daiin` / `daiin` pak `otey` | `ofchey` pak `otey` / `otey` pak `ofchey` |
|---|---|---|---|---|---|---|
| první řádky | 1 937 | 68 | 28 | 36 | 4 / 1 | 2 / 0 |
| ostatní řádky | 9 384 | 529 | 117 | 3 | 9 / 3 | 0 / 0 |

- Kmen `ofchey` má A skoro jen v prvních řádcích (36 slov, v ostatních 3), takže dvojice `ofchey`–`otey`, která nese první řádky B (14 proti 4), jsou v celém A dvě.
- `otey` před `daiin` píše A 13× proti 4× obráceně (první i ostatní řádky dohromady); ostatní řádky B to píšou 9 proti 10.
- Pořadí `p`/`f` proti `t` u sousedních dvojic: první řádky A dvojice s kmeny 2 / 0, ostatní dvojice 54 / 58 (0,482), přesný test p 0,239; ostatní řádky A dvojice s kmeny žádná, ostatní 20 / 27. Spád `p`/`f` před `t`, který mají první řádky B (0,557), v A není.

**Kontrola** (20 textů od každého, tvar prvních řádků A, slova z prvních řádků A; za slovem s kmenem `ofchey` je s pravděpodobností q upravené `otey`, za slovem s kmenem `otey` je `daiin`): q 0,5 nalezeno ve 20 z 20 (medián 34 hnízdních dvojic), q 0,25 v 17 z 20 (16 dvojic), q 0,1 v 7 z 20 (8 dvojic); bez dvojice 0 z 20 (2 dvojice).

**Všechny hnízdní dvojice A.** První řádky (7): f10v.1 slova 4 a 5 z 9 `pcheey qoty` a 5 a 6 `qoty daiin`; f16r.5 slova 7 a 8 z 9 `opchy ty`; f28v.4 slova 9 a 10 z 10 `daiin qoty` (po směru); f44r.5 slova 7 a 8 z 8 `ytey daiin`; f99v.10 slova 9 a 10 z 10 `oteey dain`; f100v.14 slova 7 a 8 z 9 `oteey daiin`. Ostatní řádky (12): f4r.4 `yty daiin`, f10r.7 `yty daiin`, f19v.5 `qoteey daiin`, f20r.12 `qoteey daiin`, f22r.8 `oty daiin`, f38v.5 `qoty daiin`, f38v.6 `tey daiin`, f56v.2 `qoteey daiin` a hned `daiin qoteey` (po směru), f89v1.6 `dain yteey` (po směru), f93v.3 `oty daiin`, f99v.12 `daiin oty` (po směru).

**Meze C:** 7 hnízdních dvojic je méně, než má zasazený text při q 0,1 (medián 8, nalezen v 7 z 20); rozhodnutí by chtělo aspoň 34, tedy asi pětkrát víc prvních řádků, než A má. Míra počítá kroky proti směru přes všechny položky prstence (z 9 kroků prvních řádků je 6 hnízdních). Zasazený text nemá spád po řádku. Celé A je ZL. První sonda spadla na chybě v počítání hnízdních dvojic (slovo bez kmene) dřív, než se cokoli změřilo; rukopis se touto mírou měřil jednou.

## Jak to pustit

Z `data/`; `stem_common.py` bere nuly z `workbench/b0/2026-11-25_poradi/order_common.py`, takže obě složky musí být v `PYTHONPATH`:

```
cd data
PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_kmen/test_stem_common.py ../workbench/b0/2026-12-04_kmen/test_stem_slope.py -q
PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_kmen/stem_walk.py > results/2026-12-04_carrier_stem_walk/walk_run.txt
```

Stejně `stem_walk.py --only-plants` (→ `probe_run.txt`), `stem_beside.py` (→ `beside_run.txt`), `stem_show.py` (→ `show_run.txt`), `stem_slope.py --only-plants` (→ `slope_probe_run.txt`), `stem_slope.py` (→ `slope_run.txt`), `stem_divider.py --only-plants` (→ `divider_probe_run.txt`), `stem_divider.py` (→ `divider_run.txt`), `stem_language_a.py --only-plants` (→ `language_a_probe_run.txt`), `stem_language_a.py` (→ `language_a_run.txt`). Hlavní běh trvá asi 8 minut, `stem_divider.py` 7, ostatní do 2 minut, vše na jednom jádru.
