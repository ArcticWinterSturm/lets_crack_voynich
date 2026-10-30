# Rozbor dnešní VM kola (`wheel_vm.c` + `wheel_vm.py`)

První sezení podle [zadání VM2](wheel_vm2_zadani_2026-10-29.md), bod „Na první sezení“: co dnešní stroj přesně dělá, kde má skryté díry, kde do něj prosakuje výklad abecedy, a návrh malé obecné instrukční sady. Čteno nad `main` 0455ff33 (30. 10. 2026). Odkazy `wheel_vm.c:315` jsou řádky souborů ve `scripts/`; `geo:1380` je `scripts/bruteforcers/geo_readback/geo_readback.py`. Kód se v tomhle sezení neměnil.

## Ve zkratce

- Interpret je malý (asi 250 řádků z 1 505, `wheel_vm.c:238–491`), zbytek je skórování (asi 1 000 řádků). **Kompilace do tabulky už dnes existuje:** `compile_letter` (`wheel_vm.c:404–456`) spustí blok LETTER pro každý (stav, písmeno) a uloží (pohled, sloupec W, další stav). To je konečný převodník ze zadání, jen bez jména. VM2 ho zobecní, nevymýšlí.
- **Stav** jsou čtyři registry P, R, G, C, rozpočet `MAXS = 1 088` (68 × 16, `wheel_vm.c:36`), ne 4 352, jak píše zadání. Programy lidského prostoru zaberou nejvýš 816 (68 × 3 × 4).
- 10 opcodů (+ `END`) a 5 „operací znaku“ v hlavičce (`jmpq`, `view`, `beak`, `shift`, `graph`), které se spouští uvnitř `find`.
- **Abeceda prosakuje na devíti místech, ne na třech** (seznam v oddílu 3). Největší je mimo instrukce: v jednotce `letter` čte VM z každého slova f66r **jen jedno čtení**, vybrané podle abecedy znaků (`sh` → `d e e`, lavice → `e e t`), proti kanonu „alternativy po výskytu“.
- Tabulky jedou na pevném kanonu `CANON`. Přepínač je v `box.sources` připravený (`wheel.glyphs(ring, alphabet)`, `f66r.lines(reading, alphabet)`), ale `geo_readback` ho nepředá a `Machine` žádný parametr abecedy nemá.
- Návrh: **8 instrukcí** (`MOV`, `ADD`, `TAB`, `BR`, `CHOOSE`, `FAIL`, `READ`, `PUT`) nad registry s vyhlášeným druhem (díra / stav / pomocný) a rozsahem; každý dnešní opcode se z nich složí jako makro. Shoda se ověří porovnáním přechodových tabulek, ne skóre.

## 1. Stav a díry dnes

### Registry

Model stavu ve třech úrovních (Fable 26. 10.), `wheel_vm.c:55–62`, popis `wheel_vm.py:13–22`. Všechno jsou celá čísla bez vyhlášeného rozsahu; rozsah plyne až z `mod` v místě použití.

| registr | úroveň | rozsah v praxi | kdo ho mění | stav / díra |
|---|---|---|---|---|
| `D1` | stránka | 0–67 | `set` | díra (všechny programy ho nechávají na 0) |
| `D2` | stránka | 0–67 | `set D2 page 1` (jen disky 1\|2\|3\|4) | díra, otočení vlastního disku prstence 3 |
| `D3` | stránka | 0–67 | `set` | **mrtvý**: čte ho jen disk 2 (`wheel_vm.c:307`), a ten žádný pohled nemá (`wheel_vm.py:332–339`) |
| `ORIGIN` | stránka | 0–16 | `set ORIGIN page 0`, `colkey` | díra: kde na řadě začíná abeceda |
| `DIR` | stránka | ±1 | `set DIR` (konstanta v textu programu) | díra: směr abecedy |
| `RING` | stránka | 0–3 | `set` | díra: výstupní prstenec, když R není stav |
| `E`, `I`, `KT` | stránka | – | jen `reset` | **mrtvé**: žádná instrukce je nečte |
| `B` | řádek | 0–67 | `set B search 0` | díra po řádku: zobáček na začátku řádku |
| `D2L`, `ORIGINL` | řádek | – | `set` | čtené (`wheel_vm.c:274`, `:306`), ale žádný generátor je nenastavuje |
| `P` | kurzor | 0–67 | `find`(shift), `step`, `align`, `mark turn/back`, `colkey`, `reset cursor` | **stav** |
| `R` | kurzor | 0–nR−1 | `graph_step`, `mark ring`, `reset cursor` | **stav**, když `dynamic R=n` |
| `G` | kurzor | 0–3 | `graph_step`, `find` (op `graph`) | **stav**, když `dynamic G=n` |
| `C` | kurzor | 0–nC−1 | `inc` | **stav**, když `dynamic C=n` (žádný generátor ho nepoužívá) |
| `Q`, `L`, `LAST`, `VIEW`, `CELL`, `OVR`, `EMITS`, `BAD`, `NW`, `CL`, `CC`, `MK`, `QU` | pomocné | – | uvnitř bloku | ani stav, ani díra; `QU` nepoužitý |

### Co je stav

Stav, přes který jde Viterbi, je jen kurzor: `s = ((C·nG + G)·nR + R)·68 + P` (`pack`/`unpack`, `wheel_vm.c:240–256`). Počet stavů `S = 68 · nR · nG · nC` a program s `S > 1 088` odmítne `setup` (`wheel_vm.c:657–658`, chyba −2). Buffery jsou `S × 17` (stav × třída písmene), protože jazykový model je bigram přes 17 tříd: skutečná šířka Viterbiho je tedy až 18 496 buněk.

Statické registry (prvních 12) hlídá interpret: blok LETTER nebo WORD, který statický registr změní, je odmítnutý (`wheel_vm.c:422`, `:487`, chyba −13). Blok LETTER musí na každé cestě vydat právě jedno `emit` (−12). Slovo smí mít nejvýš 40 jednotek (`MAXLEN`, −14).

### Kde se obsazují díry

| díra | kde | kolik hodnot | kdo prohledává |
|---|---|---|---|
| tvar programu (pohled: prstenec, kus, tvar čáry; krok; tabulka operací znaku; `markring`, `markrun`; `sense`; `unit`; `slip`) | text programu | každá kombinace = jiný program | pool (lidský prostor `HUMAN_AXES`: 769 824 kombinací včetně mrtvých, `wheel_vm.py:918–931`) |
| `DIR` | text programu (`set DIR 1`) | 2 | dtto, je to osa `direction` |
| `ORIGIN` | `page_in[0]` | 17 | Python, smyčka `STARTS` (`wheel_vm.py:1061`, `:1125`) |
| `B` po řádku | vektor nastavení `search`, slot 0 | 68 na řádek | C, `n_set = 68` (`LINE_SETTINGS`, `wheel_vm.py:1062`), režim 2 |
| `D2` (1\|2\|3\|4) | `page_in[1]` | 68 | Python (dnes vyřazené z měření, násobilo by hledání 17×) |
| události sloupce f66r (vlna 1) | `colkey`, pole `ev_reset/ev_turn/ev_origin` z `Page.events` (`geo:1384–1431`) | člen vlny 1: nastavení blok/řádek, pravidlo place/order/ring4, osamělý znak reset/next | vlna 1 (10 368 strojů) |

### Implicitní díry (pevné, nikde nevyhlášené)

1. **`SRC_SEARCH` mění význam podle režimu.** `set REG search K` čte `u->search[K]` (`wheel_vm.c:325`). V režimu 0 a 1 a v `vm_decode` bez `per_line` dostane PAGE i LINE stejný vektor, takže B je stejné na všech řádcích. V režimu 2 a 3 je při bloku PAGE `search = NULL` (`page_start`, `wheel_vm.c:1133`) a `set X search K` v bloku PAGE dá **tiše 0**.
2. **Řádky jsou v režimu 2 nezávislé.** Každý řádek začíná v jediném stavu (`P = D1 + B`, `R = RING`, `G = C = 0`) s rozložením tříd podle unigramu (`wheel_vm.c:1182–1186`, `start_alpha :869`). Stav se z řádku na řádek nepřenáší. V režimu 0 a 1 se přenáší, ale `reset cursor` v LINE ho stejně srazí do jednoho bodu.
3. **B působí jen jednou, na začátku řádku.** Dávkový režim po výpočtu startu B vynuluje (`wheel_vm.c:1187`), aby se nastavení daly počítat po šestnácti. Funguje to jen proto, že `batchable` zakáže `reset` uvnitř řádku (`:1090–1097`).
4. **`n_set` je jediná smyčka přes díru, kterou dělá C**, a jen přes jeden vektor 4 slotů (`NSLOT`). ORIGIN, D2 a všechno ostatní se prohledává v Pythonu nebo poolem.
5. **`page_in`/`line_in` jsou podle docstringu vstupy z textu** (znak sloupce, počty `e` a `i` stránky, `wheel_vm.py:19–20`), v `ReadBack` ale slouží jako smyčka přes ORIGIN. Jeden kanál pro dvě různé věci.
6. **Čtení zpět je volnější než zápis.** Sloupec W každé buňky obsahuje kus i kus s glyfem prstence 4 vpředu (`wheel_vm.py:382–383`), i když program nemá `emit … glyph`. Zápis (`vm_forward`) píše jen kus.
7. **Paprsek v mezeře bere nejbližší kus** (`PieceTable.pick_index`, `geo:1736–1743`) a do sloupce W jdou i kusy do tolerance `TOL = 1` klik (`geo:114`). V příkladu níž to nastane třikrát ze 11 kroků.
8. **Šum je pevný:** chyba písaře `ERR = 0,04`, cizí jednotky `FOREIGN = 0,1`, délka spanu nejvýš `FOREIGN_SPAN · |kus| + 2` (`geo:115–121`). Tyhle díry nikdo neprohledává.
9. **Statické registry z WORD0 se berou z posledního běhu** smyčky přes stavy (`wheel_vm.c:485–486`): předpoklad, že `colkey` dá stejný ORIGIN ze všech stavů. Dnes platí, protože ORIGIN z události na stavu nezávisí.

## 2. Opcody jeden po druhém

Instrukce mají 4 inty `[op, a, b, v]`, blok má nejvýš 16 instrukcí, pět bloků: PAGE (začátek stránky), LINE (začátek řádku), WORD0 (před každým slovem), LETTER (každé písmeno otevřeného textu), WORD (po každém slově) (`wheel_vm.c:45`, assembler `wheel_vm.py:142–249`). Dispatch je řetěz `if` v `run_block` (`wheel_vm.c:315–379`). Zápis (`vm_forward`) a čtení zpět (`compile_letter`, `word_map`) jedou přes tentýž `run_block`, liší se jen tím, jestli je `out` nenulové.

Řádek **Abeceda:** u instrukce znamená místo, kde instrukce nebo její tabulka předpokládá konkrétní výklad znaků rukopisu nebo kola.

### `reset all|page|line|cursor` (`wheel_vm.c:258–271`)

```
page:   D1..KT = 0; DIR = 1
line:   B, D2L, ORIGINL = 0
cursor: P = (D1 + B) mod 68; R = (nR > 1) ? 0 : RING; G = 0; C = 0
```

Kreslená poloha: zobáčky na jednom paprsku (308,55°), `o` = místo 1. Díra: kurzor startuje vždy v `D1 + B`, nikdy jinde.

### `set REG VALUE | search K | page K | line K` (`wheel_vm.c:323–328`)

```
REG = const | search[K] | page_in[K] | line_in[line][K]
```

Díra: význam `search` podle režimu (implicitní díra 1).

### `colkey` (`wheel_vm.c:329–332`)

```
if ev_reset[t] >= 0: P = ev_reset[t]
P = (P + ev_turn[t]) mod 68
ORIGIN = ev_origin[t]
```

Události sloupce f66r po slovech pro vlnu 1 (`Page.events`, `geo:1384`): první znak bloku nastaví zobáček, druhý začátek abecedy, třetí řádek. Funguje jen na stránce se sloupcem znaků; pevná je i volba „znak → místo řady“ (`mark_key`, `p` čtené jako `f`, `geo:1434–1440`).

### `find [ring4]` (`wheel_vm.c:283–301`)

```
place = (ORIGIN + ORIGINL + DIR · L) mod 17                  # písmeno → místo řady
if ring4:      j = find4[place]; if j < 0: BAD; Q = P + j     # první kopie znaku na prstenci 4
elif quarter[G] >= 0:  Q = 17 · quarter[G] + place            # čtvrtina podle uzlu grafu
else:          Q = P + ((place − P) mod 17)                   # první výskyt místa po směru od zobáčku
op, arg = OPT[place]                                          # operace znaku z hlavičky
  jmpq k:  Q += 17 k
  view v:  OVR = v                                            # tenhle znak píše z jiného pohledu
  beak:    Q = P
  shift k: P += sense · k; znovu find (hloubka ≤ 3)
  graph:   graph_step
```

Na čem závisí: plaintext je složený do 17 tříd (`LETTERS17 = "abcdefghilmnorstu"`, `fold`: `p`=`f`, `q k c`=`c`, `j y`=`i`, `v w`=`u`, `x z`=`s`, `geo:122`, `:1877`) a třída se klade na řadu lineárně (`ORIGIN + DIR·L`). To je předpoklad o abecedě otevřeného textu, ne rukopisu, ale je zadrátovaný.
Implicitní díry: „první výskyt po směru“ (nikdy druhý), rekurze `shift` nejvýš do hloubky 3, `find ring4` mrtvý (prstenec 4 nemá místa 9 a 16, `dead()`, `wheel_vm.py:942–943`).
**Abeceda:** `find4` a místo 16 řady. Místo 16 je `c` (v první čtvrtině `I`), které `f57v_reading.READ` napevno čte jako `e` (`scripts/f57v_reading.py:44`). Tím je dané, že `place_of("e") = 16` a že na prstenci 4 se hledá `e`. To je přesně otázka z doplňku: je na kole `e`, nebo `c` z `ch`, které říká „znak jde do lavice“.

### `step K | letter | run | length | cipherlast | cipherclass | wordlast` (`wheel_vm.c:336–344`)

```
m = K | L+1 | running[P] | NW | CL | CC | place(LAST)
P = (P + sense · m) mod 68
```

`NW`, `CL`, `CC` jsou rysy právě napsaného šifrového slova (délka, místo řady poslední jednotky, 1 když je poslední jednotka `o l r k t`); při čtení zpět je C bere z `type_feat` (`wheel_vm.py:620–635`), při zápisu z výstupu (`wheel_vm.c:1483–1485`).
**Abeceda, čtyřikrát:**
- `run`: `running[P]` = počet jednotek položky prstence 1 pod zobáčkem (`geo:1536–1555`). Lavice `ch` je tu **jedna** jednotka, rodina `a` jedna jednotka.
- `length`: počet jednotek čtení slova, kde `ch` jsou **dvě** jednotky `e e`. Stejné slovo kola tak má jinou „délku“ pro `run` a pro `length`.
- `cipherlast`: místo řady poslední jednotky přes klíč glyfu; jednotka, která na řadě není (`aiin`, `al`, `s`), dostane tiše místo 1 (`or 0`, `wheel_vm.py:627`, v C `:1484`). `r` dostane vždy místo 4, nikdy 12 (řada má `r` dvakrát, bere se první).
- `cipherclass`: `STEP_CLASS = "olrkt"` (`geo:162`). Slovo končící `al` nebo `ar` má třídu 0, protože rodina `a` je jedna jednotka.

### `align last` (`wheel_vm.c:345–349`)

```
target = place(LAST)
sense +1: P = P + ((target − P) mod 17)      # otáčet dál, dokud zobáček nestojí na místě posledního písmene
sense −1: P = P − ((P − target) mod 17)
```

Díra: jen poslední písmeno (`wheel_vm.py:241–242`, RemoteFox: předposlední ne).

### `emit VIEW|R [+34] [glyph]` (`wheel_vm.c:350–365`)

```
view = OVR >= 0 ? OVR : (VIEW >= 0 ? VIEW : ringview[R mod 4])
rho  = podle disku pohledu: 0 → P, 1 → D2 + D2L, 2 → D3, 3 → 0     # rho() :303–309
d    = (Q + (34 if +34) − rho) mod 68;  if d >= ndelta: BAD        # pohled .d68 má ndelta 68, jinak 17
cell = rho · ndelta + d
zápis:       [glyf prstence 4 v buňce, když glyph] + kus pick_core[cell]
čtení zpět:  VIEW, CELL → sloupec W (množina kusů blízko čáry)
```

Jediná geometrická instrukce; úhly v C nejsou, všechno je v tabulkách pohledu (oddíl 3). `+34` = protilehlá strana (protiznak).
**Abeceda:** pohled `.bench` obalí každý kus do lavice `e` + kus + `e` (`View.dress`, `wheel_vm.py:394–395`), tedy jen pořadí `ete`, a kanon má `tee`/`ete`/`eet` jako alternativy. Používá ho osa `place16 bench` (`op 15 view r3….bench`, `wheel_vm.py:1033–1034`): písmeno na místě 16 (to `c`/`e` výš) se píše jako kus prstence 3 vepsaný do lavice. Hypotéza z T128 je tak zadrátovaná jako pohled.
**Abeceda:** zápis píše kus vždy v **prvním** čtení (`pick` = `readings[0]`, `geo:1732–1734`). `shes` na prstenci 3 tak vyjde jako `s e e | e | s` (lavice `sh` = `see`, pořadí `tee`, znak `s`), zatímco čtení zpět bere všech 12 čtení `sh`.

### `graph_step` (`wheel_vm.c:277–281`)

```
G = next[G mod 4]
if gring[G] >= 0: R = gring[G]
```

Graf středu má napevno 4 uzly; hrany čte RemoteFoxovo čtení ruček (`GRAPH_HANDS = "1,3,3,2"`, `wheel_vm.py:933`). Jedno `graph_step` = jedna hrana, vždy první.

### `mark free|p3|c3  none|turn|back|ring  [e]` (`wheel_vm.c:367–376`, cesty čtení `marker_ways :386–396`)

```
c = free: MK (písař volí; zápis z marks[t], čtení zpět z konce slova)
    p3:   1 + P mod 3
    c3:   1 + C mod 3
čtení zpět: c musí být MK, jinak BAD
zápis: kind a+c×i+n → jedna jednotka (ain | aiin | aiiin)
       kind e       → c × jednotka e
účinek: turn: P += sense·c | back: P −= sense·c | ring: R = markring[c]
```

Druh značky je jeden pro celý program (`H_MARKKIND` nastaví assembler, když má kterékoli `mark` příznak `e`, `wheel_vm.py:217–219`).
**Abeceda, třikrát (doplněk ji jmenuje):**
- `a+c×i+n`: značka existuje, jen když je rodina `a` jedna jednotka (`A_FAMILY_N = {1: ain, 2: aiin, 3: aiiin}`, `wheel_vm.py:113`, `:629`, `:684`). S profilem, který `aiin` rozloží, by se nenašla nikdy.
- běh `e`: počítá koncová `e` čtení slova (`trail`, `wheel_vm.py:631–633`). Kolik `e` slovo na konci má, závisí na tom, jak profil čte `ch` (`e e` nebo `e`) a v jakém pořadí lavici (`ckh` jako `e e k` končí `k`, jako `k e e` končí dvěma `e`).
- `markrun shared|whole` (`wheel_vm.c:392`): jestli si kus před značkou smí nechat část koncového běhu `e`. To je výklad toho, co běh `e` na konci slova je (samostatné `e`, nebo kus lavice), napsaný jako přepínač značky.

### `inc` (`wheel_vm.c:377`)

```
C = (C + 1) mod nC
```

S `nC = 1` program spadne na kontrole statiky (−13). Žádný generátor ho nepoužívá.

### Hlavička (přepínače, ne instrukce)

`unit letter|verbose` (kus = písmeno, nebo celé šifrové slovo = písmeno), `slip exact|wave1 …` (model vynechaných písmen), `sense ±1`, `dynamic R= G= C=`, `ringview`, `graph next= ring= quarter=`, `op PLACE …` (tabulka operací znaku, 17 × 2 inty), `markring`, `markrun` (`wheel_vm.py:50–54`, rozložení 72 intů `wheel_vm.c:64–68`). Sloty 11, 62–63 a 68–71 jsou volné.

## 3. Tabulky z Pythonu

`Machine` (`wheel_vm.py:526–688`) postaví pro jednu stránku, jedno kolo, jednu jednotku a seznam pohledů všechno, co C čte. C nevidí ani úhly, ani písmena.

| tabulka | co je | odkud |
|---|---|---|
| `view_*`, `cell_col`, `pick_core`, `pick_glyph` | pro každý pohled a buňku (natočení ρ 0–67, vzdálenost d 0–ndelta): sloupec = množina kusů blízko čáry (pro čtení zpět) a kus, který čára přetne (pro zápis) | `View.__init__` (`wheel_vm.py:350–392`): úhel paprsku `rowmid[ρ+d] − rowmid[ρ] + zobáček4`, kusy prstence z `PieceTable` (celé / před / za / glyf), tolerance `TOL` |
| `W`, `logW`, `nz_off`, `nz_col` | pro každý řádek (= úsek jednotek slova) a sloupec: nejlepší `P(úsek \| kus) / P(úsek \| jednotky knihy)` | `View.weights` (`:397–424`) přes `Reader.span_ratio` (`geo:1128`); řídký index nenul |
| `span_off/a/b/row`, `row_views` | každé slovo stránky rozsekané na všechny úseky `[a, b)` do délky `longest` (jednotka `letter`); ve `verbose` celé slovo ve všech čteních | `_page` (`:579–618`) |
| `type_len`, `type_feat` | 16 rysů slova: délka, místo a třída poslední jednotky, počet `i` značky, koncová `e`, totéž bez posledních 1–3 jednotek, kotva `q` | `features` (`:620–635`) |
| `running`, `unit_place`, `unit_class`, `mark_unit`, `find4` | klíč pod zobáčkem, místo a třída každé jednotky, jednotky značek (`e`, `ain`, `aiin`, `aiiin`), kde má prstenec 4 kopii znaku řady | `_wheel` (`:682–688`), `find4_table` (`:770–782`) |
| `unigram`, `bigram`, `powers`, `slip_*`, `err` | jazyk: bigram latiny přes 17 tříd, mocniny pro vynechaná písmena | `_language` (`:559–571`), `geo.LatinModel` z `box.sources.corpora` |

Geometrie kola: `geo.WheelTable.real()` (`geo:1508–1524`) z `box.sources.wheel.glyphs(ring)` (úhly každého glyfu a jednotky změřené na skenu), prstence 1, 3, 4 jako položky, prstenec 2 jako řada, zobáčky: `v` prstence 4 (307,12°), `v` prstence 3 (293,98°), `v` prstence 1 nejblíž 308,25° (309,15°). Text: `geo.Page.of_f66r()` (`geo:1308–1334`) z `box.sources.f66r` (jeho čtení, párování na papíře).

### Dostávají pohledy přepínač abecedy? Ne.

- `box.sources` přepínač má: `wheel.glyphs(ring, alphabet=CANON)` (`scripts/box/sources/wheel.py:124`), `f66r.lines(reading, alphabet=CANON)` (`f66r.py:54`), otisk `fingerprint(alphabet)` (`provenance.py:77`).
- `geo_readback` ho nepředá: `WheelTable.real()` volá `wheel_data.glyphs(ring)` (`geo:1510`), `Page.of_f66r()` volá `f66r.lines()` (`geo:1315`). Obojí jede na výchozím `CANON`.
- `Machine.__init__` (`wheel_vm.py:535`) žádný parametr abecedy nemá; do výpisu jde jen `sources.banner(*page.provenance)`.
- `Alphabet` (`box/sources/alphabet.py:34–55`) nemá jméno ani sha, jen `describe()`. Doplněk chce profil se jménem a sha.

### Kde do VM prosakuje výklad abecedy (všechna místa)

| # | místo | co předpokládá | kód |
|---|---|---|---|
| 1 | **jedno čtení slova v jednotce `letter`** | ze všech čtení slova bere `Page.canonical` = nejkratší, pak abecedně první. Lavice tak vyjde vždy jako `eet` (`e` < `t`), `sh` jako `d e e` (`d` < `e` < `r` < `s` < `y`). Na f66r má víc čtení 85 slov z 287. | `geo:1380–1382`, `wheel_vm.py:584`, `:600` |
| 2 | značka `e` (`mark … e`) | jednotka `e` a počet koncových `e` čtení slova | `wheel_vm.py:631–633`, `:684`; `wheel_vm.c:371–373` |
| 3 | `markrun shared\|whole` | co je běh `e` na konci slova | `wheel_vm.c:392` |
| 4 | značka `a+c×i+n` | rodina `a` je jedna jednotka (`ain`, `aiin`, `aiiin`) | `wheel_vm.py:113`, `:629` |
| 5 | pohled `.bench` | lavice = `e` + kus + `e`, jen pořadí `ete` | `wheel_vm.py:394–395`, `:1033–1034` |
| 6 | zápis kusu | první čtení kusu kola (`sh` = `see`) | `geo:1732–1734` |
| 7 | `step run` proti `step length` | `ch` jedna jednotka v klíči prstence 1, dvě v délce slova | `geo:1536–1555`, `wheel_vm.py:620–635` |
| 8 | `cipherlast`, `cipherclass` | jednotka → místo řady přes klíč glyfu, mimo řadu místo 1; třída `olrkt` | `wheel_vm.py:626–627`, `:686–687`; `geo:162` |
| 9 | místo 16 řady, `c` prstence 4 | `c`/`I` kola čtené napevno jako `e` (čtení kola, ne profil abecedy) | `scripts/f57v_reading.py:44` |

Mimo abecedu rukopisu, ale taky zadrátované: složení latiny do 17 tříd a jejich lineární pořadí na řadě (`geo:122`, `:1877`), kotva `q` (`wheel_vm.py:415`, `:635`).

## 4. Skórování uvnitř VM

Co v `wheel_vm.c` je skórování a podle zadání jde ven:

| část | řádky | co dělá |
|---|---|---|
| numerická shoda s numpy | `:163–236` | `fma32` (emulace FMA), `pw32`/`pw64` (párové sčítání numpy), `log2d` |
| dopředný algoritmus | `forward_words :702–867` | součet přes všechna rozsekání slova na kusy pod bigramem, váhy W, normování po slovech |
| 16 nastavení naráz | `:876–1087` (`forward_batched`, `ktimes`, `kmove`) | totéž vektorově pro režim 2 |
| vynechaná písmena | `slip_wave1 :563–608`, `slip_exact :611–631` | slovo, které kolo nevysvětlí: k neviditelných písmen s pravděpodobností `ERR` |
| režimy | `vm_score :1151–1210` | 0 parita, 1 stránka × nastavení, 2 řádek × nastavení, 3 kontrola dávky |
| Viterbi | `vm_decode :1249–1429` | nejlepší cesta, písmena slov, stav před a po slově |

Co zůstává: `run_block` (interpret), `compile_letter` a `word_map` (kompilace do tabulky (stav, písmeno) → (pohled, sloupec, další stav)), `vm_forward` (zápis).

Kde se to láme: Viterbi pozpátku potřebuje váhu každé hrany. Dnes je váha = `W` (jak dobře kus sedí na úsek rukopisu) × bigram latiny. První je model kanálu (kolo proti rukopisu), druhé je jazyk. Zadání chce jazyk ven. Viterbi ale bez nějaké váhy jazyka nevybere mezi 17 písmeny nic; buď se váha předá jako tabulka zvenku, nebo VM vydá celou mřížku a cestu hledá skórovač (otázka 5).

## 5. Jeden program krok po kroku

Program z lidského prostoru, nejjednodušší živý: disky `12|34`, vstup z řady, bez čtvrtin, směr +1, výstup prstenec 3, celý kus, nit, krok +1 po písmenu, místo 16 kopírovat, bez značky, jednotka `letter` (`vm.human_program`, `wheel_vm.py:1006`):

```
unit letter
slip exact
sense +1
page:
  set DIR 1
  set ORIGIN page 0
line:
  set B search 0
  reset cursor
letter:
  find
  emit r3.whole.thread.d68
  step +1
```

Díry obsazené: ORIGIN = 0 (abeceda začíná na `o`, třída `a` = místo 1), B = 0 (kreslená poloha: zobáček na `o`, 309°). Stav jen P (S = 68). Text „pater noster“, složený do 17 tříd (`p` → `f`). Kolo se dívá na [pás první čtvrtiny](../../../images/teorie/f57v_strips_q1.jpg): sloupec = paprsek, nahoře místo řady, pod pásy čtení.

Jak číst tabulku: písmeno → místo řady (`ORIGIN + l`); Q = první pozice toho místa po směru od zobáčku; paprsek = úhel, pod kterým se čára dívá na prstenec 3 v jeho kreslených souřadnicích (prstenec se otáčí se zobáčkem, proto se úhel posouvá s P); kus = co čára na prstenci 3 přetne. Sloupec W = kolik různých kusů připouští čtení zpět v téže buňce.

| krok | písmeno | místo řady | P | Q | paprsek | položka prstence 3 | kus (zápis) | sloupec W | P po kroku |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `f` (p) | 6 `x` | 0 | 5 | 333,30° | `ofchey` | `o f e e e y` | 2 kusy | 1 |
| 2 | `a` | 1 `o` | 1 | 17 | 40,48° | `lkeeol` | `l k e e o l` | 2 | 2 |
| 3 | `t` | 16 `e` | 2 | 15 | 23,33° | `l` | `l` | 6 | 3 |
| 4 | `e` | 5 `v` | 3 | 4 | 312,12° | `daiin` | `d aiin` | 2 | 4 |
| 5 | `r` | 14 `171` | 4 | 13 | 1,00° | mezera, nejbližší `d` | `d` | 2 | 5 |
| 6 | `n` | 12 `r` | 5 | 11 | 341,85° | `ofchey` | `o f e e e y` | 13 | 6 |
| 7 | `o` | 13 `170` | 6 | 12 | 343,32° | mezera, nejbližší `shes` | `s e e e s` | 13 | 7 |
| 8 | `s` | 15 `y` | 7 | 14 | 351,70° | `shes` | `s e e e s` | 13 | 8 |
| 9 | `t` | 16 `e` | 8 | 15 | 352,43° | `shes` | `s e e e s` | 13 | 9 |
| 10 | `e` | 5 `v` | 9 | 21 | 15,60° | `okeeod` | `o k e e o d` | 2 | 10 |
| 11 | `r` | 14 `171` | 10 | 13 | 327,07° | mezera, nejbližší `otey` | `o t e y` | 4 | 11 |

Na pásu to jde ukázat prstem: krok 1 je sloupec pod `x` (334°) a tam na prstenci 3 stojí `ofchey`; krok 2 je zobáček o klik dál a čára na 40°, tam stojí `lkeeol`; krok 4 jde zpátky doleva na 312° k `daiin`.

Vyšlo `pater` → `ofeeey·lkeeol·l·daiin·d` a `noster` → `ofeeey·seees·seees·seees·okeeod·otey` (tečka = hranice kusů). Python, který dělá tytéž tři kroky ručně podle `run_block`, dal totéž co `vm_forward` (sonda ve scratchpadu, kód se neměnil).

Co je na tom vidět:
- `ofchey` se píše `o f e e e y`: `ch` jako `e e` (profil). `shes` se píše `s e e e s`: `sh` jako `see` (první čtení, místo 6 v oddílu 3). Rukopisné slovo se `sh` by čtení zpět vzalo jako `d e e` (místo 1). Zápis a čtení zpět tak nepoužívají stejné čtení.
- Kroky 5, 7 a 11 padnou do mezery mezi položkami; kus se bere nejbližší (implicitní díra 7).
- Sloupec W kroku 1 má 2 kusy: `ofeeey` a `mofeeey`, ten druhý s glyfem `m` prstence 4 (pod `x` stojí na prstenci 4 `m`), i když program `glyph` nemá (implicitní díra 6).
- Pozpátku: Viterbi má pro každé slovo rukopisu 68 stavů × 17 písmen; v každém kroku buňka (P, písmeno) určí sloupec W a další stav P + 1, a váha je `W[úsek, sloupec]` × bigram.

## 6. Návrh minimální sady

### Zásady

1. **Registry s vyhlášeným druhem a rozsahem.** `díra` (pevná na běh, obsadí ji vektor nastavení, násobí počet běhů), `stav` (jde přes Viterbi, součin rozsahů ≤ rozpočet), `pomocný` (žije uvnitř jednoho bloku, ve stavu není). Kompilátor odmítne program, který zapíše do díry uvnitř řádku nebo přeleze rozpočet. Dnešní kontrola −13 se tak stane deklarací.
2. **Skoky jen dopředu.** Každý blok je konečný graf bez smyček; kompilátor ho projde pro každý (stav, vstup, volba) a vyrobí tabulku. Dnešní rekurze `shift` (hloubka ≤ 3) se rozvine makrem.
3. **Písmena nevidí C, vidí je profil.** Instrukce pracují s čísly; všechno, co je výklad abecedy (jednotka značky, třídy, místo jednotky na řadě, čtení kusů kola, pořadí lavice), je tabulka z profilu abecedy, kterou staví kompilátor. Trace nese jméno a sha profilu.
4. **Bloky zůstávají** jako události: PAGE, LINE, WORD0, LETTER, WORD. Rysy napsaného slova (délka, poslední jednotka, její třída) jsou vstupy bloku WORD definované profilem.

### Osm instrukcí

| instrukce | co dělá |
|---|---|
| `MOV d, s` | d = konstanta \| díra[k] \| vstup (písmeno, rys slova, událost slova) \| registr |
| `ADD d, a, b·k mod m` | d = (a + k·b) mod m; k je konstanta nebo registr ±1 (pokryje `sense` i `DIR`) |
| `TAB d, T, a` | d = T[a]; tabulka z konfigurace nebo profilu, hodnota −1 = „není“ |
| `BR a op b, návěští` | podmíněný skok dopředu (`==`, `!=`, `<`) |
| `CHOOSE d, n` | volba písaře 0…n−1: pozpátku větví Viterbi, dopředu ji dodá vstup |
| `FAIL` | tahle cesta nejde (dnešní `BAD`) |
| `READ v, ρ, q` | kolo: z pohledu v v buňce (ρ, q − ρ) vydá kus (dopředu píše, pozpátku sloupec váhy) |
| `PUT s` | vydá symbol profilu, který není z kola (jednotka značky: `e`, `aiin` …) |

### Dnešní opcody jako makra

| opcode | makro |
|---|---|
| `reset cursor` | `ADD P, D1, B·1 mod 68`; `MOV R, RING`; `MOV G, 0`; `MOV C, 0` |
| `reset page/line/all` | řada `MOV` konstant |
| `set REG …` | `MOV REG, s` |
| `colkey` | `MOV e, ev.reset`; `BR e < 0, x`; `MOV P, e`; `x: MOV t, ev.turn`; `ADD P, P, t·1 mod 68`; `MOV ORIGIN, ev.origin` |
| `find` | `ADD pl, ORIGIN, ORIGINL·1 mod 17`; `ADD pl, pl, L·DIR mod 17`; `ADD t, pl, P·(−1) mod 17`; `ADD Q, P, t·1 mod 68`; pak větev podle `TAB op, OPT, pl` (níž) |
| `find` se čtvrtinou | `TAB qq, QUARTER, G`; `BR qq < 0, obyč`; `ADD Q, pl, qq·17 mod 68` |
| `find ring4` | `TAB j, FIND4, pl`; `BR j < 0, chyba`; `ADD Q, P, j·1 mod 68`; `chyba: FAIL` |
| operace znaku | `jmpq k`: `ADD Q, Q, 17k`; `view v`: `MOV OVR, v`; `beak`: `MOV Q, P`; `shift k`: `ADD P, P, k·sense mod 68` + další kopie `find` (≤ 3); `graph`: makro `graph_step` |
| `step K` | `ADD P, P, K·sense mod 68` |
| `step letter / run / length / cipherlast / cipherclass / wordlast` | `ADD t, L, 1` / `TAB t, RUNNING, P` / `MOV t, in.len` / `MOV t, in.last` / `MOV t, in.lastclass` / místo posledního písmene jako ve `find`; pak `ADD P, P, t·sense mod 68` |
| `align last` | místo posledního písmene `pl`; `ADD t, pl, P·(−1) mod 17`; `ADD P, P, t·1 mod 68` (pro sense −1 zrcadlově) |
| `emit V [+34] [glyph]` | `BR OVR >= 0 …`; `TAB v, RINGVIEW, R` (když `R`); ρ podle disku (`MOV ρ, P` / `ADD ρ, D2, D2L·1` / `MOV ρ, 0`); `ADD q, Q, 34`; [`READ v4glyf, ρ, q`]; `READ v, ρ, q` |
| `graph_step` | `TAB G, NEXT, G`; `TAB r, GRING, G`; `BR r < 0, x`; `MOV R, r`; `x:` |
| `mark free` | `CHOOSE c, 3`; `ADD c, c, 1` |
| `mark p3` / `c3` | `TAB c, MOD3PLUS1, P` / `… C` (pozpátku navíc rovnost s koncem slova, jinak `FAIL`) |
| zápis značky | `a+c×i+n`: `TAB s, MARKUNIT, c`; `PUT s` · běh `e`: `PUT e` c-krát (rozvinuto pro c = 1, 2, 3) |
| účinek značky | `turn`: `ADD P, P, c·sense`; `back`: `ADD P, P, c·(−sense)`; `ring`: `TAB R, MARKRING, c` |
| `markrun whole` | ve WORD: `BR in.last_before_mark != e, ok`; `FAIL` (kus před značkou nesmí končit `e`); jednotku `e` dodá profil |
| `inc` | `ADD C, C, 1 mod nC` |

Vynechaná písmena (`slip`) nejsou instrukce: jsou to dnes šum skórování. Ve VM2 buď pravidlo skórovače, nebo výslovná větev programu (`CHOOSE` „písař tady přeskočil“), podle toho, jestli to RemoteFox bere jako hypotézu o písaři, nebo jako toleranci měření.

Rozpočet stavu nezávisí na sadě: počítá se ze stavových registrů. Dnešní programy se vejdou beze změny (P, R, G, C se stejnými rozsahy).

### Jak ověřit, že stará hypotéza dá přes makra stejné čtení

Tři patra, od nejlevnějšího a nejsilnějšího:

1. **Přechodové tabulky (bez skórování).** Pro každý program a každé obsazení děr porovnat tabulku staré VM s tabulkou z maker: LETTER (stav, písmeno) → (pohled, buňka, další stav) a WORD (stav, poslední písmeno, rysy slova, značka) → další stav. Stará strana jsou `w->vw/col/nx` z `compile_letter` a výstup `word_map`; potřebuje to malý ladicí export ze starého C, nebo pythonové zrcadlo `run_block` (tři opcody ho už mají ve sondě k oddílu 5). **Shodné tabulky = shodné čtení pod jakýmkoli skórovačem.** Tohle je hlavní test.
2. **Zápis bit po bitu.** `vm_forward` stará proti nové: tytéž jednotky a hranice slov pro latinu ve tvaru f66r i po slovech (jako dnes `build_wheel_vm.py check` dělá proti `geo_readback`).
3. **Čtení zpět.** `vm_decode`: táž písmena každého slova a týž stav před a po slově na f66r a na plantech `wheel_vm_known` (Pater noster a Jan 1, tři fáze, vylosovaná nastavení), se starým skórovačem předaným zvenku a týmž pravidlem remíz (první index). Skóre ne bit po bitu (shoda s numpy padá), ale v toleranci 1e−9 relativně.

Sada programů: všech 10 368 strojů vlny 1 (`wave1_program`), všechny živé programy lidského prostoru (769 824 kombinací os včetně mrtvých; patro 1 je levné, jde celé), programy z `wheel_vm_known` a `wheel_vm_known_scribe`. Abeceda při testu: profil „legacy“, který zopakuje dnešní `Page.canonical` a první čtení kusu (místa 1 a 6 v tabulce prosakování), aby se srovnávalo totéž. Brána: 0 rozdílů; rozdíl opravuje makro, ne referenci.

## 7. Otázky pro RemoteFoxe

1. **Stav proti díře u začátku řádku.** Dnes je B díra po řádku (68 hodnot, každý řádek zvlášť, stav se mezi řádky nepřenáší). Má VM2 umět i variantu, kde řádek začíná tam, kde skončil předchozí (B jen posun, stav jde přes hranici řádku)? *Doporučení:* ano, jako přepínač programu; výchozí dnešní chování, aby šlo srovnávat.
2. **Rozpočet stavu.** Kód dnes pustí nejvýš 1 088 stavů (68 × 16), zadání počítá s 4 352 (68 × 4 × 4 × 4). Kolik? *Doporučení:* výchozí 4 352, nastavitelné; dnešní programy potřebují nejvýš 816.
3. **Profil abecedy na kole.** Jedou text a položky kola přes tentýž profil? A je místo 16 řady (`c`/`I`, dnes napevno `e` v `f57v_reading`) osa profilu (`e` / načatá lavice / vlastní znak)? *Doporučení:* jeden profil pro text i kolo, místo 16 a `c` prstence 4 jako jeho osa se třemi hodnotami; ostatní čtení kola (`saly`, `m` místo `g` …) zůstává čtením kola.
4. **Alternativy po výskytu v jednotce `letter`.** Dnes čte VM z každého slova jedno čtení, vybrané abecedou znaků (`sh` = `dee`, lavice = `eet`). Má VM2 brát všechna čtení slova (jako dnes `verbose`)? *Doporučení:* ano, mřížka přes všechna čtení; pevné čtení jen jako profil „legacy“ pro ověření shody se starou VM.
5. **Kde končí VM.** Viterbi bez váhy jazyka mezi 17 písmeny nevybere. Má VM dostat váhy jako tabulku zvenku (bigram 17 × 17 a sloupce W jako vstupní data, VM o latině nic neví), nebo má vydat jen přechodovou tabulku a mřížku a Viterbi patří skórovači? *Doporučení:* váhy jako vstupní tabulka; VM dělá Viterbi i dopředný chod nad čímkoli, co dostane, a skórovač je jen to, kdo tabulku vyrobí.
