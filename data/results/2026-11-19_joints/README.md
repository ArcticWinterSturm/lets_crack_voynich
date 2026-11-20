# 2026-11-19 joints

```toml
jmeno = "joints"
datum = 2026-11-19
co = "Spoje a zákazy: co text píše uvnitř slova a žádná položka kola to nemá (spoj), co by volné skládání znaků dalo často a text to nepíše (zákaz); pak kde na kole by spoje mohly ležet."
otazka = "RemoteFox 19. 11. 2026 (chat agentky kola): „kdyz vidis co po cem nasleduje a co nikdy nenasleduje, mozna i na urovni trigramu nebo znaku … nejsme schopni jako nejak zpetne zrekonstruovat zpusob jak se pouziva kolo?“; na návrh agentky: „jo, ok, dobrej napad … muzes to udelat teda?“"
mira = "Dvojice sousedních znaků uvnitř slova (lavice, `ch`, `sh` jeden znak): podíl dvojic, které stojí uvnitř některé položky prstenců 1 až 4; spoje s počty a slovy; zákazy (volné skládání dá aspoň 25, text nejvýš 4 % toho). `turns`: natočení jednoho prstence proti druhému po 0,5°, které položí nejvíc spojů na paprsek (druhý znak na paprsku prvního, nebo hned za jeho koncem) a poruší nejmíň zákazů. `borders`: spoj jako hranice sousedních položek po obvodu. `slots`: podíl dvojic, trojic, čtveřic uvnitř položky, když vysoký znak, `ch`/`sh`, počet `e` a počet `i` jsou volná místa. `after`: po `l`, `r`, `y`, `d`, `o`, `n`, `s` co následuje ve spoji a co přes mezeru."
nula = "`turns`: otáčený prstenec s položkami v novém pořadí (40 kol, každé se svým nejlepším natočením); `borders`: položky prstence v novém pořadí (300). `table`, `slots`, `after` jsou popis bez nuly."
kontrola = "Bez zasazeného textu: každé „ne“ je slabé."
skript = "scripts/analysis/kolo/joints.py table | turns | borders | slots | after"
commit = "viz git log"
verdikt = "popis platí: 0,84 / 0,80 / 0,88 dvojic uvnitř slova stojí uvnitř položky kola, spojů je krátký seznam stejný na čtyřech stránkách, v A i v B; natočení dvou prstenců, které by spoje položilo na paprsek, ne (slabé); spoj jako hranice sousedních položek ne (slabé); volná místa zvednou trojice jen na 0,58 až 0,66"
vysledek = "Dvojic uvnitř položky 0,84 / 0,80 / 0,88 (čtyři stránky / A / B), trojic 0,43 / 0,43 / 0,47, slov jako jeden běh jedné položky 0,20 / 0,24 / 0,21. Natočení: z 48 kombinací (12 dvojic prstenců, dva pohledy, A a B) nejlíp 4 ze 40 kol s položkami v novém pořadí. Hranice po obvodu: z nejvýš +1,3. Se všemi volnými místy trojice 0,59 / 0,58 / 0,66. Po `l` ve spoji skoro totéž co přes mezeru (vzdálenost 0,35 / 0,36 / 0,30), po `y` uvnitř slova holý vysoký znak (`k` 0,52 až 0,53), přes mezeru `q`/`o`."
fakta = ["I344", "I345", "I346", "I347"]
soubory = ["table_run.txt", "turns_A_run.txt", "turns_B_run.txt", "borders_run.txt", "slots_run.txt", "after_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 20. 11. 2026)"
```

## Proč

Text píše dvojice znaků, které na kole stojí uvnitř položek, a k tomu dvojice, které kolo nemá nikde. Ty druhé (spoje) jsou místa, kde písař napojil dva kusy kola; co nikdy nenapíše (zákazy), je hranice toho, co postup dovolí. Kdyby spoje ležely na kole na jednom paprsku při nějakém natočení dvou prstenců, četlo by se z toho natočení. Text: jeho čtyři stránky (f66r, f58r, f49v, f85r1 v jeho čtení), zbytek rukopisu v přepisu ZL po jazycích A a B. Slovo je rozložené na znaky kola: `ckh`, `cth`, `cph`, `cfh`, `ch`, `sh` jeden znak, ostatní po písmenu.

## Co vyšlo

**Výsledek:** tabulka spojů a zákazů platí jako popis; žádná z poloh kola, kde by spoje mohly ležet, nad nulou nevyčnívá (slabé ne).

**Kolik textu je uvnitř položek** (`table_run.txt`, `slots_run.txt`):

| | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| dvojic uvnitř slova | 4 214 | 35 781 | 83 906 |
| z toho uvnitř některé položky | 3 551 (0,84) | 28 646 (0,80) | 74 090 (0,88) |
| trojic uvnitř položky | 0,43 | 0,43 | 0,47 |
| slov, která jsou jeden běh jedné položky | 0,20 | 0,24 | 0,21 |

**Nejčastější spoje** (dvojice, kterou žádná položka nemá; počet, slova):

| spoj | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| `sh`·`o` | 49 (`shol`, `shor`) | 640 (`shol`, `sho`, `shor`) | 281 |
| `ch`·`d` | 40 (`chdy`, `otchdy`, `qokchdy`) | | 708 (`chdy`, `qokchdy`) |
| `k`·`ch` | 35 (`qokchdy`, `chokchy`) | 462 (`qokchy`, `kchy`) | 500 (`qokchedy`, `kchedy`) |
| `l`·`a` | 31 (`dalal`, `alam`) | | 237 (`olaiin`, `laiin`) |
| `ch`·`a` | 30 (`chal`, `char`) | 264 (`chaiin`, `char`) | 191 (`char`, `chal`) |
| `l`·`d` | 27 (`qokaldy`, `daldy`) | 202 (`choldy`, `oldaiin`) | 205 (`ldy`, `oldy`) |
| `l`·`o` | 25 (`otalor`, `dalol`) | 122 | 374 (`lol`, `lor`, `olor`) |
| `y`·`k` | 24 (`ykeeody`, `ykal`) | 258 (`ykeey`, `ykchy`) | 357 (`ykaiin`, `ykeey`) |
| `l`·`ch` | 24 (`lchey`) | | 621 (`lchedy`, `lchey`) |
| `d`·`o` | 16 (`dol`, `dor`) | 247 (`dol`, `dor`) | 193 (`dol`, `dor`) |

Prázdná buňka: spoj tam mezi nejčastějšími není. Lavice + koncovka (`cth`·`y`, `ckh`·`y`) a `ch` před lavicí (`ch`·`ckh`) jsou spoje taky; kolo lavici s vysokým znakem nemá (jen `ocfhor` ve středu).

**Zákazy uvnitř slova** (volné skládání by dalo / text má): čtyři stránky `o·o` 91/0, `o·y` 82/0, `a·o` 70/2, `a·e` 67/0, `a·a` 65/0; A `o·o` 1 457/34, `i·o` 663/8, `a·o` 638/3, `e·i` 366/0, `i·e` 364/5, `a·a` 308/0, `ch·l` 304/9, `e·l` 288/0, `d·i` 285/2; B `o·y` 1 641/36, `a·e` 1 548/1, `o·o` 1 314/30, `i·e` 1 240/1, `e·i` 1 240/5, `e·l` 866/5, `a·a` 849/3, `d·i` 731/2. Přes mezeru mezi slovy zákaz žádný.

**Natočení dvou prstenců** (`turns_A_run.txt`, `turns_B_run.txt`): spoje bez lavic s aspoň 8 výskyty (A 83 druhů, 5 334 výskytů; B 104, 7 599), zákazy (A 71, B 95). Pro každou dvojici prstenců (12), dva pohledy (druhý znak na paprsku prvního, nebo hned za jeho koncem) a každé natočení po 0,5°: kolik spojů leží na paprsku minus porušené zákazy. Nejlepší natočení nakresleného kola je vždy v rozsahu 40 kol s položkami otáčeného prstence v novém pořadí; nejlépe A `2 > 1` (4 ze 40), B `3 > 4` hned za koncem (4 ze 40). Pevné natočení dvou prstenců, při kterém by písař skákal po paprsku, ne.

**Spoj jako hranice sousedních položek** (`borders_run.txt`, spoje bez lavic): po prstenci ve směru čtení i proti němu; nejvýš z +1,3 (B prstenec 3 proti směru, 32 z 300). Ne.

**Volná místa** (`slots_run.txt`): vysoký znak (`k t p f` jeden znak), `ch`/`sh` jeden znak, běh `e` a běh `i` jeden znak, nakonec lavice čtená jako holý vysoký znak:

| volná místa | čtyři stránky: dvojice / trojice / slova | A | B |
|---|---|---|---|
| žádná | 0,84 / 0,43 / 0,20 | 0,80 / 0,43 / 0,24 | 0,88 / 0,47 / 0,21 |
| vysoký znak | 0,87 / 0,54 / 0,23 | 0,84 / 0,55 / 0,28 | 0,90 / 0,58 / 0,25 |
| + `ch`/`sh` | 0,90 / 0,57 / 0,25 | 0,87 / 0,57 / 0,31 | 0,92 / 0,62 / 0,28 |
| + počet `e`, `i` | 0,90 / 0,57 / 0,28 | 0,86 / 0,55 / 0,35 | 0,92 / 0,64 / 0,33 |
| + lavice skrz | 0,92 / 0,59 / 0,29 | 0,90 / 0,58 / 0,39 | 0,94 / 0,66 / 0,34 |

Trojice zůstanou kolem 0,6: text není slovo kola s vyměněným znakem. Co zůstane (dvojice, B): `l`·`ch`/`sh` 882, `l`·`o` 374, `ch`/`sh`·`a` 264, `l`·`a` 237, `l`·`d` 205, `d`·`o` 193, `y`·`ch`/`sh` 183, `e`·`ch`/`sh` 172; trojice `e d y` 4 027 (`chedy`, `shedy`, `qokeedy`, `qokedy`), `ch`/`sh`·`e o` 960 (`cheol`, `sheol`), vysoký znak + `ch` + `d` 394 (`qokchdy`, `otchdy`).

**Po `l` ve spoji skoro totéž co přes mezeru, po `y` opak** (`after_run.txt`, podíly ve spoji / přes mezeru; vzdálenost = polovina součtu rozdílů):

| znak | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| `l` | 0,35: `ch` 0,18/0,21, `o` 0,19/0,19, `d` 0,21/0,14 | 0,36: `d` 0,35/0,21, `ch` 0,15/0,24, `o` 0,21/0,16 | 0,30: `ch` 0,32/0,20, `o` 0,19/0,21, `sh` 0,14/0,14 |
| `y` | 0,72: `k` 0,53/0,05, `o` 0,02/0,21, `q` 0,00/0,19 | 0,58: `k` 0,53/0,08, `q` 0,00/0,15 | 0,67: `k` 0,52/0,03, `q` 0,02/0,32, `o` 0,02/0,20 |

Po `l` chybí ve spoji jen `q` a `k`; po `y` stojí uvnitř slova holý vysoký znak, přes mezeru `q` nebo `o`. Čtení agentky kola (ne změřené): `l` uprostřed slova je šev bez mezery, `y` vpředu stojí na místě předpony `o` / `qo`.

**Meze:** bez zasazeného textu; natočení jen dvou prstenců naráz a po 0,5° (přesnost glyfu, kterou čtenář s překreslenou kopií nemá, I349); paprsek je střed znaku a jeho šířka; zákazy jsou zvolený práh (25 a 4 %); spoje s lavicí v natočení vynechané; `after` je popis bez nuly.

**Soubory:** `table_run.txt` (spoje, zákazy, dvojice kola, které text nepíše), `turns_A_run.txt`, `turns_B_run.txt` (natočení), `borders_run.txt` (hranice po obvodu, spoje o třech znacích), `slots_run.txt` (volná místa a co zůstane), `after_run.txt` (spoj proti švu).

Sondy proběhly 19. 11. mimo repo; skript v repu dává tatáž čísla. `after` vznikl jako kód psaný do příkazové řádky; v repu je jako příkaz a řádky se stejným podílem v něm stojí abecedně (dřív podle náhodného pořadí množiny), čísla stejná.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py table
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py turns --words A
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py turns --words B
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py borders
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py slots
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joints.py after
```
