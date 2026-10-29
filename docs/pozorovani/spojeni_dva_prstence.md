# Je šev dva prstence kola pootočené proti sobě? Zúžený test

Poznámky k větvi z rána 8. 10. 2026. Navazuje na široké hledání (`docs/pozorovani/spojeni_otaceni.md`, FAKTA I75), které rodinu „dva prstence proti sobě“ vidělo až od 37 % slov. Čísla jsou opsaná z `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt`, kde to říkám, z `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt`. Bez recenze.

> ?? **RemoteFox:** „koukej, co se stane, když najdeš ty písmena v tom kole … a observuj, co se děje, když rotuješ třeba tak, aby se srovnaly různé věci, co já vím současný znak a poslední předchozího slova.“

## Výsledek

**Řada sedmnácti značek a čtvrtý prstenec pootočené proti sobě šev rukou 1, 2 a 3 nedělají líp než totéž kolo se znaky rozdanými znovu, v žádné z pěti podob pravidla a v žádné ze šesti podob textu: z 90 políček jsou pod 5 % dvě (náhodou 4,5), nejmenší 3,0 %, krát 90 políček nic. Váha: pro jedno stálé pootočení platí od pětiny slov (kontrola vidí 7 zasazených pravidel ze 7) a s výhradou od desetiny (6 ze 7; široké hledání vidělo až od 37 %); pro pootočení nesené jako stav platí od 5 % slov (stav z prvního znaku řádku) a od 10 % (krok po každém slově); pod desetinou slov a pro pootočení volné pro každý řádek, když kolo píše jen roztroušená slova, zůstává otevřené.**

- **Díra širokého hledání je zavřená do 10 až 20 % slov, ne do 5 %.** Při 5 % slov test nevidí žádné ze sedmi zasazených stálých pootočení (zamíchaná kola stejně nebo líp v 0,8 až 26,3 %, a kde je číslo malé, nepojmenuje správné pravidlo).
- **Jedna stopa, vybraná po prohlédnutí:** krok po každém slově u ruky 2 ve dvou podobách textu (3,0 a 4,0 % z 300 kol). Pravidlo je v každé podobě jiné a ruka 2 přes šest podob dává 10,3 %. Viz níž.
- **Vedlejší nález o textu, ne o kole:** první znak slova závisí na místě slova v řádku víc, než dá jeho rozdání při drženém švu (7 políček z 54 pod 5 %, náhodou 2,7). Zamíchaná kola to vidí stejně jako skutečné, takže to o kole nic neříká.

## Co se zkoušelo

Jen dva prstence: **řada** (druhý prstenec, sedmnáct míst čtyřikrát dokola, 68 míst) a **4. prstenec** (35 míst). Čtení kola je RemoteFoxovo (`scripts/f57v_reading.py`), úhly ze skenu; tabulku „co stojí proti čemu, jak je nakresleno“ jsem srovnala s výpisem širokého hledání, sedí do položky.

- řada: `o` `l` `d` `r` `v` `x` `k` `m` `p` `169` `t` `r` `170` `171` `y` `c` `172`
- 4. prstenec: `o` `v` `l` `r` `m` `aiin` `d` `170` `c` `p` `s` `y` `l` `k` `x` `l` `r` `171` `ar` `o` `r` `a` `t` `l` `s` `d` `y` `dar` `teodar` `otodal` `sheky` `oteeody` `x` `s` `l`

Pravidlo: poslední glyf předchozího slova se najde na jednom prstenci, první glyf slova je to, co stojí na stejném úhlu na druhém prstenci po pootočení o φ. Dva směry (řada → 4. prstenec, 4. prstenec → řada), dva zdroje úhlu (skutečná geometrie; pořadí, tedy každé místo prstence stejně široké), pootočení po 2°. Znak, který na prstenci stojí víckrát, dává víc výstupů a pravidlo trefí, když je skutečný výstup jeden z nich; slovo čtvrtého prstence dává svůj první glyf a vstupem není. `f` a `p` jsou jeden znak, nic jiného se neslučuje.

| část rodiny | co je φ | pravidel | nula |
|---|---|---|---|
| stálé φ pro celý text | jedno pro text | 720 (různých tabulek na skutečném kole 450) | zamíchané kolo |
| φ volné pro každou stránku | jedno pro stránku, libovolné | 4 × 180 pootočení na stránku | zamíchané kolo |
| φ volné pro každý řádek | jedno pro řádek, libovolné | 4 × 90 pootočení na řádek | zamíchané kolo; výstupy rozdané znovu |
| φ jako stav: krok po každém slově | po každém slově se prstenec pootočí o ±1 až ±3 svá místa, počítáno od začátku řádku nebo stránky | 8 640 | zamíchané kolo; výstupy rozdané znovu |
| φ nastavené prvním znakem řádku | znak řádku se najde na jednom z prstenců a postaví proti ukazateli | 1 440 | zamíchané kolo; výstupy rozdané znovu |

Text: odstavcový text bez f57v a f66r, ruce 1, 2 a 3 zvlášť, šest podob korpusu, bez prvních řádků odstavců, jen slova uvnitř řádku (7 213 až 10 133 švů na text). Pravidlo má oba znaky na svých prstencích u 42 až 50 % švů (řada → 4. prstenec) a 35 až 41 % (4. prstenec → řada).

## Jak se měří

- **Stálé φ je tabulka poslední znak → první znaky, takže „nad šev“ u něj nic být nemůže.** Dá se ptát jen na to, jestli skutečné pořadí znaků sedí na šev líp než jiné. Míra: pro každé políčko tabulky švu odchylka od rozdání uvnitř stránky, oříznutá na ±3; skóre pravidla je součet přes políčka, která dává. Oříznutí je to, co dalo sílu: prostý součet odchylek (míra širokého hledání, „z“) nese pár těžkých políček švu, která zčásti chytí každé kolo.
- **Stránka:** totéž po stránkách proti tabulce švu celého textu, nejlepší pootočení každé stránky, součet přes stránky.
- **Řádek:** zásahy nejlepšího pootočení řádku nad to, co dá tabulka švu jeho stránky, součet přes řádky, mínus týž součet při rozdání výstupů (čtyři rozdání na každém kole), aby se kola dala srovnávat.
- **Krok a stav:** zásahy nad zásahy čekané při rozdání prvních znaků uvnitř stránky a posledního znaku před nimi (šev každé stránky je tedy držen přesně), děleno odmocninou čekaných; nejlepší pravidlo.
- **Hlavní nula:** totéž kolo se znaky rozdanými znovu mezi místa prstence (řada: sedmnáct míst, stejně ve všech čtvrtinách; 4. prstenec: jeho položky); text se nemění. Podíl kol se statistikou stejnou nebo větší v sobě už má počet pravidel. 2 000 kol pro celý text, 500 pro stránku a stav, 300 pro krok, 80 pro řádek.
- **Druhá nula:** první znaky rozdané znovu uvnitř stránky a posledního znaku před nimi, na skutečném kole, 100krát.
- **`seam_shuffle` ani `null_readings.permuted` tu použít nejdou.** Obě drží na každém místě první i poslední glyf slova, tedy přesně to, co pravidlo téhle rodiny čte; každá statistika by vyšla do jednotky stejně. Proto druhá nula rozdává jen první znaky. U stálého φ a u stránky ani ta nic nemění (drží tabulku švu každé stránky).

## Kontrola se známou odpovědí

Text ruky 1, jak je psán (7 396 švů), do kterého je pravidlo na skutečném kole vepsané: slovo je vyměněné za slovo téže stránky, které začíná tak, jak pravidlo říká; z vyměněných je 80 % podle pravidla a 20 % přepsání (znak sousedního místa prstence). „Vidí“ = zamíchaných kol stejně nebo líp nejvýš 5 % a nejlepší nalezené pravidlo je to zasazené. Čísla v políčkách: podíl zamíchaných kol se statistikou stejnou nebo větší.

| zasazené pravidlo | 5 % slov | 10 % | 20 % | 40 % | vidí od |
|---|---|---|---|---|---|
| stálé φ: řada → 4. prstenec, geometrie, 40° | 4,9 % (jiné pravidlo) | 0,7 % | pod 0,1 % | pod 0,1 % | 10 % |
| stálé φ: 4. prstenec → řada, geometrie, 130° | 23,6 % | 3,1 % | 0,4 % | 1,3 % (vyměněno jen 23,9 %) | 10 % |
| stálé φ: řada → 4. prstenec, pořadí, 200° | 3,7 % (jiné pravidlo) | 0,1 % | pod 0,1 % | pod 0,1 % | 10 % |
| odložené: řada → 4. prstenec, geometrie, 100° | 23,2 % | **42,6 %** | 0,1 % | pod 0,1 % | 20 % |
| odložené: 4. prstenec → řada, geometrie, 310° | 7,2 % | pod 0,1 % | pod 0,1 % | pod 0,1 % | 10 % |
| odložené: 4. prstenec → řada, pořadí, 250° | 0,8 % (jiné pravidlo) | pod 0,1 % | pod 0,1 % | pod 0,1 % | 10 % |
| odložené: řada → 4. prstenec, pořadí, 70° | 26,3 % | 3,6 % | pod 0,1 % | pod 0,1 % | 10 % |
| φ volné pro stránku, místa rozptýlená po textu | 23,4 % | 29,8 % | pod 0,2 % | pod 0,2 % | 20 % |
| φ volné pro stránku, psané celé stránky (vyměněno 1,5 / 13,7 / 11,7 / 40,7 % slov) | 12,6 % | pod 0,2 % | pod 0,2 % | pod 0,2 % | 12 % |
| φ volné pro řádek, místa rozptýlená po textu | 38,8 % | 21,2 % | 7,5 % | pod 1,2 % | 40 % |
| φ volné pro řádek, psané celé řádky (vyměněno 4,2 / 8,7 / 19,2 / 36,1 % slov) | 17,5 % | pod 1,2 % | pod 1,2 % | pod 1,2 % | 9 % |
| krok +1 místo 4. prstence po slově, od začátku řádku, 40° | 45,0 % | pod 0,3 % | pod 0,3 % | pod 0,3 % | 10 % |
| první znak řádku na řadě proti ukazateli na 40° | 0,6 % | pod 0,2 % | pod 0,2 % | pod 0,2 % | 5 % |

Zamíchaný text (slova stránky v náhodném pořadí), kde není co najít: 14,4 % (celý text), 35,4 % (stránka), 85,0 % (řádek), 27,0 % (krok), 8,8 % (stav); druhá nula 84 / 22 / 25 %.

- **Stálé φ při 10 % slov: 6 pravidel ze 7, z odložených 3 ze 4; při 20 % všech 7.** Od 10 % slov výš je nejlepší nalezené pravidlo ve všech 21 políčkách to zasazené, i se směrem a zdrojem úhlu (u úhlu z pořadí vyjde pootočení o násobek 90° jinde, tabulka je táž).
- **Co test při 10 % nevidí:** řada → 4. prstenec o 100° (42,6 %). Pravidlo je nalezeno a pojmenováno, ale jeho skóre (19,10) nevyčnívá nad nejlepší pravidla zamíchaných kol. Proč zrovna tohle, jsem neměřila; nejspíš jeho výstupy leží na políčkách, kde šev sám táhne opačně (domněnka).
- **Proti širokému hledání:** tam pravidlo řada → 4. prstenec o 40° nebylo vidět při 7 ani 16 % slov a až při 37 % ano (v textu ruky 3; tady je kontrola v textu ruky 1, takže srovnání je jen řádové). Tady ho test vidí při 10,2 %. Část toho dělá menší rodina (720 pravidel místo 2 160; stará míra „z“ ho pak vidí při 19,9 % slov), část oříznutí.
- **Táž kontrola starou mírou „z“** (z téhož výpisu): při 10 % slov vidí 3 pravidla ze 7 (oba směry 4. prstenec → řada), u směru řada → 4. prstenec 16,8 až 87,2 %; při 20 % všech 7.
- **Volné φ pro řádek je vidět, jen když kolo píše celé řádky.** Roztroušená slova řádky neshlukují (při 10 % slov má řádek v průměru necelé jedno takové slovo) a test je vidí až od 40 %.
- **Druhá nula v kontrole nerozlišuje:** u řádku, kroku i stavu je pod 1 % už při 5 % slov, jenže u řádku a kroku je nízko i text bez zasazení (viz níž). Sílu proto čtu jen z hlavní nuly.

## Rukopis

Podíl kol se znaky rozdanými znovu, která mají statistiku stejnou nebo větší než skutečné kolo (v procentech). Šest čísel je šest podob textu: jak je psán / očištěný / opatrný řez / volný řez / samostatná slova / bucket. V závorce u průměru: kolik zamíchaných kol má týž průměr stejný nebo menší.

| část rodiny | kol | ruka 1 | ruka 2 | ruka 3 | průměr šesti podob: ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|---|---|---|---|
| stálé φ pro celý text | 2 000 | 38,4 / 38,6 / 8,5 / 20,5 / 19,6 / 15,4 | 37,6 / 42,2 / 94,5 / 81,3 / 55,8 / 40,1 | 92,1 / 85,7 / 35,9 / 60,7 / 9,4 / 6,4 | 24 % (16,9 %) | 59 % (59,9 %) | 48 % (47,1 %) |
| φ volné pro každou stránku | 500 | 23 / 33 / 58 / 67 / 42 / 51 | 83 / 85 / 50 / 57 / 75 / 82 | 55 / 48 / 39 / 38 / 29 / 36 | 46 % (45,0 %) | 72 % (73,6 %) | 41 % (40,0 %) |
| φ volné pro každý řádek | 80 | 98 / 90 / 19 / 85 / 82 / 81 | 51 / 28 / 26 / 51 / 66 / 16 | 14 / 100 / 65 / 92 / 100 / 39 | 76 % (91,2 %) | 40 % (35,0 %) | 68 % (86,2 %) |
| φ jako stav: krok po každém slově | 300 | 85 / 93 / 45 / 93 / 89 / 19 | 23 / 36 / 3 / 48 / 4 / 54 | 65 / 46 / 27 / 24 / 30 / 13 | 71 % (83,7 %) | 28 % (10,3 %) | 34 % (17,3 %) |
| φ nastavené prvním znakem řádku | 500 | 59 / 81 / 95 / 63 / 91 / 57 | 19 / 30 / 17 / 17 / 20 / 7 | 70 / 97 / 79 / 88 / 96 / 97 | 74 % (88,0 %) | 18 % (6,2 %) | 88 % (96,6 %) |

- **Stálé pootočení: nic.** Nejmenší políčko 6,4 % (ruka 3, bucket), ruka 1 přes šest podob 16,9 %. Nejlepší pravidlo skutečného kola je u ruky 1 ve čtyřech podobách „řada → 4. prstenec, geometrie, 116°“ (skóre 11,64 až 17,51); totéž pravidlo vyhrává i u ruky 2 (dvě podoby) a ruky 3 (jedna). Chytá tedy to, co mají švy rukou společné, a zamíchaná kola na to dosáhnou stejně.
- **Ruka 1, která kolo psala, nevyčnívá** v žádné části (16,9 až 91,2 % přes šest podob).
- **Stránka, řádek, stav z prvního znaku řádku: nic.** Nejmenší políčka 23 %, 14 % a 7 %.

### Stopa: krok po slově u ruky 2

Vybraná po prohlédnutí z 90 políček. Ruka 2, opatrný řez 3,0 % a samostatná slova 4,0 % (z 300 kol); druhá nula v obou pod 1 %. Proti tomu, že by to bylo pravidlo kola: nejlepší pravidlo je v každé podobě jiné (jak je psán a očištěný: −2 místa, 140°; opatrný řez: +2 místa, 190°; volný řez: −1 místo, 56°; samostatná slova: +1 místo, 32°; bucket: −1 místo, 52°; vše 4. prstenec → řada, geometrie, od začátku řádku), statistika je malá (4,04 a 4,35; zasazené pravidlo při 10 % slov dává 6,66) a ruka 2 přes šest podob má 10,3 %. Krát 90 políček z toho nic nezbude.

### Druhá nula: první znaky rozdané znovu

Skutečné kolo, 100 rozdání; procento rozdání se statistikou stejnou nebo větší.

| část rodiny | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| φ volné pro každý řádek | 0 / 0 / 24 / 38 / 37 / 10 | 51 / 51 / 44 / 18 / 83 / 33 | 18 / 17 / 44 / 42 / 21 / 7 |
| φ jako stav: krok po každém slově | 8 / 24 / 3 / 7 / 5 / 0 | 6 / 5 / 0 / 10 / 0 / 3 | 36 / 18 / 8 / 5 / 9 / 10 |
| φ nastavené prvním znakem řádku | 21 / 49 / 37 / 24 / 46 / 34 | 26 / 19 / 8 / 7 / 35 / 10 | 55 / 90 / 73 / 79 / 88 / 72 |

Pod 5 % je 7 políček z 54 (náhodou 2,7): krok u ruky 1 (opatrný řez, bucket) a ruky 2 (opatrný řez, samostatná slova, bucket), řádek u ruky 1 (jak je psán, očištěný). Tatáž políčka proti zamíchanému kolu: 45, 19, 3, 4, 54, 98 a 90 %. Čtu to tak, že **první znak slova závisí na místě slova v řádku a řádky se v tom liší víc, než dá šev sám, a že to vidí každé kolo stejně**: pravidlo s krokem je totiž tabulka švu, která se mění s pořadím slova, a takovou závislost zachytí s jakýmkoli rozdáním znaků. O kole to nic neříká; o textu to říká to, co už víme jinak (jednotkou je řádek), a tady to není změřené tak, aby se to dalo zapsat jako fakt.

### Geometrie proti pořadí

Průměr šesti podob každé ruky (ruka 1 / 2 / 3), jen pravidla s úhlem z geometrie a jen s úhlem z pořadí:

| část rodiny | geometrie | pořadí |
|---|---|---|
| stálé φ pro celý text | 19 / 61 / 75 % | 27 / 32 / 25 % |
| φ volné pro každou stránku | 46 / 72 / 41 % | 29 / 45 / 29 % |
| φ volné pro každý řádek | 80 / 64 / 68 % | 62 / 27 / 66 % |
| φ jako stav: krok po každém slově | 70 / 23 / 29 % | 50 / 56 / 50 % |
| φ nastavené prvním znakem řádku | 71 / 9 / 78 % | 49 / 61 / 70 % |

**Líp nevyšlo ani jedno.** Třicet průměrů, nejmenší 9 % (stav, ruka 2, geometrie), žádný pod 5 %. V kontrole test vidí zasazená pravidla obou druhů stejně a zdroj úhlu pojmenuje správně.

## Kolik se zkoušelo

- Pravidel: 720 + 8 640 + 1 440 s parametrem, k tomu volné pootočení pro stránku (4 × 180) a pro řádek (4 × 90). Na každém z 18 textů.
- **Hlavní nula:** 90 políček (část rodiny × ruka × podoba textu), pod 5 % dvě (náhodou 4,5). Nejmenší 3,00 %, krát 90 políček 270 %, tedy nic. Pět nejmenších: 3,00 a 4,00 % (krok, ruka 2), 6,40 % (celý text, ruka 3, bucket), 7,40 % (stav, ruka 2, bucket), 8,50 % (celý text, ruka 1, opatrný řez).
- **Druhá nula:** 54 políček, pod 5 % sedm (náhodou 2,7). Nejmenší méně než 1 % ze 100 rozdání, krát 54 políček méně než 54 %; víc počet rozdání nerozliší.
- Míra pro stálé φ byla vybraná ze čtrnácti zkoušených, na zasazených textech (viz níž); na rukopisu se pustila jen ta jedna.

## Předpověď

Před prvním během (docstring skriptu): rukopis nic, nejmenší podíl krát 90 políček nad 5 %, druhá nula souhlasí; kontrola vidí stálé φ od 10 % slov mírou pořadí (ne „z“) a pojmenuje pootočení; krok a stav od 5 %; stránku od 20 %; řádek ne pod 40 %; geometrie a pořadí se neliší.

- **Rukopis: vyšlo** (nejmenší 3,00 %, krát 90 políček nic).
- **Druhá nula souhlasí: nevyšlo.** Vidí závislost prvního znaku na místě v řádku; s kolem to nesouvisí, ale čekala jsem ticho.
- **Míra pořadí: nevyšlo.** Byla horší než „z“ (první výpis); síla přišla až s oříznutými odchylkami, a od 10 % jen u 6 pravidel ze 7.
- **Krok od 5 %: nevyšlo** (od 10 %). **Stav od 5 %: vyšlo.** **Stránka od 20 %: vyšlo** (celé stránky od 12 %).
- **Řádek ne pod 40 %:** pro roztroušená slova vyšlo (od 40 %), pro celé řádky ne (od 9 %); na druhou podobu zasazení jsem před během nepomyslela.
- **Geometrie a pořadí se neliší: vyšlo.**

## První verze, která neměla sílu

`data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt`: jen zasazené texty, rukopis se nepočítal; 300 kol. Míra pro stálé φ byla průměrné pořadí výstupů pravidla mezi prvními znaky po každém posledním znaku. Zasazená pravidla viděla hůř než „z“: 40° při 10 a 20 % slov 96,3 a 17,0 % („z“ 84,7 a 1,0 %), 130° při 10 % 17,7 % („z“ pod 0,3 %), 200° při 20 % 6,7 % („z“ pod 0,3 %). Strop té míry je nízko, protože pravidlo čte jen asi sedm posledních znaků. Pak jsem na týchž třech pravidlech zkusila čtrnáct měr (bez výpisu, pořád bez rukopisu) a vybrala oříznuté odchylky políček. Protože byla vybraná na těch třech pravidlech, pojmenovala jsem čtyři další dřív, než jsem je zasadila; sílu čtu z nich (3 ze 4 při 10 % slov, 4 ze 4 při 20 %).

## Meze

- **Pod 10 % slov test stálé pootočení nevidí** a při 10 % jedno pravidlo ze sedmi také ne. Kolo, které by řídilo dvacetinu slov, tímhle vyloučit nejde.
- **Kontrola je jen v textu ruky 1, jak je psán.** Ostatní texty jsou stejně velké nebo větší, ale mají jiný šev; sílu pro ruce 2 a 3 jsem neměřila.
- **Zasazené pravidlo dává všechny své výstupy stejně často** a jeho slova jsou rozptýlená po textu. Pravidlo, které by se drželo jen u jednoho dvou posledních znaků, vypadá jako šev sám a test ho nepozná.
- **Jen řada a čtvrtý prstenec.** První a třetí prstenec proti čtvrtému jsem nezkoušela (rodina by se zdvojnásobila).
- **Pravidlo mluví nejvýš o 35 až 50 % švů**; chybí `q`, `ch`, `sh` na začátku slova a `n` na konci, na kole nestojí.
- **Krok jen ±1 až ±3 místa**, počítaný od začátku řádku nebo stránky; stav jen první znak řádku. Stav „poslední znak slova o dvě zpět“ je v širokém hledání (tam stopa 1), tady ne.
- **Nula rozdává znaky mezi všechna místa prstence.** Přísnější nulu širokého hledání (jen mezi místa téhož druhu) jsem nepouštěla.
- **Řádek má 80 kol** (rozlišení 1,25 %), krok 300, druhá nula 100 rozdání. Šest podob textu není šest nezávislých měření.
- **Čtení kola je jedno** (RemoteFox); druhá čtení čtvrtého prstence jsem nezkoušela.
- Bez recenze.

## Co bych zkoušela dál

1. **Sílu pod 10 %** už míra nezvedne; zvedla by ji ještě menší rodina (jeden směr a jeden zdroj úhlu řečený předem: 180 pravidel) nebo test, který nečte tabulku švu, ale to, co by kolo dělalo navíc (například že slova psaná kolem se v řádku drží u sebe).
2. **Stopa ruky 2 u kroku** s 2 000 koly a s otázkou řečenou předem: drží jedno pravidlo ve všech šesti podobách? Teď nedrží.
3. **Závislost prvního znaku na místě v řádku** změřit zvlášť a bez kola (které místo řádku, které znaky), ať se ví, co přesně druhá nula vidí.
4. **Kontrola v rukou 2 a 3** a přísnější nula (`--within` širokého hledání).

## Soubory

`scripts/archive/analysis/wheel_two_rings.py`, `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt` (konečný běh, 294 s, bez `Pool`, BLAS na dvou vláknech), `data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run_first.txt` (první verze, jen kontroly).
