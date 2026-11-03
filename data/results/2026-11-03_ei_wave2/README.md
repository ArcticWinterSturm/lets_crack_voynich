# 2026-11-03 ei_wave2

```toml
jmeno = "ei_wave2"
datum = 2026-11-03
co = "Krok e/i se stavem po odstavci (`opposite`, `i+1`, `i-1`, `e+1`) zapojený do lamače krátkých programů; praktický test před zapojením a po něm, rezerva, cena; vlna 2 nad f58r (`opposite`, `i+1`, `i-1`) jako job soubory s vlastní registrací a floorem."
otazka = "Najde lamač zasazený program s krokem e/i po odstavci čitelně na obrazovce, když krok zná, a kolik stojí vlna 2 nad f58r?"
mira = "Čitelně = až na duplikáty >= 0,85 a přesně >= 0,70 zapsaných písmen, slova v pořadí (práh z practical.py). Rezerva = V pravého klíče minus V nalezeného, týž čtenář. Cena = sekundy na program na jednom jádře x86, jedno vlákno."
nula = "Rezerva: kusy rozdané mezi slova stejným čtenářem. Vlna sama: nuly scoring.py (dealt, words, atoms), stejný program, stejný kód."
kontrola = "Toto je kontrola nástroje: 17 plantů practical.py --wave 2 (10 s krokem, 1 bez losu, 6 bez kroku) ve tvaru f58r, latina vynechaná z modelů, bez chyb písaře; před zapojením (--search none) a po něm. O rukopisu neříká nic."
skript = "scripts/bruteforcers/short_programs/short_programs_ei.py"
commit = "ab525d81"
verdikt = "platí"
vysledek = "S krokem je zasazený program čitelně na 1. místě 10 z 10, bez zapojení kroku 3 z 10; planty bez kroku 5 z 6 na 1. místě před i po. Rezerva: nalezený klíč čitelný při čtení bez kroku 2 z 8, s variantami jako volnou volbou 7 z 8, se stavem po odstavci 8 z 8. Vlna 2 (`opposite`, `i+1`, `i-1`): 140 úloh, ~141 jádro-hodin podle měřených úloh (vzorek ceny říkal ~101), připravená, nezařazená."
fakta = ["I267"]
soubory = ["practical_before_run.txt", "practical_before_rows.jsonl", "practical_after_run.txt", "practical_after_rows.jsonl", "practical_probe_run.txt", "practical_probe_rows.jsonl", "reserve_ei_run.txt", "reserve_ei_weak_run.txt", "wave_cost_run.txt", "trial/w2fix_ip1_0000.log", "trial/w2cut_ip1_0000.log", "trial/w2step_opp_0000.log", "trial/floor_trial_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 3. 11. 2026)"
```

**Co se dělalo.** Krok e/i (`scripts/bruteforcers/short_programs/ei_step.py`) mění opsaný kus podle stavu: `opposite` = položka naproti přes střed, `i+1` / `i-1` = běh `i` po `a` o jedno delší / kratší, `e+1` / `e-1` totéž pro poslední běh `e`. Ve vlně 2 je jen hodina odstavce: stav se volí na začátku odstavce jako jeho nastavení, takže program s krokem je kniha s nastaveními dvakrát, jednou opsanými a jednou variovanými (`ei_step.ParaProgram`, jméno `<program>~<varianta>@para`). Čtenář, rovnák, kaskáda i plant ji berou jako obyčejnou knihu; `cascade.py` ani `straighten.py` se neměnily. Varianta, která knize nemění žádnou buňku, kterou opis píše, se nevypisuje: ten program je ve vlně 1.

**Praktický test** (`practical.py --wave 2`, jedna obrazovka přes všechny rodiny vlny 2 seřazená podle V; „před“ = hledání bez variant, `--search none`):

| plant | před: čitelně na 1. místě | po: čitelně na 1. místě |
|---|---|---|
| s krokem (`opposite` 3, `i+1` 4, `i-1` 2, `e+1` 1; pevný kvadrant, cesta, pevný řez) | 3 z 10 | 10 z 10 |
| `opposite` na pevném řezu | bez losu | bez losu |
| bez kroku (pevný kvadrant, cesta, řez) | 5 z 6 | 5 z 6 |

Plné čtení pravého programu je čitelné ve všech 10 i před zapojením (obrazovka testu je kaskáda, plné čtení dostanou jen 2 nejlepší podle rychlého; skutečná vlna čte naplno každý program, který projde filtrem).

**Rezerva** (`reserve.py ei`, 8 plantů s krokem: 4 varianty × 2 semena; čtenář `copy` = program bez kroku, `free` = varianty jako volná volba místa v každé buňce, `para` = stav po odstavci): nalezený klíč čitelný 2 z 8 / 7 z 8 / 8 z 8. Na 8 plantech bez kroku dává `para` tatáž čísla jako `copy`, až na `i-1` se semenem 1 (nalezený klíč o 3 bity jinde, čitelný v obou). `reserve_ei_weak_run.txt` je dřívější běh téhož na slabších programech plantu (pravý klíč při čtení `copy` vrátí 0,38 / 0,20), hlavní je `reserve_ei_run.txt`.

**Vlna 2** (controller 3. 11.: `opposite` a `i±1` po odstavci; `e+1`, `e-1` zatím ne). Na f58r, jeho čtení, P-A, mezera `letter`, filtr nesmyslů. Vstupní bod `short_programs_ei.py` má vlastní registraci (sha sebe a `scoring.score_program`); `short_programs.py`, jeho registrace (`d38092bb…`, v `main` i v této větvi stejná) a floor vlny 1 se neměnily. Seznam programů je zabalený v `scripts/short_programs_w2.json` (všech pět variant), úloha bere prokládaně každý N-tý program své rodiny (`--part k --parts N`).

| rodina | jméno úlohy | `opposite` | `i+1` | `i-1` |
|---|---|---|---|---|
| pevný kvadrant, celé položky | `short_programs_w2fix_<v>_NNNN` | 422 programů, 2 úlohy, 2,1 h | 642, 2, 2,2 h | 445, 1, 0,8 h |
| pevné řezy podle niti, pevný kvadrant | `short_programs_w2cut_<v>_NNNN` | 697, 13, 13,5 h | 1 522, 25, 25,0 h | 984, 17, 16,7 h |
| cesty +1 / −1 / +2 po písmeni, slově, řádku | `short_programs_w2step_<v>_NNNN` | 2 394, 33, 33,2 h | 1 926, 8, 8,3 h | 1 494, 13, 13,2 h |
| řízené cesty | `short_programs_w2drive_<v>_NNNN` | 1 330, 17, 17,1 h | 1 070, 5, 4,8 h | 830, 4, 4,0 h |
| celkem | | 65,9 h | 40,3 h | 34,7 h |

Celkem 140 úloh, 140,9 jádro-hodin (x86, jedno vlákno). `<v>` = `opp`, `ip1`, `im1` (`ep1`, `em1` pro pozdější `e±1`, seznam je má). Job soubory `data/short_programs_w2fix_jobs.txt` (5 řádků), `w2cut` (55), `w2step` (54), `w2drive` (26).

**Úlohy** (měřené lokálně z job souborů, jedno vlákno, tři procesy souběžně na jednom stroji x86; čas = celá úloha se startem; dělení úloh bylo tehdy podle vzorku ceny):

| úloha | programů | projde filtrem | plné čtení, průměr | na program | úloha | špička paměti |
|---|---|---|---|---|---|---|
| `w2fix_ip1_0000` (1 ze 3) | 214 | 29 (0,136) | 85 s | 12,5 s | 2 683 s (0,75 h) | 193 MB |
| `w2cut_ip1_0000` (1 z 20) | 77 | 52 (0,675) | 86 s | 58,3 s | 4 493 s (1,25 h) | 185 MB |
| `w2step_opp_0000` (1 z 18) | 133 | 45 (0,338) | 142 s | 49,4 s | 6 578 s (1,83 h) | 169 MB |

Vzorek ceny (`wave_cost_run.txt`, 10 programů na rodinu) podcenil plné čtení (pevný 107 s, řezy 57 s, cesty 123 s) i podíl, který projde (`i±1` na pevném kvadrantu 0 z 10; levný stupeň přes celou rodinu: `i+1` 0,131, `i-1` 0,065; cesty `opposite` 0,20 proti 0,34). Tabulka sekund v `short_programs_ei.py` proto bere plné čtení z měřených úloh (řízené cesty 129 × 142 / 123 = 149 s) a podíly z měření, kde jsou, jinde ze vzorku; podle ní je 140 úloh místo 107.

**Floor** (`short_programs_ei_floor.py`): jako floor vlny 1 (pořadí podle V, ~50 nejlepších, latinka odstavce 1 nad slovy f58r v abecedě kola, přiřazení znak → písmeno, slova na `q-` pod každým, shozené programy po rodinách a důvodech, `--dropped-names` jménem); rodina = rodina vlny 1 + varianta (`walk by letter · opposite`, `quarter · unit · i+1`), u každého odstavce stav (`as copied` / varianta). Checkpoint jiné registrace odmítne (vlnu 1 taky). Ověřený na čerstvém zkušebním běhu 12 programů ze všech čtyř rodin (`trial/floor_trial_run.txt`): hodnota cesty přečtená floorem sedí se záznamem úlohy. Spuštění po doběhu vlny: `short_programs_ei_floor.py 'checkpoints/short_programs_w2*.json' --dropped-names --gate`.

**Meze.** Test nástroje, o rukopisu neříká nic. Planty bez chyb písaře; tolerance chyb písaře v lamači zapojená není (I261). Jen hodina odstavce; písmeno, slovo, řádek a kvadrant jako hodiny kroku nejsou ve vlně. Program s krokem, jehož nejlepší čtení nechá všechny odstavce `as copied`, je čtením svého programu bez kroku z vlny 1 (ve zkušebním běhu takové jsou). Podíly průchodu u neměřených rodin jsou ze vzorku 10, úlohy těch rodin můžou trvat dvakrát déle nebo kratší. `e±1` je v seznamu, v job souborech ne; `jobs --kind … --variations e+1,e-1` je přidá bez změny kódu, pod stejnou registrací.

**Soubory.** `practical_*` (test před / po, sonda), `reserve_ei*_run.txt`, `wave_cost_run.txt` (vzorek ceny), `trial/` (logy měřených úloh, zkušební běh floor a jeho checkpointy).
