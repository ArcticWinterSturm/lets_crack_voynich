# Co text dělá

Vlastnosti Voynichova textu, které musí vyrobit každé vysvětlení. Tahle kapitola je popisuje jednu po druhé, s příklady. Co z nich plyne pro to, čím rukopis je a není, je v `HYPOTEZY.md`. Přesná čísla, kontroly a skripty ke každému tvrzení jsou v `docs/FAKTA.md` (písmeno a číslo v závorce, třeba D1, je řádek tamtéž).

## Z čeho se měří

Rukopis má asi 240 stran pergamenu z let 1404–1438 a asi 35 tisíc slov. Nepracujeme s obrázky písma, ale s [přepisem](RUKOPIS.md#prepis): každý znak rukopisu je zapsaný písmenem latinky podle domluvené konvence (EVA, přepis ZL3b). Slovo `qokeedy` tedy není výslovnost, jen jméno pro sedm tahů perem.

Tři věci o rukopisu je dobré vědět předem:

- **Dvě podoby textu, A a B.** Liší se oblíbenými slovy a koncovkami (v A hodně `chol`, `daiin`, v B hodně `chedy`, `qokeedy`). Většina čísel níže je pro B, kterého je víc. Podrobně s příklady v `RUKOPIS.md`.
- **Pět písařů.** Většinu napsali tři: ruka 1 (herbář a farmacie, podoba A), ruka 2 (lázně, podoba B), ruka 3 (recepty). Podrobně v `PISARI.md`.
- **Oddíly podle kreseb:** herbář (rostlina a text na stránce), [lázně](docs/pozorovani/obrazky_lazne.md) (postavy v kádích a trubky), farmacie (nádoby a kusy rostlin s popisky), zodiak a kosmologie (kruhy), recepty (jen text v krátkých odstavcích).

Každé měření má stejné dvě pojistky. Nejdřív se pustí na textech, kde odpověď známe: 675 dobových textů v 87 jazykových skupinách (`data/JAZYKY.md`), od latinských herbářů po čínštinu a sanskrt. A pak na stejném textu se zamíchanými slovy, kde nesmí ukázat nic.

## Znaky

**Po každém znaku je skoro jasné, co přijde.** Znak nese 1,9 bitu informace; texty v hláskových písmech mají 2,7 až 3,5. Jedinou výjimkou v celém korpusu je klasická čínština přepsaná po slabikách s tónem (2,1). (A2)

**[Znaky mají pevné místo ve slově](EXPERIMENTY.md#maji-znaky-pevne-misto-ve-slove).** `q` stojí na začátku (99,4 %), `n` a `m` na konci (98,8 % a 96,2 %), `i` a `e` jen uprostřed. V běžných písmech to tak není: písmeno `a` nebo `r` najdeš kdekoli. Podobnou pevnost mají jen jazyky psané po slabikách, tedy čínština a vietnamština. (A1, A3)

**Některé dvojice tvarů znamenají totéž.** `k` a `t`, `p` a `f`, `ch` a `sh` se v textu chovají jako jeden znak ve dvou podobách: stojí ve stejných slovech na stejných místech. Kterou podobu písař zvolí, nepředpoví nic (okolní znaky, slovo, sousední slova, oddíl). [Není to ale hod kostkou](EXPERIMENTY.md#voli-se-k-t-kostkou-nebo-rukou): ruka má setrvačnost a po `k` napíše spíš zase `k`. (B1–B3)

**Vysoký znak je ve slově nejvýš jeden.** Čtyři vysoké znaky se smyčkami (`k t p f`, říká se jim [gallows](EXPERIMENTY.md#je-vysoky-znak-gallows-obycejne-pismeno)) má asi polovina slov, a dva zároveň jen jedno slovo ze sta. Běžné písmeno se ve slově klidně zopakuje. (A7)

**`p` a `f` nestojí před `e`.** Po `k` následuje `e` ve 39 % případů, po `p` skoro nikdy; `p` stojí před `ch`, `o`, `a`. (A12)

## Slovo

**[Slovo má tři přihrádky: začátek, jádro, koncovka](EXPERIMENTY.md#ma-slovo-stavbu-predpona-jadro-koncovka).** Začátků je sedm (`qo`, `o`, `q`, `d`, `y`, `s` a nic), koncovek šestnáct (`edy eedy dy ey eey y ain aiin ol ar or al am n l r`). Mezi nimi je jádro. Slovo `qokeedy` je `qo` + `k` + `eedy`; `okain` je `o` + `k` + `ain`; `chedy` je nic + `ch` + `edy`. Celý rozpis je v `docs/gramatika/KATALOG.md`. (A4)

**Polovinu všech slov dělají čtyři jádra:** `k`, prázdné jádro, `ch` a `kch`. Na 80 % slov stačí 51 jader. [Tabulka „začátek × koncovka“](EXPERIMENTY.md#katalog-casti-slova-je-slovo-policko-v-mrizce) je u častého jádra skoro plná: u `k` je obsazeno 74 ze 112 políček. [Tři čtenáři, kteří si text rozebírali očima jako lingvisté](EXPERIMENTY.md#tri-lingviste-pokus-o-gramatiku), nenašli jediné nepravidelné slovo. (G11, C6)

**Koncovek je málo a jdou skoro na všechno.** 11 až 24 různých konců pokryje 90 % slov; texty jich potřebují 26 a víc. [Jeden kmen přitom bere dvě až tři různé koncovky](EXPERIMENTY.md#typologie-koncovek-kolik-je-koncu-a-kolik-jich-bere-jeden-kmen), víc než v kterémkoli jazyce. Tu kombinaci má v korpusu jen čínština po slabikách, kde je „koncovka“ rým a tón. (G5)

**Začátek a konec téhož slova o sobě skoro nevědí.** Jádro o koncovce něco říká, začátek o koncovce skoro nic. Přihrádky se plní každá zvlášť. (G10)

**Slova jsou skoro stejně dlouhá,** kolem 4,4 znaku, s malým rozptylem. A častá slova nejsou kratší než vzácná, což v jazycích platí vždycky; tady to platí jen pro jádra. (A6, C5)

**[Slovo není nejmenší jednotka](EXPERIMENTY.md#slepena-slova-je-slovo-nejmensi-jednotka).** Čtyři z pěti běžných delších slov jdou rozříznout na dvě slova, která se každé běžně vyskytují samostatně (v textech jedno z osmi). Slova, která jsou v rukopisu jen jednou, jsou z třetiny až dvou pětin dvě slova napsaná bez mezery. Čtenáři to vidí i naopak: `otaram` vedle `otar am`, `cheol kain` vedle `cheo lkain`. (oddíl P, řádek P4)

**Konec i začátek patří slovu míň než v jazycích.** [Když se stejný kmen objeví na jiném archu](EXPERIMENTY.md#drzi-si-kmen-svou-koncovku-a-zacatek-na-jinem-archu), má stejný konec jen ve 28–35 % toho, co je nad náhodu možné, a stejný začátek ve 32–51 %. Texty mají typicky 70 % a 95 %; i těch nejvolnějších pět procent textů má 48 % a 68 %. Slovo si tedy svou koncovku nenese s sebou tak, jako si ji nese slovo jazyka. (G12)

## Šev mezi slovy

**Začátek slova se řídí posledním znakem slova před ním.** Po slově na `-y` začíná další na `qo-` v 31 % případů, 1,7× častěji než jinde. Po `-n` přijde `ch-` nebo `o-` (75 %). Po `-s` a `-r` přijde slovo na `a` třikrát až šestkrát častěji. Totéž jádro tak má [tři podoby podle souseda](EXPERIMENTY.md#tri-podoby-jader-na-k-jadra-na-ch-bez-predpony): po `-y` nejčastěji `qok…`, po `-n` `ok…`, po `-o` holé `k…`. Souvislý výklad je v `docs/pozorovani/hranice_slov.md`. (D1, D2, D15)

**[Rozhoduje znak, ne slovo](EXPERIMENTY.md#rozhoduje-posledni-znak-nebo-to-jake-slovo-predchazi).** Poslední znak předpoví začátek dalšího slova líp než celé předchozí slovo. V jazycích je to obráceně; podobně se chová jen řecké pohyblivé ν a sanskrtské spojování hlásek. Platí to i u slov, která jsou v rukopisu jednou. (D5, D7)

**[Je to sklon, ne zákon](EXPERIMENTY.md#jak-prisny-je-sev).** Znalost posledního znaku zvedne úspěšnost odhadu začátku dalšího slova z 25 na 34 %. Nic dalšího (dva znaky, celá koncovka, místo v řádku) už nepřidá. V podobě A je šev mnohem slabší. (D14)

**[I konec slova závisí na tom, co následuje](EXPERIMENTY.md#zavisi-koncovka-na-tom-jestli-za-slovem-neco-nasleduje).** Slovo, za kterým nic není (popisek, konec řádku), končí dvakrát častěji na `-y` a skoro nikdy na `-ey` nebo `-eey`. [Osamocené slovo](EXPERIMENTY.md#jaky-tvar-ma-slovo-o-samote-popisky) má výchozí podobu `ok-`. Totéž slovo tedy vychází jinak podle toho, co stojí před ním i za ním. (D16, D9)

**[Mezera je skoro daná okolními znaky](EXPERIMENTY.md#je-mezera-dana-okolnimi-znaky).** Když mezery smažu, dají se z dvou znaků vlevo a vpravo vrátit s přesností 94–96 %. (E11)

## Řádek a odstavec

**Řádek písma je jednotka.** Na konci řádku se šev přeruší: vazba mezi posledním slovem řádku a prvním slovem dalšího je nulová. Přitom [řádky vyplňují šířku stránky](EXPERIMENTY.md#vyplnuji-radky-sirku-stranky) a lámou se podle kresby, takže to nejsou verše ani věty. Zalomená próza si vazbu přes konec řádku drží. (E1, E2, E6)

**[První slovo řádku má písmeno navíc](EXPERIMENTY.md#ma-prvni-slovo-radku-znak-navic).** Je to běžné slovo, před které se přidalo `y`, `d`, `s` nebo `o`. Které, to záleží na slově, ke kterému se lepí: před `t` je to `y` (93 %), před `l` je to `o` (84 %), před `a` je to `s`. (E3, E14)

**[Začátek řádku se vyhýbá začátku řádku nad sebou](EXPERIMENTY.md#opisoval-pisar-z-radku-nad-sebou).** Stejným znakem pod sebou řádky skoro nezačínají (v A 5,5 % místo 14 %), po řádku na `o` často přijde řádek na `q`. Platí to jen o jeden řádek; ob řádek už nic. (E12)

**[Na konci řádku stojí](EXPERIMENTY.md#am-a-g-na-konci-radku) `-m`.** Koncovka `-am` je na konci řádku v 15–20 % slov, uprostřed skoro nikdy. (E4)

**[První řádek odstavce je zdobený](EXPERIMENTY.md#znaci-zdobne-p-f-zacatek-odstavce).** První slovo odstavce začíná vysokým znakem (`p` 45 %, `t` 23 %), a `p` a `f` se hromadí v celém prvním řádku, i uvnitř slov. Pod zdobeným znakem je běžné slovo. (E5, E13)

## Pořadí slov

**Předchozí slovo nenapovídá, jaké bude další.** Tohle je nejtvrdší vlastnost celého textu. V každém jazyce pomůže [znalost slova odhadnout slovo následující](EXPERIMENTY.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova); u 503 textů korpusu je ten zisk nejméně 0,020 bitu a typicky 0,25. Voynich má 0,005. Co mezi sousedy přece jen je, je celé ve švu (poslední znak → první znak) a v nestálých mezerách. Ob jedno slovo, pod sebou ani šikmo není nic. Souvislý výklad je v `docs/pozorovani/poradi_slov.md`. (F1, F4, F16, E15)

**Platí to u každého písaře zvlášť,** v každém oddílu, na jádrech bez koncovek, a i když vyhodím častá slova a nechám jen vzácná. (F2, F13, H12)

**[Sousední slova se neshodují v koncovkách](EXPERIMENTY.md#shoduji-se-koncovky-sousednich-slov).** V románských a slovanských jazycích sdílí přídavné a podstatné jméno koncovku; tady sousedé sdílejí koncovku jen tolik, kolik dá náhoda. (G1, G2)

**Skoro žádná ustálená spojení ani formule.** [Opakovaných dvojic slov](EXPERIMENTY.md#opakovane-dvojice-slov) je nejméně ze všech textů. Řada čtyř slov se v rukopisu skoro nikdy nevrátí doslova (0–1 pozice z tisíce; texty typicky 87). [Výjimkou je ruka 2 v lázních](EXPERIMENTY.md#opakovane-rady-slov-ruky-2-co-to-je): když srovnám mezery a sloučím volné tvary, má opakovaných čtveřic jako slabší skutečné texty, ale jsou složené z šesti nejčastějších slov. (F5, F18, E10)

**[Slovo se rádo vrátí ob jedno](EXPERIMENTY.md#opakovani-slova-ob-jedno-aba)** (`chedy qokain chedy`), 2,6× častěji než náhodou. A [do tří čtyř slov se vrací stejné jádro](EXPERIMENTY.md#ozvena-vraci-se-stejne-jadro). To je všechno, co sousedé mají společného. (F6)

**[Míst, která se vracejí s obměnou](EXPERIMENTY.md#paralelni-mista-vraci-se-usek-se-zmenou),** je řádově míň než v kterémkoli skutečném textu, a doslova se v nich shodují nejvýš čtyři slova; latinský herbář má doslovné řady o třinácti. Ukázky s odkazy na skeny jsou v `docs/gramatika/PARALELY.md`.

## Slovník

**Bohatý jako u jazyka.** Slovo nese asi 9 bitů informace, stejně jako slovo běžného textu. Dvě třetiny různých slov se vyskytnou jen jednou, deset nejčastějších pokryje 23 % textu, a nová slova přibývají celou dobu. [Lidé, kteří schválně píšou nesmysly](EXPERIMENTY.md#je-text-moc-nebo-malo-nahodny-lide-pisici-nesmysly), a [dobové „magické“ texty z vymyšlených slov](EXPERIMENTY.md#dobove-texty-z-neznamych-slov) vypadají jinak: slova se jim skoro neopakují. (C1–C4, C9)

Málo informace má tedy znak, ne slovo. To je častá záměna: text není „chudý“, je předvídatelný uvnitř slov.

## Stránka, arch, podoby A a B

**[Častá slova se shlukují](EXPERIMENTY.md#shlukuji-se-casta-slova).** Na jednom místě je hodně `qokeedy`, o pár stránek dál skoro žádné. [Shlukují se celé rodiny tvarů](EXPERIMENTY.md#co-se-shlukuje-slova-nebo-rodiny-tvaru) se stejnou koncovkou, ne jednotlivá slova. (H3, H4)

**[Jednotkou je arch pergamenu](EXPERIMENTY.md#je-jednotkou-arch-pergamenu), ne obrázek.** Arch je velký list přeložený napůl, takže jeho dvě půlky leží v knize daleko od sebe. Stránky téhož archu jsou si přesto podobné koncovkami i vzácnými slovy víc než sousední stránky z jiného archu. [Text tedy jde za tím, jak se kniha vyráběla, ne za tím, co je nakresleno](EXPERIMENTY.md#jde-text-za-obrazkem-nebo-za-vyrobni-davkou). (H5, H6)

**[A a B jsou jeden slovník ve dvou podobách](EXPERIMENTY.md#jsou-a-a-b-dva-jazyky).** Jádra jsou stejná a drží si své oblíbené koncovky; část koncovek s `o` v A odpovídá koncovkám s `e` v B (`chol` ↔ `chedy`). [Přechod je plynulý, se dvěma hrby](EXPERIMENTY.md#je-prechod-a-b-plynuly-nebo-skokovy-prepinac-cho-che). (H1, H7)

**Společné písmo, osobní styl.** [Pevná místa znaků a značky řádků mají všechny ruce stejné](EXPERIMENTY.md#pravidla-pisma-po-rukach). Liší se v síle švu a v drobných zvycích; viz `PISARI.md`. (H11)

## Popisky a obrázky

Stránku po stránce, s obrázky a s místy, kde se slova popisků vracejí v textu: `docs/popisky/PREHLED.md`.

**[Popisek je většinou jedno vzácné slovo](EXPERIMENTY.md#jsou-popisky-jedno-slovo)** v základní podobě `ok-` nebo `ot-`, bez `qo-`. Asi 60 % slov z popisků se dá najít někde v textu, ale [jen 16 % na vlastní stránce](EXPERIMENTY.md#odkazuji-popisky-na-text-vlastni-stranky). (I1, I2, I11)

![Stránka f99v s očíslovanými popisky u nádob a kusů rostlin](images/popisky/f99v.jpg)

**Druh věci se v popisku neprojeví.** [V lázních stojí tatáž slova u postav i u trubek](EXPERIMENTY.md#lazne-lisi-se-popisky-postav-a-popisky-vody). [Popisky zodiaku se v jednom prstenci opakují a nepočítají](EXPERIMENTY.md#jsou-popisky-zodiaku-cisla). (I12, I15)

**[První slovo herbářové stránky není jméno rostliny](EXPERIMENTY.md#je-prvni-slovo-stranky-herbare-jmeno-rostliny).** Totéž první slovo (`pchor`) stojí nad třemi různými rostlinami. (E9, I16)

**[Táž rostlina dvakrát, podobné slovo?](EXPERIMENTY.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance)** U pěti rostlin, které jsou podle více lidí nakreslené ve farmacii i v herbáři, se popisek podobal slovu na herbářové stránce. [Na osmi nových párech vybraných předem jen podle obrázků](EXPERIMENTY.md#predregistrovany-test-paru-rostlin) se to nepotvrdilo. Test by ale signál viděl, jen kdyby byla většina párů pravá. (I4, I17)

## Co se těžko skládá dohromady

Tři věci najednou:

1. bohatý slovník jako u jazyka,
2. žádná návaznost slov, jako by to jazyk nebyl,
3. tuhá pravidla pod úrovní slova, jako by to byl stroj.

Každou dvojici jde vyrobit. [Všechny tři najednou nemá žádný z 503 skutečných textů](EXPERIMENTY.md#chova-se-nektery-skutecny-text-jako-voynich-sito-na-kazdem-textu): nejlepší projde 9 z 18 obecných měřítek (Voynich všemi). Čínština psaná po slabikách má znaky a stavbu slova, ale silnou návaznost a žádný šev. Sanskrt má šev řízený hláskou a slabou návaznost, ale běžné znaky. Keltské jazyky mají šev, ale spouští ho konkrétní slovo, ne znak.

Co z toho plyne, rozebírá `HYPOTEZY.md`.

## Co z toho je známé z literatury

Arch jako jednotka, přechod A→B, podobnost slov se slabikami, předvídatelnost mezer, vazba přes mezeru a vlastnosti popisků jsou publikované (Currier, Stolfi, Zandbergen, Layfield a Davis 2026, Rozanova a Temerev 2026, Ponzi). Naše je šíře srovnání na stovkách textů a několik testů. Přehled je ve `docs/FAKTA.md`, oddíl O, a v `docs/reserse/literatura_2026-10-01.md`.
