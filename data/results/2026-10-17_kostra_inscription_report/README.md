# 2026-10-17 kostra_inscription_report

```toml
jmeno = "kostra_inscription_report"
datum = 2026-10-17
datum_zdroj = "git: commit 1164673d, který přidal nejstarší soubor"
rodina = ""
co = "Nápis latinkou na f66r kostrou kola se stavem (I130)"
otazka = "does any configuration of the skeleton encipher one of the 300 readings of the Latin words of f66r to the Voynich inscription above them (either reading of the last word)?"
mira = "configurations in total, with impossible readings (some readings have more distinct letters than usable items), composing on the manuscript (a key exists for at least one reading x start), searches left open (NODES ran out); controls found / missed / without a plant; the space (input ring, cut, family + output ring, emit, reach, read, turn, step, seam variant, empty, pf, rs)."
nula = "none here: kostra_inscription.py computes the nulls only for configurations that compose on the manuscript."
kontrola = "the planted configurations of every job (kostra_inscription.control)."
skript = "scripts/archive/kostra_inscription_report.py"
skripty = ["scripts/archive/kostra_inscription_report.py"]
commit = "1164673d"
verdikt = "ne / platí"
vysledek = "ne. 0 z 2 950 272 konfigurací nápis nesloží z žádného čtení pro žádný cíl, 0 hledání nedokončených; u 64 524 konfigurací se část čtení nevejde (víc různých písmen než položek, které píšou). Kontrola: zasazený nápis nalezen 14 011×, minut 0×, v 1 004 větvích zasadit nešlo. Patro 0 kostry (tabulka švu, `seam_constraints.py`, 30 výpisů × 4 způsoby nastavení): celé slovo jako jednotka odříznuté ve všech 120 rodinách aspoň v 1 z 5 rozdělení (81 v 5 z 5), kontrola prošla 115 ze 120; písmeno 0 ze 120 při slepé kontrole. · I130: Kostra kola se stavem nesloží nápis latinkou na f66r z žádného ze 300 čtení: 0 z 2 950 272 konfigurací (384 zařízení × otočení × krok × 13 švů × prázdná písmena × `p`/`f`, `r`/`s` × start), cíle `ykeeschem` / `ykeischem`; patro 0: celé slovo jako jednotka odříznuté tabulkou švu (120 ze 120 rodin aspoň v 1 z 5 rozdělení, 81 v 5 z 5) (kontrola 14 011 nalezeno / 0 minuto / 1 004 bez zasazení; patro 0 kontrola slova 115 ze 120, písmena slepá)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Nápis latinkou na f66r kostrou kola se stavem (I130); docs/fakta/fakta.toml I130"
fakta = ["I130"]
soubory = ["kostra_inscription_report_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Nápis latinkou na f66r kostrou kola se stavem (I130)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_inscription_report_run.txt](kostra_inscription_report_run.txt).
