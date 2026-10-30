# 2026-10-21 solver_kolo_check

```toml
jmeno = "solver_kolo_check"
datum = 2026-10-21
datum_zdroj = "git: commit 54f26b19, který přidal nejstarší soubor"
rodina = "solver"
co = "Měkký solver nad kolem: krok k po slově (I147)"
otazka = "Is there a position on the wheel under every word of a line, moving k places a word, starting again on every line, such that the frames of the words show what stands on the wheel there? Which k, which start, which turn of the inner wheel?"
mira = "bits per word (all heads); gain = bits of the free model - bits of the model with k. The statistic of a text is the best gain over its family (stage 1: over k; stage 2: over k x r; page turn: over k): the same maximum is taken on every null, so the scan over k x start x turn is paid for as in s3 (a candidate is an outlier against the distribution of its own family)."
nula = "the same code on (a) words dealt again inside every piece; (b) holds the seam: words dealt among the places of the page whose word before has the same last unit (or none) and whose own word has the same last unit, so that the sequence of last units and the table last -> next first stay exactly; (c) holds the place in the piece and the page: words dealt among the places of the page with the same place in the piece; (d) the wheel with its items shuffled: the 17 places of the row permuted (one permutation for the four quarters, so the four copies stay copies), the items of rings 1, 3, 4 dealt among their arcs; 19 of them. A finding = the real wheel above all 19 shuffled wheels AND the manuscri…"
kontrola = "the plant in the shape of the manuscript (check): lines of the manuscript (hand, form, words, letters as they are) whose first units (or front and back units: --plant frames) are rewritten by the machine \"position on the wheel + step k a word, start again on every line\" for a share F of the words, with the slips of a scribe (step k - 1 or k + 1, SLIP each; a word left out, OMIT: the next stands two steps on; a wrong unit, COPY). The start: the same position (the line of the start) for START_SHARE of the lines, anywhere else. The planted unit: the sign of the row or the front of the inner ring's item on the ray after the planted turn, whichever the wheel has there, written by a unit the cano…"
skript = "scripts/archive/solver_kolo.py"
skripty = ["scripts/archive/solver_kolo.py"]
commit = "54f26b19"
verdikt = "ne / s výhradou"
vysledek = "ne pro krok k po slově; stopa v ruce 2 nejspíš náhoda. Kontrola: zasazený krok (rám, F 0,5, přepsáno 0,357 slov) najde stupeň 2 (k 1, otočení o čtvrtinu vedle, kolo 19/19 nad zamíchanými), při F 0,3 (0,216 slov) ne. Varianta B: ruka 2 nález v 6 z 6 podob ve stupni 1 i 2 (pravé kolo nad 19 zamíchanými i nad nulami), zisk 0,028 až 0,048 bitu ze 2,81 až 2,88, náskok nad nejlepším zamíchaným kolem jen 0,003 až 0,010; ruce 1 a 3 bez nálezu (12 z 12; otočení na stránku přejde o 0,0001 a 0,0002 v loose ruce 3 a written ruce 1). Nejlepší k 34 (jednou 17, jednou 0) a k násobek 17 vychází i zamíchaným kolům (10 z 11 úplných v dílčích výpisech), takže je to vlastnost řady sedmnácti, ne kola. Varianta Bs (+ L): no finding v 18 z 18, pravé kolo v ruce 2 na 8. až 13. místě z 20 (stupeň 2), zisky 0,031 až 0,081, ale stejné u zamíchaných kol; otočení ruky 2 z B (57 až 58 ve 4 podobách) se v Bs nezopakovalo (0, 26, 60). · I147: Měkký solver nad kolem (HMM, poloha na prstenci 2 pod každým slovem, krok k po slově, reset na řádku, emise vázané na kolo): krok k po slově rukopis nemá; stopa v ruce 2 nejspíš náhoda (kontrola najde zasazený krok při F 0,5 (kolo 19/19), při F 0,3 ne; B: ruka 2 nález v 6 z 6 podob ve stupni 1 i 2, zisk 0,028 až 0,048 bitu/slovo ze 2,81 až 2,88, náskok nad zamíchaným kolem 0,003 až 0,010; ruce 1 a 3 bez nálezu; nejlepší k 34 = násobek 17 i u zamíchaných kol; Bs (+ hlava L): no finding 18 z 18, pravé kolo v ruce 2 na 8. až 13. místě z 20)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Měkký solver nad kolem: krok k po slově (I147); docs/fakta/fakta.toml I147"
fakta = ["I147"]
soubory = ["solver_kolo_check_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Měkký solver nad kolem: krok k po slově (I147)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [solver_kolo_check_run.txt](solver_kolo_check_run.txt).
