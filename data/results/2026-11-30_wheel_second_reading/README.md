# 2026-11-30 wheel_second_reading

```toml
jmeno = "wheel_second_reading"
datum = 2026-11-30
co = "Ověření tří popisných nálezů o kole f57v z nezávislého druhého čtení dat (30. 11. 2026): vysoký znak nápisu prstence 1 proti řadě pod ním, konce za během `e` na kole proti jazykům A a B, okraj f66r proti textu a proti nápisům prstence 1."
otazka = "Měří ohlášené diagnostiky to, co tvrdí, vyjdou stejná čísla z komponent `box` a obstojí proti nulám spočítaným stejným kódem?"
mira = "1. Počet položek prstence 1 s vysokým znakem (20), pod kterými stojí v řadě tentýž znak (pod znakem samým / pod obloukem položky, okno ± 0, 1, 2 místa). 2. Podíl `dy` mezi konci za posledním během `e`; pokrytí konců za `ee`; celý profil konců položek prstenců 1, 3, 4 proti A a B (Jensen-Shannon, hodnota JS(kolo, B) − JS(kolo, A)). 3. Počty rysů v 15 slovech okraje; profil prvního a posledního znaku proti zásobě."
nula = "1. Prstenec 1 rozdaný `matched` (`box.wheel.dealt_items`, 200 losů) a řada pootočená o 1 až 67 míst. 2. Stejně velký vzorek slov A a slov B se stejnými délkami v jednotkách (1 000 losů). 3. 15 slov losovaných bez vracení (10 000×) z těla f66r, z popisků knihy a z položek prstence 1; u profilu párově (vzorek proti zbytku zásoby). Žádné binomické p nad tokeny."
kontrola = "1. `box.control`, registrace před měřením nakresleného kola (sha256 ve výpisu): zasazené kolo s 20, 10 a 5 položkami nad vlastním znakem řady nalezeno (z 7,1 / 5,3 / 3,5), zasazené kolo s řadou pootočenou o 8 míst ne (z −0,6). PROŠLA. 2. Bez registrace; vzorky A a B jsou si navzájem kontrolou (na správné straně 0,88 až 1,00). 3. Síla profilu: 15 slov těla f66r odmítnuto jako vzorek popisků v 0,95, jako vzorek prstence 1 jen v 0,21; planý poplach 0,04 až 0,06."
skript = "workbench/b0/2026-11-30_overeni/second_common.py (čtení v abecedě kola, dělení běhu `e`, profil, losy), gallows_over_row.py, wheel_endings.py, margin_as_ring1.py, test_second_common.py"
commit = "viz git log"
verdikt = "Čísla druhého čtení sedí ve všech třech. 1: zarovnání není (formálně slabé, síla 0,77). 2: úzké tvrzení (na kole žádné `dy` hned za `e`) platí jako popis; obecné „kolo píše jako A“ ne. 3: okraj není vzorek textu ani popisků (platí); jestli je vzorkem nápisů prstence 1, nerozhodnuto."
vysledek = "1: 1 / 4 / 6 z 20 (± 0 / 1 / 2 místa) proti řadě pootočené 1,44 / 3,44 / 5,44 (p 0,88 / 0,43 / 0,44) a proti rozdanému prstenci 0,66 / 3,15 / 6,66 (p 0,51 / 0,39 / 0,81); registrovaný řádek z +0,14. 2: `dy` za během jednoho / dvou `e`: kolo 0 z 16 / 0 z 7, A 0,7 % / 1,4 %, B 41,7 % / 35,8 %, f66r 32,4 % / 20,7 %; pokrytí konců za `ee` A 71,7 %, B 45,5 %, bez `dy` 72,7 % a 70,9 %; profil posledního znaku položek o 2+ znacích −0,010 (vzorky A −0,009 až +0,086, vzorky B −0,101 až −0,006). 3: `ch`/`sh`/lavice 0 z 15 a `-dy` 0 z 15; P(0) z těla < 0,0001 a 0,004, z popisků 0,007 a 0,065, z prstence 1 0,021 a 0,23; `qo-` 4 z 15 (prstenec 1 má jednu takovou položku)."
fakta = ["I405", "I406", "I407"]
soubory = ["gallows_over_row_run.txt", "wheel_endings_run.txt", "margin_as_ring1_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka, 30. 11. 2026"
```

**Odkud to je.** Tři popisné nálezy z nezávislého druhého čtení dat (30. 11. 2026). Kód toho čtení v repu není; tady jsou jeho diagnostiky zopakované vlastním kódem nad `box.sources` a `box.wheel` a doplněné o nuly. Všechny volby míry níž jsou volby agentek, ne RemoteFoxovy.

**Výsledek:** Ohlášená čísla sedí (1 / 4 / 6 z 20; 12 z 1 875 a 9 z 698 v A, 2 737 z 6 778 a 1 106 z 3 138 v B; 0 z 15 a 0 z 15). Vysoký znak nápisu prstence 1 nad svým znakem řady nestojí (z +0,14, kontrola prošla; slovo krabičky „slabé“, síla 0,77). Na kole není `dy` hned za `e` a tím se kolo podobá A, ale celý profil konců nápisů blíž A není. Okraj f66r není vzorek textu ani popisků; proti nápisům prstence 1 nerozhodnuto.

**Meze:** 20 položek s vysokým znakem, 16 + 7 položek kola s koncem za během `e`, 53 položek o dvou a více znacích, 15 slov okraje. Míra 1 vidí zarovnání asi pěti položek z dvaceti, slabší ne. Profil okraje proti prstenci 1 nemá sílu (0,21). Rukopis je odstavcový text (druh P), kde ho RemoteFox četl, jeho čtení, jinde ZL; tělo f66r z papírového přepisu.

**Soubory:** `gallows_over_row_run.txt`, `wheel_endings_run.txt`, `margin_as_ring1_run.txt`.

## 1. Vysoký znak nápisu prstence 1 proti řadě (`gallows_over_row_run.txt`)

Místa pod položkou dvěma způsoby: pod obloukem celé položky (ohlášený způsob) a pod vysokým znakem samým (jedno místo řady nejblíž středu znaku). `f` a `p` zvlášť i sloučené.

| pod čím | okno | zásahy | prstenec rozdaný `matched` (p) | řada pootočená, 68 poloh (p) |
|---|---|---|---|---|
| položka | ± 0 | 1 z 20 | 0,66 (0,51) | 1,44 (0,88) |
| položka | ± 1 | 4 z 20 | 3,15 (0,39) | 3,44 (0,43) |
| položka | ± 2 | 6 z 20 | 6,66 (0,81) | 5,44 (0,44) |
| znak | ± 0 | 1 z 20 | 0,88 (0,62) | 1,00 (0,65) |
| znak | ± 1 | 4 z 20 | 3,15 (0,39) | 3,00 (0,28) |
| znak | ± 2 | 6 z 20 | 5,71 (0,57) | 5,00 (0,34) |

Se sloučeným `f` = `p` zásahy stejné (1 / 4 / 6). Po znacích (pod znakem, ± 0 / 1 / 2): `k` 11 položek, 1 / 2 / 3; `t` 3 položky, 0 / 1 / 1; `f` 4 položky, 0 / 0 / 1; `p` 2 položky, 0 / 1 / 1. Jediný přesný zásah je druhé `okal` (místo 41), jehož `k` stojí nad `k` řady. Tři vysoké znaky (`okey`, `otey`, samotné `k`) stojí nad značkou 171 a tři (`yty`, `karody`, `shkeal`) nad značkou 169v.

Kontrola: zasazené kolo 20 z 20 dá 20 zásahů proti 7,3 ± 1,8 (z 7,1), 10 z 20 dá 11 (z 5,3), 5 z 20 dá 6 (z 3,5); s řadou pootočenou o 8 míst 0 zásahů (z −0,6).

Mez ohlášené nuly: řada je sedmnáct znaků čtyřikrát dokola, takže 68 pootočení dá jen 13 až 44 různých obrazů a nejmenší p, které může dát, je 4 z 68. Na závěru „nic tam není“ to nic nemění.

## 2. Konce za během `e`: kolo proti A a B (`wheel_endings_run.txt`)

Dělení: běh je nejdelší řada jednotek `e` za sebou, bere se poslední běh slova a konec je všechno za ním (`ch`, `sh` a lavice nejsou `e`). Ohlášené dělení (první běh přesně jednoho nebo dvou `e` nad psaným slovem) je ve výpisu vedle a dává ohlášená čísla přesně.

| | `dy` za jedním `e` | `dy` za `ee` |
|---|---|---|
| kolo, prstence 1, 3, 4 | 0 z 16 | 0 z 7 |
| A | 13 z 1 910 (0,7 %) | 10 z 703 (1,4 %) |
| B | 2 819 z 6 760 (41,7 %) | 1 117 z 3 121 (35,8 %) |
| f66r | 36 z 111 (32,4 %) | 6 z 29 (20,7 %) |
| ruka 1 | 8 z 1 780 (0,4 %) | 9 z 665 (1,4 %) |
| ruka 5 | 112 z 345 (32,5 %) | 31 z 105 (29,5 %) |

Kolo `dy` má, jen ne hned za `e`: `dshdy`, `karody`, `oteeody`.

Pokrytí konců za `ee` konci, které má za `ee` kolo (`od`, `odal`, `ody`, `ol`, `s`, `y`): A 504 z 703 (71,7 %), B 1 420 z 3 121 (45,5 %), f66r 18 z 29. Bez konců `dy` je to 72,7 % a 70,9 %: pokrytí je tentýž nález podruhé, ne nový.

Celý profil konců (hodnota kladná = blíž prvnímu z dvojice; v závorce rozsah 2,5 až 97,5 % vzorků):

| položky | profil | dvojice | kolo | vzorky prvního | vzorky druhého |
|---|---|---|---|---|---|
| všechny (106) | poslední znak | A / B | +0,065 | +0,032 až +0,097 | −0,066 až +0,004 |
| o 2+ znacích (53) | poslední znak | A / B | −0,010 | −0,009 až +0,086 | −0,101 až −0,006 |
| o 2+ znacích (53) | poslední znak | ruka 1 / ruka 5 | −0,048 | +0,013 až +0,142 | −0,134 až −0,019 |
| o 2+ znacích (53) | poslední dva | A / B | +0,000 | +0,037 až +0,173 | −0,177 až −0,047 |
| prstenec 1, 2+ znaky (30) | poslední znak | A / B | −0,016 | −0,024 až +0,105 | −0,113 až +0,009 |

Blíž A vychází kolo jen se započtenými položkami o jednom znaku. Nápisy o dvou a více znacích leží posledním znakem na straně B a ruky 5; posledními dvěma znaky jsou daleko od obou (JS 0,42 k A i k B).

Ruce: `box.sources` je rozlišuje. Text na f57v vede jako ruku 1 (ruka skoro všech stránek A), f66r jako ruku 5 (sedm stránek, jazyk B). Obě jsou v tabulkách.

## 3. Okraj f66r (`margin_as_ring1_run.txt`)

Patnáct slov z papírového přepisu: `rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral`. Zásoby jen ze slov o dvou a více jednotkách: tělo f66r 278, popisky knihy bez f66r a f57v 1 024, položky prstence 1 30.

| rys | okraj | tělo f66r: průměr v 15, P(≤) | popisky: průměr, P(≤) | prstenec 1: průměr, P(≤) |
|---|---|---|---|---|
| `ch` / `sh` / lavice | 0 | 7,65; < 0,0001 | 4,14; 0,007 | 2,51; 0,021 |
| končí `dy` | 0 | 4,67; 0,004 | 2,50; 0,065 | 1,02; 0,23 |
| má `e` | 2 | 7,67; 0,002 | 4,44; 0,13 | 5,01; 0,026 |
| má vysoký znak | 6 | 7,77; 0,25 | 9,49; 0,055 | 9,02; 0,028 |
| začíná `qo` | 4 | 2,37; P(≥) 0,20 | 0,09; P(≥) < 0,0001 | 0,50; P(≥) < 0,0001 |
| má znak rodiny `a` | 11 | 4,70; P(≥) 0,0004 | 7,86; P(≥) 0,082 | 8,01; P(≥) 0,037 |

Profil prvního + posledního znaku (p = jak často je pravý vzorek zásoby aspoň tak daleko od jejího zbytku jako okraj): tělo f66r 0,0015, popisky < 0,0001, prstenec 1 0,29. Síla téhož testu: vzorek těla odmítne jako vzorek prstence 1 jen v 0,21, takže 0,29 nic neříká.

Slova, která jsou položkou prstence 1 přesně: 2 z 15 (`saly`, `saiin`); 15 slov těla f66r jich dá aspoň tolik v 0,083, popisků v 0,054.

Okraj tedy není vzorek textu ani popisků. Od textu se liší stejným směrem jako prstenec 1 (méně `ch` / `sh`, méně `e`, žádné `-dy`, víc rodiny `a`) a jde dál než on; prostý vzorek jeho nápisů to není, protože `qo-` má čtyřikrát a prstenec 1 jednou (`qokar`).

## Čtvrtá věc z téhož čtení (neopakováno)

Model s čítačem na prstenci 4. Jeho vyhodnocení (`evaluate_flow.py`, v repu není) v řádku „drawn proti matched“ neměří podíl rozebraných slov: u slov, která mají vysoký znak, `ch` nebo `sh`, vezme dvojici (běh `e`, konec) a počítá, kolik těch dvojic na stránce padne do jednoho nejlepšího okna 17 položek prstence 4, kde tabulku okna staví ruční pravidla (`d` čte jako `dy`, délku běhu `e` přiděluje pořadím opakování v okně), a levá půlka slova, prstenec 1 ani lavice se nezkoušejí.
