# 2026-11-24 bench_choice

```toml
jmeno = "bench_choice"
datum = 2026-11-24
co = "Nese lavice volbu, nebo je to pravopis? Kolik bitů volby „lavice / rozepsaný běh `e`“ zbývá po okolí (A), kde text píše obojí (B), otvírák (znak místa 16 + vysoký znak) proti ligatuře (`e` + znak + `e`) s kontrolou, která projde (C ii), a jestli vysoký znak v lavici leží na řadě nejblíž místu 16 nebo znaku před ním (C iii)"
otazka = "Je volba lavice daná okolím (znak před, znak po, poloha ve slově, konec předchozího slova, poloha v řádku, stránka, jazyk A/B), nebo zbývá volba, kudy vstupuje informace? Kde zbytek sedí? Kolik `e` lavice pohlcuje na které straně (otvírák proti ligatuře)?"
mira = "A: bity na výskyt, které zbydou po podmínkách, jako log ztráta na odložených datech (5 náhodných dílů): jedna podmínka Dirichletovým vyhlazením (alfa 2), všechny podmínky stromem nad kategoriemi (sklearn HistGradientBoosting), navíc rámec slova (slovo s vyříznutým během) vyhlazený k předpovědi stromu. B: v rámcích psaných oběma způsoby podíl lavic podle třídy okolí. C ii: pro každý tvar e^m X e^n (m, n 0 až 2) průměrná logaritmická věrohodnost dvojice (soused vlevo, soused vpravo) lavic podle rozepsaných tvarů téhož vysokého znaku (společně, vyhlazeno k součinu stran, backoff 20); vyhrává tvar s nejvyšší; okraj ligatury = nejlepší tvar s n ≥ 1 minus nejlepší s n = 0. C iii: podíl lavic podle vzdálenosti vysokého znaku od místa 16 a shoda vysokého znaku se znakem nejbližším na řadě ke znaku před ním."
nula = "A: volby rozdané mezi výskyty téhož místního okolí (G: znak před, znak po, poloha, vysoký znak; CH: totéž s délkou běhu; SH: první tři), 10 losů. B: lavice rozdané uvnitř každého rámce, 1 000 losů. C iii: lavice rozdané uvnitř znaku před, 1 000 losů. C ii: nula je soubor zasazených tvarů (míra musí vybrat zasazený)."
kontrola = "A (box.control): na skutečných místech a okolích rukopisu vymyšlené volby, pravidlo (většina rukopisu v buňce znak před, znak po, poloha, konec předchozího slova, vysoký znak: pravopis, pravda 0 bitů), mince (1 bit) a půl na půl (pravda 0,811); 3 losy každá; prošla (pravidlo 0,14 až 0,16 bitu = dno odhadce, mince 1,01 až 1,05, půl na půl 0,85 až 0,90). C ii (box.control): kniha bez slov s lavicí, v ní tolik míst tvaru e^m X e^n, kolik má kniha lavic (nejvýš 40 % míst tvaru), přepsaných na lavici, 10 textů na tvar; prošla u všech zasaditelných tvarů (X, Xe, Xee, eX: vybrán 10 z 10, obě strany správně 10 z 10); post hoc i malé `eXe` (47 lavic) 10 z 10, `eeX` (55) ne vždy. Bez chyb písaře."
skript = "workbench/b0/2026-11-24_lavice/bench_choice.py (entropy, both, opener, nearest)"
commit = "viz git log"
verdikt = "zčásti: lavice s vysokým znakem je z větší části pravopis okolí a švu, zbývá asi 0,2 bitu volby na výskyt (jazyk A víc, B míň); `ch` proti `ee` je pravopis; chochol `sh` proti `ch` je skoro volná volba. Otvírák ne, ligatura `e`+znak+`e` platí pro knihu a jazyk B; v jazyce A stojí lavice tam, kde holý vysoký znak (žádné `e` nepohltí). Vysoký znak nejblíž místu 16: slabé; nejblíž znaku před: ne."
vysledek = "A (bity po všech podmínkách, dno pravidla v závorce): G 0,39 (0,16) z H0 0,71, jazyk A 0,62, B 0,28; CH 0,28 (0,14) z 0,83; SH 0,78 (0,16) z 0,88; který vysoký znak je v lavici: H0 1,54, podmínky berou nejvýš 0,12 (první řádek), jako u holého znaku (1,43). C ii: kniha `eXe` −6,60 proti otvíráku `eX` −7,04 bitu na lavici (okraj +0,44), k/t +0,60, p/f −0,04, jazyk A vyhrává `X` (−0,31), B `eXe` (+0,23). B: v 216 rámcích psaných oběma způsoby (7 253 míst) lavice po `-n/-r/-s` z +14,1, první slovo řádku z −11,8, i uvnitř slova po `-n/-r/-s` z +4,0. C iii: podíl lavic t 0,259, f 0,254, p 0,201, k 0,152; shoda s nejbližším ke znaku před 0,424 proti 0,474 rozdaným (z −3,0)."
fakta = ["I383", "I384", "I385"]
soubory = ["entropy_run.txt", "entropy_first_run.txt", "opener_run.txt", "both_run.txt", "nearest_run.txt", "place16_quarters.jpg", "e_in_wheel_words.jpg", "bench_in_wheel_words.jpg"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree lavice_1124), 24. 11. 2026"
```

**Otázka.** RemoteFox 24. 11. 2026: „znaky v lavici, co znamenaj a proc. e/c na kole je mozna neco uplne jinyho“; 14. 11.: „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho“; 1. 11.: „Taky je na kole divné c/e. Myslím si, že by to mohlo nějak mít relevanci k lavici. Vypadá to fakt jako začátek lavice.“; 12. 10.: „Ty úchylné znaky (`cth`, `cph`, `ckh`, `cfh`) nejsou na šifrovacím kolečku, takže to bude nějaká sloučenina, něco jako ‚ae‘ psané jedním znakem.“ Otázku „nese lavice volbu, nebo je to pravopis?“ položila agentka kola (S14, S15 v jejím přehledu směrů). Lavice jako pokyn (přepni prstenec, čtvrtinu, disk) se tu znovu nezkouší (I217, I241, I251, I252, I287, I322, I333, I343, I355).

**Zdroj textu.** `box.sources.pages()`: jeho čtení f49v, f58r, f66r, f85r1, jinde ZL; text odstavců; kanon (lavice s vysokým znakem jedna jednotka, jak je psaná; `ch` a `sh` znaky kola). 34 841 slov, 2 012 lavic (`ckh` 863, `cth` 885, `cph` 198, `cfh` 66 podle místa), 75 holých `c` před vysokým znakem vynecháno. Profily `BENCH_BEFORE_9NOV` a `BENCH_BEFORE_7NOV` čtou lavici jako `e`+znak+`e`, takže v nich otázka zmizí (volba je přepsaná do písmen); měřeno jen v dnešním kanonu.

**Místa volby.** G = vysoký znak, kterým začíná běh `e`: lavice (1), nebo holé `k t p f` s `e`, `ch` nebo `sh` hned za sebou (0); 10 340 míst. CH = běh `e` a `ch` za aspoň dvě `e`: obsahuje `ch` (1), nebo je rozepsaný (0); 13 711. SH = `ch` nebo `sh`: chochol (1); 14 393.

## A: kolik volby zbývá

Kontrola prošla až na druhý pokus. První běh měl statistiku podíl `H(všechno + rámec) / H0` a neprošel (`entropy_first_run.txt`): u `sh` má pravidlo H0 jen 0,33, takže dno odhadce 0,16 bitu je 0,80 z něj, a rámec slova bity přidává. Druhý běh, změna po pohledu zapsaná v registraci: absolutní bity po stromu, rámec jen jako sloupec vedle.

| volba | n | H0 | po znaku před | po všech podmínkách | dno pravidla | mince | jazyk A / B |
|---|---|---|---|---|---|---|---|
| lavice s vysokým znakem (G) | 10 340 | 0,711 | 0,509 | **0,391** | 0,161 | 1,053 | 0,623 / 0,282 |
| `ch` proti `ee` (CH) | 13 711 | 0,830 | 0,434 | **0,283** | 0,145 | 1,006 | – |
| `sh` proti `ch` (SH) | 14 393 | 0,876 | 0,848 | **0,785** | 0,161 | 1,006 | – |
| který vysoký znak v lavici | 2 012 | 1,539 | 1,472 | nejlíp 1,418 (první řádek) | – | – | – |
| který holý vysoký znak s `e` za sebou | 8 328 | 1,428 | 1,385 | 1,290 (první řádek) | – | – | – |

- **Lavice s vysokým znakem** je z větší části dána okolím: znak před bere 0,20 bitu ze 0,71, zbytek podmínek dalších 0,12. Zbývá 0,39 bitu na výskyt, 0,23 nad dnem čistého pravidla, tedy asi čtvrtina volného bitu. V jazyce A zbývá víc (0,62 z 0,90), v B málo (0,28 z 0,58). Vzdálené podmínky (konec předchozího slova, poloha v řádku, stránka) berou víc než místní okolí s rozdanými volbami (0,396 proti 0,494, z −28,7): šev I330 nese skutečnou část.
- **`ch` proti `ee`** je pravopis: znak před a poloha ve slově berou skoro vše (0,28, 0,14 nad dnem).
- **Chochol `sh` proti `ch`** okolí skoro neurčí: 0,78 bitu z 0,88 zbývá. Tady je volba.
- **Který vysoký znak** okolí neurčí ani v lavici, ani mimo ni (strom na 2 012 lavicích přeučí, 1,69 nad H0). Vysoký znak je obsah, lavice ho nemění.
- **Slovo samo** (rámec) nad sousedy nepřidá nic (G 0,39 → 0,42, horší): totéž slovo se píše s lavicí i bez ní podle okolí, ne podle sebe (souhlasí s I330).

## B: kde zbytek volby sedí

1 704 rámců G, 216 psaných oběma způsoby, drží 7 253 míst (1 687 lavic). Nejčastější (`both_run.txt`, lavice `*`): `qo[k]y` `qokeey` 303, `qokey` 108, `qokchy` 67, `qockhy*` 18; `[t]y` `cthy*` 104, `cthey*` 48, `tchy` 27, `teey` 17; `ch[k]y` `chckhy*` 136, `chkeey` 13; `[t]ol` `cthol*` 56, `tchol` 16, `teol` 16. Na jedné stránce: f1r.14 `| cthy*`, f1r.17 `ycho tchey`, f1r.17 `dydyd cthy*`; f17v.5 `dolcheey tchol`, f17v.13 `chol cthol*`; f54v.7 `aiin qotchy`, f54v.10 `dal qocthy*`.

Uvnitř rámců (lavice rozdané uvnitř rámce, 1 000 losů):

| třída | n | lavic | rozdané | z |
|---|---|---|---|---|
| předchozí slovo končí `-n/-r/-s` | 1 760 | 0,427 | 0,335 | +14,1 |
| totéž, lavice uvnitř slova | 1 377 | 0,318 | 0,294 | +4,0 |
| předchozí slovo končí `-y/-o` | 3 653 | 0,162 | 0,186 | −6,7 |
| totéž, lavice uvnitř slova | 2 760 | 0,117 | 0,132 | −4,9 |
| první slovo řádku | 776 | 0,073 | 0,195 | −11,8 |
| první řádek odstavce, ne první slovo | 1 453 | 0,173 | 0,191 | −2,7 |
| jazyk A / ruka 1 | 2 334 | 0,364 | 0,314 | +10,4 |
| ruka 3 | 2 366 | 0,142 | 0,177 | −7,4 |

Společné mají šev: zbytek volby jde s koncem předchozího slova a se začátkem řádku, a to **i u lavice uprostřed slova** (I330 platilo jen pro začátek slova). První řádek odstavce sám skoro nic (−2,7 po vynechání prvního slova). Stránky ruky 1 se rozcházejí: f51v, f54v, f54r, f24r o +0,4 nad rámcem, f49r, f42v o −0,3.

## C (i): místo 16 řady očima

Výřezy `place16_quarters.jpg` (prstenec 2 na 34°, 125°, 210°, 293°), vedle `e_in_wheel_words.jpg` (`okeeod`, `okees`, `oteeody`, `ofchey`) a `bench_in_wheel_words.jpg` (`chety`, `tchor`, `sh`, `sheky`). Co je vidět, nerozhoduje se tím čtení:

- 2. čtvrtina (125°): zřetelný háček `c` otevřený doprava, jehož horní tah pokračuje dlouhou, mírně stoupající příčkou asi na dvojnásobek šířky háčku; druhý háček chybí.
- 1. čtvrtina (34°): bez uzavřeného háčku; šikmý tah dolů doleva a od jeho horního konce vodorovná příčka doprava, zakončená kapkou. Tvar `<` bez spodní půlky, tedy šipka doleva.
- 3. čtvrtina (210°): vybledlé; malý háček vlevo a slabá příčka doprava, stejný typ jako ve 2.
- 4. čtvrtina (293°): slabý háček a kratší příčka šikmo vzhůru doprava.
- `e` uvnitř slov prstenců (`okees`, `okeeod`, `oteeody`) jsou malé samostatné háčky bez příčky. Levá půlka lavice v `chety`, `tchor`, `sheky` je háček, jehož horní tah přechází v příčku k druhému háčku: tvarem nejblíž znaku místa 16 ve 2. až 4. čtvrtině, s tím, že na místě 16 druhý háček chybí a příčka je delší.

## C (ii): otvírák proti ligatuře (I250 znovu)

**Proč I250 neprošla:** ptala se, jestli písmena za lavicí pokračují položku kola od vysokého znaku. Vysoké znaky na kole pokračují do nejčastějších písmen, takže zasazený otvírák se od rozdaného kola nedal poznat (0 z 20). **Nová míra** se na kolo nedívá. Ptá se, kolik `e` lavice pohltí na které straně: otvírák (znak místa 16 + vysoký znak, nic za ním) má vpravo tytéž sousedy jako holý vysoký znak (n = 0), ligatura `e`+znak+`e` jako `ke` (n = 1).

| | X | Xe | Xee | eX | **eXe** | eXee | eeX | vyhrává | okraj ligatury |
|---|---|---|---|---|---|---|---|---|---|
| kniha (2 012) | −7,35 | −7,66 | −7,87 | −7,04 | **−6,60** | −7,32 | −9,00 | `eXe` | +0,44 |
| k/t (1 748) | −7,14 | −7,51 | −7,64 | −6,81 | **−6,20** | −6,80 | −8,75 | `eXe` | +0,60 |
| p/f (264) | −8,72 | −8,65 | −9,37 | **−8,61** | −9,25 | −10,79 | −10,67 | `eX` | −0,04 |
| jazyk A (1 020) | **−5,94** | −6,26 | −6,31 | −7,09 | −8,15 | −8,27 | −10,24 | `X` | −0,31 |
| jazyk B (960) | −8,80 | −9,07 | −9,29 | −5,91 | **−5,69** | −6,69 | −6,58 | `eXe` | +0,23 |

Sousedé ukázkou (kniha): `ckh` vlevo `ch` 0,28, `^` 0,21, `o` 0,21, `e` 0,16, `sh` 0,11; vpravo `y` 0,50, `e` 0,31, `o` 0,11. Holé `k` vlevo `o` 0,61; `ek` vlevo `ch` 0,39, `sh` 0,22, `e` 0,22, vpravo `y` 0,39, `e` 0,22; `kee` vpravo `y` 0,38, `d` 0,35. Lavice má sousedy jako `k` s `e` po obou stranách: `chckhy` stojí, kde by stálo `chekey`.

Prošla kontrola, ne tvar: první běh (šest tvarů, strany nezávisle) vybral `eX`, kontrola neprošla u `eeX`; druhý (strany zvlášť, post hoc) ukázal vlevo m = 1, vpravo n = 2; třetí (společně, devět tvarů) je registrovaný a prošel. Obě změny po pohledu jsou zapsané v registraci `opener_run.txt`.

## C (iii): který vysoký znak je v lavici

Předpověď zapsaná před čísly ve výpisu: H16 chce podíl lavic t > f/p > k (vzdálenost od místa 16: t 5, f/p 7, k 8); Hprev chce shodu vysokého znaku se znakem nejbližším na řadě ke znaku před ním častěji u lavic než u rozepsaných.

- H16: podíl lavic t 0,259, f 0,254, p 0,201, k 0,152 (kniha), jazyk A t 0,42, p 0,39, f 0,45, k 0,21; B t 0,16, p 0,12, f 0,16, k 0,13. Pořadí drží v knize, v A předběhne `f` znak `t`, v B klesne `p` pod `k`; drží jen t > k. Slabé, bez nuly pořadí.
- Hprev: lavic se shodou 261 z 616 (0,424), rozdané uvnitř znaku před 291,8 ± 10,3, z −3,0: lavice se s nejbližším znakem shodují méně. Ne. Nese to `o` před (179 z 363 proti 2 899 z 4 853); po `e` je to obráceně (70 z 222 proti 50 z 214).

**Výsledek.** Lavice s vysokým znakem je z větší části pravopis: tvar okolí a šev z předchozího slova. Zbývá asi 0,2 bitu volby na výskyt, v jazyce A víc, a ten zbytek jde se švem i uprostřed slova. `ch` proti `ee` je pravopis, chochol `sh` proti `ch` je skoro volná volba (0,78 bitu). Lavice v knize a v jazyce B pohlcuje `e` z obou stran (ligatura `e`+znak+`e` platí, otvírák ne); v jazyce A stojí jako holý vysoký znak. Zčásti.

**Meze:** odhad bitů má dno asi 0,15 (řídké buňky); bity nad dnem jsou odhad volby jen tehdy, když skutečný pravopis vypadá jako pravidlo z buněk znak před, znak po, poloha, šev; neviděné podmínky (stav kola) zbytek vysvětlit mohou. Pro jazyk A a B zvlášť dno měřené není. Míra C ii srovnává jen sousedy, ne slova; `eXe` má jen 119 rozepsaných míst a do kontrol prošel jen post hoc (47 lavic, 10 z 10); p/f je na hraně. C iii bez kontroly. B je výpis s nulou, bez zasazeného textu. Výřezy místa 16 jsou z rozvinutých pásů, ne ze skenu v plném rozlišení.

**Soubory:** `entropy_run.txt` (A, registrovaný běh se skriptem sha256 `f21a36e4…`: skript v té podobě je v commitu „the entropy probe as it ran“; konečná podoba `e4f71e31…` se liší jen třídami v B), `entropy_first_run.txt` (A, první běh, kontrola neprošla), `opener_run.txt` (C ii), `both_run.txt` (B), `nearest_run.txt` (C iii), `place16_quarters.jpg`, `e_in_wheel_words.jpg`, `bench_in_wheel_words.jpg` (C i). Spuštění z `data/`: `PYTHONPATH=../scripts OMP_NUM_THREADS=1 ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_lavice/bench_choice.py entropy | both | opener | nearest`.
