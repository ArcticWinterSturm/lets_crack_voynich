# Je šev pootočení prstenců kola proti sobě?

Poznámky k noční větvi z 8. 10. 2026. Hledání, ne vyvracení: zadání RemoteFox bylo najít, jak by kolo na f57v dělalo vazbu mezi koncem slova a začátkem dalšího. Čísla jsou opsaná z výpisů `data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt` a `data/results/2026-10-08_wheel_rotation_search_within/wheel_rotation_search_within_run.txt`; kde stojí dvě čísla s lomítkem, je první z prvního výpisu a druhé z druhého (dvě nuly, viz níž). Bez recenze.

> ?? **RemoteFox:** „koukej, co se stane, když najdeš ty písmena v tom kole někde, ať už libovolné z nich, a observuj, co se děje, když rotuješ třeba tak, aby se srovnaly různé věci, co já vím současný znak a poslední předchozího slova, protože ten víme ze statistik, že s tím nějak souvisí.“

## Výsledek

**Šev sám (poslední znak slova → první znak dalšího) nevychází na skutečném kole líp než na kole se znaky rozdanými znovu, ani jako krok po prstenci, ani jako dva prstence proti sobě; krok po řadě by hledání vidělo, kdyby řídil aspoň 7 až 13 % slov. Celé hledání (35 řádků tabulky, 1 050 políček) nedalo vzácných políček víc, než dává náhoda. Zbyly dvě stopy a jedna drobnost, žádná z nich po započtení hledání pevná.**

1. **Začátek slova čtený z řady přes rozdíl míst posledních znaků dvou předchozích slov.** Jediný řádek tabulky, který vyčnívá: průměr přes 30 textů mají stejný nebo menší 2 / 3 zamíchaná kola z 2 000 (0,10 / 0,15 %), po vynásobení 35 řádky 3,5 / 5,3 %. Proti čtení „jedna pomůcka“ mluví, že stálý posun vychází v každé ruce jiný, a že bez krátkého textu ruky 5 zbude 1,55 / 1,85 % (krát 35 řádků přes 50 %).
2. **Čtvrtý prstenec čtený ob jedno místo říká šev ruky 1**, tedy ruky, která kolo psala: po `y` → `k` nebo `t`, po `l` → `d`, po `r` → `a`, po `o` → `l`, po `s` → `o`. 908 zásahů proti 583 čekaným na 7 396 švech; totéž pravidlo vyhrává ve všech šesti podobách textu ruky 1. Zamíchaná kola jsou stejně dobrá v 1,65 / 2,40 % (průměr šesti podob). Vybráno po prohlédnutí z pěti skupin rukou a 35 řádků, takže samo o sobě nic nenese; u rukou 2 a 3 nevyčnívá (69 %).
3. **„Nastav kolo tak, aby dva znaky vedle slova stály proti sobě“ na f66r:** když se řada natočí tak, aby jeden ze dvou znaků vedle slova sloupce stál proti druhému ve čtvrtém prstenci, stojí proti položce slova znak, kterým slovo začíná nebo končí, u 7 slov ze 14 (při novém rozdání skupin znaků 4,2; stejně nebo víc v 3,6 / 2,5 %). Jedna ze tří zkoušek toho oddílu a zhruba šedesáti na obou listech.

## Co se zkoušelo

Kolo je vzaté tak, jak ho čte RemoteFox (`scripts/f57v_reading.py`), se skutečnými úhly ze skenu (`data/f57v_prstence.tsv`). Každý znak a slovo prstence má střed a buňku (půl mezery k sousedům); „co stojí proti čemu“ je buňka druhého prstence, do které padne střed znaku, při libovolném pootočení.

- **řada** (17 míst): `o` `l` `d` `r` `v` `x` `k` `m` `p` `169` `t` `r` `170` `171` `y` `c` `172`
- **4. prstenec** (35 míst): `o` `v` `l` `r` `m` `aiin` `d` `170` `c` `p` `s` `y` `l` `k` `x` `l` `r` `171` `ar` `o` `r` `a` `t` `l` `s` `d` `y` `dar` `teodar` `otodal` `sheky` `oteeody` `x` `s` `l`
- 1. prstenec 55 míst, 3. prstenec 33 míst (slova a značky; skupina značek je rozepsaná po znacích).

`f` a `p` jsou jeden znak (deváté místo řady); `169` se svým `v` je jedno místo. Nic jiného se neslučuje (`t` a `k` stojí na různých místech). Vstup se na prstenci hledá jen mezi jednotlivými znaky; výstup přečtený ze slova prstence je jeho první znak, poslední znak, začátek nebo koncovka podle `word_parts`. Znak, který se na prstenci opakuje, dá víc možných výstupů a pravidlo trefí, když skutečný výstup je jeden z nich.

| rodina | část | pravidel na jeden vztah | vztahů |
|---|---|---|---|
| jeden vstup | krok po prstenci (výstup o stálý počet míst za vstupem: řada 0 až 16, 4. prstenec 0 až 34, 1. a 3. prstenec ±1 až ±3) | 64 | 9 |
| jeden vstup | dva prstence, jeden pootočený (12 dvojic prstenců, pootočení po 2°) | 2 160 | 9 |
| jeden vstup | dva prstence, jak jsou nakreslené (pootočení 0°; podmnožina předchozího) | 12 | 9 |
| stav a vstup | po místech (místo výstupu = místo čteného znaku ± místo stavu + k, na řadě a ve 4. prstenci) | 104 | 3 |
| stav a vstup | po úhlech (řada a 4. prstenec jako dva kotouče, stav proti ukazateli) | 720 | 3 |
| zarovnání, které vydrží | po místech | 104 | 1 |
| zarovnání, které vydrží | po úhlech | 2 | 1 |

Pravidel krát vztahů: **22 594**, na každém z 30 textů.

Vztahy s jedním vstupem: poslední znak předchozího slova → první znak slova (šev), → poslední znak slova, → začátek, → koncovka; první znak řádku → totéž čtvero; první znak slova → jeho poslední znak (bez slov o jednom glyfu). Se stavem: stav první znak řádku a šev čtený přes něj; stav první znak řádku a první znak slova → poslední; stav poslední znak slova o dvě zpět a šev čtený přes něj. „Zarovnání, které vydrží“ je doslovné znění RemoteFox: poslední znak předchozího slova se postaví proti prvnímu znaku slova a první znak dalšího slova je to, co pak stojí proti poslednímu znaku slova.

Texty: ruce 1, 2 a 3 dohromady a každá zvlášť, ruka 5 (list f66r), šest podob korpusu (`metrics.STACKS`), bez prvních řádků odstavců, jen slova uvnitř řádku.

## Na kolika místech se pravidlo dá uplatnit

Podíl švů, kde stojí v řadě sedmnácti poslední znak slova, první znak dalšího slova, a oba (v závorce řada a čtvrtý prstenec dohromady). Text, jak je psán:

| ruce | švů | poslední znak | první znak | oba |
|---|---|---|---|---|
| 1, 2 a 3 | 23 335 | 78 % (82 %) | 46 % (54 %) | 36 % (45 %) |
| 1 | 7 396 | 79 % (84 %) | 46 % (52 %) | 37 % (45 %) |
| 5 | 646 | 88 % (92 %) | 52 % (58 %) | 45 % (53 %) |

Přes šest podob se čísla hýbou o pár bodů (oba znaky v řadě 34 až 39 % u rukou 1 až 3). Pravidlo nad řadou tedy mluví nejvýš o třetině švů; chybí hlavně `q`, `ch`, `sh` a `a` na začátku a `n`, `s` na konci.

## Jak se měří

- **Míra:** pro pravidlo a text zásahy mínus zásahy čekané, kdyby se výstupy rozdaly znovu uvnitř stránky (u pravidel se stavem uvnitř stránky a čteného znaku, takže šev sám zůstává držený), děleno rozptylem. Pro vztah, část rodiny a text se bere nejlepší pravidlo.
- **Nula:** kolo se znaky rozdanými znovu mezi svá místa (řada: sedmnáct míst, stejně ve všech čtvrtinách; ostatní prstence: položky), 200krát, na každém celé hledání. Podíl zamíchaných kol s nejlepším pravidlem aspoň tak dobrým je odpověď a počet pravidel už v sobě má. Text se nemění, takže nula drží všechno známé (šev, vysoký znak po `-y`, stránku) a ptá se jen, jestli záleží na skutečném pořadí znaků.
- **Přísnější nula** (druhý výpis, přidaná po prvním plném běhu): znaky se rozdávají jen mezi místa téhož druhu (písmena, která text píše, mezi místa takových písmen; slova mezi místa slov; číslované znaky a `v` stojí). První nula totiž písmena textu i rozhazuje, a ta jsou na skutečné řadě nahloučená na začátku.
- **Řádek tabulky vcelku:** průměr podílů přes 30 textů, proti témuž průměru u každého zamíchaného kola měřeného proti ostatním. Dva řádky doměřené s 2 000 koly.
- **Nejsilnější nálezy** jsou přepočítané i s výstupy rozdanými znovu v textu (2 000krát).

## Kontrola se známou odpovědí

Text ruky 3 (jak je psán), do kterého je pravidlo vepsané: na daném podílu míst, kde se pravidlo dá uplatnit, je slovo vyměněné za slovo téže stránky, které začíná tak, jak pravidlo říká; zbytek textu i s jeho skutečným švem zůstává. Parametry zasazených pravidel byly řečené před během (krok +5, pootočení 40°, stav +4).

| zasazené pravidlo | na podílu použitelných míst | vyměněných slov | pravidlo i parametr nalezeny | zamíchaná kola stejně nebo líp (obě nuly) |
|---|---|---|---|---|
| řada, krok +5 | 5 % | 3,3 % | ano | 24,0 / 23,0 % |
| | 10 % | 6,6 % | ano | 5,0 / 5,5 % |
| | 20 % | 12,8 % | ano | 1,0 / 2,5 % |
| | 35 % | 22,2 % | ano | pod 0,5 % |
| | 50 % | 31,2 % | ano | pod 0,5 % |
| vstup řada, výstup 4. prstenec pootočený o 40° | 5 % | 3,5 % | ne | 49,0 / 44,0 % |
| | 10 % | 7,4 % | ne | 62,5 / 48,5 % |
| | 20 % | 15,6 % | ne | 56,0 / 43,5 % |
| | 35 % | 25,9 % | ano | 27,0 / 23,5 % |
| | 50 % | 36,9 % | ano | pod 0,5 % |
| stav první znak řádku, řada: místo čteného znaku + místo stavu + 4 | 5 % | 1,4 % | ano | pod 0,5 % |
| | 10 až 50 % | 2,8 až 13,8 % | ano | pod 0,5 % |
| zarovnání, které vydrží, řada | 5 % | 0,7 % | ano | 11,5 / 10,0 % |
| | 10 až 50 % | 1,6 až 9,6 % | ano | pod 0,5 % |
| žádné, zamíchaný text: krok po prstenci | | | | 16,5 / 17,0 % |
| žádné, zamíchaný text: dva prstence, jeden pootočený | | | | 12,0 / 10,0 % |
| žádné, zamíchaný text: stav a vstup po místech | | | | 4,5 / 0,5 % |
| žádné, zamíchaný text: zarovnání po místech | | | | 89,0 / 85,5 % |

- **Krok po prstenci hledání vidí spolehlivě od 13 % vyměněných slov, na hraně od 7 %.** Parametr trefí už při 3 %.
- **Dva prstence proti sobě vidí až od 37 % slov.** Rodina má 2 160 pravidel a šev je silný, takže nějaké pootočení nějaké dvojice prstenců ho zčásti chytí i na zamíchaném kole. Tady je záporný výsledek slabý.
- **Pravidla se stavem vidí od 1,4 % slov** (zarovnání, které vydrží, od 1,6 %), protože nula tam šev drží.
- **Zamíchaný text:** jedno ze čtyř políček vyšlo vzácně (4,5 / 0,5 %), a to v části, kde leží i nejvzácnější řádek rukopisu. Proto doměření počítá tutéž část na 12 dalších zamíchaných textech: podíly 6 až 92 %, průměr 35 %, pod 5 % žádný z 12 (v obou výpisech). Rychlý počet mimo výpis na 24 zamíchaných textech a 400 kolech dal pro oba vztahy se stavem průměr 46 až 50 % a pod 5 % 0 až 2 z 24. Rodina tedy skutečnou řadu sama od sebe nezvýhodňuje.

## Rukopis

Políček (vztah × část rodiny × text): 1 050. Pod 5 % jich má skutečné kolo 61 / 59; zamíchaná kola v průměru 51,4 / 50,8 (nejvíc 108 / 97); stejně nebo víc než skutečné kolo jich má 25,5 % zamíchaných kol. Řádků tabulky je 35 a pod 5 % je jich 1 / 2, náhodou by jich bylo asi 1,8.

Řádky švu a tři nejvzácnější (šest čísel v políčku je šest podob textu: jak je psán / očištěný / opatrný řez / volný řez / samostatná slova / bucket; první výpis):

| vztah | část rodiny | ruce 1, 2 a 3 | ruka 1 | ruka 2 | ruka 3 | ruka 5 | průměr řádku | zamíchaná kola s průměrem stejným nebo menším |
|---|---|---|---|---|---|---|---|---|
| šev | krok po prstenci | 20 / 20 / 48 / 89 / 52 / 22 | 2 / 3 / 18 / 32 / 2 / 1 | 55 / 56 / 73 / 83 / 67 / 56 | 52 / 50 / 74 / 84 / 68 / 54 | 16 / 24 / 80 / 46 / 87 / 73 | 47 % | 44,0 % |
| šev | dva prstence, jeden pootočený | 95 / 96 / 96 / 72 / 100 / 100 | 74 / 37 / 55 / 41 / 96 / 88 | 62 / 64 / 99 / 94 / 99 / 94 | 66 / 51 / 78 / 62 / 62 / 100 | 100 / 100 / 18 / 5 / 100 / 100 | 77 % | 96,5 % |
| šev | dva prstence, jak jsou nakreslené | 36 / 38 / 27 / 31 / 23 / 36 | 68 / 70 / 72 / 76 / 66 / 73 | 35 / 36 / 24 / 24 / 22 / 32 | 42 / 43 / 36 / 42 / 31 / 50 | 42 / 33 / 21 / 27 / 32 / 44 | 41 % | 36,5 % |
| stav poslední znak slova o dvě zpět; šev čtený přes něj | po místech | 56 / 72 / 12 / 6 / 0 / 4 | 22 / 33 / 9 / 22 / 2 / 0 | 56 / 20 / 95 / 52 / 88 / 8 | 33 / 40 / 0 / 2 / 1 / 25 | 7 / 8 / 2 / 18 / 2 / 5 | 23 % | méně než 0,5 % |
| první znak řádku → poslední znak slova | dva prstence, jeden pootočený | 28 / 40 / 44 / 54 / 24 / 32 | 77 / 64 / 27 / 74 / 72 / 48 | 70 / 2 / 10 / 16 / 10 / 1 | 66 / 51 / 10 / 41 / 46 / 100 | 4 / 36 / 32 / 4 / 6 / 3 | 36 % | 9,0 % |
| zarovnání, které vydrží | po úhlech | 18 / 26 / 4 / 8 / 16 / 66 | 42 / 54 / 47 / 44 / 24 / 72 | 17 / 27 / 9 / 15 / 43 / 75 | 32 / 30 / 5 / 14 / 16 / 33 | 46 / 60 / 15 / 28 / 7 / 64 | 32 % | 11,5 % |

Zbylých 29 řádků je ve výpisech; v prvním výpisu žádný nemá poslední sloupec pod 12 %. V druhém (přísnější nula) má řádek „první znak řádku → začátek slova; dva prstence, jak jsou nakreslené“ 3,0 % (v prvním 12,0 %); krát 35 řádků to nic není.

- **Šev jako pootočení dvou prstenců: nic** (průměr 77 %, tedy spíš hůř než zamíchané kolo; tady ale kontrola vidí až pravidlo ve 37 % slov).
- **Šev jako krok po prstenci: přes všechny ruce nic** (44 %), u ruky 1 stopa, viz níž.
- **Doslovné znění RemoteFox („zarovnání, které vydrží“): nic** (15,5 a 11,5 % u obou částí; kontrola by viděla pravidlo v 1,6 % slov).
- **První znak řádku jako stav: nic** (12 až 65 % u čtyř řádků).

### Stopa 1: stav o dvě slova zpět, čtení po místech řady

Doměření s 2 000 koly. Podíl zamíchaných kol s nejlepším pravidlem aspoň tak dobrým (první výpis):

| ruce | jak je psán | očištěný | opatrný řez | volný řez | samostatná slova | bucket | průměr šesti podob | zamíchaná kola s průměrem stejným nebo menším (obě nuly) |
|---|---|---|---|---|---|---|---|---|
| 1, 2 a 3 | 55,20 % | 70,45 % | 11,65 % | 5,25 % | 0,50 % | 5,35 % | 24,7 % | 14,60 / 13,50 % |
| 1 | 26,90 % | 34,45 % | 8,85 % | 19,85 % | 3,25 % | 1,10 % | 15,7 % | 3,70 / 5,00 % |
| 2 | 52,15 % | 17,15 % | 92,35 % | 49,90 % | 84,75 % | 5,25 % | 50,3 % | 49,30 / 49,80 % |
| 3 | 31,05 % | 36,80 % | 0,15 % | 0,55 % | 0,45 % | 28,00 % | 16,2 % | 4,10 / 4,10 % |
| 5 | 7,15 % | 8,05 % | 0,90 % | 16,75 % | 2,10 % | 3,90 % | 6,5 % | 0,55 / 1,20 % |

| které texty | průměr | zamíchaná kola s průměrem stejným nebo menším | krát 35 řádků |
|---|---|---|---|
| všech 30 | 22,7 / 22,8 % | 0,10 % (2 z 2 000) / 0,15 % (3 z 2 000) | 3,5 / 5,3 % |
| ruce 1, 2, 3 a 5 zvlášť (bez sjednocení) | 22,2 / 22,4 % | 0 z 2 000 / 0,10 % (2 z 2 000) | pod 1,8 / 3,5 % |
| ruce 1, 2 a 3 zvlášť | 27,4 / 27,7 % | 1,55 % (31 z 2 000) / 1,85 % (37 z 2 000) | 54 / 65 % |

- **Co pravidlo říká.** Tvar je skoro všude týž: místo výstupu v řadě = místo posledního znaku předchozího slova − místo posledního znaku slova o dvě zpět + stálý posun. Tedy „o kolik míst řady se liší konce dvou posledních slov, o tolik od pevného místa leží začátek dalšího“.
- **Posun je v každé ruce jiný.** Ruce dohromady +2 ve všech šesti podobách; ruka 3 +2 ve třech podobách po řezu (v textu, jak je psán, a v očištěném vyhrává tvar se součtem, +5); ruka 1 +13, +13, +15, (součet +4), +15, +7; ruka 2 +11, +11, +10, +10, +10; ruka 5 +8 ve čtyřech podobách. Jedna pomůcka s jedním pravidlem by dala týž posun. Dá se to číst i jako nastavení, které se mezi rukama (oddíly) liší; to je ale výklad vymyšlený nad výsledkem.
- **Příklad, ruka 3, opatrný řez, posun +2:** zásahů 396, čekaných 315,6 (5,0 odchylky; totéž pravidlo s výstupy rozdanými znovu v textu: méně než 0,05 %). Chytá `y l` → `k` (205 proti 166,5), `r l` → `o` (62 proti 51,5), `y y` → `d` (58 proti 48,0), `l l` → `d` (28 proti 20,9). Jsou to malé přebytky, dohromady 80 zásahů na 9 497 švech.
- **Je to hlavně v podobách po řezu** (ruka 3: 0,15 / 0,55 / 0,45 % po řezech proti 31 a 37 % v textu, jak je psán, a očištěném). To sedí na I36: po řezu slitých slov říká konec slova o slovo zpět něco o dalším slově, a to v obou směrech, protože kus odříznutý od slova zůstává svázaný se sousedy. Vazbu v textu tedy nejspíš dělá řez; otevřené zůstává jen to, proč na ni pořadí řady sedí líp než zamíchané.
- **Stojí hodně na ruce 5** (646 švů): bez ní zbude 1,55 / 1,85 %, což 35 řádků neunese.

### Stopa 2: čtvrtý prstenec ob jedno místo a šev ruky 1

| ruce | jak je psán | očištěný | opatrný řez | volný řez | samostatná slova | bucket | průměr šesti podob | zamíchaná kola s průměrem stejným nebo menším (obě nuly) |
|---|---|---|---|---|---|---|---|---|
| 1, 2 a 3 | 20,60 % | 20,80 % | 50,65 % | 87,95 % | 50,30 % | 21,20 % | 41,9 % | 37,05 / 35,85 % |
| 1 | 1,20 % | 2,25 % | 11,50 % | 27,95 % | 0,95 % | 0,50 % | 7,4 % | 1,65 / 2,40 % |
| 2 | 56,65 % | 57,45 % | 74,95 % | 79,40 % | 68,00 % | 56,60 % | 65,5 % | 69,05 / 71,10 % |
| 3 | 54,10 % | 52,50 % | 73,50 % | 81,30 % | 67,15 % | 55,25 % | 64,0 % | 68,65 / 68,30 % |
| 5 | 13,55 % | 22,90 % | 81,55 % | 47,55 % | 89,00 % | 70,90 % | 54,2 % | 54,50 / 53,55 % |

Nejlepší pravidlo je u ruky 1 ve všech šesti podobách „4. prstenec, krok +2“ (výstup je položka o dvě místa dál po směru hodin). Totéž pravidlo vyhrává u rukou dohromady (čtyři podoby ze šesti), u ruky 3 (tři) a u ruky 5 (dvě); u ruky 2 vyhrává krok +1.

| ruka, jak je psán | zásahů | čekaných | odchylek | co pravidlo chytá (viděno, čekáno) |
|---|---|---|---|---|
| 1, krok +2 | 908 | 582,8 | 14,4 | `l` → `d` 335, 225,2; `y` → `k` 215, 120,1; `y` → `t` 105, 54,2; `o` → `l` 39, 5,3; `r` → `a` 57, 27,1; `s` → `o` 87, 60,6 |
| 2, krok +1 | 1 361 | 994,5 | 12,9 | `r` → `a` 244, 82,5; `y` → `l` 298, 194,9; `y` → `d` 369, 295,5; `l` → `k` 94, 31,1 |
| 3, krok +2 | 756 | 443,0 | 15,9 | `r` → `a` 355, 121,0; `o` → `l` 86, 21,0; `y` → `t` 66, 45,5; `l` → `d` 57, 41,3 |

- **Na prstenci to stojí takhle:** `y l k` a `y dar teodar` (po `y` o dvě dál `k` a slovo na `t`), `l s d`, `r 171 ar` a `r a t`, `o v l`, `s l o` přes začátek prstence. Obě `y` čtvrtého prstence mají o dvě místa dál vysoký znak; „vysoký znak po `-y`“ je známé pravidlo švu (D18) a u ruky 1 se píše bez `qo-`.
- **Odchylky jsou velké u všech rukou** (12,9 až 15,9), protože šev je silný a nějaký krok ho zčásti chytí vždy; rozhoduje jen srovnání se zamíchaným kolem, a to vyčnívá jen u ruky 1.
- **Síla:** 1,65 / 2,40 % pro jednu ruku z pěti skupin a jeden řádek z 35, vybrané po prohlédnutí. Kdyby otázka „šev × krok × ruka, která kolo psala“ byla řečená předem, stálo by to číslo samo; řečená nebyla (moje předpověď byla „nic“).

### Kolo samo: stojí znak proti témuž znaku jiného prstence?

Bez textu. Jednotlivé znaky čtvrtého prstence, které mají nad svým středem týž znak řady, jak je nakresleno: 4 z 28 (`l`, `r`, `y`, `d`); s položkami rozdanými znovu 1,5, stejně nebo víc v 5,4 %. Při nejlepším pootočení (174°) 5, což zamíchaný prstenec dá v 91,8 %. Ostatní dvojice prstenců nic (0 až 1 shoda, jak je nakresleno). Prstence tedy nejsou nakreslené ani pootočené tak, aby stejné znaky stály proti sobě.

## Listy se sloupcem znaků: f66r a f49v

Znak před řádkem jako vstup (→ první slovo řádku nebo slova řádku) nebo jako stav. Dvě nuly: zamíchaná kola, a znaky sloupce rozdané znovu mezi řádky (300krát, na každém rozdání celé hledání). Řádků tabulky je 56; pod 5 % jsou proti zamíchaným kolům 3 / 3 a proti rozdaným znakům 1 / 2, náhodou by jich bylo asi 2,8.

| list a co se čte | vztah | část rodiny | míst | nejlepší pravidlo | zamíchaná kola stejně nebo líp | znaky rozdané znovu stejně nebo líp |
|---|---|---|---|---|---|---|
| f66r, slova řádku | znak sloupce → poslední znak slova | dva prstence, jeden pootočený | 234 | vstup 4. prstenec, výstup 3. prstenec pootočený o 298° | 4,5 / 4,0 % | 9,7 / 8,0 % |
| f49v, slova řádku | stav znak sloupce; první znak slova → jeho poslední znak | po místech | 110 | řada: místo čteného znaku − místo stavu + 2 | 1,5 / 3,5 % | 1,3 / 0,3 % |
| f49v, první slovo řádku | znak sloupce → začátek slova | krok po prstenci | 26 | 4. prstenec, krok +20 | 3,5 / 4,5 % | 7,7 / 4,7 % |

- **Na listech nic nad náhodu.** Znak před řádkem neříká přes kolo, čím řádek začíná, ani jak začínají jeho slova (první slovo řádku: 32 a 26 míst, všechny řádky s oběma nulami nad 5 % kromě jednoho).
- Na f49v vyšlo jako nejlepší totéž pravidlo jako ve stopě 1 („místo čteného znaku − místo stavu + 2“), u jiného vztahu. Rodina má 104 pravidel; zapisuji to jako shodu, o kterou se nic neopírá.

**Sloupec slov f66r na čtvrtém prstenci** (slovo leží na položce, na kterou vyšlo v I70; znaky sloupce patří ke slovu, vedle kterého stojí):

| zkouška | vyšlo | při novém rozdání | stejně nebo víc |
|---|---|---|---|
| jedno pootočení řady, při kterém znaky sloupce stojí proti položkám svých slov (360 pootočení) | 5 z 34 znaků při 208° | 5,7 | 96,3 / 96,0 % |
| řada natočená tak, aby znak stál proti položce svého slova; výstup pod pevným ukazatelem (180 poloh, tři výstupy, 32 řádků) | 9 zásahů | 9,9 | 93,8 % |
| „nastav kolo tak, aby dva znaky vedle slova stály proti sobě“; pak znak řady proti položce slova | 7 slov ze 14 | 4,21 / 4,17 | 3,6 / 2,5 % |

Sedm slov poslední zkoušky: `rary` (znaky `y o`), `dary` (`f 169`), `fary` (`y o`), `qotesy` (`d s f`), `ykaly` (`c 172`), `doly` (`x t`), `qokal` (`r t`). Je to jediné místo, kde vyšlo čtení RemoteFox přímo; tři zkoušky v oddílu, čtrnáct slov, a první dva znaky skupiny dávají přes opakované znaky řady několik možných natočení naráz.

## Čím se to liší od I43 a I36

- **I43** (šev jako jedno rozdělení začátků posunuté po kruhu) se ptalo bez znalosti pořadí: jsou začátky po každém konci stejně nerovné? Nejsou, a čistý posun celé tabulky tím padl spolehlivě. Mez toho testu byla „kolo, kde se posouvá jen část začátků, nevidí“. Tady je pořadí vzaté z kola a pravidlo nemusí řídit celé rozdělení, stačí část slov. Výsledek I43 neodporuje a tu mez zčásti zavírá: krok po skutečné řadě nebo čtvrtém prstenci není v textu ani u 7 až 13 % slov (s výhradou ruky 1 a čtvrtého prstence). Pro dva prstence pootočené proti sobě je mez pořád otevřená pod 37 % slov.
- **I36** (tabulka otáčená posledním znakem předchozího slova) měřilo abstraktní tabulku: co říká konec slova o dvě zpět o celém dalším slově, když je slovo mezi nimi známé. U rukou 2 a 3 nic, u ruky 1 nerozhodnuto, po řezech roste v obou směrech. Tady je týž stav (třetí vztah se stavem), ale výstup je jen první znak, podmínka je jen poslední znak slova mezi nimi (ne celé slovo) a čte se přes pořadí řady. Stopa 1 leží přesně tam, kde I36 vidělo růst po řezu, a u ruky 2 není nic; neodporuje si to. Stopa 1 může být táž vazba po řezu, kterou I36 odečítalo podmínkou na celé slovo; to rozhodne až přepočet s celým slovem v podmínce.

## Předpověď

Před prvním během (docstring skriptu): nic; skutečné pořadí prstenců šev nechytí líp než zamíchané, v žádném vztahu a žádné podobě textu; zasazená pravidla se najdou od pětiny míst výš a pojmenují se správně.

Vyšlo: v celku ano (61 vzácných políček proti 51,4; 1 řádek z 35). Nevyšlo ve dvou věcech: jeden řádek vyčnívá na úrovni 0,10 až 0,15 % (stopa 1), a kontrola dopadla jinak, než jsem čekala, na obě strany: pravidla se stavem a krok po řadě hledání najde dřív (od 1,4 a 7 % slov), dva prstence proti sobě až od 37 % slov.

## Meze

- **Kolo je jedno.** Nula jsou jeho zamíchání; půlení textu tu nepomáhá, protože náhodná shoda pořadí se švem se na druhé půlce textu zopakuje.
- **Hledalo se hodně:** 22 594 pravidel krát vztahů, 35 řádků, 1 050 políček, 56 řádků na listech, 3 zkoušky sloupce slov, 6 dvojic prstenců bez textu. Stopy 1 a 2 jsou vybrané po prohlédnutí. Řez „bez sjednocení rukou“ a „bez ruky 5“ u stopy 1 jsem přidala až po prvním výsledku.
- **Šest podob textu není šest nezávislých měření** a texty „ruce 1, 2 a 3“ jsou sjednocení tří jiných sloupců.
- **Dva prstence proti sobě:** záporný výsledek je slabý (viz kontrola). Pootočení po 2°; „proti“ je buňka, do které padne střed znaku.
- **Čtení kola** je jedno (RemoteFox); druhá čtení přepisu pro čtvrtý prstenec, která měnila výsledek I70, jsem nezkoušela. Stopa 2 stojí celá na čtvrtém prstenci.
- **Vstup jen jednotlivé znaky.** Slovo prstence jako vstup (svým posledním znakem) se nezkoušelo.
- **Stav jen jeden znak** (první znak řádku, poslední znak slova o dvě zpět, znak sloupce). Podmínka u pravidel se stavem je poslední znak předchozího slova, ne celé slovo.
- **Míra** je zjednodušená (rozptyl počítaný po vstupech, bez stránek); proti skutečnému rozdávání sedí na pár desetin odchylky a na obou stranách srovnání je táž.
- Ruka 5 má 646 švů. f49v 26 řádků, f66r 32.
- Bez recenze.

## Co bych zkoušela dál

1. **Stopa 1 s celým slovem v podmínce** (jako I36): jestli po odečtení toho, co o začátku říká celé předchozí slovo, na pořadí řady ještě něco zbude. A jestli je posun uvnitř ruky stálý po stránkách a arších, nebo se mění (pak by to bylo nastavení, a šlo by ho hledat jako v I50 až I52).
2. **Stopa 2 řečená předem na jiném textu:** popisky a kruhy ruky 1 a ruky 4, které v hledání nebyly, a druhá čtení čtvrtého prstence. Pravidlo je teď pevné („o dvě místa dál“), takže zkouška nemá žádné hledání.
3. **Dva prstence proti sobě s menší rodinou:** jen řada a čtvrtý prstenec (360 pravidel místo 2 160), aby test viděl pravidlo pod 37 % slov.
4. **Sloupec slov f66r:** zkouška „dva znaky proti sobě“ s druhými čteními znaků sloupce (169 jako 170, 195 jako 172) a s pořadím znaků ve skupině pevným, ne v obou směrech.

## Soubory

`scripts/archive/wheel_rotation_search.py`, `data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt` (znaky rozdané mezi všechna místa prstence), `data/results/2026-10-08_wheel_rotation_search_within/wheel_rotation_search_within_run.txt` (přepínač `--within`: jen mezi místa téhož druhu). Každý běh trvá asi šest minut, bez `Pool`.
