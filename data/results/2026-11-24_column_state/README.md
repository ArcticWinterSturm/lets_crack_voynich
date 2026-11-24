# 2026-11-24 column_state

```toml
jmeno = "column_state"
datum = 2026-11-24
co = "Sloupec znaků f66r (`f66r.16` až `.49`) proti 32 řádkům textu (`f66r.50` až `.81`): (A) kde na kole řádek bere a zda se to mění na řádcích se zvláštním znakem; první kus slova (prstenec 1 / 3, čtvrtina), koncovky `-eody` : `-edy`, `f` / `p`; (B) sloupec jako zápis ZMĚN s neseným stavem kola (zvláštní znak vybere disk, obyčejný znak přestaví jeho zobáček, ostatní disky drží)"
otazka = "Mění se „kde na kole řádek bere“ skokem na řádcích se zvláštním znakem (169, x, 172, 195) nebo na hranicích bloků víc než mezi sousedy? Skládá rodina neseného stavu slova řádku z položek po ruce víc se skutečným sloupcem než s přeházeným?"
mira = "A: profil slova přes všechny rozklady obálky (12 buněk prstenec 1/3/4 × čtvrtina), skok = TV mezi sousedními řádky minus skok očekávaný z délek řádků. B: slova řádku složená celá z kusů položek po ruce z vlastního stavu minus průměr ze stavů ostatních 31 řádků téhož člena (první míra, prostý počet slov z položek po ruce, neprošla kontrolou)."
nula = "A: třídy skoků přeznačené náhodně (20 000×), skoky proti slovům přeházeným mezi řádky (2000×), sloupec přiřazený řádkům v jiném pořadí (2000×), kolo rozdané `matched` a `matched` napříč prstenci 1, 3, 4 (po 20 losech). B: nejlepší člen celé rodiny na sloupci přeházeném přes jeho pozice (20 losů u rukopisu, 5 u každé kontroly); stav nenesený (každý řádek z nakreslené polohy jen se svými znaky)."
kontrola = "B: zasazený text s délkami jeho řádků a slov, podíl f slov z položek po ruce jednoho člena se skutečným sloupcem, zbytek z kusů kdekoli na prstencích 1, 3, 4; zasazený člen první při f = 1,0 / 0,5 / 0,3 nad nejlepším z rodiny na přeházených sloupcích; text zasazený z přeházeného sloupce pod nulou. A: bez zasazeného textu."
skript = "workbench/b0/2026-11-24_sloupec/column_where.py, column_first.py, column_state.py (společné column_common.py); průzkumné sondy, ne komponenty, bez box.report"
commit = "viz git log"
verdikt = "ne: B se skutečným sloupcem +19,5 proti nejlepšímu z rodiny na přeházených sloupcích medián +18,5, max +26,1 (p 0,33) při prošlé kontrole; A skok na zvláštním znaku ne, opak (řádek se zvláštním znakem je předchozímu blíž) slabě a i na rozdaném kole, tedy vlastnost písmen, ne kola"
vysledek = "A: přebytek skoku do řádků se zvláštním znakem −0,015 proti +0,022 (order, p(menší) 0,011; nejméně kusů 0,001; height 0,13 / 0,003), rozdané matched −0,017; bloky a odstavce nic. Stejný znak: řádky si jsou méně podobné (čtvrtina prvního kusu −0,050, koncovky height −0,170), i na rozdaném kole. B: kontrola +167,6 / +79,9 / +46,6 proti max +44,2 / +23,8 / +25,5; rukopis +19,5, nula medián +18,5, max +26,1."
fakta = []
soubory = ["column_where_run.txt", "column_first_run.txt", "column_state_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree sloupec_1124), 24. 11. 2026"
```

**Otázka.** RemoteFox 24. 11. 2026 (chat agentky kola): „ty polozky sloupce 66 jsou docela zajimavy, ptze skoro urcite jsou nastaveni kola, takze ti rikaj neco co se nastavuje a kde se sifruje. specialni znaky jako x ti urcuji kola“; „vstupni pismeno musi vstoupit bud na 2 nebo 4. spis na 2. znaky co tam jsou a kniha je nepise jsou velmi zajimavy; vstupni abeceda, co je vymazana z textu knihy a nikdy se nebere“. Dřív 29. 10.: „pozor, máme taky víc prstenců. pořád je možný, že jeden nastavuje řádek a druhej stránku“; 11. 11.: „asi meni nastaveni po kazdym radku“.

Hypotéza nese agentka kola, ne on: sloupec není 34 nezávislých nastavení, ale zápis změn s neseným stavem. Vychází z anomálie, že řádky se stejným znakem sdílejí kusy míň než náhodou (T158, I72).

**Dvě přiřazení znak → řádek** (osa; oba zdroje ověřené):
- `order`: pořadí z papírového přepisu, `o` bez textu jsou znaky 18 a 26;
- `height`: nejbližší řádek na skenu (`data/f66r_sloupce.tsv`); `f66r.77` a `.79` bez znaku, dva znaky u `f66r.67`, `.73`, `.75`, `.78`.

Řádky se zvláštním znakem:
- `order`: `f66r.58` (169), `.59` (x), `.71` (172), `.72` (x), `.74` (195), `.79` (x);
- `height`: místo `.79` je to `.78` (o, x).

Odstavce jsou `f66r.50`–`.56`, `.57`–`.62`, `.63`–`.66`, `.67`–`.69`, `.70`–`.81`.

**Výsledek.**

- **A, kde řádek bere** (`column_where_run.txt`, tabulka po řádcích):
  - Skok do řádků se zvláštním znakem je MENŠÍ než jinde. Přebytek nad skokem čekaným z délek řádků (`order`):
    - všechny rozklady −0,015 proti +0,022, p(menší) 0,011;
    - jen rozklady s nejmenším počtem kusů p(menší) 0,001.
  - Přiřazení `height` dává p(menší) 0,13 / 0,003.
  - Hranice bloků a odstavců: nic (p 0,15 až 0,75).
  - Na kole rozdaném `matched` je přebytek −0,017 (20 losů) a nakreslené kolo pod všemi rozdanými je jen proti 7 z 20 losů. **Kontinuita je vlastnost písmen těch řádků, ne nakresleného kola.** p 0,011 a 0,001 jsou spočítané po prohlédnutí, ne předem.

- **První kus slova** (`column_first_run.txt`):
  - **Obálka prstenec prvního kusu u většiny slov neurčí.** Přes všechny rozklady jde první kus u většiny slov z prstence 1 i 3; jen z prstence 3 ani jedno slovo z 271. Při nejmenším počtu kusů jen z prstence 3 0 až 2 slova na řádek, jen z prstence 1 nejvíc `f66r.51` (6) a `.54` (5).
  - Prstenec prvního kusu se na řádcích se zvláštním znakem nemění (p 0,48). Čtvrtina se mění méně, p(menší) 0,047, ale rozdané kolo dává totéž (0,119 proti 0,108).
  - **Řádky se stejným znakem sloupce si jsou méně podobné než řádky s různým** (T158 znovu):
    - čtvrtina prvního kusu (nejméně kusů): rozdíl −0,050, p(menší) ≈ 0,014;
    - koncovky (`height`): −0,170, p(menší) ≈ 0,04;
    - na rozdaném kole −0,03 až −0,04.
  - V nesdíleném `matched` zůstává položka na svém prstenci, takže čísla „z kterého prstence“ jsou tam z definice stejná; proto je vedle i `matched` napříč prstenci.
  - Koncovky `-eody` : `-edy`: `f66r.50`–`.53` 0 : 9, `.54`–`.55` 7 : 1. Se znakem sloupce se nemění (p 0,32).

- **`f` a `p`:**
  - **Na kole** (`box.sources.wheel`) platí 9 z 9:
    - položky s `f` jsou jen nad čtvrtinami 1 a 2: prstenec 1 `soefchees`, `defo`, `f`, `ofol`; prstenec 3 `ofchey`, `yf`; prstenec 4 `f` (q1);
    - položky s `p` jen nad čtvrtinou 3: prstenec 1 `pchchy`, `opaiin`; prstenec 4 `p` nemá;
    - **střed je obráceně**: `ocfhor` leží ve čtvrtině 4, `oparairdly` ve čtvrtině 2.
  - **V textu** jsou slova s `f` / `p` skoro jen na prvních řádcích odstavců: `f` 8 ze 48 a `p` 9 ze 48 slov, jinde 2 a 5 ze 241.
  - Řádky se znakem `f`, které nejsou první (`.64`, `.65`, `.69`): 1 slovo s `f` z 29 proti 1 z 212 jinde. Řádek se znakem `p` (`.80`): 0 z 9. Vzorek nic neříká.

- **B, nesený stav** (`column_state_run.txt`):
  - **Rodina má 43 264 členů**, osy:
    - přiřazení, rozložení `12|3|4` / `1|2|34` / `1|2|3|4`;
    - výběr disku jen `x` nebo `x`+169+172+195, jako „další disk“ nebo pevný disk podle znaku (všechna zobrazení), a startovní disk;
    - kopie znaku řady: první / nejbližší / po směru / v půlce podle posledního `f`/`p`;
    - `o` bez textu: reset všeho / nic / reset aktivního / jako obyčejné `o`;
    - odstavec: stav nesený / resetovaný; řada výstupní ano / ne.
  - **První míra neprošla kontrolou.** Prostý počet slov z položek po ruce odměňuje velikost množiny po ruce, ne její shodu s řádkem: text zasazený z přeházeného sloupce dal 204 slov a zasazený člen při f = 0,5 skončil na 906. místě. Míra ze zadání by bez kontroly prodala velikost množiny jako nález.
  - **Přestavěná míra:** vlastní stav minus průměr stavů ostatních řádků téhož člena.
  - **Kontrola na přestavěné míře prošla:** zasazený člen (`order 12|3|4`, výběr disku všemi čtyřmi zvláštními znaky „další disk“, start disk 3, nejbližší kopie, `o` nic, nesený stav) je první (spolu se členy se stejnými stavy).

    | f | zasazený člen | nejlepší z rodiny na 5 přeházených sloupcích (medián / max) |
    |---|---|---|
    | 1,0 | +167,6 | +37,0 / +44,2 |
    | 0,5 | +79,9 | +21,5 / +23,8 |
    | 0,3 | +46,6 | +20,9 / +25,5 |

    Text zasazený z přeházeného sloupce a hledaný se skutečným sloupcem: +33,7, pod nulou (medián +46,5).
  - **Rukopis:** nejlepší +19,5 (`height 1|2|34`, `x` pevně na disk 1, start disk 34, kopie v půlce, `o` resetuje aktivní). Nejlepší z rodiny na 20 přeházených sloupcích: medián +18,5, max +26,1, 6 z 20 ≥, p 0,33. Medián člena rodiny na skutečném sloupci −3,9.
  - Stav nenesený: +6,4. Nesený vyhrává i na přeházených sloupcích, takže je to vlastnost rodiny, ne sloupce.
  - **Ukázka u nejlepšího člena:**
    - `f66r.58` (169): zobáček disku 34 na `169v` q1, po ruce prstenec 1 `soefchees`, `d`, prstenec 3 `daiin`, prstenec 4 `sheky`, `oteeody`. Jde 7 z 10 slov.
    - `f66r.59` (x): aktivní je disk 1, disk 34 drží od `.58`; 4 slova.
    - `f66r.71` (172): disk 1 na `172` q1, prstenec 1 `shkeal`, prstenec 3 `ofchey`; 3 slova.
    - `f66r.54`–`.56`: 0 slov. `.54` potřebuje `qokar` (prstenec 1) i `oteeody` (prstenec 4) ve čtvrté čtvrtině a jeden paprsek je nedá.

**Rozsahy.** U kontroly a rukopisu jsou nuly „nejlepší člen celé rodiny na přeházeném sloupci“: rozsah přes losy (medián, max) je rozsah nejlepšího z výběru, ne rozsah členů. Medián člena rodiny (rukopis −3,9) je zvlášť.

**Osy, které rozhodla agentka (ne on):**
- výběr disku jen `x` / i 169, 172, 195;
- čtvrté pravidlo pro `o` bez textu („jako obyčejné `o`“);
- kopie „v půlce podle `f`/`p`“;
- `sh`, `air` a 195 (když nevybírá disk) nic nemění;
- po ruce jen paprsky točných disků, v mezeře obě sousední položky;
- řada výstupní jako osa;
- přestavba míry po neprošlé kontrole;
- délky slov zasazeného textu z jeho řádků;
- kusy „kdekoli“ z prstenců 1, 3, 4.

**Meze:**
- Řada (prstenec 2) ve všech rozloženích stojí; čtyři točné disky (i s řadou) nejsou.
- Zobáček disku 34 je `v` prstence 3 (`box.wheel.thread.beak_ring`), ne `v` prstence 4.
- „Po ruce“ je JEDEN paprsek na disk (položka, jíž glyf na paprsku patří, v mezeře obě sousední); výseč nezkoušena.
- Obyčejný znak staví zobáček absolutně na znak řady; relativní krok nezkoušen.
- Zamíchání jsou zkrácená (20 u rukopisu, 5 u každé kontroly), takže nejmenší dosažitelné p je 1/21 ≈ 0,048 u rukopisu a 1/6 ≈ 0,17 u kontrol. Marže kontrol je velká.
- Části A jsou bez zasazeného textu.
- Sondy jsou ve workbench, bez `box.report`; index obálky nad rozdaným kolem (`dealt_index`) je lokální, patřil by do `box.wheel.envelope`.

**Soubory:**
- `column_where_run.txt`: A, profil po řádcích a skoky;
- `column_first_run.txt`: první kus, čtvrtiny, koncovky, `f`/`p`, testy a rozdané kolo;
- `column_state_run.txt`: B, kontrola, rukopis, nenesený stav, stavy po řádcích.

**Příkazy** (z `data/`, W = `../workbench/b0/2026-11-24_sloupec`):

```
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_where.py > results/2026-11-24_column_state/column_where_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_first.py > results/2026-11-24_column_state/column_first_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_state.py --shuffles 20 --plant-shuffles 5 > results/2026-11-24_column_state/column_state_run.txt
```
