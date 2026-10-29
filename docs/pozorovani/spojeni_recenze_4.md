# Čtvrtá nezávislá recenze: I85, I86 a souhrn „Kde to stojí (8. 10. ráno)“

8. 10. 2026, zadání „hledej, co je špatně“. Navazuje na [třetí recenzi](spojeni_recenze_3.md). Nic jsem neměnila, jen četla a přepočítávala; vlastní počty jsou ad hoc (text, jak je psán, řádky odstavců o aspoň třech slovech, bez f57v a f66r, tedy stejný výběr jako `scripts/archive/analysis/f66r_column_line_edges.py`; zkouška pořadí vlastním semínkem, 1 000 přeházení).

**Verdikt.** I86 jako měření drží (čísla sedí, pár slov ho nenese), ale jako nález nedrží: je to A28 řečené jinak a věta „levý sloupec listu nese slova z okrajů řádků“ z čísel neplyne. I85 drží s výhradou: skript je správně a `sa` `l` `y` zkoušku pořadí přežije i po započtení patnácti slov (asi 3 %), ale obě poloviny zápisu stojí na dvou čteních, která se vylučují, a věta „první prstenec začíná slovem `saly` a končí slovem `saiin`“ je čtení, ne měření. Souhrn počítá jedno pozorování (dvě trojice skoro stejných slov ve sloupci) pětkrát pod různými jmény.

## Nálezy od nejzávažnějšího

### 1. I86: 51 % proti 12 % není férové srovnání; šablona je třída `-ry`/`-ly` z A28 a nad ni nepřidává nic

**Co je špatně.** Zápis srovnává slova šablony se „čtyřglyfovými slovy obecně“ (12,0 %). Šablona ale ze tří čtvrtin znamená „končí na `ry` nebo `ly`“, a o těch koncích je známo, že stojí na konci řádku (A28: `ry`, `ly`; A33: `a`-kmeny). Správný protějšek jsou jiná slova s týmž koncem, a proti nim šablona nevyčnívá.

**Důkaz (vlastní počet, text jak je psán).**

- Ze 182 výskytů šablony končí 138 na `y`, 22 na `s`, 12 na `d`, 4 na `g`, 2 na `r`, 2 na `p`.
- Všechna slova knihy na `-ry`/`-ly` jakékoli délky: poslední v řádku 266 z 546 (**48,7 %**); bez slov šablony 192 ze 408 (**47,1 %**). Šablona na `-y`: 74 ze 138 (53,6 %).
- Podle délky slova na `-ry`/`-ly`: tři glyfy 69,4 %, čtyři 53,1 %, pět 40,9 %, šest 26,2 %. Čtyřglyfová šablona leží tam, kde má podle délky ležet.
- Podle konce (šablona / ostatní slova s týmž koncem): `-ary` 67,7 / 66,1 %, `-aly` 40,5 / 30,9 %, `-ory` 66,7 / 54,8 %, `-oly` 46,5 / 48,7 %.
- Šablona, která nekončí na `y` (19 ze 44, 43,2 %): všechna slova na `-ls`/`-rs` 35 ze 101 (34,7 %; šablona 7 z 22), na `-ld`/`-rd` 21 z 39 (šablona 6 z 12), na `-lg`/`-rg` 17 z 18. Zase stejně.
- Nula „ke každému slovu šablony jiné slovo mimo šablonu se stejnými dvěma posledními glyfy a četností od poloviny po dvojnásobek“, 5 000 tažení: šablona 51,4 % (61 slov, která mají s čím srovnat), tažená slova **51,7 %**, stejně nebo víc **53 %**. Se stejnými třemi posledními glyfy 51,7 proti 47,8 % (29 %).
- Jen stejný poslední glyf a čtyři glyfy: tažená slova 14,3 %, žádné z 5 000 tažení tak vysoko. Poslední glyf sám to tedy nedělá, dělá to dvojice `r`/`l` + poslední glyf, což je přesně A28. D16 (`-y` na konci řádku 20 %) na vysvětlení nestačí.
- Po rukách je šablona nad ostatními slovy na `-ry`/`-ly` jen u ruky 1 (42 z 89 proti 28 z 94), u ruky 2 stejně (30 ze 47 proti 88 ze 146), u ruky 3 pod nimi (14 z 37 proti 70 ze 151).

**Jak opravit.** V zápisu, ve FAKTA I86 a v souhrnu nahradit „51 % proti 12 %“ větou typu: „slova šablony stojí poslední v řádku v 51 %; jiná slova na `-ry`/`-ly` ve 47 % (A28), takže tvar šablony sám nic nepřidává“. Do skriptu doplnit sloupec „slova mimo šablonu se stejnými dvěma posledními glyfy“. Stav řádku I86: ne nový fakt, ale poznámka k A28 („pět ze sedmi šablonových slov sloupce končí na `-ry`/`-ly`“).

**Jak moc to mění závěr.** Hodně. Z „vyšla menší věc“ v první větě souhrnu zbývá: sloupec f66r obsahuje pět slov na `-ry`/`-ly` a taková slova v knize stojí z poloviny na konci řádku, což se ví od 5. 10.

### 2. I86 a souhrn: věta „levý sloupec listu tedy nese slova z okrajů řádků“ z čísel neplyne

**Co je špatně.** Věta je v souhrnu (ř. 15 pracovní stránky), v tučném výsledku zápisu („sloupec je tedy složený ze slov z obou okrajů řádku“) a v „Jak to číst“. Stojí na jednom slově z konce (`dary`) a jednom častém slově ze začátku (`saiin`), a to druhé je známý jev.

**Důkaz.**

- Výpis `data/results/2026-10-08_f66r_column_line_edges/f66r_column_line_edges_run.txt`: vzácná slova sloupce poslední v řádku 25,0 % proti 13,8 % (14,51 %; šest podob 4,77 až 18,43 %), první 20,0 % proti 14,5 % (26,16 %). Předpověď (pod 1 %) nevyšla; to zápis říká, souhrn ne.
- Vlastní počet: bez `dary` je to 5 ze 46 (**10,9 %**, pod průměrem knihy 11,7 %). Ze sedmi šablonových slov stojí v knize pět; bez `dary` mají dohromady 4 konce řádku z 8 výskytů.
- Oba okraje naráz (poslední nebo první), táž nula jako ve skriptu: 45,0 % proti 28,4 % (stejně nebo víc **10,2 %**); bez `dary` 37,0 proti 28,2 % (26 %).
- Všech deset slov sloupce, která v odstavcích stojí: 366 výskytů, poslední 36 (9,8 %), první 79 (21,6 %), **uprostřed řádku 251 (69 %)**. Pět slov z patnácti v odstavcích není vůbec.
- `saiin` první v řádku 54 ze 118 (45,8 %) není vlastnost slova sloupce: slova začínající na `s` jsou první v řádku ve 34,8 %, stejně dlouhá na `s` ve 46,3 %; `sain` 35 z 64, `sol` 37 z 64, `sor` 31 z 50, a `aiin` 1 ze 458. To je E3 a E14 (písmeno navíc před prvním slovem řádku, před `a` je to `s`), také A25. `ykeol` 5 ze 14 (35,7 %) proti slovům na `y` 34,3 %: nic. Jen `qor` (6 z 20) je nad slovy na `q` (10,0 %), a to je jedno slovo ze tří vybraných po prohlédnutí.
- „Tři častá ze začátku“ („Jak to číst“ v zápisu): `qor` má 20 výskytů a `ykeol` 14; časté je jen `saiin`.

**Jak opravit.** Větu ze souhrnu i ze zápisu vyškrtnout. Co lze říct: „`dary` stojí 10krát ze 14 na konci řádku (slovo na `-ary`, A28); `saiin` a `ykeol` jsou první v řádku tak často jako jiná slova na `s` a `y` (E3, E14); sloupec jako celek se od stejně vzácných slov neliší (10 až 15 %)“.

**Jak moc to mění závěr.** Věta padá celá. V souhrnu je to druhá ze „dvou menších věcí“.

### 3. I85: zkouška pořadí a čtení skenu stojí na dvou čteních, která se vylučují; „první prstenec začíná slovem `saly` a končí slovem `saiin`“ je čtení, ne měření

**Co je špatně.**

- **Tři položky jsou čtení projektu, ne přepisu.** ZL čte začátek prvního prstence `v.sal,y.soeos` a konec `sher.s,aiin` (`data/ZL3b-n.txt`, ř. 2519). `scripts/f57v_reading.py`, ř. 28 a 29: `SPLIT` dělí `sal` na `sa` a `l`, `JOINED` spojuje `s` a `aiin`. Zápis I85 to neříká (říká „tři položky `sa` `l` `y`“).
- **0,6 % platí jen pro tři položky.** Když je `saly` jedno slovo (jak tvrdí druhá půlka zápisu a souhrn), je to celá položka, přeházení ji zachová a zkouška pořadí o ní říká totéž co o `saiin`: 100 %. Když se čte jako v přepisu (`sal` a `y`), je náhoda řádově 4 % (`y` jsou v prstenci dvě z 52 zbylých položek), ne 0,6 %. Souhrn přitom v jedné větě tvrdí obojí: „drží jen `sa` `l` `y` (0,6 %), a na skenu je to spíš slovo `saly`“.
- **Totéž u „jen díky značkám psaným vedle sebe“.** Varianta „jen celé položky“ (f57v deváté z 26) je spočítaná se `sa`, `l`, `y` zvlášť. Se `saly` jako jednou položkou stoupne průměrná podoba sloupce s celými položkami kola z 0,612 na **0,672** (vlastní počet; `saly` 0,50 → 1,00, `sals` 0,60 → 0,75, `salf` 0,50 → 0,75), tedy asi o 0,06 nad dnešních 0,017; to je úroveň prvního f73v (0,064). Přesné pořadí jsem nepočítala (slova k porovnání se posunou taky).
- **„Spíš slovo“ mezery neunesou.** Výpis `data/results/2026-10-08_f57v_ring1_start/f57v_ring1_start_run.txt`: `sa`–`l` 16,7 a `l`–`y` 20,6 bodu. Mezery uvnitř slov změřené nejsou (docstring skriptu: „Nothing is tested… The gaps inside a word are not measured“; zápis: „odhadem 7 až 10“). 16,7 a 20,6 je dvakrát až třikrát víc než odhad uvnitř slova a polovina mediánu mezi položkami (37,3): leží uprostřed. Mezi deseti nejmenšími mezerami jsou i `soefchees`–`l` 20,6, `okal`–`d` 21,6 a `okees`–`o` 21,6; stejným metrem by to byla slova `soefcheesl`, `okald`, `okeeso`. Nejmenší mezera prstence (`f`–`o` 5,9) je v přepisu jistá mezera, takže metr sám má chybu několika bodů. Na obrázku `images/teorie/f57v_zacatek_prvniho_prstence.jpg` jsou `sa`, `l`, `y` tři skupiny s viditelně širšími mezerami než uvnitř `soeos` vedle a užšími než před `soeos`.
- **Věta neříká víc než I67 a I77.** I67: „1. začíná `v` `sa`; 1. končí `sher` `saiin`“. I77 (teorie 18): „`saiin` a `sa` `l` `y` stojí v prvním prstenci hned za sebou (298° a 312°)“. Nové je jen slovo „slovem“. Prstenec navíc nezačíná `saly`, ale značkou `v`, a mezera `v`–`sa` (30,4) je menší než medián. `saiin` je jedno z nejčastějších slov knihy a třetí recenze našla, že ho má přesně šest kruhových textů z 26 a `saly` tři (f57v, f73v, f68v1).

**Jak opravit.** V zápisu a ve FAKTA I85 říct, že `sa` `l` `y` je čtení projektu (přepis `sal,y`) a `saiin` taky (`s,aiin`), a že 0,6 % platí jen při něm. Větu „`saly` je první slovo prstence, `saiin` poslední“ z FAKTA I85 a ze souhrnu vyškrtnout, nebo ji nahradit popisem („za čárou začátku stojí `v`, pak `sa`, `l`, `y` s mezerami 17 a 21 bodů; přepis čte `sal,y`“). Kdyby se mělo rozhodovat, změřit mezery mezi glyfy uvnitř slov prvního prstence stejným metrem a ukázat obě rozdělení. Variantu „celé položky“ pustit i se `saly` jako položkou.

**Jak moc to mění závěr.** Jádro (jedno místo kola a jedno slovo sloupce) se nemění. Mění se to, že souhrn podává jako dvě po sobě jdoucí potvrzení (pořadí drží; na skenu slovo) dvě věci, z nichž platit může jen jedna.

### 4. I85: 0,6 % je nejmenší z patnácti; po započtení asi 3 %. Jen po směru zápisu vypadne `dary` a celek zeslábne

**Důkaz (vlastní běh, 1 000 přeházení, jiné semínko).**

| | běhy oběma směry (jako skript) | jen po směru zápisu |
|---|---|---|
| průměrná podoba, skutečné kolo / přeházené | 0,757 / 0,681 | 0,705 / 0,654 |
| přeházení stejně nebo víc | 0,1 % | **1,6 %** |
| slov psaných přesně, skutečné / průměr přeházení | 3 / 1,15 | 2 / 1,07 |
| tolik nebo víc | 0,1 % | **7,3 %** |
| přesně `saly` | 0,7 % | 0,4 % |
| přesně `dary` | 12,7 % | nejde (nejblíž `daro`, 0,75) |
| přeházená kola, která mají u některého z 15 slov stejně vzácnou shodu | **2,7 %** | **1,7 %** |

- Poslední řádek: každé přeházené kolo vzato jako skutečné, pro každé slovo podíl přeházení se stejnou nebo větší podobou, minimum přes 15 slov. Bonferroni by dal 9 %; skutečně to je asi 3 %, protože šest slov má 100 % a hýbat se nemůže.
- Přímý odhad sedí: `sa` je v prstenci jednou, `l` třikrát, `y` dvakrát z 53 položek; 3/52 × 2/51 = 0,45 %.
- „Slov psaných přesně tři nebo víc v 0,5 %“ ve výpisu stojí na 5 přeházeních z tisíce; mně vyšlo 1 z tisíce. Řád sedí, číslice ne.
- „Nese to jediné místo“ je silnější než tabulka: z rozdílu 0,074 nese rodina `saly` (`saly`, `sals`, `salf`) asi 0,039 a rodina `dary` (`dary`, `rary`, `fary`) asi 0,027. `dary` je `y` `dar` v obráceném pořadí položek a po směru zápisu vypadne.

**Co je v pořádku.** `order_of_items` (`scripts/archive/analysis/f66r_words_from_circles.py`, od ř. 90) rozdává položky uvnitř prstence včetně číslovaných, skutečné i přeházené kolo jdou stejnou `forms_of` s oběma směry a prstenec je v obou uzavřený. Chybu jsem nenašla; čísla výpisu jsem reprodukovala (0,757; 0,68; `saly` 0,7 %; `dary` 12,7 %).

**Jak opravit.** K „0,6 %“ všude připsat „nejmenší z patnácti slov; po započtení asi 3 %“ a do skriptu přidat řádek jen po směru zápisu.

**Jak moc to mění závěr.** Málo: `sa` `l` `y` drží i tak (1,7 až 2,7 %). Je to ale stopa na hraně téhož řádu jako ostatní v oddílu „Stopy na hraně“, ne věc jiného druhu.

### 5. Souhrn: jedno pozorování je v něm pětkrát pod různými jmény

Šest ze sedmi šablonových slov jsou dvě trojice sourozenců: `rary`, `dary`, `fary` a `sals`, `saly`, `salf` (sedmé je `doly`). V souhrnu to stojí jako:

1. „Co drží“, první odrážka: „`saly` i `dary` mají ve sloupci po dvou sourozencích o písmeno vedle“.
2. „Co drží“, třetí odrážka: „sedm slov sloupce je jedna šablona“ a „nezvyklé i proti jiným patnácticím“.
3. Tamtéž: „a je to tvar slova z konce řádku“ (I86; nález 1).
4. „Stopy na hraně“, třetí odrážka: „sedm slov se šablonou stojí každé právě u dvou znaků a pět z nich končí jedním ze svých znaků“.
5. Tamtéž: „čtyři z těch pěti končí přímo znakem, u kterého stojí“ (I25).

Dál: **`saiin` na konci prvního prstence** je v „Co drží“ (tři slova psaná celá) a znovu ve stopě „znak jako počet“ (`o` padne na `saiin`); obojí stojí na spojení `s,aiin`. **Shoda sloupce s kolem** je v jedné odrážce třikrát s číslem (0,6 % tažených sloupců; 0,6 % přeházení; první z 26), a všechna tři čísla nese `saly`. V oddílu teorií 14 až 18 se táž věc jmenuje „stopa na hraně“ (1,8 %), v souhrnu stojí pod „Co drží“.

**Jak opravit.** Jedna odrážka „ve sloupci jsou dvě trojice slov lišících se jedním glyfem (`-ary`, `sal-`)“ a pod ní, co se k ní váže. Shodu s kolem přesunout mezi stopy na hraně, nebo u ní napsat sílu (I84: 1 : 15 až 1 : 170; pořadí asi 3 %).

**Jak moc to mění závěr.** Čtenář souhrnu napočítá pět věcí, které drží nebo jsou na hraně; nezávislé jsou dvě (trojice sourozenců; `sa` `l` `y` na kole) a i ty sdílejí `saly`.

### 6. Souhrn: věty, které říkají víc než čísla

- **Ř. 9:** „dvaadvacet teorií“; tabulka teorií má řádek 23 (ř. 73).
- **Ř. 9:** „první prstenec začíná slovem sloupce“ (nález 3).
- **Ř. 13:** „List a kolo sdílejí zvláštní znaky: 169 … ve třetím prstenci a `sh` jako samostatný znak (na kole jen v prstencích 1 a 3)“. Ve třetím prstenci přepis nemá ani jedno: 169 je tam vlastní čtení `vo` (FAKTA I71: „čtení z téže noci, ne údaj přepisu“) a `sh` je `READ` z `{ch'}` (`scripts/f57v_reading.py`, ř. 30). Z přepisu je jen `sh` v prvním prstenci a oba znaky v řadě. Souhrn výhradu nemá.
- **Ř. 15:** „jiná čtyřglyfová slova ve 12 %“: výpis říká „všechna slova o čtyřech glyfech“ (i se šablonou; rozdíl malý), a hlavně nález 1.
- **Ř. 29:** „každá kolem jedné ku třiceti až sto“; odrážky pod tím uvádějí 0,60 % a 0,20 % (1 : 170 a 1 : 500) a I77 má u „právě dva znaky“ 0,56 %. U číslovaných znaků souhrn bere příznivější číslo: FAKTA I82 má pro „dva ze tří u druhých řádků“ 5,65 % a 0,60 % až po zúžení na odstavce na `t`.
- **Ř. 12:** „Tolik přesných shod má 0,6 %“ a „drží jen `sa` `l` `y` (0,6 %)“: dvě různé nuly se stejným číslem vedle sebe; čte se to jako jedno číslo dvakrát potvrzené.

### 7. I86: „souhláska“ ve skriptu znamená „ne `a`, ne `o`“

`scripts/archive/analysis/f66r_column_line_edges.py`, ř. 101: `word[0] not in VOWELS and word[3] not in VOWELS`, kde `VOWELS = ("a", "o")`. Souhláskou je tedy i `y`, `e`, `g`, a čtvrté místo je `y` u 138 ze 182 výskytů. Pojem je převzatý z I77, kde je to stejně. Zápis by měl říct „čtvrtý glyf cokoli kromě `a` a `o`, ve třech čtvrtinách výskytů `y`“; pak je vidět, že jde o konec `-ry`/`-ly`. Přísně (ani jeden konec `y`, `e`, `i`) zbude 38 výskytů v podobě clean a 4 v podobě careful, takže „šest podob“ měří šestkrát slova na `-y`.

### 8. I86: seznam „nejčastější“ je vybraný a dvě čísla zápisu nejsou ve výpisu

- `remotefox_analyza_kola_pokusy.md`, odrážka „Tvar šablony po podobách“: „nejčastější `daly` (12 z 22), `dary` (10 ze 14), `chory` (7 z 11), `qoly` (5 ze 7), `sary` (4 ze 6)“. Podle četnosti je pořadí `daly` 22, `dary` 14, **`choly` 13 (na konci 3)**, `chory` 11, **`dals` 8 (3)**, `qoly` 7, `sary` 6, a **`chaly` 5 (0)**. Vynechaná jsou právě slova s nízkým podílem.
- Počty po rukách (42 z 89, 30 ze 47, 14 z 37) a tenhle seznam jsou „rychlý počet“ a ve výpisu nejsou. Přepočítala jsem je a sedí; patří do skriptu.

## Čísla proti výpisům (úkol 4)

Neshodu mezi dokumentem a výpisem jsem nenašla. Prošla jsem po jednom:

- `docs/FAKTA.md` ř. 316 (I85) proti `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt` a `data/results/2026-10-08_f57v_ring1_start/f57v_ring1_start_run.txt`: 0,122; 0,074; 0,004; 0,041; 2,9; 9. z 26 (0,017); 0,019 (29,72 %); 0,683 proti 0,757 (0,2 %); 3 proti 1,17 (0,5 %); 0,6 / 12,9 / 100 %; 16,7; 20,6; 4. a 6. z 53; 37,3; 49,1. Vše sedí.
- `docs/FAKTA.md` ř. 317 (I86) proti `data/results/2026-10-08_f66r_column_line_edges/f66r_column_line_edges_run.txt`: 64; 182; 51,1 %; 49,4 až 54,4 %; 12,0 %; 10 ze 14; 54 ze 118; 5 ze 14; 6 z 20; 8 slov a 60 výskytů; 25,0 proti 13,8 % (14,51 %); 20,0 proti 14,5 % (26,16 %); 18 a 143; 9,1 proti 12,8 %; 17,5 proti 14,2 %. Vše sedí.
- `remotefox_analyza_kola_pokusy.md`, oba zápisy (končí na ř. 2554 a 2586), tabulky i odrážky: sedí, včetně rozsahů (4,77 až 18,43 %; 1,2 až 2,8 %; 9,6 až 11,8 %; 50,1 až 54,8 %).
- Pracovní stránka, teorie 22: „6 přeházení z tisíce; `dary` 129“, „17 a 21 bodů, 37, 49“: sedí.

Dvě drobnosti, které nejsou neshoda čísla s výpisem:

- `remotefox_analyza_kola_pokusy.md` ř. 2545 (a ř. 1484): „mezery 7, 17 a 20 bodů, I71“ u tří položek `sa` `l` `y`; výpis má před `sa` 30,4, pak 16,7 a 20,6. „7“ je nejspíš mezera uvnitř `sa`, ale věta to neříká a ve výpisu to číslo není.
- `l`–`y` „6. nejmenší“: 20,6 má i `soefchees`–`l`; je to dělené páté a šesté místo.

## Co se nepotvrdilo

- **Že I86 nese pár slov.** Bez `daly` 50,6 %, bez `daly` a `dary` 48,6 %, bez pěti nejčastějších s vysokým podílem 45,1 %, bez sedmi slov sloupce 49,4 %; aspoň jednou na konci řádku stojí 43 z 64 typů a slova s jediným výskytem mají 19 z 35. Měření je pevné, jen měří A28.
- **Že je zkouška pořadí špatně napsaná.** Není (nález 4).
- **Že `saly` po směru zápisu vypadne.** Nevypadne (0,4 %; po započtení patnácti slov 1,7 %).
- **Že čísla v dokumentech nesedí s výpisy.** Sedí.
- **Že předpověď I85 byla dopsaná.** „f57v mezi třemi nejvyššími“ je v docstringu a zápis poctivě říká, co přibylo po prvním běhu.

## Co jsem prošla a jak hluboko

- **Vlastním počtem:** I86 celé (šablona podle posledního glyfu, proti `-ry`/`-ly`, podle délky, podle konce, tři nuly s tažením, bez nejčastějších slov, po rukách, sloupec bez `dary`, oba okraje naráz, první v řádku proti slovům se stejným prvním glyfem); klíčová čísla i v ostatních pěti podobách (šablona na `-y` 49,1 až 54,7 %, všechna slova na `-ry`/`-ly` 48,8 až 51,5 %). I85: zkouška pořadí oběma směry a jen po směru zápisu, minimum přes patnáct slov, celé položky se `saly` jako položkou.
- **Čtením kódu:** `f66r_column_line_edges.py` celý, `f66r_words_from_circles.py` celý, `f57v_ring1_start.py` celý, z `f66r_words_from_wheel.py` jen `forms_of` a `likeness`, z `f57v_reading.py` jen `JOINED`, `SPLIT`, `READ` a `joined`.
- **Čtením a jedním pohledem na obrázek:** mezery prvního prstence. Sken jsem neměřila; úsudek o mezerách je z výpisu a z výřezu.
- **Jen čtením proti FAKTA:** stopy na hraně (I81, I82, I83), I71, I77, I25.
- **Neprošla jsem:** odrážky „Co padlo“ a „Co testy nevidí“; z „Co drží“ dvojice značek (`o d`, `o l`, `a r`, `o k`) a háčky čtvrtého prstence; tvrzení „u žádné ze 116 patnáctic popisků, u 0,07 % náhodných“ (jen dohledáno, že je připsané recenzi); pořadí 26 kruhových textů jsem znovu nepouštěla (deset minut), jen část o pořadí položek.
