# 2026-10-12 line_start_seam

```toml
jmeno = "line_start_seam"
datum = 2026-10-12
datum_zdroj = "git: commit a0ac4b5d, který přidal nejstarší soubor"
rodina = ""
co = "Je písmeno navíc na začátku řádku totéž co poslední znak slova před?"
otazka = "Is the extra letter in front of the first word of a line the same thing as the last glyph of the word before, i.e. does it set the next word by the same table as the seam? (RemoteFox, 12 Oct 2026: on the leaves f49v and f76r the sign before the line is written out; in the text it is glued to the first word, and it is there so that there is something to set the wheel by.)"
mira = "bits saved per pair by a table of first glyphs given the key (part_attention.gain, add-alpha), with the table learned on SEAM and tested on EXTRA (and on LEAVES). Ceilings: the table learned on half of EXTRA tested on the other half (what the extra letters themselves support), and SEAM learned on half of SEAM tested on the other half. Null: the extra letters shuffled among the EXTRA pairs before testing, 200 draws (and the same for LEAVES). Side by side, for the keys both have: the distribution of the first glyph after the key in SEAM and in EXTRA. By language A and B (the seam differs by hand). Prediction before measuring: if the extra letter plays the part of the last glyph of a previous…"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/line_start_seam.py"
skripty = ["scripts/archive/analysis/line_start_seam.py"]
commit = "a0ac4b5d"
verdikt = "zčásti"
vysledek = "zčásti. Šev na dvojicích navíc ušetří 0,24 bitu (A) a 0,36 (B), nula −0,11 a −0,09, strop 0,51 a 0,62. Po písmenu navíc nikdy nestojí `q` (po `-y` uvnitř řádku v 33 %). Na f49v znak před řádkem první znak nepředpovídá (−0,13, nula −0,12), na f76r slabě (0,08, nula −0,6)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je písmeno navíc na začátku řádku totéž co poslední znak slova před?"
fakta = []
soubory = ["line_start_seam_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je písmeno navíc na začátku řádku totéž co poslední znak slova před?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [line_start_seam_run.txt](line_start_seam_run.txt).
