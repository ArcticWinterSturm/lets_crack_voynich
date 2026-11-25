# 2026-11-25 thread_beak_flow

```toml
jmeno = "thread_beak_flow"
datum = 2026-11-25
co = "Celý postup s kolem f57v jako šifra, pisatel i čtenář, bez niti a bez úhlů: čtyři překreslené kruhy, čtení vždy znak proti znaku, kus položky daný počtem znaků. Tři flow se zarovnáním kruhů (A: stanoviště drží, značka disku jde na znak písmene; B1: písmeno je stanoviště, disk krokuje; B2: dva disky) a dva flow bez zarovnání, které z lomu plynou (C, D: kruh jako pás znaků, písmeno jako počet znaků od značky)"
otazka = "Vrátí čtenář se stejným nastavením latinu jednoznačně, vypadá zašifrovaná latina jako f66r, přežije postup kolo překreslené s chybou do půl místa řady a napíše flow řádky f66r z jednoho nastavení na řádek líp na nakresleném kole než na kole rozdaném `matched`?"
mira = "back = podíl písmen držené latiny (text plantu, 17 tříd), jejichž slovo při témž nastavení nepíše žádné jiné písmeno (z tabulky a četností, ověřeno čtením textu); rysy zašifrované latiny ve tvaru f66r vedle f66r; moved = podíl slov, která jsou na překresleném kole jiná; f66r = součet přes řádky nejvíc slov, která jeden stav napíše (stav volený na řádek, blok, stránku; písmeno volné na 68 místech), nejlepší člen rodiny"
nula = "kolo rozdané `matched` uvnitř prstence (`box.wheel.dealt_items`), 20 losů, týmž kódem včetně výběru nejlepšího člena; vedle toho slova stránky rozdaná mezi řádky (20 losů) na nakresleném kole"
kontrola = "`box.control`, registrace před měřením (sha256 pravidla ve výpisu `f66r_run.txt`). Zasazené texty ve tvaru f66r, podíl 0,3 slov řádku psaný jedním členem ze stavu losovaného na řádek, zbytek slova f66r rozdaná po stránce; dva zasazení členové (A, B1 s krokem) a cizí plant psaný na rozdaném kole. NEPROŠLA: zasazený člen nad rozdanými koly v 9 z 12 textů (A jen ve 3 ze 6, B1 v 6 ze 6), cizí plant prošel v 1 ze 3 (smí nejvýš 0,2). Sonda flow C a D (`count_run.txt`) je bez registrace a bez zasazeného textu."
skript = "workbench/b0/2026-11-25_flow/flow_common.py (kolo jako hodnota, čtení znak proti znaku, řez počtem, tabulky flow, pisatel, čtenář), flow_show.py (jednoznačnost, vzorky, rysy, překreslení), flow_f66r.py (f66r s kontrolou), flow_count.py (sonda flow C a D), flow_redrawn.py (svázané překreslení), test_flow_common.py"
commit = "viz git log"
verdikt = "Flow A, B1 a B2 (zarovnání kruhů na znak a čtení položky nad / pod znakem): křehké při nezávislých posunech položek (při chybě do půl místa řady se změní 0,63 až 0,96 slov, při desetině místa 0,18 až 0,42). Svázané překreslení (`redrawn_run.txt`): pootočení celého kruhu zarovnání značkou pohltí (0,00 až 0,04), ale s počtem na řadě se na tuhých kruzích při chvění položky o půl glyfu změní 0,38 až 0,61 slov (měřítko zapsané předem: padá nad 0,30) a s celou položkou 0,23 až 0,26 (křehké). Zkouška f66r proti rozdanému kolu: nerozhodnuto (kontrola neprošla). Flow C a D (počítání znaků po pásu): sonda bez registrace a zasazeného textu, nesouzeno; překreslení se jich z konstrukce netýká, píšou 0,18 až 0,30 slov f66r stejně jako rozdané kolo."
vysledek = "back, nejlepší stav a čtvrtina tabulky: A bez kroku medián 0,643, nad 0,95 je 306 z 24 080; A s krokem nejvýš 0,658; B1 bez kroku 1,000, s krokem nejvýš 0,889; B2 nejvýš 0,882 a 0,485. Konec počtem na řadě 0,88 (medián), celá položka nebo pevný počet 0,55 až 0,56. f66r, jeden stav na řádek / blok / stránku: 60 / 50 / 36 slov z 289, rozdané kolo 55,2 ± 1,9 (p 0,048 / 0,14 / 0,33), slova rozdaná mezi řádky 60,8 (p 0,76); flow A z ukázky 29 z 289. Sonda: C 51 / 39 / 19 (rozdané 51,1 / 38,6 / 18,9), D 81 / 69 / 38 (79,2 / 64,7 / 40,9), D se začátkem z prstence 1 nebo 3 87 / 75 / 41 (89,8 / 74,5 / 44,8)."
fakta = ["I402"]
soubory = ["show_run.txt", "f66r_run.txt", "count_run.txt", "redrawn_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (worktree flow_1125), 25. 11. 2026"
```

**Otázka.** RemoteFox 25. 11. 2026 (chat agentky kola): „kazda teorie ktera ma neco desifrovat musi mit full flow. musis a) chapat jak do toho dostanes cleartext. prakticky. b) chapat co s tim delas nekde mezi. mozna nic, mozna rotujes kruhy po kazdym pismenu, mozna po kazdym slove, mozna opises co je pod stejnym znakem naproti, nebo v dalsi/predchozi ctvrtine. c) musis chapat co a jak opsat d) musi to byt jednoznacne reverzibilni. kdyz mas ciphertext, musis jasne chapat jak to inverzovat. jak rozlozit slovo a co opisovat jako cleartext. d) musi to vysvetlovat slova v knize, ptze nejsou nahodny text ala klllmtpf, ale qokeedy qokedy. e) 66 je nejspis tutorial pro to, nebo ukazka i s nastavenim, nebo nevim.“

Týž den dřív: „cleartext do kola vstupuje tak, ze nastavis nejaky znak (zobacek, mozna, kruhu 3) na znak odpovidajici znaku z cleartextu na kruhu 2. postupne stridas kvadranty, nebo mozna pro ruzny stranky potrebujes ruzny kvadranty. … mozna se nejaky kruh toci kazdy pismeno, mozna kazdy slovo. mozna mas nejaky specificky vystupni slova, takze z qokaru opisujes qo nebo qok obcas vickrat, protoze po kruhu 1 neskaces nahodne.“ Zdůraznil, že neříká, že to takhle funguje, jen že si to tak umí představit.

A k niti, týž den: „nit skoro urcite nepouzivas, ptze jak jsem rekl, abys mohla fyzicky postavit kolo, musis ho prekreslit. nikdo to neda presne na stupne. musis ho prekreslit na 4 stranky pro 4 kruhy, ktery postupne vystrihnes a pokladas na sebe. pak je prispendlis uprostred“. 24. 11.: „takze se nejspis nekraji niti, ale pocitanim pismen“.

Všechno níž (pět flow, druhy počtu, stanoviště, značky, abecedy) je čtení agentek, osy rodiny, ne jeho volba.

## Co se stavělo

Kolo je hodnota: položky prstenců 1, 3, 4 s oblouky a 68 znaků řady. Nic se nečte na stupně. **Stanoviště** je znak řady, nad kterým (prstenec 1) a pod kterým (prstenec 3 nebo 4) se čte položka; **značka** je jednoznakový znak prstence 3 nebo 4 (zobáček `v` nebo jiná značka) postavený na znak řady. Kus položky je vždy **počet znaků**:

- celá položka;
- `firstrow`: tolik znaků od začátku, kolik znaků řady stojí pod položkou po stanoviště včetně;
- `lastrow`: tolik od konce, kolik jich stojí od stanoviště dál;
- `droprow`: položka bez prvních `firstrow` znaků;
- pevný počet (`first1` až `first3`, `last1` až `last4`) jako nastavení úseku.

Jedno písmeno píše jedno slovo = začátek + konec. Mezera pod koncem dá celou položku začátku.

| flow | a) jak vstoupí písmeno | b) co se děje mezi | c) co se opíše | d) jak čte čtenář |
|---|---|---|---|---|
| A | značka disku jde na znak písmene v řadě | stanoviště drží celý úsek; s krokem jde značka o znak dál za každé slovo | prstenec 1 nad stanovištěm + prstenec 3 nebo 4 pod ním | zná stanoviště; konec najde na disku, postaví ho pod stanoviště, značka ukáže znak |
| B1 | písmeno je stanoviště | značka disku stojí na znaku řady (stav) a krokuje po slově | prstenec 1 nad znakem písmene + disk pod ním | zná stav a pořadí slova; hledá znak, nad kterým a pod kterým to sedí |
| B2 | zobáček prstence 3 jde na znak písmene | zobáček prstence 4 stojí na stavu a krokuje | prstenec 3 a prstenec 4 na pevném stanovišti | jako A, konec potvrzuje stav |
| C | znak písmene je n-tý v řadě; odpočítá se n znaků od značky prstence 3 nebo 4 | značka i začátek drží úsek | začátek daný nastavením + položka od odpočítaného znaku do konce | konec najde jako konec položky, spočítá znaky zpět ke značce |
| D | dvě písmena na slovo, každé počtem na svém kruhu | značky drží úsek | položka prstence 1 po odpočítaný znak + položka prstence 3 nebo 4 od odpočítaného znaku | rozdělí slovo na začátek položky a konec položky, oba spočítá |

Rodina A a B1: obě prstence konce × 43 jednoznakových značek × 5 začátků × 7 konců × značka prstence 1 jako položka nebo mezera = 12 040 tabulek na flow, B2 408; stav každý z 68 znaků; krok 0, +1, −1; čtvrtina pevná, střídaná po slově, nebo losovaná pisatelem; abeceda 17 tříd latiny na řadě popořadě, zrcadlově a dvěma náhodnými klíči.

## Ukázka `f66r.54`

`qokeeody qokeody qokeody qokar` napíše flow A ve 13 nastaveních a ve všech stojí **stanoviště na `r` čtvrté čtvrtiny**. Nad ním je na prstenci 1 `qokar`, pod `qokar` od začátku po stanoviště znaky řady `l d r`, tedy tři: `qok`. Pod stanovištěm je na otočeném prstenci 4 `oteeody`; od stanoviště do konce položky pod ní stojí pět znaků řady (`eeody`), nebo čtyři (`eody`).

- **O jeden znak rozhodne písmeno na sousedním znaku řady.** Ve všech 13 nastaveních leží písmeno pro `qokeeody` a pro `qokeody` na dvou sousedních místech (například značka `aiin` prstence 4: `r` a `d` první čtvrtiny; značka `x` prstence 3: `e` a `y` druhé čtvrtiny).
- **`qokar` je mezera pod koncem**: píše ho 19 až 32 míst z 68.
- **Žádné z holých `v` to nenapíše.** Značky, které ano: prstenec 3 `d`, `y`, `x`, 172; prstenec 4 `aiin`, `r`, 171', `ar`, `o`, `y`.
- Čtenář počet pozná tak, že `eeody` je pět posledních znaků `oteeody`: otočí disk, až pod stanovištěm a dál stojí pět znaků řady, a značka mu ukáže znak.

Zašifrovaná latina tímhle nastavením (značka `aiin`, čtvrtina 1, back 0,896) vedle f66r:

```
f66r                                                    flow A, nastavení f66r.54
pdaiin oteedy opchedy chap chefchy shddy ypches …       qokdar qokdal qokar qokar qokeodar qokody qokdy qoksheky qokar
sair shekey qokeedar okal okedy qokeedy qokal okedy …   qokdar qokeeody qokdal qoksheky qoksheky qokteodar qokal qokdar qokeeody
ykshedy chady cthdy qokees cheeo okchody chekeey …      qokar qokody qokteodar qokar qokody qokotodal qokteodar qokeodar qoks
shdy qotedy chdy chedy qotedal chcpheor ykady dar …     qokdal qokdar qoksheky qokdy qokody qokal qokal qokody qokdy qoks
qokeeody qokeody qokeody qokar sheky qokeeody okedy …   qokdal qokody qokdy qokeky qokdy qokteodar qoksheky qokar
ykeeody choekeey okeody chekeody qokeey dyky …          qokdar qokteodar qokeodar qokeody qokdar qokal qokotodal qokar
```

Flow A s jedním stanovištěm na úsek píše celý řádek s jedním začátkem. Na f66r takhle vypadá jeden řádek.

## 1. Jednoznačnost zpět (`show_run.txt`, oddíl 1)

Nejlepší stav a čtvrtina každé tabulky:

| flow | krok | medián | max | tabulek nad 0,95 |
|---|---|---|---|---|
| A | 0 | 0,643 | 1,000 | 306 z 24 080 |
| A | ±1 | 0,320 | 0,658 | 0 |
| B1 | 0 | 1,000 | 1,000 | 23 919 z 24 080 |
| B1 | ±1 | 0,711 | 0,889 | 0 |
| B2 | 0 | 0,409 | 0,882 | 0 z 1 632 |
| B2 | ±1 | 0,257 | 0,485 | 0 |

**Kde padá.**
- **Celá položka nebo pevný počet nestačí.** Flow A s koncem jako celou položkou nebo `last1` až `last4`: medián 0,55 až 0,56, nejvýš 0,81. Pod položkou prstence 4 stojí tři až čtyři znaky řady, takže tři až čtyři písmena napíšou totéž. Počet na řadě (`lastrow`) to rozliší: medián 0,88, nejvýš 1,00.
- **Mezera pod koncem**: všechna písmena, jejichž natočení dá pod stanoviště mezeru, napíšou celý začátek (v ukázce `qokar` píšou dvě písmena ze 17).
- **Jednoznakové značky prstence 4**: `l` je na něm pětkrát, `s` čtyřikrát, `y` a `d` třikrát. V sondě C (17 konců po sobě od značky) píše víc písmen totéž nejčastěji u `l` (30 z 54 značek), `y` (29), `s` (26), `d` (15); na prstenci 3 `y`, `aiin`, `s`, `al`, `ey`, `d`.
- **Krok** jednoznačnost sráží: s krokem projde stanoviště nebo stav celým kruhem včetně mezer a značek.

**Co nejmenšího ji vrátí.** Čtvrtina, kterou čtenář zná (pevná nebo střídaná), a 17 písmen položených na úsek bez jednoznakových značek. Na prstenci 4 je nejlepší úsek od `d` v `teodar` po `d` v `oteeody`, 17 různých konců po sobě (`dar ar otodal todal odal dal al sheky eky ky y oteeody teeody eeody eody ody dy`), back 1,000. Na prstenci 3 od začátku `deeodal`.

## 2. Vypadá výstup jako kniha (`show_run.txt`, oddíl 2; `count_run.txt`)

Deset řádků každého nastavení je ve výpisech. Rysy na tvaru celé stránky (289 slov):

| text | různých slov | slova knihy | soused stejný | soused o znak | `-y` | `-dy` | `-edy` | `-eody` | `-aiin` | délka |
|---|---|---|---|---|---|---|---|---|---|---|
| f66r | 224 | 1,000 | 0,012 | 0,023 | 0,540 | 0,301 | 0,145 | 0,073 | 0,062 | 5,39 |
| A, nastavení `f66r.54` | 16 | 0,394 | 0,035 | 0,097 | 0,384 | 0,228 | 0,000 | 0,048 | 0,000 | 6,46 |
| A, nejvíc zpět × slova knihy | 17 | 0,488 | 0,023 | 0,109 | 0,502 | 0,273 | 0,000 | 0,042 | 0,000 | 3,71 |
| A s krokem | 41 | 0,809 | 0,006 | 0,064 | 0,123 | 0,000 | 0,000 | 0,000 | 0,140 | 2,94 |
| B1 s krokem | 166 | 0,465 | 0,000 | 0,004 | 0,162 | 0,004 | 0,000 | 0,000 | 0,114 | 4,58 |
| B2 s krokem | 95 | 0,660 | 0,017 | 0,114 | 0,168 | 0,067 | 0,000 | 0,050 | 0,097 | 3,77 |
| D, klíč popořadě | 121 | 0,388 | 0,004 | 0,019 | 0,637 | 0,415 | 0,000 | 0,253 | 0,000 | 5,54 |
| D, náhodný klíč | 123 | 0,363 | 0,004 | 0,031 | 0,398 | 0,311 | 0,010 | 0,114 | 0,066 | 5,01 |

- **`-edy` nepíše skoro žádný flow** (nejvýš 0,010 proti 0,145 na f66r). Kolo položku na `-edy` nemá; vzniká jen jako začátek končící na `e` + `dy`.
- **Flow A píše 16 až 17 různých slov** na stránku proti 224. Žvatlání (soused o znak) má čtyřikrát silnější než f66r, protože všechna slova sdílejí začátek.
- **B1 a D se blíží počtem různých slov a délkou**, ale slovem knihy je jen 0,36 až 0,47 jejich výstupu a žvatlání nemají.
- `q` jen před `o` drží všude, kde `q` vzniká z `qokar`; u D s náhodným klíčem ne (8 ze 75), protože počet uřízne `q` samotné.

## 3. Překreslené kolo (`show_run.txt`, oddíl 3)

Každá položka prstenců 1, 3, 4 a každý znak řady posunutý nezávisle o náhodný kus do ± podílu místa řady, 20 losů. Podíl slov vzorku, která jsou na překresleném kole jiná:

| nastavení | ±0,10 místa | ±0,25 | ±0,50 | ±0,50, řada jak je |
|---|---|---|---|---|
| A, `f66r.54` | 0,420 | 0,749 | 0,960 | 0,973 |
| A, nejvíc zpět × slova knihy | 0,283 | 0,398 | 0,693 | 0,567 |
| A s krokem | 0,204 | 0,500 | 0,821 | 0,648 |
| B1 s krokem | 0,186 | 0,439 | 0,702 | 0,611 |
| B2 s krokem | 0,178 | 0,389 | 0,630 | 0,511 |

Při ±0,5 místa dostane jinou položku nebo mezeru 0,39 znaků řady už u samotného prstence 1 nad řadou a 0,39 buněk u prstence 4 pod řadou. Nejde tedy o počet, ale o samo „která položka stojí nad znakem“: položky jsou dva až čtyři znaky řady široké a chyba dvou kruhů proti sobě je až jedno místo. Flow A, B1 i B2 jsou při nezávislých posunech křehké, a s nimi každý postup, který čte položku jednoho kruhu podle znaku jiného kruhu. Ukázka `f66r.54` je z nich nejkřehčí (0,42 už při desetině místa). Nezávislé posuny jsou přísnější než obkreslený kruh; co udělá chyba svázaná, je v oddílu 3b.

Flow C a D z nakresleného kola berou jen pořadí položek a jejich znaky, překreslení na nich nic nezmění.

## 3b. Svázané překreslení (`redrawn_run.txt`)

Kdo kolo obkresluje, chybuje spíš celým kruhem. Dva tvary chyby, 20 losů, podíl slov vzorku, která jsou jiná.

**Tuhé kruhy s chvěním položek.** Disk, jehož značka se staví na znak, nemá vlastní pootočení (zarovnání ho vezme). Prstenec 1 proti řadě jednou v registru (kdo překresluje znak pod znak, registr drží; I293), jednou s jedním posunem do půl místa. Každá položka se chvěje proti vlastnímu kruhu o zlomek glyfu (medián glyfu: prstenec 1 1,60°, prstenec 3 2,40°, prstenec 4 3,60°; místo řady 5,29°). Velikosti a měřítko byly zapsané ve skriptu před během: zarovnání na znak **přežije**, když se při půl glyfu v registru změní nejvýš 0,10 slov, **padá** nad 0,30, mezi tím je **křehké**.

| nastavení | ⅓ glyfu, registr | ⅓, posun | ½, registr | ½, posun | 1, registr | 1, posun |
|---|---|---|---|---|---|---|
| A, `f66r.54` (počet na řadě) | 0,452 | 0,854 | **0,607** | 0,875 | 0,877 | 0,903 |
| A, nejvíc zpět × slova knihy (počet na řadě) | 0,291 | 0,403 | **0,382** | 0,448 | 0,480 | 0,565 |
| A, totéž s celými položkami | 0,200 | 0,167 | **0,228** | 0,181 | 0,251 | 0,203 |
| B1 s krokem (počet na řadě) | 0,223 | 0,424 | **0,320** | 0,482 | 0,585 | 0,640 |
| B1 s krokem, celé položky | 0,183 | 0,395 | **0,262** | 0,438 | 0,489 | 0,559 |

**Pootočení, výstřednost, natažení** (každý list zvlášť: pootočení do půl místa, špendlík mimo střed do 2 % poloměru, elipsa do 2 %; listy se pak položí k sobě na nulové čáře jako nakreslené):

| nastavení | pootočení | výstřednost | natažení | všechny tři | všechny tři, poloviční |
|---|---|---|---|---|---|
| A, `f66r.54` | 0,000 | 0,581 | 0,576 | 0,783 | 0,473 |
| A, nejvíc zpět × slova knihy | 0,037 | 0,387 | 0,299 | 0,374 | 0,284 |
| A, totéž s celými položkami | 0,037 | 0,172 | 0,169 | 0,203 | 0,172 |
| B1 s krokem | 0,002 | 0,363 | 0,188 | 0,404 | 0,213 |
| B1 s krokem, celé položky | 0,000 | 0,295 | 0,160 | 0,334 | 0,175 |
| C, D | 0,000 | 0,000 | 0,000 | 0,000 | 0,000 |

Podíl míst, která dostanou jiný kus, podle vzdálenosti čteného místa od zarovnané značky po obvodu (všechny tři chyby):

| co se čte | 0 až 15° | 15 až 30° | 30 až 45° | 45 až 90° | 90 až 135° | 135 až 180° |
|---|---|---|---|---|---|---|
| prstenec 4 pod řadou, `v` na znaku, celá položka | 0,021 | 0,065 | 0,069 | 0,142 | 0,160 | 0,258 |
| prstenec 4, počet na řadě | 0,021 | 0,065 | 0,084 | 0,177 | 0,230 | 0,268 |
| prstenec 3, celá položka | 0,011 | 0,051 | 0,072 | 0,143 | 0,147 | 0,171 |
| prstenec 1 nad řadou, položený na nulové čáře, celá položka | 0,000 | 0,070 | 0,100 | 0,235 | 0,186 | 0,232 |

**Co z toho plyne.**
- **Chybu celého kruhu zarovnání značkou pohltí** (0,00 až 0,04). Tím nezávislé posuny z oddílu 3 přeháněly.
- **Počet znaků řady pod položkou padá i na tuhých kruzích**: 0,32 až 0,61 při půl glyfu v registru, nad měřítkem 0,30. Počet se mění, kdykoli hrana položky přejde přes střed znaku řady, a značka sama je položka, takže její chvění posune celý disk (půl glyfu prstence 4 je třetina místa řady). Flow A s počtem na řadě (back 0,88) tedy ve hře nezůstává tak, jak je.
- **Celá položka nad / pod znakem je křehká, ne mrtvá**: 0,23 až 0,26 při půl glyfu, 0,17 až 0,20 při výstřednosti a natažení. Jenže s celou položkou vrátí flow A jen 0,55 písmen (oddíl 1).
- **Blízko značky čtení drží.** Do 15° od zarovnané značky (asi tři místa řady) se při výstřednosti a natažení změní 0 až 2 % míst, mezi 15 a 45° 5 až 10 %, za 45° 14 až 29 %. Omezení pro každý další flow: číst nejvýš tři místa řady od značky, která se právě postavila na znak. Ukázka `f66r.54` čte `oteeody` pět až sedm míst od značky.
- Druhý lom flow A na překreslení nezávisí: jeden začátek na úsek píše 16 až 17 různých slov na stránku proti 224.

## 4. f66r (`f66r_run.txt`, `count_run.txt`)

**Kontrola neprošla, čísla jsou popis.** Zasazený flow A stojí nad rozdanými koly jen ve 3 ze 6 textů (převis 2,9 až 7,7 slova proti sd 1,9 až 2,9), cizí plant prošel v 1 ze 3; s 20 losy je nejmenší možné p 0,048.

| | řádek | blok | stránka |
|---|---|---|---|
| A, B1, B2, nejlepší člen | 60 z 289 | 50 | 36 |
| rozdané kolo | 55,2 ± 1,9 (p 0,048) | p 0,14 | p 0,33 |
| slova rozdaná mezi řádky | 60,8 (p 0,76) | | |
| flow A z ukázky (značka `x` prstence 3) | 29 | | |
| sonda C | 51 (rozdané 51,1 ± 1,1) | 39 (38,6) | 19 (18,9) |
| sonda D | 81 (79,2 ± 3,4) | 69 (64,7) | 38 (40,9) |
| sonda D, začátek z prstence 1 nebo 3 | 87 (89,8 ± 4,8) | 75 (74,5) | 41 (44,8) |

- **Flow „jedno písmeno = jedno slovo ze dvou kusů“ napíše pětinu slov f66r**, se dvěma písmeny na slovo necelou třetinu, a to i s písmenem volným a stavem voleným pro každý řádek.
- **Stav nepatří řádku**: se slovy rozdanými mezi řádky vyjde totéž (60,8 proti 60).
- **Flow A z ukázky**: řádek 5 (`f66r.54`) 5 z 8 na `r` čtvrté čtvrtiny (`sheky`, `okedy`, `kodary` ne), řádek 6 1 z 8, řádek 7 0 ze 3, řádek 8 `qokeody` a řádek 28 `qokal qoky` zase na `r` čtvrté čtvrtiny; 10 řádků nenapíše ani slovo.
- **Co se nenapíše**: skoro všechna slova na `ch-` (na prstenci 1 není, na prstenci 3 jen `chedaiin`, `chety`), většina slov na `-edy` (napíše se jen `okedy`, `shedy`, se začátkem z prstence 3 i `chedy` a `kedy`), lavice s vysokým znakem a slova, která chtějí tři kusy (například `qokeedy`, `qokeedar`, `ykeeody`, `chekeody`).

**Znak sloupce a slovo okraje (jen popis, netestováno).**
- Řádek `.54` má ve sloupci `y`, slovo bloku je `qor`. Stanoviště je `r` čtvrté čtvrtiny, třetí znak řady pod `qokar`. `qor` jsou první dva znaky `qokar` a znak stanoviště.
- Znak sloupce se shoduje se znakem některého z nejlepších stavů řádku u 5 z 32 řádků (nejlepší člen), 9 z 32 (nejlepší člen po blocích), 5 z 32 (flow A z ukázky). Řádek má obvykle několik stejně dobrých stavů, takže to na vazbu nevypadá.
- V sondě D se na řádcích 2, 5, 9, 18 a 28 vrací táž značka prstence 4, `teodar` od `d`: úsek se 17 různými konci z oddílu 1.

## Čtyři lomy

1. **Krátké konce nejsou jednoznačné: potvrzeno.** Celá položka nebo pevný počet 0,55 (medián), jednoznakové `l`, `y`, `s`, `d` prstence 4 píšou totéž z víc písmen. Vrátí to počet na řadě a úsek bez značek; počet na řadě ale nepřežije překreslení.
2. **`eeody` proti `eody` jako půl kroku: vyvráceno pro počítání.** Krok o jeden znak řady je asi dva glyfy prstence 4 jen pod nití. Když se počítají znaky řady pod položkou, sousední znak řady změní počet přesně o jeden; na prstenec 3 ani na flow B kvůli tomu není třeba.
3. **Flow A potřebuje skoro stejné písmeno třikrát: potvrzeno.** `qokeeody qokeody qokeody` jsou písmena na znacích i+1, i, i (nebo i−1, i, i) a `qokar` jedno z 19 až 32 míst s mezerou. Krok (B) to nezmírní: s krokem po slově by totéž písmeno třikrát dalo počty 5, 4, 3 (`eeody eody ody`), ne 5, 4, 4.
4. **Znak sloupce `.54` je `y`, nit chtěla `d` čtvrté čtvrtiny: bez niti stanoviště vychází na `r` čtvrté čtvrtiny**, tedy ani `y`, ani `d`.

## Nový celý flow z lomů (naše hypotéza, ne jeho slova; postavený a vyvrácený v `../2026-11-25_three_piece_flow/README.md`)

Lomy říkají tři věci: zarovnání kruhů s počtem na řadě nepřežije překreslení, jeden začátek na úsek píše řádek jednoho slova, a slovo ze dvou kusů (začátek položky + konec položky) pokryje nejvýš třetinu f66r na jakémkoli kole. Flow C a D byly první odpověď na první dvě a lámou se na třetí. Další flow, který z toho plyne a postavený není:

- **a) vstup.** Písmeno je znak řady a jeho pořadí ve čtvrtině je číslo 1 až 17. Řada je počítadlo, nic se podle ní nezarovnává.
- **b) mezi.** Na každém kruhu drží pisatel prst na značce; počítá se po znacích kruhu od prstu. Prst prstence 4 stojí na `d` v `teodar` (17 různých konců až po `dy`). Prst prstence začátků po napsaném slově zůstane tam, kde slovo skončilo, takže další slovo začíná poblíž („po kruhu 1 neskáčeš náhodně“).
- **c) co opsat.** Slovo jsou tři kusy, ne dva: začátek položky po odpočítaný znak (prstenec 1 nebo 3; který, říká znak sloupce), **prostřední znak z řady samotné** (`e`, `k`, `t`, `d`: znak, na kterém počítání na řadě skončilo) a konec položky prstence 4 od odpočítaného znaku. `-edy` je pak `e` z řady + `dy`, `qokeedy` je `qok` + `e` + `edy`, ne chybějící položka.
- **d) zpět.** Čtenář odřízne konec jako nejdelší konec položky prstence 4 v úseku 17, začátek jako začátek položky, a co zbude uprostřed, je znak řady. Tři čísla na slovo, jednoznačná, když úseky nemají značky.
- **e) f66r.** `f66r.54` je ukázka počítání na jednom místě: stejný začátek (`qok`, tři znaky), konec o jeden znak kratší, pak `qokar` celé. Čte se jako příklad kroku počtu, ne jako text; slovo okraje `qor` říká položku a znak, kde se stojí.

Co by ho vyvrátilo: prostřední kus slov f66r není jeden znak řady častěji než na rozdaném kole, nebo úsek `dar` až `dy` nepokryje konce řádků líp než jiný úsek stejné délky.

## Meze

- Zkouška f66r je nerozhodnutá (kontrola neprošla); neopakovala jsem ji s jinou mírou.
- V rodině pro f66r je jen pět jmenovaných značek (`v` prstenců 4 a 3, `vo`, `x` prstenců 4 a 3), ne všech 43. Písmeno je volné na 68 místech; pevná čtvrtina by dala méně.
- Krok jen o jeden znak řady po slově. Krok o položku, o glyf a krok po písmenu uvnitř slova postavené nejsou. Řada pootočená proti prstenci 1 jen jako druhé stanoviště, ne jako disk.
- Značka prstence 1 pod stanovištěm jako položka nebo mezera: na jednoznačnost bez vlivu (medián 0,643 v obou).
- Překreslení v oddílu 3 posouvá položky nezávisle; svázané chyby jsou v oddílu 3b. V tuhém tvaru stojí řada jako rám a nechvěje se.
- Sonda C a D: bez registrace, bez zasazeného textu, bez baterie; jednoznačnost D váží dvojice součinem četností písmen.
- Lavice s vysokým znakem kolo nemá (18 slov f66r podle I377). Jeho čtení, `ch` a `sh` znaky kola.
- Cena: asi 0,2 jádro-hodiny.
