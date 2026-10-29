# Tři kontroly očima na skenech

Psáno 2. 10. 2026. Tři věci, které se nedají spočítat z přepisu a musí se prohlédnout na skenech. Obrázky jsou v `images/ocima/`.

Krátce:

1. **Kusy rostlin se stejným popiskem si podobné nejsou.** Ze 19 dvojic se stejným slovem jsou podobné 3, z 19 náhodných dvojic 4.
2. **[Znaky ve sloupci na f66r](rada_znacek.md#f66r-stejne-znaky-poradi-neprukazne) stojí u řádků textu, skoro jeden na řádek, ale s řádkem nemají nic společného.** Nejsou to první písmena řádků ani písmena z řádků.
3. **Z deseti nejsilnějších [paralelních míst](../gramatika/PARALELY.md) nevypadá jako opis žádné.** Tři jsou „možná“, sedm nic.

## 1. Jsou si kusy rostlin se stejným popiskem podobné?

### Co jsem brala

Farmaceutický oddíl (f88r–f89v2, f99r–f102v2) má v `docs/popisky/` [225 popisků](../archiv/SIFRA_2026-10-13.md#popisky): 189 u kusu rostliny, 36 u nádoby. Pět z nich nemá v `data/labels/` obdélník a vypadlo (žádný není opakované slovo).

Slov, která tu stojí aspoň dvakrát, je dvanáct. Počítám i slovo uvnitř víceslovného popisku, stejně jako `docs/popisky/SLOVA.md`:

| slovo | kolikrát | kde |
|---|---|---|
| `okol` | 4 | f88r 10, f89r2 7 (`okol shol dy`), f101v 10, f102v2 7 |
| `otoldy` | 3 | f89r1 4, f99r 14, f99v 2 |
| `otaldy` | 2 | f101v 2, f88r 7 (u nádoby) |
| `otory` | 2 | f102v2 8, f89v2 7 (u nádoby) |
| `okeody` | 2 | f102v1 2, f102v1 3 |
| `oky` | 2 | f99r 4, f99r 19 |
| `otaly` | 2 | f88r 6, f99v 6 |
| `otoky` | 2 | f88r 5, f99v 9 |
| `okaiin` | 2 | f88v 9, f89r1 9 (`okaiin dan`) |
| `chor` | 2 | f102v2 4, f99v 20 (`chor olekor`) |
| `dar` | 2 | f99r 26, f99v 5 (`dar ary`) |
| `otor` | 2 | f88r 14 (`otor am`), f99v 3 (`otor chy`) |

To dává 19 dvojic (`okol` 6, `otoldy` 3, ostatní po jedné).

### Jak jsem posuzovala

Skript vyřízl okolí každého popisku (popisek zakrytý šedým obdélníkem), ke každé dvojici se stejným slovem vylosoval jednu náhodnou dvojici z týchž dvou stránek a téhož druhu (kus rostliny / nádoba), všech 38 dvojic zamíchal a očísloval. Posoudila jsem všech 38 naslepo: stejné / podobné / různé podle tvaru kořene, barvy a listů. Klíč jsem otevřela až potom.

Slepota není úplná: seznam slov jsem před posuzováním viděla. Při posuzování jsem ale nevěděla, která dvojice je která, a popisek byl zakrytý.

### Výsledek

| | dvojic | stejné | podobné | různé | stejné nebo podobné |
|---|---|---|---|---|---|
| stejný popisek | 19 | 1 | 2 | 16 | 3 (16 %) |
| náhodné dvojice | 19 | 0 | 4 | 15 | 4 (21 %) |

Dvojice se stejným popiskem nejsou podobnější než náhodné. Kořeny v tomhle oddílu jsou si podobné často samy od sebe (hnědý nebo oranžový kořen s prsty), takže „podobné“ vyjde u každé páté dvojice bez ohledu na slovo.

Jediná dvojice, kterou jsem označila „stejné“, je `dar` (f99r 26) a `dar ary` (f99v 5): na obou tmavě červený klobouk se stékajícími prsty. Jsou to rub a líc téhož listu.

![dar na f99r a dar ary na f99v: dvakrát tmavě červený kořen se stékajícími prsty](../../images/ocima/dvojice_dar.jpg)

Dvě „podobné“:

![otoldy na f99r a f89r1: dva nazelenalé kořeny prohnuté do oblouku](../../images/ocima/dvojice_otoldy.jpg)

![otaly na f88r a f99v: dva světlé kořeny s dlouhými prsty](../../images/ocima/dvojice_otaly.jpg)

Tři „různé“. Dvě z nich jsou stejné slovo dvakrát na téže stránce, a přesto u něj stojí jiná věc:

![okol na f88r a f101v: pařez s oranžovými kořínky a malá hlízka s listem](../../images/ocima/dvojice_okol.jpg)

![oky dvakrát na f99r: hřebínek světlých kořínků a tmavě hnědý kořen](../../images/ocima/dvojice_oky.jpg)

![okeody dvakrát na f102v1: vějíř s růžovou cibulí a oranžově pruhované kořeny](../../images/ocima/dvojice_okeody.jpg)

Pro srovnání dvě náhodné dvojice (různá slova), které vyšly jako podobné:

![náhodná dvojice cheody a orald: dva oranžovohnědé kořeny](../../images/ocima/nahodna_podobna_1.jpg)

![náhodná dvojice osain a cheody: dva oranžovočervené kořeny](../../images/ocima/nahodna_podobna_2.jpg)

`okol` stojí čtyřikrát a všech šest dvojic je různých: pařez s oranžovými kořínky (f88r), ležatý olivový kořen (f89r2), malá oranžová hlízka s listem (f101v), zelené listy (f102v2). `otoldy` stojí třikrát: dvě dvojice různé, jedna podobná.

### Dvojice se stejným popiskem

Číslo je pořadí v zamíchané sadě. „č.“ je číslo popisku na stránce (nadpis `## N.` v `docs/popisky/<stránka>.md`).

| # | slovo | první kus | druhý kus | verdikt | co je vidět |
|---|---|---|---|---|---|
| 22 | `chor` | f99v č. 20 `chor olekor` | f102v2 č. 4 `chor` | **různé** | okrový třásnitý kořen proti tmavému lístku a chlupatému kořenu |
| 28 | `dar` | f99r č. 26 `dar` | f99v č. 5 `dar ary` | **stejné** | oba tmavě červený klobouk se stékajícími prsty |
| 1 | `okaiin` | f89r1 č. 9 `okaiin dan` | f88v č. 9 `okaiin` | **různé** | oba světlé dlouhé kořeny, jeden stočený do smyčky, druhý uzlovitý s listem |
| 14 | `okeody` | f102v1 č. 3 `okeody` | f102v1 č. 2 `okeody` | **různé** | vějířovitý bílý kořen s růžovou cibulí proti oranžově pruhovaným kořenům |
| 3 | `okol` | f89r2 č. 7 `okol shol dy` | f88r č. 10 `okol` | **různé** | ležatý olivový kořen proti pařezu s oranžovými kořínky |
| 12 | `okol` | f88r č. 10 `okol` | f101v č. 10 `okol` | **různé** | pařez s oranžovými kořínky proti malé oranžové hlízce s velkým listem |
| 20 | `okol` | f102v2 č. 7 `okol` | f101v č. 10 `okol` | **různé** | listy různých tvarů; vpravo navíc oranžová hlízka |
| 21 | `okol` | f89r2 č. 7 `okol shol dy` | f102v2 č. 7 `okol` | **různé** | ležatý olivový kořen proti zeleným listům |
| 25 | `okol` | f88r č. 10 `okol` | f102v2 č. 7 `okol` | **různé** | pařez s kořínky proti zeleným listům |
| 29 | `okol` | f89r2 č. 7 `okol shol dy` | f101v č. 10 `okol` | **různé** | ležatý olivový kořen proti oranžové hlízce s listem |
| 7 | `oky` | f99r č. 19 `oky` | f99r č. 4 `oky` | **různé** | hřebínek světlých kořínků proti tmavě hnědému kořenu |
| 33 | `otaldy` | f101v č. 2 `otaldy` | f88r č. 7 `otaldy` | **různé** | velké zelené listy proti oranžovým propleteným kořenům (jeden u nádoby) |
| 19 | `otaly` | f88r č. 6 `otaly` | f99v č. 6 `otaly` | **podobné** | oba světlé až olivové kořeny s mnoha dlouhými prsty |
| 4 | `otoky` | f99v č. 9 `otoky` | f88r č. 5 `otoky` | **různé** | červeně pruhovaný kužel proti hnědému vřetenu |
| 2 | `otoldy` | f99r č. 14 `otoldy` | f89r1 č. 4 `otoldy` | **podobné** | oba nazelenalé, prohnuté do oblouku |
| 6 | `otoldy` | f99r č. 14 `otoldy` | f99v č. 2 `otoldy` | **různé** | světle zelená hlíza proti červenému kůlu |
| 37 | `otoldy` | f99v č. 2 `otoldy` | f89r1 č. 4 `otoldy` | **různé** | červený kůl s vlásky proti zelenohnědému oblouku |
| 5 | `otor` | f88r č. 14 `otor am` | f99v č. 3 `otor chy` | **různé** | pařez s oranžovými kořínky proti červenému kůlu s vlásky |
| 26 | `otory` | f89v2 č. 7 `otory` | f102v2 č. 8 `otory` | **různé** | oranžový smyčkovitý kořen proti zeleným listům (jeden u nádoby) |

### Náhodné dvojice

| # | první kus | druhý kus | verdikt | co je vidět |
|---|---|---|---|---|
| 8 | f99v č. 18 `okechy` | f99r č. 22 `cheotchy` | **různé** | růžový pařez proti světlému trsu dlouhých vláken |
| 9 | f101v č. 18 `olaran` | f102v2 č. 13 `sarol` | **různé** | dlouhé úzké listy proti laločnatému listu |
| 10 | f88r č. 6 `otaly` | f102v2 č. 9 `okody` | **různé** | světlý propletený kořen proti hnědému chomáči a zubatému listu |
| 11 | f99r č. 31 `dam` | f99v č. 21 `okeodor` | **podobné** | oba světle hnědé, dvoudílné, s třásněmi |
| 13 | f99v č. 6 `otaly` | f102v2 č. 8 `otory` | **různé** | olivový pavoukovitý kořen proti zeleným listům |
| 15 | f99r č. 5 `salo` | f99r č. 24 `okos` | **různé** | žebrovaný kořen proti tečkovanému propletenému |
| 16 | f89r2 č. 12 `cheody` | f88r č. 3 `orald` | **podobné** | oba oranžovohnědé kořeny s několika silnými prsty |
| 17 | f102v1 č. 3 `okeody` | f102v1 č. 7 `ypcholdy` | **různé** | vějíř a růžová cibule proti okrovému kořenu mezi dvěma listy |
| 18 | f88r č. 1 `otorchety` | f101v č. 1 `sairaly` | **různé** | světlý svazek kořínků proti červeným květům na stonku (jeden u nádoby) |
| 23 | f99v č. 13 `sary` | f88r č. 4 `oldar` | **různé** | tmavě hnědá hvězdice proti hnědému kořenu se světlými kořínky |
| 24 | f88r č. 9 `dary` | f99v č. 11 `oeeesary` | **různé** | hnědý kořen s dlouhými vlákny proti světlému žebrovanému |
| 27 | f89r1 č. 3 `oldam` | f99r č. 26 `dar` | **různé** | světle oranžový chlupatý kořen proti tmavě červenému |
| 30 | f88v č. 8 `cheosdy` | f89r1 č. 9 `okaiin dan` | **různé** | zelený list a červený kořen proti světlému stočenému kořenu |
| 31 | f102v2 č. 16 `osain` | f89r2 č. 12 `cheody` | **podobné** | oba oranžovočervené kořeny s tlustým tělem a prsty |
| 32 | f88r č. 2 `osal` | f101v č. 10 `okol` | **různé** | světlý svazek proti oranžové hlízce s listem |
| 34 | f99v č. 6 `otaly` | f89r1 č. 2 `qkol` | **různé** | olivový pavoukovitý kořen proti tlusté růžové mrkvi |
| 35 | f89r2 č. 17 `ofakal` | f101v č. 17 `odor` | **podobné** | u obou zelený list se zoubkovaným okrajem |
| 36 | f99v č. 5 `dar ary` | f88r č. 14 `otor am` | **různé** | malý tmavě červený kořen proti pařezu s oranžovými kořínky |
| 38 | f102v2 č. 13 `sarol` | f89v2 č. 7 `otory` | **různé** | laločnatý list proti oranžovému smyčkovitému kořenu (jeden u nádoby) |

### Slova, která stojí u kusu rostliny a zároveň jinde

Tady není co prohlížet, stačí výčet. 44 slov stojí u kusu rostliny nebo nádoby a zároveň jako popisek mimo farmaceutický oddíl. Z dvanácti opakovaných slov výše je to devět:

| slovo | u rostliny / nádoby | jinde |
|---|---|---|
| `otaly` | 2 | 7: šest postav v zodiaku (f70v1, f70v2, f72v3 dvakrát, f73r dvakrát), jedna trubka (f84r) |
| `oky` | 2 | 6: hvězda (f68r3), čtyři postavy v zodiaku, růžice |
| `okol` | 4 | 3: f67v1, postava v zodiaku (f73v), postava v lázni (f82v) |
| `okeody` | 2 | 3: postavy v zodiaku (f72v2, f73r, f73v) |
| `dar` | 2 | 3: f67v1, f69r, trubka (f78r) |
| `okaiin` | 2 | 3: dvě postavy v zodiaku, trubka (f83v) |
| `otaldy` | 2 | 1: postava v zodiaku (f70v2) |
| `otoldy` | 3 | 1: růžice |
| `otor` | 2 | 1: hvězda (f68r1) |

Z těch, co stojí u rostliny jen jednou: `otar` je ještě u hvězdy a čtyř postav v zodiaku, `otal` u pěti postav a trubky, `okary` u tří postav a v růžici, `otol` u hvězdy, dvou trubek a v růžici.

Stejné slovo tedy stojí u kořene, u hvězdy, u ženy v zodiaku i u trubky. Skoro všechna tato slova začínají `ok-` nebo `ot-` (výjimka je `dar`), tedy patří k nejběžnějšímu typu popisku v celé knize.

### Co z toho plyne

Slovo u kusu rostliny se nechová jako jméno rostliny ani jako jméno tvaru („kořen“, „list“): stejné slovo stojí u věcí, které si nejsou podobné, a to i na téže stránce. Vzorek je malý (19 dvojic) a opakují se skoro jen slova typu `ok-`/`ot-`; o vzácných slovech, která stojí jen jednou, tahle kontrola neříká nic.

## 2. Sloupec znaků na f66r

![f66r, levá část stránky: vlevo sloupec slov, vedle sloupec znaků, vpravo text; červená čísla jsou řádky textu](../../images/ocima/f66r_sloupec_radky.jpg)

Text má 32 řádků v pěti odstavcích (lokusy f66r.50–81; odstavce začínají na řádcích 1, 8, 14, 18, 21). Sloupec znaků má v přepisu 34 znaků (f66r.16–49), sloupec slov 15 slov (f66r.1–15).

### Stojí znaky u řádků?

Ano. **U prvních sedmnácti řádků stojí přesně jeden znak ve výšce každého řádku.** Mezi odstavci (za řádkem 13) je ve sloupci stejná mezera jako v textu. Sloupec byl tedy psán podle řádků, ne jako samostatný seznam.

Ve spodní polovině (řádky 18–32) je znaků 17 na 15 řádků, tedy o dva víc:

- u řádku 18 stojí dva: `o` nahoře ve výšce velkého počátečního znaku odstavce a `d` pod ním u základny řádku;
- mezi řádky 23 a 26 jsou čtyři znaky (`x`, `t`, `o`, `@195;`) na tři řádky. `@195;` je malý slabý háček těsně pod `o`; přiřadila jsem oba k řádku 25.

Od řádku 23 dolů znaky stojí o něco výš než řádek a přiřazení může být o jeden řádek posunuté.

[Slova v levém sloupci](rada_znacek.md#sloupec-slov-na-f66r) mají vlastní krok, zhruba jedno na dva řádky (rozestupy 130–180 bodů skenu, řádky 60–80). Řádků se nedrží přesně: pět z patnácti stojí mezi dvěma řádky. Na mezery mezi odstavci neberou ohled.

### Tabulka

„Slovo“ je slovo z levého sloupce, pokud stojí v té výšce (kurzívou poznámka, když stojí mezi dvěma řádky).

| řádek | lokus | znak | slovo | první slovo řádku | první znak | znak = první znak? | znak je v řádku? | poslední slovo |
|---|---|---|---|---|---|---|---|---|
| 1 ¶ | f66r.50 | `y` | `rary` | `pdaiin` | `p` | ne | ano | `okedals` |
| 2 | f66r.51 | `o` | | `sair` | `s` | ne | ano | `qokshd` |
| 3 | f66r.52 | `s` | `rals` | `ykshedy` | `y` | ne | ano | `chckhy` |
| 4 | f66r.53 | `sh` | | `shdy` | `sh` | **ano** | ano | `ar` |
| 5 | f66r.54 | `y` | `qor` | `qokeeody` | `q` | ne | ano | `kodary` |
| 6 | f66r.55 | `d` | | `ykeeody` | `y` | ne | ano | `rotaiin` |
| 7 | f66r.56 | `o` | | `dsheol` | `d` | ne | ano | `sheodaiin` |
| 8 ¶ | f66r.57 | `f` | `dary` | `tocpheey` | `t` | ne | ne | `okyd` |
| 9 | f66r.58 | `@169;` | | `dsholdaiir` | `d` | ne | ne | `ykol` |
| 10 | f66r.59 | `x` | `ykeol` | `qo` | `q` | ne | ne | `dard` |
| 11 | f66r.60 | `air` | | `shor` | `sh` | ne | ne | `kardy` |
| 12 | f66r.61 | `d` | | `qokchey` | `q` | ne | ano | `okedy` |
| 13 | f66r.62 | `sh` | `saly` *(mezi 12 a 13)* | `ol` | `o` | ne | ne | `daiin` |
| 14 ¶ | f66r.63 | `y` | | `pchof` | `p` | ne | ano | `ofaram` |
| 15 | f66r.64 | `f` | `salf` *(mezi 14 a 15)* | `dalcheeeky` | `d` | ne | ne | `cheal` |
| 16 | f66r.65 | `f` | | `dor` | `d` | ne | ano | `ry` |
| 17 | f66r.66 | `y` | `fary` | `shor` | `sh` | ne | ano | `shes` |
| 18 ¶ | f66r.67 | `o`, `d` | | `psheody` | `p` | ne | ano | `dair` |
| 19 | f66r.68 | `s` | `qotesy` *(mezi 18 a 19)* | `sair` | `s` | **ano** | ano | `dor` |
| 20 | f66r.69 | `f` | | `tosheo` | `t` | ne | ne | `oly` |
| 21 ¶ | f66r.70 | `c` | `ykaly` | `todeeey` | `t` | ne | ano | `daly` |
| 22 | f66r.71 | `@172;` | | `saiir` | `s` | ne | ne | `kechody` |
| 23 | f66r.72 | `x` | `doly` | `sshedy` | `s` | ne | ne | `chey` |
| 24 | f66r.73 | `t` | | `ysheeod` | `y` | ne | ano | `dor` |
| 25 | f66r.74 | `o`, `@195;` | `saiin` | `ydaiin` | `y` | ne | ano | `otam` |
| 26 | f66r.75 | `l` | | `tcheo` | `t` | ne | ano | `ol` |
| 27 | f66r.76 | `r` | `qokal` *(mezi 26 a 27)* | `daiin` | `d` | ne | ne | `otchdy` |
| 28 | f66r.77 | `t` | | `qokey` | `q` | ne | ne | `ldy` |
| 29 | f66r.78 | `o` | `qolsa` | `dor` | `d` | ne | ano | `lodaiin` |
| 30 | f66r.79 | `x` | | `sheol` | `sh` | ne | ne | `cphedy` |
| 31 | f66r.80 | `p` | | `daiin` | `d` | ne | ne | `dkar` |
| 32 | f66r.81 | `d` | `raral` *(mezi 31 a 32)* | `lchey` | `l` | ne | ano | `shckhar` |

¶ = začátek odstavce.

### Je znak totožný s prvním znakem řádku?

Ne. Shoduje se u 2 řádků z 32 (řádek 4 `sh`, řádek 19 `s`). Když znaky sloupce zamíchám, vyjde průměrně 2,2 shody. Je to přesně náhoda. Posun o jeden nebo dva řádky nahoru či dolů nepomůže (2 až 3 shody, při zamíchání 2,1).

### Je znak aspoň někde v řádku?

U běžných znaků (`o`, `y`, `d`, `s`) to nic neříká, jsou skoro v každém řádku. Rozhodují vzácné:

- `f` stojí u čtyř řádků (8, 15, 16, 20). V řádku samém je jen u jednoho (16). V textu je `f` na 5 řádcích z 32.
- `x` stojí u tří řádků (10, 23, 30). Není ani v jednom. V textu je `x` na dvou řádcích (15 a 13), u nichž ve sloupci nestojí.
- `p` stojí u řádku 31, který žádné `p` nemá. Řádky, které `p` začínají (1, 14, 18), mají ve sloupci `y`, `y`, `o`.

Znak ve sloupci tedy není vytažený z řádku.

### Mají řádky se stejným znakem něco společného?

Nenašla jsem nic.

| znak | řádky | první slova | poslední slova |
|---|---|---|---|
| `y` | 1, 5, 14, 17 | `pdaiin`, `qokeeody`, `pchof`, `shor` | `okedals`, `kodary`, `ofaram`, `shes` |
| `o` | 2, 7, 18, 25, 29 | `sair`, `dsheol`, `psheody`, `ydaiin`, `dor` | `qokshd`, `sheodaiin`, `dair`, `otam`, `lodaiin` |
| `d` | 6, 12, 18, 32 | `ykeeody`, `qokchey`, `psheody`, `lchey` | `rotaiin`, `okedy`, `dair`, `shckhar` |
| `f` | 8, 15, 16, 20 | `tocpheey`, `dalcheeeky`, `dor`, `tosheo` | `okyd`, `cheal`, `ry`, `oly` |
| `x` | 10, 23, 30 | `qo`, `sshedy`, `sheol` | `dard`, `chey`, `cphedy` |
| `s` | 3, 19 | `ykshedy`, `sair` | `chckhy`, `dor` |
| `sh` | 4, 13 | `shdy`, `ol` | `ar`, `daiin` |
| `t` | 24, 28 | `ysheeod`, `qokey` | `dor`, `ldy` |

Žádná skupina nemá stejné první slovo ani stejnou koncovku posledního slova. Nejblíž je `o`: dva z pěti řádků končí na `-daiin`. Ale `-aiin` končí i řádky 6 a 13, které mají jiný znak.

Dva řádky začínají `dor` (16 a 29): ve sloupci `f` a `o`. Dva začínají `daiin` (27 a 31): `r` a `p`. Dva začínají `shor` (11 a 17): `air` a `y`. Dva `sair` (2 a 19): `o` a `s`. Stejný začátek řádku tedy znak neurčuje.

Začátky odstavců mají `y`, `f`, `y`, `o` + `d`, `c`. Dvakrát `y`, jinak nic. Dvojitý znak u řádku 18 je jediné místo, kde sloupec na začátek odstavce nějak reaguje.

### Shrnutí

Sloupec znaků je značení řádků: jeden znak na řádek, ve výšce řádku, s mezerou tam, kde je mezera v textu. Hodnota znaku ale s obsahem řádku nesouvisí žádným způsobem, který jsem zkoušela (první znak, znak v řádku, první slovo, konec řádku, začátek odstavce). Sloupec slov vlevo má vlastní krok a k řádkům přiléhá jen volně.

## 3. Deset nejsilnějších paralelních míst

U každé dvojice jsem na skenu našla oba řádky a prohlédla okolí (tři řádky nad a pod, celou stránku zmenšenou). Hledala jsem tři věci: stejné místo na stránce, podobná kresba, stejné rozložení na řádku.

**Výsledek: opis 0, možná 3, nic 7.**

| # | dvojice | váha | verdikt |
|---|---|---|---|
| 1 | f82r.6 ↔ f83v.4 | 35 | nic |
| 2 | f76v.8 ↔ f78r.23 | 33 | nic |
| 3 | f106r.19 ↔ f113v.49 | 33 | nic |
| 4 | f79r.2 ↔ f81r.12 | 33 | možná |
| 5 | f76v.18 ↔ f79r.24 | 32 | nic |
| 6 | f46v.6 ↔ f76r.23 | 31 | nic |
| 7 | f82r.1 ↔ f102v2.35 | 31 | možná |
| 8 | f108v.4 ↔ f111r.40 | 30 | nic |
| 9 | f76r.17 ↔ f83r.24 | 30 | možná |
| 10 | f75r.42 ↔ f108r.9 | 30 | nic |

### 1. f82r.6 ↔ f83v.4: nic

Obě místa jsou uprostřed prvního odstavce stránky (f82r řádky 6–7 z 9, f83v řádky 4–5 z 8) a obě stránky mají vlevo nahoře ženu s trubkou. To ale platí pro většinu stránek lázní. Rozložení se neshoduje: na f82r je řádek rozdělený svislou trubkou uprostřed a řada začíná v levé půlce řádku 6; na f83v začíná až na konci řádku 4 dvěma slovy a pokračuje přes celý řádek 5. Zalomení padne jinam (za `chedol` proti za `qol oly`). Ze čtrnácti zarovnaných míst jsou doslova stejná čtyři (`qol`, `chedol`, `shedy`, a podobné `qokal`), všechno běžná slova lázní.

![řádek f82r.6](../../images/paralely/f82r.6.jpg)

![řádek f83v.4](../../images/paralely/f83v.4.jpg)

### 2. f76v.8 ↔ f78r.23: nic

Na f76v je řada uvnitř jednoho dlouhého řádku (předposlední řádek prvního odstavce). Na f78r je v úzkém sloupci vlevo od kresby bazénu a láme se přes dva krátké řádky (`roiin okeedy` | `qokeedy kedy qokeey qokedy olol`). Kresba vedle je jiná (žena u okraje proti bazénu se ženami). Společné je vzácné `roiin` a po něm slova na `-keedy`, kterých je tu plná stránka.

![řádek f76v.8 s řadou slov](../../images/paralely/f76v.8.jpg)

![řádek f78r.23 s řadou slov](../../images/paralely/f78r.23.jpg)

### 3. f106r.19 ↔ f113v.49: nic

Obě stránky jsou recepty s hvězdičkami na okraji a nic jiného na nich není, takže kresba nerozliší. f106r.19 je druhý řádek odstavce a řada na něm stojí od začátku řádku. f113v.49 je třetí řádek posledního odstavce a zároveň poslední řádek stránky; řada začíná až třetím slovem. Společné je vzácné `ltal` na konci a `qokeey` na začátku, mezi nimi tři slova na `-aiin`/`-ain`, každé jiné.

### 4. f79r.2 ↔ f81r.12: možná

![f79r, řádky 1–3, a f81r, řádky 11–13](../../images/ocima/paralela_f79r2_f81r12.jpg)

Jediná dvojice, kde se shoduje zalomení: **na obou stránkách je `loly` poslední slovo řádku a řada pokračuje na začátku dalšího.** Na f79r `… qol sheey qoteey loly` | `yshealdy rshedy qoteedy …`, na f81r `… ol sheedy qokeey loly` | `dchol shedy qotedy …`. `loly` je vzácné slovo a na konci řádku stojí oba dva případy.

Proti: řádky jsou jinak dlouhé (f79r devět slov, f81r šest, protože text obtéká trubku), takže stejné zalomení nevzniklo opsáním řádku slovo od slova. Na f79r je místo na druhém řádku stránky, na f81r uprostřed prvního odstavce. Tři slova před `loly` jsou si jen podobná, ne stejná. Obě stránky mají vlevo svislou řadu žen a trubek, ale jinou.

### 5. f76v.18 ↔ f79r.24: nic

Čtyři slova na `qo-` za sebou (`qockhedy qodeey qolkeedy qokedy` proti `qokshedy qolkeey qolkeedy qokedy`). Na f76v stojí od druhého slova třetího řádku odstavce, na f79r na začátku předposledního řádku odstavce. U obou je na okraji žena, jako skoro všude. Řada slov na `qo-` je v lázních běžná věc; váhu dělá vzácné `qolkeedy`.

![řádek f76v.18 se čtyřmi slovy na qo-](../../images/paralely/f76v.18.jpg)

![řádek f79r.24 se čtyřmi slovy na qo-](../../images/paralely/f79r.24.jpg)

### 6. f46v.6 ↔ f76r.23: nic

Jiný druh stránky: f46v je herbář s velkou rostlinou, f76r je stránka samého textu se sloupcem znaků na okraji. Na f46v je řada uvnitř šestého řádku (poslední plný řádek, než se text rozdělí kolem květů). Na f76r se láme přes konec řádku 23 na řádek 24. Stejná slova jsou `shedy olaiin` a `sheedy qokaldy`, mezi nimi na f76r tři slova navíc.

![řádek f46v.6](../../images/paralely/f46v.6.jpg)

![řádek f76r.23](../../images/paralely/f76r.23.jpg)

### 7. f82r.1 ↔ f102v2.35: možná

![f82r, první řádek stránky, a f102v2, řádky 35–36](../../images/ocima/paralela_f82r1_f102v2_35.jpg)

Nejdoslovnější z deseti: `qokeol daiin` … `okeeor cheey`, čtyři slova stejná písmeno od písmene, jen na f82r je mezi nimi navíc `shckhy`. **Na obou místech je řada rozdělená na dvě a dvě ve stejném bodě:** na f82r trubkou, která prochází řádkem, na f102v2 koncem řádku (`… qokeol daiin` | `okeeor cheey …`).

Proti: jsou to dva různé oddíly a dvě různé [ruce](../../PISARI.md) (lázně, ruka 2; farmacie, ruka 1). f82r.1 je úplně první řádek stránky pod kresbou žen, f102v2.35 je šestý řádek spodního odstavce pod kusy rostlin. Kresby nemají nic společného. `daiin` a `cheey` jsou běžná slova; vzácná jsou `qokeol` a `okeeor`. Jestli jedno místo opisuje druhé, pak přes hranici oddílů a písařů, a to by bylo jediné takové.

### 8. f108v.4 ↔ f111r.40: nic

Na f108v řada přechází přes hranici odstavců: `al keedy` jsou poslední dvě slova prvního odstavce a `polaiin okedain okal otchedy qokeedy` je začátek druhého (s hvězdičkou a velkým počátečním znakem). Na f111r stojí celá řada na začátku jednoho řádku uvnitř odstavce (`saiin al keey okedain otedy qokeokedy`). Co je na jedné stránce konec a začátek, je na druhé souvislý kus. Jako opis to nevypadá.

### 9. f76r.17 ↔ f83r.24: možná

![f76r, řádky 17 a 19, a f83r, konec odstavce a začátek pravého sloupce](../../images/ocima/paralela_f76r17_f83r24.jpg)

Zarovnání ze skriptu tohle místo ukazuje hůř, než na skenu vypadá. **Na obou stránkách stojí pět slov na začátku řádku:**

- f76r: `dcheedy qolchey qokeey qokeey chedy` (začátek řádku pod řádkem 17)
- f83r: `qokeedy qolchey qokeey qokedy chedy` (první řádek pravého sloupce, f83r.25)

Druhé, třetí a páté slovo jsou stejná, první a čtvrté se liší o jeden až dva znaky. Stejné místo na řádku, stejné pořadí. Tohle je z deseti dvojic nejblíž opisu.

Proti: na f83r tím začíná nový blok textu (sloupec vpravo od kresby se ženami a obloukem), na f76r je to řádek uprostřed dlouhého odstavce na stránce bez kreseb. `qokeey` a `chedy` patří k nejběžnějším slovům lázní; vzácné je jen `qolchey`. Pět běžných slov ve stejném pořadí na začátku řádku může být zvyk písaře, jak řádek začínat, stejně dobře jako opis.

### 10. f75r.42 ↔ f108r.9: nic

Různé oddíly a ruce (lázně, ruka 2; recepty, ruka 3). Na f75r je řada v krátkých řádcích vlevo od kresby bazénu a láme se za `dar` (`dshedy qokedy qokeedy qoteey qoteedy dar` | `yshedy chekar …`). Na f108r začíná posledním slovem řádku 9 a pokračuje řádkem 10. Stejná jsou dvě slova (`qoteey`, `chekar`), ostatní jen podobná. Zalomení ani místo na stránce se neshodují.

![řádek f75r.42](../../images/paralely/f75r.42.jpg)

![řádek f108r.9](../../images/paralely/f108r.9.jpg)

### Co z toho plyne

Výpočet v `docs/gramatika/PARALELY.md` říká, že okopírovaných řad je v knize nejvýš kolem deseti. Prohlídka ten strop snižuje: **žádná z deseti nevypadá jako řádek opsaný i s rozložením.** Tři stojí za pozornost (4, 7, 9) a u všech tří je to stejná věc: krátká řada čtyř až pěti slov, která stojí stejně vůči konci nebo začátku řádku. To se dá číst dvojím způsobem. Buď je to krátký opis, nebo zvyk, která slova stojí na kraji řádku. Druhé čtení sedí s tím, [co se o řádcích ví odjinud](../../VLASTNOSTI.md#radek-a-odstavec) (řádek se chová jako jednotka a jeho kraje mají vlastní slova).

Podobná kresba kolem obou míst není ani u jedné dvojice nad rámec toho, že stránky téhož oddílu vypadají podobně.

## Čím si nejsem jistá

- **Část 1: slepota.** Seznam opakovaných slov jsem znala předem. Posuzovala jsem podle čísel dvojic se zakrytým popiskem, ale úplně slepé to není. Hranice mezi „podobné“ a „různé“ je můj odhad; jiný posuzovatel by pár dvojic přehodil. Na závěru by to nic nezměnilo, dokud by nepřehodil většinu.
- **Část 1: který kus k popisku patří.** Brala jsem kus nejblíž popisku ve výřezu. U několika popisků stojí blízko dva kusy (kořen a list, nebo nádoba a kořen) a mohla jsem vzít nesprávný.
- **Část 1: velikost.** 19 dvojic, z toho šest od jediného slova `okol`. Rozdíl 3 proti 4 nic neznamená ani jedním směrem.
- **Část 2: řádky 23–31.** Znaky tu stojí mezi řádky a přiřazení může být o jeden řádek vedle. Řádky 1–17 jsou jisté. Na závěru (žádný vztah k obsahu) to nic nemění, zkoušela jsem i posun o řádek.
- **Část 2: čtení znaků.** Znaky sloupce beru z přepisu, ne z vlastního čtení. Na skenu jsou některé slabé (řádky 9, 10, 11, 25).
- **Část 3: f76r.17 ↔ f83r.24.** Řadu jsem přečetla na skenu jinak zarovnanou, než ji dává skript (pět slov na začátku řádku místo osmi slov přes zlom). Opírám se o přepis řádků f76r.19 a f83r.25; stálo by za to ověřit, že skript obě místa spojuje správně.
- **Část 3: „možná“.** Nemám srovnání, jak často se čtyři až pět stejných slov sejde na kraji řádku náhodou. Bez toho neumím říct, jestli tři „možná“ z deseti je hodně nebo málo.
