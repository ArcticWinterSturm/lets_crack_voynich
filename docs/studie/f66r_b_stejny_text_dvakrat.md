# Studie: f66r, „stejný text dvakrát“ (nápad b)

Studie proveditelnosti, 16. 10. 2026 05:00. Nápad RemoteFox (`TODO.md`, f66r, bod b): dva řádky téhož bloku jsou tatáž věta zašifrovaná dvakrát, pokaždé jiným znakem sloupce; (b1) jedna konfigurace pro obě, na konci detektor jazyka; (b2) francouzský seznam slov, konfigurace, pod kterou z voynichského slova vyjde slovo seznamu, tatáž konfigurace na druhou verzi.

## 1. Dva texty

- Blok = slovo levého sloupce + jeho řádky ([přepis z papíru](../../remotefox/remotefox_f66r_alt_prepis.md)): 15 bloků, 13 dvojic + 2 trojice (`qor` f66r.54–56, `ykaly` f66r.69–71) = 32 řádků (ZL f66r.50–81), **19 párů řádků**.
- Slov na řádek 3 až 12 (průměr 9,2), 293 slov, 4,61 glyfu na slovo (sloučeno). **Stejný počet slov má jen 3 páry z 19**; sloupců (slovo k proti slovu k) 152.
- f66r je ruka 5 (`$H=5`): v korpusu reverzního solveru (ruce 2 a 3) není.
- Už měřeno: [pokus 24](../../remotefox/remotefox_analyza_spojeni_dokumentu.md#pokus-24-dva-radky-bloku-jako-tentyz-text-pres-dve-nastaveni-dvou-kol) (22 154 obměn sedmi lamačů, řádek bloku → druhý řádek: nic; ve 158 sloupcích ani jednou stejné slovo; kontrola prošla).

## 2. Prostor konfigurací a testy

- Konfigurace = program kola (`wheel_programs`, seznam v2: 631 256 tabulek) × tah řádku A × tah řádku B (řez 2/3: 17 × 17; řezy 2/3+1/2, 2/3+3/4: 289 × 289) × klíč písmeno → položka (prostý, ~20 písmen na 35 až 51 položek: log2 ≈ 92 až 108 bitů).
- **Klíč z testu vypadne:** „tatáž věta“ při prostém klíči = tatáž posloupnost položek. Pár slov projde, jen když existuje posloupnost položek, která za tahu A píše slovo A a za tahu B slovo B. Bez klíče a bez jazyka; jazyk až nad přeživšími.
- b1: `Language("frm").bits` na spojeném výstupu; b2: členství v seznamu slov.
- Francouzský seznam ~20 tisíc slov v repu není: lexikon `Language` (výskyt ≥ 2) `frm` 10 757, `ofr` 4 665 slov.

## 3. Měření na Pi (16. 10., jednorázové scripty mimo repo, kontrola se zasazeným textem neběžela)

| co | rukopis (19 párů) | nula (páry řádků z různých bloků) |
|---|---|---|
| sloupec: obě slova rozložitelná na kusy (16 receptů síta, řez 2/3, tA ≠ tB) | 5,41 % | 5,45 % |
| sloupec: společná posloupnost položek (přísné b) | 26 z 661 504 (0,004 %) | 15 z 670 208 (0,002 %) |
| konfigurace (recept, tA, tB, pár), kde projde aspoň půlka sloupců | 0 z 82 688 | 0 z 82 688 |

| b1, n písmen | francouzština medián / 95. percentil | zamíchaná písmena medián | FP pevné konfigurace |
|---|---|---|---|
| 25 | 3,17 / 3,59 bitu | 4,58 | 0 z 300 |
| 50 | 3,13 / 3,52 | 4,69 | 0 z 300 |
| 100 | 3,10 / 3,39 | 4,68 | 0 z 300 |

| b2 | délka 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| náhodný řetězec (četnosti písmen `frm`) je v seznamu | 30,2 % | 8,0 % | 1,4 % | 0,26 % |
| slovo 1: klíč, pod kterým je ve seznamu, existuje (35 položek) | 100 % | 100 % | 100 % | |
| slovo 2 trefí seznam, klíč částečně daný slovem 1 (35 / 51 položek, délky 2+2, 3+3, 4+4) | 96,5 / 98,0 % | 87,3 / 90,5 % | 77,2 / 84,8 % | |

## 4. Kolik párů je potřeba

- b1 s pevnou konfigurací: FP 0 už na 25 písmenech. Ale klíč se hledá: jednotnost (klíč 92 až 108 bitů + recept ~20 + tahy 8; francouzština 4,7 − 3,1 = 1,6 bitu redundance na písmeno) ≈ **75 až 85 písmen otevřeného textu**. Pár řádků nese ~9 slov × 2 až 3 písmena ≈ 22 písmen (obě verze téhož textu jsou jedna informace): **pod jednotností, sedí cokoli**. Celý list (16 textů ≈ 350 písmen) nad ní, jen když klíč platí pro celou stránku a mění se jen tah.
- b2, jak je napsané (obě slova v seznamu, ne nutně stejná): sloupec nese −log2(0,77 až 0,98) = 0,03 až 0,38 bitu. Na přebití klíče (~92 bitů) **245 až 3 000 sloupců; f66r má 152.** Hledač najde falešná čtení vždy.
- Přísné b (tatáž věta): sloupec nese ~15 bitů (0,004 %), pár řádků s 9 sloupci ~135 bitů: bez klíče rozhodne už jeden pár; z 82 688 konfigurací nepřežila žádná ani do půlky řádku, rukopis = nula.

## 5. Cena a co prořezává

- Stavba tabulky programu (17 tahů): 37 ms; kontrola sloupce 61 µs.
- Přísné b, celý seznam v2, řez 2/3: tabulky 631 256 × 37 ms ≈ 6,5 h jádra; páry naivně 631 256 × 272 × 19 × 61 µs ≈ 60 h, s maskou tahů na slovo (`reverzni_solver.word_turns`, projde 5,4 %) ≈ 3 h. **≈ 10 hodin jádra.** Řezy 2/3+1/2 a 2/3+3/4: tabulka ×17, páry tahů ×289 → stovky hodin, jen pro přeživší programy z řezu 2/3.
- b2 s klíčem: větvení na sloupec stovky slov seznamu, prohledávání klíče = žíhání (`substitution_climb`), ne výčet; per (program, tA, tB) minuty → 10⁸ konfigurací nesmyslných. Prořezat jde jen přísným b napřed.

## Verdikt

- **b1 a b2 tak, jak jsou napsané: nedělat.** b2 je na f66r pod jednotností (152 sloupců proti 245 až 3 000 potřebným), b1 na páru řádků taky; hledač najde čtení u rukopisu i u nuly.
- **Přísné b (stejná posloupnost položek, klíč vypadne) je levné a ostré**, ale vzorek 16 receptů dal rukopis = nula a 16 párů z 19 nemá stejný počet slov; pokus 24 je záporný. Očekávání: záporné.
- **Minimální PoC, kdyby se dělalo:** přísné b nad celým seznamem v2, řez 2/3, 19 párů proti párům z různých bloků, **s kontrolou**: francouzská věta zašifrovaná dvakrát (`lamac_sito.encipher`, týž klíč, dva tahy) musí projít u svého programu a tahů. Zarovnání sloupců s vložením slova (slovo prázdné po zahozených písmenech). ~10 h jádra, hodinové střípky. Jazyk (b1 přes celý list, sdílený klíč) až nad přeživšími.
- Mimo: druhá verze jiným prstencem (klíč podle polohy, ne položky), homofony, stav z textu.
