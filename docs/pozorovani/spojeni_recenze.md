# Nezávislá recenze nočních zápisů I67 až I76 (8. 10. 2026, ráno)

Zadání: hledat, co je špatně. Četla jsem řádky I67 až I76 v `docs/FAKTA.md`, jejich zápisy ve `remotefox_analyza_kola_pokusy.md`, oddíl 8. 10. 2026 v `ZMENY.md`, pracovní stránku `remotefox_analyza_spojeni_dokumentu.md`, kapitolu o f66r v `remotefox_analyza_kola.md`, skripty a výpisy. Do skriptů, výpisů ani dokumentů jsem nesáhla; tenhle soubor je jediný, který jsem zapsala.

Vlastní kontrolní počty (ad hoc, mimo repozitář, `/home/bystrousak/.claude/jobs/18963875/tmp/check_*.py`; importují funkce skriptů, nic nepřepisují) jsou u nálezů označené **„vlastní počet“**. Co je jen ze čtení kódu a výpisu, je označené **„čtením“**.

## Krátce

- **Chybu v kódu, která by měnila výsledek, jsem nenašla v žádném z deseti zápisů.** Všechny nálezy jsou věty silnější než čísla, počítání téhož dvakrát, kontrola, která závěr nenese, a čísla nebo věty, které nesedí s výpisem.
- **Jeden zápis má nadpis, který neplatí:** I71 („sloupec znaků bere ze značek prstenců 1 a 3, ne z řady“).
- **Dva závěry „ne“ jsou silnější než jejich kontrola:** I75 u ruky 1 a I74 u čtvrtého prstence. K I75 jsem vlastním počtem našla, na čem stopa u ruky 1 stojí; tím se I74 a I75 dají srovnat.
- **Jedno „u všech rukou stejně“ (I76) stojí na testu, který zasazené pravidlo neviděl.**
- **Dvě podezření se nepotvrdila** (nula I75 skutečné kolo nezvýhodňuje; šablona sedmi slov není artefakt výběru po prohlédnutí). Jsou na konci.

## Nálezy od nejzávažnějšího

### 1. I71: „sloupec znaků bere ze značek prstenců 1 a 3, ne z řady“ neplatí (vážný)

**Kde.** `docs/FAKTA.md:302`; `remotefox_analyza_kola_pokusy.md:1461` („bere ze značek prstenců s textem, ne z řady“), `remotefox_analyza_kola_pokusy.md:46`, `remotefox_analyza_kola_pokusy.md:348`; `ZMENY.md:21`; `remotefox_analyza_spojeni_dokumentu.md:11` v oddílu „Co je dané“ („`sh`, 169 a 172 jsou na kole jen tam“); `remotefox_analyza_kola.md:959`.

**Co je špatně.**

- **169 a 172 stojí v řadě, každý čtyřikrát.** Věta „jsou na kole jen tam“ na pracovní stránce je nepravdivá; FAKTA to říká správně („mimo řadu“), nadpis ale tvrdí „ne z řady“.
- **Řada pokrývá sloupec líp než prstence 1 a 3** (vlastní počet, čtení kola z `f57v_reading.py`, `f` a `p` zvlášť, jak je bere `f66r_wheel_match.tokens`):

| odkud z kola | znaků sloupce, které tam stojí jako jednotlivý znak (z 34) | druhů (z 16) |
|---|---|---|
| řada | 28 | 12 |
| 3. prstenec, značky (s `vo` čteným jako `v` a 169) | 27 | 10 |
| 4. prstenec, znaky | 27 | 10 |
| 1. prstenec, značky | 23 | 8 |

- **Proti „z řady“ mluví čtyři znaky sloupce** (`sh` dvakrát, `s` dvakrát), **proti „z prstenců 1 a 3“ tři až čtyři** (`c` a dvakrát `t` mezi značkami prstenců 1 a 3 nejsou vůbec; `p` taky ne, pokud se nebere jako `f`). Je to nerozhodně, ne „ne z řady“. A jestli jsou háčky kola jeden znak, jak říká recenze I70 nad obrázkem `images/teorie/f57v_hacky_r_s.jpg`, pak `s` sloupce může být `r` řady a proti řadě zbyde jen `sh`.
- **Stránka analýzy říká o odstavec výš opak:** `remotefox_analyza_kola.md:916` („27 z nich jsou znaky řady sedmnácti“) a `:918` („nad 169 stojí `f` a nad 172 stojí `c`, přesně jako v řadě … kdo psal ten sloupec, měl řadu z kola před sebou“). Obě věty jsou na téže stránce jako `:959`.
- **169 ve třetím prstenci je čtení z téže noci** (smyčka o velikosti pár bodů místo `o` v `vo`), ne údaj přepisu. Bez něj je 169 na kole jen v řadě.
- **Pořadí sloupce nejde ani po řadě, ani po prstencích** (vlastní počet, sousední dvojice sloupce, které jsou sousedy i na kole, proti přeházenému sloupci): řada 2 z 33 (`f 169`, `c 172`; přeházení 0,9; 22 %), značky 1. prstence 2 (3,4; 90 %), 3. prstence 2 (2,7; 78 %). Jediné, co je vidět, jsou právě ty dvě dvojice s číslovaným znakem, a ty jsou z řady.
- **Rychlý počet, který skript nepotvrdil, stojí v zápisu dál:** `remotefox_analyza_kola_pokusy.md:1488` „slova v řádku pod znakem jím začínají v 10,0 % proti 5,3 % (0,2 %)“. Totéž změřil `f66r_line_parts.py`: 25 proti 15,6, tolik nebo víc ve 3,4 % (`data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt:214`), z obou stran 6,8 %.
- **Čísla v řádku FAKTA bez skriptu a výpisu** (0,469 proti 0,494; 0,98 proti 0,98; 13 až 98 %). Řádek to přiznává, pravidlo „čísla se opisují z výpisu“ to ale porušuje.

**Jak opravit.** Nadpis I71 a věty na pěti místech: „Sloupec znaků má `sh` (na kole jen v prstencích 1 a 3) a 169 a 172 (v řadě a ve třetím prstenci); odkud bere, nejde rozhodnout: 28 z 34 jeho znaků stojí v řadě, 27 ve třetím prstenci, a oba číslované znaky stojí ve sloupci hned za svým sousedem z řady.“ Na pracovní stránce to vyndat z „Co je dané“. Větu s 0,2 % nahradit číslem z I72. Rychlé počty přepočítat skriptem, nebo z FAKTA vyjmout.

**Jak moc to mění závěr.** Hodně pro I71: z „bere z prstenců 1 a 3“ zbyde jen „`sh` je na listu i v prstencích 1 a 3“. „`169v` jsou dva znaky“ se to netýká. Na pracovní stránce stojí na I71 druhá odrážka „Co je dané“.

### 2. I75: „šev není krok po prstenci“ neplatí pro ruku 1 podle měřítka vlastní kontroly; a stopa u ruky 1 stojí na jedné konvenci čtení (střední až vážný)

**Kde.** `docs/FAKTA.md:306`; `remotefox_analyza_kola_pokusy.md:2284` (tučný výsledek) a odrážka o čtvrtém prstenci pod ním; `ZMENY.md:15`; `remotefox_analyza_spojeni_dokumentu.md:19` a `:52`.

**Co je špatně (čtením).** Kontrola říká, že zasazený krok je „nalezen“, když zamíchaná kola dosáhnou skutečné v 1,0 % (`data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt:86`, 12,8 % vyměněných slov), a „na hraně“ při 5,0 % (`:85`, 6,6 % slov). Šev ruky 1 má v téže části rodiny 1,20 / 2,25 / 11,50 / 27,95 / 0,95 / 0,50 % a řádek 1,65 % (`:266`). Ruka 1 tedy leží přesně tam, kde kontrola hlásí nález kroku v 7 až 13 % slov. Věta „pro krok po prstenci platí do 7 až 13 % slov“ a tučné „nevychází líp … ani jako krok po prstenci“ to pro ruku 1 netvrdí právem; platí pro ruce 2 a 3 (52 až 81 %, řádky 69 %) a pro ruku 5 (14 až 89 %, řádek 55 %; `:267` až `:269`). Zápis stopu uvádí, ale odděleně od verdiktu, a verdikt je bez výhrady.

**Co k tomu dává vlastní počet.** Tutéž část rodiny (šev, krok po prstenci) jsem přepočítala na ruce 1 s 1 000 zamíchanými koly:

| výstup se čte | šest podob textu | průměr | zamíchaná kola s průměrem stejným nebo menším |
|---|---|---|---|
| ze znaku i z prvního glyfu slova prstence (jak to dělá skript) | 1,6 / 2,8 / 12,1 / 28,1 / 1,5 / 1,0 % | 7,8 % | 2,4 % |
| jen z jednotlivého znaku | 17,7 / 20,5 / 35,7 / 31,9 / 18,7 / 31,2 % | 25,9 % | 17,0 % |

- **První řádek je opakování výpisu** (tam 1,65 a 2,40 %), takže počet sedí.
- **Stopa „čtvrtý prstenec, krok +2“ u ruky 1 stojí celá na konvenci, že slovo prstence dává jako výstup svůj první glyf** (`y` → `t` přes `teodar`, `r` → `a` přes `aiin` a `ar`). Bez ní není nic. Skript tu konvenci má v docstringu („an output read off a word of a ring is that word's first glyph“), zápis ji u stopy neříká.
- **Tím se dá srovnat I74 s I75:** I74 bere jen znak proti znaku a u téhož kroku +2 ruky 1 dává 64,8 % (`data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt:1866`). Dokumenty ty dva výsledky vedle sebe nemají.

**Další slabiny kontroly (čtením).**

- **Jedna realizace na každý podíl, jen ruka 3, jen text, jak je psán, jen krok po řadě.** Meze „13 %“, „37 %“ a „1,4 %“ jsou každá z jednoho zasazeného textu. Krok po čtvrtém prstenci (35 míst, pět `l`, tři `r`, tři `s`) zasazen nebyl, a právě tam leží stopa.
- **„Řada pokrývá asi polovinu znaků textu“** (`remotefox_analyza_kola_pokusy.md`, meze I75): pravidlo potřebuje oba konce švu na řadě, a to je u rukou 1, 2 a 3 jen 34 až 39 % švů, u ruky 5 42 až 47 % (`data/results/2026-10-08_wheel_rotation_search/wheel_rotation_search_run.txt:47` až `:76`, sloupec „oba“); polovina je jen první znak.

**Jak opravit.** Verdikt: „U rukou 2, 3 a 5 krok po prstenci ne (do 7 až 13 % slov, měřeno jedním zasazeným textem ruky 3). U ruky 1, která kolo psala, vyšel čtvrtý prstenec s krokem +2 na úrovni, kterou kontrola dává zasazenému kroku v 7 až 13 % slov (1,7 až 2,4 %); stojí to ale na tom, že slovo prstence dává svůj první glyf, a jen mezi jednotlivými znaky to není (17 %, a I74 65 %). Nepředpovězeno, jedna ruka z pěti skupin.“ Kontrolu zopakovat aspoň na deseti zasazených textech a s krokem po čtvrtém prstenci.

**Jak moc to mění závěr.** Pro ruce 2, 3 a 5 nic. Pro ruku 1 se „ne“ mění na „slabá stopa závislá na konvenci“; pro teorii 2 na pracovní stránce to znamená, že otevřený zůstává i krok po čtvrtém prstenci u ruky 1, ne jen dva prstence proti sobě.

### 3. I76: „u všech rukou stejně“ stojí na testu, který zasazené pravidlo u dvojic kola neviděl; „v psaném pořadí“ čísla nenesou (střední)

**Kde.** `docs/FAKTA.md:307` (nadpis bez výhrady); `remotefox_analyza_kola_pokusy.md:2268`; `ZMENY.md:14`; `docs/pozorovani/spojeni_dvojice.md:7`, `:12`, `:268`; `remotefox_analyza_spojeni_dokumentu.md:28`.

**Co je špatně.**

- **Test „ruka 1 minus ruka 2“ nemá u sousedství sílu (čtením).** Pravidlo „za a uvnitř slova piš b“ zasazené dvojicemi kola do pětiny řádků ruky 1 (2 712 přepisů) posune rozdíl proti ruce 2 jen na +0,10 s p 0,231 (`data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt:1868`); souhrn kontroly má u „rozdíl proti ruce 2: kolo“ ve sloupci sousedství „ne“ (`:2052`). Hladina kola je totiž už bez zásahu 0,79 a nemá kam růst. Věta „ruka 1 se od rukou 2 a 3 neliší“ je tedy záporný výsledek bez prošlé kontroly, podle pravidel projektu „slabé“, ne fakt. V poznámkách je „ne“ v tabulce, v závěrech ne.
- **U testu skupiny je kontrola pro kolo a sousedství „už bez zásahu“** (tamtéž): o tom, co by test viděl, neříká nic. FAKTA píše „zasazené pravidlo v pětině řádků vidí u sousedství“; to platí jen pro falešné kolo.
- **„V pořadí, v jakém jsou na kole psané“ čísla nenesou.** Obrácené pořadí má u ruky 1 hladinu 0,72 / 0,72 / 0,63 / 0,62 / 0,61 / 0,66 (`:121`), jen s vyšším p. Vlastní počet rozdílu psané minus obrácené pořadí proti téže sadě přesazené na jiné znaky: ruka 1 +0,07 (p 0,51) a +0,13 (0,21), ruka 2 +0,08 (0,42) a +0,15 (0,17), celý text +0,02 (0,85) a +0,11 (0,30); první číslo text, jak je psán, druhé samostatná slova. Navíc `l o` a `d o`, tak jak na kole stojí, leží u středu nebo pod ním (0,35 až 0,65 a 0,38 až 0,50); vysoko je `o l`, které do sady přidává jen trojice `d o l`. Čtyři z deseti dvojic sady jsou dvě dvojice v obou pořadích (`o d` a `d o`, `l o` a `o l`), takže „psané“ a „obrácené“ se z velké části překrývají.
- **Nadpis FAKTA a tučná věta v `ZMENY.md` to říkají jako nález, zápis o řádek dál říká „násobeno 1 288 rodinami je to 1“.** Obojí naráz neplatí: buď byla míra řečená předem (docstring ji jmenuje, pak se 1 288 nenásobí a p je 0,004 až 0,036), nebo ne (pak nadpis nemá stát bez výhrady).

**Co drží (vlastní počet).** Sousedství samo je pevnější, než zápis říká: proti falešným kolům přesazeným jen na podobně časté znaky na podobných místech slova (3 000 přesazení) dosáhne hladiny kola 0,0 % (ruka 1, jak je psán), 0,5 % (ruka 1, samostatná slova), 0,7 % a 0,4 % (ruka 2), 5,8 % a 0,5 % (celý text). Četností znaků to tedy není. Hladinu ruky 1 jsem reprodukovala (0,783, p 0,0109; výpis 0,78 a 0,011).

**Jak opravit.** „Dvojice značek z kola jsou v textu sousedé uvnitř slov (v obou pořadích; psané pořadí se od obráceného neliší). Jestli to ruka 1 dělá víc než ostatní, test nerozliší: pravidlo zasazené do pětiny řádků ruky 1 v rozdílu rukou vidět nebylo.“ Rozhodnout, jestli se násobí 1 288, a napsat jen jedno.

**Jak moc to mění závěr.** Jádro (jsou to běžné sousední dvojice písma) drží a je pevnější. Padá „u všech rukou stejně“ jako změřený fakt a „v psaném pořadí“.

### 4. I70 a teorie 4 a 5: co stojí na zarovnání, které zápis sám označil za náhodu, je dál psané jako dané nebo „zčásti“; v zápisu zůstaly věty, které si odporují (střední)

**Kde a co.**

- **`remotefox_analyza_spojeni_dokumentu.md:12`, oddíl „Co je dané“:** „Tři slova sloupce jsou znak čtvrtého prstence, střed a znak stojící vedle slova“, bez výhrady. Je to počítáno na zarovnání z I70 (odrážka nad tím ho prohlašuje za náhodu), vyjde ve 4,04 % bez násobení (`data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt:56`), bylo to vybráno po prohlédnutí, a `rary` a `salf` jsou právě ta dvě slova, která se dělí o jeden háček, takže naráz platit nemůžou. Předchozí recenze to vytkla stránce analýzy (tam opraveno, `remotefox_analyza_kola.md:937`), pracovní stránka zůstala.
- **Teorie 4, stav „zčásti … první místo plní znak z kola“ (`:21` a odrážka pod tabulkou šablony):** „čtyřikrát ze sedmi“ jsou čtyři slova, která svou položkou začínají, tedy řádek „jen začíná položkou: 4 z 15, 11,563 %“ z kalibrace (`data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt:27`); při jednom čtení háčku tři. „Z dvanácti míst, kde položka písmeno je, ji slovo nese osmkrát“ je totéž číslo 8 z 15 z I70 podané jako 8 z 12; nula I70 (přeházení slov) ta tři nemožná místa už započítává. Teorie 4 tím nedostala nic nového a „zčásti“ pro tu půlku nemá oč se opřít.
- **`remotefox_analyza_kola_pokusy.md:1453` (meze I70):** „Zasazená kontrola není: nevím, jak často takové hledání najde stejně dobrou shodu na jiném sloupci slov. Bez recenze.“ O dvacet řádků výš (`:1427` až `:1451`) je kalibrace i recenze.
- **`EXPERIMENTY.md:577`:** pořád „stopa, nejlepší z 388 porovnání“.
- **Jedno číslo ve čtyřech podobách** v jednom zápisu: „pod 0,25 %“ (`remotefox_analyza_kola_pokusy.md:1336`), 0,026 % (`:1351`), 0,06 % (`:1382`), 0,0307 % (`:1427`); a `r`≡`s` jednou 0,26 % (`:1383`), jednou 0,23 % (`:1447`). Jsou to různé běhy téhož; předchozí recenze to vytkla, zůstalo to.
- **`docs/FAKTA.md:301`:** „sloupec znaků proti 4. prstenci: 8 z 34 (0,8 %)“ a „3 ze 4 (4,0 %)“ stojí v řádku bez násobení; první je jedno z 388 porovnání.

**Verdikt „na úrovni náhody“ je řečený pevněji, než kalibrace unese (čtením).** Kalibrace dává 4,3 % (2,5 až 7,3 %), tedy číslo, které se jinde téže noci počítá mezi „pod 5 %“. Zasazených 8 slov z 15 dá medián 0,020 % a skutečný list má 0,03 % (`data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt:93`): list vypadá stejně jako zasazená shoda poloviční síly i jako jeden náhodný list z třiadvaceti. Poznámky kalibrace to říkají přesně; nadpis I70, pracovní stránka (teorie 3: „ne“) a `ZMENY.md:19` z toho dělají „na úrovni náhody“ a uvádějí 4,3 % jako důvod. Důvod je jiný: čtení háčků na 70° a 24°. To je posouzení okem z výřezů (recenze to o sobě říká), ne měření. Podívala jsem se na `images/teorie/f57v_hacky_r_s.jpg`: háčky na 24° a 70° od sebe nerozeznám, takže námitku beru; zůstává to ale úsudek z obrázku.

**Jak opravit.** Stav I70: „nerozhodnuto: 4 % při čtení přepisu, nic při jednom čtení háčku; rozhodl by tvar háčků změřený předem“. Z „Co je dané“ vyndat tři složená slova. Teorii 4 rozdělit: šablona sedmi slov drží (viz „Co se nepotvrdilo“), „první místo plní znak z kola“ je I70 a má stejný stav. Smazat `remotefox_analyza_kola_pokusy.md:1453` a opravit `EXPERIMENTY.md:577`. V zápisu nechat jedno číslo (0,0307 % ze 400 000 přeházení).

**Jak moc to mění závěr.** Směr se nemění (I70 není nález). Mění se síla slova: „náhoda“ na „nerozhodnuto“, a s tím váha všeho, co se o I70 opírá nebo se jím odmítá (teorie 1, 4, 5 a třetí stopa I75).

### 5. I74: „ani čtvrtého prstence“ je „ne“ z testu, který tam nevidí ani pravidlo v polovině dvojic; věta o tom, co pás nese, nesedí s výpisem (menší až střední)

**Kde.** `docs/FAKTA.md:305` (nadpis bez výhrady); `remotefox_analyza_kola_pokusy.md:2237`; `docs/pozorovani/spojeni_prechody.md:142`.

**Co je špatně.**

- **U čtvrtého prstence kontrola neprošla (čtením):** zasazené „o čtyři místa dál“ dá při pětině dvojic 9,5 % a při polovině 14,3 % (`data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt:1914`, `:1916`). Podle pravidel projektu je to „otevřené“, ne „neskládají se“. Zápis to v mezích říká, nadpis FAKTA ne. U řady test vidí od pětiny dvojic, a i tam se číslo zastaví na 2,4 až 4,4 % (jedna realizace).
- **Nositelé pásu u ruky 2 jsou jiní, než zápis píše (vlastní počet funkcemi skriptu, shodný s výpisem `:1868`).** Zápis: „nesou to `r`→`a`, `d`→`y`, `a`→`r`, `o`→`l` v úseku `o r a t l s d y`“. Skutečně: `r`→`a` 37,9 %, `y`→`l` 16,3 %, `l`→`k` 10,8 %, `r`→`o` 10,4 %, `y`→`d` 10,1 %. `d`→`y` nese 1,6 %, `a`→`r` nic a `o`→`l` 4,0 %, a to přes spoj prstence (`l` na 286° před `o` na 301°), ne v jmenovaném úseku.
- **Pás ±1 ve čtvrtém prstenci vychází pod 5 % u tří rukou, ne u jedné** (ruka 2: 3,5 a 3,0 %; ruka 3: 5,1 a 4,2 %; ruka 5: 2,4 a 3,9 %). FAKTA jmenuje jen ruku 2. Nezávislé to není (všude totéž `r`→`a`), ale řádek to zamlčuje.
- **I74 a I76 dávají pro „ruka 1, uvnitř slova“ jiné počty týchž dvojic** (`od` 712 a 886, `ol` 1 586 a 1 970, `ar` 400 a 504, `ok` 1 080 a 1 169) a ani jeden řádek FAKTA neříká proč. Důvod je text: I74 vynechává první řádky odstavců, I76 ne.

**Jak opravit.** Nadpis: „v pořadí řady se neskládají (slabé, od pětiny dvojic); u čtvrtého prstence test nevidí“. Opravit větu o nositelích. K počtům dvojic dopsat, z jakého textu jsou.

**Jak moc to mění závěr.** Pro řadu nic. Pro čtvrtý prstenec z „ne“ na „otevřené“; spolu s nálezem 2 je to tatáž díra.

### 6. I68: „nejsou náhoda (0,51 %)“ stojí na rámu ušitém na oba příklady; „v knize sdílejí středy“ jen po sloučení přidaném po prvním běhu (menší až střední)

**Kde.** `docs/FAKTA.md:299` (nadpis: „v knize ty dva rámy sdílejí středy“); `ZMENY.md:24` („nejsou náhoda, jsou jediné a v knize mají dvojčata“); `remotefox_analyza_kola_pokusy.md:43`, `:2040`.

**Co je špatně (čtením).**

- **Rám je definovaný „začíná první značkou a končí oběma v kterémkoli pořadí“,** protože `okeeod` končí značkami v pořadí a `lkeeol` obráceně (`scripts/archive/analysis/f57v_rewrite_rule.py`, funkce `frame`). S jedním pořadím je to jeden rám z 15: „v pořadí“ 1 (25,17 %), „obráceně“ 1 (9,29 %) (`data/results/2026-10-08_f57v_rewrite_rule/f57v_rewrite_rule_run.txt:34`, `:35`); 0,51 % (`:36`) vznikne až spojením. Hypotéza vznikla z těch dvou položek, takže 0,51 % říká jen, jak nezvyklé jsou při definici, která je obě pustí. Stránka analýzy to ví (poznámka „jeden příklad sedí popředu, druhý pozpátku“), FAKTA a `ZMENY.md` ne.
- **Společné středy:** v textu, jak je psán, 3 z 16 a 20 a stejně nebo víc sdílí 22 % dvojic rámů (`:74`); v podobách s řezem 0 až 1 (15 až 100 %); jen po sloučení volných tvarů 2 % (`:75`), bucket 8 %. Sloučení bylo přidáno po prvním běhu; FAKTA to říká v poznámce, nadpis ne. Dvanáct zkoušených variant, dvě pod 5 % a jsou to skoro tytéž texty.
- **Drobnost:** FAKTA má u volných znaků „rozdání 0,7 až 2,3“; bucket má 0 / 0,0 (`:108`).

**Jak opravit.** „Dva příklady jsou na kole jediné; při rámu, který bere obě pořadí, 0,5 %, při jednom pořadí je příklad jeden (9 a 25 %). V knize sdílejí středy víc než jiné rámy jen po sloučení `k`/`t` (2 %; jinak 22 %).“

**Jak moc to mění závěr.** „Obecné pravidlo to není“ drží. Slábne kladná půlka: „nejsou náhoda“ a „mají dvojčata“.

### 7. I67: konec třetího prstence na `v` a začátek prvního na `v` se počítá dvakrát; „naráz 0,06 %“ je součin tří podílů (menší)

**Kde.** `docs/FAKTA.md:298`; `ZMENY.md:25`.

**Co je špatně.**

- **Totéž dvakrát (čtením):** „stejná položka na spoji 3 → 1 v 1,3 %“ a „`v` u spoje v prstencích 1 a 3“ jsou jedno pozorování (`data/results/2026-10-08_f57v_ring_order/f57v_ring_order_run.txt:44` a `:55`, `:56`). Nové je jen `v` ve čtvrtém prstenci (11,4 %).
- **Součin (vlastní počet):** 0,06 % je součin 7,5 × 6,5 × 11,4 % s mezemi položenými na pozorované hodnoty. Součet vzdáleností od spoje nejvýš jako pozorovaný vyjde v 0,11 % trojic začátků, „všechna tři `v` nejvýš jednu položku od spoje“ v 0,22 %; Fisherovo spojení tří podílů dá 2 %.
- **„Obojí naráz 1× (0,1 %)“ (vlastní počet):** kombinace „stejná položka na jednom spoji, skoro stejné slovo na druhém“ byla vybrána po prohlédnutí ze čtyř možných. Rodina „něco na obou spojích“ (stejná položka nebo slovo lišící se písmenem, v kterékoli kombinaci) má 3 začátky z 1 643, tedy 0,18 %.
- **Čtyři prahy, cituje se nejlepší:** „do 10° 2 ze 6 (5,1 %)“; ostatní prahy 16,7 / 8,3 / 5,1 % (`:81` až `:84`).

**Jak opravit.** Spoj a `v` uvést jako jedno pozorování; místo 0,06 % napsat 0,1 až 0,2 %; místo 0,1 % napsat 0,2 %.

**Jak moc to mění závěr.** Skoro ne: prstence jsou na začátku svázané i s 0,2 %. Ubývá jeden ze tří zdánlivě samostatných dokladů.

### 8. I72: jednostranné podíly vedle oboustranného počtu; „úbytek se potvrdil“ (menší)

**Kde.** `docs/FAKTA.md:303`; `remotefox_analyza_spojeni_dokumentu.md:18` a `:45`; `ZMENY.md:18`.

**Co je špatně (čtením).** Počet „pod 5 % dvanáct ze 147“ je z oboustranných podílů (`scripts/archive/analysis/f66r_line_parts.py`, `two_sided`). Čísla vypsaná v řádku jsou z bližšího konce: 3,7 %, 3,4 %, 1,3 %, 0,96 %, 1,7 %. Oboustranně jsou „16 proti 27,7“ a „25 proti 15,6“ nad 5 % (7,4 a 6,8 %) a mezi těmi dvanácti nejsou (`data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt:463` až `:474`). „Úbytek se potvrdil“ je tedy jednostranné číslo, přes podoby 2,7 až 7,0 %, bez položky `y` 15,5 % (`:271`), a celé na zarovnání z I70. Rychlý počet říkal „11 proti 23“, skript 16 proti 27,7: zmenšil se, jak předpověď v docstringu čekala.

**Kontrola.** Plné pravidlo u znaku se čtyřmi řádky je silný signál (všechna slova); poloviční test vidí ve 24 až 74 % běhů a devět znaků ze šestnácti má jeden řádek. Zápis to říká a slovo „nic, co by šlo vyčíst“ tomu odpovídá. Řádek FAKTA ale nemá značku výhrady.

**Jak opravit.** Všude psát oboustranný podíl, nebo u každého čísla stranu. „Potvrdil“ nahradit „zůstal menší a slabší (16 proti 27,7; z obou stran 7 %)“.

**Jak moc to mění závěr.** Nemění; závěr „slabé, nic“ drží a je o kousek prázdnější.

### 9. Drobnosti

- **Řádky I72, I74, I75 a I76 v `docs/FAKTA.md` nemají značku výhrady,** ačkoli jejich zápisy začínají slovem „slabé“ a všechny mají v poznámce „bez recenze“. I67, I68 a I71 ji mají.
- **I73:** v „svým čtvrtinám je podobnější 3 z 8 (86 %)“ se dvě rovnosti (`arkaldy`, `aralarar`) počítají jako „ne“, takže šance nejsou rovné. Na závěru to nic nemění.
- **`remotefox_analyza_kola_pokusy.md:2849` (deník) a `ZMENY.md:20`** nesou původní znění I70 („sloupec slov jde po čtvrtém prstenci“); jako záznam, jak to šlo, to je v pořádku, oprava stojí hned nad tím.

## Co se nepotvrdilo (podezření, která jsem prověřila)

- **Nula I75 skutečné kolo sama od sebe nezvýhodňuje ani neznevýhodňuje (vlastní počet).** Výpis má na 12 zamíchaných textech průměr 64 % (krok po prstenci) a 35 % (stav, po místech), což vypadalo na nevyváženou nulu. Na 60 zamíchaných textech ruky 3 a 400 kolech vyšel průměr 0,51 / 0,46 / 0,46 (krok; stav po místech; dva prstence pootočené), pod 5 % 2, 3 a 2 texty z 60. Na 40 zamíchaných textech ruky 1 u kroku 0,56. Dvanáct textů ve výpisu byl malý vzorek. Věta v poznámkách („rodina skutečnou řadu sama od sebe nezvýhodňuje“) stála na počtu mimo výpis; tohle ji potvrzuje.
- **Šablona sedmi slov sloupce (teorie 4) není artefakt výběru po prohlédnutí (vlastní počet).** Šablona vznikla nad těmi patnácti slovy a zápis ji srovnává jen s „0,6 % slov knihy“. Vzala jsem stejně volnou rodinu šablon (jedna délka slova, libovolná dvojice glyfů na druhém místě, libovolná na třetím) a pro každou patnáctici našla tu nejlepší:

| patnáct slov | patnáctic | průměr nejlepší šablony | aspoň 7 slov | aspoň 6 slov |
|---|---|---|---|---|
| po sobě jdoucí popisky jedné stránky | 116 | 3,2 | 0 | 3 (2,6 %) |
| náhodné popisky knihy | 3 000 | 2,9 | 2 (0,07 %) | 0,4 % |
| náhodná vzácná slova odstavců | 3 000 | 2,5 | 0 | 0,07 % |

  Sloupec f66r má 7. Rodina `rary` `dary` `fary`, `sals` `saly` `salf`, `doly` je tedy na patnáct slov opravdu nezvyklá. Srovnání v zápisu je ale špatně zvolené: šablonu má 0,6 % slov odstavců, ale 2,3 % čtyřglyfových slov odstavců, 1,3 % popisků a 7,5 % čtyřglyfových popisků. Skript navíc „souhlásku“ na prvním a čtvrtém místě vůbec nekontroluje (`scripts/archive/analysis/f66r_column_words.py:92`), což výsledek nemění.
- **Kód I70 a kalibrace:** indexy, směr, nula s nejlepším začátkem, rozhodování o laťce při postupném rozdávání. Souhlasím s předchozí recenzí, chybu jsem nenašla. Že všech 13 náhodných listů dosáhlo laťky v řádcích nebo ve sloupci znaků a žádný ve sloupci slov, odpovídá podílu těch porovnání v hledání (332 z 388) a není to známka rozbité nuly.
- **Kód I75:** tabulky pravidel (krok, pootočení, stav po místech a po úhlech, zarovnání, které vydrží) proti pořadí vstupů ve vztazích, očekávané počty po stránkách a po čteném znaku, řazení kol mezi sebou, zasazení čtyř pravidel. Sedí.
- **Kód I76:** tabulka sousedství, řazení mezi podobné dvojice, přesazení sady, oboustranné p. Sedí.
- **I67, I68, I73:** kód přečten celý, čísla ve FAKTA sedí s výpisy (kromě drobnosti u I68).
- **I69:** čísla ve FAKTA sedí s výpisem (35 / 4, 36 / 3, 31 / 1, 42 až 43 ze 48, +18,36 až +20,56, kontrola 100,0 %).

## Co jsem prošla jak hluboko

| zápis | hloubka |
|---|---|
| I70 a kalibrace | celý kód obou skriptů, oba výpisy, poznámky, obrázek háčků; vlastní počet jen k I71 |
| I71 | zápisy na všech místech; dva vlastní počty (pokrytí, sousední dvojice) |
| I75 | celý kód, oba výpisy, poznámky; dva vlastní počty (zamíchané texty; ruka 1 se dvěma způsoby čtení výstupu) |
| I76 | celý kód, souhrny výpisu a kontroly, poznámky; vlastní počet míry sousedství (přísnější nula, psané proti obrácenému pořadí). Dvojčata, oblek a míry podle místa jen čtením, nepřepočítané |
| I72 | docstring, míry sdílených slov, vlastního znaku a bloků, kontrola, souhrn; čísla FAKTA proti výpisu. Zbytek z 1 286 řádků (kniha, kandidáti, kreslení tabulek) nečtený |
| I67 | celý kód a výpis; dva vlastní počty (rodina na spoji, `v`) |
| I68 | celý kód a výpis |
| I74 | úhlopříčka, zasazená kontrola, prstence; vlastní počet nositelů pásu. Obrázky a ostatní tabulky neprohlížené |
| I73 | celý kód a výpis, bez vlastního počtu |
| I69 | jen čísla proti výpisu; kód (647 řádků) nečtený |
| šablona sloupce (`f66r_column_words.py`) | celý kód a výpis; vlastní počet šablony |

Nedošlo na: `f66r_column_alone.py` (I77, mimo zadání), zúžený test dvou prstenců (`wheel_two_rings.py`, běžel souběžně), rychlé počty mimo skripty (teorie 6 až 10 na pracovní stránce, „co nevyšlo“ u I70, čísla I71): ty nejdou zkontrolovat, protože nemají skript ani výpis.
