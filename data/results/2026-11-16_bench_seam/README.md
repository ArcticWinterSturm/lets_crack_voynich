# 2026-11-16 bench seam

```toml
jmeno = "bench_seam"
datum = 2026-11-16
co = "Slova, která v holém čtení začínají vysokým znakem (`k`, `t`, `p`, `f`), jsou psaná buď holá (`ty`, `tol`), nebo s vysokým znakem v lavici (`cthy`, `cthol`). Měří se, jestli volbu určuje šev: poslední znak předchozího slova v řádku."
otazka = "Závisí lavice na začátku slova na tom, čím skončilo předchozí slovo?"
mira = "Podíl slov s lavicí na začátku podle posledního znaku předchozího slova (`^` = první slovo řádku). Uvnitř vrstev (totéž holé slovo, táž stránka, obojí): počet slov s lavicí po daném znaku proti tomu, co dává vrstva, když lavice na šev nehledí (Mantel-Haenszel, z)."
nula = "Podíl vrstvy samé. Záporné kontroly: totéž podle prvního znaku NÁSLEDUJÍCÍHO slova; totéž po zamíchání slov uvnitř každé stránky (200krát; šev zmizí, stránka zůstane)."
kontrola = "Záporné kontroly výš jsou tiché. Opakování: jazyk A, jazyk B a čtyři stránky v RemoteFoxově čtení zvlášť. Testy `tests/analysis/test_bench_seam.py`. Zasazený text není: neměří se postup, ale vlastnost šifrového textu."
skript = "scripts/analysis/kolo/bench_seam.py shares | within | sieve"
commit = "viz git log"
verdikt = "platí: lavice na začátku slova se řídí koncem předchozího slova. Po `-n`, `-r`, `-s` je skoro vždy, po `-y` a `-o` zřídka, první slovo řádku ji nemá. Drží uvnitř téhož slova i uvnitř téže stránky, v jazyce A i B."
vysledek = "Jazyk A (1 623 slov začínajících vysokým znakem, 655 s lavicí): po `-n` 0,85, po `-s` 0,87, po `-r` 0,80, po `-l` 0,56, po `-y` 0,32, po `-o` 0,22, první v řádku 0,02 (5 z 294). Uvnitř téhož holého slova: první v řádku 3 proti 33,8 (z −9,5), po `-n` 132 proti 97,5 (z 7,9), po `-r` z 5,9, po `-y` z −6,0. Jazyk B (1 914, 130 s lavicí): po `-n` 0,45, po `-y` 0,08, první v řádku 0,01; uvnitř stránky po `-n` z 10,8, první v řádku z −6,3."
fakta = ["I330"]
soubory = ["shares_run.txt", "within_run.txt", "sieve_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 16. 11. 2026)"
```

## Proč

RemoteFox 14. 11.: „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“. Text píše táž slova obojím způsobem (`cthy` 94krát a `ty` 12krát, `cthol` 52 a `tol` 18, `ckhy` 27 a `ky` 19 v jazyce A). Kdyby lavice nesla stav, mělo by být vidět, na čem její volba závisí.

## Co vyšlo

Jazyk A, slova, která v holém čtení začínají vysokým znakem (`shares_run.txt`):

| předchozí slovo končí na | s lavicí | holé | podíl s lavicí |
|---|---|---|---|
| `-s` | 27 | 4 | 0,87 |
| `-n` | 165 | 29 | 0,85 |
| `-r` | 117 | 29 | 0,80 |
| `-l` | 97 | 76 | 0,56 |
| `-y` | 193 | 404 | 0,32 |
| `-o` | 34 | 119 | 0,22 |
| nic (první slovo řádku) | 5 | 289 | 0,02 |

Jazyk B má lavic na začátku slova málo (130 z 1 914), ale stejný směr: po `-n` 0,45 (30 z 67), po `-o` 0,17, po `-r` 0,15, po `-y` 0,08, po `-l` 0,03, první v řádku 0,01 (7 z 596). Čtyři stránky v RemoteFoxově čtení: 97 slov, 13 s lavicí; první v řádku 0 z 32, po `-y` 6 z 37, po `-l` 4 z 16, po `-r` 2 z 6.

Uvnitř vrstev (`within_run.txt`; z, v závorce počet slov s lavicí proti očekávání vrstvy):

| | jazyk A, totéž holé slovo | jazyk A, táž stránka | jazyk B, totéž holé slovo | jazyk B, táž stránka |
|---|---|---|---|---|
| první v řádku | −9,5 (3 proti 33,8) | −15,1 (5 proti 110,1) | −2,5 | −6,3 (7 proti 36,8) |
| po `-n` | 7,9 (132 proti 97,5) | 11,8 (165 proti 93,3) | 6,0 | 10,8 (30 proti 6,2) |
| po `-r` | 5,9 | 8,7 | 3,2 | 3,3 |
| po `-s` | 3,8 | 4,1 | 2,2 | 1,5 |
| po `-y` | −6,0 | −3,5 | −1,9 | 1,1 |
| po `-o` | −2,4 | −3,7 | 3,5 | 2,9 |

Uvnitř téhož slova a téže stránky zároveň je dat málo, směr drží (jazyk A: první v řádku −2,5, po `-n` 3,7, po `-y` −3,0).

Záporné kontroly: podle prvního znaku následujícího slova je z většinou do 2 (nejvíc 3,8 u posledního slova řádku uvnitř stránky); po zamíchání slov na stránce je průměr z kolem nuly u všech znaků.

## Co to říká

Lavice na začátku slova není vlastnost slova ani stránky: totéž slovo na téže stránce je s lavicí po `-n` a holé po `-y`. Písař (postup) ji píše podle toho, čím skončil předtím, a první slovo řádku, které před sebou nic nemá, ji nedostane. Je to pravidlo se stavem přes šev, a silné: 85 % proti 2 %.

> ?? Hypotéza agentky kola, RemoteFox ji neschválil: tohle je tvrdá podmínka pro každý postup se stavem. Po slově na `n`, `r`, `s` musí postup vydat vysoký znak v lavici, po `y`, `o` a na začátku řádku holý; dá se zadat jako síto před baterií jazyka.

## Na čem ještě záleží

Sonda mimo repo (agentka kola, 16. 11.), jazyk A, s lavicí / všech:

| | `t` | `k` | `p` |
|---|---|---|---|
| po `-n` | 111 / 120 | 33 / 48 | 19 / 22 |
| po `-r` | 72 / 80 | 28 / 43 | |
| po `-l` | 59 / 82 | 16 / 63 | 14 / 18 |
| po `-y` | 121 / 252 | 40 / 281 | 26 / 49 |
| po `-o` | 20 / 54 | 10 / 86 | |

- **Druh vysokého znaku:** `t` jde do lavice při stejném konci předchozího slova mnohem častěji než `k`.
- **Délka předchozího slova:** po slově o jednom znaku lavice skoro není (5 ze 76; po slově `y` 0 z 37, po `o` 1 z 30), stejně jako na začátku řádku. Po dvou znacích 29 ze 71, po třech 69 z 203, po čtyřech 159 z 323, po pěti 194 z 314, po šesti a víc 194 z 342.
- **Předchozí slovo:** po `daiin` 68 ze 73, po `chor` 20 z 25, po `chol` 24 z 39, po `chy` 7 ze 40, po `chey` 8 z 37, po `sho` 8 z 33.
- **Poslední dva znaky:** `-in` 163 z 191, `-or` 79 ze 102, `-ar` 30 z 36, `-os` 14 z 16, `-ol` 82 ze 152, `-dy` 31 z 64, `-ey` 71 z 230, `-hy` 42 ze 155.

> ?? Hypotéza agentky kola, RemoteFox ji neschválil: v řadě prstence 2 (`o l d r v x k m f/p 169v t s 170 171 y e 172`) stojí za `r` hned zobáček `v` a za `s` hned znak 170, tedy znaky, které text nepíše; za `y` stojí `e` a za `o` stojí `l`. Proti: `n` v řadě není a lavice po něm je nejčastější; po `-e` (za ním 172) jen 3 z 9. V rodině `bench_sieve` je to jeden pojmenovaný člen (míření na poslední napsaný znak a o místo dál); v lokálním vzorku neprošel.

## Síto

Pravidlo je jako síto v `box.language.bench_seam` (`profile_of`, `passes`): text projde, když má dost začátků obou druhů (aspoň 20 s lavicí, 20 holých a 20 v každé ze tří skupin), lavice je po `n`, `r`, `s` aspoň dvakrát častější než po `y`, `o`, a na začátku řádku je pod 0,4 jejího podílu po `y`, `o`.

Kontrola síta (`sieve_run.txt`, 200krát):

| text | po `n`, `r`, `s` | po `y`, `o` | první v řádku | projde |
|---|---|---|---|---|
| jazyk A | 0,83 (309 z 371) | 0,30 (227 z 750) | 0,02 (5 z 294) | ano |
| jazyk B | 0,29 (44 z 154) | 0,09 (66 z 724) | 0,01 (7 z 596) | ano |
| A i B s lavicemi losovanými podle pravidla | 0,84 | 0,30 | 0,02 | 200 z 200 |
| A, slova stránky zamíchaná | 0,42 | 0,38 | 0,41 | 0 z 200 |
| B, slova stránky zamíchaná | 0,07 | 0,07 | 0,07 | 0 z 200 |
| losované podle pravidla, pak zamíchané | 0,31 až 0,41 | 0,30 až 0,39 | 0,30 až 0,40 | 0 z 200 |

Čtyři stránky jsou na síto malé (po `n`, `r`, `s` jen 9 začátků) a neprojdou ani s lavicemi podle pravidla; síto potřebuje text aspoň o velikosti oddílu knihy.

**Meze:**

- Jen lavice na začátku slova. Lavice uprostřed slova (`chckhy`, `shckhy`, hlavně jazyk B) na okolí slova uvnitř dvojic nezávisí (sonda mimo repo, agentka kola 16. 11.) a tohle je nevysvětluje.
- Jazyk A je přepis ZL; RemoteFoxovo čtení má jen 13 lavic na začátku slova, sedí směrem, na sílu nestačí.
- Po `-l` je to půl na půl (0,56) a v jazyce B se `-l` a `-o` chovají jinak než v A; pravidlo „třída konce slova“ tedy není celé.
- Neříká, co na kole odděluje `n`, `r`, `s` od `y`, `o`.

**Soubory:** `shares_run.txt` (podíly po textech), `within_run.txt` (uvnitř vrstev, záporné kontroly).
