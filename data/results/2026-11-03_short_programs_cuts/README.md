# 2026-11-03 short_programs_cuts

```toml
jmeno = "short_programs_cuts"
datum = 2026-11-03
co = "Pevné řezy jako rodiny: položka pod nití se v programu řeže vždy jedním pravidlem (34 pravidel bez volby, každé samostatná rodina); kontrolní čísla na f58r, řezy řízené stavem, seznam programů a cena, praktický test; sousední slova f58r lišící se jen počtem e/i."
otazka = "Kolik slov f58r napíšou programy s pevným řezem, kolika způsoby, jdou oil, okain, qokain, daiin, chol, shol, a přečte lamač plant s pevným řezem?"
mira = "Napsatelné slovo = některý program (1 až 3 kroky, P-A, mezera letter) pod některým nastavením v jednom kvadrantu má kusy, které ho složí; podíl z 373 slov f58r. Jedním způsobem = některý / každý takový program a nastavení ho složí jediným rozkladem. Praktický test: práh practical.py (až na duplikáty >= 0,85, přesně >= 0,70)."
nula = "Žádná: počet, co pravidlo umí napsat; volné řezy (thread, free) vedle jako srovnání, které čte cokoli."
kontrola = "Celé položky přes všechny kusy kola 0,614 = 61,4 % z README lamače (sedí). Praktický test: 12 plantů programu brány s pevným řezem unit, afterx, last2, příznivý a platný los, bez chyb písaře."
skript = "scripts/bruteforcers/short_programs/cut_families.py"
commit = "5617b356"
verdikt = "platí jako počet; zčásti jako čtení"
vysledek = "Žádné pevné pravidlo samo nenapíše oil vedle okain/qokain kromě znaku pod nití (sign), který skládá slovo znak po znaku. Pravidla podle niti píšou hodně slov: unit 95 %, wprev2 93 %, before 83 %; celé položky 42 %. Řez řízený stavem 'první kus slova od začátku položky po niť, zbytek znak pod nití' píše 97 % slov a jedním nastavením oil, okain, qokain i qokaiin. Praktický test: čitelně na obrazovce 10 z 12 plantů (unit 4/4, afterx 4/4, last2 příznivý 2/2, platný 0/2 při čitelném pravém klíči). f58r má 2 dvojice sousedních slov lišících se jen e/i (ar/air, chal/cheal), 5 do vzdálenosti 3."
fakta = ["I263", "I264"]
soubory = ["coverage_run.txt", "list_run.txt", "cost_run.txt", "practical_cuts_run.txt", "practical_cuts_rows.jsonl", "ei_neighbours.tsv"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, řezy, 3. 11. 2026)"
```

**Co se dělalo.** RemoteFox 3. 11.: „souhlasím že bysme měli používat pevný řez, akorát nevím který“, „nevím jak vezmeš v textu věci jako oil když nemůžeš udělat divné řezy“, „v textu pak kolem toho budou okainy a tak dál, kde to zase používá skoro celá slova“. Pevný řez je výstup programu: položka, na kterou padne niť, se v celém programu řeže jedním pravidlem (`steps.FIXED_CUTS`). Vyjmenovaná jsou všechna pravidla, která jdou říct bez volby; žádné se nevybírá. Text: jeho čtení f58r, `sh` a `ch` znaky kola.

**Pravidla** (délka podle niti napřed, pak okno kolem niti, pak pevná délka od okraje položky):

| pravidlo | co písař opíše | slov f58r: pevný kvadrant / kvadrant po písmeni / všechny kusy | jedním způsobem u některého / u každého | oil okain qokain qokaiin daiin chol shol | programů | jádro-hodin |
|---|---|---|---|---|---|---|
| `item` | celá položka | 0,421 / 0,483 / 0,614 | 0,421 / 0,383 | − − − − + − + | (vlna w1) | |
| `sign` | znak pod nití | 0,981 / 0,997 / 1,000 | 0,979 / 0,920 | + + − − + + + | (vlna w1) | |
| `run` | běh značek | 0,268 / 0,268 / 0,456 | 0,260 / 0,249 | − − − − + − − | (vlna w1) | |
| `before` | od začátku po niť včetně | 0,831 / 0,895 / 0,992 | 0,828 / 0,531 | − − − − + + + | 517 | 4,9 |
| `after` | od niti do konce | 0,582 / 0,606 / 0,692 | 0,579 / 0,263 | − − − − + − + | 517 | 4,2 |
| `beforex` | před nití, bez znaku pod nití | 0,295 / 0,517 / 0,786 | 0,287 / 0,279 | − − − − − − + | 157 | 0,4 |
| `afterx` | za nití do konce | 0,349 / 0,362 / 0,397 | 0,349 / 0,322 | − − − − + − − | 153 | 0,8 |
| `unit` | jednotka pod nití (rodina `a` celá) | 0,952 / 0,957 / 0,957 | 0,952 / 0,491 | − − − + + + + | 501 | 6,8 |
| `unitbefore` | od začátku do konce jednotky pod nití | 0,729 / 0,812 / 0,954 | 0,724 / 0,523 | − − − − + + + | 301 | 1,7 |
| `unitafter` | od začátku jednotky pod nití do konce | 0,576 / 0,592 / 0,665 | 0,576 / 0,263 | − − − − + − + | 513 | 6,2 |
| `wnext2` | znak pod nití a další | 0,863 / 0,877 / 0,933 | 0,861 / 0,386 | − + + + + + + | 516 | 6,3 |
| `wprev2` | předchozí a znak pod nití | 0,925 / 0,968 / 1,000 | 0,925 / 0,397 | − + + + + + + | 517 | 6,3 |
| `waround3` | předchozí, pod nití, další | 0,735 / 0,775 / 0,845 | 0,735 / 0,456 | − + + − + − + | 518 | 7,0 |
| `first1` .. `first6` | prvních n znaků | 0,694, 0,496, 0,418, 0,440, 0,421, 0,421 (pevný kvadrant) | | `first1`: chol, shol; `first2`, `first3`: shol; `first4` až `6`: daiin, shol | 3 066 | 20,3 |
| `last1` .. `last6` | posledních n znaků | 0,375, 0,520, 0,493, 0,437, 0,424, 0,421 | | `last1`: shol; `last2`: okain, shol; `last3` až `6`: daiin, shol | 3 065 | 19,5 |
| `dropfirst1` .. `6` | bez prvních n | 0,000 až 0,193 | | nic kromě daiin u n = 2 | 844 | 1,2 |
| `droplast1` .. `6` | bez posledních n | 0,003 až 0,123 | | nic | 844 | 0,0 |
| `thread` (srovnání) | každý úsek přes niť | 1,000 / 1,000 / 1,000 | 0,992 / 0,029 | všechna | | |
| `free` (srovnání) | každý úsek | 1,000 / 1,000 / 1,000 | 0,791 / 0,029 | všechna | | |

Plné řádky s mediánem rozkladů přes všechny kusy v `coverage_run.txt`. „Pevný kvadrant“ je přesně, co napíše některý program s pevným kvadrantem; „kvadrant po písmeni“ dovolí každému písmenu jiný kvadrant, je to horní mez všech cest a `any`. `first5`, `first6`, `last6` jsou skoro celá položka (položky mají nejvýš 7 znaků).

**Jedno pravidlo, `oil` i `okain` zároveň** (některý program pod jedním nastavením a kvadrantem): z pevných jen `sign`, který skládá každé slovo znak po znaku (a volné řezy). `oil` jiné pevné pravidlo nenapíše vůbec: samotné `i` dá jen znak pod nití z `aiin`; `unit` bere rodinu `a` celou. `qokain` napíše `wnext2`, `wprev2`, `waround3`, `qokaiin` k tomu `unit`.

**Řezy řízené stavem** (jako cesty po kvadrantech; hlavní pravidla `item`, `sign` a 7 podle niti = 9). Změřené dvě rodiny, pevný kvadrant:

| rodina | kolik | nejvíc slov f58r | píše oil s okain/qokain jedním nastavením |
|---|---|---|---|
| první kus slova A, zbytek B (návrat na začátku slova) | 72 | `unit`→`sign` 0,981; `before`→`sign` 0,968; `unitbefore`→`sign` 0,968 | `before`→`sign` a `unitbefore`→`sign`: oil, okain, qokain, qokaiin; s `sign` jako B dalších 5: oil a okain |
| A a B se střídají po písmeni, start volný | 36 | `sign`/`unit` 0,976; `sign`/`before` 0,938 | `sign`/`after`: oil a okain |

U každé rodiny s `sign` je volnost hlavně ve znaku pod nití (slovo skládané znak po znaku), ne v řezu. Nezměřené, jen spočtené: první kus řádku A, zbytek B (72); střídání po slově a po řádku (72; po slově je slovo celé jedním pravidlem, pokrytí slova = sjednocení dvou pevných); posloupnosti délky 2 od začátku slova nebo řádku (216); cykly délky 3 (720, s návratem 2 160); řez podle posledního opsaného kusu (délka 1 nebo víc → A / B: 72; šibenice v kusu → A / B: 72); pravidlo podle kvadrantu cesty (9^4 = 6 561); podle místa řady 9^17 nejde vyjmenovat. Čtení řezů řízených stavem ve VM není postavené (chce registr fáze řezu jako cesta po kvadrantech).

**Seznam programů** (`list_run.txt`, `scripts/short_programs_w1cut.json`): 12 029 programů s pevným řezem, knihy různé navzájem i od vlny w1 (celé položky), pevný kvadrant i `any`; 2 629 základů pro cesty. Mezera `letter`, P-A.

**Cena** (`cost_run.txt`, jedno jádro x86, vzorek: levný stupeň na 10 programech rodiny, plné čtení 1 na rodinu, čas plného čtení zprůměrovaný přes rodiny téhož druhu: 48 s pevný kvadrant a `any`, 84 s cesty; hrubé): všechna pravidla s pevným kvadrantem a `any` 86 jádro-hodin, z toho pravidla podle niti a okna 45. Cesty po kvadrantech nad základy s řezem: odstavec 25,5; +1/−1/+2 po písmeni, slově, řádku 173; řízené 221; cykly do periody 4 4 199; posloupnosti od začátku slova či řádku 25 703. Celkem 30 407.

**Vlna 1** (RemoteFox 3. 11.: „jo, pusť. zkusíme“; „opiš dva nebo tři znaky pod nití, v podstatě odřízni nití doprava nebo doleva“): pravidla podle niti a okna (`before`, `after`, `beforex`, `afterx`, `unit`, `unitbefore`, `unitafter`, `wnext2`, `wprev2`, `waround3`) v jednom kvadrantu (2 581 programů) a `any` (1 629), k tomu jeden kvadrant na odstavec nad jejich 903 základy; pravidla od okraje položky (`first`, `last`, `drop…`) ne. Úlohy, cena a změřený čas jsou v [README cest](../2026-11-03_short_programs_walks/README.md), oddíl „Vlna 1“.

**Praktický test** (`practical_cuts_run.txt`; plant = program brány `q1+next2+thread4` s výstupem řezaným pravidlem, lamač prohledává rodinu toho pravidla a nezná program, klíč ani nastavení):

| plant | čitelně na obrazovce | místo | pravý klíč čitelný |
|---|---|---|---|
| `unit`, příznivý | 2/2 | 1, 1 | 2/2 |
| `unit`, platný | 2/2 | 1, 1 (pravý program 1. a 4.) | 2/2 |
| `afterx`, příznivý | 2/2 | 1, 1 | 2/2 |
| `afterx`, platný | 2/2 | 1, 1 | 2/2 |
| `last2`, příznivý | 2/2 | 1, 1 | 2/2 |
| `last2`, platný | 0/2 | | 2/2 (lamač 0,900 / 0,620 a 0,848 / 0,691, pod prahem přesně) |

Příklad (`unit`, příznivý 1): pravda `tre tpu resai iepecer unt prpt ercu`, čteno `tre tou resai ieoener unt orot ercu`.

**Meze.** Lamač v testu prohledává jen rodinu pravidla, kterým se psalo; jestli pravé pravidlo vyhraje mezi 34 rodinami, test neříká. Bez chyb písaře. Cena má jedno plné čtení na rodinu. Rozklady počítají i alternativní zápisy slova (lavice) jako různé cesty.

**Sousední slova lišící se jen počtem `e` nebo `i`** (`ei_neighbours.tsv`, materiál pro krok e/i; slovo bez všech `e` a `i` stejné, slova různá, v odstavci po sobě i přes konec řádku): vedle sebe 2 dvojice, `ar` / `air` (f58r.16, slova 1 a 2) a `chal` / `cheal` (f58r.29, slova 9 a 10); do vzdálenosti 3 slov ještě `shar` / `sheear` (f58r.12 / f58r.13), `cheal` / `chal` (f58r.13), `cheky` / `cheekey` (f58r.24 / f58r.25).
