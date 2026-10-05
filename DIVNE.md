# Co je na rukopisu divné

Seznam rozporů. Každá položka říká, čemu se text podobá a v čem tomu zároveň odporuje, s číslem a odkazem na měření. Nejsou tu výklady, co rukopis je; ty má [Hypotézy](HYPOTEZY.md). Tady je jen to, co nesedí. Stav k 5. 10. 2026.

## Krátce

- **Vypadá to jako jazyk,** ale pořadí slov nenese nic, nic se neopakuje a stránka nemá téma.
- **Vypadá to jako šifra,** ale znak nese příliš málo, klíč ani perioda v textu nejsou a žádná záměna to nerozlomí.
- **Vypadá to jako nesmysl,** ale pět písařů drží stejná jemná pravidla a skoro nic neopravují.
- **Několik vlastností nemá obdobu** v žádném z pěti set textů, které jsme měřili, a žádný z nich nemá dvě těžké vlastnosti najednou.
- **Žádný ze 74 strojů a šifer,** které jsme postavili, takový text nenapíše.

## Vypadá to jako jazyk, ale

- **Slovník ano, věty ne.** Slovo nese stejně informace jako slovo jazyka (8,9 bitu; jazyky 8,3 až 11,3; C1), slovník je otevřený a dvě třetiny různých slov stojí jen jednou (C2, C3). Předchozí slovo ale o dalším neřekne nic: 0,005 bitu. Z 503 skutečných textů má nejnižší 0,020, druhý nejnižší 0,031 a medián 0,25 (F1). Podrobně: [pořadí slov](docs/pozorovani/poradi_slov.md), [seznam měřených textů](data/JAZYKY.md).
- **Nic se neopakuje.** Stejná čtveřice slov za sebou se na tisíc čtveřic najde 0 až 0,8krát. Skutečné texty mají nejméně 1,0 a medián 87. Platí to pro ruce 1 a 3; ruka 2 se po srovnání mezer dostane do rozsahu textů, ale její opakované řady jsou ze šesti nejčastějších slov (F18). [Zápis](EXPERIMENTY.md#opakovane-rady-tri-az-sesti-slov).
- **Častá slova nejsou kratší.** V každém jazyce jsou: dvacet nejčastějších slov má 0,44 až 0,67 průměrné délky. V podobě B mají 0,96. Na jádrech slov přitom zkracování platí jako v jazycích (C5). [Zápis](EXPERIMENTY.md#plati-zkracovani-castych-slov-zipf).
- **Sousední slova se neshodují v koncovce.** Románské a slovanské jazyky mají shodu 1,36 až 1,71krát nad náhodu, rukopis 1,04 (G1). [Zápis](EXPERIMENTY.md#shoduji-se-koncovky-sousednich-slov).
- **Stránka nemá téma.** Slova se drží svého úseku jen 1,08 až 1,15krát víc než při rozdání náhodou; skutečné texty mají medián 1,5 a nejméně 1,11 (P43). Co se drží pohromadě, je obliba koncovek, a jde za [archem pergamenu](VLASTNOSTI.md#stranka-arch-podoby-a-a-b), ne za obrázkem (H5). [Zápis o lokalitě slov](EXPERIMENTY.md#schova-stroj-ktery-prehazi-slova-i-to-o-cem-text-je-lokalita-slov).
- **Stejný popisek u úplně jiných věcí.** `otedy` stojí u postavy v zodiaku, u postavy v lázni i u trubky s vodou; `otol` u hvězdy, u trubky i u kusu rostliny. Tak je to u většiny slov, která jsou popiskem víckrát: při [prohlídce všech výskytů očima](docs/pozorovani/popisky_opakovane.md) u 75 ze 121 (I28). Buď jsou ta slova příliš obecná, než aby něco pojmenovala, nebo zápis závisí na stránce a stejná věc má všude jiný popisek. To druhé bylo podezření na šifru s klíčem podle stránky; [pravidlo, které by převádělo popisky jedné stránky na druhou, se ale nenašlo](docs/pozorovani/popisky_klic.md) a stejné slovo stojí u dvou různých věcí i na jedné stránce (`oky` na f99r, `daldy` a `dal` na f75v). Klíč nad celým slovem test nevidí (I29; [Vlastnosti šifry, popisky](SIFRA.md#popisky)).
- **Popisky vypadají jako jména, ale nejdou přiřadit.** 87 % popisků je jedno slovo, jen 13 % patří mezi sto nejčastějších slov textu a 47 % se v textu vůbec nevyskytuje (I1, I2). Vypadá to jako názvy. Stejné slovo ale stojí u různých druhů věcí a v lázních se tři čtvrtiny popisků v textu najdou (I11). Na skenech je to vidět nejlíp: kusy rostlin se stejným popiskem si jsou podobné ve 3 případech z 19, náhodné dvojice ve 4 z 19 ([kontroly očima na skenech](docs/pozorovani/ocima_kontroly.md#1-jsou-si-kusy-rostlin-se-stejnym-popiskem-podobne)). Všechny popisky po stránkách, s výřezy kreseb, jsou v [přehledu popisků](docs/popisky/PREHLED.md). K tomu [slova popisků](docs/popisky/SLOVA.md) a [proč to nejsou jména ani čísla](HYPOTEZY.md#popisky-jako-jmena-cisla-nebo-nazvy).

## Vypadá to jako šifra, ale

- **Znak nese příliš málo.** 1,7 až 2,15 bitu na znak. Z 503 textů se tam vejdou tři, všechny klasická čínština psaná po slabikách; ostatní začínají na 2,69. [Zápis](EXPERIMENTY.md#kolik-informace-nese-jeden-znak).
- **Znaky mají ve slově pevná místa.** Pevnost pozic 0,80; běžné texty 0,58 až 0,71 (A3). Slovo je skoro celé popsané pravidlem, který znak smí po kterém: poměr 1,14 proti 1,6 až 2,0 u jazyků (A5). Šifra, která nahrazuje písmena, by stavbu slova vzala z jazyka, ne takhle pevnou. [Zápis](EXPERIMENTY.md#maji-znaky-pevne-misto-ve-slove), [katalog tvarů slova](docs/gramatika/KATALOG.md).
- **Záměna to není.** Lamač přísné záměny rozlomí každý ze 463 zkušebních textů. Rukopis nerozlomí pod žádným jazykem ([zápis](EXPERIMENTY.md#lamac-prisne-zameny-proti-463-textum)). [Proč to není záměna písmen](HYPOTEZY.md#zamena-pismen-kazde-pismeno-jazyka-ma-svuj-znak).
- **Klíč ani perioda.** Klíč posouvaný po slovech by zvedl shodu na násobcích periody na 1,39 až 1,70; rukopis má 1,00 (F20). Kolo krokované po slově by nechalo periodu a žádná nepřešla práh; test by ho ale viděl, jen kdyby řídilo aspoň polovinu slov, kolo po řádku, jen kdyby řídilo každý řádek, a kolo po archu nerozhodne. Platí to i po rozdělení slitých slov. Mřížku, jejíž velikost se mění po arších, test tak, jak běžel, vidět nemohl ([třetí recenze](docs/pozorovani/recenze_2026-10-06.md)). Podrobně: [periody kol](docs/pozorovani/periody_kol.md), [klíč, který se posouvá](HYPOTEZY.md#klic-ktery-se-posouva).
- **Slovník není z tabulky.** Šifra, která píše slovo za písmeno z pevné tabulky, má uzavřený slovník a slova rozprostřená rovnoměrně. Rukopis má slovník otevřený a častá slova se shlukují (C3, H3). [Písmeno → slovo z tabulky](HYPOTEZY.md#pismeno-slovo-z-tabulky-trithemius).

## Vypadá to jako nesmysl, ale

- **Pět písařů, stejná pravidla.** U všech rukou stojí `q` na začátku slova v 98 až 100 % a `n` na konci v 97,5 až 100 %. Hlavní výsledky platí u každé ruky zvlášť (H11, H12, [Písaři](PISARI.md)).
- **Skoro žádné opravy.** Přepis značí 34 možných oprav na 5 225 řádcích; zásah písaře je možný u 13 a jistý u 3. Žádná nemění běžné slovo na jiné běžné (P35). Kdo opisuje nebo vymýšlí, chybuje častěji. Všechna místa s výřezy: [opravy](docs/pozorovani/opravy.md).
![Jedna ze tří jistých oprav: znak dopsaný nad řádek, f81v.13](images/opravy/f81v.13.jpg)

- **Pravidla jsou jemná a mají přesné hranice.** Konec slova řídí začátek dalšího: 0,24 bitu, jazyky kolem 0,10 (D1). A přesně na konci řádku to přestane: uvnitř řádku 247 milibitů, přes konec řádku 5. Zalomená italština má 67 a 44 (E1). Podrobně: [hranice slov](docs/pozorovani/hranice_slov.md), [řádek a odstavec](VLASTNOSTI.md#radek-a-odstavec).
- **Vzácná slova nepadají náhodně.** Slovem psaným jednou je 14,8 % prvních slov řádku, 12,3 % posledních a 5,7 % slov uvnitř. Překlep stejně častý všude by padal rovnoměrně. Že to překlepy nejsou vůbec, [druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md) oslabila: kontrola byla příliš jednoduchá a písaře, který chybuje jen někde, nevylučuje (A20). [Zápis](EXPERIMENTY.md#jsou-slova-psana-jednou-preklepy-slita-slova-nebo-vyjimky).
- **Slova psaná jednou dělá hlavně psaní mezer, ne slovník.** Dvě třetiny různých slov stojí v rukopisu jen jednou, a to vypadalo jako otevřený slovník. Když se slova, která nejsou jedním slovem vzorce, rozdělí na slova vzorce až do konce, zbude v jazyce B na 20 000 slov 400 až 427 slov psaných jednou, tedy 41 až 42 % různých slov, a to ve všech čtyřech podobách textu stejně (bez takového dělení 53 až 65 %). Konečná zásoba 574 kusů, slepovaná podle zvyku rukopisu, dá slov psaných jednou 70 % v očištěném a 56 % ve volně rozděleném textu, tedy tolik co rukopis (66 a 53 %). Na skenech je to vidět: ze třiceti dlouhých slov psaných jednou je 23 napsáno bez mezery, ze třiceti dvojic běžných sousedních slov jen jedna ([rozbor s výřezy](docs/pozorovani/slova_jednou.md)). Divné na tom zůstává, že slévání není jen vynechaná mezera: kusy uvnitř slitého slova na sebe navazují jinak než slova přes mezeru, a řetízky nejkratších kusů (`araral`, `lolor`, `daldalol`) stojí ve 40 % na konci řádku.
- **Zamíchaná písmena jsou rukopisu blíž než šifry.** Text ze stejných písmen v náhodném pořadí splní 14 našich testů z 21. Šifry nad skutečným textem splní 7 až 13. Těžké testy ale nesplní ani jedno. [Zápis](EXPERIMENTY.md#muze-rukopis-vyrobit-usporna-sifra-na-trech-castech-slova).

## Co nemá obdobu

- **Poslední znak ví víc než celé slovo.** Začátek dalšího slova předpoví poslední znak 1,38krát líp než slovo, ve kterém stojí. Z 503 textů to má devět. Velština a irština mají taky silnou vazbu přes mezeru, ale spouští ji konkrétní slovo, ne znak ([šev](VLASTNOSTI.md#sev-mezi-slovy)).
- **Jedno jádro ve třech podobách podle souseda.** Po slově na `-y` má jádro na `k` podobu `qok` v 59 % případů, po slově na `-n` podobu `ok` v 74 %, po slově na `-o` holé `k` v 53 % (D2). [Zápis](EXPERIMENTY.md#tri-podoby-jader-na-k-jadra-na-ch-bez-predpony).
- **Čtyři jádra dělají polovinu textu.** 54 % slov má jedno ze čtyř nejčastějších jader; po rozdělení slitých slov 70 %. [Tabulky měr ve čtyřech podobách textu](docs/system/tabulky.md#ctyri-korpusy-vedle-sebe).
- **Mezera není pevná.** Krátké kusy (`l`, `ol`, `r`, `ar`) se lepí k sousednímu slovu podle zvyku: `l` v 90 % případů, `ar` v 31 % (A17). Když se rozdělí, je slovník velký jako u slabik, ale dvojice sousedů se opakují míň než u slabik i u slov (1,13krát častěji než v zamíchaném textu; slabiky nejméně 1,57krát, slova nejméně 1,35krát). Že slovník roste dál jako u slov, vysvětlí i pár procent slití, která řez nechal (C10). Podrobně: [rozdělená slitá slova](docs/pozorovani/odlity_korpus.md), [čtyři podoby téhož textu](docs/system/korpusy.md).
- **Řádek je jednotka.** Před prvním slovem čtvrtiny řádků stojí znak navíc, který ke slovu nepatří (24,1 %; na druhém slově řádku 2,1 %). Před prvním slovem odstavce stojí vysoký znak ve 45,5 % případů (A21). Spolehlivě jde o `y`, `d` a `s`. Vazba mezi slovy se na konci řádku přetrhne. Přesněji je jednotkou souvislý kus psaní, viz další bod. Podrobně: [normalizovaný korpus](docs/pozorovani/normalizovany_korpus.md).
- **Za každou kresbou se začíná znovu.** Když řádek přeruší kresba, první slovo za ní se chová jako první slovo řádku: na `d`, `y`, `s` začíná v 50 % případů, první slovo řádku ve 47 %, slovo uvnitř týchž řádků ve 27 %, u všech tří rukou stejně (ruka 3 má jen 23 takových slov; A35; počítáno podle prvního znaku slova). Zvláštnost začátku tedy nepatří levému okraji stránky, ale každému místu, kde se začíná psát. Je to vidět na prvních šesti řádcích [f34r](data/scans/f34r.jpg), které přerušuje rostlina; [zápis](EXPERIMENTY.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku).
- **Některá slova stojí skoro jen na konci řádku a jiná se mu vyhýbají.** Slov na `-am` je mezi posledními slovy řádku 135 na tisíc, uvnitř řádku 5. Slov na `-ol` a `-or` je naopak na konci řádku polovina toho, co uvnitř (45 proti 105 a 31 proti 62 na tisíc), u všech rukou. Slova na `-ly` a `-ry` stojí všude, kde psaní končí: u okraje, na konci odstavce i před kresbou. Jestli se na konci řádku mění znak, nebo tam stojí jiná slova, z počtů poznat nejde; že `m` stojí místo `r` nebo `l`, jsme 5. 10. napsaly předčasně (A30 až A33). Podrobně: [konec řádku](docs/pozorovani/konec_radku_m.md).
- **Dva „jazyky“, které jsou jeden.** Podoby A a B se liší slovníkem a pravopisem, ale jsou si blíž než dvě půlky podoby A: vzdálenost 2,00 proti 2,66. Různé jazyky mají 2,5 až 3,9 (H1, H2). Část rozdílu mezi A a B může dělat rozvržení stránky: stránky bylin, kde je hlavně podoba A, mají kresbou přerušených 34 % řádků a 85 slov na stránku, recepty 0 % a 465, a za každou kresbou se začíná znovu (A35). Kolik to dělá, změřeno není. [Zápis](EXPERIMENTY.md#jsou-a-a-b-dva-jazyky), [stránka, arch, podoby A a B](VLASTNOSTI.md#stranka-arch-podoby-a-a-b).
- **Řady značek.** Na f57v, f49v a f66r stojí řady jednotlivých znaků v pevném pořadí. Mají vlastní spis: [Řada značek](ZNACKY.md).

![Sedmnáct znaků kruhu f57v ve čtyřech průchodech](images/znacky/f57v_rada_17x4.jpg)

## Dohromady

- **Žádný text nemá dvě těžké vlastnosti najednou.** Čínština má málo informace na znak a pevnou stavbu slova, ale žádný šev a silné pořadí slov. Sanskrt má šev řízený hláskou a slabé pořadí, ale obyčejné znaky. Keltské jazyky mají šev, ale spouštěný slovem.
- **Nejlepší skutečný text projde 9 z 18 obecných testů.** Medián 503 textů je 4. Podoba B projde všech 18 na obou půlkách. [Zápis](EXPERIMENTY.md#chova-se-nektery-skutecny-text-jako-voynich-sito-na-kazdem-textu).
- **Žádný ze 74 strojů a šifer rukopis nenapíše** ([přehled strojů](docs/hypotezy_agenti/mechanismus.md)). Ze šifer nad skutečným textem jsou nejblíž šifra Naibbe a listy se seznamem slov; padají na švu a na slovech psaných jednou. U listů ale blízkost dělají tabulky odečtené z rukopisu: týž list nad zamíchanými slovy vstupu vyjde stejně ([třetí recenze](docs/pozorovani/recenze_2026-10-06.md)). Celkově je nejblíž návod pro písaře, tedy postup bez obsahu. V novém měření proti čtyřem podobám rukopisu (66 z těch 74 strojů, dvě podoby šifry Naibbe, návod pro písaře a čtyři kontroly) má typický stroj v rozsahu rukopisu 10 až 11 měr z 36, míň než polovinu toho, co jiná část rukopisu (jiná ruka a oddíl: 21 až 28); vzorek téhož textu má 36. Nejlepší šifry nad skutečným textem (Naibbe, S5a) mají 16 až 20, tolik co jazyk A proti jazyku B. Návod pro písaře má 25 až 30, je tedy tak blízko jako jiná část rukopisu a o 6 až 11 měr pod vzorkem téhož textu; je to ale model naučený na rukopisu, ne doklad pro postup bez obsahu ([výsledky strojů](docs/system/vysledky_stroju.md)).
- **Text psaný podle našeho nejlepšího návodu poznají čtenáři od rukopisu.** Osm z devíti ([zápis](EXPERIMENTY.md#slepe-srovnani-rukopis-navod)). Návod sám: [návod pro písaře](docs/gramatika/navod_pisare.md).
- **Co pomůže jedné vlastnosti, rozbije druhou.** Stroj, který schová pořadí slov, srovná četnosti jader naplocho. Stroj, který udrží vzácná slova, vrátí téma stránky. Podrobně v [Vlastnostech šifry](SIFRA.md).

## Lidská stránka

Námitky RemoteFox z debaty 3. a 4. 10. Nejsou to měření, ale každé vysvětlení jim musí vyhovět. Navazují na [úvahy mimo měření](HYPOTEZY.md#uvahy-mimo-mereni) a na oddíl [Provedení](SIFRA.md#provedeni).

- **Pravidla na pár stran.** Popis tvaru slova, švu, řádku a archu zabere několik stran. Tolik pravidel v patnáctém století neměla ani ústava státu. Kdo by je vymyslel a proč?
- **Pět lidí je drželo.** Vymyšlenou řeč pět písařů nenaučíš tak, aby nechybovali. A písař, který přepisuje tabulku, v níž nevidí smysl, chybuje víc, ne míň.
- **Dobré šifry tehdy nebyly.** Všechny dobové šifry se dnes lámou snadno. Aby tahle odolala, musel by ji někdo navrhnout proti rozborům, které vznikly o stovky let později.
- **Šifra se musí dát číst.** Co nejde rychle přečíst zpět, pisatel ani adresát nepoužije. U vážné věci snese pomalé čtení, ale ne dešifrování na papír, který pak zůstane ležet.
- **Obrázky jsou otevřené.** Kdo skrývá text, obvykle neukáže, o čem je. Tady je vidět, že jde o rostliny, lázně a hvězdy; skryté je jen to, co se o nich říká.
- **Pravidla nikdo nehlídal, a přesto drží.** Skládat slova podle předpisu je bez počítače mechanická práce na papíře. Při ní se chybuje, chyby nikdo nevidí a nejdou snadno ověřit. A nebyl důvod se snažit: stovky let by nikdo nepoznal rozdíl proti hodu kostkou. Pravidla, která text drží, tedy nemohl nikdo dodržovat vědomě. Musí z postupu padat sama, jako vedlejší účinek: řeči, zvyku ruky, nebo pomůcky.
- **Náhoda by vypadala jinak.** Text, který by vznikl bez pravidel, by měl spoustu chyb a žádnou stavbu. Tenhle má stavbu všude a chyby skoro žádné.

## Kam dál

- Co text dělá, podrobně a s čísly: [Vlastnosti](VLASTNOSTI.md).
- Co to není a co to může být: [Hypotézy](HYPOTEZY.md).
- Co by musela umět šifra: [Vlastnosti šifry](SIFRA.md).
- Všechna čísla: [Tabulky měření](docs/FAKTA.md).
