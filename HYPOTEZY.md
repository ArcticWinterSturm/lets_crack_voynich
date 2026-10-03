# Co to není a co to může být

Hypotéza je tvrzení o tom, co rukopis je. Tahle kapitola je bere jednu po druhé: co říká, co by v textu muselo být vidět, a co vidět je. Vlastnosti textu, o které se opírá, popisuje `VLASTNOSTI.md`; čísla jsou ve `docs/FAKTA.md` (odkazy v závorkách); jednotlivé pokusy v `EXPERIMENTY.md`.

## Jak se rozhoduje

Rukopis nikdo nepřečetl, takže ho nečteme. Vyškrtáváme, co to být nemůže. Každé vyškrtnutí má cenu jen tehdy, když test umí ukázat i opak, proto má každý tři kroky:

1. Vyrobím text, o kterém vím, že hypotéze odpovídá (latina zašifrovaná danou šifrou, skutečný seznam, text psaný po sloupcích), a ověřím, že to test pozná.
2. Pustím test na zamíchaný text, kde nesmí ukázat nic.
3. Teprve pak ho pustím na Voynich.

Podle toho, jak dobře dopadl krok 1, má vyškrtnutí jednu ze tří vah:

- **padlo spolehlivě:** test hledanou věc na kontrole vidí, ve Voynichu není;
- **padlo slabě:** ve Voynichu není, ale test by ji neviděl vždycky (malá síla);
- **otevřené:** zkoušeno, nenalezeno, a test na vyloučení nestačí.

V noci 2. 10. 2026 prošel souhrn třemi nezávislými recenzemi a každá našla tvrzení silnější, než kolik unesla kontrola. Co bylo staženo, je ve `docs/FAKTA.md`, oddíl N.

## Co musí umět každé vysvětlení

1. Slova v řádku jsou až na šev navzájem zaměnitelná: předchozí slovo nenapovídá další.
2. Začátek slova se řídí posledním znakem slova před ním, jen uvnitř řádku.
3. Řádek je celek: vyplňuje šířku, má značku na začátku a `-am` na konci.
4. Slovo je začátek + jádro + koncovka; koncovek je málo a každý kmen bere skoro všechny.
5. Slovník je bohatý a otevřený jako u jazyka.
6. Oblíbená slova a koncovky drží přes celý arch pergamenu a pomalu se mění; nejsilnější změna je přechod A→B.
7. Popisky u obrázků jsou vzácná slova v základní podobě `ok-`.
8. Žádné formule, skoro žádná opakovaná spojení.

## Co to není

### Záměna písmen: každé písmeno jazyka má svůj znak

Nejjednodušší šifra. Padá ze dvou stran. Znaky Voynichu mají pevné místo ve slově a nesou 1,9 bitu, písmena žádného jazyka ne a záměna na tom nic nezmění (A1, A2). A přímo: lamač, který hledá klíč proti modelu jazyka, rozlomil každý ze 463 srovnávacích textů (nejhůř 96,5 % písmen správně), Voynich pod žádným z nich.

Platí jen pro přísnou záměnu jedna ku jedné se slovními mezerami. Písmo, kde má písmeno víc tvarů, tím vyloučené není; viz níže.

### Jazyk psaný vlastním písmem, slovo za slovo

Tedy: někdo mluví italsky, hebrejsky nebo čínsky a zapisuje to neznámou abecedou. Pak by se slova chovala jako slova. V každém z 503 textů v 84 jazykových skupinách pomůže předchozí slovo odhadnout další (nejméně 0,020 bitu, typicky 0,25); ve Voynichu ne (0,005). Sousední slova se neshodují v koncovkách, nejsou tu stálá krátká slova na stálých místech, nejsou tu formule (F1, G1, E10).

Zkoušeli jsme i jazyky, které jsou Voynichu stavbou nejblíž. Čínština a vietnamština psané po slabikách mají předvídatelné znaky a málo koncovek, ale návaznost slov 50–150× silnější. Sanskrt má spojování hlásek na hranici slov, ale běžné znaky. Keltské jazyky mění začátek slova podle souseda, ale spouští to konkrétní slovo, ne znak. Jazyky s příponami (maďarština, finština, baskičtina) vycházejí jako čeština. Žádný text nemá dvě z těžkých vlastností najednou (oddíl M).

### Kódová kniha, záměna celých slov, pevné zkratky

Slovo jazyka → jedno slovo rukopisu. Takový zápis zachová pořadí slov, a tím i návaznost a opakované řady: stejná věta dá pokaždé stejnou řadu slov. Řada čtyř slov se ale v rukopisu doslova skoro nevrátí (ruce 1 a 3: 0–1 pozice z tisíce; texty typicky 87). Pro ruku 2 to po sloučení volných tvarů neplatí, viz „Co zůstává ve hře“ (F1, F18).

### Slabika jako slovo

Pak by „slova“ měla slovník slabik: málo různých, skoro žádná jednorázová. Voynich má jednorázových slov dvě třetiny, jako slova jazyka (slabiky 0,33). A dosazování slabik dává u Voynichu stejně „skutečných slov“ jako u zamíchaného Voynichu (C2).

### Přeskládaný text

Písmena přeházená uvnitř slova by rozbila pevná místa znaků. Slova přeházená v řádku by smazala rozdíl mezi vzdáleností 1 a 2, který text má. Text psaný po sloupcích nebo čtený svisle a šikmo by měl návaznost pod sebou; není tam žádná (transponovaná latina ji má). Pořadí rozbité na dálku do 300 slov taky ne (A2, E7, E8, E15).

### Skryté mezery, mezery na špatném místě

`q` jako tajná mezera nefunguje (slova na `q` se sobě nevyhýbají). Vysoký znak jako oddělovač taky ne. Mezery jsou sice nestálé u krátkých kousků (`s ain` vedle `sain`), ale když je srovnám, text se jazyku nepřiblíží (I9, D10).

### Výplň a rozvláčná záměna

„Každé druhé písmeno je vata“ (hra typu la-ma) nebo „písmeno = pevná skupina znaků“. Skoro prázdných znaků je 8 %, na úroveň jazyka by jich muselo být 40 %. A po rozřezání na skupiny by se otisk vrátil k jazyku; nevrátí (A10, oddíl L).

### Písmeno → slovo z tabulky (Trithemius)

Každé písmeno zprávy se zapíše jako celé slovo z tabulky. S jedním pevným klíčem by častá slova byla v textu rozprostřená rovnoměrně; ve Voynichu se shlukují po arších. A slovník by byl uzavřený (jen slova z tabulky); je otevřený. S mnoha tabulkami, které se střídají po arších, to vyloučit neumíme, viz níže (H3, C3).

### Klíč, který se posouvá

Tabulka s klíčem, který se mění s každým slovem, by nechala periodu; žádná perioda 2–40 tam není. Běžící klíč s restartem na odstavci nebo stránce taky ne. Klíč po řádcích, zapsaný prvním znakem řádku: řádky se stejným prvním znakem se sobě nepodobají víc než jiné (F20).

### Řídká zpráva schovaná ve výplni

Myšlenka: většina textu je vata a zpráva je jen v něčem malém. Zkoušené nosiče:

- **délky běhů ve volných tvarech** (`k k t k t t…`): padlo spolehlivě;
- **proud koncovek:** koncovka má místo na 3,4–3,7 bitu, ale jejich pořadí nenese nic (0,03 bitu; proud písmen jakéhokoli textu nejméně 0,22) (G9);
- **slovo jako číslo v počítané řadě:** sousední slova „nepočítají“, římské číslice ano (F19);
- **vzácná slova jako text, častá jako vata:** ani proud vzácných slov nemá návaznost (F13).

### Verš, seznam, tabulka

Verš ne: řádky se nerýmují a poslední řádek odstavce je kratší. Seznam nebo tabulka taky ne, a to je důležité: skutečné seznamy a tabulky návaznost slov mají (glosář 0,15, astronomické tabulky 0,3–0,6, pozemková kniha 0,43). Nulu dá jen seznam v náhodném pořadí (E6, F11, F15).

### Opisování s obměnou, mřížky, hotové generátory

Timm a Schinner navrhli, že písař opisuje slova o kus výš a trochu je mění. Jejich generátor vyrábí 49× víc opakování ob jedno slovo, než text má, a skoro žádnou vazbu přes mezeru. Cardanova mřížka a další publikované generátory vazbu přes mezeru taky nevyrobí (podle literatury, sami jsme netestovali) (F6, F8, D13). Místa, která se v rukopisu vracejí s obměnou, existují, ale je jich řádově míň než v kterémkoli skutečném textu, nejsou doslovná a text bez obsahu jich má stejně (F21).

### Vymyšlená slova, lidský nesmysl

Dobové texty z „neznámých slov“ (jména andělů, Trithemius, Dee) a 36 lidí, kteří schválně psali nesmysly, vypadají jinak: slova se jim skoro neopakují, znaky nesou přes 3 bity, šev nemají. Voynich má opakování jako běžný text. Kdo improvizuje, takhle nepíše (C9, oddíl L).

### Popisky jako jména, čísla nebo názvy

U kresby čekáme jméno, účel nebo část věci. Popisky se tak nechovají.

- **Nejsou to čísla.** Popisky zodiaku (třicet postav kolem znamení) netvoří řadu: sousedé si nejsou podobní, stejné místo na dvou stránkách nemá stejný popisek, `ok` a `ot` se střídají náhodně. Kontrola s číslicemi v týchž prstencích vychází desítkami odchylek (I18).
- **Nejsou to známé názvy.** Dosazování názvů měsíců, znamení, hvězd a planet v jedenácti jazycích včetně hebrejštiny a arabštiny přečte nejvýš 4–7 popisků z 380, stejně jako u náhodných slov textu; zasazené názvy přitom metoda i slepí čtenáři najdou (I20).
- **Nejsou to jména věcí.** Tatáž slova stojí u různých druhů věcí; vzácné slovo z popisku kořene nestojí u rostliny, která takový kořen má (P16); čtení textu „přes věci“, kde se popiskové slovo nahradí tím, u čeho stojí, smysl nedá (P15).
- **Text stránky o svých popiscích nemluví.** Popiskové slovo je na své stránce častější jen o tolik, o kolik jsou tam častější všechna slova téže rodiny.
- **Gramatika z toho nevyjde.** Koncovka slovo do třídy neřadí, žádná skupina slov nemá vlastní místo ani vlastní tvary (`docs/gramatika/SYNTEZA.md`).

### Slovo jako index do slovníku

Slovo jako cesta předpona → jádro → koncovka do stromového slovníku popisuje stavbu slov dobře, ale předpona není patro slovníku (řídí ji sousední slovo), pravidlo „použitou cestu na řádku neopakuj“ neplatí (tvary se na řádku opakují víc než náhodou) a indexy hesel v pořadí řeči by na sebe navazovaly (`docs/pozorovani/strom_slovnik.md`).

### Nadpisy a jména v textu

První slovo herbářové stránky není jméno rostliny: totéž slovo stojí nad různými rostlinami a pod zdobeným znakem je běžné slovo. První slovo odstavce není nadpis. Popisky zodiaku nejsou čísla dní (E9, I16, I3).

### Podvrh pro Rudolfa II.

Pergamen je z let 1404–1438 (radiokarbon), písmo a číslování složek z 15. století. Rudolf vládl o 150 let později. Tohle je z literatury, ne z našich měření.

## Co padlo jen slabě

- **Akrostich** (zpráva v prvních znacích řádků). Sloupec má fakticky osm znaků, takže plná abeceda jedna ku jedné to není. Zprávu, která by se do osmi znaků vešla slitím písmen, test zachytí u 70 % jazyků v A a 85 % v B. Co ve sloupci je, vysvětlí pravidlo „nezačínej jako řádek nad tebou“ (E16).
- **Bit na slovo ve volných tvarech** (`k` = 0, `t` = 1). Nenalezeno, ale test ztratí sílu při jednom vynechaném bitu na sto (B8).
- **Zpráva v označených slovech.** Zkoušeno 16 způsobů, jak slova označit; libovolné podmnožiny ne.
- **Slovo na stránce jako jméno rostliny.** Na osmi párech „táž rostlina dvakrát“, určených předem jen z obrázků, žádná podobnost; na druhé straně listu taky ne. Test by signál viděl, jen kdyby byla většina párů pravá (I17, I19).
- **Číslovky psané slovy.** Nenalezeny, ale hledání je nenajde ani ve skutečných textech se zamaskovanými slovy (`docs/pozorovani/cisla.md`).

## Co zůstává ve hře

### Postup bez čitelného obsahu

Text nevzniká zápisem řeči, ale postupem: písař má v hlavě zásobu jader, malou sadu koncovek a začátků, pár pravidel o tom, co se lepí k čemu a co patří na začátek a konec řádku, a oblibu, která se mu arch od archu posouvá. Slova nejsou vymyšlená na místě; vypadávají z pravidel.

Pro: tvar slova se řídí místem v řádku písma a řádky se lámou podle kresby. Slovo jde rozříznout na samostatně běžné kusy. Text nezanechává žádnou stopu sledu, kterou obsah obvykle zanechá. Tři čtenáři nenašli jediné pravidlo typu „po X má Y tvar Z“, všechna jsou o poloze. Postup jde sepsat jako návod na dvě stránky (`docs/gramatika/navod_pisare.md`) a text podle něj splní 19–21 z 21 změřených faktů.

Proti a výhrady: to skóre je z větší části kruh, protože tabulky návodu jsou spočítané z Voynichu (pytel slov z B dá 13, tabulky bez laděných voleb 15). Osm z devíti čtenářů naslepo rukopis od návodu rozezná. Návod neumí tvary na konci řádku a má poloviční směr v pořadí slov. A hlavně cena: pergamen z celého stáda, měsíce práce pěti lidí. Na podvod stačí cokoli; tahle struktura k oklamání nebyla potřeba.

### Hesla ve zkratce

Podoba „jazyka za textem“, která přes den vypadala jako jediná nevyloučená, a večer neprošla recenzí. Podklad nejsou věty zapsané slovo za slovem, ale hesla: písař zapisuje slova, na kterých záleží (vlastnosti, přísady, jména), každé zkrácené do jádra a třídy koncovky, s volným začátkem a koncem. Za běžná slova (spojky, předložky, členy) dělá jednu z několika značek, nebo je vynechá. Paměťová pomůcka pro toho, kdo obsah zná.

Co vypadalo, že pro to mluví (`scripts/keyword_cipher.py`; čísla ve `docs/FAKTA.md`, oddíl L): návaznost slov po takové zkratce spadne do Voynichova rozsahu u 44 až 52 z 63 jazykových skupin, a text splní typicky 17 z 21 změřených faktů.

Co z toho zbylo po páté recenzi:

- **Skóre o heslech nic neříká.** Tatáž zkratka nad náhodnými řetězci písmen bez jakéhokoli jazyka dá 18 z 21, nad zamíchanými slovy 17, nad skutečným textem 15–18. Jedenáct až dvanáct faktů vyrobí zkratka sama, dalších pět šest dodá jakýkoli slovník s pár častými a mnoha vzácnými slovy. Zkratka je generátor; rozdíl proti návodu pro písaře je rozdíl dvou generátorů, ne „obsah proti bez obsahu“.
- **Návaznost slov nezmizí, jen ji míra přestane vidět.** Značky za běžná slova jsou přeznačení a volná koncovka rozdrobí slovo na víc tvarů. V části, kterou zkratka zachovává (samotná jádra slov), pořadí hesel vidět je. Se značkami za běžná slova: medián 0,047 bitu přes 63 jazykových skupin, nejméně 0,009; rukopis 0,000–0,003. Tatáž slova před zápisem zamíchaná dají 0,000–0,002, takže to opravdu měří pořadí. Když se běžná slova vynechají úplně, je rozdíl menší (medián 0,034, sedm textů z 62 pod 0,010, jeden pod 0,005), ale i tam leží rukopis pod skoro všemi (`scripts/core_gain.py`).
- **Zkratka píše slova, která v rukopisu nejsou.** Jen čtvrtina až třetina napsaných slov se v podobě B vyskytuje (druhá půlka B proti první 83 %, návod pro písaře 91 %). Síto faktů tohle nezkouší.
- **Opakované řady slov proti heslům nemluví,** to drží: volná koncovka je smaže.

K tomu starší výhrady: tabulky jader a koncovek jsou spočítané z Voynichu; čtyři jádra pokrývají polovinu slov, na hesla málo; odstavec receptů se nechová jako heslo o jedné věci; popisky u kreseb nevypadají jako zkrácená jména věcí.

Hesla psaná v pořadí touhle zkratkou se tedy od rukopisu odlišit dají, a v jejich neprospěch. Nevyřízená zůstává jen obecnější myšlenka, že slovo je notace něčeho, co nemá pořadí řeči.

### Zápis se stavem

Popisky u kreseb ukazují, že jestli text něco nese, tvar slova nezávisí jen na tom, co znamená. Tatáž slova stojí u postavy, u trubky i u kusu rostliny (55 z 85 slov, která jsou popiskem víckrát, stojí u více druhů věcí); popisky nosí koncovky, které zrovna nosí text jejich stránky; třetina popisků v lázních patří mezi nejběžnější slova oddílu; a nejsou to čísla ani známé názvy. Zápis, kde stejná věc vychází pokaždé jinak podle místa (arch, stránka, sousední slovo) a různé věci na jednom místě podobně, by na to seděl: tabulky, které se střídají po arších, nebo otočné kruhy. Rukopis sám kruhy kreslí.

Šifra „písmeno → slovo“ s mnoha tabulkami po arších sem patří taky. Musela by vysvětlit, proč se shlukují rodiny tvarů se stejnou koncovkou, a kapacitou je drahá: při slově za písmeno a polovině výplně nese celý rukopis pár stran textu.

Jednu rodinu takových zápisů už napadnout jde. Devět úsporných šifer, které píšou slovo ze začátku, jádra a koncovky a nejsou delší než asi dvojnásobek vstupu, zapsalo 50 až 63 srovnávacích textů (`scripts/cipher_family.py`). Vyšlo tohle:

- Šifra, která píše v pořadí řeči, nechá mezi sousedními slovy 0,07 až 0,64 bitu návaznosti. Rukopis má 0,005. Platí to i pro kotouč otočený jednou za arch: v samotných jádrech po něm zůstane medián 0,088 bitu na 574 textech, v rukopisu 0,000 až 0,003 (`scripts/disc_cipher.py`).
- Šifra se stavem, který se mění po každém slově, pořadí schovat umí. Buď ale nechá stopu po stavu (předchozí koncovka prozradí další jádro: 0,2 bitu proti 0,03 až 0,08 v rukopisu), nebo srovná četnosti jader naplocho (čtyři nejčastější jádra dělají 9 až 34 % slov, v rukopisu 45 až 53 %).
- Rukopis má obojí zároveň, nerovné četnosti jader a žádné pořadí. To žádná z těch devíti šifer nad souvislým textem neumí, a sedm dalších postavených přímo na tomhle rozporu (indikátor, klíč jen u části slov, výplň, řádek na přeskáčku, první slabiky) taky ne: čím větší díl slov klíč zakryje, tím míň je vidět pořadí a tím plošší jsou jádra.

Dvě věci k tomu přibyly.

**Dva kotouče sedí ve čtyřech mírách a padají na slovníku.** Slovo rukopisu se chová jako tři části: přední kus (všechno před `e`), počet `e` a zadní kus (`docs/pozorovani/krouzky.md`). Přes tři ruce má přední kus 17 běžných nastavení a zadní 15; sedmnáctka ale závisí na prahu a na ruce a oba kusy nejsou nezávislé, sdílejí 0,56 až 0,74 bitu. Šifra postavená přesně na tom (slabika na slovo, začátek slabiky volí přední kus, zbytek počet `e` a zadní kus, oba kotouče se po každém slově pootočí) je první, která má nerovné četnosti jader a žádné pořadí zároveň: návaznost slov 0,003, návaznost jader 0,002, koncovka → další jádro 0,072, čtyři nejčastější jádra 51 % slov, 1,4 znaku na písmeno vstupu. Nerovnost jader tu ovšem není z textu, je ze seznamu sedmnácti předních kusů. A šifra padá jinde: umí nejvýš 867 různých slov, na 20 000 slovech jich napíše 855 a jen 2 % z nich stojí jednou. Rukopis má na stejné délce 3 290 různých slov a 65 % z nich jednou (`data/cipher_family_run3.txt`, `docs/hypotezy_agenti/mechanismus.md`, oddíl M7).

**Slovník rukopisu odpovídá slovu za slovo textu.** Jak by malé kotouče daly tak velký slovník, je spočítané na slabikách 50 textů (`scripts/vocabulary_of_discs.py`). Jedno nastavení na slabiku dá 794 různých slov a 13 % jednorázových. Když se vzácné slabiky hláskují dvěma nastaveními v jednom slově, vyjde 1 114 a 32 %, s volnými tvary písaře 2 392 a 41 %. Teprve když je psané slovo celé slovo textu, tedy nastavení jeho slabik psaná dohromady, vyjde 3 425 a 57 %, s volnými tvary 5 396 a 65 %. Slova těch textů sama mají 3 442 a 57 %. Jednotkou psaného slova by tedy muselo být slovo textu, ne slabika. To je počet slov, ne změřená šifra: jestli takový zápis schová pořadí řeči a udrží krátké slovo, spočítané není.

Je to osmnáct šifer a jedna kontrola, ne důkaz o všech. Otevřený zůstává zápis, kde je psané slovo celé slovo textu a stav přitom není vidět v textu. Konkrétní mechanismy, tabulka měření a testy, které by zápis se stavem odlišily od postupu bez obsahu, jsou v `docs/hypotezy_agenti/mechanismus.md`.

### Jazyk psaný písmem s více tvary na písmeno

Písmeno má několik tvarů (volné varianty, jiný tvar na konci slova), několik písmen může sdílet znak. Takové písmo lamač záměny nevidí. Zkusili jsme ho rozlomit lamačem, který dovolí víc znaků na písmeno, a výsledek dali číst naslepo: dvanáct čtení, vždy „ne-jazyk“; skutečný text s osmi procenty chyb přečten devětkrát z devíti. Lamač ale není spolehlivý a kontrola pro klíč, který písmena slévá a štěpí, chybí, takže to vyloučení není.

Z druhé strany (2. 10. odpoledne): souvislý text 68 jazykových skupin přepsaný osmnácti takovými písmy splní nejvýš 10 z 18 obecných faktů a v žádném nevyjde zároveň nulová návaznost slov a Voynichův slovník. Recenze ale ukázala, proč to není vyloučení: u písem s volnými tvary návaznost nezmizí, jen ji míra přestane vidět. Když se slovník rozdrobí na varianty, je text o 23 tisících slovech na odhad moc krátký; zasazená vazba třikrát silnější než řeč vyjde pod prahem. Platí tedy jen slabší věta: jednoduché písmo z téhle rodiny, které by z normální řeči udělalo Voynich, jsme nenašli.

Večer se to posunulo. Míra, která nejdřív sloučí zaměnitelné znaky a teprve pak měří návaznost, vidí skutečný text i v písmu, kde má každý znak dva stejně časté tvary: u všech 35 zkoušených jazyků vyjde nejméně 0,05 bitu, rukopis 0,001–0,002. Pro tuhle rodinu písem (jeden volný druhý tvar na znak) tedy nulová návaznost není slepota míry a jazyk v pořadí řeči pod ní není. Písmo, kde se tvar volí podle sousedního znaku uvnitř slova, předvídatelnost znaků nevysvětlí (ubere 0,03–0,17 bitu). Otevřené zůstávají tři a více tvarů na písmeno a varianty celých slov (`scripts/todo_scripts.py`).

### Pevný předpis u ruky 2

Lázně mají po srovnání mezer a sloučení volných tvarů opakované řady čtyř až šesti slov v rozsahu skutečných textů. Vypsané (`data/todo_anchors.tsv`) jsou to hlavně návraty několika slov: `qokedy qokedy qokedy`, `ol chedy qol chedy`, jedna šestice a čtyři pětice, skoro všechno na třech stránkách lázní. Je jich víc, než dá šev a malá zásoba slov (29 z tisíce proti 18), ale pořád na dolním okraji skutečných textů a žádná řada není z vzácných slov. Na předpis s obsahem to nevypadá; spíš písař, který se v lázních točí v několika slovech.

### Slabá zpráva v jádrech

Třeba první písmeno každého slova. Statisticky neviditelná i při plné hustotě; nic pro ni nemluví a nic proti ní.

## Úvahy mimo měření

**Cena.** Drahý pergamen, měsíce práce více lidí, plynulé písmo skoro bez oprav. Takovou zakázku nikdo nezadá na nic. Cena dokládá hodnotu pro zadavatele, ne čitelnost; ale tlačí k tomu, že kniha něco nese.

**Obsah podle kreseb.** Kdyby kniha něco nesla, nabízí se lékařská příručka: byliny, lékařská astrologie, „lázně“ jako tělo a tekutiny, přípravky. Je to čtení obrázků, neměřeno; text sám jde za archem, ne za obrázkem.

**Kapacita.** Když je jednotkou slovo, nese rukopis tolik, kolik vypadá (35 tisíc slov). Když je jednotkou část slova nebo písmeno na slovo s výplní, vejde se do něj pár desítek stran. Cena tlačí k jednotce „slovo ≈ slovo“, kterou měření vylučuje nejtvrději. Obojí zároveň splní jen hesla bez pořadí.

**Z hlavy.** Podmínka RemoteFox na každý mechanismus: proveditelný z hlavy brkem, naučitelný pěti lidem, psaný plynule. Tabulka, do které se u každého znaku dívám, takový text nedá.

**Náhoda se špatně předstírá.** Kdo se o náhodu snaží vědomě, vyrobí text moc nebo málo náhodný. Voynich leží v úzkém pásmu: slova skoro jako kostka, znaky tuhá pravidla, slovník jako jazyk. Text bez obsahu by tedy nevznikl improvizací, ale naučeným postupem.

Pohled RemoteFox se během práce posunul od „jazyk a šifra“ k „propracovaný nesmysl“, s tím, že cenu zakázky to nevysvětluje. Pracovní zadání od 2. 10. je přesto: předpokládat normální jazyk a hledat převod, který písař zvládne z hlavy.

## Co by rozhodlo

Z textu samotného zatím mezi „postupem bez obsahu“, „hesly ve zkratce“ a „zápisem se stavem“ rozhodnout nejde. Chce to záchytný bod zvenku: rostlinu nakreslenou dvakrát a slovo u obou kreseb, s páry určenými lidmi; nebo písařské opravy na skenech. Konkrétní kroky jsou v `TODO.md`.

## Příloha: přehled hypotéz se stavem

✖ vyloučeno měřením · ▽ oslabeno · ○ otevřené · ▲ popisuje text nejlíp.

| hypotéza | stav | co ji shazuje nebo drží |
|---|---|---|
| přirozený jazyk psaný vlastním písmem, slovo za slovo | ✖ | F1, G1, G5 |
| záměna písmen jedna ku jedné | ✖ | A1, A2, lamač na 463 textech |
| záměna celých slov, kódová kniha, zkratky | ✖ pro ruce 1 a 3 | F1, F18 |
| slabika = slovo | ✖ | C2, I1 |
| přeházení písmen, slov, sloupců | ✖ | A2, E7, E8, E15 |
| `q` nebo jiný znak jako skrytá mezera | ✖ | I9, D10 |
| výplň typu la/ma, rozvláčná záměna | ✖ | A10, oddíl L |
| písmeno → slovo z jedné tabulky | ✖ | C3, H3 |
| zápis bez samohlásek nad románským jazykem | ✖ jako celé vysvětlení | F1, N10 |
| jazyk s příponami | ✖ | F1 |
| severoitalské nářečí foneticky | ✖ ve tvaru slovo = slovo | F1, N3 |
| verš | ✖ | E6 |
| opisování s obměnou (Timm a Schinner) | ✖ v jejich podobě | F6, F8, D13 |
| klíč posouvaný po slovech, běžící klíč, klíč po řádcích | ✖ | F20 |
| vymyšlená slova, lidský nesmysl | ✖ | C9, oddíl L |
| seznam nebo tabulka s pořadím | ✖ | F11, F15 |
| typologicky exotický jazyk (tónový, se sandhi, s mutacemi) | ▽ | oddíl M: žádný nemá dvě těžké vlastnosti najednou |
| většina slov jsou nuly, skutečná slova řídce | ▽ | F13; libovolné podmnožiny netestovány |
| slabika na slovo s výplní | ▽ | I1; útok nemá sílu |
| část slova = písmeno, mezery jsou výplň | ▽ | vazby částí vycházejí jako u generátoru bez obsahu |
| text popisuje obrázek na stránce | ▽ | H5, H6; pro mluví jen I13 |
| akrostich, bit ve volných tvarech | ▽ slabě | E16, B8 |
| zápis se stavem (tabulky po arších, otočné kruhy) | ○ zúženo | sedí na popisky a módu archu; osmnáct úsporných šifer nad souvislým textem padá (nechají pořadí, stopu po stavu, nebo srovnají četnosti jader; dva kotouče s počítadlem `e` v těch mírách sedí, ale umí jen 867 slov); otevřený je zápis, kde psané slovo je celé slovo textu a stav není vidět |
| jazyk v písmu s více tvary na písmeno | ○ zúženo | lamač nestačí; souvislý text v deseti takových písmech neprojde |
| pevný předpis u ruky 2 | ○ | F18 |
| hesla ve zkratce, běžná slova značkami | ✖ slabě | skóre síta dá i šum bez jazyka; v jádrech zůstává pořadí hesel, rukopis ho nemá; píše slova, která v rukopisu nejsou |
| popisky jako čísla, známé názvy nebo jména věcí | ✖ | I18, I20, P15, P16 |
| slovo jako index do stromového slovníku v pořadí řeči | ✖ | `tree_index.py`; stavba slova sedí |
| opisování s obměnou uvnitř archu | ✖ | F21 |
| postup bez čitelného obsahu se stavem po arších | ▲ | popisuje text nejlíp; skóre generátoru je z větší části kruh (N16) |

## Pravidla práce s hypotézami

- Každá nová míra hned přes všechny texty v `data/period`, ne přes pár vybraných.
- Než napíšu „vyloučeno“, zasadím hledaný signál do dat a ověřím, že ho test najde, a to v realistické síle a s chybami.
- Generátor laděný proti faktům se hodnotí na rysech, podle kterých laděn nebyl.
- Souhrn po delší samostatné práci jde před čtením do nezávislé recenze; opravy taky.
