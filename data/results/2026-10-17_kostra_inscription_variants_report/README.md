# 2026-10-17 kostra_inscription_variants_report

```toml
jmeno = "kostra_inscription_variants_report"
datum = 2026-10-17
datum_zdroj = "git: commit 01efbed5, který přidal nejstarší soubor"
rodina = ""
co = "Nápis latinkou na f66r kostrou kola, čtení písmeno po písmenu (I131)"
otazka = "does any configuration of the skeleton encipher one of the 300 readings of the Latin words of f66r to the Voynich inscription above them (either reading of the last word)?"
mira = "configurations in total, with impossible readings (some readings have more distinct letters than usable items), composing on the manuscript (a key exists for at least one reading x start), searches left open (NODES ran out); controls found / missed / without a plant; the space (input ring, cut, family + output ring, emit, reach, read, turn, step, seam variant, empty, pf, rs)."
nula = "none here: kostra_inscription.py computes the nulls only for configurations that compose on the manuscript."
kontrola = "the planted configurations of every job (kostra_inscription.control)."
skript = "scripts/archive/kostra_inscription_report.py"
skripty = ["scripts/archive/kostra_inscription_report.py"]
commit = "01efbed5"
verdikt = "ne / platí"
vysledek = "ne. 0 z 11 801 088 konfigurací (2 sady × 2 módy × 2 950 272) nesloží nápis z žádného vzoru pro žádný cíl, 0 hledání nedokončených; u 548 928 konfigurací se část vzorů nevejde (po slovech 125 796, slitě 148 668 na sadu). Kontrola: zasazený nápis nalezen 55 916×, minut 0×, 3 988 větví bez zasazení; kontrolní úloha 39/39. Slova proti dobovým textům (12 jazyků, jednorázové měření bez scriptu): slovo 1 a 2 existují skoro v každém jazyce, třídí jen slovo 3 (`clef` 12× ve střední francouzštině, „klíč“; ostatní čtení nikde nebo šum). · I131: Kostra kola se stavem nesloží nápis latinkou na f66r ani ze čtení písmeno po písmenu: `[uacdj][ea][nu] m[uv][os] [gca][lI][ea][fp]` 1 920 čtení v 41 vzorech rovnosti, nula jako zkratka za 1 až 3 neznámá písmena 2 880 v 123; po slovech i slitě, `ykeeschem` / `ykeischem`, 384 zařízení: 0 z 11 801 088 konfigurací, 0 nedokončených, 548 928 s nemožným vzorem (kontrola 55 916 nalezeno / 0 minuto / 3 988 bez zasazení, kontrolní úloha 39/39; substituční tabulka z prstenců 1 a 3 se počítá)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Nápis latinkou na f66r kostrou kola, čtení písmeno po písmenu (I131); docs/fakta/fakta.toml I131"
fakta = ["I131"]
soubory = ["kostra_inscription_variants_report_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Nápis latinkou na f66r kostrou kola, čtení písmeno po písmenu (I131)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_inscription_variants_report_run.txt](kostra_inscription_variants_report_run.txt).
