# Analýza kola na f57v

Všechno, co o kole na listu f57v víme z vlastního čtení: co na něm stojí znak po znaku, kde ho čteme jinak než běžný přepis a proč, a co stojí na listu naproti. Co si o kole myslí RemoteFox, je na stránce [RemoteFoxova teorie](remotefox_teorie.md); měření a všechny pokusy jsou ve spisu [Kolo a značky](ZNACKY.md).

> !! **RemoteFox:** Slova ve Voynichu na sebe nenavazují: z jednoho slova se nedá odhadnout další, jak to jde v každém jazyce ([Pořadí slov](VLASTNOSTI.md#poradi-slov)). Je tedy jasné, že je něco míchá. A protože poslední znak předchozího slova ovlivňuje začátek následujícího podle nějakých pravidel ([šev mezi slovy](VLASTNOSTI.md#sev-mezi-slovy)), byla od začátku moje teorie, že klíčem je vždycky poslední písmeno předchozího slova. Na začátcích řádků se ke slovům doslova přidávají zvláštní písmena, aby bylo čím šifrovat ([znak navíc na začátku řádku](EXPERIMENTY.md#ma-prvni-slovo-radku-znak-navic)). Nejasné bylo, jaký šifrovací algoritmus se použil ([přehled zkoušených strojů](docs/hypotezy_agenti/mechanismus.md)). A pak při zadání „najdi všechno, co by mohlo fungovat jako čísla“ narazím na tuhle totálně alien WTF stránku. Zcela očividně popisuje šifrovací stroj: čtyřikrát opakují abecedu a tak podobně.
>
> V celém Voynichu nedává smysl naprosto nic. Jakože nic, doslova se to vzpírá analýzám: stejné popisky stojí u různých věcí ([popisky a obrázky](VLASTNOSTI.md#popisky-a-obrazky)), slova mají gramatiku slova, ale nemají gramatiku věty. A pak tohle. Na tomhle dává smysl úplně všechno. A doslova to má na protější stránce tutoriál, lol ([list f66r](#list-naproti-kolu-f66r)). A speciální znaky, které jsou použité jen na těchhle dvou místech ([čtyři znaky](#ctyri-znaky-ktere-jsou-v-celem-rukopisu-jen-tady)).
>
> **Moje pointa: tohle je EXTRÉMNĚ podezřelé a vsadím se, že je to doslova algoritmus, kterým je to šifrované.**

## Kolo na skenu a v přepisu

![Kolo na f57v, sken](images/teorie/f57v_kolo_sken.jpg)

![Kolo na f57v, přepis do latinky](images/teorie/f57v_kolo_prepis.svg)

![Kolo na f57v, sken s latinkou nad každým slovem](images/teorie/f57v_kolo_sken_s_prepisem.jpg)

Tři obrázky téhož: sken, přepis do latinky, a sken s latinkou napsanou hned vně každého prstence, nad slovem, ke kterému patří, a u nápisů ve středu vedle nich (značky červeně, slova modře, čtyři znaky, které přepis vede jen pod číslem, fialově). Čtyři prstence kolem středu se čtyřmi postavami, čte se po směru hodinových ručiček. V tabulkách níž je číslo (169v, 170, 171, 172) vzácný znak, který v latinkovém přepisu nemá písmeno. Vlevo nahoře stojí vně kruhu jediné slovo, `dairal`.

## Kde čteme kolo jinak než přepis

> !! Kolo na téhle stránce je naše normalizovaná verze, ne běžný přepis. Prošli jsme ho s RemoteFox 7. 10. 2026 znak po znaku.

Co jsme při tom dělali:

- **Vizuální kontrola každého znaku proti skenu.** U každé položky všech čtyř prstenců a u nápisů ve středu jsme porovnali, co stojí v přepisu, s tím, co je na pergamenu, včetně polohy (kde přesně položka začíná a končí).
- **Dělení na slova a značky.** Kde přepis nechává mezeru nejistou, rozhodovala šířka mezery změřená na skenu a pravidla stavby slov, která jsme naměřili na textu rukopisu (co je platný začátek, jádro a koncovka, jestli slovo stojí i jinde).
- **Ojedinělé tvary bereme jako ujetou ruku.** Znak, který je v celém rukopisu jednou a stojí na místě, kde se jinak pravidelně opakuje jiný, čteme jako ten jiný.

Od běžného přepisu rukopisu (ZL) se proto obrázky a tabulky na téhle stránce liší na těchhle místech:

| místo | přepis | naše čtení |
|---|---|---|
| vnější prstenec, začátek | `sal`, `y` | `sa` a značky `l`, `y` |
| vnější prstenec, začátek | `vs`, `ar` jako slova | značky |
| vnější prstenec | `dy`, `das` | `dydas` |
| vnější prstenec, konec | `s`, `aiin` | `saiin` |
| třetí prstenec | `yf`, `vo` jako slova | značky |
| třetí prstenec | `{ch'}` | `sh` |
| střed | `ara?arar` | `aralarar` |
| řada, šestnácté místo první čtvrtiny | `I` | `c`, ujetá ruka ([výřez](#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach)) |

### Šestnáctý znak řady ve všech čtyřech čtvrtinách

Řada sedmnácti znaků stojí ve druhém prstenci čtyřikrát. Na šestnáctém místě má přepis v první čtvrtině `I`, v ostatních třech `c`.

Zleva první až čtvrtá čtvrtina, každý znak otočený, aby stál rovně:

![Šestnáctý znak řady sedmnácti na f57v ve čtyřech čtvrtinách](images/teorie/f57v_sestnacty_znak.jpg)

| čtvrtina | přepis | co je na pergamenu |
|---|---|---|
| 1. | `I` | vodorovný praporek doprava nahoře a z jeho levého konce rovný šikmý tah dolů, bez zakončení |
| 2. | `c` | tentýž praporek, ale tah dolů se stáčí do obloučku a končí háčkem zpátky doprava |
| 3. | `c` | praporek nahoře, vlevo krátký svislý tah, dole krátká nožka doprava; hranaté, slabě psané |
| 4. | `c` | totéž co ve třetí |

Kostra je ve všech čtyřech stejná: tah doprava nahoře a z jeho levého konce tah dolů. První čtvrtina se liší jen tím, že znak nemá spodní zakončení. **Znak `I` stojí v celém rukopisu jen jednou, tady, a je to v řadě, která se jinak opakuje čtyřikrát stejně (až na deváté místo, kde se tvar postupně mění). Někomu ujela ruka: je to tentýž znak napsaný poprvé nedotaženě, ne jiný znak a ne zvláštní písmeno.** Ani `c` ve druhé čtvrtině není stejné jako ve třetí a čtvrté, takže ten znak písař neměl v ruce; v běžném textu se skoro nepíše.

### Znak, který přepis vede jako `ch'`, je `sh`

Ve třetím prstenci stojí před slovem `kedar` osamocený znak, který přepis zapisuje `{ch'}`: „`ch` s čárkou navíc“, jeden neobvyklý znak. V celém rukopisu je takhle zapsaný jen tady. Čtu ho jako `sh` a tak je i v tabulce a na obrázcích.

![Zleva: znak z třetího prstence, samostatné sh z prvního prstence, slova shes, chedaiin a sher](images/teorie/f57v_sh_srovnani.jpg)

Zleva: ten znak, samostatné `sh` z prvního prstence, slovo `shes`, slovo `chedaiin` (začíná obyčejným `ch`), slovo `sher`. Stavba je stejná jako u `sh`: lavice a něco nad ní. Od obyčejného `ch` se liší jasně. Od `sh` jen provedením: místo plného háčku je nad lavicí krátká čárka, posunutá doprava, a lavice se nedotýká. Ta část prstence je celá psaná bledším inkoustem.

**Nikdo si nevymýšlí zvláštní znak, aby ho v celé knize napsal jednou. Ujela ruka, stejně jako u `I` v řadě.** Čtyři číslované znaky jsou jiný případ: každý stojí čtyřikrát a pokaždé na stejném místě řady, ty jsou schválně.

Vychází z toho jedna shoda: v obou textových prstencích pak stojí právě jedno osamocené `sh` jako značka. V prvním mezi slovy `rkedam` a `ofol`, ve třetím mezi `tchor` a `kedar`.

## Prstence 2 a 4: znaky

Druhý a čtvrtý prstenec (počítáno zvenku) jsou z jednotlivých znaků, ne ze slov. Druhý je jedna řada sedmnácti znaků napsaná čtyřikrát dokola. Čtvrtý, u středu, je jiný text: většinou jednotlivé znaky a ke konci pár slov.

### Druhý prstenec: řada sedmnácti

Řada stojí na kole čtyřikrát za sebou, tedy čtyři čtvrtiny po sedmnácti místech. Stačí ji napsat jednou:

| místo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| znak | `o` | `l` | `d` | `r` | `v` | `x` | `k` | `m` | `f` / `p` | `169v` ![znak 169](images/teorie/znak_169.jpg) | `t` | `r` | `170` ![znak 170](images/teorie/znak_170.jpg) | `171` ![znak 171](images/teorie/znak_171.jpg) | `y` | `c` | `172` ![znak 172](images/teorie/znak_172.jpg) |

Čísla 169, 170, 171 a 172 jsou znaky, pro které přepis nemá písmeno ([níž](#ctyri-znaky-ktere-jsou-v-celem-rukopisu-jen-tady)). Znak 169 stojí vždy těsně se znakem `v`.

**Čtyři opakování se liší na jediném místě:** na devátém je v první a druhé čtvrtině `f`, ve třetí a čtvrté `p`. Na šestnáctém má běžný přepis v první čtvrtině `I` a jinde `c`; čteme `c` všude ([proč](#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach), [zápis měření](ZNACKY.md#rada-neni-ctyrikrat-uplne-stejna)).

### Čtvrtý prstenec: celý text

Po směru hodinových ručiček, od začátku prstence, rozdělený na stejné čtvrtiny jako řada nad ním. Jednotlivé znaky tučně, slova obyčejně.

| čtvrtina | přepis po směru hodinových ručiček |
|---|---|
| 1. | **`v`** **`l`** **`r`** **`m`** `aiin` **`d`** **`170`** **`c`** **`f`** **`s`** **`y`** **`l`** |
| 2. | **`k`** **`x`** **`l`** **`r`** **`171`** `ar` **`o`** **`r`** **`a`** **`t`** **`l`** |
| 3. | **`s`** **`d`** **`y`** `dar` `teodar` `otodal` |
| 4. | `sheky` `oteeody` **`x`** **`s`** **`l`** **`o`** |

První polovina kruhu je skoro samý jednotlivý znak, ve třetí a čtvrté čtvrtině přechází do slov (`dar`, `teodar`, `otodal`, `sheky`, `oteeody`). Sedmnáct znaků řady se v něm neopakuje ani v pořadí, ani po čtvrtinách.

### Jak leží proti sobě

Oba prstence narovnané ze skenu do pásů, čtvrtina po čtvrtině. Nahoře je druhý prstenec s čísly míst řady, pod ním čtvrtý. Co stojí na kole na stejném úhlu, stojí tady nad sebou; svislé čárky vedou z mezer mezi znaky řady. Pod každým pásem je jeho čtení (znaky červeně, slova modře, číslované znaky fialově). Čtvrtý prstenec je blíž středu, a proto na obrázku roztažený víc než druhý. Sousední pásy se na krajích kousek překrývají.

**První čtvrtina**

![Prstence 2 a 4 narovnané, první čtvrtina](images/teorie/f57v_pasy_1.jpg)

**Druhá čtvrtina**

![Prstence 2 a 4 narovnané, druhá čtvrtina](images/teorie/f57v_pasy_2.jpg)

**Třetí čtvrtina**

![Prstence 2 a 4 narovnané, třetí čtvrtina](images/teorie/f57v_pasy_3.jpg)

**Čtvrtá čtvrtina**

![Prstence 2 a 4 narovnané, čtvrtá čtvrtina](images/teorie/f57v_pasy_4.jpg)

Co je na pásech vidět: znaky čtvrtého prstence nestojí pod znaky řady pravidelně. Někde je znak přímo pod znakem, jinde pod mezerou, a slova zabírají šířku dvou až čtyř míst řady (`aiin` pod místy 7 a 8, `teodar` pod 10 až 12, `oteeody` pod 9 až 11). Jeden znak čtvrtého prstence tedy neodpovídá jednomu místu řady.

## Prstence 1 a 3: rewrite rules

**Moje teorie:** první a třetí prstenec jsou jedna a tatáž věc. Nejsou součást šifrování, je to sada rewrite rules, která se nevešla do jednoho prstence, tak přidali další. Možná mají i geometrické uplatnění, možná ne. A to jediné nenápadné slovo mimo kruh, `dairal`, je začátek.

Plný přepis obou prstenců, rozdělený na stejné čtvrtiny jako řada znaků. Jednotlivé znaky (značky) jsou tučně, slova obyčejně. Tučně jsou i `vs` a `ar` na začátku prvního prstence a `yf` a `vo` ve třetím: čtu je jako značky, ne jako slova. Začátek prvního prstence čtu `sa` a pak dvě značky `l` a `y`; přepis tam má `sal,y`. Na skenu jsou u sebe jen `s` a `a` (mezera 7 bodů), kdežto mezi `a` a `l` je 17 bodů a mezi `l` a `y` 20, tedy `l` stojí od obou sousedů stejně daleko. A `dydas` a `saiin` v prvním prstenci čtu každé jako jedno slovo; přepis je dělí nejistou mezerou (`dy,das` a `s,aiin`). Na skenu je mezi `dy` a `das` 0,75°, kdežto kolem nich 1,8° a 2,25°; mezi `s` a `aiin` jen 0,15°, tedy jsou psané u sebe. `saiin` stojí i ve sloupci slov na f66r.

### Začátek, vně kruhu

`dairal`

### Prstenec 1 (vnější)

| čtvrtina | přepis po směru hodinových ručiček |
|---|---|
| 1. | **`v`** `sa` **`l`** **`y`** `soeos` **`vs`** **`ar`** `okees` **`o`** **`d`** `soefchees` **`l`** **`g`** `sos` `okey` `defo` **`f`** **`o`** |
| 2. | `rkedam` **`sh`** `ofol` `sar` `ddal` `yty` **`s`** **`y`** `daiir` `otey` `dshdy` |
| 3. | `dkals` `oty` `pchchy` **`a`** **`r`** `opaiin` `dal` `karody` **`v`** **`r`** `okeey` `daram` |
| 4. | `qokar` `okal` `okal` **`d`** **`o`** **`l`** `shkeal` `dydas` **`o`** **`k`** `sher` `saiin` |

### Prstenec 3

| čtvrtina | přepis po směru hodinových ručiček |
|---|---|
| 1. | `daiin` `otey` `ofchey` `shes` **`o`** **`d`** `okeeod` **`l`** **`o`** `lkeeol` |
| 2. | `dkedar` **`yf`** `aros` **`s`** **`y`** `chedaiin` **`k`** `eeety` |
| 3. | **`x`** `deeodal` **`vo`** `tchor` **`sh`** `kedar` |
| 4. | `dal` **`172`** `daiin` `aiin` `otal` `daro` **`v`** |

### Co k tomu říká měření

Bez výkladu: `dairal` stojí na 317°, přímo nad prvními položkami prvního prstence, a tři vnitřní prstence mají na témže místě (299° až 309°) největší mezeru, tedy svůj začátek. Skupiny značek stojí před slovem vždy po dvou nebo třech (`o d`, `l g`, `f o`, `s y`, `a r`, `v r`, `d o l`, `o k` v prvním prstenci; `o d`, `l o`, `s y` ve třetím; [zápis](ZNACKY.md#jsou-dvojice-znacek-zamena-a-jsou-to-znaky-ze-zacatku-slov)), a dvakrát je za nimi slovo, které jimi začíná a končí: `o d okeeod`, `l o lkeeol`. Dvojice `o d` a `s y` stojí v obou prstencích. Jestli jsou prstence 1 a 3 jeden text psaný za sebou, změřeno není.

## Střed: čtyři postavy a osm nápisů

Uprostřed kola je růžice, kolem ní čtyři postavy a osm nápisů. Čtyři jdou obloukem kolem postav, čtyři vedou paprskem od růžice ven. Na obrázku skenu s latinkou jsou modře vedle svého místa.

| nápis | jak je psaný | kde (hodiny) |
|---|---|---|
| `otodaram` | obloukem kolem postavy | 2 |
| `oparairdly` | obloukem kolem postavy | mezi 4 a 5 |
| `olkeedal` | obloukem kolem postavy | 7 |
| `otardaly` | obloukem kolem postavy | mezi 9 a 10 |
| `aralarar` | paprskem od středu ven | 2 |
| `okeely` | paprskem od středu ven | mezi 4 a 5 |
| `ocfhor okear` | paprskem od středu ven | mezi 7 a 8 |
| `arkaldy` | paprskem od středu ven | 11 |

Dva z nich mají v přepisu nejisté čtení: `otodaram` může končit na `g` místo `m` a `arkaldy` může být `arkoldy`. `aralarar` má přepis jako `ara?arar`, s jedním nečitelným znakem. Na skenu je ten čtvrtý znak celý; čtu ho jako `l`. Podle stavby slov tam `l` sedí: po `ar` píše tohle písmo `al` dvakrát častěji než další `ar` (`aral` je v knize dvacetkrát, `arar` devětkrát). Nápis je tedy `aral` a `arar` za sebou. Slova ze středu se v prstencích neopakují. Střed čtu jako obrázek slova „transpozice“ ([Jak čtu list s kolem](remotefox_teorie.md#jak-ctu-list-s-kolem)).

## Čtyři znaky, které jsou v celém rukopisu jen tady

Čtyři místa řady sedmnácti (desáté, třinácté, čtrnácté a sedmnácté) nejsou písmena běžného textu. Přepis pro ně nemá písmeno a vede je pod číslem. Na obrázcích nahoře jsou fialově.

| znak | číslo v přepisu | kolikrát v celém rukopisu | kde |
|---|---|---|---|
| ![znak 169](images/teorie/znak_169.jpg) | 169 | 5 | f57v 4×, f66r 1× |
| ![znak 170](images/teorie/znak_170.jpg) | 170 | 5 | f57v 5× |
| ![znak 171](images/teorie/znak_171.jpg) | 171 | 5 | f57v 5× |
| ![znak 172](images/teorie/znak_172.jpg) | 172 | 6 | f57v 5×, f66r 1× |

f57v je tenhle list s kolem, f66r je sloupec jednotlivých značek na druhém listu téhož archu. Znak 169 stojí v řadě vždy těsně se znakem `v` (v přepisu `169v`). **V běžném textu knihy tyhle čtyři znaky nestojí ani jednou:** jsou jen v řadě na kole (každý čtyřikrát, v každé čtvrtině na stejném místě), jednou navíc ve vnitřních prstencích kola (170 a 171 ve čtvrtém, 172 ve třetím), a dva z nich ještě jednou ve sloupci na f66r.

**Moje teorie:** možná to nejsou znaky abecedy, ale oddělovače, nebo zvláštní značky s pokyny, co s kolem dělat. Do textu se nepíšou, protože nejsou jeho součástí; jsou součástí pomůcky.

Co se k tomu dá říct z poloh, bez výkladu: v řadě nestojí pravidelně (místa 10, 13, 14 a 17), takže ji na stejně dlouhé úseky nedělí. Sedmnácté místo, znak 172, je poslední znak řady před tím, než začne další opakování; jako oddělovač čtvrtin by se choval právě on. Čtvrtý prstenec je v první polovině kruhu skoro samý jednotlivý znak, ve třetí a čtvrté čtvrtině přechází do slov (`dar`, `teodar`, `otodal`, `sheky`, `oteeody`).

## List naproti kolu: f66r

![List f66r, druhá půlka archu s kolem](images/teorie/f66r_sken.jpg)

Úplně vlevo sloupec slov, vedle něj sloupec jednotlivých znaků (jeden před každým řádkem), vpravo běžný text.

**List, který je s kolem z jednoho kusu pergamenu, má po okraji sloupec jednotlivých znaků, a ten sloupec používá znaky z kola, včetně dvou, které jinak v celé knize nejsou.**

### Co na něm stojí

1. Kolo je na listu f57. Ten list je jedna půlka přeloženého archu. Druhá půlka téhož archu je list f66.
2. Na f66 je po levém okraji napsaný sloupec 34 samostatných znaků, jeden pod druhým. Žádná slova, jen znaky: `y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d`. 27 z nich jsou znaky řady sedmnácti z kola.
3. Dva z těch znaků jsou znaky 169 a 172, tedy dva z těch čtyř, které jinak v celém rukopisu nikde nejsou. Mimo kolo existují jen tady.
4. A nestojí tam náhodně. Nad 169 stojí `f` a nad 172 stojí `c`, přesně jako v řadě na kole, kde je pořadí `… f 169 …` (deváté a desáté místo) a `… c 172` (šestnácté a sedmnácté). Kdo psal ten sloupec, měl řadu z kola před sebou nebo v hlavě. K oběma místům mají poznámku „srovnej f57v“ už autoři přepisu.
5. Vedle sloupce znaků je na f66 ještě sloupec patnácti slov: `rary`, `rals`, `qor`, `dary`, `ykeol`, `saly`, `salf`, `fary`, `qotesy`, `ykaly`, `doly`, `saiin`, `qokal`, `qolsa`, `raral`. Šesté z nich je `saly`. Na začátku vnějšího prstence kola stojí tytéž čtyři znaky, `s a l y`; přepis je tam dělí `sal,y` a já je podle mezer na skenu čtu `sa l y`. V celém rukopisu je `saly` čtyřikrát; `salf` hned pod ním je v knize jen tady.
6. V textu na f66 stojí i `dairal`, to osamělé slovo vně kola. V celé knize je jen pětkrát.

Ty dva listy k sobě tedy patří nejen pergamenem, ale i obsahem: f66 vypadá jako místo, kde se znaky z kola používají.

### Co není ověřené

Je to první čtení přepisu, nic z toho není změřené proti náhodě a sken jsem znak po znaku neprocházela. Podle hlavičky přepisu psala stranu s kolem ruka 1 a celý list f66 ruka 5; i to je jen z přepisu. Rozbor dopodrobna je v plánu ([Co dál](TODO.md), bod 11).

## Hypotézy k ověření

Seznam věcí, které si RemoteFox o kole myslí a které zatím nikdo nezměřil. Každá má u sebe, čím by se dala ověřit. Co se ověří, odsud zmizí a zapíše se k příslušnému oddílu výš.

| č. | hypotéza | čím by se dala ověřit | stav |
|---|---|---|---|
| 1 | **Prstence 1 a 3 jsou jeden text a čte se nejdřív třetí, potom první.** Do třetího se nevešel, tak pokračuje ve vnějším. | Šev mezi koncem třetího a začátkem prvního je jediné místo, z toho se rozhodnout nedá. Zbývá obsah: jestli se skupiny značek v prvním prstenci vztahují ke slovům třetího a naopak, a jestli se dvojice, které stojí v obou (`o d`, `s y`), v prvním chovají jako pokračování. | neměřeno |
| 2 | **`dairal` vně kruhu znamená něco jako „start“.** | Kde stojí zbylé čtyři výskyty slova `dairal` v rukopisu: jestli na začátku řádku, odstavce nebo stránky častěji, než by vyšlo náhodou. Na f66r stojí v textu, ne ve sloupcích. | neměřeno |
| 3 | **Text prstenců 1 a 3 se možná čte zprava doleva.** | Slova obou prstenců rozložit na začátek, jádro a koncovku jednou popředu a jednou pozpátku a porovnat, kolik jich dá platný tvar. A totéž u skupin značek: jestli pozpátku sedí na sousední slova líp než popředu. | neměřeno |
| 4 | **První čtvrtina třetího prstence je zápis rewrite rule se dvěma příklady:** `o d` `okeeod` a `l o` `lkeeol`, tedy `o` + `kee` + `od` a `l` + `kee` + `ol`. | Projít všechny skupiny značek v obou prstencích a spočítat, kolikrát značky sedí na kraje slova za nimi; proti tomu tytéž značky rozházené mezi slova náhodně. Zatím známo: sedí to právě u těchhle dvou. Otevřené: `o d` jsou poslední dva znaky slova `okeeod` v tom pořadí, jak stojí, kdežto `l o` jsou poslední dva znaky slova `lkeeol` obráceně. | neměřeno, návrh rámečku čeká na schválení |
| 5 | **Prstence 1 a 3 jsou návod, jak se staví šev,** tedy jak poslední znak slova určí začátek dalšího. | Dvojice značek vzít jako dvojici „poslední znak, první znak“ a podívat se do tabulky švu z textu rukopisu, jestli jsou to dvojice, které text u sebe má nápadně často nebo nápadně zřídka. Částečně zkoušeno jinou cestou ([zápis](ZNACKY.md#jsou-dvojice-znacek-zamena-a-jsou-to-znaky-ze-zacatku-slov)). | neměřeno v téhle podobě |

### Poznámka k hypotézám 3 a 4: jeden příklad sedí popředu, druhý pozpátku

Obě dvojice značek ve třetím prstenci jsou z posledních dvou znaků slova, které za nimi stojí. Jenže každá v jiném směru:

| značky | slovo | poslední dva znaky slova | jak značky sedí |
|---|---|---|---|
| `o d` | `okeeod` | `od` | v pořadí, jak stojí |
| `l o` | `lkeeol` | `ol` | obráceně |

Kdyby se prstenec četl celý zprava doleva, otočily by se obě dvojice a nesrovnalost by zůstala, jen by se prohodila. Směr čtení ji tedy sám nevysvětlí.

Co s tím jde udělat, zatím bez měření:

- **Značky nejsou konec slova, ale jeho kraje.** První značka je první znak slova (`o` v `okeeod`, `l` v `lkeeol`), druhá je znak z konce. Pak sedí první značka u obou stejně a liší se jen to, který znak konce druhá značka bere: poslední (`d`), nebo předposlední (`o`).
- **Jsou to dvě různá pravidla,** ne dva příklady jednoho.
- **Je to náhoda dvou míst.** Dvě slova na rozhodnutí nestačí; proto je u čtvrté hypotézy test přes všechny skupiny značek v obou prstencích.
