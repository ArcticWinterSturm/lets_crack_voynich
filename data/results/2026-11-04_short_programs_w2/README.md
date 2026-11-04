# 2026-11-04 short_programs_w2

```toml
jmeno = "short_programs_w2"
datum = 2026-11-04
co = "Vlna 2 lamače krátkých programů na f58r: programy vlny 1 s krokem e/i po odstavci (`opposite`, `i+1`, `i-1`; 140 úloh, 13 756 programů nad pevným kvadrantem, pevnými řezy podle niti, cestami +1 / −1 / +2 a řízenými); floor s latinkou nejlepších, kandidátů a nejlepšího programu každé rodiny nad slovy f58r. Oprava floor: čte záznam pod nastaveními, která zvolila úloha."
otazka = "Je mezi krátkými programy s krokem e/i po odstavci takový, jehož čtení f58r je čitelný text?"
mira = "Floor (short_programs_ei_floor.py): pořadí podle V (bity nejlepší cesty stránky), gain_order a gain_words se z přes medián / MAD rodiny (rodina vlny 1 · varianta); kandidát = oba zisky > 0, zisk na písmeno nad kusy i atomy, >= 200 písmen, z >= 3 v obou. Čitelnost latinky odstavce 1 okem."
nula = "scoring.py: tytéž kusy mimo pořadí (dealt), slova vcelku (words), atomy; stejný program, stejný kód."
kontrola = "Praktický test vlny 2 (I267): zasazený program s krokem čitelně na 1. místě 10 z 10, bez zapojení kroku 3 z 10; bez chyb písaře, síla jen v příznivém losu (I260, I261). Floor s --gate."
skript = "scripts/bruteforcers/short_programs/short_programs_ei.py"
commit = "63d590e4"
verdikt = "slabé"
vysledek = "Na f58r nic čitelného: z 13 756 programů floor narovnal 4 268, 205 pod 50 písmen, 9 283 shodil filtr; čtyři kandidáti podle čísel (`q2+below+opposite+unit~opposite@para` `lad amaderu ameu te`, `q1+find3+opposite+thread1+unit~i-1@para`, `q4+thread4+unit~i+1@para`, `prev.line+opposite+find4+thread1+sign~opposite@para`), prvních pět podle V (`uisi consi des`, `lena ecera uer`, `teta musta net`) ani nejlepší z 32 rodin nejsou latina. Krok skoro nikdo nepoužil: variovaný odstavec má 260 z 4 455 čtení, z nejlepších 32 rodin 1. „Nic“ je slabé, ne ne: jedna stránka, 1 až 3 kroky, krok jen po odstavci, bez chyb písaře."
fakta = ["I269"]
soubory = ["floor_w2_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 4. 11. 2026)"
```

**Co běželo.** Vlna 2 podle `../2026-11-03_ei_wave2/README.md`, oddíl „Vlna 2“: programy vlny 1 s krokem e/i po odstavci (kniha = nastavení dvakrát, opsaná a variovaná, stav odstavce se volí na jeho začátku jako nastavení; `ei_step.ParaProgram`, jméno `<program>~<varianta>@para`), f58r v jeho čtení, P-A, mezera `letter`, filtr nesmyslů; kód úloh `ab525d81`, registrace `795b9410…`, všech 140 checkpointů ji má. Floor z `data/`: `short_programs_ei_floor.py 'checkpoints/short_programs_w2*.json' --dropped-names --gate --families` (`floor_w2_run.txt`: shozené jménem, rodiny, tabulky, 92 čtení = 50 nejlepších podle V, 10 podle gain_words, 4 kandidáti, nejlepší z každé rodiny), kód floor `63d590e4`.

**Oprava floor před tímto během (4. 11.).** Floor při čtení záznamu volil nastavení odstavců znovu (`straighten.read_under` vybral pro každý odstavec tabulku podle cíle hledání s konečným klíčem), kdežto úloha je zvolila během hledání s dřívějším klíčem (a u cest nad znovu přečtenými proudy). Kde cíl s konečným klíčem chce jinou tabulku, vyjde jiné V a floor se zastavil: `gallowsplace.driven+below+sign~opposite@para` −8 394,86 pod [302, 130, 130] proti −8 265,64 úlohy pod [130, 130, 130]. Počítala správně úloha: tentýž program přepočtený na x86 dá −8 265,64, tatáž nastavení a týž klíč (úloha běžela na x86); vlna 1 na aarch64 se zopakovala stejně (`../2026-11-03_short_programs_w1/README.md`). Pod nastaveními ze záznamu vyjde V úlohy v 389 z 389 prověřených záznamů vlny 1. Floor teď čte pod nastaveními záznamu (`read_under(…, settings)`, odstavec s −1 odmítne; žádný záznam obou vln −1 nemá), test `test_the_floor_reads_under_the_settings_the_job_chose_not_under_new_ones` a integration `test_a_record_of_f58r_is_read_back_to_its_value` (`para+opposite+find1+thread4+item`: úloha −13 114,89 pod [83, 111, 163], nový výběr [83, 111, 165] −13 099,86). Pořadí, z, kandidáti a záznamy v checkpointech se nemění, přepočet není potřeba; mění se jen to, že floor přečte každý program a nezastaví se.

**Po rodinách úloh** (přečteno = narovnané programy ve floor; pod 50 písmen = narovnané, ale s méně než 50 písmeny; shozeno = filtr nesmyslů):

| rodina úloh | varianta | úloh | programů | přečteno | pod 50 písmen | shozeno filtrem |
|---|---|---|---|---|---|---|
| `w2fix` (pevný kvadrant) | `opposite` / `i+1` / `i-1` | 2 / 2 / 1 | 422 / 642 / 445 | 178 / 84 / 29 | 0 / 0 / 0 | 244 / 558 / 416 |
| `w2cut` (pevné řezy podle niti) | `opposite` / `i+1` / `i-1` | 13 / 25 / 17 | 697 / 1 522 / 984 | 566 / 959 / 638 | 7 / 22 / 19 | 124 / 541 / 327 |
| `w2step` (cesty +1 / −1 / +2) | `opposite` / `i+1` / `i-1` | 33 / 8 / 13 | 2 394 / 1 926 / 1 494 | 768 / 216 / 91 | 88 / 21 / 23 | 1 538 / 1 689 / 1 380 |
| `w2drive` (řízené cesty) | `opposite` / `i+1` / `i-1` | 17 / 5 / 4 | 1 330 / 1 070 / 830 | 510 / 148 / 81 | 12 / 7 / 6 | 808 / 915 / 743 |
| celkem | | 140 | 13 756 | 4 268 | 205 | 9 283 |

**Kandidáti podle čísel** (z = gain_order / gain_words přes rodinu; latinka odstavce 1 nad slovy f58r v abecedě kola, kusy dělí `.`):

| program | rodina (programů) | z | písmen | slov přečteno | pořadí v rodině podle V | latinka odstavce 1 |
|---|---|---|---|---|---|---|
| `q2+below+opposite+unit~opposite@para` | `quarter · unit · opposite` (145) | 5,27 / 5,40 | 648 | 0,52 | 2. | `lad amaderu ameu te` nad `k.o.r … o.t.o.r.al.ch.y … o.t.al.y d.al`; odstavce 1 a 3 variované |
| `q1+find3+opposite+thread1+unit~i-1@para` | `quarter · unit · i-1` (168) | 3,51 / 3,61 | 482 | 0,42 | 11. | `atamode atue ru rcaru` |
| `q4+thread4+unit~i+1@para` | `quarter · unit · i+1` (293) | 3,27 / 3,33 | 410 | 0,36 | 33. | `prie ti tsati`, `ulue ri eri ero` |
| `prev.line+opposite+find4+thread1+sign~opposite@para` | `walk by line · opposite` (241) | 3,83 / 4,02 | 407 | 0,31 | 12. | `ratgu lagru ragrat latu set` |

Ani jeden není latina. Floor formálně říká „nerozhodnuto, kandidát musí přečíst druhou stránku“; první stránku čtou nesmyslem.

**Nejlepší podle V** jsou řízené cesty s výstupem znak pod nití, všechny tři odstavce opsané (krok nepoužitý): 1. `place.driven+below+opposite+bench2+sign~opposite@para` (−8 018,35) `uisi consi des cuidon`, 2. `gallows.driven+find4+above+opposite+sign~opposite@para` (−8 095,04) `lena ecera uer ulouer`, 3. `place.driven+below+opposite+sign~opposite@para` (−8 156,38) `teta musta net ntenit`. Týž program jako 1. bez kroku má ve vlně 1 V −7 996,9 (`biti odati cet`): s dvojnásobnou knihou ho rovnák našel o 21 bitů hůř.

**Nejlepší z každé rodiny** (32 rodin = rodina vlny 1 · varianta; „var.“ = kolik odstavců čte variovaných; latinka = prvních pět přečtených slov odstavce 1):

| rodina | programů | nejlepší podle V | V | var. | latinka |
|---|---|---|---|---|---|
| `driven · i+1` | 148 | `gallowsplace.driven+thread4+bench2+item~i+1@para` | −10 306,2 | 0 | `cti i ti bu ode` |
| `driven · i-1` | 81 | `gallowsplace.driven+thread4+bench2+item~i-1@para` | −10 287,0 | 0 | `cau n au dn ore` |
| `driven · opposite` | 510 | `place.driven+below+opposite+bench2+sign~opposite@para` | −8 018,4 | 0 | `pat uisi consi des cuidon` |
| `quarter · after · i+1` | 203 | `q2+below+after~i+1@para` | −11 282,3 | 0 | `setu m er seti scu` |
| `quarter · after · i-1` | 139 | `q2+find4+find1+thread3+after~i-1@para` | −11 300,5 | 0 | `tis um i si tis` |
| `quarter · after · opposite` | 112 | `q2+below+bench2+after~opposite@para` | −11 297,1 | 0 | `seta r en seti sca` |
| `quarter · afterx · i+1` | 10 | `q2+find4+thread1+bench2+afterx~i+1@para` | −11 819,7 | 0 | `de s u s se` |
| `quarter · afterx · i-1` | 8 | `q2+find4+thread1+bench2+afterx~i-1@para` | −11 812,6 | 0 | `pe t i t te` |
| `quarter · before · i+1` | 149 | `q2+opposite+thread4+bench2+before~i+1@para` | −10 623,5 | 3 | `erina tin es rin arin` |
| `quarter · before · i-1` | 87 | `q1+opposite+thread4+bench2+before~i-1@para` | −10 740,8 | 0 | `erumo cum et ho rum` |
| `quarter · before · opposite` | 108 | `q1+thread4+bench2+before~opposite@para` | −10 710,3 | 0 | `etuma cum en tum atum` |
| `quarter · i+1` | 84 | `q1+opposite+prev2+find4+item~i+1@para` | −11 418,7 | 0 | `d icia ant s enied` |
| `quarter · i-1` | 29 | `q1+opposite+thread4+bench2+item~i-1@para` | −11 666,8 | 0 | `en da ari c ert` |
| `quarter · opposite` | 178 | `q2+below+bench2+sign~opposite@para` | −8 331,8 | 0 | `len ecenorta dera ecora mor` |
| `quarter · unit · i+1` | 293 | `q2+below+unit~i+1@para` | −8 930,8 | 0 | `nab atabore atde md mlamd` |
| `quarter · unit · i-1` | 168 | `q2+below+unit~i-1@para` | −8 894,2 | 0 | `rex enexitu endu si slesd` |
| `quarter · unit · opposite` | 145 | `q2+below+unit~opposite@para` | −8 789,6 | 0 | `men esenita esia rp rderp` |
| `quarter · unitafter · i+1` | 228 | `q1+find4+find3+find4+unitafter~i+1@para` | −10 751,1 | 0 | `enta rt nt ant ani` |
| `quarter · unitafter · i-1` | 159 | `q3+find4+opposite+thread1+unitafter~i-1@para` | −10 824,0 | 0 | `sum at q atth r` |
| `quarter · unitafter · opposite` | 124 | `q3+find4+opposite+thread1+unitafter~opposite@para` | −10 824,3 | 0 | `sum at q atth r` |
| `quarter · unitbefore · i+1` | 76 | `q1+opposite+thread4+bench2+unitbefore~i+1@para` | −10 861,8 | 0 | `aperi ter per iber ibu` |
| `quarter · unitbefore · i-1` | 77 | `q1+thread4+bench2+unitbefore~i-1@para` | −10 868,2 | 0 | `ametu set met umet umc` |
| `quarter · unitbefore · opposite` | 77 | `q1+opposite+thread4+bench2+unitbefore~opposite@para` | −10 869,8 | 0 | `eruma cum rum arum ari` |
| `walk by letter · i+1` | 86 | `next.letter+opposite+opposite2+find4+item~i+1@para` | −10 409,1 | 0 | `net m et uuni ist` |
| `walk by letter · i-1` | 45 | `prev.letter+thread4+bench2+item~i-1@para` | −10 550,9 | 0 | `b em po s o` |
| `walk by letter · opposite` | 301 | `prev.letter+find4+opposite+thread1+sign~opposite@para` | −8 512,9 | 0 | `len erenistq uora uic a` |
| `walk by line · i+1` | 69 | `opp.line+opposite+opposite2+find4+item~i+1@para` | −11 482,6 | 0 | `d icia ant s enied` |
| `walk by line · i-1` | 27 | `opp.line+thread4+bench2+item~i-1@para` | −12 019,5 | 0 | `ms m u ent ent` |
| `walk by line · opposite` | 241 | `opp.line+below+sign~opposite@para` | −9 767,4 | 0 | `aenu edinu min umauer at` |
| `walk by word · i+1` | 61 | `opp.word+opposite+prev2+find4+item~i+1@para` | −11 496,3 | 0 | `m edet tri s oreom` |
| `walk by word · i-1` | 19 | `opp.word+thread4+bench2+item~i-1@para` | −12 022,2 | 0 | `per er ust e est` |
| `walk by word · opposite` | 226 | `opp.word+below+sign~opposite@para` | −9 698,6 | 0 | `lor oetu omeni dat doedat` |

Žádná rodina nečte latinsky.

**Krok e/i.** Čtení s aspoň jedním variovaným odstavcem má 260 z 4 455 programů s V (5,8 %), z 92 přečtených floor 5, z 32 nejlepších rodin 1. Proti témuž programu bez kroku z vlny 1 (4 392 dvojic): V vyšší 3 429, stejné 86, nižší 877, medián +57 bitů. Zvednutí V je hlavně volnost navíc (registrace to předpověděla); nižší V u 877 programů, jejichž kniha opis obsahuje, je ztráta rovnáku ve dvojnásobném prostoru nastavení, ne vlastnost rukopisu.

**Slova na `q-`.** Na f58r jich je 28. Z 92 přečtených floor čte aspoň jedno 1 (3 slova, všechna týmž místem řady); přes celou vlnu (pole `qo` v checkpointech) 91 z 4 268 narovnaných, 14 a víc 4, nejvíc 16 (`q4+find3+thread1+bench2+sign~opposite@para`), všechna týmž místem řady 74 z 91.

**Meze.** Jedna stránka (f58r, jeho čtení; rukopis čtený ještě s `sh` jako lavicí `s|r|d|y`, hlavička výpisu, přepnutí T139). Programy vlny 1 (1 až 3 kroky) s krokem e/i jen po odstavci (bez hodin písmeno, slovo, řádek, kvadrant), varianty `opposite`, `i+1`, `i-1` (bez `e±1`), pevné řezy jen podle niti, nastavení po odstavci. Kontrola má sílu jen v příznivém losu a bez chyb písaře (I260, I261, I267). Proto „nic“ = slabé, ne ne.

**Soubory.** `floor_w2_run.txt` (floor s `--dropped-names --gate --families`: shozené programy jménem, rodiny, tabulky podle V, gain_order a gain_words, 92 čtení s nastavením a stavem odstavců, latinkou odstavce 1 a slovy na `q-`).
