# 2026-10-21 hruba_s3b_page_check

```toml
jmeno = "hruba_s3b_page_check"
datum = 2026-10-21
datum_zdroj = "git: commit 7083695f, který přidal nejstarší soubor"
rodina = "hruba_old"
co = "Kolo otočené jednou na stránku rukopis nepřečte, skóre s3b (I143)"
otazka = "does any program of the family read the manuscript above the threshold of the second stage (rank >= +0.15 at 18 pages), and does the family's tail look like the null's (no heavy tail, which would point at the null again)?"
mira = "per annealed program rank = min(gain, gain_diff): the gain per written piece over the regrouped null, and that gain less the same program's gain on the text with its words shuffled across the lines. Per language and over all: median, MAD, p90, p99, max, how many at +0.15, how many exactly 0 (a single piece type per cell, a plain substitution); the same once more for the programs whose output depends on the turn (turn_matters; a fixed table reads the same at every turn, so it says nothing about the turns); the top 25 with z = (rank - median) / (1.4826 MAD)."
nula = "the s3b null of every program (its written pieces regrouped into cells of the same counts) and the shuffled-words text (nsh)."
kontrola = "the family's hruba_plant_* checkpoints: the planted program's place among the annealed programs by rank (k3 prev whole + next next proj_above for msh, k2 opposite prev proj_above + prev prev proj_below for msh_ins80), the best other program, the key letters back."
skript = "scripts/archive/hruba_s3b_family_check.py"
skripty = ["scripts/archive/hruba_s3b_family_check.py"]
commit = "7083695f"
verdikt = "ne / s výhradou"
vysledek = "ne pro otočení jednou na stránku bez homofonů a s pokrytím ≥ 0,4 (kontroly prošly, nic na prahu); pro homofonní šifru jen slabé (její plant při F 0,8 dává +0,145 < +0,15). · I143: Nerozhodnuto (26. 10., I199: hrubá síla po programech zasazený program v režimu rukopisu od F 0,4 nežíhá, kontrola tu prošla jen losováním cizích kusů mimo tabulku; „ne“ není informace o kole): Kolo otočené jednou na stránku (skóre s3b, bez homofonů, programy s pokrytím ≥ 0,4) rukopis nepřečte: žádný program, kterému na otočení záleží, nedosáhne prahu +0,15 (9 jazyků, 899 střípků, 27 016 programů s otočením: medián −0,017, MAD 0,023, p99 +0,055, max +0,145; s tabulkami (na otočení nezáleží) 30 953, max +0,175 a +0,172; kontroly F 0 9 z 9 rank 1, insert F 0,8 rank 1; plant s homofony: hledání cap1 rank 1 z 43 (+0,145), cap2 rank 1 z 43 (+0,121))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kolo otočené jednou na stránku rukopis nepřečte, skóre s3b (I143); docs/fakta/fakta.toml I143"
fakta = ["I143"]
soubory = ["hruba_s3b_page_check_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kolo otočené jednou na stránku rukopis nepřečte, skóre s3b (I143)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [hruba_s3b_page_check_run.txt](hruba_s3b_page_check_run.txt).
