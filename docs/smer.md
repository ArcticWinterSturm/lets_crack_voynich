# Kam míříme

Stav 29. 10. 2026 (oddíl Kam míříme 6. 11.), srovnáno s [tvou teorií](../remotefox/remotefox_teorie.md) (přepsaná 26. 10. jako jeden dokument). Z téhle stránky vychází každé další zadání: co o šifře víme, co je slepé, kam jdeme a co čeká na tebe. Kódy v závorkách jsou řádky [tabulek měření](FAKTA.md). Sílu říká slovo (platí / slabé / nerozhodnuto), hypotéza je označená jako hypotéza.

## Kde jsme

Slova na sebe nenavazují: z předchozího slova se další uhádnout nedá, ani o dvě až čtyři slova zpět (F1, F16, I171; platí). Přitom každé slovo nese kolem 10 bitů, tolik co slovo jazyka (I119, I204; platí). Přes mezeru projde jen šev: konec slova určuje, čím začne další slovo a jestli dostane vysoký znak, třeba po `-s` přijde `aiin` 7,5× častěji než náhodou (I145, D18; platí pro silné švy). Přes konec řádku nepřejde nic (E1). Slovo se skládá z předního rámu, jádra (vysoký znak `k`, `t`, `p`, `f` s během `e`) a zadního rámu a oba rámy se volí spolu (I190, I206; platí). Jádro slova se mění se stránkou (kolo je pro stránku nastavené), hlavně kolik `e` stojí u vysokého znaku a jestli `k`, nebo `t`; podobná je jen sousední stránka (I112, I201, I202; platí). Pod naší hypotézou (text je výstup šifry, písař jen opisuje) je to nastavení šifry po stránkách, které se mění po malých krocích: sousední stránka je podobná, ob jednu už ne. To je tvoje věta ze 6. 10.: „jen otáčeli stránkovým kolem o moc malý počet, jakože sudá, lichá, o jednu, o dvě doprava“ ([analýza kola](../remotefox/remotefox_analyza_kola.md)). Kolo f57v s knihou souvisí: jeho znaky jsou právě ty, které kniha píše na okrajích slov a řádků (I44), a skupiny značek na prstencích 1 a 3 jsou ukázky švu (I90, 12 ze 14); obojí platí. Jako zásoba kusů v pevném vztahu bez klíče kolo nesedí (níž). Nevíme, který krok maže pořadí slov a jak se otevřené slovo převádí na šifrové; nemáme jediný pár „šifra a její čtení“.

Tvůj postup psaní (disky, abeceda na řadě, nastavení ze znaků po stránkách, protiznak a opis kusu, šev z poloh, občasné pootočení) stojí na [stránce teorie](../remotefox/remotefox_teorie.md#postup-psani) s osami, které doplnili agenti, a v rejstříku jako `postup_kolo_2026_10_26`. Zkouší se geometrickým hledáním se čtením zpět ([rodina](distributed/rodiny/geometricke_hledani.md); [jak](../remotefox/remotefox_teorie.md#jak-se-to-ma-vyzkouset)): stroj musí f66r přečíst zpátky do latiny s klíčem ze sloupce, proti třem nulám a podlaze Timma. Vlna 1 f66r nepřečetla (excess −94, plant se přečte; I223, slabé), popisky s klíčem z prvního písmene taky ne (I227, slabé); vylučuje to jen kombinace os vlny 1. Vlny 2 a 3 (disky a které prstence se točí, výstupní prstenec, počátek abecedy, zobáčky prstence 1, krok o počet `i` / `e`; `q` jako skok na `qokar`) f66r taky nepřečetly: „ne“ jen pro skoro úplnou šifru v 86 z 306 a 231 z 272 tříd, jinde slabé, a jen se vstupem na řadě prstence 2 (I238, I244); vstup na prstenci 4: vlna 2 f66r nepřečetla, „ne“ jen v 11 z 252 tříd (I246, slabé), vlna 3 běží. Znak u řádku jako otočení vnitřního disku: slabé, v praxi ne (I245). Teorii jako celku žádné měření „ne“ neříká. Předtesty: znak před řádkem: nerozlišitelné za švem, s náznakem u první jednotky 2. slova (+3,2 sd), popisky od čáry začátku to nepodporuje, slabě (I210).

## Pravidla programu (26. 10. večer)

Tři tvrdé podmínky na každý program kola; co je poruší, se nehledá:

- **P-A, jiný prstenec** (tvoje): mezi vstupem a výstupem aspoň jeden krok přes jiný prstenec. „Najdi znak, přiřaď písmeno, opiš vedlejší“ je ven („na to ti stačí hlava, doslova jen znát abecedu“). Útoky na mapu růžic z 26. 10. byly přesně tohle, jejich „nic“ postup nezkouší (I229).
- **P-B, žádné „najdi tentýž znak na prstenci“** (z dat kola): žádný prstenec nemá všech 17 znaků řady, `169v 170 171` stojí jen v řadě (I236). Takový program by 2 až 5 písmen ze 17 nezapsal. *Hypotéza (Fable):* znak řady bez protějšku je pokyn, ne písmeno.
- **P-C, `q` jen z `qokar`** (tvoje): `q` je na kole jednou, každé `q` knihy je odtud a slovo s `q` (13,9 % slov, I235) ukazuje, kde kolo stálo. Ze strojů vlny 1, vlny 2 a interpretu `q` nikdy nenapíše 63,5 %; celá vlna 1, celý prostor vlny 2 s místem 16 a počtem `i` ze stavu a ve vlně 2 každý stroj s výstupem z prstence 3. Vlna 2 proto čte dál jen stroje, které `q` napíšou.

Co z toho plyne navíc: stránkové kolísání počtu `i` (I220) zopakují ve vlně 2 jen stroje, které `q` nenapíšou. Stroj, který má obojí, zatím v prostoru není; počet `i` jako krok (tvoje „počet kroků kola nebo z jakého kola čteš“) se proto musí dostat ke strojům, které píšou `q`.

## Co je vyloučené nebo slepé

Podle [stránky](../remotefox/remotefox_teorie.md#co-data-opravdu-vylucuji-a-co-ne) jsou dva druhy čísel. **Inventářová fakta** (délky, počty typů, zákon zkratky, tvar rozdělení) přežijí překlíčování po stránkách, smí se měřit přes celou knihu a řežou jen tvar výstupu. **Stavová fakta** (vazba slov, společná pravidla poloh, hrubá síla s klíčem) se při nastavení po stránkách průměrují přes nastavení; přes knihu jsou k postupu slepá a jejich „ne“ není „ne“ pro teorii.

- **Kolo jako materiál v pevném vztahu: čtyřikrát ne** (platí; jiný tvar než postup, v něm je vztah kusů rozdíl písmen plus krok). Kusy rukopisu sedí na přeházeném kole stejně jako na pravém (I182). Delší kusy než jeden znak nedává kolo líp než náhodná slova knihy (I188). Slova nesdílejí žádné pravidlo skládání z položek kola (I197). Kódová slova z rámů kola vyjdou stejně jako z náhodné gramatiky (I206).
- **Pevná záměna po písmenech bez stavu** (latina znak za znak, i s pěti úpravami; jiný tvar) nedá naráz délku slova, velikost slovníku a to, jak málo informace nese slovo uvnitř (I203, I204; platí).
- **Kolo otočené po každém písmenu** text se stavbou slov rukopisu nenapíše (I189; platí pro výstup jedné jednotky, latinu a jeden klíč; kus na písmeno s otáčením je jiný tvar, nezkoušený).
- **Hrubá síla po programech kola na částečnou šifru nestačí.** Když program napíše jen část kusů a zbytek jsou cizí kusy (ty, které program nenapsal), zasazený program hledání nenajde už od 40 % cizích kusů; rukopis jich podle I140 má 82 až 89 % (I199; platí). Starší „ne“ z hrubé síly (I143, I148, I184) jsou proto jen nerozhodnuto. Od 6. 11. platí šifra bez výplně (cizí kusy nejsou), takže tenhle odstavec popisuje model, který jsme opustili. Hrubá síla s volným klíčem je navíc slepá: přeházené kolo vyrovná jiný klíč (I140, I199).
- **Síto strojů** (podmínky, které musí splnit stroj píšící jako rukopis): kontrola neprošla. Podmínky se vybraly podle toho, co splní model písaře, a ne podle toho, co odliší mechanismus, takže síto řezalo písaře, ne stroj (I205; nerozhodnuto).
- **Přeházení slov samo** návaznost smaže, ale nevysvětlí, jak málo informace je uvnitř slova, ani barvu stránky (I200; zčásti).
- **Další jiný tvar (vyloučeno):** kód s pevným tvarem slova (I207); graf postav jako jediný stav bez otáčení disku (`wheel_ring_state`); dvojlist jako jednotka nastavení (I209); pevný stav s pár homofony (I208).
- **Další slepé (nerozhoduje):** vazba slov přes knihu (měřidlo vrátí z pravdy 0,5 až 16 %, F1 ≈ 0 nevylučuje nic; I208); skládání slov z kusů (složit jde cokoli); popisky jako důkaz nastavení (I28, I29).

## Co platí o slově (po noci 25./26. 10.)

1. **Úprava není pevná záměna po písmenech.** Jednotka slova nese jen 0,4 bitu nad to, co slovo potřebuje jako celek. Záměny po písmenech nesou 1,2 až 1,8, libovolný zkrácený kód 0,85 až 1,0 (I204; platí).
2. **Šifrové slovo má pevnou stavbu** (přední rám, jádro, zadní rám). Častá slova jsou krátká a vzácná dlouhá jako v latině, jenže to má každý generátor, který skládá slova z kousků, i bez obsahu (krátké řetězce vyjdou častěji samy), takže to samo nic neříká. S jazykem, a ne s náhodně generovanými slovy, sdílí rukopis to, jak moc se délky slov rozptylují kolem průměru (směrodatná odchylka dělená průměrem): rukopis 0,44, latina 0,49, náhodný generátor 0,82 (I207). Shodit by to mohl generátor bez obsahu, který délky slov vezme z latiny; zkoušený nebyl. Tvary mírně slučuje, 1 678 až 2 304 různých slov leží na spodním okraji latiny (I204, I206). Přední a zadní rám volí spolu (I206). Geometrie kola v tom nic nenese (I206). Všechny čtyři body platí.
3. **Pořadí slov smaže jakékoli přeházení od řádku výš** a nic to nestojí (I200; platí). **Jádro slova se mění se stránkou** (kolo nastavené pro stránku) a stránka je podobná jen sousední (I201, I202; platí); počet `e` se se stránkou mění všude ve slově (I219), počet `i` v rodině `a` taky (I220).
4. **Jednotka převodu je otevřená.** Kus na písmeno s otáčením data nevylučují (I204 řeže jen pevnou záměnu), slovo → slovo je druhá hodnota osy; ve vlně 1 je to knoflík „vstupní jednotka“ (písmeno s krokem, slabika, slovo) k tvé větě ze 6. 10. [„převedeš ho po [slovech, slabikách, písmenech], výstup je jedno slovo“](../remotefox/remotefox_teorie.md#postup-psani). „Po slovech nebo slabikách, ne po písmenech“ z noci 25./26. 10. byl model agentky, ne tvůj.

**Atlas.** Slovo `qokeody` (na f66r 4×, tvoje čtení) se z kola složí dvěma kusy: `qok` je začátek položky `qokar` (prstenec 1, položka 40, 222°) a `eody` konec položky `oteeody` (prstenec 4, položka 32, 249°). Takhle jde rozložit skoro každé slovo listu: z 252 slov a variant f66r se 40 vezme celou položkou nebo jedním kusem a 141 z kusů bez jednotlivých písmen ([atlas](../data/results/2026-10-26_wheel_atlas/2026-10-26_wheel_atlas_f66r/wheel_atlas_f66r.md)). Rozklad sám proto nic nedokazuje. Kolo má skoro všechny kusy (I188) a pravidlo, které by slova sdílela, se nenašlo (I197).

**Totéž slovo, jiný počet `e`.** Slovo ruky 2 `qo[k]y` (v hranaté závorce vysoký znak i s během `e`): na f82r ho písař píše hlavně jako `qo[kee]y` (9×) a `qo[keee]y` (3×), v průměru 1,87 `e`; na f81v hlavně jako `qo[k]y` (4×), v průměru 0,50 ([výpis](../data/page_e_given_skeleton_run.txt)). Počet `e` tedy určuje stránka, ne slovo (I202). Na obrátce listu f80r → f80v skočí průměr z 0 na 1,6 ([výpis](../data/results/2026-10-26_page_turn_jump/page_turn_jump_run.txt)), přes celou knihu ale obrátka listu nad rozlišením nic neukáže (I202).

## Kam míříme

Od 6. 11. (tvoje zadání): **jak se kolo prakticky používá.** Z toho, co text píše a kde to na kole leží, vymyslet postup písaře se svíčkou, napsat ho jako program VM, ověřit na zasazeném textu a pustit na rukopis. Platí **šifra bez výplně**: každý znak textu vysvětlí kolo, písmeno se opíše kusem o 1 až 10 znacích. V tomhle modelu jsou programy dosavadních vln krátkých programů vyloučené a míra, která pravý program vidí, je zisk čtení nad textem s jednotkami rozdanými mezi slova ([I281](../data/results/2026-11-06_null_power/README.md)). Slovo se neskládá podél jedné čáry kola, ale písmeno po písmenu, každé vlastní nití ([I282](../data/results/2026-11-06_ring1_splice/README.md)). List f66r čteme jako návod: sloupec u řádků jsou pokyny, ne nastavení řádku ([zápis](pozorovani/kolo_pouziti_2026-11-04.md)).

Postupy, které se teď staví a zkoušejí (každý jako operace VM se zasazeným textem bez výplně, pak f58r a f66r):

- **kus mezi dvěma nitěmi:** opíše se, co leží na výstupním prstenci mezi nití písmena a nití dalšího písmena; délka kusu je dána vzdáleností písmen na řadě;
- **kus do zobáčku:** opisuje se od niti po nejbližší `v`;
- **skladba slova po krocích:** první, prostřední a poslední písmeno slova opíše každé jiná operace (první znak položky, znak pod nití, půlka položky, celá položka); začátky slov nejlíp pokryje první znak položky prstence 3, konce celá položka prstence 4;
- **rám a šev pod otočením:** dvě skupiny značek, které na kole oblékají slovo, a skupiny, které jsou příklady švu (I68, I90, I193); nesedící skupiny možná sjednotí otočení;
- **znaky jako pokyny:** číslovaný znak nebo lavice znamená „přepni prstenec“, „napiš lavici“; střed kola jako disk operací;
- **šev jako otisk kroku**, který řídí napsaný znak.

Všechny úkoly s pohledem a stavem: [TODO](../TODO.md).

## Co čeká na tebe

Co bez tebe nejde dál (položky [TODO](../TODO.md)):

```{todo}
id = ["T133", "T134"]
```
