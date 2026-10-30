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

Proti rukopisu s 36 měrami: zasazená šifra ve všech 30 kombinacích (bez stavu a se stavem × slovo, slabika, kus × pět přepisů) 1 až 6 ze 36; zkušební vzorek 15 konfigurací nejlépe 10 ze 36 při nule 5 (`quarter/word`, přepis z kola obráceně).

**Proti rukopisu s otisky, pevný start řádku**, celý běh: 29 145 konfigurací v osmi kusech, 14 639 s mírou (ostatní zdegenerované). Měřítko: kus rukopisu (skupina stránek) má od zbytku vzdálenost s mediánem 1,25 a nejvýš 2,00; zasazená šifra `word+2` od sebe 3,38 (nula 4,98, bez otáčení 6,41, první ze 145 pravidel).

- Nejbližší konfigurace se stavem bez volné tabulky: 3,79 (nula 4,78, bez otáčení 7,06; `k1 opposite below proj_above + prev prev whole`, otáčení `quarter/word`, přepis z kola obráceně). Žádná se nedostane do rozpětí rukopisu.
- Volná tabulka koncovek dá nejblíž 2,19, ale je přizpůsobená švu sudých stránek a reference ty stránky obsahuje, takže to není výsledek na textu stranou.
- Otáčení nepomáhá: blíž než vlastní nula je 56 % konfigurací se stavem, kolo bez stavu má 56 až 70 %; blíž než týž program bez otáčení je 44 až 46 %; medián zisku nad kolem bez stavu je kladný ve 20 až 26 z 54 programů (znaménkový test z −1,9 až −0,3).

Verdikt: **slabé**. S otisky a pevným startem se rukopis od nul neodlepí a otáčení nepřibližuje víc než kolo bez stavu; kontrola ale prošla jen s pevným startem, start podle odstavce otisky nevidí.

## Co z toho plyne pro stroj

Drift po řádku, který rukopis má, umí vyrobit kolo, které se posouvá po slovech a na začátku každého řádku se vrátí do výchozí polohy. Šev musí přidat něco jiného než samotné otáčení, nejspíš přepis koncovek. Na tyhle dvě vlastnosti se má zužovat hledání.

## Meze

- Kontrola s otisky prošla jen s pevným startem řádku; se startem podle odstavce otisky otáčení nevidí.
- Že přepis koncovek z kola vyrábí šev a že drift i šev vznikají i na zamíchaném kole, se ukázalo při ladění; výpis s čísly zatím v repu není.
- Celý běh s otisky zatím nemá zápis v `EXPERIMENTY.md` ani řádek FAKTA; čísla jsou z výpisu `data/results/2026-10-16_fingerprints_report/fingerprints_report_run.txt`.
- Jen stará francouzština, jen řez 2/3, jednotka slovo u otisků.

## Soubory a kódy

- Scripty: `scripts/archive/sito_stateful.py` (`--measure fingerprints`, `--fixed-start`), `scripts/archive/fingerprints.py`, `scripts/archive/fingerprints_report.py` (součet celého běhu).
- Výpisy: `data/results/2026-10-16_sito_stateful/sito_stateful_run.txt` (36 měr), `data/results/2026-10-16_sito_stateful/2026-10-16_fingerprints/fingerprints_run.txt` (otisky rukopisu, kontrola, zkušební kus), `data/results/2026-10-16_fingerprints_report/fingerprints_report_run.txt` (celý běh s pevným startem).
- FAKTA: I128 v [tabulkách měření](../../FAKTA.md); otisky stojí na řádcích D1, D2, D18, E1, I95, I96, I101, I112.
- Zápis: [síto se stavem](../../archiv/EXPERIMENTY_do_2026-10-29.md#sito-se-stavem-i128).

Stav: **hotovo** pro 36 měr a pro otisky s pevným startem (16. 10.); míra z otisků jako soudce bez pevného startu se staví.
