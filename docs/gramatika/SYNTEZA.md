# Syntéza: dá se z toho odvodit gramatika?

Odpověď na otázku RemoteFox z 2. 10. 2026: dá se z toho, co víme, odvodit gramatika, a co může určovat podstatná jména a co slovesa. Podklady: [tři pokusy o gramatiku](../archiv/EXPERIMENTY_do_2026-10-29.md#tri-lingviste-pokus-o-gramatiku) (`docs/gramatika/herbar_ruka1.md`, `docs/gramatika/lazne_ruka2.md`, `docs/gramatika/recepty_ruka3.md`), katalog částí slova (`docs/gramatika/KATALOG.md`), paralelní místa (`docs/gramatika/PARALELY.md`), [sedm čtenářů](../archiv/EXPERIMENTY_do_2026-10-29.md#sedm-ctenaru-cteni-ocima) (`docs/pozorovani/SOUHRN.md`, `docs/pozorovani/cast_1.md` až `cast_7.md`), tabulky měření (`docs/FAKTA.md`), popisky (`docs/popisky/PREHLED.md`) a text sám (`data/cteni/`). Nic se tu nepočítalo strojem; kde uvádím počet, je to prosté dohledání slova v čtecích souborech a říkám to.

## Shrnutí

1. Gramatiku jazyka z toho odvodit nejde. Jde odvodit gramatiku zápisu: jak se staví slovo, řádek a odstavec.
2. Když se od slova odečte všechno, co se řídí místem (začátek řádku, konec řádku, první řádek odstavce, sousední znak, slovo o samotě), zbudou dvě místa: jádro a rodina koncovky. To je celé „tvarosloví“.
3. Slova se dělí do pěti tříd podle chování. Dělí je první znak jádra a místo v řádku, ne vztah k jiným slovům. Žádná třída nemá vlastní koncovky, takže sloveso od jména odlišit není čím.
4. Popisky nedávají „tvar jména“. Dávají tvar slova, za kterým nic nenásleduje; stejný tvar má poslední slovo řádku. Jediná stopa slovního druhu: slova na `ch-`/`sh-` a slovo `daiin` jsou mezi popisky vzácná, slova s vysokým znakem a slova typu `dar`, `dal` běžná.
5. Skoro všechno, co tři pokusy nazvaly skladbou (`qokain` + `chedy`, `ol` + `chedy`, slovo na `-s` + `aiin`), je šev mezi slovy nebo jinak položená mezera.
6. Jediný kandidát na skutečné pořadí slov je [v herbáři ruky 1](../../PISARI.md): `chol daiin` (dvacetkrát) proti `daiin chol` (třikrát).
7. Verdikt: tvarosloví bez skladby, a většina toho tvarosloví je pravopis polohy.

## Jak číst jistotu

U každého tvrzení stojí jedna ze čtyř značek:

- **vidím:** ověřeno na řádcích v `data/cteni/`, adresy jsou u toho;
- **pokus:** tvrdí to jeden z pokusů o gramatiku nebo čtenář, sám jsem neověřoval;
- **změřeno:** je v `docs/FAKTA.md`, řádek v závorce;
- **domněnka:** můj výklad, bez opory v měření.

Slova jsou v přepisu EVA. Slovo `qokeedy` není výslovnost, je to jméno pro tvar (`RUKOPIS.md`).

## 1. Co dělají části slova

Slovo má tři přihrádky: začátek, jádro, koncovka (změřeno: A4, G11). Tady je každá část zvlášť: co ji řídí a co z ní zbude.

### 1.1 Začátek

| část | co ji řídí | zdroj | je to gramatika? |
|---|---|---|---|
| `qo-` proti `o-` proti ničemu před `k`/`t` | poslední znak slova před ním: po `-y` nejčastěji `qok…`, po `-n` a `-r` `ok…`, po `-o` holé `k…` | změřeno: D2, D5, D6 | ne, [šev mezi slovy](../../VLASTNOSTI.md#sev-mezi-slovy) |
| `o-` u slova o samotě | výchozí tvar; popisky s jádrem na `k` mají `ok-` v 92 % | změřeno: D9 | ne, tvar bez souseda |
| `y-`, `d-`, `s-` před `ch`/`sh`, `o-` před `l` | první slovo řádku; které písmeno, to určí znak, ke kterému se lepí | změřeno: E3, E14 | ne, značka řádku |
| `p`, `f` místo `t`, `k` (před `ch`) | první řádek odstavce, v celém řádku | změřeno: E5, A12 | ne, zdobení řádku |
| `k` proti `t`, `ch` proti `sh` | nic; ruka má setrvačnost | změřeno: B1–B3 | ne, dva tvary jednoho znaku |
| `l-`, `r-` před jádrem (`lchedy`, `rshedy`) | zčásti odtržený konec `-ol` předchozího slova, zčásti nejasné; hustě jen na některých stránkách | pokus: lázně 1.7, recepty; čtenáři 6 a 7 | nerozhodnuto |

Co z toho plyne: `qokedy`, `okedy` a `kedy` je jedno slovo ve třech podobách podle souseda. Řádek f84v.8 `qokedy okedy qokeedy okeedy shedy qoky` není výčet „X, s X“, je to čtyřikrát totéž (vidím). Stejně f81v.11 `yshey qokeey okeey oky ykeey qoky oky lky olchy ky dsholyd`: jedno `k…y` s pěti začátky.

Tři pokusy četly `qo-` jako předložku, spojku nebo člen (herbář, třída B; lázně 1.1; recepty, třída Q). Proti tomu stojí měření: rozhoduje poslední znak předchozího slova, ne to, které slovo to je, a platí to i u slov, která jsou v rukopisu jednou (D5, D7). Předložku nespouští písmeno. Pravidla, která se čtenářům nerozbila („před `q` nikdy nestojí řádková značka“, „`qo` není poslední v řádku“), k tomu sedí: obě značky se perou o stejné místo na začátku slova.

### 1.2 Koncovka

| část | co ji řídí | zdroj | je to gramatika? |
|---|---|---|---|
| `-m` (`-am`, `-om`), `-g` | konec řádku; nahrazuje `-l`/`-r` nebo se k nim přidává (`otal` → `otam`, `otar` → `otaram`) | změřeno: E4, D16 | ne, tvar před pauzou |
| přidané `-y` za `-al`, `-ar`, `-ol`, `-or`, `-ain` (`okal` → `okaly`, `okaldy`) | častější tam, kde za slovem nic není | změřeno: D16; vidím níže | ne, tvar před pauzou |
| `-ey`, `-eey` | jen když něco následuje; na konci řádku a v popisku skoro nikdy | změřeno: D16, D17 | ne, tvar uprostřed |
| `-ain` proti `-aiin` | ruka a úsek stránky | změřeno: B4 | ne, zvyk |
| počet `e` (`-ey`/`-eey`, `-edy`/`-eedy`) | zčásti jádro, zčásti stránka | změřeno: B5, H9 | viz 1.3 |
| `-al` / `-ar` / `-ol` / `-or` | zčásti jádro, zčásti stránka; sousední slovo ne | změřeno: B5, G2 | viz 1.3 |
| `-dy`, `-dar`, `-dal`, `-dain` za `e` nebo `o` | `d` + běžná koncovka; totéž stojí i zvlášť jako `dy`, `dar`, `dal`, `daiin` | pokus: všechny tři; čtenář 4 | viz 1.3 |

Přidané `-y` jsem dohledal na stránkách lázní a receptů (f75r–f84v, f106r–f113v). Tvarů `okaly`, `otaly`, `qokaly`, `okary`, `otary`, `okaldy`, `okoldy` a podobných je tam 33 a z nich 11 stojí poslední v řádku: `qokaly` (f77r.26), `qotary` (f77r.31), `okaly` (f84v.2), `okaly` (f106r.33), `qokaldy` (f107v.6). Tvarů bez `-y` (`okal`, `otar`, `qokal`…) je 432 a posledních v řádku 35. Tvar s `-y` tedy stojí na konci zhruba čtyřikrát častěji, ale dvě třetiny jeho výskytů jsou uprostřed řádku (f80r.31 `okalol okaly qokeedy oly`). Je to sklon, ne zákon; přesná čísla pro celý text jsou v D16.

Koncovka `-m` je jediná, jejíž úlohu vidí všichni tři pokusy i všech sedm čtenářů. Hezky je to vidět na třech řádcích pod sebou, f112r.6–8: končí `oteeyoram`, `oteedyram`, `dairam` (vidím). A na f106v.4: `chdal chdam charam`, tři stupně téhož na konci řádku.

### 1.3 Co zbude

Po odečtení zbude:

```
JÁDRO  +  [e / ee / o / eo]  +  [d]  +  KONEC z {y, ain, al, ar, ol, or, nic}
```

- **Jádro** nese většinu informace slova (5,3 bitu z 8,9; změřeno: A11). Jader je ale málo: `k`, prázdné, `ch` a `kch` dělají polovinu všech slov (změřeno: G11).
- **Koncovka** nese čtvrtinu (2,2 bitu; G3). Každé časté jádro bere skoro všechny (u `k` obsazeno 74 ze 112 políček; `KATALOG.md`).
- **Co volbu koncovky řídí:** [stránka a arch](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) (změřeno: H4, H5, G12), o něco jádro (B5, G10), sousední slovo ne (G1, G2). Řádek f80r.13 `tchedy qotair cheol qokal qokal cheety qokaiin qokar qokain chedy qokam` má u jednoho jádra šest různých konců (vidím).

Vložené `d` je nejzajímavější zbytek. Tři pokusy a čtenář 4 nezávisle došli k tomu, že `chedy` je `che` + `d` + `y` a že za `d` jde dát jakýkoli konec: `chedy`, `chedar`, `chedal`, `chedain`, `chedol`, `ched` (f114v.2 `dshedal qoteody choddy otol chedal otain chedol chedain shedy`; vidím). V herbáři ruky 1 je totéž s `o`: `chody`, `chodaiin`, `chodar`, a psáno zvlášť `cho daiin`, `sho dy` (pokus: herbář 2.4). Slova `daiin`, `dar`, `dal`, `dy` jsou tedy tatáž věc s prázdným jádrem. V jazyce by se taková věc jmenovala příklonka (krátké slovo, které se lepí za předchozí). Co znamená, nevím, a okolí to neřekne: `shedal qokar shedal` (f83v.11) stojí proti `shedy qokar shedy` (f76r.29).

**Dá se některá část číst jako pád, číslo, čas, člen?** Ne. Pád a shodu by prozradilo okolí, které tvar vynucuje. Všichni tři pokusy takové okolí hledali a našli jen místo v řádku. Číslo nebo počet by prozradila řada, která roste; neroste (změřeno: F19; pokus: recepty 2.6, `qokeedy qokeedy qokeedy qotey qokeey qokeey otedy` na f108v.40). Člen nebo předložku by prozradilo pevné místo před jménem; `qo-` a `o-` se řídí znakem před sebou.

## 2. Slovní druhy

Slovní druh je skupina slov, která se chová stejně: stojí na stejných místech a bere stejné tvary. Podle chování jde text rozdělit do pěti tříd. Značky jsou moje; v závorce, jak třídu jmenují tři pokusy.

| třída | tvar | příklady | čím se liší |
|---|---|---|---|
| **K** (herbář B; lázně Q, O; recepty Q, O, K) | vysoký znak `k`/`t` + koncovka, případně `kch`/`tch` | `okain`, `qokeedy`, `otal`, `kedy`, `qotchy`, `okchdy` | bere `qo-`/`o-`; opakuje se za sebou; je nejčastějším popiskem |
| **C** (herbář A; lázně C; recepty C) | `ch`/`sh` + koncovka | `chedy`, `shey`, `chol`, `cheor`, `shedal` | nebere `qo-`/`o-`; bere značku řádku (`dshedy`, `ychol`); samo řádek skoro nezačíná; popiskem bývá zřídka |
| **X** (herbář C; lázně C-l; recepty X) | `ch`/`sh` + `ckh`/`cth`, nebo holé `cth`/`ckh` | `chckhy`, `shecthy`, `cthy`, `cthol` | skoro jen konec `-y`/`-ey`; nezačíná řádek; v herbáři často poslední v řádku |
| **D** (herbář D; lázně D; recepty D) | `d`/`s` + koncovka, bez jádra | `daiin`, `dain`, `dar`, `dal`, `dy`, `saiin`, `sar`, `sol` | okraje řádku; stejná věc stojí přilepená za jiným slovem |
| **P** (herbář K; lázně p; recepty A, M) | holá koncovka nebo jedno písmeno | `ol`, `or`, `ar`, `al`, `aiin`, `am`, `s`, `y`, `l`, `r` | kousky slov psané zvlášť |

### K: kandidát na jméno

**Jak se pozná.** Po odtržení `qo-`/`o-`/`y-` začíná `k` nebo `t`.
**Proč jméno.** [Popisky u kreseb](../popisky/PREHLED.md) jsou z velké většiny tahle třída v podobě `ok-`/`ot-`: f80r `okaly`, `okary`, `okar`, `okan`; f82v `otedy`, `okain`, `okol`, `okoldy`, `oteedy`; f84r `okedy`, `otedy`, `otoly`, `otaly` (vidím). Totéž slovo stojí v textu téže stránky: `okaly` v popisku f80r.3 a v řádku f80r.31; `okedy` v popisku f84r.4 a pětkrát v textu f84r (`docs/popisky/f84r.md`).

![popisek okaly u kresby, f80r.3](../../images/popisky/f80r_3.jpg)

![popisek okedy u kresby, f84r.4](../../images/popisky/f84r_4.jpg)
**Protipříklady.** (a) Táž slova stojí u různých věcí; v lázních u postav i u trubek (změřeno: I12). (b) Popisky se liší jedním koncem: dvanáct postav na f82r má `okor`, `okal`, `okaldy`, `darol`, `darary` (pokus: lázně 5.5). (c) Třída K se opakuje čtyřikrát až pětkrát za sebou: `qokedy qokedy qokedy qokedy` (f75r.13), pětkrát `okaiin` na f113v.22. Jméno věci se v popisu takhle neřetězí.
**Jistota.** Že K je jedna třída se čtyřmi podobami začátku: vysoká. Že je to jméno: nízká až střední, viz oddíl 3.

### C: kandidát na „to druhé“

**Jak se pozná.** Začíná `ch` nebo `sh`.
**Čím se liší od K.** Nikdy nedostane `qo-`/`o-` (99–100 % holé; změřeno: D3). Na začátku řádku dostane `y-`, `d-`, `s-`, `t-`, `p-`: `dshedy` (f75r.16), `ycheor` (f3r.2), `ycheol` (f106r.33). Holé `ch-` řádek skoro neotvírá (3–5 % začátků řádků proti 18 % uvnitř; změřeno: E13).
**Proč „sloveso nebo přívlastek“.** V lázních a receptech se C střídá s K: f111v.39 `dsheey qokal chedy chcthy qokain chedy lkeey shey qokain chedy lchdy`, třikrát `K chedy` (vidím). A C je mezi popisky řidší než v textu.
**Protipříklady.** (a) Střídání je šev: slovo na `-n` má za sebou `ch-` 1,6× častěji a slovo na `-y` má za sebou `qo-` 1,7× častěji (změřeno: D15). Řada `qokain chedy qokain chedy` se tedy drží sama, bez jakéhokoli vztahu mezi slovy. (b) Pořadí K C a C K je stejně časté: `shey qokey shey qokain` (f116r.40; pokus: recepty). (c) C bere tytéž koncovky jako K (`chedy`/`okedy`, `chedar`/`okedar`, `chol`/`okol`). (d) Rozdíl „bere `o-`, nebere `o-`“ jde za prvním znakem jádra, ne za třídou slova: `o-` berou jádra začínající `k`, `l`, `r`, `p`, `e`, neberou jádra na `ch`, `d`, `s`, `a`, `y` (změřeno: D3, `docs/pozorovani/hranice_slov.md`). (e) Ve farmacii a u ruky 4 C popiskem je: `chor` (f102v2.4), `cheor` (f102v2.11), `sheol` (f89v2.5).

![popisek chor, f102v2.4](../../images/popisky/f102v2_4.jpg)

![popisek sheol, f89v2.5](../../images/popisky/f89v2_5.jpg)
**Jistota.** Že C a K jsou dvě třídy tvarem: vysoká. Že je to jiný slovní druh než K: nízká.

### X: kandidát na neohebné slovo

**Jak se pozná.** Vysoký znak vrostlý do `ch` (`ckh`, `cth`).
**Čím se liší.** Skoro neohýbá: jádro `chckh` má 445 výskytů, z toho 311 končí `-y` a 437 je bez předpony; stejně časté jádro `pch` má obsazeno 51 políček, `chckh` 16 (`KATALOG.md`). V herbáři zavírá řádek a stojí po `daiin`: `chol daiin cthy` (f3r.3, f15v.11; vidím). V lázních stojí po slově na `-ain`: `qokain chckhy` (pokus: lázně M10), což je zase šev po `-n`.
**Čím by to bylo.** Příslovce, přívlastek za jménem nebo částice. Pokus o herbář navrhl sloveso na konci věty a sám ho odmítl, protože X má stejné konce jako C.
**Jistota.** Že je to třída s chudším tvaroslovím a vlastním místem: střední. Co je: žádná.

### D: kandidát na gramatické slovo

**Jak se pozná.** `d` nebo `s` a hned koncovka.
**Čím se liší.** Nejčastější slovo textu (`daiin`) je odtud. Stojí na okrajích řádku: v prvním dílu (f1r–f38r) je `daiin` poslední v řádku 72× a první 30× (dohledáno). V receptech otvírá řádek `daiin`/`saiin`/`sain` a za ním stojí C: `daiin sheor qoteey daiin okchedy sheos aiin` (f113r.38). Řada na `s-` je řádková značka `s` + totéž co řada na `d-` (pokus: lázně 1.5).
**Čím by to bylo.** Příklonka, ukazovací slovo, spojka „a pak“. Pro: malá uzavřená sada, volná i přilepená podoba (`sho daiin` / `shodaiin`). Proti: stojí dvakrát až třikrát za sebou (`daiin daiin` f5v.3, `dy dy dy` f14v.6), před čímkoli a po čemkoli, a její hustota skáče po stránkách (`daiin` zaplaví f81v.3–9, `dol` f84v.12–18, `dar` f84r; pokus: lázně 7). Předložka ani spojka se na jedné stránce nezdesateronásobí.
**Jistota.** Že D je uzavřená třída s chováním funkčních slov: střední. Že to funkční slova jsou: nízká.

### P: kousky

Všechny tři pokusy došly k témuž: `ar`, `al`, `or`, `aiin`, `am`, `s`, `l`, `r` jsou koncovky a začátky psané zvlášť. `otar am` (f112r.5) je `otaram` (f107r.11); `ches aiin` (f113r.6) je `chosaiin` (f106v.31); `tcheol kain` (f107r.9) je `cheo lkain` (f115v.27) je `sheo l kain` (f106r.30). Mezera jde z okolních znaků odhadnout na 94–96 % (změřeno: E11) a polovinu vazby mezi sousedy dělají právě tyhle nepovinné mezery (D10).

„Slovo na `-s` má za sebou `aiin`“ (pokus: recepty, pravidlo 10) je nejpevnější spojení v receptech. Je to šev (po `-s` přijde `a-` šestkrát častěji; D15) a zároveň rozdělené `saiin`. Skladba to není.

### Co mezi třídami chybí

- **Sloveso.** Žádná třída nemá koncovky, které jiná nemá. Žádná nestojí na pevném místě vůči K.
- **Číslovka.** Žádná malá uzavřená třída před K. Počet `e` a počet `i` nepočítají: stojí vedle sebe v libovolném pořadí (`dain daiin` i `daiin dain`; změřeno: F19).
- **Spojka.** Nejlepší kandidát byl `s` v herbáři (`chol s cheol` f3r.16). V lázních stojí samostatné `s` jen před samohláskou (`s aiin`, `s ar`), tedy je to odtržený začátek. V herbáři stojí `s` na konci řádku, kde nemá co spojovat, a další řádek začíná čímkoli: po f15v.5 `…cthy s` jde `qotchey`, po f24r.18 `…chol s` jde `yol`, po f6v.6 `…chocthhy s` jde `ychos` (vidím). Jako spojka nedrží.

## 3. Popisky jako klíč

Otázka zněla: slova u kreseb jsou skoro jistě označení věcí; jaký mají tvar a dá se ten tvar hledat v textu?

**Jaký tvar mají** (vidím; prošel jsem všechny popisky v `data/cteni/`):

- Začátek skoro vždy `o-` + vysoký znak (`ok-`, `ot-`, `op-`, `of-`), méně `y-`, `d-`, `s-`. Na `qo-` jen hrstka: `qokal` (f75v, f66r, fRos), `qotedy`, `qoted` (f75v).
- Uvnitř hodně `al`, `ar`, `ol`, `or` a jejich řetězy: `otalar`, `otaldar`, `okaram`, `otaraldy`, `darary`, `sororl`, `ololary`.
- Na konci `-y`, `-dy`, `-am` nebo nic: `okaly`, `okaldy`, `okalam`, `okal`. Skoro nikdy `-ey`/`-eey`.
- Víceslovný popisek je slovo a za ním kousek třídy P: `otar am`, `otar al` (f70v2.22–23) vedle `otalar`, `otalam` (f70v2.24–25); `okeey ary` (f72r1.16, f72r2.12). První slovo víceslovného popisku má `-eey`, tedy tvar „něco následuje“.

**Co z toho je tvar jména a co tvar slova o samotě.** Skoro všechno je to druhé:

| rys popisku | týž rys jinde | zdroj |
|---|---|---|
| `o-`, ne `qo-` | výchozí tvar jádra na `k`, když před ním nic není | změřeno: D9 |
| `-y` navíc, žádné `-ey`/`-eey`, často bez koncovky | poslední slovo řádku | změřeno: D16, D17 |
| `-am` | poslední slovo řádku | změřeno: E4 |
| `p`/`f` kdekoli | první řádek odstavce | čtenář 4 |

Popisky lázní `ydy`, `loly`, `oty`, `ory`, `olky`, `dary` jsou přímo slova, kterými končí řádky: `loly` končí f75v.5, f77r.9, f79r.2, f81r.12 (`docs/popisky/f84r.md`). Popisek `dshedy` (f84r.12) je slovo, které jinak otvírá řádky (f75r.16, .31, .42).

![popisek loly u kresby, f84r.5](../../images/popisky/f84r_5.jpg)

![popisek dshedy u kresby, f84r.12](../../images/popisky/f84r_12.jpg)

**Dá se tedy „tvar jména“ hledat v textu?** Ne v tom smyslu, jak zněla otázka. Když v textu hledám tvar popisku, najdu konce řádků, ne jména.

**Co po odečtení polohy zbude.** Jedna věc. Mezi jednoslovnými popisky jsem nenašel ani jedno holé `daiin`, `dain`, `aiin`, `ol`, `chedy`, `shedy`, `chey`, `shey`, `chol`, tedy nejčastější slova textu. Slov na `ch-`/`sh-` je mezi popisky málo a část z nich má vpředu písmeno (`dchol`, `dchdy`, `ochey`, `dshedy`). Naproti tomu slova třídy K a slova `dar`, `dal`, `dary`, `daldy`, `darol`, `sary`, `saral` jsou popisky běžně. Projekt změřil totéž z jiné strany: jen 13 % popisků je mezi stovkou nejčastějších slov (I2).

To je jediný rozdíl mezi třídami, který nevysvětlí šev ani řádek: **K a část D „umí stát u věci“, C a `daiin` skoro ne.** Je to nejlepší odpověď, jakou na „co může být jméno“ mám. Dvě výhrady: holé `ch-` se vyhýbá i začátku řádku, takže může jít zase jen o polohu („slovo na začátku úseku nezačíná na `ch`“); a v lázních je slovo z popisku na vlastní stránce jen o čtvrtinu častější než jinde na archu (změřeno: I10, I13).

**Mají popisková slova v textu stálého souseda?** Hledal jsem, protože jméno by mělo mít u sebe přívlastek nebo sloveso. Nemají. `okedy` na f84r: po `shedy` (.18), po `ol` (.25), po `ykar` (.36), po `shekedy` (.45), po `oror` (.46). `olkeedy` na f82v: po `qokal` (.18), po `otain` (.23), po `qokaiin` (.29).

## 4. Stavba řádku a odstavce

**Je tu něco jako věta?** Ne. Jednotkou je řádek písma, a ten se láme podle šířky místa vedle kresby (změřeno: E1, E2). Úseky, které se v rukopisu vracejí, přitom přes zlom řádku pokračují a slovo po zlomu dostane značku: uprostřed řádku `doiin chor chor` (f35v.21), přes zlom `doiin chor ytoy` / `dchor` (f4r.1–2) (vidím). Řádek je jednotka zápisu, ne řeči.

**Šablona, na které se tři pokusy shodnou:**

```
ODSTAVEC = první řádek (první slovo s p/t/k/f vpředu, p/f i v dalších slovech)
           + další řádky
           + poslední řádek kratší

ŘÁDEK    = [slovo se značkou y-/d-/s-  nebo  daiin/saiin/sar/sol]
           + střed: K a C bez pevného pořadí, občas X
           + [slovo na -m  nebo  krátké slovo na -y  nebo  dy/dar/dal/daiin]
```

Příklad, kde sedí celá: f80r.43 `sor sheckhy qokar checkhy okain sheckhy qokeey ly`. Příklad, kde nesedí nic: f75r.38 `qokeedy qokeedy qokedy qokedy qokeedy ldy`.

Podle pokusu o lázně splní celou šablonu asi třetina řádků, zbytek dvě části ze tří. Střed řádku nemá pořadí u žádného z pokusů. Co o místě v řádku víme změřeně: místo říká o slově málo (6–20 tisícin bitu; F15) a všechno, co o sobě sousedé vědí, vede z konce slova do začátku hned dalšího (F17).

**Formule.** Řada čtyř stejných slov se v rukopisu dvakrát nenajde (`PARALELY.md`). Nejbližší věci formuli: `qokal otal otam` na konci f106v.12 i f107r.41; `y cheeo l` + slovo na `k` jako začátek posledního řádku hesla (f106r.26 `ycheeo lkeey`; pokus: recepty 5.2); `daiin` + slovo na `sh-`/`ch-` jako začátek řádku. Všechno jsou začátky nebo konce řádků, tedy zase poloha.

**[Paralelní místa](PARALELY.md): co se mění a co drží.** Při návratu úseku drží jádra a jejich pořadí. Mění se:

| co se změnilo | příklad | co to je |
|---|---|---|
| značka řádku | `schedy qolchedy qokaiin chcthy` (f80v.3, začátek řádku) ↔ `shedy qolchedy qokain chckhy` (f81v.17, uvnitř řádku) | poloha |
| přilepení | `koldy` / `dar shedy qokain shedy` (f75r.39–40) ↔ `koldy` / `tshedy qokain shedy` (f80v.13–14) | mezera |
| `t` → `p` | `qotchody` / `otain sheody chan` (f5r.3–4) ↔ `qopcheody otaiin chan` (f21r.1, první řádek) | první řádek odstavce |
| `cth` ↔ `ckh`, `-ain` ↔ `-aiin`, `k` ↔ `t` | tytéž dvojice výše | volné tvary |
| `-eey` ↔ `-edy`, `-ol` ↔ `-or` | `qolchey qokeey qokeey chedy` (f76r.19) ↔ `qolchey qokeey qokedy chedy` (f83r.25); `chor cthy` / `ycheor` (f3r.19–20) ↔ `chol cthy` / `ycheor` (f10r.5–6) | rodina koncovky |

Gramaticky by „mění se konec, drží kmen“ znamenalo tutéž větu v jiném pádu nebo čísle. Tady se ale mění přesně ty části, které se mění i bez jakékoli fráze kolem, a první čtyři řádky tabulky jsou čistá poloha a pravopis. Zbývá poslední řádek, a ten říká jen to, co oddíl 1.3: koncovku volí místo v knize. Paralely tedy potvrzují rozklad slova na části a o skladbě neříkají nic.

## 5. Kde se pokusy shodují, kde se liší a co přežije

**Shodují se všichni tři (a sedm čtenářů k tomu):**

1. Slovo jsou přihrádky plněné nezávisle; tabulky jsou skoro plné; žádné nepravidelné slovo.
2. `qo-` je oddělitelný začátek, ne součást slova.
3. `p`/`f` patří prvnímu řádku odstavce, písmeno navíc prvnímu slovu řádku, `-m` poslednímu.
4. Částice jsou koncovky psané zvlášť; mezera je nestálá.
5. Koncovku neřídí sousední slovo, řídí ji stránka.
6. Pravidla, která se nerozbila, jsou všechna o poloze.
7. Tvarosloví ano, skladba ne.

**Liší se:**

| otázka | herbář (ruka 1) | lázně (ruka 2) | recepty (ruka 3) | co přežije |
|---|---|---|---|---|
| co je kořen | `ch`/`sh`, ostatní se odvozuje přidáním zepředu | buď `k`/`t`/`ch`/`sh`, nebo koncovka (`ar`, `ol`…) a před ní předpony | `k`/`t` a `ch`/`sh` jako dva kmeny | rozdíl jde za [jazykem A a B](../../RUKOPIS.md#dve-podoby-textu-a-a-b): v A jsou C-slova většina, v B K-slova. Není to spor o gramatiku |
| co je `qo-` | předložka nebo spojka přisátá k slovu | „textový“ tvar proti „jmenovacímu“ `o-` | spojka, sloveso, nebo míra | šev (D2). Čtení lázní je nejblíž: `o-` je tvar bez souseda |
| co je C | jméno (nese nejvíc koncovek) | přísudek, přívlastek, nebo spona | druhý kmen, jméno nebo sloveso | nic; každý to určil podle toho, co v jeho části převažuje |
| co je X | zavírač skupiny a řádku, možná sloveso na konci | druh C, stojí po `qokain` | neohebný přívlastek za jménem | třída s chudými tvary; místo za `-ain` je šev |
| `-ol` proti `-or` | rod nebo pád, shoda sousedů | bez rozdílu | bez rozdílu | barva stránky (f15v samé `-or`, f1v samé `-ol`) |
| e-tvary proti a-tvarům | — | e-tvary se řetězí, a-tvary se pojí s C | — | šev: `-y` → `qo-`, `-n` → `ch-` |
| `s` | spojka „a“ | odtržená řádková značka | řádková značka | značka; viz oddíl 2 |
| počet `e`, počet `i` | stupeň nebo počítadlo | stupeň bez významu | počet (dávky), neprokázáno | nepočítá (F19); `-ain`/`-aiin` je zvyk ruky |

Dva jevy, které pokus o lázně označil za jedinou skutečnou skladbu („C nejsou popisky“ a „a-tvary se pojí s C, e-tvary se řetězí“), dopadly různě. Druhý je šev. První přežil, ve slabší podobě z oddílu 3.

**Co jsem hledal navíc a co vyšlo.** Šel jsem po tom, co mohli přehlédnout, protože každý četl jednu část.

- *Pořadí slov, které nedělá šev.* Ruka 1 má šev skoro nulový (změřeno: H11), takže pořadí u ní šev nevysvětlí. V prvním dílu (f1r–f38r) stojí `chol daiin` dvacetkrát a `daiin chol` třikrát (f15r.3, f16v.8, f24r.18); v dílech 2 a 5 (další herbář a farmacie) dvanáctkrát proti čtyřem (dohledáno). Není to jen konec řádku: `otol chol daiin chkaiin shoiin` (f28v.5), `qotor chol daiin otaiin qotor` (f36v.2), `otchy chol daiin qotol ytol` (f19v.3). U `chor` to neplatí (`chor daiin` sedmkrát, `daiin chor` pětkrát) a u ostatních slov na `-ol` je sklon slabší, asi tři ku dvěma. Projekt má totéž číslem: `chol dain` 49/13 (F14). Je to jediné místo, kde vidím dvě slova, která chtějí stát v daném pořadí a šev to nevysvětlí. Výhrada: `chol` skoro nikdy nekončí řádek (jednou ze 126 řádků, kde stojí) a `daiin` ho končí často, takže část sklonu dělá poloha.
- *Tvar popisku je tvar konce řádku.* Viz oddíl 3. Tohle v žádném z pokusů není, i když změřeno to je (D16).
- *`d` jako společná vrstva A i B.* V A volné `daiin` a `-odaiin`, `-ody`; v B skoro povinné `-edy`. Sedí s tím, že `chol` v A odpovídá `chedy` v B (změřeno: H1). Domněnka: přechod A→B je z velké části to, že se `d` přestěhovalo ze samostatného slova do koncovky.

## 6. Verdikt

**(b) s velkým kusem (c): je tu tvarosloví bez skladby, a většina toho tvarosloví je pravopis polohy.**

Důvody:

1. **Skladba chybí.** Tři pokusy nezávisle, sedm čtenářů a měření (F1, F16, G1, G2) říkají totéž: žádné pravidlo typu „po slově X má slovo Y tvar Z“. Hledal jsem, co přehlédli; našel jsem jedno pořadí dvou slov u jedné ruky (`chol daiin`) a jeden rozdíl mezi třídami v popiscích. Na gramatiku to nestačí.
2. **Z tvarosloví zbudou dvě místa.** Začátek slova je celý šev a značka řádku. Z koncovky je `-m`, přidané `-y`, `-ey`/`-eey` a `-ain`/`-aiin` věc místa a ruky. Zbývá jádro a rodina koncovky s volitelným `d`.
3. **To, co zbude, se nechová jako ohýbání.** Koncovku volí stránka a arch, ne věta. Tabulky jsou plné, bez děr a bez nepravidelných tvarů u nejčastějších slov, což skutečné tvarosloví nemá. Slovo si svou koncovku nenese na jiný arch (G12).
4. **Slovní druhy jsou třídy tvaru.** Dělí je první znak jádra. Jméno od slovesa nejde odlišit, protože všechny třídy berou stejné konce a stojí v libovolném pořadí.

**Nejlepší popis, co jde dát** (gramatika zápisu):

- slovo = `[značka místa]` + `[qo/o podle souseda]` + jádro + `[e/o]` + `[d]` + konec + `[tvar před pauzou]`;
- pět tříd K, C, X, D, P; K a D umí stát u kresby, C a `daiin` skoro ne;
- řádek = značený začátek + střed bez pořadí + značený konec; odstavec = zdobený první řádek + řádky + krátký dojezd;
- oblibu koncovek a jader určuje arch.

**Co to říká o tom, čím text je.** Tenhle popis sedí na obě možnosti, které projekt nechal ve hře (`HYPOTEZY.md`): [postup bez čitelného obsahu](../../HYPOTEZY.md#postup-bez-citelneho-obsahu) i [hesla bez pořadí řeči](docs/archiv/HYPOTEZY_2026-10-13.md#hesla-ve-zkratce). Hesla by vysvětlila, proč K a D stojí u kreseb a proč skladba chybí. Proti nim mluví, že na skutečná jména je jader málo a liší se jedním koncem. Z gramatiky samotné mezi nimi rozhodnout nejde.

**Co jsem hledal a nenašel:**

1. Okolí, které vynucuje koncovku (pád, shodu). Shoda `otchol chol` / `otchor chor` z herbáře se šíří na celý řádek a stránku.
2. Sloveso: třídu s vlastními konci nebo s pevným místem vůči slovům z popisků, a stálého souseda popiskového slova v textu.
3. Spojku a číslovku: `s` jako „a“ nedrží, počet `e`/`i` nepočítá.

## 7. Co zkusit dál

Šest testů, každý jde spočítat. Podle pravidel projektu každý nejdřív na textu, kde odpověď známe, a na zamíchaném.

**T1. Je tvar popisku jen tvar konce řádku?**
Co: popsat každé slovo rysy tvaru (začátek, první znak jádra, rodina koncovky, přidané `-y`, `-m`). Naučit rozlišovat „poslední slovo řádku“ od „slovo uprostřed“ a pustit to na jednoslovné popisky, po oddílech a rukách. Pak srovnat složení jader u popisků a u posledních slov řádků téhož archu.
Výsledek: když popisky vyjdou jako konce řádků a složení jader se neliší, popisky nejsou zvláštní druh slova a „jméno“ padá úplně. Když mají popisky víc jader na vysoký znak a míň na `ch` než konce řádků, existuje třída „umí stát u věci“ nezávislá na poloze.
Kontrola: dobový herbář nebo seznam s nadpisy položek; tam musí nadpisy vyjít jako jiná třída než konce řádků.

**T2. `chol daiin` u ruky 1: slovo, znak, nebo poloha?**
Co: u ruky 1 spočítat dvojice `X daiin` a `daiin X` zvlášť podle posledního znaku X (`-l`, `-r`, `-y`, `-n`) a zvlášť pro jednotlivá častá X (`chol`, `shol`, `cthol`, `chor`). Jen vnitřní pozice řádku (ne první dvě a poslední dvě slova). Srovnat se zamícháním slov uvnitř řádku.
Výsledek: nesouměrnost jen u `chol` znamená vazbu dvou konkrétních slov, první svého druhu. Nesouměrnost u všech slov na `-l` znamená šev i u ruky 1. Když ve vnitřních pozicích zmizí, byla to poloha v řádku.

**T3. Zbude po odečtení pravopisu nějaká návaznost?**
Co: každé slovo převést na základní tvar: odříznout `qo-`/`o-` u jader na vysoký znak, odříznout písmeno navíc u prvního slova řádku, sloučit `k`/`t`, `ch`/`sh`, `p`/`f` s `k`, `-ain`/`-aiin`, vrátit `-m` na `-l`/`-r`, sloučit `-y`/`-ey`/`-eey`, srovnat mezery u kousků třídy P. Na tom proudu znovu změřit [zisk slova](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) (F1), shodu koncovek (G1) a opakované řady (F18), po rukách.
Výsledek: když zisk slova zůstane u nuly, pravopis žádnou skladbu nezakrýval a verdikt platí. Když vyskočí nad 0,02 (nejnižší skutečný text), zakrýval. Čekám první výsledek: na jádrech samotných je zisk 0,001 (F2) a ruka 2 po sloučení má opakované řady jen z šesti nejčastějších slov.
Kontrola: skutečný text, na který se uměle nasadí šev, značky řádku a volné tvary; převod musí vrátit původní zisk.

**T4. Říká koncovka něco o slovním druhu, nebo je to šev?**
Co: fakt G3 („slova se stejnou koncovkou mají podobné okolí, 1,29×“) rozdělit na okolí vlevo a okolí vpravo, uvnitř stránky.
Výsledek: když je podobnost jen vpravo, je to šev (koncovka určuje začátek dalšího slova) a koncovka o druhu slova neříká nic. Když je i vlevo, nese koncovka něco o tom, kam slovo patří, a stojí za to hledat dál.
Kontrola: italština, kde koncovka předpovídá okolí z obou stran.

**T5. Je `d` jedna vrstva v A i v B?**
Co: po stránkách spočítat podíl volného `d`-slova za slovem (`X daiin`, `X dy`, `X dar`) a podíl přilepeného (`X-odaiin`, `X-ody`, `X-edy`, `X-edar`). Seřadit stránky podle přepínače `cho`/`che` (FAKTA, oddíl O).
Výsledek: když součet obou drží a jen se přelévá z volného do přilepeného, je `d` jedna věc a přechod A→B je změna pravopisu mezery. Když součet v B výrazně roste, je `-edy` nová koncovka a s `daiin` nesouvisí.

**T6. Drží se některé základní slovo jednoho hesla?** (malá naděje)
Co: v receptech u každého odstavce najít základní tvar (z T3), který se v něm vrací a v sousedních dvou odstavcích chybí, jako `chedar` na f115r.4–7 (pokus: recepty). Srovnat se zamícháním odstavců uvnitř stránky.
Výsledek: víc takových slov než v zamíchaném textu by byla první stopa obsahu vázaného na heslo. Projekt už měřil [skok slovníku na hranici odstavce](../archiv/EXPERIMENTY_do_2026-10-29.md#skace-slovnik-na-hranici-odstavce) a metoda nerozlišovala (`EXPERIMENTY.md`); se základními tvary místo syrových slov může mít větší sílu, ale nečekám to.

## Dodatek: co vyšlo, když se testy spočítaly

Tři z navržených testů jsou spočítané (`scripts/archive/analysis/grammar_tests.py`; čísla ve `docs/FAKTA.md`, řádky P9–P11).

- **T2, `chol daiin`.** Není to pořadí slov. Slovo na `-l` stojí před slovem na `d-` častěji než za ním (165 proti 91) a poloha v řádku to vysvětlí jen zčásti. Je to šev znaků `-l` → `d-`, který má i ruka 1; `chol` se od ostatních slov na `-l` průkazně neliší.
- **T1, popisek a konec řádku.** Koncovka popisku je koncovka slova, za kterým nic není; začátek je začátek slova, před kterým nic není (jako první slovo řádku). Rozdíl v jádrech, který vyšel napoprvé, zmizí, když se srovnají slova stejné délky: popisky jsou prostě delší. Věta „popisky nedávají tvar jména“ ze shrnutí tedy platí celá.
- **T3** už v projektu byl: návaznost slov na jádrech bez začátků a koncovek je 0,001 (řádek F2).
- **Nový test:** kdyby slova s vysokým znakem byla jména, měla by se držet stránek jako obsahová slova. V mediánu se všechny třídy rozkládají stejně (0,93, 0,90, 0,93). Test by ale poznal jen to, kdyby se stránek držela aspoň třetina slov třídy.

- **T4, koncovka a druh slova** (`scripts/archive/analysis/grammar_tests2.py`, řádek P12). Slova se stejnou koncovkou mají podobné okolí hlavně vpravo, což je šev; skutečné jazyky to mají obráceně. V podobě B zbývá vlevo malý signál a je to ozvěna téže koncovky u sousedů (`-edy` po `-edy`). Koncovka slovo do třídy neřadí.
- **T5, `d` jako jedna vrstva** (řádek P13). V silné podobě padla. Součet volného `d` a přilepeného `-od…`/`-ed…` na stránce roste od čisté A po čistou B skoro dvakrát, takže `-edy` v B není přilepené `daiin` z A, ale z větší části nová koncovka. Uvnitř A se volné `d` za `-od…` mění při stejném součtu; tam domněnka drží.
- **T6, slovo jednoho hesla v receptech** (řádek P14). Nepotvrdilo se: slov vázaných na odstavec je stejně jako v zamíchaném textu. Latinský herbář a lékařský spis je mají výrazně. Test by viděl, kdyby vlastní slovo měla čtvrtina odstavců a víc.

Verdikt se nemění. Stopa slovního druhu v jádrech popisků se po kontrole délky slova rozplynula; koncovka slovo do třídy neřadí; odstavec receptů se nechová jako heslo o jedné věci.

### Po rozdělení slitých slov (5. 10. 2026)

Všechno výš počítá se slovy, jak jsou psaná. Na opatrně a volně rozděleném textu ([po řezu](po_rezu.md); FAKTA P44 až P49) se verdikt nemění: tvarosloví ano, skladba ne.

- Testy P9 až P14 platí i po řezu, některé o něco slaběji.
- Řádek z oddílu 1.1 „`l-`, `r-` … nerozhodnuto“ je rozhodnut: je to odříznutý kus. Slov mimo pět tříd je po řezu 5 % místo 18 %.
- Třída P (kousky) je po řezu čtvrtina slov (26,5 % místo 11,4 %) a tvoří vlastní třídy podle okolí. Pomocná slova jazyka to nejsou: o dalším slově říkají polovinu toho co krátká slova nejslabšího jazyka a řetězí se.
- Začátek slova slovo do třídy neřadí, stejně jako koncovka.
- Pořadí tříd stoupne jen uvnitř psaných slov (kus → zbytek); mezi psanými slovy zůstává, co bylo.
- [Pátá recenze](../pozorovani/recenze_2026-10-05_e.md) dvě věci z toho dokumentu oslabila. Pořadí tříd nad šev je po řezu slabší než u šesti jazyků z osmi, ne „čtvrtina nejslabšího“: přes všechna slova má rukopis 75 tisícin bitu a jazyky po stejném poškození 93 až 333 (P46). A test mince nedokládá, že slitá slova jsou dvě slova bez mezery: rukopis se zamíchanými slovy a zachovaným švem vyjde skoro stejně (P48). Verdikt se tím nemění.
