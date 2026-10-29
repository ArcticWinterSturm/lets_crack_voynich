# Je kolo na f57v abeceda nastavení?

**Výsledek jednou větou:** sada znaků na kole a sada znaků, které v knize stojí na okraji, se kryjí ve 21 druzích z 23 a náhoda ani volba prahů to nevysvětlí; že kolo vypisuje právě „nastavení“ a ne prostě „plná písmena“, z těchhle dat rozhodnout nejde, a čísla jsou o jeden znak na straně písmen.

**Síla:** shoda sad **platí**; výklad „abeceda nastavení“ je **otevřené**.

Hypotéza RemoteFox (6. 10. 2026) je doslova v `remotefox_analyza_kola_pokusy.md`, oddíl „Kolo jako abeceda nastavení“. Pozorování vzniklo po prohlédnutí dat a definice testu jsou z téhož dne, takže první otázka byla, kolik shody unese náhoda a kolik prahy. Definice sad jsem dostala předem a neměnila je; co jsem přidala navíc, je označeno.

## Co se měřilo

- **G, zásoba písma:** druhy glyfů s aspoň 100 výskyty v odstavcovém textu (slova bez šumu, nic se neslučuje, `ch`, `sh`, `ckh`, `i`, `ii`, `iii` jsou vlastní druhy). Vyšlo 23 druhů: `o e y a d ch l k r n q t sh ii i s p m cth ckh f cph iii`.
- **W, na kole:** druhy stojící jako jednotlivý znak ve 2. nebo 4. prstenci f57v, v průniku s G. Vyšlo 12: `o y a d l k r t s p m f`.
- **S, nastavení:** sjednocení čtyř sad. Před řádkem (aspoň 10krát): `y d t s p`. Před odstavcem (aspoň 10krát): `k t p f`. Začátek popisku (aspoň 5 % popisků a 1,5krát častěji než uvnitř řádků): `o y`. Konec slova (aspoň 1 % slov): `o y d l r n s m`. Sjednocení má 12 druhů: `o y d l k r n t s p m f`.
- **Míra T:** kolik druhů z G je zařazeno shodně (v obou sadách, nebo v žádné).
- **Nula:** místo W náhodná podmnožina G stejné velikosti. T závisí jen na tom, kolik druhů mají W a S společných, takže podíl podmnožin s T aspoň tak velkým je chvost hypergeometrického rozdělení a je spočítaný přesně. Druhá nula losuje podmnožinu znak po znaku bez vracení s pravděpodobností úměrnou četnosti znaku (200 000 losů; nejmenší hodnota, kterou může dát, je 0,0005 %).

## Hlavní číslo

**T = 21 z 23.** W má 12 druhů, S má 12 druhů, společných 11. Neshodují se dva: `a` je na kole a nastavením není, `n` je nastavením (končí jím 17,18 % slov) a na kole není.

- Přesná nula: **p = 0,0098 %** (133 podmnožin z 1 352 078).
- Nula podle četnosti: **p = 0,0035 %** (6 losů z 200 000, tedy řádově; přesněji to z tolika losů říct nejde).
- Kdyby kolo neslo prostě dvanáct nejčastějších znaků, vyšlo by T = 15 z 23 (přesná nula 15 %). Shodu tedy nedělá to, že časté znaky jsou všude: časté `e`, `ch` a `q` na kole nejsou a vzácné `p`, `m`, `f` na něm jsou.

## Tabulka po glyfech

Hvězdička znamená, že znak do sady patří. U popisků je první číslo podíl popisků začínajících znakem, druhé poměr k vnitřním slovům řádků. Sloupec „zvlášť“ je pátá sada (viz níž) a do S se nepočítá.

| glyf | výskytů | 2. prst. | 4. prst. | W | před řádkem | před odstavcem | začátek popisku | konec slova | zvlášť | S | shoda |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `o` | 22 076 | 4 | 2 | ano | 0 | 0 | 57,2 % ×2,65 * | 2,99 % * | 146 (0,66 %) | ano | ano |
| `e` | 17 905 | 0 | 0 | | 0 | 0 | 0,8 % ×2,46 | 0,24 % | 2 (0,01 %) | | ano |
| `y` | 15 852 | 4 | 2 | ano | 237 * | 0 | 7,5 % ×2,39 * | 41,28 % * | 258 (1,63 %) | ano | ano |
| `a` | 12 697 | 0 | 1 | ano | 0 | 0 | 6,2 % ×1,11 | 0,16 % | 6 (0,05 %) | | **ne** |
| `d` | 11 769 | 4 | 2 | ano | 214 * | 0 | 9,6 % ×1,27 | 1,58 % * | 46 (0,39 %) | ano | ano |
| `ch` | 10 005 | 0 | 0 | | 0 | 0 | 6,6 % ×0,35 | 0,05 % | 8 (0,08 %) | | ano |
| `l` | 9 421 | 4 | 5 | ano | 0 | 0 | 0,8 % ×0,21 | 15,78 % * | 165 (1,75 %) | ano | ano |
| `k` | 9 063 | 4 | 1 | ano | 0 | 34 * | 1,2 % ×0,30 | 0,22 % | 5 (0,06 %) | ano | ano |
| `r` | 6 480 | 8 | 3 | ano | 0 | 0 | 1,0 % ×1,06 | 15,06 % * | 139 (2,15 %) | ano | ano |
| `n` | 5 783 | 0 | 0 | | 0 | 0 | 0,0 % | 17,18 % * | 3 (0,05 %) | ano | **ne** |
| `q` | 5 307 | 0 | 0 | | 0 | 0 | 1,1 % ×0,06 | 0,00 % | 0 | | ano |
| `t` | 5 039 | 4 | 1 | ano | 157 * | 94 * | 0,8 % ×0,40 | 0,17 % | 7 (0,14 %) | ano | ano |
| `sh` | 4 212 | 0 | 0 | | 0 | 0 | 2,2 % ×0,21 | 0,04 % | 18 (0,43 %) | | ano |
| `ii` | 4 036 | 0 | 0 | | 0 | 0 | 0,0 % | 0,00 % | 0 | | ano |
| `i` | 2 309 | 0 | 0 | | 0 | 0 | 0,1 % | 0,02 % | 0 | | ano |
| `s` | 2 226 | 0 | 3 | ano | 156 * | 0 | 4,1 % ×3,11 | 2,41 % * | 310 (13,93 %) | ano | ano |
| `p` | 1 270 | 2 | 0 | ano | 37 * | 182 * | 0,1 % ×0,18 | 0,08 % | 2 (0,16 %) | ano | ano |
| `m` | 921 | 4 | 1 | ano | 0 | 0 | 0,0 % | 2,67 % * | 6 (0,65 %) | ano | ano |
| `cth` | 849 | 0 | 0 | | 0 | 0 | 0,2 % ×0,13 | 0,01 % | 3 (0,35 %) | | ano |
| `ckh` | 834 | 0 | 0 | | 0 | 0 | 0,0 % | 0,01 % | 0 | | ano |
| `f` | 339 | 2 | 1 | ano | 0 | 14 * | 0,2 % ×0,77 | 0,05 % | 1 (0,29 %) | ano | ano |
| `cph` | 185 | 0 | 0 | | 0 | 0 | 0,4 % ×1,01 | 0,00 % | 0 | | ano |
| `iii` | 168 | 0 | 0 | | 0 | 0 | 0,0 % | 0,00 % | 0 | | ano |

Čtyři věci, které tabulka ukazuje a hlavní číslo ne:

- **`a` stojí na kole jednou** (ve 4. prstenci) a nastavením není nikde. Když se za W vezmou jen druhy, které v prstencích 2 a 4 stojí aspoň dvakrát (varianta, kterou jsem přidala), `a` vypadne a T je 22 z 23 (p 0,0009 %).
- **`n` je nastavením jen koncem slova** a na kole jako jednotlivý znak není.
- **`m`, `l`, `r` jsou v S jen díky konci slova,** `k` a `f` jen díky začátku odstavce (`f` těsně: 14krát při prahu 10).
- **Devět z deseti „shod v žádné sadě“ jsou druhy, které shodu dávají skoro z konstrukce** (`ii`, `iii`, `i`, `ckh`, `cth`, `cph`, `ch`, `sh`, `e`): na okraj slova se nedostanou, protože jsou řetízky a slitky. Desátý je `q`. K tomu se vrací oddíl o zásobě a konkurenční vysvětlení.

## Citlivost na prahy

Mřížka 432 kombinací: zásoba od 50 / 100 / 200 / 500 výskytů, konec slova 0,25 / 0,5 / 1 / 2 %, před řádkem a odstavcem 5 / 10 / 30, popisky 3 / 5 / 10 % a poměr 1,25 / 1,5 / 2.

- **p pod 1 % ve 432 kombinacích ze 432, u obou nul.**
- **Nejhorší případ:** přesná nula 0,17 % a nula podle četnosti 0,16 %, obojí při zásobě od 200 výskytů, konci slova 0,25 %, prahu před řádkem a odstavcem 30 a popiscích 3 % s poměrem 1,25 (T = 18 z 21).
- T vyšlo 18 z 20 (108krát), 18 z 21 (36krát), 19 z 21 (72krát), 20 z 23 (36krát), 21 z 23 (72krát), 21 z 24 (36krát), 22 z 24 (72krát).
- Neshodují se pořád tytéž znaky: `a` a `n` ve všech 432 kombinacích, a ve 108 kombinacích s prahem 30 k nim přibude `f` (před odstavcem stojí jen 14krát).
- Po zásobách: od 50 výskytů (24 druhů) přesná nula 0,005 až 0,032 %; od 100 (23 druhů) 0,010 až 0,055 %; od 200 (21 druhů) 0,037 až 0,17 %; od 500 (20 druhů) 0,060 %.

Prahy tedy výsledek nenesou.

### Co ho nese: složení zásoby (přidala jsem)

Mřížka mění jen práh četnosti zásoby, ne to, co se počítá za druh. Sedm druhů z 23 jsou běhy a slitky (`ii`, `iii`, `ckh`, `cth`, `cph`, `ch`, `sh`), které se shodují „v žádné sadě“ a přesnou nulu tím zlevňují.

| zásoba | T | přesná nula | nula podle četnosti |
|---|---|---|---|
| hlavní (23 druhů) | 21 z 23 | 0,0098 % | 0,0035 % |
| bez `ii`, `iii` a vysokých znaků s lavicí (18 druhů) | 16 z 18 | 0,39 % | 0,0075 % |
| jen jednotlivé znaky přepisu, tedy i bez `ch` a `sh` (16 druhů) | 14 z 16 | **2,7 %** | 0,046 % |

Mezi šestnácti jednoduchými znaky je shoda 14 z 16 a přesná nula ji dá jednou ze sedmatřiceti. Nula podle četnosti zůstává malá, protože `e` a `q` jsou časté a na kole nejsou. Hlavní p 0,0098 % je tedy z větší části o tom, že řetízky a slitky nestojí ani na kole, ani na okraji; o jednoduchých znacích říká test mnohem míň.

## Bez jedné sady a každá sada zvlášť

| S | T | společných | přesná nula | podle četnosti |
|---|---|---|---|---|
| bez „před řádkem“ | 21 | 11 z 12 | 0,0098 % | 0,0035 % |
| bez „před odstavcem“ | 19 | 9 z 10 | 0,22 % | 0,37 % |
| bez „začátek popisku“ | 21 | 11 z 12 | 0,0098 % | 0,0035 % |
| bez „konec slova“ | 19 | 8 z 8 | 0,10 % | 0,021 % |
| jen „před řádkem“ | 16 | 5 z 5 | 2,4 % | 1,7 % |
| jen „před odstavcem“ | 15 | 4 z 4 | 5,6 % | 0,26 % |
| jen „začátek popisku“ | 13 | 2 z 2 | 26 % | 91 % |
| jen „konec slova“ | 17 | 7 z 8 | 1,9 % | 9,0 % |

- **Dvě sady jsou zbytečné:** „před řádkem“ a „začátek popisku“ nepřidávají do S žádný znak, který by tam nebyl z jiné sady. Popisky samy o kole neříkají nic (26 % a 91 %).
- **Shodu nesou „konec slova“ a „před odstavcem“ dohromady:** první dodá `l r m o`, druhá `k f`. Každá sama je slabá (1,9 až 5,6 % přesnou nulou), žádná sama by za nález nestála.
- Každá sada zvlášť je podmnožinou kola až na `n`. To je jádro pozorování a platí; pět „různých míst v knize“ z citace v `remotefox_analyza_kola_pokusy.md` jsou ale ve skutečnosti dvě nezávislé opory, ne pět.

## Pátá sada: znak stojící zvlášť (jen vedle)

Aspoň 20krát, nebo aspoň v 1 % svých výskytů: `o y d l r s`. Sama dá T = 17 z 23 (6 z 6 společných; přesná nula 0,92 %, podle četnosti 11 %). Přidaná ke čtyřem sadám nezmění nic (T = 21, p 0,0098 %), protože všech šest znaků už v S je. Tautologie se tedy nepotvrdila v silné podobě: `k`, `t`, `p`, `m`, `f`, `a` na kole zvlášť stojí a v textu zvlášť skoro ne.

## Varianty W

| W | druhů | T | přesná nula | jen na kole | jen v S |
|---|---|---|---|---|---|
| hlavní (prstence 2 a 4) | 12 | 21 | 0,0098 % | `a` | `n` |
| jen řada (2. prstenec) | 10 | 21 | 0,0058 % | | `n s` |
| jen 4. prstenec | 11 | 20 | 0,055 % | `a` | `n p` |
| s jednotlivými značkami 1. a 3. prstence | 12 | 21 | 0,0098 % | `a` | `n` |
| totéž, značka = jeden glyf (přibude `sh` a `ch'`) | 14 | 19 | 0,25 % | `a ch sh` | `n` |
| s glyfy `aiin` a `ar` ze 4. prstence | 14 | 21 | 0,0067 % | `a ii` | |
| jen druhy stojící v prstencích 2 a 4 aspoň dvakrát (přidala jsem) | 11 | 22 | 0,0009 % | | `n` |

- Řada sedmnácti sama je čistá podmnožina S (10 z 10), chybí jí `s` a `n`.
- **Proti hypotéze:** značky v 1. a 3. prstenci nepřidají nic jen proto, že definice „jednotlivý znak = text délky 1“ nevidí `sh` (1. prstenec, 19. kus) a `ch'` (3. prstenec, 23. kus). Oba jsou jeden glyf stojící samostatně mezi slovy. Když se počítají, kolo nese `ch` i `sh`, tedy právě znaky, o kterých hypotéza říká, že na kole nejsou; T klesne na 19 a p vzroste na 0,25 %. Věta „`ch` a `sh` na kole nejsou“ platí pro prstence znaků, ne pro list.
- Záplata z citace („kolo `n` má, jen jako celou koncovku `aiin`“) T nezvedne: `n` se srovná, ale přibude `ii`, které nastavením není (T zůstává 21).

## Záporné kontroly: jiné seznamy osamělých znaků

Za W dosazen jiný seznam znaků stojících samostatně; S a nula stejné. „Přesnost“ je, kolik znaků seznamu je v S.

| seznam | druhů v G | T | společných | přesná nula | podle četnosti | jen v seznamu | v S a v seznamu ne |
|---|---|---|---|---|---|---|---|
| **f57v, prstence 2 a 4** | 12 | 21 | 11 z 12 | 0,0098 % | 0,0035 % | `a` | `n` |
| (a) sloupec na f49v | 9 | 18 | 8 z 9 | 0,69 % | 0,86 % | `e` | `l n t m` |
| (b) sloupec na f66r | 10 | 19 | 9 z 10 | 0,22 % | 0,18 % | `sh` | `k n m` |
| (c) kruhové texty mimo f57v | 10 | 15 | 7 z 10 | 14 % | 26 % | `a ch sh` | `n t p m f` |
| (d) všechny popisky | 13 | 18 | 10 z 13 | 1,0 % | 1,1 % | `e q sh` | `n m` |
| (d′) popisky bez f49v, f66r a f57v (přidala jsem) | 9 | 16 | 7 z 9 | 6,0 % | 10 % | `e q` | `n t p m f` |
| slova o jednom glyfu v odstavcovém textu (přidala jsem) | 17 | 18 | 12 z 17 | 0,46 % | 0,30 % | `e a ch sh cth` | |

Seznamy (c), (d) a (d′) obsahují znaky, které se vyskytly jednou. S prahem „aspoň dvakrát“: f49v T 14 (19 %), f66r T 16 (4,5 %), kruhové texty T 16 (4,5 %), všechny popisky T 19 (0,28 %), popisky bez sloupců T 17 (0,92 %; šest znaků `s o y l d r`, všechny v S).

- **f57v má shodu nejlepší ze všech seznamů,** o dva až šest druhů, a jeho p je nejméně dvacetkrát menší.
- **Stejně dobrou shodu nedá jakýkoli seznam.** Osamělé znaky v kruhových textech a v obyčejných popiscích jsou `o y s r l d` a k nim po jednom až dvou `a`, `ch`, `sh`, `e`, `q`; vysoké znaky a `m` v nich nejsou (kromě jednoho `k` v každém z obou seznamů). Náhodě se nevymykají (14 % a 6 %).
- **Dva sloupce značek ale shodu dají taky** (f49v 0,69 %, f66r 0,22 %), s přesností 8 z 9 a 9 z 10, tedy stejnou jako kolo (11 z 12). Od kola se liší jen tím, že jsou kratší. Výjimečné tedy není f57v samo, ale tři listy se seznamy značek dohromady: jen ony nesou vysoké znaky `p f t k` jako samostatné znaky. Všechny tři byly vybrané jako „řady značek“ předem a f66r je s kolem na jednom archu, takže nezávislé kontroly to nejsou.
- **Oba sloupce nesou i znak, který podle hypotézy nastavením být nemá:** f49v čtyřikrát `e`, f66r dvakrát `sh`.

## Konkurenční vysvětlení: plná písmena proti tahům a slitkům

Konkurent říká: kolo vypisuje písmena, která se píšou jako celek, a mimo ně jsou tahy a slitky (`e`, `i`, `ii`, `iii`, `ch`, `sh`, `n`, vysoké znaky s lavicí), které stojí uvnitř slov z povahy písma. Shoda s okraji slov by pak byla vlastnost písma, ne pomůcky. Dělení jsem vzala ze zadání; plná písmena jsou `o y a d l k r q t s p m f`.

| srovnání | T | přesná nula |
|---|---|---|
| kolo proti nastavením (hypotéza) | 21 z 23 | 0,0098 % |
| kolo proti plným písmenům (konkurent) | **22 z 23** | 0,0010 % |
| nastavení proti plným písmenům | 20 z 23 | 0,059 % |

Obě dělení se liší jen ve třech znacích, a tam se rozhoduje:

- `a`: plné písmeno, nastavením není. Na kole **je** → pro konkurenta.
- `n`: tah s ocáskem, nastavením je. Na kole **není** → pro konkurenta.
- `q`: plné písmeno, nastavením není. Na kole **není** → pro hypotézu.

**Číslo, které mezi nimi rozhoduje,** je podmíněná shoda: říká jedno dělení o kole něco, co druhé neříká? Počítáno přesně (velikost kola se drží uvnitř obou půlek zásoby daných druhým dělením, jinak se losuje):

- nastavení navíc k písmenům: **p = 0,15**. Celá výhoda hypotézy je jeden znak, `q`.
- písmena navíc k nastavením: **p = 0,015**. Výhoda konkurenta jsou dva znaky, `a` a `n`.

Dělení na písmena a tahy je ale moje (a zadání) a u `a` jde napsat i obráceně: `a` je oblouček s čárkou. Když se `a` dá mezi tahy, vyjde to nastejno: kolo proti písmenům 21 z 23, obě podmíněná p 0,17, a liší se jen `n` (pro konkurenta) a `q` (pro hypotézu).

**Z těchhle dat to odlišit nejde.** Rozhodují dva až tři znaky a výsledek závisí na tom, kam se zařadí `a`. Co čísla říct unesou: nastavení nevysvětlují kolo líp než prosté „které znaky jsou celá písmena“, a v té podobě dělení, kterou dává zadání, ho vysvětlují o jeden znak hůř. Shoda kola s okraji slov je tedy stejně dobře vlastnost písma jako vlastnost pomůcky.

Co by rozhodlo, a tady to není:

- **`q`.** Je to jediný znak, kde má hypotéza navrch: celé písmeno, které stojí skoro vždy na začátku slova, a na kole chybí. Konkurent pro to důvod nemá, hypotéza ano (`q` „vzniká až uvnitř slova“, v `qo`). Jeden znak ale test neunese.
- **Vzácné znaky kola.** Ve 2. prstenci je 28 ze 68 jednotlivých znaků druhů mimo zásobu (`v`, `x`, `c`, `I` a čtyři znaky psané v přepisu `@169` až `@172`), ve 4. prstenci 6 z 28. V odstavcovém textu stojí `x` 22krát a `v` jednou. Kolo jako „abeceda nastavení“ by muselo vysvětlit, proč sedm ze sedmnácti míst řady nese nastavení, která kniha nikdy nepoužije; kolo jako „seznam písmen“ má stejnou potíž jen o málo menší. Test přes G tyhle znaky nevidí vůbec.
- **Chování, ne zařazení.** Hypotéza tvrdí víc než konkurent: že znak na okraji řídí, co následuje. To je I38, I42 a šev, ne tenhle test; tady se měří jen, kdo kde stojí.

## Meze

- **Zásoba je malá.** 23 druhů, z toho 12 a 12; shoda stojí na jedenácti společných znacích a rozdíl mezi výklady na dvou až třech.
- **Definice vznikly po pozorování.** Mřížka ukazuje, že prahy výsledek nenesou, ale volbu míst, která se počítají za „okraj“ (konec slova ano, začátek slova ne), neprověřuje. Kdyby se za okraj počítal i začátek slova, `q` by nastavením bylo a shoda by klesla (nepočítala jsem to).
- **Přesná nula bere všechny druhy jako stejně pravděpodobné.** Sedm složených druhů ji zlevňuje; mezi šestnácti jednoduchými znaky je p 2,7 %.
- **Nula podle četnosti má rozlišení 0,0005 %;** hodnoty pod setinu procenta jsou jednotky losů.
- **Čtyři sady nejsou nezávislé** (`y`, `d`, `s`, `t`, `p` jsou ve dvou až třech) a dvě z nich nepřidávají nic.
- **Záporné kontroly jsou krátké seznamy** (5 až 13 druhů) a dva z nich (f49v, f66r) jsou příbuzné kolu, ne cizí.
- **Přepis.** `f` a `p` jsou podle zadání dva druhy; jednotlivé znaky čtu z `data/f57v_prstence.tsv`, a ten slévá a dělí tvary jinak, než jak na skenu vypadají (viz `remotefox_analyza_kola_pokusy.md`, „Prstence se střídají“).

## Co je jinak než v zadání

- Definice G, W, S, T a obou nul jsou spočítané, jak byly zadané. Přesná nula není výčet podmnožin, ale hypergeometrický chvost; je to totéž číslo.
- Sloupec `letter` korpus plní jen u slov bez šumu v odstavcovém textu; počty před řádkem a odstavcem jsou tedy z nich.
- Navíc jsem přidala: užší zásoby, W s prahem „aspoň dvakrát“, variantu značek 1. a 3. prstence podle glyfů (kvůli `sh` a `ch'`), popisky bez tří listů se značkami, seznam slov o jednom glyfu z textu a u všech záporných kontrol práh „aspoň dvakrát“.
- Zasazená kontrola se známou odpovědí tu není: test je počítání nad 23 druhy a jeho sílu udává přesná nula.

**Soubory:** `scripts/archive/analysis/wheel_alphabet.py`, `data/results/2026-10-06_wheel_alphabet/wheel_alphabet_run.txt`

Pouští se z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/wheel_alphabet.py > wheel_alphabet_run.txt`
