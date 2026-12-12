# 2026-10-05 cut_texts

```toml
jmeno = "cut_texts"
datum = 2026-10-05
datum_zdroj = "git: commit 4571bc5f, which added the oldest file"
rodina = ""
co = "The texts for the grammar tests after the cut: the manuscript in four forms, real languages glued and cut again (RemoteFox, 5 Oct 2026)"
otazka = "the grammar attempts (docs/gramatika/SYNTEZA.md) read the words as written. A fifth of the written words may be two words (docs/FAKTA.md A17, A18). The scripts cut_grammar_tests.py, cut_classes.py, cut_endings.py and cut_parallels.py ask whether the verdicts hold on the text with the glued words cut apart. This module gives them the texts, the controls and the nulls, so that every script cuts and shuffles the same way."
mira = "nezapsáno"
nula = "line_shuffled (words shuffled inside the line), seam_kept (words of a page permuted among places with the same first and last glyph: keeps the seam and the page), and the same two on the written words with their cut kept (units_line_shuffled, units_seam_kept): what is left there is made by the cut and the seam, not by the order of the written words."
kontrola = "nezapsáno"
skript = "scripts/archive/cut_texts.py"
skripty = ["scripts/archive/cut_texts.py"]
commit = "4571bc5f"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["cut_texts_run.txt"]
data_v_gitu = true
vyplneno = "auto, result not written"
```

The texts for the grammar tests after the cut: the manuscript in four forms, real languages glued and cut again (RemoteFox, 5 Oct 2026)

Header filled in by machine when the data were moved (29 Oct 2026, phase D1): question, measure, null and check from the docstring of the script, result and verdict from the FACT lines and the write-ups of experiments that name the files, date and commit from git. There is no result in FACT or in an experiment write-up that would name the files.

Files: [cut_texts_run.txt](cut_texts_run.txt).
