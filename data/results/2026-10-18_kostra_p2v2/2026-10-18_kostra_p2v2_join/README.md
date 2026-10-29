# 2026-10-18 kostra_p2v2_join

```toml
jmeno = "kostra_p2v2_join"
datum = 2026-10-18
datum_zdroj = "git: commit b58a00b9, který přidal nejstarší soubor"
rodina = "kostra_p2v2"
co = "Patro 2 kostry, zařízení spojené z kusů (I133)"
otazka = "Floor 2, measure v2, of one shard that ran in parts (--part i/n of kostra_unwind, jobs <prefix>_<shard>_<i>of<n>): are the parts complete, and does the manuscript, over every configuration of the shard joined, unwind into fewer bits per letter on the real wheel than on the null wheels?"
mira = "bits per letter of kostra_unwind.measure_v2 as stored in the parts (nothing is recomputed)."
nula = "the NULL_WHEELS_V2 = 19 shuffled wheels of the parts (smallest p 0.05)."
kontrola = "the per-seam controls of kostra_unwind.control_v2 stored in the parts (plant at a random k0 on 20 pages, coverage 1.0): passed (plant below every null), margin = lowest null - plant, power = share of 4 wrong steps the true step beats."
skript = "scripts/archive/kostra_p2v2_join.py"
skripty = ["scripts/archive/kostra_p2v2_join.py"]
commit = "b58a00b9"
verdikt = "neměřitelné"
vysledek = "neměřitelné. Míra v2 dává nerozsekanému slovu pevnou pokutu a zařízení rozseká nejvýš 0,173 slov rukopisu (medián konfigurací 0,061), takže bity jsou z většiny konstanta stejná na pravém i zamíchaném kole a p i odstup měří šum; kontroly mají pokrytí 1,000 jen proto, že zasazený text šifruje samo zařízení (`data/kostra_p2v2_coverage_run.txt`). Čísla: 336 kusů, 6 032 konfigurací, 58 kroků, žádná nechybí ani není dvakrát. Bez kroku 0: nejlepší konfigurace rukopisu 4,985 bitu na písmeno, nejlepší nuly 4,904 až 5,021, 11 z 19 nul ≤ rukopis, p 0,60, odstup −0,081; s krokem 0 p 0,55, odstup −0,269. Jednotlivě pod všemi svými nulami 30 z 6 032 konfigurací, náhodou se čeká kolem 302. Kontroly 13 ze 13, nejmenší odstup 1,537 bitu, síla 1,00."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Patro 2 kostry, zařízení spojené z kusů (I133)"
fakta = []
soubory = ["kostra_p2v2_join_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Patro 2 kostry, zařízení spojené z kusů (I133)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_p2v2_join_run.txt](kostra_p2v2_join_run.txt).
