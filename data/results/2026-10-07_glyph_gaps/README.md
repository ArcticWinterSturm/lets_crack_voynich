# 2026-10-07 glyph_gaps

```toml
jmeno = "glyph_gaps"
datum = 2026-10-07
datum_zdroj = "git: commit 9c817f73, který přidal nejstarší soubor"
rodina = ""
co = "Stojí osamělé znaky v běžném textu zvlášť jako značky na kole?"
otazka = "Do single glyphs in the running text stand apart, as the marks on the wheel of f57v do?"
mira = "For every line with an outline (data/line_boxes, pages with the status ok, lines in one piece) the ink inside the outline is summed by column and the runs of empty columns are the gaps, in units of the pitch of the lines of the page. The line is aligned by the spaces the transliteration is sure of only: as many of the widest gaps as there are sure spaces. Inside every stretch between two sure spaces the widest gaps left are taken for its uncertain spaces (so an uncertain space is measured at its widest reading), and the widest gap left after that is the widest gap inside a word."
nula = "nezapsáno"
kontrola = "The method is worth something only if the spaces the transliteration calls uncertain come out narrower than the sure ones and wider than gaps inside words. Lines where the sure spaces do not stand out (the narrowest taken gap under CLEAR times the widest gap left) are counted apart."
skript = "scripts/archive/analysis/glyph_gaps.py"
skripty = ["scripts/archive/analysis/glyph_gaps.py"]
commit = "9c817f73"
verdikt = "zčásti / s výhradou"
vysledek = "zčásti (po recenzi zúženo z „ne“). Dvě třetiny osamělých znaků visí na sousedním slově nejistou mezerou, na skenu úzkou jako uvnitř slova (0,11 až 0,13 rozteče řádku). Třetina má obě mezery jisté a stojí od sousedů 0,34 rozteče proti 0,11 uvnitř slova, o něco těsněji než obyčejné slovo (jistá mezera mezi slovy 0,41). Na f57v stojí značky proti slovům stejně (I60), odstup sám značku od krátkého slova neodliší. · I45: Osamělé znaky v běžném textu: dvě třetiny visí na skenech na sousedním slově, třetina stojí zvlášť jako slovo (po recenzi zúženo z „nestojí zvlášť jako značky na kole“); nejistá mezera přepisu je na pergamenu stejně úzká jako mezera uvnitř slova (šířka mezery v roztečích řádku, medián: jistá mezi slovy 0,411 (7 876), jistá vedle osamělého znaku 0,340 (341), nejistá mezi slovy 0,127 (535), nejistá vedle osamělého znaku 0,109 (228), nejširší mezera uvnitř slova 0,111 (8 346). Osamělý znak uvnitř řádku (263): zvlášť z obou stran 9 %, jen od slova před 24 %, jen od slova za 18 %, z žádné 49 %; slova o dvou a víc znacích (7 556): 25 / 27 / 27 / 21 %. Ruce 1 / 2 / 3: zvlášť z obou stran 10 / 4 / 10 % proti 25 / 26 / 24 %. Rozdíl 9 proti 25 % je hlavně značení přepisu: obě mezery jisté má 33 % osamělých znaků uvnitř řádku (311 z 934) a 83 % delších slov (21 528 z 25 907). Jen s oběma mezerami jistými: znaky (107) zvlášť z obou stran 21 %, slova (7 171) 29 %; užší z obou mezer v jednotkách střední jisté mezery řádku 0,75 proti 0,82 (dolní čtvrtina 0,62 a 0,65): osamělý z…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Stojí osamělé znaky v běžném textu zvlášť jako značky na kole?; docs/fakta/fakta.toml I45"
fakta = ["I45"]
soubory = ["glyph_gaps_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Stojí osamělé znaky v běžném textu zvlášť jako značky na kole?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [glyph_gaps_run.txt](glyph_gaps_run.txt).
