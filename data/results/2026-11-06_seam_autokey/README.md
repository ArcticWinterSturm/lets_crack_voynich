# 2026-11-06 seam_autokey

```toml
jmeno = "seam_autokey"
datum = 2026-11-06
co = "Šev jako otisk autoklíče (položka 7 plánu vlákna kola): po každém napsaném kusu se zobáček otočného disku namíří na to, co bylo právě napsáno (RemoteFox 4. 11.: „otoč kolo po každém znaku co zapíšeš“, „chci prostě opisovat kam míří který zobáček … opticky“). Dvě čtení: na tentýž znak řady (`aim`, 8 variant) a na místo, kde napsaný kus leží na kole (`place`). Operace VM `wheel_rules` (jedna tabulka pro čtení, zápis plantu i pokrytí); krok 0 pokrytí f58r a f66r, krok 1 tabulka švu plantu proti rukopisu (I145)."
otazka = "Napíšou krátké programy s tímhle krokem slova f58r a f66r vůbec (bez výplně musí pravý program napsat skoro každé slovo)? A vyrobí krok řízený textem šev, a je jeho tvar blíž rukopisu než bez kroku a s náhodným krokem?"
mira = "Krok 0: podíl slov stránky, která program napíše se stavem: rodina zobáčku a start volné na odstavec, slovo napsané, když nějaká segmentace na kusy projde polohami (kus psaný v poloze, poloha po kusu podle kroku), poloha se nese do dalšího slova, nenapsané slovo ji uvolní (horní mez každého čtení, pořadí písmen stranou); týmž kódem holý program (poloha pevná na odstavec) a strop (libovolná poloha u každého kusu). Krok 1: vzájemná informace první jednotky slova podle poslední jednotky předchozího (sousední slova v řádku, obě delší než jeden glyf) minus průměr 20 rozdání slov v řádku (míra I145), jednotky kola s rodinou `a` jako jednou jednotkou; tvar = korelace log2 liftu s rukopisem na buňkách s ≥ 5 dvojicemi v obou, podíl silných švů knihy (lift ≥ 2 na ≥ 20 dvojicích), které plant zvedne na ≥ 1,5."
nula = "Krok 0 žádná: bez výplně je pokrytí nutná podmínka (I283, I285). Krok 1: plant téhož programu bez kroku a s náhodným krokem (`aim:random`: poloha po kusu losovaná jednou na buňku knihy mezi živými polohami, stejně otáčení, slepé k napsanému znaku); rozdání slov v řádku."
kontrola = "Plant psaný VM pod krokem nejlepším programem (tvar stránky, latina v 17 třídách, bez výplně) pokryje touž mírou 1,000 čistě a 0,96–0,99 se 4 % chyb písaře, u obou čtení a obou stránek; VM plant pod krokem přečte celý; holý program = `reading.Coverage` (testy)."
skript = "scripts/bruteforcers/short_programs/seam_autokey.py; operace scripts/bruteforcers/short_programs/wheel_rules.py (Rules.aim, aim_targets, piece_places)"
commit = "0226a1c1"
verdikt = "ne v prostoru: q1–q4, 1–3 kroky (P-A), výstupy `item`, `sign` a 34 pevných řezů, zobáček na tentýž znak řady (8 variant) i na místo kusu na kole"
vysledek = "Krok nenapíše f58r ani f66r: nejlíp 0,45–0,48 / 0,55 slov (znak řady) a 0,58 / 0,58 (místo kusu), méně než tentýž program bez kroku (0,65 / 0,65), plant 1,00. Druhý důvod: i plant ztratí 21–29 % písmen latiny, protože zobáček skočí do polohy, kde písmeno nemá kus; písař bez výplně takový mechanismus nepoužije. Šev krok vyrobí (+0,11 až +0,21 bitu nad nulou, bez kroku −0,03 až −0,01, náhodný krok +0,03 až +0,04; kniha +0,17), ale tvar rukopisu ne: korelace liftu s knihou −0,21 až +0,01, silné švy knihy nedrží líp než bez kroku."
fakta = ["I288"]
soubory = ["coverage_summary_run.txt", "coverage_place_summary_run.txt", "seam_run.txt", "seam_place_run.txt", "coverage_part0_run.txt", "coverage_part1_run.txt", "coverage_place_part0_run.txt", "coverage_place_part1_run.txt"]
data_v_gitu = true
```

**Operace.** Po každém kusu se změní poloha T (místo řady, na které míří zobáček, 68 míst ve čtyřech rodinách zobáčku jako ve `wheel_rules`). `aim` = zobáček na tentýž znak, jaký byl napsán, na řadě: znak je poslední jednotka kusu (`last`) nebo poslední jednotka kusu, která na řadě je (`lastrow`), lavice `[X]` je X, jednotka mimo řadu (`a`, `i`, `n`, `ch`, `sh`, `q`, `171'`) polohu nechá. Kopii znaku (řada ho má 4×, `f` a `p` 2×) volí `ahead` (první dopředu), `back` (první dozadu), `near` (bližší), `same` (ve stejné čtvrtině, jinak bližší). `place` (agentka kola 6. 11., jeho „opticky“ doslova) = zobáček na místo, kde nit potkala napsaný kus na výstupním prstenci, viděné z řady (nejbližší místo řady): na statickém prstenci absolutní míření, na otočném disku otočení o vzdálenost kusu od zobáčku. Poslední tři osy volila agentka, RemoteFox je neurčil.

**Krok 0, pokrytí** (jeho čtení; f58r 373 slov, f66r 287; 19 221 různých knih ze 107 368 programů; `gap none`):

| | f58r medián / max | f66r medián / max |
|---|---|---|
| `aim`, 8 variant | 0,080 / 0,45–0,48 | 0,052 / 0,55 |
| `place` | 0,078 / 0,576 | 0,052 / 0,578 |
| tentýž program bez kroku | 0,056 / 0,649 | 0,042 / 0,652 |
| strop (libovolná poloha u každého kusu) | 0,118 / 1,000 | 0,091 / 0,993 |
| kontrola: plant nejlepšího programu, čistě / 4 % chyb | 1,000 / 0,96–0,99 | 1,000 / 0,96–0,98 |
| písmena latiny, která plant ztratí | 0,21–0,25 | 0,25–0,29 |

Po skupinách výstupů: `item` nejvýš 0,20 / 0,21, `sign` 0,48 / 0,55 (`place` 0,58 / 0,58), řezy 0,46 / 0,53 (`place` 0,52 / 0,54). Nejlepší programy: `q1+next2+above+thread3+sign` (f58r, `same`), `q1+above+below+below+sign` (f66r), `q3+below+opposite+bench2+sign` (f58r, `place`). Strop 1,000 je jen volnost (kterékoli natočení pro každý kus), ne hypotéza.

**Krok 1, šev** (3 nejlepší programy každého čtení, po 12 plantech tvaru f58r se 4 % chyb, ~3 400 dvojic na způsob; bity nad nulou, korelace log2 liftu s knihou, silné švy knihy, které plant drží):

| | krok | bez kroku | náhodný krok |
|---|---|---|---|
| `aim` (`same`, `ahead`, `near`) | +0,18 / +0,21 / +0,21; −0,14 / −0,19 / +0,01; 2 / 1 / 3 z 11 | −0,01 / −0,01 / −0,03; +0,32 / +0,03 / +0,02; 3 / 3 / 1 | +0,03 / +0,03 / +0,03; 0,00 / −0,08 / +0,13; 1 / 1 / 0 |
| `place` | +0,17 / +0,11 / +0,13; −0,16 / −0,21 / −0,16; 0 / 0 / 1 z 9 | −0,02 / −0,03 / −0,02; +0,04 / +0,02 / −0,02; 0 / 1 / 1 z 11 | +0,04 / +0,03 / +0,03; +0,08 / +0,13 / −0,06; 1 / 0 / 1 |

Rukopis, ruce 1–3: 27 430 dvojic, 0,202 bitu, nula 0,030, nad nulou +0,172; nejsilnější `-s>aiin` 8,9×, `-air>al` 5,3×, `-o>r` 4,6×, `-ar>ain`, `-ar>am`, `-r>aiin`, `-ar>al`, `-ar>ar`. f58r + f66r samy: 566 dvojic, +0,077, na tvar nestačí. Nejsilnější švy plantů s krokem jsou jiné (`-k>s`, `-f>o`, `-172>l`, `-[f]>l`, `-l>e`).

**Co z toho plyne.** Předpověď platí: krok řízený textem šev vyrobí v síle rukopisu, bez kroku ani s náhodným krokem ne. Šev jako stopa stavu kola tedy možný je. Tenhle krok ale písmo nenapíše (pokrytí pod holým programem) a ztrácí čtvrtinu písmen. Tvar švu určuje kniha programu, ne latina, a s knihou rukopisu nesouhlasí. Krok 2 (plant, nuly, vlna) se proto nedělal.

**Meze:** jen q1–q4 s 1–3 kroky a výstupy `item`, `sign`, pevné řezy (bez `any`, rozpětí a autoklíče s hledanou tabulkou, I278); zobáček míří na znak, který na řadě je (`a`, `i`, `n`, `ch`, `sh` polohu nechají), nebo na buňku niti (ne na střed položky); pokrytí je horní mez s volným písmenem a volbou; krok 1 na plantech tvaru f58r, jen tři programy na čtení; čtení podle kódu před přepnutím `sh`/`ch` na znaky kola (T139), stejně jako položky 1 a 2; jeho čtení f58r a f66r.

**Soubory:** `coverage_summary_run.txt` a `coverage_place_summary_run.txt` (krok 0, souhrn a planty), `seam_run.txt` a `seam_place_run.txt` (krok 1), `coverage_*part*_run.txt` (hlavičky běhů); řádky po knihách `coverage*_part*.jsonl` (12 a 4,7 MB) v gitu nejsou, vzniknou znovu během podle docstringu.
