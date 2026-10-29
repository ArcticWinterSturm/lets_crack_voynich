# Konec řádku: `m`, slova na `-ly` a `-ry` a ruka 1

*5. 10. 2026. Čtyři věci, které zbyly po testu úbytku (FAKTA A30): vrstva korpusu pro `m` na konci řádku, co jsou slova na `-ly` a `-ry`, proč u ruky 1 rodiny tvarů na konci řádku ubývá, a oprava pravidla konce řádku podle [recenze](recenze_2026-10-05_a.md). Skripty `scripts/archive/analysis/line_end_m.py`, `scripts/archive/analysis/line_end_y.py`, `scripts/archive/analysis/line_end_hand1.py`, `scripts/archive/analysis/line_unit.py end`, vrstva v `scripts/corpus.py`.*

> !! **Opraveno po nezávislé recenzi ([recenze](recenze_2026-10-06_b.md), nález 6).** Hlavní závěr stojí: záměna `m` za `r` nebo `l` z vah neplyne a vyloučená není. Dvě věci v oddílu 1 neplatí. Kontrola „zasazená záměna“ nic nezkouší: míra sčítá u každého kmene tvary na `-r`, `-l` a `-m` dohromady, takže záměna ten součet nezmění a číslo 47 ± 11 je tentýž zamíchaný text jako 48 ± 12. A věta „ruce 2 a 3 vypadají jako text, kde na konci řádku stojí jiná slova“ oporu nemá: stejně nerovné jsou na konci řádku i rodiny, které s `m` nesouvisejí (7,3 až 8,9 na kmen proti 10,3 u rodiny `-r`, `-l`, `-m`). U rukou 2 a 3 čísla záměně neodporují o nic víc než čemukoli jinému. Oprava je v oddílu 1 pod tabulkou; kontrola se zasazeným `y` v oddílu 4 má podle výpisu stejnou stavbu a nejspíš stejnou vadu, ověřené to není.

## Krátce

- **Že `m` na konci řádku stojí místo `r` nebo `l`, z vah nevyplývá.** Součet tvarů na `-r`, `-l`, `-m` je na konci řádku stejný jako uvnitř jen v celku a jen u běžných kmenů. Kmen po kmeni to neplatí: slov na `-ol` a `-or` je na konci řádku polovina až třetina, slov na `-al`, `-ar`, `-am` dvakrát tolik. Rovnost v A30 je souhra úbytku jedněch a přebytku druhých.
- **Které z `r` a `l` by `m` nahrazovalo, se uhodnout nedá.** Skrytý poslední znak u slov uvnitř řádků uhodnu z rodiny kmene v 58 % případů; kdo řekne vždy `r`, trefí 56 %.
- **Vrstva `ends` proto slovo jen označí.** Z 621 posledních slov na `-m` jich označí 381 a znak rozhodne u 15. Na slovníku se nezmění skoro nic (4 slova z 4 953).
- **Slova na `-ly` a `-ry` stojí tam, kde psaní končí, ať je důvod jakýkoli:** u pravého okraje (71 slov na tisíc), na konci odstavce (63) i před kresbou, která řádek přerušuje (52); jinde 8. Slova na `-m` stojí hlavně u okraje (172), na konci odstavce o polovinu míň (89) a před kresbou jen 27.
- **Jsou to celá slova, která rukopis píše i jinde, jen vzácně.** `oly` stojí na konci řádku 39krát a jinde 17krát, `daly` 13krát a 13krát. S délkou řádku ani se slovem před nimi nesouvisí.
- **U ruky 1 rodiny ubývá, protože ji tvoří slova na `-ol` a `-or`** (83 % rodiny uvnitř řádku). Ta se konci řádku vyhýbají u všech rukou; ruce 2 a 3 jich mají míň a úbytek jim vyrovnají slova na `-al`, `-ar`, `-am`.
- **Pravidlo konce řádku po opravě:** planých zásahů je 4,7 % (dřív 3,5 %), zásahů na posledním slově 17,7 % (dřív 15,7 %). Kontrola, která se konce učí znovu, je najde už při změně u 1,5 % řádků.

## Na co se ptám

Na konci řádku stojí víckrát slova, která končí na `m` (`am`, `dam`, `okam`), a slova, která končí na `y` po `l` nebo `r` (`oly`, `ary`, `daly`). Test z rána 5. 10. ([zápis](../archiv/EXPERIMENTY_do_2026-10-29.md#pridava-se-na-konci-radku-znak-nebo-tam-stoji-jina-slova)) řekl: slov z rodiny `okar`, `okal`, `okam` je na konci řádku stejně jako uvnitř (270 a 275 na tisíc slov), jen se v ní `-m` zvedne z 6 na 114. Z toho se četlo, že písař na konci řádku píše `m` místo `r` nebo `l`. U `y` váha neseděla, takže slova na `-ly` a `-ry` tam „stojí navíc“.

Zbyly čtyři otázky:

1. Jde `m` vrátit na `r` nebo `l` vrstvou korpusu? A dá se poznat, na které z nich?
2. Co jsou slova na `-ly` a `-ry`, když ne `ol` s přidaným `y`?
3. Proč u ruky 1 rodiny na konci řádku ubývá (232 proti 320)?
4. Recenze vytkla pravidlu konce řádku v `line_unit.py` špatnou referenci planých zásahů a kontrolu, která se nic neučí.

Pořadí níž je jiné, protože odpověď na první otázku začíná u toho, jestli záměna vůbec platí.

## 1. Stojí `m` místo `r` nebo `l`?

### Jak jsem měřila

Když se na konci řádku jen mění poslední znak, musí slov na `-ar` a `-al` ubýt o tolik, o kolik přibude slov na `-am`, a totéž zvlášť pro `-or`, `-ol`, `-om`. A musí to platit u každého kmene: `okar` a `okal` dohromady s `okam` musí vážit na konci řádku stejně jako uvnitř, a stejně tak `dar`, `dal`, `dam` nebo `chor`, `chol`, `chom`.

Počítala jsem slova na tisíc slov na posledním místě řádku a uvnitř, v očištěném korpusu se sloučenými variantami, na řádcích aspoň šesti slov, které nezačínají odstavec (stejně jako A30). Odchylka je proti slovům zamíchaným uvnitř řádku, stokrát.

### Podle konce slova

| konec slova | poslední slovo | předposlední | uvnitř | odchylka posledního |
|---|---|---|---|---|
| `-ar` | 52 | 87 | 68 | −3,3 |
| `-al` | 65 | 58 | 52 | +3,3 |
| `-am` | 135 | 14 | 5 | +49,7 |
| `-or` | 31 | 49 | 62 | −7,4 |
| `-ol` | 45 | 86 | 105 | −10,0 |
| `-om` | 25 | 2 | 2 | +15,9 |
| `a` a `r`, `l` nebo `m` | 252 | 158 | 125 | +20,1 |
| `o` a `r`, `l` nebo `m` | 101 | 137 | 169 | −9,6 |
| jakékoli `r`, `l`, `m` | 382 | 329 | 327 | +6,3 |

- **Slov na `-am` přibude 130 na tisíc, slov na `-ar` ubude 16 a slov na `-al` 12 přibude.** Slova na `-am` tedy nemají odkud vzniknout záměnou.
- **U `o` je to obráceně:** `-ol` a `-or` ztratí 92 na tisíc a `-om` získá 23.
- **Po rukou:** u rukou 2 a 3 ubude `-ar` o 33 (79 → 46 a 84 → 51), `-al` zůstane, `-am` přibude o 119 a 200. U ruky 1 na konci řádku přibývá i `-ar` (33 → 60) a `-al` (23 → 63).

Tabulka počítá všechna slova. A30 počítal jen rodiny běžných kmenů (tvar na `-r` nebo `-l` uvnitř řádků aspoň pětkrát); proto tam vyšlo 270 proti 275 a tady 382 proti 327. Rozdíl dělají slova jako `ram`, `oram`, `alam`, `olkam`, která běžný tvar na `-r` nebo `-l` nemají.

### Podle kmene

| kmen | tvary | na konci řádku na tisíc | před koncem na tisíc | na konci je jich / čekalo by se |
|---|---|---|---|---|
| `o` | `or`, `ol`, `om` | 19,5 | 36,7 | 49 / 92 |
| `cho` | `chor`, `chol`, `chom` | 3,2 | 30,2 | 8 / 76 |
| `cheo` | `cheor`, `cheol`, `cheom` | 6,4 | 14,8 | 16 / 37 |
| `a` | `ar`, `al`, `am` | 33,4 | 18,7 | 84 / 47 |
| `da` | `dar`, `dal`, `dam` | 38,2 | 14,6 | 96 / 37 |
| `oka` | `okar`, `okal`, `okam` | 24,3 | 19,3 | 61 / 48 |
| `qoka` | `qokar`, `qokal`, `qokam` | 16,3 | 15,9 | 41 / 40 |

Rodina `chor`, `chol`, `chom` má na konci řádku desetinu své váhy, rodina `dar`, `dal`, `dam` dva a půl násobek. U `da` je na konci řádku víckrát i samo `dar` (13,9 proti 8,1) a `dal` (11,5 proti 5,7). Sedí jen `qoka` a zhruba `oka`.

Jedním číslem: součet čtverců odchylek rodin od jejich váhy před koncem řádku (chí kvadrát přes kmeny, které se na konci čekají aspoň třikrát).

| text | všechny ruce | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|---|
| rukopis | 401 | 278 | 45 | 73 |
| slova zamíchaná uvnitř řádku | 48 ± 12 | 23 ± 7 | 19 ± 6 | 16 ± 7 |
| zamíchaný text se zasazenou záměnou (`r`, `l` → `m` u 37 až 54 % posledních slov) | 47 ± 11 | 23 ± 7 | 19 ± 7 | 15 ± 6 |
| zamíchaný text se zasazenými jinými slovy (12 až 24 % posledních slov nahrazeno skutečným posledním slovem na `-m`) | 157 ± 33 | 48 ± 16 | 62 ± 24 | 43 ± 15 |

- **Zasazená záměna** nechá číslo tam, kde je u zamíchaného textu. Není to ale výsledek, je to z konstrukce: míra sčítá u každého kmene tvary na `-r`, `-l` a `-m` dohromady a záměna `r` nebo `l` za `m` ten součet nezmění. Řádek „zasazená záměna“ je tentýž zamíchaný text spočítaný podruhé a jako kontrola nic neříká.
- **Rukopis** je od zasazené záměny, tedy od zamíchaného textu, 32,8 odchylky (ruka 1: 34,3, ruka 2: 3,7, ruka 3: 9,3). Rodiny tedy váhu po kmenech nedrží. To ale není zvláštnost rodin s `m`; viz základní hladina níž.
- **Od zasazených jiných slov** je rukopis u ruky 2 o −0,7 odchylky a u ruky 3 o +2,0. 5. 10. jsem z toho napsala, že ruce 2 a 3 vypadají jako text, kde na konci řádku stojí jiná slova. To neplatí: obě kontroly se sázejí do zamíchaného textu, který na konci řádku žádný jiný zvyk nemá, kdežto rukopis jich má hodně. U rukou 2 a 3 je nerovnost po kmenech (45 a 73) v mezích toho, co mají na konci řádku i rodiny bez `m`; mezi záměnou a jinými slovy tu čísla nerozhodují. Ruka 1 nesedí ani na jedno (od zasazených jiných slov 14,1 odchylky) a jako jediná má rodiny s `m` nad základní hladinou; mizí u ní navíc slova na `-ol` a `-or` (oddíl 5).

**Základní hladina (přepočet recenze).** Stejná míra, stejné řádky, jiné rodiny; v závorce nerovnost na jeden kmen.

| rodina | všechny ruce | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|---|
| `-r`, `-l`, `-m` (jako výš) | 401 přes 39 kmenů (10,3) | 278 přes 20 (13,9) | 45 přes 15 (3,0) | 73 přes 15 (4,9) |
| slova na `-y`, kmen bez `y` | 491 přes 55 (8,9) | 179 přes 20 (8,9) | 186 přes 27 (6,9) | 59 přes 17 (3,5) |
| slova na `-y`, `-n`, `-s`, `-d` | 604 přes 76 (8,0) | 238 přes 27 (8,8) | 216 přes 35 (6,2) | 124 přes 29 (4,3) |
| celá slova, která nekončí na `r`, `l`, `m` | 622 přes 85 (7,3) | 237 přes 30 (7,9) | 210 přes 37 (5,7) | 111 přes 29 (3,8) |

- **Na konci řádku se váhy rodin hýbou u všech druhů slov zhruba stejně,** sedmkrát až desetkrát víc než v zamíchaném textu. Nerovnost 401 je obecná vlastnost konce řádku, ne zvláštnost rodin s `m`.
- **U ruky 2 drží rodiny `-r`, `-l`, `-m` váhu líp než rodiny, které s `m` nemají nic společného** (3,0 proti 5,7 až 6,9 na kmen), u ruky 3 stejně (4,9 proti 3,5 až 4,3). Text se skutečnou záměnou a s běžnými zvyky konce řádku by u těchto rukou vyšel stejně.
- **Jen u ruky 1 jsou rodiny s `m` nad ostatními** (13,9 proti 7,9 až 8,9), a to kvůli čtyřem kmenům na `a` (174 ze 278).

### Co z toho plyne

> !! Věta z A30 „`m` na konci řádku stojí místo `r` nebo `l`“ z vah neplyne. Platí slabší: slov na `-m` je na konci řádku dvacetkrát víc než uvnitř a u běžných kmenů se rodina `-r`, `-l`, `-m` v celku váží stejně. Ta rovnost je součet dvou opačných posunů, ne zachování po kmenech.

Záměnu to nevylučuje. Kdyby konec řádku přitahoval slova na `a` s `r` nebo `l` jako taková (u ruky 1 jich tam opravdu je dvakrát víc) a písař by část z nich psal s `m`, vyšla by stejná čísla. Váhy mezi těmito dvěma čteními nerozhodnou, protože nevíme, kolik slov na `-ar` a `-al` by na konci řádku stálo bez `m`.

## 2. Dá se uhodnout, jestli `m` stojí za `r`, nebo za `l`?

U slov uvnitř řádků (bez posledních dvou) jsem skryla poslední znak všem slovům na `-r` a `-l` a hádala ho z ostatních slov. Je jich 8 389 (4 096 na `-r`, 4 293 na `-l`). Druhý sloupec váží slova tak, aby kmeny byly zastoupené jako u posledních slov na `-m` (hodně `a`, `da`, `ota`, `oka`); to je ta přesnost, o kterou u vrstvy jde. Jedna odchylka podílu je 0,5 bodu a ve váženém sloupci 1,3 bodu.

| z čeho hádám | správně | váženo kmeny koncových `m` |
|---|---|---|
| vždy častější znak (`l`) | 51,2 % | 44,3 % |
| vždy `r` | 48,8 % | 55,7 % |
| častější znak ruky | 52,7 % | 49,5 % |
| častější znak na stránce | 58,9 % | 57,0 % |
| rodina kmene (`okar` je častější než `okal`?) | 61,9 % | 58,4 % |
| rodina kmene na stránce | 61,7 % | 58,2 % |
| součet: kmen, stránka, poslední znak slova před ním | 63,8 % | 60,2 % |

Nejlepší odhad je 4 až 5 bodů nad tím, kdo říká pořád totéž. Kmen nese `r` i `l` skoro stejně často (`dar` 207krát a `dal` 135krát, `okar` 109krát a `okal` 99krát), takže znak není věc kmene.

Jistota se dá koupit jen za cenu pokrytí:

| rodina rozhodne, když je častější tvar aspoň pětkrát a | rozhodne slov | z nich správně |
|---|---|---|
| dvakrát častější než druhý | 19,6 % | 70,9 % |
| pětkrát | 6,9 % | 87,1 % |
| desetkrát | 3,9 % | 93,1 % |

Test neříká, co `m` na konci řádku opravdu je; tam odpověď neznám. Říká jen, že z kmene a okolí se `r` od `l` nepozná.

## 3. Vrstva `ends` v korpusu

`scripts/corpus.py` má novou vrstvu `ends`. Poslední slovo řádku odstavcového textu, které končí na `m`, označí, když jeho tvary na `-r` a `-l` dohromady stojí před posledními dvěma slovy řádků aspoň pětkrát a aspoň desetkrát častěji než slovo samo. Stejné prahy má vrstva znaku navíc na začátku řádku.

**Jak je zapsané, co neví.** Sloupec `end` nese značku:

- `m>r` nebo `m>l`, když je jeden tvar aspoň desetkrát častější než druhý. Jen tehdy vrstva slovo změní (sloupec `restored`, `daim` → `dair`).
- `m>rl` nebo `m>lr`, když rodina nerozhodne; první je častější tvar. Slovo zůstane, jak je psáno, s `m`. `okam` má značku `m>rl`, protože `okar` stojí 109krát a `okal` 99krát.
- `-`, když slovo označené není.

**Kolik.**

| | poslední slovo řádku | předposlední slovo (kontrola) |
|---|---|---|
| slov | 3 915 | 3 965 |
| končí na `m` | 621 (15,9 %) | 72 (1,8 %) |
| označeno | 381 (9,7 % slov, 61 % slov na `-m`) | 55 (1,4 % slov, 76 % slov na `-m`) |
| rozhodnuto | 15 | 2 |

Slovo na `-m` je o znak od běžného slova stejně často na konci řádku jako před ním (61 a 76 %). Značka tedy neříká „tohle slovo bylo změněno“, jen „tohle slovo končí řádek, končí na `m` a má běžné sourozence“. Označená slova: `am` 57krát, `dam` 54krát, `otam` 28krát, `qokam` 21krát, `okam` 20krát. Neoznačených slov na `-m` je 240 (176 různých): `alam`, `olkam`, `ytam`, `aram`, `daram`; víc než polovinu z nich (55 %) opatrný řez dělí na dvě slova (`al am`, `ol kam`), u označených 19 %.

Příklady řádků:

| lokus | ruka | řádek | značka |
|---|---|---|---|
| f1v.1 | 1 | `kchsy chydaiin ol o l tchey char cfhar am` | `m>rl` |
| f3r.2 | 1 | `ycheor chor dam qotcham cham` | `m>rl` |
| f6v.8 | 1 | `ychor chor okchey qokom` | `m>lr` |
| f9v.7 | 1 | `qo chol chol daiin otal dor daim` | `m>r` |

**Proč vlastní sloupce.** Test korpusu hlídá, že vrstvy slova jen vynechávají nebo dělí. Záměna znaku do té smlouvy nepatří, proto má vrstva vlastní sloupce (`end`, `restored`, `careful_restored`, `loose_restored`) a ostatní vrstvy o ní nevědí. Test jsem nezměkčila, přidala jsem tři nové: záměna smí změnit jen poslední `m` posledního slova řádku na jeden ze dvou znaků; bez vrstvy je text do slova stejný jako dřív; rozhoduje jen jednostranná rodina.

**Co by vrstva změnila ve čtyřech korpusech.** Prvních 20 000 slov odstavců B, varianty sloučené; do korpusů v `scripts/metrics.py` vrstva přidaná není.

| korpus | různých slov, z nich jednou | s vrstvou | kdyby se každé označené slovo četlo jako častější tvar |
|---|---|---|---|
| jak je psán | 3 290, 64,8 % | 3 287, 64,8 % | 3 268, 65,2 % |
| očištěný | 3 058, 64,9 % | 3 055, 65,0 % | 3 036, 65,3 % |
| opatrně rozdělený | 1 708, 62,7 % | 1 706, 62,7 % | 1 698, 62,8 % |
| volně rozdělený | 1 317, 52,8 % | 1 316, 52,9 % | 1 313, 53,0 % |

Vrstva ubere dvě až tři slova slovníku. I kdyby se všech 264 označených slov přečetlo jako častější tvar, ubude 22 slov ze 3 058 a podíl slov psaných jednou se nepohne. Přebytek slov psaných jednou na konci řádku (A29) tahle vrstva nevysvětlí.

## 4. Co jsou slova na `-ly` a `-ry`

Odstavcový text, slova jak jsou přepsaná, bez znaků navíc na začátku řádku; 3 915 řádků aspoň dvou slov.

### Která slova

Na konci řádku jich je 274 (152 na `-ly`, 122 na `-ry`), 118 různých. Počty: na konci řádku / před kresbou / jinde.

| slovo | počty | slovo | počty |
|---|---|---|---|
| `oly` | 39 / 7 / 10 | `ary` | 16 / 1 / 1 |
| `daly` | 13 / 1 / 12 | `dary` | 11 / 1 / 4 |
| `aly` | 9 / 0 / 9 | `ry` | 9 / 0 / 2 |
| `ly` | 8 / 2 / 2 | `ory` | 9 / 0 / 6 |
| `okaly` | 6 / 1 / 9 | `chory` | 7 / 2 / 2 |
| `qokaly` | 3 / 3 / 11 | `okary` | 5 / 0 / 2 |

- **Jsou to slova, která rukopis zná i jinde.** 69 % jich stojí i mimo konec řádku; `oly` je na konci řádku 10,0krát na tisíc slov a jinde 0,35krát, `daly` 3,3 a 0,42, `qokaly` 0,8 a 0,39.
- **Psaných jednou je 27 %,** u ostatních posledních slov 20,5 %. Proti týmž slovům zamíchaným uvnitř řádku to není víc (−1,5 odchylky): slova na `-ly` a `-ry` jsou vzácnější všude, ne zvlášť na konci.

Příklady: f3v.1 (ruka 1) `koaiin cphor qotoy sha ckhol ykoaiin s oly`; f6r.9 `dar sheol skaiiodar otaiin chory`; před kresbou f4v.2 `ol chey chy cthy shkchor sheo cheory / choldy` a f9r.1 `tydlo choly cthor orchey s shy odaiin sary / shor cthy`; na konci odstavce f20v.11 `okoiin chey chory`.

### Kde

Na tisíc slov, poslední slovo řádku / slova před ním; v závorce odchylka proti zamíchání uvnitř řádku.

| | `-ly`, `-ry` | `-m` |
|---|---|---|
| ruka 1 | 46 / 11 (+11,0) | 105 / 16 (+19,5) |
| ruka 2 | 97 / 8 (+20,3) | 138 / 5 (+31,7) |
| ruka 3 | 70 / 10 (+14,6) | 239 / 7 (+44,9) |
| ruce 4 a 5 | 56 / 10 a 91 / 22 | 178 / 15 a 205 / 8 |
| herbář | 45 / 11 | 130 / 15 |
| lázně | 125 / 7 | 79 / 0,2 |
| recepty | 69 / 10 | 239 / 8 |
| jazyk A | 50 / 16 | 115 / 17 |
| jazyk B | 83 / 7 | 184 / 5 |

Jsou u všech rukou, na všech druzích stránek a v obou jazycích. Nejvíc jich má ruka 2 na stránkách lázní, nejmíň ruka 1.

### Tři místa, kde psaní končí

Řádek končí u pravého okraje, nebo dřív, protože končí odstavec, nebo ho přeruší kresba a text pokračuje za ní. Řádky, které končí odstavec, mají v průměru 0,64 délky běžného řádku své stránky a 85 % jich je kratších než 0,85; tam písaři místo nedošlo.

| na tisíc slov | u okraje | konec odstavce | před kresbou | jinde |
|---|---|---|---|---|
| míst | 3 042 | 650 | 629 | 26 901 |
| `-ly`, `-ry` | 71 (+23,5) | 63 (+8,9) | 52 (+10,8) | 8 |
| `-m` | 172 (+52,9) | 89 (+13,6) | 27 (+3,2) | 8,5 |

- **Slova na `-ly` a `-ry` stojí na všech třech místech skoro stejně často,** šestkrát až osmkrát častěji než jinde.
- **Slova na `-m` patří hlavně k okraji.** Na konci odstavce je jich polovina, před kresbou šestina (trojnásobek běžného místa).
- **Po rukou to není jednotné.** U ruky 2 jsou `-ly`, `-ry` před kresbou stejně časté jako u okraje (99 a 107), ale na konci odstavce jen 32 (5 slov ze 154 míst). U rukou 1 a 3 jsou na konci odstavce častější než u okraje (57 a 45, 84 a 66). U ruky 3 je kreseb v řádku jen 22, tam se nedá říct nic.

### Délka řádku

Délka řádku ve znacích (s mezerami) dělená mediánem řádků stránky; jen řádky u okraje, které kresba nepřerušuje. Nula: druh posledního slova rozdaný znovu mezi řádky téže stránky.

| poslední slovo | řádků | celý řádek | řádek bez posledního slova | znaků posledního slova |
|---|---|---|---|---|
| `-ly`, `-ry` | 199 | 0,99 (−1,2) | 0,87 (−1,5) | 4,2 |
| `-m` | 467 | 1,00 (+1,2) | 0,90 (+0,9) | 4,3 |
| jiné | 2 012 | 1,01 | 0,88 | 4,1 |

Řádky se slovem na `-ly` nebo `-ry` nejsou kratší ani plnější než ostatní. Jedna odchylka nuly je 0,011, takže rozdíl 3 až 4 % délky řádku (zhruba jeden a půl znaku) by test viděl. Slovo, které vyplňuje zbylé místo, ani slovo zkrácené, protože místo došlo, by takhle nevypadalo; menší rozdíl test nevidí.

### Slovo před nimi a řádek po nich

- **Slovo před nimi:** poslední znak předchozího slova se u `-ly`, `-ry` neliší od ostatních řádků (chí kvadrát 8,3, po rozdání posledních slov znovu 7,8 ± 4,1). Kontrola: když jsem pětině těch řádků zasadila před poslední slovo `ol`, vyšlo +11,2 odchylky. Dvojice jako `ol oly` jsou čtyři, náhoda dává 2,0 ± 1,2.
- **U `-m` slabá vazba je** (+4,4 odchylky): před slovem na `-m` stojí častěji `ar` (2,6 proti 1,0 %), `al` (1,3 proti 0,5 %) a `aiin`. To je známá barva místa, sousedé sdílejí konec slova.
- **Další řádek** začíná na `y` po řádku s `-ly`, `-ry` ve 14,9 ± 2,2 % případů, po ostatních ve 14,7 ± 0,7 %. Znak navíc na začátku dalšího řádku tedy není totéž `y` z konce řádku. Rozdíl pod šest bodů by vidět nebyl.

### Je `y` přidané ke slovu na `-l` nebo `-r`?

Stejný test jako u `m`, rodiny jsou slovo na `-l` nebo `-r` a totéž s `y`.

| na tisíc slov | poslední | uvnitř | odchylka |
|---|---|---|---|
| `-al`, `-ar`, `-ol`, `-or` | 192 | 288 | −11,5 |
| totéž s `y` | 56 | 7 | +19,5 |
| obojí | 248 | 295 | −5,8 |

| chí kvadrát přes kmeny | všechny ruce | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|---|
| rukopis | 224 | 169 | 62 | 35 |
| zamíchaný text se zasazeným `y` (14 až 30 % posledních slov na `-l`, `-r`) | 50 ± 10 | 22 ± 7 | 18 ± 8 | 18 ± 6 |
| zamíchaný text se zasazenými jinými slovy | 83 ± 18 | 25 ± 7 | 52 ± 17 | 26 ± 10 |

Vychází to stejně jako u `m`: rukopis je daleko od zasazeného přidání `y` (17,3 odchylky; ruka 2: 5,8, ruka 3: 2,8) a u rukou 2 a 3 blízko zasazeným jiným slovům (0,6 a 0,9). Platí pro to stejná výhrada jako u `m` (upozornění nahoře a oddíl 1): kontrola má stejnou stavbu, rodina sčítá tvar s `y` i bez něj, takže zasazené `y` číslem nejspíš nehýbe z konstrukce, a obě kontroly se sázejí do textu bez jiných zvyků konce řádku. Recenze to u `y` neověřovala. Z blízkosti „jiným slovům“ tedy u rukou 2 a 3 neplyne nic. U ruky 2 přitom v celku přibude tvarů s `y` přesně tolik, kolik obyčejných ubude (282 proti 279). A30 tedy mezi `m` a `y` rozlišil jen podle toho, kterému z nich připsal týž úbytek slov na `-l` a `-r`; ten úbytek je jeden a patří hlavně slovům na `-ol` a `-or`.

### Co to tedy je

Jisté je tohle: jsou to vzácná slova, která se objevují tam, kde text končí (okraj, konec odstavce, kresba), nesouvisejí s tím, kolik místa zbylo, ani se sousedy, a nejčastější z nich (`oly`, `ary`, `ry`, `ly`) jsou krátká. Co znamenají, z toho neplyne. Od slov na `-m` se liší tím, že jim stačí jakékoli přerušení textu; slova na `-m` chtějí pravý okraj.

## 5. Proč u ruky 1 rodiny na konci řádku ubývá

Rodiny z A30 jsem rozdělila podle znaku před posledním `r`, `l`, `m`.

| ruka | rodina celkem, poslední / uvnitř | kmeny na `a` (poměr, podíl rodiny uvnitř) | kmeny na `o` (poměr, podíl) |
|---|---|---|---|
| 1 | 232 / 320 (0,73) | 137 / 44 (3,10; 14 %) | 88 / 267 (0,33; 83 %) |
| 2 | 252 / 249 (1,01) | 154 / 119 (1,30; 48 %) | 90 / 121 (0,74; 49 %) |
| 3 | 229 / 222 (1,03) | 189 / 126 (1,50; 57 %) | 32 / 75 (0,43; 34 %) |

- **U všech tří rukou slov na `o` s `r`, `l` na konci řádku ubývá a slov na `a` přibývá.** Ruce 2 a 3 mají obojího zhruba půl na půl, takže se to v součtu vyrovná. Ruka 1 má rodinu z 83 % ze slov na `-ol` a `-or`.
- **Zkouška záměnou poměrů:** slova ruky 1 s poměry ruky 2 by dala 0,82, s poměry ruky 3 dokonce 0,58 (skutečnost 0,73). Slova rukou 2 a 3 s poměry ruky 1 by na konci řádku naopak přibyla (1,67 a 1,95). Úbytek tedy dělá složení rodiny, ne zvláštní zacházení ruky 1 s `m`.

Čím to není (ruka 1, slova na `-ol`, `-or`, poslední slovo proti slovům před ním; poměr):

| řádky ruky 1 | řádků | poměr |
|---|---|---|
| všechny | 749 | 0,24 |
| herbář / farmacie | 582 / 152 | 0,24 / 0,24 |
| přerušené kresbou / nepřerušené | 301 / 448 | 0,25 / 0,23 |
| 6 až 7 slov / 8 až 9 / 10 a víc | 310 / 270 / 169 | 0,28 / 0,21 / 0,21 |
| kratší než 0,85 stránky / plný řádek | 58 / 265 | 0,23 / 0,24 |
| končí odstavec / nekončí | 69 / 680 | 0,18 / 0,24 |

Druh stránky, kresba v řádku ani délka řádku na tom nic nemění. Popisky rostlin v tom nejsou vůbec, měří se jen text odstavců.

Jazyk a ruka: ruka 3 na svých stránkách jazyka A má poměr 0,11 (68 řádků, −2,9 odchylky), na stránkách B 0,55. Ruka 2 na herbáři 0,45, na lázních 0,94. Úbytek slov na `-ol` a `-or` je tedy nejsilnější v jazyce A, u obou rukou, které ho píšou; vzorek ruky 3 je ale malý.

Která slova: ruka 1 končí řádky slovy `daiin` (66krát, čekalo by se 39), `dy` (41, čekalo by se 8), `dar` (24 a 8), `dal` (17 a 5), `dam` (17 a 2). Na konci řádku jí chybí `chol` (0krát, čekalo by se 29), `chor` (3 a 20), `shol` (0 a 13), `sho` (0 a 12), `ol` (1 a 12), `chey` (1 a 10). Chybí i slova na `-ol`, `-or`, která nezačínají na `ch` nebo `sh` (poměr 0,29), takže to není jen věc začátku slova.

Celý obraz konce řádku u ruky 1, na tisíc slov poslední / uvnitř: `-ol`, `-or` 68 / 296; `-ey` 11 / 105; `-o` 15 / 68; naopak `-al`, `-ar` 124 / 55; `-am`, `-om` 120 / 12; `-dy` 123 / 56; `-aiin`, `-ain` 207 / 125. U rukou 2 a 3 ubývá hlavně `-edy` (109 / 216 a 77 / 130), `-ey` a `-aiin`.

## 6. Oprava pravidla konce řádku (`line_unit.py end`)

Recenze našla tři věci; všechny tři jsou opravené a režim je přepočítaný. Starý výpis je v `data/results/2026-10-05_line_unit_end/line_unit_end_run_first.txt`.

**Reference planých zásahů (nález 2.2).** Četnost slov se pro každé zkoušené místo počítala jinak, takže předposlední slovo blokovala slova z konců řádků. Teď je jedna reference pro všechna místa: slova před posledními třemi slovy řádku.

| očištěný korpus | poslední slovo, dřív → teď | předposlední (plané), dřív → teď | třetí od konce |
|---|---|---|---|
| sejmutí znaku | 7,6 → 7,5 % | 1,4 → 1,6 % | 1,5 % |
| záměna znaku | 8,9 → 10,8 % | 1,4 → 2,5 % | 1,9 % |
| doplnění koncovky | 1,3 → 1,2 % | 1,4 → 1,4 % | 1,6 % |
| vše | 15,7 → 17,7 % | 3,5 → 4,7 % | |

Záměn je teď `m` → `r` 196 a `m` → `l` 143 (dřív 146 a 115); přibylo hlavně `dam` → `dar`, které stará reference blokovala. Recenze odhadla plané zásahy na 4,4 %; s referencí bez všech tří zkoušených míst je to 4,7 %.

**Poměr opakuje výskyt konců (nález 2.1).** Výpis teď uvádí vedle zásahů i to, o co se opírají: označený konec má 30,8 % posledních slov, 8,6 % předposledních a 7,5 % třetích od konce; na slovo s označeným koncem zasáhne sejmutí ve 24 / 19 / 21 % a záměna ve 35 / 28 / 26 %. S konci naučenými na druhé polovině řádků vychází totéž (sejmutí 6,9 / 1,4 / 1,3 %, záměna 10,4 / 2,3 / 1,9 %), takže výběr konců na týchž řádcích čísla nenafukuje; nafukuje je to, že pravidlo smí zasáhnout jen slovo s označeným koncem.

**Kontrola, která se učí znovu (nález 2.3).** Z každého řádku jsem ubrala poslední slovo a zbytek zamíchala; takový text žádný zvyk na konci nemá. Na jeho poslední slovo jsem zvyk zasadila v 5, 10, 20 a 40 % řádků a konce se učí z toho textu znovu.

| zasazený zvyk | při kolika změněných řádcích se konce naučí | pravidlo zasáhne | vrátí stejné slovo | u běžných slov |
|---|---|---|---|---|
| `y` přidané za `l`, `r` | už při 1,8 % (`ry` 5,4krát, `ly` 2,4krát) | 69 až 74 % | 69 až 74 % | 92 až 98 % |
| `r`, `l` zaměněné za `m` | už při 1,5 % (`om`, `m`, `am`) | 65 až 70 % | 33 až 41 % | 49 až 54 % |
| odříznutá koncovka | konce se naučí, ale jiné (`k`, `t`, `ch`) | 64 až 71 % | 17 až 19 % | 25 % |

- **Sejmutí `y`** pravidlo najde a vrátí i při řídkém zvyku.
- **Záměnu** najde, ale správné slovo vrátí jen v polovině případů u běžných slov, protože `okam` jde číst jako `okar` i `okal` (oddíl 2).
- **Zkrácení** pravidlo vrátit neumí: ke zkrácenému slovu pasuje víc koncovek. V textu, kde nic zasazeno není, zasáhne u 1,3 % řádků, tedy stejně jako na skutečném konci řádku (1,2 %). Věta „zkrácení vidět není“ tak platí jen slabě: pravidlo by ho nevidělo.

Přebytek slov psaných jednou na konci řádku (A29) je beze změny 17,3 proti 7,1 %; po pravidlu 16,3 % (dřív 15,9 %).

## Co z dat nejde poznat

- **Jestli `m` něco nahrazuje.** Váhy to nepotvrdí ani nevyvrátí, dokud není známo, kolik slov na `-ar` a `-al` by na konci řádku stálo bez `m`. Rozhodl by text, kde je totéž napsáno dvakrát s jiným zalomením řádku; takový v rukopise neznám.
- **Co `m` nahrazuje, kdyby nahrazovalo.** Z kmene, ruky, stránky ani souseda se `r` od `l` nepozná líp než v 60 % případů.
- **Co slova na `-ly` a `-ry` znamenají.** Vím, kde stojí a s čím nesouvisejí.
- **Jestli se na konci řádku zkracuje.** Pravidlo to nevidí (kontrola v oddílu 6).
- **Proč slova na `-ol` a `-or` konec řádku míjejí.** Změřené je jen to, že míjejí, nejvíc v jazyce A, a že to nesouvisí s kresbami ani s délkou řádku.
- **Místa před kresbou u ruky 3** (22 míst) a **jazyk A u ruky 3** (68 řádků) jsou malé vzorky.

## Soubory

| co | skript | výpis |
|---|---|---|
| váhy po kmenech, odhad `r`/`l`, vrstva, slovník | `scripts/archive/analysis/line_end_m.py` | `data/results/2026-10-05_line_end_m/line_end_m_run.txt` |
| slova na `-ly`, `-ry` | `scripts/archive/analysis/line_end_y.py` | `data/results/2026-10-05_line_end_y/line_end_y_run.txt` |
| ruka 1 | `scripts/archive/analysis/line_end_hand1.py` | `data/results/2026-10-05_line_end_hand1/line_end_hand1_run.txt` |
| vrstva `ends` | `scripts/corpus.py` | `data/corpus/build_run.txt`, `data/corpus/tokens.tsv` |
| pravidlo konce řádku | `scripts/archive/analysis/line_unit.py end` | `data/results/2026-10-05_line_unit_end/line_unit_end_run.txt` (a týž oddíl v `data/results/2026-10-05_line_unit/line_unit_run.txt`); starý `data/results/2026-10-05_line_unit_end/line_unit_end_run_first.txt` |
| testy vrstvy | `tests/test_corpus.py` | 14 testů |
