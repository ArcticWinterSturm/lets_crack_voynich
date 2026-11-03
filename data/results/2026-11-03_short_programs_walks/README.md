# 2026-11-03 short_programs_walks

```toml
jmeno = "short_programs_walks"
datum = 2026-11-03
co = "Krátké programy se stavem po kvadrantech (kvadrant řady se posouvá během psaní) a čtení přes řezy; praktická brána: je zasazený text čitelně v tom, co lamač ukáže?"
otazka = "Najde lamač bez znalosti programu, klíče a nastavení zasazený text čitelně na obrazovce, u pevného kvadrantu, u cest po kvadrantech a u řezů, čistě i s chybami písaře?"
mira = "Čitelně = až na duplikáty >= 0,85 a přesně >= 0,70 zapsaných písmen, slova v pořadí (práh v hlavičce výpisu před během). Obrazovka = pořadí podle V (bity nejlepší cesty), místo prvního čitelného programu."
nula = "Žádná pro bránu; rezerva: kusy rozdané mezi slova stejným čtenářem (reserve_run.txt)."
kontrola = "Toto je kontrola: 54 plantů (pevný kvadrant, cesty po kvadrantech, řezy; příznivé a platné losy; čistě a s 4 % chyb a F 0,1), latina vynechaná z modelů, tvar f58r. Kulatá cesta pro 17 tvarů cest v testech."
skript = "scripts/bruteforcers/short_programs/practical.py"
commit = "15151475"
verdikt = "zčásti"
vysledek = "Čistý text se přečte, kde to text dovolí: pevný příznivý 5/5 na 1. místě, platný 2/5, pevný řez jako výstup 3/3, cesty po kvadrantech 6/15, přičemž pravý program je na obrazovce první v 15/15. S chybami písaře 0/30, nečte ani pravý klíč (slova s cizím znakem se nepřečtou). Volné řezy přes niť 0/3: falešný klíč má o 14 až 72 bitů víc než pravda."
fakta = ["I259", "I260", "I261", "I262"]
soubory = ["practical_run.txt", "practical_rows.jsonl", "practical_final_run.txt", "practical_final_rows.jsonl", "reserve_run.txt", "false_programs_run.txt", "wave_cost_run.txt", "aims_run.txt", "list_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 3. 11. 2026)"
```

**Co se dělalo.** Lamač dostal plant a neznal program, klíč ani nastavení. Prohledal tři prostory: 1 519 programů s pevným kvadrantem, 336 základů × cesty po kvadrantech do periody 3 (od začátku slova či řádku do periody 2) a `any` ve vlastní tabulce. Na každém plantu zvlášť běží i program zadaný s neznámým klíčem a pravý klíč, aby bylo vidět, co text vůbec dovolí. Hlavní běh jel nad kódem `f556af85` (před P-A a osou míření); kontrola nad finálním kódem (`15151475`, 8 plantů) je v `practical_final_*`.

**Výsledek** (souhrn z `practical_rows.jsonl`; „plné čtení“ = pravý program přečtený naplno, jak to dělá skutečná vlna):

| plant | čitelně na obrazovce | plné čtení | pravý klíč čitelný | správně z přečtených slov |
|---|---|---|---|---|
| pevný, příznivý | 5/5, místo 1 | 5/5 | 5/5 | 0,992 |
| pevný, platný | 2/5, místa 3, 4 | 2/5 | 5/5 | 0,870 |
| pevný řez jako výstup | 3/3, místo 1 | 3/3 | 3/3 | 0,987 |
| řezy přes niť | 0/3 | 0/3 | 0/3 | 0,269 |
| cesta, příznivý | 2/5, místo 1 | 2/5 | 4/5 | 0,787 |
| cesta, platný | 3/5, místo 1 | 2/5 | 3/5 | 0,793 |
| cesta, `thread4` (ztráta 0,24 až 0,34) | 1/5, místo 1 | 1/5 | 5/5 | 0,666 |
| všechno s chybami písaře | 0/30 | 0/30 | 0/30 | 0,64 až 0,98 |

**Meze.** Neúspěchy jsou většinou mez textu: nalezený klíč má víc bitů než pravý. Silnější hledání (4 pokusy, 2 400 kroků) nepřevedlo přes práh žádný z 8 plantů. Kaskáda testu dává plné čtení jen dvěma programům, skutečná vlna všem. Falešné programy celého prostoru jsou odhadnuté jen na vzorku 240, kde nebyl žádný; to vylučuje zhruba víc než 1,25 % prostoru, nic víc.

**Vlna 1** (RemoteFox 3. 11.: „jo, pusť. zkusíme“). Na f58r, jeho čtení, P-A, mezera `letter`, filtr nesmyslů zapnutý. Job soubory `data/short_programs_w1*_jobs.txt`, nezařazené. Úloha bere prokládaně každý N-tý program svého seznamu (`--part k --parts N`): programy se cenou liší desetinásobně (`sign` projde filtrem a čte se 1 až 4 minuty, většina `item` spadne za sekundu) a seznam je seřazený podle ceny pro člověka, takže souvislý kus by trval od desítek minut po 2,5 h. Odhad = programů × (levný stupeň + podíl, který projde, × plné čtení), podíly z `wave_cost_run.txt` a `../2026-11-03_short_programs_cuts/cost_run.txt`, plné čtení z měření níž.

| rodina | jméno úlohy | programů | úloh | jádro-hodin (odhad) |
|---|---|---|---|---|
| celé položky, jeden kvadrant | `short_programs_w1_NNNN` | 907 | 6 | 5,5 |
| celé položky, `any` | `short_programs_w1any_NNNN` | 573 | 2 | 2,1 |
| jeden kvadrant na odstavec | `short_programs_w1para_NNNN` | 327 | 4 | 4,2 |
| +1 / −1 / +2 po písmeni, slově, řádku | `short_programs_w1step_NNNN` | 2 943 | 40 | 40,1 |
| řízené posuny | `short_programs_w1drive_NNNN` | 1 635 | 27 | 27,2 |
| pevné řezy podle niti a okna, jeden kvadrant | `short_programs_w1cut_<pravidlo>_NNNN` | 2 581 | 62 | 60,3 |
| pevné řezy podle niti a okna, `any` | `short_programs_w1cutany_<pravidlo>_NNNN` | 1 629 | 37 | 36,6 |
| jeden kvadrant na odstavec nad základy s řezem | `short_programs_w1cutpara_<pravidlo>_NNNN` | 903 | 25 | ~25 (změřeno) |
| celkem | | 11 498 | 203 | ~200 |

Pravidla řezu: `before`, `after`, `beforex`, `afterx`, `unit`, `unitbefore`, `unitafter`, `wnext2`, `wprev2`, `waround3`. Bez pravidel od okraje položky, cyklů a posloupností kvadrantů, řezů řízených stavem, kroku e/i, volných řezů a tolerance při hledání.

**Měření úloh** (`wave1_probe/`; jedno jádro x86, jedno vlákno jako na poolu, vedle běžely 2 další procesy):

| úloha | programů | shozeno filtrem | jádro-s | jádro-hodin | na program | špička paměti |
|---|---|---|---|---|---|---|
| `w1step_0000` (prokládaná) | 74 | 51 | 2 665 | 0,74 | 36 s (odhad 49) | 155 MB |
| `w1drive_0000` (prvních 63, souvislá) | 63 | 38 | 3 786 | 1,05 | 60 s (odhad 60) | 148 MB |
| `w1cut_unit_0000` (prvních 73, souvislá) | 73 | 1 | 7 153 | 1,99 | 98 s (odhad 106) | 147 MB |
| `w1cutpara_unit_0000` (prokládaná, ze 2 dílů) | 53 | 5 | 5 221 | 1,45 | 98 s (odhad 61) | 156 MB |

`w1drive_0000` a `w1cut_unit_0000` jely pod kódem před prokládáním a jejich checkpointy mají starší registraci (floor je odmítne); slouží jen jako čas. Souvislý začátek `w1step` (jen pro tempo, `w1step_contiguous_partial_run.txt`): 44 programů, 86 s na program, protože začátek seznamu jsou levné základy s výstupem `sign`. Plné čtení programu, který projde filtrem: cesta ~150 s, pevný řez ~105 s, tedy asi 1,4× až 2× víc než ve vzorku `wave_cost_run.txt` a `cost_run.txt`; odhad vlny proto vzrostl z ~115 na ~200 jádro-hodin (+1 / −1 / +2 je podle změřené úlohy spíš 29 než 40, celek tedy spíš ~190). `para` nad řezy projde filtrem z 88 %, ne ze 40 % jako ve vzorku: job soubor `short_programs_w1cutpara_jobs.txt` je proto psaný s `--hours 0.62` (`short_programs.py jobs --inputs walk --walks para --rule wave1 --hours 0.62`), úloha vyjde ~1 h. Paměť pod 160 MB, vejde se i na nejmenší stroj.

**Floor nad vlnou** (`wave1_probe/floor/floor_probe_run.txt`; 2 až 3 programy z každé rodiny a prokládaná `w1step_0000`, jen zkouška čtení, ne výsledek): přečte checkpointy všech osmi rodin, rodiny dělí podle vstupu, cesty a řezu, vypíše shozené programy po rodinách a jménem (`--dropped-names`), u 29 přečtených programů latinku nad slovy f58r v abecedě kola, přiřazení znak → písmeno a slova na `q-`; hodnota cesty sedí se záznamem úlohy u všech (pevný řez se čte na kole s tabulkami řezů jako v úloze).

**Soubory.** `practical_run.txt` (hlavička s prahem a příklady), `practical_rows.jsonl` (řádek na plant), `practical_final_*`, `reserve_run.txt`, `false_programs_run.txt`, `wave_cost_run.txt`, `aims_run.txt`, `list_run.txt`; vlna 1: `wave1_probe/*_run.txt` a checkpointy měřených úloh, `wave1_probe/floor/` (zkušební běhy a floor).
