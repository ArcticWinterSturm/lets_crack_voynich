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
fakta = []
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

**Soubory.** `practical_run.txt` (hlavička s prahem a příklady), `practical_rows.jsonl` (řádek na plant), `practical_final_*`, `reserve_run.txt`, `false_programs_run.txt`, `wave_cost_run.txt`, `aims_run.txt`, `list_run.txt`.
