# 2026-12-08 units_per_word_and_step

```toml
jmeno = "units_per_word_and_step"
datum = 2026-12-08
co = "Dvě čtečky hypotéz vnější čtenářky. Rodina U: slovo nese 2 až 4 písmena téže abecedy sedmnácti, jedno na JEDNOTKU slova, otevřený text je proud jednotek přes hranice slov; pět členění slova na jednotky, mapa společná nebo po pozici jednotky, klíč na úsek, na stránku, posun nebo jedna z M map po úseku. Rodina K: písmeno je KROK kotvy slova na řadě prstence 2 proti slovu před (nebo ob jedno)"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když písmeno nese každá jednotka slova (U), nebo když ho nese krok kotvy mezi sousedními slovy (K)?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložené části; vedle podíl nepřečtených písmen, u plantů písmena zpět a skóre nalezeného proti zasazenému klíči"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním a vlastním během řešiče: `line`, `adjust`, `slots`, u klíče po úseku `sections`, u položek kola `items`, u rodiny K `r2_order`"
kontrola = "sonda síly a brána se zasazenou latinou před rukopisem, dvě semínka hledání: plant přečten v každé jednotce délky pod oběma semínky ve 100 z 332 pohledů (K 81 z 204 bez osy s posunem úpravy, U 19 ze 110); plant rodiny U psaný po jednotkách musí držet jednotky na slovo do desetiny rukopisu; křížová kontrola: plant po jednotkách nepřečtou čtečky jednoho a dvou písmen na slovo a naopak; zkušební díl na poolu = lokální řádek na číslici"
skript = "workbench/b0/2026-12-08_jednotky/unit_run.py (společné unit_common.py; díly pro pool unit_pool.py, ukázka unit_show.py)"
commit = "viz git log"
verdikt = "ne (100 registrovaných pohledů, latina, dvě semínka): žádný pohled nečte, žádná z 374 buněk nestojí nad všemi losy všech svých nul. 232 pohledů nerozhodnuto nebo mimo rozsah (plant nepřečten, plant nedrží tvar, krok s posunem úpravy nepuštěn kvůli stropu). Vedle: slovy úseku „jednotka = písmeno“ jazyk napsat nejde; přebytek „stejná kotva ob jedno“ je střídání tříd slov a po rozříznutí `l`-slov zesílí"
vysledek = "rukopis: K (298 buněk) C −3,84 až −5,01, E 0,13 až 0,55; nad všemi 20 losy `line` v C v 61 buňkách, nad `r2_order` v 6, v C i E nad oběma v žádné (planty C −3,16 až −3,51). U (76 buněk) C −3,42 až −4,45, E 0,39 až 0,62; nad `slots` v C ve všech 76 (medián z +11,4), nad `items` v žádné z 52 (medián z −1,2), nad `adjust` v 6 (planty C −3,14 až −3,98)"
fakta = ["I442", "I443", "I444"]
soubory = ["registration.json", "plant.jsonl", "plant_own_words.jsonl", "manuscript.jsonl", "word_stock_run.txt", "anchors_run.txt", "shapes_run.txt", "gate_run.txt", "plant_summary_run.txt", "profiles_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_f66r_units_greedy_run.txt", "show_f66r_step_two_words_run.txt", "show_hand2_units_greedy_run.txt", "show_hand2_step_two_words_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev jednotky_1208), 8. 12. 2026"
```

**Odkud zadání.** Dvě starší sondy vnější čtenářky (`per_page_unit_decoder.py`, `positional_slot_decoder.py`, kód mimo `main`, popis v `remotefox/remotefox_otoceni_a_uprava.md`), které se s dnešním nářadím neměřily, a doplněné zadání; není to teze RemoteFoxe. Jeho je jen věta o počtu znaků na slovo (`remotefox/remotefox_loupani_obalky_skrtani.md`, 10. 11. 2026, ~19:45): „me se zda jeden znak hrozne malo, to by byl cely voynich realne par stranek textu. cekal bych spis 2-4“; a k plantu (6. 11. 2026): „šifra neobsahuje výplň … písmeno expanduje náhodně na 1-10 písmen“. Kde ta písmena ve slově jsou (jednotky, sloty, položky kola, krok kotvy), dodává hypotéza.

**Výsledek:** ne. Žádný ze 100 pohledů, které brána poznala, na rukopisu nečte, a nečte ani jediná z 374 buněk. Tři věci vedle verdiktu:

1. **Jednotka = písmeno:** latinu (a italštinu, okcitánštinu, středohornoněmčinu) slovy úseku tak napsat nejde; úsek by musel mít 1,2× až 3,0× víc různých slov (první oddíl).
2. **Krok mezi slovy:** rukopis často stojí nad zamíchaným řádkem (C v 61 z 298 buněk), ale nikdy nad řadou kola v náhodném pořadí (6 z 298, žádná v C i E). Pořadí slov čtečka vidí, řadu kola ne.
3. **Přebytek „stejná kotva ob jedno slovo“** (I429) se reprodukuje, po rozříznutí `l`-slov zesílí a je to střídání tříd slov, ne místo na řadě (druhý oddíl).

**Meze:**

- Jen latina (slovník i ve třech dalších jazycích, čtečka ne); první čtení slova z `box.sources`; kmen N4.
- Plant rodiny U nemá slovník rukopisu (třetinu až devět desetin slov skládá), přísné pravidlo profilu nesplní žádné členění; brána proto říká „čtečka přečte latinu psanou po jednotkách na délky slov rukopisu“, ne „přečte text, který vypadá jako rukopis“.
- Nerozhodnuté: sloty (plant tvar nedrží), posun po úseku až na jeden pohled (hledání klíč nenajde), jednotky na úseku s f66r (mez textu), krok s posunem z úpravy (plant přečten ve 3 pohledech, rukopis nepuštěn kvůli stropu jádro-hodin).
- Dvoutakt s vlastním klíčem pro sudá a lichá slova a dvojice sousedních slov jako symbol se nestavěly (jiné čtečky, další stavba).
- Kotva čteček je z kmene bez `y`; kmeny `ch…`, `sh…` jsou holé a mají buď hledané místo (po prvním znaku), nebo lámou řetěz. Třída slova, ve které přebytek ob jedno je, vstupuje do čtečky jen přes ta hledaná místa.
- Sekce = odstavec `box.sources` (bloky f66r podle okrajových slov ne).
- Sebrané výstupy dílů jsou useknuté kolem 7,6 kB; části, které tím vypadly, se počítaly znovu, výsledné soubory jsou úplné (kontrola: žádná část rukopisu nechybí).

## Nález před čtečkou: slovy rukopisu „jednotka = písmeno“ jazyk napsat nejde

`word_stock_run.txt` (`unit_run.py stock`; jen pisatel plantu, žádná čtečka; 12 stran, mapa `one`, klíč náhodný s písmeny rozdanými podle četností jazyka). Pisatel píše každé slovo úseku znovu s tolika jednotkami, kolik jich má v rukopise, n jednotek nese n dalších písmen otevřeného textu; když úsek má slovo, které ta písmena napíše, vezme ho, jinak slovo složí po jednotkách.

| členění | ruka | jednotek na slovo, rukopis / plant | typů slov, rukopis / plant | entropie jednotek (bity), rukopis / plant | slov, která úsek nemá a musí se složit (latina; italština, okcitánština, středohornoněmčina) |
|---|---|---|---|---|---|
| `canon` | 2 | 3,97 / 3,91 | 1 129 / 3 396 | 4,44 / 5,75 | 89 %; 91, (text krátký), 90 |
| `canon` | 3 | 4,01 / 4,01 | 1 925 / 4 240 | 4,60 / 5,77 | 88 %; 83, (text krátký), 79 |
| `fewest` | 2 | 2,26 / 2,24 | 1 129 / 1 715 | 6,14 / 6,76 | 42 %; 44, 42, 40 |
| `fewest` | 3 | 2,29 / 2,29 | 1 925 / 2 314 | 6,66 / 7,26 | 34 %; 37, 35, 33 |
| `greedy` | 2 | 2,26 / 2,25 | 1 129 / 1 798 | 6,00 / 6,80 | 41 %; 39, 41, 37 |
| `greedy` | 3 | 2,29 / 2,29 | 1 925 / 2 231 | 6,57 / 7,16 | 34 %; 35, 35, 34 |
| `pairs` | 2 | 2,20 / 2,12 | 1 129 / 1 712 | 5,96 / 7,20 | 34 %; 42, 41, 40 |
| `pairs` | 3 | 2,26 / 2,17 | 1 925 / 2 457 | 6,49 / 7,59 | 41 %; 31, 30, 34 |
| `slots` | 2 | 1,96 / 1,44 | 1 129 / 798 | 5,93 / 6,96 | 7 % složeno, ale 43 % slov změnilo vzor slotů a 5 % písmen vynecháno |
| `slots` | 3 | 1,92 / 1,38 | 1 925 / 1 133 | 6,62 / 7,62 | 6 % složeno, 43 % slov změnilo vzor |

- **Co číslo říká.** Kdyby jednotka byla písmeno a text jazyk psaný náhodným vyváženým klíčem, musel by úsek mít 1,2× až 3,0× víc různých slov (ruka 2: 1,5× až 3,0×; ruka 3: 1,2× až 2,2×) a o 9 až 29 % vyšší entropii jednotek (ruka 2: 10 až 29 %; ruka 3: 9 až 25 %), než má. Třetinu až devět desetin slov, která by latina (a stejně italština, okcitánština, středohornoněmčina) potřebovala, úsek nemá.
- **Sloty.** Slot předpony má hrstku tříd, většinu písmen nenapíše; dvě pětiny slov by musely mít jiný vzor slotů, než mají, a slova vyjdou o čtvrtinu kratší.
- **Opačný směr** (písař smí jen slova úseku, bere nejdelší, které napíše další písmena; latina, `plant_own_words.jsonl`): zapíše skoro všechno, vynechá 0 až 1,7 % písmen (sloty do 4,8 %, kánon 6 až 15 %), ale použije jen 16 až 51 % typů slov úseku (kánon 176 a 192 z 1 129, 302 a 316 z 1 925; položky kola 457 až 541 z 1 129 a 843 až 871 z 1 925) a slova mu vyjdou kratší (kánon 1,5 až 1,8 jednotky na slovo proti 4,0; položky kola 1,9 až 2,2 proti 2,26 až 2,29). Latina se tedy slovy úseku napsat dá, jen ne tak, aby vyšel úsek: většina jeho slov zůstane nepoužitá.
- **Co číslo neříká.** Je to jeden náhodný vyvážený klíč na jazyk, ne nejlepší možný: klíč vybraný tak, aby slova úseku psala co nejvíc jazyka, sonda nehledala (hledá ho čtečka na rukopisu samém, oddíl Rukopis). K větě o počtu písmen na slovo a k „žádné výplni“: homofony na úrovni jednotek slovník nezmenší (každá n-tice písmen potřebuje své slovo), kdežto pevný seznam výstupních slov, ze kterého písař vybírá, ano; číslo říká jen to, že mezi těmito dvěma rukopis vypadá jako to druhé, ne kolik písmen slovo nese.
- **Pravidlo tvaru plantu.** Do brány jde plant rodiny U, který drží jednotky na slovo do desetiny rukopisu, vynechá nejvýš 1 % písmen a zlomí nejvýš 5 % slov (`shape_fits`, v registraci předem). Přísné pravidlo (jednotky na slovo, typy slov i entropie jednotek do desetiny, `profile_fits`) se zapisuje vedle a v latině ho nesplní žádné členění (ze 76 napsaných buněk čtyř jazyků jedna: ruka 3, chamtivý rozklad po pozici, okcitánština). Sloty neprojdou ani slabším: nerozhodnuté kvůli plantu.
- Planty do 8. 12. 18:40 psal pisatel jen slovy úseku; jejich sonda síly leží vedle v `plant_own_words.jsonl` a do verdiktu nejde.

## Popis bez čtečky: přebytek „ob jedno slovo“ je střídání tříd slov a po rozříznutí `l`-slov zesílí

`anchors_run.txt` (`unit_run.py anchors`): podíl dvojic slov řádku ve vzdálenosti 1, 2, 3 se stejnou kotvou nebo třídou, proti 500 losům vnitřního pořadí řádku (první a poslední slovo na místě). Pět podob textu (osa `clean`), čtyři míry stejným kódem. V buňce: podíl ob jedno slovo / průměr nuly, z; za středníkem z přímých sousedů. Počet slov (ruka 2: 4481 → 5004 → 3919 → 4367 → 4181 | ruka 3: 5589 → 6022 → 3884 → 4179 → 4062 | f57r + f88v + f66r: 507 → 545 → 418 → 448 → 414); 5 004 u ruky 2 po rozříznutí sedí s počtem vnější čtenářky, řeže se totéž.

| úsek | míra | jak je | `l` rozříznutá | bez prvních řádků | obojí | obojí, bez slov s lavicí |
|---|---|---|---|---|---|---|
| ruka 2 | kotva I429 (kmen N4 i s `y`) | 0,198 / 0,179, z +3,6; sousedé z −2,8 | 0,193 / 0,169, z +4,6; sousedé z −4,7 | 0,196 / 0,179, z +3,1; sousedé z −3,6 | 0,194 / 0,171, z +4,2; sousedé z −4,9 | 0,194 / 0,175, z +3,5; sousedé z −3,4 |
| ruka 2 | třída, dvě (vysoký znak / `ch`, `sh`) | 0,220 / 0,203, z +3,4; sousedé z −7,8 | 0,219 / 0,195, z +4,8; sousedé z −8,3 | 0,213 / 0,193, z +3,9; sousedé z −7,9 | 0,215 / 0,187, z +5,4; sousedé z −8,1 | 0,205 / 0,185, z +4,1; sousedé z −6,0 |
| ruka 2 | třída, tři (I429) | 0,372 / 0,353, z +2,8; sousedé z −5,1 | 0,366 / 0,346, z +2,9; sousedé z −6,4 | 0,371 / 0,347, z +3,2; sousedé z −5,5 | 0,369 / 0,343, z +3,7; sousedé z −6,7 | 0,370 / 0,351, z +2,5; sousedé z −4,5 |
| ruka 2 | kotva čteček (kmen bez `y`) | 0,161 / 0,151, z +2,1; sousedé z +0,2 | 0,140 / 0,131, z +2,3; sousedé z +0,6 | 0,157 / 0,148, z +1,8; sousedé z −0,6 | 0,137 / 0,130, z +1,8; sousedé z −0,0 | 0,145 / 0,140, z +0,9; sousedé z +1,1 |
| ruka 3 | kotva I429 (kmen N4 i s `y`) | 0,203 / 0,187, z +3,7; sousedé z +2,5 | 0,190 / 0,171, z +4,5; sousedé z +2,6 | 0,200 / 0,181, z +3,6; sousedé z +2,0 | 0,191 / 0,168, z +4,5; sousedé z +1,9 | 0,190 / 0,171, z +3,6; sousedé z +2,6 |
| ruka 3 | třída, dvě (vysoký znak / `ch`, `sh`) | 0,270 / 0,253, z +3,9; sousedé z −2,1 | 0,260 / 0,241, z +4,2; sousedé z −2,5 | 0,238 / 0,221, z +3,3; sousedé z −1,0 | 0,231 / 0,212, z +3,5; sousedé z −1,4 | 0,231 / 0,214, z +3,0; sousedé z −0,9 |
| ruka 3 | třída, tři (I429) | 0,393 / 0,372, z +3,1; sousedé z +0,3 | 0,389 / 0,367, z +3,6; sousedé z −0,1 | 0,379 / 0,357, z +2,9; sousedé z +0,8 | 0,382 / 0,356, z +3,6; sousedé z +0,6 | 0,384 / 0,360, z +3,4; sousedé z +0,9 |
| ruka 3 | kotva čteček (kmen bez `y`) | 0,190 / 0,175, z +3,5; sousedé z +3,9 | 0,171 / 0,155, z +4,1; sousedé z +4,8 | 0,182 / 0,167, z +3,0; sousedé z +3,3 | 0,166 / 0,149, z +3,5; sousedé z +3,9 | 0,169 / 0,155, z +2,8; sousedé z +4,5 |
| f57r + f88v + f66r | kotva I429 (kmen N4 i s `y`) | 0,227 / 0,219, z +0,5; sousedé z −0,9 | 0,214 / 0,199, z +1,0; sousedé z −1,1 | 0,233 / 0,226, z +0,4; sousedé z −0,2 | 0,216 / 0,205, z +0,6; sousedé z −0,1 | 0,223 / 0,212, z +0,6; sousedé z −0,6 |
| f57r + f88v + f66r | třída, dvě (vysoký znak / `ch`, `sh`) | 0,284 / 0,263, z +1,3; sousedé z −2,2 | 0,273 / 0,247, z +1,7; sousedé z −2,2 | 0,267 / 0,248, z +1,1; sousedé z −2,5 | 0,261 / 0,238, z +1,4; sousedé z −2,5 | 0,258 / 0,229, z +1,6; sousedé z −2,1 |
| f57r + f88v + f66r | třída, tři (I429) | 0,403 / 0,375, z +1,4; sousedé z −2,7 | 0,393 / 0,369, z +1,2; sousedé z −2,2 | 0,393 / 0,372, z +0,9; sousedé z −2,7 | 0,391 / 0,363, z +1,3; sousedé z −2,3 | 0,392 / 0,357, z +1,4; sousedé z −1,6 |
| f57r + f88v + f66r | kotva čteček (kmen bez `y`) | 0,212 / 0,202, z +0,6; sousedé z −1,4 | 0,198 / 0,180, z +1,3; sousedé z −1,6 | 0,220 / 0,208, z +0,8; sousedé z −0,6 | 0,201 / 0,184, z +1,2; sousedé z −0,6 | 0,213 / 0,200, z +0,8; sousedé z −0,8 |

- **Kotva I429 se reprodukuje** (ruka 2 ob jedno 0,198 proti 0,179, z +3,6; sousedé 0,166 proti 0,181) **a předpověď vnější čtenářky platí:** po rozříznutí `l`-slov přebytek ob jedno zesílí (ruka 2 +3,6 → +4,6, dvě třídy +3,4 → +4,8; ruka 3 +3,7 → +4,5 a +3,9 → +4,2) a úbytek u sousedů v ruce 2 také (−2,8 → −4,7). Vyhození prvních řádků odstavců samo nepřidá nic.
- **Kde přebytek je:** ve střídání tříd slov (kmen s vysokým znakem proti kmeni `ch` / `sh`), ne v místě vysokého znaku na řadě. Kotva I429 dává všem kmenům `ch…y` a `sh…y` totéž místo `y`, chová se tedy jako třída. S kotvou, jak ji berou čtečky této sondy (z kmene bez `y`, holý kmen kotvu nesdílí), zbude u ruky 2 polovina (+2,1) a rozříznutí s ní nehne (+2,3).
- Ruka 3 má u přímých sousedů přebytek kotvy (kotva I429 z +1,9 až +2,6, kotva čteček +3,3 až +4,8), ne úbytek jako ruka 2. Úsek s f66r: nic nad z +1,7.
- Do 8. 12. 21:10 stálo v hlášení této sondy, že přebytek po očištění nezesílí; platilo to jen pro kotvu čteček a je to tímto opraveno.
- **Osa `clean` pro další stavbu:** `unit_common.manuscript(unit, pages, clean)`, `clean` je libovolná sada slov `ljoint` (řez po `l`, pravidlo I374), `nofirst` (první řádek odstavce ven), `nobench` (slova s lavicí ven); vrací text ve tvaru `pair_common.Text`.

## Čím se to liší od změřeného

| co | co četlo | čím se liší |
|---|---|---|
| I398, `2026-11-24_wordwise_units` | každá jednotka kánonu = písmeno, JEDNA společná mapa, 8 stran (2 866 slov), nuly `inside` a `chain`, jedno semínko | bez mapy po pozici, bez klíče po úseku, hledání se startem 6 bitů, jiné nuly; brána C + E tam je |
| I430, `2026-12-08_two_letters_per_word` | dvě půlky slova (kmen \| úprava), dvě mapy | dvě písmena, ne jednotky; tři sloty ani položky kola nemá |
| I423, `2026-12-07_section_setting_reader` | posun nebo režim po úseku | jedno písmeno na slovo (kotva + posun úpravy) |
| I419, I421, I422 | třída slova, úpravy k slov, kotva + posun → 1 písmeno | jedno písmeno na slovo nebo na víc slov |
| I366, I367 | autoklíč na otevřené písmeno před, pořadí abecedy ze seznamu | skrytý stav (písmeno před), ne krok pozorovatelné kotvy slova |
| I428 (rodiny A, B, S), I429 | běh slov na téže kotvě = písmeno; kotva + posun z úprav k slov; popis „stejná kotva ob jedno“ | běh je jen krok 0; hodnotu kroku mezi slovy nečte žádná |
| A15, I412 | popis: počty `e` a `i` mezi sousedy nekrokují; úprava unese 1,8 až 1,9 bitu | o kroku kotvy kmene neříkají nic |
| I146 | pevný krok +1 po řadě mezi PRVNÍMI JEDNOTKAMI sousedních slov; podíl dvojic s d = 1 proti nulám | ptá se, jestli je jedna hodnota kroku častější; tady je každá ze 17 hodnot kroku písmeno, kotva je z kmene (ne první jednotka) a soudí se čtení (C, E) |
| I338, `2026-11-18_move_reader` | symbol textu (řez slova) značí posun po řadě, otevřené písmeno je SKRYTÉ místo, kam se došlo; tabulka [posun][symbol] učená EM, 8 stran | tam je krok skrytý a učí se tabulkou; tady je krok vidět (rozdíl dvou kotev na řadě) a písmeno je krok sám |
| I404, `2026-11-25_ring1_word_order` | začátky sousedních slov jako chůze po sousedních položkách PRSTENCE 1 (stojí nebo o jednu); brána před stavbou | prstenec 1 a jen kroky 0 a 1; tady řada prstence 2 a libovolný krok mod 17 jako písmeno |
| I411, `2026-12-04_carrier_stem_walk` | kmeny sousedních slov jako chůze po sousedních položkách kteréhokoli prstence (stojí nebo o jednu); brána před stavbou | položky prstenců a jen kroky 0 a 1, bez čtení; tady místo znaku na řadě sedmnácti, každý krok písmeno, plant a brána C + E |
| `positional_slot_decoder.py` (mimo `main`) | tři poziční abecedy (začátek, střed, konec), abeceda 20 znaků, vlastní skóre čtyřgramu jako z, 10 losů, f66r, f76r a ~1 000 slov | bez C + E, bez 17 písmen, bez registrace |
| `per_page_unit_decoder.py` (mimo `main`) | jednotky kánonu nebo kusy (`qo`, běh `e`, koncové `dy`), nejvýš 28 druhů (vzácné v jednom koši), VLASTNÍ KLÍČ NA STRÁNKU: liché řádky učení, sudé čtení; a krok po jednotkách po prstenci 2 | viz níž |
| `disc_offset_unrotator.py` (mimo `main`) | krok `(pos_t − pos_t−1) mod 17` mezi celými slovy, vlastní pravidlo kotvy, vlastní skóre jako z, 12 losů, 289 až 1 000 slov | bez C + E, bez kotev `tall` / `first` / `last`, bez kroku ob jedno, bez holého kmene s hledaným místem |

**Co přesně počítá `per_page_unit_decoder.py`** (čteno z kódu): mapu mnoho-na-jedno hledá `many_to_one.search` se startem žíhání 6 bitů na lichých řádcích jedné strany, sudé řádky čte a u latiny je pouští přes `decrypt.Reading`, `decrypt.solve(shifts=False)` a `decrypt.segment`, tedy C i E přes baterii počítá. Nuly jsou `line` (vnitřní slova řádku zamíchaná) a Markovův řetěz dvojic jednotek, výchozích 12 losů, soud přes z (počet losů pod textem tiskne jen u plantu). Registraci, pravidlo „nad všemi losy“ ani uložený výpis nemá; čísla jsou jen v `remotefox/remotefox_otoceni_a_uprava.md`: rukopis z −2,25 až +1,0, jednostránkový plant z +5 až +17,8. Věta v README výsledku I430 „bez brány C + E“ tedy přesná není: C a E tam jsou, chybí pravidlo brány, 20 losů a registrace.

## Jak se čte

- **Text** z `box.sources`, první čtení slova. Ruka 2 f75r až f80v, ruka 3 f103r až f108v (12 a 6 stran, liché strany učení, sudé odložené); úsek f57r + f88v → f66r (učí se f57r a f88v, čte f66r) a obráceně.
- **Členění slova na jednotky (U).** `canon`: jednotky kánonu, jak jsou. `slots`: předpona \| hlava \| běh `e` a konec (`edit_digits.split_prefix`, `split_ending`), prázdný slot nenese nic. `fewest`: nejméně kusů, každý běh znaků uvnitř jedné položky prstenců 1, 3, 4 (pravidlo `box.wheel.windows.fewest`; znak, který v žádné položce není, je kus sám). `greedy`: tytéž kusy zleva, vždy nejdelší. `pairs`: jednotky kánonu po dvou zleva, lichá poslední sama. Každá jednotka má pozici: první / vnitřní / poslední (u slotů slot).
- **Mapy.** `one`: jedna mapa jednotka → písmeno; `position`: vlastní mapa pro každou pozici do téže abecedy (kanál homofonů zvlášť pro pozici, `many_to_one_groups`).
- **Klíč.** `text`: jeden na úsek, dvoustupňové hledání s horkým startem. `page`: vlastní klíč pro každou stránku, liché řádky učení, sudé čtení (tvar její sondy). `shift`: písmeno = abeceda[(místo(jednotka) + s(úsek)) mod 17], úsek je stránka nebo odstavec; sčítací klíč (`additive_key`) ze dvou startů, lepší podle skóre učicí části (přímé žíhání z 300 bitů; volná písmena tříd, napasování a dožíhání); s odloženého úseku se hledá z úseku samého při zmrazeném klíči (`section_key.settled`). `modes`: M = 2 nebo 3 mapy, úsek psaný jednou; největší úsek dá mapu, úseky, které pod ní čtou nejlíp, si ji vezmou, pak mapy a módy střídavě.
- **Rodina K.** Kotva kmene N4 na řadě (`stem_runs`: `tall` / `first` / `last`), L_i = abeceda[(pos(w_i) − pos(w_i−lag)) mod 17], lag 1 nebo 2; krok přes konec řádku ano / ne (přes konec stránky nikdy). Kmen bez znaku řady: `own` = hledané místo pro každý první znak takových kmenů (`ch`, `sh`, znak rodiny `a`, lavice), `break` = slovo nenese nic a řetěz láme. `edit`: navíc hledaný posun pro každou úpravu slova i. Klíč je sčítací nad řádky [místo slova i, šestnáctkrát místo slova i − lag, úprava]: šestnáctkrát místo je minus to místo mod 17, takže místo holého kmene je JEDNO číslo na obou stranách kroku. Když není co hledat (`break`, bez úpravy), čtečka klíč nemá a čte všechny stránky.
- **Konec je baterie** (`spoj_common.judged`): přečtená písmena jako `decrypt.Reading` (úsek = stránka, nepřečtená jednotka je skluz), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Přečteno** = C i E nad všemi 20 losy každé nuly osy; pohled jde na rukopis, jen když plant projde v každé jednotce délky pod oběma semínky hledání.
- **Nula `items` místo `matched`.** `box.wheel.dealt_items` s `matched` rozdává celé položky mezi místa prstence; rozklad slova na kusy položek na místě položky nezávisí, takže by nula byla text sám. Tady se znaky položek prstenců 1, 3, 4 rozdají mezi položky a každá položka drží délku.


## Plant a brána

Plant: latina psaná týmž pravidlem na tvar úseku, bez výplně, bez chyb písaře. Rodina U po jednotkách (oddíl o slovníku výš), rodina K slovy úseku: písař bere slovo, jehož kotva udělá krok, který písmeno žádá; písmeno, které z daného místa žádné slovo nenapíše, se vynechá.

**Profil plantu rodiny K proti rukopisu** (`profiles_run.txt`, ruka 2, 12 stran, `tall`): nejčastější kotva má v rukopise 35 % slov s kotvou (`k`), v plantu 12 %; kotvy stojí na 10 ze 17 míst řady. S holým kmenem jako zlomem nejde napsat 24 až 39 % písmen otevřeného textu (plant je děravá latina: C −3,8 až −4,4 proti −3,2 až −3,5 s holým kmenem jako hledaným místem, kde se vynechá 0 až 6 %). Krok jako písmeno tedy žádá, aby kotvy byly po řadě rozložené zhruba rovnoměrně (náhodná procházka po 17 místech), a rukopis je má na `k` nahuštěné: plant to dohání slovy, která rukopis používá zřídka.

Brána (`gate_run.txt`, `plant_summary_run.txt`; pohled = osa × délka; přečten = C i E nad všemi 20 losy každé nuly, v každé jednotce délky, pod oběma semínky):

| | pohledů | plant drží tvar | prošlo sondou síly (`line`) | přečteno, semínko 1 | přečteno oběma | na rukopis |
|---|---|---|---|---|---|---|
| K, 12 stran, holý kmen = hledané místo | 12 | | 12 | 12 | 12 | 12 |
| K, 12 stran, holý kmen = zlom | 12 | | 12 | 9 | 8 | 8 |
| K, 12 stran, očištěný text (krok ob slovo 30, od slova před 6) | 36 | | 33 | 32 | 31 | 31 |
| K, 12 stran, s posunem z úpravy | 6 | | 3 | 3 | 3 | 0 (strop jádro-hodin) |
| K, 6 stran | 24 | | 22 | 19 | 17 | 17 |
| K, úsek s f66r, oba směry (i očištěný) | 132 | | 33 | 26 | 13 | 13 |
| U, 12 stran | 45 | 26 | 29 | 15 | 14 | 13 (kánon s jedním klíčem mimo rozsah) |
| U, 6 stran | 15 | 9 | 10 | 6 | 6 | 6 |
| U, úsek s f66r, oba směry | 50 | 31 | 13 | 3 | 0 | 0 |

- **Přečtené planty:** K s hledaným místem holého kmene C −3,16 až −3,51, E 0,48 až 0,82, klíč zpět 0,99 až 1,00; U položky kola, dvojznaky po pozici a kánon s módy na 12 stranách C −3,14 až −3,39, E 0,72 až 0,83, zpět 0,94 až 1,00 (na 6 stranách C −3,25 až −3,49, E 0,65 až 0,79, zpět 0,90 až 0,98); vlastní klíč na stránku (tvar její sondy) projde u kánonu (C −3,27 až −3,31, zpět 0,99) a u nejlevnějšího rozkladu jen těsně (C −3,84 až −3,98, zpět 0,58 až 0,71).
- **Nerozhodnuté, hledání** (nalezený klíč má na učicí části horší skóre než zasazený): posun po úseku u slotů, dvojznaků, nejlevnějšího rozkladu (kromě ruky 2 po stránce) a chamtivého rozkladu po odstavci (13 z 20 buněk na 12 stranách, rozdíl 0,3 až 1,0 bitu na písmeno; u kánonu se klíč vrátí a pohled je nerozhodnutý kvůli plantu ruky 2, který vynechá přes 1 % písmen); módy po odstavci a M = 3 u dvojznaků a slotů; polovina buněk kroku s posunem z úpravy.
- **Nerozhodnuté, mez** (nalezený klíč má skóre stejné nebo lepší než zasazený, a plant se nečte): jednotky na úseku s f66r (text klíč o stovkách tříd neurčí), klíč na stránku na 6 stranách a u dvojznaků.
- **Nerozhodnuté, plant:** sloty (tvar nedrží, oddíl o slovníku), u kánonu a dvojznaků ty osy, kde plant vynechá přes 1 % písmen nebo zlomí přes 5 % slov.
- Druhé semínko odstavilo 2 pohledy K na 12 stranách, 2 na 6 stranách, 13 na úseku s f66r a 1 pohled U na 12 stranách a 3 na úseku s f66r. Sloupce „přečteno“ u rodiny U počítají jen pohledy, jejichž plant drží tvar.

## Křížová kontrola slepé skvrny

12 stran, proti nule `line` (`plant_summary_run.txt`); C textu / medián C nuly, v závorce kolik z 20 losů je pod textem v C a v E. Přečteno = 20 a 20.

| plant psaný | čtečka | ruka 2 | ruka 3 | |
|---|---|---|---|---|
| po jednotkách, kánon | táž | −3,15 / −3,67 (20, 20) | −3,16 / −3,72 (20, 20) | přečteno |
| po jednotkách, položky kola | táž | −3,23 / −4,08 (20, 20) | −3,20 / −4,20 (20, 20) | přečteno |
| po jednotkách, sloty | táž | −3,48 / −4,54 (20, 20) | −3,50 / −4,41 (20, 20) | přečteno (plant tvar nedrží) |
| po jednotkách, kánon | kmen → písmeno / kotva + posun / dvě písmena (I430) | −3,94 (15, 5) / −4,67 (16, 5) / −3,40 (4, 16) | −4,02 (3, 19) / −4,80 (14, 15) / −3,47 (4, 13) | nepřečteno |
| po jednotkách, položky kola | kmen → písmeno / kotva + posun / dvě písmena | −4,47 (1, 16) / −4,96 (2, 4) / −3,73 (16, 7) | −4,44 (5, 16) / −4,96 (3, 8) / −3,92 (0, 9) | nepřečteno |
| po jednotkách, sloty | kmen → písmeno / kotva + posun / dvě písmena | −4,64 (20, 12) / −4,76 (20, 18) / −3,85 (5, 4) | −4,69 (10, 20) / −4,89 (15, 0) / −3,82 (19, 9) | nepřečteno |
| jedním písmenem (kotva + posun) | kánon / sloty / položky kola | −3,42 (19, 13) / −4,03 (0, 18) / −3,91 (5, 4) | −3,93 (4, 1) / −3,94 (13, 1) / −4,00 (16, 19) | nepřečteno |
| dvěma písmeny (kmen, úprava) | kánon / sloty / položky kola | −3,72 (4, 17) / −3,82 (4, 5) / −3,69 (20, 19) | −3,67 (16, 13) / −3,84 (7, 15) / −3,90 (16, 14) | nepřečteno (nejtěsněji položky kola, ruka 2: E nad 19 z 20) |

Text psaný po jednotkách čtečky jednoho ani dvou písmen na slovo nevidí a naopak; žádná křížená buňka nestojí nad všemi 20 losy v C i v E.

## Rukopis

`verdict_run.txt`, `manuscript_run.txt`. Registrace `f20728e1…` (`registration.json`) před prvním čtením rukopisu, s pravidlem tvaru plantu, rozsahem a předpovědí „nečte žádný pohled“. 100 pohledů, 374 buněk (pohled × jednotka délky × 2 semínka), každá se všemi nulami osy po 20 losech.

| | pohledů | buněk | C rukopisu | E rukopisu | C nad všemi 20 losy (buněk) | C i E nad všemi 20 losy | medián z (C) |
|---|---|---|---|---|---|---|---|
| K, text jak je (12 a 6 stran, úsek s f66r) | 42 | 158 | −3,84 až −4,95 | 0,13 až 0,55 | `line` 23, `r2_order` 4 | `line` 0, `r2_order` 0 | +0,4 a −0,1 |
| K, očištěný text, krok ob slovo | 34 | 122 | −3,94 až −5,01 | 0,15 až 0,53 | `line` 33, `r2_order` 2 | `line` 3, `r2_order` 0 | +1,0 a −0,2 |
| K, očištěný text, krok od slova před | 5 | 18 | −3,98 až −4,66 | 0,29 až 0,53 | `line` 5, `r2_order` 0 | 0 | +0,6 a −0,1 |
| U (položky kola, dvojznaky, kánon s klíčem po úseku) | 19 | 76 | −3,42 až −4,45 | 0,39 až 0,62 | `line` 21, `adjust` 6, `slots` 76, `sections` 1 z 24, `items` 0 z 52 | `line` 4, `adjust` 1, `slots` 67, `sections` 1, `items` 0 | `line` +1,1; `adjust` +0,4; `slots` +11,4; `items` −1,2 |

- **Přečteno 0 ze 100 pohledů, 0 z 374 buněk.** Nejblíž: ruka 2, krok ob slovo, `tall`, holý kmen = místo, `l`-slova rozříznutá, semínko 2: C nad 20 losy `line` a 18 `r2_order`, E nad 20 a 19 (C −4,67; planty kroku s hledaným místem −3,1 až −3,5); pod semínkem 1 a v ruce 3 pravidlo nesplní.
- **Očištění nepomohlo čtení.** Krok ob slovo přes řádky, 12 stran, C nad všemi 20 losy `line` / `r2_order` (buněk): text jak je 5 / 2 z 20; `l` rozříznutá 10 / 0 z 24; bez prvních řádků 3 / 1 z 16; obojí 7 / 0 z 20; obojí bez slov s lavicí (přepnutí taktu) 3 / 0 z 24; obojí s lavicí jako resetem 10 / 0 z 24. Medián z v C proti `line` +0,5 až +1,5, proti `r2_order` −0,5 až +0,1 ve všech šesti podobách; v E kolem nuly. Rozříznutí `l`-slov tedy přidá proti zamíchanému řádku (stejně jako v popisu bez čtečky), proti přeházené řadě nic.
- Planty týchž pohledů: K s hledaným místem C −3,16 až −3,51, U na 12 stranách −3,14 až −3,39; rukopis leží pod plantem téhož pohledu o 0,17 až 1,09 bitu na písmeno (U) a o −0,06 až 1,88 (K; planty s holým kmenem jako zlomem jsou děravá latina), mezi svými nulami.

## Ukázka

`show_f66r_step_two_words_run.txt`: krok ob slovo, `tall`, holý kmen = místo, text očištěný (`ljoint nofirst`), klíč hledaný na f57r a f88v, čtená f66r. Místa řady od 1.

```
f66r.54 (odložená strana)
   qokeeody     místo 7     -> a
   qokeody      místo 7     -> f
   qokeody      místo 7     -> a
   qokar        místo 7     -> a
   sheky        místo 7     -> a
   qokeeody     místo 7     -> a
   okedy        místo 7     -> a
   kodary       místo 7     -> a

f57r.3 až f57r.5 (učicí strana; f57r.6 je první řádek druhého odstavce a osa `nofirst` ho bere jako nastavení, takže v úseku není)
   f57r.3  qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody   místa 7 7 7 - 7 16 16 7    t l a m a b u c
   f57r.4  dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s  místa 3 16 16 11 1 7 11 16 12   i u s p o s m u n
   f57r.5  qokcho daiin cheeodam                                            místa 7 3 16               c c u

co řešič píše z odložené strany (prvních ~130 písmen)
   rukopis   ??uiiiiiiiueosituulatraaesssliciiiiiiiiiiiiusneeesssiiseeciraecccleneieisoosrettiieeicarouinimiutmeseeteimulcastcioemeeesuntscdantniieis
   plant     ??eadrstiunusmiiauitasastteaarodolisudeisaruinimniususrimetiiueeelraremuticcl?e?atotucelcrtieeaiacidedeuolanupercerriemutiperuiealilctua
   r2_order  ??siiiiiiiaceuiraautortlauelliuiiiiiiiiiiiinesaemulliiemasisemusluammeeiuutelerriimmistsenisiciacellemreiuscorursiemueaepsselutotesiieiu
```

Jednotky, `show_f66r_units_greedy_run.txt` (chamtivý rozklad na kusy položek prstenců 1, 3, 4; pohled je na tomhle úseku nerozhodnutý, plant se z 218 slov nevrací):

```
f66r.54
   qokeeody     q o k | e e o d y            -> ns
   qokeody      q o k | e o d y              -> no
   qokeody      q o k | e o d y              -> no
   qokar        q o k | ar                   -> ni
   sheky        sh e k y                     -> ?
   qokeeody     q o k | e e o d y            -> ns
   okedy        o k e | d y                  -> lo
   kodary       k | o d | ar | y             -> tsie
```

Ruka 2, 12 stran, odložené strany, jak je píše řešič, vedle plantu téhož pohledu a prvního losu nuly (`show_hand2_units_greedy_run.txt`, `show_hand2_step_two_words_run.txt`):

```
U greedy, jeden klíč
  rukopis  fuendicuindintoredmneantaustcemereadirentisentiuarsstiteaacereisrrstonhouuisaicnocereaosnotodrondomecprdiuposdireurdireadirocicuistinsaaalrusmolicereaitsetocere
  plant    utaristotilesauicennaptolomeusetomnesaliiueraciterpilosopantessettameniiueriiudica?oresdicunturmatematiciamatesimediaproductacueetiamperaspiracionemscribiturecm
  items    rstiarstemantearstemartetisudorumarugislemalialitiustetiocedioceiao?nceliusemaliti?t?stemantettexamalotemalitiuscctestestantemantearimantsteleantectetibetstetiu

K ob slovo, tall, holý kmen = místo, `l`-slova rozříznutá
  rukopis   ??uieaesiuerieaseisiuepseiteeencnluteanpelmtrieeiiripaieuscieualiituiniseaetneisusdiioutniuirastpatstemtniisradeisteuaiiettauurnmrscaonmaesiuitaitieisiautiieita
  plant     ??rabicotranstuleruntsicutistetranslatoretpluresaliidefeceruntproptercuodalicuadeoclibrouolocuibusdamesposicionibusillustraremanciauerogreceestdiuinaciolatinecu
  r2_order  ??ciomaaimtoitualieianneiesntraeetnstuacioumsitiitaeauilramttauliismidietuamlnieceuiiuusliceouesmusssursleiiauoiiissuueiissuceolraasiurtetairisuesttieiuusiiiesu
```

V plantech je latina vidět (`…aristotiles auicenna ptolomeus et omnes alii ueraciter…`, `…arabico transtulerunt sicut iste translator et plures alii defecerunt…`). Z rukopisu řešič u jednotek skládá slabiky latiny z opakovaných kusů (`…cere…dire…direadiro…cere`), a nula s rozdanými znaky položek dává totéž (`…stemante…stemarte…malitiu…`).

## Kde se to láme

- **Krok je na dlouhých bězích nula.** Na `f66r.54` stojí všech osm slov na `k`; krok ob slovo je sedmkrát nula a klíč píše jedno písmeno dokola. Z odložené strany leze běh `iiiiiii` o 7 a pak o 12 písmenech, a s řadou v náhodném pořadí tentýž (běh nuly je nula v každém pořadí řady). Jazyk tak dlouhé běhy jednoho písmene nemá; pisatel plantu se jim vyhýbá jen tím, že bere slova, která rukopis používá zřídka (nejčastější kotva 12 % místo 35 %).
- **Proti řadě v náhodném pořadí rukopis nestojí** (6 z 298 buněk v C, žádná v C i E), ač nad zamíchaným řádkem stojí v pětině buněk. Co čtečka vidí, je pořadí slov podle tříd (druhý oddíl), a to na místech řady nezávisí.
- **Jednotky: nad `slots` vždy, nad `items` nikdy.** Které jednotky stojí spolu v jednom slově, text nese silně (z +11); ale rozklad podle pravých položek kola nečte líp než podle položek s rozdanými znaky (medián z −1,2; klíč na stránku −3,2) a proti `adjust` (slova rozdaná mezi výskyty téhož kmene) rukopis nestojí. Je to tuhá stavba slova, ne písmena: stejný obraz jako u I398 a I430.
- **Slovník** (první oddíl): psát latinu po jednotkách znamená psát slova, která úsek nemá. Čtečka na rukopisu hledá právě ten klíč, pod kterým by to šlo, a nenajde ho.
- **Posun po úseku se hledat nedá** (nalezený klíč je o 0,3 až 1,0 bitu na písmeno pod zasazeným i se dvěma starty); jediný pohled, kde plant prošel (chamtivý rozklad, posun po stránce), na rukopisu nečte a nad nulou `sections` nestojí (klíč po úseku celkem: 1 z 24 buněk).

> ?? Hypotéza z lomu (stavitelka, neměřená): na `f66r.54` se osm slov na téže kotvě liší jen úpravou (`qokeeody qokeody qokeody qokar …`). Krok kotvy tam nenese nic; nese-li řádek text, je v tom, jak se úprava změní proti slovu před UVNITŘ běhu téže kotvy, a změna kotvy je hranice jednotky zprávy, ne písmeno. Zkouška týmiž komponentami: sčítací klíč nad řádky [úprava slova i, šestnáctkrát úprava slova i − 1] jen uvnitř běhů stejné kotvy, běh jako řetěz, nula `adjust` uvnitř běhu. A15 a I412 mluví proti kroku v počtu `e` přes všechny sousedy; uvnitř běhů téže kotvy to změřeno není.

## Shoda poolu s lokálním během

Zkušební díl pod vlastním jménem, týž zabalený skript lokálně a na stroji: plant `fewest`, ruka 2, 6 stran (2 345 slov), text i všech 20 losů `line` sedí na číslici (C −3,30, E 0,71, zpět 0,94); stroj 327 s proti 240 s lokálně.

## Rozhodnutí, která nejsou moje

- Jestli pustit na rukopis krok s posunem z úpravy (3 pohledy s přečteným plantem, ~26 jádro-hodin; registrace by byla nová).
- Jestli stavět dvoutakt s vlastním klíčem pro sudá a lichá slova a dvojice slov jako symbol na očištěném textu (osa `clean` je hotová).
- Jestli se má plant rodiny U napříště psát klíčem hledaným tak, aby slova úseku psala co nejvíc jazyka (jediná cesta k plantu se slovníkem rukopisu), nebo jestli nález o slovníku rodinu „jednotka = písmeno“ zavírá.
- Jestli jít po hypotéze z lomu (krok v úpravě uvnitř běhu téže kotvy).
- Věta v README výsledku I430 „bez brány C + E“ o `per_page_unit_decoder.py` není přesná (oddíl výš); oprava patří zápisu.

**Soubory:** `registration.json` (registrace před rukopisem s otisky), `plant.jsonl` a `manuscript.jsonl` (řádek na text a na nulu buňky), `plant_own_words.jsonl` (planty psané jen slovy úseku, do 8. 12. 18:40; do verdiktu nejdou), `word_stock_run.txt`, `anchors_run.txt`, `shapes_run.txt`, `gate_run.txt`, `plant_summary_run.txt`, `profiles_run.txt`, `manuscript_run.txt`, `verdict_run.txt`, `show_*_run.txt`. Cena v uložených řádcích: planty 167,0, planty starého pisatele 19,1, rukopis 79,8, dohromady 266 jádro-hodin (x86_64 a aarch64); k tomu části počítané dvakrát kvůli useknutým výstupům (odhad do 10) a necelé dvě jádro-hodiny lokálně. Z výpisů nebylo nic odstraněno (žádné varování interpretu ani místní cesta v nich není).
