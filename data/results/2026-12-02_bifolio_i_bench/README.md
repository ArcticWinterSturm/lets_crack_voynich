# 2026-12-02 bifolio_i_bench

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
