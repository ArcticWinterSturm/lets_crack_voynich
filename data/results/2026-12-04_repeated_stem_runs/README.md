# 2026-12-04 repeated_stem_runs

```toml
jmeno = "repeated_stem_runs"
datum = 2026-12-04
co = "Rozlišení dvou čtení hypotézy „nosný kmen a úprava“: když se táž posloupnost po sobě jdoucích kmenů (v jednom řádku) objeví na dvou různých stránkách, shodují se tam i úpravy (předpona, běhy `e`, konec) víc, než dá náhoda? H1: kmen je nosič a zpráva sedí v úpravě nezávisle na něm (shoda na úrovni náhody). H2: písmeno nese kmen a úprava dohromady, opakovaná fráze je opakovaný text (úpravy se vracejí s kmeny)."
otazka = "Přes všechny dvojice míst téže posloupnosti kmenů na různých stránkách: v jakém podílu pozic má slovo na obou místech stejnou úpravu a v jakém podílu dvojic je stejná celá posloupnost, proti úpravám rozdaným mezi slovy téhož kmene uvnitř stránky?"
mira = "`positions` = podíl pozic posloupnosti se stejnou celou úpravou (předpona, běhy `e`, konec) přes všechny dvojice míst téže posloupnosti kmenů na různých stránkách; `phrases` = podíl dvojic míst se stejnou úpravou na všech pozicích. Slovo = (kmen, předpona, běhy `e`, konec) ze `stem_common` a `edit_common`, první čtení slova. Posloupnosti ze samých kmenů s jedinou úpravou jsou vyřazené (počítané zvlášť). Dvě místa na téže stránce se nepočítají; vedle „táž stránka, jiný řádek“, „táž složka, jiná stránka“, „různé složky“. Hlavní varianta (jedna): `positions`, B ruce 2 a 3, kmen N4, posloupnost 3 kmenů; 2 kmenů, když zasazené H2 na trojicích uvidí míň než 18 textů z 20."
nula = "Týmž kódem, kmeny zůstávají na místě: (a) úpravy rozdané mezi slovy téhož kmene uvnitř stránky; (s) totéž jen mezi slovy, která mají před sebou v řádku stejný kmen. 500 losů pro rukopis, 200 pro zasazené texty; p = (1 + počet nul ≥ hodnota) / (1 + losů), nejmenší možné 0,002. Vedle, bez verdiktu: (n) drží kmen za slovem, (p) drží polohu v řádku. Post hoc (po pohledu): (x) předpona rozdaná s drženým kmenem před a běhy `e` s koncem rozdané s drženým kmenem za, nezávisle; (sn) celá úprava s oběma sousedními kmeny drženými."
kontrola = "`box.control`, registrace před měřením rukopisu (rule sha256 af4d7bf0…, každá část tiskne tutéž). PROŠLA: zasazené texty na slovech, kmenech a tvaru ruky 2, 5 % lokálních chyb; H1 (úprava nezávislá na místě: rovnoměrně, z rozdělení kmene, se stavem drženým po řádku) hlásí v 0 z 60 textů na dvojicích i trojicích; H2 (latina po kusech tří písmen → slova ruky podle pořadí četnosti) hlásí na dvojicích ve 20 z 20, na trojicích v 16 z 20 (proti nule a samé 20 z 20). Hlavní délka je proto podle pravidla 2. První registrace (04870804…) změřila jen zasazené texty a měla kontrolu trojic zapsanou jako tvrdou proti vlastnímu pravidlu; opraveno před rukopisem, znění verdiktu beze změny."
skript = "workbench/b0/2026-12-04_fraze/phrase_common.py (posloupnosti kmenů, dvojice míst, shoda, nuly, zasazené texty), phrase_runs.py (registrace, části běhu, tabulky, brána), phrase_show.py (ukázka na slovech), phrase_split.py (post hoc: šev z obou stran), test_phrase_common.py; kmen a úprava importem z workbench/b0/2026-12-04_kmen/stem_common.py a workbench/b0/2026-12-04_uprava/edit_common.py, složky z scripts/analysis/stranka/bifolio_page_memory.py"
commit = "viz git log"
verdikt = "Podle registrovaného pravidla „H2: úpravy se opakují s kmeny“, těsně: B ruce 2 a 3, N4, dvojice kmenů, 119 116 dvojic míst, `positions` 0,2310 proti nule a 0,2091 (p 0,002) a nule s 0,2282 (p 0,008); znaménko drží v ruce 2 (+0,0025), v ruce 3 (+0,0036) i při N3 (+0,0005). Jako opakovaný text to ale číst nejde: nad nulou s je to 0,3 procentního bodu, každá složka sama leží na úrovni jedné nuly švu (předpona na nule s, běhy `e` a konec na nule n) a nula držící šev z obou stran (post hoc, x) bere všechno (dvojice p 0,675, trojice p 0,421), přičemž zasazené H2 nad ní stojí v 10 z 10 textů. Co se s kmeny vrací, je šev, ne slova."
vysledek = "Počty: B má 608 různých trojic kmenů na dvou a více stránkách (4 552 dvojic míst, náhoda při slovech rozdaných po jednotce 751) a 1 714 dvojic kmenů (119 116 dvojic míst, náhoda 55 674); latina rozsekaná na kmen a koncovku na tvaru ruky 2 má 144 trojic a 280 dvojic míst (náhoda 16), ruka 2 296 a 1 344 (náhoda 301). Trojice, B N4: 0,2354 proti a 0,2029 (p 0,002), s 0,2268 (p 0,028). Po složkách (dvojice, B N4): předpona 0,6340 proti a 0,5827, s 0,6331 (p 0,313); běhy `e` 0,5623 proti a 0,5497, n 0,5653 (p 0,978); konec 0,5581 proti a 0,5481, n 0,5582 (p 0,565). Téže složky proti různým (dvojice, nad nulou a): +0,027 a +0,018; nad nulou s +0,0037 (p 0,004) a +0,0023 (p 0,022). A ruka 1: 0,6015 proti a 0,5911 (p 0,064). Nejčastější trojice kmenů v B, `k y` třikrát: 54 míst, 48 různých zápisů. Nejdelší posloupnost kmenů, která se v knize vrátí, má 5 kmenů (sedm takových) a ani jednou stejná slova; z 80 čtveřic se stejnými slovy vrací jedna."
fakta = ["I414"]
soubory = ["counts_run.txt", "plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "plants_4_run.txt", "manuscript_run.txt", "beside_run.txt", "show_run.txt", "split_post_hoc_run.txt", "first_plants_1_run.txt", "first_plants_2_run.txt", "first_plants_3_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_plants-4.json", "rows_manuscript.json", "rows_beside.json"]
data_v_gitu = true
vyplneno = "stavitelka (worktree fraze_1204), 4. 12. 2026"
```

**Hypotéza „nosný kmen a úprava“** má dvě čtení a I412 a I413 mezi nimi nerozhodly. H1: kmen je jen nosič, zpráva sedí v úpravě nezávisle na něm. H2: písmeno nese kmen a úprava dohromady, takže opakovaná fráze je opakovaný text. Rozlišuje je jedna otázka: když se táž posloupnost kmenů vrátí na jiné stránce, vrátí se s ní i úpravy?

**Výsledek.** Slova se s kmeny nevracejí. Úpravy se na dvou místech téže posloupnosti kmenů shodují o 2 až 5 procentních bodů častěji než úpravy rozdané po stránce, ale celý ten přebytek je šev: předpona jde s kmenem slova před, běhy `e` a konec s kmenem slova za. Když nula drží oba švy, nezbude nic. Zasazený opakovaný text nad stejnou nulou stojí.

> !! Registrované pravidlo dalo slovo „H2“, protože jeho přísnější nula (s) drží šev jen z jedné strany. Nula n (kmen za slovem) byla zapsaná před měřením jako řádek vedle, ne ve verdiktu; rozdělená nula x je post hoc. Slovo brány je tedy formálně H2 a věcně „šev z obou stran“; do faktu patří to druhé.

## Co se měří (zapsáno před měřením)

- **Slovo** = (kmen, předpona, běhy `e`, konec) ze `stem_common.stem` a `edit_common.parts_of`, první čtení slova z `box.sources`. `qokeedy` = kmen `k y`, `qo` / `2` / `dy`. Kmen N4 a N3 jsou osa; úprava je u obou tatáž trojice.
- **Posloupnost** = 2, 3 nebo 4 po sobě jdoucí slova jednoho řádku, klíč jsou jejich kmeny. Posloupnost, jejíž všechny kmeny mají v jednotce jedinou úpravu (`ol`, `dar`, `s`), se shoduje z definice a je vyřazená.
- **Dvojice míst** = dvě místa téže posloupnosti kmenů. Hlavní rozsah: různé stránky. Vedle: táž stránka a jiný řádek; různé stránky téže složky; různé složky (stránka bez složky ve vazbě je složka sama pro sebe: f85r1, f85r2, f86v3 až f86v6). Dvě místa v témž řádku dvojice nejsou.
- **`positions`** je průměr přes jednotlivé pozice, takže ho stav držený po řádku (I413) nad nulu a nezvedne; `phrases` ano (nula řádek rozbíjí). Proto stojí verdikt na `positions`. Ověřeno zasazeným textem se stavem řádku.
- **Nula s** pohne jen slovem, které má na stránce jiné slovo téhož kmene po témž kmeni; u dvojic kmenů je to 29 % pozic, u trojic 51 %. Ostatní pozice v ní zůstávají, jak jsou, nula je tedy konzervativní.
- **Jednotky:** B ruce 2 a 3 (21 810 slov, 74 stránek), B ruka 2 (10 843, 46), B ruka 3 (10 967, 28), A ruka 1 (10 573, 112).
- **Variant** pro rukopis je vytištěno 2 úrovně × 3 délky × 4 jednotky × 4 složky × 2 míry × 4 rozsahy = 768 hodnot; rozhoduje jedno p.

## Verdikt předem

„H2: úpravy se opakují s kmeny“, když hlavní varianta má p < 0,01 proti nule a i s a přebytek nad oběma nulami je kladný v ruce 2 (N4), v ruce 3 (N4) a při N3 (B), na téže délce. „H1: úpravy se s kmeny neopakují“, když p proti a i s je přes 0,1 a zasazené H2 je na té délce vidět aspoň v 18 z 20 textů. Jinak nerozhodnuto. „Test nemá sílu“, když zasazené H2 není vidět v 18 z 20 na žádné délce.

## Počty (`counts_run.txt`; jen kmeny, žádná úprava se neporovnává)

Kolik různých posloupností kmenů stojí na dvou a více různých stránkách a kolik dvojic míst to dává; v závorce náhoda = totéž se slovy rozdanými po celé jednotce (průměr 20 losů). „Samé `-/-`“ jsou vyřazené posloupnosti z kmenů s jedinou úpravou.

| jednotka, kmen | dvojice kmenů: různých / dvojic míst | trojice | čtveřice | vyřazené samé `-/-` (dvojice, trojice) |
|---|---|---|---|---|
| B ruce 2 a 3, N4 | 1 714 (1 752) / 119 116 (55 674) | 608 (345) / 4 552 (751) | 70 (8,8) / 233 (9,3) | 136 různých, 3 895 dvojic míst; 14, 36 |
| B ruce 2 a 3, N3 | 1 748 (1 775) / 50 018 (25 517) | 415 (176) / 1 192 (228) | 22 (1,9) / 34 (1,9) | 136, 3 895; 14, 36 |
| B ruka 2, N4 | 842 (906) / 35 818 (18 592) | 296 (167) / 1 344 (301) | 27 (4,1) / 79 (4,2) | 74, 1 308; 7, 16 |
| B ruka 2, N3 | 878 (907) / 18 165 (9 746) | 180 (88) / 501 (108) | 9 (1,1) / 19 (1,1) | 75, 1 309; 7, 16 |
| B ruka 3, N4 | 822 (780) / 24 933 (10 347) | 193 (85) / 992 (129) | 19 (1,3) / 50 (1,4) | 65, 742; 5, 5 |
| B ruka 3, N3 | 807 (765) / 9 352 (4 608) | 110 (33) / 192 (36) | 2 (0,3) / 2 (0,3) | 65, 742; 5, 5 |
| A ruka 1, N4 | 744 (670) / 5 586 (3 247) | 63 (17) / 76 (19) | 3 (0,2) / 3 (0,2) | 55, 458; 1, 1 |
| A ruka 1, N3 | 691 (592) / 4 252 (2 457) | 50 (13) / 55 (14) | 2 (0,1) / 2 (0,1) | 58, 461; 1, 1 |
| latina na tvaru ruky 2, kmen = slovo bez koncovky, 20 textů, medián [min, max] | 698 [267, 887] / 4 812 [808, 54 773] (2 210) | 144 [27, 353] / 280 [36, 1 939] (16) | 31 [2, 137] / 44 [2, 263] (0,2) | |
| zasazené H2 na ruce 2, N4, 20 textů | 986 [848, 1 153] / 4 474 [3 175, 8 396] (2 590) | 182 [75, 459] / 308 [88, 1 551] (14) | 40 [6, 206] / 48 [6, 476] (0,1) | |

Rozsahy dvojic míst (B ruce 2 a 3, N4): dvojice kmenů 4 090 na téže stránce v jiném řádku, 48 545 v téže složce na jiné stránce, 70 571 mezi složkami; trojice 214 / 2 060 / 2 492. Ruka 3 má skoro všechno v jedné složce (trojice 961 z 992), mezi složkami tedy mluví jen ruka 2 a B dohromady.

- **Rukopis opakuje posloupnosti kmenů v počtu víc než jazyk, proti náhodě míň.** Ruka 2 má 1 344 dvojic míst trojic proti 280 u latiny stejné délky, protože pár kmenů je velmi častých (`k y` má v B 1 779 slov). Proti vlastní náhodě je to 4,5× (1 344 proti 301), u latiny 18× (280 proti 16); u čtveřic 19× proti 220×. Latina se opakuje, protože se opakují fráze; rukopis hlavně proto, že má málo častých kmenů.
- Latina na tvaru obou rukou B (21 810 slov) změřit nejde, texty mají nejvýš 20 000 slov.

## Kontrola (`plants_1_run.txt` až `plants_4_run.txt`)

Zasazené texty mají slova, kmeny a tvar ruky 2 (10 843 slov). „Vidí“ = `positions` nad nulami a i s při p ≤ 0,01; v závorce proti nule a samé. 20 textů od každého.

| zasazeno | trojice: vidí z 20 | dvojice: vidí z 20 | dvojic míst, trojice (medián) | `positions` trojic: hodnota / nula a / nula s |
|---|---|---|---|---|
| H1, úprava rovnoměrně z možností kmene (jako zpráva ve `stem_edit_capacity`) | 0 (0) | 0 (0) | 1 344 | 0,129 / 0,130 / 0,129 |
| H1, úprava náhodného slova téhož kmene | 0 (0) | 0 (0) | 1 344 | 0,248 / 0,248 / 0,251 |
| H1 se stavem řádku (řádek chce jedno slovo na kmen, drženo v 0,3) | 0 (0) | 0 (0) | 1 344 | 0,255 / 0,252 / 0,251 |
| **H2: latina po třech písmenech → slovo ruky podle pořadí četnosti** | **16 (20)** | **20 (20)** | 308 [88, 1 551] | 0,901 / 0,541 / 0,871 |
| směs: polovina slov H2 přepsaná jako v H1 | 3 (20) | 2 (20) | 308 | 0,586 / 0,490 / 0,582 |
| H2, kus = latinské slovo | 16 (20) | 11 (20) | 335 [35, 2 008] | 0,805 / 0,555 / 0,765 |
| směs, kus = slovo | 1 (15) | 1 (9) | 335 | 0,551 / 0,497 / 0,549 |
| H2 zředěné na 100 / 50 / 25 / 10 dvojic míst | 13 (20) / 1 (20) / 0 (20) / 0 (20) | | | |
| kmeny ruky 2, úpravy nezávislé, 2 / 5 / 10 / 20 % míst opakovaných trojic opsáno z jiné stránky | 0 (2) / 4 (10) / 19 (19) / 20 (20) | 0 / 0 / 0 / 3 | 1 344 | při 10 %: 0,289 / 0,251 / 0,266 |
| totéž, opsaná místa opakovaných dvojic | 0 / 0 / 1 / 0 | 0 (2) / 0 (2) / 2 (5) / 4 (13) | 1 344 | |

- **Síla z 20:** H2 na dvojicích 20, na trojicích 16. Čtyři texty na trojicích neprojdou nulou s: v zasazeném textu pohne jen 22 % pozic (má málo opakování téhož kmene po témž kmeni na stránce), takže se její průměr blíží hodnotě. Proti nule a je H2 vidět vždy, i na 10 dvojicích míst.
- **Kolik opakovaných posloupností má zasazený text proti rukopisu:** trojice 182 různých a 308 dvojic míst (medián) proti 296 a 1 344 v ruce 2 a 608 a 4 552 v B; dvojice 986 a 4 474 proti 842 a 35 818 v ruce 2 a 1 714 a 119 116 v B. Rukopisu dvojice míst nechybějí, má jich 4× až 27× víc než zasazený text. Chybí něco jiného: podíl opakovaného textu mezi nimi.
- **Nejmenší viditelný podíl opakovaného textu na kmenech rukopisu:** když je opsaných 10 % míst opakovaných trojic, vidí to test na trojicích v 19 z 20; při 5 % ve 4 z 20. Na dvojicích je síla na kmenech rukopisu malá (20 % opsaných míst dvojic: 4 z 20, proti nule a 13 z 20), protože dvojice míst jsou z poloviny náhodná setkání častých kmenů. Hlavní délka podle pravidla (dvojice) je tedy na rukopisu ta slabší; trojice stojí vedle.
- **Směs** (polovina slov H2) projde nulou a vždy, nulou s skoro nikdy: na zasazeném textu nula s nemá čím hýbat.
- **Stav řádku** `positions` nezvedá (0 z 20 proti nule a i s); sonda před registrací: při držení 0,6 `positions` 0 z 12, `phrases` 2 z 12.
- První registrace (04870804…, `first_plants_1_run.txt` až `first_plants_3_run.txt`) dala tatáž čísla. Měla „H2 je vidět na trojicích“ mezi tvrdými kontrolami krabičky, ačkoli její vlastní pravidlo pro ten případ přechází na dvojice; krabička by hlásila „kontrola neprošla“ bez ohledu na rukopis. Kontrola trojic byla vyňata, znění verdiktu zůstalo slovo od slova; přibyly opsané dvojice (`plants_4`) a zasazené texty se měří jen na délkách 3 a 2. Rukopis byl změřen jednou, registrací af4d7bf0….

## Rukopis (`manuscript_run.txt`, `beside_run.txt`, `split_post_hoc_run.txt`)

**Hlavní míra po osách: `positions`, celá úprava, různé stránky** (hodnota; nula a; nula s; vedle nula n; post hoc nula x; v závorce p)

| jednotka, kmen, délka | dvojic míst | hodnota | nula a | nula s | nula n (vedle) | nula x (post hoc) |
|---|---|---|---|---|---|---|
| **B ruce 2 a 3, N4, 2 (hlavní)** | 119 116 | **0,2310** | 0,2091 (0,002) | 0,2282 (0,008) | 0,2268 (0,002) | 0,2316 (0,675) |
| B ruce 2 a 3, N4, 3 | 4 552 | 0,2354 | 0,2029 (0,002) | 0,2268 (0,028) | 0,2275 (0,028) | 0,2347 (0,421) |
| B ruce 2 a 3, N4, 4 | 233 | 0,1867 | 0,1605 (0,042) | 0,1773 (0,236) | 0,1807 (0,309) | |
| B ruce 2 a 3, N3, 2 | 50 018 | 0,3735 | 0,3447 (0,002) | 0,3730 (0,335) | 0,3698 (0,006) | 0,3759 (0,954) |
| B ruce 2 a 3, N3, 3 | 1 192 | 0,4055 | 0,3540 (0,002) | 0,3960 (0,064) | 0,4042 (0,427) | 0,4100 (0,752) |
| B ruka 2, N4, 2 | 35 818 | 0,2803 | 0,2577 (0,002) | 0,2777 (0,072) | 0,2748 (0,002) | 0,2803 (0,477) |
| B ruka 2, N4, 3 | 1 344 | 0,2986 | 0,2607 (0,002) | 0,2832 (0,016) | 0,2877 (0,080) | 0,2906 (0,142) |
| B ruka 2, N3, 2 | 18 165 | 0,4036 | 0,3789 (0,002) | 0,4037 (0,519) | 0,3985 (0,006) | 0,4056 (0,844) |
| B ruka 2, N3, 3 | 501 | 0,4291 | 0,3669 (0,004) | 0,3992 (0,006) | 0,4149 (0,118) | 0,4211 (0,259) |
| B ruka 3, N4, 2 | 24 933 | 0,2144 | 0,1853 (0,002) | 0,2107 (0,032) | 0,2079 (0,002) | 0,2124 (0,218) |
| B ruka 3, N4, 3 | 992 | 0,2238 | 0,1778 (0,002) | 0,2122 (0,090) | 0,2057 (0,016) | 0,2194 (0,317) |
| B ruka 3, N3, 2 | 9 352 | 0,3684 | 0,3292 (0,002) | 0,3684 (0,513) | 0,3630 (0,008) | 0,3715 (0,850) |
| B ruka 3, N3, 3 | 192 | 0,4149 | 0,3582 (0,012) | 0,4271 (0,860) | 0,4282 (0,846) | 0,4412 (0,976) |
| A ruka 1, N4, 2 | 5 586 | 0,6015 | 0,5911 (0,064) | 0,6007 (0,208) | 0,6014 (0,535) | 0,6016 (0,535) |
| A ruka 1, N4, 3 | 76 | 0,6272 | 0,5854 (0,030) | 0,6229 (0,419) | 0,6237 (0,441) | |
| A ruka 1, N3, 2 | 4 252 | 0,6992 | 0,6937 (0,222) | 0,6981 (0,150) | 0,6980 (0,329) | |
| A ruka 1, N3, 3 | 55 | 0,7333 | 0,7053 (0,154) | 0,7247 (0,333) | 0,7311 (0,521) | |

- **Brána (`manuscript_run.txt`):** zasazené H2 vidět v 16 z 20 na trojicích a ve 20 z 20 na dvojicích, hlavní délka 2. B ruce 2 a 3, N4: 0,2310 proti a 0,2091 (p 0,002) a s 0,2282 (p 0,008); menší z přebytků nad a a s: ruka 2 +0,0025, ruka 3 +0,0036, N3 +0,0005. Slovo: H2. Krabička sama tiskne `weak` (její podmínka je zapsaná na trojicích, kde p 0,028).
- **Nad nulou a** je přebytek všude v B: 2,2 až 6,2 procentního bodu shod, v obou rukou, na obou úrovních kmene, na všech délkách. Úprava slova tedy na sousedních kmenech závisí; čisté „nezávisle na kmenech“ neplatí.
- **Nad nulou s** zbývá v hlavní variantě 0,28 procentního bodu (z 23,1 %). Ruce zvlášť hranici 0,01 nedosáhnou (p 0,072 a 0,032), při N3 nezbývá nic (p 0,335 až 0,519). Na trojicích 0,9 bodu, p 0,028.
- **A** nemá nic ani nad nulou a (p 0,064; 76 dvojic míst trojic).
- Proti zasazeným textům: H2 má na dvojicích 0,51 proti 0,33, latina sama rozsekaná na kmen a koncovku 0,85 až 0,96 proti 0,71 až 0,86 (`beside_run.txt`, čtyři texty). Rukopis 0,231 proti 0,209.

**Po složkách (`positions`, různé stránky, B ruce 2 a 3, N4)**

| složka | dvojice kmenů: hodnota; a; s; n | trojice: hodnota; a; s; n |
|---|---|---|
| předpona | 0,6340; 0,5827 (0,002); **0,6331 (0,313)**; 0,6184 (0,002) | 0,6525; 0,5790 (0,002); **0,6500 (0,393)**; 0,6247 (0,006) |
| běhy `e` | 0,5623; 0,5497 (0,006); 0,5559 (0,002); **0,5653 (0,978)** | 0,5537; 0,5348 (0,040); 0,5403 (0,040); **0,5557 (0,591)** |
| konec | 0,5581; 0,5481 (0,002); 0,5546 (0,002); **0,5582 (0,565)** | 0,5620; 0,5433 (0,006); 0,5520 (0,016); **0,5565 (0,128)** |

- **Předponu celou vysvětlí kmen slova před** (nula s: p 0,31 a 0,39), **běhy `e` a konec kmen slova za** (nula n: p 0,98, 0,57, 0,59 a 0,13). Žádná složka nestojí nad „svou“ nulou. Celá úprava stojí nad každou z obou nul jen proto, že každá drží jen jednu stranu slova.
- Po rukou totéž: ruka 2 předpona proti s p 0,649, běhy `e` proti n p 0,932, konec proti n p 0,673; ruka 3 předpona proti s p 0,082, běhy `e` proti n p 0,313, konec skoro nic ani proti a (p 0,042).
- Předpona nese přebytek hlavně: +5,1 bodu nad nulou a, běhy `e` +1,3, konec +1,0.

**Šev z obou stran (post hoc, `split_post_hoc_run.txt`).** Nula x rozdá předponu mezi slovy se stejným kmenem před a běhy `e` s koncem mezi slovy se stejným kmenem za, nezávisle na sobě. Napřed zasazené texty (10 od každého): H1 0 z 10 na obou délkách; H2 10 z 10 na obou délkách; 10 % opsaných míst trojic 7 z 10 a 20 % 10 z 10 (na trojicích). Rukopis nad ní nemá nic: sloupec tabulky výš, p 0,14 až 0,98 ve všech jednotkách. Nula sn (oba sousední kmeny držené naráz) pohne 2 až 18 % pozic a u dvojic kmenů hodnotu `positions` z konstrukce nemění; zasazené H2 nevidí (0 z 10), o rukopisu tedy neříká nic.

- **`phrases`** (celá posloupnost stejná), B N4: dvojice 0,0626 proti a 0,0505, s 0,0608 (p 0,008), x 0,0622 (p 0,277); trojice 0,0264 (120 dvojic míst ze 4 552) proti a 0,0144, s 0,0210 (p 0,006), x 0,0234 (107 dvojic; p 0,066). Jediné, co nad nulou x vyčnívá, jsou celé trojice na stránkách téže složky: 0,0379 proti 0,0293 (78 dvojic míst proti 60; p 0,004); mezi složkami 0,0169 proti 0,0186 (p 0,850). Tahle míra se zvedá i stavem řádku bez opakovaného textu a je jednou z asi stovky post hoc hodnot.

**Téže složky proti různým (`positions`, celá úprava, B ruce 2 a 3, N4)**

| rozsah | dvojice kmenů: dvojic míst; hodnota; a; s; x | trojice |
|---|---|---|
| táž stránka, jiný řádek | 4 090; 0,2962; 0,2589 (0,002); 0,2948 (0,339) | 214; 0,3302; 0,2454 (0,002); 0,3030 (0,044) |
| táž složka, jiná stránka | 48 545; 0,2575; 0,2304 (0,002); 0,2538 (0,004); 0,2566 (0,315) | 2 060; 0,2675; 0,2242 (0,002); 0,2537 (0,018); 0,2605 (0,146) |
| různé složky | 70 571; 0,2128; 0,1945 (0,002); 0,2105 (0,022); 0,2144 (0,882) | 2 492; 0,2089; 0,1854 (0,002); 0,2046 (0,174); 0,2133 (0,796) |

- Stránky téže složky mají vyšší shodu (0,258 proti 0,213), ale stejně vyšší má i nula a (0,230 proti 0,195): je to společná směs úprav složky (I409), ne opakování. Přebytek nad nulou a je +2,7 bodu v téže složce a +1,8 mezi složkami, nad nulou s +0,37 a +0,23.
- Mezi složkami na trojicích nad nulou s nic (p 0,174). Co na trojicích zbývá (p 0,028), je v téže složce.
- Na téže stránce (drift a žvatlání, mimo verdikt) je přebytek nad a největší (+3,7 a +8,5 bodu) a nula s ho u dvojic vezme celý (p 0,339).

## Ukázka na slovech (`show_run.txt`; jazyk B, všechny ruce, 23 179 slov; popis bez nuly)

**Deset nejčastějších opakovaných trojic kmenů v B** (mimo samé `-/-`). Všechna místa každé z nich, se stránkou, řádkem, slovy a úpravami pod sebou, jsou ve výpisu (207 řádků); tady souhrn a první trojice celá.

| # | kmeny | míst / stránek | různých zápisů | nejčastější zápis | `positions` / `phrases` přes dvojice míst na různých stránkách |
|---|---|---|---|---|---|
| 1 | `k y` · `k y` · `k y` | 54 / 21 | 48 | `qokedy qokedy qokedy` 3× | 0,123 / 0,004 |
| 2 | `ch y` · `k y` · `k y` | 24 / 16 | 20 | `chedy qokeey qokeey` 3× | 0,197 / 0,019 |
| 3 | `t y` · `k y` · `k y` | 20 / 13 | 19 | `otedy qokedy qokedy` 2× | 0,189 / 0,006 |
| 4 | `sh y` · `k y` · `k y` | 20 / 14 | 17 | `shedy qokedy qokeedy` 3× | 0,197 / 0,016 |
| 5 | `k y` · `ch y` · `k y` | 17 / 12 | 17 | každý jednou | 0,161 / 0,000 |
| 6 | `k y` · `k y` · `ch y` | 17 / 12 | 16 | `qokeedy qokeedy chedy` 2× | 0,255 / 0,008 |
| 7 | `o l` · `sh y` · `k y` | 15 / 11 | 10 | `ol shedy qokedy` 5× | 0,541 / 0,109 |
| 8 | `k y` · `k y` · `t y` | 14 / 10 | 14 | každý jednou | 0,151 / 0,000 |
| 9 | `k y` · `t y` · `k y` | 13 / 10 | 13 | každý jednou | 0,131 / 0,000 |
| 10 | `k ain` · `sh y` · `k ain` | 13 / 10 | 13 | každý jednou | 0,243 / 0,000 |

Trojice 7 má `positions` 0,541 jen proto, že `ol` má jedinou úpravu (třetina pozic se shoduje z definice).

Trojice 1, `k y` · `k y` · `k y`, všech 54 míst (místo; slova; úpravy předpona/běhy `e`/konec):

```
f31r.10    word  3 of 8   okedy        okedy        qokedy       |  o/1/dy       o/1/dy       qo/1/dy
f31r.10    word  4 of 8   okedy        qokedy       qokeedy      |  o/1/dy       qo/1/dy      qo/2/dy
f41r.10    word  5 of 8   ykedy        qokeedy      qokedy       |  y/1/dy       qo/2/dy      qo/1/dy
f75r.13    word  2 of 8   keedy        qokedy       qokedy       |  -/2/dy       qo/1/dy      qo/1/dy
f75r.13    word  3 of 8   qokedy       qokedy       qokedy       |  qo/1/dy      qo/1/dy      qo/1/dy
f75r.13    word  4 of 8   qokedy       qokedy       qokedy       |  qo/1/dy      qo/1/dy      qo/1/dy
f75r.36    word  2 of 7   keedy        qokeedy      qokey        |  -/2/dy       qo/2/dy      qo/1/y
f75r.38    word  1 of 6   qokeedy      qokeedy      qokedy       |  qo/2/dy      qo/2/dy      qo/1/dy
f75r.38    word  2 of 6   qokeedy      qokedy       qokedy       |  qo/2/dy      qo/1/dy      qo/1/dy
f75r.38    word  3 of 6   qokedy       qokedy       qokeedy      |  qo/1/dy      qo/1/dy      qo/2/dy
f76r.52    word  2 of 9   qokedy       qokeedy      qokedy       |  qo/1/dy      qo/2/dy      qo/1/dy
f77r.21    word  3 of 8   qokeedy      qokedy       qokeey       |  qo/2/dy      qo/1/dy      qo/2/y
f77r.42    word  3 of 8   qokeedy      qokeedy      qokeey       |  qo/2/dy      qo/2/dy      qo/2/y
f78r.24    word  1 of 5   qokeedy      kedy         qokeey       |  qo/2/dy      -/1/dy       qo/2/y
f78r.24    word  2 of 5   kedy         qokeey       qokedy       |  -/1/dy       qo/2/y       qo/1/dy
f79v.14    word  1 of 8   qokeey       qokedy       okeey        |  qo/2/y       qo/1/dy      o/2/y
f79v.19    word  5 of 10  qokedy       qokedy       qokedy       |  qo/1/dy      qo/1/dy      qo/1/dy
f81v.11    word  2 of 11  qokeey       okeey        oky          |  qo/2/y       o/2/y        o/-/y
f81v.11    word  3 of 11  okeey        oky          ykeey        |  o/2/y        o/-/y        y/2/y
f81v.11    word  4 of 11  oky          ykeey        qoky         |  o/-/y        y/2/y        qo/-/y
f81v.11    word  5 of 11  ykeey        qoky         oky          |  y/2/y        qo/-/y       o/-/y
f83r.30    word  2 of 5   okeedy       qokeedy      qoky         |  o/2/dy       qo/2/dy      qo/-/y
f84r.15    word  4 of 12  qokedy       qokeedy      qokedy       |  qo/1/dy      qo/2/dy      qo/1/dy
f84r.22    word  6 of 13  qokedy       qokeedy      qokeedy      |  qo/1/dy      qo/2/dy      qo/2/dy
f84v.7     word  3 of 7   kedy         okedy        qoky         |  -/1/dy       o/1/dy       qo/-/y
f84v.8     word  1 of 6   qokedy       okedy        qokeedy      |  qo/1/dy      o/1/dy       qo/2/dy
f84v.8     word  2 of 6   okedy        qokeedy      okeedy       |  o/1/dy       qo/2/dy      o/2/dy
f84v.14    word  6 of 13  okedy        okedy        qokedy       |  o/1/dy       o/1/dy       qo/1/dy
f103r.4    word  2 of 9   qokedy       okedy        qokeey       |  qo/1/dy      o/1/dy       qo/2/y
f103r.4    word  3 of 9   okedy        qokeey       okey         |  o/1/dy       qo/2/y       o/1/y
f103r.17   word  3 of 10  qokey        keedy        qokeey       |  qo/1/y       -/2/dy       qo/2/y
f103r.36   word  3 of 8   okeedy       qokeedy      qokeey       |  o/2/dy       qo/2/dy      qo/2/y
f104v.44   word  5 of 8   okeeey       qokeeey      okeey        |  o/3/y        qo/3/y       o/2/y
f104v.44   word  6 of 8   qokeeey      okeey        okeey        |  qo/3/y       o/2/y        o/2/y
f106v.43   word  2 of 12  okeey        qokeedy      okeey        |  o/2/y        qo/2/dy      o/2/y
f107v.47   word  5 of 11  qokey        qokey        qokeey       |  qo/1/y       qo/1/y       qo/2/y
f108r.6    word  4 of 13  qokeey       qokeey       qokeedy      |  qo/2/y       qo/2/y       qo/2/dy
f108r.42   word  1 of 10  okeey        qokeey       qokeedy      |  o/2/y        qo/2/y       qo/2/dy
f108r.42   word  2 of 10  qokeey       qokeedy      qokeey       |  qo/2/y       qo/2/dy      qo/2/y
f108r.48   word  9 of 12  qokedy       qokeedy      qokeedy      |  qo/1/dy      qo/2/dy      qo/2/dy
f108v.8    word  4 of 10  qokeedy      okeedy       okeedy       |  qo/2/dy      o/2/dy       o/2/dy
f108v.13   word  3 of 11  qokeey       qokeedy      qokeey       |  qo/2/y       qo/2/dy      qo/2/y
f108v.40   word  3 of 10  qokeedy      qokeedy      qokeedy      |  qo/2/dy      qo/2/dy      qo/2/dy
f108v.42   word  6 of 10  qokeedy      okeedy       qokey        |  qo/2/dy      o/2/dy       qo/1/y
f108v.42   word  7 of 10  okeedy       qokey        qokeedy      |  o/2/dy       qo/1/y       qo/2/dy
f108v.45   word  6 of 11  qokeedy      qokeedy      qokey        |  qo/2/dy      qo/2/dy      qo/1/y
f111r.20   word  8 of 14  okeedy       qokeedy      okeey        |  o/2/dy       qo/2/dy      o/2/y
f111v.9    word  8 of 12  okeey        qokeey       qokey        |  o/2/y        qo/2/y       qo/1/y
f112r.19   word  9 of 12  qokey        qokeey       qoky         |  qo/1/y       qo/2/y       qo/-/y
f112r.37   word  4 of 10  okedy        okeey        okeedy       |  o/1/dy       o/2/y        o/2/dy
f112v.4    word  5 of 9   qokeedy      okeey        qokeedy      |  qo/2/dy      o/2/y        qo/2/dy
f112v.4    word  6 of 9   okeey        qokeedy      qoky         |  o/2/y        qo/2/dy      qo/-/y
f112v.28   word  7 of 11  ykeey        qokeeey      ykeey        |  y/2/y        qo/3/y       y/2/y
f112v.33   word  3 of 10  okeedy       qokedy       qokeedy      |  o/2/dy       qo/1/dy      qo/2/dy
```

Okem: konec se drží uvnitř místa (`dy` nebo `y` přes celou trojici, f81v.11, f75r.13), mezi místy ne; žádný zápis se nevrací víc než třikrát.

**Pět nejdelších posloupností kmenů, které v knize stojí aspoň ve dvou řádcích** (všechny stránky odstavcového textu, 35 050 slov; nejdelší má 5 kmenů, takových je sedm, vypsáno prvních pět, jak je kód našel):

```
1. `k ain` | `sh y` | `k ain` | `ch y` | `k o l`
   f80v.12    kain     shey     qokain   chedy    qokol     |  -/-/ain    -/1/y    qo/-/ain   -/1/dy   qo/-/-
   f95r1.2    qokaiin  shdy     qokaiin  chdy     kol       |  qo/-/aiin  -/-/dy   qo/-/aiin  -/-/dy   -/-/-
2. `t y` | `k y` | `ch y` | `k y` | `k y`
   f111v.5    otedy    qokedy   chedy    qokeey   qokeedy   |  o/1/dy     qo/1/dy  -/1/dy     qo/2/y   qo/2/dy
   f112v.16   qoteedy  qokey    chedy    qokeey   qokeey    |  qo/2/dy    qo/1/y   -/1/dy     qo/2/y   qo/2/y
3. `sh y` | `k y` | `k y` | `k y` | `ch y`
   f77r.21    shedy    qokeedy  qokedy   qokeey   chedy     |  -/1/dy     qo/2/dy  qo/1/dy    qo/2/y   -/1/dy
   f84r.15    shedy    qokedy   qokeedy  qokedy   chedy     |  -/1/dy     qo/1/dy  qo/2/dy    qo/1/dy  -/1/dy
   f84r.22    shedy    qokedy   qokeedy  qokeedy  chedy     |  -/1/dy     qo/1/dy  qo/2/dy    qo/2/dy  -/1/dy
4. `ch y` | `k y` | `k y` | `k y` | `sh y`
   f103r.36   chedy    okeedy   qokeedy  qokeey   shdy      |  -/1/dy     o/2/dy   qo/2/dy    qo/2/y   -/-/dy
   f106v.43   chedy    okeey    qokeedy  okeey    sheey     |  -/1/dy     o/2/y    qo/2/dy    o/2/y    -/2/y
5. `ch y` | `k y` | `k y` | `k y` | `k y`
   f103r.4    ychedy   qokedy   okedy    qokeey   okey      |  y/1/dy     qo/1/dy  o/1/dy     qo/2/y   o/1/y
   f104v.44   chey     okeeey   qokeeey  okeey    okeey     |  -/1/y      o/3/y    qo/3/y     o/2/y    o/2/y
```

Kniha o 35 050 slovech nemá posloupnost šesti kmenů, která by se vrátila v jiném řádku. Pětic kmenů se vrací sedm a žádná stejnými slovy; čtveřic 80 a stejnými slovy jedna. Nejblíž jsou dva řádky téže stránky, f84r.15 a f84r.22: pět kmenů, čtyři slova stejná, liší se čtvrté (`qokedy` proti `qokeedy`).

## Meze

- **Slovo brány (H2) a věcné čtení (šev) se liší.** Registrovaná přísnější nula držela šev jen zleva. Nula n byla zapsaná předem jako řádek vedle, nula x až po pohledu; x je jedna zkouška s vlastní kontrolou na zasazených textech (10 od každého), ne druhá registrace.
- **Hlavní varianta stojí na hraně:** p 0,008 při prahu 0,01 a nejmenším možném p 0,002; přebytek při N3 je +0,0005. Ruce zvlášť práh nedosáhnou.
- **Síla proti opakovanému textu:** registrovaný test na trojicích vidí 10 % opsaných míst opakovaných trojic (19 z 20), 5 % ne; rozdělená nula x vidí 10 % v 7 z 10 a 20 % v 10 z 10 (na ruce 2; B má 3× víc dvojic míst). Opakovaný text u méně než asi desetiny míst opakovaných trojic vyloučený není.
- **H2 se slovy, která se neopakují, test nevidí:** kdyby otevřený text fráze neopakoval, nebo kdyby tentýž kus zprávy šel psát víc způsoby (homofony), úpravy by se nevracely ani při H2. Vyloučeno je čtení „stejný kus zprávy dá vždy stejný kmen i úpravu a text se opakuje jako jazyk“.
- Zasazené H2 má frekvence latinských kusů, ne rukopisu (slovník je z ruky 2, pořadí četností z latiny); posloupností kmenů opakuje míň než rukopis.
- Nula s pohne 29 % pozic dvojic a 51 % pozic trojic, nula x podobně; co se pohnout nedá, zůstává v nule jako v textu. „Nad nulou nic“ platí pro tu část pozic.
- „Náhoda“ u počtů jsou slova rozdaná po celé jednotce; slovník stránky a oddílu drží na místě, takže 4,5× je horní odhad toho, co je nad slovníkem stránky.
- Vyřazené posloupnosti ze samých kmenů s jedinou úpravou: v B 136 různých dvojic kmenů (3 895 dvojic míst) a 14 trojic (36).
- Ruka 3 má mezi složkami 31 dvojic míst trojic, srovnání složek stojí na ruce 2 a na B dohromady.
- Kromě stránek, které přečetl sám (jmenuje je první řádek každého výpisu), je text ZL.
- Čas na jednom jádru: počty 0,4 minuty, části kontroly 8, 9,5, 14 a 10,5 minuty, rukopis 6,5, vedle 2, ukázka pár vteřin, post hoc 9; dohromady 1,0 jádro-hodiny, s první registrací 1,9. Při první registraci běžela třetí část kontroly omylem dvakrát souběžně (druhá kopie psala jen mimo repo).

## Kde se to láme a hypotéza

Shoda úprav se láme na okraji slova: levá půlka úpravy (předpona) jde s kmenem slova před, pravá (běhy `e`, konec) s kmenem slova za, a nic nedrží posloupnost jako celek.

> ?? Hypotéza stavitelky (neměřená): „kmen a úprava“ řeže slovo špatně. Předpona a konec nejsou dvě složky jedné volby na slovo, ale dvě půlky dvou různých švů; jednotkou je šev (konec a běh `e` slova s předponou slova za ním) a mezi dvěma švy stojí kmen. Zkouška: vzít šev jako jeden symbol (běhy `e` a konec slova, předpona dalšího), podmínit ho dvojicí kmenů kolem něj a zeptat se, kolik bitů v něm zbude a jestli se na opakovaných dvojicích kmenů vrací šev, ne slovo; tabulka švu v abecedě kola (I145) je k tomu hotová.

## Jak to pustit

Z `data/`; `phrase_common.py` bere kmen a úpravu z `edit_common.py` a `stem_common.py` a ten nuly z `order_common.py`, takže v `PYTHONPATH` musí být čtyři složky workbenche:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_fraze/test_phrase_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part counts > results/2026-12-04_repeated_stem_runs/counts_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-1 > results/2026-12-04_repeated_stem_runs/plants_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-2 > results/2026-12-04_repeated_stem_runs/plants_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-3 > results/2026-12-04_repeated_stem_runs/plants_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part plants-4 > results/2026-12-04_repeated_stem_runs/plants_4_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part manuscript > results/2026-12-04_repeated_stem_runs/manuscript_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_runs.py --part beside > results/2026-12-04_repeated_stem_runs/beside_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_show.py > results/2026-12-04_repeated_stem_runs/show_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_fraze/phrase_split.py > results/2026-12-04_repeated_stem_runs/split_post_hoc_run.txt
```

Části `phrase_runs.py` jdou v tomto pořadí a po jedné: každá si řádky dřívějších částí kontroly načte z `rows_plants-*.json` a odmítne je, když mají jinou registraci. `first_plants_*_run.txt` jsou výpisy první registrace (jen zasazené texty), dnešním kódem se už nevyrobí.
