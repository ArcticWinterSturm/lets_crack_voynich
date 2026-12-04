# 2026-12-02 bifolio_i_bench

```toml
jmeno = "bifolio_i_bench"
datum = 2026-12-02
co = "Zrcadlo počtu `i` a podílu `ch`/`sh` po dvojlistech ve složkách 13 a 20 (zopakování tvrzení druhého čtení)"
otazka = "Mají protější listy téhož dvojlistu uvnitř složky podobnější `i_mean` a `ch_share` než jiné listy téže složky?"
mira = "sdružená vnitrotřídní korelace protějších listů standardizovaných uvnitř složky; list = průměr svých stránek; hlavní varianta bez prvního řádku odstavce"
nula = "listy rozdané znovu uvnitř složky (líc a rub listu spolu), 10 000 losů, p jednostranné"
kontrola = "box.control; na skutečných stránkách M a T po 20 losech: slova rozdaná ve složce, listy rozdané, nastavení na stránku, list a dvojlist; první registrace neprošla na síle, druhá (síla v sd listů) prošla"
skript = "workbench/b0/2026-12-02_dvojlist/bifolio_mirror.py; bifolio_common.py; bifolio_leave_out.py (dodatečně); bifolio_page_link.py; bifolio_k_share.py; bifolio_position.py"
verdikt = "ch_share: drží v M + T dohromady podle pravidla zapsaného předem, jiná složka B s aspoň 3 dvojlisty není; i_mean těsně ne; nesou to vnější a dnes sousedící dvojlisty, od polohy ve složce to nejde odlišit; jen přepis ZL"
fakta = ["I408", "I409", "I410"]
soubory = ["bifolio_mirror_run.txt", "bifolio_mirror_control1_run.txt", "bifolio_leave_out_run.txt", "bifolio_page_link_run.txt", "bifolio_k_share_run.txt"]
data_v_gitu = true
```

Zrcadlí se v Currier B počet `i` v rodině `a` a podíl `ch` proti `sh` po dvojlistech uvnitř složky? Tvrzení pochází z druhého čtení (nezávislý průchod); tady je zopakované naším kódem (`box.sources`, `box.control`) a našimi pravidly.

Skripty: `workbench/b0/2026-12-02_dvojlist/bifolio_common.py` (veličiny, statistika, nula, zasazení), `bifolio_mirror.py` (běh), `test_bifolio_common.py`. Výpis: [bifolio_mirror_run.txt](bifolio_mirror_run.txt).

## Registrace (zapsáno 2. 12. 2026 01:46 CET, před prvním číslem z rukopisu)

Před zápisem jsem viděla jen vazbu (které stránky tvoří které dvojlisty, ruce, jazyk, počty slov stránek) a četnosti jednotek v celém B. Žádnou veličinu po stránkách ani po listech.

**Co se ukázalo už z vazby.** Mapa složek a dvojlistů je táž jako u I209: proměnné stránky ZL `$Q` (složka), `$B` (dvojlist ve složce), `$F` (list), přes `analysis.stranka.bifolio_page_memory.bind()`. Složky, které mají aspoň 3 úplné dvojlisty v jazyce B, jsou v ní jen dvě: M (13, f75 až f84, 5 dvojlistů, ruka 2) a T (20, f103 až f116, 6 dvojlistů, ruka 3). Ostatní stránky B jsou jednotlivé dvojlisty ve smíšených složkách (D, E, F, G, H, Q). „Všechny složky B“ hlavního testu jsou tedy právě ty dvě, ze kterých tvrzení vzešlo; nezávislý materiál je jen pět bylinných dvojlistů ruky 2 (D, E, E, F, G) a složky s aspoň 2 dvojlisty B (E, F). Obojí je zaregistrované jako řádky vedle, verdikt na nich nestojí.

Chybějící listy: f109 a f110 (vnitřní dvojlist složky T) jsou ztracené a v ZL nejsou; f108 a f111 jsou dva listy dvojlistu, který ZL čísluje 6. f116v nemá text odstavce, list f116 je jeho líc. f115r nemá v ZL ruku: je v řádcích „B“ a „složka T“, v řádku „ruka 3“ není.

**1. Veličiny stránky** (kanonické čtení `box.sources`: `ch` a `sh` jsou jednotky kola, lavice s vysokým znakem vlastní jednotka, rodina `a` jedna jednotka; slovo s `?` zůstává, alternativa ZL `[a:b]` vstupuje první podobou). Poměr se počítá, jen když má jmenovatel aspoň 5.

- `i_mean`: průměrný počet `i` přes jednotky `ain`, `aiin`, `aiiin` (každá taková jednotka každého slova);
- `i_any`: totéž přes každou jednotku rodiny `a` s `i` (`air`, `aiir` …; definice druhého čtení), vedle;
- `ch_share`: slova s jednotkou `ch` / (slova s `ch` + slova s `sh`); slovo s oběma se počítá na obou stranách; lavice (`cth` …) se nepočítá;
- `k_share`: slova s `k` / (slova s `k` + slova s `t`), `e_mean`: průměrný počet jednotek `e` na slovo, `n_words`: počet slov.
- Varianty: bez prvního řádku každého odstavce (hlavní, podle I396) a se všemi řádky. Řez slepených slov po `l` (I374) nedělám: `ch_share` ani `i_mean` nemění (slovo `lchedy` má `ch` tak jako tak), mění jen `n_words` a `e_mean`.

**2. Statistika (jedna hlavní, zvolená předem).** List = průměr svých stránek. Uvnitř složky se listy úplných dvojlistů standardizují (průměr 0, sd 1 přes ty listy) a r = průměr součinů z(list) · z(protější list) přes všechny dvojlisty všech složek: sdružená vnitrotřídní korelace protějších listů. Nula: listy rozdané znovu uvnitř složky (líc a rub listu zůstávají spolu), 10 000 losů, p jednostranné = (1 + počet losů s r ≥ pozorované) / 10 001. Vedle po stránkách: součiny jen stejné strany (líc s lícem, rub s rubem; to je párování druhého čtení) a jen stejné tváře rozloženého archu (líc s rubem); nula stejná.

**3. Rozsah.** Hlavní: všechny složky s aspoň 3 úplnými dvojlisty B dohromady (M a T), `i_mean` a `ch_share`, bez prvních řádků, po listech. Vedle: ruka 2 a ruka 3 zvlášť, složky M a T zvlášť (zopakování), složky s aspoň 2 dvojlisty, pět bylinných dvojlistů ruky 2 jako jedna skupina (listy rozdané mezi všech pět; poloha v knize se tím nedrží), jazyk A ruky 1 stejným pravidlem.

**4. Kontrola** na skutečných stránkách složek M a T, po 20 losech, pro `ch_share` i `i_mean`; „hlásí“ = p < 0,01:
- (i) slova rozdaná mezi stránky složky; skutečné stránky s listy rozdanými ve složce: hlásí nejvýš ve 2 z 20;
- (ii) nastavení na dvojlist (+ nebo − 0,075, tedy rozdíl 0,15 mezi vysokým a nízkým dvojlistem; `sh` ↔ `ch`, resp. `ain` ↔ `aiin` přepsané v odpovídajícím podílu jednotek) zasazené na slova rozdaná: hlásí aspoň v 18 z 20; zasazené na skutečné stránky s rozdanými listy (zůstává skutečný rozptyl stránek a listů): aspoň v 16 z 20. Síly 0,04 a 0,15 se vypíšou jako křivka síly, kontrola na nich nestojí;
- (iii) totéž nastavení losované nezávisle po stránkách a po listech, síla 0,15: hlásí nejvýš ve 2 z 20.

**5. Hustota.** Zrcadlo po odečtení přímky na `n_words` z listů uvnitř složky; korelace `i_mean` a `ch_share` po stránkách uvnitř složky po odečtení `n_words`; složka T bez f108v, f111r, f111v, f116r.

**6. Slovník, nebo nastavení.** `ch_share` zvlášť pro páry `chedy`/`shedy`, `chey`/`shey`, `chol`/`shol`, `cheey`/`sheey`, `chdy`/`shdy` a pro zbytek; `i_mean` pro `daiin`/`dain`, `qokaiin`/`qokain`, `okaiin`/`okain`, `aiin`/`ain`, `otaiin`/`otain` a zbytek (počty sečtené přes list, list potřebuje 5 slov páru). Navíc rozklad hodnoty stránky: kostra = slovo s jednotkami `ch`/`sh` (resp. `ain`/`aiin`/`aiiin`) nahrazenými okénkem; část slovníku = co dají kostry stránky při průměru složky, vlastní přebytek = hodnota stránky minus to.

**7. Vazba.** Korelace `i_mean` a `ch_share` po stránkách uvnitř složky (odečtený průměr složky), nula: jedna z veličin rozdaná mezi stránky složky, p oboustranné. Zvlášť M + T, M, T, stránky B ostatních složek, A.

**8. Zkreslení přepisem** (doplněk zadání, zaregistrováno před během). (a) Druhý nezávislý přepis těch stránek v repu není: `data/` drží jen ZL a soubory z něj odvozené, `box.sources` čte ZL a jeho čtení f49v a f66r. Složky M a T jsou tedy jen ZL, ze skenu nečtené. (b) Ze surového souboru ZL podíl slov odstavců stránky s alternativou `[a:b]` nebo s `?`: zrcadlí se po dvojlistech? jde s `i_mean` nebo `ch_share` po stránkách uvnitř složky? (c) Ztracený tenký tah by dal méně `i` (r < 0 s `i_mean`) a `ch` místo `sh` (r > 0 s `ch_share`); jen číslo.

**Předpověď.** Hlavní test: `ch_share` vyjde (p < 0,01), `i_mean` slaběji (0,01 až 0,1), obojí hlavně ze složky T; `e_mean` a `k_share` ne (I209); `n_words` se v T zrcadlí. Po odečtení `n_words` `ch_share` zůstane, `i_mean` v T zeslábne. A: nic. Bylinné dvojlisty ruky 2: málo (5), nerozhodne. Slovník: zrcadlo `ch_share` bude ve vlastním přebytku uvnitř koster, ne v části slovníku. Nejistá čtení: bez zrcadla.

**Pravidlo verdiktu.** „Drží“, když hlavní test dá p < 0,01 pro `i_mean` nebo `ch_share`, kontrola 4 projde a efekt přežije odečtení `n_words` (p < 0,05 na reziduích). Jinak „drží jen ve dvou složkách“ / „je to hustota“ / „ne“. Protože hlavní rozsah jsou právě ty dvě složky, „drží“ tu znamená „drží v M + T dohromady“; o zbytku B rozhodují jen řádky vedle. Dva testy na hladině 0,01 dávají dohromady asi 0,02.

## Změna kontroly po prvním běhu (2. 12. 2026 01:49 CET, rukopis stále neměřený)

První registrace (pravidlo `8821877e…`, jen kontrola; výpis [bifolio_mirror_control1_run.txt](bifolio_mirror_control1_run.txt)) **kontrolou neprošla**, a to na síle, ne na falešných hlášeních: nuly a nastavení po stránce a po listu hlásily 0 z 20 všude, ale nastavení na dvojlist ±0,075 test chytil na rozdaných slovech 18 z 20 (`ch`) a jen 9 z 20 (`i`), a na skutečných stránkách s rozdanými listy 2 a 0 z 20 (±0,15 tam: 16 a 1 z 20). Důvod: s 11 dvojlisty potřebuje p < 0,01 r kolem 0,68 a ±0,075 je proti skutečnému rozptylu listů malé (sd listů složky: `ch_share` M 0,061, T 0,117; `i_mean` M 0,185, T 0,208; to jsou jediná čísla z rukopisu, která jsem viděla, a zrcadlo z nich nejde poznat).

Opravila jsem nástroj, ne míru: síla zasazení na skutečných stránkách je teď v násobcích sd listů složky. Kontrola stojí na ±2 sd (dvojlist pak nese asi 0,8 rozptylu listů; tvrzení k zopakování má r 0,68 až 0,78) na skutečných stránkách s rozdanými listy (aspoň 16 z 20) a na ±0,15 na rozdaných slovech (aspoň 18 z 20); nastavení po stránce a po listu se zasazuje na oba podklady (nejvýš 2 z 20). Míra, nula, rozsah a pravidlo verdiktu se nezměnily. Změna je v registraci v poli `changes`.

Zkouška druhé registrace bez rukopisu (pravidlo `e7364ab8…`): všechny kontroly prošly; křivka síly na skutečných stránkách: ±1 sd 8 (`ch`) a 10 (`i`) z 20, ±1,5 sd 15 a 19, ±2 sd 19 a 19. **Mez testu, známá předem:** zrcadlo, které nese méně než asi polovinu rozptylu listů, test s 11 dvojlisty většinou nevidí; „ne“ tedy bude znamenat nejvýš „slabé“.

## Výsledky (2. 12. 2026 01:53 CET; registrace `dc0a8b51…`, 00:50:03 UTC)

Všechna čísla z [bifolio_mirror_run.txt](bifolio_mirror_run.txt), není-li řečeno jinak. Čtení: `box.sources`, složky M a T jsou celé z ZL.

**Verdikt slovy.** Podle pravidla zapsaného předem vychází „drží“, ale jen pro `ch_share` a jen v tom smyslu, který pravidlo předem přiznalo: v M + T dohromady. Jiná složka B s aspoň 3 dvojlisty neexistuje, takže „drží“ a „drží jen ve dvou složkách“ jsou tu totéž. `i_mean` hlavním testem neprošel těsně (p 0,0103 proti 0,01). Dodatečný rozbor (níž) ukazuje, že zrcadlo nesou vnější dvojlist a dvojlist, jehož listy dnes sousedí; bez nich ve zbylých 7 dvojlistech není vidět (r +0,16), i když na 7 dvojlistech test skoro nemá sílu. Od „kraj a střed složky jsou jiné než zbytek“ to tedy odlišit nejde. Platí pro přepis ZL, na skenu neověřeno.

**Kontrola (bod 4): prošla ve druhé registraci, v první ne** (viz „Změna kontroly“ výš). Druhá, po 20 losech, `ch` / `i`: slova rozdaná 0 / 0, listy rozdané 0 / 0, nastavení na stránku 0 / 0 (na rozdaných slovech) a 0 / 1 (na skutečných stránkách), na list 0 / 0 a 0 / 0; nastavení na dvojlist ±0,15 na rozdaných slovech 20 / 19, ±2 sd na skutečných stránkách 19 / 19. Křivka síly: ±0,04 na rozdaných slovech 8 / 1, ±0,075 16 / 11; ±1 sd na skutečných stránkách 8 / 10, ±1,5 sd 15 / 19.

**Hlavní test (bod 3), M + T, 11 dvojlistů, bez prvních řádků, po listech:**

| veličina | r | p | se všemi řádky | po stránkách, stejná strana | stejná tvář archu |
|---|---|---|---|---|---|
| `ch_share` | +0,764 | 0,0007 | +0,813, p 0,0009 | +0,508, p 0,0040 | +0,522, p 0,0007 |
| `i_mean` | +0,539 | 0,0103 | +0,446, p 0,0298 | +0,435, p 0,0083 | +0,426, p 0,0231 |
| `i_any` | +0,557 | 0,0134 | +0,421, p 0,0413 | +0,458, p 0,0030 | +0,420, p 0,0326 |
| `k_share` | +0,596 | 0,0051 | +0,506, p 0,0043 | +0,224, p 0,1165 | +0,400, p 0,0183 |
| `e_mean` | +0,121 | 0,2301 | +0,141, p 0,2150 | +0,085, p 0,1929 | +0,130, p 0,2488 |
| `n_words` | +0,232 | 0,1264 | +0,367, p 0,0555 | +0,244, p 0,0916 | +0,267, p 0,0460 |

Po rukou (ruka 2 = složka M, ruka 3 = složka T bez f115r): `ch_share` +0,658 (p 0,0249) / +0,849 (p 0,0133); `i_mean` +0,416 (p 0,1463) / +0,584 (p 0,0434). Žádná složka sama p < 0,01 nedá; dává ho až součet. Vedle: složky s aspoň 2 dvojlisty (přibudou E a F, 15 dvojlistů) `ch_share` +0,600 (p 0,0010), `i_mean` +0,179 (p 0,0965); pět bylinných dvojlistů ruky 2 jako skupina `ch_share` +0,499 (p 0,0717; se všemi řádky +0,157, p 0,3165), `i_mean` +0,305 (p 0,2005). A (ruka 1, 17 dvojlistů v 5 složkách): `ch_share` −0,146 (p 0,4472), `i_mean` +0,286 (p 0,0242; se všemi řádky +0,349, p 0,0089), `k_share` +0,418 (p 0,0059; +0,515, p 0,0022), `n_words` +0,360 (p 0,0140).

Nečekané: `k_share` se zrcadlí v B (p 0,0051, hlavně T: +0,807, p 0,0111) i v A (p 0,0059 a 0,0022). Počet `e` ne, jak říká I209.

**Složky 13 a 20 zvlášť** (list / stejná strana; poslední sloupec je Pearson stránek stejné strany, statistika druhého čtení):

| složka | veličina | po listech | stejná strana | Pearson (n) |
|---|---|---|---|---|
| M (13) | `ch_share` | +0,658, p 0,0260 | +0,471, p 0,0708 | +0,678 (10) |
| M (13) | `i_mean` | +0,416, p 0,1527 | +0,288, p 0,1403 | +0,379 (10) |
| M (13) | `e_mean` | +0,010, p 0,4005 | +0,160, p 0,1773 | +0,208 (10) |
| M (13) | `n_words` | −0,120, p 0,5028 | −0,001, p 0,4794 | +0,137 (10) |
| T (20) | `ch_share` | +0,853, p 0,0107 | +0,542, p 0,0176 | +0,681 (11) |
| T (20) | `i_mean` | +0,641, p 0,0247 | +0,567, p 0,0087 | +0,753 (11) |
| T (20) | `e_mean` | +0,213, p 0,2469 | +0,017, p 0,4020 | +0,029 (11) |
| T (20) | `n_words` | +0,526, p 0,1074 | +0,467, p 0,0621 | +0,564 (11) |

List po listu (bez prvních řádků; list = průměr líce a rubu; dvojlisty od vnějšího dovnitř):

| složka | dvojlist | listy | `i_mean` | `ch_share` | `n_words` |
|---|---|---|---|---|---|
| M | 1 | f75 ~ f84 | 1,144 ~ 1,547 | 0,456 ~ 0,539 | 304 ~ 291 |
| M | 2 | f76 ~ f83 | 1,646 ~ 1,704 | 0,602 ~ 0,631 | 429 ~ 265 |
| M | 3 | f77 ~ f82 | 1,751 ~ 1,581 | 0,628 ~ 0,680 | 294 ~ 252 |
| M | 4 | f78 ~ f81 | 1,460 ~ 1,522 | 0,581 ~ 0,610 | 276 ~ 216 |
| M | 5 | f79 ~ f80 (dnes sousedí) | 1,281 ~ 1,322 | 0,519 ~ 0,558 | 307 ~ 350 |
| T | 1 | f103 ~ f116 (f116 jen líc) | 1,463 ~ 1,222 | 0,490 ~ 0,566 | 327 ~ 463 |
| T | 2 | f104 ~ f115 | 1,763 ~ 1,596 | 0,845 ~ 0,856 | 310 ~ 301 |
| T | 3 | f105 ~ f114 | 2,027 ~ 1,787 | 0,815 ~ 0,893 | 279 ~ 290 |
| T | 4 | f106 ~ f113 | 1,757 ~ 1,832 | 0,744 ~ 0,815 | 282 ~ 340 |
| T | 5 | f107 ~ f112 | 1,725 ~ 1,673 | 0,816 ~ 0,835 | 322 ~ 296 |
| T | 6 | f108 ~ f111 (dnes sousedí, f109 a f110 chybí) | 1,576 ~ 1,389 | 0,768 ~ 0,686 | 422 ~ 518 |

V obou složkách je `ch_share` nízko na vnějším dvojlistu (M 0,46 a 0,54 proti 0,58 až 0,68 u dvojlistů 2 až 4; T 0,49 a 0,57 proti 0,74 až 0,89 u dvojlistů 2 až 5) a níž na vnitřním (M 0,52 a 0,56; T 0,77 a 0,69); `i_mean` stejně. Čte se to i jako oblouk přes každou polovinu složky (M po listech: 0,46 0,60 0,63 0,58 0,52 | 0,56 0,61 0,68 0,63 0,54).

**Které dvojlisty to nesou** ([bifolio_leave_out_run.txt](bifolio_leave_out_run.txt), dodatečně po pohledu, žádný řádek není verdikt). `ch_share`, M + T: bez kteréhokoli jednoho dvojlistu r +0,544 až +0,781 (p 0,0007 až 0,0102; nejvíc ubere T1 = f103 ~ f116: p 0,0102, složka T sama pak +0,430, p 0,1233). Bez dnes sousedících (M5, T6) +0,784 (p 0,0032, 9 dvojlistů); bez vnějších (M1, T1) +0,531 (p 0,0119); bez obojích +0,160 (p 0,1655, 7 dvojlistů). `i_mean`: bez sousedících +0,449 (p 0,0188), bez vnějších +0,645 (p 0,0036), bez obojích +0,267 (p 0,1128). Mez: se 7 dvojlisty test nemá sílu (křivka síly je pro 11), takže „bez obojích nic“ je slabé, ne „ne“.

**Hustota (bod 5).** `n_words` se samo zrcadlí jen v T (+0,526, p 0,1074; M −0,120). Po odečtení `n_words`: M + T `ch_share` +0,621 (p 0,0031), `i_mean` +0,400 (p 0,0492); M `ch_share` +0,688 (p 0,0185), `i_mean` +0,421 (p 0,1394); T `ch_share` +0,565 (p 0,0577), `i_mean` +0,382 (p 0,1456). Ve složce T jdou obě veličiny proti počtu slov stránky (`i_mean` r −0,630, p 0,0008; `ch_share` −0,452, p 0,0283; 23 stránek), ve složce M ne (−0,232 a −0,118). **Složka T bez f108v, f111r, f111v, f116r** (čtyři nejdelší stránky; zbudou 4 dvojlisty): `ch_share` +0,095 (p 0,3342), `i_mean` +0,163 (p 0,2656), `n_words` −0,402. Zrcadlo složky T tedy stojí na dvojlistech 1 a 6 s dlouhými stránkami; v M hustota roli nehraje.

**Slovník, nebo nastavení (bod 6).** Nedrží v každém páru. Složka T: `chedy`/`shedy` +0,485 (p 0,0318), `chey`/`shey` +0,674 (p 0,0880, 4 dvojlisty), `cheey`/`sheey` +0,461 (p 0,0783), `chol`/`shol` +0,358 (3 dvojlisty), zbytek +0,844 (p 0,0149); vlastní přebytek uvnitř koster +0,784 (p 0,0187), část slovníku +0,887 (p 0,0011). Složka M: `chedy`/`shedy` −0,611 (p 0,9470, 407 slov, nejčastější pár jde proti), `chey`/`shey` −0,264, ostatní páry mají málo slov; zbytek +0,418 (p 0,1134), vlastní přebytek +0,650 (p 0,0674), část slovníku −0,332. `chdy`/`shdy` nemá dost slov nikde. `i_mean`: `daiin`/`dain` nic (M + T −0,009; M +0,004; T −0,021), `qokaiin`/`qokain` +0,407 (p 0,0584; M +0,746 na 4 dvojlistech, T +0,136), `okaiin`/`okain` +0,452 (jen T, p 0,1063), samotné `aiin`/`ain` +0,824 (jen T, p 0,0008), `otaiin`/`otain` −0,079, zbytek +0,647 (p 0,0046); vlastní přebytek +0,428 (p 0,0282), část slovníku +0,464 (p 0,0251). V T je to tedy slovník i nastavení zároveň, v M zrcadlo `ch_share` netáhne nejčastější pár, ale ostatní slova; `i` táhne `aiin`/`ain` v T a zbytek, `daiin`/`dain` vůbec.

**Vazba `i_mean` ~ `ch_share` po stránkách uvnitř složky (bod 7).** M + T +0,633 (p 0,0001, 43 stránek; po odečtení `n_words` +0,555, p 0,0001); M +0,681 (p 0,0009; +0,676, p 0,0010); T +0,648 (p 0,0009; +0,524, p 0,0086); T bez čtyř stránek +0,518 (p 0,0254; +0,500, p 0,0273). Stránky B ostatních složek +0,131 (p 0,5759, 29 stránek), A −0,058 (p 0,5916, 94 stránek). Tohle je nejpevnější číslo celého pokusu a dvojlist k němu není potřeba: ve složkách M a T mají stránky s víc `i` i víc `ch`, hustota to nevysvětlí, jinde v B a v A to není.

**Přepis (bod 8).** (a) Druhý nezávislý přepis v repu není. (b) Podíl slov s `[a:b]` nebo `?` v surovém ZL je malý (M průměr 0,0116, T 0,0163 slov stránky) a po dvojlistech se nezrcadlí (M + T −0,108, p 0,5051; M −0,242; T +0,004). (c) Se stránkami uvnitř složky: M `i_mean` +0,191 (p 0,4260), `ch_share` +0,281 (p 0,2385); T `i_mean` −0,399 (p 0,0560), `ch_share` −0,382 (p 0,0745). Ztracený tenký tah by dal `i` dolů a `ch` nahoru; v T jde obojí dolů, v M obojí nahoru, nic z toho pod 0,05. Stopa zkreslení přepisem tu není, ale značky nejistoty jsou hrubé měřidlo (1 až 2 % slov) a složky jsou jen v ZL.

**Předpověď proti výsledku.** Sedí: `ch_share` vyšel, `i_mean` slaběji, `e_mean` ne, A pro `ch_share` nic, nejistota bez zrcadla, `ch_share` přežije odečtení `n_words`. Nesedí: `k_share` se zrcadlí (čekala jsem ne); `n_words` v T jen +0,53 (p 0,11); „zrcadlo `ch_share` jen uvnitř koster“ neplatí (v T je i v části slovníku, v M jde nejčastější pár proti); A má slabé zrcadlo `i_mean` a `k_share`.

**Proti číslům druhého čtení.** Jeho korelace se naším čtením opakují: složka 13 `ch` +0,678 (se všemi řádky +0,762; hlášeno +0,75), `i` +0,379 (`i_any` +0,462; hlášeno +0,43); složka 20 `i` +0,753 (`i_any` +0,803; hlášeno +0,78), `ch` +0,681 (hlášeno +0,68); `e` +0,208 a +0,029; `n_words` ve složce 20 +0,564 (hlášeno +0,65), `i` proti `n_words` po stránkách −0,630 (hlášeno −0,63). Liší se p: hlášených 0,0026 (složka 13, `ch`) a 0,0016 (složka 20, `i`) naše nula nedává (0,0260 až 0,0708 a 0,0087 až 0,0247). Původní skripty žádné p ani permutaci nepočítají; berou stránky stejné strany jako nezávislé páry, kdežto naše nula drží líc a rub listu spolu, takže nezávislých jednotek je polovina. Další rozdíly původního kódu: počet `i` přes celou rodinu `a` (`air`, `ail`, `aim` taky), slova s `ch` i `sh` zároveň a slova s lavicí vyřazená, řez `l` + vysoký znak (I374), stránky pod 30 slov ven, dvojlist jako součet čísel listů (159, 219), ne z vazby ZL.

**Meze.** Dvě složky, 11 dvojlistů; šest veličin krát varianty bez opravy na počet testů (verdikt stojí jen na dvou řádcích); zrcadlo slabší než asi polovina rozptylu listů test nevidí; symetrický průběh přes složku (kraj a střed jiné) dává tutéž statistiku jako nastavení na arch; nula nedrží podobnost sousedních stránek (I202), proto řádek „bez sousedících“; jen ZL.

**Co z toho dál (hypotéza, neměřeno).** Když je `ch_share` a `i_mean` nízko na první a poslední stránce složky a uprostřed, a obojí jde po stránkách spolu, nabízí se spíš poloha ve složce (začátek a konec oddílu, změna konfigurace kola v průběhu psaní složky) než arch pergamenu. Rozliší to pořadí psaní: na rozloženém archu se píše tvář po tváři, a tvář archu tu vychází stejně jako strana (`ch_share` +0,522 proti +0,508), takže ani jedno pořadí zatím nevede.

## Pokračování A: vazba `i_mean` ~ `ch_share` po odečtení polohy ve složce

### Registrace (2. 12. 2026 02:01 CET, před prvním číslem těchto měr z rukopisu)

Výhrada k bodu 7: obě veličiny jdou obloukem přes složku (nízko na kraji a ve středu), takže korelace po stránkách (+0,633) může být zrcadlo podruhé. Skript `workbench/b0/2026-12-02_dvojlist/bifolio_page_link.py`, statistiky v `bifolio_position.py`. Z rukopisu znám jen čísla výš (včetně tabulky listů po listech, ne po stranách: rozdíly líc − rub jsem nepočítala, hodnoty po stranách jsou ale ve výpisu prvního běhu a u f108 jsem je viděla).

Složky M a T, bez prvních řádků odstavců (se všemi řádky vedle), každé p jednostranné (kladná vazba):
- **(1)** rezidua po odečtení průměru dvojlistu (všech jeho stránek), korelace reziduí; nula: jedna veličina rozdaná mezi stránky téhož dvojlistu;
- **(2) hlavní:** u každého listu rozdíl líc − rub obou veličin, korelace rozdílů přes počátek (znaménko rozdílu je konvence) přes 21 listů s oběma stranami; nula: znaménka rozdílů jedné veličiny přehozená náhodně. Vedle Pearson rozdílů proti listům rozdaným ve složce;
- **(3)** původní korelace po stránkách, nula posunem jedné veličiny v kruhu po pořadí stránek složky, všechny kombinace posunů (M 20 × T 23 = 460 i s nulovým, nejmenší p 0,0022; M samo 0,05, T samo 0,0435);
- **(0)** původní korelace proti stránkám rozdaným ve složce (číslo prvního běhu).

**Verdikt předem:** „nastavení stránky“, když (2) dá p < 0,01, nebo (2) p < 0,05 a zároveň (1) p < 0,01; „oblouk složky“, když (1) i (2) dají p > 0,1; jinak „nerozhodnuto“. Když (2) zasazené nastavení nevidí: „nerozhodnuto, test nemá sílu“.

**Kontrola** na slovech M a T rozdaných mezi stránky složky, 20 losů: (i) oblouk zasazený do obou veličin podle polohy (vnější a vnitřní dvojlist dolů, ostatní nahoru; `ch` ±0,08, `i` ±0,20) s vlastním nastavením každé stránky pro každou veličinu zvlášť, bez společného: (0) musí hlásit (aspoň 18 z 20), verdikt nesmí říct „nastavení“ (nejvýš 2 z 20); (ii) jedna skrytá hodnota stránky hýbe oběma veličinami (síla, která dá korelaci po stránkách kolem 0,6), sama a nad obloukem: verdikt musí říct „nastavení“ (aspoň 16 z 20); slova rozdaná bez čehokoli: nejvýš 2 z 20.

Zkouška kontroly bez rukopisu (síly zvolené jednou, neladěné): bez vazby „nastavení“ 0 z 20; oblouk: (0) hlásí 20 z 20, „nastavení“ 1 z 20 (říká „oblouk“ 14 z 20); společné nastavení (medián r po stránkách +0,645): „nastavení“ 19 z 20, z toho samotné (2) p < 0,01 jen 15 z 20; nad obloukem 18 z 20 ((2) samo 13 z 20). Poloviční síla (r kolem 0,3): 4 z 20. **Mez předem:** (2) na 21 listech vidí společné nastavení o síle r 0,6 ve dvou třetinách až třech čtvrtinách losů, s (1) dohromady v devíti z deseti; vazbu o síle r 0,3 test nevidí. Nula (3) oblouk neodstraní (na zasazeném oblouku hlásí 20 z 20 při p < 0,05), sama tedy nic nerozhoduje.

**Předpověď.** Vazba zčásti zůstane: (1) r +0,3 až +0,5 s p < 0,05, (2) r +0,3 až +0,4 s p mezi 0,01 a 0,1, (3) p pod 0,05. Podle pravidla nejspíš „nerozhodnuto“, „nastavení“, pokud (1) vyjde pod 0,01. f108 (líc `ch` 0,882, rub 0,655; `i` 1,633 proti 1,519) bude mezi listy, které (2) nesou.

### Výsledek A (2. 12. 2026 02:04 CET; registrace `212a2640…`, 01:01:22 UTC; [bifolio_page_link_run.txt](bifolio_page_link_run.txt))

**Verdikt: nerozhodnuto, a většina z +0,633 je oblouk složky.** Kontrola prošla (bez vazby „nastavení“ 0 z 20, oblouk 1 z 20 a (0) na něm hlásí 20 z 20, společné nastavení 19 z 20, nad obloukem 18 z 20). Test tedy sílu na nastavení stránky o síle r 0,6 má a takové nastavení by viděl; v rukopise ho nevidí. Po odečtení polohy zbývá vazba asi poloviční (r +0,25 až +0,33), a tu test vidí jen ve 4 z 20 losů, takže ji nejde ani potvrdit, ani vyloučit.

M + T, bez prvních řádků (p jednostranné):

| míra | r | p |
|---|---|---|
| (0) stránky ve složce, stránky rozdané | +0,633 | 0,0001 |
| (1) rezidua po průměru dvojlistu | +0,247 | 0,0770 |
| (2) líc − rub, znaménka přehozená (hlavní, 21 listů) | +0,326 | 0,0121 |
| (2) Pearson rozdílů, listy rozdané ve složce | +0,374 | 0,0295 |
| (3) posun v kruhu (460 kombinací, nejmenší p 0,0022) | +0,633 | 0,0022 |

Pravidlo: (2) není pod 0,01; (2) je pod 0,05, ale (1) není pod 0,01; (1) není nad 0,1. Tedy „nerozhodnuto“. Se všemi řádky slabší: (1) +0,174 (p 0,1525), (2) +0,231 (p 0,0453). (3) vychází na nejmenším dosažitelném p, ale kruhová nula oblouk neodstraní (na zasazeném oblouku hlásí 20 z 20), takže nic nerozhoduje.

Po složkách (vedle, málo listů): M (1) +0,394 (p 0,0525), (2) +0,276 (p 0,1316, 10 listů); T (1) +0,107 (p 0,3824), (2) +0,462 (p 0,0044, 11 listů; se všemi řádky +0,203, p 0,1746). Složka T jen ze čtyř prostředních dvojlistů (16 stránek, bez f108v, f111r, f111v, f116r a jejich neúplných dvojlistů): (0) −0,019 (p 0,5371), (1) −0,067, (2) +0,487 (p 0,0175, 8 listů). Korelace po stránkách složky T tedy celá stojí na dvojlistech 1 a 6; číslo +0,518 z prvního běhu počítalo i f103r, f103v a f108r (19 stránek).

Listy míry (2), líc − rub (bez prvních řádků; podíl = příspěvek listu k r, součet je +0,326):

| list | dvojlist | rozdíl `i_mean` | rozdíl `ch_share` | rozdíl `n_words` | podíl na r |
|---|---|---|---|---|---|
| f75 | M1 | −0,125 | +0,073 | +167 | −0,030 |
| f84 | M1 | −0,003 | +0,046 | −38 | −0,000 |
| f76 | M2 | −0,566 | −0,032 | +174 | +0,059 |
| f83 | M2 | +0,007 | +0,057 | +68 | +0,001 |
| f77 | M3 | −0,011 | +0,007 | +3 | −0,000 |
| f82 | M3 | +0,381 | +0,077 | +2 | +0,097 |
| f78 | M4 | −0,036 | +0,172 | −3 | −0,021 |
| f81 | M4 | −0,156 | −0,019 | −37 | +0,010 |
| f79 | M5 | +0,170 | +0,061 | +20 | +0,034 |
| f80 | M5 | −0,046 | −0,011 | +82 | +0,002 |
| f103 | T1 | +0,000 | −0,028 | +22 | −0,000 |
| f104 | T2 | +0,041 | −0,059 | −13 | −0,008 |
| f115 | T2 | +0,171 | +0,051 | +38 | +0,029 |
| f105 | T3 | +0,109 | +0,047 | −34 | +0,017 |
| f114 | T3 | +0,046 | +0,066 | +61 | +0,010 |
| f106 | T4 | +0,008 | +0,072 | −3 | +0,002 |
| f113 | T4 | −0,010 | −0,090 | +25 | +0,003 |
| f107 | T5 | +0,141 | +0,027 | +32 | +0,012 |
| f112 | T5 | −0,167 | −0,029 | +1 | +0,016 |
| f108 | T6 | +0,113 | +0,227 | −162 | +0,084 |
| f111 | T6 | +0,244 | +0,011 | +75 | +0,009 |

Stejné znaménko obou rozdílů má 15 z 21 listů. Nesou to f82 (+0,097), f108 (+0,084) a f76 (+0,059), dohromady +0,240 z +0,326. **f108:** rub má o 162 slov víc než líc a zároveň nižší `ch` (o 0,227, největší rozdíl `ch` ze všech listů) i nižší `i` (o 0,113); je to tatáž dlouhá stránka f108v, která nese zrcadlo a hustotu složky T. Bez f108 (dodatečně): r +0,312, p 0,0276 (20 listů); sám tedy výsledek nedělá. U f76 jde s delší stránkou nižší `i` (−0,566 při +174 slovech), u f75 a f78 jdou rozdíly proti sobě.

**Předpověď proti výsledku.** Sedí „vazba zčásti zůstane“ a „nerozhodnuto“; (2) vyšlo v pásmu (+0,326, p 0,012), (1) slabší než čekáno (+0,247, p 0,077 místo p < 0,05).

**Co to mění na bodu 7 výš.** Věta „nejpevnější číslo pokusu a dvojlist k němu není potřeba“ neplatí v té síle: korelace +0,633 je z větší části tentýž oblouk složky jako zrcadlo. Samostatná vazba stránek je nejvýš poloviční a nerozhodnutá.

## Pokračování B: `k_share` po dvojlistech, dvě nuly

### Registrace (2. 12. 2026 02:03 CET, před prvním číslem pod kruhovou nulou)

První běh našel nečekaně zrcadlo `k_share` v A (ruka 1, 17 dvojlistů v 5 složkách, p 0,0059) i v B (M + T, p 0,0051) proti listům rozdaným ve složce. Ta nula nedrží, co je známé: sousední stránky jsou si v `k`/`t` podobné (I202) a vnitřní dvojlist jsou dva sousední listy. Skript `workbench/b0/2026-12-02_dvojlist/bifolio_k_share.py`.

Statistika jako v hlavním testu (bez prvních řádků; se všemi vedle), dvě nuly vedle sebe: listy rozdané ve složce (10 000 losů) a **posun v kruhu** po pořadí listů složky, všechny kombinace posunů složek, přesně. Složka s L listy dá jen L / 2 různých párování (posun o L / 2 vrátí tytéž páry):
- **A:** složky A (8 listů, 4 párování), B (6, 3), C (8, 4), D (6, 3; dvojlist 2 je v jazyce B, kruh jde přes zbylé listy), G (6, 3): 432 různých kombinací, nejmenší dosažitelné p 0,0023;
- **B:** M (10 listů, 5 párování), T (12, 6): 30 kombinací, **nejmenší dosažitelné p 0,0333**. Pod kruhovou nulou tedy B p < 0,01 dát nemůže, ať je v datech cokoli.

**Verdikt předem:** „dvojlist“, když p pod kruhovou nulou < 0,01; „sousedství, ne dvojlist“, když je > 0,1 a přitom nula s rozdanými listy dala < 0,01; jinak „nerozhodnuto“. Pro B je „dvojlist“ nedosažitelný.

**Kontrola** na slovech složek rozdaných mezi stránky složky, 20 losů, A a B zvlášť: nic zasazeného; paměť sousedních listů bez dvojlistu (náhodná procházka po listech, krok 1 sd skutečných listů složky, `t` ↔ `k`); nastavení na dvojlist ±2 sd. Zkouška bez rukopisu: A nic 0 z 20, procházka 0 z 20, dvojlist 16 z 20 pod kruhovou nulou (pod rozdanými listy 20 z 20); B nic 0 a procházka 0 z 20 (při p < 0,05: 1 a 0), dvojlist pod kruhovou nulou při p < 0,05 15 z 20, při p < 0,01 nutně 0. Procházka nehlásí ani pod nulou s rozdanými listy (0 z 20 v A i B): prostá paměť sousedů falešné zrcadlo nedělá ani tam.

**Předpověď.** B pod kruhovou nulou p < 0,01 nedosáhne. A: kruhové p mezi 0,01 a 0,1, tedy „nerozhodnuto“ s příklonem k sousedství, protože v M stálo zrcadlo `k_share` na sousedícím dvojlistu.

### Výsledek B (2. 12. 2026 02:04 CET; registrace `509ecf01…`, 01:03:21 UTC; [bifolio_k_share_run.txt](bifolio_k_share_run.txt))

**Verdikt: nerozhodnuto v A; v B nerozhodnutelné touhle nulou.** Kontrola prošla (čísla v registraci výš, běh je zopakoval).

| skupina | r | p, listy rozdané | p, posun v kruhu | nejmenší dosažitelné |
|---|---|---|---|---|
| A, ruka 1, `k_share` (17 dvojlistů, 5 složek) | +0,418 | 0,0061 | 0,0301 | 0,0023 |
| A, se všemi řádky | +0,515 | 0,0021 | 0,0139 | 0,0023 |
| B, M + T, `k_share` (11 dvojlistů) | +0,596 | 0,0045 | 0,0333 | 0,0333 |
| B, se všemi řádky | +0,506 | 0,0037 | 0,0333 | 0,0333 |
| složka M | +0,343 | 0,1256 | 0,2000 | 0,2000 |
| složka T | +0,807 | 0,0103 | 0,1667 | 0,1667 |

V A kruhová nula p < 0,01 dát mohla a nedala (0,0301; 13 z 432 kombinací posunů je aspoň tak dobrých), ale není ani nad 0,1: „nerozhodnuto“. V B je skutečné párování nejlepší ze všech 30 kombinací (v M nejlepší z 5, v T ze 6), víc ta nula říct neumí. Totéž vedle pro `ch_share` v B (r +0,764, kruhové p 0,0333 = nejmenší) a `i_mean` (0,0667, druhé nejlepší ze 30); v A `i_mean` 0,0301, `n_words` 0,0278, `ch_share` 0,5046, `e_mean` 0,1250.

„Sousedství, ne dvojlist“ to není: podobnost sousedních listů v `k_share` je malá (uvnitř složek r +0,130, +0,128, +0,432, −0,686, −0,099 v A; +0,048 v M, +0,199 v T) a zasazená paměť sousedů zrcadlo nedělá pod žádnou z obou nul (0 z 20).

`k_share` po listech v pořadí knihy: složka A 0,731 0,550 0,652 0,360 | 0,314 0,581 0,554 0,592; složka C 0,698 0,788 0,426 0,283 | 0,409 0,650 0,706 0,642; složka T 0,633 0,660 0,554 0,684 0,735 0,792 | 0,723 0,689 0,699 0,514 0,670 0,692. Ve složkách A a C je `k` nízko uprostřed složky (0,28 až 0,43 proti 0,55 až 0,79 na krajích), v T naopak vysoko uprostřed a propad na f105 a f114 (0,554 a 0,514, dvojlist 3). Zase průběh přes složku souměrný kolem středu, tentokrát i v jazyce A.

**Předpověď proti výsledku.** Sedí: B p < 0,01 nedosáhlo, A mezi 0,01 a 0,1. Nesedí příklon k sousedství: sousední listy si podobné nejsou.

**Společná mez A i B.** Souměrný průběh veličiny přes složku a nastavení na arch dávají tutéž statistiku; s dnešní vazbou je rozliší jen složka, kde pořadí listů a složení archů nejdou spolu (přeházená nebo špatně svázaná), a tu jsem nehledala.
