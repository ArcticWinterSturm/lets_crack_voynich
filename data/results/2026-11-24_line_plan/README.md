# 2026-11-24 line_plan

```toml
jmeno = "line_plan"
datum = 2026-11-24
co = "Řádek jako plánovaná jednotka (zeď P5; I95, I321, A32, A33): drift tříd slov po řádku podle absolutní a poměrné polohy, znak navíc před prvním slovem a `-m` posledního slova, a volba `o` / `y` / `qo` / nic před vysokým znakem (doplněk koordinátorky po joint_spaces, oddíl 6)"
otazka = "Drží drift tříd (I95) absolutní polohu slova, nebo poměrnou k délce řádku (pisatel znal délku předem)? Které znaky jsou „navíc“ na prvním slově řádku, jsou to znaky řady a shodují se se sloupcem f66r? Kolik volby na první pozici slova zbude po poloze v řádku a konci předchozího slova?"
mira = "(a) vnitřní slova kusů řádků (bez prvního a posledního, jako I95), skóre E 0 / EA 0,5 / A 1 a podíl `t` mezi slovy s `k`/`t`; sklon na slovo uvnitř řádků téže délky, sloučený přes krátké a přes dlouhé řádky, poměr krátké / dlouhé: 1 = absolutní poloha, ~1,6 = poměrná. (b) slovo = jednotka + typ aspoň 3× častější a aspoň 5×; podíly podle polohy; znaky navíc proti sloupci f66r (celková variační vzdálenost). (c) volba: H(volba | vysoký znak), zisk okolí po odečtení nuly"
nula = "(a) vnitřní slova kusu zamíchaná (200 losů); (b) znaky navíc vnitřních slov losované stejně početně; (c) volby rozdané mezi slova se stejným základním okolím (50 losů)"
kontrola = "(a) zasazený drift po absolutní a po poměrné poloze (100 losů): na ZL pásma 0,81 až 1,19 a 1,25 až 1,85 se oddělí, na jeho stránkách ne; (c) volba daná polohou: zbude 0,013 bitu (ZL), volný bit: zbude 1,001; latina na řádcích ZL, ZL se slovy zamíchanými v kusu, řádky zalomené jinde: drift 0 (z −0,6 až +0,9), `-m` 0,03 všude"
skript = "workbench/b0/2026-11-24_meze/meze_line_plan.py, meze_choice_slot.py, meze_e_run.py"
commit = "viz git log"
verdikt = "zčásti: drift tříd E→A jde po absolutní poloze (počítá slova), drift `k`→`t` po poměrné (délka řádku známá předem); znaky navíc na začátku řádku jsou z 72 % znaky řady a sloupci f66r bližší než znaky navíc uvnitř, ale ne totožné; volba před `k`/`t` nese po poloze a konci předchozího slova ještě 0,99 z 1,13 bitu (platí, kontroly prošly)"
vysledek = "ZL: poměr sklonů krátké / dlouhé třída 1,19 (abs pásmo 0,81 až 1,19, rel 1,25 až 1,85), s lavicemi 1,15, `t` 2,05 (rel 1,18 až 2,07); jeho stránky bez síly (pásma se kryjí); znak navíc + běžnější slovo první slovo 0,380, uvnitř 0,180 (jeho stránky 0,159 / 0,071); `-m` poslední 0,157, jinde 0,009 (jeho 0,239 / 0,014 až 0,030); volba zbude 0,988 bitu (88 %), stránka +0,090, zbytek slova +0,045, ruka +0,038, první řádek odstavce +0,019; běh `e` 2+ za `k`/`t` klesá po řádku bez prvního slova ZL −0,102 (z −9,7), B −0,115 (z −8,6), A −0,060 (z −4,0), první slovo zvláštní není (ZL −0,021 proti nule −0,028)"
fakta = ["I388"]
soubory = ["line_plan_run.txt", "choice_slot_run.txt", "e_run_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree meze_1124), 24. 11. 2026"
```

**Otázka.** Zeď P5 z inventury agentky kola: „řádek je jen zalomení“ nikdo netestoval. I95 (⚠): třídy slov po čtvrtinách kola jdou po řádku dopředu, podíl A od prvního vnitřního slova k předposlednímu 33 → 52 %. Naivní agentka nad ZL: 33 % prvních slov je „jeden znak navíc + mnohem běžnější slovo“ (jinde ~10 %), poslední slovo končí `m` v 15,6 % proti 0,9 %.

**Texty.** Jeho čtyři stránky (`f49v`, `f58r`, `f66r`, `f85r1`, jeho čtení) a ZL (všechny stránky, text odstavců), jednotky kanonu, kanonické čtení slova; kus řádku = řádek nebo jeho kus na jedné straně kresby (A35).

**(a) Drift po řádku.** Sklon skóre na slovo uvnitř řádků téže délky. Řádky do mediánu délky jsou krátké, nad ním dlouhé: ZL krátké 5 až 10 slov, dlouhé 11 až 26.

| text, proměnná | drift (z proti nule) | sklon krátké / dlouhé | poměr | zasazené abs [10.–90. percentil] | zasazené rel |
|---|---|---|---|---|---|
| ZL, třída | +0,200 (+13,8) | +0,0222 / +0,0188 | 1,19 | 1,01 [0,81 1,19] | 1,58 [1,25 1,85] |
| ZL, třída s lavicemi jako `e` | +0,181 (+15,6) | +0,0198 / +0,0173 | 1,15 | 1,00 [0,85 1,18] | 1,56 [1,27 1,91] |
| ZL, `t` mezi `k`/`t` | +0,186 (+11,0) | +0,0275 / +0,0134 | 2,05 | 1,00 [0,76 1,27] | 1,60 [1,18 2,07] |
| jeho stránky, třída | +0,225 (+3,1) | +0,0185 / +0,0326 | 0,57 | 1,08 [0,39 2,08] | 0,99 [0,22 3,23] |
| jeho stránky, `t` | −0,002 (−0,1) | | | | |

Rozsahy v hranatých závorkách jsou rozpětí 100 zasazených losů, ne výběr. Kontroly: ZL se slovy zamíchanými v kusu drift −0,009 / −0,006 / −0,027; řádky zalomené jinde −0,001 / +0,009 / +0,008; latina na řádcích ZL +0,011 / +0,011 / −0,002.

Podíl A na ZL podle polohy (třída, vnitřní slova 1 až 7+): krátké řádky 0,37 0,41 0,43 0,45 0,45 0,45 0,49, dlouhé 0,35 0,41 0,42 0,46 0,45 0,48 0,51. Křivky se kryjí po absolutní poloze. U `t` se kryjí po poměrné: krátké 0,27 0,30 0,32 0,32 0,39 0,41 0,43, dlouhé 0,26 0,30 0,31 0,35 0,36 0,38 0,41.

**(b) První a poslední slovo.**

- „Znak navíc + aspoň 3× běžnější slovo“: ZL první slovo 0,380, druhé 0,180, vnitřní 0,180, poslední 0,244. Jeho stránky 0,159 / 0,075 / 0,071 / 0,080. Řádky zalomené jinde: ZL 0,237 / 0,209 (vnitřní), jeho 0,117 / 0,087.
- Znaky navíc na prvním slově, ZL (1 857): `s` 323, `d` 309, `y` 288, `t` 266, `p` 218, `o` 119, `sh` 67, `k` 58, `l` 53, `ch` 52, `q` 33, `f` 18. Uvnitř řádku (3 806): `ch` 573, `l` 454, `k` 422, `sh` 298, `o` 268, `d` 264, `t` 252, `q` 221.
- Znaky řady jsou na prvním slově z 0,72, uvnitř z 0,56; první jednotky vnitřních slov z 0,47.
- Vzdálenost znaků navíc od sloupce f66r (`o` 5, `y` 4, `d` 4, `f` 4, `x` 3, `s` 2, `sh` 2, `t` 2, …): první slovo 0,474, znaky navíc vnitřních slov losované stejně početně 0,572 ± 0,010 (z −10,0). Na řádcích zalomených jinde jen z −0,6.
- Jeho stránky (23 znaků navíc): `o` 4, `d` 3, `p` 3, `sh` 3, `y` 3; vzdálenost 0,398 proti vnitřním 0,711 ± 0,061 (z −5,1).
- Ukázky z jeho stránek: `ochor` = `o` + `chor`, `dchol` = `d` + `chol`, `pdaiin` = `p` + `daiin`, `shdy` = `sh` + `dy`; řádek `f58r.4` začíná `dshor` (`d` + `shor`).
- `-m` (EVA `m` nebo `g`) na posledním slově: ZL 0,157, jinde 0,008 až 0,010; jeho stránky 0,239, jinde 0,014 až 0,030. Zamíchané a jinak zalomené řádky 0,03 všude, latina 0,14 všude. Řádky jeho stránek: `f49v.24` `ochokeey ckhey daiin dain chokam`, `f58r.5` `qor dchairam otar … ytalar cham`, `f58r.4` `dshor sholar … dal sholalaim`.

**(c) Volba `o` / `y` / `qo` / nic před `k`, `t`, `ch`, `sh`** (`choice_slot_run.txt`; ZL 20 331 slov, jeho stránky 684).

- Před `ch` a `sh` je uvnitř řádku volba skoro vždy „nic“ (0,99). `y` stojí jen na prvním slově: před `ch` 0,38, před `sh` 0,21. Tam je to znak navíc z (b).
- Před `k` a `t` je to opravdová volba všude. Uvnitř řádku před `k`: nic 0,18, `o` 0,30, `y` 0,06, `qo` 0,47. Na prvním slově před `t`: nic 0,48.
- Měření: H(volba) 1,664, při daném vysokém znaku 1,128 bitu. Zisk nad vysokým znakem: konec předchozího slova +0,139, stránka +0,093, poloha +0,071, zbytek slova +0,044, ruka +0,025, první řádek odstavce +0,007. Poloha a konec dohromady +0,140, **zbude 0,988 bitu (88 %)**. Nad tím přidá stránka +0,090, zbytek +0,045, ruka +0,038, odstavec +0,019.
- Jeho stránky: zbude 0,902 z 1,027.
- Kontroly: volba daná polohou zbude 0,013 (jeho stránky 0,161, malý vzorek); volný bit zbude 1,001 (0,986), zisky okolí 0.
- Proti sloupci: `y` / (`o` + `y`) na prvním slově 0,59, uvnitř 0,16, ve sloupci 0,44 (4 `y`, 5 `o` z 34 znaků). První jednotka prvních slov ZL (`d` 768, `o` 739, `y` 718, `q` 554, `s` 497, `t` 394, `p` 377) má od sloupce vzdálenost 0,393 proti 0,600 ± 0,005 u vnitřních slov (z −37,9). Nahoře `d o y` jako ve sloupci, ale `q` a `s` navíc, `f` (místo 9, jako `p`) a `x` chybí.

**(d) Délka běhu `e` za `k`/`t` po řádku** (doplněk koordinátorky po `2026-11-24_run_length`; `e_run_run.txt`, předpověď vypsaná před čísly). Slovo s `k` nebo `t`, běh = počet `e` hned za prvním z nich, y = běh 2 a víc.

- **Předpověď nevyšla.** Čekala jsem zvláštní první slovo a rovný zbytek. Vyšel opak.
- **První slovo zvláštní není.** První minus vnitřní: ZL −0,021 proti zamíchaným −0,028 ± 0,008 (z +0,8); B +0,029 (z +2,5); A −0,029 (z −0,4); jeho stránky −0,004.
- **Běh klesá po řádku plynule.** Sklon bez prvního slova na poměrné poloze: ZL −0,102 (zamíchané −0,001 ± 0,010, z −9,7), B −0,115 (z −8,6), A −0,060 (z −4,0), jeho stránky −0,083 (z −1,8). Řádky zalomené jinde: ZL −0,014 (z −1,5), B −0,006, A −0,009.
- **Nejvyšší je druhé slovo.** Podíl běhu 2+ podle polohy 1 až 8+, ZL: 0,18 0,22 0,20 0,19 0,17 0,19 0,19 0,18. B: 0,26 0,27 0,25 0,23 0,20 0,23 0,22 0,18. Jeho stránky: 0,09 0,21 0,07 0,08 …
- **Hodiny:** B poměr sklonů 1,01, tedy absolutní (zasazené abs 0,81 až 1,20, rel 1,14 až 1,78). ZL 1,25, na hraně (abs 0,82 až 1,16, rel 1,17 až 1,88). A 5,05, nad poměrným pásmem (1,49 až 3,60), malý vzorek.
- **Sloupec f66r: nic.** Jen 10 prvních slov řádku má `k`/`t`. Běh 2 mají jen `f66r.54` `qokeeody` (znak `y`) a `f66r.55` `ykeeody` (`d`), ostatních osm 0. Eta² 0,688 proti znakům rozdaným znovu 0,663 ± 0,227 (stejně nebo víc v 0,45 z 2 000). Párování je geometrické pořadí (znak ř. k ↔ `f66r.(49+k)`), párování po `colops` nezkoušeno.
- **Rozpor s doplňkovou sondou** větve `znak_1124` (B +0,146 na prvním slově): tady je v kanonických jednotkách B +0,029. Nevím, čím se liší (dělení slova, znak navíc ubraný, jiné `e`); otevřené.
- **Výklad agentky:** pokles běhu `e` po řádku je nejspíš týž drift jako E→A v (a), protože méně `e` znamená víc slov třídy A, a v B jde stejně po absolutní poloze. Zkouška: zmizí pokles běhu při dané třídě slova?

**Meze.** Volba (c) neřeší lavice `cth`/`ckh` ani jiné předpony (`d`, `s`, `l`); zisky okolí jsou po jednom, ne všechna naráz (zisk zbytku slova má malou sílu, typů je mnoho). Jeho čtyři stránky na (a) sílu nemají. Pravidlo „znak navíc“ (3×, aspoň 5) je agentky.

**Nová hypotéza z anomálie.** Dva drifty jdou na různé hodiny. Třída E→A se řídí počtem slov od začátku řádku, jako krok kola o pevný kus za každé slovo s návratem na začátku řádku. `k`→`t` se řídí podílem napsaného řádku, jako by byl řádek předem rozvržený a volba `k`/`t` se přepnula podle toho, kolik řádku zbývá. Druhá věc: před `k`/`t` vstupuje do slova ~1 bit na pozici, kterou nevysvětlí poloha ani konec předchozího slova. Je to kandidát na místo, kde nese informaci první krok čtení. Zkouška: nese volba před `k`/`t` totéž co třída E/A téhož slova (vzájemná informace při dané poloze)? A přepíná se `k`/`t` uvnitř řádku jednou (schod), nebo plynule?

**Soubory.** `line_plan_run.txt`, `choice_slot_run.txt`, `e_run_run.txt`.
