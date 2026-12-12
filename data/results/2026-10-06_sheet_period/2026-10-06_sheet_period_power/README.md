# 2026-10-06 sheet_period_power

```toml
jmeno = "sheet_period_power"
datum = 2026-10-06
datum_zdroj = "git: commit cdd94227, which added the oldest file"
rodina = "sheet_period"
co = "Is there a turning grille whose size changes by sheet?"
otazka = "Is there a turning grille whose size changes by sheet? The period test folded from the start of every unit. (RemoteFox, 5 Oct 2026; the test the review docs/pozorovani/recenze_2026-10-06.md, finding 1, asked for)"
mira = "(the one of scripts/archive/analysis/grille_test.py, its functions are imported). Words are numbered by rank of frequency in the hand (the 1999 commonest; the rest and the unreadable words are 0 and score nothing, but keep their place in the count). The table of neighbours says for every pair of words how much more often the second stands 1 to 24 places after the first than their counts give. The score of a place p and a shift d is the table value of the pair (word at p, word at p + d), pairs inside one unit only. Folding: the scores are summed by the place of p in its block of N words, blocks counted from the start of the unit (what does not fill a block is dropped). The measure is the chi-square of that f…"
nula = "(controls), 30 of each: - place: words dealt again inside the page among places of the same class: the place from the start of the piece of writing (a line, or a part of a line beside a drawing), last word of the piece or not, first word of a paragraph. Holds what the place in the line makes (FAKTA E23, A21, A26, A35) and the fashion of a page. - sheet: words dealt again freely inside the sheet. Holds only the fashion of the sheet."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/sheet_period.py"
skripty = ["scripts/archive/analysis/sheet_period.py"]
commit = "cdd94227"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["sheet_period_power_run.txt"]
data_v_gitu = true
vyplneno = "auto, result not written"
```

Is there a turning grille whose size changes by sheet?

Header filled in by machine when the data were moved (29 Oct 2026, phase D1): question, measure, null and check from the docstring of the script, result and verdict from the FACT lines and the write-ups of experiments that name the files, date and commit from git. There is no result in FACT or in an experiment write-up that would name the files.

Files: [sheet_period_power_run.txt](sheet_period_power_run.txt).
