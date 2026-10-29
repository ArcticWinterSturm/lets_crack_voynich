# 2026-10-07 doubled_start

```toml
jmeno = "doubled_start"
datum = 2026-10-07
datum_zdroj = "git: commit 22978709, který přidal nejstarší soubor"
rodina = ""
co = "Chybí začátek slova tam, kde by zdvojil znak před sebou?"
otazka = "Is the start of a word left out where it would double the glyph before it?"
mira = "Neighbouring words inside a line. Every word is its start (word_parts: qo, o, q, d, y, s, or none) and its rest. For a start p and a last glyph x of the word before: the odds that a rest stands with the start p rather than bare, after x, against the same odds after every other last glyph, pooled over the rests that are seen both ways (Mantel-Haenszel). Below 1: after x the start p is left out. The claim is about the pairs where the start would repeat the glyph before it (o after -o, y after -y, d after -d, s after -s): they should be the lowest of their start, well under 1. The other pairs show what the seam does without any doubling."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/doubled_start.py"
skripty = ["scripts/archive/analysis/doubled_start.py"]
commit = "22978709"
verdikt = "platí"
vysledek = "platí. Platí pro `o` a `s` u všech rukou a ve všech podobách textu, pro `y` jen u ruky 1, pro `d` nestále; není to celé pravidlo švu, stejně silná vyhýbání jsou i tam, kde o zdvojení nejde. Poměr šancí po stejném znaku (ruce 2 a 3 / ruka 1): `o` po `-o` 0,10 / 0,09 (28 z 227 místo 117), `s` po `-s` 0,03 / 0,00, `y` po `-y` 0,70 / 0,27, `d` po `-d` 0,34 / 0,73. Mimo zdvojení: `d` po `-r` 0,07, `qo` po `-o` 0,13, `d` po `-y` přitahováno 11,7krát. Kontroly: bez pravidla 0,85 až 1,42, se zasazeným pravidlem 0,26 / 0,46 / 0,38. · I47: Začátek slova se vynechává tam, kde by zdvojil znak před sebou, u `o` a `s`; u `y` jen u ruky 1, u `d` nestále; šev má i stejně silná vyhýbání bez zdvojení (sdružený poměr šancí „zbytek se začátkem p proti holému“ po konci x proti ostatním koncům, text jak je psán, ruce 2 a 3 / ruka 1: `o` po `-o` 0,10 (0,05 až 0,14) / 0,09, v četnostech 28 z 227 místo čekaných 117 / 29 z 229 místo 126, tedy čtyřikrát řidčeji; `s` po `-s` 0,03 / 0,00; `y` po `-y` 0,70 (0,55 až 0,89) / 0,27; `d` po `-d` 0,34 (0,06 až 0,67) / 0,73. Šest podob: `o` 0,08 až 0,14 a vždy nejnižší svého řádku. Bez zdvojení: `d` po `-r` 0,07, po `-s` 0,01, po `-y` 11,7; `o` po `-n` 7,2; `qo` po `-l` 0,18; `y` po `-l` 0,19)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Chybí začátek slova tam, kde by zdvojil znak před sebou?; docs/fakta/fakta.toml I47"
fakta = ["I47"]
soubory = ["doubled_start_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Chybí začátek slova tam, kde by zdvojil znak před sebou?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [doubled_start_run.txt](doubled_start_run.txt).
