# Šifra: co o ní odhadujeme

Pracovní obraz šifry pro RemoteFox, stav k 18. 10. 2026. Ne seznam pokusů (ten je v [zápisech pokusů](remotefox_analyza_kola_pokusy.md) a v `docs/FAKTA.md`), ale co z nich plyne pro stroj: co víme, co odhadujeme, co padlo, kde to stojí. Kódy jako I95 jsou řádky v `docs/FAKTA.md`, kde je každé číslo i se skriptem.

## Slovníček, aby byla čísla čitelná

- **Nula.** Text, ve kterém měřený jev být nemůže, aby bylo s čím srovnat. Nejčastěji: vezmu každý řádek a jeho slova náhodně přeházím. Slova zůstanou stejná, jen stojí jinde. Pak změřím totéž na přeházených řádcích, stokrát. Když skutečný text dá něco, co přeházený nedá nikdy, dělá to pořadí slov, ne slova sama. „Nula držící šev“ je jemnější: prohazuje slova jen mezi místy, kde stojí slovo se stejným prvním a posledním znakem, takže zachová vazbu konec slova → začátek dalšího a ukáže, co je nad ni.
- **z.** Kolikrát je skutečná hodnota dál od průměru nuly, než nula sama kolísá. z +2 je hrana, z +10 je jistota, z +0,5 je nic.
- **Bit.** Kolik nejistoty o jedné věci ubere znalost jiné věci. Když poslední znak slova před říká o prvním znaku slova 0,26 bitu, znamená to, že když ho znám, zbyde mi na uhodnutí prvního znaku o čtvrt bitu míň práce; 0 bitů je „neříká nic“, 1 bit je „ubere půlku možností“.
- **Šev.** Vazba konec slova → začátek dalšího slova. Po `-o` přichází `r`, `l`, `d`; po `-y` skoro nikdy `a`. Tohle šifra nesmazala, proto se měří.
- **Rám a jádro.** Slovo rozdělené na tři kusy: začátek (`qo`, `o`, `d`…), jádro (vysoký znak `k`/`t`/`p`/`f` a běh `e` za ním) a koncovka (`y`, `dy`, `aiin`, `ol`…). Rám = začátek + koncovka.
- **Vysoký znak, smyčky.** `k`, `t`, `p`, `f`. `k` a `f` mají jednu smyčku, `t` a `p` dvě.
- **Lavice.** `ch` a `sh`, a vysoký znak vepsaný do lavice: `ckh`, `cth`, `cph`, `cfh`.
- **Třída slova.** Co slovo má: E = má `e`, nemá rodinu `a` (`a`, `aiin`, `ar`, `al`, `am`); A = naopak; EA = obojí; N = nic z toho. Odpovídá tomu, co leží ve čtvrtinách kola.
- **Drift.** Něco, co roste nebo klesá po řádku: třeba podíl `t` mezi `k` a `t` je na začátku řádku 27 % a na konci 38 %.
- **Místo v řádku.** Kolikáté slovo v řádku to je, případně ve které čtvrtině řádku.

## Axiomy

- Kolo na f57v je šifrovací pomůcka. Není to generátor; text nese obsah. Otázka je jen, jak se tím šifruje a kde obsah sedí.
- Slova na sebe nenavazují, protože to šifra z konstrukce smazala. Co prosakuje, je šev a stavba slova (rám, jádro).

## Co stroj po řádku dělá (změřené)

1. **Stav se mění po slovech a na novém řádku začíná znovu** (I95, I96). Slova s `e` stojí u začátku řádku, slova s rodinou `a` u konce (podíl slov s `a` 33 % na druhém slově, 52 % na předposledním); uvnitř obou skupin `k` u začátku a `t` u konce (27 → 38 %), všechny tři ruce stejně. Nula s přeházenými řádky to nedá nikdy. Na kole leží totéž: slova s `e` za čarou začátku, s `a` před ní, `k` před `t`.
2. **Dvě nezávislé složky stavu.** Hrubá (třída slova, `e` → `a`) a jemná (počítadlo po řádku, `k` → `t`). Jemná se při změně třídy nenuluje: jde s tím, kolikáté slovo v řádku to je, ne s tím, kolikáté je ve své třídě (I101).
3. **Šev** (0,26 bitu u rukou 2 a 3). Slovo je dané svým stavem a posledním znakem slova před; třída slova před k tomu nepřidá nic (I101). Jinými slovy: výstup závisí na stavu, ne na přechodu mezi stavy.
4. **Písmeno navíc na začátku řádku** (`d`, `s`, `y`, `p` přilepené na první slovo) nastavuje první slovo stejným směrem jako šev, ale ostřeji, a nikdy před `q` (I99). Je tam proto, že na začátku řádku není slovo před, kterým by se nastavilo.
5. **Stránka má vlastní barvu, řádek skoro ne** (I110, I112). Řádky se liší v tom, kolik mají slov s dvěma smyčkami a kolik `e`, ale skoro celý ten rozdíl je stránka (nebo odstavec): stránka vysvětlí 22 až 28 % rozptylu, a sousední řádky téže stránky si po odečtení jejího průměru nejsou podobnější než cizí. Takže něco se nastavuje po stránkách, a uvnitř řádku si jádro jako číslo (smyčky × počet `e`) drží vazbu mezi sousedními slovy na dvě až čtyři slova, i když nula drží šev i místo v řádku (0,04 až 0,05 bitu). Po slovech se nemění všechno; po řádcích asi taky ne, po stránkách ano.

## Co je ve slově klíč a co obsah (odhad)

- **Klíč:** začátek slova a vysoký znak. Jsou vázané na šev (první znak 0,19 bitu, začátek 0,08, délka 0,05, smyčky 0,04) a na místo v řádku (I103).
- **Nejmíň vázané, tedy kandidáti na obsah:** poslední znak (0,009 bitu se švem), počet `e` (0,006), koncovka (0,02).
- **Ale obsah není jedno písmeno na slovo v pořadí slov** (I108). Z textu jsem udělala proud, kde za každé slovo stojí jen jeho koncovka (nebo poslední znak, nebo počet `e`, nebo jádro), a hledala záměnu na písmena osmi jazyků. Nic: po nejlepší záměně vychází stejně jako na přeházeném proudu, ve všech rukách i jen na řádcích se stejným prvním znakem. Pokud je obsah v jádru, nese ho jádro jako celek (číslo, víc písmen naráz), ne jedno písmeno za slovo. Nebo se klíč mění po řádcích tak, že přes řádky nic nejde; bod 5 výš tomu nahrává.
- **Uvnitř slova je u vysokého znaku řez** ostřejší než mezera (I105). Měřila jsem, kolik si text pamatuje přes jeden znak: jak moc znak před `k` pomůže uhodnout znak za `k`. Přes mezeru mezi slovy si pamatuje 5,8 % (to je šev), přes `a` 2,2 %, `sh` 3,4 %, `t` 3,7 %, `k` 4,3 %. Co stojí před vysokým znakem a co za ním, je skoro nezávislé.

## Čtení znaků

- **Lavice je zkratka pro dvě `e` vedle sebe, holé `c` je jedno `e`.** Lavice `ch` = `ee` spojené čárkou; když chybí druhý tah, zbude holé `c`, tedy načatá lavice, jedno `e`. Proto 64 % holých `c` stojí těsně před `t` nebo `k` a jeho okolí je nejblíž `cth` (I111): je to `e` před vysokým znakem, ke kterému nepřišla zavírací půlka. `I` v přepisu neexistuje, je to špatně přečtené `c`, tedy taky `e`. Na kole je tedy `e` i samostatně: šestnácté místo řady (přepis `I` a `c`) a jedna položka čtvrtého prstence.
- **Všechny vysoké znaky v lavici (`ckh`, `cth`, `cph`, `cfh`) jsou totéž: dvě `e` spojená nahoře čárou, do které je vepsaný vysoký znak.** Chovají se v textu stejně (I106). Pořadí uvnitř je otevřené u všech stejně: `tee`, `ete` nebo `eet`; statistika ukazuje spíš na `tee`, protože `e` se před vysoký znak skoro nepíše. Kolo je jako jeden znak nemá, má jejich díly; počítá-li se s nimi jako s jedním znakem, 708 z 2 328 řádků rukou 2 a 3 (30 %) z kola poskládat nejde vůbec. S rozkladem jde poskládat každé slovo a všechna tři pořadí dávají totéž (I126).
- **`sh` se chová jako `ch`, ale je nejspíš jiné: lavice s vepsaným `s`, `r` nebo `d`** (`ese`, `ees`, `see`; `ede`, `eed`, `dee`). `eye` se v knize nepíše nikdy, takže vepsané `y` to není; dvojčata `e X e` má kniha právě u `s` a `d` (I107); a `r` za `e` se píše jako `s` (patku konce volí znak před ním, P51), takže `ere` a `ese` jsou nejspíš totéž. Slova se `sh` stojí v řádku výrazně vpředu, to vepsané tedy něco nese. Proti: `sh` stojí na kole samostatně jako značka (prstenec 1 a 3), kdežto složeniny s vysokým znakem tam nejsou.
- **Pravidlo pro všechny nástroje:** znaky, které na kole nejsou (`ch`, `cXh`, nejspíš `sh`), jsou zkratka toho, co na kole je; rukopis a šifra se porovnávají v abecedě kola, ne v abecedě přepisu.
- **Vysoký znak v lavici** (`ckh`, `cth`) je vysoký znak, který si nese `e`: slova s ním stojí v řádku mezi slovy s `e` a slovy s holým vysokým, a `cth` proti `ckh` roste po řádku stejně jako `t` proti `k` (I106). Tři čtvrtiny výskytů mají v knize dvojče s holým vysokým (`chckhy` ↔ `chky`). Kánon abecedy ho proto čte jako `e` + vysoký znak + `e`; pořadí uvnitř (`ete`, `eet`, `tee`) text neřekne, `e` se před vysoký znak skoro nepíše. Pro pokusy s kolem na tom záleží: kolo `ckh` ani `cph` jako jeden znak nemá, takže když se nechaly jako jeden znak, 708 z 2 328 řádků rukou 2 a 3 (30 %) z kola poskládat nešlo vůbec. S kánonem jde poskládat každé slovo a všechna tři pořadí dávají totéž (I126).
- **`q`** na kole není a po písmenu navíc nikdy nestojí.

## Hrubá síla přes kolo (14. až 18. 10.)

Od 14. 10. se kolo zkouší strojově: místo jednoho nápadu najednou se vypíšou všechny postupy, jak by písař s kolem mohl psát, a každý se zkusí. Nejdřív k tomu, čemu se dá věřit.

**Co je „program kola“.** Postup pro jedno písmeno otevřeného textu: na kterém kruhu písmeno leží, pak nejvýš dva kroky po kole (o položku vedle, pod, nad, naproti, o čtvrtinu, zrcadlově ve čtvrtině) a co z položky, kam se došlo, opsat do šifry (celou položku, půlku, značku, kus z vedlejšího prstence, v druhém seznamu i jen 1 až 3 znaky nebo dvě cesty slepené). Klíč říká, které písmeno leží na které položce; kolo se otočí na stránku a cvakne na řádek. Prvních programů je 111 859, druhý, širší seznam má 631 256. Otočný díl kola může být jeden (17 poloh) nebo dva (289 poloh); tomu se níž říká „řez“.

**Jak poznat, že lamač něco umí: kontrola.** Před rukopisem dostane každý nástroj text jazyka, který jsme sami zašifrovali známým klíčem, a musí ten klíč najít. Teprve když to umí, znamená jeho „rukopis nečte“ něco. 15. 10. se ukázalo, že lamače kola zasazený klíč nenacházely (počítaly špatně, kolik znaků smějí zahodit, a neuměly prohodit dvě písmena v klíči); po opravě vracejí 13 až 17 ze 17 písmen zasazeného klíče. Starší verdikty z doby před opravou jsou stažené. Audit testů ze 16. 10. ([studie e](../docs/studie/e_audit_testu_lamacu.md)) našel dvě díry: hrubá síla po programech kontrolu nemá vůbec (její verdikty zůstávají stažené), a kontrola síta byla sebereferenční. Tu druhou díru zavřela kontrola na neviděném textu (I127, níž): síto správný program pozná, takže jeho záporné verdikty platí jako „ne“ pro rodinu, kterou zkouší.

**Stroj podle teorie v deseti jazycích: ne** (I123). Myšlenka: stránka teorie popisuje, jak se kolem šifruje (latinka na řadě sedmnácti, psaný prstenec 1 nebo 1 i 3, kolo otočené na stránku, případně ještě na řádek). Lamač ten stroj postaví, hledá klíč a otočení a měří, jak moc výsledek vypadá jako jazyk; porovná to s týmž hledáním na kole se zpřeházenými položkami. Ve staré francouzštině a latině (15. 10.) a v dalších osmi jazycích (16. 10.: střední horní němčina, stará čeština, střední francouzština, raná nová horní němčina, střední angličtina, kastilština, okcitánština, středověká italština) kontrola prošla v 18 z 20 běhů, rukopis vyšel jen −0,02 až +0,04 bitu nad zpřeházeným kolem, kde zasazená šifra dává +0,16 až +0,67. Nerozhodnutá zůstává jen střední francouzština s otočením na stránku (+0,06), střední angličtina je slabá (kontrola neprošla). Kolo navíc čte všude hůř než jeden pevný klíč bez kola. Pro obraz stroje: v téhle podobě (písmeno = položka, otočení jen se stránkou a řádkem) kolo obsah nenese.

**Jádro slova jako písmeno nebo slabika: ne** (I121). Myšlenka: rám slova je klíč, obsah je v jádru, jedno jádro = jedno písmeno nebo slabika. Lamač hledá záměnu jádro → písmena v deseti jazycích; kontrola prošla v 15 z 20 běhů (+0,20 až +0,69 nad nulou), rukopis −0,01 až +0,05, v šumu.

**Síto programů: ne** (I122, I127). Myšlenka obrácená proti lamači: ne luštit rukopis, ale každým programem zašifrovat starou francouzštinu a podívat se, jestli výsledek vypadá jako rukopis. Měří se 36 statistik textu (délky slov, opakování, druhy koncovek a podobně): rukopis padne do vlastních rozpětí ve všech 36. Program se počítá, jen když je lepší než týž program na kole se zamíchanými položkami. Všech 111 859 programů ve třech řezech: nejlepší dá 10 až 11 ze 36 statistik proti 2 u své nuly, tedy +8 až +9. Programy, které opisují celé položky, sice dávají slova, jaká v knize jsou (nejvýš +32,3 bodu podílu slov knihy nad nulou), ale ne její statistiku. Druhý, širší seznam (631 256 programů včetně opisů 1 až 3 znaků a slepení) je dopočítaný pro řez 2/3: nejlepší +10 statistik (13 ze 36 proti nule 3), slova knihy +38,3 bodu nad nulou; proti prvnímu seznamu (+9, +32,3) o kousek víc, k rukopisu daleko. Dva další řezy se pro něj nepočítaly.

Kontrola na neviděném textu (I127): program, kterým jsme sami zašifrovali jiný úsek francouzštiny, než ze kterého je reference, síto dá na první místo z 201 (29 ze 36 proti nule 21, o 7 statistik před druhým). Síto tedy pravý program pozná. Proti rukopisu ale dá táž zasazená šifra jen 5 ze 36 při nule 9 a nejlepší z 200 programů 8 ze 36: šifra francouzštiny kolem do rozsahů rukopisu nepadne. Platí to pro rodinu „písmeno = položka, otočení na stránku nebo řádek“ a jen pro starou francouzštinu.

**Homofonní síto: ne** (I124). Myšlenka: písmeno smí mít dvě nebo tři položky (na startovním kruhu se texty opakují, `l` 5×, `r`, `s`, `y` 3×) a písař volí dokola, podle předchozího písmene, nebo podle místa ve slově; poslední dvě volby jsou nejmenší šifra se stavem. Na 29 298 programech, které v prvním sítu vyšly nad nulu, dá nejlepší varianta +7 až +8 statistik a +16,4 až +21,6 bodu slov knihy; bez homofonů na týchž programech +8 a +26,1. Homofony ani stav nepomohly.

**Síto se stavem: slabé** (I128). Myšlenka: kolo se otáčí během psaní (145 pravidel: o pevný počet cvaků po písmenu nebo slově, podle naposled napsaného znaku, podle písmene), jednotka je slovo, slabika nebo kus 2 až 3 písmen, a pět přepisů konce slova (mimo jiné šev z prstenců 1 a 3). Kontrola neprošla: šifra, kterou jsme se stavem sami zasadili, dá 27 ze 36 statistik a její nula na zamíchaném kole taky 27; zasazené pravidlo otáčení vyjde 126. ze 145. Těch 36 statistik vidí tvar jazyka a dělení na slova, otáčení ne. Na otisky mechanismu (šev, drift po řádku) jako jiné měřítko: kontrola prošla jen tehdy, když každý řádek začíná od otočení 0.

**Reverzní solver: ne** (I125). Myšlenka: místo šifrovat dopředu vzít slovo rukopisu, rozsekat ho na kousky, které program umí napsat, a najít otočení kola, při kterém vznikly; všechna slova jednoho řádku musí sdílet jedno otočení. Jeden program na celý text vysvětlí nejvýš 78,1 % slov a jediné nevysvětlené slovo zabije řádek, takže s čtením zůstane nejvýš 1,7 % řádků, a stejně tak u zpřeházeného textu (0 až 4,1 %).

**Reverzní solver, žebřík volnosti: ne** (I126). Myšlenka: postupně povolovat víc (program na řádek, tabulka až deseti programů, ze kterých si slovo jeden vybere, volno pro každý kousek) a najít stupeň, kde se rukopis odlepí od zpřeházeného textu. Neodlepí se nikde. S tabulkou deseti programů (144 běhů: tři řezy, tři pořadí uvnitř `ckh`, dva seznamy, osm seedů) má na řezu 2/3 čtení 90,9 až 94,6 % řádků rukopisu a 88,8 až 94,3 % řádků se slovy zpřeházenými přes celý text; druhý seznam vysvětlí 100 % řádků u každého textu, i u zamíchaného kola. Jediný „oddělený“ běh ze 144 je zaseknuté hledání na nule. Zasazená šifra se drží ve všech 144. Pro obraz stroje: na každém řezu se rukopis chová jako zpřeházená slova, solver vidí jen slovník rukopisu, ne pořadí. Hledat jen tím, co slova kolo umí napsat, nestačí; potřeba je míra dopředu (jak vypadá zašifrovaný text).

**Studie proveditelnosti 16. 10.** (nic se nespouštělo naostro, jen odhad a vzorek):

- **a) Nápis latinkou na f66r jako čtení nápisu nad ním** ([studie](../docs/studie/f66r_a_latinsky_napis.md)). Když `uen mue clef` šifruje `otcheo daiin chty` písmeno po položce, musí `e` na konci `mue` dát konec `daiin`, a ten by musel stát i v `otcheo` a `chty`; nestojí. Striktně je to vyloučené pro každý program, otočení i klíč. Živé zůstává jen s homofony (`e` smí mít dvě položky) nebo s jiným čtením druhého slova (`muo`, `mus`, `mua`).
- **b) Dva řádky bloku f66r jako tatáž věta dvakrát** ([studie](../docs/studie/f66r_b_stejny_text_dvakrat.md)). Pár řádků nese asi 22 písmen otevřeného textu, klíč se dá najít až z 75 až 85; pod tím „sedí“ cokoli. Přísná verze (tatáž posloupnost položek) je ostrá, ale na vzorku je rukopis stejný jako nula a jen 3 páry z 19 mají stejný počet slov. Mrtvé.
- **c) f66r sama, jeden program, otočení volné na každý řádek** ([studie](../docs/studie/f66r_c_rotace_per_radek.md)). Na prvním seznamu nepřežije všech 32 řádků žádný program, nejvíc 11, a tolik dá i zamíchané kolo. Druhý seznam a dva řezy jsou otevřené.
- **d) Bytecode stroj kola, žíhání v C** ([studie](../docs/studie/d_bytecode_stroj_kola.md)). Úzké hrdlo není kolo (0,2 % času hrubé síly), ale skóre jazyka při hledání klíče (90 %); zrychlit to má smysl, kolo ne.
- **e) Audit testů** ([studie](../docs/studie/e_audit_testu_lamacu.md)). Viz kontrola výš: síto a hrubá síla zatím neprokázaly, že pravou šifru poznají.

## Nápis latinkou na f66r se stavovým kolem (16. až 18. 10.)

**Myšlenka.** Pod šipkou na f66r stojí latinkou tři slova a nad nimi slova písmem knihy (`otcheodaiin chty ykeeschem`). Kdyby latinka byla otevřený text toho nápisu, je to jediné místo knihy, kde máme otevřený text i šifru vedle sebe. Kolo bez stavu to vylučuje už úvahou (studie a výš), proto tu se kolo během psaní točí a stroj je poskládaný z „kostry“ odečtené z kola ([rodina kostra](../docs/rodiny/kostra.md)).

**Jak.** Zkouší se 300 čtení latinky (první slovo `jen aen alen uen clen aien`, totéž s `u` na konci, `dan len den`; druhé `muo mus mua mue`; třetí `glep glef clef clep del`) proti oběma čtením posledního slova (`ykeeschem`, `ykeischem`). Slovo latinkou dává jedno slovo nápisu. Stroj je každá varianta kostry: vstupní kruh 2 nebo 4, kde se kolo otáčí (řez 2/3 nebo 3/4), co se opisuje (celá položka, první nebo poslední 1 až 3 znaky, půlka, značka, kus sousedního prstence; nebo jen značky), co písař vezme, když pod místem nic není (nic, nejbližší, další položku), jak se čte přes řez, kdy se kolo otočí (po řádku, po slově knihy, po písmenu), o kolik (každý krok vstupního kruhu), všech 13 podob švu z prstenců 1 a 3, písmeno smí nebo nesmí psát nic, sloučené nebo nesloučené `p`/`f` a `r`/`s`, a každý start kola. Pro každou takovou konfiguraci se hledá klíč (písmeno → položka, každé písmeno jiná), pod kterým čtení dá přesně nápis.

**Kontrola.** Do každé větve se zasadí nápis, který jsme sami zašifrovali náhodnou konfigurací, čtením a klíčem; hledání ho musí najít. Našlo ho ve všech 14 011 případech, nevynechalo žádný (v 1 004 větvích zasadit nešlo: zařízení nemá dost položek, které píšou, nebo nenapíše všechna tři slova).

**Výsledek: 0 z 2 950 272 konfigurací.** Žádná konfigurace kostry nesloží nápis z žádného ze 300 čtení, pro žádné čtení posledního slova; žádné hledání nezůstalo nedokončené. U 64 524 konfigurací se část čtení nevejde vůbec (víc různých písmen než položek, které píšou).

**Druhé kolo: čtení písmeno po písmenu.** RemoteFox pak nadiktoval, co na každém místě latinky může stát: první slovo `[uacdj][ea][nu]`, druhé `m[uv][os]` (přeškrtnutá nula spíš ne), třetí `[gca][lI][ea][fp]`. To je 1 920 čtení. Klíč neznáme, takže na písmenech samých nezáleží, jen na tom, kde stojí stejné písmeno: `uen muo glef` a `cen muo clap` se hledají stejně, když se písmena opakují na týchž místech. 1 920 čtení tak dá jen 41 vzorů rovnosti a každý se hledá jednou. Druhá sada bere přeškrtnutou nulu jako zkratku za 1 až 3 neznámá písmena (`mu` + jedno, dvě nebo tři písmena, každé smí být cokoli, i písmeno, které už jinde stojí): 2 880 čtení, 123 vzorů. Obě sady se zkouší po slovech (slovo latinkou → slovo nápisu) i slitě (celé čtení najednou proti celému nápisu bez mezer), proti oběma cílům, na všech 384 zařízeních kostry, tentokrát i na kombinaci, kterou jinak nechávala Rosettě. Kontrola: zasazený nápis nalezen 55 916×, minut nikdy (3 988 větví bez zasazení); samostatná kontrolní úloha 39 z 39.

**Výsledek druhého kola: 0 z 11 801 088 konfigurací** (dvě sady × dva módy × 2 950 272). Žádný vzor nesloží nápis, po slovech ani slitě, pro žádný cíl; žádné hledání nezůstalo nedokončené. U 548 928 konfigurací se část vzorů nevejde (víc různých písmen než položek, které píšou).

Poznámka k samotným slovům: v dobových textech (12 jazyků) existuje první i druhé slovo skoro v každém jazyce; třetí slovo jako jediné třídí: `clef` stojí 12× ve střední francouzštině („klíč“), ostatní čtení třetího slova nikde nebo jen jako šum.

**Rosetta, kolo se otáčí po každém písmenu nebo slově** (I129). Totéž pro čtení `u en mue clef` jinou cestou: všechny programy kruhu 2 i 4 s cestami do pěti kroků, 77 pravidel otáčení po písmenech a 145 po slovech, 68 startů kola, řez 2/3. Kontrola našla zasazenou konfiguraci. Plný běh: **0 z 3 881 740 016 konfigurací slitě a 0 z 7 309 770 160 po slovech**, na zamíchaných kolech i pro náhodné cíle taky 0.

**Co plyne.** Kostra kola se stavem ani Rosetta nesloží nápis nad latinkou z žádného čtení, které latinka podle RemoteFoxe dovoluje, ani s nulou jako zkratkou. Latinka pod šipkou tedy buď není otevřený text nápisu, nebo nápis vznikl jinak než kolem s klíčem písmeno → položka.

**Meze.** Klíč je písmeno → jedna položka; homofony, dvě cesty po kole a jednotka jiná než písmeno v testu nejsou. Na řadě je varianta se substituční tabulkou: dvanáct párů z prstenců 1 a 3 kola, každý glyf smí být na kterémkoli výskytu zaměněn za svůj pár; kontrola ji najde (39×, 0 minuto), na nápisu ještě neběžela. Rosetta jen na řezu 2/3 ([Stateful Wheel](../docs/rodiny/stateful_wheel.md)); řezy 2/3 + 1/2 a 2/3 + 3/4 nepočítány. Nápis může být něco jiného než přepis (jméno, popisek kresby, poznámka).

## Rukopis rozvinutý na místa kola (17. a 18. 10.)

**Myšlenka.** Druhé patro kostry: pod konfigurací, kterou první patro (otisky mechanismu) nechalo stát, se každé slovo rukopisu rozseká na kusy, které zařízení při daném nastavení píše, bez klíče. Když je to správné kolo, je pod tím jedna záměna jazyka: písmeno je pořád táž položka, takže se položky soustředí. Na zamíchaném kole ne.

**Měřítko.** Bity na písmeno: rozdělení položek, pod kterým jsou rozsekaná písmena nejvěrohodnější, a slovo, které rozsekat nejde, platí plnou cenu. Totéž na 19 zamíchaných kolech. Pro celé zařízení se bere nejlepší konfigurace pravého kola proti nejlepší konfiguraci každého zamíchaného (aby tisíce zkoušených konfigurací nevyrobily zásah náhodou).

**Kontrola.** Zasazený text vyjde pod všemi 19 nulami ve všech 32 změřených větvích čtyř zařízení. I když se ze zasazeného textu nechá rozsekat jen tolik slov jako z rukopisu (20 až 37 %), projde 11 z 12 větví; neprošlo jen otáčení po písmenu u průmětu z kruhu 4. Zařízení, které se otočením nemění, tím měřit nejde (zamíchané kolo je jen přejmenované pravé), takže se vynechává.

**Výsledek zatím.** První zařízení spojené ze všech 336 kusů (průmět nad položkou z kruhu 4, řez 2/3, 2 až 4 písmena na slovo, ruce 2 a 3): 6 032 konfigurací, kontroly 13 ze 13; rukopis: 11 z 19 zamíchaných kol dá stejně dobrý nebo lepší výsledek, **vyloučeno**. Zbytek patra se počítá, patro 3 (latinka na řadě sedmnácti po abecedě) čeká na něj.

## Co padlo (nevracet se)

- Žádný text knihy není jazyk přepsaný znak za písmeno: sloupec f66r (19 jazyků, I92), střed kola (I97), prstence (I98), 126 kruhů, paprsků a popisků (I102).
- Řada sedmnácti jako abeceda po pořádku, s otáčením podle švu, místa, čtvrtiny nebo písmene navíc: 7040 kombinací, f66r ani ruku 1 nečte (I109, I93).
- Nastavit kolo podle znaku a přečíst položku: 825 způsobů, žádný nevyrábí slovo vedle znaku, na listech ani v knize (I100).
- Přechodový graf ve středu kola není krok stroje: skoky mezi třídami jsou jako v nule (I101).
- Znaky před řádky na f49v, f76r a f66r neříkají nic o prvním slově ani o celém řádku (I99, I104). Nejsou to písmena navíc napsaná zvlášť.
- Čtvrtina kola jako stav, který táhnou slova před: ne, je to místo v řádku (I95).
- Sudoku po stavech: volná záměna glyf → písmeno zvlášť pro každý stav (třída slova, část řádku, znak před, místo ve slově, stránka). Proti nule, která drží třídu slova, je zisk −0,03 až +0,07 bitu; to, co dřív vypadalo jako signál, byla jen volnost klíče přizpůsobit se četnostem znaků (I113, I115, I117).

## Kde to stojí

Stroj: po stránkách nastavení (barva stránky); uvnitř řádku pomalý stav držící dvě až čtyři slova; hrubá třída jdoucí dopředu; jemné počítadlo; šev. Slovo: rám (začátek, koncovka) + jádro (vysoký znak a běh `e`); rám je z větší části klíč. Obsah: nejspíš v jádru jako celku nebo v tom, co řádek nastavuje; ne písmeno za slovo, ne jádro za písmeno.

Z hrubé síly plyne, jak obsah na kole nesen není: písmeno → jedna položka s otočením jen na stránku a řádek (teorie v deseti jazycích, I123), ani s homofony a nejmenším stavem (I124), ani s programem nebo tabulkou programů rozsekávající slova (I125, I126). Kostra kola se stavem nesloží nápis latinkou na f66r z žádného čtení, které latinka dovoluje: 300 čtení (I130) ani 1 920 čtení písmeno po písmenu, s nulou jako zkratkou 2 880 (I131); kolo otáčené po písmenu nebo slově ho nesloží z `u en mue clef` (I129). Síto pravý program pozná i na textu, který nezná (I127), takže jeho „ne“ platí pro rodinu písmeno = položka; kolo otáčené během psaní síto 36 statistikami nerozliší (I128).

Nejbližší krok: dojedou první dvě patra kostry (otisky, rozvinutí na místa kola), pak třetí s latinkou na řadě, i bez samohlásek; nápis se substituční tabulkou; nastavení kola na každý řádek podle pravidla.
