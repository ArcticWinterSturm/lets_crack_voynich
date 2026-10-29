# 2026-10-12 f66r_column_latin

```toml
jmeno = "f66r_column_latin"
datum = 2026-10-12
datum_zdroj = "git: commit 2fde68b8, který přidal nejstarší soubor"
rodina = ""
co = "Je sloupec slov na f66r latina přepsaná znak za písmeno?"
otazka = "is there a one-to-one mapping sign -> Latin letter under which the column words become words of a medieval Latin lexicon, and is such a mapping rarer for the column than for fifteen words of the book taken at random (null) and as common as for fifteen real Latin words enciphered by a random substitution (control)?"
mira = "the largest number of the fifteen words that one mapping turns into lexicon words (coverage), and how many mappings reach it. Signs are the glyphs of lines.GLYPHS (ch, sh, ckh, a run of i as one glyph); the word `y` may optionally stand for the abbreviation \"us\" (variant). Lexicon: the 25 Latin texts of data/period, letters only, u=v, i=j, frequency >= 2, length 2..8. Free variants are not merged (the column is read as written)."
nula = "30 sets of fifteen distinct words of the paragraph text with the same lengths as the column words."
kontrola = "15 sets of fifteen distinct lexicon words with the same lengths, enciphered by a random injective sign mapping (so the search has to find them back)."
skript = "scripts/archive/f66r_column_latin.py"
skripty = ["scripts/archive/f66r_column_latin.py"]
commit = "2fde68b8"
verdikt = "ne"
vysledek = "ne. V sedmnácti jazycích nedá žádná záměna 13 a víc slov z 15; v kastilštině a aragonštině (největší slovníky, 51 a 33 tisíc slov) sloupec 13 z 15 dá (`dado tant ved fado orien tano gado vesito feno talc veran venta dadan`), dvěma záměnami, které se neshodují skoro v ničem. Nula: 0 z 19 ve všech jazycích, u kastilštiny 1 ze 150 a u aragonštiny 0 ze 150. Kontrola: 15 z 15."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je sloupec slov na f66r latina přepsaná znak za písmeno?"
fakta = []
soubory = ["f66r_column_latin_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je sloupec slov na f66r latina přepsaná znak za písmeno?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [f66r_column_latin_run.txt](f66r_column_latin_run.txt).
