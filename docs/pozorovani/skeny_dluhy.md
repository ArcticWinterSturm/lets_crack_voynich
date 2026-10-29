# Dluhy na skenech: f49v a f66r v plném rozlišení, stupnice v kresbách

*Pozorování, 2. až 3. 10. 2026. Zadání RemoteFox: sehnat lepší skeny f49v a f66r, rozhodnout na nich tři otevřené otázky z `docs/pozorovani/cisla.md` a `docs/pozorovani/rada_znacek.md`, a spočítat značky ve „stupnicích“ uvnitř kreseb, které `docs/pozorovani/okraje_skenu.md` jen popsal. Je to popis toho, co je vidět, ne výklad.*

## Shrnutí

- **Sken f49v existuje ve dvojnásobném rozlišení** (2935 × 3769 bodů místo 1500 × 1926) a je stažený v `data/scans/f49v_full.jpg`. Znak ve sloupci má teď 20 až 45 bodů místo deseti. Pro f66r služba víc nedá: 2793 × 3707 jsme už měli.
- **Rozhodnuto: `e` ze sloupce f49v není znak z 16. místa [řady](rada_znacek.md) na f57v.** Ve třech čitelných výskytech je to malé kulaté `c` bez dlouhého rovného horního tahu. Čtvrtý výskyt (řádek 5) je drobná značka poloviční velikosti a poznat nejde.
- **Rozhodnuto: oblouček ze sloupce f49v nemá v řadě na f57v partnera.** Tři výskyty jsou navíc tři různé tvary (čistý oblouk, oblouk se zoubkem jako trojka, skoro zavřený kroužek).
- **Rozhodnuto zčásti: číslice 1 až 5 na f49v mají tvary foliace, ne tvary značek složek.** Čtyřka je vzpřímená a otevřená, pětka je vlnovka s praporkem, trojka má rovný vršek, dvojka je ležaté „z“. Přesně tak vypadají číslice v číslech listů. Značky složek na týchž listech píší čtyřku smyčkou a pětku jako háček, tedy starším způsobem. Odstín je hnědý jako u sloupce, tah je o něco tenčí. Další číslice na okraji nejsou.
- **Potvrzeno: přiřazení slov ke znakům na f66r.** Dvanáct slov z patnácti sedí jednoznačně, tři jsou na hraně mezi dvěma znaky (`saiin`, `qolsa`, `raral`). Konstanta `PLACE` zůstává, jak byla. [Čísla testu se nemění](rada_znacek.md#sloupec-slov-na-f66r) ani při žádné ze sousedních variant: 4 z 15, při novém rozdání 1,7, stejně nebo víc ve 3 %.
- **Stupnice v kresbách spočítané.** f67r2: 12 dlouhých „hřebenů“ a nejméně 23 krátkých skupin po 2 až 4 čárkách, počty nerostou a neopakují se pravidelně. f67v: 24 viditelných rámečků, v každém čtyři značky do kříže, žádná písmena. [Rozety](../popisky/fRos.md): malý kruh má 8 skupin po třech čárkách, řada kroužků na stopkách má 8 až 9 kroužků (ne 6). f70r1: 9 kroužků. f69r: 6 znaků v 6 polích a navíc pruh se šesti skupinami čárek, který dosud nikdo nepopsal.
- **Nerozhodnuto:** kdo a kdy psal číslice na f49v (tvar ukazuje na ruku foliace, inkoust ne); počty zoubků v hřebenech f67r2 jsou s nejistotou o jeden; úsek 250° až 283° prstence f67r2 je nečitelný; dva rámečky f67v jsou schované v přehybu.

## A. Lepší skeny

Služba Yale (IIIF Image API, adresa manifestu je v `scripts/glyphs/fetch_scans.py`) vrací pro každý list soubor `info.json` s rozměry.

| list | číslo obrázku ve službě | největší rozměr ve službě | co bylo v projektu | co je teď |
|---|---|---|---|---|
| f49v | 1006171 | 2935 × 3769 | 1500 × 1926 (`data/scans/f49v.jpg`) | 2935 × 3769 (`data/scans/f49v_full.jpg`) |
| f66r | 1006192 | 2793 × 3707 | 2793 × 3707 (`data/scans/f66r.jpg`) | totéž, kopie v `data/scans/f66r_full.jpg` |

- f49v byla v projektu v polovičním rozlišení. Proč, nevím; `fetch_all.py` žádá `full/full`, a ten dnes vrátil 2935 × 3769. Stejně malých (šířka 1500) je v `data/scans/` většina herbáře, takže stejný dluh nejspíš platí pro další listy.
- f66r je bajt po bajtu stejný soubor jako dřív. Větší služba nenabízí (nejvyšší stupeň v `info.json` je 2793 × 3707).
- Staženo po jednom požadavku s pauzou 4 sekundy: manifest, dvakrát `info.json`, dva obrázky.

![f49v, sloupec před řádky v plném rozlišení; vlevo řádky 1 až 13 s číslicemi, vpravo řádky 14 až 26](../../images/znacky/f49v_sloupec_plne_rozliseni.jpg)

## B. Tři otázky

### B1. f49v: `e` a oblouček proti řadě na f57v

Všechny výřezy jsou ve stejném měřítku (bod skenu f49v a bod skenu f57v jsou zvětšené stejně, obě stránky mají skoro stejnou šířku v bodech).

![Nahoře e ze sloupce f49v v řádcích 5, 13, 20 a 24; uprostřed 16. místo řady na f57v ve čtyřech opakováních; dole 22. znak sloupce na f66r](../../images/znacky/f49v_e_proti_f57v.jpg)

Znak na 16. místě řady f57v je háček dolů vlevo, ze kterého vede dlouhý rovný tah doprava. Je asi 45 bodů široký a 25 vysoký, tedy skoro dvakrát širší než vyšší. V prvním opakování je tah oddělený od háčku. Na f66r je to přesně týž tvar.

| výskyt na f49v | co je vidět | týž tvar jako 16. místo f57v? |
|---|---|---|
| řádek 5 | drobná značka, asi 12 bodů, poloviční proti ostatním; háček s krátkým zobáčkem | **nejde poznat**; dlouhý tah tam není |
| řádek 13 | kulaté `c`, asi 18 bodů široké a 22 vysoké, bez horního tahu | **ne** |
| řádek 20 | kulaté `c` s vrškem zahnutým dovnitř | **ne** |
| řádek 24 (zbytek na konci sloupce) | úzké vysoké `c`, skoro závorka; nad ním tečka | **ne** |

Znak ve sloupci f49v je obyčejné `e` textu, jen stojí samo. Znak řady f57v je jiný znak. Dosavadní „nejde poznat, spíš ne“ se mění na „ne“.

![Nahoře oblouček ze sloupce f49v v řádcích 6, 14 a 21; pod ním místa 4, 12, 13, 17, 14, 15, 1 a 16 řady na f57v](../../images/znacky/f49v_obloucek_proti_f57v.jpg)

| výskyt na f49v | co je vidět | týž tvar jako některý znak řady f57v? |
|---|---|---|
| řádek 6 | čistý srpek otevřený doleva, jako pravá závorka | **ne**; žádné místo řady není samotný oblouk |
| řádek 14 | oblouk otevřený doleva se zoubkem uprostřed, tvar malé trojky | **ne** |
| řádek 21 | skoro zavřený kroužek s mezerou vlevo dole, větší a tlustší než `o` ve sloupci | **ne**; nejblíž je kroužku z 1. místa, ale není zavřený |

- Nejbližší tvary řady jsou horní oblouky „otazníku“ (4. místo) a „dvojky“ (12. místo), ale oba mají dole patku nebo čárku, kterou oblouček nemá.
- Tři výskyty obloučku nejsou jeden tvar. Že jde o týž znak, plyne jen z jeho místa v opakované šestici, ne z toho, jak vypadá.

Pro úplnost celá řada sedmnácti ve čtyřech opakováních:

![f57v, druhý prstenec: 17 míst řady ve čtyřech opakováních, každý znak postavený svisle](../../images/znacky/f57v_rada_17x4.jpg)

### B2. f49v: číslice 1 až 5

![Nahoře číslice z okraje f49v; uprostřed čísla listů (foliace) na f15r, f23r, f34r, f45r a f54r; dole značky složek 1 až 5 na f8v, f16v, f24v, f32v a f40v](../../images/znacky/f49v_cislice_proti_foliaci.jpg)

**Tvary.**

| číslice | na okraji f49v | ve foliaci | ve značkách složek |
|---|---|---|---|
| 1 | krátký tlustý svislý tah, tmavší než ostatní, v narůžovělé skvrně | svislý tah s patkou | slovem (`pm9`) |
| 2 | ležaté „z“: rovný vršek, šikmý tah, rovná základna | stejné ležaté „z“ | kulatá dvojka se smyčkou |
| 3 | rovný vršek, pod ním vlnovka | stejné: rovný vršek a vlnovka | dva oblouky nad sebou |
| 4 | vzpřímená, otevřená, jako dnešní | stejná vzpřímená | smyčka (starý tvar, podobný „8“ s nožkami) |
| 5 | vlnovka jako „S“ s praporkem doprava | stejná vlnovka s praporkem | háček podobný „y“ nebo „7“ |

- Číslice na okraji mají ve všech čtyřech srovnatelných případech tvar foliace a ve dvou případech (4 a 5) se zřetelně liší od tvarů ve značkách složek. Značky složek píší čtyřku smyčkou a pětku háčkem, tedy způsobem 15. století. Vzpřímená čtyřka a pětka jako „S“ s praporkem jsou tvary pozdější, od konce 15. století dál.
- To je srovnání uvnitř rukopisu, ne datování. Říká jen, že číslice na okraji f49v patří tvarem k foliaci, ne ke značkám složek.

**Hrot a odstín.** Měřeno na nejtmavších bodech tahu proti pergamenu kolem (`f49v_full.jpg`):

| co | šířka tahu (body) | o kolik je tah tmavší než pergamen | nahnědlost tahu proti pergamenu (červená minus modrá) |
|---|---|---|---|
| číslice 1 až 5 | 2,6 až 3,7; střed 2,9 | 62 až 83 | 3 až 12 |
| znaky sloupce vedle nich (řádky 2 až 4) | 3,4 až 4,5 | 57 až 99 | 10 až 16 |
| text vedle (řádky 2 až 4) | 3,5 až 4,5 | 73 až 88 | 13 až 16 |

- Tah číslic je asi o čtvrtinu tenčí a o něco méně hnědý než tah sloupce a textu. Rozdíl je malý, na hranici toho, co sken unese.
- Jednička je jiná než ostatní čtyři: tmavší, skoro šedočerná, a stojí v narůžovělé skvrně. Číslice 2 až 5 jsou bledě hnědé.
- Inkoust foliace je na skenech tmavý, šedohnědý. Číslice 2 až 5 na okraji jsou bledší než foliace. Tvar tedy mluví pro ruku foliace, odstín to nepotvrzuje.

**Další číslice níž na okraji: nejsou.** Okraj vlevo od sloupce jsem prošel v celé výšce stránky ve výřezech s vyrovnaným pozadím a silným kontrastem. U druhé a třetí šestice číslice nejsou. Vlevo od řádku 19 jsou tři tmavé tečky vedle sebe, u řádku 14 jedna tečka; tvar číslice nemá žádná. Vpravo od čtyřky je bledý šmouh, snad otisk.

![f49v, okraj u řádků 1 až 7: vlevo sken, vpravo totéž s vyrovnaným pozadím](../../images/znacky/f49v_okraj_kontrast_0.jpg)

![f49v, okraj u řádků 14 až 22; u řádku 19 tři tečky](../../images/znacky/f49v_okraj_kontrast_1.jpg)

![f49v, okraj u řádků 22 až 26 a pod textem](../../images/znacky/f49v_okraj_kontrast_2.jpg)

### B3. f66r: slova proti znakům a řádkům

Tabulka je v `data/f66r_sloupce.tsv`: 15 slov, 34 znaků a 32 řádků, u každého svislá souřadnice středu v bodech skenu, horní a dolní okraj, u slov nejbližší a druhý nejbližší znak se vzdáleností. Střed slova je střed pásu malých písmen (bez horních a dolních dotahů), střed znaku je střed jeho inkoustu, u řádku je `y_dolni` účaří. Polohy jsem nejdřív odečetl od oka a pak přeměřil výpočtem; liší se nejvýš o 8 bodů.

![f66r, levý okraj ve dvou půlkách: červeně středy slov, modře středy znaků s pořadím, zeleně účaří řádků textu](../../images/znacky/f66r_sloupce_polohy.jpg)

| slovo | střed (y) | nejbližší znak | vzdálenost | druhý nejbližší | vzdálenost | dosavadní přiřazení | verdikt |
|---|---|---|---|---|---|---|---|
| `rary` | 349 | 1 (`y`) | 24 | 2 | 83 | 1 | sedí |
| `sals` | 497 | 3 (`s`) | 7 | 4 | 54 | 3 | sedí |
| `qor` | 637 | 5 (`y`) | 11 | 6 | 40 | 5 | sedí |
| `dary` | 797 | 8 (`f`) | 17 | 7 | 55 | 8 | sedí |
| `ykeol` | 936 | 10 (`x`) | 21 | 11 | 51 | 10 | sedí |
| `saly` | 1117 | 13 (`sh`) | 14 | 12 | 51 | 13 | sedí |
| `salf` | 1284 | 15 (`f`) | 21 | 14 | 52 | 15 | sedí |
| `fary` | 1453 | 17 (`y`) | 13 | 16 | 73 | 17 | sedí |
| `qotesy` | 1630 | 19 (`d`) | 21 | 20 | 46 | 19 | sedí |
| `ykaly` | 1792 | 22 (`c`) | 11 | 21 | 60 | 22 | sedí |
| `doly` | 1960 | 24 (`x`) | 18 | 25 | 40 | 24 | sedí |
| `saiin` | 2093 | 26 (`o`) | 23 | 27 | 36 | 26 | sedí, ale těsně |
| `qokal` | 2245 | 29 (`r`) | 10 | 30 | 60 | 29 | sedí |
| `qolsa` | 2406 | 31 (`o`) | 20 | 32 | 27 | 31 | na hraně mezi 31 a 32 |
| `raral` | 2559 | 34 (`d`) | 21 | 33 | 47 | mezi 33 a 34 | na hraně; středem blíž 34, účařím blíž 33 |

- Řádek textu je vysoký 60 až 75 bodů, takže vzdálenost do 25 bodů znamená „ve výšce toho znaku“ a vzdálenost kolem 50 znamená „o půl řádku vedle“.
- **Dvanáct slov sedí jednoznačně** (druhý nejbližší znak je aspoň dvakrát dál).
- **`saiin`** stojí mezi 26. a 27. znakem, blíž 26.
- **`qolsa`** stojí skoro přesně mezi 31. a 32. znakem (20 a 27 bodů).
- **`raral`** stojí u dolního konce vysokého znaku `p` (33.) a u horního konce `d` (34.). Měřeno středy je blíž 34., měřeno účařím (dolní konec nohy `p` je na 2545, účaří slova 2573, účaří `d` 2620) je blíž 33. „Mezi 33. a 34.“ tedy platí.
- Rozestupy slov ve znacích zůstávají 2, 2, 3, 2, 3, 2, 2, 2, 3, 2, 2, 3, 2, 2.

**Konstanta `PLACE` v `scripts/archive/analysis/glossary_f66r.py` se nemění.** Tři hraniční slova jsem zkusil posunout na sousední znak v pracovní kopii skriptu (projektový skript jsem nespouštěl znovu, protože se v něm nic nezměnilo):

| přiřazení | slovo končí znakem u sebe | při novém rozdání | stejně nebo víc | končí tím znakem nebo znakem pod ním | při novém rozdání | stejně nebo víc |
|---|---|---|---|---|---|---|
| dosavadní | 4 z 15 | 1,66 | 3,3 % | 5 z 15 | 2,19 | 2,0 % |
| `raral` u 34. | 4 z 15 | 1,66 | 3,3 % | 5 z 15 | 2,19 | 2,0 % |
| `saiin` u 27. | 4 z 15 | 1,66 | 3,3 % | 5 z 15 | 2,39 | 4,2 % |
| `qolsa` u 32. | 4 z 15 | 1,66 | 3,3 % | 5 z 15 | 2,19 | 2,0 % |
| všechny tři posunuté | 4 z 15 | 1,66 | 3,3 % | 5 z 15 | 2,39 | 4,2 % |

Hlavní číslo (4 z 15, 1,7, 3 %) na nejistotě poloh nestojí: čtyři shody (`rary`·`y`, `sals`·`s`, `salf`·`f`, `fary`·`y`) jsou všechny u slov, která sedí jednoznačně.

**Znaky proti řádkům textu.** Řádků je 32. V horní polovině stojí znak u každého řádku (znaky 1 až 17 u řádků 1 až 17, s odchylkou do 33 bodů). Osmnáctý znak (`o`, 1537) nemá vlastní řádek: stojí ve výšce horní smyčky velkého prvního znaku odstavce, mezi řádky 17 a 18. Dole jsou znaky hustší než řádky a několik jich stojí mezi dvěma řádky:

| znak | střed (y) | nejbližší řádek | vzdálenost | co předpokládá skript (`LINE`) |
|---|---|---|---|---|
| 26 (`o`) | 2067 | 24 | 32 | 25 |
| 27 (`@195;`) | 2129 | 25 | 16 | 25 |
| 29 (`r`) | 2235 | 26 | 36 (k řádku 27 je to 37) | 27 |
| 32 (`x`) | 2433 | 29 | 17 | 30 |
| 33 (`p`) | 2509 | 31 | 35 (k řádku 30 je to 33) | 31 |

Tabulka `LINE` ve skriptu se tedy u znaků 26 a 32 liší od měření o jeden řádek. Neměnil jsem ji (zadání dovoluje jen `PLACE`). Na testy „slovo stojí v řádku ve své výšce“ to má vliv jen u slov `saiin` a `qolsa`; výsledek těch testů byl nula z patnácti.

## C. Stupnice v kresbách

Úhly u prstenců se měří od svislice ve směru hodin, jako v `docs/pozorovani/f57v_kotouc.md`.

### f67r2: vnější prstenec

![f67r2, vnější prstenec narovnaný do šesti pásů po 60°; červená čísla jsou úhly](../../images/znacky/f67r2_prstenec_narovnany.jpg)

Popis v `okraje_skenu.md` byl nepřesný. Čárky nestojí v jednom prstenci střídavě s [červenými slovy](../popisky/f67r2.md); červená slova tvoří vlastní prstenec uvnitř a pás se značkami běží souvisle vně. V pásu jsou čtyři druhy prvků:

- **krátká skupina:** vodorovná čárka, přes ni 2 až 4 svislé čárky;
- **hřeben:** dlouhý blok, na obou koncích 2 až 5 svislých čárek, mezi nimi dvě řady drobných šikmých zoubků nebo kroužků nad sebou;
- **dvojtečka:** dvě tečky nebo dva kroužky nad sebou;
- **žlutý úsek:** kus pásu vyplněný žlutou barvou.

Řada po obvodu (K s číslem je krátká skupina a počet svislých čárek, H s číslem je hřeben a počet zoubků v horní řadě, `:` dvojtečka, Ž žlutý úsek):

| úhel | prvky |
|---|---|
| 350° až 60° | K2, H8, Ž, K3, `:`, K4, Ž, H6, H6 (kroužky), Ž |
| 60° až 120° | H7, `:`, K2, H6 (kroužky, bledý), `:`, K2 nebo K3, Ž, H8 |
| 120° až 180° | K3, `:`, K3, `:`, Ž, H8, H se 4 páry teček, K2, Ž, H8 |
| 180° až 250° | K2, Ž, K3, `:`, K2, Ž, K2, `:`, K2, Ž, K3, `:`, K2, Ž, K2, `:`, K1 nebo K2, Ž, K?, K3, K2 nebo K3 |
| 250° až 283° | nečitelné (skvrna a zlom pergamenu) |
| 283° až 350° | K3, `:`, K2, H7, K3, `:`, H5 nebo H6 (kroužky), H7, Ž |

- **Hřebenů je 12** a všechny stojí v horní a pravé části kruhu (300° přes 0° do 177°). Zoubků mají postupně 7, 5 až 6, 7, 8, 6, 6, 7, 6, 8, 8, 4 a 8. Tři hřebeny mají místo zoubků kroužky. Počty se neopakují pravidelně a nerostou.
- **Krátkých skupin je čitelných 23**, v nečitelném úseku je místo na dalších pět nebo šest. Mají 2, 3 nebo 4 svislé čárky: dvojka nejméně 10krát, trojka nejméně 8krát, čtyřka jednou, čtyři skupiny nerozhodnu. Pětka ani šestka se nevyskytuje.
- **Dvojteček je čitelných 11.**
- **Dolní levá část (180° až 250°) je pravidelná:** krátká skupina, žlutý úsek, krátká skupina, dvojtečka, a tak dál, s krokem asi 5,8° na skupinu. Tady hřebeny nejsou vůbec.
- Dvanáct hřebenů a dvanáct červených slov je stejný počet, ale nestojí proti sobě: slova jsou rozložená po celém obvodu, hřebeny jen po dvou třetinách.
- Z čísel 4, 5, 6, 12, 17: dvanáct je počet hřebenů; čtyřka a šestka se objevují jen jako jednotlivé počty čárek nebo zoubků, sedmnáctka nikde.

### f67v: rámečky ve vnějším prstenci

![f67v, vnější prstenec narovnaný do šesti pásů po 60°](../../images/znacky/f67v_prstenec_narovnany.jpg)

- Prstenec se skládá z jednotek **rámeček, slovo, rámeček**, mezi jednotkami je mezera. Každé slovo má tedy rámeček před sebou i za sebou.
- **Viditelných jednotek je 12, rámečků 24.** Mezi 71° a 113° je prstenec schovaný v přehybu listu; podle rozteče (jednotka zabírá asi 20,5°) se tam vejdou ještě dvě jednotky, tedy celkem nejspíš 14 jednotek a 28 rámečků. Mezi 248° a 305° prstenec není vůbec, kruh je tam otevřený.

![f67v, všech 24 viditelných rámečků zvětšených, s úhlem začátku](../../images/znacky/f67v_ramecky_24.jpg)

**Co je v rámečcích.** Nejsou to znaky ve dvou řadách. V každém rámečku stojí **čtyři značky do kříže**: jedna u horní strany, jedna u levé, jedna u pravé a jedna u dolní, všechny míří dovnitř, střed je prázdný.

| rámečky | podoba značek | počet značek |
|---|---|---|
| 1 až 10 (306° až 46°) | malé smyčky na stopce: vlevo jako „p“, vpravo jako „q“, nahoře visící „u“, dole „n“ | 4 v každém |
| 11 (49,5°) | čárky; pravá je zdvojená | 5 |
| 12 až 20 (67° až 200°) | krátké rovné čárky | 4 v každém |
| 21 (204,5°) | čárky; dolní zdvojená | 5 |
| 22 (220,5°) | čárky; pravá i dolní zdvojená | 6 |
| 23 (227,5°) | čárky; dolní zdvojená | 5 |
| 24 (243°) | čárky; dolní okraj uříznutý | 3 viditelné |

- Řada počtů po obvodu: 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 4, (přehyb), 4, 4, 4, 4, 4, 4, 4, 4, 5, 6, 5, 3+. Počet je stálý, čtyři; odchylky jsou zdvojené čárky ve čtyřech rámečcích.
- **Proti [řadě sedmnácti](rada_znacek.md) z f57v: nic společného.** Značky v rámečcích nejsou písmena. Smyčky v prvních deseti rámečcích připomínají `o` nebo `y` jen tím, že mají očko; v dalších čtrnácti je táž figura nakreslená čtyřmi čárkami. Je to opakovaný obrázek (čtverec se čtyřmi výstupky dovnitř), ne zápis.

### Rozety, levá dolní čtvrtina: malý kruh

![Rozety, malý kruh s dvojitým obvodem](../../images/znacky/fRos_kruh_s_dilky_zvetseny.jpg)

- Mezi dvěma kružnicemi obvodu je **8 skupin** po 45°: nahoře, vpravo nahoře, vpravo, vpravo dole, dole, vlevo dole, vlevo, vlevo nahoře.
- Řada počtů od horní skupiny ve směru hodin: **3, 3, 3, 3 nebo 4, 3, 3, 3, 3.** Skupina vpravo dole je slitá a čtvrtou čárku nevyloučím. Celkem 24, nebo 25 čárek.
- Uvnitř je značka ze dvou tahů do pravého úhlu se smyčkou nahoře a kroužkem na konci vodorovného tahu. Kolem kruhu stojí [krátká slova](../popisky/fRos.md).

### Rozety, pravý horní roh: řada kroužků na stopkách

![Rozety, řada kroužků na stopkách](../../images/znacky/fRos_rada_krouzku_zvetsena.jpg)

- Kroužků je **8 jistých a devátý nejistý** (první zleva je spíš malý rámeček než kroužek). Dřívější údaj 6 neplatí. Nad posledním kroužkem vpravo je ještě tečka.
- Každý kroužek visí pod dvojicí obloučků. Řada jde po oblouku zleva dole doprava nahoru. Druhá řada bez kroužků je řada obloučků nad nimi.

### f70r1: řada kroužků na začátku vnějšího prstence

![f70r1, řada kroužků na začátku vnějšího prstence](../../images/znacky/f70r_rada_krouzku_zvetsena.jpg)

- **9 kroužků** těsně za sebou, první dva jsou spojené. Před nimi dvě nebo tři tečky, za nimi jeden znak, krátké slovo a řídká řada asi deseti teček.

### f69r: znaky mezi cípy hvězdy a pruh s čárkami

![f69r, střed kruhu s šesticípou hvězdou](../../images/znacky/f69r_stred_zvetseny.jpg)

- Hvězda má 6 cípů a mezi nimi 6 polí; v každém poli stojí jedna značka: vlevo nahoře `y`, nahoře `d`, vpravo nahoře `o`, vpravo malý znak se smyčkou a ocáskem, dole znak podobný `s`, vlevo dole dvojznak (přepis `ed`). Počet 6, žádný se neopakuje.
- Každý cíp hvězdy končí úsekem ze **3 tmavých dílků** (u horního cípu možná 4). Řada: 3 nebo 4, 3, 3, 3, 3, 3.

![f69r, pruh se skupinami čárek v jednom poli kruhu, otočený do vodorovné polohy; střed kruhu je vlevo](../../images/znacky/f69r_pruh_s_carkami.jpg)

- **Nový nález:** v jednom z polí mezi paprsky (vpravo nahoře od středu) není slovo, ale úzký pruh rozdělený na **6 skupin svislých čárek oddělených jednotlivými tečkami**. Od středu ven mají skupiny asi 3, 3 až 4, 4, 5, 5 a 4 čárky (poslední je vybledlá). Pruh se ven rozšiřuje a čárek přibývá s šířkou. V `okraje_skenu.md` tenhle pruh není.

### Souhrn počtů

| místo | co se počítá | řada počtů | stálé, roste, opakuje se? |
|---|---|---|---|
| f67r2, hřebeny | zoubky v hřebenu | 7, 5 až 6, 7, 8, 6, 6, 7, 6, 8, 8, 4, 8 | 12 hřebenů; počty kolísají mezi 6 a 8 |
| f67r2, krátké skupiny | svislé čárky | 2 a 3, jednou 4 | střídají se bez pravidla |
| f67v | značky v rámečku | 4, výjimečně 5 nebo 6 | stálé |
| rozety, malý kruh | čárky ve skupině | 3, 3, 3, 3 nebo 4, 3, 3, 3, 3 | stálé; 8 skupin |
| rozety, kroužky na stopkách | kroužky | 8 nebo 9 | jedna řada |
| f70r1 | kroužky | 9 | jedna řada |
| f69r, pole hvězdy | znaky | 6 | jedna řada, každý jiný |
| f69r, cípy hvězdy | dílky | 3 (jednou možná 4) | stálé |
| f69r, pruh | čárky ve skupině | 3, 3 až 4, 4, 5, 5, 4 | 6 skupin; roste s šířkou pruhu |

Čísla, na která se zadání ptá: **4** je počet značek v každém rámečku f67v. **6** je počet polí a znaků na f69r a počet skupin v pruhu tamtéž. **12** je počet hřebenů na f67r2 (a červených slov) a počet viditelných jednotek na f67v. **5** se objevuje jen jako jednotlivý počet čárek. **17** se neobjevuje nikde. Žádná řada počtů neroste po jedné jako počítadlo.

## Čím si nejsem jistý

- **Zoubky v hřebenech f67r2.** Zoubek má 3 až 4 body a dvě řady se slévají. Počty beru s nejistotou o jeden, u dvou bledých hřebenů (82° až 95° a 320° až 330°) o dva. Počet hřebenů (12) a to, že v úseku 180° až 250° žádný není, je jisté.
- **Úsek 250° až 283° na f67r2** nečtu. Jestli tam je třináctý hřeben, nevím; podle okolí tam čekám krátké skupiny.
- **Počty čárek v krátkých skupinách f67r2.** U některých nerozhodnu, jestli první svislý tah patří ke skupině, nebo je to konec vodorovné čárky. Dvojka proti trojce je proto u čtyř až pěti skupin nejistá.
- **Přehyb na f67v.** Dvě jednotky pod přehybem jsou odhad z rozteče, ne pozorování.
- **Stáří číslic na f49v.** Tvar říká „jako foliace“, odstín je bledší než foliace a blíž sloupci. Foliaci jsem srovnával jen na pěti listech a ve skenech polovičního rozlišení. Datování tvarů číslic (kdy se která podoba čtyřky a pětky používala) uvádím z obecné znalosti, neověřoval jsem ho v literatuře.
- **`e` v řádku 5 na f49v.** Je poloviční proti ostatním a tvar se nedá přečíst ani v plném rozlišení. Může to být nedopsaný nebo setřený znak.
- **Kopie f49v v polovičním rozlišení.** Nevím, proč ji projekt měl malou. Jestli se ve stejném stavu nacházejí další listy herbáře (šířka 1500), tvrzení dřívějších dokumentů o tom, co „na skenu nejde poznat“, se u nich mohou změnit.
- **Tabulka `LINE` ve `scripts/archive/analysis/glossary_f66r.py`** se u znaků 26 a 32 liší od měření o jeden řádek. Na hlavní výsledek to vliv nemá, ale tabulka by se měla opravit podle `data/f66r_sloupce.tsv`.
- **Pruh na f69r.** Počty čárek ve skupinách jsou s nejistotou o jednu, vnitřní konec pruhu u středu je slitý.
