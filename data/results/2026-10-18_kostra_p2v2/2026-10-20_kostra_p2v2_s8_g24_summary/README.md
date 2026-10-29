# 2026-10-20 kostra_p2v2_s8_g24_summary

```toml
jmeno = "kostra_p2v2_s8_g24_summary"
datum = 2026-10-20
datum_zdroj = "git: commit 216e7c8e, který přidal nejstarší soubor"
rodina = "kostra_p2v2"
co = "Patro 2 kostry na malé mřížce, skupina 2 až 4 (I142)"
otazka = "did any configuration of the group 2-4 small grid stand out, and was any of them measured at all?"
mira = "per configuration of the manuscript: bits per letter of the unwound text and the word coverage; a configuration is measured when coverage >= kostra_unwind.MIN_COVERAGE (0.5), and stands out when it is measured and has fewer bits than each of its null wheels (kostra_unwind.verdict_v2)."
nula = "the shuffled wheels stored with every configuration (5 per configuration on this grid)."
kontrola = "the planted text of every seam (kostra_unwind.control_v2): counted as passed / failed. Control rows are left out of the coverage maximum (their plant is unwound in full)."
skript = "scripts/archive/kostra_p2v2_s8_g24_summary.py"
skripty = ["scripts/archive/kostra_p2v2_s8_g24_summary.py"]
commit = "216e7c8e"
verdikt = "nerozhodnuto / s výhradou"
vysledek = "nerozhodnuto, nic měřitelného. 512 z 512 dílů hotových (256 zařízení), 334 z 512 větví nemá dost píšících položek, 1 530 konfigurací rukopisu; nejvyšší pokrytí 0,4665 (`k2c34copy3proj_belowrnearest`, bez švu, krok 0), žádná konfigurace nedosáhla 0,5, takže měřená není žádná a „vystupuje“ 0. Souhrnné řádky dílů je přesto značí „ruled out“ (1 206, kontrola švu prošla) nebo „weak“ (324, kontrola neprošla), protože souhrn pokrytí nebere v úvahu; obě skupiny jsou neměřené. Kontroly švů v dílech: 220 ze 476 prošlo. Počty „stands out“ ve výpisech se jménem `g2-4` patří jiným rodinám (stará patra `lamac_kostra_p2_*` s mírou v1, stará mřížka p2v2 bez tagu `_s8`, spojená zařízení `kostra_p2v2_join_*`), ne téhle. · I142: Patro 2 kostry na malé mřížce, skupina 2 až 4: nic měřitelného, mřížka nerozhodne (512 z 512 dílů, 1 530 konfigurací, nejvyšší pokrytí 0,4665 < 0,5; měřeno 0, vystupuje 0)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Patro 2 kostry na malé mřížce, skupina 2 až 4 (I142); docs/fakta/fakta.toml I142"
fakta = ["I142"]
soubory = ["kostra_p2v2_s8_g24_summary_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Patro 2 kostry na malé mřížce, skupina 2 až 4 (I142)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_p2v2_s8_g24_summary_run.txt](kostra_p2v2_s8_g24_summary_run.txt).
