# Dvojice značek z kola a skupiny znaků z f66r v běžném textu

Pracovní poznámky k hypotéze 9 RemoteFox ze stránky `remotefox_analyza_kola.md` („zkusit podrtit u stejného písaře statistiku těch párů písmen z potenciálních rewrite rules, vidíme nad textem, že by se něco dělo s těmi páry?“). Noční větev 8. 10. 2026, měřil agent. Do spisu `remotefox_analyza_kola_pokusy.md` ani do `docs/FAKTA.md` to zapsané není; čísla jsou opsaná z `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt`.

## Výsledek

**Slabé. Text s dvojicemi z kola nedělá nic, co by nedělal s jinými dvojicemi podobných znaků, až na jednu věc, a ta není přepisování: oba znaky dvojice stojí ve slovech vedle sebe, v pořadí, v jakém jsou na kole psané (`ol`, `ok`, `od`, `ar`, `ly`, `sy`). Dělají to všechny ruce stejně, ruka 1 ne víc než ruce 2 a 3. Po vynásobení počtem zkoušených políček nevybočuje nic. O záměně, oblékání a o místě v řádku to říká málo: kontrola ukázala, že pravidlo té síly, jakou by kolo mohlo mít, v těch mírách vidět není.**

Tři nejsilnější věci:

1. **Dvojice z kola jsou sousedé uvnitř slov.** Průměrné pořadí dvojic kola mezi srovnávacími dvojicemi (0 nejníž, 1 nejvýš, 0,5 střed) je v míře „vedle sebe ve slově, v psaném pořadí“ 0,74 až 0,79 u ruky 1 (p 0,004 až 0,036 v šesti podobách textu), 0,74 až 0,77 u ruky 2 (0,011 až 0,031), 0,70 až 0,75 u ruky 3 (0,018 až 0,068), 0,66 až 0,80 u ruky 5 a 0,68 až 0,76 v celém textu. Je to jediná míra z 56, která drží ve všech šesti podobách (u ruky 1, ruky 2 a celého textu). Medián p 0,015 až 0,021; násobeno 1 288 rodinami je to 1. Byla to ale jediná míra, kterou jsem před prvním během jmenovala jako nejbližší.
2. **Ruka 1 se od rukou 2 a 3 neliší.** Rozdíl hladiny ruka 1 minus ruka 2 je v téže míře −0,02 až +0,05 (p 0,598 až 0,814), ruka 1 minus ruka 3 +0,04 až +0,10 (p 0,279 až 0,786). Ze 168 rodin „dvě ruce × míra“ nedrží žádná; pod 0,05 jsou 2 políčka (ruka 1 minus ruka 2), 7 (ruka 1 minus ruka 3) a 1 (ruka 2 minus ruka 3, kde kolo nepsal nikdo), pokaždé ze zhruba 300.
3. **Skupiny z f66r jsou naopak znaky, které se ve slovech zastupují.** V míře „záměna kdekoli ve slově“ (kolik rámů, tedy slov s jedním znakem vyndaným, nosí oba znaky) mají skupiny z f66r hladinu 0,64 až 0,69 u ruky 1, 0,66 až 0,76 u ruky 2, 0,68 až 0,74 u ruky 3 a 0,68 až 0,77 v celém textu (p 0,009 až 0,205; u ruky 3 medián 0,025, násobeno rodinami 1). Dvojice z kola jsou v téže míře pod středem (0,39 až 0,45 u ruky 1) a skupiny z f66r jsou v sousedství uprostřed (0,49 až 0,54). Stopa, ne nález: nepředpověděla jsem ji a po vynásobení nedrží.

Kolik se zkoušelo: 56 měr na dvojici, dvě sady dvojic (kolo, f66r), pět textů (ruce 1, 2, 3, 5 a celý text), šest podob textu, u každého políčka hladina a rozptyl, k tomu tři dvojice rukou. Políček s výsledkem je 5 951, nejmenší p mezi nimi 0,001, vynásobeno 1. Přístroj jsem po kontrole dvakrát upravila (níž); první verze je v `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run_first.txt`.

## Co je nové proti I37, I38 a I68

| zápis | co měřil | co je tady navíc |
|---|---|---|
| I37 | záměnu jednoho znaku na kraji slova, nad celým textem, bez kontroly, proti všem dvojicím běžných znaků | ruce zvlášť; záměna i kdekoli ve slově; srovnání jen s dvojicemi podobně častých znaků na podobných místech; test skupiny jako celku; zasazená kontrola, která ukázala, že záměnu tahle míra skoro nevidí; dvojčata podle místa (řádek, stránka) |
| I38 | poslední značku skupiny proti prvnímu znaku slova **na kole** | tady jsou obě značky dvojice proti sobě **v textu**: vedle sebe ve slově, na švu, na krajích slova, v sousedních slovech a řádcích |
| I68 | rámy `o…od` a `l…ol` (dva příklady) v knize | oblek „první znak + střed + oba znaky“ pro všechny dvojice, proti okrajům i proti slovům se stejným středem; u `o d` a `l o` vychází totéž co v I68 (oblečených slov je tolik, kolik dá náhoda, nebo míň) |

Úplně nové jsou: skupiny z f66r, rozdíl ruka proti ruce, míry podél řádku, odstavce a stránek, a kontrola se zasazeným pravidlem pro každou míru.

## Co jsem zkoušela

**Text.** Odstavcový text bez f57v a f66r, šest podob (`metrics.STACKS`), nic se neslučuje (`f` a `p`, `k` a `t`, `sh` a `ch` zůstávají zvlášť, protože značky je rozlišují).

| text | slov (nejméně až nejvíc přes šest podob) | častých znaků | dvojic kola k měření | dvojic f66r k měření |
|---|---|---|---|---|
| ruka 1 | 10 246 až 12 153 | 22 až 25 | 10 až 11 z 12 | 8 z 8 |
| ruka 2 | 10 633 až 13 126 | 22 až 23 | 10 z 12 | 8 z 8 |
| ruka 3 | 11 591 až 14 774 | 22 až 23 | 10 z 12 | 8 z 8 |
| ruka 5 | 569 až 723 | 12 | 7 z 12 | 5 z 8 |
| celý text | 34 100 až 42 031 | 24 až 27 | 10 až 11 z 12 | 8 z 8 |

**Dvojice.** Z kola `o d`, `l o`, `s y`, `l g`, `f o`, `a r`, `v r`, `o k`, `l y`, `y f` a z trojice `d o l` sousední `d o` a `o l`. Z f66r sousední dvojice skupin: `y o`, `s sh`, `y d`, `d o`, `sh y`, `d s`, `s f`, `r t`.

**O čem test neříká nic.** `v r` a `v` se 169 (text nemá `v`), `l g` (jen v textu, jak je psán, a jen u ruky 1 a celého textu; po očištění `g` zmizí), z f66r `f 169`, `c 172`, `x t`, `x air d`, `o 172 l`, `o x p` a `f f` (dva stejné znaky nejsou dvojice). U ruky 5 navíc `s y`, `f o`, `y f`, `s sh`, `d s`, `s f` (málo `s` a `f`). Sada kola má obě pořadí u dvou dvojic (`o d` a `d o`, `l o` a `o l`), protože trojice `d o l` je obsahuje pozpátku.

**Míry** (56 na dvojici, každá přes všech šest podob):

- dva znaky u sebe, viděno proti součinu okrajů, v obou pořadích: vedle sebe ve slově; poslední dva znaky slova; první dva znaky slova; šev (konec slova, začátek dalšího); kraje slova (první a poslední znak); začátky dvou slov za sebou; konce dvou slov za sebou; začátky dvou řádků pod sebou; kraje řádku;
- vedle sebe ve slově, šev a kraje slova znovu jako rozdíl mezi místem a zbytkem (první slovo řádku, poslední slovo řádku, první řádek odstavce) a jako kolísání mezi stránkami;
- záměna: kolik rámů nosí oba znaky, na začátku slova, na konci a kdekoli;
- dvojčata (dvě slova, která se liší jedním znakem): na téže stránce, v témže řádku, v řádcích pod sebou; který tvar dává přednost prvnímu slovu řádku, poslednímu slovu, prvnímu řádku odstavce; kolísání podílu tvarů mezi stránkami;
- oblek: slova, která začínají prvním znakem a končí oběma, proti okrajům a proti slovům se stejným středem, v obou pořadích.

**Srovnání.** Každá dvojice se řadí mezi dvojice znaků podobně častých (nejvýš čtyřikrát víc nebo míň) a stojících na podobných místech slova (podíly začátek / uvnitř / konec / samostatně se liší nejvýš o 0,3). U ruky 1 jsou to třeba pro `o` znaky `e`, `a`, `k`, pro `y` znaky `l`, `r`, `n`, pro `d` znaky `ch`, `sh`; `s` žádný podobný znak nemá, takže dvojice se `s` se řadí mezi tři až čtyři. Skupina jako celek: průměrné pořadí (hladina) a průměrná vzdálenost pořadí od středu (rozptyl) proti téže sadě dvojic přesazené na jiné znaky textu (každý znak sady nahrazen jiným, ve všech dvojicích stejně), 20 000krát, při malém p milionkrát. Přesazení drží to, jak dvojice sady sdílejí znaky (`o` je v šesti z deseti).

**Ruka proti ruce.** Hladina sady v ruce 1 minus hladina v ruce 2 (a 3; ruka 2 minus ruka 3 pro srovnání), proti témuž rozdílu u sady přesazené na jiné znaky. Co s dvojicí dělá písmo u všech rukou, se odečte.

## Předpověď

Zapsaná v docstringu skriptu před prvním během: skupina kola nevybočí v ničem po vynásobení; nejblíž bude sousedství ve slově v psaném pořadí, s p 0,05 až 0,2, a stejně u všech rukou; záměna, dvojčata a oblek nevybočí; f66r nevybočí v ničem; kontroly najdou pravidlo zasazené v pětině řádků u sousedství, švu, záměny a obleku, u prvního řádku odstavce ne.

**Vyšla v tom hlavním, ve dvou věcech ne.** Sousedství je opravdu jediné a je u všech rukou; vyšlo silnější, než jsem čekala (p 0,004 až 0,036 u ruky 1 místo 0,05 až 0,2). U f66r jsem nečekala nic a je tam souhlasný náklon k zaměnitelnosti. A kontroly jsem odhadla špatně: záměnu a oblek test v pětině řádků nevidí.

## Čísla

### Skupina kola: hladina v šesti podobách textu (rozsah) a p

| míra | ruka 1 | ruka 2 | ruka 3 | celý text |
|---|---|---|---|---|
| vedle sebe ve slově, psané pořadí | 0,74 až 0,79 (p 0,004 až 0,036) | 0,74 až 0,77 (0,011 až 0,031) | 0,70 až 0,75 (0,018 až 0,068) | 0,68 až 0,76 (0,017 až 0,091) |
| vedle sebe ve slově, obrácené pořadí | 0,61 až 0,72 (0,051 až 0,379) | 0,60 až 0,68 (0,059 až 0,305) | 0,62 až 0,74 (0,028 až 0,272) | 0,65 až 0,71 (0,049 až 0,172) |
| poslední dva znaky slova, psané pořadí | 0,63 až 0,79 (0,037 až 0,357) | 0,73 až 0,76 (0,050 až 0,098) | 0,72 až 0,77 (0,034 až 0,116) | 0,70 až 0,76 (0,043 až 0,133) |
| první dva znaky slova, psané pořadí | 0,73 až 0,81 (0,007 až 0,074) | 0,61 až 0,74 (0,039 až 0,324) | 0,56 až 0,73 (0,047 až 0,541) | 0,67 až 0,71 (0,061 až 0,143) |
| šev: konec slova, začátek dalšího | 0,66 až 0,73 (0,077 až 0,183) | 0,58 až 0,66 (0,213 až 0,581) | 0,58 až 0,65 (0,232 až 0,532) | 0,59 až 0,67 (0,160 až 0,527) |
| kraje slova: první a poslední znak | 0,47 až 0,65 (0,280 až 0,787) | 0,51 až 0,59 (0,492 až 0,848) | 0,48 až 0,61 (0,330 až 0,920) | 0,51 až 0,58 (0,569 až 0,954) |
| začátky dvou slov za sebou | 0,42 až 0,68 (0,155 až 0,527) | 0,33 až 0,47 (0,158 až 0,814) | 0,50 až 0,55 (0,705 až 0,963) | 0,45 až 0,58 (0,476 až 0,980) |
| záměna kdekoli ve slově | 0,39 až 0,45 (0,441 až 0,703) | 0,38 až 0,47 (0,362 až 0,876) | 0,42 až 0,50 (0,742 až 0,984) | 0,40 až 0,47 (0,402 až 0,942) |
| dvojčata na téže stránce | 0,34 až 0,52 (0,225 až 0,841) | 0,35 až 0,64 (0,287 až 0,943) | 0,51 až 0,65 (0,258 až 0,913) | 0,38 až 0,56 (0,380 až 0,973) |
| dvojčata v témže řádku (proti stránce) | 0,26 až 0,64 (0,115 až 0,689) | 0,29 až 0,55 (0,167 až 0,999) | 0,42 až 0,50 (0,560 až 0,938) | 0,27 až 0,46 (0,107 až 0,753) |
| oblek: první znak + střed + oba znaky | 0,32 až 0,51 (0,269 až 0,826) | 0,42 až 0,55 (0,368 až 0,792) | 0,40 až 0,61 (0,312 až 0,805) | 0,46 až 0,66 (0,244 až 0,858) |

Souhrn skupiny kola (políčka „míra × podoba“ s výsledkem a kolik z nich má p pod 0,05; při čisté náhodě 5 %):

| ruka | políček | hladina p < 0,05 | hladina p < 0,01 | rozptyl p < 0,05 | rozptyl p < 0,01 |
|---|---|---|---|---|---|
| ruka 1 | 329 | 20 (6,1 %) | 3 (0,9 %) | 7 (2,1 %) | 2 (0,6 %) |
| ruka 2 | 321 | 10 (3,1 %) | 0 | 2 (0,6 %) | 0 |
| ruka 3 | 334 | 9 (2,7 %) | 0 | 3 (0,9 %) | 0 |
| ruka 5 | 79 | 2 (2,5 %) | 1 (1,3 %) | 1 (1,3 %) | 0 |
| celý text | 336 | 9 (2,7 %) | 0 | 4 (1,2 %) | 0 |

Rodiny, kde hladina leží v aspoň pěti podobách na téže straně s p pod 0,05: tři z 560, všechny „vedle sebe ve slově, psané pořadí“ (ruka 1 medián p 0,017, ruka 2 0,015, celý text 0,021).

### Jednotlivé dvojice kola: sousedství ve slově

Ruka 1, text, jak je psán; viděno / čekáno ze součinu okrajů, a pořadí shora mezi srovnávacími dvojicemi:

| dvojice | vedle sebe v psaném pořadí | v obráceném pořadí |
|---|---|---|
| `o l` | 1 970 / 572,1, 1. z 16 | 97 / 122,4, 5. z 13 |
| `o k` | 1 169 / 384,5, 2. z 20 | 400 / 413,7, 8. z 20 |
| `o d` | 886 / 300,8, 3. z 12 | 243 / 538,5, 8. z 12 |
| `a r` | 504 / 177,4, 3. z 24 | 87 / 27,9, 3. z 19 |
| `l y` | 89 / 67,6, 2. z 9 | 7 / 57,8, 4. z 9 |
| `s y` | 54 / 45,0, 1. z 4 | 10 / 10,2, 2. z 3 |
| `f o` | 26 / 16,6, 3. z 16 | 34 / 12,2, 1. z 16 |
| `y f` | 5 / 1,2, 2. z 5 | 8 / 9,2, 3. z 16 |
| `l o` | 97 / 122,4, 5. z 13 | 1 970 / 572,1, 1. z 16 |
| `d o` | 243 / 538,5, 8. z 12 | 886 / 300,8, 3. z 12 |

Přímý počet jinou cestou (bez skriptu, jen součet dvojic znaků ve slovech ruky 1) dá tatáž čísla: `ol` 1 970 proti 572,1, `ok` 1 169 proti 384,5, `od` 886 proti 300,8, `ar` 504 proti 177,4.

Pořadí dvojice mezi srovnávacími v procentech (0 nejníž, 100 nejvýš), medián přes podoby:

| míra, ruka | `o d` | `l o` | `s y` | `f o` | `a r` | `o k` | `l y` | `y f` | `d o` | `o l` |
|---|---|---|---|---|---|---|---|---|---|---|
| vedle sebe, psané pořadí, ruka 1 | 76 | 63 | 88 | 91 | 85 | 88 | 83 | 70 | 42 | 96 |
| vedle sebe, psané pořadí, ruka 2 | 69 | 52 | 85 | 71 | 95 | 89 | 79 | 81 | 45 | 84 |
| vedle sebe, psané pořadí, ruka 3 | 71 | 47 | 83 | 62 | 91 | 88 | 77 | – | 53 | 72 |
| vedle sebe, psané pořadí, celý text | 74 | 39 | 85 | 72 | 91 | 90 | 75 | 81 | 50 | 85 |
| vedle sebe, obrácené pořadí, ruka 1 | 42 | 96 | 31 | 95 | 86 | 63 | 22 | 79 | 76 | 63 |
| poslední dva znaky slova, ruka 1 | 91 | 50 | 88 | – | 85 | 90 | 84 | – | 29 | 82 |
| první dva znaky slova, ruka 1 | 72 | 62 | 83 | 91 | 96 | 85 | 73 | 50 | 48 | 84 |
| záměna kdekoli ve slově, ruka 1 | 34 | 49 | 38 | 38 | 21 | 66 | 42 | 46 | 34 | 49 |

Jednotlivé dvojice nejsou na kraji pořadí častěji než libovolná dvojice častých znaků: v nejnižší nebo nejvyšší desetině pořadí ve všech podobách je 38 z 744 posuzovaných políček „dvojice × míra × ruka“ (5,1 %), u libovolné dvojice 1 493 z 20 466 (7,3 %). U f66r 28 z 672 (4,2 %).

### Oblek u dvou dvojic z příkladů na kole

Slova o čtyřech glyfech a víc, která začínají prvním znakem a končí oběma v kterémkoli pořadí; viděno / čekáno ze součinu okrajů:

| dvojice | ruka 1, jak je psán | celý text, jak je psán |
|---|---|---|
| `o d` (`o…od`, `o…do`) | 14 / 14,0 | 22 / 33,0 |
| `l o` (`l…ol`, `l…lo`) | 5 / 4,9 | 36 / 65,3 |
| `o l` (`o…ol`, `o…lo`) | 228 / 162,7 | 397 / 371,3 |

Oba rámy z kola jsou v textu tak časté, jak dá náhoda, nebo vzácnější (totéž co I68).

### Skupiny z f66r

Hladina skupiny v šesti podobách (rozsah) a p:

| míra | ruka 1 | ruka 2 | ruka 3 | ruka 5 | celý text |
|---|---|---|---|---|---|
| záměna kdekoli ve slově | 0,64 až 0,69 (0,088 až 0,205) | 0,66 až 0,76 (0,024 až 0,111) | 0,68 až 0,74 (0,014 až 0,072) | 0,57 až 0,72 (0,074 až 0,438) | 0,68 až 0,77 (0,009 až 0,088) |
| vedle sebe ve slově, psané pořadí | 0,49 až 0,54 (0,792 až 0,938) | 0,43 až 0,49 (0,509 až 0,912) | 0,43 až 0,54 (0,494 až 0,936) | 0,39 až 0,46 (0,452 až 0,798) | 0,46 až 0,56 (0,632 až 0,984) |
| šev: konec slova, začátek dalšího | 0,45 až 0,53 (0,694 až 0,983) | 0,49 až 0,61 (0,447 až 0,980) | 0,50 až 0,57 (0,579 až 0,996) | jedna podoba, 0,46 | 0,44 až 0,51 (0,607 až 0,978) |

Jediná rodina f66r, která drží v aspoň pěti podobách: záměna kdekoli u ruky 3 (hladiny 0,68 / 0,71 / 0,71 / 0,71 / 0,74 / 0,74, medián p 0,025, násobeno rodinami 1).

Záměna kdekoli po dvojicích: pořadí v procentech (medián přes podoby) a počet společných rámů v celém textu, jak je psán (viděno / čekáno, pořadí shora):

| dvojice | ruka 1 | ruka 2 | ruka 3 | celý text | společných rámů, celý text |
|---|---|---|---|---|---|
| `y o` | 84 | 88 | 85 | 83 | 512 / 710,8, 3. z 15 |
| `s sh` | 50 | 67 | 83 | 67 | 92 / 36,1, 2. z 3 |
| `y d` | 54 | 75 | 81 | 74 | 240 / 352,9, 5. z 18 |
| `d o` | 34 | 33 | 60 | 46 | 261 / 573,6, 15. z 25 |
| `sh y` | 68 | 72 | 78 | 85 | 92 / 144,6, 3. z 9 |
| `d s` | 83 | 92 | 90 | 90 | 279 / 88,0, 1. z 6 |
| `s f` | 50 | 46 | 21 | 44 | 40 / 8,0, 3. z 5 |
| `r t` | 94 | 94 | 88 | 90 | 124 / 86,4, 4. z 32 |

Co to může být: `y`, `o`, `d`, `s`, `sh` jsou znaky, kterými slova a řádky začínají a které se před stejným zbytkem slova střídají; sloupec znaků na f66r by pak byl výčet takových znaků, ne dvojice sousedů. Je to čtení po prohlédnutí čísel.

### Ruka proti ruce (kolo)

Rozdíl hladin v šesti podobách, v závorce p:

| míra | ruka 1 minus ruka 2 | ruka 1 minus ruka 3 | ruka 2 minus ruka 3 |
|---|---|---|---|
| vedle sebe ve slově, psané pořadí | −0,02 až +0,05 (0,598 až 0,814) | +0,04 až +0,10 (0,279 až 0,786) | −0,02 až +0,05 (0,419 až 0,800) |
| záměna kdekoli ve slově | −0,07 až +0,06 (0,377 až 0,899) | −0,09 až −0,02 (0,269 až 0,632) | −0,09 až +0,00 (0,175 až 0,806) |
| políček s p < 0,05 | 2 | 7 | 1 |
| měr, které drží v aspoň pěti podobách | 0 z 56 | 0 z 56 | 0 z 56 |

## Kontrola

**Test sám.** Sada kola přesazená na jiné znaky (falešné kolo) na nezměněném textu ruky 1, deset přesazení každého druhu, všech 56 měr a šest podob:

| přesazení | co | políček | p < 0,05 | p < 0,01 |
|---|---|---|---|---|
| na libovolné znaky | hladina | 1 286 | 4,7 % | 0,8 % |
| na libovolné znaky | rozptyl | 1 286 | 5,5 % | 1,3 % |
| na podobné znaky | hladina | 2 019 | 6,4 % | 1,2 % |
| na podobné znaky | rozptyl | 2 019 | 5,9 % | 1,3 % |

Test tedy nenachází víc, než má; sada na podobných znacích (jako je kolo) je lehce nad 5 %.

**Zasazené pravidlo.** Do textu ruky 1 (podoby jak je psán, samostatná slova, bucket) jsem zasadila pravidla sady: v podílu řádků (stránek, prvních řádků odstavců) se pravidlo dodrží v 80 % příležitostí. Dvě sady: dvojice kola samy („kdyby dvojice kola byly pravidla té síly, viděly bychom to?“) a falešné kolo `a sh`, `n a`, `s l`, `ckh a`, `ii r`, `a k`, `n l`, `l ckh`, `sh a`, `a n`. Nejdřív pětina; když ji míra viděla (medián p hladiny nebo rozptylu pod 0,025), zkusila se dvacetina, jinak všechno (u stránek polovina). Tabulka říká nejslabší podíl, při kterém test pravidlo viděl; „ne“ = při žádném ze dvou zkoušených podílů; „už bez zásahu“ = sada v míře vybočuje i v nezměněném textu.

| zasazené pravidlo | míra | test skupiny: kolo | test skupiny: falešné kolo | rozdíl proti ruce 2: kolo | rozdíl proti ruce 2: falešné kolo |
|---|---|---|---|---|---|
| za a uvnitř slova piš b; v podílu řádků | vedle sebe ve slově | už bez zásahu | 0,20 | ne | 0,20 |
| slovo s předposledním a ukonči -b; v podílu řádků | poslední dva znaky slova | 0,05 | 1,00 | ne | 1,00 |
| slovo na a- pokračuj znakem b; v podílu řádků | první dva znaky slova | 0,05 | 1,00 | ne | 0,20 |
| po slově na -a začni další slovo b-; v podílu řádků | šev | 0,20 | 0,05 | ne | 0,05 |
| slovo na a- ukonči -b; v podílu řádků | kraje slova | 1,00 | 0,05 | ne | ne |
| po slově na a- začni další b-; v podílu řádků | začátky dvou slov za sebou | 0,20 | 0,05 | 0,05 | 0,05 |
| po slově na -a ukonči další -b; v podílu řádků | konce dvou slov za sebou | 0,20 | už bez zásahu | ne | ne |
| pod řádkem na a- začni řádek b-; v podílu řádků | začátky dvou řádků pod sebou | 1,00 | 1,00 | 1,00 | ne |
| řádek na a- ukonči -b; v podílu řádků | kraje řádku | 1,00 | ne | ne | ne |
| za a uvnitř slova piš b; jen u prvního slova | vedle sebe ve slově; první slovo řádku | ne | 0,20 | ne | 0,05 |
| za a uvnitř slova piš b; jen u posledního slova | vedle sebe ve slově; poslední slovo řádku | ne | 0,20 | ne | 0,20 |
| za a uvnitř slova piš b; v prvních řádcích odstavců | vedle sebe ve slově; první řádek odstavce | ne | 0,20 | ne | 0,20 |
| za a uvnitř slova piš b; v podílu stránek | vedle sebe ve slově; kolísání mezi stránkami | ne | ne | ne | ne |
| šev; jen u prvního slova | šev; první slovo řádku | 1,00 | 0,20 | ne | ne |
| šev; jen u posledního slova | šev; poslední slovo řádku | ne | 0,05 | ne | ne |
| šev; v prvních řádcích odstavců | šev; první řádek odstavce | ne | 0,20 | ne | ne |
| šev; v podílu stránek | šev; kolísání mezi stránkami | ne | 0,20 | ne | ne |
| kraje slova; jen u prvního slova | kraje slova; první slovo řádku | 1,00 | ne | ne | ne |
| kraje slova; jen u posledního slova | kraje slova; poslední slovo řádku | 0,20 | ne | ne | ne |
| kraje slova; v prvních řádcích odstavců | kraje slova; první řádek odstavce | 1,00 | ne | ne | ne |
| kraje slova; v podílu stránek | kraje slova; kolísání mezi stránkami | ne | ne | ne | ne |
| a piš b kdekoli ve slově; v podílu řádků | záměna kdekoli ve slově | 1,00 | 0,20 | 1,00 | 0,05 |
| a piš b kdekoli ve slově; v podílu řádků | dvojčata na téže stránce | ne | ne | ne | ne |
| a piš b kdekoli ve slově; v podílu řádků | dvojčata v témže řádku | ne | ne | ne | 0,05 |
| a piš b kdekoli ve slově; v podílu řádků | dvojčata v řádcích pod sebou | ne | ne | ne | ne |
| koncové a piš b; v podílu řádků | záměna na konci slova | ne | ne | ne | ne |
| koncové a piš b; v podílu řádků | záměna kdekoli ve slově | ne | ne | ne | ne |
| koncové a piš b; v podílu řádků | dvojčata na téže stránce | ne | ne | ne | ne |
| koncové a piš b; v podílu řádků | dvojčata v témže řádku | ne | 0,20 | ne | ne |
| koncové a piš b; v podílu řádků | dvojčata v řádcích pod sebou | ne | ne | ne | ne |
| počáteční a piš b; v podílu řádků | záměna na začátku slova | ne | ne | ne | 0,20 |
| počáteční a piš b; v podílu řádků | záměna kdekoli ve slově | ne | ne | ne | 1,00 |
| počáteční a piš b; v podílu řádků | dvojčata na téže stránce | ne | ne | ne | ne |
| počáteční a piš b; v podílu řádků | dvojčata v témže řádku | ne | ne | ne | 0,20 |
| počáteční a piš b; v podílu řádků | dvojčata v řádcích pod sebou | ne | ne | ne | ne |
| počáteční a piš b; jen první slovo | dvojčata: tvar s b místo a; první slovo řádku | ne | ne | ne | ne |
| koncové a piš b; jen poslední slovo | dvojčata: tvar s b místo a; poslední slovo řádku | ne | 0,20 | ne | ne |
| a piš b kdekoli; v prvních řádcích odstavců | dvojčata: tvar s b místo a; první řádek odstavce | ne | ne | ne | ne |
| koncové a piš b; v podílu stránek | dvojčata: podíl tvarů; kolísání mezi stránkami | ne | 0,20 | ne | ne |
| za slovo s a napiš jeho dvojče s b; v podílu řádků | dvojčata v témže řádku | 0,20 | 0,05 | 0,20 | ne |
| za slovo s a napiš jeho dvojče s b; v podílu řádků | dvojčata na téže stránce | 0,20 | 0,20 | ne | ne |
| pod slovo s a napiš jeho dvojče s b; v podílu řádků | dvojčata v řádcích pod sebou | 0,20 | 0,05 | ne | 0,05 |
| pod slovo s a napiš jeho dvojče s b; v podílu řádků | dvojčata na téže stránce | 0,20 | 0,20 | ne | ne |
| slovo oblékni: a + střed + a a b; jedno v podílu řádků | oblek | ne | 1,00 | ne | ne |
| slovo oblékni: a + střed + a a b; jedno v podílu řádků | oblek při stejném středu | ne | 1,00 | ne | ne |

Několik řádků s čísly (hladina, v závorce p hladiny; medián přes tři podoby):

| zasazené pravidlo a míra | sada | bez zásahu | pětina řádků | druhý podíl | zamíchané |
|---|---|---|---|---|---|
| za a piš b uvnitř slova; vedle sebe ve slově | falešné kolo | 0,44 (0,516) | 0,85 (0,001) | dvacetina: 0,74 (0,026) | na pořadí slov nezávisí |
| za a piš b uvnitř slova; vedle sebe ve slově | kolo | 0,79 (0,012) | 0,85 (0,002) | dvacetina: 0,82 (0,003) | na pořadí slov nezávisí |
| po slově na -a začni další b-; šev | kolo | 0,71 (0,081) | 0,83 (0,014) | dvacetina: 0,73 (0,058) | 0,50 (0,749) |
| po slově na -a začni další b-; šev | falešné kolo | 0,29 (0,075) | 0,94 (3,4e-05) | dvacetina: 0,83 (0,005) | 0,67 (0,174) |
| za slovo napiš jeho dvojče; dvojčata v témže řádku | kolo | 0,36 (0,314) | 0,86 (0,005) | dvacetina: 0,78 (0,053) | 0,58 (0,598) |
| a piš b kdekoli; záměna kdekoli | kolo | 0,41 (0,590) | 0,55 (0,601) | všude: 0,78 (0,005) | na pořadí slov nezávisí |
| koncové a piš b; záměna na konci slova | kolo | 0,36 (0,413) | 0,55 (0,896) | všude: 0,42 (0,715) | na pořadí slov nezávisí |
| slovo oblékni; oblek | kolo | 0,42 (0,436) | 0,65 (0,212) | všude: 0,73 (0,042) | na pořadí slov nezávisí |
| slovo oblékni; oblek | falešné kolo | bez čísla | 0,78 (0,033) | všude: 0,85 (0,012) | na pořadí slov nezávisí |

Co kontrola říká:

- **Sousedství, šev, začátky a konce sousedních slov a dvojčata psaná vedle sebe nebo pod sebou test vidí,** u kola při pětině řádků, u falešného kola většinou už při dvacetině. Záporný výsledek u těchhle měr tedy něco váží: pravidlo „po slově na `-o` začni další slovo `d-`“ dodržované v pětině řádků by vidět bylo, a není (šev u kola 0,66 až 0,73 u ruky 1, p 0,077 až 0,183; u rukou 2 a 3 a v celém textu 0,58 až 0,67).
- **Záměnu test u kola nevidí.** Pravidlo „koncové a piš b“ v pětině řádků posune hladinu kola z 0,36 na 0,55, tedy na střed, a při pravidle platném všude je 0,42. Záměnu kdekoli vidí až při pravidle platném všude (0,78). Důvody: dvojice znaků se v zaměnitelnosti od přírody liší víc, než kolik takové pravidlo přidá; kolo má obě pořadí (`o d` i `d o`, `l o` i `o l`), takže se pravidla navzájem ruší; a pravidlo, které dá znak tam, kde jinak nestojí (koncové `y` → `f`), nemá mezi podobnými znaky s čím srovnat. Záporný výsledek u záměny je tedy slabý, stejně jako byl v I37.
- **Oblek test u kola nevidí** ani při jednom oblečeném slově v každém řádku (0,73, p 0,042 proti prahu 0,025); číslo má u obleku nejvýš 6 dvojic z 10 a ve dvou podobách textu ruky 1 méně než čtyři. Slabé.
- **Míry podle místa** (první a poslední slovo řádku, první řádek odstavce) u kola nevidí zásah většinou ani při plné síle; u falešného kola při pětině. Kolísání mezi stránkami nevidí skoro nic. Slabé.
- **Tvar dvojčat podle místa** je míra, která s pořadím dvojice mění znaménko, a v sadě s oběma pořadími se v hladině ruší; čte se jen z rozptylu a ani ten zásah u kola neviděl. Slabé.
- **Rozdíl proti ruce 2 není citlivější než test jedné ruky,** jak jsem čekala; líp vidí jen záměnu u falešného kola (dvacetina místo pětiny). Že se ruka 1 od ruky 2 v sousedství neliší (+0,04), má váhu jen do té míry, že zásah v pětině řádků by rozdíl u falešného kola zvedl na +0,31 (p 0,002), u kola samotného jen na +0,10 (p 0,231).
- **Zamíchání** (zasazený text se slovy rozdanými znovu) vrátí míry, které stojí na pořadí slov, ke středu: šev 0,50, dvojčata v řádku 0,58.

## Co vyšlo a co ne

Vyšlo:

- Dvojice z kola jsou v psaném pořadí znaky, které ve slovech stojí vedle sebe: nad středem svých srovnávacích dvojic leží u ruky 1 devět dvojic z deseti a v celém textu osm; `o l`, `o k`, `o d`, `a r` jsou u ruky 1 mezi prvními třemi. Nejníž je `d o` (42 u ruky 1) a `l o` (39 v celém textu), tedy obrácené čtení týchž znaků, které trojice `d o l` do sady přidává.
- Stejně silně to platí pro poslední dva znaky slova (0,63 až 0,79) i pro první dva (0,73 až 0,81): nejde jen o koncovky. Ty dvě míry jsem přidala až po prvním běhu, když sousedství vyšlo.
- Platí to u všech rukou stejně.

Nevyšlo:

- Šev mezi slovy (první značka jako konec slova, druhá jako začátek dalšího): 0,66 až 0,73 u ruky 1, nikde p pod 0,05. To je hypotéza 5 v podobě „dvojice jako šev“ a kontrola by pravidlo v pětině řádků viděla.
- Kraje téhož slova, začátky a konce sousedních slov, začátky řádků pod sebou, kraje řádku: kolem středu.
- Záměna a dvojčata: u kola pod středem, bez vybočení. Oblek: kolem středu; `o…od` a `l…ol` jsou v textu tak časté, jak dá náhoda, nebo vzácnější.
- Nic se nemění podél řádku, odstavce ani mezi stránkami tak, aby to drželo. Nejblíž: sousedství je u kola v prvním slově řádku a v prvním řádku odstavce slabší než jinde (0,27 až 0,33, p 0,051 až 0,178, a 0,24 až 0,30, p 0,039 až 0,109, ruka 1), ale v pěti podobách pod 0,05 není a kontrola říká, že tahle míra u kola nevidí.
- U jednotlivých dvojic se opakuje jedna věc napříč rukama: počet `od` uvnitř slov kolísá mezi stránkami víc než u srovnávacích dvojic (pořadí 93 až 98 % u rukou 2, 3, 5 a celého textu). Jedno políčko z mnoha a nejspíš obliba archu (H17).

Jak to čtu. Skupiny značek na kole vypadají v textu jako kusy obyčejných slov psané s mezerami (`ar` a `ol` jsou samy běžná slova, I37; `d o l` je `dol`), ne jako zápis „piš jedno místo druhého“. Sedí to s I38 (značka a první znak slova za ní k sobě patří jako sousedé uvnitř slova). Jako přepisovací pravidlo by to šlo číst jen tak, že pravidlo říká „za první znak napiš druhý“, a to je totéž co obyčejná stavba slova. Čtení „první znak se nahrazuje druhým“ tohle měření nepodporuje, ale ani nevyvrací, protože záměnu vidí špatně.

## Meze

- Záporné výsledky u záměny, obleku, měr podle místa a kolísání mezi stránkami jsou slabé: kontrola je u kola v realistické síle neviděla.
- Srovnávacích dvojic je málo (3 až 36), u dvojic se `s` tři až čtyři; pořadí jedné dvojice je hrubé a o jednotlivé dvojici test skoro nic neříká. Váhu má jen skupina.
- Sada kola má deset měřitelných dvojic a `o` je v šesti z nich; přesazení na jiné znaky to drží, ale deset dvojic je deset dvojic.
- Co je „podobný znak“ (čtyřikrát, 0,3) jsem nastavila podle tabulky znaků před prvním během a neměnila. Jiné meze dají jiné srovnávací sady; nezkoušela jsem je.
- Přístroj jsem po kontrole dvakrát upravila: dvojice dostane číslo i tehdy, když je čekáno pod 2, ale viděno aspoň 5 (jinak byl oblek a kraj řádku bez čísla); kontrola čte i rozptyl a běží i na kole samotném; přibyly dvě míry (poslední a první dva znaky slova) a test ruka proti ruce. Hlavní výsledek je v první i v poslední verzi stejný (první běh: 0,77 až 0,80 u ruky 1).
- Ruka 5 má bez f66r 569 až 723 slov a 12 častých znaků; o písaři listu f66r test neříká skoro nic.
- Text se bere po glyfech přepisu; `sh` a `ch`, `k` a `t`, `f` a `p` jsou zvlášť. Jestli značka `s` na kole je týž znak jako `s` v textu (na kole jsou `r` a `s` dva háčky), tady neřeším.
- Pravidlo, které platí jen v některém stavu a stav není řádek, stránka ani první řádek odstavce, tyhle míry nevidí. Pravidlo, které mění kus slova (ne jeden znak), taky ne.
- Bez nezávislé recenze. Hlavní čísla (počty dvojic znaků ve slovech) jsem ověřila přímým počtem jinou cestou.

## Co bych zkoušela dál

1. **Záměnu jinak.** Místo „kolik rámů nosí oba znaky“ se dívat, jestli je tvar s druhým znakem vázaný na stav: řádky pod stejným znakem na začátku, stránky, archy. Tedy test, který vidí význam (jako `scripts/archive/analysis/state_from_seam.py`), ne četnost; a pravidlo zasadit do textu, který kolo se stavem opravdu generuje.
2. **Sloupec f66r jako výčet zaměnitelných znaků.** Stopa říká, že skupiny z f66r jsou znaky, které se před stejným zbytkem slova střídají. Dá se předpovědět a změřit zvlášť: jestli slovo sloupce (`rary`, `fary`, `dary`) se svými znaky (`y o`, `y o`, `f 169`) dá existující slova po dosazení na začátek; rychlý počet v I71 říká, že ne, ale byl bez skriptu.
3. **Skupiny značek jako slova s mezerami.** Když jsou `a r`, `o l`, `d o l` kusy běžných slov, měly by se dát najít v textu jako slova psaná přes nejistou mezeru (`o,l`, `a,r`) častěji než jiné dvojice; a na skenech změřit, jestli jsou mezery mezi značkami na kole stejné jako mezi slovy, nebo menší.
4. **Širší srovnání.** Totéž s jinými mezemi podobnosti (dvakrát, 0,2; bez podmínky místa) a se sloučenými volnými tvary, aby bylo vidět, jestli sousedství drží i pak.
5. **Nezávislá recenze** skriptu a těchto poznámek.

## Soubory

`scripts/archive/analysis/mark_pairs_in_text.py`, `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run.txt` (konečný běh, 299 s na Raspberry Pi 5, bez `Pool`), `data/results/2026-10-08_mark_pairs_in_text/mark_pairs_in_text_run_first.txt` (první verze: 52 měr, práh jen podle čekaného počtu, kontrola jen na falešných kolech).
