# 2026-11-04 short_programs_statecuts

```toml
jmeno = "short_programs_statecuts"
datum = 2026-11-04
co = "Řezy řízené stavem jako vlna 3 krátkých programů: položka pod nití se řeže jedním ze dvou pevných řezů A, B a stav říká kterým (`first`: první kus slova A, zbytek slova B; `turns`: A a B se střídají po písmeni); čtení ve VM s fází jako registrem, kulatá cesta, kontrolní čísla f58r po rodinách, praktický test přes všechny rodiny vlny, rezerva pravdy, cena, úlohy."
otazka = "Přečte lamač text zasazený řezem řízeným stavem, když prohledává všech 198 rodin vlny a nezná program, klíč ani nastavení? Kolik stojí vlna a co napíše na f58r?"
mira = "Praktický test: práh practical.py (až na duplikáty >= 0,85, přesně >= 0,70 napsaných písmen), místo prvního čitelného programu na obrazovce podle V. Rezerva: V a součet přes všechny cesty pod pravým klíčem minus pod nalezeným (reserve.py). Kontrolní čísla: slovo napsatelné = některý program pod některým nastavením má kusy, které ho složí se stavem uvnitř slova; podíl ze 373 slov f58r."
nula = "Praktický test žádná (je to kontrola); rezerva: kusy rozdané mezi přečtená slova, týž čtenář; vlna: scoring.py (dealt, words, atoms)."
kontrola = "Kontrolní čísla: first:before:sign 0,968 a first:unit:sign 0,981 slov f58r jako cut_families.py (README pevných řezů). Kulatá cesta (plant dopředu, VM2 pozpátku pod pravým nastavením) přečte každé slovo u 5 tvarů obou druhů (tests/bruteforcers/test_short_programs_statecuts.py)."
skript = "scripts/bruteforcers/short_programs/statecut_practical.py"
commit = "4267f3ec"
verdikt = "platí (kontrola prošla); vlna 3 doběhla, na f58r nic čitelného (slabé, I274, 2026-11-04_short_programs_w3cut/)"
vysledek = "Praktický test: text s řezem řízeným stavem čitelně na 1. místě obrazovky mezi všemi 44 538 programy 198 rodin ve 12 z 12 plantů (first:before:unit, turns:after:wprev2, first:before:sign; příznivý i platný los), pravý program v pokrytí vždy 1. Rezerva pravdy na vlastních plantech 0 (bez sign) a −22,8 bitu se sign (falešný klíč čte 0,961). Bez sign žádná ze 165 rodin nenapíše oil vůbec (se sign 21 z 33); oil spolu s okain jedním nastavením píše 13 rodin, všechny se sign. Vlna: 634 úloh, ~582 jádro-hodin."
fakta = ["I270"]
soubory = ["list_run.txt", "coverage_run.txt", "practical_run.txt", "practical_rows.jsonl", "reserve_run.txt", "cost_run.txt", "job_first_before-sign_0000_run.txt", "job_turns_after-wprev2_0000_run.txt", "floor_probe_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, řezy řízené stavem, 4. 11. 2026)"
```

**Co se dělalo.** RemoteFox 3. 11.: „opiš dva nebo tři znaky pod nití, v podstatě odřízni nití doprava nebo doleva“, „oil a tak je v rukopisu fakt málo“, v textu jsou vedle sebe skoro celá slova i krátké kusy; 4. 11.: „udělal bych to pozpátku, ale všechno“. Pevný řez ([README pevných řezů](../2026-11-03_short_programs_cuts/README.md)) řeže položku pod nití v celém programu jedním pravidlem; řez řízený stavem má pravidla dvě a stav vybírá:

- `first:A:B`: první kus každého slova podle A, zbytek slova podle B (na začátku slova zpět na A);
- `turns:A:B`: A a B se střídají po písmeni, fáze běží přes slova, začátek odstavce volný (po nepřečteném slově se fáze volí znovu, jako u cest po písmeni).

A, B z 12 pravidel: celá položka, znak pod nití, 7 podle niti (`before`, `after`, `beforex`, `afterx`, `unit`, `unitbefore`, `unitafter`) a okna 2 a 3 znaků přes niť (`wnext2`, `wprev2`, `waround3`). Rodin `first` 132, `turns` 66. Text: jeho čtení f58r, `sh` a `ch` znaky kola.

**Čtení ve VM.** Kniha programu má sloty: 0 = kniha pravidla A, 1 = kniha B (vstup v jednom kvadrantu, v buňce jeden kus); fáze je registr čtení vedle nastavení, stejně jako cesta po kvadrantech (`reading.compiled_walk`). `first` je cesta o dvou fázích s posunem `steps.TAIL` (po písmeni fáze 1, na začátku slova 0), `turns` je cesta `p12.letter` nad oběma sloty. Plant, rovnák (token = kus ve fázi, ve které stál) a floor ji berou jako každou cestu. Kulatá cesta pod pravým nastavením přečte všechna slova a všechny jednotky (test). Kde se řezy A a B skoro neliší, stav nerozhoduje: na prstenci 4 (program brány `q1+next2+thread4`) je většina položek znak nebo dva a plant `first:before:unit` přečte i každé pravidlo samo; proto planty jdou přes `q1+find4+thread1` (prstenec 1, dlouhé položky), kde jedno pravidlo samo napíše 27 až 73 % slov plantu.

**Seznam** (`list_run.txt`, `scripts/short_programs_w3cut.json`): 44 538 programů nad 339 základy (vstup + kroky, jen pevný kvadrant), `first` 29 692 (bez `sign` 23 856), `turns` 14 846 (bez `sign` 11 928). Dvojice se stejnou knihou A i B jen jednou (456 318), dvojice, kde mají A a B tutéž knihu, je pevný řez a vypuštěná (83 286). `any` ve vlně není (jeho čísla jsou nafouklá).

**Kontrolní čísla f58r** (`coverage_run.txt`; slova se stavem uvnitř slova, `turns` jako horní mez se startem v každém slově volným; `sign` skládá slovo znak po znaku, proto zvlášť):

| | rodin | nejvíc slov f58r (některý program, některé nastavení) | nejlepší jeden program, jedno nastavení na odstavec | `oil` vůbec | `oil` s `okain` / `qokain` jedním nastavením |
|---|---|---|---|---|---|
| bez `sign` | 165 | `turns:unit:wprev2` 0,971; `turns:unit:wnext2` 0,968; `turns:wnext2:wprev2` 0,949; `first:before:unit` 0,946 | `turns:unit:wnext2` 0,477; `turns:after:unit` 0,418 | žádná | žádná |
| se `sign` | 33 (`first` 22, `turns` 11) | `first:unit:sign` 0,981; `first:before:sign` 0,968 | `first:unit:sign` 0,649; `turns:sign:unit` 0,614 | 21 rodin | `okain`: 13; `qokain`, `qokaiin`: `first:before:sign`, `first:unitbefore:sign`; `qokain`: `turns:sign:wnext2` |

Žádný program nenapíše jedním nastavením na odstavec ani polovinu slov f58r bez `sign`; to je mez prostoru, ne výsledek čtení. `qokain` bez `sign` napíše 33 rodin, všechny s oknem (`wnext2`, `wprev2`, `waround3`) nebo `before` / `after` jako B; `oil` žádná.

**Praktický test** (`practical_run.txt`, `practical_rows.jsonl`; práh `practical.py` v hlavičce beze změny; lamač nezná program, klíč ani nastavení a prohledává všech 44 538 programů: pokrytí slov se stavem na všech, ploché čtení 60 nejlepších, rychlý rovnák 16, plný 2, obrazovka podle V; bez chyb písaře):

| plant (`q1+find4+thread1+…`) | los | čitelně na obrazovce | místo | jedno pravidlo samo napíše slov | pravý klíč čitelný |
|---|---|---|---|---|---|
| `first:before:unit` | příznivý | 2/2 | 1, 1 | 0,48 až 0,63 | 2/2 |
| `first:before:unit` | platný | 2/2 | 1, 1 | 0,52 až 0,70 | 2/2 |
| `turns:after:wprev2` | příznivý | 2/2 | 1, 1 | 0,37 až 0,42 | 2/2 |
| `turns:after:wprev2` | platný | 2/2 | 1, 1 | 0,27 až 0,48 | 2/2 |
| `first:before:sign` | příznivý | 2/2 | 1, 1 | 0,51 až 0,71 | 2/2 |
| `first:before:sign` | platný | 2/2 | 1, 1 | 0,61 až 0,73 | 2/2 |

Pravý program je v pokrytí 1. ze 44 475 ve všech 12 plantech; na 2. místě je jeho dvojče s `bench2` (táž kniha až na mezery, týž text), níž sousední rodina (`unitbefore`, `unitafter`) nebo jiný kvadrant s V o 254 až 1 379 bitů nižším. Příklad (`turns:after:wprev2`, platný, seed 12): pravda i čtení `um dep ece runt oran per end ti n mu lt o eci a`, 0,997 / 0,920. Čas na plant 7 až 12 min na jednom jádře (pokrytí všech 44 538 programů 57 až 89 s), špička paměti 457 MB.

**Rezerva pravdy** (`reserve_run.txt`, příznivý los seed 1; čtenáři: `state` pravý program, `free` obě pravidla jako volná volba buňky bez stavu, `fixed` jedno pravidlo):

| plant | čtenář | pravý klíč zpět, slov | nalezený zpět | rezerva V / součet | zisk nad rozdanými kusy |
|---|---|---|---|---|---|
| `first:before:unit` | `state` | 0,989 / 0,968, 1,00 | 0,989 / 0,968 | 0 / 0 | +4 832,9 |
| | `free` | 0,977 / 0,958, 1,00 | 0,977 / 0,958 | 0 / 0 | +328,5 |
| | `fixed before` | 0,335, 0,55 | 0,163 | +34,0 / +21,8 | +5,1 |
| `turns:after:wprev2` | `state` | 0,999 / 0,999, 1,00 | 0,999 / 0,999 | 0 / 0 | +3 382,3 |
| | `free` | 0,951 / 0,951, 1,00 | 0,941 / 0,941 | +0,3 / −6,0 | +561,7 |
| | `fixed after` | 0,301, 0,42 | 0,060 | −107,2 / −68,8 | −38,4 |
| `first:before:sign` | `state` | 0,996 / 0,975, 1,00 | 0,961 / 0,944 | −22,8 / −22,6 | +4 208,5 |
| | `free` | 0,985 / 0,965, 1,00 | 0,985 / 0,965 | 0 / 0 | +444,3 |
| | `fixed before` | 0,295, 0,53 | 0,149 | −38,7 / −52,0 | +28,6 |
| pevný `unit` | `fixed unit` | 1,000 / 0,947, 1,00 | 1,000 / 0,947 | 0 / 0 | +407,7 |
| | `first:unit:sign` | 0,465, 0,54 | 0,370 | −298,5 / −263,5 | +1 148,4 |
| | `turns:unit:sign` | 0,674, 0,73 | 0,674 | 0 / 0 | +142,1 |

Stav volnost čtení nezvětšuje, zužuje ji: pravý stavový program má rezervu 0 bez `sign` a zisk nad rozdanými kusy desetkrát větší než stejná dvě pravidla bez stavu. Se `sign` vyhrál falešný klíč o 22,8 bitu, čte ale 0,961 textu. Text pevného řezu stavový čtenář se `sign` nepřečte (slova z víceznakových kusů po prvním kusu `sign` nenapíše), takže „volnost roste“ tu neplatí jako „čte všechno“.

**Cena** (`cost_run.txt`; jedno jádro x86; levný stupeň na 8 programech každé rodiny, plné čtení na 4 rodinách každé skupiny: 69 až 84 s na program; `scripts/short_programs_w3cut_seconds.json`):

| skupina | rodin | programů | projde filtrem (průměr rodin) | jádro-hodin |
|---|---|---|---|---|
| `first` bez `sign` | 110 | 23 856 | 0,43 | 294 |
| `first` se `sign` | 22 | 5 836 | 0,69 | 94 |
| `turns` bez `sign` | 55 | 11 928 | 0,58 | 151 |
| `turns` se `sign` | 11 | 2 918 | 0,75 | 44 |
| celkem | 198 | 44 538 | | 582 |

Rodina stojí 0 až 7,7 jádro-hodin (rodiny s `beforex` / `afterx` mají ~60 programů a skoro všechny shodí filtr).

**Úlohy.** Vstupní bod `short_programs_statecut.py` s vlastní registrací (vlny 1 a 2 beze změny), prefix fronty `short_programs_statecut:` (potřebuje deploy), job soubory `data/short_programs_w3cutfirst_jobs.txt` (428 řádků) a `data/short_programs_w3cutturns_jobs.txt` (206), jméno `short_programs_w3cut<first|turns>_<A>-<B>_NNNN`, úloha bere prokládaně každý N-tý program rodiny (`--part k --parts N`), cíl hodina jádra. Změřené dvě úlohy, jedno vlákno, x86, souběžně s dalším během: `first:before:sign` díl 0/5 65 programů 4 579 s (1,27 h; odhad 1,06 h), 135 MB; `turns:after:wprev2` díl 0/6 55 programů 3 374 s (0,94 h; odhad 1,05 h), 129 MB. Floor `short_programs_statecut_floor.py 'checkpoints/short_programs_w3cut*.json' --dropped-names --families` přečetl obě úlohy (`floor_probe_run.txt`: 94 narovnaných, 8 pod 50 písmen, 18 shozených, hodnota čtení sedí se záznamem, u každého kusu řez A / B); verdikt bez `--gate` neříká.

**Vlna 3 doběhla** (4. 11. ~20:00, 634 úloh): na f58r nic čitelného, slabé; 21 kandidátů podle čísel i nejlepší ze 165 rodin čtou latinsky nesmysl. Výsledek v podsložce [`2026-11-04_short_programs_w3cut/`](2026-11-04_short_programs_w3cut/README.md), FAKTA I274.

**Meze.** Bez chyb písaře. Planty jen nad jedním základem (`q1+find4+thread1`, prstenec 1) a třemi dvojicemi pravidel; na krátkých položkách prstence 4 stav nic nerozlišuje. Kaskáda testu čte plně jen 2 programy; skutečná vlna čte plně každý, který projde filtrem. Pokrytí `turns` je horní mez. Cena má 16 plných čtení přes 198 rodin. Stav jen ve slově a po písmeni; nezkoušené: první kus řádku, střídání po slově a po řádku, řez podle posledního kusu, pravidlo podle kvadrantu cesty, `any`, kombinace s cestou po kvadrantech nebo krokem e/i.

**Soubory.** `list_run.txt`, `coverage_run.txt`, `practical_run.txt` + `practical_rows.jsonl`, `reserve_run.txt`, `cost_run.txt`, `job_first_before-sign_0000_run.txt`, `job_turns_after-wprev2_0000_run.txt`, `floor_probe_run.txt`; skripty `scripts/bruteforcers/short_programs/state_cuts.py`, `short_programs_statecut.py`, `short_programs_statecut_floor.py`, `statecut_practical.py`.
