# Řada značek: f57v, f49v, f66r

> !! **Vysoká priorita.** Tři stránky mají vedle textu nebo v kresbě řadu jednotlivých značek a berou je ze společné zásoby tvarů, včetně vzácných. Kruh na f57v rozlišuje dva různé tvary, které přepis oba píše `r`, a sloupec na f49v dělá týž rozdíl. Na f66r stojí dva vzácné znaky kruhu hned za sebou ve stejném pořadí jako v kruhu. Je to společná abeceda značek, kandidát na stupnici pomůcky. Že by sloupec na f49v šel v pořadí kruhu, se [po kontrole tvarů na skenech](../../remotefox_analyza_kola_pokusy.md#je-sloupec-na-f49v-taz-rada-jako-kruh-na-f57v-a-sloupec-na-f66r) nepotvrdilo.

Stav 3. 10. 2026. Skripty: `scripts/archive/analysis/column_f66r.py` (pořadí proti kruhu, obě stránky), `scripts/archive/analysis/column_f49v.py` a `scripts/archive/analysis/margin_key.py` (co značka říká o svém řádku). Výpisy: `data/results/2026-10-02_column_f66r/column_f66r_run.txt`, `data/results/2026-10-02_column_f49v/column_f49v_run.txt`, `data/results/2026-10-02_margin_key/margin_key_run.txt`. Tvary znaků na skenech jsou srovnané v `docs/pozorovani/cisla.md`; otázky, které tam zůstaly otevřené (`e` proti 16. místu kruhu, oblouček, číslice 1 až 5, polohy slov na f66r, stupnice v kresbách), jsou rozhodnuté na skenu f49v ve dvojnásobném rozlišení v `docs/pozorovani/skeny_dluhy.md`.

## Tři místa

**f57v, kruh.** V druhém prstenci zvenku stojí sedmnáct jednotlivých znaků, čtyřikrát dokola ve stejném pořadí:

```
o l d r v x k m p @169 t r @170 @171 y c @172
```

(`p` se v jedné čtvrtině píše jako `f`; čísla za zavináčem jsou vzácné znaky, které přepis neumí zapsat písmenem.)

![f57v, kruhy; druhý prstenec zvenku je řada jednotlivých znaků](../../images/cisla/f57v_kruhy.jpg)

Táž stránka jako nákres s přepisem do latinky. Každé slovo stojí v prstenci a na úhlu, kde je na skenu; jednotlivé znaky jsou žlutě, řada sedmnácti je v každé čtvrtině očíslovaná 1 až 17, vzácné znaky bez písmene jsou zapsané číslem v lomených závorkách (`scripts/f57v_drawing.py`, úhly z `data/f57v_prstence.tsv`):

![f57v, nákres čtyř prstenců s přepisem do latinky; jednotlivé znaky žlutě, řada sedmnácti očíslovaná v každé čtvrtině](../../images/cisla/f57v_prepis.svg)

**f49v, sloupec před řádky.** Před každým z 26 řádků stojí jeden znak. Vedle druhého až šestého znaku jsou bledé arabské číslice 1 až 5.

```
f o r y e ɔ | k s | p o 2 y e ɔ | @164 | p o 2 y e ɔ | d y e k y
```

![f49v, horní polovina sloupce s číslicemi 1 až 5](../../images/cisla/f49v_sloupec_nahore.jpg)

**f66r, dva sloupce vlevo od textu.** Sloupec 34 jednotlivých znaků a vlevo od něj sloupec 15 slov.

```
znaky: y o s sh y d o f @169 x air d sh y f f y o d s f c @172 x t o @195 l r t o x p d
slova: rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral
```

![f66r, levý okraj: sloupec slov, sloupec znaků, text](../../images/cisla/f66r_sloupec.jpg)

## f49v proti kruhu: společné tvary ano, pořadí ne

Nejdřív jsem z přepisu ztotožnila čtyři tvary sloupce s tvary kruhu (`f` = `p`; `2` = `r`; `e` = `c`; oblouček `ɔ` = poslední znak kruhu `@172`). Pak pět očíslovaných znaků `o r y e ɔ` vychází na místa 1, 4, 15, 16, 17 kruhu, přesně v jeho pořadí, a proti zamíchání je to 7 z 20 000 (`scripts/archive/analysis/column_f66r.py`).

**Kontrola tvarů na skenech to nepotvrdila** (`docs/pozorovani/cisla.md`, oddíl „Sloupec na f49v a kruh na f57v: je to táž řada?“, se srovnávacími výřezy):

- Oblouček ze sloupce **není** poslední znak kruhu. Ten je vidlička se třemi rameny; oblouček v kruhu partnera nemá vůbec. Na skenu ve dvojnásobném rozlišení jsou jeho tři výskyty navíc tři různé tvary: čistý oblouk, oblouk se zoubkem jako trojka a skoro zavřený kroužek (`docs/pozorovani/skeny_dluhy.md`, oddíl B1).

![f49v, oblouček ze sloupce proti místům řady na f57v](../../images/znacky/f49v_obloucek_proti_f57v.jpg)
- `e` ze sloupce **není** znak z 16. místa kruhu. Na skenu f49v ve dvojnásobném rozlišení (`data/scans/f49v_full.jpg`, znak má 20 až 45 bodů místo deseti) je to ve třech čitelných výskytech malé kulaté `c` bez dlouhého rovného horního tahu, tedy obyčejné `e` textu. Znak kruhu je háček s dlouhým rovným tahem doprava, skoro dvakrát širší než vyšší. Čtvrtý výskyt (řádek 5) je drobná značka poloviční velikosti a poznat nejde.

![f49v, e ze sloupce proti 16. místu řady na f57v](../../images/znacky/f49v_e_proti_f57v.jpg)
- „Dvojka“ ze sloupce není týž tvar jako `r` ve třetím řádku. Je to druhý z obou tvarů, které přepis v kruhu píše `r` (12. místo), kdežto `r` z třetího řádku je první z nich (4. místo). Řada na f49v je tedy jednou `p o r y e ɔ` a dvakrát `p o 2 y e ɔ`.

S tím, co je jisté, čte sloupec místa 9, 1, 4 nebo 12 a 15; `e` a oblouček v kruhu místo nemají. Tak dobrou shodu pořadí dá 46 % všech pořadí šestice (`scripts/archive/analysis/column_ring_order.py`). Pořadí tedy nic nedokládá a společné znaky v kruhu ani nestojí vedle sebe. Moje číslo „7 z 20 000“ platilo jen pro ztotožnění, která neplatí.

Co obstálo:

- **Společné tvary:** `p` (9. místo kruhu), `o` (1.), `r` jako „otazník“ (4.), „dvojka“ (12.), `y` (15.), `k` (7.), `d` (3.).
- **Dva tvary `r`:** kruh má na 4. a 12. místě dva různé znaky a sloupec na f49v používá oba a rozlišuje je stejně. To je nejpevnější spojení obou stránek.
- **[Číslice 1 až 5](./cisla.md#2-cislice-1-az-5)** stojí u druhého až šestého znaku (`o r y e ɔ`) a barvou ani sytostí inkoustu se od sloupce zjevně neliší. V plném rozlišení mají tvary číslic foliace (vzpřímená otevřená čtyřka, pětka jako vlnovka s praporkem, trojka s rovným vrškem, dvojka jako ležaté „z“), ne tvary značek složek. Odstín to nepotvrzuje: tah je asi o čtvrtinu tenčí než tah sloupce, číslice 2 až 5 jsou bledě hnědé a bledší než foliace, jednička je tmavší než ostatní. Další číslice níž na okraji nejsou. Kdo a kdy je psal, zůstává nerozhodnuté (`docs/pozorovani/skeny_dluhy.md`, oddíl B2).

![číslice z okraje f49v proti foliaci a značkám složek](../../images/znacky/f49v_cislice_proti_foliaci.jpg)
- **Kruh a postavy:** každé ze čtyř opakování řady leží nad jednou ze čtyř postav; řada začíná na úhlopříčkách mezi postavami.

## f66r: stejné znaky, pořadí neprůkazné

Ze 34 znaků sloupce jich podle přepisu 28 stojí na kruhu z f57v. Na skenu se potvrdilo, že `c` a `@172` (22. a 23. znak sloupce) jsou tytéž tvary jako 16. a 17. místo kruhu a stojí ve stejném pořadí. Znak přepsaný `@169` naopak tvarem kruhu neodpovídá. Průchody kruhem:

![f66r, znaky ze sloupce proti místům kruhu na f57v](../../images/cisla/f66r_kruh_srovnani.jpg)

```
y | o y | d | o p @169 | x | d y | p | p y | o d p c @172 | x t | o l r t | o x p | d
```

Druhá půlka vypadá jako průchody začínající na `o`, ale proti zamíchání to neobstojí: kroků zpět 12 proti 14,5 (stejně dobré v 9 % zamíchání), nejdelší průchod 5 znaků (7 %). Společná je tedy zásoba znaků, ne prokazatelně pořadí.

Značka o obsahu svého řádku neříká nic měřitelného ani tady, ani na f49v (`docs/pozorovani/ocima_kontroly.md`, `scripts/archive/analysis/column_f49v.py`).

## Sloupec slov na f66r

Patnáct slov, z nichž pět se jinde v rukopisu nevyskytuje vůbec (`salf`, `fary`, `qotesy`, `qolsa`, `raral`) a další tři nejvýš čtyřikrát. Běžná jsou jen `qokal` (194×) a `saiin` (126×).

Stavbou to nejsou obyčejná slova. Tři končí na `-ary` a liší se jen prvním znakem (`rary`, `dary`, `fary`), tři začínají na `sal-` a liší se jen posledním (`sals`, `salf`, `saly`), dvě končí na `-aly`. Tak vypadá tabulka, kde se jedna část drží a druhá střídá, ne text.

## f57v: značky po dvou a za nimi slovo

> !! **Kandidát na klíč.** V prvním a třetím prstenci f57v je třetina kusů jednotlivý znak (32 a 35 %), ve čtvrtém 79 %. Běžný text má 3 %, ostatní kruhové texty rukopisu medián 3 % a nejvíc 17 %. Znaky jdou po dvou nebo třech a za nimi stojí slovo, podobně jako ve sloupcích na f66r. Po proměření skenu: převodní tabulka čtená po paprsku to není (prstence nejsou zarovnané), spíš text, který značky vyjmenovává vedle slov.

Z přepisu (hranaté závorky = jednotlivý znak):

```
1. prstenec: [v] saly soeos vs ar okees [o][d] soefchees lg sos okey defo [f][o] rkedam [sh] ofol sar ddal yty
             [s][y] daiir otey dshdy dkals otypchchy [a][r] opaiin dal karody vrokeey daram qokar okal okal
             [d][o][l] shkeal dydas [o][k] sher saiin
3. prstenec: daiin otey ofchey shes [o][d] okeeod [l][o] lkeeol dkedar yf aros [s][y] chedaiin [k] eeety
             [x] deeodal vo tchor [ch] kedar dal [@172] daiin aiin otal daro [v]
4. prstenec: [o][v][l][r][m] aiin [d][@170][c][f][s][y][l][k][x][l][r] @171ar [o][r][a][t][l][s][d][y]
             dar teodar otodal sheky oteeody [x][s][l]
```

**Změřeno na skenu** (`docs/pozorovani/f57v_kotouc.md`, narovnané prstence v `images/cisla/f57v_pasy.jpg`, tabulky `data/f57v_prstence.tsv` a `data/f57v_polozky.tsv`):

![f57v, čtyři prstence narovnané do pásů se společnou úhlovou osou](../../images/cisla/f57v_pasy.jpg)

Co obstálo:

- **Jednotlivé znaky jsou opravdu oddělené** mezerou od slova za sebou i od sebe (mezery 1,8° a 3,6°, uvnitř slov do 0,6°). Nejsou to čtení přepisovatele. Na skenu je položek „značky + slovo“ ještě o pět víc než v přepisu.
- **Osm kružnic má jeden střed** s přesností na tři body, tedy kružítko a jeden vpich.
- **Dvojice `o d` a `s y`** stojí v prvním a třetím prstenci skoro nad sebou (posun 4,4° a 5,4°). Náhodou by to vyšlo asi jednou z tisíce, ale hledalo se to až po nápovědě.

![f57v, dvojice o d a s y v prvním a třetím prstenci skoro nad sebou](../../images/cisla/f57v_od_sy.jpg)
- **Zásoba značek** čtvrtého prstence je táž jako v řadě sedmnácti (24 z 28 jednotlivých znaků).

Co neobstálo:

- **Prstence vůči sobě zarovnané nejsou.** Proti značce řady nestojí pravidelně slovo ze sousedního prstence: vzdálenost značky od nejbližšího začátku slova je stejná jako při libovolném pootočení prstence (43 až 99 % pootočení je stejně dobrých). Stránka tedy není převodní tabulka, která se čte po paprsku.
- **Čtyři čtvrtiny nenesou stejná slova.** Proti téže značce ve čtyřech opakováních nestojí stejná ani podobná slova o nic častěji než při posunu čtvrtin. Text prvního a třetího prstence běží dokola jako souvislý řádek.
- **Značky nejsou vynesené na dílky.** Rozteč kolísá od 2,5° do 8,0° a sleduje šířku znaku; jsou psané jako text. Dělicí čárky, vpichy na obvodu, šipka ani ukazatel na stránce nejsou a nic nenaznačuje otočnou část.
- **Slovo za značkami nezačíná první a nekončí poslední značkou.** Sedí to jen u `[o][d] okeeod` (a napůl u `[l][o] lkeeol`, které stojí hned za ním): 1 z 15 položek, při zamíchání slov vyjde stejně nebo víc ve 30 % případů. Moje pozorování od oka neplatí.
- Čtvrtý prstenec řadu neopakuje a pořadí řady sedmnácti nedrží.

Co z toho zbývá: stránka je výjimečná tím, **co** na ní stojí (řada značek čtyřikrát, třetina kusů jednotlivé znaky, značky po dvou před slovem), ne tím, **jak** je to rozmístěné. [Jako nákres pomůcky, na které se proti značce odečte slovo](../../remotefox_analyza_kola_pokusy.md#je-f57v-nakres-kotouce-na-kterem-se-proti-znacce-cte-slovo), neobstála. Obstála jako text, který značky vyjmenovává a klade vedle slov, tedy spíš výklad o značkách než stupnice.

## Je f66r slovník? (znak ↔ slovo)

Otázka RemoteFox: dva sloupce vedle sebe, slova a znaky, [vypadají jako slovník](../../remotefox_analyza_kola_pokusy.md#je-f66r-slovnik-znak-slovo). Test: `scripts/archive/analysis/glossary_f66r.py`, výpis `data/results/2026-10-02_glossary_f66r/glossary_f66r_run.txt`. Polohy slov vůči znakům jsou odečtené ze skenu (`docs/pozorovani/cisla.md`) a přeměřené (`docs/pozorovani/skeny_dluhy.md`, oddíl B3, tabulka `data/f66r_sloupce.tsv`): dvanáct slov z patnácti sedí jednoznačně, tři stojí na hraně mezi dvěma znaky (`saiin`, `qolsa`, `raral`). Kontrola: tatáž slova rozdaná znovu mezi svá místa.

![f66r, středy slov a znaků v levém okraji a účaří řádků textu](../../images/znacky/f66r_sloupce_polohy.jpg)

| slovo | znak u něj | znak pod ním |
|---|---|---|
| `rary` | `y` | `o` |
| `sals` | `s` | `sh` |
| `qor` | `y` | `d` |
| `dary` | `f` | `@169` |
| `ykeol` | `x` | `air` |
| `saly` | `sh` | `y` |
| `salf` | `f` | `f` |
| `fary` | `y` | `o` |
| `qotesy` | `d` | `s` |
| `ykaly` | `c` | `@172` |
| `doly` | `x` | `t` |
| `saiin` | `o` | `@195` |
| `qokal` | `r` | `t` |
| `qolsa` | `o` | `x` |
| `raral` | `p` | `d` |

| co se měřilo | f66r | při novém rozdání | stejně nebo víc |
|---|---|---|---|
| slovo končí znakem, u kterého stojí | 4 z 15 | 1,7 | 3 % |
| slovo končí tím znakem nebo znakem pod ním | 5 z 15 | 2,2 | 2 % |
| slovo tím znakem začíná | 1 z 15 | 1,7 | 86 % |
| slova u stejné dvojice znaků jsou si podobná | 0,75 | 0,25 | 6 % |
| slovo stojí v řádku textu ve své výšce | 0 z 15 | 0,0 | |
| slovo o jeden znak jiné stojí v tom řádku | 2 z 15 | 1,2 | 34 % |

Co to říká:

- **Glosa k textu to není.** Žádné ze slov nestojí v řádku, vedle kterého je napsané, a na celé stránce jsou jen dvě z patnácti.
- **Slovník „jeden znak = jedno slovo“ to taky není.** Znaků je 34 a slov 15, a tentýž znak stojí u různých slov (`y` u `rary`, `qor` a `fary`; `f` u `dary` a `salf`).
- **Něco mezi slovem a znakem ale je.** Slovo končí znakem, u kterého stojí, čtyřikrát (`rary`·`y`, `sals`·`s`, `salf`·`f`, `fary`·`y`), a mezi tím jsou oba nejpodivnější konce, `-s` a `-f`, které se jinak na konci slova skoro nevyskytují. Obě slova u dvojice znaků `y o` jsou `rary` a `fary`.
- Je to slabé: patnáct slov a osm zkoušených měr. Náhoda 2 až 3 % u jedné míry z osmi není nález. Na nejistotě poloh číslo nestojí: čtyři shody jsou u slov, která sedí jednoznačně, a při posunu kteréhokoli ze tří hraničních slov na sousední znak zůstává 4 z 15 (při novém rozdání 1,66; stejně nebo víc 3,3 %).

Nejbližší čtení, které tomu odpovídá: ne slovník významů, ale **tabulka příkladů ke značkám**, tedy u značky slovo, které jí končí. Tak vypadá slabikář nebo klíč k zápisu: značka a vzorové slovo.

## Co z toho plyne

- Tři stránky sdílejí zásobu značek, které se v běžném textu skoro nevyskytují. Kruh na f57v je nejúplnější (sedmnáct značek), sloupce na f49v a f66r z ní berou část.
- Na f49v se bere pět značek za úvodní značkou, pořád stejných a ve stejném pořadí, a někdo je očísloval 1 až 5. Pořadí ale není pořadí kruhu.
- Sloupec slov na f66r je psaný stejnou rukou a inkoustem jako text a stojí u každého druhého až třetího znaku sloupce, bez pravidelného kroku.
- Obsah řádku se podle značky nepozná. Jestli je to nastavení pomůcky pro řádek, mění něco, co naše míry nevidí, nebo je řádků na jednu značku moc málo (tři až pět).

## Hledání dalších míst

Celý přepis (`docs/pozorovani/znacky_nastaveni.md`, `scripts/archive/analysis/setting_marks.py`) a okraje 207 skenů (`docs/pozorovani/okraje_skenu.md`):

- **Další sloupec značek u řádků není.** Řada `o r y e` se svisle ani vodorovně nikde nevrací, kus sedmnáctky z f57v o čtyřech a více znacích taky ne.
- **[Stupnice uvnitř kreseb](../archiv/EXPERIMENTY_do_2026-10-29.md#pocitaji-stupnice-uvnitr-kreseb):** vnější prstenec f67r2 (skupiny svislých čárek přeškrtnutých vodorovnou, mezi nimi tečky a kroužky), f67v (rámečky se třemi až pěti drobnými znaky), rozety (malý kruh se skupinami po třech čárkách), f70r1 (devět kroužků za sebou), f69r (šest jednotlivých znaků mezi cípy hvězdy). Počty jsou spočítané v `docs/pozorovani/skeny_dluhy.md`, oddíl C: f67r2 má 12 hřebenů po 4 až 8 zoubcích a nejméně 23 krátkých skupin po 2 až 4 čárkách; f67v má 24 viditelných rámečků, v každém čtyři značky do kříže, a nejsou to písmena; malý kruh na rozetách má 8 skupin po třech čárkách; řada kroužků na rozetách má 8 až 9 kroužků, na f70r1 jich je 9; na f69r je navíc pruh se šesti skupinami čárek. Žádná řada počtů neroste po jedné jako počítadlo a sedmnáctka se neobjevuje nikde.

![f67v, všech 24 viditelných rámečků zvětšených, s úhlem začátku](../../images/znacky/f67v_ramecky_24.jpg)

![f70r1, řada kroužků na začátku vnějšího prstence](../../images/znacky/f70r_rada_krouzku_zvetsena.jpg)
- **První znak řádku krokuje.** Pod sebou skoro nikdy nestojí stejný první znak (267 proti čekaným 492), o dva řádky níž naopak častěji (569). A střídání má směr: `q` nad `ch` 37krát a obráceně 12krát, `q` nad `y` 41 ku 18, `y` nad `d` 58 ku 33. Při náhodném otočení dvojic taková nesouměrnost nevyjde ani jednou z tisíce. Pevný cyklus to není, ale chová se to jako značka, která se s každým řádkem posouvá, tedy totéž co sloupec na f49v, jen napsané přímo v řádku.

## Co ověřit

Hotové (`docs/pozorovani/skeny_dluhy.md`): sken f49v ve dvojnásobném rozlišení je stažený a `e` ani oblouček ze sloupce v kruhu protějšek nemají; kusy téže řady jinde v přepisu ani na okrajích skenů nestojí (oddíl „Hledání dalších míst“ výš).

Zbývá:

1. Kdo a kdy psal číslice 1 až 5 na f49v. Tvar ukazuje na ruku foliace, odstín ne; chce to literaturu nebo paleografa.
2. Proč sloupec na f49v bere z kruhu právě místa 1, 4, 9, 12 a 15 a k nim dva znaky, které v kruhu nejsou.
3. Čtyři opakování řady na f57v proti čtyřem postavám uprostřed: kde řada začíná.
4. Další listy herbáře jsou ve složce jen v polovičním rozlišení (šířka 1500 bodů); co se o nich dřív psalo jako „na skenu nejde poznat“, se po stažení v plném rozlišení může změnit.
