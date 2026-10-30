# 2026-10-21 seam_row_step_hmm_hook

```toml
jmeno = "seam_row_step_hmm_hook"
datum = 2026-10-21
datum_zdroj = "git: commit a0198e31, který přidal nejstarší soubor"
rodina = ""
co = "Krok +1 po řadě sedmnácti mezi začátky sousedních slov (I146)"
otazka = "Does the first unit of a word stand k places along the row after the first unit of the word before it on the line more often than the seam, the place in the line and the page give? Which k, and from where does a line start?"
mira = "(1) direct: for neighbouring words inside a piece of writing (a line, or the part of a line on one side of a drawing: corpus part, A35, the scribe starts again behind a drawing) whose first units both stand on the row, the step d = (place(next) - place(before)) mod 17; the share of every d among the pairs on the row, and the share of pairs that fall on the row at all. A word whose first unit has several readings counts every reading with weight 1 / (number of readings of that unit) (a bench gallows k e e | e k e | e e k -> k 1/3, e 2/3; sh nine readings -> s r d 1/9 each, e 6/9; a bare c before a gallows -> e 3/4, the gallows 1/4); a pair counts the product of the two weights. The same rule…"
nula = "the same code on: (a) the words dealt again inside every piece of writing; (b) holds the seam: words dealt among the places of the page whose word before has the same last unit (or none: the start of a piece) and whose own word has the same last unit, so that the sequence of last units and the table last unit -> next first unit stay exactly as they are (order_beyond_seam.seam_shuffle keeps the first unit of every place, the step cannot move under it, so this is its equivalent for a measure on first units); (c) holds the place in the piece and the page: words dealt among the places of the page with the same place in the piece. NULLS draws each for the direct measure, z of every share against…"
kontrola = "the plant, in the shape of the manuscript: lines of the manuscript (the same form, hand, words, last units) where every word with probability F gets the first unit one place further along the row than the position of the word before (start: the extra sign when on the row, otherwise the first word), and is left as it is otherwise; scribal errors: the step is 0 or +2 with probability SLIP each instead of +1, and a word is left out with probability OMIT (the next one then stands two places on). A position on a sign the book does not write (v, x, 169, 170, 171, 172) changes nothing in the word (the step is invisible there). F = 0.15 and 0.3, and 0.02 and 0.05 for the edge. The prediction is pri…"
skript = "scripts/analysis/sev/seam_row_step.py"
skripty = ["scripts/analysis/sev/seam_row_step.py"]
commit = "a0198e31"
verdikt = "ne / s výhradou"
vysledek = "ne. Kontrola najde zasazený krok přímo od 2 % slov (z nad (b) 1,8 až 7,3, ruka 1 nejvýš 3,4; od 5 % 6,6 až 13,6), skrytou polohou od 5 % (z +37,3). Rukopis nemá d = 1 nad (b) i (c) v žádné ruce ani podobě, s háčkem ani bez (např. ruka 3, standing: 5,4 %, z 3,8 / 3,3 / 1,5 nad (a) / (b) / (c)). Začátek řádku: od znaku navíc k první jednotce d = 1 v ruce 3 24 % proti 19 % (z +5,1), v ruce 2 14 % proti 10 %, nese ho hlavně znak navíc `y` před lavicí. Skrytá poloha bere ve všech rukou a podobách k = 13 (standing ruka 2: +0,0158 bitu na slovo, z 14,7 / 17,9 nad (b) / (c)), nerozhodnuto. · I146: Krok +1 po řadě sedmnácti mezi prvními jednotkami sousedních slov (přední rámy prstence 3 `o` → `l` → `d` → `r`): rukopis ho nemá (kontrola najde zasazený krok přímo od 2 % slov (z nad nulou se švem 1,8 až 7,3, ruka 1 nejvýš 3,4; od 5 % 6,6 až 13,6), skrytou polohou od 5 % (z +37,3); rukopis: d = 1 nad nulou se švem i nulou s místem v řádku v žádné ruce ani podobě, s háčkem `r`/`s` i bez (ruka 3, standing: 5,4 %, z proti přeházení / švu / místu v řádku 3,8 / 3,3 / 1,5); skrytá poloha bere ve všech rukou k = 13 (standing ruka 2: +0,0158 bitu na slovo, z 14,7 / 17,9))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Krok +1 po řadě sedmnácti mezi začátky sousedních slov (I146); docs/fakta/fakta.toml I146"
fakta = ["I146"]
soubory = ["seam_row_step_hmm_hook.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Krok +1 po řadě sedmnácti mezi začátky sousedních slov (I146)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [seam_row_step_hmm_hook.txt](seam_row_step_hmm_hook.txt).
