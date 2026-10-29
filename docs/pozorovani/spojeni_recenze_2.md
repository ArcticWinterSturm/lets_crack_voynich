# Nezávislá recenze zápisů I77 až I81 a ranního souhrnu (8. 10. 2026, 7:35 až 7:50)

Zadání: hledat, co je špatně. Četla jsem řádky I77 až I81 v `docs/FAKTA.md`, jejich zápisy ve `remotefox_analyza_kola_pokusy.md`, oddíl 8. 10. 2026 v `ZMENY.md`, seznam odkazů v `EXPERIMENTY.md`, souhrn „Kde to stojí (8. 10. ráno)“ a zbytek stránky `remotefox_analyza_spojeni_dokumentu.md`, skripty a výpisy. Do skriptů, výpisů ani dokumentů jsem nesáhla; tenhle soubor je jediný, který jsem zapsala.

**Čísla řádků platí pro commit `cc014b0`** (7:44). Ten přišel během recenze: přepočítal teorie 9 a 10 skriptem (I82), přidal teorie 20 a 21 (I83) a v souhrnu založil skupinu „Stopy na hraně“. Dvě věci, které jsem do té doby měla jako nálezy (číslované znaky jako druhé znaky odstavců bez znaku 195; stopa ruky 1 vedená pod „Co testy nevidí“), tím byly opravené a v nálezech nejsou. I82 a I83 jsem nerecenzovala.

Vlastní kontrolní počty (ad hoc, `/home/bystrousak/.claude/jobs/18963875/tmp/check2_*.py`; importují funkce skriptů, nic nepřepisují) jsou označené **„vlastní počet“**. Co je jen ze čtení kódu a výpisu, je označené **„čtením“**.

## Krátce

- **Jedna špatná nula, která mění výsledek:** I77, teorie 18 („slov sloupce psaných položkami kola je tolik, kolik dá četnost“). Čekaný počet je vzatý z podílu běžícího textu, a patnáct slov sloupce jsou skoro samá vzácná slova. Proti stejně častým slovům knihy jsou to 3 slova proti 0,5 až 0,7 čekaným (0,8 až 1,8 %).
- **I79 unese „jeden tvar“, ne „a to `r`“.** Kontrola pro samostatně stojící `s` jsou dvě dlaždice a jedna z nich má ocásek. Pro I70 z toho plyne totéž, co zápis tvrdí (7 slov z 15 při kterémkoli jednotném čtení); pro I81, I80 a souhrn ne.
- **Stopa I81 nestojí na pravidle čtení, ale na jediné položce prstence:** slovo `teodar` dvě místa za `y`. Bez něj 6,7 a 12,2 %. Chybu v kódu jsem nenašla, oprava nuly je správná.
- **V souhrnu mají dvě odrážky „Co drží“ víc, než nese zápis** (háčky jako `r`; šablona bez „vybráno po prohlédnutí“) a tři odrážky „Co padlo“ říkají „nic“ za testy bez kontroly, bez výhrady o ruce 1 nebo o znacích s jediným řádkem.
- **I80 a I78:** v tom, co jsem přečetla, chyba není; u I80 je síla podaná o kousek lépe, než ji nesou pravidla, na kterých se míra nevybírala (3 ze 4, ne 6 ze 7). Kód I80 jsem celý nečetla.

## Nálezy od nejzávažnějšího

### 1. Souhrn „Kde to stojí (8. 10. ráno)“ proti zápisům (vážný, protože se čte jako první)

**Kde.** `remotefox_analyza_spojeni_dokumentu.md:9` až `:36`.

| odrážka souhrnu | řádek | opora | co je navíc nebo chybí |
|---|---|---|---|
| Co drží: zvláštní znaky 169, 172, `sh` | `:13` | I71 | drobnost: 169 ve třetím prstenci je čtení z téže noci, ne údaj přepisu (`docs/FAKTA.md:302`); souhrn to neříká |
| Co drží: sedm slov je jedna šablona, „každé stojí právě u dvou znaků a pět z nich má svou poslední souhlásku mezi nimi“ | `:14` | I77 | chybí „vybráno po prohlédnutí“ a „slabé“, které má FAKTA; druhá půlka je z větší části I25; nález 5 |
| Co drží: tři řádky na `sair` jsou druhé řádky odstavců | `:15` | I82 (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:36`, `:40`) | sedí s výpisem; vzor vybraný po prohlédnutí na třech řádcích, což souhrn neříká |
| Co drží: dvojice značek jsou běžné sousední dvojice písma, „u každé ruky“ | `:16` | I76 | drží; u ruky 3 p až 0,068 a ruka 5 p nemá (`remotefox_analyza_kola_pokusy.md:2324`, `:2325`) |
| Co drží: háčky „jsou jeden znak, `r`“ | `:17` | I79 | „jeden tvar“ ano, „`r`“ ne; nález 2 |
| Co padlo: sloupec slov na čtvrtém prstenci | `:21` | I70, I79 | drží (vlastní počet v nálezu 2) |
| Co padlo: znak před řádkem jako nastavení | `:22` | I72 | devět ze šestnácti znaků f66r má jediný řádek a tam test nevidí nic (stránka `:77`); „padlo“ platí jen pro znaky s více řádky |
| Co padlo: šev jako krok po prstenci nebo řada a čtvrtý prstenec proti sobě | `:23` | I75, I80 | bez „u rukou 2, 3 a 5“ a bez „od desetiny až pětiny slov“; o pět řádků níž (`:28`) stojí krok po prstenci u ruky 1 jako stopa |
| Co padlo: řádky jako varianty věty, znaky jako varianty slova, sloupec jako běžící text, čtvrtiny, nápisy středu, paprsky: „nic“ | `:24` | I78, I77, I73; paprsky jen rychlé počty teorií 6 a 7 | I77 a I78 nemají kontrolu se známou odpovědí (oba zápisy to říkají a mají „slabé“); podle pravidel projektu „padlo slabě“. Teorie 6 a 7 nemají skript ani výpis. Sílu teorie 15 jsem dopočítala (nález 5): asi polovina |
| Stopy na hraně: krok o dvě místa u ruky 1, „jen když se slovo prstence čte svým prvním glyfem“ | `:28` | I81 | stojí na jednom slově prstence, ne na pravidle čtení; nález 4 |
| Stopy na hraně: znak jako počet | `:29` | I83 | nerecenzováno |
| Stopy na hraně: 169 a 172 u druhých řádků odstavců na `t`, 195 ne (0,60 %) | `:30` | I82 (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:28`) | sedí s výpisem |
| Co testy nevidí: pootočení pod desetinu slov | `:34` | I80 | drží; nález 6 |
| Co testy nevidí: záměna podle stavu | `:35` | I76 | drží |
| Co testy nevidí: stav jinde než v řádku, stránce a prvním znaku řádku | `:36` | I80 (meze) | drží |
| **chybí:** slova sloupce psaná položkami kola | – | I77, teorie 18 | po opravě nuly patří mezi „Stopy na hraně“; nález 3 |

**Jak opravit.** U háčků „jeden tvar“ bez „`r`“. K šabloně dopsat „vybráno po prohlédnutí“. K „Co padlo“ u švu dopsat „u rukou 2, 3 a 5, od desetiny slov“, u znaku před řádkem „u znaků s více řádky“. „Nic“ u I77 a I78 nahradit „nic, bez kontroly“. Do „Stopy na hraně“ přidat teorii 18.

**Jak moc to mění závěr.** První věta souhrnu (pravidlo nenalezeno) drží. Z pěti věcí „Co drží“ zůstávají bez výhrady dvě (zvláštní znaky; dvojice jako běžné písmo), `sair` s výhradou výběru po prohlédnutí.

### 2. I79: čtenáři nesou „jeden tvar“; „a to `r`“ kontrola nenese (vážný až střední)

**Kde.** `docs/FAKTA.md:310` (nadpis „jsou jeden tvar, a to `r`“); `remotefox_analyza_kola_pokusy.md:2254` (tučný výsledek, „kontrola prošla“); `ZMENY.md:17`; `EXPERIMENTY.md:586` („ano, `r`; … kontrola na známých znacích prošla“, bez výhrady); stránka `:17`, `:52`, `:118`, `:119`.

**Arch okem (vlastní pohled na `images/teorie/f57v_hacky_naslepo.jpg`).** S kódováním souhlasím u všech 24 dlaždic; M (106°) je vybledlá šikmá čára s kaňkou a dala bych jí „nejde říct“ (čtenáři si u ní sami dali jistotu 2, 2, 2, 1; `data/f57v_hook_shapes_raters.tsv:14`, `:38`, `:62`, `:86`). Háčky E, R, S, U (282°, 70°, 24°, 137°) jsou si navzájem podobné k nerozeznání: hladký oblouk dolů doleva zakončený kaňkou. Že je to jeden tvar, beru.

**Co je špatně.**

- **Rys „ocásek, nebo miska“ odděluje `s` na začátku slova od znaků, které stojí samy, ne `s` od `r`.** Ze sedmi misek stojí šest na začátku slova, napojené na další znak (D, F, L, O, P, Q). Samostatně stojící `s` se známým čtením jsou na archu dvě: C (miska) a A (ocásek, všichni čtyři; `data/results/2026-10-08_f57v_hook_shapes/f57v_hook_shapes_run.txt:5`, `:7`). Kontrola pro otázku, o kterou jde (samostatný znak: `r`, nebo `s`?), je tedy 1 ze 2. Zápis to má v mezích (`remotefox_analyza_kola_pokusy.md:2269`), tučný výsledek a čtyři další místa říkají „kontrola prošla“ a „je to `r`“.
- **Stránka kontrolu podává výběrem:** „`s` z prvního prstence misku (C, D, F, L, O, P, Q)“ (`:119`). Dlaždice A, jediné další samostatné `s`, je ze třetího prstence a ve větě chybí.
- **A vypadá jako háčky čtvrtého prstence** (stejný oblouk s malým zakončením dole). Zápis z toho vyvozuje, že `s y` ve třetím prstenci je `r y` (`remotefox_analyza_kola_pokusy.md:2266`). Stejně dobře z toho plyne opak: samostatné `s` na kole má ocásek a háčky čtvrtého prstence můžou být všechny `s`. Mezi těmi dvěma čteními arch nerozhoduje.
- **Druhý rys, na který se nikdo neptal:** `r` řady mají většinou ostrý lomený ocásek se zpětným tahem (H, K, N, V, W, X), háčky čtvrtého prstence hladký oblouk s kaňkou (E, R, S, U; podobně A a T). To je můj dojem z jednoho archu, ne měření; říká ale, že „jako `r` řady“ otázka nezměřila.
- **Čtyři čtenáři jsou jeden čtenář čtyřikrát** (běhy jednoho modelu s rysem zadaným předem); „shoda 24 z 24“ je opakovatelnost, ne nezávislost. FAKTA to říká, souhrn a `EXPERIMENTY.md:586` uvádějí shodu jako doklad.

**Plyne z toho, co zápis tvrdí o I70? Ano (vlastní počet).** Pro I70 stačí „jeden tvar“. Sloupec slov proti čtvrtému prstenci, nejlepší začátek, 20 000 přeházení, funkcemi `f66r_wheel_match`:

| čtení háčků | proti směru hodin | přeházení | stejně nebo víc | po směru hodin |
|---|---|---|---|---|
| jako v přepisu | 8 z 15 (od 70°) | 4,47 | 0,035 % | 5 z 15 |
| tři háčky `s` čtené `r` (I79) | 7 z 15 (od 70°) | 4,25 | 0,280 % | 5 z 15 |
| tři háčky `r` čtené `s` | 7 z 15 (od 70°) | 4,56 | 0,760 % | 4 z 15 |

Krát 388 porovnání je to v obou jednotných čteních nic. **Číslo „0,48 %“ v I79 ale z výpisu I79 není:** je z kalibrace pro dva háčky (`data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt:30`, 0,477 %), ne pro tři, které I79 našel; pro tři je to 0,28 % (vlastní počet; `data/results/2026-10-08_f66r_wheel_match/f66r_wheel_match_run.txt:50` má pro příbuzné čtení 0,20 %). Závěr se tím nemění.

**Kam se „`r`“ propisuje.** Do I81 (řádek „háčky jako `r`“ je podaný jako opravené čtení; nález 4), do mezí I80 („které jsou podle I79 `r`“, `remotefox_analyza_kola_pokusy.md:2396`) a do souhrnu.

**Jak opravit.** Všude „jeden tvar; přepis je čte třikrát `r` a třikrát `s` a arch mezi `r` a `s` nerozhodl (ze dvou samostatných `s` má jedno ocásek)“. Kontrola, která by rozhodla: samostatně stojící `s` a `r`, jejichž čtení sporné není, od téže ruky (sloupec znaků f66r má `s` dvakrát a `r` jednou; samostatné znaky na f49v), aspoň po šesti, a k otázce na spodek přidat otázku na zakončení (lomený tah, nebo oblouk).

**Jak moc to mění závěr.** I70 nic (nález to není při obou čteních). Padá „a to `r`“ jako změřený fakt a s ním pořadí „opravené čtení“ v I81.

### 3. I77, teorie 18: „tolik, kolik dá četnost“ je ze špatné nuly (střední; mění výsledek zkoušky)

**Kde.** `scripts/archive/analysis/f66r_column_alone.py:350` až `:357`; `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:119` až `:122`; `docs/FAKTA.md:308` („čekáno 2,5 (47,8 %)“); `remotefox_analyza_kola_pokusy.md:2302`, `:2308`; `ZMENY.md:20` („tolik dá četnost“); `EXPERIMENTY.md:584` (teorii 18 nezmiňuje); stránka `:67` a `:229`.

**Co je špatně (čtením).** Čekaný počet je `15 × podíl slov běžícího textu psaných položkami kola` (12,6 % jednou položkou, 4,3 % dvěma až čtyřmi). Ten podíl nesou běžná slova (`ol` 554krát, `or` 390krát, `dy`, `dol`, `saiin`, `ar`). Slova sloupce běžná nejsou: pět z patnácti v knize vůbec není (`salf`, `fary`, `qotesy`, `qolsa`, `raral`), šest dalších stojí nejvýš šestkrát. Výpis sám uvádí o řádek výš, že z různých slov knihy je položkami kola psáno 0,6 % a 0,5 % (`:119`), tedy desetkrát až dvacetkrát míň, a zápis bere to větší číslo.

**Vlastní počet.** Pro každé slovo sloupce podíl slov knihy stejně častých (polovina až dvojnásobek výskytů; slova, která v knize nejsou, proti slovům s jedním výskytem), která jdou složit z položek kola stejným hledáním jako ve skriptu:

| srovnatelná slova | jednou položkou (viděno 1) | dvěma až čtyřmi položkami (viděno 2) | jakkoli (viděno 3) |
|---|---|---|---|
| stejně častá a o nejvýš jeden glyf jinak dlouhá | čekáno 0,40 (35 %) | čekáno 0,11 (0,46 %) | čekáno 0,51 (0,82 %) |
| jen stejně častá | čekáno 0,52 (43 %) | čekáno 0,17 (1,13 %) | čekáno 0,69 (1,84 %) |
| skript (podíl běžícího textu) | 1,9 (86,7 %) | 0,6 (13,4 %) | 2,5 (47,8 %) |

`saiin` jako položka prvního prstence překvapivé není (běžné slovo). Nezvyklé jsou `saly` (v knize třikrát, `sa` `l` `y`) a `dary` (`dar` `y` pozpátku) naráz.

**Jak opravit.** Nulu vzít ze slov stejné četnosti (nebo z různých slov knihy) a výsledek teorie 18 přepsat: „3 slova proti 0,5 až 0,7 čekaným (asi 1 až 2 %); `saiin` a `sa l y` byly vidět předem (postřeh RemoteFox), takže stopa, ne nález; patnáct slov“. Věty „tolik dá četnost“ na čtyřech místech stáhnout.

**Jak moc to mění závěr.** Z „ne“ na „stopa na hraně, viděná předem“. Je to jediná ze zkoušek I77 až I81, kde postřeh RemoteFox („v kruhu máme totiž taky `sa l y`“) zamítla nula, ne data. Definice srovnatelných slov je moje a zvolená po prohlédnutí; proto dvě.

### 4. I81: stopa stojí na jedné položce prstence, ne na pravidle čtení; „odpovídá dvanáctině švů“ je hrubý přesun (střední)

**Kde.** `docs/FAKTA.md:312`; `remotefox_analyza_kola_pokusy.md:2350`, `:2359`, `:2361`, `:2366`; `ZMENY.md:15`; `EXPERIMENTY.md:588`; stránka `:28` a `:89`.

**Kód (čtením a přepočtem).** Chybu jsem nenašla. Oprava nuly je správná: `orders` se losují jednou na čtení a jdou přes všech šest podob (`scripts/archive/analysis/wheel_ring4_step.py:81`, `:85`, `:88`); totéž u rukou 2 a 3 (`:106`, `:108`). Kroky −17 až +17 jsou všech 34 posunů na prstenci o 35 místech, výběr kroku je tedy zaplacený celý. Čísla ve FAKTA, `remotefox_analyza_kola_pokusy.md` a `ZMENY.md` sedí s výpisem (`data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run.txt:12` až `:15`, `:25` až `:27`, `:33` až `:40`, `:46`).

**Vlastní počet** (funkce skriptu, 2 000 rozdání, jiné semínko, průměr šesti podob, krok vždy +2):

| čtení (slovo prstence dává první glyf) | průměr skóre | zamíchané prstence stejně nebo líp | výpis |
|---|---|---|---|
| háčky jako v přepisu | 14,46 | 1,05 % | 0,75 % |
| tři háčky `s` jako `r` | 13,25 | 1,40 % | 2,25 % |
| všech šest háčků jako `s` | 15,45 | 0,10 % | – |
| jako v přepisu, jen slovo `teodar` nedává nic | 12,51 | 6,70 % | – |
| háčky jako `r`, jen slovo `teodar` nedává nic | 11,48 | 12,20 % | – |

**Co z toho plyne.**

- **Stopa pod 5 % stojí na jediné položce prstence.** Slovo `teodar` stojí dvě místa za `y` a dává `y`→`t` (126 proti 61,3). Ostatní slova prstence (`aiin`, `ar`, `dar`, `otodal`, `sheky`, `oteeody`) čtená prvním glyfem tam můžou zůstat a číslo je stejně 6,7 %, s háčky jako `r` 12,2 %. Zápis říká „stojí na jednom pravidle čtení“; přesněji stojí na jednom slově.
- **Dvě ze čtyř nesoucích dvojic jsou jedna známá věc.** `y`→`k` a `y`→`t` je vysoký znak po `-y` (D18), a `k` s `t` jsou volné tvary. Prstenec má `y` dvakrát, jednou dvě místa před `k`, jednou dvě místa před `teodar`. Nula to započítává (rozdává tytéž položky), takže procento je v pořádku; věta „krok říká šev ruky 1“ ale znamená „prstenec má `y` dvakrát dvě místa před vysokým znakem a `l` dvě místa před `d`“.
- **„S háčky jako `r` je to slabší“ čísla nenesou.** 0,75 a 2,25 % ve výpisu, 1,05 a 1,40 % u mě: při 2 000 rozdáních je nejistota každého čísla asi ±0,4 až 0,6 bodu a obě čtení se neliší. Se všemi šesti háčky jako `s`, což arch I79 nevylučuje (nález 2), je to 0,10 %. Čtení háčků tedy číslem hýbe mezi 0,1 a 2 %; to je další volba, kterou nikdo neřekl předem.
- **„Odpovídá pravidlu, které by řídilo zhruba dvanáctinu švů“ (`remotefox_analyza_kola_pokusy.md:2361`, `ZMENY.md:15`, stránka `:89`).** Skutečný přebytek je 1 046 − 682,2 = 364 švů z 9 004, tedy 4,0 % (`data/results/2026-10-08_wheel_ring4_step/wheel_ring4_step_run.txt:46`; počet švů vlastní počet). Kontrola při 4,2 % přesunutých švů dává medián 40,7 % a vidí 1 kolo z 10 (`:25`). Ruka 1 má tedy číslo, jaké zasazené pravidlo dává až při dvojnásobném přesunu, protože její přebytek sedí v několika těžkých políčkách švu, ne rovnoměrně. `planted` navíc počítá přesun hrubě, i s tím, co už na cíli stálo (`scripts/archive/analysis/wheel_ring4_step.py:168` až `:171`). Kontrola říká, od kdy test vidí; neříká, kolik švů by pravidlo u ruky 1 řídilo.
- **„Jsou to nejsilnější dvojice švu ruky 1 vůbec“ (`remotefox_analyza_kola_pokusy.md:2359`) sedí zhruba** (vlastní počet): podle přebytku jsou `l`→`d`, `y`→`k`, `y`→`t` druhá, třetí a pátá; první je `y`→`q` (405 proti 256,1), které na kole být nemůže.

**Jak opravit.** „Stopa stojí na slově `teodar` dvě místa za `y` (bez něj 7 až 12 %) a na tom, že prstenec má `l` dvě místa před `d`; `y`→`k` a `y`→`t` jsou D18. Čtení háčků číslem hýbe mezi 0,1 a 2 %.“ Větu o dvanáctině švů nahradit „test vidí zasazený krok od 8 % přesunutých švů; přebytek u ruky 1 je 4 % švů“.

**Jak moc to mění závěr.** Směr ne (stopa na hraně, jedno políčko rodiny I75). Zužuje se, na čem stojí: z „pravidla čtení“ na jedno slovo. Otázka, která by rozhodla, pak není „proč má slovo prstence dávat první glyf“, ale „proč právě `teodar`“.

### 5. I77, teorie 16 a 17: dvě věci, které „drží“, jsou jedna tabulka viděná předem; jedna z nich je z větší části I25; „počet znaků = počet řádků“ nesedí s výpisy (menší až střední)

**Kde.** `docs/FAKTA.md:308`; `remotefox_analyza_kola_pokusy.md:2302`, `:2306`, `:2307`, `:2310`; `ZMENY.md:20`; `EXPERIMENTY.md:584`; stránka `:14` (souhrn), `:65`, `:66`, `:226`, `:227`.

**Co je špatně (čtením).**

- **„Poslední souhláska mezi znaky u 5 ze 7 (0,4 %)“ je z větší části I25.** Čtyři z těch pěti slov (`rary`, `sals`, `salf`, `fary`) končí znakem, u kterého stojí; to je I25 (4 z 15), známé před nocí. Nové je jedno slovo (`saly`, `y` pod ním). 0,4 % vzniká omezením I25 na podmnožinu vybranou po prohlédnutí (šablona) a je to jedno z deseti čísel té tabulky (pět měr × všechna slova a slova se šablonou; `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:95` až `:99`); přes všech 15 slov je to 5,2 % (`:95`). FAKTA má „slabé, viděno předem“ a „navazuje na I25“; souhrn (`:14`) to podává jako druhou samostatnou věc, která drží.
- **„Všech sedm má právě dva znaky (0,56 %)“:** statistika „právě dva“ je zvolená podle tabulky; jako rozdíl průměrů je to 19,0 % (`:84`). Zápis to říká, souhrn ne.
- **„Počet znaků u slova je zároveň počet řádků, které slovo zabírá“ (`docs/FAKTA.md:308`, `remotefox_analyza_kola_pokusy.md:2310`, `ZMENY.md:20`) neplatí u dvou slov, a obě mají šablonu.** Znaků je 34, řádků 32. Řádky podle slova sloupce: 2, 2, 3, 2, 3, 2, 2, **1**, 3, 2, **1**, 3, 2, 3, 1 (`data/results/2026-10-08_f66r_lines_alike/f66r_lines_alike_run.txt:34`); znaky: 2, 2, 3, 2, 3, 2, 2, **2**, 3, 2, **2**, 3, 2, 3, 1 (`data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:5` až `:19`). Bez řádku jsou `o` u `fary` a `t` u `doly` (`data/results/2026-10-08_f66r_paragraphs/f66r_paragraphs_run.txt:11`). V řádcích má sedm slov se šablonou 2, 2, 2, 2, 2, 1, 1. „Právě dva znaky“ je tedy vlastnost sloupce znaků, ne počtu řádků, a výhrada „může to být rozvržení listu“ je podaná větou, která neplatí.

**Teorie 15 (běžící text): síla (vlastní počet).** Zápis kontrolu nemá. Stejné skóre švu na patnácti slovech knihy jdoucích za sebou (dva sousední řádky; 163 vzorků) vyjde pod 5 % v 51 % případů, na osmi slovech jednoho řádku ve 33 %. Skutečný běžící text by tedy test poznal asi v polovině případů; „sloupec není běžící text“ (71,8 %) je „padlo slabě“, jak má zápis, ne „nic“ bez výhrady, jak má souhrn (`:24`).

**Vyhlazení (`scorer`, `scripts/archive/analysis/f66r_column_alone.py:210` až `:224`).** Pět přičtených k viděnému i čekanému počtu: dvojice dvou vzácných glyfů dává skóre u nuly (`f`→`f` −0,01, `a`→`x` 0,26; `data/results/2026-10-08_f66r_column_alone/f66r_column_alone_run.txt:73`, `:78`). Artefakt první verze je pryč; čtením sedí.

**Jak opravit.** V souhrnu a na stránce: „sedm slov má jednu šablonu (drží i po recenzi); že mají právě dva znaky a že pět z nich končí jedním ze svých znaků, je vybráno po prohlédnutí a to druhé je z větší části I25“. Větu o počtu řádků opravit podle výpisů.

**Jak moc to mění závěr.** Šablona sama (první recenze, 7 slov u žádné ze 116 patnáctic) drží. Z „drží tři věci o šabloně“ zbývá jedna a dvě stopy.

### 6. I80: síla je podaná včetně pravidel, na kterých se vybírala míra; každý řádek kontroly je jeden zasazený text (menší)

**Kde.** `docs/FAKTA.md:311`; `remotefox_analyza_kola_pokusy.md:2376`, `:2390`; `ZMENY.md:16`; stránka `:88`.

**Co je špatně (čtením výpisu a docstringu; kód jen zčásti).**

- **„Od 10 % slov u 6 pravidel ze 7“ míchá tři pravidla, na kterých se míra vybírala ze čtrnácti, se čtyřmi odloženými.** Docstring říká, že síla se čte z odložených (`scripts/archive/analysis/wheel_two_rings.py`, oddíl „Changed“). Z těch vidí test při 10 % tři ze čtyř (`data/results/2026-10-08_wheel_two_rings/wheel_two_rings_run.txt:62`: 42,6 %, nevidí; `:66`, `:70`, `:74` vidí, poslední s 3,6 %) a při 20 % všechny čtyři. Nadpis FAKTA („od 10 až 20 % slov“) to unese; „6 ze 7“ ne.
- **Jedna realizace na řádek, jen ruka 1, jen text, jak je psán;** zamíchaný text je taky jeden na každou část (14,4 / 35,4 / 85,0 / 27,0 / 8,8 %; `:101` až `:105`). Totéž vytkla první recenze u I75. Zápis to v mezích má.
- **Při 5 % slov hlásí míra vzácnost pod 5 % u tří zasazených textů ze sedmi, ale s jiným pravidlem, než bylo zasazeno** (`:49` 4,9 %, `:57` 3,7 %, `:69` 0,8 %). Zápis to čte přísně („při 5 % žádné“), což je v pořádku; znamená to ale, že „pod desetinou nevidí“ je opatrný odhad, ne ostrá mez.
- **90 políček nezávislých není** (šest podob jednoho textu); „náhodou 4,5“ je horní odhad. Na závěru to nic nemění.

**Čísla ve FAKTA proti výpisu:** sedí (`:149` až `:153`; 3 a 4 % u kroku ruky 2, 10,3 % přes šest podob).

**Jak opravit.** „U 3 ze 4 pravidel, na kterých se míra nevybírala (u všech 4 od 20 %); jeden zasazený text na řádek.“

**Jak moc to mění závěr.** Nemění; „od 10 až 20 % slov platí, pod tím otevřené“ drží.

### 7. Drobnosti

- **`EXPERIMENTY.md:586`** je nejsilnější znění I79 v repozitáři („ano, `r`; … kontrola na známých znacích prošla“) a nemá žádnou z mezí zápisu.
- **`remotefox_analyza_kola_pokusy.md:2396` a `docs/FAKTA.md:311`** berou „háčky jsou `r`“ jako dané („které jsou podle I79 `r`“).
- **Řádky I77, I78, I79 a I80 v `docs/FAKTA.md` nemají značku výhrady,** ačkoli I77 a I78 mají v nadpisu „slabé“ a všechny „bez recenze“. I81 ji má.
- **I78, počet slov:** poslední řádek při novém naplnění bere všechna zbylá slova (`scripts/archive/analysis/f66r_lines_alike.py`, `filled`), což může rozptyl naplnění zvedat a poměr tlačit pod 1 (předpověď, která nevyšla, 0,73 až 0,77). Mezi stránkami se měří stejně, takže pořadí f66r (20. až 56. z 90) to neovlivní. Nepřepočítáno.

## Co se nepotvrdilo (podezření, která jsem prověřila)

- **I81, nula:** podezření, že průměr přes podoby pořád míchá nezávislá rozdání, neplatí; opravený běh jsem reprodukovala (1,05 a 1,40 % proti 0,75 a 2,25 %, v mezích šumu 2 000 rozdání).
- **I81, rozdávání slov prstence:** skutečný prstenec má slova pohromadě, rozdaný rozptýlená; samostatných znaků, které mají o dvě místa dál slovo, je ve skutečném prstenci 4 a v rozdaném se čeká kolem 5,8. Nulu to nezvýhodňuje.
- **I79 → I70:** podezření, že se třemi háčky jako `r` najde hledání jiný, lepší začátek, neplatí (nejvýš 7 z 15 proti směru, 5 po směru).
- **I77, vyhlazení skóre švu:** po opravě sedí.
- **I78:** míra místa, nula (pořadí slov uvnitř řádku), pořadí mezi stránkami, bloky podle `paired_off`: čtením sedí; čísla FAKTA sedí s výpisem do posledního. Že je na f66r místo v řádku vidět (0,2 až 1,2 %), je vlastnost skoro každé stránky, jak zápis říká.
- **I80:** nula (znaky řady rozdané mezi 17 míst stejně ve všech čtvrtinách, položky čtvrtého prstence mezi místa), oříznutá míra a pojmenování pravidla (`near`): v přečtené části chyba není.

## Co jsem prošla jak hluboko

| co | hloubka |
|---|---|
| souhrn na pracovní stránce | každá odrážka proti zápisům I61 až I83 a proti výpisům I77 až I82; zbytek stránky přečten ve stavu před `cc014b0`, změny z něj v diffu |
| I81 | celý kód, oba výpisy, zápisy na všech místech; vlastní počet (reprodukce, tři další čtení, tabulka švu ruky 1) |
| I79 | celý kód, výpis, tabulka čtenářů, arch okem; vlastní počet k I70 (tři čtení háčků, oba směry) |
| I77 | celý kód a výpis; vlastní počet k teorii 18 (dvě definice srovnatelných slov) a k síle teorie 15. Teorie 14 jen čtením |
| I80 | docstring, výpis celý, čísla FAKTA proti výpisu; z kódu `framed`, `seams_of`, `planted_texts`, `over_wheels`, `labelled`, `turn_masks`, `Fixed`. **Nečteno:** `rewritten`, `ByPage`, `ByLine`, `Stepped`, `ByState`, `show_*` (asi 600 řádků); bez vlastního počtu |
| I78 | celý kód a výpis, `paired_off` čtením; bez vlastního počtu. Rozdíl proti verzi `paired_off` před refaktorem jsem neporovnávala |

Nedošlo na: přepočet I80 vlastním počtem; `docs/pozorovani/spojeni_dva_prstence.md` (jen výpis a zápis); teorie 6 a 7 (rychlé počty bez skriptu, zkontrolovat nejdou); I82 a I83 z commitu `cc014b0` (z I82 jen výpis proti souhrnu, kód nečtený; I83 vůbec).
