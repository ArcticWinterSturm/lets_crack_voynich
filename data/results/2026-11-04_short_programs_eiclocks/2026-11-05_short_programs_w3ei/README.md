# 2026-11-05 short_programs_w3ei

```toml
jmeno = "short_programs_w3ei"
datum = 2026-11-05
co = "Vlna hodin e/i lamače krátkých programů na f58r, podmnožina slovo a řádek s periodou 2 (krok e/i jako registr VM2, hodina slova nebo řádku, vzor 01; varianty `opposite`, `i+1`, `i-1`, `e+1`, `e-1`; pevný kvadrant, pevné řezy, cesty +1 / −1 / +2; 347 úloh, 41 758 programů ve 110 rodinách); floor s latinkou nejlepších, kandidátů a nejlepšího programu každé rodiny nad slovy f58r, s tolerantním druhým stupněm."
otazka = "Je mezi krátkými programy s krokem e/i podle hodiny slova nebo řádku takový, jehož čtení f58r je čitelný text?"
mira = "Floor (short_programs_eiclock_floor.py): pořadí podle V (bity nejlepší cesty stránky), gain_order a gain_words se z přes medián / MAD rodiny (rodina vlny 1 · varianta@hodina); kandidát = oba zisky > 0, zisk na písmeno nad kusy i atomy, >= 200 písmen, z >= 3 v obou. Čitelnost latinky odstavce 1 okem, přesně i s tolerancí chyb písaře (I272)."
nula = "scoring.py: tytéž kusy mimo pořadí (dealt), slova vcelku (words), atomy; stejný program, stejný kód."
kontrola = "Praktický test hodin (I271): zasazený program s hodinou čitelně na 1. místě 11 z 12 plantů, bez kroku 5 z 6 jako dřív; bez chyb písaře. Floor s --gate."
skript = "scripts/bruteforcers/short_programs/short_programs_eiclock.py"
commit = "277b4893"
verdikt = "slabé"
vysledek = "Na f58r nic čitelného: ze 41 758 programů floor narovnal 13 847, 791 pod 50 písmen, 27 120 shodil filtr; 19 kandidátů podle čísel (13 pevný kvadrant, 3 pevné řezy, 3 cesty; např. `q1+below+bench2+sign~e-1@line:01` `mes eresinta dena erina tin`), 1. podle V `opp.letter+below+sign~e-1@line:01` −8 478,5 `bem etemusco lesi atero ler` ani nejlepší ze 100 rodin nejsou latina; nejlepší V je pod vlnami 1 až 3, tolerance přidá slova, ne smysl, slova na `q-` nečte žádný vypsaný program. „Nic“ je slabé, ne ne: jedna stránka, jen hodina slova a řádku s periodou 2, kontrola bez chyb písaře; zbytek vlny (~6 966 z ~7 315 jádro-hodin odhadu) neběžel."
fakta = ["I279"]
soubory = ["floor_w3ei_summary.txt", "families_best.tsv"]
data_v_gitu = false
vyplneno = "ručně (agentka zapis_ei, zápis vlny hodin e/i, 5. 11. 2026)"
```

**Co běželo.** Podmnožina vlny 3 hodin e/i podle `../README.md` (příprava, praktický test, cena, úlohy): krok e/i je registr čtení VM2 vedle nastavení, posouvá se hodinou slova nebo řádku s periodou 2 (vzor 01: opsané, variované; volný začátek odstavce), varianty `opposite`, `i±1`, `e±1`; jen druhy pevný kvadrant, pevné řezy a cesty +1 / −1 / +2 (řízené cesty mají jen hodinu kvadrantu, tady nejsou). Úlohy vybrané z job souborů přípravy grepem `_(word|line)2_` (347: `w3eifix` 20, `w3eicut` 139, `w3eistep` 188) doběhly 4. 11. ~19:40 až 5. 11. ~7:00, kód úloh `3bbc4a8c`, registrace `a0e6853b…`, všech 347 checkpointů ji má a je dokončených. Floor z `data/`: `short_programs_eiclock_floor.py 'checkpoints/short_programs_w3ei*.json' --dropped-names --gate --families --tolerant` (kód floor `277b4893`).

**Po druhu** (narovnáno = floor přečetl, >= 50 písmen; pod 50 písmen = přečteno, ale kratší; shozeno = filtr nesmyslů; rodiny = s aspoň jedním narovnaným programem; programů a pod 50 písmen po druhu z checkpointů, zbytek z výpisu):

| druh | rodin (s narovnaným) | úloh | programů | narovnáno | pod 50 písmen | shozeno filtrem | kandidátů | nejlepší podle V |
|---|---|---|---|---|---|---|---|---|
| pevný kvadrant | 10 (10) | 20 | 6 352 | 1 404 | 49 | 4 899 (degenerované 116, čte málo 4 783) | 13 | `q2+below+bench2+sign~e-1@line:01` −8 606,0 `pen ecenorta dera ecora mor` |
| pevné řezy | 70 (60) | 139 | 12 366 | 7 330 | 275 | 4 761 (1 051 / 3 710) | 3 | `q2+below+unit~i-1@word:01` −8 950,5 `mul usuleti uspi re rdure ul` |
| cesty +1 / −1 / +2 | 30 (30) | 188 | 23 040 | 5 113 | 467 | 17 460 (592 / 16 868) | 3 | `opp.letter+below+sign~e-1@line:01` −8 478,5 `bem etemusco lesi atero ler lleius` |
| celkem | 110 (100) | 347 | 41 758 | 13 847 | 791 | 27 120 | 19 | |

Nejlepší V vlny (−8 478,5) je pod vlnou 1 (−7 996,9, I268), vlnou 2 (−8 018,35, I269) i vlnou 3 řezů (−8 282,1, I274): krok e/i po slově nebo řádku čtení f58r nezlepšil. Nejlepší podle varianty: `e-1` −8 478,5, `e+1` −8 506,0, `i-1` −8 950,5, `opposite` −8 971,2, `i+1` −9 137,2; podle hodiny řádek −8 478,5, slovo −8 506,0. Součet časů v záznamech ~521 jádro-hodin (pevný kvadrant 47, řezy 220, cesty 254; odhad přípravy 349 = 21 / 139 / 189).

**Kolik programů krok použilo**, floor nevypisuje. Náhradou z checkpointů: z 7 118 dvojic, které se liší jen hodinou (`@word` proti `@line`, týž základ a varianta, obě narovnané), má jiné V 6 779 a stejné 339; u stejných krok nejspíš nic nezměnil (vypsané `#9` / `#10` `mes eresinth dura dic a us tib`, kandidáti `#64` / `#72`). Na rozdíl od vlny 2 (variovaný odstavec v 260 z 4 455 čtení) se tu krok do čtení u většiny programů promítne.

**Kandidáti podle čísel** (19; floor formálně „nerozhodnuto, kandidát musí přečíst druhou stránku“; registrace předpověděla, že žádný nebude; latinka = první přečtená slova odstavce 1, slov přečteno přesně → s tolerancí):

| program | rodina | slov | latinka |
|---|---|---|---|
| `q2+below+bench2+sign~e+1@line:01` | `quarter · e+1@line2` | 0,601 → 0,794 | `lem etemorca dera etura tur tdetur em` |
| `q1+opposite+thread4+unitbefore~e-1@line:01` | `quarter · unitbefore · e-1@line2` | 0,249 → 0,525 | `erumo cum rum orum ora erumo n` |
| `q4+opposite+next2+find4+unitafter~e-1@line:01` | `quarter · unitafter · e-1@line2` | 0,220 → 0,582 | `lam arie ti n am ulue ri` |
| `q4+opposite+prev2+find4+unitafter~e-1@word:01` | `quarter · unitafter · e-1@word2` | 0,220 → 0,585 | `nem estu at q em iniu st` |
| `q1+below+bench2+sign~e-1@line:01` | `quarter · e-1@line2` | 0,499 → 0,662 | `mes eresinta dena erina tin tdetin es` |
| `q2+find4+opposite+thread1+sign~e-1@line:01` | `quarter · e-1@line2` | 0,445 → 0,740 | `cen pera mor mpemor en ton ertecor` |
| `q2+opposite+thread4+sign~e-1@line:01` | `quarter · e-1@line2` | 0,386 → 0,633 | `mon datu alitu ret rdoret an lit` |
| `q4+below+bench2+sign~e-1@line:01` | `quarter · e-1@line2` | 0,493 → 0,662 | `mes eresinca dena erina tin tdetin es` |
| `q1+find4+above+opposite+sign~e-1@line:01` | `quarter · e-1@line2` | 0,520 → 0,721 | `ecenorta lera ecora mor mlemor en ton` |
| `q4+find4+opposite+thread1+sign~e+1@line:01` | `quarter · e+1@line2` | 0,391 → 0,724 | `tusla culta tultus cusa res rcures um` |
| `q2+find4+opposite+thread1+sign~e+1@line:01` | `quarter · e+1@line2` | 0,456 → 0,756 | `cen pera mor mpemor en ica ton` |
| `q4+thread4+sign~e+1@line:01` | `quarter · e+1@line2` | 0,410 → 0,740 | `mur cuti useti det scuset ur ami` |
| `q1+below+bench2+sign~e-1@word:01` | `quarter · e-1@word2` | 0,499 → 0,662 | totéž čtení jako `~e-1@line:01` |
| `q4+opposite+thread4+sign~e-1@word:01` | `quarter · e-1@word2` | 0,410 → 0,756 | `bur cati umeti set scuset ur boli` |
| `q4+opposite+thread4+sign~e+1@word:01` | `quarter · e+1@word2` | 0,415 → 0,740 | `ras cone adine tin tcatin as pore` |
| `q4+find4+thread1+bench2+sign~e+1@word:01` | `quarter · e+1@word2` | 0,424 → 0,735 | `cen mor en ica ertion ton ertecor` |
| `prev.word+find4+above+sign~e+1@line:01` | `walk by word · e+1@line2` | 0,289 → 0,593 | `per tuetin et cia sin d assu` |
| `opp.word+find4+find3+thread1+sign~e+1@line:01` | `walk by word · e+1@line2` | 0,279 → 0,550 | `ten lia cer oncolin p tenca ten` |
| `opp.line+find4+above+opposite+sign~opposite@line:01` | `walk by line · opposite@line2` | 0,373 → 0,563 | `atasumce dame atume rum tr cate atce` |

Ani jeden není latina. Variantou `e-1` 10, `e+1` 8, `opposite` 1, `i±1` žádný; hodinou řádku 14, slova 5. Kandidáti čtou z velké části totéž co jejich základ bez kroku: `q1+below+bench2+sign` (kandidát vlny 1 `dena erina tin`) je tu třikrát (`q1` / `q4`, `@line` / `@word`), `ecenorta … ecora mor` čte i vlna 3 řezů.

**Nejlepší podle V** (prvních pět; 44 z prvních 50 jsou cesty po písmeni, 6 pevný kvadrant `q2+below`, všech 50 se `sign`): 1. `opp.letter+below+sign~e-1@line:01` −8 478,5 `bem etemusco lesi atero ler lleius`, 2. `prev.letter+find4+opposite+thread1+sign~e+1@word:01` −8 506,0 `mes eresindo tura tic a us dig`, 3. `opp.letter+find4+opposite+thread1+sign~e-1@line:01` −8 509,4 `les teoten decu dic u es tig`, 4. `next.letter+find4+opposite+thread1+sign~e-1@line:01` −8 512,9 `les tonga mepta mena mic a es`, 5. `next.letter+find4+opposite+thread1+sign~e+1@word:01` −8 517,9 `lus compa tuxca tuma tem a us`. Dál v tabulce: `mes eresinth dura dic a us tib` (#9, #10), `lon amonitpe catu emore cor ccauit` (#11).

**Nejlepší z každé rodiny** (`families_best.tsv`: 100 rodin s narovnaným programem, nejlepší podle V, slov přečteno přesně a s tolerancí, prvních šest přečtených slov odstavce 1). Žádná rodina nečte latinsky.

**Tolerantní čtení** (druhý stupeň I272: klíč a nastavení z přesného čtení, nejvýš jedna úprava na slovo, jen u nepřečtených slov; 171 vypsaných programů): přečtená slova medián 0,381 → 0,625 (0,080 až 0,601 → 0,279 až 0,796), latinská míra C se zhorší u 167 ze 171. Zachráněno 16 760 slov, z toho vložená jednotka 11 225, záměna 4 529, vypuštěná 71; nejčastější úpravy v odstavci 1 `+ch` (257), `+m` (196), `+sh` (193), `+f` (172), `+t` (121), `+[k]` (79), `+q` (58). Zachráněná slova jsou nesmysl: 1. podle V 0,493 → 0,657 slov, přibude `LESCO CACAR LERERIU` k `bem etemusco lesi`. Tolerance přidá slova, ne smysl, jako u vln 1 až 3.

**Slova na `q-`.** Na f58r jich je 28. Ze 171 vypsaných nečte žádný ani jedno. Přes celou vlnu (pole `qo` v checkpointech, 14 545 programů za filtrem): aspoň jedno 323, všechna týmž písmenem 270, 14 a víc 15, nejvíc 17 (`q1+find4+opposite+thread1+sign~e-1@line:01`). Krok e/i `qo-` neřeší.

**Meze.** Jedna stránka (f58r, jeho čtení; rukopis ve výpisu ještě s `sh` jako lavicí `s|r|d|y`, hlavička výpisu, přepnutí T139). Jen hodina slova a řádku s periodou 2 a jen pevný kvadrant, pevné řezy a cesty +1 / −1 / +2; hodina písmene, periody 3 a 4, hodina kvadrantu, registr vedle cesty a řízené cesty neběžely (~6 966 z ~7 315 jádro-hodin odhadu celé vlny). Nejlepší program vlny 1 (`place.driven…`, řízená cesta) v téhle podmnožině nemá protějšek, srovnání V s vlnou 1 je proto horní mez rozdílu. Kontrola I271 bez chyb písaře; tolerance je až druhý stupeň nad klíčem z přesného čtení. Kolik programů krok použilo, floor nevypisuje (výše jen náhrada přes dvojice hodin). Proto „nic“ = slabé, ne ne.

**Soubory.** `floor_w3ei_summary.txt` (výtah výpisu floor: registrace, shozené po rodinách a důvodu, rodiny, tabulky podle V, gain_order a gain_words, čtení #1 až #7 a 19 kandidátů s nastavením, latinkou, slovy na `q-` a tolerantním čtením, verdikt), `families_best.tsv` (nejlepší z každé rodiny). Celý výpis `floor_w3ei_run.txt` (2,5 MB, 16 346 řádků: navíc shozené programy jménem, čtení #8 až #60 a nejlepší z rodin #79 až #171) je jen v synchronizované složce, ne v gitu (`.gitignore`).
