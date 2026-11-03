# Abeceda: co víme o každém znaku

Naše teorie o abecedě, znak po znaku. Co na kole stojí a co ne, kde přepis čte jinak než my, a co z toho plyne pro každý znak EVA. Kolo samo je rozebrané na stránce [Analýza kola](remotefox_analyza_kola.md); tady je totéž seřazené podle znaků, aby bylo vidět, u kterého znaku co víme a u kterého nic.

> !! **RemoteFox (11. 10. 2026): spousta znaků na [šifrovacím kole](remotefox_analyza_kola.md) prostě chybí, nebo jsou v přepisu špatně přepsané.** Chybí `a` jako písmeno (kolo má `aiin` a `ar`, a z rodiny `a` nemá `al` a `am`; [rámeček](#co-stejny-krok-rika-o-zbytku-pisma)), chybí `q`, `ch`, `n`, `p` samo a všechny vysoké znaky v lavici (`cth`, `ckh`, `cph`, `cfh`). A přepis kola čte `c` tam, kde je `e`, `g` tam, kde je `m`, `I` tam, kde je `e`, `ch'` tam, kde je `sh`, dělí `saly`, `dydas` a `saiin` na kusy a `169v` vede jako jeden znak, i když jsou to dva ([tabulka čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)). Tahle stránka je proto, abychom to měli u každého znaku na jednom místě.

> ++ **Měření (12. 10. 2026 večer): lavice a vysoký znak v lavici se v textu chovají jako `e` kolem vysokého znaku, a `e` sedí spíš za ním než před ním. Holé `c` není `e` na místě `e`, je to načatá lavice: 64 % stojí těsně před `t` nebo `k`, profil nejblíž `cth`, od `e` daleko (I111); na skenech je holé `c` na začátku slova vždy kus lavice nebo `e` (RemoteFox). Znak na místě 16 řady je jiný tah, blízko `e`, ale od `c` i `e` stejně daleko: `e` jako samostatný znak řady jisté není, jisté je jen uvnitř slov prstenců 1 a 3.** Vysoký znak v lavici (`ckh`, `cth`): slova s ním stojí v řádku mezi slovy s `e` (vpředu, 0,459) a slovy s holým vysokým (vzadu, 0,532), na 0,489; šev za nimi je směs obou; a volba `cth` proti `ckh` roste po řádku jako `t` proti `k` (0,42 → 0,53 proti 0,30 → 0,42). Vysoký znak v lavici je tedy pořád vysoký znak, a slovo kolem něj má navíc vlastnosti `e`. Rozepsání v každém slově a zda rozepsané slovo v knize existuje: `eke` 41 typů z 605, `eek` 26, `kee` 113, holé `k` 241 (tři čtvrtiny výskytů mají dvojče s holým vysokým, `chckhy` ↔ `chky`); psaní skoro nedává `e` před vysoký znak, takže `eke` se takhle ověřit nedá.
>
> Lavice: `ch` → `ee` má dvojče u 253 typů z 2412 (41 % výskytů), `ch` → `e` u 394 (42 %), `eye` nikdy. `sh` → `eye` **nikdy** (`eye` se v knize nepíše), `sh` → `ee` 156 typů (45 % výskytů), `sh` → `e` 233 (49 %). Slova se `sh` (bez `e` a `ch`) stojí v řádku výrazně vpředu (0,431, z −9), slova s `ch` neutrálně (0,506), slova s `e` mírně vpředu (0,489); šev za `ch` a `sh` je si bližší (0,17) než k `e` (0,22). Tedy `ch` se chová jako `ee` nebo `e`; `sh` jako `ee` nebo `e` s něčím navíc, co se jako `y` nikde nepíše a co táhne slovo k začátku řádku; z textu se nepozná jako žádný psaný glyf (dvojčata `e X e` jen u `s` a `d`, chováním nejblíž `e` a `k`, ale ani ty nestojí tak vpředu). Zápisy: [vysoký v lavici](remotefox_analyza_kola_pokusy.md#je-vysoky-znak-v-lavici-e-vysoky-znak-e) (I106), [lavice](remotefox_analyza_kola_pokusy.md#jsou-lavice-ch-a-sh-behy-e) (I107).

## Tabulka

Jeden řádek na znak EVA, od nejčastějšího. *Ukázka* jsou výřezy znaku ze skenů, stejné jako na abecedě k tisku. *V knize* je počet glyfů v celém přepisu (všechny lokusy, slova s `?` vynechaná; lavice, vysoký znak v lavici a běh čárek jsou jeden glyf) a počet slov, ve kterých znak stojí. *Řada* jsou místa 1 až 17 v [řadě sedmnácti](remotefox_analyza_kola.md#druhy-prstenec-rada-sedmnacti), *prstence* říkají, jestli znak stojí sám jako značka a ve kterých slovech stojí uvnitř; *sloupec f66r* je [sloupec znaků před řádky](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole) na listu naproti (jeho znak 195 je počítaný jako 172). Řádky `iiii` a `air` dole jsou zvláštnosti přepisu, ne znaky abecedy: `air` stojí ve sloupci f66r jako jedna položka. Ve třetím prstenci stojí 169 ještě jednou, ve dvojici, kterou přepis čte `vo` a my `v` a 169; v tabulce je pod `v`.

| znak | ukázka | v knize: tokenů | slov s ním | řada (místa 1 až 17) | prstenec 1 | prstenec 3 | prstenec 4 | sloupec f66r |
|---|---|---|---|---|---|---|---|---|
| `o` | ![o](images/abeceda/o.png) | 25481 | 22065 | 1 | značka 4×; v `soeos`, `okees`, `soefchees`, `sos`, `okey`, `defo` a 9 dalších | značka 2×; v `otey`, `ofchey`, `okeeod`, `lkeeol`, `aros`, `deeodal` a 4 dalších | značka 2×; v `teodar`, `otodal`, `oteeody` | 5× |
| `e` | ![e](images/abeceda/e.png) | 20313 | 14442 | 16 | v `soeos`, `okees`, `soefchees`, `okey`, `defo`, `rkedam` a 4 dalších | v `otey`, `ofchey`, `shes`, `okeeod`, `lkeeol`, `dkedar` a 4 dalších | značka 1×; v `teodar`, `sheky`, `oteeody` | 1× |
| `y` | ![y](images/abeceda/y.png) | 17833 | 16821 | 15 | značka 1×; v `saly`, `okey`, `yty`, `otey`, `dshdy`, `oty` a 4 dalších | značka 1×; v `otey`, `ofchey`, `yf`, `chety` | značka 3×; v `sheky`, `oteeody` | 4× |
| `a` | ![a](images/abeceda/a.png) | 14715 | 13971 | – | značka 1×; v `saly`, `ar`, `rkedam`, `sar`, `ddal`, `daiir` a 11 dalších | v `daiin`, `dkedar`, `aros`, `chedaiin`, `deeodal`, `kedar` a 5 dalších | v `aiin`, `ar`, `dar`, `teodar`, `otodal` | – |
| `d` | ![d](images/abeceda/d.png) | 13141 | 12652 | 3 | značka 2×; v `defo`, `rkedam`, `ddal`, `daiir`, `dshdy`, `dkals` a 4 dalších | značka 1×; v `daiin`, `okeeod`, `dkedar`, `chedaiin`, `deeodal`, `kedar` a 3 dalších | značka 2×; v `dar`, `teodar`, `otodal`, `oteeody` | 4× |
| `ch` | ![ch](images/abeceda/ch.png) | 11031 | 10703 | – | v `soefchees`, `pchchy` | v `ofchey`, `chedaiin`, `chety`, `tchor` | – | – |
| `l` | ![l](images/abeceda/l.png) | 10609 | 10049 | 2 | značka 2×; v `saly`, `ofol`, `ddal`, `dkals`, `dal`, `okal` a 2 dalších | značka 1×; v `lkeeol`, `deeodal`, `dal`, `otal` | značka 5×; v `otodal` | 1× |
| `k` | ![k](images/abeceda/k.png) | 10152 | 10067 | 7 | značka 1×; v `okees`, `okey`, `rkedam`, `dkals`, `karody`, `okeey` a 4 dalších | značka 1×; v `okeeod`, `lkeeol`, `dkedar`, `kedar` | značka 1×; v `sheky` | – |
| `r` | ![r](images/abeceda/r.png) | 7558 | 7280 | 4, 12 | značka 2×; v `ar`, `rkedam`, `sar`, `daiir`, `karody`, `daram` a 2 dalších | v `dkedar`, `aros`, `tchor`, `kedar`, `daro` | značka 3×; v `ar`, `dar`, `teodar` | 1× |
| `n` | ![n](images/abeceda/n.png) | 6153 | 6151 | – | v `opaiin`, `saiin` | v `daiin`, `chedaiin`, `daiin`, `aiin` | v `aiin` | – |
| `t` | ![t](images/abeceda/t.png) | 6046 | 6002 | 11 | v `yty`, `otey`, `oty` | v `otey`, `chety`, `tchor`, `otal` | značka 1×; v `teodar`, `otodal`, `oteeody` | 2× |
| `q` | ![q](images/abeceda/q.png) | 5417 | 5415 | – | v `qokar` | – | – | – |
| `sh` | ![sh](images/abeceda/sh.png) | 4517 | 4480 | – | značka 1×; v `dshdy`, `shkeal`, `sher` | značka 1×; v `shes` | v `sheky` | 2× |
| `ii` | ![ii](images/abeceda/ii.png) | 4373 | 4372 | – | v `daiir`, `opaiin`, `saiin` | v `daiin`, `chedaiin`, `daiin`, `aiin` | v `aiin` | – |
| `s` | ![s](images/abeceda/s.png) | 2797 | 2725 | – | značka 1×; v `saly`, `soeos`, `vs`, `okees`, `soefchees`, `sos` a 4 dalších | značka 1×; v `shes`, `aros` | značka 3× | 2× |
| `i` | ![i](images/abeceda/i.png) | 2591 | 2579 | – | – | – | – | – |
| `p` | ![p](images/abeceda/p.png) | 1454 | 1444 | – | v `pchchy`, `opaiin` | – | – | 1× |
| `m` | ![m](images/abeceda/m.png) | 1064 | 1056 | 8 | značka 1×; v `rkedam`, `daram` | – | značka 1× | – |
| `cth` | ![cth](images/abeceda/cth.png) | 918 | 917 | – | – | – | – | – |
| `ckh` | ![ckh](images/abeceda/ckh.png) | 897 | 895 | – | – | – | – | – |
| `f` | ![f](images/abeceda/f.png) | 426 | 424 | 9 | značka 1×; v `soefchees`, `defo`, `ofol` | v `ofchey`, `yf` | značka 1× | 4× |
| `cph` | ![cph](images/abeceda/cph.png) | 211 | 211 | – | – | – | – | – |
| `iii` | ![iii](images/abeceda/iii.png) | 182 | 182 | – | – | – | – | – |
| `cfh` | ![cfh](images/abeceda/cfh.png) | 74 | 74 | – | – | – | – | – |
| `x` | ![x](images/abeceda/x.png) | 40 | 40 | 6 | – | značka 1× | značka 2× | 3× |
| `v` | ![v](images/abeceda/v.png) | 11 | 11 | 5, 10 | značka 2×; v `vs` | značka 1×; v `vo` | značka 1× | – |
| `z` | ![z](images/abeceda/z.png) | 9 | 9 | – | – | – | – | – |
| `iiii` | – | 1 | 1 | – | – | – | – | – |
| `169` | ![169](images/abeceda/169.png) | 0 | 0 | 10 | – | – | – | 1× |
| `170` | ![170](images/abeceda/170.png) | 0 | 0 | 13 | – | – | značka 1× | – |
| `171` | ![171](images/abeceda/171.png) | 0 | 0 | 14 | – | – | značka 1× | – |
| `172` | ![172](images/abeceda/172.png) | 0 | 0 | 17 | – | značka 1× | – | 2× |
| `air` | – | 0 | 0 | – | – | – | – | 1× |

Samotné `h` v tabulce není: přepis ho píše 231krát a na skenu je to pokaždé `e` ([oddíl `h`](#h)). `I`, které přepis píše jednou v knize a čtyřikrát na kole, je `c`, a to je `e`. Není v ní ani `g`: přepis ho píše 150krát a je to lehce zkreslené `m` ([oddíl `g`](#g)). A `j`, které přepis píše 13krát, je `d`, párkrát `l`, a `b`, které píše 15krát, je koncovka `-in`, a `u`, které píše osmkrát, je `-an` ([oddíl](#b-j-u-z)). Holé `c`, které přepis píše 133krát, je `e` ([oddíl `c`](#c)). U `z` rozhodnuto není.

Skript `scripts/figures/abeceda_table.py`, výpis `data/results/2026-10-11_abeceda_table/abeceda_table_run.txt`.

Od 2. 11. 2026 se kolo čte jinak na dvou místech ([tabulka čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis), řádky 12 a 14) a tabulka výš je ještě ze starého čtení; přepočítaná není. Na novém čtení je `r` v řadě jen na místě 4 a ve 4. prstenci značka 2× (bez `dar`), `s` v řadě zkusmo na místě 12 (`s?`) a ve 4. prstenci značka 4× a v `as`, `d` ve 4. prstenci značka 3× a `a` v `as`.

**Přepis bez těch znaků** je `data/ZL3b-n_normalized.txt`: kopie přepisu ve stejném formátu, kde stojí `m` místo `g` (168krát), `e` místo holého `h` (295krát), holého `c` (192krát) a `I` (jednou), `in` místo `b` (15krát), `an` místo `u` (9krát), `d` místo `j` (23krát) a `?` místo `z` (9krát). Každé `j` je v něm `d`; která z nich jsou `l`, označené není. → `scripts/archive/normalized_transliteration.py`, `data/results/2026-10-12_normalized_transliteration/normalized_transliteration_run.txt`

## `a`

- **Na kole jako písmeno není.** V řadě sedmnácti nestojí, ve čtvrtém prstenci jen uvnitř `aiin` a `ar`, v prvním jednou jako značka těsně před `r` (nejspíš `ar` psané zvlášť). Rámeček [na tabulce chybí `a`](#co-stejny-krok-rika-o-zbytku-pisma).
- **Rodina `a`:** `a` s čárkami a koncem `n`, `r`, `l`, `m` je jeden znak; drží 96 % všech `a` knihy ([rodina znaku `a`](docs/gramatika/rodina_a.md)). Důkaz z listu: `air` stojí ve sloupci f66r jako jedna položka, a sloupec je tabulka po jednom znaku ([`ain`, `air`, `aiin`, `aiir` jako jeden znak](#ain-air-aiin-aiir-jako-jeden-znak)).
- **Co chybí doopravdy:** `al` (3 219 v knize) a `am` (806). Na kole stojí `al` jen uvnitř slov (`dal`, `otal`, `okal`, `shkeal` …). Neměřeno, čím to je.
- **Je pravidlo, kterým může `al` a `am` vzniknout?** (RemoteFox, 11. 10. večer.) Jako značka, tedy levá strana pravidla, nestojí `al` ani `am` nikde; `a r` ano, `a l` a `a m` ne. Pod [hypotézou rámů](remotefox_analyza_kola.md#hypoteza-prstence-ukazuji-ramy-kolem-jednoho-jadra-a-dvojice-znacek-je-ram-napsany-zvlast) vznikají jen jako konec zadního rámu `dal`, `dam` (`deeodal`, `rkedam`, `daram`), tedy přes `d`. Kniha to nepodpírá: před `al`, `am`, `ar` i `aiin` stojí totéž (`d` 24 až 36 %, `k` 15 až 21 %, `t` 9 až 12 %, začátek slova 12 až 17 %), takže `al`/`am` nevznikají jinak než `ar`/`aiin`. Čím se `al` liší doopravdy: stojí uvnitř slova u třetiny výskytů (1 110 z 3 219), `am` 29krát z 806 a `aiin` 45krát z 3 937. `am` se chová jako `aiin`, `al` ne.

## `b`, `j`, `u`, `z`

Osm až patnáct výskytů v celé knize, na kole nikde. Nejspíš znaky, které přepis dal ojedinělým tvarům; `z` zůstává v tabulce s otazníkem.

> !! **RemoteFox (12. 10. 2026): `b` je prostě `-in`.** Znak to není a v tabulce nestojí.

![Čtrnáct řádků, kde přepis píše b, narovnaných ze skenu; červená čárka je odhad místa podle pořadí písmen](images/teorie/b_v_textu.jpg)

Přepis píše `b` patnáctkrát, pokaždé na konci slova za dvěma nebo třemi `e` (`oleeeb`, `cheeb`, `qokeeeb`). Čtrnáct řádků má rámeček a je na obrázku (na f88r.11 rámeček končí před slovem), f83r.10 rámeček nemá.

> !! **RemoteFox (12. 10. 2026): `u` je `-an`.** Znak to není a v tabulce nestojí.

![Sedm řádků, kde přepis píše u, narovnaných ze skenu; červená čárka je odhad místa podle pořadí písmen](images/teorie/u_v_textu.jpg)

Přepis píše `u` na devíti řádcích, skoro vždy jako poslední znak řádku (`tu`, `du`, `dareu`, `teedu`). Sedm řádků má rámeček a je na obrázku (u obou `du` rámeček končí před slovem); f77v.45 a růžice rámeček nemají.

> ?? **RemoteFox (12. 10. 2026), `z`:** první dvě místa (`zepchy` na f17r.7, `tazain` na f58r.24) nevím, dal bych tam otazník; možná je to `el-`. Třetí (`azg` na f102r2.2) je `m`.

![Tři řádky, kde přepis píše z, narovnané ze skenu; červená čárka je odhad místa podle pořadí písmen](images/teorie/z_v_textu.jpg)

Přepis píše `z` na devíti řádcích. Rámeček mají jen tyhle tři; zbylých šest stojí v kruzích a na růžicích (`okozy` f68r2.6, `otaza` f69v.1, `zar` a `otakaizan` f70v1, `chzs` f85r2.14, `olz` na růžicích) a prohlédnuté nejsou.

> !! **RemoteFox (12. 10. 2026): `j` je ve všech případech buď `d` (většina), nebo `l`.** Znak to není a v tabulce nestojí.

![Osm řádků, kde přepis píše j, narovnaných ze skenu; červená čárka je odhad místa podle pořadí písmen](images/teorie/j_v_textu.jpg)

Přepis píše `j` na třinácti řádcích; osm z nich má rámeček řádku a je na obrázku, u dvou z nich (`osoj`, `aiijy`) rámeček končí dřív, než slovo stojí. Na pěti dalších řádcích (kruhy f67r1.6 a f73r.5, f75r.26, dva popisky růžic) rámeček není. U čtyř jiných míst přepis sám váhá mezi `j` a `d`.

## Znak `b` je nejspíš `n` za během `e`

Přepis má patnáct slov se znakem `b` (`oleeeb`, `cheeb`, `qokeeeb` a další). Všech patnáct `b` stojí na konci slova, hned za během dvou nebo tří `e`; třináct jich napsala ruka 1 a dvě ruka 2. U dvou z nich přepis sám váhá mezi `eeb` a `een`. RemoteFox si 9. 10. 2026 na listu f4v všiml, že `b` v řádku 8 je tentýž tah, kterým o dva a tři řádky níž končí `otaiin` a `shtaiin`, tedy `n`: zdvih obloukem zpátky nahoru.

![první slovo řádku f4v.8, které přepis čte oleeeb, a pod ním otaiin a shtaiin z téhož listu](images/pismo/znak_b_f4v.png)

Liší se jen to, co stojí před zdvihem: rovné čárky (`i`), nebo obloučky (`e`). A v celém přepisu se ty dva znaky ve stejném okolí nepotkají. Slov, která končí během `i` a jedním dalším znakem, je 4 445: `n` je tím znakem 4 260krát, `b` ani jednou. Slov, která končí během `e` a jedním dalším znakem, je 2 450: `b` patnáctkrát, `n` jednou. Dva tvary, z nichž každý stojí jen tam, kde druhý nestojí, jsou nejspíš jeden znak ve dvou okolích.

**Stejně se míjejí dvě další dvojice, `r` se `s` a `m` s `g`.** Koncový tah slova sedí buď na rovné čárce (`n`, `r`, `m`), nebo na obloučku (`b`, `s`, `g`); RemoteFox k tomu: `g` a `m` jsou si velmi podobné, u `r` a `s` si často není jistý.

![šest koncových znaků ve dvou řadách: n, r, m na čárce a b, s, g na obloučku](images/pismo/konce_na_carce_a_obloucku.png)

Kolikrát který z nich stojí na konci slova, podle znaku před ním:

| znak před koncem | `n` | `r` | `m` | `b` | `s` | `g` |
|---|---|---|---|---|---|---|
| `i` nebo běh `i` | 5 957 | 627 | 54 | 0 | 28 | 7 |
| `a` | 118 | 2 806 | 781 | 0 | 66 | 19 |
| `e` nebo běh `e` | 3 | 16 | 5 | 15 | 351 | 29 |
| `o` | 9 | 2 185 | 169 | 0 | 409 | 19 |

Za `i` a za `a` stojí skoro vždy znak na čárce, za `e` skoro vždy znak na obloučku: patku koncového znaku určuje znak před ním. `b` je v té tabulce nejvzácnější políčko (zdvih `n` na obloučku), ne chyba čtení; přepis rozlišuje čárku a oblouček u všech tří konců stejně důsledně. Sloučit `b` s `n` by znamenalo rozhodnout totéž o `s` s `r` a o `g` s `m`. Jediné místo, kde běžně stojí obojí, je za `o` (`r` 2 185krát, `s` 409krát); jen tam může patka nést něco, co neplyne ze znaku před ní. K témuž patří teorie, že `a` s čárkami a koncem (`aiin`, `ain`, `ar`, `al`, `am`, `air`, `aiir`) je pokaždé jeden znak: [rodina znaku `a`](docs/gramatika/rodina_a.md).

Je to čtení tvaru a rozložení v přepisu, ne měření s kontrolou; součty u `i` a `e` jsou ze dvou řádků výpisu (jeden znak a běh). Co s tím v přepisu, je v `TODO.md`. → `scripts/archive/analysis/sign_b.py`, `data/results/2026-10-09_sign_b/sign_b_run.txt`, `docs/FAKTA.md` P50 a P51

## `c`

- **Samotné `c` je `e` před vysokým znakem.** V knize 133krát, skoro vždy jako `{ct}`, `{ck}` (přepis píše `cty`, kde jinde píše `ety`; tvoje čtení deseti míst ze skenu). [Rámeček](#vysoky-znak-v-lavici-jako-slozenina) a obrázek deseti míst.
- **Na kole žádné `c` není:** šestnácté místo řady, znak čtvrtého prstence a znak 22 sloupce f66r, které přepis čte `c`, jsou `e` ([výřezy](remotefox_analyza_kola.md#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach)).

## `d`

- Třetí místo řady, dvakrát značka v prvním prstenci (`o d` v obou prstencích), dvakrát ve čtvrtém; ve sloupci f66r čtyřikrát.
- V hypotéze rámů je `d` přední rám slova `dkedar` a s `dar` zadní ([rámy kolem jednoho jádra](remotefox_analyza_kola.md#hypoteza-prstence-ukazuji-ramy-kolem-jednoho-jadra-a-dvojice-znacek-je-ram-napsany-zvlast)).
- Slovo na `a`, kterým začíná řádek, dostává `d` nebo `s` vpředu (`daiin`, `dair`, `dairal`); [pokus 27, hypotéza 1](remotefox_analyza_kola.md#dairal-jako-vsuvka).

## `e`

- Šestnácté místo řady (přepis `I`, `c`), jednou značka ve čtvrtém prstenci, jednou ve sloupci f66r; jinak jen uvnitř slov.
- **Lavice `ch` jsou dvě `e` spojené čárkou, `cth` je `e t e`** ([rámeček](#vysoky-znak-v-lavici-jako-slozenina)). V `e`-zápisu je `e` 35,6 % znaků listu f66r.
- Po snížení abecedy (lavice jako `ee`, rodina `a` jako jeden znak) stojí **94 % znaků listu samostatně ve čtvrtém prstenci, i `e`** ([pokus 28](remotefox_analyza_spojeni_dokumentu.md#pokus-28-list-pres-dve-kola-se-snizenou-abecedou)); bez místa zůstává `q`, `al`, `am` a holé `a`.

## `f` a `p`

- Deváté místo řady je `f` v jedné kopii a `p` v jiných; hned za ním stojí 169 (místo 10), a stejně ve sloupci f66r stojí `f 169`. `f` ve sloupci čtyřikrát, `p` jednou.
- V knize je `p` 1 454krát a `f` 426krát; v prvním řádku odstavce píše kniha `p`/`f` tam, kde jinde `k`/`t`. Kolo volný tvar `p`/`k` nerozlišuje místem, jen kopií.

## `g`

> !! **RemoteFox (12. 10. 2026): `g` je lehce zkreslené `m`.** Vidí to každý, kdo se opravdu podívá. Znak to není a v tabulce nestojí.

- V přepisu 150krát, vždy na konci slova. **Na kole přepis čte `g` za `soefchees` a `l`; je to `m`** (RemoteFox, 9. 10.: na kole žádné `g` není; [řádek 5 tabulky čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)). `g` a `m` jsou tentýž koncový tah na obloučku a na čárce ([zápis](#znak-b-je-nejspis-n-za-behem-e)).

## `h`

> !! **RemoteFox (12. 10. 2026): samotné `h` přepisu je pokaždé `e`.** Znak to není a v tabulce nestojí.

![Deset náhodných míst odstavcového textu, kde přepis píše samotné h; slovo je červeně podtržené](images/teorie/h_v_textu.jpg)

Přepis ho píše 231krát, nejčastěji hned za lavicí nebo za vysokým znakem v lavici (`chckhhy`, `chcthhy`, `chhey`). Na kole nestojí nikde.

## `i`

Jen v bězích uvnitř rodiny `a` (`ii` 4 373krát, `i` 2 591krát, `iii` 182krát). Samo na kole nestojí; počet čárek je jedno nastavení pro tvary s `n` i s `r` ([pokus 27, hypotéza 13](#ain-air-aiin-aiir-jako-jeden-znak)). Ve sloupci f66r není.

## `k` a `t`

- `k` sedmé místo řady, `t` jedenácté; `k` jednou značka v každém prstenci, `t` jednou ve čtvrtém; `t` ve sloupci f66r dvakrát, `k` ani jednou.
- V hypotéze rámů je `k`/`t` s během `e` jádro slov obou prstenců (`okeeod`, `lkeeol`, `dkedar`, `rkedam`, `okees`; `otey`, `chety`, `tchor`).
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
- Od 2. 11. 2026: dvanácté místo se zkusmo čte `s?`, v řadě je `r` jen na čtvrtém místě; značka ve čtvrtém prstenci dvakrát.
- Rám `r…dam` (`rkedam`); `ar` jako jeden znak rodiny `a`.

## `s`

- V řadě není. Jednou značka v každém prstenci (`s y` v obou, `s` ve čtvrtém třikrát); ve sloupci f66r dvakrát.
- Od 2. 11. 2026: zkusmo dvanácté místo řady (`s?`, otazník zůstává) a ve čtvrtém prstenci značka čtyřikrát; navíc konec `as` (dřív `dar`).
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

- **Lavice jsou dvě `e` spojené čárkou.** Na kole jako znak nestojí nikde, jen uvnitř šesti slov; ve sloupci f66r není. V knize 11 031krát. [Rámeček](#vysoky-znak-v-lavici-jako-slozenina).

## `sh`

- **Jeden znak: dva obloučky a smyčka nad nimi, tedy `ee` s háčkem;** se značkou `s y` nemá společného nic. Na kole jednou značka v prvním a jednou ve třetím prstenci (přepis `ch'`; [výřez](remotefox_analyza_kola.md#znak-ktery-prepis-vede-jako-ch-je-sh)), ve sloupci f66r dvakrát.
- Hypotéza s malou pravděpodobností: lavice s vepsaným `y` (nebo `s`, `r`), stejný případ jako `ckh`, `cth` ([rámeček](#vysoky-znak-v-lavici-jako-slozenina)).

## `cth`, `ckh`, `cph`, `cfh`

- **Vysoký znak v lavici je `e t e`, `e k e` …** Na kole ani ve sloupci f66r nestojí ani jeden. V knize 918, 897, 211 a 74krát. Pořadí znaků uvnitř (`ete`, `eet`, `tee`) je otevřené, test statistikou a gramatikou v [TODO](TODO.md).

## `169`

- Desáté místo řady, vždy hned za `f`/`p`, vždy se stříškou `v` za sebou; ve třetím prstenci oba díly v obráceném pořadí (přepis `vo`); ve sloupci f66r jednou, bez `v`, a taky za `f`. **Dva znaky,** protože sloupec je tabulka po jednom znaku a 169 v něm stojí sám ([výřezy](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole), [pět znaků](remotefox_analyza_kola.md#pet-znaku-ktere-jsou-v-celem-rukopisu-jen-tady)). Čtu to tak, že patří k `f`/`p` před sebou.

## `170`

- Třinácté místo řady, jednou značka ve čtvrtém prstenci (pod `t`); ve sloupci f66r není. Hranatý, v knize nikde.
- RemoteFox: ležaté `y`, vlevo jedna větvička, vpravo dvě; starší čtení „sluč“ nebo „prohoď znaky vedle“, čistě optické. Nic to zatím nepodpírá ani nevyvrací. Nad místy 13 a 14 má první prstenec čtyřikrát totéž: hák a za ním `o` s vysokým znakem.

## `171`

- Čtrnácté místo řady, jednou značka ve čtvrtém prstenci (pod `m`); ve sloupci f66r není. Nejširší znak řady, jediný z číslovaných, který vypadá jako slovo, ne jako značka. Pod čtyřmi 171 řady se scházejí znaky obou sloupců před řádky (pokus 7, „hlouček pod 171“).
- Co platí pro 169 až 172 naráz: **každý znak, který kniha nepíše, stojí v řadě hned za psaným:** `v` za `r` (4, 5), 169 za `f`/`p` (9, 10), 170 a 171 za `r?` (12, 13, 14; od 2. 11. 2026 zkusmo `s?`), 172 za `e` (16, 17). Pokyny přivázané ke znaku před sebou, nebo náhoda; neměřeno.

## `172`

- Sedmnácté, poslední místo řady; jednou značka ve třetím prstenci (před `daiin`); ve sloupci f66r dvakrát (znak 195 čteš jako 172), před `saiir` a `ydaiin`. **Třikrát před slovem z rodiny `a`.**
- Ve sloupci jsou 169 a 172, nejsou 170 a 171; na kole jsou 169 a 172 i ve třetím prstenci, 170 a 171 jen ve čtvrtém. Ať je sloupec cokoliv, dělí číslované znaky na dvě dvojice stejně jako kolo.

## Vysoký znak v lavici jako složenina

> ?? **RemoteFox, hypotéza:** Ty úchylné znaky (`cth`, `cph`, `ckh`, `cfh`) nejsou na šifrovacím kolečku, takže to bude nějaká sloučenina, něco jako „ae“ psané jedním znakem.

![Slova listu f66r s vysokým znakem vepsaným do lavice vyříznutá ze skenu, pod nimi znak c a vysoké znaky z řady kola, slova kola s vysokým znakem vedle lavice a nápis ze středu kola](images/teorie/f66r_slozene_znaky.jpg)

Nahoře všech osmnáct slov z řádků listu f66r, která takový znak mají, vyříznutá ze skenu a popsaná čtením přepisu. Pod nimi kolo: znak `e` ze šestnáctého místa řady ve všech čtyřech čtvrtinách (přepis `I` a `c`), vysoké znaky řady, slova, ve kterých kolo píše vysoký znak a lavici vedle sebe, a nápis ze středu.

- **Na prstencích kola není ani jeden.** Čtyři prstence mají 185 položek a `cth`, `ckh`, `cph` ani `cfh` není v žádné. Na celém listu s kolem stojí takový znak jednou: `ocfhor` na paprsku ve středu.
- **Text hned vedle je píše běžně.** Řádky listu f66r jich mají osmnáct, celá kniha přes dva tisíce.
- **Díly na kole jsou.** Řada sedmnácti má vysoké znaky `k`, `f`/`p` a `t` a na šestnáctém místě `e`, jeden oblouček (přepis ho čte `c`, důvod našeho čtení je v rámečku níž; [Šestnáctý znak řady](remotefox_analyza_kola.md#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach)).
- **Kde kolo píše vysoký znak s lavicí, píše je vedle sebe:** `tchor` a `ofchey` ve třetím prstenci, `pchchy` a `soefchees` v prvním. Kniha zná obojí: `cthor` stojí 43krát a `tchor` 22krát.
- **Jak znak vypadá.** RemoteFox ho na barevném tisku čte jako `e`, vysoký znak, `e`: u `cthdy` má v přepisu poznámku „looks more like `etedy`“. Přepis na kole váhá stejně, u `ofchey` vede vedle `che` druhé čtení `eee`.
- **Z čeho je složený, počítání neurčí.** Rozepsaný jako vysoký znak a lavice dá slovo, které kniha píše i jinde, u 71 % slov, jako `e`, vysoký znak, `e` u 34 %. Jenže s lavicí prostě vypuštěnou to vyjde u 74 %: krátký tvar je slovem skoro vždy. Čtení `e`, vysoký znak, `e` má jeden důsledek navíc: složeným znakem začíná 822 slov knihy, na `e` jich začíná 137.
- **`ee` po `k` a lavice po `t` jako dva zápisy téhož** ([pokus 27](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 6). Třetí prstenec říká tutéž řadu šesti slov dvakrát, a kde má poprvé `k` a `ee` (`lkeeol`), má podruhé `t` a lavici (`tchor`); `che` v `chedaiin` stojí proti `che` v `chety`. S lavicí počítanou za dvě `e` jde počet v obou řadách 3 3 2 2 1 0. V textu jsou dva obloučky po `t` spojené do lavice asi dvakrát častěji než po `k` (ruka 1 89,5 % proti 67,0 %, ruka 2 53 proti 28). To sedí s tím, jak RemoteFox čte `cth`: `e`, vysoký znak, `e`. Přepočet po arších: arch, který píše po `k` a `t` víc `ee`, píše po nich míň lavic (korelace −0,74 u ruky 2, −0,46 u ruky 3, −0,72 u ruky 1).
- **Pod `e` řady stojí vysoký znak třetího prstence** ve třech čtvrtinách ze čtyř, do 2° (`k` slova `lkeeol`, značka `k` a vysoký znak slova `kedar`); při otáčení třetího prstence dokola to dá 10 poloh ze 720. Čtené jako „`e` a pod ním vysoký znak“ by to byl složený znak rozložený na dva pásy. Ve čtvrté čtvrtině stojí pod `e` zobáček, a na listu f66r se s tím nespojilo nic (pokus 27, další hypotézy). Znak (tehdy čtený `c`) byl vybrán až po prohlédnutí: některý ze 17 znaků řady má vysoký znak třetího prstence pod sebou ve třech čtvrtinách v 63 polohách ze 720.

> !! **Lavice jsou dvě `e` spojená čárkou, a `cth` je `e t e` psané jedním tahem. Dvě věci, které stály každá jinde, říkají totéž** (11. 10. 2026, při čtení vedle sebe).
>
> 1. **Oko RemoteFox** ve vlastním přepisu listu (`papir_prepis.txt`, řádky f66r.52 a 53): `cthdy` „looks more like `etedy`“, `chcpheor` „looks more like `chepeeor`“. Na výřezech výš je to vidět: v `cthdy`, `chcthedy` i `qocthedy` stojí vysoký znak mezi dvěma obloučky a spojuje je táž čárka, jakou má lavice; `tchor` na kole má `t` a za ním dva obloučky s čárkou, `lkeeol` dva obloučky bez čárky, `chety` lavici, `e` a za nimi `t`.
> 2. **Počet z pokusu 27, hypotéza 6** ([pracovní stránka](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit)): třetí prstenec dává řadu 3 3 2 2 1 0 dvakrát jen tehdy, když se lavice počítá za dvě `e` (`lkeeol` proti `tchor`, `okeeod` proti `deeodal`); v textu jdou dva obloučky po `t` do lavice dvakrát častěji než po `k` (ruka 1 89,5 % proti 67,0 %, ruka 2 53 proti 28); a arch, který píše víc `ee`, píše míň lavic (korelace −0,74, −0,46 a −0,72 u rukou 2, 3 a 1).
>
> Oko a počet se sešly, aniž o sobě věděly. Pro kolo to znamená: `ch`, `sh`, `cth`, `ckh`, `cph` a `cfh` nechybějí na prstencích znaků proto, že by byly zvláštní písmena, ale proto, že jsou to `e` a vysoký znak, které kolo má; čárka je zápis spojení, u `sh` k tomu háček. `e` samo kolo má taky: šestnácté místo řady a jedna položka čtvrtého prstence, které přepis čte `c` (prohlídka deseti holých `c` níž).
>
> Neměřeno: kolik slov knihy po zápisu lavice jako `ee` a `cth` jako `ete` splyne s jiným slovem knihy, a co to udělá se švem a se stavbou slova. Stojí to na dvou řádcích listu a na jednom prstenci.
>
> **Dvě věci z přepisu, které s tím jdou** (11. 10. 2026 večer). (1) Přepisovatel sám na 35 místech váhá mezi lavicí a obloučky: `[ch:ee]` 17krát, `[ee:ch]` 11krát, `[che:eee]` 4krát, `[eee:ech]` 3krát. (2) Holé `c`, tedy `c` mimo `ch`, `sh` a složené znaky, píše kniha 179krát ve 39 026 slovech, z toho 148krát v odstavcích, a skoro vždy jako slitek s vysokým znakem (`{ct}`, `{ck}` v přepisu): `cto`, `cty`, `cky`, `ctchy`, `qocky`. Je to jeden oblouček, vysoký znak a hned `o` nebo `y`, tedy `cth` bez pravé půlky lavice, a na skenu vypadá jako `e` před vysokým znakem. Řada má na šestnáctém místě právě tenhle samostatný oblouček. Deset náhodných míst z odstavců, s odkazy na stránky skenů ve výpisu:
>
> ![Deset náhodných slov s holým c v odstavcovém textu, vyříznutých ze skenů se sousedy; slovo podtržené červeně](images/teorie/c_v_textu.jpg)
>
> Skript `scripts/figures/bare_c_figure.py`, výpis `data/results/2026-10-11_bare_c_figure/bare_c_figure_run.txt`.
>
> **Oko RemoteFox na těch deseti místech** (11. 10. 2026 večer): `cty` na f28r.2 je nejspíš slité `e` s `t`: kdo píše `e` odspodu, projede horním tahem až do `t`. `qotecir` na f108r.3 je „100 % `qotear`“. `cod` na f49r.13 je `eod` nebo `dod` (nad obloučkem slabý stín, snad vybledlé `d`). `cky` na f113r.31 je nepovedené `ch`. `ctoiin` na f42r.21 je `etaiin`; řádek je celý zvláštní, začíná něčím jako slité `sho`. `ocki` na f53r.6 je `ckh` se zkomoleným pravým obloučkem. `ckcho` na f93r.29 a `ctey` na f27r.11 jsou totéž co f28r.2: `e` psané odspodu a napojené jedním tahem na vysoký znak. Z deseti holých `c` tedy čte šest jako `e` před vysokým znakem, dvě jako zkažené `ch` nebo `ckh`, jedno jako `a` a jedno jako `d` nebo `e`.
>
> **Co na to přepis.** Slovo na `e` a vysoký znak kniha má: v odstavcích začíná tak 28 slov (`ety` 6krát, `etaiin` 2krát, `etedy`, `etchal`, `ekar`, `epaiin`), kdežto na holé `c` a vysoký znak 40 (`cto` 5, `cty` 4, `cky` 3, `ctoiin`, `ctey`). `cty` a `ety`, `ctoiin` a `etaiin` jsou tedy tatáž slova dvakrát přepsaná. Uvnitř slov je `e` před vysokým znakem 650krát a holé `c` před ním 39krát: slitek je vzácnější zápis téhož. Otázka, jestli je `et` přípustný začátek, má odpověď v knize samé: je, 28krát přímo a 40krát pod jménem `c`. Z gramatiky (`docs/gramatika/KATALOG.md`) je jádro `ek` 51krát a `e` 52krát, skoro vždy s `q` nebo `qo` vpředu (`qekain`, `qoekeey`); holé `e` na začátku slova je vzácné, ale ne nepřípustné.

> ?? **RemoteFox, hypotéza s malou pravděpodobností (11. 10. 2026 večer): `sh` je lavice s vepsaným znakem, stejný případ jako `ckh`, `cth`, `cph`, `cfh`.** Vypadá jako `ch` (lavice, nejspíš dvě `e` za sebou), do kterého je doprostřed vepsáno `y`; byl by to pak pátý složený znak vedle čtyř s vysokým znakem. Není jisté, že vepsaný znak je `y`: může to být `s` nebo `r`. A není jisté pořadí: `eye`, `yee`, nebo `eey`; totéž platí pro vysoký znak v lavici, kde `ckh` nemusí být `eke`, ale `eek` nebo `kee`. Ověřit statistikou a gramatikou (`TODO.md`).
>
> Co k tomu na stránce už stojí: `sh` se v textu chová jako volný tvar `ch` (B1 až B3: stojí ve stejných slovech na stejných místech a volbu nepředpoví nic) a v prvním řádku odstavce ho slovo začínající lavicí má častěji (51 % proti 30 %). Kdyby `sh` bylo `ch` s vepsaným `y`, `s` nebo `r`, mělo by to vepsané někde nést něco, co `ch` nenese; dosud to nic nenese. Proti pořadí mluví zatím jen to, že u `cth` čteš `e t e`, protože obloučky jsou po obou stranách; u `sh` je smyčka nad lavicí, ne mezi obloučky.

## `ain`, `air`, `aiin`, `aiir` jako jeden znak

> ?? **RemoteFox, hypotéza:** Něco podezřelého je na `ain` / `air` / `aiin` / `aiir`. Podle mě je to jeden znak: píše se jako víc věcí, ale chová se jako jeden. Proto je `aiin` na šifrovacím kolečku.

![Čtvrtý prstenec kola kolem aiin a kolem ar, třetí prstenec kolem aiin a sloupec znaků listu f66r kolem air](images/teorie/f66r_aiin_jeden_znak.jpg)

> !! **RemoteFox (11. 10. 2026 večer): co mě přesvědčuje, že `ain`/`air` je jeden znak, je, že stojí v tabulce po jednom znaku na f66r. Totéž platí pro 169 bez `v`.** Sloupec znaků na listu má 34 řádků a 16 různých znaků: `o` `y` `d` `s` `sh` `f` 169 `x` `air` `e` 172 `t` `l` `r` `p` (a 195, které čteš jako 172). Je to tabulka po jednom znaku, pokud `sh` a `air` jsou jeden znak; jinak by to byla tabulka 31 znaků a tří slov. Co z toho plyne: `air` je jeden znak, a s ním celá rodina (`ain`, `aiin`, `aiir`, `ar`); `sh` je jeden znak (stojí tam dvakrát, sedí s tvým čtením `ee` s háčkem); 169 je jeden znak sám a `v` je druhý, protože na listu stojí 169 bez `v` a ve třetím prstenci stojí oba díly v obráceném pořadí, a jeden znak se po kusech neotáčí ([výřezy](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole)). Co ve sloupci není: z řady sedmnácti chybí právě `v`, `k`, `m`, 170 a 171, tedy znak, u kterého váháme, a dva, kterým nerozumíme; `a`, `ch`, `q`, `n` a čárky `i` ve sloupci nestojí vůbec. Co to znamená, nevíme.

- **`aiin` stojí na kole mezi jednotlivými znaky.** Čtvrtý prstenec začíná 27 položkami, z nichž 25 je jeden znak a zbylé dvě jsou `aiin` a `ar`: `o` `v` `l` `r` `m` `aiin` `d` 170 `e` `f` … `l` `r` 171 `ar` `o` `r?` `y` … S `aiin` a `ar` jako jedním znakem nemá ten úsek výjimku; první slovo (`dar`) přijde až po něm. Od 2. 11. 2026 je tam `s?` místo `r?` a za 27 položkami ještě značka `d`; první slovo je `as`, a to do rodiny `a` nepatří.
- **Na listu f66r je to stejné s `air`.** Stojí ve sloupci jednotlivých znaků, jedenáctý shora, mezi `x` a `d`. Je to jediná položka toho sloupce, která podle přepisu není jeden znak; s `air` jako jedním znakem je jich 34 z 34.
- **Ve třetím prstenci stojí `aiin` samo,** hned za `daiin`.
- **V knize** stojí jako slovo samo `aiin` 504krát, `ar` 403krát, `ain` 113krát, `air` 84krát a `aiir` 29krát. Některý z tvarů `ain`, `air`, `aiin`, `aiir` má 6374 slov z 39 026, každé šesté.
- **Rozklad slova, kterým projekt měří, to z poloviny už dělá:** `ain`, `aiin` a `ar` bere jako celou koncovku (`daiin` je `d` a `aiin`), kdežto `air` a `aiir` dělí na jádro s čárkami a koncovku `r` (`dair` je `d`, `ai`, `r`). Podle hypotézy by se dělit neměly.
- **Otevřené:** jestli jsou to čtyři různé znaky, nebo jeden psaný čtyřmi způsoby. Na kole samostatně stojí jen `aiin` a `ar`, ve sloupci listu jen `air`.
- **Ve třetím prstenci stojí `aiin` na místě značky** ([pokus 26](remotefox_analyza_spojeni_dokumentu.md#pokus-26-pravidlo-svu-jako-dane-jak-ho-kolo-rika-a-co-po-nem-zbude)): pod 169 čtvrté kopie řady, kde první tři kopie mají `o d`, `s y` a `vo`. Čtené jako značka konce `n` sedí i slovo za ním (`otal`; po `-n` před `k` píše text `o` v 62 %).
- **Ruka 2 píše `ar`, kde kolo píše `aiin`:** řádek f86v6.40 začíná `daiin ar qotal`, třetí prstenec končí `daiin aiin otal`. Jeden případ ([obrázek](remotefox_analyza_kola.md#dairal-jako-vsuvka)).
- **Značka 172 stojí před slovem třikrát a pokaždé před slovem z téhle rodiny:** `172 daiin` na kole, `saiir` a `ydaiin` na listu f66r (řádky 71 a 74; u druhého je to znak 195, který RemoteFox čte jako 172).
- **Celá rodina v jedné tabulce** (`a`, žádná až tři čárky, konec `n`, `r`, `l` nebo `m`; drží 96 % všech `a` knihy) je v gramatice: [rodina znaku `a`](docs/gramatika/rodina_a.md).
- **Počet čárek je jedno nastavení pro tvary s `n` i s `r`** ([pokus 27](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 13). Podíl `aiin` mezi `ain` a `aiin` a podíl `air` a `aiir` mezi tvary s `r` jdou po arších spolu: korelace +0,76 u ruky 2 (11 archů) a +0,79 u ruky 3 (8 archů). To je „chová se jako jeden“ změřené z jiné strany: čárky nepatří k `n` ani k `r`, ale ke znaku jako celku. Ruka 1 nekolísá a kolo má nastavení jedno: všech 7 tvarů s `n` má dvě čárky a 11 z 12 tvarů s `r` žádnou.
- **List f66r to nastavení možná zapisuje.** Řádky 58 až 62 mají každý jedno `aiir`, a znak sloupce u prostředního z nich je `air`. Takový úsek pěti řádků je v knize jediný, a ruka 5 píše `aiir` jen na archu kola (7krát ze 7). Na listu se ale hýbou jen tvary s `r`: `aiin` je tam 18krát z 18 a vedle každého `aiir` stojí v řádku i tvar s `ar`. Znak sloupce u řádku 60 končí na výřezu obloukem jako `n`, podle tvaru spíš `ain` než `air` (přepočet).

## Co stejný krok říká o zbytku písma

Obě hypotézy stojí na jednom kroku: co kolo nemá jako samostatný znak, to samostatný znak není. Vzala jsem tak všechny znaky, které kniha píše, a podívala se, které z nich má kolo jako položku samu pro sebe:

| znaky textu | kolik znaků textu to je | samostatně na kole |
|---|---|---|
| `o` `y` `d` `l` `k` `r` `t` `sh` `s` `p` `m` `f` | 60 % | ano |
| `a` | 8,7 % | jednou, v prvním prstenci, a hned za ním stojí samotné `r` |
| `e` | 12,0 % | ano: šestnácté místo řady (čtyřikrát) a jedna položka čtvrtého prstence (přepis `c`) |
| `n` a čárky `i` | 7,9 % | ne, jen v `aiin` a `aiir` |
| `ch` | 6,5 % | ne; je tam `sh` a `e`, a lavice jsou dvě `e` spojená čárkou (rámeček výš) |
| `q` | 3,2 % | ne, jen ve slově `qokar` |
| `cth` `ckh` `cph` `cfh` | 1,2 % | ne, jen `ocfhor` ve středu |

Hypotézy RemoteFox pokrývají řádek s `n` a čárkami a poslední řádek, a jediné samotné `a` kola stojí před `r`, takže ani `a` samo nejspíš není. Stejným krokem zbývají `ch` a `q`. `e`, druhý nejčastější znak textu, na kole samostatně stojí: šestnácté místo řady a položka čtvrtého prstence, které přepis čte `c`. Moje poznámka k tomu, ne nález: v textu se `e` chová jako čárky `i`. Píše se v řadách (`okey`, `okeey`) a čtvrtiny kola se liší právě jejich počtem ([pracovní stránka, pokus 11](remotefox_analyza_spojeni_dokumentu.md#pokus-11-ctvrtiny-rikaji-totez-ctyrikrat-pokazde-jinak)).

> !! **RemoteFox (11. 10. 2026 večer): na šifrovací tabulce chybí `a`. Vysoce podezřelé.** Co k tomu stojí v číslech: `a` samo kniha skoro nepíše, 96,3 % všech `a` stojí v rodině `a` + čárky + konec ([rodina znaku `a`](docs/gramatika/rodina_a.md)), zbylých 541 ze 14 715 hlavně před `s`, na konci slova, před `d` a před `k`. V řadě sedmnácti `a` není, ve čtvrtém prstenci stojí jen uvnitř položek `aiin` a `ar`, a jediné `a` prvního prstence stojí hned před `r`, tedy nejspíš `ar` psané zvlášť. Pod rodinou `a` to sedí: kolo nemá písmeno `a`, má znaky `aiin` a `ar`. Co je divné doopravdy: z rodiny na kole chybějí `al` a `am`, v knize 3 219 a 806 výskytů (`ar` 3 447, `aiin` 3 937), a `al` je přitom na kole uvnitř patnácti slov (`dal`, `otal`, `okal`, `shkeal`, `olkeedal`, `otardaly`, `arkaldy` …). Buď je `al` z `ar` nebo z `l` něčím, co pomůcka dělá jinak než znakem, nebo kolo není celá tabulka. Neměřeno.

**Soubory:** `scripts/archive/analysis/f66r_compound_signs.py`, `data/results/2026-10-09_f66r_compound_signs/f66r_compound_signs_run.txt`, obrázky `scripts/figures/f66r_compound_signs_figure.py`
