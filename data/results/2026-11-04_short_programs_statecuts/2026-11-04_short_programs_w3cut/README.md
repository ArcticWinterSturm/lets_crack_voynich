# 2026-11-04 short_programs_w3cut

```toml
jmeno = "short_programs_w3cut"
datum = 2026-11-04
co = "Vlna 3 lamače krátkých programů na f58r: řezy řízené stavem (`first:A:B` první kus slova A, zbytek B; `turns:A:B` A a B po písmeni; 12 pravidel, jen pevný kvadrant; 634 úloh, 44 538 programů ve 198 rodinách); floor s latinkou nejlepších, kandidátů a nejlepšího programu každé rodiny nad slovy f58r, s tolerantním druhým stupněm."
otazka = "Je mezi krátkými programy s řezem řízeným stavem takový, jehož čtení f58r je čitelný text?"
mira = "Floor (short_programs_statecut_floor.py): pořadí podle V (bity nejlepší cesty stránky), gain_order a gain_words se z přes medián / MAD rodiny (druh · A · B); kandidát = oba zisky > 0, zisk na písmeno nad kusy i atomy, >= 200 písmen, z >= 3 v obou. Čitelnost latinky odstavce 1 okem, přesně i s tolerancí chyb písaře (I272)."
nula = "scoring.py: tytéž kusy mimo pořadí (dealt), slova vcelku (words), atomy; stejný program, stejný kód."
kontrola = "Praktický test vlny 3 (I270): text s řezem řízeným stavem čitelně na 1. místě mezi všemi 44 538 programy ve 12 z 12 plantů; bez chyb písaře, planty jen nad prstencem 1. Floor s --gate."
skript = "scripts/bruteforcers/short_programs/short_programs_statecut.py"
commit = "277b4893"
verdikt = "slabé"
vysledek = "Na f58r nic čitelného: ze 44 538 programů floor narovnal 24 774, 3 100 pod 50 písmen, 16 664 shodil filtr; 21 kandidátů podle čísel (9 `first`, 12 `turns`; např. `q3+opposite+find4+above+first:after:sign` `ematu rit en umat umin`, `q4+opposite+thread4+turns:sign:before` `seta rit rserit`), 1. podle V `q2+below+bench2+turns:sign:unit` `len erensta desa ci` ani nejlepší ze 165 rodin nejsou latina, tolerance přidá slova, ne smysl. „Nic“ je slabé, ne ne: jedna stránka, stav jen ve slově a po písmeni, pevný kvadrant, kontrola bez chyb písaře."
fakta = ["I274"]
soubory = ["floor_w3_summary.txt", "families_best.tsv"]
data_v_gitu = false
vyplneno = "ručně (agentka blind_v2, zápis vlny 3 řezů, 4. 11. 2026)"
```

**Co běželo.** Vlna 3 podle `../README.md` (příprava, praktický test, cena, úlohy): položka pod nití se řeže jedním ze dvou pevných řezů A, B a stav říká kterým (`first`: první kus slova A, zbytek B; `turns`: A a B se střídají po písmeni), fáze je registr čtení VM2; jen pevný kvadrant, f58r v jeho čtení, P-A, filtr nesmyslů. Úlohy `short_programs_w3cutfirst_*` (428) a `short_programs_w3cutturns_*` (206) doběhly 4. 11. ~20:00, kód úloh `f343a41d`, registrace `47ca1975…`, všech 634 checkpointů ji má a je dokončených. Floor z `data/`: `short_programs_statecut_floor.py 'checkpoints/short_programs_w3cut*.json' --dropped-names --gate --families --tolerant` (kód floor `277b4893`).

**Po druhu** (narovnáno = floor přečetl, >= 50 písmen; pod 50 písmen = přečteno, ale kratší; shozeno = filtr nesmyslů; rodiny = s aspoň jedním narovnaným programem):

| druh | rodin (s narovnaným) | úloh | programů | narovnáno | pod 50 písmen | shozeno filtrem | kandidátů | nejlepší podle V |
|---|---|---|---|---|---|---|---|---|
| `first` | 132 (103) | 428 | 29 692 | 14 934 | 2 452 | 12 306 (degenerované 2 476, čte málo 9 830) | 9 | `q2+below+first:unit:sign` −8 314,5 `pen ecenorta dera ecora mor` |
| `turns` | 66 (62) | 206 | 14 846 | 9 840 | 648 | 4 358 (degenerované 1 426, čte málo 2 932) | 12 | `q2+below+bench2+turns:sign:unit` −8 282,1 `len erensta desa ci` |
| celkem | 198 (165) | 634 | 44 538 | 24 774 | 3 100 | 16 664 | 21 | |

Bez `sign`: nejlepší `turns` `q2+below+bench2+turns:unit:wnext2` −8 715,1 `ral atalice dame ni al ore`, nejlepší `first` `q4+opposite+find4+above+first:wprev2:unit` −9 866,6 `on l cspi si umi semu`. Nejlepší V vlny 3 (−8 282,1) je pod nejlepším vlny 1 (−7 996,9) i vlny 2 (−8 018,35): řez řízený stavem čtení f58r nezlepšil. Součet časů v záznamech ~698 jádro-hodin (`first` 442, `turns` 257; odhad 582).

**Kandidáti podle čísel** (21; floor formálně „nerozhodnuto, kandidát musí přečíst druhou stránku“; registrace předpověděla, že žádný nebude; latinka = první přečtená slova odstavce 1, slov přečteno přesně → s tolerancí):

| program | rodina | slov | latinka |
|---|---|---|---|
| `q2+below+turns:sign:wnext2` | `turns · sign / wnext2` | 0,477 → 0,794 | `cen erenuta desa erua ms mdems` |
| `q4+opposite+find4+above+turns:sign:unit` | `turns · sign / unit` | 0,485 → 0,796 | `eresunta eruma cum es entius ti arum` |
| `q2+find4+above+turns:sign:unit` | `turns · sign / unit` | 0,485 → 0,796 | totéž čtení |
| `q3+opposite+find4+above+first:after:sign` | `first · after > sign` | 0,284 → 0,681 | `ematu rit en umat umin` |
| `q2+find4+above+bench2+first:before:sign` | `first · before > sign` | 0,405 → 0,740 | `eresunta eruma cum es entius tus arum` |
| `q1+find4+above+first:item:sign` | `first · item > sign` | 0,190 → 0,651 | `it con es it` |
| `q3+thread4+bench2+first:unit:sign` | `first · unit > sign` | 0,434 → 0,799 | `les dema eruma cum cdecum es ilia` |
| `q1+find4+above+first:unitafter:sign` | `first · unitafter > sign` | 0,284 → 0,678 | `ematu rit en umat umin` |
| `q3+opposite+thread4+first:waround3:wprev2` | `first · waround3 > wprev2` | 0,231 → 0,512 | `ametu ret met umet umi` |
| `q3+opposite+find4+above+first:wnext2:sign` | `first · wnext2 > sign` | 0,276 → 0,727 | `ematu rit en umat umin` |
| `q2+find1+opposite+thread3+first:wnext2:sign` | `first · wnext2 > sign` | 0,233 → 0,611 | `on es entdis entetin` |
| `q2+find4+opposite+thread1+first:wprev2:sign` | `first · wprev2 > sign` | 0,324 → 0,713 | `cem dera tus tdetus em iia` |
| `q3+opposite+thread4+bench2+turns:after:unit` | `turns · after / unit` | 0,263 → 0,539 | `ametu set al met umet umc` |
| `q3+opposite+thread4+bench2+turns:item:before` | `turns · item / before` | 0,265 → 0,539 | `ametu set ar gu met umet umer` |
| `q2+opposite+find4+thread1+turns:sign:after` | `turns · sign / after` | 0,308 → 0,606 | `hab mapr u e an ro msae` |
| `q4+opposite+thread4+turns:sign:before` | `turns · sign / before` | 0,319 → 0,670 | `seta rit rserit en dit adit adin` |
| `q4+opposite+thread4+bench2+turns:sign:before` | `turns · sign / before` | 0,319 → 0,670 | totéž čtení |
| `q1+below+opposite+bench2+turns:sign:wprev2` | `turns · sign / wprev2` | 0,362 → 0,719 | `lit rise rie um arium it st` |
| `q2+find4+thread1+bench2+turns:unit:unitbefore` | `turns · unit / unitbefore` | 0,271 → 0,555 | `ametu set d ar met umet mo` |
| `q3+opposite+thread4+turns:unitbefore:wnext2` | `turns · unitbefore / wnext2` | 0,265 → 0,595 | `aeti nt ar cet icet icer` |
| `q3+opposite+thread4+bench2+turns:unitbefore:wnext2` | `turns · unitbefore / wnext2` | 0,265 → 0,598 | totéž čtení |

Ani jeden není latina. Se `sign` 15, bez něj 6. Dvojice a trojice se stejným čtením jsou tatáž kniha přes jiný základ (`bench2`, jiný kvadrant).

**Nejlepší podle V** (prvních pět; všechny se `sign`, všechny pod `q2+below` nebo `find4+above`): 1. `q2+below+bench2+turns:sign:unit` −8 282,1 `len erensta desa ci en ilia estio`, 2. `q2+below+turns:sign:wnext2` −8 283,5 `cen erenuta desa erua`, 3. `q2+below+turns:sign:unit` −8 293,5 `len ecensta desa rs rders`, 4. `q2+below+first:unit:sign` −8 314,5 `pen ecenorta dera ecora mor`, 5. `q4+opposite+find4+above+turns:sign:unit` −8 348,7 `eresunta eruma cum`. Dál v tabulce: `eremita deia ni` (`q1+below+bench2+turns:sign:unit`), `amateli rdare` (`q4+below+turns:sign:unit`).

**Nejlepší z každé rodiny** (`families_best.tsv`: 165 rodin s narovnaným programem, nejlepší podle V, slov přečteno přesně a s tolerancí, prvních šest přečtených slov odstavce 1). Žádná rodina nečte latinsky. 21 ze 165 čte totéž `ametu set … met umet`, 19 z nich přes `thread4` (prstenec 4): na krátkých položkách prstence 4 se řezy A a B skoro neliší a stav nic nerozliší, jak říkala příprava; rodiny se tam liší jménem, ne čtením.

**Tolerantní čtení** (druhý stupeň I272: klíč a nastavení z přesného čtení, nejvýš jedna úprava na slovo, jen u nepřečtených slov; 233 vypsaných programů): přečtená slova medián 0,263 → 0,598 (0,094 až 0,649 → 0,247 až 0,847), latinská míra C se zhorší u 233 z 233. Zachráněno 28 299 slov, z toho vložená jednotka 17 125, záměna 10 330, vypuštěná 463; nejčastější úpravy ve výpisu `+ch` (402), `+sh` (351), `+t`, `+m`, `+k`. Zachráněná slova jsou nesmysl: 1. podle V 0,515 → 0,810 slov, přibude `TESTA DETA TETES ERI` k `len erensta desa`. Tolerance přidá slova, ne smysl, jako u vln 1 a 2.

**Slova na `q-`.** Na f58r jich je 28. Z 233 vypsaných čte aspoň jedno 12, nejvíc 13 (`q4+find4+thread1+turns:sign:unit`, `q2+opposite+find4+thread1+turns:sign:unit`), všechna týmž místem klíče. Přes celou vlnu (pole `qo` v checkpointech, 27 874 programů za filtrem): aspoň jedno 1 686, všechna týmž místem 1 449, 14 a víc 44, nejvíc 17 (`q1+find4+opposite+thread1+first:before:sign`, dvě místa). Řez řízený stavem `qo-` neřeší: kdo slova na `q-` čte, píše je skoro vždy jednou položkou s `q` (`q` je na kole jednou).

**Meze.** Jedna stránka (f58r, jeho čtení; rukopis ve výpisu ještě s `sh` jako lavicí `s|r|d|y`, hlavička výpisu, přepnutí T139). Stav jen ve slově (`first`) a po písmeni (`turns`), jen pevný kvadrant, 12 pravidel (bez pravidel od okraje položky, posledního kusu, `any`); bez kombinace s cestou po kvadrantech a krokem e/i (vlna hodin e/i běží zvlášť). Kontrola I270 bez chyb písaře a jen nad prstencem 1; tolerance je až druhý stupeň nad klíčem z přesného čtení. Proto „nic“ = slabé, ne ne.

**Soubory.** `floor_w3_summary.txt` (výtah výpisu floor: registrace, shozené po rodinách a důvodu, rodiny, tabulky podle V, bez `sign`, gain_order a gain_words, čtení #1 až #7 a 18 kandidátů mimo tabulky s nastavením, latinkou, řezem A / B po kusech, slovy na `q-` a tolerantním čtením, verdikt), `families_best.tsv` (nejlepší z každé rodiny). Celý výpis `floor_w3_run.txt` (2,4 MB, 22 829 řádků: navíc shozené programy jménem, čtení #8 až #60 a nejlepší z rodin #79 až #233) je jen v synchronizované složce, ne v gitu (`.gitignore`).
