# 2026-10-03 topic_locality

```toml
jmeno = "topic_locality"
datum = 2026-10-03
datum_zdroj = "git: commit 3c3488a4, which added the oldest file"
rodina = ""
co = "Does a machine that shuffles words also hide what the text is about? (locality of words)"
otazka = "Does a machine that hides the order of speech by shuffling whole words also hide what the text is about?"
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/topic_locality.py"
skripty = ["scripts/archive/analysis/topic_locality.py"]
commit = "3c3488a4"
verdikt = "slabé"
vysledek = "slabé; the prediction for own words did not come out. S1 deletes own words (Egerton 0.60 → 0.00), does not distinguish the manuscript. Bound words: plain text median 1.5, after S1 1.3, manuscript 1.13 / 1.15 / 1.08; it lies below 43 of 50 texts, not outside. The guide for scribes has 0.31–0.37 own word and ratio 1.49–1.54 (form B 0.02 and 1.11), so on this measure it falls (the guide). · P43: Locality of words: the manuscript has fewer own and bound words than text written by S1 and than the guide for scribes"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Does a machine that shuffles words also hide what the text is about? (locality of words); docs/fakta/fakta.toml P43"
fakta = ["P43"]
soubory = ["topic_locality_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Does a machine that shuffles words also hide what the text is about? (locality of words)

Header filled in by machine when the data were moved (29 Oct 2026, phase D1): question, measure, null and check from the docstring of the script, result and verdict from the FACT lines and the write-ups of experiments that name the files, date and commit from git.

Files: [topic_locality_run.txt](topic_locality_run.txt).
