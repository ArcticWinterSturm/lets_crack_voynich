# Abeceda: co víme o každém znaku

Naše teorie o abecedě, znak po znaku. Co na kole stojí a co ne, kde přepis čte jinak než my, a co z toho plyne pro každý znak EVA. Kolo samo je rozebrané na stránce [Analýza kola](remotefox_analyza_kola.md); tady je totéž seřazené podle znaků, aby bylo vidět, u kterého znaku co víme a u kterého nic.

> !! **RemoteFox (11. 10. 2026): spousta znaků na [šifrovacím kole](remotefox_analyza_kola.md) prostě chybí, nebo jsou v přepisu špatně přepsané.** Chybí `a` jako písmeno (kolo má `aiin` a `ar`, a z rodiny `a` nemá `al` a `am`; [rámeček](remotefox_analyza_kola.md#co-stejny-krok-rika-o-zbytku-pisma)), chybí `q`, `ch`, `n`, `p` samo a všechny vysoké znaky v lavici (`cth`, `ckh`, `cph`, `cfh`). A přepis kola čte `c` tam, kde je `e`, `g` tam, kde je `m`, `I` tam, kde je `e`, `ch'` tam, kde je `sh`, dělí `saly`, `dydas` a `saiin` na kusy a `169v` vede jako jeden znak, i když jsou to dva ([tabulka čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)). Tahle stránka je proto, abychom to měli u každého znaku na jednom místě.

## Tabulka

Jeden řádek na znak EVA. *V knize* je počet glyfů v celém přepisu (všechny lokusy, slova s `?` vynechaná; lavice, vysoký znak v lavici a běh čárek jsou jeden glyf) a počet slov, ve kterých znak stojí. *Řada* jsou místa 1 až 17 v [řadě sedmnácti](remotefox_analyza_kola.md#druhy-prstenec-rada-sedmnacti), *prstence* říkají, jestli znak stojí sám jako značka a ve kterých slovech stojí uvnitř; *sloupec f66r* je [sloupec znaků před řádky](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole) na listu naproti (jeho znak 195 je počítaný jako 172). Řádky `I`, `iiii` a `air` dole jsou zvláštnosti přepisu, ne znaky abecedy: `I` píše přepis jednou v knize a čtyřikrát na kole (čteme `e`), `air` stojí ve sloupci f66r jako jedna položka. Ve třetím prstenci stojí 169 ještě jednou, ve dvojici, kterou přepis čte `vo` a my `v` a 169; v tabulce je pod `v`.

| znak | v knize: tokenů | slov s ním | řada (místa 1 až 17) | prstenec 1 | prstenec 3 | prstenec 4 | sloupec f66r |
|---|---|---|---|---|---|---|---|
| `a` | 14715 | 13971 | – | značka 1×; v `saly`, `ar`, `rkedam`, `sar`, `ddal`, `daiir` a 11 dalších | v `daiin`, `dkedar`, `aros`, `chedaiin`, `deeodal`, `kedar` a 5 dalších | v `aiin`, `ar`, `dar`, `teodar`, `otodal` | – |
| `b` | 15 | 15 | – | – | – | – | – |
| `c` | 133 | 132 | – | – | – | – | – |
| `d` | 13141 | 12652 | 3 | značka 2×; v `defo`, `rkedam`, `ddal`, `daiir`, `dshdy`, `dkals` a 4 dalších | značka 1×; v `daiin`, `okeeod`, `dkedar`, `chedaiin`, `deeodal`, `kedar` a 3 dalších | značka 2×; v `dar`, `teodar`, `otodal`, `oteeody` | 4× |
| `e` | 20313 | 14442 | 16 | v `soeos`, `okees`, `soefchees`, `okey`, `defo`, `rkedam` a 4 dalších | v `otey`, `ofchey`, `shes`, `okeeod`, `lkeeol`, `dkedar` a 4 dalších | značka 1×; v `teodar`, `sheky`, `oteeody` | 1× |
| `f` | 426 | 424 | 9 | značka 1×; v `soefchees`, `defo`, `ofol` | v `ofchey`, `yf` | značka 1× | 4× |
| `g` | 150 | 150 | – | – | – | – | – |
| `h` | 231 | 219 | – | – | – | – | – |
| `i` | 2591 | 2579 | – | – | – | – | – |
| `ii` | 4373 | 4372 | – | v `daiir`, `opaiin`, `saiin` | v `daiin`, `chedaiin`, `daiin`, `aiin` | v `aiin` | – |
| `iii` | 182 | 182 | – | – | – | – | – |
| `j` | 13 | 12 | – | – | – | – | – |
| `k` | 10152 | 10067 | 7 | značka 1×; v `okees`, `okey`, `rkedam`, `dkals`, `karody`, `okeey` a 4 dalších | značka 1×; v `okeeod`, `lkeeol`, `dkedar`, `kedar` | značka 1×; v `sheky` | – |
| `l` | 10609 | 10049 | 2 | značka 2×; v `saly`, `ofol`, `ddal`, `dkals`, `dal`, `okal` a 2 dalších | značka 1×; v `lkeeol`, `deeodal`, `dal`, `otal` | značka 5×; v `otodal` | 1× |
| `m` | 1064 | 1056 | 8 | značka 1×; v `rkedam`, `daram` | – | značka 1× | – |
| `n` | 6153 | 6151 | – | v `opaiin`, `saiin` | v `daiin`, `chedaiin`, `daiin`, `aiin` | v `aiin` | – |
| `o` | 25481 | 22065 | 1 | značka 4×; v `soeos`, `okees`, `soefchees`, `sos`, `okey`, `defo` a 9 dalších | značka 2×; v `otey`, `ofchey`, `okeeod`, `lkeeol`, `aros`, `deeodal` a 4 dalších | značka 2×; v `teodar`, `otodal`, `oteeody` | 5× |
| `p` | 1454 | 1444 | – | v `pchchy`, `opaiin` | – | – | 1× |
| `q` | 5417 | 5415 | – | v `qokar` | – | – | – |
| `r` | 7558 | 7280 | 4, 12 | značka 2×; v `ar`, `rkedam`, `sar`, `daiir`, `karody`, `daram` a 2 dalších | v `dkedar`, `aros`, `tchor`, `kedar`, `daro` | značka 3×; v `ar`, `dar`, `teodar` | 1× |
| `s` | 2797 | 2725 | – | značka 1×; v `saly`, `soeos`, `vs`, `okees`, `soefchees`, `sos` a 4 dalších | značka 1×; v `shes`, `aros` | značka 3× | 2× |
| `t` | 6046 | 6002 | 11 | v `yty`, `otey`, `oty` | v `otey`, `eeety`, `tchor`, `otal` | značka 1×; v `teodar`, `otodal`, `oteeody` | 2× |
| `u` | 8 | 8 | – | – | – | – | – |
| `v` | 11 | 11 | 5, 10 | značka 2×; v `vs` | značka 1×; v `vo` | značka 1× | – |
| `x` | 40 | 40 | 6 | – | značka 1× | značka 2× | 3× |
| `y` | 17833 | 16821 | 15 | značka 1×; v `saly`, `okey`, `yty`, `otey`, `dshdy`, `oty` a 4 dalších | značka 1×; v `otey`, `ofchey`, `yf`, `eeety` | značka 3×; v `sheky`, `oteeody` | 4× |
| `z` | 9 | 9 | – | – | – | – | – |
| `ch` | 11031 | 10703 | – | v `soefchees`, `pchchy` | v `ofchey`, `chedaiin`, `tchor` | – | – |
| `sh` | 4517 | 4480 | – | značka 1×; v `dshdy`, `shkeal`, `sher` | značka 1×; v `shes` | v `sheky` | 2× |
| `cth` | 918 | 917 | – | – | – | – | – |
| `ckh` | 897 | 895 | – | – | – | – | – |
| `cph` | 211 | 211 | – | – | – | – | – |
| `cfh` | 74 | 74 | – | – | – | – | – |
| `169` | 0 | 0 | 10 | – | – | – | 1× |
| `170` | 0 | 0 | 13 | – | – | značka 1× | – |
| `171` | 0 | 0 | 14 | – | – | značka 1× | – |
| `172` | 0 | 0 | 17 | – | značka 1× | – | 2× |
| `I` | 1 | 1 | – | – | – | – | – |
| `air` | 0 | 0 | – | – | – | – | 1× |
| `iiii` | 1 | 1 | – | – | – | – | – |

Skript `scripts/abeceda_table.py`, výpis `data/abeceda_table_run.txt`.

## `a`

- **Na kole jako písmeno není.** V řadě sedmnácti nestojí, ve čtvrtém prstenci jen uvnitř `aiin` a `ar`, v prvním jednou jako značka těsně před `r` (nejspíš `ar` psané zvlášť). Rámeček [na tabulce chybí `a`](remotefox_analyza_kola.md#co-stejny-krok-rika-o-zbytku-pisma).
- **Rodina `a`:** `a` s čárkami a koncem `n`, `r`, `l`, `m` je jeden znak; drží 96 % všech `a` knihy ([rodina znaku `a`](docs/gramatika/rodina_a.md)). Důkaz z listu: `air` stojí ve sloupci f66r jako jedna položka, a sloupec je tabulka po jednom znaku ([`ain`, `air`, `aiin`, `aiir` jako jeden znak](remotefox_analyza_kola.md#ain-air-aiin-aiir-jako-jeden-znak)).
- **Co chybí doopravdy:** `al` (3 219 v knize) a `am` (806). Na kole stojí `al` jen uvnitř slov (`dal`, `otal`, `okal`, `shkeal` …). Neměřeno, čím to je.
- **Je pravidlo, kterým může `al` a `am` vzniknout?** (RemoteFox, 11. 10. večer.) Jako značka, tedy levá strana pravidla, nestojí `al` ani `am` nikde; `a r` ano, `a l` a `a m` ne. Pod [hypotézou rámů](remotefox_analyza_kola.md#hypoteza-prstence-ukazuji-ramy-kolem-jednoho-jadra-a-dvojice-znacek-je-ram-napsany-zvlast) vznikají jen jako konec zadního rámu `dal`, `dam` (`deeodal`, `rkedam`, `daram`), tedy přes `d`. Kniha to nepodpírá: před `al`, `am`, `ar` i `aiin` stojí totéž (`d` 24 až 36 %, `k` 15 až 21 %, `t` 9 až 12 %, začátek slova 12 až 17 %), takže `al`/`am` nevznikají jinak než `ar`/`aiin`. Čím se `al` liší doopravdy: stojí uvnitř slova u třetiny výskytů (1 110 z 3 219), `am` 29krát z 806 a `aiin` 45krát z 3 937. `am` se chová jako `aiin`, `al` ne.

## `b`, `j`, `u`, `z`

Osm až patnáct výskytů v celé knize, na kole nikde. Nejspíš znaky, které přepis dal ojedinělým tvarům; neprohlíženo.

## `c`

- **Samotné `c` je `e` před vysokým znakem.** V knize 133krát, skoro vždy jako `{ct}`, `{ck}` (přepis píše `cty`, kde jinde píše `ety`; tvoje čtení deseti míst ze skenu). [Rámeček](remotefox_analyza_kola.md#vysoky-znak-v-lavici-jako-slozenina) a obrázek deseti míst.
- **Na kole žádné `c` není:** šestnácté místo řady, znak čtvrtého prstence a znak 22 sloupce f66r, které přepis čte `c`, jsou `e` ([výřezy](remotefox_analyza_kola.md#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach)).

## `d`

- Třetí místo řady, dvakrát značka v prvním prstenci (`o d` v obou prstencích), dvakrát ve čtvrtém; ve sloupci f66r čtyřikrát.
- V hypotéze rámů je `d` přední rám slova `dkedar` a s `dar` zadní ([rámy kolem jednoho jádra](remotefox_analyza_kola.md#hypoteza-prstence-ukazuji-ramy-kolem-jednoho-jadra-a-dvojice-znacek-je-ram-napsany-zvlast)).
- Slovo na `a`, kterým začíná řádek, dostává `d` nebo `s` vpředu (`daiin`, `dair`, `dairal`); [pokus 27, hypotéza 1](remotefox_analyza_kola.md#dairal-jako-vsuvka).

## `e`

- Šestnácté místo řady (přepis `I`, `c`), jednou značka ve čtvrtém prstenci, jednou ve sloupci f66r; jinak jen uvnitř slov.
- **Lavice `ch` jsou dvě `e` spojené čárkou, `cth` je `e t e`** ([rámeček](remotefox_analyza_kola.md#vysoky-znak-v-lavici-jako-slozenina)). V `e`-zápisu je `e` 35,6 % znaků listu f66r.
- Po snížení abecedy (lavice jako `ee`, rodina `a` jako jeden znak) je **`e` jediný znak listu, který kolo nemá na správném místě** ([pokus 28](remotefox_analyza_spojeni_dokumentu.md#pokus-28-list-pres-dve-kola-se-snizenou-abecedou)); 90 % ostatních znaků listu stojí ve čtvrtém prstenci.

## `f` a `p`

- Deváté místo řady je `f` v jedné kopii a `p` v jiných; hned za ním stojí 169 (místo 10), a stejně ve sloupci f66r stojí `f 169`. `f` ve sloupci čtyřikrát, `p` jednou.
- V knize je `p` 1 454krát a `f` 426krát; v prvním řádku odstavce píše kniha `p`/`f` tam, kde jinde `k`/`t`. Kolo volný tvar `p`/`k` nerozlišuje místem, jen kopií.

## `g`

- V knize 150krát, vždy na konci slova. **Na kole přepis čte `g` za `soefchees` a `l`; je to `m`** (RemoteFox, 9. 10.: na kole žádné `g` není; [řádek 5 tabulky čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)). `g` a `m` jsou tentýž koncový tah na obloučku a na čárce ([zápis](RUKOPIS.md#znak-b-je-nejspis-n-za-behem-e)).

## `h`

Samotné `h` píše přepis 231krát (lavice bez prvního obloučku, nejspíš). Na kole nikde. Neprohlíženo.

## `i`

Jen v bězích uvnitř rodiny `a` (`ii` 4 373krát, `i` 2 591krát, `iii` 182krát). Samo na kole nestojí; počet čárek je jedno nastavení pro tvary s `n` i s `r` ([pokus 27, hypotéza 13](remotefox_analyza_kola.md#ain-air-aiin-aiir-jako-jeden-znak)). Ve sloupci f66r není.

## `k` a `t`

- `k` sedmé místo řady, `t` jedenácté; `k` jednou značka v každém prstenci, `t` jednou ve čtvrtém; `t` ve sloupci f66r dvakrát, `k` ani jednou.
- V hypotéze rámů je `k`/`t` s během `e` jádro slov obou prstenců (`okeeod`, `lkeeol`, `dkedar`, `rkedam`, `okees`; `otey`, `eeety`, `tchor`).
- Po `-l` píše kniha `k` 2,6krát častěji než jinde; `k` a `t` se v pravidlech kola berou jako jeden znak (dvojčata příkladů v knize).

## `l`

- Druhé místo řady, dvakrát značka v prvním prstenci, jednou ve třetím, pětkrát ve čtvrtém; ve sloupci f66r jednou.
- Rám `l…ol` (`lkeeol`) a dvojice `l o`, `l m`; `al` z rodiny `a` na kole chybí (výš u `a`).

## `m`

- Osmé místo řady, jednou značka v prvním a jednou ve čtvrtém prstenci; ve sloupci f66r není.
- V knize 1 064krát, na konci slova a hlavně na konci řádku ([konec řádku a `m`](docs/pozorovani/konec_radku_m.md)). Zadní rám `dam` (`rkedam`). Kolo píše `g` tam, kde čteme `m` (výš u `g`).

## `n`

Jen uvnitř `aiin` a `daiin`; samo na kole ani ve sloupci f66r nestojí. Patří k rodině `a`, ne k abecedě.

## `o`

- První místo řady, nejčastější znak knihy (25 481). Čtyřikrát značka v prvním prstenci, dvakrát ve třetím a ve čtvrtém; ve sloupci f66r pětkrát, nejčastější i tam.
- Rám `o…od` (`okeeod`), střed souměrnosti prvního prstence kolem `o d`; po `-o` přichází `r`, `l`, `d`, tedy začátek řady (`o l d r`).

## `q`

- V knize 5 417krát, skoro vždy jako `qo` na začátku slova. **Na kole jen uvnitř `qokar`** v prvním prstenci; v řadě, ve čtvrtém prstenci ani ve sloupci f66r není. Z pravidel švu nemá místo na kole hlavně `qo`.

## `r`

- Čtvrté a dvanácté místo řady (dvanácté je `r?`, čtení nejisté; [řádek 12](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)). Dvakrát značka v prvním prstenci (`a r`, `v r`), třikrát ve čtvrtém; ve sloupci f66r jednou.
- Rám `r…dam` (`rkedam`); `ar` jako jeden znak rodiny `a`.

## `s`

- V řadě není. Jednou značka v každém prstenci (`s y` v obou, `s` ve čtvrtém třikrát); ve sloupci f66r dvakrát.
- Rám `s…s` v prvním prstenci (`soeos`, `sos`, `okees`, `soefchees`). `saly`, `saiin` čteme jako slova, ne `s` a zbytek.

## `v`

- Páté místo řady, a desáté ve dvojici `169v`; dvakrát značka v prvním prstenci (`v`, `v r`, `vs`), jednou ve třetím (`v` ze dvojice, kterou přepis čte `vo`), jednou ve čtvrtém. V knize jen 11krát, všechno zvláštní tvary přepisu; ve sloupci f66r ani jednou.
- Tři čtení: [šipka](remotefox_analyza_kola.md#v-jako-sipka), [proměnná](remotefox_analyza_kola.md#v-jako-promenna), [`dairal` jako vsuvka](remotefox_analyza_kola.md#dairal-jako-vsuvka). Slovo za `v` je pokaždé psané jako první slovo řádku.

## `x`

- Šesté místo řady, jednou značka ve třetím a dvakrát ve čtvrtém prstenci; ve sloupci f66r třikrát, vždy hned za číslovaným znakem (`f 169 x`, `f e 172 x`). V knize 40krát.

## `y`

- Patnácté místo řady, značka v každém prstenci (`s y`, ve čtvrtém třikrát); ve sloupci f66r čtyřikrát.
- Čtvrtý prstenec na 111° až 115°: přepis `[a:?]`, čteme `y` ([řádek 11](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)).

## `ch`

- **Lavice jsou dvě `e` spojené čárkou.** Na kole jako znak nestojí nikde, jen uvnitř pěti slov; ve sloupci f66r není. V knize 11 031krát. [Rámeček](remotefox_analyza_kola.md#vysoky-znak-v-lavici-jako-slozenina).

## `sh`

- **Jeden znak: dva obloučky a smyčka nad nimi, tedy `ee` s háčkem;** se značkou `s y` nemá společného nic. Na kole jednou značka v prvním a jednou ve třetím prstenci (přepis `ch'`; [výřez](remotefox_analyza_kola.md#znak-ktery-prepis-vede-jako-ch-je-sh)), ve sloupci f66r dvakrát.
- Hypotéza s malou pravděpodobností: lavice s vepsaným `y` (nebo `s`, `r`), stejný případ jako `ckh`, `cth` ([rámeček](remotefox_analyza_kola.md#vysoky-znak-v-lavici-jako-slozenina)).

## `cth`, `ckh`, `cph`, `cfh`

- **Vysoký znak v lavici je `e t e`, `e k e` …** Na kole ani ve sloupci f66r nestojí ani jeden. V knize 918, 897, 211 a 74krát. Pořadí znaků uvnitř (`ete`, `eet`, `tee`) je otevřené, test statistikou a gramatikou v [TODO](TODO.md).

## `169`

- Desáté místo řady, vždy hned za `f`/`p`, vždy se stříškou `v` za sebou; ve třetím prstenci oba díly v obráceném pořadí (přepis `vo`); ve sloupci f66r jednou, bez `v`, a taky za `f`. **Dva znaky,** protože sloupec je tabulka po jednom znaku a 169 v něm stojí sám ([výřezy](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole), [pět znaků](remotefox_analyza_kola.md#pet-znaku-ktere-jsou-v-celem-rukopisu-jen-tady)). Čtu to tak, že patří k `f`/`p` před sebou.

## `170`

- Třinácté místo řady, jednou značka ve čtvrtém prstenci (pod `t`); ve sloupci f66r není. Hranatý, v knize nikde.
- RemoteFox: ležaté `y`, vlevo jedna větvička, vpravo dvě; starší čtení „sluč“ nebo „prohoď znaky vedle“, čistě optické. Nic to zatím nepodpírá ani nevyvrací. Nad místy 13 a 14 má první prstenec čtyřikrát totéž: hák a za ním `o` s vysokým znakem.

## `171`

- Čtrnácté místo řady, jednou značka ve čtvrtém prstenci (pod `m`); ve sloupci f66r není. Nejširší znak řady, jediný z číslovaných, který vypadá jako slovo, ne jako značka. Pod čtyřmi 171 řady se scházejí znaky obou sloupců před řádky (pokus 7, „hlouček pod 171“).
- Co platí pro 169 až 172 naráz: **každý znak, který kniha nepíše, stojí v řadě hned za psaným:** `v` za `r` (4, 5), 169 za `f`/`p` (9, 10), 170 a 171 za `r?` (12, 13, 14), 172 za `e` (16, 17). Pokyny přivázané ke znaku před sebou, nebo náhoda; neměřeno.

## `172`

- Sedmnácté, poslední místo řady; jednou značka ve třetím prstenci (před `daiin`); ve sloupci f66r dvakrát (znak 195 čteš jako 172), před `saiir` a `ydaiin`. **Třikrát před slovem z rodiny `a`.**
- Ve sloupci jsou 169 a 172, nejsou 170 a 171; na kole jsou 169 a 172 i ve třetím prstenci, 170 a 171 jen ve čtvrtém. Ať je sloupec cokoliv, dělí číslované znaky na dvě dvojice stejně jako kolo.
