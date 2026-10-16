# Síto se stavem a otisky mechanismu

## Myšlenka

Síto bez stavu ukázalo, že kolo, které stojí, z francouzštiny text rukopisu nevyrobí ([síto](sito.md)). Další krok: kolo se během psaní otáčí. Pokud ano, musí zašifrovaná francouzština dostat tvar rukopisu a hlavně nést stopy, které v rukopisu stojí a které by stroj s otáčením zanechal.

## Jak

- 201 programů × **145 pravidel otáčení** (po znaku, slově, čtvrtině, položce, glyfu, délce kusu, písmeni) × tři jednotky otevřeného textu na jedno slovo rukopisu: slovo, slabika, kus 2 až 3 písmen.
- Pět přepisů koncovek: žádný; tři vzaté z kola (dvojice značek na prstencích 1 a 3, I90: „po této značce jde tento začátek“, a značky jako přepis konce slova oběma směry); volná tabulka jako horní mez.
- **Nula**: tentýž program, pravidlo a přepis na kole se zamíchanými prstenci.
- Měří se dvěma způsoby: **36 měr** jako v sítu bez stavu, a **otisky mechanismu**.

**Otisky mechanismu** jsou čísla, která šifrovací pomůcka nechá v textu, ať je pod ní jakýkoli jazyk. Rukopis (podoba B, osm skupin stránek):

- **šev**: poslední znak slova říká o prvním znaku dalšího 0,347 bitu;
- **`q` po `-y`**: o 0,261 častěji než po jiné koncovce;
- **vysoký znak po `-y` a `-n`** proti `-l`: +0,156;
- **drift po řádku**: třída `a` přibývá ke konci řádku o 0,057, `t` proti `k` o 0,071;
- **barva odstavce**: odstavec drží podíl třídy `a` (0,195) a počet `e` (0,181);
- **šev přes konec řádku**: 0,008, tedy žádný.

Vzdálenost šifry od rukopisu se počítá v jednotkách rozptylu rukopisu mezi skupinami stránek.

## Kontrola

- **S 36 měrami neprošla**: zasazená šifra `k2 below whole` s otáčením `char+17` dá 27 ze 36 a její nula na zamíchaném kole také 27 ze 36; zasazený program je první ze 117, ale zasazené pravidlo otáčení 126. ze 145. 36 měr najdou program, otáčení nevidí.
- **S otisky, pevný start řádku** (každý řádek začíná ve stejné poloze kola): zasazené pravidlo `word+2` (o dvě cvaknutí po každém slově) je **první ze 43**, o 0,57 před druhým, 3,38 proti své nule 4,98 a proti témuž programu bez otáčení 6,41. **Prošla.**
- **S otisky, start podle odstavce** (náhodná poloha na začátku odstavce): zasazené `char+17` 54. ze 145, zisk nad nulou +0,01. **Neprošla.**
- Zasazená šifra bez otáčení se od pravidel, která žádný otisk nezanechají, nerozliší (6. ze 42, `char+45` o 0,20 blíž).

## Co vyšlo

Co otisky vyrábí, ukazují zasazené šifry:

- **Otáčení samo** (bez pevného startu řádku) nezanechá nic, co by otisky viděly.
- **Krok po slově s resetem na začátku řádku** vyrábí drift po řádku: zasazené `word+2` má drift třídy `a` +0,240 a `t` +0,169 (rukopis +0,057 a +0,071); stejný program bez otáčení −0,018 a −0,023.
- **Šev** kolo bez přepisu koncovek skoro nedělá: zasazená šifra bez otáčení 0,007 bitu, s `word+2` 0,078, rukopis 0,347.

Proti rukopisu s 36 měrami: zasazená šifra ve všech 30 kombinacích (bez stavu a se stavem × slovo, slabika, kus × pět přepisů) 1 až 6 ze 36; zkušební vzorek 15 konfigurací nejlépe 10 ze 36 při nule 5 (`quarter/word`, přepis z kola obráceně). Běh s otisky a pevným startem nad celým vzorkem je v přípravě; výsledek až po doběhnutí.

Verdikt: **slabé** (kontrola s 36 měrami neprošla, otisky zatím jen s pevným startem).

## Co z toho plyne pro stroj

Drift po řádku, který rukopis má, umí vyrobit kolo, které se posouvá po slovech a na začátku každého řádku se vrátí do výchozí polohy. Šev musí přidat něco jiného než samotné otáčení, nejspíš přepis koncovek. Na tyhle dvě vlastnosti se má zužovat hledání.

## Meze

- Kontrola s otisky prošla jen s pevným startem řádku; se startem podle odstavce otisky otáčení nevidí.
- Že přepis koncovek z kola vyrábí šev a že drift i šev vznikají i na zamíchaném kole, se ukázalo při ladění; výpis s čísly zatím v repu není.
- Jen stará francouzština, jen řez 2/3, jednotka slovo u otisků.

## Soubory a kódy

- Scripty: `scripts/sito_stateful.py` (`--measure fingerprints`, `--fixed-start`), `scripts/fingerprints.py`.
- Výpisy: `data/sito_stateful_run.txt` (36 měr), `data/fingerprints_run.txt` (otisky rukopisu, kontrola, zkušební kus).
- FAKTA: I128 v [tabulkách měření](../FAKTA.md); otisky stojí na řádcích D1, D2, D18, E1, I95, I96, I101, I112.
- Zápis: [síto se stavem](../EXPERIMENTY.md#sito-se-stavem-i128).
