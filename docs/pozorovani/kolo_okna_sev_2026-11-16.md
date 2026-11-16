# Okna po prstenci, šev na prstenci 4 a kandidát polohy (16. 11. 2026)

Ptáme se pořád na totéž: jak se kolo f57v prakticky používá. Dnes vyšly tři věci, které na sebe navazují: v textu je vidět pořadí položek prstence 1, hranice položek prstence 4 se v textu chová jako šev dvou slov, a z toho jde odvodit první kandidát, jak jsou proti sobě pootočené prstence 3 a 4. První dvě drží slabě až středně, třetí je jen kandidát.

Zápis je od agentky kola. Text jsou čtyři stránky v RemoteFoxově čtení (f66r, f58r, f49v, f85r1) a zbytek rukopisu v přepisu ZL po jazycích A a B, dohromady 34 214 slov; lavice s vysokým znakem je čtená jako holý vysoký znak. Srovnává se vždy s týmž prstencem, jehož položky stojí v jiném pořadí.

## 1. Okno nehledí na konec položky

Okno je souvislý běh znaků po prstenci mezi dvěma nitěmi. Dosud jsme kus slova vždy řezali z jedné položky; okno smí vzít konec jedné položky a začátek sousední. Co přečte, pak závisí na tom, které položky spolu sousedí.

Na prstenci 1 to vypadá takhle:

| sousedé na prstenci 1 | okno přes hranici | slova, která ho potřebují |
|---|---|---|
| `o` · `rkedam` | `or` | `chor`, `shor`, `dor`, `cheor`, `tor`, `kor` |
| `l` · `shkeal` | `lsh` | `lshey`, `lsheey`, `lshy`, `lshed` |
| `o` · `l` · `shkeal` | `olsh` | `olshey`, `olsheey`, `olshy` |
| `d` · `o` · `l` · `shkeal` | `dolsh` | `dolshy`, `dolsheey`, `dolshed` |
| `k` · `sher` | `ksh` | `kshy`, `kshey`, `kshedy`, `ksheody` |
| `o` · `k` · `sher` | `oksh` | `okshy`, `okshey`, `okshedy` |

Okna `lsh-`, `olsh-` a `dolsh-` končí na témž místě, za `sh` položky `shkeal`, a začínají o jeden, dva a tři znaky dřív. Stejně `ksh-` a `oksh-` před `sher`. Slovo s přilepeným znakem vpředu tu tedy vypadá jako totéž okno, jen začaté dřív.

Prstenec 1 se takhle čte jen jedním směrem, tím, kterým jsou psané jeho položky; pozpátku nic. Bez položek o jednom znaku to drží stejně, nestojí to tedy na `o`, `d`, `l`, `k`.

| | typů slov psaných jen přes hranici | jiná pořadí položek (200) | pořadí s aspoň tolika |
|---|---|---|---|
| prstenec 1, všechen text | 362 | 233,1 (136 až 331) | 0 z 200 |
| prstenec 1, čtyři stránky | 45 | 24,2 (6 až 42) | 0 z 200 |
| prstenec 1, jazyk A | 187 | 112,5 (57 až 198) | 1 z 200 |
| prstenec 1, jazyk B | 232 | 148,2 (85 až 234) | 1 z 200 |
| prstenec 1 čtený pozpátku | 190 | 227,7 (117 až 382) | 160 z 200 |
| prstenec 3, všechen text | 279 | 231,7 | 33 z 200 |

Prstenec 4 touhle měrou nevyčnívá (132 proti 141,7). Zbytek: [ring_windows](../../data/results/2026-11-16_ring_windows/README.md), [I327](../../data/results/2026-11-16_ring_windows/README.md).

## 2. Hranice položek: na prstenci 1 vnitřek slova, na prstenci 4 šev

Hranice dvou sousedních položek je dvojice znaků: poslední znak jedné položky a první znak další. Tu dvojici může text psát dvěma způsoby: jako dva sousední znaky uvnitř slova, nebo jako šev (slovo končí prvním znakem, další slovo začíná druhým).

Prstenec 1 má na hranicích `o|k`, `o|l`, `a|r`, `o|r`, `o|d`, `l|k`, `sh|o`. Text je píše uvnitř slova (`ok` 5 671×, `ol` 5 067×, `ar` 2 809×, `or` 2 440×) a jako šev míň, než když jsou položky v jiném pořadí. Okno prstence 1 tedy přes mezeru mezi slovy neběží: hranice položek je vnitřek slova.

Prstenec 4 má na hranicích `y|o`, `y|d`, `r|o`, `l|o`, `y|l`, `y|t`, `l|sh`, `n|d`. Ty text píše jako šev: slovo na `-y` a další na `o-` 2 503×, `-y d-` 1 445×, `-r o-` 1 299×, `-l o-` 996×, `-n d-` 445×. Uvnitř slova nevyčnívají.

Jedno místo stojí za pohled. Na prstenci 4 jdou po sobě samostatné položky `d` · `y` · `d` · `as`; z nich text píše šev `-dy da-`. Na prstenci 1 stojí totéž jako jedna položka `dydas`. Co je na prstenci 1 jedno slovo, je na prstenci 4 rozepsané po znacích s mezerami mezi nimi.

| všechen text, 1 000 jiných pořadí | kolikrát | jiná pořadí | pořadí s aspoň tolika |
|---|---|---|---|
| prstenec 1, hranice uvnitř slova | 23 975 | 9 643 (3 208 až 25 420) | 2 z 1 000 |
| prstenec 1, hranice jako šev | 9 129 | 12 588 (7 354 až 18 662) | 988 z 1 000 |
| prstenec 4, hranice jako šev | 9 762 | 6 601 (3 001 až 11 553) | 13 z 1 000 |
| prstenec 4, hranice uvnitř slova | 13 518 | 10 128 (1 772 až 24 610) | 232 z 1 000 |
| prstenec 3, uvnitř slova / šev | 13 969 / 10 548 | 9 542 / 9 646 | 134 / 274 z 1 000 |

Po částech textu (pořadí s aspoň tolika z 1 000):

| | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| prstenec 1, hranice uvnitř slova | 1 | 0 | 6 |
| prstenec 4, hranice jako šev | 40 | 24 | 16 |
| prstenec 4, jen položky o jednom znaku | 263 | 172 | 160 |

Platí to jen pro sousední položky ve směru čtení; o dvě položky dál a pozpátku nic. Zbytek: [ring_windows](../../data/results/2026-11-16_ring_windows/README.md), [I328](../../data/results/2026-11-16_ring_windows/README.md).

## 3. Kandidát polohy: prstence 3 a 4 pootočené o 66°

Pravidlo jednou větou: nit stojí na hranici dvou položek prstence 4, předchozí slovo končí znakem před nití, a další slovo začíná dvěma nebo třemi znaky, které má od téže niti dál prstenec 3.

Jak jsou prstence 3 a 4 proti sobě pootočené, nevíme, tak se zkusilo všech 360 pootočení po stupni. Druhů švu, které pravidlo napíše, je nejvíc při jednom: **nit, která na prstenci 4 stojí na úhlu a, stojí na prstenci 3 na úhlu a + 66,15°** (úhly kola, jak je nakreslené; ve výpisech skriptu je to „local turn 59“, protože skript měří každý prstenec od konce jeho poslední položky).

Při tom pootočení leží proti sobě:

| nit na prstenci 4 mezi | pod ní na prstenci 3 | šev, který to píše | kolikrát v textu |
|---|---|---|---|
| `y` · `d` (154 až 161°) | začátek `dal` (220 až 223°) | `-y da-` | 938 |
| `sheky` · `oteeody` (244 až 249°) | začátek `otey` (315 až 317°) | `-y ot-` | 775 |
| `aiin` · `d` (348 až 353°) | `dar`, konec položky `dkedar` (55°) | `-n da-` | 290 |
| `teodar` · `otodal` (198 až 203°) | začátek `otal` (265 až 268°) | `-r ot-` | 287 |
| `l` · `o` (288 až 299°) | začátek `okeeod` (4 až 8°) | `-l ok-` | 283 |
| `y` · `t` (115 až 118°) | začátek `tchor` (179 až 182°) | `-y tch-` | 125 |
| `ar` · `o` (93 až 98°) | `odal`, konec položky `deeodal` (160°) | `-r od-` | 47 |
| `l` · `o` (288 až 299°) | položky `o` · `d` před `okeeod` (353 až 356°) | `-l od-` | 32 |
| `s` · `d` (139 až 144°) | `dar`, konec položky `kedar` (210°) | `-s da-` | 23 |
| `s` · `y` (26 až 30°) | `y` · `chedaiin` (94 až 96°) | `-s ych-` | 8 |

Totéž pootočení, beze změny, po řádcích f66r. Značka `=n` za slovem říká, že nit na švu před ním přečte na prstenci 3 prvních n znaků toho slova; slovo bez značky pravidlo nepíše:

```
  2  sair shekey qokeedar okal. okedy=3 qokeedy qokal okedy=3 qokshd
  9  dsholdaiir dalky=2 shky qoky shekair choty dar=2 okeey. shdy ykol
 12  qokchey qokaiir cheky daly=3 daiin=2 dalshedy=2 chedy lkarol. okedy=3
 14  pchof sholfosdaiin qotar otalor=4 fchedys chedy dar=2 odair=3 ofaram.
 19  sair ol. daiin daiin=2 dal=2 dol cheody dairaly=2 dairal=2 dolarshydor
 26  tcheo sheor oteody=2 lpchees. ol ar alkey otey=4 ltsholy. shecthy rol
```

Na řádku 26 `alkey otey`: šev `-y o-` je hranice `sheky` · `oteeody` na prstenci 4 a pod touž nití má prstenec 3 celé `otey`. Na řádku 14 `qotar otalor`: hranice `teodar` · `otodal`, pod ní `otal`. Řádky 1, 3, 5 a 6 nemají značku žádnou.

| | při tom pootočení | průměr přes pootočení | prstence s položkami rozdanými znovu |
|---|---|---|---|
| druhů švu, všechen text (dva znaky) | 10 | 2,8 | špička 7,0 (4 až 10); aspoň 10 má 6 z 1 000 |
| míst v textu | 2 808 | 546,6 | špička 1 337,2; aspoň tolik 4 z 1 000 |
| druhů švu: čtyři stránky / jazyk A / jazyk B | 9 / 10 / 10 | 1,8 / 2,5 / 2,6 | 4,6 / 6,4 / 6,6; aspoň tak ostrá špička 0 z 200 u všech tří |
| švů čtyř stránek, kde nit přečte aspoň dva znaky | 141 z 1 001 | 23,8 | |

Špička potřebuje nakreslené pořadí obou prstenců: s rozdaným jen prstencem 4 ji má 11 z 1 000 kol, s rozdaným jen prstencem 3 22 z 1 000. Zbytek: [seam_thread](../../data/results/2026-11-16_seam_thread/README.md), [I329](../../data/results/2026-11-16_seam_thread/README.md).

## 4. Co to neříká

- **Okna jsou slabá míra.** Když se k textu přidá 133 slov z oken přes hranice tajného pořadí, tajné pořadí vystoupí jen na z 1,6. Krátké okno jde číst i při jiném pořadí položek.
- **Běžný text stočený do kruhu vyčnívá taky.** Ze 40 úseků má nejvyšší z 3,4, prstenec 1 touž měrou 3,9. Je nejvýš ze 41, ne o řád.
- **Nese to málo sousedství.** `o` · `rkedam` samo dává 66 typů slov.
- **Prstenec 4 drží šev jen jako celek.** Samotné položky o jednom znaku ho nenesou (146 z 1 000); stojí to na `ar`, `aiin`, `as` a čtyřech slovech mezi jednotlivými znaky.
- **U kandidáta polohy se zkoušelo osm kombinací** (prstenec 4 s prstencem 1 nebo 3, dva nebo tři znaky, druhy nebo místa). Špička 0,6 až 2,2 % proti rozdaným prstencům je tedy slabší, než vypadá.
- **Zrcadlové pravidlo nesedí.** Kdyby prstenec 3 pod touž nití nesl i konec předchozího slova, mělo by to vyjít při témž pootočení. Nevyjde: hodnota je tam 213. z 360 a špička je jinde.
- **Pravidlo píše 14 % švů čtyř stránek** (141 z 1 001), hlavně `-y da-` a `-y ot-`. Švy před `q-`, `ch-`, `sh-` na hranicích prstence 4 vůbec nejsou.
- **V počtu míst v textu špička všude není:** jazyk B ji má při jiném pootočení (o 51° dál).
- **Bez textu ta poloha na kresbě nevyčnívá.** Začátky položek prstence 4 nad začátky položek prstence 3 se stejným znakem: 7 proti 5,15, aspoň tolik má 50 z 1 000 rozdaných kol.
- **Zasazená kontrola u kandidáta chybí.** Míra hledá pootočení; o pravidle samotném neříká víc než srovnání s rozdanými prstenci.
- **Konec `-edy` nic z toho nevysvětluje:** `e`, `d`, `y` na prstenci 1 nikde nesousedí.
- **Polohu prstence 1 neznáme.** Prstenec 4 s prstencem 1 touž měrou žádnou špičku nemá.

## 5. Hypotézy agentky kola

Žádnou z nich RemoteFox neschválil.

> ?? Přilepený glyf vpředu je okno začaté o znak dřív. `lsheody`, `ykshedy`, `ypchey` nejsou slovo s písmenem navíc, ale okno na prstenci 1, které vzalo i konec sousední položky. Položky o jednom znaku (`d`, `o`, `l`, `k`, `s`, `y`, `a`, `r`) by pak nebyly samostatné kusy, ale znaky, přes které okno běží.

K přilepeným písmenům RemoteFox 10. 11.: „praskliny; jo, ale proc. nikdo neprilepi pismeno do ciphertextu jen tak pro srandu“.

> ?? Prstenec 4 nese šev, tedy přechod z konce slova na začátek dalšího. Nit na hranici dvou jeho položek říká, čím předchozí slovo skončilo, a pod touž nití na prstenci 3 začíná další slovo.

> ?? Kandidát polohy: prstenec 3 je proti prstenci 4 pootočený tak, že nit na úhlu a prstence 4 stojí na prstenci 3 na úhlu a + 66,15°.

## 6. Kde to je

- Okna a hranice položek: [data/results/2026-11-16_ring_windows](../../data/results/2026-11-16_ring_windows/README.md), skript `scripts/analysis/kolo/ring_windows.py`, komponenta `scripts/box/wheel/windows.py`.
- Kandidát polohy: [data/results/2026-11-16_seam_thread](../../data/results/2026-11-16_seam_thread/README.md), skript `scripts/analysis/kolo/seam_thread.py`, komponenta `scripts/box/wheel/blocks.py`.
- Fakta I327, I328 a I329 ve [FAKTA](../FAKTA.md).
