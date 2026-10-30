# Co jsou slova psaná jednou

*5. 10. 2026. Otázka RemoteFox: slova, která rukopis napíše jen jednou, jsou hlavní důvod, proč projekt odmítá stroje s konečnou zásobou slov. Jsou ta slova tím, čím vypadají? Skript `scripts/archive/analysis/words_once.py`, výpis `data/results/2026-10-05_words_once/words_once_run.txt`, seznam všech 1 215 slov s místem a rozkladem `data/results/2026-10-05_words_once/words_once.tsv`, výřezy ze skenů `images/jednou/`.*

> !! **Opraveno po nezávislé recenzi ([recenze](recenze_2026-10-06_b.md)).** Hlavní věta tohoto dokumentu, „většina slov psaných jednou vzniká psaním mezer, ne slovníkem“, neplatí tak, jak byla napsána, a číslo „41 až 42 % po rozdělení do konce“ není vlastnost rukopisu ani cíl pro stroj. (1) Stejné číslo dá text, ve kterém jsou znaky každého slova zamíchané (38,0 a 41,3 %), i samotná slova vzorce bez jakéhokoli dělení (42,8 %). (2) Že čtyři korpusy vyjdou stejně, plyne z konstrukce řezu. (3) Řez bere každé slovo mimo vzorec za slité, takže úbytek je jeho předpoklad, ne výsledek: obdobný řez srazí podíl i v textech jazyků, kde žádné slovo jednou z mezer nevzniklo (z 52 až 64 % na 37 až 49 %). (4) Zásoba 574 kusů nejsou slova seznamu, ale díly slov; seznam celých psaných slov dá 0 % slov jednou, takže důvod proti strojům s celými slovy nepadá. Co stojí: 83 % slov psaných jednou nesedí do vzorce jednoho slova (2 696 z 3 262); konečná sada dílů se slepováním dá v psaném textu 70 až 80 % slov jednou (rukopis 66 %), takže ten podíl nevylučuje stroj, který psaná slova skládá z dílů. Kolik z podílu dělá psaní mezer, rozhodnuté není: 41 až 63 % podle řezu. Body „Krátce“ jsou opravené; u každého oddílu níž stojí, jestli jeho závěr po recenzi platí.

> !! **Přeměřeno týž den večer ([krajní korpusy](krajni_korpusy.md), `docs/FAKTA.md` A45 až A47).** Rozdělení do konce není podoba textu, proti které se dá měřit: kontrola všemi 36 mírami potvrdila, že po něm vyjde slovník rukopisu stejně jako slovník čtyř textů beze slov (44,8 % slov jednou proti 42,5 až 45,5 %). Stroje se místo toho změřily v podobách, které kontrolu mají, a kotouče ani seznamy se rukopisu nepřiblížily: kotouče M7 mají 11 % slov jednou, list S1 27 až 39 %, rukopis 54 až 66 %; v rozsahu je 1 / 2 / 1 / 0 / 4 strojů ze 73. Když se ale text stroje slepí zvykem rukopisu, překročí rukopis všech 73 strojů, i kontrola ze zamíchaných písmen (z 3,0 na 76,6 %): jakmile se slévání připustí, podíl slov jednou nerozliší nic. Užší věta recenze tím platí z obou stran. Sloupec „rozděleno jen na slova, která stojí i sama“ z oddílu [Co zbude](#co-zbude-cislo-pro-stroj) je od téhož dne podobou textu v systému měření ([korpusy](../distributed/korpusy/korpusy.md#rozdeleny-na-samostatna-slova)). Recenze přepočtu neproběhla.

## Krátce

- **Kolik slov psaných jednou vzniká psaním mezer, není rozhodnuté.** Když se každé slovo, které nesedí do [vzorce slova](../../VLASTNOSTI.md), rozdělí na slova vzorce až do konce, zbude v celém textu odstavců 619 až 628 slov psaných jednou místo 1 215 až 3 590 a podíl z různých slov klesne z 53 až 66 % na 37 až 39 %. Ten úbytek ale řez dělá z definice: každé slovo mimo vzorec bere za slité. Stejný podíl po řezu dá text se zamíchanými znaky, a že vyjde ve všech čtyřech korpusech stejně, plyne z konstrukce. Jisté je, že 83 % slov psaných jednou do vzorce jednoho slova nesedí (2 696 z 3 262); jestli jsou slitá, nebo dlouhá slova, která vzorec nezná, z řezu neplyne. Řez, který má vlastní kontrolu (opatrný), nechá podíl na 63 %.
- **Číslo pro stroj to není.** Na prvních 20 000 kusů podoby B (15 629 psaných slov) zbývá 400 až 427 slov psaných jednou, to je 41 až 42 % z asi tisíce různých kusů a 2,0 až 2,1 % všech kusů, ve všech čtyřech korpusech. Totéž dá rukopis se znaky zamíchanými uvnitř slov (372 a 414 slov jednou, 38,0 a 41,3 %). Stroj, který by psal náhodné řetězce znaků, by to číslo po řezu splnil. Stroje se proto srovnávají na psaném textu a od večera 5. 10. v podobě rozdělené na samostatná slova ([výsledek](krajni_korpusy.md#slova-psana-jednou-stroj-proti-rukopisu)).
- **Konečná sada dílů slov se slepováním dá podíl slov jednou sama; seznam celých slov ne.** Text z 574 kusů, slepovaných tak často jako v rukopisu, má v očištěném korpusu 70 % různých slov psaných jednou (rukopis 66 %), ve volně rozděleném 56 % (rukopis 53 %); v jiných podobách modelu 71 až 80 % a 57 až 71 %. Kusy ale nejsou slova seznamu: `che` stojí slepené v 97 % výskytů, `ch` v 96 %, `l` v 89 %, a 29 kusů jako psané slovo nestojí nikdy. Podíl slov jednou v textu, jak je psán, tedy nevylučuje stroj, který psaná slova skládá z dílů. Zásoba 716 celých psaných slov bez slepování dá 0 % a proti takovému stroji důvod platí dál. Věta „vylučuje ji až počet po rozdělení do konce: 83 slov jednou proti 619“, která tu stála, je z konstrukce: zásoba je vymezená jako kusy, které stojí aspoň pětkrát.
- **Hypotéza A (chybí mezera a nic víc) platí napůl.** Na skenech tam mezera opravdu není (23 z 30 dlouhých slov bez mezery, 6 s úzkou). Kusy uvnitř jsou běžná slova a stojí v rukopisu i vedle sebe s mezerou. Ale není to náhodně vynechaná mezera: uvnitř slitého slova navazují kusy jinak než slova přes mezeru a řetízky jsou z nejkratších kusů.
- **Hypotéza B (jména, která písař nechtěl dělit) neprošla ve třech ze čtyř předpovědí.** Kolem dlouhého slova nejsou kratší slova (jsou o trochu delší), stejný řetízek se na stránce nevrací častěji než obyčejná trojice slov, a dlouhých slitých slov je míň, než by dala náhoda, ne víc. Vyšla jedna: v popiscích a na začátku odstavce jsou tato slova devětkrát častější než uvnitř řádku.
- **Hypotéza C (chyby písaře): věrohodné chyby nevyrobí slova jednou, která sedí do vzorce.** Věrohodné záměny tvarů dají nejvýš 325 takových slov z 619, i kdyby bylo chybných 40 % slov. Širší věta „chyby nestačí“ z testu neplyne: slovo, které chyba vyhodí ze vzorce, řez rozdělí na běžné kusy a z počtu zmizí.
- **Hypotéza D (okraje psaní) vysvětlí málo slov, ale ukazuje místo.** Znak navíc na začátku řádku vysvětlí asi 30 slov ze 618. Řetízky z nejkratších kusů (`araral`, `lolor`, `daldalol`) ale stojí ve 40 % jako poslední slovo řádku, kde by jich mělo být 11 %.
- **Co zbude po rozdělení, vypadá jako vzácné sestavy běžných dílů.** 89 % zbylých slov jednou má přední i zadní díl, který se v textu píše pětkrát a víc. Text, který díly losuje nezávisle, dá slov jednou 36 až 37 % z různých slov, rukopis 38 %. Ta shoda váhu nemá: stejný podíl po řezu dá i text se zamíchanými znaky.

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

*Po recenzi: platí, jak je psáno. Poslední věta oddílu zavádí řez „do konce“; jeho meze jsou v upozornění nahoře.*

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

*Po recenzi: závěr „platí napůl“ stojí, jak je psán. Recenze oddíl nepřepočítávala. Upozorňuje, že zasazený text je celý ze slov vzorce, takže na něm řez jen vrátí, co se slepilo; jestli to mění čísla o švu, zkoušené není.*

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

*K předpokladu níž (délka slov jako u sekání) přibyl 5. 10. večer nezávislý výsledek: písařovy mezery nejsou sekání na stejně dlouhé kusy (model bez znalosti písma najde 85 % mezer a 68 % jeho hranic jsou mezery; jazyk sekaný po 4,7 znaku 55 a 30 %). Jména to ale nedokládá: stejně dobře se najdou mezery ve slovech losovaných znak po znaku (96 až 98 % a 58 až 64 %), takže to ukazuje tuhý tvar slova, ne slova jazyka ([krajní korpusy](krajni_korpusy.md#mezery-vyhozene-a-nalezene-znovu), A47).*

*Po recenzi: předpověď 2 stojí. U předpovědí 1 a 3 je „neplatí“ podle pravidel projektu jen „slabé“: zasazené vyrovnání zkoušelo nejsilnější možnou podobu (nejkratší slovo řádku za 30 % dlouhých slov) a slabší ne, a tři čísla u předpovědi 3 (1,31, 1,38 a 1,57krát) jsou z jednoho běhu bez rozptylu, takže z výpisu nejde poznat, jestli se 1,31 liší od 1,57.*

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

*Po recenzi: závěr je užší, než je níž napsán. Počítá se po řezu do konce, a ten chybná slova spolkne: slovo, které chyba vyhodí ze vzorce, se rozdělí na běžné kusy. V očištěném textu přidají záměny tvarů u 40 % slov 907 slov jednou (3 229 → 4 136) a po řezu z nich zbude 242 (83 → 325). Test tedy říká „věrohodné chyby nevyrobí 619 slov jednou, která sedí do vzorce“, ne „chyby nestačí“. V psaném textu dá zásoba bez chyb už sama tolik slov jednou co rukopis (3 229 proti 3 262), takže tam se chyby od slepování oddělit nedají.*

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

*Po recenzi: stojí, jak je psáno, jako čtení; recenze oddíl výpočtem neprověřila.*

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

*Po recenzi: závěr „platí“ nestojí. Že rukopis má po řezu stejný podíl slov jednou jako los dílů (38 % proti 36 až 37 %), nic neříká: po témže řezu se od rukopisu neliší ani rukopis se znaky zamíchanými uvnitř slov (na prvních 20 000 kusech podoby B 41,3 a 38,0 % proti 41,0 %) a text ze znaků losovaných podle předchozího znaku (41,7 a 42,2 %). Popisná čísla níž (díly, obsazená místa) platí.*

Slovo vzorce se dá číst jako přední díl + počet `e` + zadní díl. Po rozdělení do konce má text 43 806 slov, 1 624 různých, 619 jednou; předních dílů je 69, zadních 74.

- 89 % slov jednou má přední i zadní díl, který se píše pětkrát a víc; 84 % desetkrát a víc.
- Slovo jednou má obsazeno 4,27 míst vzorce, průměrné slovo textu 3,15.
- Text stejné délky, který losuje přední díl, počet `e` a zadní díl nezávisle s četnostmi rukopisu, má 2 416 různých slov a 894 jednou (37,0 %). Když losuje přední díl zvlášť a `e` se zadním dílem spolu, 1 997 a 726 (36,3 %). Rukopis 1 624 a 619 (38,1 %).

**Závěr: platí.** Slova jednou po rozdělení jsou to, co vyjde, když se běžné díly skládají volně: delší a vzácnější sestavy. Rukopis je skládá o něco míň volně než los (má míň různých slov), podíl slov jednou má stejný.

## Co je vidět na skenech

*Po recenzi: počty stojí, ale ukazují jen to, že přepis čte mezery věrně. Neříkají, že je slovo slité: dlouhé slovo jazyka je bez mezery také. Souzení bylo slepé jen napůl (výřez nese číslo místo jména, ale písmo je na něm čitelné a soudila táž čtenářka, která výřezy dělala), a zkontrolovat ho nejde: z 60 výřezů je uloženo 9 a tabulka verdiktů po kusech není.*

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

> !! **Po recenzi tenhle oddíl jako cíl pro stroj neplatí.** Sloupec „rozděleno do konce“ nerozliší rukopis od textu, ve kterém jsou znaky každého slova zamíchané: rukopis 990 různých kusů a 41,0 % jednou, zamíchané znaky 1 003 a 41,3 % (druhý běh 979 a 38,0 %). Že „vyjde skoro totéž ze všech čtyř korpusů“, je z konstrukce: opatrný i volný řez jsou části řezu do konce a očištěný i volně rozdělený text mají po něm do slova stejný počet kusů (43 806). Řez do konce rozliší jen text, jehož slova jsou všechna z malé zásoby slov vzorce (12 až 23 % níž), od všeho ostatního (kolem 40 %). Tabulky nechávám, jak byly; platí z nich prostřední sloupec („rozděleno jen na slova, která stojí i sama“, 45 až 58 %), kde korpusy nesplynou, a sloupec „jak je“.

Prvních 20 000 slov odstavců podoby B (sloupec „rozděleno do konce“ bere prvních 20 000 kusů, to je prvních 15 629 psaných slov). V každém sloupci: různých slov, psaných jednou, podíl z různých, podíl ze všech slov.

| korpus | jak je | rozděleno jen na slova, která stojí i sama | rozděleno do konce |
|---|---|---|---|
| jak je psán | 3 290 / 2 132 / 64,8 % / 10,7 % | 1 765 / 1 027 / 58,2 % / 5,1 % | 1 038 / 424 / 40,8 % / 2,1 % |
| očištěný | 3 058 / 1 986 / 64,9 % / 9,9 % | 1 574 / 897 / 57,0 % / 4,5 % | 989 / 409 / 41,4 % / 2,0 % |
| opatrně rozdělený | 1 708 / 1 071 / 62,7 % / 5,4 % | 1 361 / 764 / 56,1 % / 3,8 % | 970 / 400 / 41,2 % / 2,0 % |
| volně rozdělený | 1 317 / 696 / 52,8 % / 3,5 % | 1 156 / 524 / 45,3 % / 2,6 % | 1 021 / 427 / 41,8 % / 2,1 % |

- **Rozděleno do konce** mělo být nejvíc, co slévání může vysvětlit: každé slovo mimo vzorec se rozdělí na slova vzorce. Jako mez ani jako cíl neslouží (rámeček výš). Vyjde skoro totéž ze všech čtyř korpusů, takže číslo nezávisí na tom, kterým řezem se začalo. Po rukou na 10 000 slov: 408 / 289 / 344 slov jednou, 45 / 46 / 43 %.
- **Rozděleno jen na slova, která stojí i sama** je opatrná mez: slovo mimo vzorec se dělí, jen když je celé z psaných slov, která se píšou desetkrát a víc. Tady korpusy nesplynou.
- Rozdíl mezi oběma sloupci dělají slova jako `chekedar`, `polor`, `chypchey`, `olchep` (v podobě B jich je 711). Do vzorce nesedí a jejich kusy (`che`, `p`, `chy`) samy jako slova skoro nestojí. Jsou to slitá slova, nebo slova, která vzorec nezná? Z textu to rozhodnout neumím.
- Znak navíc na začátku psaní by z čísla ubral asi dvacetinu. Neodečítám ho, protože pravidlo zasahuje stejně často i uvnitř řádku.

5. 10. tu stálo, že stroj má po rozdělení do konce dát asi 410 slov jednou na 20 000, 41 % z různých. To neplatí: stejné číslo dá text se zamíchanými znaky. Co dají zásoby prošlé stejnou cestou (celý text, 43 806 kusů, rukopis 619 z 1 624, 38 %):

| text | různých | jednou | podíl |
|---|---|---|---|
| zásoba 574 kusů v pořadí rukopisu, slepená | 670 až 695 | 80 až 104 | 12 až 15 % |
| táž zásoba losovaná | 825 až 840 | 182 až 192 | 22 až 23 % |
| tři díly losované nezávisle, slepené | 2 121 až 2 147 | 776 až 791 | 36 až 37 % |

Co z téhle tabulky plyne po recenzi. První dva řádky jsou z konstrukce: zásoba je vymezená jako kusy, které stojí aspoň pětkrát, a vzácnější se jimi nahradí, takže málo slov jednou po řezu je definice, ne měření. Třetí řádek (36 až 37 %) se od rukopisu neliší, ale neliší se od něj ani text se zamíchanými znaky. O strojích proto rozhoduje srovnání na psaném textu, a tam vychází tohle: konečná sada dílů se slepováním dá 70 až 80 % slov jednou (rukopis 66 %), seznam 716 celých psaných slov bez slepování 0 %. Stroj, který psané slovo skládá z dílů, tedy podíl slov jednou dá; stroj s celými slovy na políčkách ne, a původní srovnání (stroje 2 až 52 % proti 53 až 65 %) proti němu platí dál. Všech 73 strojů je od večera 5. 10. změřeno v podobách s kontrolou i se slepením zvykem rukopisu; vyšlo totéž z obou stran ([krajní korpusy](krajni_korpusy.md#slova-psana-jednou-stroj-proti-rukopisu)).

## Co data neřeknou

- **Jestli je slité slovo jedno slovo, nebo tři.** Skeny říkají, že mezera není; neříkají, co písař myslel.
- **Kde končí vzorec.** Čísla „do konce“ stojí na vzorci z `scripts/archive/analysis/slot_rings.py`. Slova na `l-` a slova s `e` před vysokým znakem (`cheky`) bere jako slitá.
- **Jestli jsou slova v popiscích a na začátku odstavce jména.** Jsou jedinečnější, víc data neřeknou.
- **Kolik je chyb.** Pár procent chyb se schová.
- **Proč řetízky stojí na konci řádku.** Stlačení u okraje, výplň řádku, nebo jiný text na konci: nerozlišeno.
- **Jestli jsou slova mimo vzorec slitá, nebo dlouhá.** Řez do konce to předpokládá a neověřuje; funkce nemá výstup „tohle je jedno slovo, které vzorec nezná“. Chybí kontrola na textu, kde žádné slovo jednou z mezer nevzniklo; recenze ji udělala na 14 textech jazyků s hrubým vzorcem slabiky a podíl klesl i tam.
- Stroje projektu jsem řezem do konce nepustila a po recenzi to nemá smysl: řez do konce nedá pro text se zamíchanými znaky jiné číslo než pro rukopis ani při kontrole všemi mírami (A45). Stroje prošly podobou rozdělenou na samostatná slova ([krajní korpusy](krajni_korpusy.md#stroje)). Tabulka výš má jen tři jednoduché zásoby z tohoto skriptu.

## Co se zachovalo z rozpracovaného skriptu

Skript po přerušeném agentovi běžel a jeho čísla sedí; ponechala jsem ho. Opravila jsem místo v řádku (počítalo jen okraj řádku, ne kresbu), kontrolu „mezera každých 4,7 znaku“ (brala i texty v jiném písmu, kde nezná samohlásky), a třídy okrajů v seznamu slov jsem přejmenovala, aby neříkaly víc, než oddíl D unese. Přidala jsem opakování rychlého počtu s kontrolami, čtení nejisté mezery, místo řetízků z krátkých kusů a délku slov jednou u zasazených textů.
