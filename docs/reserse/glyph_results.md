# Abeceda z obrázků — milník 1 (30. 9. 2026)

Kontext a plán: `glyph_alphabet.md`. Linku postavil agent (Sonnet) v `scripts/glyphs/`, doběhnutí přerušil konec session; analýzu a kalibraci jsem pustila znovu nad jeho uloženými daty.

## Co je hotové

- **Skeny:** 28 stránek v plném rozlišení z Yale IIIF v `data/scans/` (bylinář f1r–f17v, f31r, f41r, f48r, f66r–f70r, balneo f75r–f77r, f88r, f99r, recepty f103r–f116r).
- **Linka** (`scripts/glyphs/`): `fetch_scans` → `segment` (inkoust vs. pergamen, řádky, souvislé kusy) → `align` + `words` + `consensus` (spárování slov s přepisem ZL3b, ponechána jen slova potvrzená shodou) → `hmm` (rozdělení slova na glyfy EVA) → `glyph_crops` (výřezy, `data/scans/glyph_crops.pkl`) → `features` + `shapes` + `analysis` (shlukování bez štítků, porovnání s EVA) → `calibrate` (totéž na uměle vykresleném textu).
- Spuštění z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/analysis.py` (35 s), `.../calibrate.py`.

## Data

4026 výřezů glyfů s EVA štítkem, 15 štítků (`a c d e h i k l n o q r s t y`; `ch` = `c` + `h` zvlášť). **Skoro všechno od [písaře 3](../../PISARI.md)** (3584; písař 1: 142, 2: 269, 5: 31, 4: 0) — stránky receptů mají nejčistší text.

## Jak se čtou čísla

- **AUC dvojice:** jak dobře jde podle tvaru rozeznat dva znaky (0,5 = vůbec, 1,0 = dokonale). Kontroly: „zamíchané“ (štítky náhodně prohozené, musí být ~0,5) a „půlky“ (jeden znak rozdělený náhodně na dvě skupiny, musí být ~0,5).
- **5-NN shoda:** vezmu výřez, najdu 5 tvarem nejpodobnějších; jak často mají stejný EVA štítek.
- **Podíl párování 1:1 (Bherzetův bod 4):** shluky tvarů spárované se štítky EVA jedna-na-jednu (maďarský algoritmus); kolik výřezů to párování vysvětlí, proti témuž se zamíchanými štítky.

## Výsledky

| | Voynich (písař 3 hlavně) | umělý text, čisté štítky | umělý text, 25 % špatných štítků | 40 % špatných |
|---|---|---|---|---|
| 5-NN shoda | 0,57 (zamíchané 0,09) | — | 0,66 | 0,51 |
| párování 1:1, 15 shluků | 0,33 (náhoda 0,11) | 0,37 (30 shl.) | 0,36 | 0,31 |
| `c`/`s` (ch/sh) | 0,88 | 0,99 | 0,90 | 0,86 |
| `k`/`t` | 0,78 | 1,00 | 0,91 | 0,86 |
| `a`/`o` | 0,87 | 0,98 | 0,87 | 0,81 |
| `e`/`c` | 0,92 | 0,96 | 0,83 | 0,77 |
| `n`/`r` | 0,83 | 1,00 | 0,91 | 0,82 |
| `o`/`e` | 0,93 | 0,96 | 0,86 | 0,80 |

- Všechny kontroly (zamíchané, půlky) ~0,5 ✓.
- **Voynich se chová jako text z různých písmen s ~25–40 % chybných štítků.** Žádná dvojice EVA znaků nespadla k 0,5 → **v tomto rozlišení EVA nic nerozlišuje zbytečně**; všechny dvojice jsou tvarově jiné asi tak, jak jsou jiná různá písmena.
- Nejhůř oddělitelné: `a`/`e` 0,72, `h`/`i` 0,77, `k`/`t` 0,78, `l`/`r` 0,79, `l`/`n` 0,79. `a`/`o` ve stejném okolí 0,69 (jen 96 výřezů).
- **`k`/`t` (a `ch`/`sh`):** tvarem jsou různé (0,78 / 0,88), chováním stejné ([dřívější měření: nic nepředpoví volbu](../archiv/EXPERIMENTY_do_2026-10-29.md#co-rozhoduje-mezi-k-a-t)) → **[dva tvary, jedno písmeno](../archiv/EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno)** — přesně Bherzetova kombinace „tvar + chování“: jiný tvar, stejné chování = varianta ruky.
- Přenos mezi písaři (naučeno na písaři 3): písař 2 0,45, písař 1 0,24 → ruce se liší víc, než by se čekalo od stejné abecedy psané jinou rukou; ale písař 1 má jen 142 výřezů.


## Čištění výřezů podle šířky (`scripts/glyphs/clean.py`)

Ponechány jen výřezy, jejichž šířka je blízko mediánu šířky svého štítku (tvar do filtru nevstupuje, takže oddělitelnost uměle nevyrobí).

| šířka vzhledem k mediánu | výřezů | 5-NN shoda | párování 1:1 (k = 15) | k/t | n/r | c/s | a/o |
|---|---|---|---|---|---|---|---|
| bez filtru | 4026 | 0,57 | 0,33 | 0,78 | 0,83 | 0,88 | 0,87 |
| 0,7–1,4× | 1954 | 0,66 | 0,38 | 0,84 | 0,91 | 0,96 | 0,87 |
| 0,8–1,25× | 1327 | 0,69 | 0,44 | 0,89 | 0,94 | — | 0,81 |
| 0,85–1,15× | 905 | 0,69 | 0,41 | — | — | — | 0,79 |

- Čištění zvedá skoro všechno (jak se čeká u skutečně různých písmen se šumem ve štítcích).
- **Výjimka `a/o`:** s čištěním oddělitelnost KLESÁ (0,87 → 0,79; ve stejném okolí už dřív 0,69, n = 96). Chováním se liší (`a` před `i/in`, `o` v `ol/or/qo`), tvarem do sebe přecházejí → po prohlídce náhledů (`images/glyphs/label_a_clean.png`, `label_o_clean.png`) NEJSPÍŠ ARTEFAKT: výřezy `o` často zachytí tah sousedního glyfu (vodorovný tah z `ch` před ním, svislou čárku za ním) a `o` + čárka vypadá jako `a`. Rozhodne až lepší řezání slov na glyfy.

## Slabiny

- **Rozdělení slova na glyfy je největší zdroj chyb:** shluk k15/14 (978 výřezů) je koš na výřezy přes 2–3 glyfy (`cco`, `ol`, kusy slov) — viz `images/glyphs/cluster_k15_14.png`. Naproti tomu čisté shluky existují (k23/2 = 78 gallows `k`, všechny stejný tvar).
- Rysy tvaru jsou slabé: i čistý umělý text dá párování 1:1 jen 0,37 (NMI 0,52).
- Skoro jen písař 3; písař 4 chybí úplně.
- Kalibrace je na vykresleném písmu, ne na skutečném rukopisu se známým písmem (krok 2 plánu stále chybí).

## Další kroky

1. Vyhodit špatné výřezy: jistota rozdělení z HMM, šířka glyfu, počet souvislých kusů — cíl snížit chybné štítky pod 15 %.
2. Lepší rysy tvaru (HOG / malá síť učená kontrastně na párech „tentýž glyf ve dvou kopiích slova“).
3. Víc stránek od písařů 1, 2, 4, 5 → model ruky po písařích.
4. Kalibrace na skutečném rukopisu se známým písmem (gotická latina kvůli čárkám `i/n/m/u`; písmo, které neumíme).
5. Teprve pak hledat skrytá rozlišení (jeden EVA znak = dva tvary) — při dnešním šumu by se ztratila.


# Milník 2 (30. 9. 2026): lepší řezání, víc písařů, model ruky, kalibrace na gotické latině

Všechno z milníku 1 zůstalo nedotčené (`glyph_crops.pkl`, `words.pkl`, staré skripty, sekce výše). Nová data jsou vedle: `scans/lines.pkl`, `lineres.pkl`, `glyph_crops2.pkl`, `gothic_*`. Spouští se z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/<skript>.py`.

## Jak se čtou nová čísla

- **Chyba řezu (label error):** podíl výřezů, které nejsou tím jedním glyfem, který jim přisoudil přepis (kus glyfu, dva glyfy, prázdno). Na syntetických řádcích se dá spočítat přesně (známe pravé pozice), na skutečných jen odhadem.
- **Odhad od oka (audit):** 96 náhodných výřezů na jednom listu (`images/glyphs/audit_*.png`, nad každým číslo, štítek a slovo s vyznačeným glyfem); počítám ty, které zjevně nejsou jeden čistý glyf. Je to subjektivní, chyba ±5 bodů.
- **5-NN shoda:** vezmu výřez, najdu 5 tvarem nejpodobnějších a podívám se, jestli mají stejný štítek EVA (náhodně by vyšlo ~0,09).
- **Podíl párování 1:1 (Hungarian):** shluky tvarů (KMeans bez štítků) se spárují se štítky každý s jedním; podíl výřezů, které tímhle párováním vysvětlím. Kontrola „null“ = totéž se zamíchanými štítky (~0,10).
- **NMI:** kolik informace o štítku EVA je ve shluku (0 = nic, 1 = vše).
- **AUC dvojice:** jak dobře jde podle tvaru rozeznat dva štítky (0,5 = nejde, 1,0 = bezchybně); „halves“ = kontrola, kde se jeden štítek náhodně rozpůlí (musí vyjít ~0,5); „same-context“ = jen výřezy se stejným předchozím a následujícím glyfem, aby souseda nešlo použít jako nápovědu.
- **Efektivní šum štítků:** podle jaké úrovně náhodně prohozených štítků na syntetickém textu (křivka 5-NN shody) vychází stejná shoda jako na skutečných datech. Je to horní mez, protože skutečné ruce se tvarově překrývají víc než umělý font (viz kalibrace na gotice níže).

## 1. Řezání na glyfy

### Co bylo špatně v M1 (změřeno na 1222 slovech, která prošla shodou)
- 37 % slov má šířku mimo ±25 % mediánu téhož slova; 10 % má uvnitř mezeru ≥ 32 px (v „slově“ jsou dvě slova). Zpětný pohled na montáž: slovní rámečky často zabíraly sousední slova nebo kus slova a HMM je pak poctivě rozřezal podle štítků.
- Nevyjádřený zdroj chyb: stopování řádků předpokládá jediný blok s rovnoměrnou roztečí. Balneologické stránky a část bylináře mají odstavce oddělené obrázky (f80r: pět bloků), takže řádek v pásu neodpovídal řádku přepisu ani přibližně. To je důvod, proč M1 měl skoro jen písaře 3 (recepty, jeden pravidelný sloupec).

### Co jsem udělal (`linehmm.py`, `blocks.py`, `gates.py`)
1. **Řádkový HMM** (`linehmm.py`): jeden Viterbi přes celý řádek s pořadím glyfů z přepisu. Stavy: 3 podstavy na glyf (každá s minimální délkou 2 sloupce, úzké `i`, `l` s 1), mezera mezi slovy, volitelná mezera uvnitř slova, volitelné „smetí“ mezi slovy (hvězdy, skvrny), okraje řádku. Prázdné sloupce uvnitř glyfu jsou drahé. Doby trvání i tvary se učí tvrdým EM, do učení jdou jen slova s konzistentními šířkami. Hranice slov a glyfů se tak hledají společně, ne po sobě.
2. **Blokové stopování** (`blocks.py`): pro každý odstavec z přepisu (počet řádků) se dynamickým programováním najde hřeben řádků v profilu inkoustu; každý odstavec (nebo souvislá skupina) se pak stopuje starým stopovačem. Pro každou stránku se podle skóre (jen velikosti glyfů, nikdy tvar) vybere lepší z obou metod (`crops2.keep_best_method`). 3782 řádků (1876 starou + 1906 novou metodou) na 76 stránkách; uvolněný tokenizér přijímá i `?`, `@NNN`, `[a:b]` (jako zástupný znak) a `<->` (jako mezeru).
3. **Brány** (`gates.py`): jen velikostní. Šířka glyfu vůči mediánu štítku po odečtení měřítka řádku (`glyph band`), největší odchylka glyfu ve slově (`word deviation`), plocha inkoustu 0,55–1,8× medián, výška ≥ 0,6× medián, největší souvislý kus ≥ 65 % inkoustu (proti „posypu“), ≥ 40 px inkoustu. Tři úrovně: **clean** (0,5 / 0,3), **strict** (0,7 / 0,4), **loose** (0,9 / 0,5).

### Čísla
**Syntetické řádky** (skutečný EVA text, cizí font, náhodné posuny a překryvy, `noise.py`; správnost = překrytí s pravým glyfem ≥ 0,5):

| | chyba řezu bez bran | s branami | ponecháno |
|---|---|---|---|
| M1 slovní HMM (dostal správné hranice slov, 120 řádků) | 14,7 % | 4,4 % (šířka 0,7–1,4×) | – |
| M2 řádkový HMM (žádné hranice slov, 700 řádků) | 13,4 % | strict 1,0 %, loose 2,1 % | 65 %, 74 % |

**Skutečná data, odhad od oka** (písař 3 pro M1, jinak podle listu):

| sada | zjevně špatných výřezů z 96 |
|---|---|
| M1, bez filtru (písař 3) | ~50 % |
| M1, pásmo šířky 0,7–1,4× (písař 3) | ~30 % |
| M2 strict, písař 3 | ~9 % |
| M2 strict, písař 2 | ~15 % |
| M2 clean, písař 1 / strict, písař 1 | ~13 % / ~25 % |
| M2 clean, písař 5 | ~16 % |

**Efektivní šum podle syntetické křivky** (5-NN shoda skutečných dat → úroveň náhodně zaměněných štítků, která dává stejnou shodu; křivka: 0 % → 0,945, 10 % → 0,86, 20 % → 0,76, 30 % → 0,66, 40 % → 0,55):

| | 5-NN | efektivní šum (horní mez) |
|---|---|---|
| M1, celé (písař 3 hlavně) | 0,57 | ~38 % |
| M1, pásmo šířky | 0,66 | ~30 % |
| M2 písař 3 clean / strict / loose | 0,85 / 0,80 / 0,75 | 11 % / 16 % / 21 % |
| M2 písař 2 clean / strict | 0,77 / 0,69 | 20 % / 26 % |
| M2 písař 5 strict, písař 1 strict | 0,62 / 0,51 | 34 % / >40 % |

Dvě metody se shodují na písaři 3: šum je pod 15 % (od oka ~9 %, křivka ≤ 16 %, a to je horní mez). Skutečné gotické písmo (níže) dává při stejných bránách 5-NN jen 0,82–0,87, ne 0,945 jako umělé; když se strop posune tam, vychází šum písaře 3 kolem 5 %. **Cíl < 15 % splněn pro písaře 3 a (od oka) 2; pro písaře 1 a 5 jen v úrovni clean, kde je málo výřezů; písař 4 nesplněn.**

Pozor na výběrové zkreslení: EM se učí na slovech s konzistentními šířkami a brány také jedou podle šířek, takže výsledek je „pravidelné glyfy“. Nepravidelné ale skutečné varianty (velmi široké `m`, `p`, `f`) se ztrácejí (`p` zbývá 46 výřezů, `f` 17, `g` 0 z 627, 151, 39).

## 2. Víc písařů: počet výřezů po branách

| úroveň | písař 1 | písař 2 | písař 3 | písař 4 | písař 5 |
|---|---|---|---|---|---|
| bez bran (surový výstup HMM) | 12807 | 33351 | 26831 | 1945 | 4433 |
| clean | 562 | 2346 | 4066 | 32 | 304 |
| strict | 1061 | 4172 | 5584 | 73 | 524 |
| loose | 1617 | 6068 | 7063 | 135 | 757 |
| šířka 1,0 / 0,55 | 1889 | 7139 | 7760 | 167 | 910 |

- Cíl ≥ 800: **písař 1 splněn od strict, písař 2 a 3 s velkou rezervou, písař 5 na hraně (757 loose, 910 při 1,0/0,55, kde je šum vyšší), písař 4 nesplněn (32–226).**
- Písař 4: v přepisu má rovný text (typ P) jen ~2400 glyfů, a to na diagramech (f67r2 je hvězdná mapa s rozházeným textem, f68v, f70r2 …), kde řádkové stopování nedrží. Většina jeho textu (tisíce glyfů) je v kruzích a paprscích diagramů a zodiaku a vyžadovala by polární rozvinutí; to jsem nedělal.
- Stažené nové skeny: f3v–f6v, f16r–f22v, f24r/v, f35v, f37v, f93r, f100r (písař 1), f75v–f84v (písař 2), f41v, f48v, f57r, f66v (písař 5), f68v, f69r, f67v (písař 4); celkem 77 skenů (`fetch_more.py`).

## 3. Model ruky po písařích (`hand.py`, obrázky `images/glyphs/hands_<tier>_<písmeno>.png`)

Prostor tvarů je společný (PCA 30 složek přes všechny písaře), takže se dá měřit napříč.

| písař | výřezů (strict) | rozptyl uvnitř štítku | vzdálenost mezi štítky | poměr mezi/uvnitř | 5-NN |
|---|---|---|---|---|---|
| 3 | 5542 | 185 | 314 | 1,69 | 0,80 |
| 2 | 4144 | 275 | 334 | 1,22 | 0,69 |
| 5 | 510 | 226 | 203 | 0,90 | 0,56 |
| 1 | 1004 | 250 | 181 | 0,72 | 0,49 |

Poměr „mezi/uvnitř“ říká, kolikrát je vzdálenost mezi středy písmen větší než rozptyl téhož písmene (vyšší = písmena lépe rozlišitelná). Řazení kopíruje šum štítků (nejčistší písař 3 je nahoře), takže **neříká, že písař 1 píše „nečitelněji“**, jen že jeho data jsou špinavější (vybledlý inkoust, posyp).

**Přenos mezi písaři** (5-NN naučený na řádku, testovaný na sloupci, vyvážená přesnost přes štítky přítomné u obou; strict):

| trénink \ test | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| 1 | – | 0,43 | 0,51 | 0,50 |
| 2 | 0,38 | – | 0,67 | 0,59 |
| 3 | 0,43 | 0,64 | – | 0,65 |
| 5 | 0,47 | 0,62 | 0,71 | – |

Písaři 2, 3, 5 se přenášejí na sebe (0,59–0,71, srovnej s 0,56–0,80 uvnitř písaře, náhoda ~0,07), ruka 1 se neúčastní (0,38–0,51). Na obrázku `hands_strict_k.png` mají písaři 2, 3, 5 stejný gallows `k` (dvě svislice s příčkou), zatímco `k` písaře 1 je jiný tvar, což se shoduje s Davisem ([písaři se poznají](../../PISARI.md) hlavně podle gallows). `hands_strict_a.png`: `a` u 2, 3, 5 vypadá stejně, u písaře 1 se `a` a `o` míchají (AUC a/o = 0,51 u písaře 1, 0,89 / 0,95 / 0,78 u 2, 3, 5).

**Dvojice podle toho, ve kterých rukou se dají oddělit** (strict; jen dvojice měřitelné u ≥ 3 písařů, práh 0,75 = oddělitelné, 0,65 = ne):
- **oddělitelné u všech měřených rukou: 76 dvojic** (skoro všechno, např. a/d, a/k, c/d, d/e, e/k, e/l, i/k, k/o, q/t, s/t; to jsou „opravdová písmena“ v tomhle smyslu).
- **jen u některých rukou (4 dvojice): a/o (písař 1 = 0,51), c/e (písař 5 = 0,54), e/s (písař 1 = 0,58), k/t (písař 2 = 0,61, písař 3 = 0,80, písař 1 = 0,86 z mála dat).** V úrovni loose přibývají a/s, c/s, h/s.
- **Nejhůř oddělitelné pořadím napříč písaři:** c/s, k/t, e/s, o/s, c/e (strict); k/t, c/s, e/s, c/e, o/s (loose). Pořadí párů se mezi písaři shoduje (Spearman 0,61–0,84 přes ~55–105 párů), tedy „těžké dvojice“ jsou těžké u všech, ne náhoda.
- Pozor: `s` je vzácné a dost cizích sousedů se do něj vlévá, proto je v mnoha „těžkých“ párech; to nemusí být vlastnost písma.

## 4. Dvojice, párování 1:1 a i/ii/iii proti M1

**Dvojice (AUC podle tvaru; pooled = všichni písaři, max 2500 výřezů na písaře; „SC“ = stejný kontext):**

| dvojice | M1 surově | M1 pásmo šířky | M2 clean pooled | M2 strict písař 3 | M2 strict písař 3, SC |
|---|---|---|---|---|---|
| c/s (ch/sh) | 0,88 | 0,96 | 0,76 | 0,75 | 0,78 |
| k/t | 0,78 | 0,84–0,89 | 0,78 | 0,79 | 0,80 |
| a/o | 0,87 | 0,87 → 0,79 (užší pásmo) | 0,93 | 0,95 | 0,91 |
| e/c | 0,92 | – | 0,88 | 0,91 | – |
| r/s | – | – | 0,94 | 0,93 | – |
| n/r | 0,83 | 0,91–0,94 | 0,96 | 0,95 | 0,82 |
| d/l | – | – | 0,95 | 0,93 | – |
| p/f | – | – | – | – | 0,70 (159/36, bez bran, s kontrolou 0,56) |
| y/g | – | – | – | – | `g` má 0 výřezů po branách |
| cth/ckh (t vs k mezi c a h) | – | – | – | – | 0,72 pooled strict, n = 17/24 |

Co se změnilo:
- **a/o:** v M1 oddělitelnost s čištěním klesala (0,87 → 0,79) a podezření bylo na artefakt řezání. Teď s lepším řezáním roste na 0,93–0,96, i v identickém kontextu (0,88–0,91). **Potvrzeno: pokles v M1 byl artefakt.**
- **c/s (ch/sh) a k/t:** v M1 vycházelo c/s 0,88–0,96, teď 0,71–0,78, a to stabilně přes všechny brány (0,70–0,76 od „nic“ po „strict“) a v identickém kontextu (0,71–0,80). Nejsou to tedy dvě téměř totožná písmena (AUC by bylo ~0,5, kontrola „halves“ 0,49–0,53), ale patří mezi nejhůř oddělitelné dvojice u všech rukou. To sedí s [dřívějším výsledkem „různý tvar, stejné chování“](../archiv/EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno), jen s výrazně nižší mírou tvarové odlišnosti než v M1.
- `n/r`, `l/r` zůstávají dobře oddělitelné i ve stejném kontextu (0,89–0,98); `d/l` je 0,91 bez omezení, ale jen 0,66 (pooled strict) při hlídání souseda, takže část oddělení `d/l` dělá kontext.
- **cth/ckh:** 0,72 (n = 17/24) až 0,61 v loose; příliš málo dat na závěr.
- **p/f, y/g:** po branách nezměřitelné (viz výše), jediné číslo p/f je bez bran a hrubé.

**Párování 1:1** (k = 15 shluků, KMeans bez štítků → maďarské přiřazení ke štítkům EVA):

| | podíl vysvětlený párováním | null (zamíchané štítky) | 5-NN | NMI |
|---|---|---|---|---|
| M1 surově | 0,33 | 0,11 | 0,57 | – |
| M1 pásmo šířky | 0,38–0,44 | – | 0,66–0,69 | – |
| M2 pooled clean / strict / loose | 0,44 / 0,38 / 0,34 | 0,10 | 0,78 / 0,70 / 0,60 | 0,43 / 0,35 / 0,28 |
| M2 písař 3 clean / strict / loose | 0,44 / 0,41 / 0,39 | 0,10 | 0,85 / 0,80 / 0,75 | 0,47 / 0,42 / 0,39 |
| M2 písař 2 clean / strict / loose | 0,43 / 0,37 / 0,34 | 0,11 | 0,77 / 0,69 / 0,64 | 0,45 / 0,39 / 0,36 |
| **Gotická latina** (15 nejčastějších písmen, 4000 výřezů, k = 15) clean / strict / loose; první číslo = start podle počtu minim, v závorce start s nominálními šířkami EVA | 0,51 / 0,45 / 0,48 (0,42 / 0,41 / 0,41) | 0,11 | 0,87 / 0,85 / 0,82 (0,83 / 0,82 / 0,80) | 0,53 / 0,46 / 0,47 (0,45 / 0,42 / 0,42) |
| umělý text (čisté štítky, strict) | 0,50 | – | 0,945 | – |

Písař 3 v úrovni clean a strict dosahuje na stejné míry (4000 výřezů, 15 tříd) hodnot skutečné gotické rukopisné abecedy. Jaké shluky se spárují nejlíp (písař 3, strict): `k` (85 % čistota), `d` (64 %), `l` (67 %), `n` (50 %), `i` (68 % štítku v jednom shluku). Hůř `a` (4 %), `c` (0 %), `s` (1 %), `t` (22 %), `e`, `h` (~31 %): slepé shlukování slévá kulatá malá písmena (a, o, e, c) do dvou tří shluků, přestože s učitelem se `a`/`o` dají oddělit z 0,95.

**i / ii / iii** (`iruns2.py`): u každého běhu `i` se z inkoustu spočítají svislé tahy (vrcholy profilu sloupců), nezávisle na řezech uvnitř běhu.
- 1 × `i`: 99–100 % běhů má 1 tah; 2 × `i`: 93–100 % má 2 tahy (n = 96–258 podle brány, jednotlivě u písařů 2 a 3 stejně); 3 × `i`: n = 14, z toho 57 % tři tahy (jen bez bran).
- Bez bran vychází 89 % (1×) a 64 % (2×, 30 % má 1 tah). Brány vybírají slova s pravidelnými šířkami, takže část „dokonalé shody“ vyrábí výběr. Fakt, že *v dobře zarovnaných slovech* `ii` skutečně dělá dva tahy a šířka `ii` je dvojnásobná (28 px proti 13–14 px), je ale silná stopa, že [jde o počet, ne o zvyk](../archiv/EXPERIMENTY_do_2026-10-29.md#je-pocet-carek-i-ain-aiin-zvyk-pisare); hlasování o `iii` (nedostatek dat) zatím nic neříká.

## 5. Kalibrace na skutečném rukopisu (`gothic.py`, `gothic_run.py`)

Rukopis: Leipzig UB, Ms 758 (Bohemia, ~1320–40, textualis libraria, 15 stran, 459 řádků) z CREMMA-Medieval-LAT (HTR-United, licence dat na GitHubu). Stažené skeny a ALTO XML jsou v `data/scans/gothic/`. Přepis se použil **jen k dosazení pořadí písmen** (základní písmena bez kombinujících znamének, ostatní znaky jako zástupné `*`) a k hodnocení; celý zbytek je stejná linka jako pro Voynich: řádkový HMM s plochým startem, EM, brány, shlukování bez štítků. Řádky (výška) jsem převzal z XML, ne hledal.

| | 5-NN | shluky 1:1 (k = počet písmen) | NMI |
|---|---|---|---|
| plochý start s nominálními šířkami EVA (`i` 0,5, `u` 1,0, `n` 0,9, `m` 1,6) | 0,85 / 0,83 / 0,81 (clean / strict / loose) | 0,45 / 0,42 / 0,42 | 0,49 / 0,46 / 0,46 |
| plochý start s počtem minim (`i` 1, `u` 2, `n` 2, `m` 3) | 0,88 / 0,86 / 0,85 | 0,46 / 0,47 / 0,40 | 0,49 / 0,49 / 0,45 |

**Minimy i/u/n/m:**
- Při nominálních šířkách EVA HMM **selže na minimech**: štítek `u` dostane jen jeden tah (100 % výřezů `u` má 1 vrchol, podle písma mají 2) a `u` se pak shlukuje s `i` (v shluku 1127 `i` + 629 `u`). Zarovnání podle štítků nedokáže rozdělit řady minim, pokud nemá správnou představu o šířce.
- S šířkami podle počtu minim vycházejí tahy v inkoustu správně (`i` 1,00 jeden tah, `u` 0,98 dva, `n` 1,00 dva, `m` 0,85–0,97 tři).
- **Slepé shlukování (4 shluky) na tvaru bez šířky:** rozliší `i` (jedno minimum) od {`u`, `n`, `m`} (ARI 0,52–0,57), ale `u`, `n`, `m` nerozliší ani s přidanou šířkou a výškou (shluk 489 `u` + 524 `n` + 363 `m`). S učitelem je párová AUC 0,95–1,00 (i ve stejném kontextu 0,92–1,00).
- Závěr pro Voynich: nesupervizovaný tvar stačí na „kolik minim“ (1 vs. víc), ne na „které písmeno se dvěma minimy“. Počet tahů `i` v `ii` se dá změřit (viz výše), rozlišení `in` vs. `iin` by se muselo ověřit stejnou cestou.
- U vzácnějších rozdílů v gotice: c/e 0,96–1,00, a/o 1,00, d/l 1,00, r/s 0,99–1,00, f/s 0,89–0,95, t/c 0,94–0,97. Tj. skutečně odlišná písmena vycházejí ~1,00, kdežto Voynich má několik dvojic na 0,7–0,8 (c/s, k/t, u písaře 5 i e/c).

## Co je pořád rozbité

- **Písař 4 chybí** (73 výřezů strict). Potřeboval by rozvinutí kruhových a paprskových textů.
- **Písaři 1 a 5** mají špinavější data (vybledlý inkoust, posyp, zaškrtnuté opravy, dva sloupce s `<->` na f41/f48), čisté zůstává 300–560 výřezů a šum kolem 13–16 % (od oka) jen v úrovni clean; při ≥ 800 vychází ~25 % (písař 1 strict).
- **Vzácná písmena** (`p`, `f`, `g`, `m`, `x`) padají skoro celá při branách podle šířky; pro `p/f`, `y/g`, `cth/ckh` je málo dat.
- **Řezání minim závisí na představě o šířkách:** `i` mám z M1 jako 0,5, gotický test ukázal, že špatná představa o šířce `u` rozbije celou třídu. U Voynichu nemáme nezávislou představu o šířkách (`in`, `iin`, `m`), takže tam může být stejná chyba, kterou brány nevidí (podobné šířky, ale špatné tahy).
- **Slepé shlukování** slévá kulatá malá písmena (a/o/e/c) a nerozlišuje minimové řady; ostatní pravdy o „opravdových písmenech“ jsou z metody s učitelem (AUC po párech).
- **Výběrové zkreslení** brán (viz výše) je hlavní riziko interpretace: měříme, co se dá pravidelně zarovnat.
- Krok 5 (gotika) používá jiný rukopis než Yale Beinecke (dostupná byla jen CREMMA-LAT s přepisem), a hrubý převod přepisu (bez zkratek, kombinující znaménka pryč) dělá u zkratek chyby v počtu glyfů; ty se v číslech projeví jako šum.

## Kód (nové soubory v `scripts/glyphs/`)

`fetch_more.py` (skeny), `lines.py` + `build_lines.py` (pásy řádků), `blocks.py` (odstavcová hřebenová DP), `linehmm.py` (řádkový HMM, EM), `linereal.py` (běh na Voynichu), `crops2.py` (výřezy + výběr metody po stránkách), `quality.py`, `gates.py` (brány), `synth2.py`, `segeval.py`, `noise.py` (syntetická kalibrace), `analysis2.py` (M1 vs M2 analýza), `hand.py` (model ruky), `iruns2.py` (tahy `i`), `gothic.py`, `gothic_run.py` (kalibrace), `audit.py`, `segview.py` (řezy nad inkoustem). Obrázky: `images/glyphs/audit_<úroveň>_s<písař>.png`, `audit_m1_*.png`, `audit_gothic_strict.png`, `hands_<úroveň>_<písmeno>.png`, `segview_*.png`.


# Milník 3 (30. 9. 2026) — skrytá písmena: skrývá některý glyf EVA dvě písmena?

Kód: `scripts/glyphs/hidden_lib.py` (knihovna), `hidden_run.py` (běh: `voynich [písaři]`, `loose`, `wide`, `montage`, `gothic`), `hidden_probe.py` (sondy kandidátů a test síly). Spouští se z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/glyphs/hidden_run.py voynich 321`. Vstup: výřezy milníku 2, brána strict (písaři 3 a 2 hlavně, písař 1 zvlášť), rysy stejné jako v `analysis2` (miniatura + šířka + svislý rozsah, PCA 30). Tabulky jsou z jednoho běhu; čísla se od běhu k běhu nemění (vše má pevný seed).

## Jak se čtou čísla

- **Slepé rozdělení (k = 2, 3):** KMeans bez štítků uvnitř jednoho glyfu a jednoho písaře; předtím se odstraní shluk menší než 8 % (ořezané kusy, skvrny).
- **Silhouette z:** o kolik směrodatných odchylek je silhouette rozdělení nad rozdělením gaussovských dat se stejnou kovariancí. Pozor: vychází vysoké skoro všude (data mají těžké ocasy), takže samo o sobě nic nedokazuje.
- **stab (stabilita):** rozdělení se udělá zvlášť na sudých a lichých stránkách a porovná se (ARI); 1 = totéž rozdělení, 0 = každá půlka dělí jinak. Skutečný podtvar musí mít stabilitu vysoko.
- **AUC mezi shluky vs náhodné půlení:** AUC oddělení dvou shluků je vždy ~1,00 (shluky jsou z definice oddělené), i u gaussovského šumu; náhodné půlení dává 0,4–0,55. Proto se AUC neberou jako důkaz, hlavní je stabilita.
- **Odstraněno chyb kontextem:** držená předpověď volby podtvaru z kontextu (učení na sudých stránkách, test na lichých a naopak) proti „vždy převládající podtvar“; 0 = kontext nepomáhá. Pod čarou je permutační p-hodnota (zamíchané podtvary).
- **Duální test kontext → tvar (nový, výrazně citlivější):** nepotřebuje slepé rozdělení. Gaussovský model tvaru (10 hlavních složek) s průměrem závislým na kontextu se drží na neviděných stránkách; „zisk“ = o kolik nat na výřez lépe předpoví tvar ze skutečného kontextu než ze zamíchaného, „z“ = totéž ve směrodatných odchylkách zamíchání (300 zamíchání). Kontexty: `all` = pozice v slově + předchozí + další glyf + poslední glyf předchozího slova, a zvlášť `pos` `prev` `next` `pw` `line`. Slovní identita se v duálním testu nepoužívá.

## Proč dvě metody: slepé dělení v kontrolách selhává

Kontrola „vím, že jde o dvě písmena“ je rozhodující:

| kontrola (dvě štítky slité do jednoho) | slepý split zná pravdu (ARI) | stabilita k=2 | duální z / zisk | kontext předpoví PRAVÝ štítek |
|---|---|---|---|---|
| **a+o, písař 3** (pozitivní) | 0,00 | 0,00 | **16,9 / 0,86** | 71 % zbylých chyb pryč |
| **a+o, písař 2** | 0,01 | 0,01 | **13,1 / 0,72** | – |
| a+o, písař 1 (ruka je nerozlišuje, AUC 0,51) | 0,03 | 0,10 | 1,9 / 1,3 | – |
| e+c, písař 3 (pozitivní) | -0,01 | -0,02 | **13,0 / 0,81** | 89 % |
| e+c, písař 2 | – | 0,06 | 4,1 / 0,29 | – |
| **k+t, písař 3** (negativní) | 0,00 | 0,00 | 0,5 / 0,12 | 0 % |
| k+t, písař 2 | – | 0,19 | 0,9 / 0,14 | 0 % |
| ch+sh, písař 3 (negativní) | 0,04 | 0,00 | -0,6 / -0,33 | 0 % |
| ch+sh, písař 2 | – | -0,02 | -1,0 / -0,96 | – |
| **gotika n+m** | 0,82 | 1,00 | 20,3 / 1,26 | 47 % |
| **gotika i+u** | 0,99 | 0,99 | 45,3 / 1,57 | 40 % |
| gotika a+o | 0,78 | 0,88 | 14,2 / 0,37 | 14 % |
| **gotika u+n** | **0,03** | 0,04 | 20,9 / 1,02 | 63 % |
| gotika c+e | 0,00 | 0,88 | 36,8 / 1,47 | 70 % |

- **Slepé dělení podle tvaru najde skryté písmeno jen tam, kde se písmena tvarem hodně liší** (gotika n/m, i/u, a/o). Ve Voynichu **neobnoví ani a/o** (přitom s učitelem AUC 0,95): KMeans dělí podle největší nuisance osy (tloušťka tahu, vyplněnost), ne podle písmene. V gotice selže i na u+n (písmena se liší jen spojením minim) a najde stabilní, ale špatnou osu u c+e (stabilita 0,88, ARI 0). **Slepý split tedy tvoří jen slabý důkaz „ano“ a téměř žádný důkaz „ne“.**
- **Duální test v obou pozitivních kontrolách (Voynich, písař 3 a 2, n ≥ 700) vychází z ≈ 13–17 a zisk 0,7–0,9 nat**; negativní kontroly k+t a ch+sh z ≈ -1…1. To je stupnice: skutečné rozdílné písmeno = z kolem 13+ a zisk ~0,7+.
- **Duální test není specifický v gotice:** i jednotlivá gotická písmena mají z 10–40 a zisk 0,5–4 (e 18,5 / 0,68; i 40,8 / 1,43; t 32,5 / 2,2; s 24,8 / 4,4), tedy stejnou velikost jako sloučené dvojice (nm 1,26; iu 1,57). Skutečná ligaturová ruka ovlivňuje tvar podle sousedů (spoje, dotyky). Pro Voynich to znamená: **velký zisk by sám o sobě nebyl důkaz skrytého písmena**. Voynichovy strict výřezy jsou čistší (jednotlivé glyfy mají zisk ≤ 0,43).
- **Síla podle počtu výřezů:** kontrola a+o podvzorkovaná na n = 90 / 190 dává z ≈ -0,5…1,5 (nedetekuje), na n = 400 z ≈ 1,5–6,5, na n = 511–586 při volné bráně z 4,7–6,9. **Glyf s méně než ~400 výřezy nelze na úrovni a/o posoudit** (r, n, s, ch u písaře 3, t, celý písař 1).

## Výsledky po glyfech (strict, písaři 3 | 2)

„Split stab.“ = stabilita slepého rozdělení k = 2 (0 = nestabilní), „duální z / zisk“ = všechny kontexty, „nejsilnější“ = složka kontextu s největším z. Při 13 glyfech × 6 kontextech × 2 písařích je náhodně z ≈ 3 očekávatelné, z < 4 neberu jako signál.

| glyf | n (3 \| 2) | split stab. (3 \| 2) | duální z / zisk, písař 3 | duální z / zisk, písař 2 | nejsilnější složka (3 \| 2) |
|---|---|---|---|---|---|
| o | 699 \| 520 | 0,00 \| 0,38 | 0,7 / 0,16 | 3,1 / 0,17 | prev 1,3 \| next 5,3 |
| e | 688 \| 516 | 0,00 \| 0,18 | 1,7 / 0,11 | 1,7 / 0,13 | prev 3,9 \| prev 4,5 |
| y | 457 \| 458 | -0,01 \| 0,00 | 3,8 / 0,34 | 3,5 / 0,18 | prev 8,6 \| prev 2,7 |
| d | 334 \| 429 | -0,01 \| -0,01 | 1,4 / 0,43 | 3,0 / 0,15 | next 3,4 \| next 4,1 |
| a | 447 \| 206 | 0,00 \| 0,00 | 2,7 / 0,24 | 0,9 / 0,45 | prev 2,9 \| prev 2,2 |
| l | 365 \| 352 | 0,00 \| 0,53 | 0,6 / 0,07 | 1,6 / 0,10 | pos 2,7 \| pw 2,3 |
| r | 234 \| 147 | 0,04 \| 0,00 | 0,6 / 0,10 | -1,1 / -0,22 | – |
| n | 225 \| 127 | 0,08 \| 0,03 | -0,1 / -0,01 | 1,8 / 0,31 | – |
| ch (c+h) | 260 \| 92 (s2 nezkoušeno samostatně) | 0,00 | -0,4 / -0,40 | – | – |
| k | 372 \| 255 | 0,04 \| 0,02 | 3,2 / 0,30 | 0,6 / 0,15 | next 5,4 \| next 1,9 |
| t | 54 \| 55 (strict příliš málo) | – | viz níže | viz níže | – |
| s | 153 \| 210 | -0,03 \| 0,19 | 0,6 / 1,04 | 3,4 / 1,97 | – \| next 6,5 |
| i | 480 \| 232 | 0,01 \| 0,00 | -0,9 / -0,22 | -0,5 / -0,20 | – |

- **Rozdělení k = 2 je nestabilní u všech glyfů písaře 3** (stabilita ≤ 0,08) a u většiny písaře 2; výjimky písaře 2: `l` 0,53 a `o` 0,38. Rozdělení `o` = plné/prázdné kolečko (tlak pera), `l` (63 výřezů) = svislý úsek/cizí kus, `y`/`a` = tloušťka a zubatost tahu (montáže `split_o.png`, `split_l.png`, `split_y.png`, `split_a.png`). Srovnání: v gotice mají stabilní, ale nepísmenné osy také c+e a `m`.
- **Kontext neodstraní z chyb výběru podtvaru téměř nic** (0–6 %, permutační p ≥ 0,1 kromě `n` k=3 13 %, p 0,02, malé n a nestabilní).
- **Kontext ovlivňuje tvar slabě a lokálně** (tabulka výše): `y` po `d` vs po `e` (AUC 0,77 písař 3, 0,68 písař 2), `e` podle předchozího (AUC 0,59–0,65 mezi kontexty; reprodukuje se u obou písařů), `d` podle dalšího (reprodukuje se), `k` podle dalšího glyfu. Zisk 0,1–0,4 nat = 1/2 až 1/8 síly a/o (0,7–0,9) a jen jedna složka kontextu. Rozdíly jsou podle montáží spojité (koartikulace, dotyk se sousedem), ne dvě třídy.
- **`k` před `h` (`ckh`):** AUC proti `k` před `e` = 0,86 pooled (n = 38 / 272), před `c` 0,72. Montáž `probe_k_next_s23.png`: výřez `k` před `h` obsahuje příčku lavice (##), tedy ligatura/řez lavice, ne nové písmeno.

### Glyf `t` (otázka „T“)

Strict má jen 54 / 55 výřezů, což je pod prahem síly. Proto jsem zkusil volnější brány (šum vyšší):

| sada | n | duální z / zisk | nejsilnější | slepý split stab. | kontrola a+o stejné n |
|---|---|---|---|---|---|
| loose, písař 3 | 88 | 1,1 / 0,58 | – | -0,02 | nedetekuje (z ≈ 0–1,5 při n 90–190) |
| loose, písař 2 | 100 | 0,9 / 1,00 | – | 0,00 | dtto |
| loose, 2+3 | 189 | 2,0 / 0,29 | next 2,8 | -0,01 | dtto |
| wide 1,5/0,9, 2+3 | 511 | 4,0 / 0,18 | prev 5,8 | 0,66 | z 4,7–6,9, zisk 0,36–0,49 |
| wide 3,0/3,0, 2+3 | 586 | 4,6 / 0,16 | prev 5,2 | 0,91 | z 4,9–6,5, zisk 0,32–0,42 |

Ve volných sadách je stabilní dvoushluk (0,66–0,91), ale menší shluk (52 z 511) jsou ořezané kusy (jen jedno stéblo gallows, montáže `split_t_wide1.5_s23.png`, `split_t.png` písař 2 sub 1: 11 svislých úseků); jde o chybu řezu, ne písmeno. Závislost tvaru na předchozím glyfu (`prev` = `o` vs `c`, AUC 0,75, z 5,8) je poloviční proti a/o a leží v nejšpinavější sadě. **Verdikt `t`: neprokázáno; nic nenasvědčuje dvěma písmenům, ale se ≤ 190 čistými výřezy by se ani a/o nedetekovalo.** Kontrola k+t sloučené: stejné rozdělení jako `k` (zisk 0,2–0,3, z 2,6–5,7 v loose, hnáno glyfem `k` a jeho dalším glyfem), kontext nepředpoví, jestli je to k nebo t (0 %).

## Verdikty

| glyf | tvarový split reálný? | závisí na kontextu? | verdikt |
|---|---|---|---|
| o | ne (plné/prázdné, tlak pera); písař 2 stab. 0,38 | ne | jedno písmeno |
| e | ne | slabě (prev, obě ruce; zisk 0,11–0,13) | jedno písmeno, koartikulace |
| y | ne | slabě až středně (prev: `dy` vs `ey`, AUC 0,68–0,77; zisk 0,18–0,34) | jedno písmeno; **jediný lokální kandidát k dalšímu ověření** |
| d | ne | slabě (next, obě ruce) | jedno písmeno, koartikulace |
| a | ne | slabě (prev, z 2,7) | jedno písmeno |
| l | částečně (písař 2 stab. 0,53, ale jsou to nesprávné řezy) | ne | jedno písmeno (artefakt řezu) |
| r | ne | ne | jedno písmeno (málo dat: 234 / 147) |
| n | ne | ne | jedno písmeno (málo dat: 225 / 127) |
| ch (c+h) | ne | ne | jedno písmeno / jedna jednotka (n = 260) |
| k | ne | slabě (next, ligatura `ckh`: příčka lavice v řezu) | jedno písmeno, varianta ruky/ligatura |
| t | ne (shluk = ořezané kusy) | neprokázáno | jedno písmeno (málo dat; nedetekovatelné) |
| s | ne | slabě, jen písař 2 (next, n = 210) | jedno písmeno (málo dat) |
| i | ne | ne | jedno písmeno |

**Kandidát na skryté písmeno se nenašel.** Žádný glyf se nepřiblížil pozitivní kontrole a/o (z 13–17, zisk 0,7–0,9) ani v duálním testu, ani v předpovědi volby z kontextu. Nejblíž: `y` podle předchozího glyfu (z 8,6 u písaře 3, ale jen 2,7 u písaře 2; AUC `dy` vs `ey` 0,77 / 0,68) a `k` před `h` (ligatura). Verdikt „varianta ruky“ pro [k/t](../archiv/EXPERIMENTY_do_2026-10-29.md#co-rozhoduje-mezi-k-a-t) a ch/sh z minulých měření zůstává: ani slité dvojice k+t a ch+sh se nedají podle kontextu předpovědět (0 %), tedy tvarem odlišné, chováním stejné, přesně jako negativní kontrola má vypadat.

## Omezení

- **Slepé dělení je málo citlivé** (neobnoví ani a/o, ani gotické u/n); „žádný stabilní split“ proto není důkaz „jedno písmeno“, jen že tvar sám nestačí. Důkaz „jedno písmeno“ nese spíš duální test (kontrola ho ve Voynichu detekuje při n ≥ ~400).
- Duální test je ve Voynichu čistý jen díky strict bránám; v gotice měří i ligatury/dotyky a specifický není. Zisk 0,1–0,4 u `e`, `d`, `y`, `k` může být jen dotek se sousedním glyfem (výřez sousedovu tah zachytí), to jsem nerozlišil.
- `t`, `r`, `n`, `s`, `ch`, celý písař 1 a písař 4: pod prahem síly. Ve `s` píše písař 2 zisk 1,97 nat, ale z jen 3,4 (malé n, šum).
- Bez CNN/kontrastního vnoření (žádný torch v projektu); druhé rysy = HOG. Souhlas HOG-split s rysy `analysis2` je nízký u většiny glyfů (ARI 0,0–0,6), což potvrzuje, že split je artefakt rysů.
- Montáže: `images/glyphs/split_<glyph>.png` (písaři 3, 2, případně 1; `t` z brány loose), `split_gothic_<pár>.png` (montáže voynichovských kontrol se nedochovaly), sondy `probe_*.png`.
