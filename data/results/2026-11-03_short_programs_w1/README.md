# 2026-11-03 short_programs_w1

```toml
jmeno = "short_programs_w1"
datum = 2026-11-03
co = "Vlna 1 lamače krátkých programů na f58r (203 úloh, 11 498 programů o 1 až 3 krocích: celé položky a znak pod nití v jednom kvadrantu a `any`, jeden kvadrant na odstavec, cesty +1 / −1 / +2 po písmeni, slově, řádku, řízené cesty, pevné řezy podle niti a okna); floor s latinkou nejlepších nad slovy f58r a slova na `q-`."
otazka = "Je mezi krátkými programy vlny 1 takový, jehož čtení f58r je čitelný text?"
mira = "Floor (short_programs_floor.py): pořadí podle V (bity nejlepší cesty stránky), gain_order a gain_words se z přes medián / MAD rodiny; kandidát = oba zisky > 0, zisk na písmeno nad kusy i atomy, >= 50 písmen, z >= 3 v obou. Čitelnost latinky odstavce 1 okem."
nula = "scoring.py: tytéž kusy mimo pořadí (dealt), slova vcelku (words), atomy; stejný program, stejný kód."
kontrola = "Praktický test lamače (I260, pevné řezy I263): zasazený program je na obrazovce první v 15 z 15 stavových plantů, čitelně jen kde to text dovolí (pevný kvadrant příznivý 5/5, platný 2/5, cesty 6/15, pevné řezy 10/12); s chybami písaře 0 z 30 (I261). Floor s --gate."
skript = "scripts/bruteforcers/short_programs/short_programs.py"
commit = "ce957b66"
verdikt = "slabé"
vysledek = "Na f58r nic čitelného: z 11 498 programů floor přečetl 5 637, 353 pod 50 písmen, 5 508 shodil filtr; tři kandidáti podle čísel (`q4+thread4+sign`, `q1+below+bench2+sign`, `para+find4+thread1+bench2+sign`) i nejlepší podle V (`place.driven+below+opposite+bench2+sign`) čtou latinsky nesmysl (`latu ametu set`, `dena erina tin`, `ndat dical ica`, `biti odati cet`). Slova na `q-` (28 na stránce) nejlepší programy nečtou (59 z 60 vypsaných žádné); ve vlně je čte aspoň jedno 345 programů z 5 637, většinou krokem na prstenec 1 (297) a všechna týmž místem řady (277). „Nic“ je slabé, ne ne: jedna stránka, 1 až 3 kroky, bez kroku e/i, pevné řezy jen podle niti a okna, nastavení po odstavci."
fakta = ["I268"]
soubory = ["floor_w1_run.txt", "floor_w1_gate_run.txt", "candidates_run.txt", "qo_checkpoints_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 3. 11. 2026)"
```

**Co běželo.** Vlna 1 podle `../2026-11-03_short_programs_walks/README.md`, oddíl „Vlna 1“: f58r v jeho čtení, P-A, mezera `letter`, filtr nesmyslů, nastavení kola po odstavci; kód `ce957b66` (registrace `d38092bb…`, všech 203 checkpointů ji má). Floor z `data/`: `short_programs_floor.py 'checkpoints/short_programs_w1*.json' --dropped-names --families` (`floor_w1_run.txt`, 97 čtení: 50 nejlepších podle V, 10 podle gain_words, 3 kandidáti a nejlepší z každé z 34 rodin včetně `any`) a s `--gate --top 60 --read 8` (`floor_w1_gate_run.txt`, 8 nejlepších a 3 kandidáti, verdikt floor: „undecided, 3 candidates“); znovu 4. 11. kódem floor `63d590e4`. `candidates_run.txt` = řádky a čtení tří kandidátů.

**Oprava floor 4. 11.** Floor při čtení záznamu volil nastavení odstavců znovu (`straighten.read_under` vybral tabulku podle cíle hledání s konečným klíčem), kdežto úloha je zvolila během hledání s dřívějším klíčem. Kde cíl s konečným klíčem chce jinou tabulku, vyjde jiné V a floor se zastavil: `any+next2+below+opposite+wprev2` −6 917,27 pod [65, 65, 44] proti −6 596,43 úlohy pod [154, 65, 154]. Počítala správně úloha: běžela na aarch64 a přepočet na x86 dá −6 596,43, tatáž nastavení a týž klíč; pod nastaveními ze záznamu vyjde V úlohy v 389 z 389 prověřených záznamů (pevný kvadrant 280, jeden kvadrant na odstavec 109); nový výběr by dal jiné V u 0 z 280 a 1 ze 109. Floor teď čte pod nastaveními záznamu. Čísla, pořadí, kandidáti a čtení výše se nemění (prvních 60 čtení je stejných jako před opravou); dřívější floor ten program jen tiskl v tabulce `any`, nečetl ho, proto prošel. Přepočet úloh není potřeba.

**Po rodinách** (přečteno = narovnané programy ve floor; pod 50 písmen = zbytek seznamu rodiny; kandidát = pravidlo floor, ne čitelnost):

| rodina úloh | vstup ve floor | programů | přečteno | pod 50 písmen | shozeno filtrem | kandidáti |
|---|---|---|---|---|---|---|
| `w1` (6 úloh) | `quarter`, celé položky / znak | 907 | 280 | 5 | 622 | 2 |
| `w1any` (2) | `any` | 573 | 255 | 46 | 272 | 0 |
| `w1para` (4) | `free per paragraph` | 327 | 109 | 0 | 218 | 1 |
| `w1step` (40) | `walk by letter / word / line` | 2 943 | 834 | 99 | 2 010 | 0 |
| `w1drive` (27) | `driven` | 1 635 | 545 | 20 | 1 070 | 0 |
| `w1cut_*` (62) | `quarter · <řez>` | 2 581 | 1 603 | 71 | 907 | 0 |
| `w1cutany_*` (37) | `any · <řez>` | 1 629 | 1 396 | 104 | 129 | 0 |
| `w1cutpara_*` (25) | `free per paragraph · <řez>` | 903 | 615 | 8 | 280 | 0 |
| celkem (203) | | 11 498 | 5 637 | 353 | 5 508 | 3 |

**Kandidáti podle čísel a nejlepší podle V** (z = gain_order / gain_words přes rodinu; latinka nad slovy f58r v abecedě kola, kusy dělí `.`):

| program | z | písmen | slov přečteno | latinka, řádek 1 |
|---|---|---|---|---|
| `q4+thread4+sign` | 3,50 / 3,34 | 678 | 0,44 | `latu ametu set` nad `sh.o.l.y o.t.a.l.y d.a.l` |
| `q1+below+bench2+sign` | 3,11 / 4,17 | 751 | 0,50 | `dena erina tin` nad `sh.o.l.y o.t.a.l.y d.a.l` |
| `para+find4+thread1+bench2+sign` | 3,56 / 3,15 | 718 | 0,49 | `ndat dical ica` nad `sh.o.l.y o.t.a.l.y d.a.l` |
| `place.driven+below+opposite+bench2+sign` (1. podle V) | 3,22 / 1,44 | 969 | 0,64 | `biti odati cet`, dál `ra nuul – eer iet` nad `o.r k.e.e.y olchear ch.a.r t.a.l` |

Ani jedno není latina. Floor formálně říká „nerozhodnuto, kandidát musí přečíst druhou stránku“; druhá stránka nemá smysl, když už první čte nesmysl. Prvních 50 podle V jsou řízené cesty a cesty po písmeni, všechny s výstupem znak pod nití.

**Slova na `q-`.** Na f58r jich je 28 (v odstavcích; I264 počítá 29 ze 373 tokenů). Z 60 programů, které floor vypsal, 59 nečte žádné; `q2+opposite+find3+thread1+sign` (1. podle gain_words, gain_order z 0,34) čte 15. Přes celou vlnu (pole `qo` v záznamech checkpointů, `qo_checkpoints_run.txt`) čte aspoň jedno slovo na `q-` 345 z 5 637 přečtených programů, 14 a víc 55 (z toho 50 `any`), nejvíc 25 (`any`), mimo `any` 16 (`q4+find3+thread1+sign`, `para+find3+thread1+sign`). 297 z 345 takových programů má krok na prstenec 1 (`thread1` nebo `above`) a 277 z 345 čte všechna svá slova na `q-` týmž místem řady (které místo, záleží na programu). Pro nástroj: `q` stojí na kole jednou (`qokar`, I235), takže program vlny 1 bez stavu píše slova na `q-` toutéž položkou, za sebou týž výstup; tak to dělá 277 z 345. Žádný z nich není kandidát ani mezi prvními 50 podle V. Je to mez prostoru vlny 1 (1 až 3 kroky, žádný stav, který by `q` vydal jinak), ne závěr o rukopisu.

**Meze.** Jedna stránka (f58r, jeho čtení; rukopis čtený ještě s `sh` jako lavicí `s|r|d|y`, hlavička výpisu, přepnutí T139). Programy o 1 až 3 krocích, bez kroku e/i (vlna 2), pevné řezy jen podle niti a okna (bez pravidel od okraje položky a řezů řízených stavem), bez cyklů a posloupností kvadrantů, nastavení kola po odstavci. Kontrola má sílu jen v příznivém losu a bez chyb písaře (I260, I261); `any` v kontrole nečetl, jeho čísla jsou nafouknutá a kandidáta nedává. Proto „nic“ = slabé, ne ne.

**Soubory.** `floor_w1_run.txt` (floor s `--dropped-names --families`: shozené programy jménem, rodiny, tabulky, 97 čtení), `floor_w1_gate_run.txt` (s `--gate --top 60 --read 8`, verdikt floor), `candidates_run.txt` (tři kandidáti), `qo_checkpoints_run.txt` (slova na `q-` přes všechny přečtené programy z checkpointů).
