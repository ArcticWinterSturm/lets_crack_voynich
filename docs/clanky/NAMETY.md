# Náměty na články

Co jsme pozorovali a v literatuře jsme to nenašli, takže by to možná stálo za sepsání. U každého námětu: co jsme viděli, co už je publikované, co by bylo nové a co chybí, než by se to dalo napsat.

Pozor na slovo „nové“. Znamená „při rešerši jsme to nenašli“, ne „nikdo to neudělal“. Rešerše (`docs/reserse/literatura_2026-10-01.md`, `docs/reserse/anchors.md`, `docs/reserse/word_order_literature.md`) prošla články a veřejnou část fóra voynich.ninja; blogy Emmy May Smith a Marca Ponziho a část fóra za přihlášením neprošla. Jádro většiny našich nálezů publikované je; naše bývá kalibrace na stovkách textů a jeden test navíc.

Seřazeno podle toho, jak silný a hotový námět je.

## 1. Mění konec slova začátek toho dalšího, nebo si jen vybírá slovo?

**Co jsme viděli.** Totéž jádro má po různých koncích různé začátky (`qok…` po `-y`, `ok…` po `-n`, holé `k…` po `-o`). Spočítali jsme [tabulku „konec předchozího × začátek“ uvnitř téhož jádra](../pozorovani/hranice_slov.md#1-tabulka-uvnitr-tehoz-jadra), s tím, co by dala náhoda. Totéž slovo má `qo-` po `-y` v 52 %, jinak v 17 %. [Přes konec řádku je tabulka plochá](../pozorovani/hranice_slov.md#3-jen-uvnitr-radku). A [slovo, za kterým nic nenásleduje](../../EXPERIMENTY.md#zavisi-koncovka-na-tom-jestli-za-slovem-neco-nasleduje) (popisek, konec řádku), má jiné koncovky než totéž slovo uprostřed řádku. (`docs/FAKTA.md` D2, D4, D6, D7, D14, D16; souvisle `docs/pozorovani/hranice_slov.md`.)

**Co je známé.** Že po `-y` chodí `qo-` (Currier 1976). Závislost poslední → první znak uvnitř řádku a rozdíl mezi A a B (Smith a Ponzi 2019). Že vazba přes konec řádku mizí a že ji žádný generátor nevyrobí (Rozanova a Temerev 2026). Dopředný směr (Parisel 2026).

**Co by bylo nové.** Na fóru zůstala v srpnu 2026 nezodpovězená otázka, jestli konec slova „přitahuje“ vhodné slovo, nebo mění začátek slova, které by přišlo tak jako tak. Tabulka uvnitř téhož jádra na ni odpovídá přímo. K tomu kalibrace směru na řečtině (pohyblivé ν) a na 503 textech, tvary „o samotě“ u popisků a konců řádků, a zjištění, že je to sklon (25 → 34 % úspěšnosti), ne pravidlo.

**Co chybí.** Přepočet jen na jistých mezerách a bez prvních slov řádků (rešerše to žádá výslovně). Projít blog Emmy May Smith. Stejná tabulka na jazycích s mutacemi a se sandhi (velština, bretonština, sanskrt) jako srovnání; zatím máme jen řečtinu.

## 2. Voynich proti pěti stům textům: co žádný jazyk nemá najednou

**Co jsme viděli.** 21 změřených vlastností Voynichu jako automatický test, [puštěný na 503 textů](../../EXPERIMENTY.md#chova-se-nektery-skutecny-text-jako-voynich-sito-na-kazdem-textu) v 84 jazykových skupinách (latina a národní jazyky 1300–1500, ale i čínština, vietnamština, tibetština, sanskrt, keltské, turkické, bantuské jazyky). Nejlepší text projde 9 z 18 obecných vlastností. Žádný nemá dvě z těžkých vlastností zároveň: čínština po slabikách má znaky a stavbu slova, ale silnou návaznost slov; sanskrt má [šev](../../VLASTNOSTI.md#sev-mezi-slovy), ale běžné znaky; keltské jazyky mají šev spouštěný slovem, ne znakem. (`docs/FAKTA.md` oddíl M, G5, G6, E11.)

**Co je známé.** Jednotlivá srovnání: slova jako slabiky a podobnost s čínštinou (Stolfi 1997–2002, Zattera 2022), málo koncovek na každém kmeni (Tiltman 1967, kvalitativně), předvídatelné mezery (Rozanova a Temerev 2026).

**Co by bylo nové.** Šíře: jedna sada měr, stovky textů, typologicky vzdálené jazyky, a výsledek „každou vlastnost někdo má, kombinaci nikdo“. [Typologická kalibrace koncovek](../../EXPERIMENTY.md#typologie-koncovek-kolik-je-koncu-a-kolik-jich-bere-jeden-kmen) (kolik konců pokryje 90 % slov, kolik konců bere jeden kmen) v literatuře podle rešerše není.

**Co chybí.** Korpus má nerovné žánry a edice (verš proti próze, moderní přepisy). Tři vlastnosti [síta](../../EXPERIMENTY.md#sito-faktu) se dají měřit jen na Voynichových znacích. Síto bylo laděné tak, aby jím italština neprošla; chce to říct otevřeně a ukázat i jednotlivé míry, ne jen skóre. Rozsahy síta jsou z textu, jak je psán: po opatrném rozdělení slitých slov splní půlky podoby B jen 18 a 19 z 21 a posunou se míry slovníku a návaznosti slov (A19; [tabulky měr pro čtyři podoby textu](../system/tabulky.md)).

## 3. Čím se nulová návaznost slov nedá vysvětlit

**Co jsme viděli.** Že předchozí slovo nenapovídá další, je známé. Zkoušeli jsme, čím by to šlo vyrobit ze skutečného textu, a nejde to ničím z tohohle:

- seznam nebo tabulka: [skutečné glosáře, astronomické tabulky, pozemkové knihy a kuchařky návaznost mají](../../EXPERIMENTY.md#maji-skutecne-seznamy-a-tabulky-navaznost-slov) (0,13–0,60);
- [víc zápisů téhož slova](../../EXPERIMENTY.md#vic-nahodnych-zapisu-tehoz-slova): z žádného z 503 textů nevznikne zároveň Voynichův slovník a nulová návaznost;
- „častá slova jsou vata, vzácná nesou text“: [ani proud vzácných slov návaznost nemá](../../EXPERIMENTY.md#je-obsah-jen-ve-vzacnych-slovech);
- zápis bez samohlásek: souhláskové kostry mají 0,13–0,32;
- [písmo s více tvary na písmeno](../../EXPERIMENTY.md#skutecne-texty-prepsane-pismem-s-vice-tvary-na-pismeno) (volné tvary, poziční tvary, slévání písmen): v žádném z osmnácti nevyšla nulová návaznost a Voynichův slovník zároveň. Pozor: u volných tvarů míra návaznosti ztrácí sílu, takže tenhle bod je slabší než ostatní.

(`docs/FAKTA.md` F1, F11, F12, F13, F16, F17, oddíl L; `docs/pozorovani/poradi_slov.md`.)

**Co je známé.** Samotná nulová návaznost (Reddy a Knight 2011; Rozanova a Temerev 2026 se stejnými kontrolami). Naše měření je z velké části nezávislé zopakování jinou metodou.

**Výhrada od 4. 10. 2026.** Nulová návaznost platí pro text, jak je psán: po opatrném rozdělení slitých slov má podoba B 0,033 bitu místo 0,005 (mezi plnými slovy 0,006) a slovník 1 894 různých slov místo 3 290, takže námět musí říct, na které podobě textu stojí (A19; [rukopis s rozdělenými slitými slovy](../pozorovani/odlity_korpus.md)).

**Co by bylo nové.** Vylučovací část: kontroly na seznamech, na nestálém pravopisu, na víc zápisech slova a na rodině písem. A test, že celou vazbu sousedů unese poslední znak a první znak (zbytek slova nepřidá nic).

**Co chybí.** Síto písem s více tvary neprošlo recenzí a volí tvary jen kostkou. Kalibrace na textech psaných lidmi jako nesmysl je na krátkých vzorcích.

## 4. Zkratka „začátek slova + třída konce“ jako test, ne jako domněnka

**Co jsme viděli.** [Zkratkový zápis](../../EXPERIMENTY.md#sifry-na-dvou-slotech-slova-zkratka-zacatek-trida-konce) (první dvě písmena → jádro, poslední písmeno → třída koncovky) nad souvislým textem neprojde: návaznost slov zůstane. Nad seznamem v náhodném pořadí projde 16 z 21 vlastností. (`docs/FAKTA.md` oddíl L, `scripts/head_ciphers.py`.)

**Co je známé.** Hypotéza zkratek je stará (Feely 1943, Gibbs 2017, Davis 2022). Publikované testy měří jen entropii znaků skutečných písařských zkratek.

**Co by bylo nové.** Test ztrátového zkracování na úrovni slov (jednorázová slova, pořadí, hrany) rešerše nenašla.

**Co chybí.** Tabulky zkratky jsou vzaté z Voynichu, takže vlastnosti o tvaru znaků procházejí zadarmo. „Seznam“ je uměle zamíchaný text, ne skutečný seznam.

## 5. Řádek písma řídí tvar slova

**Co jsme viděli.** [Písmeno navíc před prvním slovem řádku](../../EXPERIMENTY.md#podle-ceho-se-vybira-pismeno-navic) se vybírá podle znaku, ke kterému se lepí (`y` před `t` v 93 %, `o` před `l` v 84 %). [Řádek se vyhýbá začátku řádku nad sebou](../../EXPERIMENTY.md#opisoval-pisar-z-radku-nad-sebou), jen o jeden řádek. `p` a `f` [se hromadí v prvním řádku odstavce](../../EXPERIMENTY.md#znaci-zdobne-p-f-zacatek-odstavce), i uvnitř slov, a nikdy před `e`. (`docs/FAKTA.md` E12–E14, A12.)

**Co je známé.** Že řádek je jednotka (Currier, Vogt 2012), `-m` na konci řádku a `s-` na začátku jako pravopisné varianty (Bowern a Lindemann 2021), `p/f` v prvních řádcích odstavců.

**Co by bylo nové.** Možná výběr přidaného písmena podle následujícího znaku a svislé vyhýbání. Novost těchhle dvou věcí jsme v rešerši neověřovali.

**Co chybí.** Rešerše. A kalibrace na rukopisných řádcích jiných textů: nevíme, jestli se začátkům řádků nad sebou nevyhýbá každý písař.

## 6. Arch pergamenu jako jednotka i v herbáři

**Co jsme viděli.** V [herbáři A](../../RUKOPIS.md#dve-podoby-textu-a-a-b) jsou si [stránky téhož archu](../../EXPERIMENTY.md#je-jednotkou-arch-pergamenu) bližší koncovkami i vzácnými slovy než sousední list z jiného archu, ve všech sedmi složkách. S archem se nejvíc mění drobné pravopisné volby (počet `e` před `y`, `a/o` před `l/r`), ne délka slova. [Slovník přitom nemá pomalý posun](../../EXPERIMENTY.md#slovnik-stranek-pomaly-drift-nebo-obsah) v pořadí čtení. (`docs/FAKTA.md` H5, H9, H10, oddíl O.)

**Co je známé.** Podobnost uvnitř archu (Stolfi 1999, Zandbergen, Layfield a Davis 2026). Layfield a Davis herbář odsunuli a u druhé složky mají výsledek obráceně.

**Co by bylo nové.** Herbář A zvlášť, s koncovkami místo slovníku a s p-hodnotami; a které rysy slova se s archem mění.

**Co chybí.** Přepočítat druhou složku jejich způsobem a vysvětlit rozdíl. Sehnat Timmovu recenzi jejich článku.

## 7. Styl jde za rukou, ne za „jazykem“

**Co jsme viděli.** [Základ písma mají všechny ruce stejný](../../EXPERIMENTY.md#pravidla-pisma-po-rukach); [síla švu](../../EXPERIMENTY.md#je-sev-stejny-u-vsech-pisaru), `-am` na konci řádku a obliba `aiin` se liší podle ruky. Ruka 3 píše [obě podoby textu](../../RUKOPIS.md#dve-podoby-textu-a-a-b) a v obou má svůj šev a své `-am`. Ruce 2 a 3 tvoří jednu skupinu, ruce 1, 4 a 5 druhou. (`PISARI.md`, `docs/FAKTA.md` H11, H12.)

**Co je známé.** Pět písařů (Davis 2020), rozdíly mezi A a B (Currier).

**Co by bylo nové.** Nevíme; novost jsme v rešerši neověřovali.

**Co chybí.** Rešerše. Ruce 4 a 5 mají málo textu.

## 8. Popisky v lázních: postavy ano, voda ne

**Co jsme viděli.** Slovo z popisku postavy je na vlastní stránce o polovinu častější než na ostatních stránkách téhož archu; u popisků trubek a vody ne. Tvar slova přitom druh věci neprozradí a tatáž slova stojí u obou. (`docs/FAKTA.md` I12, I13; stránky `docs/popisky/PREHLED.md`.)

**Co je známé.** Že popisky jsou vzácná slova na `ok-/ot-` (Zandbergen 2026, Ponzi 2016).

**Co by bylo nové.** Rozdíl mezi dvěma druhy popisků s kontrolou na arch. Novost neověřena.

**Co chybí.** Je to jedenáct stránek a devět testů; výsledek je po korekci na hraně. Samo o sobě na článek málo, hodí se jako oddíl jinam.

## 9. Slovo patří slovu míň než v jazyce

**Co jsme viděli.** [Stejný kmen na jiném archu má stejnou koncovku](../../EXPERIMENTY.md#drzi-si-kmen-svou-koncovku-a-zacatek-na-jinem-archu) jen ve 28–35 % toho, co je nad náhodu možné (texty typicky 70 %). [Čtyři z pěti běžných delších slov jdou rozříznout na dvě samostatně běžná slova](../../EXPERIMENTY.md#slepena-slova-je-slovo-nejmensi-jednotka) (texty jedno z osmi). (`docs/FAKTA.md` G12, G11.)

**Co je známé.** Sloty ve slově (Stolfi, Zattera 2022), nestálé mezery (Rozanova a Temerev 2026).

**Co by bylo nové.** Obě míry s kalibrací na textech. Novost neověřena.

**Co chybí.** Rešerše. První verze téhle míry měla chybu (různé řezy pro Voynich a pro texty) a opravila ji až recenze; chce to ještě jednu nezávislou kontrolu. Druhé číslo je od 3. 10. vysvětlené jako zvyk v psaní mezer (krátký kus psaný dohromady s dalším slovem); ani jedno z obou čísel na textu s rozdělenými slitými slovy změřené není (A17, A18; [rukopis s rozdělenými slitými slovy](../pozorovani/odlity_korpus.md)).

## Co na článek není

- **Vysoký znak jako oddělovač slov:** [test](../../EXPERIMENTY.md#je-vysoky-znak-skutecny-oddelovac-slov) je nový, ale vyvrací hypotézu, kterou nikdo vážně nehájí.
- **[Generátor bez obsahu](../../EXPERIMENTY.md#generator-bez-obsahu-gen-a) a „[návod pro písaře](../gramatika/navod_pisare.md)“:** skóre je z větší části kruh (tabulky spočítané z měřeného textu). Dokud nebude návod, který se vejde do hlavy a tabulky nemá z Voynichu, není co publikovat.
- **Páry rostlin:** dřívější nález se na [předem vybraných párech](../../EXPERIMENTY.md#predregistrovany-test-paru-rostlin) nepotvrdil.

## Poznámka k metodě

Dvě věci z téhle práce by se hodily do metodického odstavce kteréhokoli z článků. Zaprvé pravidlo „než řeknu vyloučeno, zasadím hledaný signál do dat a ověřím, že ho test najde, v realistické síle a s chybami“: [tři nezávislé recenze](../../EXPERIMENTY.md#tri-recenze-nocni-prace) našly v jedné noci přehnaná tvrzení právě tam, kde kontrola byla čistší než zkoumaná věc. Zadruhé [slepé čtení](../../EXPERIMENTY.md#14-cteni-ocima-a-pokusy-s-agenty) jazykovým modelem jako test čitelnosti: čtenář dostane skutečný text s chybami, kontrolu a zkoumaný text a neví, který je který.
