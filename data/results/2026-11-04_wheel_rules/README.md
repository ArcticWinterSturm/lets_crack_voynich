# 2026-11-04 wheel_rules

```toml
jmeno = "wheel_rules"
datum = 2026-11-04
co = "Pravidla stavu kola jako operace VM2 nad knihou krátkého programu (zadání 4. 11., RemoteFox s agentkou f66r): sloupec f66r jako míření zobáčku (a krok H3), otočení po slově / řádku, autoklíč (kus, písmeno, disk 3 / 4), q = předpona není písmeno + míření pod qokar, číslované znaky jako operace; jeden program VM2 čte i píše plant; kontrola a první pohled na f58r a f66r plochým čtením"
otazka = "Přečte krátký program s pravidlem stavu kola víc stránky než týž program s natočením pevným na odstavec, a víc než na zamíchaném textu? Najde hledání zasazené pravidlo?"
mira = "Zisk = plochá hodnota nejlepšího čtení (bity, každé písmeno −log2 17, vynechané slovo −30) pod nejlepšími parametry pravidla minus táž hodnota s pravidly vypnutými; parametry: turn a q úplně, tabulky search_table (iterované lokální hledání, 300 až 1 000 tabulek)."
nula = "Týmž hledáním, týmž kódem: atoms = jednotky rozdané mezi slova odstavce (reading.dealt_words), words = celá slova zamíchaná v odstavci (řetěz stavu přerušený, napsatelnost slova stejná); u sloupce i sloupec rozdaný mezi řádky."
kontrola = "Plant psaný TÝMŽ programem VM2 v módu write (core.forward), tvar f58r (f66r u sloupce), latina mimo modely, chyby písaře 0,04, bez cizích kusů; program q1+below+bench2+item, rodina 12|34 zobáček v r3:30 (65 různých tabulek z 68); musí vyhrát o 50 bitů nad atoms, words a plantem bez pravidla."
skript = "scripts/bruteforcers/short_programs/wheel_rules_probe.py"
commit = "viz git log (větev pravidla)"
verdikt = "kontrola prošla (16 ze 16 plantů, words nula 3 ze 3); rukopis f58r a f66r na dvou programech nic nad nulou (slabé)"
vysledek = "Všech osm druhů pravidel kontrola pozná: zasazené pravidlo zisk 330 až 6 600 bitů, nula atoms −52 až 222, plant bez pravidla −5 460 až 60; turn, q, col:aim a autoklíč podle kusu najde hledání přesně (zisk pravdy), ostatní 0,68 až 0,96 zisku pravdy. Na f58r autoklíč podle písmena přečte z programu, který čte 50 % slov, 66 %, zisk 1 549 bitů, ale zamíchaná celá slova dají 1 480 a 1 478: stav přes slova nevidět. Ostatní pravidla na rukopisu pod nulou nebo v ní."
fakta = ["I278"]
soubory = ["control_rows.jsonl", "control_final.jsonl", "control_words_null.jsonl", "page_rows.jsonl", "page_nulls.jsonl", "page_words_null.jsonl", "sensitive_programs.json"]
data_v_gitu = true
vyplneno = "ručně (agentka pravidel kola, 5. 11. 2026)"
```

**Co se dělalo.** Zadání `voynich-provoz/predavky/zadani_pravidla_kola_2026-11-04.md`: pravidla z rozhovoru RemoteFoxe s agentkou f66r jako volitelné operace VM, jedna implementace, žádná druhá kopie modelu kola. Pravidla jsou registry a instrukce jednoho programu VM2 nad kódovou knihou krátkého programu (`steps.Composer.codebook`); týž program čte stránku zpět (Viterbi) a v módu `write` píše plant (`core.forward`), takže plant a čtení nemohou mít každé jiné pravidlo. `steps.py`, `reading.py`, `short_programs_tworot.py` ani `score_program` se nemění.

**Rodina a registr.** Nastavení z `steps.settings()`, která míří jedním zobáčkem (`geometry_vm.aim`) na 68 míst řady: 4 rodiny po 68 (`12|34` zobáček `v` r4:1, `v` r3:30, `vo` r3:20; `123|4` `v` r4:1). Registr T = místo, kam zobáček míří; otočení o k = T + k mod 68, o čtvrtinu = T + 17 (zobáček na tentýž znak o kvadrant dál). Odstavec si rodinu a start volí volně jako dnes. Vše vypnuto je program přesně `reading.compiled()` nad rodinou: čte bit po bitu stejně (hodnoty i písmena, 3 programy × 4 rodiny, test).

| pravidlo | operace VM | čí |
|---|---|---|
| `col:aim` | u řádku T = místo znaku sloupce + 17 z, čtvrtinu z volí písař (`f` jen 1, 2; `p` jen 3, 4); `sh`, `air` a řádek bez znaku natočení drží | RemoteFox: „chci prostě opisovat kam míří který zobáček“ |
| `col:step` | `o` = zpět na `o` (čtvrtina volná), jiný znak pevný krok, tabulka krok na znak | agentka (H3) |
| `turn` | T + k po slově nebo na novém řádku (k = 17 čtvrtina) | RemoteFox: otáčení po kvadrantech |
| `key:piece` | po každém písmenu T + krok[napsaný kus] | RemoteFox: „otoč kolo po každém znaku co zapíšeš … znak by mi řekl o kolik“ |
| `key:letter` | totéž podle písmena otevřeného textu | agentka (README krátkých programů, 4¹⁷) |
| `key:disc3`, `key:disc4` | krok podle toho, co na prstenci 3 / 4 stojí pod nití písmena v tomto natočení | agentka k jeho „třetí disk není disk abecedy ale operací“ |
| `q` | předpona `q` / `qo` / `qok` slova není písmeno (`q_prefix`); s `q_aim` u takového slova T = jedno z míst řady pod `qokar` (52, 53, 54 = `l d r` čtvrtiny 4) | skok na `qokar` a 2–4 písmena na slovo jeho (I242); míření a délka předpony agentka |
| `ops` | kde zásah programu je číslovaný znak (`v`, 169v, 170, 171, 172; `program0.OP_SIGNS`), znak je operace na T (další / předchozí / protější čtvrtina, ±1 místo), písmeno se bere znovu, nejvýš 2× | RemoteFox: „dostaneš se … na 171 na 4, tak ti to třeba říká otoč kolem … nebo vyber jiný kvadrant“ |

**Kontrola** (`control_rows.jsonl`, `control_final.jsonl`, `control_words_null.jsonl`; výpisy `control_run_*.txt`, `control_final_*.txt` s registrací před měřením). Plant psaný týmž programem v módu `write`, ztráta písmen do 0,3; nalezené = co našlo hledání, pravda = zisk zasazených parametrů.

| druh | los | zasazené → nalezené | zisk | zisk pravdy | nula atoms | plant bez pravidla | slov vypnuto → zapnuto |
|---|---|---|---|---|---|---|---|
| `turn` | 4115 / 4116 | `word:51` → `word:51`, `word:17` → `word:17` | 6 570 / 6 462 | 6 570 / 6 462 | 0 / −30 | −3 870 / −2 940 | 0,38 → 0,96 |
| `q` | 4115 / 4116 | `q@` → `q@` (obojí) | 1 620 / 2 160 | | 0 / 0 | −1 740 / −5 460 | 0,70–0,76 → 0,97 |
| `col:aim` (f66r) | 4115 / 4116 | přesně | 3 810 / 3 528 | 3 810 / 3 528 | −30 / −52 | −2 730 / −2 370 | 0,52–0,55 → 0,97 |
| `ops` | 4115 / 4116 | jiná tabulka, tentýž zisk (rozhoduje jen 172) | 330 / 870 | 330 / 870 | 0 / 0 | 0 / 0 | 0,88–0,93 → 0,96 |
| `key:letter` | 4115 / 4116 | | 6 038 / 5 126 | 6 270 / 6 626 | 134 / 202 | 60 / 30 | 0,37–0,39 → 0,82–0,93 |
| `key:piece` | 4115 / 4116 | | 5 816 / 6 596 | 5 816 / 6 596 | 172 / 120 | 0 / 0 | 0,37–0,45 → 0,96 |
| `key:disc4` | 4115 / 4116 | | 5 610 / 6 052 | 5 820 / 6 052 | 154 / 222 | 0 / 0 | 0,42–0,44 → 0,94–0,96 |
| `col:step` (f66r, 1 000 tabulek) | 4115 / 4116 | | 3 150 / 2 250 | 4 110 / 3 330 | 0 / 30 | −120 / −180 | 0,49–0,57 → 0,83–0,85 |

Nula `words` (celá slova zamíchaná v odstavci) na jednom losu: `turn` 8 bitů (zisk 6 570), `key:letter` 3 686 (zisk 6 038), `key:piece` 2 371 (zisk 4 373, 300 tabulek). U autoklíče si zamíchaná slova nechají půlku zisku: vynechané slovo nese skrytá písmena přes tabulku písmen, tím stav znovu nastaví, a autoklíč pak sedí na každé slovo zvlášť. Plant vede o 1 700 až 2 400 bitů, kontrola prošla; ale nula `words` je pro autoklíč jediná, která měří stav přes slova.

**Předpověď** (ve výpisu před čísly): rukopis nic nad nulou, programy do dvou kroků f58r skoro nečtou.

**Rukopis** (`page_rows.jsonl`, `page_nulls.jsonl`, `page_words_null.jsonl`; jeho čtení f58r a f66r, `box.sources`). Dva programy citlivé na natočení: kontrolní `q1+below+bench2+item` (f58r čte 6,7 % slov) a `q1+below+bench2+sign` (kandidát vlny 1, čte 50 %).

| program | druh | nalezené | zisk | nula atoms | nula words | slov vypnuto → zapnuto |
|---|---|---|---|---|---|---|
| `…+item` | `turn` | `line:23` | −116 | −150, −120 | | 0,067 → 0,056 |
| `…+item` | `q` | `qok@` | −120 | 30, 0 | | 0,067 → 0,062 |
| `…+item` | `ops` | | 90 | 38, 60 | | 0,067 → 0,075 |
| `…+item` | `key:letter` | | 746 | 520, 502 | | 0,067 → 0,134 |
| `…+item` | `key:piece` | | 690 | 480, 502 | | 0,067 → 0,129 |
| `…+item` | `key:disc4` | | 716 | 326, 326 | | 0,067 → 0,131 |
| `…+item` | `col:aim` (f66r) | | −30 | −154, −116; sloupec −30, −30 | | 0,073 → 0,070 |
| `…+item` | `col:step` (f66r, 300 tabulek) | | 4 | 124, 120; sloupec 34, 60 | | 0,073 → 0,073 |
| `…+sign` | `turn` | `line:34` | −506 | −202, −461 | | 0,504 → 0,450 |
| `…+sign` | `q` | `qo@` | −599 | −211, 0 | | 0,504 → 0,488 |
| `…+sign` | `ops` | | 67 | 33, 27 | | 0,504 → 0,515 |
| `…+sign` | `key:letter` | | 1 549 | 1 024, 1 200, 1 065, 1 065 | 1 480, 1 478 | 0,504 → 0,662 |

Autoklíč je nad nulou `atoms` všude, ale `atoms` rozbije i vnitřek slov a zamíchaný text má z čeho získat méně; nula `words` (přidaná po tomhle pohledu, registrace `control_run_words_null.txt`) dá u `key:letter` 1 480 a 1 478 proti 1 549. Přebytek autoklíče nad `atoms` u `key:piece` a `key:disc4` proto nic neznamená, dokud nemá nulu `words`.

**Výsledek:** Pravidla stavu kola jsou ve VM jako vypínatelné registry a kontrola je pozná všechna (16 ze 16 plantů, zisk 330 až 6 600 bitů nad nulou a nad plantem bez pravidla; `turn`, `q`, `col:aim`, `key:piece` najde hledání přesně). Na f58r a f66r na dvou programech nic nad nulou: autoklíč podle písmena +1 549 bitů proti 1 479 ze zamíchaných slov, `q`-skok i otočení po slově nebo řádku čtou hůř než bez nich, sloupec jako míření na f66r −30 (program f66r čte ze 7 %). Slabé, ne ne.

**Meze:** dva programy, jedna stránka (f58r) a f66r jen s programem, který ji skoro nečte; plochý model bez jazyka (rovnák až na finalisty, nespuštěn); nula `words` jen u `key:letter` a jen 2 rozdání; hledání tabulek nedosáhne pravdy vždy (`key:letter` 0,77 a 0,96, `col:step` 0,68 a 0,77); jeden registr T, cesty kvadrantů vstupu (`steps.Walk`) s pravidly zatím nejdou; jen rodiny s jedním otočným dílem (dvě natočení ne); kroky autoklíče jen po čtvrtinách (0, 17, 34, 51), kroky 0–67 plant nezapíše (zajede na mrtvá místa); plant bez cizích kusů (F = 0); `ops` vidí jen zásahy na číslovaný znak (26 buněk z 1 105 v kontrolní rodině), proto malý zisk. Osa C (slabika jako jednotka) patří rovnáku a plantu, ne VM: VM čte 17 tříd řady, ať znamenají cokoli. Solver (CP-SAT, z3) nepostaven, ve venvu není ani jedno. První pohled (`first_look/`) jel s hledáním žíhání po jedné položce, které po sestupu jen přerovnává sousedy (autoklíč 0,65 až 0,75 zisku pravdy); proto `search_table` (iterované lokální hledání). V `control_rows.jsonl` jsou řádky `key:*` toho staršího hledání, platí `control_final.jsonl`.

**Soubory:** `scripts/bruteforcers/short_programs/wheel_rules.py` (pravidla, čtení, zápis, hledání), `wheel_rules_probe.py` (kontrola a rukopis), testy `tests/bruteforcers/test_wheel_rules.py`; `sensitive_programs.json` = 925 z 1 480 programů vlny 1, které mají v některé rodině aspoň 20 různých tabulek (bez `find` 283), tedy programy, na kterých má pravidlo stavu co měnit.
