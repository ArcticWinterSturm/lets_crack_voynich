# Co jsou slova psaná jednou

*5. 10. 2026. Otázka RemoteFox: slova, která rukopis napíše jen jednou, jsou hlavní důvod, proč projekt odmítá stroje s konečnou zásobou slov. Jsou ta slova tím, čím vypadají? Skript `scripts/words_once.py`, výpis `data/words_once_run.txt`, seznam všech 1 215 slov s místem a rozkladem `data/words_once.tsv`, výřezy ze skenů `images/jednou/`.*

## Krátce

- **Většina slov psaných jednou vzniká psaním mezer, ne slovníkem.** Když se každé slovo, které nesedí do [vzorce slova](../../VLASTNOSTI.md), rozdělí na slova vzorce až do konce, zbude v celém textu odstavců 619 až 628 slov psaných jednou místo 1 215 až 3 590, a to ve všech čtyřech korpusech stejně. Podíl z různých slov klesne z 53 až 66 % na 37 až 39 %.
- **Číslo pro stroj:** na 20 000 slov podoby B zbývá **400 až 427 slov psaných jednou, to je 41 až 42 % z asi tisíce různých slov a 2,0 až 2,1 % všech slov**, ve všech čtyřech korpusech. Platí jen pro text rozdělený stejnou funkcí; stroj se musí rozdělit stejně, než se s tím číslem srovná.
- **Konečná zásoba slov s rukopisným zvykem ve psaní mezer dá podíl slov jednou sama.** Text z 574 kusů, slepovaných tak často jako v rukopisu, má v očištěném korpusu 70 % různých slov psaných jednou (rukopis 66 %), ve volně rozděleném 56 % (rukopis 53 %). Podíl slov jednou v textu, jak je psán, tedy konečnou zásobu nevylučuje. Vylučuje ji až počet po rozdělení do konce: 83 slov jednou proti 619.
- **Hypotéza A (chybí mezera a nic víc) platí napůl.** Na skenech tam mezera opravdu není (23 z 30 dlouhých slov bez mezery, 6 s úzkou). Kusy uvnitř jsou běžná slova a stojí v rukopisu i vedle sebe s mezerou. Ale není to náhodně vynechaná mezera: uvnitř slitého slova navazují kusy jinak než slova přes mezeru a řetízky jsou z nejkratších kusů.
- **Hypotéza B (jména, která písař nechtěl dělit) neprošla ve třech ze čtyř předpovědí.** Kolem dlouhého slova nejsou kratší slova (jsou o trochu delší), stejný řetízek se na stránce nevrací častěji než obyčejná trojice slov, a dlouhých slitých slov je míň, než by dala náhoda, ne víc. Vyšla jedna: v popiscích a na začátku odstavce jsou tato slova devětkrát častější než uvnitř řádku.
- **Hypotéza C (chyby písaře) nestačí.** Věrohodné záměny tvarů dají nejvýš 325 slov jednou z 619, i kdyby bylo chybných 40 % slov. Libovolná změna znaku by musela být v každém třetím slově.
- **Hypotéza D (okraje psaní) vysvětlí málo slov, ale ukazuje místo.** Znak navíc na začátku řádku vysvětlí asi 30 slov ze 618. Řetízky z nejkratších kusů (`araral`, `lolor`, `daldalol`) ale stojí ve 40 % jako poslední slovo řádku, kde by jich mělo být 11 %.
- **Co zbude po rozdělení, vypadá jako vzácné sestavy běžných dílů.** 89 % zbylých slov jednou má přední i zadní díl, který se v textu píše pětkrát a víc. Text, který díly losuje nezávisle, dá slov jednou 36 až 37 % z různých slov, rukopis 38 %.

## Proč na tom záleží

Stroj s konečnou zásobou slov (kotouč, tabulka, seznam) umí napsat jen slova, která má. Když píše dlouho, každé své slovo zopakuje a slov psaných jednou má málo. Rukopis jich má 53 až 65 % z různých slov, stroje v projektu 2 až 52 %. Na tomhle čísle stojí odmítnutí většiny strojů.

RemoteFox namítl, že ta slova nemusí být slova. Jeho návrh: mezery nejsou hranice slov, ale sekání textu na kusy asi po 4,7 znaku, a dlouhé slovo psané jednou je místo, kde písař sekat nechtěl, třeba jméno.

## Jak ta slova vypadají

Text: odstavce celého rukopisu, volně rozdělený korpus (slitá slova rozdělená ve dví, volné varianty sloučené). Má 42 401 slov, 2 277 různých, 1 215 psaných jednou. Než jsem počítala, četla jsem je. Rozpadají se na čtyři druhy.

| druh | kolik | příklady |
|---|---|---|
| řetízek jen z kusů o jednom nebo dvou znacích | asi 100 | `araral` (`ar ar al`), `lolor` (`l ol or`), `daldalol` (`dal dal ol`), `rorarol`, `larorol`, `dalaldam`, `chkaidararal` |
| běžné slovo s krátkým kusem nebo dvěma | asi 500 | `rolchedy` (`r ol chedy`), `okeeylchedy` (`okeey l chedy`), `chedykeokain`, `qolchedar`, `chorcholsal` |
| jedno slovo vzorce, vzácná sestava | 444 | `okchoy`, `ypcheey`, `qokary`, `qockhes`, `ykeeos`, `okeeesy` |
| zbytek po volném řezu | 174 | `chds` (z `dolchds`), `ochsy`, `dched`, `qockhod`, `ckhi` |

První dva druhy (597 slov, 49 %) do vzorce slova nesedí a dají se celé rozdělit na tři a víc slov vzorce. Volný řez korpusu dělí jen ve dví, proto je nechal celé. Připomínají počítání na prstech nebo zaříkadlo: pár krátkých kusů (`ol`, `or`, `ar`, `al`, `l`, `r`, `dal`, `dar`) za sebou. Dvanáct nejčastějších kusů dělá 43 % všech kusů v řetízcích; tytéž kusy dělají 21 % slov textu. Kus v řetízku má v průměru 2,35 znaku, slovo textu 3,48.

Délka podle toho: slova jednou mají nejčastěji 6 znaků (průměr 5,92), všechna slova 4 (průměr 3,48).

### Rychlý počet „řetízek běžných slov“ nic neříká

Rychlé měření před touto prací říkalo, že 1 110 z 1 215 slov jednou jde zapsat jako řetízek slov, která se píšou desetkrát a víc. Čísla jsem zopakovala a sedí (329 jako dvě, 613 jako tři, 141 jako čtyři, 27 jako víc, 105 nejde). Kontrola ale ukázala, že to není vlastnost slov psaných jednou:

| skupina | slov | jdou složit ze dvou nebo tří běžných slov |
|---|---|---|
| slova psaná jednou | 1 215 | 78 % |
| z nich jedno slovo vzorce (slepit nejde) | 618 | 77 % |
| táž slova se znaky v jiném pořadí | 1 215 | 25 % |
| slova psaná dvakrát až čtyřikrát | 482 | 90 % |
| slova psaná desetkrát a víc (z ostatních takových) | 394 | 94 % |

Z běžných slov jde složit skoro každé slovo rukopisu, i ta nejčastější. Říká to, že slova jsou stavebnice z mála dílů, ne že slova jednou jsou slepená. Proto dál počítám jinak: slovo, které **nesedí do vzorce**, dělím na slova vzorce až do konce.

## Hypotéza A: chybí mezera a nic víc

Předpověď: kusy uvnitř slitého slova se k sobě mají jako sousední slova v textu.

**Co vyšlo pro.**

- Kusy jsou slova. 80 % řetízků je jen z kusů, které se píšou desetkrát a víc.
- Dvojice sousedních kusů z řetízku stojí v rukopisu i s mezerou v 57,8 % případů. Obyčejné slovo za stejným předním kusem v 58,6 %, náhodné slovo ve 41,9 %. V zasazeném textu, kde jsem mezery vynechala sama a odpověď je známá, vyšlo 57,9 / 67,2 / 39,1 %.
- Dlouhých slitých slov není nadbytek. Slov slitých ze tří kusů je v rukopisu 662. Kdyby každá mezera vypadla sama podle kusu před ní, bylo by jich 1 103; s pravidlem „po slitém kusu se slévá míň“ 776.
- Na skenech mezera opravdu není (níž).

**Co vyšlo proti.**

- Šev uvnitř slitého slova je jiný než šev přes mezeru. Po `l` přes mezeru následuje `ch` 34 %, `o` 19 %, `d` 13 %, `k` 9 %. Uvnitř řetízku `k` 22 %, `ch` 22 %, `o` 20 %. Po `r` přes mezeru `ch` 34 %, `o` 25 %, `a` 17 %; uvnitř `a` 40 %, `o` 38 %, `ch` 12 %. Vzdálenost obou rozložení je 0,29 až 0,57; u sousedních slov slepených mnou a rozdělených stejnou funkcí 0,08 až 0,16, v zasazeném textu 0,12 až 0,16.
- Slévá se podle obou kusů, ne jen podle předního. Model, který vynechává mezeru jen podle kusu před ní, dá slova jednou dlouhá 7,0 znaku; rukopis 5,9.

**Závěr: platí napůl.** Je to psaní bez mezery, ale ne náhodné vynechání. Písař slévá určité krátké kusy s určitými začátky (`l` před `k`, `r` před `a` a `o`). To je zvyk, který už popisuje [odlitý korpus](odlity_korpus.md); tady je vidět, že stejný zvyk vyrábí i dlouhá slova psaná jednou.

**Mez.** Kusy určuje moje funkce, ne rukopis. Slova na `l-` (`lkaiin`, `lchedy`) vzorec nezná a dělí je na `l` a zbytek; `l` je proto nejčastější „kus“ (132krát). Řetízek `qokeey l kain` je možná jen `qokeey lkain`.

## Hypotéza B: jména, která písař nechtěl dělit

Čtyři předpovědi a předpoklad.

**Předpoklad: je délka slov tak úzká, jako by ji dělalo sekání?** Rozptyl délky dělený délkou: rukopis 0,36. Texty jazyků (518 textů latinkou) 0,52, devět z deseti mezi 0,43 a 0,61. Tytéž texty s mezerou položenou asi každých 4,7 znaku na dovoleném místě 0,17 (0,16 až 0,19). Rukopis je užší než jazyky a dvakrát širší než sekaný text. Leží mezi; sekání to samo není.

**1. Vyrovnání: po dlouhém slově kratší slova.** Neplatí. Slovo za dlouhým slovem jednou (7 znaků a víc, 556 míst) má 4,63 znaku, v zamíchaném řádku 4,50 (+2,3 odchylky, tedy spíš delší). Slovo před ním 4,60. Zasazená kontrola (po 30 % takových slov nejkratší slovo řádku) dala 4,05 a −7,3 odchylky; test by vyrovnání viděl. Ostatní slova v řádcích s řetízkem nejsou kratší: ruce 1 / 2 / 3 mají 3,81 / 4,18 / 4,39 proti 3,73 / 4,24 / 4,43 v ostatních řádcích. Délky sousedních slov spolu jdou (+0,20; zamíchané v řádku +0,11), ne proti sobě; v sekaném textu je vazba −0,01.

**2. Stojí tam, kde stojí jména.** Platí.

| místo | psaných slov | nese řetízek psaný jednou | nese jiné slovo jednou |
|---|---|---|---|
| uvnitř kusu psaní | 24 913 | 1,1 % | 1,3 % |
| první slovo řádku | 3 360 | 1,4 % | 1,8 % |
| první slovo odstavce | 740 | 10,0 % | 3,4 % |
| první slovo za kresbou | 731 | 0,8 % | 2,6 % |
| poslední slovo řádku | 4 100 | 4,1 % | 2,4 % |
| poslední slovo před kresbou | 715 | 2,8 % | 2,8 % |
| popisky | 1 119 | 9,3 % | 3,3 % |
| paprsky | 341 | 5,6 % | 4,7 % |
| kruhy | 2 280 | 3,3 % | 2,6 % |

Kus psaní je řádek nebo část řádku po jedné straně kresby (A35). Délkou to není: stejně dlouhé slovo je v popisku slovem jednou dvakrát až čtyřikrát častěji než uvnitř řádku (6 znaků 16 % proti 4 %, 7 znaků 28 % proti 8 %, 8 znaků 56 % proti 21 %). Po oddílech: recepty 2,3 %, lázně 1,3 %, herbář 1,2 %.

**3. Jméno se zmíní znovu.** Neplatí. Skoro stejný řetízek (nejvýš jeden kus jiný, slitý nebo s mezerami) je na téže stránce u 33,2 % řetízků, náhodou podle ostatních stránek ruky u 25,2 %, tedy 1,31krát. Obyčejná trojice sousedních slov 1,38krát. Zasazená kontrola (10 % řetízků napsaných na stránce ještě jednou) 1,57krát. Opakování v desetině případů by test viděl; vzácnější ne.

**4. Kusy se smějí opakovat.** Platí slabě. Dva znaky dvakrát po sobě (`arar`, `olol`) má 45 slov jednou, všechna v řetízcích; tytéž kusy v jiném pořadí dají 26 (+8,5 odchylky). Stejný kus dvakrát po sobě je na 2,5 % švů v řetízcích, přes mezeru na 0,9 %. Je to ale týž zvyk, jakým rukopis opakuje celá slova (`daiin daiin`), jen bez mezery.

**Závěr: v podobě, jak byla řečena, neplatí.** Mezery nejsou sekání na stejné kusy, dlouhé slovo si nikde „neodpracuje“ kratší sousedy a nevrací se. Proti jménu mluví i složení: řetízek není kus běžného textu bez mezer, je z nejkratších kusů. Zůstává předpověď 2 a ta je silná: něco dělá slova v popiscích a na začátku odstavce jedinečnější. Data nerozliší, jestli je to jméno, nadpis, nebo zvyk psát začátek jinak (první slovo odstavce je zvláštní i jinak: ozdobný vysoký znak, průměrná délka 5,08 proti 4,30).

## Hypotéza C: chyby písaře nebo přepisu

Vzala jsem 574 slov, která se po rozdělení do konce píšou pětkrát a víc, všechna vzácnější slova jimi nahradila, slepila mezery tak často jako rukopis a do daného podílu slov zasadila jednu chybu. Text prošel stejným řezem. Tři tabulky chyb: záměny tvarů (`a`/`o`, `o`/`y`, `r`/`s`, `r`/`n`, `l`/`r`, `s`/`d`, `m`/`r`, `m`/`l`, `k`/`p`, `ch`/`ee`, o jedno `e` víc nebo míň), tahy (znak zdvojený nebo vynechaný), libovolný znak změněný, přidaný nebo vynechaný.

| text | chybných slov | slov jednou po rozdělení | psaných dvakrát | slov jednou do jednoho znaku od slova zásoby |
|---|---|---|---|---|
| rukopis | | 619 | 229 | 89 % |
| zásoba bez chyb | 0 % | 83 | 10 | 98 % |
| záměny tvarů | 10 % | 256 | 68 | 98 % |
| záměny tvarů | 40 % | 325 | 139 | 97 % |
| tahy | 40 % | 294 | 112 | 97 % |
| libovolný znak | 20 % | 508 | 156 | 99 % |
| libovolný znak | 40 % | 672 | 206 | 99 % |

**Závěr: chyby nejsou hlavní zdroj.** Záměny, které dávají na stránce smysl, se nasytí na polovině (325 z 619), protože zaměněné slovo je často zase slovo zásoby. Počet rukopisu dá až libovolná změna znaku v každém třetím slově; to už není chyba, to je způsob, jak slova vznikají. A rukopis má 11 % slov jednou dál než jeden znak od zásoby, text s chybami 1 %.

**Mez.** Jednotlivé slovo jednou chybou být může a test to nepozná. Podíl chyb kolem 2 až 5 % přidá podle tabulky chyb 65 až 200 slov jednou a nic v datech ho nevylučuje.

## Hypotéza D: okraje psaní

**Znak navíc na začátku.** Vrstva `letters` už snímá znak před prvním slovem řádku a odstavce, když je zbytek běžné slovo. Co zbylo: ze slov jednou, která jsou jedním slovem vzorce, začíná na `y`, `d`, `s`, `k`, `p` na začátku řádku 59 % (36 z 61), na začátku odstavce 70 % (14 z 20), za kresbou 68 % (13 z 19), jinde 31 % (131 z 421). Po sejmutí znaku je zbytek známé slovo v 69 až 72 % případů všude stejně, i uvnitř řádku. Sejmutí tedy samo nic nedokazuje; okraji patří jen přebytek, asi 30 slov ze 618. Za kresbou je přebytek stejný jako na začátku řádku, což sedí s A35, a vrstva tam nesnímá.

**`m` na konci.** Slov jednou na `-m`, která končí kus psaní, je 20. Tvar na `-r` nebo `-l` je známý u 70 %; u 13 slov na `-m` jinde u 85 %. Nic, co by patřilo okraji (A30 platí, jak je: záměna prokázaná není).

**Konce `-s` a `-d`.** Mezi slovy jednou je jich 12,5 % a 8,3 %, mezi všemi slovy 2,8 % a 2,5 %. Okraj to není (kus psaní končí 16 % a 27 % z nich). Není to ani první znak dalšího slova: ze 65 slov na `-s` před dalším slovem dává zbytek i `s` + další slovo známá slova ve 14 případech, s předchozím slovem místo dalšího v 10. Po sejmutí `s` je známé slovo v 52 %, s jiným koncem (`y` 42 %, `r` 35 %, `l` 32 %) v 83 %. Jsou to běžné kmeny se vzácným koncem; vzácný konec na běžném kmeni dá slovo jednou sám.

**Řetízky na konci řádku.** To jsem viděla při čtení seznamu a pak spočítala.

| slova | kolik | poslední v řádku | první v řádku |
|---|---|---|---|
| slitá ze tří a víc kusů, každý nejvýš 2 znaky | 133 | 39,8 % | 6,0 % |
| ostatní slitá ze tří a víc kusů | 556 | 24,6 % | 21,8 % |
| všechna psaná slova | 34 390 | 11,9 % | 11,9 % |

Stejně dlouhá slova stojí poslední v 11,0 %. Skoro polovina dlouhých slitých slov tedy stojí na okraji řádku, kde je čtvrtina slov. Řetízky z nejkratších kusů patří koncům řádků.

**Závěr: okraj nevysvětlí slova, vysvětlí místa.** Kolik slov by ubylo, kdyby se konce řádků četly jinak, nevím: nemám pravidlo, které by se dalo ověřit.

## Hypotéza E: vzácné sestavy běžných dílů

Slovo vzorce se dá číst jako přední díl + počet `e` + zadní díl. Po rozdělení do konce má text 43 806 slov, 1 624 různých, 619 jednou; předních dílů je 69, zadních 74.

- 89 % slov jednou má přední i zadní díl, který se píše pětkrát a víc; 84 % desetkrát a víc.
- Slovo jednou má obsazeno 4,27 míst vzorce, průměrné slovo textu 3,15.
- Text stejné délky, který losuje přední díl, počet `e` a zadní díl nezávisle s četnostmi rukopisu, má 2 416 různých slov a 894 jednou (37,0 %). Když losuje přední díl zvlášť a `e` se zadním dílem spolu, 1 997 a 726 (36,3 %). Rukopis 1 624 a 619 (38,1 %).

**Závěr: platí.** Slova jednou po rozdělení jsou to, co vyjde, když se běžné díly skládají volně: delší a vzácnější sestavy. Rukopis je skládá o něco míň volně než los (má míň různých slov), podíl slov jednou má stejný.

## Co je vidět na skenech

Pro 68 stránek jsou známé polohy řádků na skenu. Vybrala jsem náhodně 30 dlouhých slov psaných jednou (7 znaků a víc) a 30 dvojic běžných sousedních slov stejné celkové délky, vyřízla řádek kolem nich, označila odhadem místo a soudila je pod čísly, bez toho, abych věděla, co je co.

| | bez mezery | úzká mezera | zřetelná mezera | nešlo určit |
|---|---|---|---|---|
| dlouhé slovo psané jednou (30) | 23 | 6 | 1 | 0 |
| dvojice běžných slov (30) | 1 | 4 | 24 | 1 |

Přepis tedy stránku čte věrně: kde píše jedno slovo, mezera není. Čárka, kterou přepis značí nejistou mezeru, se ve všech vrstvách čte jako mezera (2 407 z 30 261 mezer uvnitř řádků), takže slitá slova z ní nevznikají. Kdyby se četla jako žádná mezera, přibylo by slov jednou v očištěném korpusu z 3 262 na 4 061 a po rozdělení do konce by jich bylo 637 místo 619.

![chkaidararal na f115v: dvanáct znaků bez mezery](../../images/jednou/chkaidararal_f115v.png)

`chkaidararal` (f115v, uvnitř řádku): mezi červenými značkami jedno souvislé slovo, sousední slova mají obyčejné mezery.

![chedyteokain na f111r: dvě slova psaná těsně za sebou](../../images/jednou/chedyteokain_f111r.png)

`chedyteokain` (f111r): `chedy` a další slovo se dotýkají, mezera žádná.

![dalaldam na f58r](../../images/jednou/dalaldam_f58r.png)

`dalaldam` (f58r): jeden z šesti případů s úzkými mezerami uvnitř; dalo by se číst i `dal al dam`.

![alkeedym na konci řádku f111v](../../images/jednou/alkeedym_f111v_konec_radku.png)

`alkeedym` (f111v): konec řádku u okraje stránky, slova jsou stlačená.

![folorarom na začátku odstavce f113v](../../images/jednou/folorarom_f113v.png)

`folorarom` (f113v): první slovo odstavce za hvězdičkou, s velkým vysokým znakem. Z třiceti vybraných slov jich osm stálo první v řádku a čtyři z nich takhle.

![dvojice daiin sheody na f107r](../../images/jednou/dvojice_daiin_sheody_f107r.png)

Pro srovnání obyčejná dvojice `daiin sheody` (f107r) se zřetelnou mezerou.

![dvojice cthdy qokees na f66r](../../images/jednou/dvojice_cthdy_qokees_f66r.png)

A jediná dvojice, kde jsem mezeru neviděla: `cthdy qokees` (f66r). Přepis ji píše jako dvě slova.

Třicet slov je málo na podíly; stačí na to, že slitá slova nejsou výmysl přepisu.

## Co zbude: číslo pro stroj

Prvních 20 000 slov odstavců podoby B. V každém sloupci: různých slov, psaných jednou, podíl z různých, podíl ze všech slov.

| korpus | jak je | rozděleno jen na slova, která stojí i sama | rozděleno do konce |
|---|---|---|---|
| jak je psán | 3 290 / 2 132 / 64,8 % / 10,7 % | 1 765 / 1 027 / 58,2 % / 5,1 % | 1 038 / 424 / 40,8 % / 2,1 % |
| očištěný | 3 058 / 1 986 / 64,9 % / 9,9 % | 1 574 / 897 / 57,0 % / 4,5 % | 989 / 409 / 41,4 % / 2,0 % |
| opatrně rozdělený | 1 708 / 1 071 / 62,7 % / 5,4 % | 1 361 / 764 / 56,1 % / 3,8 % | 970 / 400 / 41,2 % / 2,0 % |
| volně rozdělený | 1 317 / 696 / 52,8 % / 3,5 % | 1 156 / 524 / 45,3 % / 2,6 % | 1 021 / 427 / 41,8 % / 2,1 % |

- **Rozděleno do konce** je nejvíc, co slévání může vysvětlit: každé slovo mimo vzorec se rozdělí na slova vzorce. Vyjde skoro totéž ze všech čtyř korpusů, takže číslo nezávisí na tom, kterým řezem se začalo. Po rukou na 10 000 slov: 408 / 289 / 344 slov jednou, 45 / 46 / 43 %.
- **Rozděleno jen na slova, která stojí i sama** je opatrná mez: slovo mimo vzorec se dělí, jen když je celé z psaných slov, která se píšou desetkrát a víc. Tady korpusy nesplynou.
- Rozdíl mezi oběma sloupci dělají slova jako `chekedar`, `polor`, `chypchey`, `olchep` (v podobě B jich je 711). Do vzorce nesedí a jejich kusy (`che`, `p`, `chy`) samy jako slova skoro nestojí. Jsou to slitá slova, nebo slova, která vzorec nezná? Z textu to rozhodnout neumím.
- Znak navíc na začátku psaní by z čísla ubral asi dvacetinu. Neodečítám ho, protože pravidlo zasahuje stejně často i uvnitř řádku.

Stroj má tedy po rozdělení do konce dát **asi 410 slov jednou na 20 000, 41 % z různých**. Co dají zásoby prošlé stejnou cestou (celý text, 43 806 slov, rukopis 619 z 1 624, 38 %):

| text | různých | jednou | podíl |
|---|---|---|---|
| zásoba 574 kusů v pořadí rukopisu, slepená | 670 až 695 | 80 až 104 | 12 až 15 % |
| táž zásoba losovaná | 825 až 840 | 182 až 192 | 22 až 23 % |
| tři díly losované nezávisle, slepené | 2 121 až 2 147 | 776 až 791 | 36 až 37 % |

Konečná zásoba celých slov tedy neprojde ani tady, ale mezera je menší, než říkalo původní srovnání (2 až 52 % proti 53 až 65 %), a platí na jiném textu. Stroj, který slovo skládá ze dvou nebo tří nezávislých dílů, podíl dá.

## Co data neřeknou

- **Jestli je slité slovo jedno slovo, nebo tři.** Skeny říkají, že mezera není; neříkají, co písař myslel.
- **Kde končí vzorec.** Čísla „do konce“ stojí na vzorci z `scripts/slot_rings.py`. Slova na `l-` a slova s `e` před vysokým znakem (`cheky`) bere jako slitá.
- **Jestli jsou slova v popiscích a na začátku odstavce jména.** Jsou jedinečnější, víc data neřeknou.
- **Kolik je chyb.** Pár procent chyb se schová.
- **Proč řetízky stojí na konci řádku.** Stlačení u okraje, výplň řádku, nebo jiný text na konci: nerozlišeno.
- Stroje projektu jsem stejnou cestou nepustila. Tabulka výš má jen tři jednoduché zásoby z tohoto skriptu.

## Co se zachovalo z rozpracovaného skriptu

Skript po přerušeném agentovi běžel a jeho čísla sedí; ponechala jsem ho. Opravila jsem místo v řádku (počítalo jen okraj řádku, ne kresbu), kontrolu „mezera každých 4,7 znaku“ (brala i texty v jiném písmu, kde nezná samohlásky), a třídy okrajů v seznamu slov jsem přejmenovala, aby neříkaly víc, než oddíl D unese. Přidala jsem opakování rychlého počtu s kontrolami, čtení nejisté mezery, místo řetízků z krátkých kusů a délku slov jednou u zasazených textů.
