# 2026-11-04 short_programs_eiclocks

```toml
jmeno = "short_programs_eiclocks"
datum = 2026-11-04
co = "Krok e/i podle hodiny čtení (písmeno slova, slovo, řádek s periodou 2 až 4, kvadrant cesty; varianty `opposite`, `i±1`, `e±1`) zapojený do lamače krátkých programů jako registr VM2; praktický test, rezerva pravdy, cena; vlna 3 nad f58r jako job soubory s vlastní registrací a floorem."
otazka = "Najde lamač zasazený program s krokem e/i podle hodiny čitelně na obrazovce mezi rodinami vlny, aniž by zhoršil programy bez kroku, a kolik stojí vlna 3 nad f58r?"
mira = "Čitelně = až na duplikáty >= 0,85 a přesně >= 0,70 zapsaných písmen, slova v pořadí (práh z practical.py, beze změny). Rezerva = V pravého klíče minus V nalezeného, týž čtenář. Cena = sekundy na program na jednom jádře x86, jedno vlákno."
nula = "Rezerva: kusy rozdané mezi slova stejným čtenářem. Vlna sama: nuly scoring.py (dealt, words, atoms), stejný program, stejný kód."
kontrola = "Toto je kontrola nástroje: 18 plantů ei_clock_practical.py (12 s hodinou, 6 bez kroku) ve tvaru f58r, latina vynechaná z modelů, bez chyb písaře; obrazovka vlny 1 (před) a s prostory hodin (po) z téhož běhu. O rukopisu neříká nic."
skript = "scripts/bruteforcers/short_programs/short_programs_eiclock.py"
commit = "8b6f12ab"
verdikt = "platí; podmnožina slovo a řádek s periodou 2 doběhla, na f58r nic čitelného (slabé, I279, 2026-11-05_short_programs_w3ei/)"
vysledek = "S hodinami je zasazený program čitelně na 1. místě 11 z 12, bez nich 1 z 12; dvanáctý (`opposite` po písmenu) je na hraně textu: pravý klíč přečte přesně 0,702, nalezený 0,696. Planty bez kroku před i po stejně (5 z 6 na 1. místě, šestý nečitelný i s daným programem). Rezerva: s hodinou nalezený klíč čitelný 5 z 6 (rezerva V −17,8 až +5,9), čtenář bez kroku 0 z 6. Vlna 3: 145 rodin, 902 894 programů, 7 315 úloh, ~7 315 jádro-hodin celá; podmnožiny od 349 jádro-hodin; připravená, nezařazená."
fakta = ["I271"]
soubory = ["practical_run.txt", "practical_rows.jsonl", "practical_plain_run.txt", "practical_plain_rows.jsonl", "practical_summary.txt", "reserve_eiclock_run.txt", "wave_cost_run.txt", "cost_run.txt", "trial/w3eifix_word2_ip1_0000.log", "trial/w3eistep_quarter_opp_0000.log", "trial/floor_trial_job.log", "trial/floor_trial_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 4. 11. 2026)"
```

**Co se dělalo.** Ve vlně 2 měl krok e/i jen hodinu odstavce: stav se volil na začátku odstavce jako nastavení, takže program s krokem byl kniha s nastaveními dvakrát a rovnák ve dvojnásobném prostoru tabulek ztrácel (877 z 4 392 programů horší než bez kroku, I269). Tady je stav **registr čtení VM2 vedle nastavení**, ne volná volba: nastavení odstavce zůstává jedno a stav se posouvá hodinou (`ei_step.ClockProgram`, jméno `<program>~<varianta>@<hodina>:<vzor>`, vzor 1 = variovaný, 0 = opsaný).

| hodina | jak se posouvá | vzory | kde |
|---|---|---|---|
| písmeno | počítadlo písmen slova od jeho začátku | periody 2 / 3 / 4: 2 / 6 / 12 (bez konstantních a bez opakovaného kratšího) | pevný kvadrant, pevné řezy, vedle cesty |
| slovo | počítadlo slov, volný začátek odstavce | 1 / 2 / 3 (do rotace) | totéž |
| řádek | počítadlo řádků, volný začátek odstavce | 1 / 2 / 3 (do rotace) | totéž |
| kvadrant | kvadrant, na kterém cesta stojí | 14 vzorů nad čtyřmi kvadranty, jen ty, které knize báze něco mění | cesty +1 / −1 / +2, řízené cesty |

Na pevném kvadrantu a pevném řezu čte hodinu čtenář cest nad knihou se dvěma bloky (opsaný, variovaný); hodina kvadrantu je kniha, v níž jsou kvadranty vzoru variované; hodina vedle cesty jsou dva registry (W cesty, E hodiny) nad knihou s osmi bloky (`ei_step.ClockWalk`, háček `reading.walk_blocks` v čtenáři a rovnáku). Všechny tři čtou tytéž bity jako stroj stavu `ei_step.compiled` (testy). Řízená cesta má jen hodinu kvadrantu: druhý registr vedle tahu podle kusu postavený není. Varianty všech pět nad seznamem vlny 2 (`scripts/short_programs_w2.json`, jen programy, kterým varianta knihu mění).

**Praktický test** (`ei_clock_practical.py`, práh z `practical.py` beze změny; obrazovka vlny 1 = pevný kvadrant, cesty +1 / −1 / +2 a řízené, pevné řezy podle niti; po = s prostory hodin, seřazeno podle V; jeden běh dá obojí):

| plant | před: čitelně na 1. místě | po: čitelně na 1. místě | program daný |
|---|---|---|---|
| slovo, pevný kvadrant (`i+1` 01, `i-1` 011, `e-1` 0001) | 1 z 3 | 3 z 3 | 3 z 3 |
| písmeno, pevný kvadrant (`i+1` 01 platný los; `opposite` 001 příznivý) | 0 z 2 | 1 z 2 | 1 z 2 |
| řádek, pevný kvadrant (`e+1` 01) | 0 z 1 | 1 z 1 | 1 z 1 |
| slovo, pevný řez `unit` (`i+1` 01) | 0 z 1 | 1 z 1 | 1 z 1 |
| kvadrant cesty (`next.letter` `i+1` 0101, `next.word` `opposite` 0011) | 0 z 2 | 2 z 2 | 2 z 2 |
| registr vedle cesty (`next.letter` `i+1` slovo 01, `next.word` `opposite` řádek 01) | 0 z 2 | 2 z 2 | 2 z 2 |
| kvadrant řízené cesty (`place.driven` `i+1` 0110) | 0 z 1 | 1 z 1 | 1 z 1 |
| **s hodinou celkem** | **1 z 12** | **11 z 12** | 11 z 12 |
| bez kroku (pevný kvadrant 4, cesta 1, řez 1) | 5 z 6 | 5 z 6 | 5 z 6 |

Kde neprošlo, číslem: `q2+opposite+opposite2+below+item~opposite@letter:001` — i pravý klíč přečte přesně jen 0,702 (až na duplikáty 1,000: kusy opisu a položky naproti se kryjí), program daný 1,000 / 0,696, pod prahem přesně o 0,004. Při čtení každého programu celého (ostrá vlna) by byl první (V −1 745,5 proti −1 800,1 vedoucího falešného), obrazovka testu ho vyřadila na sítu (39. z 384, drží se 20). Plant `plain fixed val` (`q1+next2+thread4+item`, seme 11) nečte ani daný program (0,918 / 0,653) před i po, stejně jako ve vlně 2. Na plantech bez kroku se programy s hodinou objeví pod pravým (#2 až #4, například `~e+1@letter:0001`, který na textu skoro nemění nic), ne nad ním. Jediný plant s hodinou čitelný už před zapojením (`e-1` po slově 0001, varianta řídká) přečetl program bez kroku: opis tam čte 0,92 až 0,96 slov. Plant trvá 1 180 až 2 326 s.

**Rezerva** (`reserve.py eiclock`; čtenář `copy` = program bez kroku, `clock` = s hodinou plantu; na plantech bez kroku čte `clock` hodinou `i+1@word:01` nebo `i+1@quarter:0101`):

| plant | `copy`: nalezený klíč | `clock`: nalezený klíč | rezerva V `clock` |
|---|---|---|---|
| `i+1` po slově 01, semena 11 / 12 | 0,610 / 0,571; 0,816 / 0,779 | 0,998 / 0,932; 0,990 / 0,952 | +5,9; −6,5 |
| `e+1` po řádku 01 | 0,811 / 0,799 | 0,982 / 0,967 | +1,5 |
| `opposite` po písmenu 001 | 0,779 / 0,546 | 1,000 / 0,696 (pravý 1,000 / 0,702) | −4,5 |
| `i+1` kvadrant cesty 0101 | 0,839 / 0,817 | 1,000 / 0,973 | 0,0 |
| `opposite` po řádku vedle cesty | 0,082 / 0,076 | 0,957 / 0,922 | −17,8 |
| bez kroku (3 planty) | 0,967; 0,998; 1,000 | 0,770; 0,622; 0,825 | |

S hodinou čitelný 5 z 6, bez kroku 0 z 6. Rezerva V s hodinou −17,8 až +5,9 bitů: rovnák pod hodinou dojde k pravému klíči (u `para` se prostor tabulek zdvojil, tady ne). Program s hodinou není nadmnožina programu bez kroku (vzor nutí variaci na svých místech), na textu bez kroku proto nečte: obojí je v prostoru a program bez kroku tam vyhraje o 1 506 až 2 546 bitů V.

**Vlna 3** (RemoteFox 4. 11.: „udělal bych to pozpátku, ale všechno“). Na f58r, jeho čtení, P-A, mezera `letter`, filtr nesmyslů. Vstupní bod `short_programs_eiclock.py` s vlastní registrací `a0e6853b…` (sha sebe a `scoring.score_program`); registrace vlny 1 `d38092bb…` a vlny 2 `795b9410…` beze změny (ověřeno proti jejich checkpointům). Rodina = druh × hodina × perioda × varianta (145), úloha bere prokládaně každý N-tý program rodiny (`--part k --parts N`), jména `short_programs_w3ei<druh>_<hodina><perioda>_<v>_NNNN` (`fix`, `cut`, `step`, `drive`; `opp`, `ip1`, `im1`, `ep1`, `em1`). Vzory hodiny kvadrantu ponechané po bázích jsou zabalené v `scripts/short_programs_w3ei.json`.

Cena (`cost_run.txt`; sekundy na program po druhu × hodině ze vzorku `wave_cost_run.txt`, 8 levných na rodinu a 3 plná čtení na druh × hodinu, pevný × slovo a cesty × kvadrant z měřených úloh):

| druh | písmeno 2 / 3 / 4 | slovo 2 / 3 / 4 | řádek 2 / 3 / 4 | kvadrant | celkem |
|---|---|---|---|---|---|
| pevný kvadrant (s/program: 23,8 / 9,9 / 13,3) | 42 / 126 / 252 | 9 / 18 / 26 | 12 / 23 / 35 | | 543 h, 101 632 programů |
| pevné řezy (54,9 / 40,3 / 40,7) | 189 / 566 / 1 132 | 69 / 138 / 208 | 70 / 140 / 210 | | 2 720 h, 197 856 |
| cesty +1 / −1 / +2 (17,5 / 19,3 / 39,8 / kvadrant 33,7) | 112 / 336 / 672 | 62 / 124 / 185 | 127 / 255 / 382 | 1 413 | 3 668 h, 519 561 |
| řízené cesty (16,5) | | | | 384 | 384 h, 83 845 |
| celkem | 3 426 | 838 | 1 254 | 1 797 | **7 315 jádro-hodin, 902 894 programů** |

Rozumné podmnožiny (jádro-hodiny, všech pět variant): slovo a řádek s periodou 2 nad všemi druhy (sousední slova, žvatlání) **349**; perioda 2 všech hodin kromě kvadrantu 691; celý pevný kvadrant 543; pevný kvadrant a řezy, slovo a řádek všech period 957; hodina kvadrantu 1 797; registr vedle cesty 2 255; periody 2 a 3 bez kvadrantu 2 416. Výběr jde grepem podle jména úlohy (`grep -E '_(word|line)2_' data/short_programs_w3ei*_jobs.txt`).

Job soubory (úloha ≈ 1 jádro-hodina): `data/short_programs_w3eifix_jobs.txt` (542 řádků), `w3eicut` (2 720), `w3eistep` (3 668), `w3eidrive` (385); 7 315 úloh.

**Úlohy** (z job souborů, lokálně, jedno vlákno, na stroji x86 běžely souběžně 3 procesy; čas = celá úloha se startem):

| úloha | programů | projde filtrem | plné čtení, průměr | na program | úloha | špička paměti |
|---|---|---|---|---|---|---|
| `w3eifix_word2_ip1_0000` (1 ze 2) | 321 | 43 (0,134) | 72 s | 9,9 s | 3 182 s (0,88 h) | 143 MB |
| `w3eistep_quarter_opp_0000` (1 z 332) | 101 | 31 (0,307) | 108 s | 33,7 s | 3 404 s (0,95 h) | 167 MB |

Vzorek ceny pevný × slovo nadsadil (13,1 s), cesty × kvadrant sedí (35,7 s); ostatní druhy jsou ze vzorku a jejich úlohy můžou trvat o třetinu kratší nebo delší.

**Floor** (`short_programs_eiclock_floor.py`): jako floor vlny 2, rodina = rodina vlny 1 + varianta@hodina (`quarter · i+1@word2`, `walk by line · opposite@quarter`), u čtení popis vzoru (`i+1 by the word: as copied varied`). Checkpoint jiné registrace odmítne. Ověřený na zkušebním běhu 4 programů z měřených úloh (`trial/floor_trial_run.txt`): hodnota cesty přečtená floorem sedí se záznamem úlohy. Spuštění po doběhu: `short_programs_eiclock_floor.py 'checkpoints/short_programs_w3ei*.json' --dropped-names --gate --families`.

**Podmnožina slovo a řádek s periodou 2 doběhla** (5. 11. ~7:00, 347 úloh): na f58r nic čitelného, slabé; 19 kandidátů podle čísel i nejlepší ze 100 rodin čtou latinsky nesmysl, nejlepší V (−8 478,5) pod vlnami 1 až 3. Výsledek v podsložce [`2026-11-05_short_programs_w3ei/`](2026-11-05_short_programs_w3ei/README.md), FAKTA I279. Zbytek vlny (~6 966 jádro-hodin) neběžel.

**Meze.** Test nástroje, o rukopisu neříká nic. Planty bez chyb písaře (tolerance v lamači není, I261). Obrazovka testu je kaskáda (pokrytí, síto na 30 slovech pod 8 nastaveními nejvíc pokrývajícími, 20 programů rovnáku); ostrá vlna čte celý každý program, který projde filtrem, takže výsledek testu je dolní mez. Jeden plant na hodinu a druh, dva planty kvadrantu cesty a dva registru. Řízená cesta jen s hodinou kvadrantu. Ceny mimo dvě měřené rodiny jsou ze vzorku 8 + 3.

**Soubory.** `practical_run.txt` a `practical_rows.jsonl` (planty s hodinou; první řádek ze sondy), `practical_plain_*` (bez kroku), `practical_summary.txt` (souhrn obou), `reserve_eiclock_run.txt`, `wave_cost_run.txt` (vzorek), `cost_run.txt` (cena po rodinách), `trial/` (logy měřených úloh, zkušební běh floor).
