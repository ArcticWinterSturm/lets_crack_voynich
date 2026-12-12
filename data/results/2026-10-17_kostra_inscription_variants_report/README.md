# 2026-10-17 kostra_inscription_variants_report

```toml
jmeno = "kostra_inscription_variants_report"
datum = 2026-10-17
datum_zdroj = "git: commit 01efbed5, which added the oldest file"
rodina = ""
co = "Latin-letter inscription on f66r by the skeleton of the wheel, reading letter by letter (I131)"
otazka = "does any configuration of the skeleton encipher one of the 300 readings of the Latin words of f66r to the Voynich inscription above them (either reading of the last word)?"
mira = "configurations in total, with impossible readings (some readings have more distinct letters than usable items), composing on the manuscript (a key exists for at least one reading x start), searches left open (NODES ran out); controls found / missed / without a plant; the space (input ring, cut, family + output ring, emit, reach, read, turn, step, seam variant, empty, pf, rs)."
nula = "none here: kostra_inscription.py computes the nulls only for configurations that compose on the manuscript."
kontrola = "the planted configurations of every job (kostra_inscription.control)."
skript = "scripts/archive/kostra_inscription_report.py"
skripty = ["scripts/archive/kostra_inscription_report.py"]
commit = "01efbed5"
verdikt = "ne / platí"
vysledek = "ne. 0 of 11,801,088 configurations (2 sets × 2 modes × 2,950,272) compose the inscription from any pattern for any target, 0 searches unfinished; for 548,928 configurations part of the patterns does not fit (by words 125,796, merged 148,668 per set). Check: the planted inscription found 55,916×, missed 0×, 3,988 branches without planting; check task 39/39. Words against period texts (12 languages, a one-off measurement without a script): words 1 and 2 exist in almost every language, only word 3 sorts (`clef` 12× in Middle French, \"key\"; the other readings nowhere or noise). · I131: The skeleton of the wheel with state does not compose the Latin-letter inscription on f66r even from a reading letter by letter: `[uacdj][ea][nu] m[uv][os] [gca][lI][ea][fp]` 1,920 readings in 41 patterns of equality, null as a shorthand for 1 to 3 unknown letters 2,880 in 123; by words and merged, `ykeeschem` / `ykeischem`, 384 devices: 0 of 11,801,088 configurations, 0 unfinished, 548,928 with an impossible pattern (check 55,916 found / 0 missed / 3,988 without planting, check task 39/39; the substitution table from rings 1 and 3 is being computed)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Latin-letter inscription on f66r by the skeleton of the wheel, reading letter by letter (I131); docs/fakta/fakta.toml I131"
fakta = ["I131"]
soubory = ["kostra_inscription_variants_report_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Latin-letter inscription on f66r by the skeleton of the wheel, reading letter by letter (I131)

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [kostra_inscription_variants_report_run.txt](kostra_inscription_variants_report_run.txt).
