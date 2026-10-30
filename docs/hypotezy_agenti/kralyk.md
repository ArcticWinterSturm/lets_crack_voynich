# Kralykovy dva návrhy šifer a šifra Naibbe (3. 10. 2026)

## Výsledky

Stav 3. 10. 2026 večer, všech šest navržených testů spočítáno. Podrobný rozbor, ze kterého čísla jsou, začíná pod tímhle oddílem; psal se před měřením, takže kde říká „neměřeno“, platí tabulky tady.

**Hypotéza 1: šifra Naibbe, kde písař volí tabulku opisem od sousedních slov.** Změřeno, nesedí (pro Greshkovy tabulky).

| co se měřilo | Naibbe | s opisem (p = 0,5) | rukopis B | sedí? |
|---|---|---|---|---|
| návaznost slov | 0,006 | 0,009 | 0,005 | ano |
| čtyři nejčastější jádra | 47 % | 47 % | 54 % | skoro |
| různých slov na 20 000 | 3 203 | 3 223 | 3 290 | ano |
| z nich psaných jednou | 41 % | 41 % | 65 % | ne |
| šev (konec slova → začátek dalšího) | 0,005 | 0,005 | 0,245 | ne |
| fakta ze síta z 21 | 12 | 12 | 21 | ne |
| znaků zápisu na písmeno vstupu | 3,02 | 3,04 | | drahé |

- Naibbe trefí pořadí, četnosti jader a velikost slovníku naráz a jde číst zpět; to žádný z 68 strojů projektu neuměl.
- Nemá šev a má málo slov psaných jednou. Opis od sousedů nespraví ani jedno; jen posune podobnost sousedů k rukopisu.
- Rukopis přečtený Greshkovými tabulkami (jedno čtení má 80 % slov B) sled písmen nenese: +0,012 bitu, skutečná šifra +0,588, šifra s polovinou slov nahrazenou náhodnými +0,065. Kontrola prošla.
- Tabulka slova v rukopisu jde za posledním znakem slova před ním (+0,016), ne za jeho tabulkou (+0,001): šev, ne opis.
- Meze: platí pro Greshkovy tabulky a jeho řez slova; šifru téhož typu s jinými tabulkami test nevidí. Slabší opis (p = 0,25) a kralykova pravidla S2 a S3 měřená nejsou.

**Hypotéza 2: řídká šifra, platné slovo a za ním 5 až 10 slov vaty.** Praktická podoba v rukopisu není; přeskok podle celého slova zůstává nerozhodnutý.

| test | zasazená šifra | rukopis | co to říká |
|---|---|---|---|
| pevný odstup: hrot u častých slov | −1,5 odchylky | +2,9 | test šifru nevidí |
| pevný odstup: jednotlivé dvojice slov | −1,3 odchylky | +0,5 | test šifru nevidí |
| K5 řetěz od začátku odstavce, přeskok podle rysu slova | 14 ze 14 nalezeno, +9,9 až +22,1 | −1,3 až +1,9, žádný rys | takový řetěz není |
| K4 pět slov za prvním slovem odstavce se mu podobá (vata opisem) | +5,4 až +25,7 | −0,3 až +1,8 | vata opisující platné slovo není |
| K3 část slova opsaná od slova na řádku výš | 15 až 16 buněk z 54 (síla 0,30) | 0 z 54 | svislý opis není; slabý (0,10) test nevidí |
| K6 které hotové míry řídkou šifru odliší | | | řetěz žádná; vatu opisem skoro všechny |

- Přeskok poznatelný od oka (délka slova, první nebo poslední znak, koncovka, začátek, počet `e`, vysoký znak) v rukopisu není: test má sílu a nenašel nic.
- Vata psaná opisem a obměnou platného slova není: tu vidí K4 i hotové míry (návaznost jader 0,14 až 0,20 proti 0,000 až 0,001 v rukopisu).
- Nuly ve vzdálenosti slov, návaznosti a lokalitě o řídké šifře s vatou bez opisu nic neříkají: řetěz sám je pro ně neviditelný. V tom měl kralyk pravdu.
- Zbývá: přeskok podle celého slova (test pevného odstupu na něj nemá sílu), stálý přeskok stejný pro všechna slova, kombinace rysů, řetěz, který nezačíná prvním slovem odstavce.

Skripty a výpisy: `scripts/archive/analysis/naibbe_tests.py`, `data/results/2026-10-03_naibbe_tests/naibbe_tests_run.txt`, `scripts/archive/analysis/fixed_offset.py`, `data/results/2026-10-03_fixed_offset/fixed_offset_run.txt`, `scripts/archive/analysis/kralyk_tests.py`, `data/results/2026-10-03_kralyk_tests/kralyk_tests_run.txt`.

## O čem je zbytek dokumentu

Rozbor dvou návrhů pokusů, které 3. 10. 2026 poslal kralyk ([mdshare](https://www.mdshare.online/s/z6lo7LTivyDL9mWMntUmk); doslovné znění je v `docs/hypotezy_agenti/kralyk_naibbe_c.md` a `docs/hypotezy_agenti/kralyk_pevny_odstup.md`), proti tomu, co má projekt změřené; měřítkem je `SIFRA.md`.

Oba texty jsou návrhy pokusů se stavem „experiment design, not yet implemented“, ne výsledky. Kralykova úvaha za nimi (z IRC): šifra nemůže pracovat slovo po slově, protože by nezakryla předvídatelnost slov nebo slabik za sebou; buď míchá pořadí nad celým blokem, nebo je silně rozvláčná. Z toho jsou dvě hypotézy: hustá rozvláčná šifra typu Naibbe, kde volné volby písař opisuje od sousedů, a řídká šifra, kde platí jedno slovo ze šesti až jedenácti a zbytek je vata.

Co je v tomhle dokumentu odkud: mechanismus Naibbe je přečtený z autorova kódu a tabulek; co autor o šifře tvrdí, je z abstraktu a ze shrnutí diskuse na fóru, článek sám jsem nečetla (stránka vydavatele vrací chybu 403). Kralykovy hypotézy jsou z jeho dvou textů. Čísla rukopisu jsou z `docs/FAKTA.md` a `SIFRA.md`. Kde píšu „úsudek“, plyne to z mechanismu a změřené to není. Nic jsem nepočítala.

## Šifra Naibbe

Michael A. Greshko, *The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext*, Cryptologia, online 26. 11. 2025, [doi:10.1080/01611194.2025.2566408](https://doi.org/10.1080/01611194.2025.2566408), licence CC BY.

**Tabulky a kód jsou veřejné.** Autorův repozitář [github.com/greshko/naibbe-cipher](https://github.com/greshko/naibbe-cipher) obsahuje tabulky (`references/naibbe_tables.csv`, 414 položek), šifrovací skript `naibbe.py`, dešifrovací skript, vstupní texty (Plinius, Božská komedie) a hotový šifrový text (`encrypted/nathist_output_ciphertext.txt`). Licence je upravená MIT s povinností citovat článek. README odkazuje na další data včetně původních tabulek v Excelu na [Zenodu](https://doi.org/10.5281/zenodo.16415087); ten archiv jsem neotvírala. Přepsané tabulky a ukázkový šifrový text jsou i v přílohách preprintu Rozanova a Temerev ([arXiv:2608.17096](https://arxiv.org/abs/2608.17096)), podle seznamu souborů. První kralykův pokus tedy postavit jde.

**Mechanismus** (přečteno z `naibbe.py` a z tabulek):

Jednotkou otevřeného textu je písmeno. Text se nejdřív zbaví mezer a všeho kromě písmen, `W` se píše `UU`, `J` jako `I`, `K` jako `C`, takže abeceda má 23 písmen. Pak se znovu rozdělí na kusy po jednom a po dvou písmenech: u každého kusu se losuje, jestli bude jedno písmeno (pravděpodobnost 17/36, tedy 47,2 %), nebo dvě. V článku se losuje kostkami; přesné znění pravidla jsem nedohledala (na fóru se mu říká pravidlo „snake eyes“), kód má jen ten poměr a zjednodušenou podobu 18/36.

Tabulek je šest: alpha, beta1, beta2, beta3, gamma1, gamma2. Tabulku volí tažená karta, a to pro každé písmeno zvlášť. V balíčku 52 karet patří 20 karet tabulce alpha, po 8 tabulkám beta a po 4 tabulkám gamma (poměr 5 : 2 : 2 : 2 : 1 : 1); pro tarokový balíček 78 karet je to 28, 14, 11, 11, 7, 7. Karty se berou z balíčku bez vracení a balíček se zamíchá, až když dojde.

Každá tabulka dává každému písmenu tři řetězce: celé slovo, přední kus a zadní kus. Kus o jednom písmenu se zapíše jako celé slovo z tažené tabulky. Kus o dvou písmenech se zapíše jako jedno slovo složené z předního kusu prvního písmene a zadního kusu druhého, každý z vlastní tažené tabulky. Jedno písmeno má tedy šest možných slov a dvojice písmen 36 možných slov; kdyby složené slovo vyšlo stejné jako některé celé slovo, losuje se znovu. Nuly šifra nemá. Čtenář tabulky obrátí a o kostkách a kartách nic vědět nemusí.

Celá slova jsou v tabulkách uspořádaná: písmeno dává zadní část slova a tabulka přední. Písmeno `b` je `qokchdy` (alpha), `okchdy` (beta1), `otchdy` (beta2), `qotchdy` (gamma1), `olkchdy` (gamma2) a `sheckhy` (beta3). V řeči projektu tedy u slov za jedno písmeno volí tabulka začátek (`qo`, `o`, `ol` nebo nic) a volný tvar `k`/`t`, a písmeno sedí ve zbytku jádra a v koncovce. Několik písmen má místo toho běžná slova rukopisu (`ol`, `chey`, `chedy`, `shedy`, `daiin`, `aiin`, `ar`, `or`, `dal`). Přední a zadní kusy pro dvojice (`sh`, `qok`, `lk`, `cth` a `aiin`, `edy`, `ey`, `ol`) se skládají volně každý s každým.

**Délka zápisu.** Slovo nese jedno nebo dvě písmena, při poměru 17/36 průměrně asi 1,5 písmene (můj počet z toho poměru). Podle diskuse na fóru, která cituje článek, by 38 tisíc slov rukopisu neslo 57 až 76 tisíc písmen. Při slově o 4,4 znaku (A6) to jsou zhruba tři znaky na písmeno vstupu.

**Co o šifře tvrdí autor.** Abstrakt (v README repozitáře): šifra jde celá provést ručně prostředky 15. století, šifrový text latiny a italštiny zůstává plně čitelný a „spolehlivě reprodukuje mnoho klíčových statistických vlastností rukopisu najednou“; hypotéza šifrového textu podle něj zůstává životaschopná. Netvrdí, že je to řešení. Podle shrnutí diskuse na [Voynich Ninja](https://www.voynich.ninja/thread-5081-page-2.html), kde autor vystupuje jako magnesium (četla jsem strojové shrnutí vlákna, ne článek, takže to beru jako tvrzení z druhé ruky):

- reprodukuje podle autora četnosti znaků a dvojic znaků, entropii a podmíněnou entropii znaků, rozdělení délek slov, stavbu slova podle slotové gramatiky a zhruba Zipfovo rozdělení četností slov; tabulky a poměr karet jsou laděné na 70 nejčastějších slov podoby B;
- nereprodukuje podle autora vazby na dálku (každé losování je bez paměti), jevy vázané na místo v řádku, odstavci a stránce, a slovník: v rukopisu existuje jen asi 29 % různých slov, která šifra napíše, a šifra umí napsat asi pět šestin slov podoby B; platí pro podobu B;
- kritika tamtéž (Torsten Timm): tabulky jsou naplněné slovy rukopisu a poměry laděné na jeho četnosti, takže shoda v těch vlastnostech není nezávislý doklad; složitost je skok proti doloženým šifrám 15. století.

**Co o Naibbe říká projekt.** Sami jsme ji neměřili. Z literatury (Rozanova a Temerev 2026, `docs/reserse/anchors.md`): šifra reprodukuje slabou návaznost slov, ale ne šev (0,006 až 0,009 bitu proti 0,197) ani podíl slov psaných jednou (41 % proti 70 % jejich mírou); to je řádek D13. V generativním testu sedmnácti šifer (`docs/archiv/log_08.md`, řádek H12 „typ Naibbe“) je jen hrubá napodobenina se třemi vlastními tabulkami, ne Greshkovy tabulky: vyšla s délkou slova 3,50 ± 0,50, podílem jednorázových slov 0,22 a vazbou přes hranici slov 0,01.

## Hypotéza 1: Naibbe, kde volbu tabulky písař opisuje od sousedů (Naibbe-C)

Zdroj: `docs/hypotezy_agenti/kralyk_naibbe_c.md`.

### Co navrhuje

Text je hustá rozvláčná homofonní šifra typu Naibbe: každé slovo nese jedno nebo dvě písmena, výplňová slova nejsou, každé písmeno má několik zaměnitelných zápisů. Rozdíl proti Naibbe je jediný: mezi zápisy písař nevolí kartou, ale tak, aby nové slovo připomínalo slova napsaná poblíž, tedy dřív na řádku nebo na řádku výš. Čtenář tabulky obrátí a způsob volby znát nemusí. Podobnost sousedních slov, kterou popisují Timm a Schinner, by tak byla vedlejší produkt volby homofonu, a zprávu by nesla identita písmene.

Okolí slova je v návrhu předchozích `k` slov téhož řádku a slova na řádku výš do vzdálenosti `m` míst (výchozí 3 a 1). Pravidla volby jsou čtyři: S0 karta jako v původní šifře; S1 s pravděpodobností `p` vezmi tabulku, kterou ve stejné roli použil náhodný soused; S2 s pravděpodobností `p` vezmi tabulku, jejíž výstup má nejmenší editační vzdálenost k některému sousedovi; S3 jako S2 a navíc se podle sousedů řídí i dělení na jedno a dvě písmena. Na začátku odstavce a stránky se vrací k S0. Volitelná S4 přidává do slova volné místo, které nenese nic a vždy se opisuje; to už mění tabulky a kralyk to bere jako jiný model.

Pokus má dvě části. Část A: postavit generátor a zjistit, jestli některé pravidlo trefí vlastnosti sousedů a nezhorší to, co Naibbe už trefuje. Část B: test, který ve slově oddělí složky nesoucí signál od volně volených (index opisu každého místa slova vůči sousedům; pak hledání rozdělení hodnot místa do 12 až 30 tříd, mezi kterými se neopisuje a jejichž sled vypadá jako sled písmen), kalibrovaný na výstupu části A a puštěný na rukopis.

Kde si nejsem čtením jistá: návrh neříká, jestli se volba tabulky u dvojic písmen opisuje pro přední a zadní kus zvlášť (u S1 „ve stejné roli“ to tak vypadá), a neříká, co je okolím prvního slova řádku uvnitř odstavce (nejspíš jen řádek výš). Kralyk sám píše, že jevy na začátku a konci řádku pokus reprodukovat nemá a že popis Naibbe má z druhé ruky.

### Co by z ní muselo být v textu vidět

- Volná složka slova (tabulka, tedy u slov za jedno písmeno začátek a `k`/`t`) se u sousedů shoduje víc, než dá náhoda, na řádku i pod sebou.
- Složka nesoucí písmeno se od sousedů neopisuje a její sled má vlastnosti sledu písmen: nerovné četnosti, silnou vazbu sousedních písmen, opakované dvojice.
- Tabulky jsou pro celou knihu stejné, takže se mezi archy nic nepřejmenovává.
- Slov psaných jednou a slovníku je tolik, kolik dá 138 celých slov a skládání 138 předních a 138 zadních kusů.
- Opakované slovo otevřeného textu řadu stejných slov nedá, protože dělení a volba tabulky se mění.

### Vlastnost ze `SIFRA.md` → sedí, nesedí, neměřeno

„Neměřeno“ znamená, že projekt Naibbe ani Naibbe-C neměřil; v závorce je, kam ukazuje literatura nebo mechanismus.

| vlastnost | stav | proč, odkaz |
|---|---|---|
| jednotka je slovo, ne slabika a ne znak; slovo nese 8,9 bitu (C1) | neměřeno | slovo Naibbe nese jedno až dvě písmena a volbu tabulky; kolik bitů to dá, spočítané není |
| znak nese 1,9 bitu, pevná místa znaků (A1, A2) | neměřeno (autor: sedí) | tabulky jsou složené z řetězců rukopisu, takže je to vložené, ne vysvětlené |
| délka slova 4,4 znaku, rozptyl 1,54 (A6) | neměřeno (autor: sedí) | laděno na rukopis |
| slovo je jedno políčko tabulky, části jsou svázané 0,56 až 0,74 bitu, polovina kombinací chybí (A14) | neměřeno (úsudek: nesedí) | u dvojic písmen se přední a zadní kus losují nezávisle; stroj M7 B s kusy točenými zvlášť dal vazbu 0,026 proti 0,32 až 0,35 (`mechanismus.md`, oddíl h); podle fóra existuje v rukopisu jen 29 % slov, která Naibbe napíše |
| nerovné četnosti jader (G11) | neměřeno | bod 2 |
| velikost slovníku, slova psaná jednou, otevřený slovník (C2, C3) | neměřeno (literatura: nesedí) | bod 3 |
| volné tvary `k`/`t` nenesou nic, volbu nic nepředpoví, ruka má setrvačnost (B1 až B3) | sedí | `k`/`t` je v tabulkách rozdíl mezi tabulkami (beta1 `ok-`, beta2 `ot-`; alpha `qok-`, gamma1 `qot-`), tedy homofon; setrvačnost 62,5 % proti 57,5 % je to, co opisování volby předpovídá, jen slabé |
| proud jader 0,000 až 0,003, proud koncovek 0,03 bitu (F2, G9) | neměřeno (úsudek: nesedí) | bod 1 |
| šev, dosah na vysoký znak, přetržení na konci řádku (D1, D18, E1) | neměřeno (literatura a úsudek: nesedí) | bod 5 |
| paměť je jeden článek, nic nedrží přes několik slov (F16, F17) | neměřeno (úsudek: nesedí u pravidel s `k` = 3) | opisování od tří předchozích slov dává vazbu i na vzdálenost 2 a 3; rukopis má na vzdálenosti 2 už 0,001 až 0,004 |
| sousedé se stejným předním kusem jen jako náhoda (8,7 až 11,2 % proti 8,9 až 10,1 %) | neměřeno (úsudek: nesedí) | pravidla S1 až S3 dělají právě tohle: soused dostane stejnou tabulku, tedy stejný začátek |
| řádek pod řádkem: slovo nad slovem nic neříká (E15), opis z řádku výš nepotvrzen | neměřeno (úsudek: nesedí) | polovina okolí v návrhu je řádek výš |
| první slovo řádku má písmeno navíc, poslední tvar „před pauzou“ (E3, E4, E14) | nesedí | kralyk sám: pokus to reprodukovat nemá |
| klíč není, žádná perioda (F20, H17) | sedí | šifra klíč nemá, čtení na tabulce nezávisí |
| pořadí vstupu ve výstupu není (F1) | neměřeno (literatura: sedí pro S0) | bod 1 |
| žádné opakované řady slov (F18) | neměřeno (úsudek: sedí) | šest až 36 zápisů téhož kusu a náhodné dělení řady rozbijí |
| vzácné slovo se nevrací (P43, P39, P14) | neměřeno | bod 4 |
| častá slova se shlukují, obliba archu (H3, H5, H17) | neměřeno | bod 6 |
| A a B jeden slovník, jiná obliba (H1) | neměřeno | tabulky jsou jen pro podobu B |
| popisky (D9, P19) | neměřeno | bod 8 |
| psáno z hlavy, plynule, pěti lidmi, skoro bez oprav (P35) | podmínka zadání nesplněna | bod 7 |

### Osm bodů

**1. Návaznost slov a návaznost jader (F1, F2).** Návaznost celých slov má Naibbe podle Rozanova a Temerev slabou jako rukopis, a naše simulovaná šifra „písmeno na slovo“ dala 0,011 (F3). To sedí, ale nic to neříká: nulu dá každý zápis, který jednu jednotku píše mnoha slovy. Horší je to na částech slova. U slov za jedno písmeno sedí písmeno ve zbytku jádra a v koncovce, stejně ve všech šesti tabulkách. Dvě taková slova za sebou (necelá čtvrtina dvojic, úsudek z poměru 47 %) jsou tedy dvě sousední písmena textu a jejich jádra a koncovky by o sobě měly vědět tolik co sousední písmena: proud písmen 503 textů má nejméně 0,22 bitu (G9), rukopis má v jádrech 0,000 až 0,003 a v koncovkách 0,03. Opisování volby tabulky na tom nic nemění, protože se netýká složky s písmenem. Stav: neměřeno; z mechanismu čekám stopu, kterou rukopis nemá. Nejbližší změřená věc mluví stejným směrem: útok s přechody písmen evropských jazyků dal na simulaci +0,28 a na rukopisu nejvýš +0,07 (oddíl L), a to je právě případ bez nul.

**2. Nerovné četnosti jader.** V rukopisu dělají čtyři jádra (`k`, prázdné, `ch`, `kch`) 45 až 53 % slov. V tabulkách Naibbe má většina celých slov tvar `qok…`, `ok…`, `ot…` a časté samohlásky dostaly `ol`, `chedy`, `aiin`, takže velký podíl jader `k`, `ch` a prázdného je do tabulek vložený. Kolik přesně, v našem řezu slova nikdo nespočítal. Stav: neměřeno; kdyby vyšlo, není to doklad, protože tabulky jsou laděné na četnosti slov podoby B. Opisování (S2, S3) může četnosti tabulek posunout; kralyk to hlídá.

**3. Velikost slovníku a 65 % slov psaných jednou.** Podle Rozanova a Temerev má Naibbe slov psaných jednou 41 % proti 70 % rukopisu jejich mírou; naše míra dává rukopisu 65 až 68 % (C2). Slovník Naibbe je konečný (138 celých slov a nejvýš 138 × 138 složených), rukopis má Heapsův exponent 0,65 až 0,69 (C3). Opisování od sousedů volbu zužuje, takže různých slov ubere, ne přidá (úsudek). Stav: neměřeno; podle literatury nesedí a změna jde špatným směrem.

**4. Vzácné slovo se v okolí nevrací, stránka nemá téma (P43, P39, P14).** Tady má hustá šifra po písmenech výhodu: slovo není slovo textu, takže téma stránky se do slov nepropíše, a vzácné slovo je vzácná kombinace tabulek. Původní Naibbe (S0) by tedy lokalitu mít neměla. Opisování to ale kazí: když se v okolí znovu objeví stejná dvojice písmen a písař vezme tabulky po sousedovi, napíše totéž vzácné slovo podruhé. Na přesně tomhle padá návod pro písaře (vlastní opakované slovo na 90 slov 0,31 až 0,37 proti 0,01 až 0,07 v rukopisu). Stav: neměřeno; S0 by měla sedět, S1 až S3 jsou ohrožené tím víc, čím větší je `p`.

**5. Šev, dosah na vysoký znak, konec řádku (D1, D18, E1).** Původní Naibbe šev nemá (0,006 až 0,009 bitu, D13). Pravidla S1 až S3 ho nevyrobí, protože dělají jinou věc: soused dostane podobné slovo, tedy stejný začátek. Šev rukopisu je vztah mezi posledním znakem slova a prvním znakem dalšího (po `-y` začíná další slovo na `qo-` v 31 %, jinde v 5 až 9 %), rozhoduje znak, ne slovo (D5), a začátek o začátku souseda neví nic (F17). To je pravidlo volby podle konce předchozího slova, ne podle podobnosti. Stav: neměřeno, z mechanismu neplyne. Dvě věci k tomu, obě úsudek. Za prvé, kdyby se pravidlo volby vyměnilo za „tabulku vyber podle posledního znaku slova před tím“, šev by vyšel a s ním zadarmo i D18, protože tabulka v Naibbe určuje začátek i to, jestli slovo má vysoký znak (beta3 píše slova na `sh-` bez `k`). To je ale jiná hypotéza než kralykova a projekt jí blízkou věc zkoušel: „písmeno na slovo, čtyři zápisy podle hranice, polovina nul“ prošlo 18 z 19 na starém sítu a padlo na shlucích a počasí koncovek (oddíl L, hrubá síla). Za druhé, přetržení švu na konci řádku: okolí „předchozí slova téhož řádku“ se na konci řádku přetrhne samo, jenže návrh k němu přidává řádek výš, a tam rukopis nemá nic (E15) a první znaky řádků se pod sebou dokonce vyhýbají shodě (E12, E20).

**6. Obliba archu je obliba, ne klíč (H17).** Směr sedí: tabulky jsou jedny pro celou knihu, takže se nic nepřejmenovává, a opisování může dělat místní módu. Dvě potíže, obě úsudek. Měřítko: okolí má tři slova a jeden řádek, obliba rukopisu drží přes arch; S1 má navíc dlouhodobé podíly tabulek rovné podílům karet, takže drift nevyrobí. A co se shlukuje: v rukopisu rodiny tvarů se stejnou koncovkou (H4), kdežto opisování tabulky dává u slov za jedno písmeno shluky stejného začátku; koncovku tam drží písmeno. U slov za dvě písmena je zadní kus homofon a móda koncovek z něj vzniknout může. Původní Naibbe bez opisování je šifra s pevným klíčem a ta má shluky častých slov 0,9 až 1,0 proti 1,46 až 1,72 (H3). Stav: neměřeno.

**7. Délka zápisu a psaní z hlavy.** Zápis vychází kolem tří znaků na písmeno vstupu, podmínka projektu je nejvýš asi dva; celý rukopis by nesl 57 až 76 tisíc písmen. Pomůcka má 414 položek v šesti tabulkách. Celá slova jsou pravidelná (tabulka dá začátek, písmeno zbytek) a ta se naučit dají; 276 předních a zadních kusů pro dvojice pravidelných není. Kralykova úprava z pomůcky odstraňuje kostky a karty, tabulky zůstávají. Pět písařů, kteří píšou plynule a skoro bez oprav (P35), by je museli umět zpaměti. Stav: podmínka zadání nesplněna v délce; u psaní z hlavy je to úsudek, ne měření. Autor sám podle fóra uznává, že šifra je proti doloženým šifrám 15. století skok ve složitosti.

**8. Popisky.** Popisek o jednom slově by bylo jedno nebo dvě písmena. To by vysvětlilo, proč tatáž slova stojí u různých věcí (55 z 85, P19) a proč popisky nejdou přečíst jako názvy (I20); písmeno jako odkaz u kresby je představitelné, ale to je úsudek, ne měření. Tvar popisku z mechanismu neplyne: 92 % popisků s jádrem na `k` začíná `ok-`, `qok-` má 2 % (D9), kdežto karta by dala nejčastěji tabulku alpha, tedy `qok-`. Muselo by přibýt pravidlo „bez souseda piš tabulkou beta“. A popisky zodiaku, kdyby byly písmena, by měly být řada; nejsou (I18). Stav: neměřeno; dvě věci sedí samy, tvar ne.

### Co z navrženého pokusu už projekt změřil jinou cestou

- **Podobnost slov podle místa na řádku a v řádcích výš** (část A, tabulky podle Timma). Opis z řádku výš: efekt byl poloha v řádku, bez krajních pozic +0,004 (jazyky +0,023; `EXPERIMENTY.md`, „Opisoval písař z řádku nad sebou?“). Slovo nad slovem a šikmo: −0,010 až 0,008 (E15). Opakování ob slovo 2,6krát, generátor Timma a Schinnera 49krát (F6); zarovnaná opakování 1,97 / 1,11 / 1,03 / 1,06 proti 4 až 6 (F8); opakování dvojic do 200 slov 1,9 až 3,2krát jako jednotlivé texty (F7). Stejný přední kus u sousedů jako náhoda, stejná koncovka 1,2krát, ale stejně i ob slovo (P30); vrací se jen jádro do tří čtyř slov. Předpoklad návrhu, že rukopis má silnou podobnost sousedů, tedy naše měření potvrzuje jen z malé části.
- **Vazba znaků přes hranici slov a kolik jí zmizí zamícháním** (D1, D10, E1).
- **Návaznost slov nad zamíchaný řádek** (F1) a **opakované řady tří až šesti slov** (F18).
- **Index opisu po místech slova** (část B, krok 1). Devět dvojic částí slova na vzdálenost 1 až 4: jediná vazba vede z koncovky do začátku dalšího slova, všechno ostatní v šumu (F17); totéž místo slova u sousedů nejvýš 0,040 bitu (A15). Vodorovně tedy žádné místo slova „opisované“ není; výsledek kroku 1 je z větší části znám a je záporný.
- **Hledání tříd, jejichž sled vypadá jako písmena** (část B, krok 2), několikrát a jinou cestou. Hledání 20 tříd proti nule se zachovaným švem: kontrola neprošla, zasazená písmena test nenajde, o šifře „písmeno na slovo“ neříká nic (`scripts/archive/analysis/class_seam.py`). Čtení 1 256 výběrů a symbolů včetně políčka jádro × koncovka: žádné nevyčnívá, zbylé pořadí je 0,02 až 0,04 bitu a je to barva místa (`scripts/archive/analysis/null_readings.py`). Útok „část slova = písmeno“: rukopis vychází jako generátor bez obsahu (oddíl L). Poslední znak slova jako klíč pro čtení dalšího slova: ne (`scripts/archive/analysis/seam_key.py`).
- **Kontrola opisovacím generátorem** (krok 5.7 návrhu): vlastní generátor podle Timma a Schinnera máme (`scripts/self_citation.py`).

### Co změřené není a muselo by se spočítat

- Původní Naibbe a Naibbe-C našimi mírami: hotový šifrový text ani generátor jsme nikdy nepustili sítem.
- Podobnost slov editační vzdáleností 1 a 2 podle místa, proti nule, která drží šev a stránku.
- Index opisu míst slova ve svislém směru (slovo nad, vlevo nad, vpravo nad).
- Rozdělení hodnot místa do tříd podle podobnosti okolí (Jensen–Shannon) a skóre „jako písmena“, s kalibrací na výstupu, kde je pravda známá. Naše hledání tříd brala části slova tak, jak jsou; shlukování homofonů do tříd jsme na úrovni částí slova nedělali (na úrovni znaků ano, B1).
- Síla testu při špatném rozkladu slova (krok 5.6 návrhu).

## Co se spočítalo

Testy K1 a K2 z oddílu „Co by rozhodlo“ a k nim pravidlo S1 z kralykova návrhu (K1b), 3. 10. 2026. Skript `scripts/archive/analysis/naibbe_tests.py`, výpis `data/results/2026-10-03_naibbe_tests/naibbe_tests_run.txt`, tabulky a autorův šifrový text v `data/naibbe/` (zdroj a citace v `data/naibbe/ZDROJ.md`). Předpověď je zapsaná v hlavičce skriptu před měřením.

**Čím se šifrovalo.** Vlastní implementací z autorových tabulek, která si u každého slova pamatuje písmeno, tabulku a roli; autorův `naibbe.py` tohle nevrací a pravidlo S1 neumí. Při stejném semínku dává slovo od slova totéž co autorova funkce `encrypt_naibbe` (čtyři texty po 22 až 34 tisících slov, pokaždé shoda). Balíček 52 karet, dělení 17/36, jako v `naibbe.py`. Zašifrováno 50 textů psaných latinkou (jeden z každé jazykové skupiny, stejný výběr jako u strojů S1 až S3), z každého 20 000 slov, řádky po 10 slovech, odstavce po 8 řádcích, archy po 300 slovech; k tomu autorův hotový šifrový text Plinia (prvních 20 000 slov). Písmena mimo 23 písmen tabulek se vynechala, nejvýš 9,7 % textu. Před měřením se slova sloučila stejně jako rukopis v `lines.voynich_paragraphs` (`t→k`, `f→p`, `cth→ckh`, `cfh→cph`, `ii→i`, `sh→ch`), protože na takovém textu je síto kalibrované.

### K1 a K1b: Naibbe mírami projektu

Medián přes 50 textů, v závorce nejmenší a největší hodnota. Rukopis týmiž funkcemi (odstavcový text podoby B, 23 084 slov, a podoby A, 11 231 slov).

| míra | Naibbe, karty (S0) | autorův text Plinia | Naibbe-C, S1, p = 0,5 | Naibbe-C, S1, p = 0,9 | rukopis B | rukopis A |
|---|---|---|---|---|---|---|
| fakta z 21 | 12 (9 až 13) | 12 | 12 (11 až 14) | 14 (8 až 16) | 21 | 15 |
| návaznost slov | 0,006 (0,001 až 0,028) | 0,002 | 0,009 (0,002 až 0,033) | 0,045 (0,018 až 0,135) | 0,005 | 0,003 |
| návaznost jader | 0,000 (0,000 až 0,002) | 0,000 | 0,001 (0,000 až 0,003) | 0,006 (0,002 až 0,031) | 0,003 | 0,000 |
| koncovka → další jádro | 0,029 (0,006 až 0,066) | 0,020 | 0,033 (0,015 až 0,072) | 0,054 (0,033 až 0,096) | 0,082 | 0,030 |
| čtyři nejčastější jádra | 47 % (42 až 50) | 49 % | 47 % (41 až 49) | 47 % (41 až 49) | 54 % | 45 % |
| různých slov na 20 000 | 3 203 (1 965 až 3 650) | 3 306 | 3 223 (1 991 až 3 676) | 3 278 (1 998 až 3 753) | 3 290 | 2 578 (na 11 231) |
| z nich psaných jednou | 41 % (26 až 46) | 41 % | 41 % (24 až 45) | 41 % (23 až 46) | 65 % | 68 % |
| různých slov bez sloučení | 4 087 | 4 331 | 4 148 | 4 169 | 4 225 | 3 217 |
| slov doložených v B | 72 % (63 až 75) | 74 % | 71 % (62 až 75) | 71 % (62 až 74) | | |
| glyfů zápisu na písmeno vstupu | 3,02 (2,87 až 3,20) | 3,06 | 3,04 | 3,05 | | |
| šev (poslední → první znak) | 0,005 (0,001 až 0,016) | 0,003 | 0,005 (0,001 až 0,013) | 0,007 (0,002 až 0,019) | 0,245 | 0,137 |
| vazba předního a zadního kusu | 0,373 (0,284 až 0,548) | 0,306 | 0,377 | 0,383 | 0,325 | 0,348 |
| stejný přední kus vedle sebe, proti zamíchání | 0,95 (0,87 až 1,06) | 0,92 | 1,07 (0,98 až 1,26) | 1,22 (1,08 až 1,52) | 1,06 | 1,16 |
| stejný přední kus nad sebou, proti zamíchání | 1,00 (0,95 až 1,05) | 0,99 | 1,12 (1,06 až 1,19) | 1,28 (1,21 až 1,36) | 1,19 | 1,13 |
| stejné jádro do tří slov, proti zamíchání | 0,96 (0,92 až 1,03) | 0,97 | 1,03 (0,97 až 1,11) | 1,14 (1,05 až 1,26) | 1,17 | 1,16 |
| soused nejvýš o jeden znak jiný, proti zamíchání | 0,84 (0,68 až 1,29) | 0,75 | 0,97 (0,79 až 1,53) | 1,16 (0,90 až 1,84) | 1,21 | 1,45 |

Poslední čtyři řádky jsou poměr k týmž slovům zamíchaným v blocích po 30 řádcích. U rukopisu v nich je i barva řádku a místo v řádku, takže hodnota nad 1 u „nad sebou“ není doklad opisu z řádku výš (ten projekt měřil zvlášť a nenašel, E15).

Fakta, na kterých padá víc než polovina textů. S0: podíl slov psaných jednou, vazba přes hranici slov (tři fakta o švu), `ok` po `-n`, opakování ob slovo, shluky častých slov, počasí koncovek, a u 29 textů z 50 `ch` se začátkem. S1 při p = 0,5 projde navíc opakování ob slovo. Při p = 0,9 projdou i shluky a počasí koncovek, ale u 48 textů z 50 padne návaznost slov.

Co vyšlo proti předpovědi. Vyšlo: návaznost slov pod 0,025, šev do 0,03, 12 faktů, 2 500 až 5 000 různých slov s 40 až 55 % psaných jednou, asi 3 glyfy na písmeno. Nevyšlo: čekala jsem vazbu předního a zadního kusu pod 0,1 a je 0,373 (rukopis 0,325); čekala jsem návaznost jader nad 0,005 a je 0,000; slov doložených v B je 72 %, čekala jsem nejvýš dvě třetiny. U S1 jsem čekala, že opis podobnost sousedů přežene (poměr nad 1,3 už při p = 0,5) a ubere různých slov; při p = 0,5 je poměr 1,07, tedy jako v rukopisu, a různých slov neubylo.

### K2: rukopis rozložený tabulkami

Slovo se čte tak, jak by ho četl čtenář šifry: je-li celé v tabulkách, je to jedno písmeno; jinak se zkusí každý řez na přední a zadní kus. Čte se nesloučený přepis.

| | ruce 2 a 3, podoba B (21 714 slov) | ruka 1 (10 481 slov) |
|---|---|---|
| slov s jedním čtením | 80,1 % | 71,3 % |
| slov s víc čteními | 2,4 % | 4,1 % |
| slov bez čtení | 17,4 % | 24,6 % |
| slov, která jsou celá v tabulkách | 48,2 % | 32,1 % |
| různých slov bez čtení | 54,2 % | 55,0 % |

Nejčastější slova bez čtení v B: `l`, `s`, `r`, `o`, `checkhy`, `aiiin`, `cheky`, `checthy`.

Vazby mezi sousedy na řádku, v bitech nad nulou; v závorce odchylky od nuly. První nula jsou slova zamíchaná uvnitř stránky, druhá `null_readings.permuted` (slovo se smí přesunout jen na místo se stejným prvním znakem, posledním znakem a vysokým znakem, takže drží šev).

| vazba | rukopis B, nad zamíchanou stránku | rukopis B, nad nulu se švem | ruka 1, nad zamíchanou stránku | ruka 1, nad nulu se švem |
|---|---|---|---|---|
| (a) poslední písmeno → první písmeno dalšího slova | +0,031 (+19,8) | +0,012 (+4,9) | +0,020 (+2,8) | +0,002 (+0,6) |
| (b) tabulka → tabulka dalšího slova | +0,004 (+5,8) | +0,003 (+3,6) | +0,001 (+0,4) | −0,001 (−0,5) |
| (b) poslední znak → tabulka dalšího slova | +0,018 (+30,7) | +0,003 (+2,3) | +0,002 (+1,5) | −0,004 (−1,7) |
| tabulka → tabulka, když je poslední znak známý | +0,001 (+1,3) | +0,002 (+2,5) | −0,002 (−0,5) | −0,001 (−0,3) |
| poslední znak → tabulka, když je tabulka známá | +0,016 (+13,5) | +0,003 (+1,7) | −0,000 (−0,1) | −0,004 (−1,0) |
| tabulka → tabulka ve stejné roli | +0,006 (+6,3) | +0,005 (+3,8) | +0,012 (+4,3) | +0,006 (+1,8) |

**Kontrola prošla.** Tentýž rozklad a tytéž míry na šifrových textech z K1 a K1b (medián přes 50 textů, v závorce nejmenší a největší hodnota):

| | sled písmen, nad nulu se švem | tabulka → tabulka, nad zamíchanou stránku | tabulka → tabulka ve stejné roli, nad zamíchanou stránku |
|---|---|---|---|
| Naibbe, karty (S0) | +0,588 (+0,369 až +0,900) | +0,001 (+4,5 odchylky) | +0,001 |
| Naibbe-C, p = 0,5 | +0,585 | +0,043 (+149,8 odchylky) | +0,175 |
| Naibbe-C, p = 0,9 | +0,582 | +0,293 (+343,4 odchylky) | +1,081 |
| autorův text Plinia | +0,452 | +0,001 | +0,001 |
| S0, polovina slov nahrazená náhodnými slovy z B | +0,065 (+0,035 až +0,128; +39,0 odchylky) | +0,000 | +0,000 |
| p = 0,5, polovina slov nahrazená | +0,061 | +0,005 (+14,1 odchylky) | +0,024 (+47,3 odchylky) |
| p = 0,9, polovina slov nahrazená | +0,066 | +0,035 | +0,153 |

Rozklad vrací písmena i tabulky bez chyby (u slov s jedním čtením shoda 1,0000 ve všech 150 bězích; jedno čtení má 97,5 % slov). Sousední písmena otevřeného textu sdílejí 0,642 bitu (0,398 až 0,986) a sled písmen přečtený ze šifry vychází stejně. Opis tabulek je vidět při obou p, i po nahrazení poloviny slov. Šev v šifře není: poslední znak o tabulce dalšího slova neříká nic (+0,000).

### Co z toho plyne

- **Základní Naibbe sedí tam, kde jsem čekala, že padne, a padá jinde.** Sled písmen v jádrech nenechá (návaznost jader 0,000) a vazbu předního a zadního kusu má jako rukopis (0,373 proti 0,325), takže dvě námitky z rozboru výš (bod 1 a řádek o A14) se nepotvrdily. Nemá šev (0,005 proti 0,245), slov psaných jednou má 41 % proti 65 %, nemá shluky častých slov ani počasí koncovek a zápis je třikrát delší než vstup. Splní 12 faktů z 21; kontrola se zamíchanými písmeny jich v oddílu (g) splnila 14.
- **Opisování tabulky od sousedů (S1) šev nevyrobí** (0,005 a 0,007) a podíl slov psaných jednou nezmění (41 %). Podobnost sousedů k rukopisu posune: při p = 0,5 vychází stejný přední kus vedle sebe 1,07 (rukopis B 1,06) a ostatní míry se nezhorší; při p = 0,9 už padne návaznost slov (0,045). Pravidlo volby tedy jde naladit na podobnost sousedů, ale ne na to, čím se rukopis od Naibbe liší nejvíc.
- **S Greshkovými tabulkami rukopis sled písmen nenese.** V B zbývá nad nulou se švem 0,012 bitu, v ruce 1 nic (0,002); šifra dává 0,37 až 0,90 a i s polovinou slov rozbitou nejméně 0,035. Zbytek v B je padesátina toho, co dá šifra, a třetina nejslabší rozbité kontroly. Odkud ten zbytek je, změřené není; úsudek: známá stopa koncovka → další jádro (0,082 bitu v B), kterou nula se švem celou nedrží.
- **Tabulka slova jde v B za posledním znakem předchozího slova, ne za jeho tabulkou:** poslední znak dává +0,016 bitu, i když je tabulka předchozího slova známá, tabulka při známém posledním znaku +0,001. Opis s p = 0,5 by dal +0,043 (rozbitý +0,005 a ve stejné roli +0,024); rukopis má ve stejné roli +0,006. Opis v síle p = 0,5 a víc tedy v rukopisu s těmito tabulkami není; slabší opis jsem neměřila (p = 0,25 v pokusu chybí).
- **Meze.** K2 říká něco jen o Greshkových tabulkách a o řezu „celé slovo, nebo přední a zadní kus“; šifru téhož typu s jinými tabulkami nezasahuje. Rozbitá kontrola nahrazuje slova náhodně, ne tak, jak by se od skutečné šifry lišily špatně odhadnuté tabulky. Pravidla S2 a S3 (volba podle podoby slova) spočítaná nejsou.

## Hypotéza 2: řídká šifra s pevným odstupem

Zdroj: `docs/hypotezy_agenti/kralyk_pevny_odstup.md`.

### Co navrhuje

Text je rozvláčná šifra s řídkým signálem. Jednotkou, ve které se čtenář chytá, je odstavec. Platné slovo kóduje jedno celé slovo otevřeného textu. Za ním stojí 5 až 10 slov vaty a pak další platné slovo. Počet slov vaty je pevná funkce platného slova: čtenář slovo přečte, přeskočí, kolik slovo říká, a čte další. Vata se řídí stejnými pravidly stavby slova jako signál a písař ji improvizuje, hlavně opisováním a obměnou slov poblíž, včetně platného slova. Pokus nepokrývá podoby, kde počet závisí na stavu pomůcky nebo kde signál nese jen část slova; pro tu druhou má rozšíření.

Předpověď: platné slovo `A` má další platné slovo vždy o `d*(A)` míst dál, takže opakovaná dvojice slov otevřeného textu se ukáže jako opakovaná dvojice `(A, B)` právě v tomhle jednom odstupu, jako hrot, ne hrb; odstupy různých slov jsou rozložené mezi 6 a 11. Test: pro každé slovo psané aspoň třicetkrát a každý odstup 1 až 25 uvnitř odstavce statistika G proti slovům v kontrolních odstupech 12 až 25, skóre hrotu, nuly zamícháním uvnitř odstavce a uvnitř řádku, kontrola délkou řádku, povinná kladná kontrola se zasazenou šifrou, a když se hroty najdou, test řetězu. Kralyk sám píše, že není jasné, jestli je součet při skutečných parametrech vidět, a že záporný výsledek nevyloučí podoby se stavem ani s kódovou knihou.

Čísla v návrhu jsou kralykovy odhady, ne naše: asi 38 tisíc slov a 8 tisíc různých, asi 5 tisíc slov otevřeného textu, nejčastější dvojice slov 15 až 25krát v analytickém jazyce a 5 až 10krát v latině.

Kde si nejsem čtením jistá: návrh neříká, jak platné slovo vzniká ze slova textu (v kladné kontrole je to přiřazení typ na typ podle četnosti, tedy kódová kniha), ani čím odstavec končí (jestli za posledním platným slovem stojí celá jeho vata).

### Co by z ní muselo být v textu vidět

- Hrot v jednom odstupu u častých platných slov a řetěz, který se z různých začátků slévá na jednu stopu.
- První slovo odstavce je platné a pět slov za ním je vždy vata.
- Podposloupnost platných slov má vlastnosti textu psaného slovo za slovo: návaznost, opakované dvojice, téma.
- Šest až deset slov z jedenácti jsou improvizace opisem, takže většina vlastností textu jsou vlastnosti vaty.

### Vlastnost ze `SIFRA.md` → sedí, nesedí, neměřeno

| vlastnost | stav | proč, odkaz |
|---|---|---|
| jednotka je slovo, slovník jako slovník slov (C1, C2) | neměřeno | bod 3 |
| stavba slova, svázané části, zarážky (A13, A14) | neměřeno | hypotéza o stavbě slova neříká nic; platná slova i vata „se řídí stejnými pravidly“ |
| nerovné četnosti jader (G11) | neměřeno | bod 2 |
| volné tvary nenesou nic (B2, B8) | neměřeno | záleží, jestli kódová kniha rozlišuje `k` a `t` |
| šev, dosah na vysoký znak, přetržení na konci řádku (D1, D18, E1) | neměřeno (z mechanismu neplyne) | bod 5 |
| paměť je jeden článek (F16, F17) | neměřeno (úsudek: nesedí s vatou, která opisuje) | vata opisuje „slova poblíž“, tedy i ob několik slov |
| řádek nic nenastavuje, okraje řádku mají své tvary (E3, E4) | neměřeno | jednotkou je odstavec, řádek v hypotéze není; okrajové tvary by musely být mimo kód |
| klíč není, žádná perioda (F20, H17, periody kol) | sedí | přeskok je pokaždé jiný, perioda nevznikne; nic se nepřejmenovává |
| předchozí slovo nenapovídá další (F1) | sedí | pořadí řeči je o 6 až 11 míst dál; opisovací generátor má zisk slova 0,000 (F3) |
| žádné opakované řady slov (F18) | sedí | platná slova spolu nesousedí |
| přeskládání a vazba na dálku: nic do 12 a do 300 slov (F16, E7) | neměřeno | naše míry průměrují přes všechna slova v jednom odstupu a hrot u jednoho slova by rozředily; viz níž |
| vzácné slovo se nevrací (P43, P39, P14) | neměřeno (úsudek: nesedí s vatou, která opisuje doslova) | bod 4 |
| častá slova se shlukují, obliba archu (H3, H17) | sedí druhem, neplyne z mechanismu | bod 6 |
| popisky (D9, P19, I20) | neměřeno | bod 8 |
| délka zápisu, psaní z hlavy (P35) | podmínka zadání nesplněna v délce | bod 7 |

### Osm bodů

**1. Návaznost slov a návaznost jader (F1, F2).** Sousední slova jsou platné slovo a vata nebo vata a vata, pořadí řeči mezi nimi není. To je jediný z našich strojů bez přeházení, u kterého nulová návaznost plyne z konstrukce a přitom je čtenář schopen číst. U jader záleží na vatě: opis s obměnou jádro drží a mění okraje, takže dá ozvěnu jádra, kterou rukopis má (do tří čtyř slov, F6); kolik, spočítané není. Stav: návaznost slov sedí, jádra neměřeno.

**2. Nerovné četnosti jader.** Pět šestin až deset jedenáctin textu je vata, takže četnosti jader určuje to, co písař opisuje a jak obměňuje, ne otevřený text. Z mechanismu nic neplyne; je to stejná situace jako u šifry s indikátorem, která měla nerovná jádra „zadarmo, protože je volí písař“ (`mechanismus.md`, oddíl g). Stav: neměřeno.

**3. Velikost slovníku a 65 % slov psaných jednou.** Platných slov je podle kralyka asi 5 tisíc, a ta mají slovník pětitisícového textu. Zbytek slovníku musí vyrobit vata. Opisovací generátor má podle Rozanova a Temerev slov psaných jednou 59 až 60 % proti 70 % rukopisu, tedy blíž než Naibbe, ale pod ním (číslo beru z `docs/reserse/word_order_literature.md`; které ze dvou čísel patří kterému generátoru, tam čtu z pořadí a z `docs/reserse/anchors.md`). Stav: neměřeno. Úsudek: kódová kniha, která každému slovu textu dává vlastní slovo rukopisu, je pomůcka o tisících položek, a ta se z hlavy nepíše; jinak by platné slovo muselo vznikat pravidlem ze slova textu, a to už je zápis slovo za slovo, který projekt zkoušel v řadě podob (stroje W1 až W8, S1).

**4. Vzácné slovo se v okolí nevrací, stránka nemá téma (P43, P39, P14).** Platná slova jsou slova textu a ta téma mají, jenže jich je na 90 slov osm až patnáct a to je na naše míry málo; síla těch měr při takovém zředění změřená není. Horší je vata: když opisuje slova poblíž včetně platného slova, vrací vzácné slovo do okolí, a to rukopis nedělá (vlastní opakované slovo na 90 slov 0,01 až 0,07; návod pro písaře, který nová slova znovu používá, 0,31 až 0,37). Opis by tedy musel vzácné slovo vždycky obměnit a obměny by se nesměly potkat. Míst, která se vracejí s obměnou, má rukopis 1,6krát víc než zamíchaný text, skutečné texty typicky dvacetkrát (F21). Stav: neměřeno; vata, která opisuje doslova, by na P43 padla.

**5. Šev, dosah na vysoký znak, konec řádku (D1, D18, E1).** Z mechanismu neplyne nic. Vata je improvizace, takže šev může být zvyk písaře jako u postupu bez obsahu, ale opisovací generátor ho sám nedá (0,03 až 0,05 proti 0,20 až 0,24, D13). Platné slovo má tvar daný kódem, a přesto se v rukopisu začátek řídí předchozím slovem u všech slov včetně těch psaných jednou (D7) a totéž slovo má `qo-` po `-y` v 52 %, jinak v 17 % (D6). Začátek slova by tedy musel stát mimo kód a čtenář by ho musel umět sundat; totéž platí pro písmeno navíc na začátku řádku a tvar na jeho konci. Stav: neměřeno, hypotéza o švu mlčí.

**6. Obliba archu je obliba, ne klíč (H17).** Nic se nepřejmenovává, to sedí. Že se obliba koncovek a slov drží archu, by byla věc vaty, tedy písaře; to je stejné vysvětlení jako u postupu bez obsahu a z téhle hypotézy samo neplyne. Stav: sedí druhem, mechanismus k tomu nic nepřidává.

**7. Délka zápisu a psaní z hlavy.** Rukopis by nesl asi 5 tisíc slov textu (kralykův odhad), tedy pár stran. Na jedno písmeno vstupu připadá řádově šest znaků (můj hrubý počet z 38 tisíc slov po 4,4 znaku a 5 tisíc slov textu); podmínka projektu je asi dva. Vata se z hlavy píše plynule a oprav v ní být nemusí, to sedí dobře. Platné slovo chce kódovou knihu a počítání; chybu v počtu nikdo neuvidí, ale čtenáři rozbije zbytek odstavce, takže by písař musel počítat spolehlivě, a pět písařů stejně. Stav: délka podmínku nesplňuje; plynulost u vaty sedí, u platných slov je to úsudek.

**8. Popisky.** Popisek o jednom slově nemá řetěz, takže by to bylo platné slovo, tedy slovo textu podle kódové knihy. Pak by tatáž slova u různých druhů věcí (55 z 85, P19; `otaly` u postavy, vody i kusu rostliny) byla tatáž slova textu, a popisek kořene by měl stát u rostliny s takovým kořenem, což nestojí (P16). Tvar `ok-`/`ot-` u 92 % popisků z kódové knihy neplyne. Stav: neměřeno; hypotéza o popiscích mlčí a to, co víme, se s „popisek je slovo textu“ snáší špatně.

### Co z navrženého pokusu už projekt změřil jinou cestou

- **Vazba slov na vzdálenost 1 až 12** (F16, `scripts/archive/analysis/word_distance.py`): na vzdálenosti 2 už 0,001 až 0,004, dál nic. **Do 300 slov** (`scripts/archive/analysis/agent_tests.py`): žádný hrot, nejvýš 0,004; latina rozdaná do 17 sloupců hrot má. Obě míry ale sčítají přes všechna slova v jednom odstupu. Kralykův hrot je u každého slova v jiném odstupu a platných slov je desetina až šestina, takže by se v těch mírách rozředil; že by ho viděly, ověřené není. V tomhle má kralyk pravdu: test podmíněný prvním slovem jsme neměli.
- **Většina slov jsou nuly, obsah v označených slovech** (16 rysů a sedm značek; slabé), **proud vzácných slov** (F13: zisk 0,000) a **1 256 čtení s nulami poznatelnými od oka** (`scripts/archive/analysis/null_readings.py`): žádný výběr podle tvaru slova signál nesoustředí. To se týká platných slov poznatelných podle tvaru; u kralyka se poznají podle místa v řetězu, takže tyhle výsledky jeho hypotézu nezasahují.
- **Opisování s obměnou** jako zdroj vaty: generátor Timma a Schinnera je v jejich podobě vyloučen (opakování ob slovo 49krát, zarovnaná opakování 4 až 6krát, šev 0,03 až 0,05; F6, F8, D13), opisování uvnitř archu není vidět a paralelních míst je řádově míň než v textech (F21), opis z řádku výš nepotvrzen. Vata „hlavně opisem“ má tedy proti sobě víc měření než signál.
- **Kontrola délkou řádku** (oddíl 6.2 návrhu) stojí na tom, že se podobná slova hromadí pod sebou; naše měření to nenašlo (E15).
- **Slova vázaná na odstavec** (P14, P43): rukopis 1,08 až 1,15krát nad rozdání, texty medián 1,5.
- **Test pevného odstupu sám se právě počítá** (`scripts/archive/analysis/fixed_offset.py`, výpis `data/results/2026-10-03_fixed_offset/fixed_offset_run.txt`; viz `ZMENY.md`, „Právě se dělá“). Ve výpisu, jak stál při psaní tohohle rozboru, zasazenou šifru součet skóre nenajde (odchylka součtu od nuly zamíchaných řádků u zasazeného textu −2,3 až +2,2, u rukopisu −0,9 až +2,9), takže o rukopisu zatím nic neříká. Závěr patří do zápisu toho pokusu, ne sem.

### Co změřené není a muselo by se spočítat

- Kralykův test v podobě, která má sílu: sloučení slov podle rysu, který by přeskok určoval (oddíl 9 návrhu), a varianta s vatou, která opisuje.
- Kolik z předpovědi by viděly už hotové míry (F16, vzdálenost do 300), kdyby se pustily na zasazenou šifru.
- Test řetězu (oddíl 8 návrhu).
- Rozvrstvení podle délky řádku.
- Co udělá vata s lokalitou slov (P43) a se švem.

## Co by rozhodlo

Testy, které projekt nemá a které jdou spočítat z přepisu, ze srovnávacích textů v `data/period` a z veřejných tabulek Naibbe. Nenavrhuju znovu to, co navrhl kralyk, ani test pevného odstupu, který už běží.

### Hypotéza 1

**K1. Hotový šifrový text Naibbe našimi mírami.** Autorův šifrový text Plinia a vlastní běh `naibbe.py` nad texty z `data/period` pustit sítem a mírami, na kterých padaly stroje: návaznost jader (F2), proud koncovek (G9), devět dvojic částí slova (F17), vazba předního a zadního kusu (A14), čtyři nejčastější jádra, různých slov na 20 000 a podíl psaných jednou (C2), shluky častých slov (H3), lokalita slov (P43), šev (D1). Je to původní šifra bez opisování, tedy základ, od kterého se Naibbe-C liší jen volbou tabulky. Co která odpověď znamená: když už základ nechá v jádrech a koncovkách sled písmen, nemá vazbu kusů nebo má malý slovník, žádné pravidlo opisu to nespraví, protože na složku s písmenem a na skládání kusů nesahá; hypotéza by pak potřebovala jiné tabulky (kralykova S4 nebo víc). Když základ v těchhle mírách sedí a padá jen na švu, shlucích a oblibě archu, je pravidlo volby správné místo, kde hledat, a část A kralykova pokusu má smysl stavět.

**K2. Rukopis rozložený tabulkami Naibbe na tabulku a písmeno.** Slova rukopisu, která jsou v tabulkách jako celé slovo (137 různých tvarů), přepsat na dvojici (tabulka, písmeno) a změřit tři věci proti zamíchanému řádku: jestli tabulka slova jde za tabulkou souseda (to čeká S1 až S3), jestli jde za posledním znakem slova před ním (to je šev), a jestli sled písmen u sousedících dvojic má vazbu jako sled písmen textu. Je to levný zvláštní případ kralykovy části B s rozkladem, který je daný předem. Co která odpověď znamená: tabulka jde za posledním znakem a ne za tabulkou souseda → volná volba se v rukopisu řídí švem, ne podobností, pravidla S1 až S3 jsou špatně a živá zůstává jen podoba „homofon podle švu“; sled písmen bez vazby (jak naznačuje F2) → v téhle složce slova písmeno není, aspoň ne s tímhle rozkladem; sled písmen s vazbou nad 0,2 bitu by byl první nález ve prospěch husté šifry v celém projektu.

**K3. Opis z řádku výš po částech slova.** Devět dvojic částí slova (začátek, jádro, koncovka), jak je měří F17 vodorovně, změřit svisle: slovo nad, vlevo nad, vpravo nad, proti řádkům zamíchaným uvnitř stránky. Dosud je svisle změřená jen celá slova (E15), podobnost slov a první znaky řádků. Co která odpověď znamená: všechno v šumu → polovina okolí v kralykově návrhu odpadá a parametr `m` nemá co ladit; vazba v začátku nebo v `k`/`t` a ne v jádru a koncovce → první měření, které říká, že volná složka se opisuje a nosná ne, tedy přesně rozdělení, na kterém hypotéza stojí.

### Hypotéza 2

**K4. První slovo odstavce a pět slov za ním.** Odstavec je jednotka a nejmenší přeskok je pět, takže první slovo odstavce je platné a slova na druhém až šestém místě jsou vata u každého odstavce, bez znalosti funkce přeskoku (rukama 1 až 3 je to 690 odstavců podle výpisu testu pevného odstupu). Změřit, jestli se těch pět slov prvnímu slovu podobá (jádro, koncovka, editační vzdálenost bez začátku) víc než prvním slovům jiných odstavců téže stránky, a jestli se jejich slovník liší od slov na dalších místech odstavce. Co která odpověď znamená: podobnost nad nulu → vata opravdu opisuje platné slovo, první přímá stopa stavby, kterou hypotéza tvrdí; nic → buď vata platné slovo neopisuje, a pak hypotéze zbývá jen holý řetěz, nebo první slovo odstavce platné není. Pozor na ozdobné `p`/`t` a `p`/`f` prvního řádku (E5, A12); proto bez začátku slova.

**K5. Řetěz od začátku odstavce pro přeskok daný rysem slova.** Písař by si těžko pamatoval přeskok ke každému slovu zvlášť; spíš ho určuje rys (koncovka, první znak jádra, počet `e`, délka). Pro každý rys s nejvýš šesti třídami projít všechna přiřazení tříd přeskokům 5 až 10, z každého odstavce vytáhnout řetěz od prvního slova a na podposloupnosti změřit návaznost slov a opakované dvojice proti stejně hustým náhodným podposloupnostem téhož odstavce. Zasadit totéž do zamíchané ruky. Na rozdíl od hrotu u jednotlivých slov se tu sčítá přes celý text, takže síla nezávisí na tom, kolikrát se která dvojice vrátí. Co která odpověď znamená: zasazený řetěz se najde a v rukopisu žádné přiřazení nevyčnívá → podoba „přeskok podle jednoho rysu, řetěz od začátku odstavce“ padá spolehlivě; zasazený se nenajde → nic to neříká a řídká šifra zůstává tam, kde je, mezi věcmi, které testy nevidí; jedno přiřazení vyčnívá u všech tří rukou → je co číst.

**K6. Síla už hotových měr proti zasazené řídké šifře.** Text postavený podle hypotézy (kralykova kladná kontrola, vata losem i opisem) pustit mírami, které projekt má: vazba na vzdálenost 1 až 12 a do 300 slov, lokalita slov (P43), opakování ob slovo (F6), paralelní místa (F21). Co která odpověď znamená: když hotové míry zasazenou šifru vidí a rukopis v nich má nulu, je hypotéza vyřízená bez nového testu; když ji nevidí (čekám to u vzdálenosti, ne u lokality a opakování), víme přesně, které z našich nul o ní nic neříkají, a zbývá K4 a K5.
