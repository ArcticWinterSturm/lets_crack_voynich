# Co dělá znak před řádkem se slovy řádku: f66r a f49v (8. 10. 2026)

**Výsledek: slabé. Tabulka „znak → co se stane“ z těch dvou listů nevychází.** Ze 147 měr vyšlo pod 5 % dvanáct (náhodou by jich bylo asi 7,4) a pod 1 % jedna (náhodou asi 1,5); nejvzácnější výsledek má 0,96 % a po vynásobení počtem měr z něj nezbyde nic. Kontrola říká, co to znamená: pravidlo, které by u znaku se čtyřmi řádky měnilo koncovku všech slov, by postup našel v 97 až 100 % běhů, znak přidaný před čtvrtinu slov ve 100 %; pravidlo u znaku s jedním řádkem nenajde nikdy. Teorie 1 („znak z kola říká, co se v řádcích vedle slova nepíše“) má stopu ve správném směru (16 slov proti 27,7), ale jen na 3,7 %.

Teorie 1 pracovní stránky `remotefox_analyza_spojeni_dokumentu.md`. Skript `scripts/archive/analysis/f66r_line_parts.py`, výpis `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run.txt`; první běh s chybou v jedné míře je `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run_first.txt`. Čísla jsou opsaná z výpisu. Běh trvá 2 min 50 s, když stroj nedělá nic jiného. Bez recenze.

## Co je co

- **f66r:** 32 řádků, u každého jeden znak sloupce (párování podle výšky z `f66r_figure.transcript`); dva znaky sloupce řádek nemají (`o` mezi třetím a čtvrtým odstavcem, `t` u řádku 24) a vypadly. Znaky s víc řádky: `y`, `o`, `d`, `f` po čtyřech, `x` tři, `s` a `sh` po dvou; devět znaků má jeden řádek (`169`, `air`, `c`, `172`, `195`, `l`, `r`, `t`, `p`).
- **f49v:** 26 řádků, sloupec jak ho čte `column_f49v.py` (`f` = `p`, `@192` = `r`): `y` 5 řádků, `e` 4, `p`, `o`, `r`, `140` po třech, `k` dva, `s`, `164`, `d` po jednom.
- **Blok** (jen f66r): řádky, které vlastní slovo sloupce; jeho položka čtvrtého prstence podle I70.
- **Nula:** znaky rozdané znovu mezi řádky listu (5 000krát v textu, jak je psán, 1 000krát v ostatních podobách); u bloků položky rozdané znovu mezi bloky. Řádky zůstávají celé.
- **Podoby textu:** všech šest (`metrics.STACKS`), f66r navíc ve slovech přepisu řezaných jen na jistých mezerách (tak počítaly rychlé počty).
- Pravidlo jednoho znaku jde hledat jen u znaku s aspoň dvěma řádky, tedy u sedmi znaků na každém listu.

## Předpověď a jak dopadla

Zapsaná v docstringu před prvním během.

| předpověď | dopadla |
|---|---|
| žádná celá tabulka ani záměna není po vynásobení počtem měr vzácnější než 5 % | vyšla (nejmenší 7,5 %, záměny od 11 %) |
| rychlý počet „končí položkou prstence: 11 proti 23“ se při rozdání položek mezi bloky rozplyne nad 5 % | nevyšla: 16 proti 27,7, tolik nebo míň ve 3,7 % rozdání (oba konce 7,4 %); bez položky `y` 12 proti 17,4 (15,5 %) |
| slova začínající znakem svého řádku zůstanou na f66r v přebytku, f49v to nezopakuje | zčásti: ve vlastním řádku přebytek není (15 proti 16,1); je v řádku pod znakem (25 proti 15,6; 3,4 %) a f49v tam má opak (0 proti 3,5; 1,7 %) |
| společné znaky neposouvají části na obou listech stejně | skoro: jádro 0,96 % a začátek 2,7 %, obojí táhne znak `s`, který má na f49v jeden řádek |
| kniha kandidáty z listů neukáže | vyšla (všechno do 2,3 rozptylu, a to největší jde opačným směrem než list) |
| kontrola: plná záměna u znaku se čtyřmi řádky je vidět skoro vždy, poloviční asi v polovině běhů, u znaku se dvěma řádky zřídka | první dvě vyšly (97 až 100 %; 74 %); třetí ne, plnou záměnu u znaku se dvěma řádky vidí f66r v 90 % běhů |

## Co vyšlo

### 1. Znak a části slov: celé tabulky

V kolika procentech rozdání vyjde tabulka „znak × hodnota části“ stejně nerovná nebo nerovnější (jak je psán; v závorce rozsah přes ostatní podoby):

| část | f66r | f49v |
|---|---|---|
| začátek | 89,7 % (81,4 až 95,7) | 42,4 % (9,2 až 30,1) |
| jádro | 78,5 % (53,4 až 89,6) | 33,9 % (15,5 až 67,1) |
| koncovka | 88,3 % (72,6 až 97,6) | 30,0 % (10,5 až 31,1) |
| první glyf | 78,9 % (82,5 až 96,0) | 45,5 % (23,1 až 36,8) |
| poslední glyf | 88,6 % (64,9 až 99,8) | 7,9 % (7,4 až 26,6) |
| glyf kdekoli ve slově | 99,9 % (99,7 až 100,0) | 11,8 % (6,5 až 8,0) |
| první glyf řádku | 32,5 % (31,0 až 76,3) | 28,7 % (13,4 až 14,8) |
| poslední glyf řádku | 24,2 % (23,5 až 29,0) | 7,5 % (1,0 až 1,4) |

- **Na f66r znak o žádné části slov neříká nic,** a tabulky jsou dokonce rovnější než náhoda (viz bod 7).
- **Na f49v vyčnívá poslední glyf řádku** (1 % v pěti podobách z šesti; viz bod 6).

### 2. Tabulka „znak → co chybí a co přebývá“

Nejvzácnější úbytek a přebytek každého znaku (počet slov jeho řádků proti průměru rozdání; v závorce podíl rozdání s tolika nebo míň, u přebytku s tolika nebo víc). Text, jak je psán; 462 políček na f66r a 294 na f49v.

| list | znak | řádků | chybí | přebývá |
|---|---|---|---|---|
| f66r | `y` | 4 | koncovka `ol` 0 proti 2,7 (6,7 %) | glyf `f` kdekoli 5 proti 1,0 (4,6 %) |
| f66r | `o` | 4 | koncovka `dy` 0 proti 5,5 (0,40 %) | koncovka `ol` 6 proti 2,8 (5,4 %) |
| f66r | `d` | 4 | glyf `s` kdekoli 0 proti 1,5 (16,7 %) | glyf `y` kdekoli 25 proti 21,4 (24,7 %) |
| f66r | `f` | 4 | koncovka `r` 0 proti 1,9 (16,3 %) | koncovka `y` 11 proti 6,2 (4,2 %) |
| f66r | `x` | 3 | jádro `k` 0 proti 2,6 (9,3 %) | koncovka `edy` 7 proti 3,4 (5,1 %) |
| f66r | `s` | 2 | první glyf `sh` 0 proti 3,1 (3,5 %) | začátek `d` 9 proti 2,7 (4,6 %) |
| f66r | `sh` | 2 | glyf `sh` kdekoli 1 proti 4,1 (4,7 %) | první glyf `a` 3 proti 0,6 (2,9 %) |
| f49v | `y` | 5 | glyf `l` kdekoli 2 proti 5,8 (7,3 %) | bez jádra 10 proti 4,7 (1,2 %) |
| f49v | `e` | 4 | poslední glyf `o` 1 proti 3,2 (11,3 %) | jádro `ch` 8 proti 2,8 (1,6 %) |
| f49v | `p` | 3 | poslední glyf `n` 0 proti 3,1 (3,3 %) | glyf `sh` kdekoli 4 proti 1,9 (14,0 %) |
| f49v | `o` | 3 | první glyf `ch` 1 proti 6,5 (2,0 %) | první glyf `sh` 4 proti 1,2 (1,8 %) |
| f49v | `r` | 3 | glyf `a` kdekoli 1 proti 4,3 (6,7 %) | glyf `cth` kdekoli 4 proti 0,6 (0,14 %) |
| f49v | `140` | 3 | bez jádra 1 proti 2,9 (20,6 %) | glyf `i` kdekoli 3 proti 0,6 (11,4 %) |
| f49v | `k` | 2 | bez jádra 0 proti 1,9 (15,6 %) | první glyf `ch` 8 proti 4,3 (10,4 %) |

- **Tabulka existuje, ale není to pravidlo.** Mezi stovkami políček má stejně odlehlé nebo odlehlejší políčko někde v tabulce 32,4 % rozdání na f66r (ostatní podoby 28,9 až 79,6 %) a 15,6 % na f49v (14,8 až 29,5 %).
- **Nejsilnější políčko f66r:** u znaku `o` (řádky 2, 7, 24, 29) není ani jedno slovo s koncovkou `dy`, kde by jich bylo 5,5. Na f49v u `o` nic takového (tam chybí `ch` na začátku slova).
- **Stejný znak nedělá na obou listech totéž:** `y` má na f66r navíc `f` a `p` (dva z jeho čtyř řádků otvírají odstavec), na f49v slova bez jádra; `o` na f66r ztrácí `dy`, na f49v `ch`.

### 3. Nahrazuje se u znaku jedna hodnota jinou?

Největší záměna listu (hodnota, která u znaku nejvíc ubyla, a hodnota, která nejvíc přibyla; velikost je menší z obou rozdílů) a jak často ji rozdání dá stejně velkou nebo větší:

| list | část | u znaku | ubylo | přibylo | slov | stejně nebo víc (rozsah přes podoby) |
|---|---|---|---|---|---|---|
| f66r | začátek | `x` | `qo` | bez začátku | 3,0 | 89,6 % (59,6 až 94,9) |
| f66r | koncovka | `o` | `dy` | `ol` | 3,3 | 48,8 % (36,6 až 95,9) |
| f66r | první glyf | `s` | `sh` | `d` | 3,1 | 81,4 % (61,8 až 98,4) |
| f66r | poslední glyf | `o` | `y` | `l` | 2,5 | 86,7 % (64,3 až 84,0) |
| f49v | začátek | `o` | bez začátku | `qo` | 1,7 | 58,9 % (29,7 až 75,2) |
| f49v | koncovka | `y` | `ol` | bez koncovky | 2,6 | 31,0 % (20,8 až 63,7) |
| f49v | první glyf | `o` | `ch` | `sh` | 2,9 | 11,3 % (18,3 až 44,5) |
| f49v | poslední glyf | `e` | `o` | `l` | 2,2 | 50,0 % (27,9 až 72,3) |

- **Žádná záměna není větší, než dá náhoda.** Největší přesouvají dvě až tři slova.

### 4. Znak sám ve slovech řádku (přepočet rychlých počtů)

| co se počítá | f66r: pozorováno / rozdání (míň; víc) | f49v: pozorováno / rozdání (míň; víc) |
|---|---|---|
| slov, která znakem začínají, vlastní řádek | 15 / 16,1 (48,1 %; 61,9 %) | 6 / 3,6 (95,6 %; 11,3 %) |
| totéž, řádek nad znakem | 18 / 15,8 (74,6 %; 32,5 %) | 4 / 3,2 (80,0 %; 41,8 %) |
| totéž, řádek pod znakem | 25 / 15,6 (97,9 %; 3,4 %) | 0 / 3,5 (1,7 %; 100,0 %) |
| slov, která znakem končí, vlastní řádek | 18 / 25,2 (6,6 %; 96,0 %) | 11 / 11,7 (47,1 %; 66,1 %) |
| slov, která znak obsahují | 65 / 71,6 (18,5 %; 85,1 %) | 27 / 30,5 (23,8 %; 83,3 %) |
| řádků, kde znak vůbec není | 12 / 11,2 (82,0 %; 41,7 %) | 10 / 7,7 (95,0 %; 13,7 %) |
| řádků, jejichž první slovo znakem začíná | 2 / 2,2 | 1 / 0,9 |
| znak před prvním slovem řádku dá slovo knihy | 4 z 32 / 5,2 (32,4 %; 87,1 %) | 2 z 26 / 2,9 (36,7 %; 87,9 %) |

- **Rychlý počet „končí znakem svého řádku 16 proti 23“ sedí** (na jistých mezerách 16 proti 23,5), ale tak málo vyjde v 5,5 až 6,6 % rozdání; na f49v nic.
- **Rychlý počet „začínají znakem 10 % proti 5 %“ byl řádek pod znakem, ne řádek znaku:** 25 proti 15,6 (3,4 %). Na f49v je tam opak, žádné slovo proti 3,5. Dva listy, dva směry.
- **Znak není písmeno před prvním slovem řádku napsané stranou:** slovo knihy tak vznikne v 4 řádcích z 32 a 2 z 26, při rozdání znaků stejně.

### 5. Slovo sloupce a jeho položka čtvrtého prstence (teorie 1)

| co se počítá | pozorováno | při rozdání | tolik nebo míň | pořadí mezi posuny sloupce | rozsah „tolik nebo míň“ přes podoby |
|---|---|---|---|---|---|
| slov bloku, která končí položkou prstence | 16 | 27,7 | 3,7 % | 1. z 15 | 2,7 až 7,0 % |
| totéž bez položky `y` | 12 | 17,4 | 15,5 % | 1. z 15 | 15,0 až 22,4 % |
| slov, která položkou začínají | 6 | 8,9 | 27,4 % | 4. z 15 | 28,3 až 53,1 % |
| slov, která položku obsahují | 40 | 54,4 | 6,6 % | 2. z 15 | 5,4 až 7,3 % |
| slov se stejným začátkem jako slovo sloupce | 40 | 50,6 | 13,3 % | 2. z 15 | 3,8 až 16,6 % |
| slov se stejnou koncovkou | 28 | 34,2 | 12,6 % | 2. z 15 | 11,9 až 30,8 % |
| slov se stejným posledním glyfem | 72 | 86,6 | 4,3 % | 1. z 15 | 5,7 až 14,7 % |
| slov se stejným jádrem | 10 | 7,6 | 81,5 % | 11. z 15 | |
| slov se stejným prvním glyfem | 24 | 20,8 | 76,7 % | 11. z 15 | |
| slov v rámu (začíná položkou, končí znakem řádku, nebo obráceně) | 1 | 2,2 | 36,7 % | | |

- **Stopa teorie 1 drží směr:** slov, která končí položkou prstence svého bloku, je 16 tam, kde rozdání položek dá 27,7 (na jistých mezerách 13 proti 24,7; rychlý počet měl 11 proti 23). Tak málo vyjde ve 3,7 % rozdání a ze všech patnácti posunů sloupce položek je skutečná poloha nejnižší.
- **Zčásti stojí na jedné položce:** `y` leží na bloku `saly` (řádky 13 a 14, krátký řádek a první řádek odstavce), kde končí na `y` 4 slova z 18. Bez `y` je to 12 proti 17,4 (15,5 %).
- **Konce slov a slovo sloupce jdou proti sobě obecněji:** slova bloku mají řidčeji stejný poslední glyf (72 proti 86,6), stejnou koncovku i stejný začátek jako slovo sloupce. Jsou to míry, které se překrývají (sedm slov sloupce končí na `y`), ne čtyři nezávislé nálezy.
- **Kontrola:** pravidlo „slovo, které končí položkou svého bloku, se píše bez ní“ uvidí míra ve 31 % běhů, když platí ve čtvrtině slov, v 70 % v polovině, ve 100 % ve všech; bez pravidla ve 4 %. Úbytek 16 proti 27,7 odpovídá pravidlu ve čtvrtině až polovině slov, nebo náhodě jedné z pětadvaceti.

Po blocích (jak je psán; v závorce jisté mezery):

| slovo sloupce | položka | slov v bloku | končí položkou | kdyby tu ležela jiná položka (průměr) |
|---|---|---|---|---|
| `rary` | `r` | 18 (18) | 2 (2) | 1,5 (1,5) |
| `sals` | `l` | 21 (18) | 2 (1) | 1,7 (1,5) |
| `qor` | `x` | 19 (19) | 0 (0) | 1,4 (1,4) |
| `dary` | `k` | 18 (18) | 0 (0) | 1,7 (1,7) |
| `ykeol` | `l` | 30 (24) | 3 (2) | 2,7 (2,2) |
| `saly` | `y` | 18 (16) | 4 (4) | 1,8 (1,7) |
| `salf` | `s` | 21 (19) | 0 (0) | 2,2 (1,9) |
| `fary` | `f` | 7 (4) | 0 (0) | 0,9 (0,3) |
| `qotesy` | `c` | 30 (27) | 0 (0) | 3,1 (2,8) |
| `ykaly` | `170` | 21 (21) | 0 (0) | 2,3 (2,3) |
| `doly` | `d` | 10 (8) | 1 (0) | 0,8 (0,5) |
| `saiin` | `aiin` | 31 (25) | 2 (2) | 2,7 (2,1) |
| `qokal` | `m` | 19 (19) | 0 (0) | 1,9 (1,9) |
| `qolsa` | `r` | 26 (25) | 2 (2) | 2,7 (2,6) |
| `raral` | `l` | 5 (5) | 0 (0) | 0,4 (0,4) |

Pět položek (`x`, `k`, `c`, `170`, `m`) slovo ukončit nemůže a do počtu nepřispívá nikdy; počet nesou `r`, `l`, `y`, `s`, `f`, `d`, `aiin`.

### 6. f49v: znak a konec řádku

Vylezlo to z celé tabulky „poslední glyf řádku“ (7,5 % v textu, jak je psán; 1,0 až 1,4 % v ostatních pěti podobách) a z okrajů řádku vůči sousedům:

| co se počítá (f49v) | pozorováno | při rozdání | tolik nebo míň | tolik nebo víc |
|---|---|---|---|---|
| řádků, jejichž poslední slovo končí znakem řádku | 0 | 2,2 | 5,5 % | 100,0 % |
| řádků, jejichž poslední slovo končí znakem řádku pod sebou | 5 | 2,2 | 99,5 % | 2,9 % |

- **Řádky u `r` končí na `y` všechny tři** (`koddy`, `choky`, `chotchody`), **řádky u `y` na `y` nekončí nikdy** (pět řádků: `dam`, `chokag`, `qokg`, `s`, `daiin`), obě řádky u `k` končí na `n`.
- **Řádek nad znakem `y` končí na `y` ve čtyřech případech z pěti.** V řadě `p o r y e ɔ` stojí `y` hned za `r`, takže je to tatáž věc jako předchozí odrážka plus jeden řádek.
- **Co z toho jde poznat:** sloupec je pevná řada opakovaná třikrát, takže znak je totéž co místo v řadě a „tři řádky ze tří“ jsou tři opakování. Samo o sobě 3 až 4 %. Na f66r nic podobného (poslední glyf řádku 24,2 %; řádek nad znakem končí znakem 1 proti 2,3).

### 7. f66r: tabulky rovnější než náhoda

| co | pozorováno | při rozdání | tolik nebo míň | tolik nebo víc |
|---|---|---|---|---|
| celá tabulka „glyf kdekoli ve slově“ (G) | 287 | 365 | 0,08 % | 99,9 % |
| zvláštnost řádků: opakované znaky minus jednorázové | 7,0 | 0,0 | 97,7 % | 2,3 % |
| zvláštnost řádků znaku `y` | 34,9 | 22,3 | 99,1 % | 0,86 % |
| zvláštnost řádků znaku `s` | 40,6 | 22,3 | 99,1 % | 1,1 % |
| dvojic slov se stejným jádrem ve dvou řádcích téhož znaku | 50 | 79,4 | 1,3 % | 98,9 % |
| dvojic stejných slov ve dvou řádcích téhož znaku | 4 | 8,4 | 11,2 % | 95,0 % |

- **Na f66r jsou si řádky téhož znaku méně podobné než náhodné řádky.** Tabulka glyfů je rovnější než 99,9 % rozdání a ze všech 32 posunů sloupce je skutečná poloha nejrovnější. Totéž říkal rychlý počet v I71 (0,469 proti 0,494).
- **Dělá to rozmístění znaků, ne pravidlo ve slovech:** zvláštní řádky (první řádky odstavců, řádek `qokeeody qokeody qokeody`, řádek samých `daiin dal dol`) mají znaky, které se opakují (`y` řádky 1, 5, 14, 17; `s` řádky 3 a 19), a jednorázové znaky (`169`, `172`, `195`, `l`, `r`, `t`, `p`) stojí u běžných řádků dlouhého posledního odstavce.
- **Proti čtení „znak je stav šifry“:** stav by dělal řádky téhož znaku podobnější (stejné slovo předlohy by se psalo stejně jen u téhož znaku). Na f66r je to obráceně. Na f49v sdílejí řádky téhož znaku jádra víc (70 proti 42,8; 0,96 %), ale jen v textu, jak je psán, a očištěném (ostatní podoby 6,1 až 20,0 %), a nese to jádro `ch` v posledním odstavci, kde se `y` a `e` opakují.
- Druhý konec tabulek jsem začala číst až po prvním běhu; je to pohled navíc, ne předpověď.

### 8. Dělají stejné znaky na obou listech totéž?

Společné znaky (řádků f66r / f49v): `d` 4 / 1, `o` 4 / 3, `p` 5 / 3 (`f` a `p` jako jeden), `r` 1 / 3, `s` 2 / 1, `y` 4 / 5.

| část | součet | stejně nebo víc (jak je psán) | ostatní podoby |
|---|---|---|---|
| začátek | 0,132 | 2,7 % | 2,1 až 15,8 % |
| jádro | 0,071 | 0,96 % | 0,40 až 2,9 % |
| koncovka | 0,010 | 41,3 % | 32,4 až 58,5 % |
| první glyf | 0,083 | 9,1 % | 3,2 až 10,8 % |
| poslední glyf | 0,075 | 10,2 % | 10,2 až 22,1 % |
| první glyf řádku | 0,101 | 31,1 % | 60,2 až 60,6 % |
| poslední glyf řádku | 0,284 | 21,6 % | 22,5 až 25,9 % |

- **Nejvzácnější výsledek celé práce je tady (jádro, 0,96 %), a stojí na jednom řádku.** Táhne ho znak `s`: na f66r má 9 slov z 22 začátek `d` (41 % proti 14 % na listu) a 7 bez jádra, na f49v 2 slova ze 4. Jsou to řádky plné `daiin`, `dal`, `dol`: f66r řádek 19 (`sair,ol daiin daiin dal dol cheody dair,aly dairal dolarshy,dor`) a jediný řádek `s` na f49v (`qoteees cheo daiin,dol`).
- **Kontrola:** stejná záměna zasazená pod `y` na obou listech je touhle mírou vidět v 76 % běhů, když platí ve všech slovech, a v 19 až 22 %, když v polovině. Míra mezi listy tedy vidí jen plné pravidlo.

### 9. Kandidáti na řádcích knihy

V knize je „znakem“ první glyf řádku (řádky odstavců mimo oba listy, ne první řádek odstavce, první slovo se nepočítá), nula jsou první glyfy rozdané znovu mezi řádky stránky. Odchylka v rozptylech rozdání, šest podob textu (jak je psán / očištěný / opatrný řez / volný řez / samostatná slova / bucket):

| odkud | znak | co | na listu | ruce 2 a 3 | ruka 1 | kdyby hodnoty bylo o čtvrtinu míň (víc) |
|---|---|---|---|---|---|---|
| f66r | `o` | koncovka `dy` | 0 proti 5,5 | 0,7 / 0,8 / 0,9 / 0,8 / 0,7 / 0,9 | −0,1 / −0,1 / −0,5 / −0,5 / 0,0 / 0,0 | −3,1 / −2,5 |
| f66r | `o` | poslední glyf `y` | 11 proti 19,5 | 1,7 / 1,7 / 1,6 / 1,7 / 1,6 / 1,6 | −0,3 / −0,6 / −0,4 / −0,6 / −0,3 / −0,3 | −10,5 / −7,3 |
| f66r | `sh` | první glyf `a` | 3 proti 0,6 | 0,8 / 0,6 / 0,3 / 0,4 / 0,1 / −0,3 | −0,2 / −0,3 / 0,3 / −0,2 / 0,1 / 0,6 | 2,7 / −0,2 |
| f66r | `s` | první glyf `sh` | 0 proti 3,1 | 2,3 / 2,1 / 1,7 / 1,7 / 1,9 / 0,9 | 0,4 / 0,4 / 0,5 / 0,8 / 0,5 / 0,2 | −2,6 / −1,5 |
| f66r | `s` | začátek `d` | 9 proti 2,7 | −0,4 / −0,3 / −0,5 / 0,1 / −0,2 / 0,2 | −0,7 / −0,3 / −0,5 / −0,9 / −0,6 / −0,5 | 2,0 / 1,3 |
| f49v | `y` | bez jádra | 10 proti 4,7 | −0,7 / −0,7 / 1,5 / 1,2 / −0,1 / 0,4 | −0,8 / −0,9 / −0,7 / −0,4 / −0,7 / −0,9 | 6,1 / 6,3 |
| f49v | `o` | první glyf `sh` | 4 proti 1,2 | −1,2 / −0,9 / −1,0 / −0,8 / −1,1 / −1,0 | 1,0 / 0,9 / 1,1 / 1,1 / 1,0 / 1,0 | 2,9 / 4,6 |
| f49v | `o` | první glyf `ch` | 1 proti 6,5 | 0,2 / 0,2 / 0,0 / −0,3 / 0,0 / −0,4 | 1,8 / 1,5 / 1,1 / 1,0 / 1,3 / 1,3 | −5,8 / −5,2 |
| f49v | `p` | poslední glyf `n` | 0 proti 3,1 | −1,2 / −1,0 / −1,1 / −0,8 / −1,0 / −1,0 | 0,3 / 0,4 / 0,2 / 0,3 / 0,3 / 0,3 | −3,4 / 0,3 |
| f49v | `o` | poslední glyf `l` | 0 proti 3,1 | −0,5 / −0,6 / 0,0 / −0,2 / 0,2 / −1,5 | 0,0 / 0,1 / 0,2 / 0,0 / 0,2 / −0,4 | −4,6 / −5,5 |
| oba listy | `s` | začátek `d` | 9 z 22; 2 ze 4 | −0,2 / −0,2 / −0,3 / 0,1 / −0,4 / 0,1 | −0,6 / −0,4 / −0,6 / −1,0 / −0,3 / −0,5 | 2,9 / 3,6 |
| oba listy | `y` | řádek končí `s` | 2 ze 4; 1 z 5 | −1,0 / −1,1 / −1,1 / −1,0 / −1,0 / −1,2 | 1,6 / 1,2 / 1,0 / 1,2 / 1,3 / 1,2 | 0,9 / 3,8 |
| oba listy | `s` | bez začátku | 8 z 22; 1 ze 4 | −0,1 / −0,3 / −0,1 / −0,4 / −0,3 / −0,6 | 1,1 / 0,8 / 0,4 / 0,7 / −0,1 / 0,6 | −11,8 / −5,8 |
| oba listy | `y` | řádek končí `y` | 1 ze 4; 0 z 5 | 0,3 / 0,2 / 0,3 / 0,3 / 0,3 / 0,2 | −1,0 / −0,5 / −0,2 / −0,3 / −0,1 / −0,1 | −5,5 / −2,9 |

(Ve výpisu je patnáct řádků; `s` první glyf `d` je totéž co `s` začátek `d`.)

- **Kniha žádného kandidáta neukazuje.** Největší odchylka (řádky začínající `s` a slova na `sh`, 2,3) jde opačným směrem než list. Úbytek nebo přebytek o čtvrtinu by u většiny kandidátů dal 3 až 12 rozptylů.
- **Posuny listu proti posunům knihy jako celek:** 20 součtů, pod 5 % dva (f49v proti rukám 2 a 3, poslední glyf, 2,4 %; f66r proti rukám 2 a 3, první glyf, 3,6 %), ostatní 7,2 až 99,6 %. U f66r proti rukám 2 a 3 vychází „řádek končí“ naopak (99,6 %, tedy opačně než kniha); nesou to tři jednorázové znaky (`l`, `t`, `p`), ne pravidlo.
- **První glyf řádku ve slovech téhož řádku, v knize:** slova, která jím začínají, ruce 2 a 3 1 517 proti 1 511 (0,2 rozptylu), ruka 1 851 proti 807 (1,8; ostatní podoby 1,3 až 2,2). U ruky 1 je to táž slabá stopa, kterou znají I57 a I59, nic nového. V bucket podobě vychází výš (2,7 a 3,5), protože kus prvního slova se tam lepí k druhému; to je vlastnost té podoby, ne nález.

## Co test vidí a co ne (kontroly)

Znaky rozdané náhodně mezi řádky listu, zasazené pravidlo, tytéž míry; 100 běhů po 200 rozdáních. Podíl běhů, kde míra vyjde pod 5 %:

| co je zasazeno (f66r) | celá tabulka koncovek | záměna posledního glyfu | nejodlehlejší políčko | stejná slova u téhož znaku | začínají znakem | končí znakem |
|---|---|---|---|---|---|---|
| nic (znaky rozdané znovu) | 5 % | 7 % | 6 % | 2 % | 3 % | 4 % |
| nic (i slova rozdaná znovu mezi řádky) | 5 % | 7 % | 6 % | 3 % | 5 % | 1 % |
| u `y` (4 řádky) se `-y` píše `-l`, všechna slova | 85 % | 100 % | 100 % | 8 % | 7 % | 100 % |
| totéž, polovina slov | 26 % | 74 % | 10 % | 5 % | 3 % | 37 % |
| u `s` (2 řádky), všechna slova | 32 % | 90 % | 96 % | 6 % | 4 % | 0 % |
| totéž, polovina slov | 13 % | 10 % | 13 % | 5 % | 6 % | 5 % |
| u `air` (1 řádek), všechna slova | 9 % | 1 % | 2 % | 6 % | 5 % | 2 % |
| každý znak má vlastní tabulku koncovek, všechna slova | 100 % | 29 % | 8 % | 78 % | 3 % | 6 % |
| totéž, polovina slov | 45 % | 8 % | 8 % | 17 % | 2 % | 3 % |
| slovo bez začátku dostane znak řádku dopředu, polovina slov | 6 % | 5 % | 34 % | 4 % | 100 % | 2 % |
| totéž, čtvrtina slov | 4 % | 1 % | 12 % | 6 % | 100 % | 4 % |
| slovo, které znakem končí, se píše bez něj, všechna slova | 65 % | 91 % | 100 % | 17 % | 7 % | 100 % |
| totéž, polovina slov | 12 % | 36 % | 11 % | 3 % | 5 % | 63 % |

Na f49v totéž slaběji: plná záměna u `y` (5 řádků) 65 / 75 / 94 % (celá tabulka / záměna / políčko), poloviční 12 / 23 / 11 %; u znaku se dvěma řádky 23 / 4 / 16 %; vlastní tabulka koncovek 100 % a 60 %; znak před čtvrtinou slov 100 %; znak vynechaný na konci 100 % a 54 %; prázdné běhy 1 až 7 %.

Co z toho plyne pro oba listy:

- **Padá spolehlivě:** znak se přidává před slova řádku (i jen před čtvrtinu); znak se na konci slov řádku nepíše, ve všech slovech; u znaku se čtyřmi řádky se jedna koncovka píše jinou, ve všech slovech; každý znak má vlastní tabulku koncovek pro všechna slova.
- **Padá slabě:** totéž v polovině slov (26 až 74 % podle míry).
- **Otevřené, test nevidí:** cokoli u znaku s jedním řádkem (devět znaků z šestnácti na f66r, mezi nimi všechny číslované); pravidlo ve čtvrtině slov kromě přidaného znaku; pravidlo, které mění význam a tvary slov nechá; pravidlo, které se čte ze dvou znaků bloku dohromady.

**Mapa pro hypotézu se stavem:** stav = znak řádku; jednotka = slovo (jeho koncovka, začátek); test = celá tabulka části a sdílená slova. Stav, který přepisuje koncovky všech slov, by testy viděly v 100 % a 78 až 85 % běhů; na f66r je tabulka koncovek na 88,3 % a sdílení jde opačným směrem. Stav řádku, který hýbe koncovkami většiny slov, na f66r tedy není; stav, který tvary nechá, tenhle test nevidí.

## Chyby, které chytila kontrola

- **První běh:** míra „nejvzácnější políčko“ řadila pozorovanou tabulku mezi rozdání bez ní a rozdání mezi rozdání i se sebou; v bězích bez pravidla „viděla pravidlo“ v 65 % (f66r) a 38 % (f49v). Výpis `data/results/2026-10-08_f66r_line_parts/f66r_line_parts_run_first.txt`.
- **Druhý běh:** po srovnání pořadí míra neviděla nic ani tam, kde bylo pravidlo ve všech slovech (pořadí mezi 201 tabulkami se u stovek políček nasytí). Teď se měří vzdálenost počtu od průměru v rozptylech rozdání (po odmocnění); prázdné běhy 2 až 6 %, plné pravidlo u znaku se čtyřmi nebo pěti řádky 94 až 100 %.

## Kolik věcí jsem zkoušela

147 měr na textu, jak je psán (každá ještě v pěti až šesti dalších podobách, ty se nepočítají): 16 celých tabulek, 16 zvláštností řádků, 2 nejodlehlejší políčka, 8 záměn, 4 sdílená slova, 26 měr „znak sám“, 2 „znak před prvním slovem“, 10 měr bloků, 7 mezi listy, 20 posunů proti knize, 6 „první glyf v řádku knihy“, 30 kandidátů v knize. Pod 5 % dvanáct (čekáno 7,4), pod 1 % jedna (čekáno 1,5). Dvanáct nejvzácnějších:

| kde | míra | vzácnost |
|---|---|---|
| oba listy | stejný posun u společných znaků: jádro | 0,96 % |
| kniha, ruce 2 a 3 | kandidát z f66r: `s`, první glyf `sh` (opačný směr než list) | 1,0 % |
| f66r | zvláštnost řádků znaku `y` | 1,7 % |
| f49v | dvojic slov se stejným jádrem v řádcích téhož znaku | 1,9 % |
| f66r | zvláštnost řádků znaku `s` | 2,2 % |
| f49v | posun jako v knize (ruce 2 a 3): poslední glyf | 2,4 % |
| f66r | dvojic slov se stejným jádrem v řádcích téhož znaku (míň) | 2,5 % |
| oba listy | stejný posun u společných znaků: začátek | 2,7 % |
| f49v | slov, která znakem začínají, řádek pod znakem (míň) | 3,5 % |
| f66r | posun jako v knize (ruce 2 a 3): první glyf | 3,6 % |
| f66r | zvláštnost řádků: opakované znaky minus jednorázové | 4,6 % |
| f49v | zvláštnost řádků znaku `e` | 4,9 % |

Úbytek slov končících položkou prstence (teorie 1) je v tomhle počítání na 7,4 % (oba konce); 3,7 % platí pro směr, který teorie předpovídá. Míry se překrývají (pět z dvanácti je táž věc: opakované znaky f66r u zvláštních řádků), takže „12 místo 7,4“ není přebytek nálezů.

## Meze

- Dva listy, 32 a 26 řádků, 294 a 143 slov. Sedm znaků na listu má aspoň dva řádky, nejvýš pět.
- Na f49v je sloupec pevná řada opakovaná třikrát; rozdání znaků mezi řádky tam není úplně fér nula (znak je místo v řadě) a posun sloupce má jen 26 poloh.
- Na f66r stojí párování znaků a řádků 18 až 32 na výškách ze skenu (znaků je tam o jeden víc než řádků); jiné párování jsem nezkoušela.
- Slučování `f` = `p` a `@192` = `r` na f49v je převzaté z `column_f49v.py`; podle skenu (`rada_znacek.md`) jsou „dvojka“ a `r` dva tvary.
- Kandidáty do knihy vybírá text, jak je psán. V knize je „znak“ první glyf řádku, což je předpoklad, ne zjištění.
- Čtení druhého konce (tabulky rovnější než náhoda, „opačně než kniha“) je pohled po prvním běhu.
- Položky prstence: pět z patnácti slovo ukončit nemůže, takže míra bloků stojí na deseti blocích.
- Bez nezávislé recenze.

## Co bych zkoušela dál

1. **Teorii 1 na druhém čtení:** úbytek slov končících položkou prstence přepočítat pro sousední zarovnání sloupce slov s prstencem (I70 má jen jedno) a pro čtení `l` na 315° jako `x`; když stopa drží jen pro jedno zarovnání, je to totéž hledání jako I70 a násobí se jeho 388 pokusy.
2. **Znaky po dvojicích:** blok má dva až tři znaky; pravidlo může číst dvojici (jako `o d` → `okeeod` ve třetím prstenci). Zkusit slova bloku proti dvojici jeho znaků, s rozdáním skupin mezi bloky.
3. **f49v, konec řádku a místo v řadě:** jestli řádky na témž místě řady `p o r y e ɔ` končí stejně, jde změřit jen na třech opakováních; stálo by za to podívat se na skenu, jestli poslední slova řádků u `y` (`dam`, `chokag`, `qokg`, `s`) nejsou psaná jinak než zbytek řádku.
4. **Proč mají zvláštní řádky f66r opakované znaky:** `y` u dvou prvních řádků odstavce a u řádku se třemi `qokeody`; zkusit, jestli znak jde s polohou řádku v odstavci (první, poslední, vnitřní) líp než s jeho slovy.
