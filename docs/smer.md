# Kam míříme

Stav 26. 10. 2026 ráno. Z téhle stránky vychází každé další zadání: co o šifře víme, co je slepé, kam jdeme a co čeká na tebe. Kódy v závorkách jsou řádky [tabulek měření](FAKTA.md). Sílu říká slovo (platí / slabé / nerozhodnuto), hypotéza je označená jako hypotéza.

## Kde jsme

Slova na sebe nenavazují: z předchozího slova se další uhádnout nedá, ani o dvě až čtyři slova zpět (F1, F16, I171; platí). Přitom každé slovo nese kolem 10 bitů, tolik co slovo jazyka (I119, I204; platí). Přes mezeru projde jen šev: konec slova určuje, čím začne další slovo a jestli dostane vysoký znak, třeba po `-s` přijde `aiin` 7,5× častěji než náhodou (I145, D18; platí pro silné švy). Přes konec řádku nepřejde nic (E1). Slovo se skládá z předního rámu, jádra (vysoký znak `k`, `t`, `p`, `f` s během `e`) a zadního rámu a oba rámy se volí spolu (I190, I206; platí). Stránka má vlastní barvu: určuje hlavně jádro, tedy kolik `e` stojí u vysokého znaku a jestli `k`, nebo `t`, a pamatuje si jen sousední stránku (I112, I201, I202; platí). Pod naší hypotézou (text je výstup šifry, písař jen opisuje) je to nastavení šifry po stránkách, které se mění po malých krocích: sousední stránka je podobná, ob jednu už ne. To je tvoje věta ze 6. 10.: „jen otáčeli stránkovým kolem o moc malý počet, jakože sudá, lichá, o jednu, o dvě doprava“ ([analýza kola](../remotefox/remotefox_analyza_kola.md)). Kolo f57v s knihou souvisí: jeho znaky jsou právě ty, které kniha píše na okrajích slov a řádků (I44), a skupiny značek na prstencích 1 a 3 jsou ukázky švu (I90, 12 ze 14); obojí platí. Jako zásoba kusů, ze kterých se text opisuje, ale kolo nesedí (níž). Nevíme, který krok maže pořadí slov a jak se otevřené slovo převádí na šifrové; nemáme jediný pár „šifra a její čtení“.

## Co je vyloučené nebo slepé

- **Kolo jako materiál, ze kterého se slova opisují: čtyřikrát ne** (platí). Kusy rukopisu sedí na přeházeném kole stejně jako na pravém (I182). Delší kusy než jeden znak nedává kolo líp než náhodná slova knihy (I188). Slova nesdílejí žádné pravidlo skládání z položek kola (I197). Kódová slova z rámů kola vyjdou stejně jako z náhodné gramatiky (I206).
- **Záměna po písmenech** (latina znak za znak, i s pěti úpravami) nedá naráz délku slova, velikost slovníku a to, jak málo informace nese slovo uvnitř (I203, I204; platí).
- **Kolo otočené po každém písmenu** text se stavbou slov rukopisu nenapíše (I189; platí pro latinu a jeden klíč, homofony a jiné jazyky zkoušené nebyly).
- **Hrubá síla po programech kola na částečnou šifru nestačí.** Když program napíše jen část kusů a zbytek jsou cizí kusy (ty, které program nenapsal), zasazený program hledání nenajde už od 40 % cizích kusů; rukopis jich podle I140 má 82 až 89 % (I199; platí). Starší „ne“ z hrubé síly (I143, I148, I184) jsou proto jen nerozhodnuto.
- **Síto strojů** (podmínky, které musí splnit stroj píšící jako rukopis): kontrola neprošla. Podmínky se vybraly podle toho, co splní model písaře, a ne podle toho, co odliší mechanismus, takže síto řezalo písaře, ne stroj (I205; nerozhodnuto).
- **Přeházení slov samo** návaznost smaže, ale nevysvětlí, jak málo informace je uvnitř slova, ani barvu stránky (I200; zčásti).

## Co platí o slově (po noci 25./26. 10.)

1. **Úprava se nedělá po písmenech.** Jednotka slova nese jen 0,4 bitu nad to, co slovo potřebuje jako celek. Záměny po písmenech nesou 1,2 až 1,8, libovolný zkrácený kód 0,85 až 1,0 (I204; platí).
2. **Šifrové slovo má pevnou stavbu** (přední rám, jádro, zadní rám). Častá slova jsou krátká a vzácná dlouhá jako v latině, jenže to má každý generátor, který skládá slova z kousků, i bez obsahu (krátké řetězce vyjdou častěji samy), takže to samo nic neříká. S jazykem, a ne s náhodně generovanými slovy, sdílí rukopis to, jak moc se délky slov rozptylují kolem průměru (směrodatná odchylka dělená průměrem): rukopis 0,44, latina 0,49, náhodný generátor 0,82 (I207). Shodit by to mohl generátor bez obsahu, který délky slov vezme z latiny; zkoušený nebyl. Tvary mírně slučuje, 1 678 až 2 304 různých slov leží na spodním okraji latiny (I204, I206). Přední a zadní rám volí spolu (I206). Geometrie kola v tom nic nenese (I206). Všechny čtyři body platí.
3. **Pořadí slov smaže jakékoli přeházení od řádku výš** a nic to nestojí (I200; platí). **Stránka nastavuje jádro** a pamatuje si sousední stránku (I201, I202; platí).
4. Tvoje věta ze 6. 10. [„převedeš ho po [slovech, slabikách, písmenech], výstup je jedno slovo“](../remotefox/remotefox_teorie.md#postup-psani) má teď odpověď, zatím jako hypotéza složená z bodů 1 až 3: **po slovech nebo slabikách, ne po písmenech, a tvar výstupu dává pevná stavba slova.** Jestli jde o kódovou knihu (slovník), nebo o pravidlo nad slovem, tahle měření nerozliší.

**Atlas.** Slovo `qokeody` (na f66r 4×, tvoje čtení) se z kola složí dvěma kusy: `qok` je začátek položky `qokar` (prstenec 1, položka 40, 222°) a `eody` konec položky `oteeody` (prstenec 4, položka 32, 249°). Takhle jde rozložit skoro každé slovo listu: z 252 slov a variant f66r se 40 vezme celou položkou nebo jedním kusem a 141 z kusů bez jednotlivých písmen ([atlas](../data/wheel_atlas_f66r.md)). Rozklad sám proto nic nedokazuje. Kolo má skoro všechny kusy (I188) a pravidlo, které by slova sdílela, se nenašlo (I197).

**Totéž slovo, jiný počet `e`.** Slovo ruky 2 `qo[k]y` (v hranaté závorce vysoký znak i s během `e`): na f82r ho písař píše hlavně jako `qo[kee]y` (9×) a `qo[keee]y` (3×), v průměru 1,87 `e`; na f81v hlavně jako `qo[k]y` (4×), v průměru 0,50 ([výpis](../data/page_e_given_skeleton_run.txt)). Počet `e` tedy určuje stránka, ne slovo (I202). Na obrátce listu f80r → f80v skočí průměr z 0 na 1,6 ([výpis](../data/page_turn_jump_run.txt)), přes celou knihu ale obrátka listu nad rozlišením nic neukáže (I202).

## Kam míříme

1. **Najít přiřazení, které šifrovému slovu dá jeho tvar.** Kódová slova s pevnou stavbou, ale přiřazená jinak než „časté slovo = krátké“: častý typ dostane plný rám, rám se řídí jádrem, nebo se rám volí jako dvojice. *Co by rozhodlo:* jestli některé přiřazení trefí všech 11 vlastností rukou naráz (délka, slovník, informace uvnitř slova, vazba rámů, zákon zkratky). Když ano, máme tvar slova pro luštění; když ne, kódová kniha s pevnou stavbou odpadá a zbývá pravidlo nad slovem. *Čí:* tahle forma je od agentek (voynich-24 a controller), stojí na tvé větě ze 6. 10.
2. **Tahy na kole, které atlas ještě nemá.** Rám z dvojice značek s jádrem odjinud, počet `e` jako parametr s místem na kole, „co stojí pod čím po otočení“ (dvě kola na sobě) a směr zobáčků. Pak hledat pozpátku malé pravidlo, které složí slova jednoho řádku za sebou. *Co by rozhodlo:* jestli slova řádku sdílejí pravidlo víc než na kole s rozdanými položkami. Když ano, kolo nese pravidla přepisu; když ne a kontrola projde, je kolo jen abeceda nastavení. *Čí:* teze je tvoje (kolo jako návod, asi pět kroků na slovo, dvě kola po dvou pásech; `kolo_navod` v [rejstříku teorií](teorie/teorie.toml)), konkrétní tahy doplnila agentka. *Moje doplnění:* po čtyřech „ne“ čekám spíš „ne“. „Pod čím po otočení“ je ale jediný z tahů, který s otáčením kola počítá, a takhle zkoušený nebyl.
3. **Vnější kotva.** Roh f66r ve vyšším rozlišení, čtení latinkou psaného nápisu `u en mue clef` od někoho, kdo neví, co má vyjít, a paleograf na číslice f49v. *Co by rozhodlo:* jisté `mue clef` dá jediný pár „šifra a čtení“ a model z kroku 1 se na něm zkusí přímo. *Čí:* tvoje (12. 10.). Výpočet to skoro nestojí, čeká se dny, šance je nízká až střední.

Do rozhodnutí kroku 1 nepřidáváme do hrubé síly ani do síta nic nového ([TODO](../TODO.md)).

## Co čeká na tebe

- Staré úlohy síta s chybným čtením a mřížkou čekají na smazání; potřebuju tvoje ano.
- Přečíst f58r, f85r1 a f85r2. Šablony čekají ([f58r](../remotefox/cteni/f58r.txt) a [sken](../site/g/i/data/scans/f58r.jpg.html); [f85r1](../remotefox/cteni/f85r1.txt) a [sken](../site/g/i/data/scans/c_85r_part_part_of_85_86_foldout.jpg.html); [f85r2](../remotefox/cteni/f85r2.txt) a [sken](../site/g/i/data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg.html)). Tvoje čtení je zlatý standard; dokud ho nemáme, měří se tam strojový převod přepisu ZL.
- Paleograf na číslice 1 až 5 u sloupce f49v: psal je písař, nebo pozdější foliátor? Tvoje oko říká foliátor, rozhodnuté to není ([čísla](pozorovani/cisla.md)). Jde o to, jestli někoho shánět.

## Co se v noci změnilo v pořádku

[TODO](../TODO.md) má nahoře blok s prioritami: P0 vede k přečtení, P1 zúží hledání, P2 je kód a pořádek. Controller má „stůl“, pár malých souborů se sliby tobě a s tím, kdo na čem dělá, místo velkých dokumentů. Architektura po krabičkách (zdroje dat, výpisy, kontrola se zasazeným textem, rejstříky jako data; každá krabička s rozhraním, README a testy) má hotový návrh; první krabička (zdroje dat s tvým čtením jako výchozím) se staví.
