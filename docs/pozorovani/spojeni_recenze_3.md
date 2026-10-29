# Třetí nezávislá recenze: zápisy I82 až I84 (8. 10. 2026, 8:12 až 8:35)

Zadání: hledat, co je špatně, hlavně u I84. Četla jsem řádky I82 až I84 v `docs/FAKTA.md`, jejich zápisy ve `remotefox_analyza_kola_pokusy.md`, odrážky v `ZMENY.md` a `EXPERIMENTY.md`, na stránce `remotefox_analyza_spojeni_dokumentu.md` souhrn „Kde to stojí (8. 10. ráno)“, řádek 22 tabulky teorií a oddíl „Teorie 22“, tři skripty a jejich výpisy, a výpis `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt` (podoba z 8:23). Do skriptů, výpisů ani dokumentů jsem nesáhla; tenhle soubor je jediný, který jsem zapsala.

**Čísla řádků platí pro commit `8f48e93`.** Vlastní kontrolní počty (ad hoc, `/home/bystrousak/.claude/jobs/18963875/tmp/check3_*.py`; importují funkce skriptů, zdroj `f66r_counting.py` upravují jen v paměti) jsou označené **„vlastní počet“**. Co je jen ze čtení kódu a výpisu, je označené **„čtením“**.

## Krátce

- **I84 drží s výhradou.** Číslo je spočítané správně (reprodukovala jsem 0,757 proti 0,634) a nula je férová: přesná délka, slova jen z popisků, stejný první nebo poslední glyf ani slova se stejnou dvojicí `ar`/`al`/`ol` ho řádově nezmění. Kolo f57v je první z 26 kruhových textů.
- **Není to ale nový výsledek vedle teorie 18 a není to „slovník“.** Celý přebytek nesou tři slova psaná přesně (`saiin`, `saly`, `dary`; teorie 18, I77) a jejich čtyři sourozenci o glyf vedle. Osm slov mimo obě rodiny a `saiin` leží na nule: 0,669 proti 0,640 (25 %).
- **`dar` `y` „pozpátku“ není čtení proti směru zápisu.** Skript obrací pořadí položek, každou ale čte po směru. Na kole stojí `y` `dar`: po směru `ydar`, proti směru `rady`. Bez téhle volby vyjde 0,8 % (jen po směru) nebo 0,3 % (po směru a skutečně pozpátku), s nulou z popisků 3,2 a 1,3 %.
- **„Žádný z 3 000“ je přestřelené o řád.** Stavba rodin v tažených sloupcích je naprogramovaná správně, ale odvozená slova jsou v knize řidčeji než skutečná (1,36 ze 3 proti 2 ze 3). Při férovějších stavbách 0,07 až 0,33 %. Počítáno po jednotkách (dvě rodiny, devět slov): tři s přesnou shodou má 0,6 % tažených sloupců, jen po směru dvě a 6 %.
- **Síla I84 je tedy mezi 1 : 15 a 1 : 170, ne 1 : 5 000,** a test byl postavený po tom, co byly všechny tři shody vidět.
- **I83:** nula rozdává počty mezi výskyty znaků, ne mezi znaky; při dvou jiných nulách vyjde po všech mírách 0,6 a 4,2 % (zápis 3,6 %), „stopa na hraně“ sedí. Tři jmenované dvojice ale stojí na obou spojených položkách konce prstence; s jedinou z nich 37 %.
- **I82:** chybu jsem nenašla; jen čtením.

## Nálezy od nejzávažnějšího

### 1. I84 je teorie 18 měřená měkčí mírou; „slovník téhož druhu“ čísla nenesou (vážný)

**Co je špatně.** Zápis, souhrn i `ZMENY.md` čtou výsledek jako „sloupec je slovník téhož druhu jako kolo“ (`remotefox_analyza_kola_pokusy.md:2512`, `ZMENY.md:13`, stránka `:9`, `:72`, `:254`). Průměr 0,757 ale stojí na sedmi slovech ze dvou rodin a na `saiin`; ostatních osm slov kolu blíž není.

**Důkaz (vlastní počet,** `check3_b.py`, `check3_d.py`; nula skriptu, 20 000 tažených sloupců**).**

| co se bere | sloupec | tažené | tolik nebo víc |
|---|---|---|---|
| všech 15 slov (reprodukce) | 0,757 | 0,634 | 0,02 % |
| 8 slov mimo obě rodiny a `saiin` (`qor`, `ykeol`, `qotesy`, `ykaly`, `doly`, `qokal`, `qolsa`, `raral`) | 0,669 | 0,640 | 25,2 % |
| týchž 8 proti slovům z popisků | 0,669 | 0,666 | 48,5 % |
| týchž 8 proti slovům se stejnou dvojicí `ar`/`al`/`ol`/`or` | 0,669 | 0,676 | 57,7 % |
| všech 15 proti slovům se stejnou dvojicí | 0,757 | 0,677 | 0,28 % |

- **Druh slova vysvětlí třetinu přebytku** (čekání stoupne z 0,634 na 0,677, tedy o 0,043 z 0,123). Zbylé dvě třetiny jsou dva běhy (`sa` `l` `y`, `dar` `y`) a jejich sourozenci.
- **„Jedno slovo z každé rodiny“ rodiny nevyřazuje.** Ponechaná `rary` a `sals` mají 0,75 právě díky `dary` a `sal` (`data/results/2026-10-08_f66r_words_from_wheel/f66r_words_from_wheel_run.txt:5`, `:6`). Věta „to je k listu přísné“ (`remotefox_analyza_kola_pokusy.md:2506`) platí jen napůl.
- **Mezi patnácticemi popisků** leží těch osm slov 0,029 nad svými slovy k porovnání a stejně nebo výš je 33 patnáctic z 54; mezi 26 kruhovými texty je pro ně f57v čtvrté (za fRos, f69r, f71r).
- **Test vznikl po shodách.** Docstring to říká sám (`scripts/archive/analysis/f66r_words_from_wheel.py:38` a `:39`: „Seen beforehand“); tvary (běhy do čtyř, oba směry) jsou převzaté z teorie 18, která vznikla nad postřehem `sa l y`.

**Jak opravit.** Do skriptu a zápisu přidat řádek „osm slov mimo rodiny a `saiin`“ a nulu ze slov téhož druhu. Čtení přepsat: „tři slova sloupce jsou na kole psaná celá a dvě z nich mají ve sloupci po dvou sourozencích; ostatních osm slov kolu blíž není“. „Slovník téhož druhu“ vypustit, nebo říct, že druh nese třetinu a o slovech mimo rodiny neříká nic.

**Jak moc to mění závěr.** Hodně pro čtení, málo pro číslo. I84 není druhý, nezávislý doklad vedle I77; je to táž trojice shod. V souhrnu nemají stát vedle sebe jako dvě věci.

### 2. `dar` `y` „pozpátku“ je třetí způsob čtení, ne čtení proti směru zápisu (vážný)

**Co je špatně.** `forms_of` (`scripts/archive/analysis/f66r_words_from_wheel.py:186` až `:190`) bere položky běhu v obráceném pořadí a každou skládá z glyfů po směru. U samostatných značek je to totéž co čtení pozpátku; u `y` `dar` ne. Čtvrtý prstenec má `… s d y dar teodar …`: po směru `ydar`, proti směru `rady`. `dary` na kole není ani v jednom směru čtení. Dokumenty píšou „`dar` `y` pozpátku“ a „čteno pozpátku“ (`remotefox_analyza_kola_pokusy.md:2485`, stránka `:242`, `ZMENY.md:13`). Na `dary` visí i `rary` a `fary` (0,75 jen přes tenhle tvar).

**Důkaz (vlastní počet,** `check3_b.py`, `check3_j.py`**).**

| tvary kola | tvarů | sloupec | tažené | tolik nebo víc | proti slovům z popisků | jedno slovo z rodiny |
|---|---|---|---|---|---|---|
| jako skript | 704 | 0,757 | 0,634 | 0,02 % | 0,04 % | 2,93 % |
| jen po směru zápisu | 393 | 0,705 | 0,624 | 0,76 % | 3,18 % | 6,96 % |
| po směru a skutečně pozpátku (glyfy obrácené) | 752 | 0,723 | 0,633 | 0,30 % | 1,34 % | 2,47 % |
| jen celé položky, bez běhů | 69 | 0,612 | 0,596 | 32,3 % | 55,6 % | 26,8 % |
| bez běhů složených jen z položek do dvou glyfů | 567 | 0,674 | 0,618 | 4,58 % | 16,6 % | 14,0 % |
| po směru a bez takových běhů | 319 | 0,624 | 0,611 | 35,5 % | 61,2 % | 25,2 % |
| běhy nejvýš dvou položek | 271 | 0,723 | 0,623 | 0,11 % | 0,85 % | 6,05 % |

- **Různých tvarů je 704,** ne „kolem tisíce“ (`remotefox_analyza_kola_pokusy.md:2514`, `docs/FAKTA.md:315`).
- **Jen s celými položkami nezbyde nic;** stejně to má nová část výpisu hlavní relace (`data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt`: f57v 9. z 26, a kolo jen ze slov s běhy 0,019 nad, 29,72 %).
- **Výsledek tedy stojí na bězích samostatných značek** (`sa` `l` `y`, `d` `o` `l`, `o` `r`) **a na jednom běhu s prohozenými položkami.** To je postřeh RemoteFox doslova, ne víc.

**Jak opravit.** V zápisu a na stránce psát „`y` `dar`, položky v obráceném pořadí“. Do tabulky zápisu přidat řádky „jen po směru“ a „jen celé položky“. Hlavní číslo uvádět jako rozsah 0,02 až 0,8 % podle toho, jestli se prohozené položky berou.

**Jak moc to mění závěr.** Z 1 : 5 000 je 1 : 130 až 1 : 330 při obhajitelném čtení směru a 1 : 30 až 1 : 75 proti slovům z popisků.

### 3. „Žádný z 3 000“ s rodinami v tažených sloupcích je o řád přestřelené (střední)

**Co je špatně.** Kód (`scripts/archive/analysis/f66r_words_from_wheel.py:126` až `:137`) dělá, co zápis říká, a jeho číslo jsem reprodukovala (tažené 0,625, směrodatná odchylka 0,037, nejvyšší 0,748; z = 3,6). Sourozenci odvození záměnou glyfu jsou ale většinou neslova: z trojice jsou v knize průměrně 1,36 slova, ve sloupci 2 ze 3 (`dary` 21krát, `saly` 3krát). A kotva rodiny je tažená z třídy vzácnějšího `rary` a `sals`, ne častějšího `dary` a `saly`.

**Důkaz (vlastní počet,** `check3_d.py`, `check3_k.py`; 3 000 a 20 000 sloupců**).**

| stavba rodin v tažených sloupcích | tažené | tolik nebo víc | jen po směru |
|---|---|---|---|
| jako skript | 0,625 | 0 z 3 000 | 0,83 % |
| kotva tažená z třídy `dary` a `saly`, sourozenci odvození | 0,632 | 0,07 % | 1,33 % |
| jen kotvy, jejichž sourozenec na `d-` nebo `-y` v knize je (400 a 620 slov) | 0,637 | 0,07 % | 2,13 % |
| jako skript, slova z popisků | 0,648 | 0,07 % | 2,30 % |
| kotva z třídy `dary` a `saly`, slova z popisků | 0,656 | 0,33 % | 4,60 % |
| jako skript, slova se stejnou dvojicí `ar`/`al`/`ol`/`or` | 0,667 | 0,37 % | – |

- **Po jednotkách:** dvě rodiny a devět slov je jedenáct jednotek; přesnou shodu na kole mají tři. V tažených sloupcích s rodinami je to průměrně 0,48 a tři nebo víc má 0,58 % (z popisků 0,70 %). Jen po směru má list dvě a tolik má 6,4 %.
- **Rozdíl mezi 0,6 % a 0,02 %** je ozvěna: shoda, která padne do rodiny, se v průměru přes patnáct slov počítá dvaapůlkrát.

**Jak opravit.** Místo „žádný z 3 000“ psát „0,07 až 0,33 % podle stavby rodin“ a přidat počet jednotek s přesnou shodou. Věta „Rodiny to nevysvětlí“ (stránka `:252`) má znít „rodiny to vysvětlí z větší části: po jednotkách je to 1 : 170“.

**Jak moc to mění závěr.** Směr drží, síla klesá o řád až dva.

### 4. „Druhý z 55“ mezi popisky stojí na týchž dvou bězích (střední)

**Co je v pořádku.** `above` (`scripts/archive/analysis/f66r_words_from_wheel.py:153` až `:158`) je správně; reprodukovala jsem 0,122, průměr 0,036 a jednu patnáctici výš. Drží to i s nulou jen ze slov popisků (0,098 proti průměru 0,012; jedna výš) a s posuvnými okny (4 z 538). Popisky mají rodiny taky: dvojic slov o glyf vedle má f66r 6, patnáctice popisků průměrně 3,7 a devět jich má šest nebo víc.

**Co je špatně (vlastní počet,** `check3_f.py`**).**

| tvary kola | f66r nad svými slovy | patnáctic stejně nebo výš |
|---|---|---|
| jako skript | 0,122 | 1 z 54 |
| jen po směru zápisu | 0,081 | 8 z 54 |
| jen celé položky | 0,016 | 30 z 54 (průměr popisků 0,033) |
| jako skript, 8 slov mimo rodiny a `saiin` | 0,029 | 33 z 54 |

- **Patnáctice z f75v, která je výš,** je ze šesti samostatných značek (`s` `l` `l` `o` `r` `s`, každá 1,00) a devíti slov; výš je triviálně.
- **Drobná nesouměrnost:** počty slov popisků obsahují jejich vlastní výskyt, počty slov sloupce ne (f66r je z knihy vyřazený). Po odečtení vlastního výskytu zůstává jedna patnáctice výš (f75v 0,145).

**Jak číst.** „Druhý z 55“ říká „popisky jsou kolu o 0,036 blíž a f66r má navíc dva běhy“. Je to rozlišení 1 : 27 a nezávislé na I77 není.

### 5. Výpis proti kruhovým textům: f57v je první z 26, ze stejného důvodu (pro informaci)

**Co plyne z** `data/results/2026-10-08_f66r_words_from_circles/f66r_words_from_circles_run.txt`**.** Sloupec je kolu f57v blíž než kterémukoli jinému kruhovému textu (0,122 proti 0,074 u f73v). To je doklad, že nejde o vlastnost kruhových textů obecně; jiný test než nula ze slov knihy to je a I84 v něm obstál.

**Meze (vlastní počet,** `check3_c.py`, `check3_e.py`; 80 slov k porovnání na slovo**).**

| co se bere | pořadí f57v | f57v | druhý |
|---|---|---|---|
| všech 15, tvary jako skript | 1. z 26 | 0,126 | f73v 0,074 |
| všech 15, jen po směru | 1. | 0,085 | f73v 0,079 |
| jedno slovo z rodiny | 1. | 0,076 | fRos 0,076 |
| 8 slov mimo rodiny a `saiin` | 4. | 0,037 | první fRos 0,097 |

- **Přesně psané slovo sloupce má 16 kruhových textů z 26:** `saiin` šest (s f57v), `dary` čtyři (f57v, f69r, f68v2, f67v1), `saly` tři (f57v, f73v, f68v1). Tři různá slova mají f57v a fRos (`doly`, `qokal`, `raral`; fRos má ale třikrát víc tvarů).
- **Zvláštní na f57v je, že má `saly` i `dary` naráz,** a to jsou právě slova s rodinami. První místo z 26 je samo 1 : 26.

### 6. Věty v dokumentech proti číslům

| kde | věta | co nesou čísla |
|---|---|---|
| stránka `:9` | „Jedna věc ale vyšla…: slova sloupce jsou slovník, který stojí na kole.“ | tři slova z patnácti jsou na kole psaná celá; nálezy 1 a 2 |
| stránka `:13` | „hlavně v prvním prstenci: `saiin`, `sa l y` a `dar y` tam jsou celá“ | `dar` `y` je ve čtvrtém prstenci a jen s prohozenými položkami |
| stránka `:13`, `:72`, `:252` | „žádný z 3 000“, „Rodiny to nevysvětlí“ | 0,07 až 0,33 %; po jednotkách 0,6 %; nález 3 |
| stránka `:254`, `remotefox_analyza_kola_pokusy.md:2512`, `ZMENY.md:13` | „sloupec je slovník téhož druhu jako kolo“ | druh nese třetinu; osm slov mimo rodiny nic; nález 1 |
| stránka `:72` | „ano pro slovník, ne jako pravidlo“ | „ne jako pravidlo“ sedí; „ano pro slovník“ ne |
| `remotefox_analyza_kola_pokusy.md:2479`, `docs/FAKTA.md:315`, `EXPERIMENTY.md:591` | „drží i s rodinami“, „2. z 55“ | čísla sedí s výpisem; chybí, že obojí stojí na bězích značek a na `dar` `y` |
| `remotefox_analyza_kola_pokusy.md:2514` | Meze: „běhy čtené proti směru zápisu jsou volba (`dary`)“ | poctivé, ale nepřesné: není to čtení proti směru; a do souhrnu se to nedostalo |
| `remotefox_analyza_kola_pokusy.md:2479` | „Nese to první prstenec“ | sedí (jen po směru: 0,07 %; jedno slovo z rodiny 1,15 %; osm slov mimo rodiny 7,0 %) |

Rozlišení „slovník“ proti „pravidlo“ je vedené správně v tom, že se netvrdí pravidlo. Chybí třetí možnost, kterou čísla nesou nejlíp: **tři přesné shody a jejich sourozenci,** tedy totéž co teorie 18.

**Návrh pro souhrn.** I84 z „Co drží“ nevyhazovat, ale přepsat: „Tři slova sloupce jsou na kole psaná celá (`saiin` jako položka, `saly` jako `sa` `l` `y`, `dary` jako `y` `dar` s položkami v obráceném pořadí) a `saly` i `dary` mají ve sloupci po dvou sourozencích o glyf vedle. Tolik přesných shod má 0,6 % tažených sloupců, bez `dar` `y` 6 %; jiný kruhový text knihy to nemá. Ostatních osm slov kolu blíž není.“ Odrážku teorie 18 ve „Stopách na hraně“ s ní sloučit.

### 7. I83: nula rozdává počty mezi výskyty, ne mezi znaky; jmenované dvojice stojí na dvou spojených položkách (střední)

**Co je špatně.** `orders` (`scripts/archive/analysis/f66r_counting.py:101`) míchá 29 počtů mezi 29 míst sloupce. V datech má tentýž znak všude tentýž počet: 13 slov stojí u 7 různých znaků (`y` třikrát, `f`, `x`, `d`, `o` dvakrát). Zápis to má v mezích („tentýž znak stojí u různých slov“), nula to nedrží.

**Důkaz (vlastní počet,** `check3_h.py`, 20 000 rozdání**).**

| nula | 5 ze 13 (začíná nebo končí) | 5 z 27 (první slovo řádku) | 3 slova podobná aspoň z 60 % | všech 27 čísel naráz |
|---|---|---|---|---|
| skript: počty mezi 29 výskytů | 0,3 % | 4,1 % | 0,97 % | 3,6 % |
| počty mezi 11 různých znaků | 0,1 % | 3,1 % | 2,13 % | 0,6 % |
| náhodné pořadí celé řady sedmnácti | 0,3 % | 8,3 % | 2,04 % | 4,2 % |

„Stopa na hraně“ sedí při všech třech; „při rozdání počtů to vyjde v 1 %“ (`ZMENY.md:15`) je při obou jiných nulách 2 %.

**Druhá věc (vlastní počet,** `check3_i.py`, 5 000 rozdání, nula skriptu**).** Počítá se od konce prvního prstence a právě tam leží obě položky, které čtení spojuje (`s,aiin` → `saiin`, `dy,das` → `dydas`; `scripts/f57v_reading.py:28`).

| položky konce 1. prstence | 5 ze 13 | 3 slova z 60 % | průměrná podoba | všech 27 čísel naráz |
|---|---|---|---|---|
| obě spojené (zápis) | 5 (0,3 %) | 3 (0,97 %) | 0,268 (1,06 %) | 3,6 % |
| jen `saiin` | 2 (15,6 %) | 2 (4,18 %) | 0,208 (8,3 %) | 37,4 % |
| jen `dydas` | 2 (11,4 %) | 2 (4,18 %) | 0,194 (7,8 %) | 38,0 % |
| žádná (položky přepisu) | 2 (49,9 %) | 2 (8,0 %) | 0,294 (0,22 %) | 2,5 % |

Bez spojení zmizí `o`–`saiin`, `r`–`qokar` a `x`–`shkeal` a nastoupí `o`–`aiin` a `r`–`okal` s jinou mírou. Stopa „něco u konce prvního prstence“ se drží, jmenované trojice ne. Zápis I83 to v mezích nemá.

**Jak opravit.** Přidat nulu po znacích a řádek „položky podle přepisu“; v souhrnu (stránka `:29`) nejmenovat tři dvojice jako nález, nebo dopsat „při čtení `saiin` a `dydas` jako jedné položky“.

**Jak moc to mění závěr.** Nemění; „stopa na hraně“ zůstává, jen je křehčí, než zápis říká. Rodinový součet přes 27 čísel (`:138` až `:144`) je správně. Kód teorie 21 (úhly) a f49v jsem jen přečetla.

### 8. I82 (čtením)

Chybu jsem nenašla. Tři hypergeometrická čísla jsem přepočítala ručně: 2 ze 3 číslovaných u 5 druhých řádků z 32 je 280/4 960 = 5,65 %; u dvou řádků odstavců na `t` 30/4 960 = 0,60 %; tři řádky na `sair` u pěti druhých řádků 10/4 960 = 0,20 % (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:27`, `:28`, `:36`). Zápis říká, že rysy jsou vybrané po prohlédnutí, a 195 bere. `paired_off`, dělení na odstavce a f49v jsem neověřovala.

## Co se nepotvrdilo

- **Nula `comparable` sloupec nezvýhodňuje délkou.** Průměrná nejlepší podoba typů knihy je přes délky plochá (3 glyfy 0,614, 4 glyfy 0,606, 5 glyfů 0,606, 6 glyfů 0,602); s přesnou délkou vyjde 0,634 a 0,01 %.
- **Smetí přepisu** (580 typů z 8 261 s `?` nebo číslem, podoba 0,38) tvoří nejvýš 6 % slov k porovnání; bez něj 0,639 a 0,01 %.
- **Slova jen z popisků** (845 typů): 0,659 a 0,04 %; s přesnou délkou 0,653 a 0,05 %.
- **Stejný první nebo poslední glyf** (délka ±1): 0,636 a 0,631, nejvýš 0,01 %.
- **Kód:** `likeness`, `nearest`, `comparable`, stavbu rodin i `above` jsem přečetla celé a čísla výpisu reprodukovala vlastním kódem (0,757; 0,634; 2,93 %; 2,2 %; 0 z 3 000; 0,122; 1 z 54). Chybu v kódu jsem nenašla.
- **Spojení `saiin` a řez `sal` → `sa` `l`** na I84 nemají vliv: tvary jsou i běhy položek, takže `saiin` a `saly` vyjdou přesně i z položek přepisu.

## Co jsem prošla jak hluboko a na co nedošlo

- **I84:** kód celý, vlastní matice podob 8 266 slov × 704 tvarů, devět jiných nul a nula ze slov téhož druhu, třináct podmnožin tvarů, šest staveb rodin, kalibrace ve dvanácti variantách, 26 kruhových textů ve vlastním přepočtu.
- **I83:** kód celý kromě `at_angle`, dvě jiné nuly a tři jiná čtení položek vlastním počtem.
- **I82:** kód a výpis čtením, tři čísla ručně.
- **Nedošlo na:** druhý prstenec a střed jako tvary kola; I84 po podobách korpusu (měří se jen syrový přepis); jestli tabulka úhlů `f57v_prstence.tsv` řadí položky čtvrtého prstence ve směru zápisu (beru to podle I81 a podle skriptu); skript `f66r_words_from_circles.py` jsem přečetla, nepouštěla; kontrola se zasazenou odpovědí pro I84 neexistuje a nepostavila jsem ji.
