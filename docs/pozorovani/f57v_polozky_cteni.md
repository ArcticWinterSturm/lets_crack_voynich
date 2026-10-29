# f57v: co říkají položky „značky + slovo“

> !! **Krátce.** Položky „jeden až tři jednotlivé znaky a za nimi slovo“ jsem prošla všechny (20 podle skenu, 15 podle přepisu) s 32 pravidly a každé jsem porovnala s kontrolou. Slovo za značkami ze značek složené není a značky ho neurčují: žádné pravidlo typu „začíná, končí, obsahuje, dá se slepit“ nevyšlo líp než náhoda. Vyšly tři jiné věci. Značky stojí před dlouhými slovy (4,85 znaku proti 3,73 u ostatních slov prstenců; náhodou v 0,10 % případů). Skupina značek končí stejným znakem jako slovo **před** ní (3 ze 14, na f66r totéž 4 z 15, obě místa dohromady náhodou v 0,3 až 1,8 %); v běžném textu se tomu volný znak naopak vyhýbá. A jednotlivé znaky na f57v nejsou totéž co volné znaky jinde v rukopisu: ty jsou z poloviny odštípnutý začátek dalšího slova, tyhle ne. Klíč „značka → hodnota“ ani souřadnice v tabulce 17 × 17 z toho nevycházejí.

Stav 5. 10. 2026. Skript `scripts/archive/analysis/f57v_items.py`, výpis `data/results/2026-10-05_f57v_items/f57v_items_run.txt`. Otázka RemoteFox: „Tobě ten text nic neříká?“ a domněnka, že stránka je klíč (kolo a k němu ještě jedna permutace, střed jako návod). Tohle je čtení jedné čtenářky nad dvaceti položkami a pak počítání; kde je to dojem, píšu, že je to dojem. Úhly a dělení na kusy beru z `data/f57v_prstence.tsv` (měření skenu, `docs/pozorovani/f57v_kotouc.md`), nic jsem na skenu nově nečetla.

## Položky

Hranaté závorky jsou jednotlivé znaky. Úhel je od první značky po konec slova (0° nahoře, po směru hodin). „Jinde“ je, kolikrát slovo stojí v rukopisu mimo f57v. Části slova jsou začátek, jádro a koncovka podle `scripts/word_parts.py`.

| lokus | úhel | značky | slovo | slovo před značkami | jinde | začátek / jádro / koncovka | v přepisu |
|---|---|---|---|---|---|---|---|
| f57v.2 (1. prstenec) | 308° až 318° | `[v]` | `sal` | (začátek prstence) | 48 | `s` / – / `al` | ano, jako `saly` |
| f57v.2 | 319° až 331° | `[y]` | `soeos` | `sal` | 0 | `s` / `oeos` / – | ne (`sal,y`) |
| f57v.2 | 351° až 6° | `[o][d]` | `soefchees` | `okees` | 0 | `s` / `oefchees` / – | ano |
| f57v.2 | 6° až 21° | `[l][g]` | `sos` | `soefchees` | 4 | `s` / `os` / – | ne (`l,g`) |
| f57v.2 | 37° až 52° | `[f][o]` | `rkedam` | `defo` | 0 | – / `rked` / `am` | ano |
| f57v.2 | 55° až 67° | `[sh]` | `ofol` | `rkedam` | 0 | `o` / `f` / `ol` | ano |
| f57v.2 | 96° až 112° | `[s][y]` | `daiir` | `yty` | 24 | `d` / `aii` / `r` | ano |
| f57v.2 | 159° až 175° | `[a][r]` | `opaiin` | `pchchy` | 15 | `o` / `p` / `aiin` | ano |
| f57v.2 | 196° až 209° | `[v][r]` | `okeey` | `karody` | 183 | `o` / `k` / `eey` | ne (`v,r,okeey`) |
| f57v.2 | 248° až 268° | `[d][o][l]` | `shkeal` | `okal` | 0 | – / `shke` / `al` | ano |
| f57v.2 | 282° až 296° | `[o][k]` | `sher` | `das` | 0 | – / `she` / `r` | ano |
| f57v.2 | 298° až 306° | `[s]` | `aiin` | `sher` | 501 | – / – / `aiin` | ne (`s,aiin`) |
| f57v.4 (3. prstenec) | 356° až 20° | `[o][d]` | `okeeod` | `shes` | 0 | `o` / `keeod` / – | ano |
| f57v.4 | 22° až 46° | `[l][o]` | `lkeeol` | `okeeod` | 2 | – / `lkee` / `ol` | ano |
| f57v.4 | 91° až 120° | `[s][y]` | `chedaiin` | `aros` | 38 | – / `ched` / `aiin` | ano |
| f57v.4 | 124° až 142° | `[k]` | `eeety` | `chedaiin` | 0 | – / `eeet` / `y` | ano |
| f57v.4 | 147° až 169° | `[x]` | `deeodal` | `eeety` | 0 | `d` / `eeod` / `al` | ano |
| f57v.4 | 199° až 220° | `[ch']` | `kedar` | `tchor` | 3 | – / `ked` / `ar` | ano |
| f57v.4 | 233° až 253° | `[@172]` | `daiin` | `dal` | 847 | `d` / – / `aiin` | ano |
| f57v.4 | 292° až 315° | `[v]` | `daiin` | `daro` | 847 | `d` / – / `aiin` | ne (konec prstence, slovo je první slovo prstence) |

Počítám se dvěma sadami. **Sken** (20 položek) je každý běh jednotlivých znaků se slovem za ním tak, jak jsou kusy změřené na skenu. **Přepis** (15 položek) jsou jen položky, které odděluje sám přepis; první je v něm `[v] saly`. Kde se sady liší, uvádím obě čísla.

Čtvrtý prstenec (f57v.5) položky tohoto tvaru nemá: jsou v něm tři dlouhé běhy znaků a za každým krátké slovo (`[o][v][l][r][m] aiin`, `[d][@170][c][f][s][y][l][k][x][l][r][@171] ar`, `[o][r][a][t][l][s][d][y] dar`) a pak čtyři dlouhá slova za sebou. Beru ho zvlášť.

## Jak jsem to četla

Než jsem cokoli počítala, dívala jsem se na položky dlouho a zapsala si, co mě napadá. Všechno, co šlo říct jako pravidlo, je níž i s výsledkem; tady je, odkud se ta pravidla vzala.

**Slovo složené ze značek.** První, co se nabízí: značky jsou okraj slova (`[o][d] okeeod` začíná `o` a končí `d`). To už bylo spočítané a neplatí; u ostatních položek to nesedí vůbec (`[f][o] rkedam` nemá `f` ani `o`). Zkusila jsem slabší podoby: slovo značky aspoň obsahuje; značky a slovo psané dohromady dají slovo, které rukopis zná (`[sh] ofol` → `shofol`, to slovo opravdu stojí na f66r; `[s] aiin` → `saiin`); značky pozpátku (`[l][o] lkeeol` → `olkeeol`, a uprostřed stránky stojí `olkeedal`); značky jako obal (první před slovo, poslední za něj).

**Značky jako začátek odlomený od slova.** Několik slov za značkami začíná znakem, kterým slova rukopisu skoro nezačínají (`rkedam`, `lkeeol`, `eeety`, `kedar`), a nemá začátek (`sher`, `shkeal`, `chedaiin`). Jako by jim kus vpředu chyběl a stál zvlášť. V běžném textu to tak bývá: volný znak před slovem je často jeho odštípnutý začátek.

**Značky patří ke slovu před sebou.** Tohle jsem viděla až napotřetí: `defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`. Skupina značek končí stejně jako slovo, které stojí před ní; u `defo` opakuje oba poslední znaky. A to je přesně to slabé pozorování z f66r: slovo tam stojí vlevo od znaku, tedy při čtení před ním, a čtyřikrát z patnácti tím znakem končí (`rary`·`y`, `sals`·`s`, `salf`·`f`, `fary`·`y`). Pravidlo „slovo před značkou jí končí“ tedy na f57v nevymýšlím, přenáším ho z f66r a f57v je jeho nezávislá zkouška. Poctivě: směr jsem znala z f66r, ale že má rozhodovat poslední značka skupiny, jsem si vybrala až při pohledu na položky.

**Skupina značek jako malé slovo.** `[a][r]`, `[d][o][l]`, `[s][y]`, `[l][o]`, `[o][d]`, `[o][k]`: napsané dohromady jsou to krátká slova, která rukopis zná (`ar` 401krát, `dol` 109krát, `sy` 37krát). První značka bývá znak, kterým slova začínají (`o`, `s`, `d`, `a`), poslední znak, kterým končí (`d`, `y`, `r`, `l`). Mohla by to tedy být krátká slova psaná po písmenech, „hláskovaná“.

**Tabulka a souřadnice.** Dvě značky ze sedmnácti jako řádek a sloupec tabulky. S dvaceti položkami jde ověřit jen jedno: stejná značka na stejném místě by měla dát něco stejného na slově. Stejná dvojice se vrací dvakrát (`[o][d]` a `[s][y]`, pokaždé v prvním i třetím prstenci skoro nad sebou) a slova u ní jsou `soefchees` / `okeeod` a `daiir` / `chedaiin`. To druhé si podobné je (`daii` + jeden znak), to první ne.

**Řešený příklad.** Slovo, nastavení, výsledek: `okees [o][d] soefchees`, `okal [d][o][l] shkeal`, `okeeod [l][o] lkeeol`. Poslední dvojice vypadá jako úprava (z `okeeod` vyměň okraje a máš `lkeeol`), `okal` a `shkeal` mají společné `k…al`. Pak by slovo za značkami bylo pozměněnou kopií slova před nimi.

**Dva prstence jako dvě znění téhož.** Při procházení pásů jsem si všimla, že nad sebou nestojí jen značky `o d` a `s y`, ale i slova: `rkedam` v prvním prstenci (44° až 52°) a `dkedar` ve třetím (49° až 64°); po prvním slově za `o d` jde v prvním prstenci `[l][g]` a ve třetím `[l][o]`; `daiir` nad `chedaiin`. Jako by první a třetí prstenec byly dvě verze jednoho textu.

**Čtvrtý prstenec.** Řada sedmnácti čtená s krokem? Nebo značky z prvního a třetího prstence vypsané bez slov? Ve čtvrtém prstenci jde `s y l k x`, ve třetím `[s][y] chedaiin [k] eeety [x] deeodal`, tedy `s y k x` ve stejném pořadí.

**Která slova značky dostanou.** Jsou slova za značkami jiná než ostatní slova prstenců: vzácnější, delší, bez začátku?

**Jsou to vůbec zvláštní znaky?** V běžném textu je volných jednotlivých znaků 3 % a skoro všechny jsou `s`, `y`, `l`, `o`, `r`, `d`. Jestli značky na f57v berou ze stejné zásoby a chovají se stejně, je stránka jen místo, kde je jich hodně. Jestli ne, jsou něco jiného.

## Pravidla, počty, kontroly

Dvě kontroly pro pravidla nad položkami: **(a)** skupiny značek rozdané znovu mezi položky (slova zůstávají, 10 000krát), **(b)** každé slovo nahrazené náhodným slovem rukopisu o stejném počtu znaků (2 000krát). U každé je průměr a v závorce podíl běhů, kde vyšlo stejně nebo víc než ve skutečnosti. Čísla pro sadu „sken“ (20 položek); sada „přepis“ (15) je v posledním sloupci.

### Je slovo složené ze značek, nebo jimi určené?

| č. | pravidlo | sedí | kontrola (a) | kontrola (b) | přepis: sedí, (a), (b) |
|---|---|---|---|---|---|
| 1 | slovo začíná první značkou | 2 | 1,77 (54 %) | 1,21 (35 %) | 2; 41 %; 29 % |
| 2 | slovo končí poslední značkou | 2 | 1,09 (30 %) | 1,89 (62 %) | 2; 21 %; 38 % |
| 3 | slovo obsahuje všechny své značky | 2 | 1,60 (50 %) | 2,77 (83 %) | 2; 53 %; 69 % |
| 4 | slovo obsahuje aspoň jednu značku | 5 | 6,40 (88 %) | 8,37 (99 %) | 5; 76 %; 98 % |
| 5 | značky + slovo dohromady je slovo rukopisu | 2 | 1,55 (50 %) | 1,83 (61 %) | 1; 50 %; 75 % |
| 6 | značky pozpátku + slovo je slovo rukopisu | 2 | 2,10 (71 %) | 1,64 (53 %) | 1; 65 %; 68 % |
| 7 | první značka + slovo + poslední značka je slovo | 0 | 0,10 | 0,02 | 0 |
| 14 | počet značek a délka slova | korelace +0,24 | tak daleko od nuly ve 34 % | | +0,18; 64 % |
| 15 | stejná první značka → stejný první znak slova, stejná poslední → stejný poslední | 0 z 18 dvojic | 2,16 (100 %) | | 0 z 8; 0,79 |
| 16 | stejná skupina značek → podobné slovo | podobnost 0,33 (3 dvojice) | 0,20 (15 %) | | 0,38 (2 dvojice); 11 % |

**Nic z toho nevyšlo.** Všechna pravidla „slovo je ze značek“ sedí na dvě položky (`okeeod`, `lkeeol`, jednou `shkeal`), tolik co při rozdání značek znovu. Pravidlo 4 vychází dokonce pod kontrolou (5 proti 6,4 až 8,4): slovo za značkami své značky spíš **neobsahuje**. Stejná značka nedává stejný okraj slova ani jednou z osmnácti možných dvojic. Meze: tabulku, kde značky určují vnitřek slova nebo celé slovo bez viditelné podoby, z dvaceti položek poznat nejde; vylučuji jen čtení, kde je vztah vidět na znacích.

### Patří značky ke slovu před sebou?

| č. | pravidlo | sedí (sken, z 19) | kontrola (a) | kontrola (b) | přepis (ze 14): sedí, (a), (b) |
|---|---|---|---|---|---|
| 8 | slovo před značkami končí některou z nich | 4 | 2,76 (28 %) | 1,87 (9,7 %) | 4; 1,87 (7,6 %); 1,33 (2,1 %) |
| 9 | slovo před značkami končí poslední značkou | 3 | 1,49 (18 %) | 1,48 (16 %) | 3; 0,86 (4,1 %); 1,09 (6,9 %) |
| 10 | slovo před značkami obsahuje všechny značky | 2 | 2,00 (63 %) | 1,81 (58 %) | 2; 37 %; 45 % |
| 11 | slovo před + značky dohromady je slovo | 1 | 0,74 (58 %) | 1,27 (80 %) | 0 |
| 12 | slovo před končí znakem, kterým slovo za značkami začíná | 2 | 2,00 | 0,72 (15 %) | 1; 42 % |
| 23 | slovo před značkami a slovo za nimi jsou si podobná | 0,233 (18 dvojic) | sousední slova bez značek 0,192; stejně vysoko ve 28 % | | |

Položky, kde pravidlo 9 sedí: `defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`; pravidlo 8 přidá `aros [s][y]`.

- **Na f57v samotné je to slabé.** Tři ze čtrnácti při očekávaných 0,9 až 1,1 je náhoda ve 4 až 7 % případů, v sadě podle skenu v 16 až 18 %.
- **Na f66r vychází totéž:** slovo končí znakem, u kterého stojí, 4krát z 15 (při rozdání slov znovu 1,67; stejně nebo víc ve 3,3 %).
- **Obě místa dohromady** (pravidlo 32): 7 z 29, při rozdání na obou místech 2,54, stejně nebo víc v **0,32 %**; se sadou podle skenu 7 z 34 proti 3,17, v 1,8 %.
- **V běžném textu je to obráceně** (pravidlo 30, níž): volný znak uvnitř řádku se shoduje s koncem slova před sebou v 5,2 % případů, při rozdání znaků znovu ve 13,1 %. Běžný volný znak se tedy konci předchozího slova vyhýbá; značky na f57v (16 až 21 %) a znaky na f66r (27 %) ne.
- „Řešený příklad“ (pravidlo 23) nevyšel: slovo za značkami není slovu před nimi podobnější, než jsou si podobná sousední slova bez značek.

Tohle je jediná myšlenka, která vyšla na f57v a zároveň na f66r. Váha: pravidel bylo 32 a s variantami přes sto porovnání, takže několik hodnot pod 5 % vyjde samo. Pro tohle mluví, že směr byl daný z f66r předem; proti, že „poslední značka“ byla moje volba po prohlédnutí položek a že číslo stojí na třech a čtyřech položkách.

### Je skupina značek malé slovo?

Pravidlo 13: skupina dvou nebo tří značek napsaná dohromady je slovo, které rukopis jinde má, u **9 z 11** skupin (`od` 8krát, `lg` 1krát, `sy` 37krát, `ar` 401krát, `dol` 109krát, `ok` 8krát, `lo` 20krát; ne `fo`, `vr`). Kontrola: tytéž značky rozdané mezi místa ve skupinách dají 5,89; stejně nebo víc v 1,8 % (sada přepis 8 z 9, 2,9 %). První značky jsou `o` (3krát), `s`, `l` (2krát), `f`, `a`, `v`, `d`; poslední `d`, `o`, `y`, `r` (po 2), `g`, `l`, `k`.

Drží to slabě: některá z těch „slov“ jsou vzácná (`od`, `ok` po osmi výskytech, `lg` jednou) a 2 až 3 % u jednoho pravidla z třiceti dvou není nález. Říká to jen, že pořadí uvnitř skupiny není libovolné: vpředu stojí spíš znak ze začátku slova, vzadu z konce.

### Která slova značky dostanou?

Slova za značkami (20) proti ostatním slovům prvního a třetího prstence (33). Kontrola: 20 z 53 slov vybraných náhodně; a náhodná slova rukopisu stejné délky.

| č. | co | za značkami | ostatní | náhodný výběr | náhodná slova rukopisu |
|---|---|---|---|---|---|
| 17 | slovo nemá začátek | 8 z 20 | 9 z 33 | 6,40 (25 %) | 8,64 (72 %) |
| 18 | slovo není nikde jinde v rukopisu | 9 z 20 | 10 z 33 | 7,18 (21 %) | 3,60 (0,2 %) |
| 19 | slovo je jinde méně než pětkrát | 12 z 20 | 14 z 33 | 9,83 (17 %) | 6,27 (0,4 %) |
| 20 | slovo nesedí do vzorce přední kus + `e` + zadní kus | 8 z 20 | 11 z 33 | 7,15 (42 %) | 6,77 (34 %) |
| 21 | slovo začíná na `r`, `l`, `e`, `k`, `t` | 4 z 20 | 2 z 33 | 2,26 (13 %) | 2,24 (19 %) |
| 22 | průměrný počet znaků | **4,85** | 3,73 | stejně dlouhá v **0,10 %** | |

- **Značky stojí před dlouhými slovy.** Rozdíl 4,85 proti 3,73 znaku vyjde při náhodném výběru v 10 případech z 10 000. S dělením slov podle přepisu (nejistá mezera se nepočítá za mezeru) 5,20 proti 4,35 u všech slov, náhodou v 0,32 %. Je to jediné číslo, které obstojí i po vydělení počtem zkoušených pravidel.
- **Jinde je to obráceně.** V běžném textu je slovo za volným znakem kratší než slovo za slovem (3,80 proti 4,43 znaku), v kruhových a paprskových textech jiných stránek také (4,23 proti 4,66). Ve čtvrtém prstenci f57v stojí za běhy znaků krátká slova (`aiin`, `ar`, `dar`) a dlouhá jsou zvlášť (`teodar`, `otodal`, `sheky`, `oteeody`); tam pravidlo neplatí, ale jsou to tři slova.
- **Vzácnost je věc stránky, ne značek.** Slov, která nejsou nikde jinde, je za značkami 9 z 20 a mezi ostatními 10 z 33; náhodná slova rukopisu téže délky by jich měla 3,6. Celé prstence jsou tedy plné slov psaných jednou, ať před nimi značky stojí, nebo ne.
- Slova bez začátku a slova s neobvyklým prvním znakem jsou za značkami o něco častější, ale ne nad náhodu. Dojem „slovu chybí kus vpředu“ tedy počty nepodpořily.

### Jsou to obyčejné volné znaky?

Pravidlo 29, zásoba. V odstavcovém textu je 1 138 volných jednotlivých znaků: `s` 27 %, `y` 23 %, `l` 14 %, `o` 13 %, `r` 12 %, `d` 4 %; těch šest dělá 93 %.

| kde | znaků | z šesti běžných volných | v řadě sedmnácti | z těch v prvních sedmi místech řady (`o l d r v x k`) |
|---|---|---|---|---|
| značky prvního a třetího prstence | 32 | 62 % | 75 % | 83 % |
| jednotlivé znaky čtvrtého prstence | 28 | 61 % | 82 % | 70 % |
| řada sedmnácti | 17 | 35 % | 100 % | 47 % |
| sloupec na f66r | 33 | 52 % | 73 % | 58 % |

Značky u slov nejsou z řady sedmnácti vybrané rovnoměrně: berou hlavně z jejího začátku, kde stojí obyčejná písmena (`o` 6krát, `v`, `d`, `l` 3krát), a přidávají `y`, `s` (po 3), které jsou i běžné volné znaky. Mimo řadu jsou `s`, `g`, `sh`, `a`, `ch`, `f`. Vzácné znaky řady (`@169`, `@170`, `@171`) u slov nestojí nikdy, `@172` jednou.

Pravidlo 30, chování. Volné jednotlivé znaky uvnitř řádku, mezi dvěma slovy; kontrola: znaky rozdané znovu mezi svá místa uvnitř ruky.

| | odstavcový text (772 znaků) | kruhy a paprsky jiných stránek (73) | f57v, sken | f57v, přepis | f66r |
|---|---|---|---|---|---|
| slovo před znakem jím končí | 5,2 % (rozdané 13,1 %) | 5,5 % (15,5 %) | 3 z 19 | 3 ze 14 | 4 z 15 |
| slovo za znakem jím začíná | 3,1 % (3,4 %) | 4,1 % (7,2 %) | 0 z 20 | 0 z 15 | (slovo za znakem tam není) |
| znak + slovo za ním je slovo rukopisu | **58,3 %** (44,8 %) | 49,3 % (38,9 %) | 3 z 20 | 2 z 15 | (totéž) |
| slovo před + znak je slovo rukopisu | 24,9 % (16,5 %) | 43,8 % (26,8 %) | 1 z 19 | 0 ze 14 | 1 z 15 |

(U f57v se bere poslední značka skupiny; u řádku „slovo před + znak“ první. Na f66r stojí slovo jen před znakem; znak napsaný před to slovo dá známé slovo 2krát z 15.)

- **Běžný volný znak je kus sousedního slova.** V 58 % případů dá se slovem za sebou slovo, které rukopis zná, ve čtvrtině případů se slovem před sebou. Tak to vychází u všech tří rukou i v kruhových textech jiných stránek.
- **Značky na f57v a znaky na f66r takové nejsou.** Na f57v dá značka se slovem za sebou známé slovo 3krát z 20 (v sadě přepis 2krát z 15), na f66r slovo se znakem za sebou jednou z 15. Zčásti to dělá zásoba (`v`, `x`, `k`, `f` se ke slovu přilepit nedají), ale i s ní vychází kontrola (b) stejně nízko. Nejsou to tedy odštípnuté začátky slov; stojí samy za sebe.

### Dva prstence, dvě znění?

Kontrola: druhý prstenec pootočený o 15° až 345° (331 pootočení).

| č. | co | 1. a 3. | 1. a 4. | 3. a 4. |
|---|---|---|---|---|
| 24 | podobnost slova s nejpodobnějším slovem druhého prstence nad ním | 0,338 (pootočené 0,265; stejně vysoko v 7 %) | 0,277 (0,310; 67 %) | 0,296 (0,290; 47 %) |
| 25 | jednotlivé znaky, které mají do 8° týž znak v druhém prstenci | 3 (pootočené 0,67; 6,6 %) | 2 (1,95; 66 %) | 1 (0,87; 55 %) |

Mezi prvním a třetím prstencem něco je, ale slabě: 7 % u obou měr, a obě stojí na stejných místech (`o d`, `s y`, `rkedam` / `dkedar` s podobností 0,67, `daiir` / `chedaiin` 0,50). Hledala jsem to po tom, co jsem to na pásech viděla. Čtvrtý prstenec s ostatními nesouvisí vůbec.

### Čtvrtý prstenec

- **Pravidlo 26, řada čtená s krokem:** místa jeho znaků v řadě jsou 1 5 2 4 8 3 13 16 15 2 7 6 2 4 14 1 4 11 2 3 15 6 2. Nejčastější krok je 4 místa, 4krát z 22; při zamíchání pořadí 3,67 (53 %). Krok to není.
- **Pravidlo 27, značky jiného prstence bez slov:** nejdelší společná podposloupnost se značkami třetího prstence je 7 z 11 (zamíchané 5,45; stejně dlouhá v 10 %), se značkami prvního 9 z 21 (8,72; 57 %). `s y … k x` ve stejném pořadí tedy samo o sobě nic neznamená.
- **Pravidlo 28, společné dvojice sousedních znaků** s prvním a třetím prstencem: jedna (`s y`); zamíchané 1,51.

Čtvrtý prstenec je jiná věc než položky: dlouhé běhy znaků z téže zásoby, bez pořadí řady a bez vazby na ostatní prstence.

## f66r

Patnáct slov, každé se znakem u sebe (při čtení zleva stojí slovo před znakem). Kontrola: slova rozdaná znovu mezi místa.

| pravidlo (číslo na f57v) | f66r | rozdané | stejně nebo víc |
|---|---|---|---|
| slovo končí znakem u sebe (9) | 4 z 15 | 1,67 | 3,3 % |
| slovo znakem začíná (1) | 1 z 15 | 1,06 | 68 % |
| slovo znak obsahuje (4) | 5 z 15 | 3,54 | 24 % |
| znak + slovo je slovo rukopisu (5) | 2 z 15 | 1,14 | 31 % |
| slovo + znak je slovo rukopisu (11) | 1 z 15 | 0,67 | 56 % |
| slovo končí znakem u sebe nebo znakem pod ním | 5 z 15 | 2,19 | 2,1 % |
| slovo není nikde jinde v rukopisu | 5 z 15 | náhodná slova téže délky 1,59 | 1,5 % |
| slovo nemá začátek | 3 z 15 | náhodná slova 6,91 | 99,6 % (tedy méně než náhodou) |

Co se přeneslo:

- **Přeneslo se:** značka opakuje konec slova před sebou (f66r 4 z 15, f57v 3 ze 14). Značka se slovem nejde slepit (f57v 2 až 3 z 15 až 20, f66r 1 až 2 z 15). Slova u značek jsou neobvykle často slova psaná jednou (f66r 5 z 15, na f57v 9 z 20, ale tam to platí pro celé prstence).
- **Nepřeneslo se:** slova na f66r začátek mají skoro všechna (12 z 15), na f57v ho osm slov z dvaceti nemá. Délku slov srovnat nejde, na f66r nejsou „ostatní slova“ téhož sloupce.

## Co z toho čtu

Proti formám, které se nabízely:

- **Klíč „značka → hodnota“ nebo tabulka zkratek.** Čekala bych, že stejná značka dá stejné slovo nebo aspoň stejný kus slova. Stejná skupina se vrací dvakrát a slova jsou různá; stejná jednotlivá značka nedá stejný okraj slova ani jednou z osmnácti. Nepodpořeno.
- **Souřadnice v tabulce 17 × 17.** Značky u slov nejsou ze sedmnácti rozložené rovnoměrně (83 % z prvních sedmi míst a čtvrtina mimo řadu), takže by se z tabulky používal jen roh. S dvaceti položkami se víc říct nedá.
- **Jména s iniciálami.** Slovo první značkou začíná dvakrát z dvaceti. Ne.
- **Odlomený začátek slova** (jako volné znaky jinde). Ne: se slovem se neslepí.
- **Řešené příklady „slovo, nastavení, výsledek“.** Slovo za značkami není podobnější slovu před nimi než jiným sousedům. Nepodpořeno; pokud by ale nastavení měnilo slovo k nepoznání, tenhle test to nevidí.
- **Výčet značek u slov, ke kterým patří** (slabikář, vzorové slovo ke značce). To je čtení, které po počítání zbývá, jen obráceně, než jak se stránka čte na první pohled: značka nejde se slovem **za** sebou, ale se slovem **před** sebou, a opakuje jeho konec. Na f66r je to tak postavené do sloupců.

Stránka tedy podle položek nevypadá jako tabulka, podle které se ze značek dostane slovo. Vypadá jako text, do kterého jsou před dlouhá slova vložené jeden až tři znaky, které se slovem za sebou nesouvisí měřitelně a se slovem před sebou slabě (opakují jeho konec). Jestli je to návod, je to návod zapsaný způsobem, který z dvaceti položek nepoznám. Domněnku RemoteFox o kole s permutací to nepodporuje ani nevyvrací: testy se dívaly jen na to, co je vidět na znacích.

## Co vyčnívá a co ne

Vyčnívá (seřazeno podle toho, kolik unese):

1. **Značky stojí před dlouhými slovy**: 4,85 proti 3,73 znaku, náhodou v 0,10 % (dělení podle přepisu 0,32 %). V běžném textu a v jiných kruzích je slovo za volným znakem naopak kratší.
2. **Značky nejsou běžné volné znaky**: se slovem za sebou dají známé slovo 3krát z 20, běžný volný znak v 58 % případů.
3. **Skupina značek končí jako slovo před ní**: f57v 3 ze 14, f66r 4 z 15, dohromady 7 z 29 (náhodou v 0,32 %; se sadou podle skenu 1,8 %). Jediné, co vyšlo na obou stránkách.

Slabé, na hraně:

- skupina značek je sama malé slovo (9 z 11, náhodou v 1,8 %);
- první a třetí prstenec mají na stejném úhlu podobná slova a stejné značky (obojí 7 %).

Nevyšlo (stejně jako kontrola nebo pod ní): slovo začíná, končí, obsahuje značky; značky se slovem dohromady, pozpátku, jako obal; počet značek a délka slova; stejná značka → stejný okraj slova; stejná skupina → podobné slovo; slovo před a slovo za značkami si jsou podobná; slovo za značkami nemá začátek, nesedí do vzorce, začíná neobvyklým znakem; čtvrtý prstenec jako řada s krokem nebo jako značky jiných prstenců.

Kolik se zkoušelo: 32 očíslovaných pravidel, s oběma sadami, dvěma kontrolami a místy mimo f57v přes sto porovnání. Při tolika porovnáních vyjde pod 5 % několik čísel samo. Jako nález beru jen bod 1 (unese vydělení počtem pravidel) a s výhradou bod 3 (dvě místa, směr daný předem z f66r). Všechno ostatní je pozorování.

## Na co bych se podívala na skenu

1. **`defo [f][o]`.** Mezera mezi `f` a `o` je 0,3°, takže to může být slovo `fo`. Pak je to `defo fo`, opakovaný konec slova, a ne dvě značky. Totéž `yty [s][y]` a `okal [d][o][l]`: jsou poslední znak slova a poslední značka týž tvar psaný stejně?
2. **`sal,y`.** Jestli `y` patří k `sal` (`saly`), není to značka před `soeos` a položek je o jednu míň. Podobně `l,g` před `sos` (je `g` opravdu `g`, které jinde stojí jen na konci slova?), `v,r` před `okeey` a `s,aiin`.
3. **`rkedam` a `dkedar` nad sebou** (44° až 64°): je první znak `rkedam` opravdu `r` a který ze dvou tvarů `r`, které řada sedmnácti rozlišuje? Kdyby to bylo `d`, stojí nad sebou skoro totéž slovo.
4. **Nejistá čtení v přepisu:** `dkal[s:r]` v prvním prstenci, třikrát `[s:r]` a `[v:a]`, `[a:?]` ve čtvrtém, `[d:j]` v řadě. `s` a `a` jsou znaky mimo řadu sedmnácti; kdyby to bylo `r`, jsou značky čtvrtého prstence z řady skoro všechny.
5. **f66r:** tři slova stojí na hraně mezi dvěma znaky (`saiin`, `qolsa`, `raral`). A opačný směr: stojí slovo u znaku, nebo znak u slova, tedy co bylo napsané dřív?
6. **Víc položek.** Dvacet je málo na cokoli jemnějšího. Další místa, kde stojí slovo vedle jednotlivého znaku, jsou f49v (značka před řádkem; tam by šlo zkusit, jestli značka opakuje konec **předchozího** řádku) a šest jednotlivých znaků mezi cípy hvězdy na f69r.

## Čím si nejsem jistá

- **Výběr pravidla po prohlédnutí.** Pravidlo 9 jsem zvolila s položkami před očima; nezávislé na tom je jen f66r, kde bylo spočítané dřív.
- **Dělení na kusy.** Sada podle skenu má pět položek, které přepis neodděluje, a tři těsná místa (`f`·`o`, `s`·`aiin`, `l` za `soefchees`). Výsledky dávám pro obě sady; kde se liší (pravidlo 9: 4 % proti 18 %), platí ta slabší.
- **Délka slov** se počítá ve znacích přepisu (`ch`, `sh` a běh `i` je jeden znak). Kusy vzniklé rozdělením nejisté mezery (`dy`, `das`, `oty`) zkracují „ostatní slova“; proto je vedle i počet s dělením podle přepisu.
- **Slova se vzácným znakem** čtenář zbytku rukopisu zahazuje, takže „slovo je jinde“ je u nich podhodnocené. Na f57v se to týká jen značek, ne slov položek.
- **Kontrola (b)** losuje slova z celého rukopisu, ne z kruhových textů téže ruky; slova prstenců f57v jsou vzácnější a kratší než průměr, proto u pravidel 17 až 21 uvádím hlavně srovnání s ostatními slovy týchž prstenců.
