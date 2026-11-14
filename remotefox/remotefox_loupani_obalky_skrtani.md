# Loupání obálky: způsoby a škrtání

Stav k 10. 11. 2026 večer. Navazuje na [Loupání obálky](loupani_obalky.md). Slova a položky v abecedě kola, f66r v jeho čtení z papíru. Jeho slova jsou v rámečcích doslova s časem (chat agentky kola, 10. 11. 2026); všechno ostatní je shrnutí a čtení agentky kola (Fable 5.2), které on nepotvrdil. Nic z toho není verdikt proti nule: je to čtení toho, co kolo dovolí.

![Kolo na f57v, sken s latinkou nad každým slovem](../images/teorie/f57v_kolo_sken_s_prepisem.jpg)

## O co jde

> !! (RemoteFox, ~18:40) „samozřejmě že pokud si u každého slova otočíš všechny disky jak chceš, tak ti vždycky vyjde něco že. moje představa je něco ve stylu po každém slově otočím tenhle disk o písmeno a tenhle o dva, nebo tak něco (jasný pattern, co se bude opakovat na celou řádku), ne po každém slově otočím všechny disky náhodně.“

> !! (RemoteFox, ~18:50) „ty patterny můžou být asi složitější, speciálně pokud se tam používá nějaký autokey ala nastavím disk na poslední písmeno předchozího slova, nebo tak něco. ale nemá smysl testovat úplně volné; nejde mi ani tak o to otestovat všechny možné patterny, ideálně bych chtěl nějaký constrain solver nebo nápady jak eliminovat možnosti až ti zbydou jen ty co je vidět že se v textu používají.“

Z toho postup, který nepotřebuje předem vědět, jak se kolo mezi slovy točí:

1. **Každé slovo dostane všechny způsoby**, jak ho kolo napíše: z jednoho až tří kusů prstenců, všechny uříznuté při jedné poloze kola.
2. **Slovo s jediným způsobem je kotva**: říká, kde kolo v tu chvíli stálo.
3. **Mezi sousedy se škrtá.** Mezi dvěma slovy se smí otočit nejvýš jeden disk, ostatní stojí. Způsob, ke kterému se od sousedů takhle nedá dojít, vypadává.
4. **Co zbyde, je stopa nastavení**, slovo za slovem. Teprve na té má smysl hledat pevný krok, autoklíč nebo otevřený text.

## Jaké kolo

- **Tři díly:** prstence 1 a 2 jsou základ a stojí, prstenec 3 je jeden disk, prstenec 4 druhý (`12|3|4`).

> !! (RemoteFox, ~16:41) „s dvema diskama to das asi jen tezko, ta ilustrace dole na 66 naznacuje ze disky jsou 3; jeden staticky, a dva na tom. je to jen teorie, takze je ok pocitat s dvouma, ale teoreticky taky muzou byt 4 ze“

> !! (RemoteFox, ~18:30) „jo, určitě se nenastavují na uhel, ale na znak.“

- **Řez:** značka jednoho disku leží na znaku položky jiného disku a dělí ji na kus před značkou a kus za ní; znak pod značkou se vynechá. Bere se kus před, kus za, nebo celá položka.
- **Nit není potřeba.**

> !! (RemoteFox, ~16:27) „no, tohle je teorie. mozna zadna nit neni. ja nevim; jen pro poradek, neznam reseni. … mozna jak rotujes tak mas na necem zobacek a uriznes nejakou cast podle toho kde je zobacek? idk“

> !! (RemoteFox, ~16:30) „hele a znova rikam ze to nemusi byt zobacek. treba je to pismeno co oznacujeme jako "x", nebo 169v; zadani neni jestli tam sedi zobacek, ale jestli tam sedi neco.“

- **Která značka řeže, na třech discích nerozhoduje.** Když dvě části slova řežou značky mezi různými dvojicemi disků, posun značky po jejím disku jen otočí celý obraz: napíše se totéž, jen se nastavení jinak jmenuje. Proto se „sedí tam něco“ takhle testovat nedá a proto se tu neříká, která značka to je. Volí se jen **zapojení**: který disk nese značku řezající který prstenec (šestnáct možností; čísla níž jsou pro zapojení 1,2,2,0, tedy prstenec 1 řeže značka prstence 3, prstence 2 a 3 značka prstence 4, prstenec 4 značka základu).

## Ř. 5 na f66r je pevný bod

`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`

| slovo | způsobů | po škrtání | co zbylo |
|---|---|---|---|
| `qokeeody` | 1 | 1 | `qok` z `qokar` (prstenec 1, značka na `a`) + `eeody` z `oteeody` (prstenec 4, značka na `t`) |
| `qokeody` | 1 | 1 | `qok` z `qokar` (značka na `a`) + `eody` z `oteeody` (značka na první `e`) |
| `qokeody` | 1 | 1 | totéž |
| `qokar` | 22 | 7 | mezi nimi `qok` z `qokar` + `ar` z `teodar` (prstenec 4, značka na `d`) |
| `sheky` | 23 | 1 | celá položka `sheky` prstence 4 |
| `qokeeody` | 1 | 1 | jako první slovo |
| `okedy` | 23 | 16 | řada se před ním trhá |
| `kodary` | 7 | 7 | |

- `qokeeody` a `qokeody` mají na celém kole jediný způsob. Nikdo ho nevybral, jiný není.
- Z nich škrtání určí `sheky`: z 23 způsobů zbyde ten, kde se bere celá položka `sheky`. Ta stojí na prstenci 4 mezi `teodar` a `oteeody`.
- Značka na prstenci 1 se u pěti určených slov nehne (`qokar` uprostřed má sedm způsobů, jeden z nich ji nechá stát; stojí na `a` v `qokar`; na témž paprsku je `d` čtvrté čtvrtiny řady). Pod druhou značkou chodí prstenec 4 po sousedních položkách `oteeody`, `teodar`, `sheky`.
- Znaky pod druhou značkou jdou po slovech `t`, `e`, `e`, `d`, (`sheky` celé), `t`. Pevný krok to není.

> !! (RemoteFox, ~18:50) „ř 5 nebude náhoda, je to specifické chování … naopak to chce najít nastavení rotací takové, kdy ti to bude vycházet i u dalších řádků.“

> !! (RemoteFox, ~18:50) „bacha na to že je rozdíl mezi loupáním poslední vrstvy slupky (kde se to píše na kole a jak) a celým během. to kolo se musí nějak používat pro šifrování; to co popisuješ mi trochu odpovídá na to že nastavuješ zobáček třeba na kole 3 na znak kola 2 co chceš zašifrovat, nebo tak něco. tzn možná detekuješ že do toho leze ten cleartext, což způsobuje rotace kola a pak z něj leze ciphertext s těmahle skokama? jen teorie.“

## Celé stránky

Zapojení 1,2,2,0, slovo nejvýš ze tří kusů, lavice jako pokyn (níž).

| stránka | slov a úseků | bez způsobu | řada se uvnitř řádků trhá | s jediným způsobem, před → po škrtání | nejdelší řada bez přetržení |
|---|---|---|---|---|---|
| f66r | 287 | 65 | na 128 z 255 míst | 26 → 58 | 7 |
| f80r | 473 | 63 | na 173 z 430 míst | 32 → 80 | 11 |
| f85r1 | 355 | 70 | na 146 z 320 míst | 36 → 64 | 11 |
| f85r2 | 112 | 23 | na 39 z 90 míst | 8 → 13 | 6 |

(f66r v tabulce běžela ještě se slovy s lavicí jako nenapsatelnými.)

- Škrtání ubere zhruba polovinu způsobů (f66r: 4 324 na 1 991).
- Ř. 5 f66r je zvláštní tím, že tři slova tam mají jediný způsob sama od sebe. Nejdelší určený úsek to není: tři slova za sebou, pak `qokar` se sedmi způsoby, pak další dvě. Pět určených slov za sebou má f66r ř. 11 (`qopchy qoty chedaiir chees kardy`) a f85r1 ř. 23 (`yteody ypar ches aiin chol`), čtyři f80r ř. 35 (`shedy qol shedy qokain`); tam je ale určí až sousedé.
- Čtvrtinu až pětinu slov nenapíše žádný způsob a řada se trhá na 40 až 50 % míst. Tvar „až tři kusy při jedné poloze, mezi slovy jeden disk“ tedy stránku nepíše.
- Stejná místa kola se vracejí na všech stránkách: `qokar` prstence 1 dává `q`, `qo`, `qok`, `qoka` podle toho, jestli značka stojí na `o`, `k`, `a` nebo `r`; `she` jde ze `shes` prstence 3, `dy` z `dshdy` prstence 1, `ch` a `che` z `chety` a `chedaiin` prstence 3.

## Lavice jako pokyn

> !! (RemoteFox, ~20:40) „o lavici mame nekolik teorii; mozna je to oznaceni skoku na jiny kvadrant v prstenci 2, mozna je to skok na jiny prstence, mozna je to nastaveni prstencu nekam jinam, idk“

Lavice s vysokým znakem (`ckh`, `cth`, `cph`, `cfh`) na kole není. Čtení ji proto nebere jako kus, ale jako pokyn: slovo se píše z úseku před lavicí a z úseku za ní (`chckhy` = `ch` · lavice · `y`) a kolo se u lavice nastavuje znovu.

Na čtyřech stránkách (f66r, f58r, f49v, f85r1) je 53 lavic: `cth` 18, `ckh` 13, `cph` 10, `cfh` 3.

| před lavicí | kolikrát | odkud to kolo má |
|---|---|---|
| `ch` | 16 | jediný způsob: prstenec 3, značka na `e` hned za `ch` (`chety`, kde za tím `e` následuje `t`; stejná písmena dává i `chedaiin`) |
| `sh` | 7 | víc způsobů |
| `qo` | 6 | jediný způsob: `qokar` prstence 1, značka na `k` |
| konec předchozího slova nebo začátek řádku | 11 | |

- Za lavicí stojí `y` (18×), pak `dy`, `ey`, `edy`. To jsou konce se spoustou způsobů, takže poloha kola za lavicí určená není a jeho tři teorie se z těchhle stránek rozlišit nedají.
- Lavice přichází po kmeni, který jde na kole jen z jednoho místa, a u značky tam stojí vysoký znak (u `qokar` pod ní, u `chety` hned za ní).
- Dvě slova s lavicí jsou přesně položky kola, když se lavice přečte jako `e` + vysoký znak: `ch cth y` = `chety` (třikrát) a `sh ckh y` = `sheky` (jednou). `sh cth y` (třikrát) tak nevyjde.

## Okraj f66r popisuje místo na kole

Změřeno v nakreslené poloze kola:

| slovo z okraje | kde je na prstenci 1 | znak řady pod ním | znaky jeho bloku |
|---|---|---|---|
| `saiin` | poslední položka před nulovým zobáčkem | 172 čtvrté čtvrtiny (2,4 z 2,7°) | 195 (= 172), `l` |
| `saly` | první položka za nulovým zobáčkem | `l` a `d` první čtvrtiny | `d`, `sh` |

- U obou slov, která jsou na kole celá, má blok znak řady, který leží pod slovem. `l` z bloku `saiin` je znak pod sousedním `saly`.
- `qokal` takhle nevyjde: `okal` leží nad `v x k`, blok má `r t`.
- `rary`, `dary`, `fary` jdou číst z jednoho výseku prstenců 3 a 4 (zhruba 50 až 100°): na trojce `dkedar yf aros s y`, pod tím na čtyřce `l r 171' ar o s y`. Mezi `ar` a `y` ale stojí `o s`. Vybráno po prohlédnutí.

> !! (RemoteFox, ~20:00) „ten druhej text ma mozna pointu ze to slovo tam muze byt slozeny z dvou veci, jako fary f+ary“

> !! (RemoteFox, ~20:05) „ja nevim jak bys nastavovala ten disk podle slov, ale chtelo by to zkusit“

Zkouška (slovo říká, co na disku; znak říká, kam na řadě; nastavit znamená dát je nad sebe) na `dary`, `fary`, `rary` nic neukázala. Měřila ale dvoukusovými programy, které z řádku napíšou nejvýš dvě až tři slova, takže z ní „ne“ neplyne.

Test sloupce z 9. 11. (L28) přiřadil znaky sloupce řádkům podle výšky na skenu, ne podle jeho papírového přepisu: pět řádků (f66r.75 až 79) má jiný znak a dvě `o` od prázdných řádků jsou přilepená k sousedům.

## Co předtím padlo (tentýž den)

Dva tuhé tvary, oba proti kolu s přeházenými značkami nebo položkami, oba „ne“:

- **Dvě pevné značky, jeden otočný disk** ([výsledek](../data/results/2026-11-10_knife_sieve/README.md)): nejlepší dvojice zvláštních znaků napíše 90 až 114 slov z 1 135, nejlepší dvojice značek na náhodných úhlech 77 až 116.
- **Tři disky, dva nastavené jednou na řádek, třetí nese slova** ([výsledek](../data/results/2026-11-10_knife_hold/README.md)): nejlepší program drží na jednom nastavení řádku 236 až 241 slov z 1 135, kolo s přeházenými položkami 231 až 260.

## Co to neříká

- Není tu žádná nula. Že se vracejí `qokar` a `shes`, může být jen tím, že `qok-` a `she-` jsou nejčastější začátky slov a kolo je má každý na jednom místě.
- Počty závisí na pravidle pro znak pod značkou (vynechat), na nejvyšším počtu kusů (tři) a na tom, že kratší složení nemá přednost.
- „Mezi slovy jeden disk“ je volba. Přísnější (disk se nehne celý řádek) i volnější podoba jdou pustit stejným nástrojem.
- Kolik nastavení nese slovo, se neví.

> !! (RemoteFox, ~19:45) „me se zda jeden znak hrozne malo, to by byl cely voynich realne par stranek textu. cekal bych spis 2-4“

## Co dál

- Slova bez způsobu jedno po druhém: co jim chybí k nejbližšímu způsobu (přilepený znak jako `y` v `ykeeody`, vložený kus jako v `qotedy`, přehozený jako v `kodary`) a jestli se to chybějící opakuje.
- Poloha kola za lavicí: bez ní se jeho tři teorie rozlišit nedají.
- Jeho představa k vyzkoušení na určené stopě:

> !! (RemoteFox, ~19:00) „co když prostě nastavíš něco (budu říkat zobáček, ale třeba to není zobáček, já si myslím že je, protože se nevyskytuje v textu, jen na kole, myslím písmeno "v") na písmeno co chceš zašifrovat. ala zobáček na 3 nastavíš na "o" ve 2. pak nějaké další zobáčky a rotace dalších disků říkají co máš uříznout z kterého slova, prostě to jen opíšeš z těch prstenců a tak.“

## Dopsáno 11. 11.: slova bez způsobu a `q`

- Na šesti stránkách (f66r, f80r, f85r1, f85r2, f58r, f49v) nemá způsob 338 slov a úseků. Právě jedna úprava pomůže 57 z nich: vypustit `ch` uvnitř slova 17×, první `q` 9× (`qotchdy` třikrát na třech stránkách), první `ch` 5×.
- Zkusila jsem jedno uvolnění: `q` nebo `ch` na začátku slova smí mít vlastní polohu kola a ke zbytku slova se smí otočit jeden disk. Napíše to 86 ze 143 takových slov, ale nic to neurčí: po `q` se vždy musí pohnout disk 1 a skáče pokaždé jinam (`okal`, `oty`, `otey`, `opaiin`, `dydas`, `dal`, `saiin`).
- Zbytek za `q` je skoro vždy obyčejné slovo prstence 1 začínající `o`. Hypotéza k vyzkoušení (agentka kola): `q` není kus opsaný z `qokar`, ale pokyn jako lavice.

- **Nula (na podnět druhého vlákna):** když se slova každé stránky rozdají znovu po jejích místech, určených slov je stejně (text 280, rozdané stránky 253 až 301). Určené úseky tedy pořadí slov nenese. Přetržení má text o něco míň (624 proti 653 až 700), což odpovídá tomu, že sousední slova si jsou podobná častěji než náhodná.

> !! (RemoteFox, 11. 11. ~06:20) „hele bacha taky na to ze q66 je hodne specialni stranka co asi meni nastaveni po kazdym radku - je dobra na rychly detekce, ale muze byt blba naopak ptze mozna mixuje nastaveni ani moc“

- **Blízcí sousedé:** 73 sousedních dvojic slov, která se liší málo (`qokeeody`→`qokeody`), proti 20 rozdáním. Jedním kusem kola se liší 32 dvojic textu, v rozdáních 28,2 (18 až 38). Záměna `k`↔`t` nepadá na jeden prstenec. Nic nad nulou; dvojic je málo.

## Dopsáno 11. 11.: `q` jako pokyn na pevné místo

- Zkoušený tvar: `q` není kus slova, ale pokyn. Postaví značku jednoho prstence na jeden znak kola a zbytek slova se napíše při tom nastavení. Jako cíl jsem zkusila každý znak kola (386).
- **Ne pro tenhle tvar.** Na f66r, f58r, f49v a f85r1 začíná `q` 127 slov. Nejlepší cíl napíše 78 zbytků; nejlepší cíl stejně dlouhých obyčejných slov se stejným prvním znakem 78,7 (68 až 86). Bez f66r 47 proti 50,4. Pro `ch` totéž (143 proti 144,3).
- **Cíl na `qokar`** napíše nejvýš 51 zbytků ze 127, podle znaku a zapojení 18 až 51. Skok na `qokar`, po kterém se zbytek napíše z téhož nastavení, text nepíše.
- Neříká to nic o cíli, který se mění slovo od slova (poslední znak předchozího slova, znak otevřeného textu). To je další věc k vyzkoušení.
- Podrobně: [`q` jako pokyn](../data/results/2026-11-11_orders/README.md).

## Dopsáno 11. 11.: autoklíč

> ?? (RemoteFox, 10. 11. ~18:50) „ty patterny můžou být asi složitější, speciálně pokud se tam používá nějaký autokey ala nastavím disk na poslední písmeno předchozího slova, nebo tak něco.“

- Zkoušený tvar: značka jednoho prstence leží na znaku, kterým končí slovo před (na kterémkoli jeho výskytu na prstenci), a slovo se napíše při tom nastavení. Pro zbytek za `q`, za `ch` i pro celá slova, každý prstenec zvlášť.
- Nula: tytéž klíče přeházené mezi tatáž slova.
- **Ne pro tenhle tvar.** `q` na čtyřech stránkách: 67 / 71 / 61 / 81 slov ze 112 podle prstence, přeházené klíče 64,0 / 71,5 / 63,4 / 79,4. Celá slova: 489 / 473 / 437 / 565 z 988 proti 488,9 / 457,4 / 424,4 / 550,6 (200 losů, vše uvnitř rozsahu). Bez f66r stejně, s klíčem „první znak“ taky.
- Jeden znak držený pro všechna slova napíše vždy víc než klíč.
- Slabina: před `q` končí slovo v 80 případech ze 112 na `y`, takže přeházené klíče jsou skoro tytéž jako pravé. Test by viděl jen silnou vazbu.
- Podrobně: [autoklíč](../data/results/2026-11-11_autokey/README.md).

## Dopsáno 11. 11.: stojí to na rozvržení kola?

- Všechna záporná měření počítala s kolem `12|3|4` (prstence 1 a 2 spolu) a jedním zapojením značek. To je předpoklad solveru. Pustila jsem proto tentýž solver pod všemi třemi rozvrženími o třech discích, pěti pravidly pro znak pod značkou a 16 zapojeními: 240 kombinací.
- **Na rozvržení to nestojí.** Nejlepší kombinace každého rozvržení nechá na čtyřech stránkách bez způsobu 223 (`1|2|34`), 230 (`1|23|4`) a 233 (`12|3|4`) slov z 1 175 a řada se trhá na 393 až 414 místech.
- **Ř. 5 f66r rozvržení nevybírá.** Celý řádek bez přetržení napíše 6 kombinací z 240, pět z nich `1|23|4`. Čtyři z těch šesti jsou ale na stránkách mezi nejhoršími; dvě nejlepší jsou z různých rozvržení a obě s nejvolnějším pravidlem.
- Rozdíly dělá volnost pravidla, ne to, které prstence drží spolu. Mez je v tvaru „všechny kusy slova při jedné poloze“.
- Hypotéza dál (agentka kola): pětina slov bez způsobu je pod každým rozvržením skoro stejně velká. Jestli jsou to tatáž slova, je to seznam míst, kde písař dělá něco jiného.
- Podrobně: [rozvržení](../data/results/2026-11-11_layouts/README.md).

## Dopsáno 11. 11.: slova, která nejdou napsat nikdy, a `ch` uvnitř slova

> !! (RemoteFox, 11. 11. ~15:20) „cilem je nejak rozbalit tu obalku, pripominam. pokud slova nejdou napsat nikdy, neco nechapeme na zpusobu jak se to kolo pouziva a musime se nejak dostat k tomu jak to ma fungovat“

- **Seznam:** 161 slov z 1 175 nenapíše žádná z 240 kombinací rozvržení, pravidla a zapojení. Skoro všechna jsou v textu jen jednou.
- **Co mají společného:** `ch` nebo `sh` uvnitř slova má 58 % z nich, z ostatních slov 14 %. Nejčastější jediná úprava, která slovo napíše, je vypustit vnitřní `ch`.
- **Kolo `ch` skoro nenabízí.** V textu čtyř stránek je to sedmý nejčastější znak (382 z 5 348), na kole stojí na 7 místech z 386 (`soefchees`, `pchchy`, `ofchey`, `chedaiin`, `chety`, `tchor`). Řada sedmnácti nemá `ch`, `sh` ani `q` vůbec.
- **Bez `ch` je zbytek obyčejné slovo kola.** Ze 164 slov s `ch` uvnitř se celých napíše 40 %, bez `ch` 75 %. U ostatních znaků vynechání skoro nepomůže: `k` 66 → 70 %, `t` 67 → 69 %, `e` 66 → 72 %, `o` 62 → 60 %, `d` 64 → 72 %. Drží to bez f66r, s jiným zapojením i pod jiným rozvržením.
- **Staré čtení `ch` = `ee` to nevysvětlí:** s ním se napíše nejmíň slov (29 %).
- Na slovech: `qok[ch]dy` 4×, `chot[ch]y` 3×, `chok[ch]y` 3×, `ok[ch]dy`, `ok[ch]ody`, `otal[ch]al`, `d[ch]ol`, `qot[ch]y`. Zbytek (`qokdy`, `okdy`, `okody`, `otalal`, `dol`, `qoty`) kolo píše běžně.
- Čtu to tak (agentka kola), že `ch` uvnitř slova není kus opsaný z kola s okolím, ale něco přidaného k obyčejnému slovu, tak jako lavice. Co to je, z toho neplyne. Pevný krok jednoho disku na místě `ch` se neukázal, ale ten tvar ho ani neměl jak ukázat.

> ?? Hypotéza k vyzkoušení (agentka kola): text má sedm glyfů, které kolo jako jednotlivé znaky nedá (`q`, `ch`, `sh`, čtyři lavice), a řada má šest zvláštních znaků, které text nepíše nikdy (`v`, `x`, 169v, 170, 171, 172). Písař možná zvláštní znak pod značkou nepíše jeho tvarem, ale jako `ch`, `sh` nebo `q`.

- Podrobně: [seznam slov](../data/results/2026-11-11_never/README.md), [`ch` vynechané](../data/results/2026-11-11_left_out/README.md), [pevný krok](../data/results/2026-11-11_stepped/README.md).

## Dopsáno 11. 11.: `ch` braný z kola

> !! (RemoteFox, 11. 11. 17:13) „mno, ja nevim, jsou na kole, tak proste imho se z kola berou ne?“

Výklad „`ch` uvnitř slova je přidané“ z oddílu výš je jen jedno ze dvou čtení téhož čísla. Druhé: `ch` je z kola, ale z jiné polohy než zbytek slova. Hypotézu se zvláštními znaky řady proto odkládám a zkoušela jsem tohle.

- Kolo má `ch` na sedmi místech šesti položek: `soefchees`, `pchchy` (prstenec 1), `ofchey`, `chedaiin`, `chety`, `tchor` (prstenec 3).
- **Kde se slovo napíše při jedné poloze kola (65 ze 164), jde `ch` v 60 slovech opsat i se sousedem:** `tch` z `tchor`, `pch` a `chy` z `pchchy`, `che` a `ched` z `chety` a `chedaiin`, `chey` z `ofchey`. To sedí s tím, že se z kola bere.
- **Jedno otočení kola uvnitř slova napíše 93 z 99 zbylých slov.** Jenže totéž udělá u `k` (73 z 81), `t` (49 z 54) i `e` (106 ze 122). Dva úseky jsou volný tvar, napíšou skoro všechno, a mezi oběma výklady nerozhodnou.
- U zbylých slov vychází `ch` skoro vždy jako holé `ch` ze začátku `chety` nebo `chedaiin`. To je mez solveru, ne nález: umí z položky jen celek, začátek po značku a konec od značky.

> ?? Hypotéza k vyzkoušení (agentka kola): slovům jako `qokchdy`, `okchdy`, `chotchy` chybí kus z prostředka položky. Kolo o třech discích ho umí samo: každý prstenec leží mezi značkami dvou jiných disků, a co je mezi dvěma značkami, je kus z prostředka (`ch` z `tchor` mezi značkou na `t` a značkou na `o`). Poloha kola by tím byla určená celá, takže by se škrtalo víc.

- Podrobně: [odkud je `ch`](../data/results/2026-11-11_taken/README.md).

## Dopsáno 11. 11.: kus z prostředka mezi dvěma značkami

> !! (RemoteFox, 11. 11. ~17:30) „no tak updatuj solver ne?“

- Solver dostal čtvrtý druh kusu: co na prstenci leží mezi značkami obou jiných disků. Holé `ch` tak jde vzít z 11 míst místo jednoho (i z `tchor`, `pchchy`, `ofchey`, `soefchees`).
- **Nepomohlo to.** Slova s `ch` uvnitř napsaná při jedné poloze kola: 65 → 67 ze 164. Členové řad bez způsobu: 257 → 252 z 1 175, přetržení 454 → 447. `qokchdy`, `okchdy`, `chotchy` se nenapíšou dál.
- Proč: dva řezy na jedné položce určí kolo celé a `qok` z `qokar` ani `dy` z `oteeody` pak pod svými značkami neleží.
- Tvar „všechny kusy slova při jedné poloze kola“ má dno kolem pětiny slov. Nepohnulo s ním rozvržení, pravidlo, zapojení ani kus z prostředka.

> ?? Hypotéza k vyzkoušení (agentka kola): slovo se nepíše při jedné poloze, kolo se uvnitř slova pohne („cekal bych spis 2-4“). Volné pootočení napíše všechno, takže pohyb musí být svázaný: po opsání kusu se značka přesune na znak, který písař právě napsal, a z té polohy se opíše další kus. Autoklíč uvnitř slova, ne mezi slovy.

- Podrobně: [kus mezi značkami](../data/results/2026-11-11_between/README.md).

## Dopsáno 11. 11.: hodina nápadů, jak se kolo hýbe uvnitř slova

> !! (RemoteFox, 11. 11. 17:54) „zkus proste X napadu, mas time budget ~ hodinu a pak mi dej nejaky shrnuti“

Zkoušeno na 256 slovech, která kolo při jedné poloze nenapíše.

- **Autoklíč uvnitř slova: ne.** Další kus se značkou na znaku právě napsaném: podle prstence 109 / 67 / 97 / 77 slov proti 113,0 / 65,3 / 99,8 / 108,9 u klíče taženého náhodně z téhož rozdělení. Stejně u „znak, kterým kus začíná“ a „znak, který ležel pod značkou“.
- **Pevné pootočení o znak, čtvrtku, půlku: ne.** Žádné z nich nenapíše víc slov než běžný úhel.
- **`kch`, `tch` jako rozepsaná lavice: ne.** `ch` za vysokým znakem se chová stejně jako `ch` jinde.
- **Znak pod značkou jako samostatný kus: slabá stopa.** Slova s `ch` uvnitř se napíšou v 51 % místo 40 % (ostatní znaky +4 až +6 bodů). U 11 z 18 nově napsaných je tím kusem právě `ch`, u `sh` 4 ze 4, u `k`, `t`, `e`, `o`, `d`, `l`, `a` dohromady 3 ze 110. Solver je tím ale volnější (způsobů čtyřikrát víc) a počty jsou malé.

> ?? Hypotéza k vyzkoušení (agentka kola): pravidlo „znak pod značkou se vynechá“ neplatí vždy. Když pod značkou leží `ch` nebo `sh`, písař ho napíše; jinak vynechá. Sedí to k jeho větě z 8. 11., že co se stane u zobáčku, závisí na tom, co tam leží.

- Podrobně: [čtyři nápady](../data/results/2026-11-11_inner/README.md).

## Dopsáno 11. 11.: druhá hodina, na čem leží značky

> !! (RemoteFox, 11. 11. 18:46) „ok, mas dalsi hodinu“

- **Výpis, na čem leží která značka** (`line_ways.py marks`). Ř. 5 f66r: přes šest slov `qokeeody qokeody qokeody qokar sheky qokeeody` leží značka disku prstence 3 pořád na `d` řady a na `a` v `qokar`; hýbe se jen disk prstence 4, o jeden znak tam a zpět (`t`, 169v, 169v, …, `t`; v řadě sousedé).
- **`q`-slova přišpendlí disk prstence 3:** `q` je na kole jen v `qokar`. Jenže 48 ze 112 `q`-slov kolo při jedné poloze nenapíše, a jsou to ta nejběžnější (`qokeedy`, `qotedy`, `qokchdy`).
- **Který disk se mezi slovy točí, z toho nepoznám:** vypadá to na prostřední, ale slova rozdaná náhodně po stránce dávají stejná čísla. Vlastnost solveru.
- **`-eedy` na kole není.** Kolo má `-eody` (`oteeody`), ne `-eedy` ani `-edy`. Vložit `o` nebo `e` dovnitř kusu napíše 32 slov (`chee[o]dy`, `shee[o]dy`, `qokee[o]dy`, `olkee[o]dy`).
- **Přeskočený znak pod druhou značkou: ne.** Při poloze, která slovo s vloženým znakem píše, na tom znaku žádný zvláštní znak soustavně neleží (nejvýš u 4 z 38 slov).
- **Všechny zvláštní znaky disku jako značky naráz: ne.** Napíšou 122 z 256 zbylých slov, stejný počet značek na náhodných znacích 121,8 (110–130).

- **Jedno pootočení pro rodinu `-eedy`: ne.** 31 slov rozdělených před `dy`: nejlepší pootočení napíše 22, `dy` za náhodnými jinými začátky 21,1 (16–26).
- **Vložit `o` nebo `e`** dovnitř kusu pomůže 18 a 14 slovům (v odrážce výš sečteno jako 32; slovo může být v obou).

> ?? Čtu to tak (agentka kola): krátké kusy (`dy`, `y`, `o`) leží na kole všude. Každý tvar, který je dovolí při druhé poloze, napíše skoro cokoli; každý, který je nedovolí, nenapíše pětinu slov. Další tvar naslepo nemá smysl; stojí za to projít se skenem v ruce místa, kde se text od kola liší nejmíň: `-eedy` proti `-eody` a `ch` uvnitř slova.

- Podrobně: [na čem leží značky](../data/results/2026-11-11_marks/README.md).

## Dopsáno 14. 11.: první řádek odstavce a lavice

> !! (RemoteFox, 14. 11. ~01:45) „mozna zobacky ze zacatku ukazuji na cely slova? a teprve po par krocich vznikne nejaka fragmentace?“

> !! (RemoteFox, 14. 11. ~04:00) „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“

- **Celá slova na začátku odstavce a drobení potom: obráceně.** První řádek odstavce je z kola složený nejdrobněji: 0,508 kusu na znak proti 0,460 až 0,472 na dalších řádcích, slov z jednoho kusu 13 % proti 18 až 27 %. Drží v 17 odstavcích z 20 a proti 2 000 losům „stejný počet řádků stránky jako první řádky“ (z +3,7). Je to schod na konci prvního řádku, ne drobení krok za krokem.
- **První řádky nejsou opis úseku prstence.** Sedí jen první tři slova f66r.50 (`daiin` + `p`, `otey` + `e d`, `ofchey` + `d`) a f86v5.7. „Položka kola a nejvýš dva znaky navíc“ je na prvním řádku 21 % slov, na dalších 24 až 27 %.
- **Lavice** (53 na čtyřech stránkách): `k` proti `t` v lavici nemění, co ve slově následuje; `cph`/`cfh` stojí na prvním řádku odstavce 9× z 15, `ckh`/`cth` 1× z 38. Vysoký znak v lavici je tentýž znak jako mimo ni, lavice je příznak navíc.
- **Lavice jako místo, kde se mění čtvrtina nebo disk: v rodině dvou otočných disků ne** (1 159 postupů z 13. 11., slova s lavicí se počítají, proti stejnému počtu změn na vylosovaných slovech). O čtvrtinu dál na lavici: medián z −0,38. Čtvrtiny nastavené znovu: −1,34, lavice jsou mezi nejhoršími dvěma procenty rozmístění. Disk přehozený na lavici: +1,41, vysvětlí to rozmístění lavic. Vynucený krok o čtvrtinu napíše míň slov než žádná změna (program z ř. 5: 101 proti 128, na vylosovaných místech 110,9). Bez zasazeného textu, slabé.
- **Lavice jako nastavení (vysoký znak v ní je písmeno, které je vidět): v téže rodině taky ne.** Kus hned za lavicí by měl být ten, který disk opisuje se značkou na znaku z lavice (`k` místo 7 řady, `t` místo 11, `f`/`p` místo 9). Proti 4 080 přiřazením tří jiných znaků řady není vlastní čtení u žádného z 1 159 postupů a žádného disku mezi nejlepším procentem. Nejlepší postupy píšou po `k` i po `t` stejné `y`, `ey`, `dy`. Bez zasazeného textu, slabé.

> ?? Čtu to tak (agentka kola): zbývají dvě praskliny. První řádek odstavce je jiný režim: vysoký znak tam bere místo 9 řady (`p`/`f`, osa čtvrtiny) místo 7 a 11 (`k`, `t`), i uvnitř lavice, a slova jsou vůči kolu nejdrobnější. A úseky mezi lavicemi drží jednu čtvrtinu hůř než úseky mezi vylosovanými místy; shluknutí lavic z toho vysvětlí asi třetinu.

- Podrobně: [první řádek odstavce a výpis lavic](../data/results/2026-11-14_paragraph_start/README.md), [lavice v rodině dvou disků](../data/results/2026-11-14_dial_quarters/README.md), [lavice jako viditelné písmeno](../data/results/2026-11-14_bench_letter/README.md); běhy z 13. 11.: [dva disky nastavené písmeny](../data/results/2026-11-13_dial_sieve/README.md), [šev z jednoho nastavení](../data/results/2026-11-13_dial_seam/README.md).

## Kde to je

- Nástroje: `scripts/box/wheel/knife.py` (značka jako nůž, polohy kola o třech discích), `scripts/box/wheel/ways.py` (způsoby a škrtání), `scripts/analysis/kolo/line_ways.py` (čtení řádků, lavice), `scripts/analysis/kolo/knife_sieve.py` (obě síta).
- Výsledky s výpisy celých stránek: [způsoby a škrtání](../data/results/2026-11-10_line_ways/README.md), [dvě značky](../data/results/2026-11-10_knife_sieve/README.md), [tři disky](../data/results/2026-11-10_knife_hold/README.md).
- Pustit na jiný řádek: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py read --pages f66r --wiring 1,2,2,0 --lines f66r.54,f66r.55` (z `data/`).
