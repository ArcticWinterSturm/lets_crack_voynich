# 2026-10-26 core_vocabulary

```toml
jmeno = "core_vocabulary"
datum = 2026-10-26
datum_zdroj = "git: commit 2187a3bc, který přidal nejstarší soubor"
rodina = ""
co = "Slovník jader bez švu (I196)"
otazka = "Take out of the manuscript what the seam carries (the start of a word chosen by the end of the word before), merge such variants into one core word, and see whether the vocabulary of the cores looks like Latin words (a fixed substitution per word: a code book or nomenclator), like Latin syllables (a syllabic substitution), or like neither (the seam carries more than the frame)."
mira = "nezapsáno"
nula = "(1) the text with its words shuffled inside their lines: the seam is gone, the test must merge nothing. (2) the units of the cores shuffled across the text and cut again into the same lengths: where a vocabulary of random strings with the manuscript's units falls."
kontrola = "(planted, in the shape of the manuscript: on the lines of hand 2) every Latin text of data/period (its first 10000 words or syllables, at least 4000), enciphered by a fixed substitution (each letter of the text one unit of the manuscript's commonest units, a random bijection per text) as words (plant W) or as syllables, one syllable a token (plant S); every token gets a start of the seam table in front of it (the empty start included), chosen by the last unit of the token before from the manuscript's own table P(start | last unit) (hands 1 to 3; the plant's last units take the manuscript's rows by rank of frequency, its commonest last unit the row of -y and so on, line starts the row of the…"
skript = "scripts/core_vocabulary.py"
skripty = ["scripts/core_vocabulary.py"]
commit = "2187a3bc"
verdikt = "slabé / s výhradou"
vysledek = "slabé; slovník velikosti slov jazyka s méně tvary než latina; latina slovo za slovo ne, slabiky ne. Po odečtení pravidel okrajů má rukopis na M1 1 646 až 2 217 typů na 10 000 slov, zasazená latina 3 549 až 4 253, slabiky 540 až 870. Pravidla okrajů dělají asi 17 % typů (M2), horní mez asi 30 % (M3); ruka 2: 2 026 → 1 681 → 1 412. `d-` je střídání `sh`/`ch` a `daiin`/`aiin` po švu, ne předpona. · I196: Slovník jader bez švu (začátky ze sloupce tabulky švu sloučené jen tam, kde je volí konec slova před): slovník velikosti slov jazyka s méně tvary než latina; latina ne, slabiky ne; slabé (rukopis na M1 1 646 až 2 217 typů na 10 000 slov, zasazená latina pod pevnou záměnou se švem pravidlem 3 549 až 4 253, slabiky 540 až 870; medián robustního z k mraku plantů na M1 (slova W / slabiky S): ruka 1 1,32 / 2,80, ruka 2 1,99 / 2,09, ruka 3 1,48 / 2,27, pět stránek 0,87 / 2,80; proti 634 ostatním textům 9 z 10 měr (z 0,13 až 0,40); pravidla okrajů dělají ~17 % typů (M2), horní mez ~30 % (M3), ruka 2 2 026 → 1 681 → 1 412; `d-` = střídání `sh`/`ch` (41 až 49 % sloučení) a `daiin`/`aiin` po švu (38 až 42 %), zbytek 10 až 19 % (`dy`, `dol`, `dor`); šev je pravidlo u `d`, `o`, `s`, jinde tabulkový šum (začátek celkem 0,036 bitu))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Slovník jader bez švu (I196); docs/fakta/fakta.toml I196"
fakta = ["I196"]
soubory = ["core_vocabulary_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Slovník jader bez švu (I196)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [core_vocabulary_run.txt](core_vocabulary_run.txt).
