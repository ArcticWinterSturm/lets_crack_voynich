# 2026-10-26 rosette_known_text

```toml
jmeno = "rosette_known_text"
datum = 2026-10-26
datum_zdroj = "git: commit 28177256, který přidal nejstarší soubor"
rodina = ""
co = "Útok se známým textem na mapu růžic (I229)"
otazka = "Known-text attack on the labels of the rosettes map (fRos; RemoteFox 26 Oct 2026): a medieval map carries a known vocabulary (winds, directions, sun and moon, castles), and if all its labels share one key (\"where would one set it in three letters\"), one setting of the wheel f57v must write many of them from that vocabulary at once."
mira = "nezapsáno"
nula = "(a) random Latin words of the corpus in place of the candidates, as many of every length, NULL_DRAWS times; (b) labels of other pages of the same lengths in place of the map's labels, NULL_DRAWS times. The verdict's excess = the map's maximum minus the larger null maximum (over draws)."
kontrola = "nezapsáno"
skript = "scripts/analysis/popisky/rosette_known_text.py"
skripty = ["scripts/analysis/popisky/rosette_known_text.py"]
commit = "28177256"
verdikt = "uvnitř nul; teorii netestuje"
vysledek = "uvnitř nul; teorii netestuje. Mapa 61 popisků proti maximu nul 62 / 68 (excess −7), s prvním znakem jako klíčem 48 proti 56 / 59 (−11); tolerance 0 −5 / −1, přísný stroj −3 / 0. `ddss{sh}x` jde napsat při 340 z 340 (σ, krok) jako každý šestijednotkový popisek; ručičky ciferníku nic nezvednou (nejlépe 56 proti nulám 63). Obrácené hledání excess −7,4 / −12,2 / −7,4, celá cesta −12,6 (z 0,77 / −0,44 / 0,86 / 0,56). Římské číslo při 2 z 340 nastavení (`ccsssu`, `ccccsu`), u šestijednotkových popisků jiných stránek 0 až 330; mapa pod nimi je kaše. Všechny tři stroje jsou záměna jednoho znaku přiloženým kolem (najdi znak, přiřaď písmeno, opiš) bez kroku přes jiný prstenec: podmínka `program_jiny_prstenec` (RemoteFox 26. 10. večer) je vyškrtává, takže „nic“ postup nezkouší."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Útok se známým textem na mapu růžic (I229)"
fakta = []
soubory = ["rosette_known_text_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Útok se známým textem na mapu růžic (I229)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [rosette_known_text_run.txt](rosette_known_text_run.txt).
