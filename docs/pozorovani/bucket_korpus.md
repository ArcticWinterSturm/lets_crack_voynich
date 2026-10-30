# Bucket korpus: každá jednotka jeden bucket

*Pozorování, 6. 10. 2026. Návrh RemoteFox: „Pokud víme, že každé slovo je bucket |začátek|kořen|koncovka|, nedávalo by smysl mít normalizaci, kde uděláme korpus, co bude mít jen tohle? Žádné slovo ‚a‘, pokud je samostatné, tak má být slito k před nebo potom; a vyhodit ilustrace a nechat jen hutný text, kde je to stabilní.“ ([spis teorie kola](../../docs/pozorovani/bucket_korpus.md#bucket-korpus-zadani-a-co-vyslo)). Skripty `scripts/corpus.py` (vrstva `bucket`, kontroly), `scripts/metrics.py` (podoba `bucket`, vzorky hutného textu), `scripts/archive/analysis/word_bits.py` (bity jednotky), `scripts/archive/analysis/extreme_corpora.py earn`; výpisy `data/corpus/build_run.txt`, `data/results/2026-10-06_word_bits/word_bits_run.txt`, `data/extreme/earn_run.txt`, `data/metrics/tables/bucket.tsv`.*

## Krátce

- **Podoba je postavená a je v systému měření.** Vychází z řezu na samostatná slova a 12 kusů bez jádra (`d`, `o`, `l`, `qo`, `r`, `s`, `ol`, `sol`, `sal`, `al`, `y`, `sor`) lepí k dalšímu slovu. Text odstavců má 34 730 jednotek (psaný 34 390, po řezu na samostatná slova 38 717).
- **Podobá se psanému textu, ne řezům.** Lepení kusů vrací většinu toho, co řez rozdělil. Různých slov v 9 000 má B 1 418 (psaný 1 732, na samostatná slova 906), návaznost slov 0,010 bitu (psaný 0,005, opatrný řez 0,031).
- **Kontrola na textu se známými hranicemi:** 96,8 % pravých jednotek vrácených celých; ze slitých hranic najde 78,1 %, ze zvlášť psaných kusů přilepí 77,7 %.
- **Plané zásahy:** z 1 794 dvojic slepených přes mezeru rukopis 652 jako jedno slovo nepíše nikdy. Dvojici s kusem píše jinde dohromady v 64 %, dvojici s kontrolním slovem ve 23 %. Čtyři kusy z dvanácti (`al`, `sal`, `sol`, `sor`) vypadají v té kontrole jako slova.
- **Zkouškou podoby prošla, s výhradou.** Rukopis od všech čtyř textů beze slov v ní pozná 12 měr z 36 (očištěný 11, opatrný řez 14) a z jedenácti měr očištěného textu drží 9. Podíl slov psaných jednou ale rukopis od slov losovaných podle dvou znaků neodliší, stejně jako v psaném textu.
- **Jednotka nese 8,57 bitu** (B, prvních 20 000): začátek 2,06, jádro 4,26, koncovka 2,25. Jádro má 19 stejně častých voleb a bez jádra je 14,8 % jednotek.
- **Kolik z „jádro má po rozdělení jen 13 voleb“ dělá řez: v B šest desetin.** Psaný text má 25 voleb, řez na samostatná slova 13, bucket korpus 19. Z poklesu o 0,96 bitu zůstane 0,38; zbytek zmizí, když se kusy bez jádra vrátí ke svým slovům. U ruky 2 a 3 je to stejně (59 a 55 %), u ruky 1 míň (37 %).
- **Hutný text dává totéž:** jádro v B 27 / 13 / 20 voleb. V hutném vzorku zůstane ruce 1 7 024 slov z 10 481, ruce 2 9 574 z 10 806, ruce 3 11 520 z 11 703.
- **Na bucket korpusu nejde testovat, jestli slovo bucket je.** Podoba na tom modelu stojí.

## Co podoba je

Hypotéza teorie kola říká, že pomůcka vydá na jednotku vstupu jeden bucket: začátek, jádro, koncovka. Žádná z pěti dosavadních [podob textu](../distributed/korpusy/korpusy.md) takovou jednotku nemá. Psaný text má slitá slova o dvou bucketech (`chedyqokal`) a řezy naopak vyrábějí jednotky, které bucket nejsou (`l`, `ol` odříznuté od slova). Bucket korpus je šestá podoba. Má jedno pravidlo se dvěma směry:

- **Slovo ze dvou bucketů se rozdělí.** Bere se hotový [řez na samostatná slova](../distributed/korpusy/korpusy.md#rozdeleny-na-samostatna-slova) (vrstva `standing`): slovo mimo vzorec se rozdělí, jen když je celé řetízkem slov, která rukopis píše samostatně aspoň desetkrát. Nový řez se nepsal.
- **Kus, který bucket není, se přilepí k sousedovi.** Kus je slovo bez jádra, které rukopis píše s dalším slovem většinou dohromady.

K tomu vzorek **jen hutný text**: řádky odstavců, které nepřerušuje kresba. Není to vrstva, je to výběr řádků; podoba se dá měřit na celém textu i jen na hutném.

## Jak se pozná kus

Měří se stejně jako v `scripts/archive/analysis/glued_words.py` (`docs/FAKTA.md` A17), jen pro každé slovo, ne pro ruční seznam:

- **slitě:** psané slovo mimo vzorec začíná tímhle slovem a zbytek je slovo vzorce (`lchedy` = `l` + `chedy`);
- **zvlášť:** slovo stojí před slovem vzorce a dohromady by slovem vzorce nebyly (`l chedy`).

Místa, kde se to poznat nedá (`o kedy` a `okedy` jsou obojí slova vzorce), se nepočítají na žádnou stranu. Kus je slovo, které má aspoň 20 takových míst a víc než 50 % z nich je psaných slitě. Učí se na textu odstavců bez šumu (34 390 slov), po sejmutí znaku navíc a se sloučenými volnými tvary.

Kusem může být jen slovo **bez jádra**: samotná koncovka (`l`, `r`, `al`), samotný začátek (`o`, `d`, `qo`, `s`), nebo začátek s koncovkou (`ol`, `sol`). Slovo s jádrem je bucket vždycky. Takových slov bez jádra s aspoň 20 místy je 29 a kusem je 12 z nich:

| slovo | slitě | zvlášť | podíl slitě | |
|---|---|---|---|---|
| `d` | 60 | 1 | 98 % | kus |
| `o` | 230 | 13 | 95 % | kus |
| `l` | 1 079 | 135 | 89 % | kus |
| `qo` | 110 | 16 | 87 % | kus |
| `r` | 271 | 111 | 71 % | kus |
| `s` | 32 | 14 | 70 % | kus |
| `ol` | 909 | 428 | 68 % | kus |
| `sol` | 30 | 17 | 64 % | kus |
| `sal` | 27 | 22 | 55 % | kus |
| `al` | 161 | 133 | 55 % | kus |
| `y` | 44 | 40 | 52 % | kus |
| `sor` | 14 | 13 | 52 % | kus |
| `dal` | 117 | 121 | 49 % | zůstává slovem |
| `qol` | 94 | 108 | 47 % | zůstává slovem |
| `dy` | 48 | 89 | 35 % | zůstává slovem |
| `or` | 147 | 306 | 32 % | zůstává slovem |
| `ar` | 90 | 221 | 29 % | zůstává slovem |
| `dar` | 42 | 171 | 20 % | zůstává slovem |
| `daiin` a `dain` | 14 | 648 | 2 % | zůstává slovem |

Čísla jsou z celého textu odstavců. Na rukách 2 a 3, kde je měřil řádek A17, vyjde `l` 90 %, `r` 79 %, `ol` 70 %, `al` 55 %, `or` 34 %, `ar` 30 % (A17: 90 / 78 / 71 / 54 / 35 / 31 %; rozdíl dělá sejmutý šum a znak navíc).

**Kam se kus lepí.** Dopředu, k nejbližší další jednotce téhož kusu psaní (řádek, nebo část řádku po jedné straně kresby). Víc kusů za sebou jde k témuž slovu. Kus na konci řádku nebo před kresbou jde dozadu. Kus psaní ze samých kusů zůstane jednou jednotkou, která bucket není.

## Co vrstva s textem udělá

Text odstavců, celý rukopis:

| | jednotek |
|---|---|
| jak je psán (bez šumu) | 34 390 |
| po řezu na samostatná slova | 38 717 |
| bucket korpus | 34 730 |

- Slepeno je 3 999 kusů do 3 496 jednotek. U 1 302 z nich leží kus i slovo v jednom psaném slově: tam vrstva jen vrací řez na samostatná slova (`lchedy` → `l chedy` → `lchedy`). U 2 194 se lepí přes mezeru.
- Dozadu, na konci řádku nebo před kresbou, šlo 536 kusů.
- Kusů psaní ze samých kusů je 12.
- Mimo vzorec slova je 22,5 % jednotek (psaný text 25,3 %, po řezu na samostatná slova 14,0 %). Lepení kusů tedy vrací většinu slov mimo vzorec, která řez odstranil.

Tytéž řádky ve třech podobách:

| řádek | očištěný | na samostatná slova | bucket korpus |
|---|---|---|---|
| f50r.4 | `… or ar alol keodaiin ols` | `… or ar al ol keo daiin ols` | `… or ar alolkeo daiin ols` |
| f58v.20 | `… okal ar chkalarol` | `… okal ar chkal ar ol` | `… okal ar chkal arol` |
| f75r.12 | `… shey r ol cheey shey dy …` | `… shey r ol cheey shey dy …` | `… shey rolcheey shey dy …` |
| f111r.10 | `… chedy lkeeody oraiin oty` | `… chedy l keeody oraiin oty` | `… chedy lkeeody oraiin oty` |

Na f50r.4 je vidět i slabina: řez na samostatná slova rozdělil `keodaiin` na `keo` a `daiin` a kusy `al`, `ol` se pak přilepily ke `keo`.

## Kontrola 1: text se známými hranicemi

Postavená stejně jako první kontrola `scripts/archive/unglued.py check`: z textu odstavců rukou 2 a 3 zůstanou jen slova vzorce (každé je jedno slovo) a slijí se se sousedy s podíly, jaké má pro každé slovo rukopis. Pravý kus je slovo bez jádra slité dopředu ve víc než 50 %; pravá jednotka je slovo s kusy před sebou. Vrstva se učí jen ze slitého textu: slova stojící samostatně, kusy i řez.

| | počet | správně |
|---|---|---|
| pravých jednotek vrácených celých | 15 408 | 96,8 % |
| jednotek vrstvy, které jsou pravé | 15 385 | 97,0 % |
| hranice jednotek psané slitě (řez je má najít) | 817 | 78,1 % |
| hranice jednotek psané s mezerou (mají zůstat) | 12 191 | 100,0 % |
| kusy psané zvlášť od svého slova (mají se přilepit) | 373 | 77,7 % |
| kusy psané se svým slovem dohromady (mají zůstat) | 440 | 95,2 % |

- Řez uvnitř pravého slova: 53krát (0,33 % slov).
- Z 814 pravých kusů skončí ve správné jednotce 81,2 %, samo zůstane 9,7 %, v jiné jednotce 9,1 %.
- Pravých typů kusu je v tom textu 7 a vrstva se jich naučí 3 (`l`, `r`, `ol`; 681 z 814 výskytů). Nenaučí se `d`, `o`, `qo`, `sol`: v textu ze samých slov vzorce jejich slití skoro vždy dá zase slovo vzorce a není vidět. V rukopisu vidět je, protože tam stojí i slova mimo vzorec.
- **Co kontrola nevidí.** Text je lehčí než rukopis (stejná výhrada jako u A18): slévá podle modelu kus + soused a nemá slova jako `odaiin` a `choky`. Podíly, podle kterých se slévá, se počítají přes všechna místa slova; vrstva se učí jen z míst, kde se slití dá poznat. Kontrola proto zkouší i to, jestli se oba seznamy sejdou.

## Kontrola 2: plané zásahy

Obdoba kontroly „druhé slovo řádku“ u znaku navíc. Slovo stojí před dalším psaným slovem a vrstva je slepí. Píše rukopis tutéž dvojici někde jako jedno slovo? A je mezera mezi nimi v přepisu nejistá?

| skupina | typů | míst | dvojice je jinde psaná jako jedno slovo | nikdy | nejistá mezera |
|---|---|---|---|---|---|
| kusy | 12 | 1 794 | 63,7 % | 652 | 41,4 % |
| slova bez jádra, která zůstávají (kontrola) | 17 | 3 286 | 23,3 % | 2 521 | 9,8 % |
| slova s jádrem psaná většinou slitě (nebraná) | 51 | 832 | 40,3 % | 497 | 29,4 % |
| ostatní slova (kontrola) | 109 | 13 043 | 8,1 % | 11 983 | 4,7 % |

Všechny mezery uvnitř kusů psaní jsou nejisté v 8,1 %.

- **Slepení na dvojicích, které rukopis slitě nepíše nikdy: 652 z 1 794** (36 %). U 394 z nich stojí druhé slovo samostatně aspoň desetkrát, takže to není jen vzácnost slova.
- **Kusy se od kontrolních slov liší:** dvojici s kusem píše rukopis jinde dohromady skoro třikrát častěji než dvojici se slovem, které zůstává (64 % proti 23 %), a mezera je čtyřikrát častěji nejistá.
- **Ne všechny kusy stejně.** Po jednom:

| kus | míst | dvojice jinde jako jedno slovo | nejistá mezera |
|---|---|---|---|
| `o` | 147 | 81,6 % | 72,1 % |
| `d` | 30 | 80,0 % | 70,0 % |
| `l` | 162 | 79,6 % | 61,1 % |
| `s` | 241 | 77,2 % | 43,6 % |
| `r` | 129 | 64,3 % | 34,9 % |
| `ol` | 560 | 63,9 % | 29,6 % |
| `y` | 217 | 58,1 % | 60,8 % |
| `qo` | 51 | 54,9 % | 47,1 % |
| `al` | 184 | 39,7 % | 19,0 % |
| `sal` | 30 | 23,3 % | 10,0 % |
| `sol` | 25 | 20,0 % | 20,0 % |
| `sor` | 18 | 16,7 % | 11,1 % |

`al`, `sal`, `sol` a `sor` se v téhle kontrole chovají jako slova, která zůstávají (23 %), ne jako kusy. Práh je vzal těsně (52 až 64 % slitě, `sal`, `sol`, `sor` na 27 až 49 místech). Dohromady je to 257 slepení z 1 794, která jsou nejspíš planá. Pravidlo jsem kvůli tomu neměnila.

## Kontrola 3: zaslouží si podoba místo?

Stejná zkouška jako u ostatních podob (`scripts/archive/analysis/extreme_corpora.py earn`, výpis `data/extreme/earn_run.txt`): jazyk B a čtyři texty z něj, ze kterých někdo odstranil slova (znaky zamíchané uvnitř slov; znaky rozdané přes celý text; slova losovaná podle jednoho a podle dvou předchozích znaků). Každý projde vrstvami podoby jako stroj. Míra platí, když žádný z těch čtyř textů neleží v rozsahu B. Podmínka stanovená dřív: řez musí udržet aspoň dvě třetiny měr, které platí v očištěném textu (těch je 11).

| podoba | měr z 36, které poznají rukopis od všech čtyř kontrol | z jedenácti měr očištěného textu drží | jen od znaků zamíchaných ve slovech | jen od slov losovaných podle dvou znaků |
|---|---|---|---|---|
| jak je psán | 11 | 9 | 24 | 17 |
| očištěný | 11 | 11 | 25 | 14 |
| opatrně rozdělený | 14 | 11 | 29 | 17 |
| volně rozdělený | 16 | 10 | 32 | 17 |
| na samostatná slova | 14 | 10 | 27 | 15 |
| **bucket korpus** | **12** | **9** | **28** | **17** |
| do konce (jen studie) | 10 | 9 | 22 | 13 |

- **Prošla.** Drží 9 z 11 (podmínka je 8) a platných měr má víc než psaný a očištěný text. Proto je v `STACKS` v `scripts/metrics.py`, tedy mezi podobami, proti kterým se měří stroje.
- **Ztratila** proti očištěnému textu shluky častých slov a slovo jednou na začátku řádku; **získala** návaznost jader, vazbu předního a zadního kusu a slova mimo vzorec.
- **Výhrada: slova psaná jednou.** Opatrný a volný řez a řez na samostatná slova získaly podíl slov psaných jednou jako platnou míru. Bucket korpus ne: rukopis má 62,7 % (rozsah 59,6 až 65,9 %) a slova losovaná podle dvou znaků 64,9 %. Je na tom jako psaný a očištěný text. Tvrzení o slovech psaných jednou se o tuhle podobu opírat nemají.
- **Pravidlo pro zařazení jsem si určila před během:** verdikt skriptu „zůstává“ a ne míň platných měr než očištěný text. Rozdělení „do konce“ má verdikt stejný, ale platných měr 10 a slovník v něm nepozná rukopis od žádné kontroly.
- **Reference škály** (kus rukopisu proti rozsahu z jiného kusu, měr z 36): stránky střídavě 33, 34 a 36, půlky B 25 a 25, jazyk A 22, ruka 1 20. Jako u ostatních podob.
- **Stroje proti téhle podobě** (doměřeno 6. 10. večer, 822 běhů; [výsledky](../distributed/korpusy/vysledky_stroju.md#bucket-korpus)): návod pro písaře 29 měr z 36, listy se seznamem slov 16 až 20 (S8 nad zamíchanými slovy vstupu 20, S1 nad zamíchanými 19, S1 18, S5a 16), Naibbe 14, kotouče M7 A 9, kontrola se zamíchanými písmeny 11; medián všech 73 řádků 10, nejméně 3. Reference: vzorek téhož textu 33 až 36, jiná část rukopisu 25, jazyk A 22, ruka 1 20.

## Kolik nese jedna jednotka

`scripts/archive/analysis/word_bits.py`, výpis `data/results/2026-10-06_word_bits/word_bits_run.txt`. Entropie jednotky a její řetězový rozklad podle `scripts/word_parts.py`: začátek; jádro při známém začátku; koncovka při známém začátku a jádru. Tři části dají dohromady entropii jednotky. V závorce počet stejně častých voleb (2^H) a počet různých hodnot. Volné tvary sloučené, prvních 20 000 jednotek.

Pět řádků rychlého počtu z 6. 10. ([spis teorie kola](../../docs/pozorovani/bucket_korpus.md#kolik-nese-jedna-jednotka-podle-podoby-textu)) vyšlo skriptem stejně, největší rozdíl je 0,005 bitu (zaokrouhlení).

**Podoba B, celý text odstavců:**

| podoba textu | jednotka | začátek | jádro | koncovka | bez jádra | tři nejčastější jádra |
|---|---|---|---|---|---|---|
| jak je psán | 8,91 | 2,05 (4 ze 7) | 4,64 (25 z 1 311) | 2,22 (5 z 16) | 16,3 % | `k` 24 %, prázdné 16 %, `ch` 12 % |
| očištěný | 8,72 | 2,01 (4 ze 7) | 4,48 (22 z 1 193) | 2,23 (5 z 16) | 16,8 % | `k` 24 %, prázdné 17 %, `ch` 12 % |
| opatrný řez | 7,50 | 1,92 (4 ze 7) | 3,41 (11 ze 716) | 2,16 (4 z 16) | 31,2 % | prázdné 31 %, `k` 24 %, `ch` 14 % |
| volný řez | 7,38 | 2,00 (4 ze 7) | 3,15 (9 ze 465) | 2,24 (5 z 16) | 29,8 % | prázdné 30 %, `k` 25 %, `ch` 15 % |
| na samostatná slova | 7,94 | 1,97 (4 ze 7) | 3,68 (13 z 581) | 2,29 (5 z 16) | 23,0 % | `k` 25 %, prázdné 23 %, `ch` 13 % |
| **bucket korpus** | **8,57** | 2,06 (4 ze 7) | **4,26 (19 z 989)** | 2,25 (5 z 16) | **14,8 %** | `k` 26 %, prázdné 15 %, `ch` 13 % |

**Ruce**, jádro v bitech a ve volbách, a podíl jednotek bez jádra (všechny jednotky ruky, podle podoby: ruka 1 10 246 až 12 153, ruka 2 10 633 až 13 126, ruka 3 11 591 až 14 774):

| | jak je psán | na samostatná slova | bucket korpus |
|---|---|---|---|
| ruka 1 | 5,13 = 35 voleb, 17,0 % | 4,11 = 17 voleb, 21,7 % | 4,48 = 22 voleb, 17,1 % |
| ruka 2 | 4,12 = 17 voleb, 18,4 % | 3,32 = 10 voleb, 24,8 % | 3,79 = 14 voleb, 16,8 % |
| ruka 3 | 5,10 = 34 voleb, 13,9 % | 4,08 = 17 voleb, 21,6 % | 4,64 = 25 voleb, 12,9 % |

Jednotka bucket korpusu nese u rukou 1 / 2 / 3 8,52 / 8,13 / 8,72 bitu.

**Jen hutný text** (řádky odstavců bez kresby; B prvních 20 000 jednotek z 21 394, ruce 6 933 / 9 422 / 11 675 jednotek bucket korpusu):

| | jak je psán | na samostatná slova | bucket korpus |
|---|---|---|---|
| B | 4,74 = 27 voleb, 15,8 % | 3,71 = 13 voleb, 22,7 % | 4,35 = 20 voleb, 14,3 % |
| ruka 1 | 5,07 = 34 voleb, 16,9 % | 4,10 = 17 voleb, 21,6 % | 4,43 = 22 voleb, 17,1 % |
| ruka 2 | 4,08 = 17 voleb, 17,9 % | 3,29 = 10 voleb, 24,4 % | 3,76 = 14 voleb, 16,2 % |
| ruka 3 | 5,10 = 34 voleb, 13,9 % | 4,08 = 17 voleb, 21,6 % | 4,64 = 25 voleb, 12,9 % |

Hutný text se od celého liší nejvýš o dvě volby. Vyhodit řádky s kresbou na tomhle čísle nic nemění.

### Kolik z „13 voleb“ dělá řez

Otázka, kvůli které podoba vznikla. Jádro B:

| krok | jádro | voleb | bez jádra |
|---|---|---|---|
| jak je psán | 4,64 | 25 | 16,3 % |
| očištěný (šum a znak navíc pryč) | 4,48 | 22 | 16,8 % |
| očištěný, kusy přilepené, nic neříznuto | 4,80 | 28 | 11,9 % |
| na samostatná slova (řez, kusy stojí samy) | 3,68 | 13 | 23,0 % |
| bucket korpus (řez, kusy přilepené) | 4,26 | 19 | 14,8 % |

- **Z poklesu o 0,96 bitu (25 → 13 voleb) zůstane v bucket korpusu 0,38 bitu (25 → 19).** Šest desetin poklesu byly jednotky bez jádra, které řez vyrobil z kusů, nebo kusy psané zvlášť. Po rukou zmizí 37 % (ruka 1), 59 % (ruka 2) a 55 % (ruka 3) poklesu.
- **Co zůstává, má dvě části.** Očištění textu dělá 0,16 bitu (25 → 22). Zbylých 0,22 je účet dvou věcí proti sobě: přilepení zvlášť psaných kusů jádro zvedá (o 0,32 bitu, na 28 voleb, protože `l` před `chedy` dá jádro `lch`), řez slov o dvou jednotkách ho snižuje (o 0,54).
- **Jednotek bez jádra je v bucket korpusu míň než v psaném textu** (14,8 % proti 16,3 %), protože se lepí i kusy, které rukopis píše zvlášť. Čekala jsem 17 až 19 %; ta předpověď nevyšla. Předpověď jádra (4,2 až 4,4 bitu) vyšla.
- **„13 × 4 × 5 poloh“ platí jen pro text po řezu.** Kde je jednotkou bucket, je to 19 × 4 × 5, u ruky 3 25 × 4 × 5. Začátek a koncovka se mezi podobami skoro nehnou (1,92 až 2,06 a 2,16 až 2,29 bitu).
- **Jednotka bucket korpusu nese 8,57 bitu,** o třetinu bitu míň než psané slovo a o 0,63 bitu víc než jednotka po řezu na samostatná slova. Slabiky čtyřiceti textů mají 7,38 až 8,69 bitu (medián 7,86), slova 7,83 až 10,51 (medián 8,96; `data/results/2026-10-04_syllable_units/syllable_units_run.txt`). Bucket leží v obou rozsazích, blíž slovu.

### Oprava na velikost vzorku

Entropie spočítaná z četností vychází níž, tím víc, čím víc je různých hodnot. Dvě opravy:

- **Miller a Madow** (k entropii se přičte (K − 1) / (2 N ln 2)): jádro B vyjde 4,71 / 3,71 / 4,31 bitu místo 4,64 / 3,68 / 4,26 (psaný, na samostatná slova, bucket). Rozdíl mezi dvěma podobami se posune nejvýš o 0,06 bitu.
- **Stejná délka:** všechny texty zkrácené na 9 425 jednotek (hutný text na 6 343). U rukou se rozdíly posunou nejvýš o 0,07 bitu. U B víc, až o 0,32 bitu (pokles z psaného textu k řezu 0,78 místo 0,96, k bucket korpusu 0,35 místo 0,38). To není chyba odhadu: prvních 9 425 jednotek B je jiný kus textu, skoro samá ruka 2.
- **Mění to něco?** Pořadí podob ne: znaménko žádného z 32 srovnávaných rozdílů se nezměnilo. Podíl poklesu, který zůstane v bucket korpusu, je v B 40 % při 20 000 jednotkách a 45 % při 9 425. Čísla sama platí jako srovnání mezi řádky, ne jako absolutní bity.

## Meze

**Co je volba, a co by jiná volba udělala** (text odstavců, jednotek; jádro B):

| volba | kusů | jednotek | jádro B |
|---|---|---|---|
| práh 50 % (podoba) | 12 | 34 730 | 4,26 bitu, 19 voleb |
| práh 40 % (přibude `dal`, `qol`) | 14 | 34 142 | |
| práh 60 % (ubude `al`, `sal`, `sor`, `y`) | 8 | 35 720 | 4,06 bitu, 17 voleb |
| kusy učené jen na rukách 2 a 3 (bez `s`, `sor`, `y`, s `dal`) | 10 | 35 238 | |
| bez podmínky „bez jádra“ | 63 | 32 526 | 4,56 bitu, 24 voleb |

- **Práh 50 %.** Rozhoduje o `al`, `sal`, `sol`, `sor`, `y` z jedné strany a o `dal`, `qol` z druhé. Kontrola planých zásahů říká, že `al`, `sal`, `sol`, `sor` jsou spíš slova. Odpověď na hlavní otázku se s prahem 60 % posune z 19 na 17 voleb.
- **Podmínka „bez jádra“.** Bez ní je kusů 63, protože měření bere za „slité“ každé slovo mimo vzorec, které daným slovem začíná. U `l` to sedí. U `che`, `cho`, `cheo` to měří úzkost vzorce slova: `chodaiin` a `choky` nemusí být dvě slova. Když se takové slovo vezme za kus, slepí se řádky zvlášť psaných slov do jedné jednotky: f30v.7 `sho kcho tcho ctho sos` dá jedinou jednotku, 1 066 jednotek má dva a víc kusů, nejdelší má 18 znaků. Proto je slovo s jádrem bucket vždy. Zadání z 6. 10. se na kus ptá jen u jednotek bez jádra, ale výslovně podmínku neříká; zkusila jsem pravidlo bez ní a tohle je, co udělalo.
- **Co je „bez jádra“.** Samotný začátek (`o`, `d`, `qo`, `s`) beru jako slovo bez jádra. `scripts/word_parts.py` mu jádro přiřkne, protože začátek odtrhává jen od delšího slova; v tabulkách bitů výš se tak počítá dál.
- **Značky nastavení v měřeném textu nejsou.** Jestli jsou samostatně stojící znaky značky nastavení (teorie kola), mizí z textu na dvou místech. Znak navíc před prvním slovem řádku snímá vrstva `letters`, a tu má pět podob ze šesti (všechny kromě textu, jak je psán): 801 znaků u 3 319 prvních slov řádku (A21). A bucket korpus k tomu lepí k dalšímu slovu znaky stojící samostatně uvnitř řádku: přes mezeru 926 jednoznakových kusů (`s` 241, `y` 217, `l` 162, `o` 147, `r` 129, `d` 30) a 51krát `qo`. Z 1 794 slepení přes mezeru je 652 na dvojicích, které rukopis jako jedno slovo nepíše nikdy; to jsou místa, kde kus nejspíš není odtržený začátek slova. Ztracené to není: znak řádku je ve sloupci `letter` a slepené kusy jdou zpět odečíst ze sloupců `standing_stem` a `bucket_stem`. Test, kde je značka stavem, ji ale musí brát odtud, ne z textu podoby; správná jednotka pro něj je dvojice (značka, bucket).
- **Směr.** Měří se jen slití s dalším slovem a lepí se dopředu. Kus, který rukopis lepí k předchozímu slovu (`am`, `dy`, `ain` za slovem), pravidlo nevidí a nechá ho stát.
- **Řez je převzatý.** Slovo mimo vzorec, které není řetízkem samostatně psaných slov, zůstane celé: mimo vzorec je 22,5 % jednotek a o těch podoba neříká, jestli jsou jeden bucket. A kde řez na samostatná slova rozdělil `keodaiin` na `keo` a `daiin`, zůstanou dvě jednotky, z nichž druhá nemá jádro.
- **Kus uvnitř nerozděleného slova** (`lr` na f34v.6) pravidlo nevidí.
- **Jednotka slepená z kusu a slova může sama vypadat jako kus** (`s` + `or` = `sor`). Lepí se jednou, ne opakovaně.

**Co kontroly nevidí.**

- Podíl slití se měří jen tam, kde se slití dá poznat. U `s` je to 46 míst, ale před dalším slovem stojí 241krát; u `y` 84 míst proti 217. O většině výskytů rozhoduje menšina.
- Text se známými hranicemi je lehčí než rukopis a slévá podle stejného modelu, jaký podoba předpokládá. Říká, jestli pravidlo dělá, co má, ne jestli má pravdu model.
- „Rukopis tu dvojici nikdy nepíše jako jedno slovo“ u vzácného slova nic neznamená; proto vedle stojí kontrolní skupina a počet dvojic s běžným druhým slovem (394).
- Zkouška se zamíchanými znaky stojí na dvou semínkách každé kontroly a kontrola z řetězu znaků opisuje slova rukopisu (výhrada páté recenze, platí pro všechny podoby).

**Kruh.** Bucket je náš model. Podoba vzniká tím, že se text do toho modelu srovná, takže na ní nejde testovat, jestli slovo bucket je, ani stavbu slova vůbec: počet voleb jádra, podíl jednotek bez jádra i „19 × 4 × 5“ jsou popis textu po téhle úpravě, ne měření pomůcky. Testovat se na ní dá to, co je mezi buckety: pořadí, vazba sousedů, bity na jednotku proti slabikám a slovům. Stav jen tehdy, když ho nese konec předchozí jednotky; stav zapsaný samostatnou značkou tahle podoba z textu maže (viz výš).

## Co dál

- Testy stavu a pořadí z teorie kola pustit na bucket korpusu vedle pěti podob; lamač tabulkové šifry má podobu `--form`, bucket v něm zatím není.
- Kus lepený dozadu: totéž měření pro slití s předchozím slovem a rozhodnout, jestli `am`, `dy`, `ain` za slovem patří k němu.
- Nezávislá recenze `scripts/corpus.py` (vrstva `bucket`) a `scripts/archive/analysis/word_bits.py`.

## Kolik nese jedna jednotka, podle podoby textu

K otázce RemoteFox, co říkají bity o omezené abecedě. Bity na slovo jsou nejistota, které slovo přijde, když nevíme nic dalšího; 8,9 bitu je stejná nejistota jako losovat ze 480 stejně častých slov, ačkoli různých slov jsou v textu tisíce. Rozdíl mezi těmi dvěma čísly je to, že pár tvarů je hodně častých. Stejně se dá přepočítat každá část slova: kolika stejně častým volbám odpovídá.

Podoba B, prvních 20 000 slov, volné tvary sloučené; rozklad je řetězový (začátek; jádro při známém začátku; koncovka při známém začátku a jádru). V závorce počet stejně častých voleb a počet různých doopravdy. Spočítáno skriptem (`scripts/archive/analysis/word_bits.py`, `data/results/2026-10-06_word_bits/word_bits_run.txt`; `docs/FAKTA.md` A49); rychlý počet z odpoledne vyšel stejně.

| podoba textu | slovo | začátek | jádro | koncovka | tři nejčastější jádra |
|---|---|---|---|---|---|
| jak je psán | 8,91 | 2,05 (4 ze 7) | 4,64 (25 z 1 311) | 2,22 (5 z 16) | `k` 24 %, prázdné 16 %, `ch` 12 % |
| očištěný | 8,72 | 2,01 (4 ze 7) | 4,48 (22 z 1 193) | 2,23 (5 z 16) | `k` 24 %, prázdné 17 %, `ch` 12 % |
| opatrný řez | 7,50 | 1,92 (4 ze 7) | 3,41 (11 ze 716) | 2,16 (5 z 16) | prázdné 31 %, `k` 24 %, `ch` 14 % |
| volný řez | 7,38 | 2,00 (4 ze 7) | 3,15 (9 ze 465) | 2,24 (5 z 16) | prázdné 30 %, `k` 25 %, `ch` 15 % |
| **na samostatná slova** | **7,94** | 1,97 (4 ze 7) | **3,68 (13 z 581)** | 2,29 (5 z 16) | `k` 25 %, prázdné 23 %, `ch` 13 % |
| **bucket korpus** | **8,57** | 2,06 (4 ze 7) | **4,26 (19 z 989)** | 2,25 (5 z 16) | `k` 26 %, prázdné 15 %, `ch` 13 % |

Stejnou mírou na 20 000 jednotkách 40 srovnávacích textů (`data/results/2026-10-04_syllable_units/syllable_units_run.txt`): slabika 7,38 až 8,69 bitu (medián 7,86), slovo 7,83 až 10,51 (medián 8,96).

- **Psané slovo nese tolik co slovo jazyka, jednotka po posledním rozdělení tolik co prostřední slabika, jednotka bucket korpusu leží mezi nimi, blíž slovu (8,57).** „Slabika na slabiku, nejvýš slovo“ sedí na bity, aniž by se muselo cokoli slévat, pokud zprávu nese celá jednotka.
- **Pomůcka se chová jako 19 × 4 × 5 poloh, ne 13 × 4 × 5.** Jádro se řezem smrskne z 25 na 13 stejně častých voleb, ale šest desetin toho poklesu dělaly kusy bez jádra, které řez odřízl od jejich slov: v [bucket korpusu](#bucket-korpus-zadani-a-co-vyslo), kde se kusy vrátí, má jádro 19 voleb (ruce 1 / 2 / 3: 22 / 14 / 25). Začátek a koncovka se mezi podobami skoro nehnou. Řádově to sedí k počtům na kole (sedmnáct značek, pod nimi 6 až 13 různých věcí), ale počet stejně častých voleb a počet různých věcí na obrázku nejsou tatáž veličina.
- **Kolik slévání která podoba potřebuje.** Když zprávu nese celá jednotka, žádné. Kdyby ji neslo jen jádro a vstupem byla slabika (7,9 bitu), padalo by na jedno jádro asi osmnáct různých slabik po řezu (jádro 3,7 bitu) a asi dvanáct v bucket korpusu (4,3 bitu).
- **Kolik z toho je vidět jako stav.** Skoro nic: konec předchozího slova vysvětlí ze dvou bitů začátku asi čtvrt bitu (šev 0,13 až 0,25), arch z koncovky kolem 0,12 až 0,15. Zbytek je buď zpráva, nebo volba písaře. Věta „začátek je celý stav; na vstup zbývá pět až šest bitů“, která stála v listu vlastností šifry, byla silnější než měření.
- **Meze.** Míra se z dvaceti tisíc slov počítá s chybou směrem dolů; platí srovnání mezi řádky, ne čísla sama. Starší rozklad 1,41 + 5,26 + 2,24 (A11) je z prvních dnů a dělil slovo jinak; dnešním dělením nevyjde, i když součet sedí. A čísla visí na podobě textu: řezy vyrábějí hlavně jednotky bez jádra (16 % jak je psán, 23 až 31 % po řezech). Proto návrh níž.

## Bucket korpus: zadání a co vyšlo

> „Pokud víme, že každé slovo je bucket |začátek|kořen|koncovka|, nedávalo by smysl mít normalizaci, kde uděláme korpus, co bude mít jen tohle? Žádné slovo ‚a‘, pokud je samostatné, tak má být slito k před nebo potom; a vyhodit ilustrace a nechat jen hutný text, kde je to stabilní. Nazvat to bucket korpusem.“ (RemoteFox, 6. 10. 2026)

Hypotéza říká, že pomůcka vydá jeden bucket na jednotku vstupu, takže se má měřit na textu, kde je jednotkou právě jeden bucket. Žádná z pěti podob taková není: psaný text má slitá slova o dvou bucketech, řezy naopak vyrábějí kusy, které bucket nejsou.

- **Jedno pravidlo, dva směry.** Slovo ze dvou bucketů se rozdělí (`chedyqokal` → `chedy` + `qokal`); kus, který bucket není, se přilepí k sousedovi. Ke kterému, říká rukopis sám: `l` píše dohromady s dalším slovem v 90 % případů, `r` v 78 %, `ol` v 71 % (A17), tedy dopředu.
- **Jen hutný text.** Řádky přerušené kresbou a popisky ven; korpus už příznak přerušeného řádku a vzorky souvislého textu má. Odhad, že tím vypadne skoro celá ruka 1, nevyšel: v hutném vzorku zůstane ruce 1 7 024 slov z 10 481, ruce 2 9 574 z 10 806 a ruce 3 11 520 z 11 703.
- **Kdy je jednotka bez jádra bucket.** `daiin` je zjevně slovo a jádro nemá; `ol` stojí samo ve čtvrtině případů, `or` a `ar` v polovině. Návrh: co se píše většinou slitě, je kus; co většinou samo, je slovo. Je to volba a výsledek na ní bude záviset.
- **Kruh.** Bucket je náš model. Na takovém korpusu nejde testovat, jestli slovo bucket je; jde testovat, co je mezi buckety: pořadí, bity na jednotku, a stav, pokud ho nese konec předchozí jednotky.
- **Značky nastavení v měřeném textu nejsou.** Jestli jsou samostatně stojící znaky značky nastavení (teorie kola), mizí z textu na dvou místech. Znak navíc před prvním slovem řádku snímá vrstva `letters`, a tu má pět podob ze šesti (všechny kromě textu, jak je psán): 801 znaků u 3 319 prvních slov řádku (A21). A bucket korpus k tomu lepí k dalšímu slovu znaky stojící samostatně uvnitř řádku: přes mezeru 926 jednoznakových kusů (`s` 241, `y` 217, `l` 162, `o` 147, `r` 129, `d` 30) a 51krát `qo`. Z 1 794 slepení přes mezeru je 652 na dvojicích, které rukopis jako jedno slovo nepíše nikdy; to jsou místa, kde kus nejspíš není odtržený začátek slova. Ztracené to není: znak řádku je ve sloupci `letter` a slepené kusy jdou zpět odečíst ze sloupců `standing_stem` a `bucket_stem`. Test, kde je značka stavem, ji ale musí brát odtud, ne z textu podoby; správná jednotka pro něj je dvojice (značka, bucket).
- **Musí si místo zasloužit jako ostatní podoby:** kontrola na textu se známými hranicemi a zkouška, že v něm míry poznají rukopis od zamíchaných znaků ([Jak měříme](../distributed/system.md)). Rozdělení „do konce“ na té zkoušce vypadlo.

**Postaveno 6. 10. 2026 večer** ([dokument s kontrolami](../../docs/pozorovani/bucket_korpus.md), [stránka o korpusech](../distributed/korpusy/korpusy.md), A49). Je to šestá podoba vedle stávajících, ne náhrada posledního rozdělení.

- **Co vyšlo z dat jako kus:** dvanáct slov bez jádra, která rukopis píše s dalším slovem většinou dohromady: `d`, `o`, `l`, `qo`, `r`, `s`, `ol`, `sol`, `sal`, `al`, `y`, `sor`. Slovy zůstávají `dal`, `qol`, `dy`, `or`, `ar`, `dar`, `daiin`. Slovo s jádrem je bucket vždy; bez té podmínky vyšlo kusů 63 a lepily se celé řádky zvlášť psaných slov.
- **Podoba se podobá psanému textu, ne řezům.** Text odstavců má 34 730 jednotek (psaný 34 390, po řezu na samostatná slova 38 717); rozdělení slitých slov a přilepení kusů se v počtu skoro vyruší.
- **Hlavní výsledek:** z poklesu jádra po řezu (25 → 13 stejně častých voleb) zůstane v bucket korpusu 25 → 19. Šest desetin poklesu dělaly kusy bez jádra (ruka 2 59 %, ruka 3 55 %, ruka 1 37 %). Jednotek bez jádra je 14,8 %, míň než v psaném textu (16,3 %). Hutný text dává totéž (27 / 13 / 20 voleb).
- **Kontroly:** na textu se známými hranicemi vrátí 96,8 % jednotek celých, ze slitých hranic najde 78,1 % a ze zvlášť psaných kusů přilepí 77,7 %. Zkouškou podoby prošla (12 měr z 36 pozná rukopis od textů beze slov; očištěný text 11, opatrný řez 14), takže je mezi podobami pro stroje.
- **Kde je slabá:** z 1 794 slepení přes mezeru je 652 na dvojicích, které rukopis slitě nepíše nikdy, a čtyři kusy (`al`, `sal`, `sol`, `sor`) se v té kontrole chovají spíš jako slova. S prahem 60 % místo 50 % vyjde jádro na 17 voleb místo 19. Podíl slov psaných jednou v téhle podobě rukopis od slov losovaných podle dvou znaků neodliší, stejně jako v psaném textu. Kus lepený dozadu (`am`, `dy` za slovem) pravidlo nevidí.
- **Stroje proti téhle podobě** (822 běhů, [výsledky](../distributed/korpusy/vysledky_stroju.md#bucket-korpus)): návod pro písaře 29 měr z 36, listy se seznamem slov 16 až 20 (S8 nad zamíchanými slovy vstupu 20, S1 nad zamíchanými 19, S1 18, S5a 16), Naibbe 14, kotouče M7 A 9, kontrola se zamíchanými písmeny 11; medián všech 73 řádků 10, nejméně 3. Reference: vzorek téhož textu 33 až 36, jiná část rukopisu 25, jazyk A 22, ruka 1 20. Obraz je stejný jako v ostatních podobách: typický stroj má míň než polovinu toho, co jiná část rukopisu, a listy nad zamíchanými slovy vstupu vyjdou stejně nebo líp než nad textem, takže jejich blízkost dělají tabulky opsané z rukopisu.
- **Co zbývá:** recenze neproběhla; lamač podobu nezná (`TODO.md`).
