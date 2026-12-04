# 2026-12-04 edit_sequence

```toml
jmeno = "edit_sequence"
datum = 2026-12-04
co = "Má posloupnost úprav strukturu textu? Z každého slova se vezme jen úprava (běhy `e`, konec, předpona), kmen se zahodí jako symbol a nechá jen jako podmínka, a řetěz úprav po řádku se ptá, jestli symbol ví o symbolech před sebou; proti tomu úpravy rozdané mezi slovy téhož kmene a zasazená zpráva."
otazka = "Kolik bitů na symbol vezmou úpravy slov 1, 2 a 3 místa zpět z předpovědi úpravy slova na odložených stránkách, nad tím, co dá kmen slova, poloha v řádku, šev a kmen souseda; a je to víc než u úprav rozdaných mezi slovy téhož kmene a stejně jako u zasazené zprávy z latiny?"
mira = "`window w` = o kolik bitů na symbol klesne křížová ztráta na ODLOŽENÝCH STRÁNKÁCH (pět dílů střídavě), když se k základu přidají tabulky [symbol k míst zpět][symbol] pro k = 1..w (iterační škálování, 2 průchody, vyhlazení 20). Základ = počty po vnořených kontextech kmen → poloha → šev → kmen souseda (Dirichlet 2) a jedna tabulka [poloha a šev][symbol] společná všem kmenům. Hlavní hodnota `window 3` na S1 = (běhy `e`, konec), řádky kromě prvních řádků odstavců, všechna slova. `same 3` = totéž, když tabulka smí říct jen „stejný symbol jako k míst zpět“; `beyond 3` = `window 3` − `same 3`."
nula = "Týž kód na textu, kde jsou úpravy rozdané mezi slovy téhož kmene (a) uvnitř stránky, (b) uvnitř řádku, (s) jako (a), ale jen mezi slovy téže polohy v řádku, téhož druhu řádku a téhož švu před sebou; (c) řádky stránky v novém pořadí (jen pro krok přes konec řádku). 200 losů pro rukopis, 100 pro zasazené texty; p = (1 + počet nul ≥ hodnota) / (1 + losů)."
kontrola = "`box.control`, registrace před měřením rukopisu (rule sha256 6858a06c…, každá část tiskne tutéž). NEPROŠLA, jak bylo zapsáno v předpovědi: zasazenou zprávu (latina v ternárních číslicích `e` × konec, písmeno přes tři slova, bez stavu, 5 % lokálních chyb) míra vidí nad nulou (a) při p ≤ 0,01 u 1 z 20 textů; texty bez paměti u 0 z 20 (prošlo); texty z okolí a švu nad nulou (s) u 1 ze 4 (rozdíl 0,0014 bitu, neprošlo). Vedle: třídu písmene na slovo vidí u 2 z 5 textů, zředěnou na 0,7 u 2 z 5, na 0,5 a 0,35 u žádného."
skript = "workbench/b0/2026-12-04_retez/chain_common.py (řetězy, rozložení, základ, míra, nuly, zasazené texty), chain_sequence.py (registrace, části běhu, brána), chain_battery.py (baterie), chain_show.py (ukázka na slovech), test_chain_common.py; kmen a úprava importem z workbench/b0/2026-12-04_kmen/stem_common.py a workbench/b0/2026-12-04_uprava/edit_common.py"
commit = "viz git log"
verdikt = "Nerozhodnuto podle registrace (kontrola neprošla): zpráva v číslicích bez stavu je v pořadí neviditelná, takže ji pořadí nevyloučí ani nepotvrdí. Co data říkají vedle: ruka 2 není „volba bez paměti“ (0,0273 bitu proti 0,0099 u nuly a, p 0,005; proti nule s 0,0184, p 0,005) a leží nad rozsahem zasazené zprávy (0,0024 až 0,0138); ruka 3 má 0,0083 proti 0,0034 (p 0,075) a nad nulami (b) a (s) nic; A nic. Je to 1 % bitů úpravy, ze 40 % opakování téhož symbolu, a přežije rozdání uvnitř řádku (p 0,030 a 0,915): úpravy se drží po řádcích, pořadí uvnitř řádku vidět není."
vysledek = "S1, ostatní řádky, okno 1 / 2 / 3: ruka 2 0,0145 / 0,0219 / 0,0273 (nula a 0,0061 / 0,0081 / 0,0099, vše p 0,005; nula b 0,0125 / 0,0189 / 0,0240, p 0,050 / 0,025 / 0,030; nula s 0,0087 / 0,0141 / 0,0184, p 0,005); ruka 3 0,0108 / 0,0122 / 0,0083 (nula a 0,0050 / 0,0050 / 0,0034, p 0,005 / 0,005 / 0,075; nula b p 0,095 / 0,448 / 0,915; nula s p 0,010 / 0,015 / 0,572); A 0,0099 / 0,0141 / 0,0165 (nula a p 0,070 / 0,229 / 0,532). Běhy slov téhož kmene v B (611 dvojic): okno 1 0,118 proti 0,040 (p 0,005), z toho opakování 0,092. Stejný symbol u sousedů v B: 4 118 z 20 701 dvojic proti 3 889 u nuly a (z +8,5). Baterie: rukopis nic (C z +0,24 a −0,97), zasazenou zprávu v číslicích nepozná (z +0,23)."
fakta = ["I413"]
soubory = ["plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "plants_4_run.txt", "plants_5_run.txt", "manuscript_B_hand_2_run.txt", "manuscript_B_hand_3_run.txt", "beside_A_hand_1_run.txt", "beside_B_hands_2_and_3_run.txt", "beside_f66r_run.txt", "battery_B_hand_2_run.txt", "battery_B_hand_3_run.txt", "battery_planted_message_run.txt", "battery_planted_reduced_run.txt", "show_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_plants-4.json", "rows_plants-5.json", "rows_manuscript_B_hand_2.json", "rows_manuscript_B_hand_3.json", "rows_beside_A_hand_1.json", "rows_beside_B_hands_2_and_3.json", "rows_beside_f66r.json"]
data_v_gitu = true
vyplneno = "stavitelka (worktree retez_1204), 4. 12. 2026"
```

**Hypotéza „nosný kmen a úprava“.** Kmen slova je nosič, zpráva sedí v úpravě. `stem_edit_capacity` změřil, že úprava je vůči okolí volná (zbývá jí 96 % bitů). Volná není nosná: písař, který volí délku běhu `e` a konec bez paměti, dá totéž. Tahle zkouška ty dvě možnosti rozlišuje podle pořadí: text má mezi sousedy závislosti, volba bez paměti ne.

**Výsledek.** Rozlišit se to pořadím nedá, a je vidět proč. Zpráva psaná bez stavu po číslicích (písmeno přes tři slova, na slovo ~0,7 bitu) má mezi sousedními číslicemi 0,009 až 0,014 bitu už v čisté latině a po rozředění slovy, která nic nenesou, ji míra vidí u 1 z 20 textů. Rukopis sám přitom bez paměti není: v ruce 2 ví úprava slova o úpravách tří slov před sebou 0,027 bitu, proti 0,010 u úprav rozdaných po stránce. Je to málo (1 % z 1,74 bitu), ze 40 % je to opakování téhož symbolu a skoro celé to přežije rozdání uvnitř řádku: úpravy drží řádek, ne pořadí slov v něm. Ruka 3 to má třikrát slabší a nad nulami (b) a (s) nic.

> !! Verdikt podle registrace je „nerozhodnuto“, protože kontrola neprošla (bylo to zapsáno předem jako očekávané). Čísla rukopisu níž jsou popis, ne verdikt.

## Co je řetěz a co míra (zapsáno před měřením)

- **Slovo** = (kmen N4, předpona, běhy `e`, konec) z `stem_common` a `edit_common`, první čtení slova z `box.sources`. `qokeedy` = kmen `k y`, `qo` / `2` / `dy`.
- **Řetězy:** S1 = (běhy `e`, konec), S2 = (předpona, běhy `e`, konec), S3 = běhy `e`, S4 = konec, S5 = předpona. Symbol, který jednotka má méně než pětkrát, je `other`. Řetěz jde po slovech řádku, konec řádku ho ukončí. První řádky odstavců se měří zvlášť.
- **Základ** (co se ví bez úprav před slovem): kmen slova, jeho poloha v řádku (první / poslední / uvnitř / jediné, třetina), šev (poslední jednotka slova napsaného před ním) a kmen slova o jedno zpět. Šev kmenů ani poloha se tak nepočítají jako pořadí.
- **Míra** je popsaná v hlavičce. Hodnoty jsou malé a u textu bez paměti nejsou nula (odhad na 8 000 symbolech dá u nul +0,002 až +0,010), proto se čte jen rozdíl proti nule týmž kódem.
- **Nula (b)** hýbe jen slovy, jejichž kmen je v řádku víckrát, takže má málo síly: u zasazené třídy písmene nechá 60 % toho, co je nad nulou (a).
- **Nula (s)** drží polohu a šev: co určuje poloha nebo šev, zůstane na místě. Míra totiž hlásí i pravidlo polohy nebo švu, které platí napříč kmeny (většina kmenů je vzácná a základ se ho po kmenech nenaučí).
- **Varianty:** „jen slova s kmenem položky kola“ = řetěz jen z těch slov (slova mezi nimi se přeskočí; kmeny prstenců 1, 3, 4), proti 30 náhodným sadám jiných kmenů nejbližších četností; „běhy slov téhož kmene“ = jen slovo, jehož kmen je kmen slova před ním; „přes konec řádku“ = první slovo řádku po posledních slovech řádku nad ním, proti nule (c).

## Verdikt předem

Pro B ruku 2 a ruku 3, z rozsahu `window 3` dvaceti zasazených zpráv na slovech té ruky: „`e` a konec nenesou písmena zprávy po řadě bez stavu“, když je ruka pod rozsahem a p proti nulám (a) i (b) je přes 0,05; „má pořadí jako zasazený text“, když leží v rozsahu; jinak nerozhodnuto. Slovo jen s prošlou kontrolou. V předpovědi registrace stálo, že proud ternárních číslic latiny má mezi dvěma číslicemi 0,009 až 0,014 bitu (změřeno na čisté latině), že zpráva v číslicích bude skoro neviditelná, kontrola „message seen“ neprojde a verdikt bude z konstrukce nerozhodnuto. Tak to vyšlo.

## Kontrola (`plants_1_run.txt` až `plants_5_run.txt`)

Zasazené texty mají slova a kmeny ruky 2 (10 843 slov, 8 249 symbolů v ostatních řádcích; ruka má dosazovací H(S1 | kmen) 0,937 bitu na slovo); mění se jen úprava.

- **Zpráva (hlavní):** písmeno latiny = jeho pořadí podle četnosti v textu (0 až 22) jako tři číslice o základu 3, první číslice první; každé nesoucí slovo napíše další číslici. Hodnoty S1 ruky jsou očíslované podle četnosti a hodnota číslo r patří číslici r mod 3; slovo napíše nejčastější hodnotu SVÉHO kmene mezi hodnotami té číslice (číslice má tedy víc hodnot podle toho, co kmen bere), a když kmen žádnou nemá, svou nejčastější hodnotu. Kmen nese, když má hodnoty aspoň dvou číslic (0,572 slov ruky 2). Ostatní slova a předpona každého slova se losují z rozdělení kmene. 5 % nesoucích slov napíše místo číslice hodnotu losovanou z kmene (číslice se spotřebuje, nic se neposune). Kapacita vyšla H(S1 | kmen) 0,71 až 0,72 bitu na slovo.
- **Třída písmene na slovo (vedle):** týž zápis, písmena rozdělená podle četnosti do tří tříd zhruba stejné váhy, třída je číslice (H 0,77 až 0,78).
- Zkusila jsem obojí; hlavní je číslicová zpráva, jak bylo zadáno. Čtenář by tenhle zápis nepřečetl jednoznačně (kmen bez hodnoty číslice píše svou nejčastější), na zjištění pořadí to nevadí.

| zasazeno | textů | `window 3` medián [min, max] | nula (a), medián | p ≤ 0,01 proti (a) | kontrola |
|---|---|---|---|---|---|
| zpráva v číslicích, ruka 2 | 20 | 0,0072 [0,0024, 0,0138] | 0,0052 | 1 z 20 (okno 1: 2 z 20) | má být aspoň 18: NEPROŠLA |
| zpráva v číslicích, ruka 3 (jen rozsah) | 20 | 0,0010 [−0,0041, 0,0055] | | | |
| bez paměti (úprava náhodného slova téhož kmene) | 20 | 0,0016 [−0,0033, 0,0068] | 0,0022 | 0 z 20 (nejmenší p 0,030) | prošla |
| z okolí (poloha, první řádek) | 2 | 0,0378 a 0,0444 | 0,0117 a 0,0106 | 2 z 2; proti nule (s) p 1,000 | |
| ze švu (konec slova před, poloha) | 2 | 0,0530 a 0,0704 | 0,0138 a 0,0186 | 2 z 2; proti nule (s) 0,0516 (p 0,010) a 0,0701 (p 0,505) | proti (s) 1 ze 4: NEPROŠLA |
| třída písmene na slovo | 5 | 0,0232, 0,0267, 0,0060, 0,0046, 0,0056 | 0,0050, 0,0052, 0,0027, 0,0046, 0,0031 | 2 z 5 (okno 1: 4 z 5); proti (b) 2 z 5 | |
| třída písmene, 0,7 slov | 5 | 0,0025 [−0,0010, 0,0106] | 0,0020 | 2 z 5 | |
| třída písmene, 0,5 slov | 5 | 0,0025 [−0,0025, 0,0054] | 0,0024 | 0 z 5 | |
| třída písmene, 0,35 slov | 5 | 0,0015 [0,0012, 0,0030] | 0,0018 | 0 z 5 | |

- **Síla z 20:** 1. Zprávu v číslicích bez stavu o kapacitě rukopisu míra nevidí.
- **Nejmenší viditelná vazba:** nula (a) má sd 0,002 až 0,003 bitu, vidět je tedy přebytek od ~0,007 bitu na symbol (nejslabší zasazený text, který prošel: třída písmene na 0,7 slov, 0,0087 proti 0,0020). Třída písmene na každém nesoucím slově dá přebytek 0,018 až 0,022 u dvou textů a 0,000 až 0,003 u tří: i ta závisí na tom, jak se písmena textu rozpadnou do tříd.
- **Okolí a šev:** proti nulám (a) a (b) je míra hlásí (0,04 až 0,07 bitu). Nula (s) je srovná; u jednoho textu ze švu zbývá 0,0014 bitu (sd nuly 0,0005), protože úprava slova před mění šev. Hodnota rukopisu nad (a) a (b) se proto čte s nulou (s) vedle.
- Nástroj se před registrací měnil třikrát podle zasazených textů (vyhlazení 1 → 20, sdílená tabulka polohy a švu, nula (s)); je to v poli `changes` registrace. Rukopis byl změřen jednou.

## Rukopis (`manuscript_*_run.txt`, `beside_*_run.txt`)

**S1, ostatní řádky, všechna slova: okna** (bity na symbol; v závorce p)

| jednotka | symbolů | základ | okno 1 | okno 2 | okno 3 | rozsah zasazené zprávy |
|---|---|---|---|---|---|---|
| B ruka 2 | 8 249 | 1,737 | 0,0145 | 0,0219 | 0,0273 | 0,0024 až 0,0138 |
| nula (a) | | | 0,0061 (0,005) | 0,0081 (0,005) | 0,0099 (0,005) | |
| nula (b) | | | 0,0125 (0,050) | 0,0189 (0,025) | 0,0240 (0,030) | |
| nula (s) | | | 0,0087 (0,005) | 0,0141 (0,005) | 0,0184 (0,005) | |
| B ruka 3 | 7 121 | 1,840 | 0,0108 | 0,0122 | 0,0083 | −0,0041 až 0,0055 |
| nula (a) | | | 0,0050 (0,005) | 0,0050 (0,005) | 0,0034 (0,075) | |
| nula (b) | | | 0,0094 (0,095) | 0,0120 (0,448) | 0,0109 (0,915) | |
| nula (s) | | | 0,0068 (0,010) | 0,0082 (0,015) | 0,0086 (0,572) | |
| A ruka 1 | 7 449 | 1,173 | 0,0099 | 0,0141 | 0,0165 | |
| nula (a) | | | 0,0081 (0,070) | 0,0129 (0,229) | 0,0165 (0,532) | |
| nula (b) | | | 0,0093 (0,154) | 0,0136 (0,318) | 0,0160 (0,338) | |
| nula (s) | | | 0,0096 (0,323) | 0,0145 (0,701) | 0,0172 (0,806) | |

- **Ruka 2:** slovo o 1, 2, 3 místa zpět přidá 0,0145, 0,0074 a 0,0054 bitu (u nuly a 0,0061, 0,0020, 0,0018). Nad nulou (a) je to 0,017 bitu, nad nulou (s) 0,009: polovinu vysvětlí poloha a šev. Nad nulou (b) 0,003 (p 0,030).
- **Ruka 3:** nad nulou (a) jen okno 1 a 2 (0,006 a 0,007 bitu); poloha a šev to vysvětlí skoro celé (nula s 0,0068 a 0,0082) a okno 3 se od žádné nuly neliší.
- **A:** nic.
- **Brána:** obě ruce leží NAD rozsahem zasazené zprávy; podle registrace nerozhodnuto (kontrola neprošla). Podle pevného p z prvního zadání (obě ruce, nuly a i b pod 0,01) taky nerozhodnuto: největší p 0,915, nejmenší 0,005.

**Řetězy S1 až S5, ostatní řádky: `window 3` proti nulám, s opakováním i bez** (hodnota; nula a (p); nula b (p))

| řetěz | B ruka 2: `window 3` | `same 3` | `beyond 3` | B ruka 3: `window 3` | `same 3` | `beyond 3` | A ruka 1: `window 3` |
|---|---|---|---|---|---|---|---|
| S1 `e`, konec | 0,0273; 0,0099 (0,005); 0,0240 (0,030) | 0,0102 | 0,0171; 0,0083 (0,005); 0,0160 (0,199) | 0,0083; 0,0034 (0,075); 0,0109 (0,915) | 0,0045 | 0,0038; 0,0019 (0,244); 0,0065 (0,945) | 0,0165; 0,0165 (0,532); 0,0160 (0,338) |
| S2 předpona, `e`, konec | 0,0291; 0,0064 (0,005); 0,0253 (0,035) | 0,0041 | 0,0251; 0,0049 (0,005); 0,0220 (0,060) | 0,0085; 0,0006 (0,020); 0,0094 (0,687) | 0,0030 | 0,0055; −0,0009 (0,025); 0,0063 (0,682) | 0,0089; 0,0063 (0,134); 0,0076 (0,139) |
| S3 `e` | 0,0083; 0,0031 (0,005); 0,0072 (0,060) | 0,0043 | 0,0040; 0,0020 (0,015); 0,0034 (0,149) | 0,0063; 0,0033 (0,010); 0,0068 (0,776) | 0,0022 | 0,0041; 0,0024 (0,055); 0,0045 (0,716) | 0,0210; 0,0175 (0,005); 0,0207 (0,294) |
| S4 konec | 0,0156; 0,0055 (0,005); 0,0140 (0,025) | 0,0080 | 0,0076; 0,0026 (0,005); 0,0070 (0,139) | 0,0119; 0,0063 (0,005); 0,0110 (0,194) | 0,0066 | 0,0052; 0,0024 (0,020); 0,0048 (0,249) | 0,0014; 0,0016 (0,647); 0,0011 (0,109) |
| S5 předpona | 0,0120; 0,0065 (0,005); 0,0101 (0,015) | 0,0074 | 0,0046; 0,0021 (0,020); 0,0035 (0,035) | 0,0085; 0,0034 (0,005); 0,0073 (0,050) | 0,0045 | 0,0040; 0,0010 (0,005); 0,0029 (0,015) | 0,0020; 0,0013 (0,239); 0,0019 (0,433) |

- **Která složka:** v B nese přebytek nad nulou (a) hlavně konec (S4: 0,010 v ruce 2, 0,006 v ruce 3), pak předpona (0,006 a 0,005) a běhy `e` (0,005 a 0,003). Předponu jedinou vidí i nula (b) v obou rukou (p 0,015 a 0,050), což sedí na šev. V A je vidět jen `e` (0,0035 nad nulou a, p 0,005).
- **Opakování:** „stejný symbol jako slovo před“ dá v S1 0,0102 bitu z 0,0273 (ruka 2) a 0,0045 z 0,0083 (ruka 3). Bez opakování zbývá v ruce 2 nad nulou (a) 0,009 bitu (p 0,005), nad nulou (b) nic (p 0,199); v ruce 3 nic (p 0,244).
- **Proti I394** (sousední slova mají častěji stejný běh `e`, +0,08): v B má stejný symbol S1 4 118 z 20 701 dvojic sousedů, u nuly (a) 3 889 (sd 27; z +8,5), tedy o 1,1 procentního bodu víc. Je to týž jev: „drží se stejné“. Nad ním je v ruce 2 dalších 0,009 bitu jiné vazby, která ale nepřežije rozdání uvnitř řádku.

**Varianty (S1)**

| varianta | B ruka 2 | B ruka 3 | A ruka 1 | B ruce 2 a 3 |
|---|---|---|---|---|
| první řádky odstavců, `window 3` | 0,0306 (1 366 symbolů); a 0,0112 (0,010); b 0,0274 (0,204) | 0,0168 (2 746); a −0,0015 (0,005); b 0,0135 (0,129) | 0,0265 (1 647); a 0,0170 (0,010); b 0,0283 (0,881) | |
| jen slova s kmenem položky, `window 3` | 0,0166 (1 747); a −0,0060 (0,005); b 0,0171 (0,522); `same 3` 0,0193 | −0,0039 (1 379); a −0,0114 (0,144); b −0,0060 (0,343) | 0,0079 (820); a 0,0026 (0,124) | 0,0242 (3 126); a −0,0015 (0,005); b 0,0252 (0,622); `same 3` 0,0224 |
| totéž nad nulou (a) proti 30 náhodným sadám kmenů stejných četností | +0,0235; sady medián 0,0000, rozsah −0,0115 až +0,0142; 0 z 30 stejně nebo víc | +0,0056; medián +0,0114; 19 z 30 | +0,0050; medián −0,0047; 3 z 30 | +0,0243; medián +0,0055, rozsah −0,0048 až +0,0252; 1 z 30 |
| běhy slov téhož kmene, okno 1 / `window 3` | 0,0913 / 0,1188 (324 dvojic); a 0,0408 / 0,0596 (0,015 / 0,005); b 0,0791 / 0,0985 (0,214 / 0,080) | 0,0843 / 0,1307 (287); a 0,0442 / 0,0854 (0,010); b 0,0537 / 0,0928 (0,005) | 0,0676 / 0,0772 (166); a 0,0537 / 0,0584 (0,070 / 0,060) | 0,1182 / 0,1390 (611); a 0,0402 / 0,0578 (0,005); b 0,0920 / 0,1113 (0,030 / 0,025) |
| přes konec řádku, `window 3` | −0,0031 (1 182); c −0,0072 (0,328) | −0,0072 (1 072); c −0,0085 (0,443) | 0,0066 (1 365); c 0,0001 (0,149) | |

- **Slova s kmenem položky kola:** v ruce 2 mají ve svém řetězu o 0,0235 bitu víc než po rozdání a žádná z 30 náhodných sad kmenů stejných četností tolik nemá. Je to celé opakování (`same 3` 0,0193, `beyond 3` −0,0026) a přežije rozdání uvnitř řádku (p 0,522): slova kmenů `k y` a `t y` mají na řádku častěji tutéž úpravu. V ruce 3 to není (19 z 30 sad má víc), v A slabě.
- **Běhy slov téhož kmene** (žvatlání; 611 dvojic v B): druhé slovo ví o úpravě prvního 0,118 bitu, proti 0,040 po rozdání na stránce a 0,092 po rozdání v řádku (p 0,030). Z 0,139 bitu okna 3 je 0,092 opakování; bez něj zbývá 0,047 proti 0,025 (nula a, p 0,010) a 0,041 (nula b, p 0,224). V ruce 3 stojí běhy i nad nulou (b) (p 0,005): tam pořadí uvnitř běhu něco nese, a je to opakování.
- **Přes konec řádku** nic: první slovo řádku o konci řádku nad sebou neví.
- **f66r** (257 symbolů, všechny řádky, díly po řádcích): 0,009 / −0,007 / −0,015, nula (a) 0,012 / 0,002 / −0,010 (p 0,62 až 0,73). Na jedné stránce se nedá říct nic.

## Baterie (`battery_*_run.txt`)

Řetěz S1 jednotky jako čtení `box.battery`: stránka = úsek, řádek = slovo, symbol = místo řady. Symboly jsou položené na 17 míst podle četnosti (nejčastější symbol na místo nejčastější třídy latiny v 17 třídách baterie; symboly od sedmnáctého dál sdílejí poslední místo). `decrypt.measure(shifts=False, null="inside")`, jak je; vedle totéž proti nule (a), která drží kmeny (A na 40 rozdáních, C na 4).

Použité míry: **A** = log-poměr trigramů jazyka proti společnému modelu 27 dobových jazyků (abeceda položená popořadě); **C** = bity na písmeno latiny po volné záměně místo → písmeno, kterou najde řešič (pořadí abecedy tedy neřeším já); **E** = podíl písmen, která po slití textu padnou do latinských tvarů slov. d1 až d3 srovnávají SLOVA s latinskými tvary a slovo je tu řádek, takže nic neznamenají (ve výpisech jsou).

| text | C proti `inside` (z) | C proti nule a (z) | A latina proti `inside` / nule a (z) | A nejlepší jazyk proti nule a | E (z) |
|---|---|---|---|---|---|
| B ruka 2 | −4,642 proti −4,649 (+0,24) | −0,71 | −2,44 / −1,57 | enhg, z +1,08 | +1,90 |
| B ruka 3 | −4,774 proti −4,743 (−0,97) | −2,55 | −2,51 / −1,39 | piedmontese, z +1,93 | −0,91 |
| zasazená zpráva v číslicích | −4,494 proti −4,499 (+0,23) | −0,19 | −0,28 / −0,25 | sicilian, z +0,92 | +0,95 |
| zasazená třída písmene na slovo | −4,421 proti −4,490 (+3,60) | +3,19 | +3,17 / +1,50 | navarro, z +3,19 | −0,63 |

- Rukopis baterie nevidí: po záměně není latině blíž než řádky se symboly v jiném pořadí ani než úpravy rozdané po stránce.
- Zasazenou zprávu v číslicích nevidí taky, takže její mlčení o rukopisu tu hypotézu nevyvrací. Třídu písmene na slovo zaznamená jako pořadí (C z +3,2 až +3,6), text nepřečte (tři třídy písmen se na latinku převést nedají; E pod nulou).
- Na běhy slov téhož kmene baterie puštěná nebyla (611 dvojic); jsou jen v ukázce a počtech.

## Ukázka na slovech (`show_run.txt`; celé B, všechny ruce, 23 179 slov; popis bez registrace)

**Písmena symbolů S1 podle četnosti v B:** a = `-/-` (7 461), b = `1/dy` (3 020), c = `-/aiin` (1 752), d = `1/y` (1 709), e = `-/y` (1 616), f = `1/-` (1 552), g = `2/y` (1 243), h = `2/dy` (1 191), i = `-/ain` (1 126), j = `-/dy` (1 002), k = `2/-` (556), l = `1/aiin` (152), m = `3/y` (132), n = `1/ain` (114), o = `1,1/y` (104), p = `1,1/dy` (84), q = `3/dy` (64), r = `3/-` (46), s = `2/aiin` (40), t = `1,2/y` (37), dalších 9 symbolů (151 slov) a `other` (27 slov).

**f66r, řádky 50 až 56** (jeho čtení; pod slovem kmen, symbol S1 = běhy `e` / konec, písmeno):

```
f66r.50 (první řádek odstavce)
  slovo   pdaiin   oteedy  opchedy  chap    chefchy      shddy   ypches    cholpchd       okedals
  kmen    p d ain  t y     p ch y   ch a p  ch e p ch y  sh d y  p ch e s  ch o l p ch d  k e d al s
  S1      -/aiin   2/dy    1/dy     -/-     1/y          -/dy    1/-       -/-            1/-
  řetěz   c h b a d j f a f
f66r.51
  slovo   sair   shekey    qokeedar  okal  okedy  qokeedy  qokal  okedy  qokshd
  kmen    s air  sh e k y  k e d ar  k al  k y    k y      k al   k y    k sh d
  S1      -/-    1,1/y     2/-       -/-   1/dy   2/dy     -/-    1/dy   -/-
  řetěz   a o k a b h a b a
f66r.52
  slovo   ykshedy  chady   cthdy  qokees  cheeo   okchody   chekeey   chedy  chckhy
  kmen    k sh y   ch a y  cth y  k e s   ch e o  k ch o y  ch e k y  ch y   ch ckh y
  S1      1/dy     -/dy    -/dy   2/-     2/-     -/dy      1,2/y     1/dy   -/y
  řetěz   b j j k k j t b e
f66r.53
  slovo   shdy  qotedy  chdy  chedy  qotedal   chcpheor      ykady  dar   qotey  kolar
  kmen    sh y  t y     ch y  ch y   t e d al  ch cph e o r  k a y  d ar  t y    k o l ar
  S1      -/dy  1/dy    -/dy  1/dy   1/-       1/-           -/dy   -/-   1/y    -/-
  řetěz   j b j b f f j a d a
f66r.54
  slovo   qokeeody  qokeody  qokeody  qokar  sheky     qokeeody  okedy  kodary
  kmen    k e o y   k e o y  k e o y  k ar   sh e k y  k e o y   k y    k o d ar y
  S1      2/dy      1/dy     1/dy     -/-    1/y       2/dy      1/dy   -/y
  řetěz   h b b a d h b e
f66r.55
  slovo   ykeeody  choekeey    okeody   chekeody      qokeey  dyky     chctho    rotaiin
  kmen    k e o y  ch o e k y  k e o y  ch e k e o y  k y     d y k y  ch cth o  r o t ain
  S1      2/dy     1,2/y       1/dy     1,1/dy        2/y     -/y      -/-       -/aiin
  řetěz   h t b p g e a c
f66r.56
  slovo   dsheol      okaiin  sheodaiin
  kmen    d sh e o l  k ain   sh e o d ain
  S1      1/-         -/aiin  1/aiin
  řetěz   f c l
```

**Jeden řádek z f76r** (čtení ZL; první řádek stránky se dvěma slovy téhož kmene po sobě):

```
f76r.1 (první řádek odstavce)
  slovo   potchokor         chcfhdy   opshdy  qolp     chcphy    chcphdy   opshey  qofshy  opchdy  sain   as   y
  kmen    p o t ch o k o r  ch cph y  p sh y  q o l p  ch cph y  ch cph y  p sh y  p sh y  p ch y  s ain  a s  y
  S1      -/-               -/dy      -/dy    -/-      -/y       -/dy      1/y     -/y     -/dy    -/ain  -/-  -/-
  řetěz   a j j a e j d e j i a a
```

Na f66r.54 je vidět, o čem je řeč: tři slova kmene `k e o y` po sobě mají `2/dy`, `1/dy`, `1/dy` a čtvrté o dvě slova dál zase `2/dy`.

**Deset nejčastějších dvojic sousedních symbolů S1 v B** (20 701 dvojic uvnitř řádků; nula (a), 200 losů):

| dvojice | písmena | počet | nula (a) | sd | z |
|---|---|---|---|---|---|
| `-/-` → `-/-` | aa | 2 593 | 2 593,0 | 0,0 | daná kmeny (slovo bez `e` a bez konce jinou úpravu nemá) |
| `-/-` → `1/dy` | ab | 796 | 784,6 | 13,5 | +0,8 |
| `1/dy` → `-/-` | ba | 708 | 736,2 | 15,3 | −1,8 |
| `1/dy` → `1/dy` | bb | 559 | 461,9 | 15,7 | +6,2 |
| `-/aiin` → `-/-` | ca | 540 | 535,6 | 9,2 | +0,5 |
| `1/-` → `-/-` | fa | 467 | 464,7 | 4,0 | +0,6 |
| `-/-` → `1/y` | ad | 448 | 478,7 | 12,1 | −2,5 |
| `1/y` → `-/-` | da | 437 | 423,8 | 12,0 | +1,1 |
| `-/-` → `-/y` | ae | 422 | 412,4 | 8,2 | +1,2 |
| `-/-` → `1/-` | af | 400 | 401,2 | 3,4 | −0,4 |

Z deseti nejčastějších dvojic stojí nad nulou jediná: `1/dy` po `1/dy` (o 97 víc, než dá rozdání po stránce).

**Pět nejdelších běhů slov téhož kmene v B** (566 běhů, 640 dvojic; 510 běhů o dvou slovech, 42 o třech, 11 o čtyřech, 2 o pěti, 1 o šesti; úprava = předpona/`e`/konec):

| místo | kmen | slova | úpravy |
|---|---|---|---|
| f81v.11 | `k y` | `qokeey okeey oky ykeey qoky oky` | qo/2/y, o/2/y, o/-/y, y/2/y, qo/-/y, o/-/y |
| f75r.13 | `k y` | `keedy qokedy qokedy qokedy qokedy` | -/2/dy, qo/1/dy, qo/1/dy, qo/1/dy, qo/1/dy |
| f75r.38 | `k y` | `qokeedy qokeedy qokedy qokedy qokeedy` | qo/2/dy, qo/2/dy, qo/1/dy, qo/1/dy, qo/2/dy |
| f103r.4 | `k y` | `qokedy okedy qokeey okey` | qo/1/dy, o/1/dy, qo/2/y, o/1/y |
| f104v.44 | `k y` | `okeeey qokeeey okeey okeey` | o/3/y, qo/3/y, o/2/y, o/2/y |

Všech pět je kmen `k y`. Konec se uvnitř běhu drží (v f81v.11 šestkrát `y`, v f75r třikrát celý běh `dy`), mění se běh `e` a předpona.

## Meze

- **Kontrola neprošla.** Míra nevidí zprávu psanou bez stavu po číslicích o kapacitě rukopisu, takže „úprava nese zprávu“ touhle zkouškou padnout nemůže. Kapacita zasazené zprávy (0,71 bitu na slovo) je pod dosazovací hodnotou rukopisu (0,94).
- Hodnoty jsou setiny bitu a u textu bez paměti nejsou nula; čte se jen rozdíl proti nule. Nula (b) má málo síly (hýbe jen slovy s kmenem, který je v řádku víckrát).
- Míra hlásí i pravidlo polohy nebo švu platné napříč kmeny; nula (s) to srovná až na 0,0014 bitu u jednoho textu ze čtyř. V ruce 2 zbývá nad nulou (s) 0,009 bitu.
- Zápis písmene do číslic (pořadí podle četnosti, základ 3) je volba stavitelky; jiný kód (číslice podle abecedy, první číslice jako samohláska / souhláska) může mít mezi číslicemi vazbu větší. Nezkoušeno.
- Okna jsou kumulativní (tabulky 1..w dohromady); slovo o 2 a 3 místa zpět samo se neměřilo, jen jako přírůstek.
- Nuly pro zasazené texty mají 100 losů (nejmenší p 0,0099), nula (s) jen u hlavního řetězu S1. Rozsah zasazené zprávy v ruce 3 je bez nul.
- Kromě stránek, které přečetl sám (jmenuje je první řádek každého výpisu), je text ZL. f66r není v jednotkách verdiktu.
- Baterie má slovník a řešič jen pro latinu a řádek bere jako slovo; d1 až d3 tu nic neříkají.
- Čas na jednom jádru: části kontroly 4 až 12 minut, ruka rukopisu 10 až 11, A 9,5, baterie 5,5 minuty na text; dohromady asi 1,7 jádro-hodiny.

## Kde se to láme a hypotéza

Úprava slova o úpravách před sebou něco ví, ale to, co ví, přežije zamíchání slov téhož kmene uvnitř řádku, a přes konec řádku se to nepřenáší. Láme se to tedy na řádku: řádek má svou směs úprav (na jednom řádku víc `1/dy`, na jiném `2/y`), slova v něm pořadí nemají.

> ?? Hypotéza stavitelky (neměřená): úprava není proud symbolů, ale stav, který se drží po řádku a s novým řádkem se nastaví znovu; totéž, co I219 říká o počtu `e` po stránce, o úroveň níž. Zkouška: kolik bitů o úpravě slova dá řádek nad kmenem a stránkou (úpravy rozdané mezi řádky stránky), jestli sousední řádky mají směs podobnější než vzdálené, a jestli směs řádku jde s jeho prvním slovem. A k otázce zprávy: pořadí ji nerozhodne, rozhodla by čitelnost, tedy jestli existuje tabulka (kmen, úprava) → číslice, při které se běhy slov téhož kmene čtou stejně na dvou místech textu.

## Jak to pustit

Z `data/`; `chain_common.py` bere kmen a úpravu z `edit_common.py` a `stem_common.py` a ten nuly z `order_common.py`, takže v `PYTHONPATH` musí být čtyři složky workbenche:

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_retez OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_retez/test_chain_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-1 > results/2026-12-04_edit_sequence/plants_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-2 > results/2026-12-04_edit_sequence/plants_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-3 > results/2026-12-04_edit_sequence/plants_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-4 > results/2026-12-04_edit_sequence/plants_4_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part plants-5 > results/2026-12-04_edit_sequence/plants_5_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part manuscript --unit "B hand 2" > results/2026-12-04_edit_sequence/manuscript_B_hand_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part manuscript --unit "B hand 3" > results/2026-12-04_edit_sequence/manuscript_B_hand_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part beside --unit "A hand 1" > results/2026-12-04_edit_sequence/beside_A_hand_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part beside --unit "B hands 2 and 3" > results/2026-12-04_edit_sequence/beside_B_hands_2_and_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_sequence.py --part beside --unit "f66r" > results/2026-12-04_edit_sequence/beside_f66r_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "B hand 2" > results/2026-12-04_edit_sequence/battery_B_hand_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "B hand 3" > results/2026-12-04_edit_sequence/battery_B_hand_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "planted message" > results/2026-12-04_edit_sequence/battery_planted_message_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_battery.py --text "planted reduced" > results/2026-12-04_edit_sequence/battery_planted_reduced_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_retez/chain_show.py > results/2026-12-04_edit_sequence/show_run.txt
```

Části `chain_sequence.py` jdou v tomto pořadí: každá si řádky dřívějších částí načte z `rows_*.json` a odmítne je, když mají jinou registraci; druhá ruka si načte i řádky první, aby brána viděla obě.
