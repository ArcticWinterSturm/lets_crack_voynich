# Sloupec slov f66r na čtvrtém prstenci: recenze a kalibrace (8. 10. 2026, ráno)

Nezávislá kontrola nálezu I70 („Jdou sloupce listu f66r po některém prstenci kola?“). Četla jsem zápisy I70 a I71 ve `remotefox_analyza_kola_pokusy.md`, kapitolu „List naproti kolu: f66r“ na `remotefox_analyza_kola.md`, celý skript `scripts/archive/analysis/f66r_wheel_match.py` s výpisem `data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt` a moduly, ze kterých bere data (`f66r_figure.py`, `f57v_reading.py`, `f57v_turntable.py`, `f57v_ring_order.py`). Dvojice slovo a položka jsem prošla na výřezech ze skenů (`images/teorie/f66r_slova_proti_prstenci4.jpg`, `images/teorie/f57v_kolo_sloupec_slov.jpg`). Do skriptu ani do společných dokumentů jsem nesáhla.

Kalibrace: `scripts/archive/analysis/f66r_match_calibration.py`, výpis `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt` (běh 8 minut 13 sekund, jedno jádro).

## Závěr

**Slabé.**

- **Číslo, které nahrazuje „asi 10 %“, je 4,3 % (2,5 až 7,3 %).** Tolik náhodných listů (13 z 300) dá v témž hledání nejvzácnější porovnání aspoň tak vzácné jako f66r. Násobení 388 bylo odhad shora, protože porovnání na sobě visí.
- **To číslo platí jen při čtení, které dvě položky stejného tvaru čte jako dva různé znaky.** Položka na 70° (`r`) a položka na 24° (`s`) mají na skenu týž háček. Když se obě čtou stejně, sedí 7 slov z 15 a vzácnost je 0,48 až 0,77 %; nejvzácnější porovnání náhodného listu má medián 0,49 %. Při jednom čtení háčku tedy nález není nic.
- **Zasazenou shodu téže síly by hledání našlo:** 8 zasazených slov z 15 vyjde jako nejvzácnější porovnání v 94 % případů. Test sílu má; výsledek f66r leží na hraně toho, co umí rozlišit od náhody.

## Recenze skriptu

Nálezů 10: vážný 1, středních 5, drobné 4. Chybu v indexech, směru ani v zacházení se znaky psanými číslem jsem nenašla; co jsem ověřila, je na konci oddílu.

### 1. Nález stojí na tom, že dva háčky stejného tvaru jsou dva různé znaky (vážný)

**Kde.** `remotefox_analyza_kola_pokusy.md`, zápis I70: „Na čtení to nestojí“ a tabulka pod tím; odrážka „Položka na 70° a položka na 22° mají na skenu týž tvar“. Stránka analýzy, oddíl „Sloupec slov jde po čtvrtém prstenci“ (o čtení mlčí).

**Co je špatně.** `rary` sedí jen tehdy, když je položka na 70° `r`; `salf` jen tehdy, když je položka na 24° `s` (přepis tam má `[s:r]`). Na výřezech mají obě položky týž tvar (dvojka s obloučkem); stejně vypadá i `r` na 323°. Zápis to ví, ale píše „jedna z obou shod proto stojí na tom, jak se ten tvar čte“ a nad tím „na čtení to nestojí“. Počet na čtení opravdu skoro nestojí (7 nebo 8), vzácnost ano:

| míra nebo čtení | sedí | při přeházení slov | stejně nebo víc | krát 388 |
|---|---|---|---|---|
| začíná nebo končí položkou (míra zápisu) | 8 z 15 | 4,5 | 0,033 % | 13 % |
| položky na 70° a 24° obě `s` (týž tvar) | 7 z 15 | 4,5 | 0,770 % | 100 % |
| položky na 70° a 24° obě `r` (týž tvar) | 7 z 15 | 4,4 | 0,477 % | 100 % |
| `r` a `s` jeden znak na kole i na listu | 8 z 15 | 5,2 | 0,228 % | 88 % |

Vzácnost se mezi čteními liší sedmkrát až pětadvacetkrát. Původní tabulka říká totéž (0,26 %, 0,20 %, 0,52 % u vybledlého `l`), jen se nad ní nepočítalo dál: po vynásobení 388 je to u všech tří čtení 78 až 100 %. Kalibrace to potvrzuje z druhé strany: nejvzácnější porovnání náhodného listu má medián 0,49 %.

**Čím ověřeno.** `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`, oddíl „K recenzi“, 100 000 přeházení na řádek; výřezy ze skenu.

**Navržené přepsání.** „Počet shod na čtení skoro nestojí (7 až 8 z 15), vzácnost ano: 0,03 % platí jen tehdy, když jsou položky na 70° a 24° dva různé znaky. Mají týž tvar; při jednom čtení obou je to 7 z 15 a 0,5 až 0,8 %, tedy obyčejný výsledek hledání.“ Rozhodnout by šlo jen tvarem: porovnat oba háčky s `r` v řadě (tam je `r` osmkrát a `s` ani jednou) dřív, než se kdokoli podívá, kterému slovu to pomůže.

### 2. „Asi 10 %“ je násobení a vychází moc vysoko (střední)

**Kde.** Všude, kde stojí „po započtení hledání asi 10 %“: `remotefox_analyza_kola_pokusy.md` „Krátce“, tabulka „Co je změřeno“, výsledek zápisu I70; stránka analýzy („asi jednou z deseti“); `docs/FAKTA.md` I70.

**Co je špatně.** Porovnání nejsou nezávislá (čtvrtý prstenec je celý uvnitř pole „všechny prstence za sebou“, kroky +1 a −1 sdílejí tabulku, řádky a jejich první slova taky) a počty jsou celá čísla, takže podíl přeházení je opatrný. Změřeno na 300 náhodných listech: 4,3 % (2,5 až 7,3 %). S 400 000 přeházeními je vzácnost samotného porovnání 0,0307 % (123 případů), násobení by dalo 11,9 %.

**Navržené přepsání.** „… po započtení hledání 4 % (2,5 až 7 %; 13 z 300 náhodných listů).“

### 3. Míra dává každému slovu dvě šance a ani jedna půlka sama nic neukáže (střední)

**Kde.** Zápis I70, výsledek a meze („míru ‚začíná nebo končí‘ jsem pro přepočet vybrala podle toho, co hledání našlo“).

**Co je špatně.** Z osmi shod čtyři položkou začínají (`rary`, `salf`, `fary`, `doly`) a čtyři končí (`ykeol`, `saly`, `saiin`, `raral`). Žádné pravidlo neříká, kdy má slovo položkou začínat a kdy končit, a každá půlka zvlášť je obyčejná:

| míra | sedí | při přeházení slov | stejně nebo víc |
|---|---|---|---|
| jen začíná položkou | 4 z 15 | 2,9 | 11,563 % |
| jen končí položkou | 4 z 15 | 3,4 | 34,647 % |

Výhrada v mezích zápisu přitom míří vedle: pro jednotlivý znak proti slovu je pravidlo hledání (`fits`) totéž co „začíná nebo končí“ (`edge`), takže míra po nálezu vybraná nebyla (0,0307 % pod `fits`, 0,033 % pod `edge`). Slabina je v míře samé, ne v jejím výběru.

**Navržené přepsání mezí.** „Míra dává slovu dvě šance (začátek, konec); 4 slova začínají a 4 končí, a jen začátky nebo jen konce dají 4 z 15 (12 % a 35 %).“

### 4. „Tři nejvzácnější říkají totéž“ jsou jedno zarovnání dvakrát a jedno jiné (střední)

**Kde.** Zápis I70: „Stojí za pozornost jen to, že tři nejvzácnější říkají totéž: čtvrtý prstenec, proti směru hodin, a to pro slova sloupce i pro znaky sloupce.“

**Co je špatně.** První dva řádky tabulky jsou totéž zarovnání: místo 176 pole „všechny prstence za sebou“ je položka 16 čtvrtého prstence (55 + 72 + 33 + 16). Třetí řádek (sloupec znaků) je jiné zobrazení: 34 znaků leží na 28 jednotlivých znacích prstence (položky, které jsou slova, se přeskakují, a šest míst se použije dvakrát) od jiného místa. Obě zarovnání dohromady kladou znak nejvýš 15° od jeho slova u 5 znaků z 34: první slovo leží na 70° a jeho znaky na 301° a 286°, patnácté na 315° a jeho znak na 146°. Společný je jen štítek „čtvrtý prstenec, krok −1“.

Kolik ten štítek váží: na náhodných listech ukážou oba sloupce na týž prstenec a týž krok ve 20 bězích z 300 (6,7 %), tedy jako náhodný výběr z šestnácti možností.

**Navržené přepsání.** „Sloupec znaků má nejvzácnější porovnání na tomtéž prstenci a v tomtéž směru (0,8 %; náhodou se oba sloupce shodnou na prstenci a kroku v 7 % listů), ale je to jiné zarovnání: znak při něm neleží u svého slova.“

### 5. Společný kus `s` `f` `c` `172` má na prstenci 170, ne 172 (střední)

**Kde.** Zápis I70: „Nejdelší společný kus … (číslované znaky jako jeden): `s` `f` `c` `172`; … v 1,1 %“. Funkce `signs_on_ring()`.

**Co je špatně.** Míra „číslované znaky jako jeden“ rovná každý znak psaný číslem každému (169 = 170 = 171 = 172 = 195) a výpis tiskne jen stranu sloupce. Na prstenci stojí `s` `f` `c` `170`; znak 172 ve čtvrtém prstenci vůbec není, což zápis I71 sám říká („170 a 171 jsou ve čtvrtém prstenci a tady nejsou“). Přesná shoda je `s` `f` `c` a ta vyjde ve 14,1 %.

**Navržené přepsání.** Řádek s 1,1 % vypustit, nebo napsat „`s` `f` `c` a pak znak psaný číslem (ve sloupci 172, na prstenci 170)“.

### 6. „Slovo jako znak prstence, střed a znak ze sloupce“ je na stránce analýzy silnější než v zápisu (střední)

**Kde.** Stránka analýzy, tučná odrážka „Tři slova jsou složená jako příklady ve třetím prstenci“ s tabulkou; zápis I70 („Tři slova a 4 %; vybráno po prohlédnutí“).

**Co je špatně, tři věci.** (a) Stránka neuvádí ani 4 %, ani že to bylo vybráno po prohlédnutí. (b) `rary` a `salf` jsou právě ta dvě slova, která se o týž háček dělí (nález 1); při jednom čtení háčku zbývají nejvýš dvě slova ze tří. (c) Dvě ze tří slov končí na `y`, kterým končí 7 slov sloupce z 15 a které stojí ve sloupci znaků čtyřikrát; nula tohle drží, ale 4,04 % je počítáno už při zarovnání, které se našlo hledáním.

**Navržené přepsání.** Na stránce analýzy k odrážce doplnit „(tři slova; při novém rozdání znaků tolik nebo víc ve 4 %; všimly jsme si toho až po zarovnání)“.

### 7. Hledání bylo širší než 388 porovnání (drobný)

Oddíl „Co nevyšlo (rychlé počty mimo skript, bez výpisu)“ vyjmenovává další zkoušky téže noci: nejdelší společná podposloupnost s pěti poli popředu i pozpátku, skupiny (pět měr, obě pořadí, oba směry), paprsky, pootočení. Uvnitř skriptu jsou volby navíc (`f` a `p` jako jeden znak, „první nebo poslední tři glyfy“, krok ob jedno). Kalibrace měří rodinu skriptu; 4,3 % je proto dolní odhad toho, jak často by celá noc našla něco takhle vzácného.

### 8. „12 pod 5 % proti čekaným 19“ srovnává s horní mezí (drobný)

Počty shod jsou celá čísla, takže „stejně nebo víc“ padne pod 5 % u míň než 5 % porovnání; 19 není očekávání, ale strop. Věta „hledání nedalo vzácných shod víc, než dá náhoda“ platí, o kolik míň než strop je obvyklé, jsem neměřila.

### 9. Totéž číslo třikrát jinak (drobný)

Vzácnost hlavního porovnání je v jednom zápisu 0,026 % (50 000 přeházení, 13 případů) a o tabulku níž 0,06 % (10 000 přeházení, 6 případů); s 400 000 přeházeními 0,0307 % (123 případů). Úhel druhé položky s háčkem je v docstringu 22°, ve větě zápisu 22°, v tabulce 24°; první je v docstringu 67° a jinde 70°.

### 10. `air` a 195 ve sloupci znaků (drobný)

`air` je ve skriptu jedna položka o jednom „znaku“ (`('air',)`), která se nerovná ničemu a nikdy nesedí. Znak 195 se nerovná 172, ačkoli I71 říká, že je to týž znak. Sloupec znaků má tak 32 míst, která sedět můžou. Čtvrtého prstence se ani jedno netýká (172 tam není); projevit se to může jen u řady a třetího prstence, kde 172 stojí.

### Co jsem ověřila a je v pořádku

- **Indexy a směr.** Slovo *k* leží na položce 16 − *k* čtvrtého prstence (od `r` na 70° po `l` na 315°), tabulka v zápisu odpovídá tokenům. Úhly rostou po směru hodin a prstenec se po směru hodin čte (ověřeno na obrázku kola), takže „proti směru hodin“ je správně.
- **Nula hledání** bere nejlepší začátek i u přeházených listů; nic není posunuté o jedno.
- **Znaky psané číslem:** `@169;v` v řadě se dělí na `169` a `v` (řada má 72 položek), `vo` ve třetím prstenci na `v` a `169`, `@170;` a `@171;` ve čtvrtém prstenci jsou jeden znak. Do úseku patnácti položek padne jen 170 a nesedí.
- **Dvouglyfové položky:** `vs`, `ar` v prvním a `yf`, `vo` ve třetím prstenci jsou dvě značky; `ar` ve čtvrtém prstenci je slovo. Je to volba podle `f57v_reading.py`, úseku se netýká.
- **Čtení na skenu:** `ykeol` a `l` (38°), `saly` a `y`, `fary` a `f`, `doly` a `d`, `saiin` a `aiin` sedí i okem. `l` na 315° je bledý křížek bez smyčky (zápis to říká; jako `x` 7 z 15).
- **Moje hledání dává na skutečném listu totéž co původní:** 388 porovnání, 8 a 4,5, 8 a 4,6, 8 a 5,0, 40 a 34,3.

## Kalibrace

Stejná rodina porovnání jako `search()` (pole se staví stejně, pravidlo `fits` je importované), puštěná na listy a kola, která k sobě nepatří. Laťka je vzácnost nejvzácnějšího porovnání skutečného listu, 0,0307 %.

**Kontrolní listy a kola:**

- **Náhodný list:** 15 slov ze zásoby 4769 slov (popisky jiných stránek a slova, která stojí v odstavcích nejvýš třikrát), každé stejně dlouhé jako slovo sloupce a stejně jako ono začínající a končící (nebo ne) na znak, který je na kole; 34 znaků z 530 volně stojících (`s` 199, `y` 85, `r` 75, `o` 61, `l` 43, `d` 21, …); 32 po sobě jdoucích řádků textu jazyka B odjinud.
- **Skutečný sloupec slov v náhodném pořadí:** nula hledání sama; zbytek listu skutečný.
- **Skutečný sloupec slov v jiné abecedě:** každý glyf nahrazen jiným ze stejného pásma četnosti (šest častých, osm vzácných), takže rodiny `rary` `dary` `fary` a `sals` `saly` `salf` zůstávají.
- **Čtvrtý prstenec v náhodném pořadí** proti skutečnému listu.
- **Kruhy jiných stránek** (23 stránek s kruhem o aspoň 15 položkách) jako kolo proti skutečnému listu. Žádný jiný kruh v knize nemá řadu jednotlivých znaků (nejvíc 8 ze 47), takže tahle kontrola je slabá: srovnává slova se slovy.

| kontrola | běhů | porovnání na běh | medián nejvzácnějšího | nejvzácnější aspoň jako u f66r | interval 95 % | nejvzácnější pod 0,1 % | sloupec slov aspoň 8 z 15 | nejvíc slov, průměr |
|---|---|---|---|---|---|---|---|---|
| náhodný list (slova, znaky, řádky) proti kolu | 300 | 389 | 0,49 % | 13 (4,3 %) | 2,5 až 7,3 % | 12,7 % | 17 (5,7 %) | 6,3 |
| skutečný sloupec slov v náhodném pořadí | 4000 | 388 | 0,78 % | 13 (0,3 %) | 0,2 až 0,6 % | 0,9 % | 48 (1,2 %) | 6,0 |
| skutečný sloupec slov v jiné abecedě | 3000 | 377 | 0,78 % | 15 (0,5 %) | 0,3 až 0,8 % | 1,6 % | 256 (8,5 %) | 6,3 |
| skutečný list proti čtvrtému prstenci v náhodném pořadí | 300 | 388 | 1,56 % | 3 (1,0 %) | 0,3 až 2,9 % | 3,0 % | 6 (2,0 %) | 6,2 |
| skutečný list proti kruhům jiných stránek | 23 | 191 | 1,37 % | 1 (4,3 %) | 0,8 až 21,0 % | 13,0 % | 4 (17,4 %) | 4,1 |

- **Hlavní číslo je první řádek: 4,3 % (2,5 až 7,3 %).** Jen tam se mění celý list, takže se započítá celé hledání. V ostatních řádcích se mění jen část (sloupec slov, čtvrtý prstenec) a zbytek hledání je skutečný list, který sám nic vzácného nemá; ta čísla říkají, jak často vyjde tak vzácná shoda v té části.
- **Rodiny slov nulu neošidily.** Sloupec v jiné abecedě dosáhne laťky v 0,5 % (0,3 až 0,8 %), sloupec v náhodném pořadí v 0,3 % (0,2 až 0,6 %); intervaly se překrývají.
- **„Aspoň 8 z 15“ samo je hrubší míra:** náhodný list 5,7 %, sloupec v jiné abecedě 8,5 % (záměna může dát častý konec slova na častý znak prstence; podíl přeházení to bere v úvahu, holý počet ne).

**Kde na náhodných listech leží nejvzácnější porovnání:**

| pole z listu | běhů, kde je nejvzácnější | podíl |
|---|---|---|
| text slovo po slovu | 75 | 25,0 % |
| druhá slova řádků | 50 | 16,7 % |
| znaky sloupce | 44 | 14,7 % |
| řádky | 43 | 14,3 % |
| první slova řádků | 36 | 12,0 % |
| poslední slova řádků | 35 | 11,7 % |
| slova sloupce | 17 | 5,7 % |

Ze 13 běhů, které laťku dosáhly, je 12 v řádcích a textu a jeden ve sloupci znaků; ve sloupci slov žádný. Na samotném čtvrtém prstenci leží nejvzácnější porovnání v 45 bězích z 300 (15,0 %).

**Zasazená shoda** (do sloupce slov náhodného listu, 80 listů, shoda se čtvrtým prstencem od náhodného místa v náhodném směru):

| zasazeno slov z 15 | sedí pak na zasazeném místě, průměr | je nejvzácnější porovnání hledání | aspoň tak vzácné jako u f66r | medián podílu přeházení |
|---|---|---|---|---|
| 4 | 5,2 | 4 z 80 (5 %) | 2 z 80 (2 %) | 28,125 % |
| 6 | 6,8 | 27 z 80 (34 %) | 7 z 80 (9 %) | 1,953 % |
| 8 | 8,7 | 75 z 80 (94 %) | 49 z 80 (61 %) | 0,020 % |
| 10 | 10,4 | 80 z 80 (100 %) | 80 z 80 (100 %) | 0,000 % |

- **Hledání spolehlivě najde shodu od 8 zasazených slov z 15** (94 % na prvním místě), u 10 vždy. Šest slov najde ve třetině případů, čtyři ne.
- **Skutečný list má 8 z 15 a vzácnost 0,03 %,** tedy to, co dává zasazených 8 (medián 0,020 %). Kdyby sloupec opravdu šel po prstenci jen z poloviny, vypadalo by to takhle. Stejně tak to ale vypadá u jednoho náhodného listu z třiadvaceti.

**Co dělá s přesností menší počet přeházení.** Původní hledání dává každému porovnání 400 přeházení. Tady porovnání končí, jakmile 4 přeházení dosáhla jeho počtu do 2048 přeházení; ostatní jdou do 20 480, nebo do 12 takových. Běžné porovnání má proto podíl hrubý (čtyři případy z několika desítek, chyba kolem poloviny hodnoty; medián v tabulce je jen řádový). Vzácné porovnání je naopak spočítané jemněji než původně: jestli je pod laťkou, se rozhoduje stejně jako s 20 480 pevnými přeházeními (nejvýš 6 případů). Z porovnání, která jsou opravdu tak vzácná, se předčasně ukončí pod 1 %. U hlavního čísla proto převažuje chyba z počtu listů (13 z 300), ne z přeházení.

## Co kalibrace nezachytí

**Dělá nález věrohodnější:**

- **Oba sloupce ukazují na týž prstenec a směr.** Náhodou v 6,7 % listů. Kalibrace počítá jen jedno nejvzácnější porovnání, tohle do ní nevstupuje. Váhu tomu ubírá nález 4: znak při tom neleží u svého slova.
- **Zásah je ve sloupci slov, ne v řádcích.** Kdo by předem řekl „sloupec slov proti kolu“ (hypotéza RemoteFox na stránce analýzy mluví o slovech nalevo), má rodinu 56 porovnání a náhodu 0,3 až 0,5 %. Zadání hledání ale bylo „všechno do polí“, takže poctivá rodina je celá a číslo je 4,3 %.
- **Pergamen a znaky 169 a 172** říkají, že list s kolem souvisí. To je důvod, proč se hledalo, ne doklad tohohle zarovnání.

**Dělá ho míň věrohodným:**

- **Čtení háčků** (nález 1). Kalibrace bere čtení jako dané; při jednom čtení obou položek nález mizí.
- **`saiin` na jediném `aiin` úseku** je jedna z osmi shod a v čísle už je; při daném zarovnání padne slovo na určitou položku v 1 případě z 15. `saiin` je navíc běžné slovo (mimo f66r 126krát, `aiin` 503krát), ne zvláštnost tohoto listu.
- **Dvě šance na slovo bez pravidla** (nález 3) a **zkoušky mimo skript** (nález 7).
- **Směr.** Sloupec jde proti směru psaní prstence a první slovo leží nejdál od jeho začátku; úsek začíná na třetí položce, ne na první. Nic z toho hledání nepředpovědělo.

## Meze

- Jeden list a jedno kolo; opakovat to není na čem. Nejblíž je sloupec na f49v: stejné hledání proti kolu, s mírou a směrem řečenými předem.
- Náhodné listy mají znaky ze zásoby, kde převažuje `s`, `y`, `r`, `o`, `l`; sloupec f66r je pestřejší (`f`, `x`, `t`, znaky psané číslem). Řádky jsou z textu jiných rukou.
- 300 listů dává interval 2,5 až 7,3 %; užší by chtěl víc běhů, ne víc přeházení.
- Zasazená shoda je zasazena pravidlem hledání samým („sedí“), bez chyb opisu; skutečný vztah jiného druhu (třeba slovo složené ze dvou položek) by hledání nevidělo.
- Kontrola kruhy jiných stránek stojí na 23 stránkách a na pravidle slovo proti slovu; o řadě jednotlivých znaků neříká nic.
- Tvar háčků jsem posuzovala z výřezů na obrázku, ne měřením.

**Soubory:** `scripts/archive/analysis/f66r_match_calibration.py`, `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`
