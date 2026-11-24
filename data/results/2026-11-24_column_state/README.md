# 2026-11-24 column_state

```toml
jmeno = "column_state"
datum = 2026-11-24
co = "Sloupec znaků f66r (`f66r.16` až `.49`) proti 32 řádkům textu (`f66r.50` až `.81`): (A) kde na kole řádek bere a zda se to mění na řádcích se zvláštním znakem; první kus slova (prstenec 1 / 3, čtvrtina), koncovky `-eody` : `-edy`, `f` / `p`; (B) sloupec jako zápis ZMĚN s neseným stavem kola (zvláštní znak vybere disk, obyčejný znak přestaví jeho zobáček, ostatní disky drží)"
otazka = "Mění se „kde na kole řádek bere“ skokem na řádcích se zvláštním znakem (169, x, 172, 195) nebo na hranicích bloků víc než mezi sousedy? Skládá rodina neseného stavu slova řádku z položek po ruce víc se skutečným sloupcem než s přeházeným?"
mira = "A: profil slova přes všechny rozklady obálky (12 buněk prstenec 1/3/4 × čtvrtina), skok = TV mezi sousedními řádky minus skok očekávaný z délek řádků. B: slova řádku složená celá z kusů položek po ruce z vlastního stavu minus průměr ze stavů ostatních 31 řádků téhož člena (první míra, prostý počet slov z položek po ruce, neprošla kontrolou)."
nula = "A: třídy skoků přeznačené náhodně (20 000×), skoky proti slovům přeházeným mezi řádky (2000×), sloupec přiřazený řádkům v jiném pořadí (2000×), kolo rozdané `matched` a `matched` napříč prstenci 1, 3, 4 (po 20 losech). B: nejlepší člen celé rodiny na sloupci přeházeném přes jeho pozice (20 losů u rukopisu, 5 u každé kontroly); stav nenesený (každý řádek z nakreslené polohy jen se svými znaky)."
kontrola = "B: zasazený text s délkami jeho řádků a slov, podíl f slov z položek po ruce jednoho člena se skutečným sloupcem, zbytek z kusů kdekoli na prstencích 1, 3, 4; zasazený člen první při f = 1,0 / 0,5 / 0,3 nad nejlepším z rodiny na přeházených sloupcích; text zasazený z přeházeného sloupce pod nulou. A: bez zasazeného textu."
skript = "workbench/b0/2026-11-24_sloupec/column_where.py, column_first.py, column_state.py (společné column_common.py; pro běh mimo workbench sloučené make_try.py do jednoho souboru try_sloupec_state.py, s box.report), column_carry.py (H1), first_line_fp.py (H3 f/p); průzkumné sondy, ne komponenty"
commit = "viz git log"
verdikt = "ne (H1 slabé ne, H2 ne, výseč ne kde kontrola prošla, H3 ne; f/p na prvním řádku jen s rukou a jazykem): B se skutečným sloupcem +19,5 proti nejlepšímu z rodiny na přeházených sloupcích medián +18,5, max +26,1 (p 0,33) při prošlé kontrole; A skok na zvláštním znaku ne, opak (řádek se zvláštním znakem je předchozímu blíž) slabě a i na rozdaném kole, tedy vlastnost písmen, ne kola"
vysledek = "A: přebytek skoku do řádků se zvláštním znakem −0,015 proti +0,022 (order, p(menší) 0,011; nejméně kusů 0,001; height 0,13 / 0,003), rozdané matched −0,017; bloky a odstavce nic. Stejný znak: řádky si jsou méně podobné (čtvrtina prvního kusu −0,050, koncovky height −0,170), i na rozdaném kole. B: kontrola +167,6 / +79,9 / +46,6 proti max +44,2 / +23,8 / +25,5; rukopis +19,5, nula medián +18,5, max +26,1. Pokračování: H1 bigramy f66r +0,055 (p 0,16), f49v −0,044 (p 0,73); H2 + výseč paprsek / ±1 / ±2: rukopis p 0,52 / 0,14 / 0,57, kontrola ±4 a čtvrtiny neprošla; H3 bez prvních řádků nejnižší p 0,095; f mezi p/f na prvních řádcích 39 z 392, ruka 1 21/104, ruka 2 1/94. Nezávislý test na f49v: nerozhodnuto, kontrola 6 a 7 z 10 pod registrovanými 8 z 10. f/p v půlkách kola: 9 z 9, p 0,003 až 0,034 podle nuly; obrácený střed závisí na zdroji úhlu."
fakta = ["I391", "I392"]
soubory = ["column_where_run.txt", "column_first_run.txt", "column_state_run.txt", "column_carry_run.txt", "first_line_fp_run.txt", "column_state_window_ray_run.txt", "column_state_window_1_run.txt", "column_state_window_2_run.txt", "column_state_window_4_run.txt", "column_state_window_quarter_run.txt", "column_f49v_run.txt", "fp_halves_run.txt", "fp_centre_run.txt"]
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

## Pokračování 24. 11.: H1, H2, výseč, H3 (zadání agentky kola z lomu výš)

Hypotézy H1 až H3 a výseč formulovala agentka kola a subagentka z anomálií výš, ne on.

**H1, zvláštní znak = „nastavení se nemění, pokračuje se“** (`column_carry_run.txt`; jen text, bez kola).
- Předpověď byla zapsaná před během (stojí na začátku výpisu); f49v slouží jako nezávislé svědectví.
- Míra: podobnost řádku s řádkem nad ním uvnitř odstavce. Hlavní je sdílené dvojice znaků (bigramy), vedle toho slova, rozdělení znaků a kusy nejlevnějších rozkladů.
- Nuly: přeházený sloupec a přeházené řádky, po 5000.
- **Kontrola na f66r prošla:** zasazený text „nese nastavení“ vyjde p 0,003 až 0,090 (4 z 5 pod 0,01), text „bez nesení“ p 0,48 až 0,98.
- **Na f49v kontrola sílu nemá:** text s nesením vyjde pod 0,05 jen 1 z 5. f49v má uvnitř odstavce jen 3 takové přechody (`f49v.12`, `.22`, `.30`).
- **Rukopis, f66r, hlavní míra:**
  - `order`: D +0,055, p 0,16;
  - `height`: −0,005, p 0,44.
- Na kusech rozkladů f66r ano: `order` +0,095, p 0,006; `height` +0,070, p 0,019. Kusy jsou ale tatáž obálka jako v A a A ukázala, že to dá i rozdané kolo.
- **f49v předpověď nepotvrdilo:** bigramy −0,044, p 0,73; kusy +0,024, p 0,34.
- Bez přechodů z prvního řádku odstavce slábne i f66r (bigramy p 0,34, kusy p 0,010).
- Verdikt: **slabé ne**. Tvar textu, který s neseným nastavením počítá, to nenese; zůstává jen otisk v kusech obálky, který nerozliší kolo.

**H2, obyčejný znak = RELATIVNÍ krok** a **výseč místo paprsku** (`column_state_window_*_run.txt`).
- **Rodina B rozšířená na 64 896 členů:** kopie navíc `rel_cw` / `rel_ccw`. Zobáček aktivního disku se posune o k míst řady, k = místo znaku v řadě (`o` 1 … 172 17, `f`/`p` 9), po směru nebo proti; z nakreslené polohy se počítá od místa 0.
- **Po ruce** v pěti bězích: paprsek, okno ±1, ±2, ±4 místa řady kolem zobáčku, celá čtvrtina místa zobáčku.
- Míra je přestavěná (vlastní stav minus stavy ostatních řádků), takže velikost množiny po ruce neodměňuje. Kontrola pro každou šířku: zasazený absolutní (`nearest`) i relativní (`rel_cw`) člen, f = 0,3, 5 přeházených sloupců. Rukopis proti 20.
- Pět samostatných běhů, jeden na šířku (6 až 24 min každý).

  | po ruce | kontrola nearest: zasazený / nejlepší z nuly max, pořadí | kontrola rel_cw | rukopis, všechny řádky: nejlepší / nula medián (rozsah), p | bez prvních řádků, p | jen první řádky, p |
  |---|---|---|---|---|---|
  | paprsek | +46,6 / +25,5, 1. | +45,5 / +30,4, 1. | +19,5 / +19,4 (+14,2 až +26,1), 0,52 | 0,86 | 0,71 |
  | ±1 | +26,8 / +21,5, 1. | +23,4 / +19,5, 34. | +21,8 / +18,2 (+12,5 až +26,5), 0,14 | 0,14 | 0,19 |
  | ±2 | +21,5 / +18,1, 11. | +22,2 / +21,0, 55. | +16,1 / +16,6 (+12,1 až +28,0), 0,57 | 0,095 | 0,71 |
  | ±4 | +13,0 / +17,0, 136. (neprošla) | +19,7 / +17,6, 7885. (neprošla) | +10,4 / +13,4, 0,86 | 0,095 | 0,43 |
  | čtvrtina | +13,2 / +16,1, 755. (neprošla) | +11,0 / +12,6, 20 012. (neprošla) | +14,5 / +13,1, 0,29 | 0,14 | 0,57 |

  - Text zasazený z přeházeného sloupce je ve všech šířkách pod nulou nebo na ní.
  - Rozsah v závorce je rozsah **nejlepšího člena** přes 20 losů. Medián člena rodiny je jiné číslo (u paprsku −2,9).
- **Čtení tabulky:**
  - Kontrola prošla celá jen u paprsku a u ±1 pro absolutního člena.
  - U ±1 relativně a u ±2 skutečný sloupec vyhraje nad nulou, ale zasazeného člena nenajde.
  - **±4 a čtvrtina kontrolou neprošly**: množiny po ruce se mezi řádky překrývají tolik, že při f = 0,3 míra nic nerozliší. Čísla rukopisu tam nesoudím.
- **Rukopis:** nikde p < 0,05; nejmenší dosažitelné p je 1/21 ≈ 0,048.
- **Zkušební kámen `f66r.54`** (potřebuje `qokar` prstence 1 a `oteeody` prstence 4 nad čtvrtou čtvrtinou):
  - nejvíc slov ze svého stavu přes rodinu: 7 z 8 (paprsek, ±1), 8 z 8 (±2, ±4: 3392 členů; čtvrtina: 37 312 členů);
  - nejlepší člen rodiny na všech řádcích ho píše 0 (paprsek), 3 (±1, ±2, ±4) a 8 (čtvrtina, kde kontrola neprošla).
  - Řádek tedy jde napsat, ale ne týmž členem, který nese stránku.
- Verdikt: **H2 ne** (paprsek, ±1, kontrola prošla); **výseč ±2 slabé ne** (kontrola zčásti); **±4 a čtvrtina nerozhodnuto** (kontrola neprošla, chybí míra, která na širokém okně rozliší).

**H3, první řádek odstavce jako zvláštní třída:**
- **B:** míra zvlášť na řádcích, které nejsou první (27), a jen na prvních řádcích (5: `f66r.50`, `.57`, `.63`, `.67`, `.70`), každá proti vlastní nule. Nic pod 0,05; bez prvních řádků je nejnižší p 0,095 (±2, ±4).
- **A:** bez přechodů, které se dotýkají prvního řádku (do řádků 8, 9, 14, 15, 18, 19, 21, 22): zvláštní znak dál blíž předchozímu řádku jen u `order` (p(menší) 0,049, s nejméně kusy 0,006, n = 4); u `height` ne (0,30 / 0,033).
- `column_first` (první kus, koncovky) se bez prvních řádků nepřepočítal.

**`f`/`p` na prvním řádku odstavce** (`first_line_fp_run.txt`; 750 odstavců, ZL; jeho čtení dává táž čísla):
- První vysoký znak prvního řádku je `p` 353×, `f` 39×, `t` 207×, `k` 148×.
- Mezi `p`/`f` se volba váže na ruku (MI 0,053 bitu, p < 0,001; `f`: ruka 1 21/104, ruka 2 1/94, ruka 3 14/173) a jazyk (0,029 bitu, p < 0,001; A 21/106, B 17/282). Slabě na předchozí odstavec (0,021, p 0,04: po `f` 4/14, po `p` 10/157).
- Nikde se tím nezlepší odhad nad „vždy `p`“ (0,901): `f` je všude menšina.
- Na f66r a f49v (8 odstavců) ani znak sloupce, ani slovo bloku `f`/`p` neurčí: `f66r.57` má znak sloupce `f` a začíná `t`, `f49v.28` má 140 a začíná `f`. Vzorek je moc malý na test.

**Nové hypotézy z lomu:**
- Ve sloupci „bez prvních řádků“ se ve třech šířkách (±1, ±2, ±4) nahoru opakují relativní členové `rel_ccw` na `12|3|4`, výběr disku jen `x`, reset na odstavci (p 0,14, 0,095, 0,095); ve čtvrtině `rel_ccw` na `12|3|4` s neseným stavem. Není to nález (týž text, výběr po prohlédnutí), ale je to tvar k nezávislému testu: tutéž úzkou podrodinu pustit na f49v (vlastní sloupec 26 znaků, text bez kola předem nezkoumaný).
- `f` na prvních řádcích jde s rukou 1 a jazykem A. Kandidát: `f`/`p` není nastavení řádku, ale vlastnost písaře nebo části knihy (kolo v jiné poloze pro jiný oddíl).

**Meze pokračování:**
- Běhy na x86_64 a aarch64 (výpisy jmenují architekturu).
- Zamíchání: kontroly po 5, rukopis po 20.
- Relativní krok začíná z místa 0, ne ze zobáčku v nakreslené poloze.
- Výseč bere položky na středech míst řady v okně, ne celé oblouky.
- H1 na f49v nemá sílu (kontrola 1 z 5).
- `f`/`p` se čte z EVA, jak je napsané (lavice podle svého vysokého znaku).
- Jednosouborový skript `try_sloupec_state.py` je generovaný (`make_try.py`), zdrojem pravdy jsou `column_common.py` a `column_state.py`.

## Nezávislý test na f49v (podrodina zmrazená z f66r)

**Co je zmrazené předem** (commit `column_f49v` před během; registrace `box.control`, sha256 33694ede… v `column_f49v_run.txt`, zapsaná před prvním řádkem):
- Podrodina, která se na f66r opakovaně dostávala nahoru (bez prvních řádků, ±1, ±2, ±4): `rel_ccw` (zobáček aktivního disku o k míst řady zpět), rozložení `12|3|4`, disk vybírá jen `x`, reset na odstavci.
- Šířky paprsek, ±1, ±2, kde kontrola na f66r prošla aspoň zčásti.
- Volné jako na f66r: „další disk“ / `x` jmenuje disk 3 / disk 4, startovní disk, řada jako výstup.
- **Míra:** přestavěná (slova ze stavu řádku minus průměr ze stavů ostatních řádků), hlavní na řádcích, které neotevírají odstavec (`f49v.2`, `.28`, `.36` vynechané), vedle na všech.
- **Nula:** sloupec přiřazený řádkům v jiném pořadí (26 znaků přeházených), nejlepší člen podrodiny na každém z 200 zamíchání.
- **Úspěch:** p ≤ 0,05.
- **Kontroly:**
  - zasazený člen nalezen nahoře (se stejnými stavy) v ≥ 8 z 10 zasazených textů;
  - nad nulou v ≥ 8 z 10;
  - text zasazený z přeházeného sloupce nad nulou v ≤ 1 z 5.
  - Zasazený text: tvar f49v, podíl 0,3, člen okno ±1 / číselné znaky jako `x` / další disk / start disk 4.
- Na f49v se nic neladilo.

**Přenos na f49v** (jediná volba, vedená jako osa, cena nezávislosti 2 možnosti):
- f49v nemá `x`, má jiné zvláštní znaky (140, 192, 164) a znak stojí u KAŽDÉHO řádku: znaky jsou liché lokusy `f49v.1` až `.51`, řádky sudé `.2` až `.52`. Pravidlo „řádek bez znaku drží stav“ tu tedy nenastane.
- Osa: `none` (žádný znak f49v disk nevybírá, pohybuje se stále startovní disk) / `numbered` (140, 192, 164 dělají, co `x`). Znak mimo řadu, který disk nevybírá, nic nemění.
- Podrodina má 2 × 3 × 2 × 2 × 3 šířky = 72 členů.

**Výsledek** (`column_f49v_run.txt`, x86_64, 168 s):
- **Kontrola neprošla**: zasazený člen nahoře v 6 z 10, nad nulou v 7 z 10 (p 0,005 až 0,27, medián 0,012).
- Negativní kontrola prošla (0 z 5).
- **Verdikt: nerozhodnuto, protože f49v na tuto podrodinu sílu nemá.** 26 řádků (23 bez prvních) a podíl 0,3 jsou těsně pod registrovaným prahem.
- Číslo rukopisu proto nesoudím: nejlepší +6,5 proti nule průměr 8,8 (sd 3,9), p 0,71; na všech řádcích p 0,50.

**Nepostavené: míra pro široké výseče.** Na ±4 a celé čtvrtině kontrola neprošla, protože množiny po ruce sousedních stavů se z velké části kryjí a „vlastní minus ostatní“ se rozplyne. Míra, která by srovnávala jen ROZDÍLY mezi stavy řádků (kusy, které má po ruce stav řádku a nemá stav řádku předchozího, a slova řádku, která jdou jen z nich), by velikost i překryv rušila. Nepostaveno, není vyzkoušeno, jestli by kontrolou prošla.

## `f`/`p` v půlkách kola: nula a obrácený střed (`fp_halves_run.txt`, `fp_centre_run.txt`)

Na kole to bylo vidět okem, až po prohlédnutí. Výsledky jsou proto po prohlédnutí, ne předpověď.

**Co je dané:**
- 4 čtvrtiny řady v nakreslené poloze (začátky 308,55°, 46,25°, 135,2°, 219,85°).
- Prstence 1 a 3: 6 položek s `f` a 2 s `p`. S prstencem 4: 7 s `f`, 2 s `p`.
- Místo položky je střed oblouku jejích změřených glyfů.
- Shoda: položka s `f` ve čtvrtinách 1–2 (kde má řada na místě 9 `f`), položka s `p` ve čtvrtinách 3–4.

**Na nakresleném kole:** 8 z 8 (prstence 1, 3) a 9 z 9 (1, 3, 4). Půlky otočené o čtvrtinu (`f` v 2–3, `p` v 4–1): 2 z 8 a 2 z 9.

**Nuly** (4000 losů; podíl losů se všemi shodami, pak rozdělení počtu shod ve výpisu):

| nula | 8 z 8 (1, 3) | 9 z 9 (1, 3, 4) | otočené půlky, podíl ≥ nakreslené |
|---|---|---|---|
| `matched` napříč prstenci (položka jen na místo položky se stejným počtem znaků) | 0,013 | 0,0075 | 0,89 / 0,95 |
| přeházené po obvodu, každý prstenec zvlášť | 0,0067 | 0,0030 | 0,96 / 0,98 |
| každý prstenec otočený o náhodný úhel (pořadí zůstává, sousedé zůstanou sousedy) | 0,065 | 0,034 | 0,79 / 0,86 |

Rozdělení počtu shod pro 9 z 9:
- `matched` napříč prstenci: medián 5;
- přeházené: medián 5;
- otočení: dvouvrcholové. Položky s `f` stojí blízko sebe (prstenec 1 od 3° do 64°, prstenec 3 na 336° a 71°), takže při otočení padnou buď skoro všechny do půlky, nebo skoro žádná.

**Verdikt: platí slabě.** Je to vázané na půlky řady (otočené půlky nic) a p je 0,003 až 0,034 podle nuly. Nejpřísnější nula je otočení, protože drží, že položky s `f` stojí pohromadě; pod ní je 9 z 9 v 3,4 % losů.

**Obrácený střed** (jen dva nápisy s `f`/`p`: `ocfhor` a `oparairdly`):
- **Výsledek závisí na zdroji úhlu.**
  - `box.sources.wheel.centre()` dává nápisu jeden úhel:
    - `ocfhor` 224° (čtvrtina 4, 4° za hranicí 3/4);
    - `oparairdly` 124° (čtvrtina 2, 11° před hranicí 2/3);
    - oba tedy v „cizí“ půlce.
  - Změřené glyfy (`box.sources.wheel.glyphs`) dávají jinak:
    - `ocfhor` je paprsek na 196 až 212° (čtvrtina 3, cizí půlka);
    - `oparairdly` je oblouk 123 až 155° se středem na 140° (čtvrtina 3, správná půlka).
  - Obrácený je tedy jistě jen `ocfhor`, a i to jen o jednu čtvrtinu vedle hranice.
- **Kolik je to důkazu:** dva nápisy oba v cizí půlce vyjdou náhodou s pravděpodobností 1/4; jeden ze dvou s 1/2.
- **Hypotézy z anomálie, ne výklad.** Obě nabízené („střed je druhá strana téhož disku“ a „střed se čte proti řadě“) posílají úhel t na 2 · 308,55° − t. V poloze se proto nerozliší, rozlišuje je jen směr písma.

  | mapa | `ocfhor` jeden úhel / glyfy | `oparairdly` jeden úhel / glyfy | nápisy, které sdílejí dvojici znaků s položkou prstence 1 nebo 3 do 10° (nula: náhodná otočení středu) |
  |---|---|---|---|
  | nakresleno | cizí / cizí | cizí / vlastní | 13 (průměr nuly 9,5, p 0,16) |
  | zrcadlo / proti řadě | vlastní / vlastní | cizí / cizí | 8 (p 0,78) |
  | otočení o půl (kontrola) | vlastní / vlastní | vlastní / cizí | 10 (p 0,47) |

- **Co by předpovídalo zrcadlo** (zadní strana disku): ostatní nápisy středu by po zrcadlení ležely nad položkami, se kterými sdílejí kusy. Nesedí: po zrcadlení 8 sdílení proti 13 v nakreslené poloze (`otodaram` nad `rkedam` / `dkedar`, `okear` nad `daram`, `qokar`, `kedar`). Písmo by na lícové straně běželo proti směru prstenců a glyfy by byly zrcadlové. Nesedí ani to: všechny čtyři obloukové nápisy (`otodaram`, `oparairdly`, `olkeedal`, `otardaly`) mají glyfy po směru hodin jako prstence a čtou se jako běžná slova.
- **Co by předpovídalo „čtení proti řadě“:** stejné polohy jako zrcadlo (sdílení 8, nesedí). Obloukové nápisy by byly psané proti směru hodin, aby se tak četly; jsou psané po směru. Paprskové nápisy (`aralarar`, `okeely`, `ocfhor`, `okear`, `arkaldy`) směr v datech nemají, úhel glyfů je skoro stálý.
- **Verdikt: otevřené, spíš ne.** Mapa, která obrátí `ocfhor`, obrátí i `oparairdly` do cizí půlky. Ostatní nápisy jsou s položkami prstenců příbuznější v nakreslené poloze než zrcadlené (13 proti 8, ale ani to nad nulou: p 0,16).
- **Co by rozhodlo:**
  1. Který úhel středu platí: jeden úhel `centre()` a změřené glyfy se u těchto dvou nápisů liší o 15 až 19°, a oba leží 4 až 11° od hranice čtvrtiny.
  2. Pohled na sken, jestli jsou glyfy středu zrcadlové (nesouměrné tahy `k`, `y`, `f`).
  3. Směr psaní paprskových nápisů (od středu ven, nebo dovnitř) proti směru čtení prstenců.

  Další nápisy s `f`/`p` ve středu nejsou, takže počtem se to nerozhodne.

**Příkazy** (z `data/`, W = `../workbench/b0/2026-11-24_sloupec`):

```
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_where.py > results/2026-11-24_column_state/column_where_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_first.py > results/2026-11-24_column_state/column_first_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_state.py --shuffles 20 --plant-shuffles 5 > results/2026-11-24_column_state/column_state_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/column_carry.py > results/2026-11-24_column_state/column_carry_run.txt
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/first_line_fp.py > results/2026-11-24_column_state/first_line_fp_run.txt
```

Výseč: pět samostatných běhů, jeden na šířku (6 až 24 min každý), z `data/` (jednosouborový skript, workbench na cestě netřeba):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/try_sloupec_state.py --window 2 --plant-copies nearest,rel_cw --plant-shares 0.3 --plant-shuffles 5 --shuffles 20
```

Test na f49v, z `data/` (jednosouborový skript):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/try_sloupec_f49v.py --plants 10 --null-draws 200
```

`f`/`p` v půlkách a střed, z `data/`:

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/fp_halves.py --part halves
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/fp_halves.py --part centre
```
