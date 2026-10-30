# Typolog: jaký jazyk a jaký zápis by dal naměřené vlastnosti (2. 10. 2026)

Podklad: `VLASTNOSTI.md`, `docs/FAKTA.md` (celé), `docs/distributed/korpusy/jazyky_skupiny.md`, `docs/gramatika/lazne_ruka2.md`. Nic jsem nepočítal. Všechno níže jsou hypotézy; příklady vět v cizích jazycích píšu z hlavy a před použitím je třeba je ověřit proti edici.

## 0. Co říkám předem

Žádná stavba jazyka sama nedá omezení 3 (nulová návaznost slov). Důvod je obecný: jakýkoli zápis, který převádí text v pořadí řeči jednotku po jednotce a vždy stejně, návaznost zachová, ať je jednotkou slovo, slabika, hláska nebo morfém. Menší jednotky ji dokonce mají silnější (slabiky 0,45–0,59, písmena 0,58; [FAKTA L](../FAKTA.md#l-sifry-a-generatory-co-se-zkouselo), F9). Směr „jednotky menší než slovo“ tedy omezení 3 zhoršuje, ne zlepšuje.

Zbývá pět cest, jak může být pod textem jazyk a návaznost přesto nevyjde. Každý kandidát níže používá jednu z nich a píšu kterou.

- **C1, zdroj bez skladby.** Text je výčet jednoslovných položek v libovolném pořadí. Skutečné výčty návaznost mají (F11), takže pořadí by muselo být opravdu libovolné.
- **C2, volná volba zápisu rozložená přes víc přihrádek.** Táž jednotka jazyka má mnoho zápisů a písař volí podle [švu](../../VLASTNOSTI.md#sev-mezi-slovy), řádku a zvyku archu. Návaznost tím nezmizí, jen se schová: žádná jednotlivá přihrádka ji neukáže a na celých slovech je vzorek moc řídký. F2 (jádra 0,001) říká, že identita nesmí sedět v jádru samotném.
- **C3, výplň.** Většina slov nenese nic a je volena pro zvuk nebo vzhled. F13 vylučuje verzi „častá slova jsou výplň“; zbývá verze, kde se výplň od textu neliší četností.
- **C4, pořadí rozbité na vzdálenost větší než 12 slov.** Slova se nepíšou v pořadí řeči (opis z lístků, z tabulky, z předlohy s neznámým směrem čtení). E15 a F16 vylučují mřížku a krátké vzdálenosti.
- **C5, slovo není jednotka jazyka, ale samostatný záznam** (číslo, kód, značka vlastnosti). Pak jazyk není v pořadí slov, ale uvnitř slova.

Jedna věc v datech mluví pro to, že něco jazykového zbývá: generátor `gen_d` dává zisk tříd 0,030, rukopis 0,098 (FAKTA L). Tenhle zbytek je jediné místo, kde se podle mě vyplatí jazyk hledat.

## A. Kandidáti, seřazení

Řadím podle toho, kolik těžkých omezení kandidát vysvětlí stavbou, a ne podle historické líbivosti.

### 1. Slabičné písmo s mnoha volnými tvary na slabiku (typ man'yōgana a hentaigana)

**Skutečný vzor.** Stará japonština psaná man'yōganou: každá slabika má až desítky zaměnitelných znaků a volba je věc písaře a svitku. V pozdější kaligrafii kany platí zvyk střídat tvary, když se slabika opakuje blízko sebe, a některé tvary se drží začátku nebo konce řádku. Evropská obdoba ve slabší míře: roztažitelná písmena na konci řádku v hebrejských rukopisech a kašída v arabských.

**Jak se píše věta.** Man'yōshū 5:793: `余能奈可波 牟奈之伎母乃等 志流等伎子 伊与余麻須万須 加奈之可利家理`, čteno *yo no naka pa / munasiki mono to / siru toki si / iyoyo masumasu / kanasikarikeri*, „když poznám, že svět je prázdná věc, tím víc a víc je mi smutno“. Slabika *ma* je ve slově *masumasu* napsaná dvakrát jinak (`麻`, `万`), slabika *ka* také (`可`, `加`). Ve voynichovské notaci by slabika byla jedno „slovo“ a volné tvary by byly přihrádky:

```
slabika ka:  [ ] [o] [k] [ain]   nebo  [q][o] [k] [aiin]  nebo  [ ] [o] [t] [ain]
slabika ma:  [ ] [ ] [ch][edy]   nebo  [ ] [ ] [sh][edy]  nebo  [ ] [ ] [ch][eedy]
```

To je ilustrace principu, ne čtení.

**Omezení.** 1 ano (tabulka je navržená jako mřížka, proto je plná). 2 ano (slabika = slovo, jako čínština v pinyinu). 4 ano: tatáž věta se nikdy nenapíše dvakrát stejně, dlouhé řetězce znaků se přitom opakují, protože inventář je malý. 5 ano: obliba tvarů je zvyk pracovní dávky. 6 ano: tvar na začátku a konci řádku a vyhýbání se tvaru nad sebou jsou přesně kaligrafické zvyky tohoto typu. 7 ano: mezera je za slabikou, slovo jazyka hranici nemá. 8 ano: [popisek](../../VLASTNOSTI.md#popisky-a-obrazky) je pár slabik bez ozdob. **3 jen cestou C2 a jen zdánlivě**: návaznost slabik (asi 0,5 bitu) v textu zůstává, jen ji měření na 8 tisících typech nevidí. Kandidát tedy padá, pokud je vidět nemá ani po sloučení tvarů. F2 (jádra 0,001) a F9 (žádný jednotlivý rys) už říkají, že sloučení podle jedné přihrádky nestačí. [Šev](../../VLASTNOSTI.md#sev-mezi-slovy) (D1) nevysvětluje, musí být přidán jako pravidlo volby tvaru.

**Jazyk a cesta.** Jakýkoli; nejlevněji italština nebo němčina psaná po slabikách. Japonština sama v dosahu není. Je to princip, na který může přijít jeden člověk, který chce, aby text vypadal bohatě.

**Test.** Hledání skryté třídy s kontrolou na odloženém vzorku. Typy slov rozdělit do K tříd (K = 20, 40, 80) výměnným algoritmem, který maximalizuje vzájemnou informaci sousedních tříd na liché polovině stránek; změřit ji na sudé polovině a odečíst hodnotu pro slova zamíchaná uvnitř řádku. Třída smí záviset jen na středu slova (jádro, řada `e`, `d`), nesmí vidět první přihrádku ani poslední znak, jinak najde šev. Jazyk pod volnými tvary dá na odloženém vzorku nejméně 0,15 bitu; generátor nulu. Kalibrace: stáhnout Man'yōshū, knihy 5, 14, 15, 17–20 v původním zápisu znaky (tyto knihy jsou psané slabičně), jedno „slovo“ = jeden znak; a italský text zašifrovaný tabulkou [Naibbe](docs/archiv/HYPOTEZY_2026-10-13.md#rozvlacna-sifra-naibbe-a-dva-kralykovy-navrhy) (Greshko 2025).

### 2. Zkrácený zápis slova (začátek + třída konce) nad výčtem bez vět

**Skutečný vzor.** Latinský systém zkratek dotažený do konce: suspenze (slovo uťaté za prvními písmeny) a značka za třídu koncovky (`-us`, `-um`, `-is`, `-orum`). Právnické a lékařské rukopisy 14.–15. století tak píšou běžně; receptář je výčet.

**Jak se píše věta.** *Recipe radicis ireos, foliorum rute, seminis feniculi* („vezmi kořen kosatce, listy routy, semeno fenyklu“):

```
radicis   → [ra]    + třída -s   → [ ][o][k]  [ ][ ][ain]
foliorum  → [fo]    + třída -m   → [ ][ ][ch] [e][d][y]
rute      → [ru]    + třída -e   → [q][o][k]  [ee][ ][y]
```

**Omezení.** 1 ano. 2 ano. 6 a 7 částečně. 4 ano, je-li koncovka volná. **3 cestou C1**: projekt už [změřil 16 z 21](../archiv/EXPERIMENTY_do_2026-10-29.md#sifry-na-dvou-slotech-slova-zkratka-zacatek-trida-konce) (`head_ciphers.py`), ale jen nad seznamem zamíchaným po 300 slovech; nad souvislým textem 0,11–0,78. Skutečný receptář má návaznost 0,35–0,56. Kandidát tedy stojí na tom, zda existuje výčet bez pořadí, a to žádný skutečný žánr není (oddíl C).

**Jazyk a cesta.** Latina nebo italština, severní Itálie, lékařské prostředí. Nejméně exotické.

**Test.** Hranice odstavce (popsán v oddílu B, bod 5). Výčet položek po rostlinách nebo receptech musí mít na hranici odstavce skok ve slovníku jader; generátor s nastavením po arších ho nemá.

### 3. Slabika s přihrádkami, mezera za každou slabikou a psané sandhi (typ tibetština, 'Phags-pa, raný hangul)

**Skutečný vzor.** Tibetská slabika má sedm pevných míst: předpona, nadepsané písmeno, kořen, podepsané písmeno, samohláska, přípona, druhá přípona. Slovo `bsgrubs` je `[b][s][g][r][u][b][s]`. Za každou slabikou je tečka, hranice slov se neznačí. Částice mění první písmeno podle posledního písmene předchozí slabiky: genitiv `kyi` po `d b s`, `gyi` po `n m r l`, `gi` po `g ng`, `'i` po samohlásce; závěrečná částice zdvojí předchozí koncovou souhlásku (`yin no`, `yod do`, `lags so`). Korejský hangul vznikl v roce 1443, tedy ve stejných desetiletích jako pergamen, a v 15. století se psal tak, že koncová souhláska přeskočila na začátek další slabiky: `말ᄊᆞᆷ` + `이` se psalo `말ᄊᆞ미`. Tón se značil tečkami vlevo od slabiky. 'Phags-pa (1269) vymyslel jeden člověk podle tibetštiny.

**Jak se píše věta.** Tibetsky *sman gyi rgyal po* „král léků“, *nad kyi rgyal po* „král nemocí“:

```
sman   [ ][s][m][ ][a][n]
gyi    [ ][ ][g][y][i][ ]     ← po -n
nad    [ ][ ][n][ ][a][d]
kyi    [ ][ ][k][y][i][ ]     ← po -d
rgyal  [ ][r][g][y][a][l]
```

Proti Voynichu: `[q][o][l][k][ch][e][d][y]`; `k` → `ok` → `qok` podle posledního znaku předchozího slova (D2) je stejný druh pravidla jako `gi/kyi/gyi`.

**Omezení.** 1 ano. 2 ano (tibetština ve Wylieho přepisu má v korpusu pevnost pozic vysokou a šev 0,25, [FAKTA M](../FAKTA.md#m-sito-faktu-scripts-archive-facts-py-tests-archive-test-facts-py)). Šev řízený znakem a směrem dopředu ano (D5, D6). 7 ano. **3 ne**: tibetština projde jen 6 z 18 a návaznost slabik má silnou. **4 ne**: překladová literatura je plná formulí. Šev v tibetštině nese deset částic; ve Voynichu ho nesou i slova, která se vyskytnou jednou (D7), a to typ „částice“ vylučuje a nechává jen typ „přeskok souhlásky“ jako v korejštině.

**Jazyk a cesta.** Tibetština ani korejština v Evropě nejsou. Princip slabičného bloku s přihrádkami mohl vidět františkán nebo kupec na cestě k chánům ('Phags-pa je na mongolských pečetích a paizách). Jazyk pod tím by musel být jednoslabičný, nebo by písař dělil na slabiky evropský jazyk.

**Test.** Kolik švu nese uzavřená sada slov. Vazbu „poslední znak → první přihrádka dalšího slova“ rozložit podle typu následujícího slova (bez předpony); spočítat podíl, který nese 20 nejčastějších typů. Tibetština: přes 80 %. Přeskok souhlásky a sanskrtské sandhi: rozloženo rovnoměrně podle četnosti. Kalibrace: tibetština a sanskrt z korpusu; stáhnout středokorejský text v pravopisu 15. století (*Seokbo sangjeol* nebo *Yongbi eocheonga* v Yaleově přepisu po slabikách).

### 4. Jazyk se sandhi a pauzovými tvary, veršovaná příručka, psaná po skupinách znaků (typ sanskrt)

**Skutečný vzor.** Vágbhatova *Aṣṭāṅgahṛdaya* má ze všech 503 textů nejnižší návaznost (0,020), šev řízený hláskou (poměr 11) a pevnost pozic 0,81. Sanskrt má i to, co ukazuje D16: slovo má jiný konec, když po něm nic nenásleduje (pauzový tvar `-ḥ`), než uvnitř věty (`-o`, `-r`, `-ś`).

**Jak se píše věta.** První sloka: *rāgādirogān satatānuṣaktān aśeṣakāyaprasṛtān aśeṣān / autsukyamohāratidāñ jaghāna yo 'pūrvavaidyāya namo 'stu tasmai*, „kdo zničil nemoci počínající vášní, stále lpící, rozlezlé po celém těle, všechny, které dávají touhu, klam a nelibost, tomu lékaři, jaký předtím nebyl, budiž pocta“. `-dān` před `j-` je `-dāñ`; `yaḥ` před `a-` je `yo`; `namaḥ` před `astu` je `namo`. V písmu typu dévanágarí je znak (akšara) řada pevných míst: `[souhlásky nad sebou][samohláska][nosovka nebo výdech]`.

**Omezení.** 3 nejblíž ze všech skutečných textů, ale pořád čtyřikrát nad Voynichem. Šev ano, směr je ale opačný: v sanskrtu se mění konec slova podle následujícího začátku, ve Voynichu začátek podle předchozího konce (D6). Pauzové tvary ano (D16). 6 částečně (verš má pevné místo v řádku). **2 ne v přepisu písmeny** (3,2 bitu na znak); nikdo nezměřil, co dá přepis po místech akšary. 1 ne: sanskrtský slovník není čtyři jádra. 4 neznámo.

**Jazyk a cesta.** Sanskrt v Evropě není. Indoárijský jazyk ale do Evropy přišel přesně v okně pergamenu: Romové jsou doloženi 1407 v Hildesheimu, 1417 v německých zemích, 1422 v Bologni, 1427 v Paříži. Romština byla nepsaný jazyk, tedy přesně případ „písmo vymyšlené jedním člověkem“. Sandhi sanskrtského typu ale nemá a romská bible v korpusu nijak nevyčnívá.

**Test.** Přepsat sanskrtské texty z korpusu po místech akšary (jeden znak za každé místo: řada souhlásek, samohláska, koncová značka), mezery dát podle okolních znaků tak, aby šly z 95 % vrátit, a pustit síto. Stáhnout z GRETIL nesegmentované znění *Aṣṭāṅgahṛdaya* a k tomu *Dhanvantari-nighaṇṭu* (veršovaný seznam synonym rostlin, žánr s nejmenší skladbou, jaký znám). Když ani to nedá zisk slova pod 0,01, je typ mrtvý.

### 5. Semitský typ: řetěz předklonek před kmenem, písmo s pozičními tvary (typ arabština, hebrejština)

**Skutečný vzor.** Arabské slovo je `[wa-/fa-][bi-/li-][al-] kmen [koncovka][příklonka]`. Výčet se píše se spojkou před každou položkou. Písmena mají tvar podle místa ve slově (italština arabským písmem má pevnost pozic 0,78–0,81, A3) a na konci řádku se tvary protahují.

**Jak se píše věta.** *wa-yanfaʿu min as-suʿāl wa-r-rabw wa-wajaʿ aṣ-ṣadr*, „a pomáhá od kašle a dušnosti a bolesti hrudi“:

```
wa-yanfaʿu   [wa][ ][yanfaʿ][u]      →  [q][o] jádro konec
as-suʿāl     [  ][l][suʿāl][ ]       →  [ ][o] jádro konec
wa-r-rabw    [wa][l][rabw][ ]        →  [q][o][l] jádro konec
```

**Omezení.** 8 ano a levně: popisek je holé jméno bez spojky, proto bez `qo-`; D9 (osamocené slovo má tvar `ok-`) by byl člen. 6 ano (poziční a řádkové tvary). 2 částečně (A5: poměr jako u zápisu bez samohlásek). 1 částečně: `qo-` se váže jen na jádra s gallows (D3), spojka by si jádra nevybírala. **3 ne, 4 ne**: arabština i hebrejština mají v korpusu běžnou návaznost a silnou shodu. Že `qo-` řídí poslední znak předchozího slova (D2), semitská spojka neumí.

**Jazyk a cesta.** Arabština, hebrejština, židovská arabština: lékař ve Středomoří. Historicky nejsnazší, typologicky slabé.

**Test.** Poloha `qo-` v odstavci při pevném posledním znaku předchozího slova: podíl `qo-` u jader na `k/t` zvlášť pro první tři slova odstavce, první slovo po začátku řádku, vnitřek. Spojka před položkou výčtu má chybět na prvním slově odstavce a být stejně častá jinde, bez ohledu na předchozí znak. Kalibrace: `wa-` v arabských herbářích z korpusu (Ibn al-Bajtár), rozdělených na hesla.

### 6. Aglutinační jazyk se samohláskovou harmonií (typ kypčacká turečtina, maďarština)

**Skutečný vzor.** Turkické slovo je řada míst bez výjimek: `at-lar-ımız-da` „u našich koní“. Přípony mají dvě řady podle kmene (přední a zadní); to by byly řady `-edy/-ey/-eey` proti `-ain/-al/-ar/-ol/-or`, které se podle [gramatiky lázní](../gramatika/lazne_ruka2.md) uvnitř slova skoro vylučují. Kumánština je v italském dosahu doložená (*Codex Cumanicus*, janovští kupci a františkáni na Krymu), tatarských otroků bylo v Janově a Benátkách hodně; maďarština měla vlastní písmo se slitky a vynechanými samohláskami.

**Jak se píše věta.** Kypčacky *otnı suvğa salıp qaynatğıl*, „bylinu dej do vody a svař“ (bylina-AK voda-DAT dát-KONV vařit-KAUS-IMP):

```
ot-nı        [ot][ ][nı]
suv-ğa       [suv][ ][ğa]
sal-ıp       [sal][ ][ıp]
qayna-t-ğıl  [qayna][t][ğıl]
```

**Omezení.** 1 napůl: tabulky jsou plné a bez výjimek, ale kmenů je v jazyce tisíce a stojí vpředu; ve Voynichu pokryjí čtyři jádra polovinu slov. Harmonii vyvrací už to, že jádro `k` bere obě řady (`qokedy`, `qokain`). **3 ne, 4 ne** (turečtina 4 z 18).

**Test.** Čistota řady: pro každé jádro s aspoň 20 výskyty podíl koncovek řady `e`. Harmonický jazyk má rozdělení se dvěma vrcholy u 0 a 1 (stáhnout *Codex Cumanicus* celý a starou anatolskou turečtinu z korpusu); čekám, že Voynich má jeden vrchol uprostřed a kandidát tím končí.

### 7. Slovo jako číslo v písmenné soustavě s pevnými místy (kódová kniha)

**Skutečný vzor.** Řecké a hebrejské písmenné číslice: jiná písmena pro jednotky, desítky, stovky, každé jen na svém místě; `͵ατμε` = 1345 je `[͵α][τ][μ][ε]`. Cisterciácké číslice (13.–15. století) skládají číslo do 9999 z jedné značky se čtyřmi místy. [Římské číslice už projekt měřil](../archiv/EXPERIMENTY_do_2026-10-29.md#text-z-cisel-psanych-rimskymi-cislicemi): trefí bity na znak, počet konců, zisk slova 0,000 a 9 bitů na slovo, tedy to, co žádný jazyk.

**Omezení.** 2 ano. 1 ano (mřížka je plná z definice). C5 ano (častá čísla nejsou kratší). 8 ano (totéž číslo u různých věcí je přirozené). 3 cestou C5. **Proti:** místa čísla jsou na sobě skoro nezávislá, ve Voynichu jádro říká o koncovce 0,85 bitu (G10). Jazyk by pod tím byl jen přes kódovou knihu a ta píše totéž vždy stejně (padá na 4), ledaže má na slovo víc čísel. Z hlavy to nejde.

**Test.** Součin četností míst: celková korelace mezi předponou, jádrem a koncovkou proti číslům. Stáhnout hvězdný katalog Almagestu v řeckých číslicích a Alfonsinské tabulky v římských.

## Odpovědi na mechanismy, na které ses ptal

- **Slabika psaná jako slovo náslovné + slovo rýmové** (čínské *fanqie*; Pahawh Hmong píše rým před náslovím): dala by střídání dvou tříd slov s periodou 2. F20 a F16 to vylučují. Náslovím a rýmem jsou spíš části jednoho slova (kandidát 3).
- **Jednotky menší než slabika:** návaznost zvyšují, viz úvod.
- **Zápis tónů nebo metra místo slov:** metrum je periodické (F20) a nedá slovník s dvěma třetinami jednorázových slov. Melodie v solmizačních slabikách má silnou návaznost, protože jde po stupních.
- **Pořadí podjednotek volné:** uvnitř řádku by vazba byla stejná na vzdálenost 1, 2 i 3 (E7, F16 to vylučují).
- **Identita přepsaná sandhi:** sandhi mění jeden znak na kraji, jádro nechá. Jádra sama návaznost nemají (F2), takže sandhi vysvětlí šev a nic víc.

## B. Jiná dělení proudu znaků

1. **Řez podle pořadí přihrádek, mezery zahodit.** Každému znaku dát číslo přihrádky; novou jednotku začít tam, kde číslo neroste. Je to mechanické a nezávisí na písaři. Čekám skoro totéž co mezery (E11), ale odstraní to rozdělené kousky (`s ain`, `otar am`), které dělají polovinu švu (D10) a polovinu směru (F14). Změřit zisk slova, šev a opakované řady znovu.
2. **Jednotka přes mezeru: koncovka + předpona dalšího slova.** Proud se čte jako `jádro, spoj, jádro, spoj`. Měřit, zda spoj závisí na dvojici jader víc než na každém zvlášť, tedy I(spoj; jádro vpravo | jádro vlevo). Jazyk se spojovacím prvkem (ezáfe, stav vázaný, spojovací samohláska složenin) dá kladnou hodnotu; pravidlo zvuku dá nulu.
3. **Předpona + jádro a koncovka jako dvě slova.** Projekt to má po kouscích (F17, G9); chybí zisk tříd nad tímto proudem s kontrolou na odloženém vzorku, stejně jako u testu kandidáta 1.
4. **Řádek jako jednotka.** Sada jader řádku proti sadě jader dalšího řádku, při kontrole na stránku. Je-li řádek věta nebo položka, sousední řádky sdílejí víc než řádky ob pět. F16 naznačuje nulu; pak řádek není jednotka smyslu vůbec.
5. **Odstavec jako jednotka (to bych dělal první).** V receptech (f103–f116, přes 300 odstavců): podobnost slovníku jader mezi první a druhou polovinou téhož odstavce proti podobnosti mezi koncem odstavce a začátkem dalšího, při stejné vzdálenosti ve slovech. Skutečné sbírky hesel mají na hranici skok; generátor s plynulým driftem po arších má jen závislost na vzdálenosti. Kalibrace: receptáře a herbáře z korpusu, které mají zachované hranice hesel. Tohle je test na jakýkoli obsah, nezávislý na typu jazyka.
6. **Vzdálenost 1 až 300 slov uvnitř stránky.** Zisk slova pro každou vzdálenost zvlášť. Rozbité pořadí (C4) by dalo hrot na jedné vzdálenosti; teď je změřeno jen do 12.
7. **Dvojice slov jako jednotka nemá smysl měřit:** 18 bitů na jednotku se na 35 tisících slovech neodhadne.

## C. Žánry bez návaznosti sousedních slov

Ve skutečném jazyce takový žánr neznám. Nejblíž jsou:

- **Veršovaný seznam synonym** (sanskrtské *nighaṇṭu*, *Amarakośa*): jména v jednom pádě, pořadí řídí metrum. Slova se ale skoro neopakují.
- **Jeden sloupec dvojjazyčného slovníku** řazeného podle druhého jazyka: pořadí je pro psaný jazyk náhodné. Slova se neopakují, shluky po arších nevzniknou.
- **Paměťové verše ze zkrácených slov** (*Cisiojanus*: slabiky jmen svatých, jedna na den): ve střední Evropě 15. století běžné, slova jsou useknuté začátky nesouvisejících jmen. Krátké texty; délku rukopisu nevysvětlí.
- **Zaříkání a jména andělů:** změřeno, nepodobá se (FAKTA L).
- **Výstup losování:** geomancie má 16 figur vzniklých náhodným tečkováním, knihy losů, lullovská kola (tři soustředné kruhy písmen dávají slovo jako tři přihrádky; [otočné kruhy v rukopise](../pozorovani/f57v_kotouc.md) nakreslené jsou). To je jediný dobový žánr, kde nezávislost sousedů plyne z postupu. Není to jazyk; je to dobová podoba generátoru bez obsahu.

Plausibilní je tedy jen poslední a ten zadání vylučuje.

## Pořadí práce

1. Hranice odstavce (B5): rozhodne, zda je v textu vůbec obsah po položkách.
2. Skrytá třída na odloženém vzorku (kandidát 1, B3): rozhodne cestu C2.
3. Kolik švu nese uzavřená sada slov (kandidát 3): rozliší částici od pravidla zvuku.
4. Vzdálenosti do 300 (B6): rozhodne cestu C4.
